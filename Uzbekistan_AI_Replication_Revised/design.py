"""Information in coarser releases and in a single additional joint table."""
import pandas as pd
import numpy as np
from scipy.optimize import linprog
d=pd.read_csv('groups.csv').set_index('group')
d['w']=d.SEX_T/d.SEX_T.sum()
def partitions(x):
 if not x:yield [];return
 for p in partitions(x[1:]):
  yield [[x[0]]]+p
  for i in range(len(p)):yield p[:i]+[[x[0]]+p[i]]+p[i+1:]
def bound(p,s=0):
 a=b=0
 for ids in p:
  z=d.loc[ids];m=z.w.sum();e=z.w@z.E/m;u=z.w@z.U/m
  a+=m*max(0,e-u-2*s);b+=m*min(e+s,1-u+s,1)
 return a,b
rows=[]
for p in partitions(list(d.index)):
 l,h=bound(p)
 rows.append([len(p),' / '.join(''.join(map(str,j)) for j in p),l,h,h-l])
r=pd.DataFrame(rows,columns=['blocks','partition','L','H','width']).sort_values(['blocks','width'])
assert len(r)==52
r.to_csv('partitions.csv',index=False)
print(r.groupby('blocks').head(1))
w=d.w.to_numpy();e=d.E.to_numpy();u=d.U.to_numpy()
# Under weak positive association P(E and U)>=P(E)P(U).
d['upper_positive']=e*(1-u)
d['width_contribution']=w*(d.upper-d.lower)
d['narrowing_005']=w*((np.minimum(e+.05,1-u+.05))-np.maximum(0,e-u-.10))
d['narrowing_010']=w*((np.minimum(e+.1,1-u+.1))-np.maximum(0,e-u-.20))
# Cross-check positive restriction by cell-level linear programming
res=linprog(-np.kron(w,[0,1,0,0]),A_ub=-np.kron(np.eye(5),[[1,0,0,0]]),b_ub=-e*u,A_eq=np.kron(np.eye(5),[[1,1,1,1],[1,1,0,0],[1,0,1,0]]),b_eq=np.column_stack([np.ones(5),e,u]).ravel(),bounds=(0,1))
assert res.success and abs(-res.fun-w@d.upper_positive)<1e-8
print(-res.fun, d.width_contribution.sum())
print(d[['width_contribution','narrowing_005','narrowing_010']]*100)
print(d.width_contribution/d.width_contribution.sum())
d.to_csv('design.csv')
assert r.groupby('blocks').size().tolist()==[1,15,25,10,1]
assert r[r.blocks==2].width.min()>r.width.min()+1e-8
assert abs(r[r.blocks==3].width.min()-r.width.min())<1e-9
assert abs(r.width.min()-d.width_contribution.sum())<1e-9
assert all(d[col].idxmax()==5 for col in ['width_contribution','narrowing_005','narrowing_010'])
table=pd.DataFrame(dict(lower_pp=100*w*d.lower,width_pp=100*d.width_contribution,share_pct=100*d.width_contribution/d.width_contribution.sum()))
table.to_csv('information.csv')
print(table.round(3))
