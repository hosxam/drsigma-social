import sys;sys.path.insert(0,'/home/claude/px/vid/innocentcat')
import geope
from geope import *
from facepe import paint
import pickle
A_='/home/claude/px/vid/innocentcat/a/'
SKW=hx('32140e 542618 7c402c a25c40 c07a56 d89870 e8b48c f4ceae fce2ca fff2e4 ffffff')
HJ=hx('1c1038 321e58 4c3280 664aa2 8266c0 9e84d6 b8a2e6 d0c0f2 e4daf8 f4effc ffffff');DR=hx('03140f 06261b 0a3c2a 0f543a 166e4c 228862 3ca27a 66bc98 98d6ba c8ecdc f2fcf8')
geope.TUc=hx('140a2c 26164a 3c286c 543c8e 6e56ac 8a72c6 a690da c2b0ea dacef5 eee8fb ffffff')
def jaw(v,k,n):
    v=np.array(v,float)
    if n!='tunic':w=np.clip((v[:,1]-.60)/.05,0,1);v[:,0]=(v[:,0]+.006)*(1+(k-1)*w)-.006
    return v
d=fix(sprite([('skinf','.',SKW,'skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',DR,'skin',drape)],300,520,ext=.40,cen=(-.004,.680,0),yaw=9,pitch=0,aon=16,deform=lambda v,n:jaw(hijab(v,n),.95,n)))
f=dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32));o=[]
for e,w,s in((.95,0,.45),(.08,0,.45),(.95,0,.85),(.08,0,.85),(1.,1.1,-.15)):o.append((paint(f['im'],f['P'],f['face'],e,w,(0,0),1,0,s,0,.12),f['m']))
pickle.dump(o,open(A_+'face.pkl','wb'));show([dict(im=a,m=m) for a,m in(o[0],o[1],o[4])],'/home/claude/px/vid/innocentcat/t/face.png',k=1.3,bg=(240,170,120))
