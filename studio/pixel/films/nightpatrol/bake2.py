"""chest: glass body, night lungs, moonlit airway tree, the lower right lobe on its own; x-ray with that lobe solid"""
import sys,time;sys.path[:0]=['/home/claude/px/vid/pe','/home/claude/px/mesh']
from organ import *
import organ
D='/home/claude/px/vid/nightpatrol/a/';t0=time.time()
c=dict(w=300,h=520,ext=.46,cen=(0,.525,0),yaw=0,pitch=0)
def pk(d):return dict(im=d['im'],m=d['m'],P=d['P'],view=d['view'],pid=d['pid'],names=d['names'])
LUN=hx('0a0a20 141636 20244e 30386c 465288 6070a4 8092bc a4b4d2 c6d2e6 e4ecf6 ffffff');TREE=hx('16202e 2a3c50 446078 648aa0 8cb4c4 b4d6de d6eef0 f0fcfa ffffff ffffff ffffff')
SEG='(?i)segment';RLL='(?i)right_(superior|posterior_basal|medial_basal|lateral_basal|anterior_basal)_broncho'
PUS=hx('2a1408 4e2a10 7a4a1a a8702a cc983e e4bc60 f4d88c fcecb8 fffae0 ffffff ffffff');RED=hx('2c0610 540c1a 861824 b42a30 d84a40 ee7458 fa9e7c ffc8a8 ffe6d0 ffffff ffffff')
o={}
o['skin']=pk(sprite([('skinm','.','skin','skin')],aon=4,**c));print(time.time()-t0,flush=True)
def br(k):
    def f(v,n):
        v=np.array(v,float);w=np.clip((.60-v[:,1])/.18,0,1);v[:,1]-=.016*k*w;v[:,0]*=1+.05*k*(.4+.6*w);return v
    return f
o['lung']=[pk(sprite([('lung',SEG,LUN,'lung')],aon=16,deform=br(k),**c)) for k in(0,.33,.67,1)]
for d in o['lung'][1:]:d.pop('P')
o['rll']=[{k_:v for k_,v in pk(sprite([('lung',SEG.replace('segment','right.*segment'),LUN,'lung')],aon=4,deform=br(k),**c)).items() if k_!='P'} for k in(0,)]
o['rllonly']=pk(sprite([('lung',RLL,PUS,'lung')],aon=14,**c));o['rllred']=pk(sprite([('lung',RLL,RED,'lung')],aon=14,**c));print(time.time()-t0,flush=True)
T='(?i)bronchus|posterior_basal$';NO='(?i)cartil|segment'
o['tree']=pk(sprite([('trachea','.',TREE,'cartilage'),('bronchus','.',TREE,'cartilage'),('larynx','.',TREE,'cartilage'),('lung','(?i)(bronchus|posterior_basal|bronchus_[RL])$',TREE,'cartilage')],aon=10,**c))
pickle.dump(o,open(D+'chest.pkl','wb'));print(time.time()-t0,flush=True)
show([o['skin'],o['lung'][0],o['rllonly'],o['tree']],D+'../t/chest.png',k=1)
