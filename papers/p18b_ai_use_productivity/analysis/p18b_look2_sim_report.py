"""Tables from a p18b_look2_sim.py output directory (results.json, meta.json, stats.npz) -> DIR/tables.md.

Usage: p18b_look2_sim_report.py DIR
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np


def pc(r, ci=True):
    s = f"{100 * r['rate']:.1f}"
    return s + (f" [{100 * r['ci95'][0]:.1f}, {100 * r['ci95'][1]:.1f}]" if ci and r.get("ci95") else "")


def main(d: Path):
    R = json.loads((d / "results.json").read_text())
    meta = R["meta"]
    mults = [m for m in meta["mults"]]
    T = [f"# P18b look-2 size simulation ({meta['reps']} panels, B = {meta['boot']} per panel)", "",
         f"{meta['label']}. Weights SHA-256 {meta['weights_sha256'][:8]}…; sector × year shock SD (×1) "
         f"{100 * meta['sigma_sector_year_logpts']:.2f} log points; {meta['n_industries']} industries "
         f"({meta['n_companion']} in the companion), {meta['clusters']} sectors. Rates in %, Clopper–Pearson 95% intervals. "
         "Shock ×0 is a diagnostic (industry residuals only), not part of the size rule. Runtime "
         f"{R.get('runtime_s', float('nan')) / 60:.1f} min.", ""]
    if "checks" in meta:
        c = meta["checks"]
        T += ["Reference checks (archived 2015–25): max |Δβ| "
              f"{max(c[e]['max_abs_beta_diff'] for e in ('rps', 'eloundou')):.1e}; CRV1 SE rel. diff "
              f"{max(c[e]['max_rel_se1_diff'] for e in ('rps', 'eloundou')):.1e}; bootstrap-t draws vs look-1 code "
              f"{max(c[e]['max_abs_tdraw_crv1_diff'] for e in ('rps', 'eloundou')):.1e}; CRV3 vs brute-force leave-one-sector-out "
              f"{max(c[e]['max_rel_se3_diff_vs_bruteforce'] for e in ('rps', 'eloundou')):.1e}; path shift vs rebuilt panels "
              f"{c['max_abs_diff_shift_vs_rebuilt_panel']:.1e}.", ""]
    sr = R["size_rule"]
    T += ["## Size rule (pre-registered)", "", "| Studentization | Max familywise false-label rate | Where | ≤ 7.5%? |", "|---|---|---|---|"]
    for s in ("CRV1", "CRV3"):
        T.append(f"| {s} | {pc(sr[s]['max_fam_false_label'])} | {sr[s]['at']} | {'yes' if sr[s]['passes'] else 'no'} |")
    T += ["", f"**Outcome: {sr['chosen']}.**", ""]

    T += ["## Familywise false labels and false verdicts", "",
          "| Configuration | Shock | CRV1 false labels | CRV1 false verdicts | CRV3 false labels | CRV3 false verdicts |",
          "|---|---|---|---|---|---|"]
    for k, c in R["configs"].items():
        for m in mults:
            a, b = c["cells"][f"m{m:g}|CRV1"], c["cells"][f"m{m:g}|CRV3"]
            tag = "" if c["prereg"] else " (not in rule)"
            T.append(f"| {k}{tag} | ×{m:g} | {pc(a['fam_false_label'])} | {pc(a['fam_false_verdict'])} | "
                     f"{pc(b['fam_false_label'])} | {pc(b['fam_false_verdict'])} |")
    T += ["", "Curvature cases count only labels and verdicts that rely on 0.5 M̄ (robust ones).", ""]

    T += ["## Per exposure: false labels by step, and conditional power (shock ×1 and ×2)", "",
          "| Configuration | Shock | Stud. | Exposure | False step 1 | False step 2 | Step 2 opened | Positive once opened | False verdict |",
          "|---|---|---|---|---|---|---|---|---|"]
    for k, c in R["configs"].items():
        if "joint" in k:
            continue
        for m in (1.0, 2.0):
            for s in ("CRV1", "CRV3"):
                cell = c["cells"][f"m{m:g}|{s}"]
                for ex in ("rps", "eloundou"):
                    x = cell[ex]
                    po = x["step2_positive_given_opened"]
                    T.append(f"| {k} | ×{m:g} | {s} | {ex} | {pc(x['false_label_step1'], False)} | {pc(x['false_label_step2'], False)} | "
                             f"{pc(x['step2_opened'])} | {pc(po) if po['n'] else 'n/a'} (n = {po['n']}) | {pc(x['false_verdict'], False)} |")
    T += [""]

    T += ["## Coverage of the 97.5% intervals (primary; paths satisfying each M)", "",
          "| Configuration | Shock | Stud. | Exposure | " + " | ".join(["step1 M0", "step1 0.5M̄", "step2 M0", "step2 0.5M̄"]) + " |",
          "|---|---|---|---|---|---|---|---|"]
    for k, c in R["configs"].items():
        if "joint" in k:
            continue
        for m in (1.0, 2.0):
            for s in ("CRV1", "CRV3"):
                for ex in ("rps", "eloundou"):
                    cv = c["cells"][f"m{m:g}|{s}"][ex]["coverage"]
                    cols = [pc(cv[f"{st}|M{mk}"], False) if f"{st}|M{mk}" in cv else "—"
                            for st in ("step1", "step2") for mk in ("0.0", "0.5")]
                    T.append(f"| {k} | ×{m:g} | {s} | {ex} | " + " | ".join(cols) + " |")
    T += [""]

    T += ["## 80%-power detectable effects (%, primary, no gate; replaces prereg Table 2 approximations)", "",
          "| Step | M | Exposure | CRV1 ×1 | CRV1 ×2 | CRV3 ×1 | CRV3 ×2 |", "|---|---|---|---|---|---|---|"]
    for st in ("step1", "step2"):
        for mk in ("0.0", "0.5"):
            for ex in ("rps", "eloundou"):
                v = [R["mde80"][f"m{m:g}|{s}|{ex}|primary|{st}|M{mk}"]["pct"] for s in ("CRV1", "CRV3") for m in (1.0, 2.0)]
                T.append(f"| {st} | {mk} M̄ | {ex} | " + " | ".join(f"{x:.1f}" for x in v) + " |")
    T += [""]

    npz = d / "stats.npz"
    if npz.exists():
        a = np.load(npz)["arr"]
        T += ["## Realism: simulated SD of the estimator vs the frozen JSON's archived sector-bootstrap SD (log points)", "",
              "| Exposure | Step | M | Frozen SD (sector) | Sim SD ×0 | Sim SD ×1 | Sim SD ×2 | Mean CRV1 SE ×1 | Mean CRV3 SE ×1 |",
              "|---|---|---|---|---|---|---|---|---|"]
        im = {m: i for i, m in enumerate(mults)}
        for ie, ex in enumerate(meta["exposures"]):
            for i, st in enumerate(meta["steps"]):
                for j, mk in enumerate(meta["Ms"]):
                    f = meta["targets"][f"{ex}|{st}|M{mk}"].get("frozen_sd_sector", float("nan"))
                    sds = [a[:, im[m], ie, 0, i, j, 0].std() if m in im else float("nan") for m in (0.0, 1.0, 2.0)]
                    T.append(f"| {ex} | {st} | {mk} | {f:.4f} | " + " | ".join(f"{x:.4f}" for x in sds) +
                             f" | {a[:, im[1.0], ie, 0, i, j, 1].mean():.4f} | {a[:, im[1.0], ie, 0, i, j, 2].mean():.4f} |")
        T += [""]
    (d / "tables.md").write_text("\n".join(T) + "\n")
    print(d / "tables.md")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
