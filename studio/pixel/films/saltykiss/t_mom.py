import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import time
t=time.time();o=[]
HJ=hx('1a0a24 32143c 4e2256 6c3470 8a4c88 a868a0 c48ab8 dcaed0 eed0e6 faeaf6 ffffff')
for yaw,pit,rol in((80,0,-40),(62,8,-40),(90,0,-55)):
    d=sprite([('skinf','.','skin','skin'),('hijab','.',HJ,'x')],300,400,ext=.42,cen=(-.004,.70,-.02),yaw=yaw,pitch=pit,roll=rol,aon=6);o.append(d);print(time.time()-t)
show(o,'/tmp/sk/mom.png',(120,130,150),2)
