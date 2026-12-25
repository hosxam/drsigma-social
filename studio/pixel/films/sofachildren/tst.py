import sys;sys.path.insert(0,'/home/claude/px/vid/sofachildren')
from set import *
r=bake_room(RC,aon=8);b=r['im'].copy()
for i in range(3):b=paste(b,sprite_(kidshot(i,RC),RC))
o=[]
for e in(0.,1.):
    P,c=offer(e);d=rg(P,RC,extra=plate(c));q=b.copy();o.append(paste(q,sprite_(d,RC)))
cv2.imwrite(ME+'t/h.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=2,fy=2,interpolation=0))
