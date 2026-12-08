import numpy as np
a=np.load('/home/marek/ai-labor-wt-p18b/papers/p18b_ai_use_productivity/analysis/look2_sim_2026-12-08/stats.npz')['arr']
# axes rep, mult(1,2,0), ex(rps,elo), spec(primary,companion), step, M, field(est,se1,se3,c1,c3,c1_90,c3_90)
for im,m in enumerate([1,2,0]):
  for ie,ex in enumerate(['rps','elo']):
    for st in (0,1):
      x=a[:,im,ie,0,st,0]
      est,se1,se3,c1,c3=x[:,0],x[:,1],x[:,2],x[:,3],x[:,4]
      sd=est.std()
      print(f"m{m} {ex} step{st+1}: sd(est)={sd:.4f} mean se1={se1.mean():.4f} se3={se3.mean():.4f} | rms se1={np.sqrt((se1**2).mean()):.4f} se3={np.sqrt((se3**2).mean()):.4f} | rej boot CRV1={np.mean(abs(est)>c1*se1):.3f} CRV3={np.mean(abs(est)>c3*se3):.3f} | z1.96 CRV1={np.mean(abs(est/se1)>2.24):.3f} t11(2.593) CRV1={np.mean(abs(est/se1)>2.593):.3f} CRV3={np.mean(abs(est/se3)>2.593):.3f} | med c1={np.median(c1):.2f} c3={np.median(c3):.2f} | oracle |est|/sd>2.24={np.mean(abs(est)/sd>2.24):.3f} kurt={((est/sd)**4).mean():.1f}")
