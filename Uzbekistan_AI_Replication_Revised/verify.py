"""Independent numeric check of 2025 results via linear programming."""
import numpy as np, pandas as pd
from scipy.optimize import linprog
g=pd.read_csv('groups.csv')
w=g.SEX_T.to_numpy()/g.SEX_T.sum()
# cell order: both, E only, U only, neither; unconstrained association.
A=np.kron(np.eye(5),[[1,1,1,1],[1,1,0,0],[1,0,1,0]])
b=np.column_stack([np.ones(5),g.E,g.U]).ravel()
c=np.kron(w,[0,1,0,0])
for sign,target in [(1,.16302132028209176),(-1,.3793427245751281)]:
 result=linprog(sign*c,A_eq=A,b_eq=b,bounds=(0,1),method='highs')
 assert result.success and abs(sign*result.fun-target)<1e-9
 print('LP bound',sign*result.fun)
