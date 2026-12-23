from rig import *
import os
if not os.path.exists(AA+'rig.pkl'):dump('rig',rig())
R=load_('rig')
MC=camera(-6,8,372,(.06,.02,-.2));o=[]
for n,b,f in(('F',0.,dict(jaw=.35,cry=.12,lid=-.1)),('F',1.,dict(jaw=.35,cry=.12,lid=-.1)),('G',.3,dict(jaw=.12,lid=1.)),('U',.4,dict(jaw=.3,lid=-.1,sm=.6))):
    g,m=R[n];d=render(mom(m)+boy(g,b,**f),MC,aon=8);d=mface(d);d=paintb(d,**f)
    if f['jaw']>.2:d=mouthin(d,f['jaw'])
    a=d['im'];a[~d['m']]=(208,160,60);o.append(a)
print(time.time()-t0);cv2.imwrite(AA+'../ref/t1.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.5,fy=1.5,interpolation=0))
