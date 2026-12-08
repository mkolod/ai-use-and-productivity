"""Triage diagnostics 2: review items 1,4,5,6,8 (not part of the pre-registered pipeline)."""
import sys, json, time
import numpy as np
A='/home/marek/ai-labor-wt-p18b/papers/p18b_ai_use_productivity/analysis'
sys.path.insert(0,A)
import p18b_look2_sim as L
import p18b_followups as F
R=int(sys.argv[1]); B=int(sys.argv[2]); RG=int(sys.argv[3])
t0=time.time(); S=L.setup(); print('setup',round(time.time()-t0),flush=True)
G,C,sec,wi=len(S['wi']),S['C'],S['sec'],S['wi']
arr=np.load(A+'/look2_sim_2026-12-08/stats.npz')['arr']
out={'cats':S['cats'],'sec10_codes':[c for c,s in zip(S['codes'],S['sec']) if s==10],'sec10_w_share':float(S['wi'][S['sec']==10].sum()/S['wi'].sum())}
# ---- item 8: cross-sectional shortcut
rng=np.random.default_rng(3); Rn,z=L.noise_panel(S,rng); y=S['fe12']+Rn+S['sigma']*z[sec]
for ex in L.EXPOS:
    D=S['designs'][(ex,'primary')]; ge=S['targets'][(ex,'step1','0.0')]['g']
    b,_=D.fit(y); th=D.gvec(ge)@b
    gt=np.zeros(12); gt[[L.YEARS.index(k) for k in L.EK]]=ge
    Yt=(y-y[:,[L.YEARS.index(L.REF)]])@gt
    X=np.c_[np.ones(G),S['expo'][ex]]; W=wi
    bc=np.linalg.solve(X.T@(W[:,None]*X),X.T@(W*Yt))
    out[f'item8_{ex}_panel_minus_crosssection']=float(th-bc[1])
# ---- item 1: noiseless truth, own-path (pre-registered) and joint DGP
C_=L.configs(S); out['item1']={}
for cn,cfg in C_.items():
    for joint in (False,True):
        d=L.path_shift(S,cfg,joint)
        tr=np.array([[[cfg['truth'][ex]['step1']]*2,[cfg['truth'][ex]['step2']]*2] for ex in L.EXPOS])
        if cfg['curvature']: continue
        out['item1'][f'{cn}|joint={joint}']=dict(maxabs_primary=float(np.abs(d[:,0]-tr).max()),maxabs_companion=float(np.abs(d[:,1]-tr).max()))
# weighted correlation of exposures
e1,e2=S['expo']['rps'],S['expo']['eloundou']; m1,m2=np.average(e1,weights=wi),np.average(e2,weights=wi)
out['wcorr']=float(np.average((e1-m1)*(e2-m2),weights=wi)/np.sqrt(np.average((e1-m1)**2,weights=wi)*np.average((e2-m2)**2,weights=wi)))
# ---- item 5: paths attaining the worst-case bias at 0.5 Mbar, both signs, per target; evaluated on stored noise stats
sd=F.SD(np.zeros(len(L.EK)),np.eye(len(L.EK)),L.YEARS,L.REF,[2025,2026])
out['item5']={}
for ex in L.EXPOS:
    for st in L.STEPS:
        t=S['targets'][(ex,st,'0.5')]; g=t['g']
        for sgn in (1,-1):
            delta=sd.P@(sgn*t['M']*np.sign(sd.P.T@g))
            cfg=dict(curvature=True,truth={e:{'step1':0.0,'step2':0.0} for e in L.EXPOS},
                     beta={e:(delta if e==ex else np.zeros(len(L.EK))) for e in L.EXPOS})
            d=L.path_shift(S,cfg,False)
            res=dict(bias_attained=float(g@delta),bias_bound=t['bias'],sec_diff_max=float(np.abs(np.diff(np.r_[delta[:7],0,delta[7:]],2)).max()),M=t['M'])
            for im,mult in ((0,1),(1,2)):
                for stud in (1,3):
                    o=L.evaluate_one(arr[:,im],d,cfg,stud)
                    res[f'm{mult}|CRV{stud}']=dict(ex_false_robust=float(o[ex]['false_any'].mean()),fam=float(o['fam_false_label'].mean()))
            out['item5'][f'{ex}|{st}|sign{sgn:+d}']=res
