import sys,time;sys.path.insert(0,'/home/claude/px/vid/fullbox');sys.argv=['x']
import film as F,numpy as np
T=np.arange(0,F.DUR,1/30);t0=time.time();p=None;run=0;bad=[]
for i in range(0,len(T),2):
    v=F.frame(T[i]).astype(int)
    if p is not None:
        d=(np.abs(v-p).sum(-1)>0).mean();run=run+1 if d<.004 else 0
        if run>=5:bad.append(round(T[i],2))
    p=v
print('ms/frame',(time.time()-t0)/(len(T)/2)*1000,'still',bad)
