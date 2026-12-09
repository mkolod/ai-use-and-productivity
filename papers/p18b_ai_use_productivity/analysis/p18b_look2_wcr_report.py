"""Tables for the restricted-bootstrap look-2 validation: DIR (with main/, confirm/, b9999/, joint/) -> DIR/tables.md and
DIR/summary.json. Applies the pre-registered size rule across both seeds.

Usage: p18b_look2_wcr_report.py DIR
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

TOL = 0.075


def pc(r, ci=True):
    if r is None:
        return "—"
    s = f"{100 * r['rate']:.1f}"
    return s + (f" [{100 * r['ci95'][0]:.1f}, {100 * r['ci95'][1]:.1f}]" if ci and r.get("ci95") else "")


def pct(x):
    return f"{100 * np.expm1(x):+.2f}"


def main(d: Path):
    R = json.loads((d / "main" / "results.json").read_text())
    Rc = json.loads((d / "confirm" / "results.json").read_text()) if (d / "confirm" / "results.json").exists() else None
    meta = R["meta"]
    designs = meta["designs"]
    out, summ = [], {}
    out += [f"# P18b look-2 validation: restricted wild cluster bootstrap ({meta['reps']} panels, B = {meta['boot']})", "",
            f"{meta['label']}. Weights SHA-256 {meta['weights_sha256']}. Code SHA-256 {meta['code_sha256'][:16]}…. "
            f"Sector × year shock SD (×1) {100 * meta['sigma_sector_year_logpts']:.2f} log points. Rates in %, "
            "Clopper–Pearson 95% intervals. Runtime main seed "
            f"{R['runtime_s'] / 60:.1f} min.", ""]
    if "checks" in meta:
        c = meta["checks"]
        out += ["Reference checks: cross-section vs panel estimate "
                f"{c['xs_vs_panel']['max_abs_est']:.1e}, CRV1 SE {c['xs_vs_panel']['max_rel_se1']:.1e}, CRV3 SE "
                f"{c['xs_vs_panel']['max_rel_se3']:.1e} (relative); restricted bootstrap t, cross-section vs brute-force panel "
                f"{c['restricted_tstar_panel_vs_xs']['max_abs_crv1']:.1e} (CRV1), {c['restricted_tstar_panel_vs_xs']['max_abs_crv3']:.1e} (CRV3); "
                f"exact shift-interval maximum vs a 4,001-point grid: never below the grid, at most {c['envelope_vs_grid']['max_exact_minus_grid']:.4f} above "
                f"(grid step {c['envelope_vs_grid']['grid_step']}); interval shift vs rebuilt panels {c['max_abs_ci_shift_vs_rebuilt_panel']:.1e}; "
                f"inversion endpoint checks {c['inversion_endpoint_checks']['failures']} failures of {c['inversion_endpoint_checks']['n']}.", ""]
    # size rule across seeds
    out += ["## Size rule (pre-registered; both seeds must pass)", "",
            "| Studentization | Main seed max familywise false labels | Where | Confirmation seed max | Where | Passes |", "|---|---|---|---|---|---|"]
    passes = {}
    for s in ("CRV1", "CRV3"):
        a = R["size_rule"][s]
        b = Rc["size_rule"][s] if Rc else None
        p = a["passes"] and (b["passes"] if b else False)
        passes[s] = p
        out.append(f"| {s} | {pc(a['max_fam_false_label'])} | {a['at']} | {pc(b['max_fam_false_label']) if b else 'pending'} | "
                   f"{b['at'] if b else ''} | {'yes' if p else 'no'} |")
    chosen = "CRV1" if passes["CRV1"] else ("CRV3" if passes["CRV3"] else "none: look 2 descriptive")
    out += ["", f"**Outcome: {chosen}.**", ""]
    summ["size_rule"] = dict(main={s: R["size_rule"][s] for s in ("CRV1", "CRV3")},
                             confirm={s: Rc["size_rule"][s] for s in ("CRV1", "CRV3")} if Rc else None, chosen=chosen)
    stud = chosen if chosen in ("CRV1", "CRV3") else "CRV3"
    # familywise table
    for tag, RR in (("main seed", R), ("confirmation seed", Rc)):
        if RR is None:
            continue
        out += [f"## Familywise false labels / false verdicts ({tag})", "",
                "| Configuration | Design | CRV1 false labels | CRV1 false verdicts | CRV3 false labels | CRV3 false verdicts |",
                "|---|---|---|---|---|---|"]
        for k, c in RR["configs"].items():
            for dn in designs:
                a, b = c["cells"][f"{dn}|CRV1"], c["cells"][f"{dn}|CRV3"]
                t = "" if c["prereg"] else " (not in rule)"
                out.append(f"| {k}{t} | {dn} | {pc(a['fam_false_label'])} | {pc(a['fam_false_verdict'])} | "
                           f"{pc(b['fam_false_label'])} | {pc(b['fam_false_verdict'])} |")
        out += ["", "Curvature and bound-attaining cases count only labels and verdicts that rely on 0.5 M̄.", ""]
    # per exposure
    out += [f"## Per exposure (main seed, {stud}): false signed labels by step, false verdicts, conditional power, correct verdict", "",
            "| Configuration | Design | Exposure | False step 1 | False step 2 | False verdict | Step 2 opened | Positive once opened | Correct final verdict |",
            "|---|---|---|---|---|---|---|---|---|"]
    for k, c in R["configs"].items():
        for dn in designs:
            cell = c["cells"][f"{dn}|{stud}"]
            for ex in ("rps", "eloundou"):
                x = cell[ex]
                po = x["step2_positive_given_opened"]
                out.append(f"| {k} | {dn} | {ex} | {pc(x['false_label_step1'])} | {pc(x['false_label_step2'])} | "
                           f"{pc(x['false_verdict'])} | {pc(x['step2_opened'])} | {pc(po) if po['n'] else 'n/a'} (n = {po['n']}) | "
                           f"{pc(x['correct_verdict'])} |")
    out += [""]
    # coverage
    out += [f"## Coverage of 97.5% intervals (main seed, primary; paths satisfying each M)", "",
            "| Configuration | Design | Stud. | Exposure | step1 M0 | step1 0.5M̄ | step2 M0 | step2 0.5M̄ |", "|---|---|---|---|---|---|---|---|"]
    for k, c in R["configs"].items():
        if k not in ("global_null", "persistence", "one_active", "curvature_up", "attain_step1_pos", "attain_step2_neg"):
            continue
        for dn in designs:
            for s in ("CRV1", "CRV3"):
                for ex in ("rps", "eloundou"):
                    cv = c["cells"][f"{dn}|{s}"][ex]["coverage"]
                    cols = [pc(cv[f"{st}|M{mk}"], False) if f"{st}|M{mk}" in cv else "—" for st in ("step1", "step2") for mk in ("0.0", "0.5")]
                    out.append(f"| {k} | {dn} | {s} | {ex} | " + " | ".join(cols) + " |")
    out += [""]
    # MDE
    out += ["## 80%-power detectable effects (%, primary, no gate, zero drift)", "",
            "| Step | M | Exposure | " + " | ".join(f"{s} {dn}" for s in ("CRV1", "CRV3") for dn in designs) + " |",
            "|---|---|---|" + "---|" * (2 * len(designs))]
    for st in ("step1", "step2"):
        for mk in ("0.0", "0.5"):
            for ex in ("rps", "eloundou"):
                v = [R["mde80"][f"{dn}|{s}|{ex}|primary|{st}|M{mk}"]["pct"] for s in ("CRV1", "CRV3") for dn in designs]
                out.append(f"| {st} | {mk} M̄ | {ex} | " + " | ".join(f"{x:.1f}" for x in v) + " |")
    out += [""]
    summ["mde80"] = {k: v["pct"] for k, v in R["mde80"].items() if "|primary|" in k}
    # truths
    out += ["## Noiseless truths (log points ×100 and %) and noiseless estimates", "",
            "| Configuration | Exposure | True excess level 2026 | True excess increment | Raw increment | Max |Δ²drift| | Own-path primary est. (s1 M0, s1 0.5, s2 M0, s2 0.5) | Joint-path primary | Joint-path companion |",
            "|---|---|---|---|---|---|---|---|---|"]
    for k, c in R["configs"].items():
        for ex in ("rps", "eloundou"):
            t = c["truth"][ex]
            f = lambda v: ", ".join(f"{100 * x:+.2f}" for x in np.ravel(v))  # noqa: E731
            out.append(f"| {k} | {ex} | {100 * t['step1']:+.3f} ({pct(t['step1'])}%) | {100 * t['step2']:+.3f} ({pct(t['step2'])}%) | "
                       f"{100 * t['raw_increment']:+.3f} | {100 * t['max_abs_second_diff_drift']:.3f} | {f(c['noiseless_own'][ex]['primary'])} | "
                       f"{f(c['noiseless_joint'][ex]['primary'])} | {f(c['noiseless_joint'][ex]['companion'])} |")
    out += [""]
    # diagnostics
    dg = R["diagnostics"]
    out += ["## Diagnostics", "",
            f"Interior versus endpoint maximum of the bias-aware critical value (tests of zero at 0.5 M̄): CRV1 larger in "
            f"{100 * dg['cgain_M0.5_CRV1']['share_gt_1e9']:.1f}% of tests (max +{100 * dg['cgain_M0.5_CRV1']['max']:.1f}%), CRV3 in "
            f"{100 * dg['cgain_M0.5_CRV3']['share_gt_1e9']:.1f}% (max +{100 * dg['cgain_M0.5_CRV3']['max']:.1f}%). "
            f"Non-convex acceptance sets (coarse grid): CRV1 {100 * dg['nonconvex_CRV1']:.2f}%, CRV3 {100 * dg['nonconvex_CRV3']:.2f}%.", "",
            "| Design | Exposure | Step | M | Simulated SD of estimate (log pts) | Mean CRV1 SE | Mean CRV3 SE |", "|---|---|---|---|---|---|---|"]
    for dn in designs:
        for ex in ("rps", "eloundou"):
            for st in ("step1", "step2"):
                for mk in ("0.0", "0.5"):
                    k = f"{dn}|{ex}|{st}|M{mk}"
                    out.append(f"| {dn} | {ex} | {st} | {mk} | {dg['sd_est'][k]:.4f} | {dg['mean_se'][k + '|CRV1']:.4f} | {dg['mean_se'][k + '|CRV2']:.4f} |")
    out += [""]
    summ["diagnostics"] = dg
    bp = d / "b9999_v2" / "borderline.json"          # v2: CRV3 SE index fixed; b9999/ kept for the record
    if not bp.exists():
        bp = d / "b9999" / "borderline.json"
    if bp.exists():
        b = json.loads(bp.read_text())["summary"]
        out += ["## B = 999 versus B = 9,999 on borderline tests", "",
                f"{b['n_tests']} borderline tests (zero within 0.05 SE of a 97.5% endpoint) on {b['n_panels']} panels: "
                f"zero-excluded decision agrees in {100 * b['decision_agreement']:.1f}% (excluded {b['n_excl999']} at 999, "
                f"{b['n_excl9999']} at 9,999); endpoint change in SE units median {b['endpoint_shift_in_se']['median']:.3f}, "
                f"90th percentile {b['endpoint_shift_in_se']['p90']:.3f}, max {b['endpoint_shift_in_se']['max']:.3f}.", ""]
        summ["b9999"] = b
    jp = d / "joint" / "joint.json"
    if jp.exists():
        j = json.loads(jp.read_text())
        out += [f"## Joint-outcome sensitivity ({j['reps']} panels; both exposures' paths in one outcome)", "",
                "| Configuration | Design | CRV1 false labels | CRV3 false labels |", "|---|---|---|---|"]
        for cn, cc in j["cells"].items():
            for dn in designs:
                out.append(f"| {cn} | {dn} | {pc(cc[f'{dn}|CRV1']['fam_false_label'])} | {pc(cc[f'{dn}|CRV3']['fam_false_label'])} |")
        out += ["", f"Worst pre-registered configuration: CRV1 {100 * j['worst_prereg']['CRV1']['rate']:.1f}% ({j['worst_prereg']['CRV1']['at']}), "
                f"CRV3 {100 * j['worst_prereg']['CRV3']['rate']:.1f}% ({j['worst_prereg']['CRV3']['at']}).", ""]
        summ["joint_worst"] = j["worst_prereg"]
    (d / "tables.md").write_text("\n".join(out) + "\n")
    (d / "summary.json").write_text(json.dumps(summ, indent=1, default=float))
    print(d / "tables.md", chosen)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
