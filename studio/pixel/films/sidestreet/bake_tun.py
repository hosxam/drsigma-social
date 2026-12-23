"""inside the food pipe (ray marched): the ride behind a bite, and the narrow place"""
import sys;sys.path[:0]=['/home/claude/px/mesh','/home/claude/px']
import os
from skin import vn
from kit import *
import json,time
A_='/home/claude/px/vid/sidestreet/a/';T_='/home/claude/px/vid/sidestreet/t/'
FX=(X_-150)/215;FY=(Y_-245)/215
PAL=hx('14040e 330c1e 5c1a30 8c3044 b84e5c d87678 ee9f98 fac8b8 ffe8d8')
GPL=hx('0e0826 1c1248 322470 4c3c9c 6a5cc0 8c84dc b4b0ee dcdcfa ffffff')
s01=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
PC=lambda z:np.stack([.16*np.sin(.55*z),.12*np.sin(.47*z+.8)],-1)
def march(Rf,cz,tex,far=9.,gk=None,dsp=None):
    """Rf(th,z local)->radius ; camera on the axis at world depth cz"""
    o=PC(np.array(cz));c=np.array([o[0],o[1],0.]);tg=PC(np.array(cz+2.2))-o;f=np.array([tg[0],tg[1],2.2]);f/=np.linalg.norm(f);r=np.cross([0,1,0],f);r/=np.linalg.norm(r);u=np.cross(f,r)
    rd=(FX[...,None]*r+FY[...,None]*u+f);rd/=np.linalg.norm(rd,axis=-1,keepdims=True);t=np.full(FX.shape,.05);act=np.ones(FX.shape,bool)
    def G(p):
        z=p[...,2];q=p[...,:2]-PC(z+cz)+0*c[:2];th=np.arctan2(q[...,1],q[...,0]);o_=Rf(th,z)-np.hypot(q[...,0],q[...,1]);return o_ if dsp is None else o_-dsp(q[...,0],q[...,1],z,th)
    c0=np.array([o[0],o[1],0.])
    for i in range(64):
        if not act.any():break
        g=G(c0+rd[act]*t[act][:,None]);t[act]+=np.clip(g*.6,0,.5);ii=np.argwhere(act);dn=(g<.006)|(t[act]>far);act[tuple(ii[dn].T)]=False
    p=c0+rd*t[...,None];e=.012;n=np.stack([G(p+np.array(d)*e)-G(p-np.array(d)*e) for d in((1,0,0),(0,1,0),(0,0,1))],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-9
    z=p[...,2];q=p[...,:2]-PC(z+cz);a=np.arctan2(q[...,1],q[...,0]);P=np.stack([np.cos(a),np.sin(a),(z+tex)],-1)
    n1=vn(P,5.,4);n2=vn(P,11,7);n3=vn(P,1.6,2);rip=.5*np.sin((z+tex)*15+1.6*n3)+.5*np.sin(a*24+2.2*n3)
    gm=np.clip(gk(a,z),0,1) if gk is not None else np.zeros(z.shape)
    L=-rd*.8+np.array([-.24,-.30,-.15]);L/=np.linalg.norm(L,axis=-1,keepdims=True);near=np.clip(1.6/(t+.4),0,1);n=n+(.12*rip*near*(1-gm))[...,None]*rd;n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-9
    df=np.clip((n*L).sum(-1),0,1);sp=df**24;fall=1/(1+.11*t**2)*np.clip(.40+.70*t,.45,1)
    v=(.10+.76*df)*fall+.085*np.sin((z+tex)*7.5+.6*n3)*fall*(1-gm)+.26*sp*fall+.03*n2*fall+.02;ves=(np.abs(n3*.8+.5*n1)<.035)&(gm<.5);v=v-.10*ves*fall-.05*(np.sin((z+tex)*7.5+.6*n3)<-.82)*fall*(1-gm)+.05*(np.abs(np.sin((z+tex)*7.5+.6*n3)-.9)<.06)*fall*(1-gm);v=v-.16*np.clip(np.hypot(FX/.72,FY/1.15)-.72,0,1)
    im=ramp(np.clip(v,0,.99),PAL,.75).astype(np.uint8)
    if gk is not None:
        w=v*1.05+.07*n1*fall+.05;g=ramp(np.clip(w,0,.99),GPL,.75).astype(np.uint8);k=gm>(np.tile(B8+.5,(66,38))[:H,:W]);im[k]=g[k];q_=k&(np.abs(n1)<.05)&(gm>.8);im[q_]=(im[q_]*np.array([.92,.60,.60])).astype(np.uint8);
    ed=np.abs(np.diff(t,axis=0,prepend=t[:1]))+np.abs(np.diff(t,axis=1,prepend=t[:,:1]));im[(ed>.20*np.maximum(t,.4))&(t<7)]=(20,3,12);im[t>=far*.97]=(8,2,6);return im,z

A0=(-2.5,-.9,.55,2.0);AW=(.27,.21,.30,.20);AH=(.20,.15,.25,.14);PH=(0,1.6,.4,2.7)
def cord(th,z,w,a0,h,ph,s):
    """beaded swollen vein along the pipe"""
    c=a0+.24*np.sin(z*1.9+ph)+.10*np.sin(z*4.1+ph);d=np.angle(np.exp(1j*(th-c)));b=(.80+.20*np.sin(z*3.3+ph*2.1))*s01(z,.8,3.8)*s;return np.sqrt(np.clip(1-(d/(w*(.75+.5*b)))**2,0,1))*h*b
def view_(cz,s=1.):
    def R(th,z):
        w=z+cz;b=np.maximum.reduce([cord(th,w,W,a,h,p,s) for a,W,h,p in zip(A0,AW,AH,PH)]);return 1.02-.10*s01(w,0,6)-.55*s01(w,6.2,8.6)-b+.02*np.sin(w*5)
    gk=lambda th,z:np.clip(np.maximum.reduce([cord(th,z+cz,W,a,h,p,s) for a,W,h,p in zip(A0,AW,AH,PH)])*16-.3,0,.85)
    return march(R,cz,cz,9.,gk)[0]
if __name__=='__main__':
    T0=time.time();cs=np.linspace(-1.5,2.4,18);o=[view_(z) for z in cs];pickle.dump(dict(im=o,cz=cs),open(A_+'tun.pkl','wb'),4);print(time.time()-T0);cv2.imwrite(T_+'tun.png',np.concatenate([o[i] for i in(0,6,11,17)],1)[...,::-1])
