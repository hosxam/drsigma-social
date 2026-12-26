"""bust and head of the man (50), plus his upper arm with a short sleeve"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
src=open('/home/claude/px/vid/hiddenbump/bakeman.py').read().split('MEN=dict(')[0].replace('/home/claude/px/vid/hiddenbump/a/','/home/claude/px/vid/onefilter/a/');exec(src)
SK=hx('260e0c 44201a 663626 885036 a86c48 c2865e d8a27a e8bc96 f4d4b4 fcead4 fffaf0');HA=hx('0c0a0e 16131a 221e28 322d38 454049 5a555e 726c74 8e888e aca6aa cac6c8 eceaea')
SHR=hx('081222 0e1d36 16304e 204468 2e5a82 40729a 588cb0 78a6c4 a0c2d6 cadde8 f2f8fa')
LY=[('skinm','.',SK,'skin'),('hair','.','bone','smooth')]
for n,kw in(('bust',dict(w=380,h=600,ext=600/1100,cen=(0,.68,0.),yaw=0,pitch=0)),('head',dict(w=420,h=520,ext=520/1350,cen=(0,.80,0.),yaw=0,pitch=0))):
    d=sprite(LY,**kw);d['bald']=sprite(LY[:1],**kw);d=finish(d,True,HA,SHR);[d.pop(k) for k in('bald','P','pid')];sv(n+'R',d)