print(json.dumps(out,indent=0),flush=True)
# ---- item 4: endpoint vs grid max of the bias-aware cv (M = 0.5 targets)
grid_gap=[]
for r in range(RG):
    rng=np.random.default_rng([L.SEED,555,r]); Rn,z=L.noise_panel(S,rng); V=L.WEBB[rng.integers(0,6,size=(B,C))]
    y=S['fe12']+Rn+S['sigma']*z[sec]
    for ex in L.EXPOS:
        gs,bs=L.target_matrix(S,ex); D=S['designs'][(ex,'primary')]; b,s=D.fit(y)
        st_,(t1,t3)=L.panel_stats(D,b,s,np.array([D.gvec(g) for g in gs]),bs,V)
        for j in range(len(bs)):
            for tt,se,c in ((t1,st_[j,1],st_[j,3]),(t3,st_[j,2],st_[j,4])):
                rr=bs[j]/se
                cg=max(np.quantile(np.abs(tt[j]+q),0.975) for q in np.linspace(-rr,rr,81))
                grid_gap.append(cg/c-1)
gg=np.array(grid_gap); print('item4 grid/endpoint-1: max',gg.max(),'share>1e-9',(gg>1e-9).mean(),'n',gg.size,flush=True)
# ---- item 6: full rule under the global null with AR(1) sector x year shocks (stationary sd = sigma)
cfg=C_['global_null']; d0=L.path_shift(S,cfg,False)
RHOS=((0.0,0),(0.5,0),(0.8,0),(0.8,1)); MU=(1.0,2.0)
st=np.zeros((R,len(RHOS),len(MU),2,2,2,2,len(L.FIELDS)))
t1=time.time()
for r in range(R):
    rng=np.random.default_rng([L.SEED,r]); Rn,z=L.noise_panel(S,rng); V=L.WEBB[rng.integers(0,6,size=(B,C))]
    vi=Rn[:,0]/np.where(S['u_arch'][:,0]==0,1,S['u_arch'][:,0]); Rp=Rn.copy(); Rp[:,11]=vi*S['u_arch'][:,-1]
    for ir,(rho,pers) in enumerate(RHOS):
        RR=Rp if pers else Rn
        za=z.copy()
        for k in range(1,12): za[:,k]=rho*za[:,k-1]+np.sqrt(1-rho**2)*z[:,k]
        for im,mult in enumerate(MU):
            y=S['fe12']+RR+mult*S['sigma']*za[sec]
            for ie,ex in enumerate(L.EXPOS):
                gs,bs=L.target_matrix(S,ex)
                for isp,sp in enumerate(L.SPECS):
                    D=S['designs'][(ex,sp)]; yy=y if sp=='primary' else y[~S['prod']]
                    b,s=D.fit(yy); a_,_=L.panel_stats(D,b,s,np.array([D.gvec(g) for g in gs]),bs,V)
                    st[r,ir,im,ie,isp]=a_.reshape(2,2,len(L.FIELDS))
    if (r+1)%100==0: print('rep',r+1,round(time.time()-t1),flush=True)
np.save(sys.argv[4],st)
for ir,rho in enumerate(RHOS):
    for im,mult in enumerate(MU):
        row={}
        for stud in (1,3):
            o=L.evaluate_one(st[:,ir,im],d0,cfg,stud)
            row[f'CRV{stud}']=dict(fam=round(float(o['fam_false_label'].mean()),4),rps1=round(float(o['rps']['false1'].mean()),4),elo1=round(float(o['eloundou']['false1'].mean()),4))
        sdv={ex:round(float(st[:,ir,im,ie,0,0,0,0].std()),4) for ie,ex in enumerate(L.EXPOS)}
        print('item6 rho',rho,'mult',mult,row,'sd step1 M0',sdv,flush=True)
