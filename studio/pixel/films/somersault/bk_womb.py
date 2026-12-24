"""cut-away: pelvis behind, belly cloth + wall layers, womb, breech baby; 'roll' = 31 poses head up -> head down, 'big' = the two ways of lying"""
import sys;sys.path.insert(0,'/home/claude/px/vid/somersault')
import time;t0=time.time()
import womb as WM
from womb import *
CL_=hx('02140f 05261c 0a3c2c 11553e 1b7052 2f8d69 55ab85 8accaa c4e8d2');CR_=hx('4a3a2c 8a7450 c4ac80 ecdcb4 fdf4dc');FAT=hx('4a2006 86440e bc7418 e4a838 f8d272 fff0b4')
WM.LOW=(-46.,128.)
def wall_(im,seed=3):
    """sunlit terracotta wall with the shadow of a carved lattice"""
    pass
def terra(shift=0.):
    v=.29+.05*nz(26,2,1.5)+.025*nz(3,3)+.16*np.exp(-(((X-60)/130)**2+((Y-90)/190)**2));a=.42;u=X*math.cos(a)+Y*math.sin(a)+shift;w=-X*math.sin(a)+Y*math.cos(a);P=46.;du=((u/P)%1-.5);dw=((w/P)%1-.5);r=np.hypot(du,dw);an=np.arctan2(dw,du);st=r<.27+.075*np.cos(an*8);bar=(np.abs(np.abs(du)-.5)<.055)|(np.abs(np.abs(dw)-.5)<.055);lit=(st|((r>.40)&(r<.62)&~bar)).astype(float);lit=gaussian_filter(lit,1.3)
    fall=np.exp(-(((X-90)/150)**2+((Y-170)/240)**2));v=v+.22*lit*fall;return ramp(np.clip(v,0,.99),hx('1c0a10 341218 541e1c 782f20 9c4626 bd6432 d88a48 ecb46c fadc9c'),.95).astype(np.uint8)
def layers(G,w,Z):
    """cloth and belly wall outside the womb, open at the bottom"""
    d,s,v=w['d'],w['s'],w['v'];th=thick(s,G);oy=w['os'][1];s=np.arctan2(X-w['os'][0]+25*Z,(oy-160*Z)-Y)*130*Z;q=-d-th;up=np.clip((-v-52)/26,0,1);im=np.zeros((H,W,4));e0,e1,e2=.5,7.5,20.
    k=(q>e0)&(q<=e1)&(up>0)&(BB<up*3);a=ramp(np.clip(.5+.16*np.cos(s/3.1+nz(4,4))-.05*np.abs(q-4)+.05*nz(2,5),0,.99),FAT,.8);im[k]=np.dstack([a,np.full((H,W),255)])[k];k2=k&(q>e1-1.6);im[k2]=(226,150,112,255)
    wv=1.3*np.sin(s/15.)+.5*np.sin(s/6.1+2);k=(q>e1)&(q<e2+wv)&(up>.35);r=np.clip((q-e1)/(e2-e1),0,1);val=.30+.42*r+.08*np.sin(s/15.+.5)+.04*nz(1.5,6);a=ramp(np.clip(val,0,.99),CL_,.85);sp_=(s/26.)%1;st=(np.abs(sp_-.5)<.075)|((np.abs(sp_-.5)>.13)&(np.abs(sp_-.5)<.16));b=ramp(np.clip(val+.12,0,.99),CR_,.8);a=np.where(st[...,None],b,a);im[k]=np.dstack([a,np.full((H,W),255)])[k]
    m=im[...,3]>0;e=m&(cv2.erode(m.astype(np.uint8),np.ones((3,3)))==0);im[e]=(8,20,18,255);k=(np.abs(q-e1)<.7)&m;im[k]=(10,24,20,255);return im.astype(np.uint8)
def warpA(a,sx,sy,cx,cy):A=np.float32([[sx,0,cx-cx*sx],[0,sy,cy-cy*sy]]);return cv2.warpAffine(a,A,(W,H),flags=0)
def comp(w,ly,f,sx=1.,sy=1.,cy=232.,tight=0.):
    """rgba stack without background: belly, wall, water, placenta, baby"""
    n_,lb,stt,_c=cv2.connectedComponentsWithStats((w['pl'][...,3]>0).astype(np.uint8));w['pl'][...,3][lb!=1+np.argmax(stt[1:,4])]=0
    o=np.zeros((H,W,4),np.uint8);wp=lambda a:warpA(a,sx,sy,150.,cy)
    for a in(ly,w['back'],w['pl'],w['wall']):b=wp(a);k=b[...,3]>0;o[k]=b[k]
    ins=wp(w['back'])[...,3]>0;pl=wp(w['pl'])[...,3]>0;k=f['m']&ins
    # soft shadow of the baby on the water and placenta
    b_=f['im'];sh=np.roll(f['m'],(7,6),(0,1))&ins&~k&(BB<.5);o[sh,:3]=(o[sh,:3]*.5).astype(np.uint8);o[k,:3]=f['im'][k];return o,k
if __name__=='__main__':
    A=sys.argv[1:];SC=42.;AT=(150,356)
    if 'q' in A or 'roll' in A:
        sys.path.insert(0,'/home/claude/px/mesh')
        w=womb(.76,AT,low=False);ly=layers(0.,w,.76);print(w['os'])
        n=31;idx=range(n) if 'roll' in A else(0,3,8,15,22,30);O=[]
        for i in idx:
            q=i/(n-1);lift=math.sin(min(1,q*2.4)*math.pi/2);rz=180+180*q;t=math.sin(math.pi*q);cx=lp(152,146,q)+2*math.sin(2*math.pi*q);cy=lp(lp(268,240,min(1,q*5)),246,q);cy-=6*t
            f=fetus(.25*t,0,SC,cx,cy,rz=rz);o,k=comp(w,ly,f,1+.17*t**1.5,1-.05*t);O.append(dict(im=o,b=k,head=f['head'],bot=f['bot'],nav=f['navel']))
        if 'roll' in A:pickle.dump(dict(roll=O,os=w['os']),open(AD+'roll.pkl','wb'))
        b=terra();T=[]
        for o in(O if 'q' in A else O[::6]):a=b.copy();lay(a,o['im']);T.append(a)
        show(T,D+'t/roll.png',k=1,cols=3)
    if 'big' in A:
        O={}
        for nm,low in(('hi',False),('lo',True)):
            w=womb(.96,(150,392),low=low);ly=layers(0.,w,.96);O[nm+'_os']=w['os']
            for key,rz,cx,cy in((('cep',360,150,262),('bre',174,150,268)) if not low else (('low',174,150,250),)):
                L=[]
                for j,(k_,b_) in enumerate(((0,0),(.3,.8),(.6,1.5),(.25,.6))):f=fetus(k_,b_,54.,cx,cy-j%2,rz=rz);o,k=comp(w,ly,f);L.append(dict(im=o,b=k,head=f['head'],bot=f['bot']))
                O[key]=L
        pickle.dump(O,open(AD+'big.pkl','wb'));b=terra(9);T=[]
        for k in('cep','bre','low'):a=b.copy();lay(a,O[k][0]['im']);T.append(a)
        show(T,D+'t/big.png',k=1)
    print(time.time()-t0)
