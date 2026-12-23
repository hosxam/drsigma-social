from anat import *
PL={0:hx('4a1c2a 7c3a48 b0646c d8959a f4c8c4 fff0ea'),1:hx('2a0610 4c0c18 721620 982428 bc3a34 d85a48 ee8468 fab496'),2:hx('5a4a52 8c7a80 b8a8aa d8ccca efe8e2 fffdf8'),3:hx('4e4248 86767a b6a6a4 dccfc8 f4ece2 fffef8'),4:hx('4e1220 7a2230 a23a42 c25a56 d87a6c e89a86 f4baa2 fcd6c0 ffeade'),5:hx('3a0818 5c1024 8a2436 b04450 d07070 eca098'),6:hx('8a4a44 c88878 f0c0a8 ffe8d8'),7:hx('5a3210 8a5a1c b8862e d8ac4a ecca74 faE6a8'),8:hx('0a0c26 141a42 212c64 304488 4662a8 6484c2 88a6d6 c0d4ee'),9:hx('24060c 5a1018 921c24 c0342e e25a48 f68e74 fecab0')}
def q(d):
    im=np.zeros((*d['pid'].shape,3),np.uint8);im[:]=(24,18,40);b=bb(*d['pid'].shape)
    for k,p in PL.items():m=d['pid']==k;im[m]=p[np.clip(np.floor(d['v']/256*len(p)+b*.7),0,len(p)-1).astype(int)][m]
    im[d['sac']==1]=np.where((d['pid']==-1)[...,None],(50,20,50),im)[d['sac']==1];im[(d['sac']==2)&(d['pid']==-1)]=(230,160,170);im[d['e']]=(20,3,10);return im
if __name__=='__main__':
    t=time.time();I=[]
    for a in(dict(s=0.),dict(s=.55),dict(s=1.),dict(s=1.,size=1.3,rh=.92,neck=.36),dict(s=1.,size=1.3,sw=1.,rh=.80,neck=.30,sq=1.,dist=1.),dict(s=1.,size=1.3,sw=.4,rh=1.45,neck=.55,sq=0.,dist=.5,gap=.9),dict(s=1.,size=1.3,sw=1.,rh=.80,neck=.30,sq=1.,dist=1.,cut=True)):I.append(q(bake(aon=6,**a)));print(time.time()-t,flush=True)
    cv2.imwrite(OUT+'t/t3.png',np.concatenate(I,1)[...,::-1])
