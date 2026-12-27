import pandas as pd
data=pd.read_csv('ilo.csv')
x=data.query("ref_area=='UZB' and source=='XA:2176' and indicator=='EMP_2EMP_SEX_OCU_NB'").copy()
x=x[x.classif1.str.startswith('OCU_ISCO08_')]
x['group']=x.classif1.str.split('_').str[-1]
r=pd.read_csv('rates.csv').pivot(index='group',columns='series',values='percent').loc[1:5]/100
assert r.shape==(5,2) and r.notna().all().all()
results=[]
for year in [2015,2020,2024,2025]:
 a=x[x.time==year].pivot(index='group',columns='sex',values='obs_value')
 assert (a.drop('TOTAL').sum()-a.loc['TOTAL']).abs().max()<.02
 d=a.loc[list('12345')].copy(); d.index=d.index.astype(int)
 d=d.join(r); n=d.SEX_T; N=n.sum()
 d['lower']=(d.E-d.U).clip(lower=0)
 d['upper']=d.E.clip(upper=1-d.U)
 d['L_k']=n*d.lower;d['H_k']=n*d.upper
 for tag,v in [('min',d.lower),('max',d.upper)]:
  cells=[d.E-v,v,d.U-d.E+v,1-d.U-v]
  assert all(q.min()>-1e-10 for q in cells)
  for label,q in zip(['both','E_only','U_only','neither'],cells):d[tag+'_'+label]=q
 if year==2025:
  d.to_csv('groups.csv');print(d.iloc[:,:9].round(4))
  print('national',a.loc['TOTAL','SEX_T'],N,(n*d.E).sum(),(n*d.U).sum())
 for s in [0,.005,.05,.1,.2,.275,.276]:
  e=(d.E-s).clip(lower=0);u=(d.U+s).clip(upper=1)
  low=(n*(e-u).clip(lower=0)).sum()
  high=(n*(d.E+s).clip(upper=(1-(d.U-s).clip(lower=0)))).sum()
  results.append([year,s,N,N/a.loc['TOTAL','SEX_T'],(n*e).sum()/N,(n*u).sum()/N,max(0,(n*(e-u)).sum()),low,high,low/N,high/N])
out=pd.DataFrame(results,columns='year shift N_k coverage E_low U_high pooled_L_k L_k H_k L H'.split())
out.to_csv('scenarios.csv',index=False);print(out.query('year==2025 or shift==0').round(4).to_string(index=False))
# Robustness of the top within-group rate. Adverse perturbations in both groups.
z=[]
for g in [1,2,3,5]:
 def gap(s):
  return max(0,d.E[4]-d.U[4]-2*s)-min(1,d.E[g]+s,1-d.U[g]+s)
 lo,hi=0,1
 for _ in range(65):
  mid=(lo+hi)/2
  if gap(mid)>0:lo=mid
  else:hi=mid
 z.append([g,gap(0),hi])
pd.DataFrame(z,columns=['rival','baseline_separation','shift_to_tie']).to_csv('ranking.csv',index=False)
print(z)
# Extreme missing-group scenarios. Other groups are entirely unrestricted.
T=a.loc['TOTAL','SEX_T']
print('unrestricted extension',d.L_k.sum()/T,(d.H_k.sum()+T-N)/T)
print('pooled vs stratified',out.iloc[21].pooled_L_k/N, d.L_k.sum()/N,(n*d.E).sum()/N,d.H_k.sum()/N)
