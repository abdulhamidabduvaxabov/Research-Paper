import pandas as pd,numpy as np
from scipy.optimize import linprog
z=pd.read_csv('rates.csv')
z['v']=z.height_pt/z.full_scale_pt
raw=z.pivot(index='group',columns='series',values='v').loc[1:5]
a=pd.read_csv('ilo.csv');a=a[(a.sex=='SEX_T')&(a.source=='XA:2176')&a.classif1.isin(['OCU_ISCO08_'+str(k) for k in range(1,6)])]
def solve(w,e,u,s):
 # Four cells per group in order EU, E only, U only, neither
 C=np.kron(w,[0,1,0,0]); M=np.kron(np.eye(len(w)),[[1,1,0,0],[1,0,1,0]])
 y=np.column_stack([e,u]).ravel()
 def lp(sign):
  r=linprog(sign*C,A_ub=np.vstack([M,-M]),b_ub=np.r_[y+s,s-y],A_eq=np.kron(np.eye(len(w)),np.ones(4)),b_eq=np.ones(len(w)),bounds=(0,1))
  assert r.success
  return sign*r.fun
 return lp(1),lp(-1)
out=[]
for row in pd.read_csv('scenarios.csv').itertuples():
 n=a[a.time==row.year].sort_values('classif1').obs_value.to_numpy()
 w=n/n.sum()
 e,u=raw.round(3).values.T
 L,H=solve(w,e,u,row.shift)
 assert np.allclose([L,H],[row.L,row.H],rtol=0,atol=1e-8)
 out.append([row.year,row.shift,L,H])
pd.DataFrame(out,columns=['year','shift','LP_min','LP_max']).to_csv('audit.csv',index=False)
for r in [raw.round(3),raw]:
 e,u=r.values.T
 lo,hi=solve(w,e,u,0);l,h=solve(np.ones(1),[w@e],[w@u],0)
 print('grouped, pooled, gain, width reduction, contributions',lo,hi,l,h,lo-l,1-(hi-lo)/(h-l),w*(e-u))
for g in range(5):
 v=w.copy();v[g]=0;v/=v.sum()
 print('omit',g+1,solve(v,*raw.round(3).values.T,0))
