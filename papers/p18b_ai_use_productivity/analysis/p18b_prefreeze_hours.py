"""P18b pre-freeze: national hours-weighted mean RPS dose with BLS 2019 industry hours per job.
Cell weight = 2019 QCEW employment x (BLS 2019 hours worked / BLS 2019 employment) of the cell's
BEA line (sum over the line's NAICS codes; nearest published parent code when a code is absent).
Only 2019 hours and employment are used (no productivity measure, no post-2019 row).
Run: PYTHONPATH=src python papers/p18b_ai_use_productivity/analysis/p18b_prefreeze_hours.py <out_dir>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from ailabor.analysis import p18b_load as L, p18b_sim as S

out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
b = L.bls_industry(("Hours worked", "Employment"))
b = b[b.year == 2019].pivot_table(index="naics", columns="measure", values="value", aggfunc="first")
c, cov, geo = S.combined_setup()
rows = {}
for line, (sec, codes) in L.LINES.items():
    h = e = 0.0; used = []
    for code in codes:
        k = code.replace("-", "-")
        cand = [k] if k in b.index else []
        if not cand and "-" in k:
            lo, hi = k.split("-"); cand = [x for x in b.index if len(x) == 3 and lo <= x[:2] <= hi]
        kk = k
        while not cand and len(kk) > 2:
            kk = kk[:-1]; cand = [kk] if kk in b.index else []
        if not cand and kk in b.index:
            cand = [kk]
        for x in cand:
            if np.isfinite(b.loc[x, "Hours worked"]) and np.isfinite(b.loc[x, "Employment"]):
                h += b.loc[x, "Hours worked"]; e += b.loc[x, "Employment"]; used.append(x)
    rows[line] = dict(hpj=h / e if e else np.nan, codes=" ".join(used))
t = pd.DataFrame(rows).T
c["hpj"] = c.line.map(t.hpj.astype(float))
miss = c.hpj.isna()
w = c.emp2019.to_numpy(float)
c.loc[miss, "hpj"] = np.average(c.hpj[~miss], weights=w[~miss])
hw = w * c.hpj.to_numpy(float)
res = dict(emp_weighted_D1=float(np.average(c.D1, weights=w)), hours_weighted_D1=float(np.average(c.D1, weights=hw)),
           emp_weighted_D2=float(np.average(c.D2, weights=w)), hours_weighted_D2=float(np.average(c.D2, weights=hw)),
           lines_without_bls=[int(l) for l in t.index[t.hpj.isna()]],
           emp_share_without_bls=float(w[miss].sum() / w.sum()),
           hours_weighted_sd_D1=float(np.sqrt(np.average((c.D1 - np.average(c.D1, weights=hw)) ** 2, weights=hw))))
t.to_csv(out / "line_hours_per_job_2019_codes.csv", columns=["codes"])
json.dump(res, open(out / "hours_weighted_mean.json", "w"), indent=1)
print(json.dumps(res, indent=1))
