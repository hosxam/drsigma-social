"""her face from the front, lilac scarf, emerald top"""
import sys;sys.path.insert(0,'/home/claude/px/vid/brakefoot')
import geope,col as K
from geope import *
from facepe import paint
A_='/home/claude/px/vid/brakefoot/a/'
LIL=hx('1c1236 2e2050 45336e 5e498c 7a64aa 9680c2 b09cd6 c8b8e6 ded2f2 f0eafa ffffff');EM=hx('04180e 08281a 0e3e28 145838 1e744a 309060 4eac7a 78c69a a6deba d2f0da f2fcf4')
geope.TUc=np.vstack([LIL[:9]*.55,]).astype(np.uint8)
d=fix(sprite([('skinf','.',K.SKW,'skin'),('hijab','.',LIL,'x'),(D+'tunic.glb','.',EM,'skin',drape)],300,520,ext=.46,cen=(-.004,.690,0),yaw=-6,pitch=0,aon=16,deform=hijab));o=dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32));pickle.dump(o,open(A_+'face.pkl','wb'))
show([dict(im=paint(o['im'],o['P'],o['face'],a,b,g,1,0,c,0,.12).astype(np.uint8),m=o['m']) for a,b,g,c in((1,1.,(0,0),0),(.55,1.,(0,0),0),(1.,0,(0,0),.6))],'/home/claude/px/vid/brakefoot/t/face.png',k=1.4,bg=(150,70,100))
