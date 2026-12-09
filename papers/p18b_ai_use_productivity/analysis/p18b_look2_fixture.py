"""P18b look 2: reference fixture for the 2026 targets (prereg v4, "Reference fixture").

A deterministic synthetic 2015-2026 panel (archived fitted effects + one simulated noise draw + the 'pace' exposure
paths, built jointly) with the exact multipliers, and the expected look-2 outputs for every exposure, specification,
step, M and studentization: estimate, CRV1/CRV3 standard errors, 97.5% restricted-bootstrap intervals by test
inversion (bias-aware at 0.5 Mbar), 90% intervals at M = 0, and the worst-case bias. The look-2 run code must
reproduce every number to 1e-8 (absolute, log points) before the trigger release is downloaded. Nothing here is real
2026 data.

v4.2: with --weights-v2 PATH SHA the fixture uses weights v2 and the 90% companion bar (90% intervals are then also
stored for the companion at 0.5 Mbar). Without it the v4 (v1-weights) fixture is reproduced exactly.

Usage: p18b_look2_fixture.py OUT.json [--weights-v2 PATH SHA]
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import p18b_look2_wcr as W  # noqa: E402

SEED_FIX = 20261209


def main(out: Path):
    if "--weights-v2" in sys.argv:
        i = sys.argv.index("--weights-v2")
        W.use_v2(sys.argv[i + 1], sys.argv[i + 2])
    S = W.setup()
    ys, _ = W.noise_panels(S, 0, SEED_FIX, 10)
    cfg = W.configs(S)["pace"]
    y = ys[0] + W.path_panel(S, cfg)                       # archived persistence, shock x1, joint pace paths
    res = dict(label="P18b look-2 reference fixture (synthetic panel; no 2026 data)" + (", v4.2: weights v2, 90% companion bar" if W.COMP90 else ""),
               seed=SEED_FIX, companion_bar_90=W.COMP90,
               weights_sha256=S["weights_sha"], industries=S["codes"], sectors=S["cats"],
               years=list(range(2015, 2027)), y_logpts=y.tolist(), wls_weights_2019=S["wi"].tolist(),
               exposures={e: S["expo"][e].tolist() for e in W.EXPOS}, producers_dropped=W.L.PRODUCERS,
               multipliers="Webb six-point; V[b, c] = WEBB[rng.integers(0, 6, size=(B, 12))], "
                           "rng = numpy.random.default_rng([20261209, 0, 1]); sectors in the listed order",
               webb=W.WEBB.tolist(), quantile="ceil((1 - alpha) B)-th order statistic", cells={})
    for B in (999, 9999):
        V = W.WEBB[np.random.default_rng([SEED_FIX, 0, 1]).integers(0, 6, size=(B, S["C"]))]
        a = W.rep_stats(S, [y], V, with_gain=False)[0]
        for ie, ex in enumerate(W.EXPOS):
            for isp, sp in enumerate(W.SPECS):
                for i, st in enumerate(W.STEPS):
                    for j, mk in enumerate(W.MS):
                        k = f"B{B}|{ex}|{sp}|{st}|M{mk}"
                        o = a[ie, isp, i, j]
                        res["cells"][k] = {f: (None if np.isnan(o[n]) else float(o[n]))
                                           for n, f in enumerate(W.FIELDS) if not f.startswith(("cgain", "ncx"))}
                        res["cells"][k]["worst_case_bias"] = float(S["bias"][ex][2 * i + j])
    out.write_text(json.dumps(res, indent=1))
    print(out, hashlib.sha256(out.read_bytes()).hexdigest())


if __name__ == "__main__":
    main(Path(sys.argv[1]))
