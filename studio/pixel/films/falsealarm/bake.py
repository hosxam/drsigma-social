import sys;sys.path.insert(0,'/home/claude/px/vid/falsealarm')
from geo import *
from facep import paint
import time
HV=hx('120e2c 1e1846 2e2666 423888 584ca8 7064c4 8c82d8 aaa2e6 c8c2f2 e4e0fa ffffff')
TI_=hx('2a2430 443c48 645a62 867a7c a89c98 c6bab0 dcd2c4 ece4d6 f6f0e4 fdfaf2 ffffff')
SKM_=hx('2a100e 482018 6a3424 8e4c34 b0684a cc8864 e0a67e eec09a f8d8b8 ffecd6 ffffff')
import geo;geo.TUc=hx('0e0a20 181234 241c4c 342a68 463a86 584ca0 6e62b8 887ecc a49cdc c2bcec e0dcf8')
def pk(d):P=d['P'].astype(np.float32);return dict(im=d['im'],m=d['m'],face=d['face'],P=P,view=d['view'],nz=(vn(P,62,7)+.45*vn(P,130,8)).astype(np.float32))
t=time.time();o=[]
L=[(0,0),(0,.6),(0,1.2),(.25,0),(.5,0)]
for a,b in (L if len(sys.argv)<2 else L[:1]):
    d=sprite([('skinf','.',SKM_,'skin'),('hijab','.',HV,'x'),(D+'tunic.glb','.',TI_,'skin',drape)],300,520,ext=.46,cen=(.004,.690,0),yaw=-11,pitch=1,aon=16,deform=lambda v,n:hijab(lips(v,a,b) if n=='VH_F_skin' else v,n));o.append(pk(fix(d)));print(a,b,time.time()-t,flush=True)
pickle.dump(o,open(D+'her.pkl','wb'))
a=dict(o[0]);a['im']=paint(a['im'],a['P'],a['face'],o=1.1,worry=.6);b=dict(o[-1]);b['im']=paint(b['im'],b['P'],b['face'],o=.4,sw=.3)
show([a,b],'/home/claude/px/vid/falsealarm/t.png',k=2)
