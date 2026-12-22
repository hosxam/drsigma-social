
from body import *
import time
BEL=dict(shL=(20.8,0,0.0),elL=(-88.9,-67.6,0),shR=(22.2,0,3.7),elR=(-97.8,67.8,0))
LEG=dict(hipL=(-86,0,-2),hipR=(-86,0,2),knL=(84,0,0),knR=(84,0,0))
SIT=dict(BEL,**LEG,waist=(8,0,0),neck=(8,0,0))
FOLD=dict(BEL,**LEG,waist=(44,0,0),neck=(6,0,8))
STD=dict(shL=(4,0,-13),shR=(4,0,13),elL=(-14,0,0),elR=(-14,0,0))
k=dict(cen=(0,.12,.15),ext=1.75,w=300,h=420,pitch=8,aol=.1,aon=8)
o=[]
for p,y in((SIT,30),(FOLD,30),(SIT,-60),(STD,20)):
    t=time.time();o.append(face(sprite(CLOTH,yaw=y,deform=poser(p),**k),p));print(time.time()-t)
show(o,'/tmp/tl.png',k=1)
