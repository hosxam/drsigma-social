import sys;sys.path[:0]=['/home/claude/px/vid/slowriver','/home/claude/px']
import film as F,time,numpy as np
bad=0;W=[]
for t in np.arange(0,F.DUR,.1):
    a=time.time()
    try:F.frame(float(t))
    except Exception as e:print(round(t,2),repr(e)[:150]);bad+=1
    W.append((time.time()-a,round(t,1)))
print('bad',bad,'mean ms',np.mean([w[0] for w in W])*1000,sorted(W)[-5:])
