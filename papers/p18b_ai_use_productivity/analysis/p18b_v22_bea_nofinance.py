"""P18b paper v2.2: leave-finance-out check in the 55-unit BEA event study (exploratory).

Spec: v22_bea_nofinance_2026-12-08/SPEC.md (committed before computation). Drops units 52 (credit
intermediation) and 53 (securities) from the primary 55-unit panel of p18b_v2paper_bea_es and runs the
same _analyse (raw and trend-adjusted, restricted CRV3 by 18 sectors), per job, both exposures.
"""
import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import p18b_v2paper_bea_es as BES                               # noqa: E402

DROP = ("52", "53")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--boot", type=int, default=9999)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    p, mt, info = BES.build_panels(True)
    assert all(d in set(p.naics) for d in DROP)
    pk = p[~p.naics.isin(DROP)].copy()
    n_units, n_sec = pk.naics.nunique(), pk.bsec.nunique()
    assert n_units == 53 and n_sec == 18, (n_units, n_sec)
    share = float(mt.drop(list(DROP)).jobs2019.sum() / mt.jobs2019.sum())
    res = dict(label="exploratory, not pre-registered (paper v2.2, leave-finance-out)", B=a.boot,
               n_units=n_units, n_sectors=n_sec, jobs_share_of_55=share, per_job={})
    for ex in ("rps", "eloundou"):
        res["per_job"][ex] = BES.analyse(pk, ex, "y", BES.TARGETS_JOB, a.boot, 3, None)
        print(ex, f"{time.time() - t0:.0f}s", flush=True)
    res["runtime_s"] = time.time() - t0
    (a.out / "results.json").write_text(json.dumps(res, indent=1, default=float))
    T = [f"# Leave-finance-out BEA event study (B = {a.boot}; {n_units} units, {n_sec} sectors, {100*share:.1f}% of the 55-unit jobs)", ""]
    for ex, r in res["per_job"].items():
        T += [f"## {ex}: Mbar = {100*r['Mbar']:.2f} (hundredths log pt), tau = {r['tau']:.2f}", "",
              "| Row | Target | M/Mbar | Est | 95% CRV3 | 90% CRV3 |", "|---|---|---|---|---|---|"]
        for k in r["rows"]:
            ln, tn, f, al = k.split("|")
            if al != "0.05":
                continue
            v95, v90 = r["rows"][k], r["rows"][k.rsplit("|", 1)[0] + "|0.1"]
            ci = lambda v: f"{v['crv3']['ci'][0]:+.1f} to {v['crv3']['ci'][1]:+.1f}"
            T.append(f"| {ln} | {tn} | {f} | {v95['pct']:+.2f} | {ci(v95)} | {ci(v90)} |")
        T.append("")
    (a.out / "tables.md").write_text("\n".join(T))
    (a.out / "DONE").write_text(f"{res['runtime_s']:.0f}s\n")


if __name__ == "__main__":
    main()
