import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ
H2='/home/claude/px/mesh/h2.glb';BV='/home/claude/px/mesh/bv.glb'
for f in('/home/claude/px/mesh/h1.glb',H2,'/home/claude/px/mesh/h3.glb'):
    for n,m in organ._load(f):
        if 'aortic_valve' in n or 'mitral' in n or 'left_vent' in n:
            print(f[-6:],n,len(m.faces),m.is_watertight,len(m.split(only_watertight=False)),np.round(m.bounds,4).tolist(),np.round(m.vertices.mean(0),4))
for n,m in organ._load(BV):
    if 'ascending_aorta' in n or 'aortic_arch' in n:print(n,len(m.faces),m.is_watertight,np.round(m.bounds,4).tolist())
av=[m for n,m in organ._load(H2) if 'aortic_valve' in n][0]
c=av.vertices.mean(0);u,s,vt=np.linalg.svd(av.vertices-c,full_matrices=False);print('pca',vt.round(3),s.round(3))
lo=[]
for yaw,pit in((0,0),(0,90),(0,60),(-30,45),(40,45),(0,-50)):
    lo.append(sprite([(H2,'aortic_valve','cart','smooth')],270,270,ext=.04,cen=c,yaw=yaw,pitch=pit))
show(lo,'/home/claude/px/vid/thumbhose/tmp/av.png',k=1.4 and 2)
