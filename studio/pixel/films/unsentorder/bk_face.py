"""her face from the front, cobalt scarf, emerald tunic"""
import sys;sys.path.insert(0,'/home/claude/px/vid/unsentorder')
import geope,col as K
from geope import *
from facepe import paint
A_='/home/claude/px/vid/unsentorder/a/'
geope.TUc=np.vstack([K.HIJ[:9]*.55,]).astype(np.uint8)
d=fix(sprite([('skinf','.',K.SKW,'skin'),('hijab','.',K.HIJ,'x'),(D+'tunic.glb','.',K.TUN,'skin',drape)],300,520,ext=.42,cen=(-.004,.672,0),yaw=-5,pitch=0,aon=16,deform=hijab));o=dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32));pickle.dump(o,open(A_+'face.pkl','wb'))
show([dict(im=paint(o['im'],o['P'],o['face'],a,b,g,1,0,c,0,.12).astype(np.uint8),m=o['m']) for a,b,g,c in((1,.7,(0,0),0),(.55,1.,(0,0),0),(1.,0,(0,0),.6))],'/home/claude/px/vid/unsentorder/t/face.png',k=1.4,bg=(150,70,100))
