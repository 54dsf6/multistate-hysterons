"""Independent scalar/basis evaluation of every monotone half-path in both models."""
import importlib.util,itertools, pathlib
P=pathlib.Path(__file__).parent/'audit4'/'scripts'/'verify_certificates.py'
spec=importlib.util.spec_from_file_location('replay',P); m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
def paths(s,dir):
    ranges=[range(2-dir*v) for v in s] # counts 0 .. 1-dir*v
    for counts in itertools.product(*ranges):
        for order in set(itertools.permutations(tuple(i for i,n in enumerate(counts) for _ in range(n)))):
            states=[s]
            for i in order:
                a=list(states[-1]);a[i]+=dir;states.append(tuple(a))
            yield states,list(order)
def scalar_rows(x,states,moves,dir,model):
    n=len(states[0]);
    if model==3:
        r=x[:3]; f=x[3:6]; c=x[6:9]; C=((0,c[0],c[1]),(c[0],0,c[2]),(c[1],c[2],0)); low=-x[9];high=x[9]
        A=[(-r[i],f[i]) for i in range(n)];D=[(-f[i],r[i]) for i in range(n)]
    else:
        A=[(x[1],x[3]),(x[5],x[7])]; D=[(x[0],x[2]),(x[4],x[6])]; C=((0,x[8]),(x[9],0));low=x[10];high=x[11]
    def shift(s,i):return sum(C[i][j]*s[j] for j in range(n))
    def th(s,i,di):return (A[i][s[i]+1] if di==1 else D[i][s[i]])-shift(s,i)
    def stab(s,U):
        return [di*(th(s,i,di)-U) for i in range(n) for di in (1,-1) if -1<=s[i]+di<=1]
    prev,end=(low,high) if dir==1 else (high,low)
    out=stab(states[0],prev)
    for s,t,i in zip(states,states[1:],moves):
        event=th(s,i,dir)
        out += [dir*(event-prev),dir*(end-event)]
        out += [dir*(th(s,j,dir)-event) for j in range(n) if j!=i and -1<=s[j]+dir<=1]
        out += stab(t,event);prev=event
    out+=stab(states[-1],end)
    return out
for model,n,nvar in [(3,3,10),(2,2,12)]:
    count=0
    for s in itertools.product((-1,0,1),repeat=n):
        for direction in ([1] if model==3 else [1,-1]):
            ourpaths=list(paths(s,direction));oldpaths=m.gen_up3(s) if model==3 else m.n2_gen_paths(s,direction)
            assert {tuple(mv) for st,mv in ourpaths}=={tuple(mv) for st,mv in oldpaths}
            for st,mv in ourpaths:
                cols=[scalar_rows([int(i==j) for i in range(nvar)],st,mv,direction,model) for j in range(nvar)]
                rows=set(zip(*cols))
                expected=m.b0_sweep_rows_set(st,mv) if model==3 else m.n2_sweep_rows_set(st,mv,direction)
                assert rows==expected,(model,st,mv)
                count+=1
    print('PASS model',model,'all half-paths independently cross-checked:',count)
# Q1/2 exact positive witnesses, no events on any sweep.
for s,x in [((0,0,0),[1,1,1,3,3,3,0,0,0,1]),((1,-1,0),[1,1,1,3,3,3,-4,0,0,1])]:
    t=tuple(-a for a in s)
    vals=scalar_rows(x,[s],[],1,3)+scalar_rows(x,[t],[],1,3)
    assert min(vals)>0
    print('PASS Q period',1 if s==t else 2,'state',s,'x',x,'min endpoint margin',min(vals))
