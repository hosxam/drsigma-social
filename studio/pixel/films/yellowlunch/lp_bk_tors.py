import bk_people as B
from bk_people import *
import re
src2=open('/home/claude/px/vid/yellowlunch/lp_bakeman.py').read()
LY=[('skinm','.',SKP,'skin'),('hair','.','bone','smooth')];kw=dict(w=300,h=520,ext=.75,cen=(0,.545,0),yaw=0,pitch=0)
d=sprite(LY,**kw);d['bald']=sprite(LY[:1],**kw);d=finish(d,True,HAP,IVO);[d.pop(k) for k in('bald','P','pid')];sv('torsP',d);show([d],'/home/claude/px/vid/yellowlunch/t/tors.png',k=1)
