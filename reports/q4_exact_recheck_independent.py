from fractions import Fraction as F
from itertools import product
from collections import Counter
from functools import lru_cache
import numpy as np
from scipy.optimize import linprog
import types,sys,runpy,time
from pathlib import Path
counts=Counter()
@lru_cache(None)
def exact(rows):
    counts['unique']+=1
    A=np.array(rows,dtype=int); m,n=A.shape
    z=linprog(np.zeros(n),A_ub=-A,b_ub=-np.ones(m),bounds=[(None,None)]*n,method='highs')
    if z.status==0:
        x=[F(float(v)).limit_denominator(1000000) for v in z.x]
        assert all(sum(int(a)*v for a,v in zip(r,x))>0 for r in rows)
        counts['sat_exact']+=1;return True,z.x,None
    assert z.status==2,z.message
    y=linprog(np.zeros(m),A_eq=np.vstack([A.T,np.ones(m)]),b_eq=np.r_[np.zeros(n),1],bounds=(0,None),method='highs')
    assert y.status==0,y.message
    ys=[(j,F(float(v)).limit_denominator(1000000)) for j,v in enumerate(y.x) if v>1e-9]
    assert all(v>=0 for j,v in ys) and sum(v for j,v in ys)==1
    assert all(sum(int(A[j,i])*v for j,v in ys)==0 for i in range(n))
    counts['unsat_exact']+=1;return False,None,None

def lp(A):return exact(tuple(sorted(tuple(map(int,r)) for r in A)))
# Use submitted path enumerator, with independent certified LP backend. Never execute its main or write witnesses to original path.
a=types.ModuleType('solve_n2_avalanche_free');a.lp_feasible=lp;sys.modules[a.__name__]=a
b=types.ModuleType('verify_witness');b.verify_3state=None;sys.modules[b.__name__]=b
m=runpy.run_path(str(Path(__file__).with_name('solve_b0_all_Q4.py')))
base=m['b0_base_set'](); st=list(product((-1,0,1),repeat=3)); adj={s:set() for s in st}; edges={}; stats=Counter()
for s in st:
 for seq,moves in m['gen_up3'](s):
  t=tuple(-x for x in seq[-1]);
  if t==s:continue
  stats['raw_paths']+=1
  rs=m['sweep_rows_set'](seq,moves)
  if m['lp_check_set'](base|rs)[0]:
   edges.setdefault((s,t),[]).append((rs,(seq,moves)));adj[s].add(t);stats['feasible_paths']+=1
print('EDGE',len(edges),dict(stats),dict(counts),flush=True)
raw=set();can=set()
for s in st:
 for t in adj[s]:
  for u in adj[t]-{s,t}:
   for v in adj[u]-{s,t,u}:
    if s in adj[v]:
     cy=(s,t,u,v);raw.add(min(cy[i:]+cy[:i] for i in range(4)));can.add(m['canon_cycle4_NO_Z2'](cy))
print('CYCLES',len(raw),len(can),flush=True)
m['init_worker'](base,edges)
r=m['worker_check_cycles'](sorted(can));print('RESULT',r[:3],len(r[3]),dict(counts),exact.cache_info(),flush=True)
