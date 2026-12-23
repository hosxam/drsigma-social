"""ride up the inside of the right carotid; the small eye branch leaves to the right (forward), the big road goes on up to the brain"""
import sys;sys.path[:0]=['/home/claude/px/mesh']
import os
from skin import vn
sys.path.insert(0,'/home/claude/px')
from kit import *
import time
OUT='/home/claude/px/vid/crumb/a/tun.pkl'
PCx=lambda z:np.stack([.26*np.sin(.7*z)-.085*np.clip(z-4.6,0,9)**1.7,.20*np.sin(.55*z+.6)+.05*np.clip(z-4.6,0,9)**1.6],-1)
b0=np.array([*PCx(np.array(4.5)),4.5]);BR=b0+np.array([(0,0,0),(.62,-.06,.75),(1.45,-.16,1.42),(2.45,-.16,1.95),(3.5,-.02,2.45),(4.7,.1,3.2)]);BRr=np.array([.50,.46,.41,.35,.27,.15])
def dense(P,r,n=40):
    from scipy.interpolate import CubicSpline
    L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];q=np.linspace(0,L[-1],n);return CubicSpline(L,P)(q),np.interp(q,L,r),q
BP,Br,Bs=dense(BR,BRr,26)
def dbr(p):
    best=np.full(p.shape[:-1],1e9);S=np.zeros_like(best);C_=np.zeros(p.shape)
    for i in range(len(BP)-1):
        a,b=BP[i],BP[i+1];v=b-a;u=np.clip(((p-a)@v)/(v@v),0,1);q=a+u[...,None]*v;d=np.linalg.norm(p-q,axis=-1)-(Br[i]*(1-u)+Br[i+1]*u);k=d<best;best=np.where(k,d,best);S=np.where(k,Bs[i]+u*(Bs[1]),S);C_[k]=q[k]
    return best,S,C_
def G(p,full=False):
    z=p[...,2];g=1.0-.10*np.clip((z-5)/3,0,1)-np.linalg.norm(p[...,:2]-PCx(z),axis=-1);d,S,C_=dbr(p);h=-d;k=.09;m=np.clip(.5+.5*(h-g)/k,0,1);o=g*(1-m)+h*m+k*m*(1-m)
    return (o,h>g,S,C_) if full else o
X=(X_-150)/215;Y=(Y_-250)/215
PAL=hx('0c0410 260a1a 50101e 86202a b83c38 dc6a56 f4a07a fccca8 ffeeda')
# camera road: main axis, then into the branch
_z=np.linspace(.2,4.0,40);M1=np.stack([*PCx(_z).T,_z],-1);ROAD=np.concatenate([M1,BP[4:]]);
from scipy.ndimage import gaussian_filter1d
L_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(ROAD,axis=0),axis=1))];_q=np.linspace(0,L_[-1],240);RD=np.stack([np.interp(_q,L_,ROAD[:,i]) for i in range(3)],-1);RD=gaussian_filter1d(RD,6,axis=0,mode='nearest')
at=lambda s:np.array([np.interp(s,_q,RD[:,i]) for i in range(3)])
def cam(s):
    c=at(s);f=at(s+1.15)-c;f/=np.linalg.norm(f);r=np.cross([0,1,0],f);r/=np.linalg.norm(r);return c,r,np.cross(f,r),f
END=L_[-1]-2.15
def frame(s):
    c,r,u,f=cam(s);rd=X[...,None]*r+Y[...,None]*u+f;rd/=np.linalg.norm(rd,axis=-1,keepdims=True);h=2;rs=rd;t=np.full(X.shape,.02);act=np.ones(X.shape,bool)
    for i in range(60):
        if not act.any():break
        g=G(c+rs[act]*t[act][:,None]);t[act]+=np.clip(g*.8,.0,.8);ii=np.argwhere(act);dn=(g<.005)|(t[act]>9);act[tuple(ii[dn].T)]=False
    p=c+rd*t[...,None];e=.012;n=np.stack([G(p+np.array(d)*e)-G(p-np.array(d)*e) for d in((1,0,0),(0,1,0),(0,0,1))],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-9
    _,ib,S,C_=G(p,True);z=p[...,2];q=np.where(ib[...,None],p-C_,np.concatenate([p[...,:2]-PCx(z),0*z[...,None]],-1));a=np.arctan2(q[...,1],np.where(ib,q[...,2]*.6-q[...,0]*.8,q[...,0]));al=np.where(ib,S*1.5,z)
    n1=vn(p,17,4);n2=vn(p,34,7);n3=vn(p,2.2,2)
    rip=np.sin(al*24+1.6*n1)*.5+np.sin(a*26+2.5*n3)*.6
    L=-rd*.8+np.array([-.45,-.60,-.15]);L/=np.linalg.norm(L,axis=-1,keepdims=True);n=n+(.13*rip*np.clip(1.6/(t+.4),0,1))[...,None]*rd;n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-9;df=np.clip((n*L).sum(-1),0,1);sp=df**26;fall=1/(1+.13*t**2)*np.clip(.35+.75*t,.45,1)
    v=(.10+.80*df)*fall+.075*np.sin(al*10+n3)*fall+.24*sp*fall+.035*n2*fall+.02;v=v-.07*(np.abs(n1)<.07)*fall*np.clip(t*1.2,.3,1)
    im=ramp(np.clip(v,0,.99),PAL,.75);ed=np.abs(np.diff(t,axis=0,prepend=t[:1]))+np.abs(np.diff(t,axis=1,prepend=t[:,:1]));im[(ed>.16*np.maximum(t,.4))&(t<7)]=(10,3,10);return im.astype(np.uint8)
if __name__=='__main__':
    T0=time.time()
    if sys.argv[1]=='t':cv2.imwrite('/home/claude/px/vid/crumb/t/tun.png',np.concatenate([frame(z) for z in np.array([.05,.3,.45,.6,.75,1])*END],1)[...,::-1]);print(time.time()-T0,END)
    else:
        n=66;ss_=np.linspace(0,1,n)*END;pickle.dump(dict(im=[frame(z) for z in ss_],s=ss_),open(OUT,'wb'),4);print(time.time()-T0)
