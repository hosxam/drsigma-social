import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
D='/home/claude/px/vid/stillpond/t/'
H2='/home/claude/px/mesh/h2.glb';BV='/home/claude/px/mesh/bv.glb'
for n,m in load(H2):print(n,m.bounds.round(3).tolist(),m.is_watertight,len(m.split(only_watertight=False)))
R=[]
for y,p in((0,0),(-45,10),(-90,0),(180,0),(0,80),(40,10)):
    d=sprite([(H2,'left_cardiac_atrium','vein','smooth'),(H2,'left_ventricle|septum','inflamed','smooth'),(H2,'mitral','bone','smooth')],cen=(.02,.485,.03),ext=.13,w=270,h=300,yaw=y,pitch=p,aon=10,aol=.02);R.append(d)
    d=sprite([(H2,'left_cardiac_atrium','vein','smooth')],cen=(.02,.485,.03),ext=.13,w=270,h=300,yaw=y,pitch=p,aon=10,aol=.02);R.append(d)
show(R[::2],D+'la1.png',k=1);show(R[1::2],D+'la2.png',k=1)
