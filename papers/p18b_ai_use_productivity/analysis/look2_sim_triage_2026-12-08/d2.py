import numpy as np
a=np.load('/home/marek/ai-labor-wt-p18b/papers/p18b_ai_use_productivity/analysis/look2_sim_2026-12-08/stats.npz')['arr']
for im,m in [(2,0),(0,1)]:
  for ie,ex in enumerate(['rps','elo']):
    x=a[:,im,ie,0,0,0]; est,se1,se3,c1,c3=x[:,:5].T
    t3=est/se3; t1=est/se1
    print(f"m{m} {ex}: mean est/sd={est.mean()/est.std():+.3f} sd(t1)={t1.std():.2f} sd(t3)={t3.std():.2f} q97.5|t3|={np.quantile(abs(t3),.975):.2f} q|t1|={np.quantile(abs(t1),.975):.2f} | c3 q05/50/95={np.quantile(c3,[.05,.5,.95]).round(2)} c1={np.quantile(c1,[.05,.5,.95]).round(2)} | cv(se3)={se3.std()/se3.mean():.2f} corr(|est|,se3)={np.corrcoef(abs(est),se3)[0,1]:.2f} | rej3 by c3 tercile={[round(np.mean((abs(t3)>c3)[(c3>=lo)&(c3<=hi)]),3) for lo,hi in zip(np.quantile(c3,[0,1/3,2/3]),np.quantile(c3,[1/3,2/3,1]))]}")
# M=0 bias check and familywise breakdown at m0
for im,m in [(2,0),(0,1),(1,2)]:
  for stud in (1,3):
    i=3 if stud==1 else 4; j=1 if stud==1 else 2
    r=np.abs(a[:,im,:,0,0,0,0])>a[:,im,:,0,0,0,i]*a[:,im,:,0,0,0,j]  # (R,ex) step1 M0 rejection
    print(f"m{m} CRV{stud}: step1 rej rps={r[:,0].mean():.3f} elo={r[:,1].mean():.3f} either={(r[:,0]|r[:,1]).mean():.3f} both={(r[:,0]&r[:,1]).mean():.3f} corr={np.corrcoef(r.T)[0,1]:.2f}")
