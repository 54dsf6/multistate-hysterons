import itertools,json,pathlib,gzip
from fractions import Fraction as F
ROOT=pathlib.Path(__file__).parent/'audit4'
def up(x,s):
 r=x[:3];f=x[3:6];c=x[6:9];U0=x[9];C=((0,c[0],c[1]),(c[0],0,c[2]),(c[1],c[2],0))
 def thresholds(s):
  u=[];d=[]
  for i in range(3):
   z=sum(C[i][j]*s[j] for j in range(3))
   if s[i]<1:u.append(((-r[i] if s[i]==-1 else f[i])-z,i))
   if s[i]>-1:d.append(((r[i] if s[i]==1 else -f[i])-z,i))
  return sorted(u),sorted(d,reverse=True)
 def stable(s,U):
  a,b=thresholds(s);return (not a or a[0][0]>U) and (not b or b[0][0]<U)
 cur=-U0
 if not stable(s,cur):return None
 while True:
  a,_=thresholds(s)
  if not a or a[0][0]>U0:return tuple(-v for v in s) if stable(s,U0) else None
  v,i=a[0]
  if v<=cur or v>=U0 or (len(a)>1 and a[1][0]==v):return None
  ns=list(s);ns[i]+=1;s=tuple(ns);cur=v
  if not stable(s,cur):return None
for name in ['n3_superelastic_b0_symmetric_t5_robust.json','n3_ferroelastic_b0_symmetric_t3_robust.json']:
 w=json.loads((ROOT/'witnesses'/name).read_text());c=w['C'];x=w['r']+w['f']+[c[0][1],c[0][2],c[1][2],w['U_max']];s=tuple(w['initial_state']);p=[s];t=up(x,s)
 while t not in p and t is not None:p.append(t);t=up(x,t)
 print(name,'Q',p,'returns',t);assert t==s and len(p)==w['expected_period']
# Probe global open-path claim using existing integer primal witnesses (no new LP). Stop if counterexample found.
states=list(itertools.product((-1,0,1),repeat=3));best=0;seen=set();tested=0
with gzip.open(ROOT/'certificates/t3_full/t3_full_certificates.jsonl.gz','rt') as f:
 for line in f:
  rec=json.loads(line)
  if rec['status']!='sat':continue
  x=tuple(rec['x_int'])
  if x in seen:continue
  seen.add(x);tested+=1
  edges={s:up(x,s) for s in states}
  for s in states:
   if edges[s] is None:continue
   path=[s];t=edges[s]
   while t is not None and t not in path:
    path.append(t);t=edges[t]
   if len(path)>best:best=len(path); print('open path best',best,'params',x,'states',path,flush=True)
   if best>7:break
  if best>7:break
print('tested unique primal vectors',tested,'best',best)
