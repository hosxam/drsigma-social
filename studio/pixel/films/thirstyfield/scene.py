"""renders the ground: farm / dry / fundus, sky, pumps of water, particles"""
from eng import *
import land as LD
from land import MX,MY,DX,DY,EX,EY,N
L=pickle.load(open(AD+'land.pkl','rb'))
F=lambda k:L[k].reshape(-1) if L[k].ndim==2 else L[k].reshape(-1,3)
Hf,Hfu=L['Hf'],L['Hfu'];FG,FD,FU,FDS=F('FG'),F('FD'),F('FU'),F('FDS');PM,PS,DR,FLD,DOTS=F('pipe'),F('ps'),F('dr'),F('fl'),F('dots')
ZF,ZE=float(Hf.max())+1,float(Hfu.max())+1
gz=lambda x,y,h=Hf:float(h[int(cl(y,0,N-1)),int(cl(x,0,N-1))])
SKY=hx('120a2c 1e1244 34205e 56307a 82427e b45a76 e27a62 f8a860 fed08c');JEL=hx('02060e 04101e 07203a 0b3454 124c70 1c6a8c 3a90aa 6cbcc8 b4e4e6')
_r=np.random.default_rng(3);ST_=_r.normal(size=(420,3));ST_[:,2]=np.abs(ST_[:,2])*.7+.05;ST_/=np.linalg.norm(ST_,axis=1)[:,None]
def sky(cam,t,k,sun=(-.42,-.86,.20)):
    """k 0 = desert dusk, 1 = inside the eye: the pupil hangs overhead like a moon"""
    d=cam.rays();z=d[...,2];o=np.zeros((VH,VW,3),np.uint8);s=np.array(sun);s=s/np.linalg.norm(s);c=d@s
    if k<1:
        o=qr(np.clip(.93-1.9*np.clip(z,0,1)**.8+.28*np.clip(c,0,1)**6+.02*np.sin(z*70+d[...,0]*9),0,.99),SKY,BV)
        x,y,q=cam.p(cam.c+ST_*1000);m=(q>0)&(x>1)&(x<VW-2)&(y>1)&(y<VH-2)
        for i in np.nonzero(m)[0]:
            if ST_[i,2]>.22 and (i%5 or math.sin(t*5+i)>-.3):o[int(y[i]),int(x[i])]=(255,236,214) if i%3 else (190,170,230)
        o[c>.9962]=(255,240,196);q=(c<=.9962)&(c>.988)&(BV<(c-.988)/.0082);o[q]=(254,216,150)
    if k>0:
        e=qr(np.clip(.20+.24*np.clip(z,0,1)+.03*np.sin(d[...,0]*14+t*.6+3*z)+.03*np.sin(d[...,1]*17-t*.5),0,.99),JEL,BV);up=np.array([-.10,-.62,.55]);up/=np.linalg.norm(up);c=d@up;A=np.arctan2(d[...,0]-up[0],d[...,2]-up[2])
        ir=(c>.925);v=.40+.22*np.sin(A*46+3*np.sin(A*7))+1.1*(c-.955)*8;e[ir]=qr(v,hx('0a0604 241408 4c2c10 7a4a1c a8702e d49c4c f4cc80'),BV)[ir];e[c>.972]=(236,250,246);q=(c<=.972)&(c>.966);e[q]=(10,8,14);q=(c<=.925)&(c>.905)&(BV<(c-.905)*40);e[q]=(16,60,84)
        q=(c>.88)&(BV<.10);e[q]=np.clip(e[q].astype(int)+30,0,255)
        o=np.where((BV<k)[...,None],e,o)
    return o
