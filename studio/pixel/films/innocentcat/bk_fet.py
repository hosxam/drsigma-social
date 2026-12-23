import sys;sys.path.insert(0,'/home/claude/px/vid/innocentcat')
from r3 import *
import fetl
o=dict(head=fetl.young(SC=98.,ox=128,oy=352,cord=False,rz=-90)[0],small=[fetl.young(k=.5+.5*math.sin(i*math.pi/3),j=.5+.5*math.sin(i*math.pi/3+1),SC=36.,ox=150,oy=262)[0] for i in range(6)])
pickle.dump(o,open(AD+'fet.pkl','wb'));show([o['head'],o['small'][0]],D+'t/fet.png',k=1.3)
