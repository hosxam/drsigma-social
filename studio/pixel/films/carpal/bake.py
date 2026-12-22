import sys;sys.path.insert(0,'/home/claude/px/vid/carpal')
from handrig import *
import time
sl=lambda o:{k:v for k,v in o.items() if k not in('line',)}
t=time.time();o={};q=sys.argv[1:] or ['shake','wig','thenar','side']
S0=dict(ext=3.1,w=300,h=520);c=wr+u*.45
if 'shake' in q:o['shake']=[sl(shot(Rv(u,n),c,3.1,300,520,20,dev=d,flex=6*np.cos(i*1.3)*0,spr={f:v-d*.16 for f,v in SPR.items()})) for i,d in enumerate(np.linspace(-20,20,13))]
if 'wig' in q:o['wig']=[sl(shot(Rv(u,n),c,3.1,300,520,20,curl={**CURL,5:(14+26*k,20+22*k,10+14*k)})) for k in(.25,.5,.75,1.)]
if 'thenar' in q:o['thenar']=[sl(shot(Rv(u,n),wr+u*.42+lat*.16,2.05,300,520,20,thenar=k)) for k in np.linspace(0,.42,7)]
if 'side' in q:o['side']=[sl(shot(Rv(-n,lat),wr+u*.41+n*1.075,4.3,300,520,20,flex=f)) for f in np.linspace(0,62,9)]
for k,v in o.items():pickle.dump(v,open(OUT+k+'.pkl','wb'));print(k,time.time()-t,flush=True)
cv2.imwrite('/tmp/cp/a.png',cv2.resize(np.concatenate([view(A) for v in o.values() for A in(v[0],v[-1])],1)[...,::-1],None,fx=1,fy=1,interpolation=0))
