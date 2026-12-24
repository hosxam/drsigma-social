import sys;sys.path.insert(0,'/home/claude/px/vid/carpetfire')
from bk_ward import *
D0=dr(PR);out=pickle.load(open(AA+'ward.pkl','rb'));out['b']=[go(PR,CW,dict(o=1.,brow=.4),D0,11,'B')];PB=dict(PR,neck=(6,-34,2));CB=camera(38,12,360,(-.02,.42,-.52));out['bm']=[go(PB,CB,dict(o=e,brow=.4),None,11,'B') for e in(1.,.1)];pickle.dump(out,open(AA+'ward.pkl','wb'))
