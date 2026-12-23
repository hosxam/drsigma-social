import sys;sys.path[:0]=['/home/claude/px/vid/strayashes','/home/claude/px']
import film as F,numpy as np,time
N=int(F.DUR*30);p=None;b=[];t0=time.time();s=[]
for i in range(N):
    q=time.time()
    try:v=F.frame(i/30)
    except Exception as e:b.append((round(i/30,2),repr(e)));continue
    s.append((time.time()-q,round(i/30,1)))
    if p is not None and (v!=p).mean()<.002:b.append((round(i/30,2),'still'))
    p=v
print(N,b[:30],len(b),'mean',np.mean([x[0] for x in s]),'max',max(s))
