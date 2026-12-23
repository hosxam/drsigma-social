"""bakery set pieces, ray traced with the shared-look renderer (rentpaid's lay/lights), everything saved in this folder"""
import sys;sys.dont_write_bytecode=True
sys.path[:0]=['/home/claude/px/vid/rentpaid']
from world import *
ME='/home/claude/px/vid/emptystore/';OUT=ME+'a/';T0=time.time()
B=dict(K)
B.update(honey=hx('2c1206 4a2008 6c340e 905018 b27026 cc8e3a e0aa56 eec47a f8dca4 fdeecc fffaea'),
 plaster=hx('3a2016 5a3420 7e4e30 a06c42 bc8a58 d2a672 e2be8e eed4ac f6e6c8 fcf4e2 ffffff'),
 brick=hx('1e0806 380e0a 561810 782618 963822 b04c2e c4643e d48056 e4a07a f2c4a4 fde6d4'),
 stone=hx('100c12 1e161c 2e242a 40343a 54464a 6a5a5c 827070 9a8886 b4a29c ccbcb2 e6dace'),
 oak=hx('160804 2c1208 46200e 643216 824820 9e602e b67a40 cc965a deb27c eed0a4 faead0'),
 burlap=hx('28180c 443018 624828 806238 9e7e4c b69864 caae7e dac49a e8d8b8 f4ead4 fffaf0'),
 flour=hx('6a5648 8e7a68 b0a08e ccc0b0 e0d8ca eee8de f7f3ec fcfaf6 ffffff ffffff ffffff'),
 crust=hx('200806 3e0f08 601a0c 842812 a63c1a c25424 d67034 e6904e f0b070 f8d09e fdecd0'),
 pale=hx('4a2e1a 70482a 94683e b08654 c6a06c d6b684 e2c89c ecd8b4 f4e6cc fbf2e0 ffffff'),
 cell=hx('28030c 4c0814 780e1c a01824 c2242c d83a3a e8564c f27a66 f8a088 fcc8b4 ffece2'),
 green=hx('0c1a14 142c20 1e4230 2c5a42 3e7456 548e6c 70a886 90c0a2 b4d6c0 d6eada f4fbf4'))
lp_=lp
WRM=(1.30,1.0,.62);DAY=(1.22,1.06,.82)
def addl(L,g):return np.clip(L['n'].astype(int)+sum((x*k).astype(int) for x,k in zip(L['L'],g)),0,255).astype(np.uint8)
def svimg(n,ims):cv2.imwrite(ME+f't/{n}.png',np.concatenate(ims,1)[...,::-1])
def dump(n,o):pickle.dump(o,open(OUT+n+'.pkl','wb'));print(n,round(time.time()-T0,1),flush=True)
load_=lambda n:pickle.load(open(OUT+n+'.pkl','rb'))
def pts(cam,d,w=300,h=520):return {k:tuple(float(a) for a in proj(cam,np.array(q,float),w,h)[:2]) for k,q in d.items()}