def ground(t,cam,dry=0.,fun=0.,flood=-1.,flow=1.,sick=0.,wipe=None,haze=1.,ret=False):
    """dry: radius of the thirsty patch 0..~1.6 ; fun: 0 farm .. 1 fundus (spreading ring if wipe) ; flood radius round the centre"""
    h=Hf if fun<.5 else Hfu;ix,ds=march(h,None,0,ZF if fun<.5 else ZE,cam);sk=ix<0;i=np.maximum(ix,0)
    fm=(BV<fun) if wipe is None else (L['dm'].reshape(-1)[i]+30*(BV-.5)<wipe)
    dm=DR[i];dk=dm<dry
    a=np.where(dk[...,None],FD[i],FG[i])
    if fun>0 or wipe is not None:
        b=np.where((dk&(BV<.85))[...,None],FDS[i],FU[i])
        if sick>0:
            q=DOTS[i];g=(i*7919%997)/997.
            for n,c in((1,(196,10,24)),(2,(120,4,20)),(3,(255,232,120))):m=(q==n)&(BV*0+((i//N//24*31+i%N//24*17)%50)/50.<sick);b[m]=c
        a=np.where(fm[...,None],b,a)
    a=a.astype(np.uint8)
    e=np.abs(dm-dry)<.012
    if dry>0:a[e&~sk&(BV<.8)]=(40,20,26)
    if flood>=0:
        f=FLD[i];m=(f<flood)&~sk;u=.52+.12*np.sin(f*70-t*5)+.10*np.sin((i%N)*.21+t*3)+.10*np.sin((i//N)*.17-t*2.4);w=qr(u,LD.FL,BV);k=m&(BV<.80);a[k]=w[k];k=m&(flood-f<.018);a[k]=(255,250,206)
    if flow>0:                                          # pulses of water / blood running out along the pipes
        p=(PS[i]*.0085-t*1.1)%1;m=PM[i]&(p<.16)&~(dk&(dm<dry-.12))&(BV<.9*flow);a[m]=np.clip(a[m]*.45+np.where(fm[m][:,None],np.array([150,84,56]),np.array([96,150,152])),0,255)
    if haze>0:
        k=~sk&(BV<np.clip((ds-900)/1500,0,.7)*haze*max(0,1-abs(cam.f[2])**3*1.3));a[k]=(24,62,88) if fun>.5 or wipe is not None and wipe>500 else (190,96,108)
    s=sky(cam,t,1. if fun>=1 else cl(fun) if wipe is None else ss(wipe,100,700));a[sk]=s[sk]
    return (a,ix,ds) if ret else a
def pline(v,cam,P,w,cols):
    """3D polyline with outline; width in world units"""
    x,y,z=cam.p(P);ok=np.isfinite(x)&(z>4)
    for th,c in cols:
        for i in range(len(P)-1):
            if ok[i] and ok[i+1] and abs(x[i])<900 and abs(y[i])<1400:
                ww=max(1,int(round((w[i] if np.ndim(w) else w)*cam.F/z[i]*2+th)));cv2.line(v,(int(x[i]),int(y[i])),(int(x[i+1]),int(y[i+1])),c,ww)
if __name__=='__main__':
    import time;o=[]
    T=[(0,dict(cam=Cam(MX,MY,20,760,-14,34)),{}),(1,dict(cam=Cam(860,520,30,300,-30,16)),{}),(2,dict(cam=Cam(EX+40,EY+60,30,420,-40,38)),dict(dry=.75)),(3,dict(cam=Cam(MX+20,MY,0,1100,0,88)),dict(dry=.8)),(4,dict(cam=Cam(MX,MY,0,700,-10,30)),dict(fun=1,dry=.7,sick=1)),(5,dict(cam=Cam(MX+20,MY,0,1250,0,89)),dict(fun=1,sick=1)),(6,dict(cam=Cam(MX,MY,0,330,-14,34)),dict(flood=.42)),(7,dict(cam=Cam(MX,MY,0,700,-10,26)),dict(wipe=300,fun=.4))]
    for t,a,b in T:
        q=time.time();o.append(ground(t,a['cam'],**b));print(round(time.time()-q,3),end=' ')
    cv2.imwrite(HERE+'t1.png',cv2.resize(np.concatenate([np.concatenate(o[:4],1),np.concatenate(o[4:],1)])[...,::-1],None,fx=1.7,fy=1.7,interpolation=0))
