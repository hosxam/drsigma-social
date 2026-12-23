"""inside the food pipe (ray marched): the ride behind a bite, and the narrow place"""
import sys;sys.path[:0]=['/home/claude/px/mesh','/home/claude/px']
import os
from skin import vn
from kit import *
import json,time
A_='/home/claude/px/vid/steaksoup/a/';T_='/home/claude/px/vid/steaksoup/t/'
FX=(X_-150)/215;FY=(Y_-245)/215
PAL=hx('14040e 330c1e 5c1a30 8c3044 b84e5c d87678 ee9f98 fac8b8 ffe8d8')
GPL=hx('1e0a14 4a2230 7a4450 a86e70 cc9890 e4bcaa f2d8c4 fcf0e0 ffffff')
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
    L=-rd*.8+np.array([-.45,-.60,-.15]);L/=np.linalg.norm(L,axis=-1,keepdims=True);near=np.clip(1.6/(t+.4),0,1);n=n+(.12*rip*near*(1-gm))[...,None]*rd;n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-9
    df=np.clip((n*L).sum(-1),0,1);sp=df**24;fall=1/(1+.11*t**2)*np.clip(.40+.70*t,.45,1)
    v=(.10+.76*df)*fall+.085*np.sin((z+tex)*7.5+.6*n3)*fall*(1-gm)+.26*sp*fall+.03*n2*fall+.02;ves=(np.abs(n3*.8+.5*n1)<.035)&(gm<.5);v=v-.10*ves*fall-.05*(np.sin((z+tex)*7.5+.6*n3)<-.82)*fall*(1-gm)+.05*(np.abs(np.sin((z+tex)*7.5+.6*n3)-.9)<.06)*fall*(1-gm);v=v-.16*np.clip(np.hypot(FX/.72,FY/1.15)-.72,0,1)
    im=ramp(np.clip(v,0,.99),PAL,.75).astype(np.uint8)
    if gk is not None:
        w=v*1.05+.07*n1*fall+.05;g=ramp(np.clip(w,0,.99),GPL,.75).astype(np.uint8);k=gm>(np.tile(B8+.5,(66,38))[:H,:W]);im[k]=g[k];q_=k&(np.abs(n1)<.05)&(gm>.8);im[q_]=(im[q_]*np.array([.92,.60,.60])).astype(np.uint8);
    ed=np.abs(np.diff(t,axis=0,prepend=t[:1]))+np.abs(np.diff(t,axis=1,prepend=t[:,:1]));im[(ed>.20*np.maximum(t,.4))&(t<7)]=(20,3,12);im[t>=far*.97]=(8,2,6);return im,z
def star(A,th,z):
    """soft tube: deep folds when small, nearly round when stretched"""
    f=np.clip((1.0-A)/.75,0,1);return A*(1+f*.20*np.cos(5*th+.5*np.sin(z*.8)))
def ride(q):
    """q = seconds since the first tunnel frame; J = event times"""
    adv=np.interp(q,[0,J['arr'],J['open'],J['slide'],J['end']],[0,2.2,3.4,4.6,7.2]);st=.5*math.sin(math.pi*min(1,max(0,(q-J['str'])/.9)))
    zl=np.interp(q,[J['arr']-.02,J['arr']+.55,J['open']+.45,J['slide'],J['slide']+.35,J['end']],[.35,2.0,2.15,2.35,3.0,7.5]);am=0 if q<J['arr'] else np.interp(q,[J['arr'],J['arr']+.4,J['open'],J['open']+.55],[.9,.30,.26,.95])
    def R(th,z):
        A=.98-.62*s01(z,.6,5.0)+.07*np.sin(z*3.4-q*5.5)*s01(z,.5,1.5)+st*s01(z,.3,2.2)*1.15
        if am>0:A=np.maximum(A,.30+am*.62*np.exp(-((z-zl)/.62)**2))
        if q>J['slide']:A=A-.0*z
        return star(np.clip(A,.30,1.25),th,z)
    im,z=march(R,adv,adv,8.5);return im,z,zl,adv
