from boy5 import *
P=dict(SITC,root=(0,0,0),waist=(4,0,0),neck=(4,0,-9),shR=(-12,0,16),elR=(-40,30,0))
e=EAR(P,1,.25);print(e)
o=[]
cam=camera(-8,8,520,(0,.33,0))
for sg,el,w in((1,(.24,.22,.06),(900,0,0,3)),(-1,(.24,.22,.06),(900,0,0,3)),(1,(.20,.20,.10),(900,0,0,20))):
    P1=solve(P,1,e,(-60,40,-120,0,0,0),face_=(-sg,0,0),up=(-.25,1,-.3),el=el,w=w);print(pt(P1,PC,'h_skinc'),pt(P1,(.295,.31,-.03),'h_skinc'))
    f=dict(cry=.35,lid=.35,jaw=.35)
    d=shot5(kid5(P1,**f),cam,f=dict(red=.6,**f),aon=6);o.append((d['im'],d['m']))
import geo;geo.show(o,HERE+'t/p.png',2)
