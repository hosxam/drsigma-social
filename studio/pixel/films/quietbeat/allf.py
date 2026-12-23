import sys;sys.path[:0]=['/home/claude/px/vid/quietbeat','/home/claude/px']
import film as F,numpy as np,traceback
N=int(F.DUR*30);p=None;st=0;b=[]
for i in range(N):
    try:v=F.frame(i/30)
    except Exception as e:b.append((i/30,repr(e)));continue
    if p is not None and (v!=p).mean()<.002:b.append((round(i/30,2),'still'))
    p=v
print(N,b[:40],len(b))
