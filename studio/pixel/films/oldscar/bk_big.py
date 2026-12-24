import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
d=sprite([('sbowel','jejunum|ileum','gut','tube')],300,520,ext=.31,cen=(.030,.232,.06),yaw=-10,pitch=8,aon=24,aol=.03);pickle.dump(dict(im=d['im'],m=d['m']),open('/home/claude/px/vid/oldscar/a/big.pkl','wb'))
