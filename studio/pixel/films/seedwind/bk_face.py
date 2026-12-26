import sys;sys.path.insert(0,'/home/claude/px/vid/parkedcar')
import bake3 as B
from bake3 import *
MY='/home/claude/px/vid/seedwind/a/'
WH['S']=((SKA*.62+SKB*.38).astype(np.uint8),hx('1a1238 2c2054 443474 5e4c92 7a68ac 9684c2 b0a0d4 c8bce4 dcd4f0 eeeaf8 fbfaff'),hx('04180e 08281a 0e3c26 165236 206a46 2e8258 469a6e 68b28a 92caa8 bee0c8 e8f6ea'),hx('0c0a20 181438 282054 3a3070 50448a 685ca2 8478b8 a29acc c2bce0 dedaf0 f6f4fc'))
_s=B.shape
def shape(v,who):
    if who!='S':return _s(v,who)
    return .45*_s(v,'A')+.55*_s(v,'B')
B.shape=shape
import builtins
src_yaw=B.head
o=[]
for y in(-6,16):
    c=dict(w=300,h=520,ext=.38,cen=(-.004,.686,0),yaw=y,pitch=0)
    sk,hj,tu,un=WH['S'];geope.TUc=un;d=fix(sprite([('skinf','.',sk,'skin'),('hijab','.',hj,'x'),(D+'tunic.glb','.',tu,'skin',drape)],aon=16,deform=lambda v,n:shape(hijab(v,n),'S') if n!='tunic' else hijab(v,n),**c));o.append(K_(d));print(time.time()-t0,flush=True)
pickle.dump(o,open(MY+'face.pkl','wb'))
