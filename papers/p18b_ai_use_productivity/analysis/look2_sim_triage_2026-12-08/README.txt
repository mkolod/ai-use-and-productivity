Triage of the look-2 size simulation (exploratory diagnostics, not pre-registered; no rule, weight or threshold changed).
d1/d2: read look2_sim_2026-12-08/stats.npz (size of single tests, t and critical-value distributions).
d3 (2000 panels, B = 999, core 4): step 1, M = 0, primary; WCU (pre-registered) vs WCR (restricted, diagnostic) vs t(11);
    DGPs: iid homoskedastic errors, sim x0, sim x1, sim x0 with 2026 residual keeping the industry's own weight. Also sector
    leverage shares and sector-shock persistence in the archived residuals.
d4 (1000 panels, B = 999): review round-3 items: cross-section shortcut, noiseless truths, worst-case-bias paths,
    bias-aware cv over the full shift interval, full rule under AR(1) sector x year shocks (rho 0, 0.5, 0.8).
Run: cd worktree; PYTHONPATH=src nice -n 19 taskset -c 4 python d3.py 2000 999 ; python d4.py 1000 999 50 OUT.npy
