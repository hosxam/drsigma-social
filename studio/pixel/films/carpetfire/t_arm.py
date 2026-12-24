import sys;sys.path.insert(0,'/home/claude/px/vid/carpetfire')
from bk_ward import *
J=dict(PR,root=(0,.045,-.10),waist=(66,0,0),neck=(-14,-26,6),hipR=(-58,0,5),knR=(74,0,0),anR=(8,0,0),hipL=(-14,0,-3),knL=(16,0,0));o=[]
for a,b,y,tw in((-30,-60,10,80),(-30,-60,10,-80),(-46,-40,0,90),(-20,-80,25,-90)):
    P=dict(J,shL=(a,0,-6),shR=(a,0,6),elL=(b,y,0),elR=(b,-y,0),twL=tw,twR=-tw);o.append(go(P,CM,dict(o=.1,mouth=1.9,brow=-1.),None,3))
show([(x['n'],None) for x in o],TT+'arm.png',1.4)
