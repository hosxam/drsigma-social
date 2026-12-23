import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
D='/home/claude/px/vid/stackedcoins/'
for n,m in load('hra/knee.glb'):
    if len(m.faces)>800:print(n,len(m.faces),m.bounds.round(3).tolist(),m.is_watertight)
sk=load('hra/skinm.glb')[0][1];print(sk.bounds)
o=[]
for y,p in((0,0),(90,0),(180,0),(-90,0)):
    o.append(sprite([('knee','tibia','bone','bone')],150,420,ext=.44,cen=(.16,-.64,-.05),yaw=y))
    o.append(sprite([('knee','tibia','bone','bone')],200,420,ext=.12,cen=(.155,-.79,-.05),yaw=y))
o.append(sprite([('skinm','.','skin','skin')],200,420,ext=.44,cen=(.16,-.72,0),yaw=0));o.append(sprite([('skinm','.','skin','skin')],200,420,ext=.44,cen=(.16,-.72,0),yaw=90))
show(o,D+'p.png',k=1)