_g=np.random.default_rng(11);NT,NZ=10,24;JX=_g.uniform(.15,.85,(NZ,NT));JZ=_g.uniform(.15,.85,(NZ,NT));JR=_g.uniform(.55,1.0,(NZ,NT))
def nod(th,z):
    """lumpy surface: height 0..1 of round knobs"""
    u=(th/(2*np.pi)%1)*NT;w=z/.36;i=np.floor(u).astype(int);j=np.floor(w).astype(int);h=np.zeros(np.broadcast(u,w).shape)
    for dj in(-1,0,1):
        for di in(-1,0,1):
            a,b=(i+di)%NT,(j+dj)%NZ;d2=((u-i-di-JX[b,a])**2+(w-j-dj-JZ[b,a])**2)/(.80*JR[b,a])**2;h=np.maximum(h,np.sqrt(np.clip(1-d2,0,1))*JR[b,a])
    return h
def hole(q,seed=0):
    """q: free radius at the narrow place; the mass sits mostly on one side, then goes all the way round"""
    g=float(np.clip((.95-q)/.80,0,1));g1=min(1,g*3)
    def prof(z):return s01(z,1.55,2.35)*(1-s01(z,3.0,4.2))
    def side(th):return np.clip(.62+.62*np.cos(th-.75)+g*.95,0,1)
    def R(th,z):
        p=prof(z)*side(th);off=(.05+.16*g)*np.cos(th-.75+np.pi);tgt=np.maximum(q*(1+.10*np.cos(2*th+.7))+off*(q>.05)*min(1,q*2.4),q*.62)
        base=.98-.10*s01(z,.5,2.5)-.25*s01(z,4.2,7.)+.035*np.sin(z*6+.6)
        return base*(1-p)+tgt*p
    def kn(x,y,z,f,o):return np.abs(np.sin(f*x+1.3*np.sin(f*.6*z+o))*np.sin(f*y+o+1.1*np.sin(f*.7*x))*np.sin(f*.9*z+2*o+1.2*np.sin(f*.5*y)))**.45
    def dsp(x,y,z,th):
        p=np.clip(prof(z)*side(th)*1.7,0,1);return p*g1*(.17*(kn(x,y,z,7.,.6)-.45)+.075*(kn(x,y,z,15.,2.)-.45))*(.45+.7*q)
    gk=lambda th,z:(prof(z)*side(th)*2.8-.45+.16*np.sin(4*th+z*5)+.10*np.sin(9*th-z*7))*min(1,g*5)
    return march(R,.6,.6,8.5,gk,dsp)
J=json.load(open(A_+'../J.json'))
if __name__=='__main__':
    T0=time.time()
    if sys.argv[1]=='t':
        a=[ride(q)[0] for q in(.3,J['str']+.45,J['arr']+.5,J['open']+.5,J['slide']+.6)];b=[hole(q)[0] for q in(.8,.62,.40,.24,.11)];cv2.imwrite(T_+'tun.png',np.concatenate([np.concatenate(a,1),np.concatenate(b,1)],0)[...,::-1]);print(time.time()-T0)
    else:
        n=int(J['end']*12)+2;o=[ride(i/12) for i in range(n)];qs=np.concatenate([np.linspace(.86,.62,5),np.linspace(.58,.40,5),np.linspace(.37,.22,4),np.linspace(.20,.11,4)])
        pickle.dump(dict(ride=[a[0] for a in o],rz=[a[1].astype('f2') for a in o],zl=[a[2] for a in o],adv=[a[3] for a in o],hole=[tuple(x.astype('f2') if i else x for i,x in enumerate(hole(q))) for q in qs],qs=qs),open(A_+'tun.pkl','wb'),4);print(time.time()-T0)
