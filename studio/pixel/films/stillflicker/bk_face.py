import sys;sys.path.insert(0,'/home/claude/px/vid/stillflicker')
import geope
from geope import *
from facepe import paint
import pickle
A_='/home/claude/px/vid/stillflicker/a/'
SKW=hx('32140e 542618 7c402c a25c40 c07a56 d89870 e8b48c f4ceae fce2ca fff2e4 ffffff')
HJ=hx('2a4a54 44707a 62929a 82b0b4 a2cac8 bedcd8 d4eae4 e6f4ee f4fbf6 ffffff ffffff');DR=hx('22041a 420a30 641446 88205a ac3270 c84c86 dc6e9e ea94b8 f4b8d0 fbdae6 fff4f8')
geope.TUc=hx('20404c 3a6470 588690 78a4aa 98c0c0 b6d6d2 cee8e2 e2f2ec f2faf6 ffffff ffffff')
def jaw(v,k,n):
    v=np.array(v,float)
    if n!='tunic':w=np.clip((v[:,1]-.60)/.05,0,1);v[:,0]=(v[:,0]+.006)*(1+(k-1)*w)-.006
    return v
d=fix(sprite([('skinf','.',SKW,'skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',DR,'skin',drape)],300,520,ext=.40,cen=(-.004,.680,0),yaw=9,pitch=0,aon=16,deform=lambda v,n:jaw(hijab(v,n),.95,n)))
f=dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32));o=[]
for e,w,s in((.95,0,.75),(.08,0,.75),(1.,.22,.42),(.08,.22,.42)):o.append((paint(f['im'],f['P'],f['face'],e,w,(0,0),1,0,s,0,.12),f['m']))
pickle.dump(o,open(A_+'face.pkl','wb'));show([dict(im=a,m=m) for a,m in o],'/home/claude/px/vid/stillflicker/t/face.png',k=1.3,bg=(240,170,120))
