"""Triage diagnostics (not part of the pre-registered pipeline)."""
import sys, json, time
import numpy as np
A='/home/marek/ai-labor-wt-p18b/papers/p18b_ai_use_productivity/analysis'
sys.path.insert(0,A)
import p18b_look2_sim as L
R=int(sys.argv[1]); B=int(sys.argv[2])
t0=time.time(); S=L.setup(); print('setup',round(time.time()-t0),flush=True)
G,C,sec,wi=len(S['wi']),S['C'],S['sec'],S['wi']
u=S['u_arch']
out={}
# ---- sector composition and leverage of step-1 M=0 contrast
for ex in L.EXPOS:
    D=S['designs'][(ex,'primary')]
    g=D.gvec(S['targets'][(ex,'step1','0.0')]['g'])
    a=g@D.Hinv
    A_it=np.einsum('gtk,k->gt',D.Xw,a)           # est = sum_it A_it * y_it (after demeaning; Xw already demeaned)
    Acs=np.array([A_it[sec==c].sum(0) for c in range(C)])   # (C,T) sector-year map
    out[f'{ex}_sector_n']=np.bincount(sec).tolist()
    # variance share per sector under iid sector-year shocks
    v=(Acs**2).sum(1); out[f'{ex}_iid_sector_var_share']=(v/v.sum()).round(3).tolist()
    # SD under sector-year shocks with AR(1) rho (stationary sd sigma), years 2015-2026
    T=12; sig=S['sigma']; res={}
    for rho in (0,0.3,0.5,0.7,0.8,0.9,0.95,1.0):
        if rho<1: Sg=sig**2*rho**np.abs(np.subtract.outer(np.arange(T),np.arange(T)))
        else: Sg=sig**2*np.ones((T,T))
        res[str(rho)]=float(np.sqrt(np.einsum('ct,ts,cs->',Acs,Sg,Acs)))
    # random walk with innovation sd chosen so that the within-sector demeaned level variance matches sigma^2 over 2015-25
    t=np.arange(T); Srw=np.minimum.outer(t+1,t+1).astype(float)
    M11=np.eye(11)-1/11; scale=np.trace(M11@Srw[:11,:11]@M11)/11
    res['random_walk']=float(np.sqrt(np.einsum('ct,ts,cs->',Acs,Srw*sig**2/scale,Acs)))
    res['frozen_sd_sector']=S['targets'][(ex,'step1','0.0')]['sd_sector']
    out[f'{ex}_step1_M0_sd_from_sector_shocks']=res
# ---- persistence in archived residuals
def acf(x,lag):  # x: (n,T) rows already demeaned in time
    return float((x[:,lag:]*x[:,:-lag]).sum()/(x*x).sum())
cm=np.array([[np.average(u[sec==c,t],weights=wi[sec==c]) for t in range(11)] for c in range(C)])
cm=cm-cm.mean(1,keepdims=True)
ui=u-u.mean(1,keepdims=True)
out['sector_cell_mean_acf_lag1_2_3']=[acf(cm,k) for k in (1,2,3)]
out['industry_resid_acf_lag1_2_3']=[acf(ui,k) for k in (1,2,3)]
# Monte Carlo reference: acf of demeaned iid and of AR(1) series with T=11 (small-sample bias)
rng=np.random.default_rng(5)
for rho in (0,0.5,0.8,0.9,1.0):
    e=rng.standard_normal((20000,40)); x=np.zeros_like(e)
    for k in range(40): x[:,k]=(rho*x[:,k-1] if k else 0)+e[:,k]
    x=x[:,-11:]; x=x-x.mean(1,keepdims=True)
    out[f'ref_acf1_T11_rho{rho}']=acf(x,1)
# per-sector lag-1 acf
out['sector_acf1_each']=[round(acf(cm[c:c+1],1),2) for c in range(C)]
print(json.dumps(out,indent=0),flush=True)
# ---- single-test size checks: step 1, M=0, primary, both exposures; WCU (as pre-registered) vs WCR (diagnostic)
def tests(D,y,g,V):
    b,s=D.fit(y)
    gg=g[None]
    st,(t1,t3)=L.panel_stats(D,b,s,gg,np.zeros(1),V)
    est,se1,se3=st[0,0],st[0,1],st[0,2]
    Hg=D.Hinv@g; bt=b-Hg*(g@b)/(g@Hg)
    stil=s+np.einsum('ckl,l->ck',D.Hc,b-bt)
    _,(r1,r3)=L.panel_stats(D,b,stil,gg,np.zeros(1),V)
    q=lambda t:np.quantile(np.abs(t[0]),0.975)
    return [abs(est)>q(t1)*se1, abs(est)>q(t3)*se3, abs(est)>q(r1)*se1, abs(est)>q(r3)*se3,
            abs(est/se1)>2.593, abs(est/se3)>2.593]
names=['WCU-CRV1','WCU-CRV3','WCR-CRV1','WCR-CRV3','t11-CRV1','t11-CRV3']
sd_u=float(u.std())
dgps=['iid_homosk','sim_m0','sim_m1','sim_m0_persist2026']
rej={(d,ex):[] for d in dgps for ex in L.EXPOS}
t1=time.time()
for r in range(R):
    rng=np.random.default_rng([L.SEED,777,r])
    Rn,z=L.noise_panel(S,rng)
    v=L.WEBB[rng.integers(0,6,size=G)]   # unused draw kept simple
    eps=rng.standard_normal((G,12))*sd_u
    V=L.WEBB[rng.integers(0,6,size=(B,C))]
    # persistent-2026 variant: 2026 uses the industry's own 2015-25 weight (u_2026 = v_i u_2025)
    vi=Rn[:,0]/np.where(u[:,0]==0,1,u[:,0])
    Rp=Rn.copy(); Rp[:,11]=vi*u[:,-1]
    ys={'iid_homosk':S['fe12']+eps,'sim_m0':S['fe12']+Rn,'sim_m1':S['fe12']+Rn+S['sigma']*z[sec],'sim_m0_persist2026':S['fe12']+Rp}
    for d,y in ys.items():
        for ex in L.EXPOS:
            D=S['designs'][(ex,'primary')]
            g=D.gvec(S['targets'][(ex,'step1','0.0')]['g'])
            rej[(d,ex)].append(tests(D,y,g,V))
    if (r+1)%250==0: print('rep',r+1,round(time.time()-t1),flush=True)
for (d,ex),x in rej.items():
    x=np.array(x); print(d,ex,{n:round(float(x[:,i].mean()),4) for i,n in enumerate(names)},flush=True)
fam={}
for d in dgps:
    a,b_=np.array(rej[(d,'rps')]),np.array(rej[(d,'eloundou')])
    print('FAMILY step1 either-exposure',d,{n:round(float((a[:,i]|b_[:,i]).mean()),4) for i,n in enumerate(names)},flush=True)
