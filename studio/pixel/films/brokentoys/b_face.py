import sys;sys.path.insert(0,'/home/claude/px/vid/brokentoys')
import kid as K,pickle,cv2,numpy as np,time
from kid import hx
K.SUITS['girl']=hx('4a2404 7a4208 b0660e dc8c1c f6b338 fcd05e fee49a fff6d6');K.TRIMS['girl']=hx('0a2c34 125058 1e7a80 36a29e 62c4b8 98dece ccf0e4 f0fcf6');K.HAIRS['girl']=hx('080406 120a0c 221214 36201e 50302a 70483a 966a52')
SK0=K.PAL[K.SK].copy();LP0=K.PAL[K.LIP].copy()
SK0=(SK0*.72+hx('5a3226 8a4a38 b87258 d89878 eeb896 f8d0b0 fde2c8 fff0dc fffaf0')*.28);PSK=SK0*.30+hx('4c3a3a 78605a 9f867c c2aa9a dac6b4 eadac8 f3e8d8 faf3e6 fffcf4')*.70;PLP=hx('5a3a36 865e56 b08478 cca294 e2c0b0 f2dcd0')
CK=dict(im=.30,pale=0.,hot=.95)
def tint(d):
    im=K.color(d['pid'],d['v']/255.,K.PAL).astype(float);c=(d['cheek']/255.)[...,None]*CK[MODE];im=im*(1-c)+np.array([232,84,70])*c*(im.mean(-1,keepdims=True)/255*.6+.5);return np.clip(im,0,255).astype(np.uint8)
K.tint=tint;MODE='im'
def two(**k):
    global MODE
    o={}
    for n,a,b in(('im',SK0,LP0),('pale',PSK,PLP),('hot',SK0,LP0)):
        MODE=n
        K.PAL[K.SK]=a;K.PAL[K.LIP]=b
        d=K.face_('girl',**k);o[n]=d['im'];o['m']=d['m'];o['skin']=d['skin'];o['ry']=d['ry'];o['rn']=d['rn']
    return o

if __name__=='__main__':
    q=len(sys.argv)>1;t=time.time();D={}
    F=dict(a=dict(lid=-.08),b=dict(lid=.5),c=dict(lid=1),dn=dict(lid=.35,nod=14,roll=4),up=dict(lid=-.10,nod=4,roll=8,cry=.12),ti=dict(lid=.38,nod=6,roll=-7),fe=dict(lid=.45,nod=4,roll=5,cry=.10),sm=dict(lid=-.05,roll=-5))
    if q:F={k:F[k] for k in('a','up','dn')}
    for k,p in F.items():D[k]=two(scale=100,c=(0,7.05),aon=6 if q else 14,**p);print(k,time.time()-t,flush=True)
    if not q:pickle.dump(D,open('a/face.pkl','wb'))
    r=[]
    for k,d in D.items():
        for n in('im','pale','hot'):a=d[n].copy();a[~d['m']]=(60,110,120);r.append(a)
    r=r[:7];cv2.imwrite('p1.png',np.concatenate(r,1)[...,::-1])
