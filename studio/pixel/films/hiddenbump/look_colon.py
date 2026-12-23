import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
HERE='/home/claude/px/vid/hiddenbump/'
print(names('colon'),names('sbowel'))
for n,m in __import__('organ')._load('colon'):print(n,np.round(m.vertices.min(0),3),np.round(m.vertices.max(0),3))
d=sprite([('colon','.','colon','haustra')],w=300,h=520,ext=.40,cen=(.005,.165,.03),yaw=-4,pitch=2,aon=14)
e=sprite([('colon','.','colon','haustra')],w=300,h=520,ext=.40,cen=(.005,.165,.03),yaw=-40,pitch=-10,aon=14)
show([d,e],HERE+'t/c.png',k=1)
