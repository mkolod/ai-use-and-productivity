"""Post-processing (no new simulation): shared-outcome correct-verdict counts, with denominators, from an archived
joint-outcome run (stats_joint.npz), for the round-4 Review A request. v1 run: default rule (97.5% companion bar).
With --v2 the 90% companion bar is applied (the v4.2 run already stores these counts in joint.json).

Usage: p18b_look2_joint_verdicts.py JOINTDIR OUT.json [--v2]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import p18b_look2_wcr as W  # noqa: E402


def main(d: Path, out: Path):
    if "--v2" in sys.argv:
        W.COMP90 = True
    S = W.setup()
    C = W.configs(S)
    z = np.load(d / "stats_joint.npz")
    arr, names = z["arr"], [str(x) for x in z["names"]]
    zero = np.zeros((len(W.EXPOS), len(W.SPECS), len(W.STEPS), len(W.MS)))
    res = dict(source=str(d), reps=int(arr.shape[0]), companion_bar_90=W.COMP90, cells={})
    for ic, cn in enumerate(names):
        if cn not in ("one_active", "pace", "persistence"):
            continue
        for idd, dn in enumerate(W.DNAME):
            for stud in (1, 3):
                o = W.evaluate_one(arr[:, ic, idd], zero, C[cn], stud)
                res["cells"][f"{cn}|{dn}|CRV{stud}"] = {
                    ex: dict(step2_opened=W.L.rate(o[ex]["opened"]),
                             step2_positive_uncond=W.L.rate(o[ex]["pos2_open"] & o[ex]["opened"]),
                             correct_verdict=None if o[ex]["correct_verdict"] is None else W.L.rate(o[ex]["correct_verdict"]))
                    for ex in W.EXPOS}
    out.write_text(json.dumps(res, indent=1, default=float))
    print(out)


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
