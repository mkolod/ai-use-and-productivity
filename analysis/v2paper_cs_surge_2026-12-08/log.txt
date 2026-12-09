# Cross-section with the 2019-22 hiring-surge control (exploratory)

2350 cells; 18-sector restricted WCR, Webb, B = 9999; 90% intervals.

| Dose | Frozen | + surge control |
|---|---|---|
| rps | +0.522 (-0.745 to +2.443), p = 0.520 | +0.451 (-0.982 to +2.500), p = 0.611 |
| btos | +0.030 (-0.118 to +0.198), p = 0.693 | +0.025 (-0.129 to +0.205), p = 0.744 |

Surge coefficient (with RPS): +0.023 (-0.035 to +0.091), p = 0.524; (with BTOS): +0.024 (-0.035 to +0.091), p = 0.514
Surge summary: {"wmean": -3.805986033764597, "wsd": 9.046236008644518, "corr_w_rps": 0.2309762977190539, "corr_w_btos": 0.23853483739607054, "corr_w_empshock": 0.541618360490101}
Users only: {"rule": "drop every cell in the four producer lines (19, 46, 49, 62); equation without producer dummies", "cells_kept": 2170, "cells_dropped": 180, "lines_kept": 53, "lines_dropped": 4, "emp2019_share_dropped": 0.03968622057923439}
Dose variance shares: {"convention": "residuals after state effects, EmpShock and producer dummies, 2019 employment weights; shares of the residual variance of D", "industry_mean": 0.9734210367945388, "within_industry": 0.032725437898757904, "twice_cov": -0.006146474693297833, "raw_unresidualized": {"industry_mean": 0.9762660078575007}}
