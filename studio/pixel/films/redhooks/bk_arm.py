"""both arms held out: one sinks"""
import sys;sys.argv=['x'];sys.path.insert(0,'/home/claude/px/vid/redhooks')
from bk_home import *
C=camera(0,4,235,(0,.42,0));o=[]
for a in(0.,.5,1.):
    P=dict(root=(0,-.02,0),rroot=(0,16,0),neck=(4,-10,2*a),shR=(-20,0,-62),shL=(-20+16*a,0,62-44*a),elL=(-8,0,0),elR=(-8,0,0))
    r=go_(body(P),C,1.,-.9,.15);o.append((r['im'],r['m']))
pickle.dump(o,open(Q_+'a/arm.pkl','wb'));cv2.imwrite(Q_+'t/arm.png',np.concatenate([x[0] for x in o],1)[...,::-1])
