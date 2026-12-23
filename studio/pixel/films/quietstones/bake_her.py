import sys;sys.path.insert(0,'/home/claude/px/vid/quietstones')
from bake_liv import *
import geope;from geope import hijab,drape,fix
D=Q+'a/'
HJ=hx('160a2a 28144a 40246c 5a3890 7650ae 936cc6 b08cd8 caaee6 e0cef2 f2e8fa ffffff')
geope.TUc=hx('0c0a1c 181636 262650 383a6c 4e5288 686ea2 868cba a6acd0 c6cae2 e2e4f0 f8f8fc')
TU=hx('2a0c10 4c161a 742428 9c3836 c05246 d8705a e89076 f2b298 f8d0be fce8de ffffff')
SKN=hx('32160e 562a1a 80442a a8603c c87e52 dc9c6e ebb88c f4d0aa fae4c8 fef2e4 ffffff')
def her(**K):
    d=fix(sprite([('skinf','.',SKN,'skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',TU,'skin',drape)],deform=lambda v,n:hijab(v,n),aon=14,**dict(w=300,h=520,yaw=0,pitch=0,**K)));n=np.array(d['names']+['']);cl=np.array([('hra' not in a and 'VH_F_skin' not in a and a not in('hijab','HJ')) for a in d['names']]+[False])[d['pid']]
    return dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32),pid=d['pid'],names=d['names'],view=d['view'])
o={}
o['torso']=her(ext=.75,cen=(0,.545,0));K=dict(w=300,h=520,ext=.75,cen=(0,.52,0),yaw=0,pitch=-20,aon=14)
o['liv']=f(BASE+CY_+GB_,K);o['gb']=f(CY_+GB_,K)
o['face']=her(ext=.38,cen=(-.004,.700,0));o['eye']=her(ext=.115,cen=(-.036,.760,0))
pickle.dump(o,open(D+'her.pkl','wb'));print(o['torso']['names'])
show([o['torso'],o['liv'],o['face'],o['eye']],Q+'t/her.png',k=1)
