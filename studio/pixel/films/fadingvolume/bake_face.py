import sys;sys.path.insert(0,'/home/claude/px/vid/fadingvolume')
import kid as K,pickle,cv2,numpy as np,time
sys.path.insert(0,'/home/claude/px/vid/fadingvolume')
from kid import hx
K.SUITS['boy']=hx('0a1440 14246a 1e3a96 2c56c0 4678dc 6c9eee 9cc4f8 cce2fe');K.TRIMS['boy']=hx('5a4a3a 8c765c baa486 dcc8a8 f2e4c8 fffaea');K.HAIRS['boy']=hx('080406 120a0c 1e120f 2c1b16 40281e 5a3a2a 7a5240')
K.SUITS['girl']=hx('0c2a20 16483a 22705a 34967a 58ba98 8cd8b8 c0eed6 ecfcf2');K.TRIMS['girl']=hx('6a2a0c a04a14 d07420 f0a040 fcca7c ffecc4');K.HAIRS['girl']=hx('0a0406 180a0a 2e1410 4a2218 6c3824 92563a b87c58')
K.PAL[K.SK]=K.PAL[K.SK]*.72+hx('5a3226 8a4a38 b87258 d89878 eeb896 f8d0b0 fde2c8 fff0dc fffaf0')*.28
_t=K.tint
def tint(d):
    im=K.color(d['pid'],d['v']/255.,K.PAL).astype(float);c=(d['cheek']/255.)[...,None]*.40;im=im*(1-c)+np.array([232,84,70])*c*(im.mean(-1,keepdims=True)/255*.6+.5);return np.clip(im,0,255).astype(np.uint8)
K.tint=tint;q=len(sys.argv)>1;t=time.time();D={};aon=5 if q else 14
kw=dict(scale=92,c=(0,6.95),aon=aon)
L=dict(b0=('boy',0,dict(lid=-.1,turn=-12,nod=3)),b0c=('boy',0,dict(lid=1,turn=-12,nod=3)),b1=('boy',0,dict(lid=-.05,turn=8,nod=8,roll=3)),
 g0=('boy2',0,dict(lid=-.1,roll=4)),g0c=('boy2',0,dict(lid=1,roll=4)),g1=('boy2',.30,dict(lid=-.12,nod=-3,roll=4)),g2=('boy2',.62,dict(lid=-.15,nod=-6,roll=4)))
B1=(K.SUITS['boy'],K.TRIMS['boy'],K.HAIRS['boy'],K.PAL[K.SK]);B2=(hx('0c2a20 16483a 22705a 34967a 58ba98 8cd8b8 c0eed6 ecfcf2'),hx('6a2a0c a04a14 d07420 f0a040 fcca7c ffecc4'),hx('1c0a04 3a1608 64280e 8e4218 b86428 dc8c40 f4b868'),K.PAL[K.SK]*.5+hx('5a2e26 94523e c47e60 e2a07c f4c09a fcd8b8 ffeacc fff4e2 fffcf6')*.5)
for n,(w,j,k) in L.items():
    K.SUITS['boy'],K.TRIMS['boy'],K.HAIRS['boy'],K.PAL[K.SK]=B2 if w=='boy2' else B1;w='boy'
    d=K.one(w,j,**k,**kw);D[n]=dict(im=d['im'],m=d['m']);print(n,round(time.time()-t,1),flush=True)
pickle.dump(D,open('/home/claude/px/vid/fadingvolume/a/face.pkl','wb'))
r=[np.where(d['m'][...,None],d['im'],100) for d in D.values()];cv2.imwrite('/home/claude/px/vid/fadingvolume/p2.png',np.concatenate(r,1)[...,::-1].astype(np.uint8))
