import sys;sys.path.insert(0,'/home/claude/px/vid/emptysignal')
import geope
from geope import *
from facepe import paint
D=geope.D
SKB=hx('200c08 3a1a12 58301f 784630 966044 b07a5a c89674 dcb294 ecccb4 f8e4d2 ffffff');UN=hx('041614 08241f 0c342c 12463b 1a5a4c 266e5e 3a8472 589c8a 80b8a8 acd2c6 dcece6')
EM=hx('04201c 08322a 0e4a3c 166450 208066 34987c 54b096 7cc8b0 a8dcca d2eee2 f4fcf8');PL=hx('1e0a2c 321442 4a205c 622e76 7a4090 9256a6 aa72ba c092cc d6b4de ead6f0 faf2fc')
def jaw(v,k,n):
    v=np.array(v,float)
    if n!='tunic':w=np.clip((v[:,1]-.60)/.05,0,1);v[:,0]=(v[:,0]+.006)*(1+(k-1)*w)-.006
    return v
geope.TUc=UN;k=1.0
d=fix(sprite([('skinf','.',SKB,'skin'),('hijab','.',EM,'x'),(D+'tunic.glb','.',PL,'skin',drape)],300,520,ext=.46,cen=(-.004,.672,0),yaw=-8,pitch=0,aon=16,deform=lambda v,n:jaw(hijab(v,n),k,n)))
o=dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32),kx=k);pickle.dump(o,open(D+'face.pkl','wb'))
show([dict(im=paint(o['im'],o['P'],o['face'],e,w,(0,0),1,0,.2,0,.12),m=o['m']) for e,w in((.92,.8),(.5,1.))],'/home/claude/px/vid/emptysignal/t/face.png',k=1.4,bg=(40,40,90))
