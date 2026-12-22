"""Right inner ear as real 3D tubes (mm). Head frame: x = his left, y = up, z = front (right ear: lateral = -x).
Three canals in their true planes, common crus, utricle, saccule, cochlea. Glass posterior canal so the crystals can be seen."""
import numpy as np,cv2,functools
from kit import hx,B8
def Rx(a):a=np.radians(a);c,s=np.cos(a),np.sin(a);return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def Ry(a):a=np.radians(a);c,s=np.cos(a),np.sin(a);return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def Rz(a):a=np.radians(a);c,s=np.cos(a),np.sin(a);return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def slerp(A,B,k):
    from scipy.spatial.transform import Rotation as Q
    return A@Q.from_rotvec(Q.from_matrix(A.T@B).as_rotvec()*k).as_matrix()
q2=np.sqrt(.5);U=np.array([0,1.,0]);DP=np.array([-q2,0,-q2]);DA=np.array([-q2,0,q2])      # posterior canal runs back+out, anterior canal front+out
def spl(P,n):
    from scipy.interpolate import splprep,splev
    t,_=splprep(np.array(P,float).T,s=0,k=min(3,len(P)-1));u=np.linspace(0,1,400);X=np.array(splev(u,t)).T;L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(X,axis=0),axis=1))];return np.array([np.interp(np.linspace(0,L[-1],n),L,X[:,i]) for i in range(3)]).T
UT=np.array([0.,0.,0.])                       # utricle centre
CT=np.array([.9,4.3,-1.7]);CB=np.array([.55,1.5,-1.5])   # common crus top / bottom (medial, behind)
def arc(c,d,r,a0,a1,n=16):a=np.radians(np.linspace(a0,a1,n))[:,None];return c+r*(np.cos(a)*d+np.sin(a)*U)
# posterior: crus top -> up and back/out -> down -> back in to its ampulla low behind the utricle
cP=CT+DP*3.0+U*-1.2;PC=np.concatenate([[CB,(CB+CT)/2],arc(cP,DP,3.25,150,-138,15),[UT+[-.15,-2.0,-1.2]]]);PC=spl(PC,170)
cA=CT+DA*3.2+U*-.7;AC=np.concatenate([[CB,(CB+CT)/2],arc(cA,DA,3.35,150,-12,11),[UT+[-1.7,.75,1.5]]]);AC=spl(AC,150)
_h=lambda a,r:np.array([-1.0,.45,-.6])+r*(np.cos(np.radians(a))*np.array([-1,0,0])+np.sin(np.radians(a))*np.array([0,-.5,-.866]))
HC=np.concatenate([[UT+[-1.5,.15,1.1]],[_h(a,2.95) for a in np.linspace(-38,112,11)],[UT+[.2,-.25,-1.5]]]);HC=spl(HC,130)
# cochlea: 2.5 turns, front-medial-below, axis pointing front-out-down
_ax=np.array([-.62,-.28,.73]);_ax/=np.linalg.norm(_ax);_e1=np.cross(_ax,U);_e1/=np.linalg.norm(_e1);_e2=np.cross(_ax,_e1);cC=np.array([1.0,-2.7,3.9])
th=np.linspace(0,2*np.pi*2.5,190);f=th/th[-1];CO=cC+((2.65*(1-f)**.85+.32)[:,None])*(np.cos(-th+2.4)[:,None]*_e1+np.sin(-th+2.4)[:,None]*_e2)+(2.5*f)[:,None]*_ax
CO=np.concatenate([spl([UT+[.1,-1.7,1.0],(UT+[.1,-1.7,1.0]+CO[0])/2+[0,-.25,0],CO[0]],22)[:-1],CO]);
def rad(n,r,amp=None,at=0,wd=8):
    R=np.full(n,r,float)
    if amp:R+=amp*np.exp(-((np.arange(n)-at)/wd)**2)
    return R
RP=rad(170,.62,.52,164,9);RA=rad(150,.62,.52,143,9);RH=rad(130,.60,.50,6,8);RC=np.interp(np.linspace(0,1,len(CO)),[0,.12,1],[.75,1.02,.38])
UTP=spl([[.35,1.0,-1.1],[0,.2,-.2],[-.5,.15,.8],[-.9,.35,1.2]],14);UTR=np.array([1.0,1.1,1.2,1.3,1.35,1.4,1.45,1.45,1.4,1.35,1.3,1.2,1.1,1.0])
SAP=spl([[.1,-.6,.3],[.1,-1.2,.7],[.1,-1.7,1.1],[.1,-2.0,1.3]],8);SAR=np.full(8,1.05)
PARTS=dict(post=(PC,RP),ant=(AC,RA),hor=(HC,RH),coch=(CO,RC),utr=(UTP,UTR),sac=(SAP,SAR));ID=dict(post=1,ant=2,hor=3,coch=4,utr=5,sac=6)
CEN=np.array([-.6,.6,.2])
_st={}
def stamp(r):
    k=round(r*4)/4
    if k not in _st:
        n=int(np.ceil(k));y,x=np.mgrid[-n:n+1,-n:n+1].astype(float);d=(x*x+y*y)/(k*k);z=np.sqrt(np.clip(1-d,0,1));_st[k]=(n,d<1,x/k,-y/k,z)
    return _st[k]
def sweep(parts,R,s,cx,cy,w,h):
    """sphere-swept tubes -> depth, normal, id, param; camera looks along -z of R frame"""
    D=np.full((h,w),-1e9);N=np.zeros((h,w,3));I=np.zeros((h,w),np.int8);T=np.zeros((h,w))
    for nm in parts:
        P,Rr=PARTS[nm];q=(P-CEN)@R.T
        # subdivide so that stamps are under 1.2 px apart
        step=max(1,int(np.ceil(np.linalg.norm(np.diff(q[:,:2],axis=0),axis=1).max()*s/1.4)))
        if step>1:u=np.linspace(0,len(q)-1,(len(q)-1)*step+1);i0=np.arange(len(q));q=np.array([np.interp(u,i0,q[:,i]) for i in range(3)]).T;Rr=np.interp(u,i0,Rr)
        X=cx+q[:,0]*s;Y=cy-q[:,1]*s;Z=q[:,2]*s;L=len(q)
        for i in range(L):
            n,k,nx,ny,nz=stamp(max(1.,Rr[i]*s));x=int(round(X[i]));y=int(round(Y[i]));x0,y0=max(0,x-n),max(0,y-n);x1,y1=min(w,x+n+1),min(h,y+n+1)
            if x1<=x0 or y1<=y0:continue
            a=slice(y0-y+n,y1-y+n),slice(x0-x+n,x1-x+n);b=slice(y0,y1),slice(x0,x1);z=Z[i]+nz[a]*Rr[i]*s;m=k[a]&(z>D[b])
            D[b][m]=z[m];N[b][m]=np.stack([nx[a],ny[a],nz[a]],-1)[m];I[b][m]=ID[nm];T[b][m]=i/L
    for i in np.unique(I[I>0]):
        k=(I==i);kf=k.astype(np.float32);w_=cv2.GaussianBlur(kf,(0,0),1.6)+1e-6;Ns=np.stack([cv2.GaussianBlur((N[...,c]*kf).astype(np.float32),(0,0),1.6)/w_ for c in range(3)],-1);Ns/=np.linalg.norm(Ns,axis=-1,keepdims=True)+1e-9
        rim=N[...,2]<.35;N[k&~rim]=Ns[k&~rim]
    return D,N,I,T
Lk=np.array([-.48,.60,.64]);Lk/=np.linalg.norm(Lk);Hh=Lk+[0,0,1];Hh/=np.linalg.norm(Hh)
BONE=hx('1a1430 2e2650 4a3f74 6a5f98 8c84b6 aeaacf cfcfe4 e9ecf4 fbfdff ffffff')
PAL={1:hx('04262e 0a4650 126c74 1f9698 3fbdb4 7adccb b6f2e0 e6fff6 ffffff'),2:hx('0a1a44 142f70 224c9e 386fc6 5a96e2 88bcf4 b8dcfc e6f6ff ffffff'),3:hx('2e1050 4c1f7c 6e35a6 9250c8 b474e2 d29cf4 eac6fc faeaff ffffff'),4:BONE,5:hx('2a1634 48264e 6c3a6a 925284 b6709a d694b0 eebcc8 fce2e2 ffffff'),6:hx('2a1634 48264e 6c3a6a 925284 b6709a d694b0 eebcc8 fce2e2 ffffff')}
RED=hx('30040a 5c0812 8c0e1a b81c22 dc3428 f05a3c fc8258 ffaa80 ffd0a8 ffecd0');GREEN=hx('04281c 0a4a30 127048 1f9a5e 40c07a 76dc9c b2f2c4 e4ffee ffffff')
bb=lambda h,w:np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
def opaque(im,D,N,I,T,pal,lit=None,t=0.,flow=None):
    h,w=I.shape;m=I>0;df=np.clip(N@Lk,0,1);sp=np.clip(N@Hh,0,1);z=np.where(m,D,np.nan);lo,hi=np.nanmin(z),np.nanmax(z);dep=np.where(m,(D-lo)/(hi-lo+1e-6),0)
    v=.10+.50*df+.20*dep+.42*sp**40+.06*sp**10-.14*np.clip(.45-N[...,2],0,1);b=bb(h,w)
    for i in np.unique(I[m]):
        k=I==i;q=v
        if lit and i in lit:q=v+lit[i]
        if flow and i in flow:     # light bands running along the fluid
            q=q+.20*np.clip(np.sin(T*26-flow[i]),0,1)**3
        p=pal.get(i,BONE);im[k]=p[np.clip(np.floor(np.clip(q,0,.999)*len(p)+(b-.5)*.8),0,len(p)-1).astype(int)][k]
    e=np.zeros((h,w),bool);d=np.where(m,D,-1e6)
    for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):e|=m&((np.roll(d,(dy,dx),(0,1))-d>5))|(~m&np.roll(m,(dy,dx),(0,1)))
    im[e]=(10,5,20);return m|e
def glass(im,D,N,I,T,pal,t=0.,fill=.45,flow=None,front=True):
    """see-through canal: dark fluid body first (front=False), then rim + highlights over the crystals (front=True)"""
    h,w=I.shape;m=I>0;b=bb(h,w)
    if not front:
        v=.13+.24*(1-N[...,2])+.16*np.clip(-N@Lk,0,1)
        if flow is not None:v=v+.16*np.clip(np.sin(T*30-flow),0,1)**4*(N[...,2]>.5)
        im[m]=pal[np.clip(np.floor(np.clip(v,0,.999)*len(pal)+(b-.5)*.9),0,len(pal)-1).astype(int)][m]
        e=np.zeros((h,w),bool)
        for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):e|=~m&np.roll(m,(dy,dx),(0,1))
        im[e]=(6,8,20);return m|e
    r=N[...,2];rim=m&(r<.60);v=.42+.45*np.clip(N@Lk,0,1)+.1*(b-.5);im[rim]=pal[np.clip((v*len(pal)).astype(int),0,len(pal)-1)][rim]
    hl=m&(np.clip(N@Hh,0,1)**26+(b-.5)*.25>.80);im[hl]=pal[-1]
    s2=m&~hl&(np.clip(N@np.array([.5,-.5,.7]),0,1)**22>.80);im[s2]=pal[-4];return m
# --------------------------------------------- crystals: heavy beads creeping down the slope of the real canal
ROUTE=np.concatenate([[[-.2,-.55,.5],[0,-.5,-.2],[.2,.2,-.8],[.45,.9,-1.3]],PC[2:]]);_d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(ROUTE,axis=0),axis=1))];SL=_d[-1];SEND=SL-1.55    # cupula sits here
ROUTE=np.array([np.interp(np.linspace(0,SL,600),_d,ROUTE[:,i]) for i in range(3)]).T;TAN=np.gradient(ROUTE,axis=0);TAN/=np.linalg.norm(TAN,axis=1,keepdims=True)
at=lambda s:ROUTE[np.clip((np.asarray(s)/SL*599),0,599).astype(int)]
def simulate(Rt,t0,t1,s0,n=9,mob=9.,hz=120,seed=3,lo=.1):
    """Rt(t)-> head rotation; returns S[frame,n] arc positions sampled at hz"""
    r=np.random.default_rng(seed);m=mob*r.uniform(.72,1.25,n);s=np.asarray(s0,float)+np.zeros(n);O=[];N_=int((t1-t0)*hz)+2
    for i in range(N_):
        g=Rt(t0+i/hz).T@np.array([0,-1.,0]);k=np.clip((s/SL*599).astype(int),0,599);a=TAN[k]@g;s=s+m*np.sign(a)*np.sqrt(np.abs(a))*np.clip(np.abs(a)*12,0,1)/hz
        # beads cannot overlap: gentle spread
        o=np.argsort(s);so=s[o]
        for _ in range(2):
            d=np.diff(so);p=np.clip(.17-d,0,1)*.5;so[:-1]-=p;so[1:]+=p
        s[o]=so;s=np.clip(s,lo,SEND);O.append(s.copy())
    O=np.array(O);return lambda t:O[int(np.clip((t-t0)*hz,0,N_-1))]
CRY=hx('5a4a30 8c7648 bca264 e2cc8c f6eab8 fffbe4 ffffff')
def crystal(im,x,y,r,a,seed=0,glint=0.):
    """calcite otolith: barrel with pointed three-faced ends"""
    c,s=np.cos(a),np.sin(a);f=lambda u,v:(x+(u*c-v*s)*r,y+(u*s+v*c)*r);P=[(-1.35,0),(-.75,-.62),(.75,-.62),(1.35,0),(.75,.62),(-.75,.62)];pl=lambda q:np.round([f(*p) for p in q]).astype(np.int32)
    if r<2.2:
        x,y=int(round(x)),int(round(y));im[max(0,y-1):y+2,max(0,x-1):x+2]=(60,44,24);im[y:y+1,max(0,x-1):x+1]=(255,244,200);return
    cv2.fillPoly(im,[pl(P)],tuple(map(int,CRY[3])));up=1 if s*0-c<0 else -1
    cv2.fillPoly(im,[pl([(-1.35,0),(-.75,-.62*up),(.75,-.62*up),(1.35,0),(.75,-.12*up),(-.75,-.12*up)])],tuple(map(int,CRY[5])));cv2.fillPoly(im,[pl([(-.75,.62*up),(.75,.62*up),(.75,.25*up),(-.75,.25*up)])],tuple(map(int,CRY[1])))
    if r>4:
        for q in(-.75,.75):cv2.line(im,tuple(pl([(q,-.62)])[0].tolist()),tuple(pl([(q,.62)])[0].tolist()),tuple(map(int,CRY[2])),1)
    cv2.polylines(im,[pl(P)],True,(44,30,18),1)
    if glint>0:
        x,y,g=int(x),int(y),int(2+glint*7);im[max(0,y-g):y+g+1,x]=(255,255,255);im[y,max(0,x-g):x+g+1]=(255,255,255)
def draw(im,R,s,cx,cy,S=None,pal=None,lit=None,t=0.,flow=None,r=3.6,glint=-1,cup=0.,ghost=0.,hide=(),front=False,gcol=(26,30,58)):
    """whole labyrinth into canvas im. R: head->camera rotation. S: crystal arc positions. ghost: fade everything but the posterior canal + utricle"""
    h,w=im.shape[:2];pal=pal or PAL;cx,cy=round(cx),round(cy);ps=[p for p in('ant','hor','coch','sac') if p not in hide];key=(np.round(R,3).tobytes(),round(s,2),cx,cy,h,w,tuple(ps))
    if key not in _B:
        if len(_B)>60:_B.pop(next(iter(_B)))
        _B[key]=(sweep(ps,R,s,cx,cy,w,h),sweep(['utr'],R,s,cx,cy,w,h),sweep(['post'],R,s,cx,cy,w,h))
    A,Ut,G=_B[key];pr=lambda q:((lambda z:(cx+z[...,0]*s,cy-z[...,1]*s,z[...,2]*s))((np.asarray(q)-CEN)@R.T))
    DA,NA,IA_,TA=A;m=IA_>0;DU,NU,IU,TU=Ut;u=(IU>0)&(DU>DA) if not ghost else IU>0
    o=im.copy();am=opaque(o,DA,NA,IA_,TA,pal,lit,t,flow)
    if ghost:o[am]=(o[am]*(1-ghost)+np.array(gcol)*ghost).astype(np.uint8)
    im[am]=o[am];o=im.copy();opaque(o,DU,NU,IU,TU,pal,lit,t);ue=cv2.dilate(u.astype(np.uint8),np.ones((3,3),np.uint8))>0;ue&=(IU>0)|~m|(ghost>0)|(DU>DA);im[ue]=o[ue]
    top=np.maximum(np.where(m,DA,-1e9) if not ghost else -1e9,np.where((IU>0)&(not front),DU-(6 if ghost else 0),-1e9));k=(G[2]>0)&(G[0]>top-.25*s);kk=cv2.dilate(k.astype(np.uint8),np.ones((3,3),np.uint8))>0;kk&=(G[2]==0)|k;kk&=k|(G[0]<-1e8)&(top<-1e8)|(ghost>0)
    lay=im.copy();glass(lay,*G,pal[1],t,flow=(flow or {}).get(1),front=False);im[kk]=lay[kk]
    kk_=int(np.clip((SEND+.35)/SL*599,0,599));tn=(R@TAN[kk_])[:2]*[1,-1];x,y,_=pr(ROUTE[kk_]);n_=np.array([-tn[1],tn[0]]);nl=np.linalg.norm(n_)+1e-6;n_/=nl;L_=.95*s;b=cup*s*.9;pts=np.array([[x+n_[0]*q*L_+tn[0]*b*(1-q*q),y+n_[1]*q*L_+tn[1]*b*(1-q*q)] for q in np.linspace(-1,1,9)]);lay=im.copy()
    for th_,c in((max(3,int(s*.36)),(70,16,44)),(max(2,int(s*.22)),(244,120,170)),(1,(255,214,230))):cv2.polylines(lay,[np.round(pts).astype(np.int32)],False,c,th_)
    im[k]=lay[k]
    f=im.copy();glass(f,*G,pal[1],t,front=True);im[k]=f[k]
    if S is not None:
        x,y,z=pr(at(S))
        for i in np.argsort(z):crystal(im,x[i]+np.sin(i*7.3)*.16*s,y[i]+np.cos(i*4.1)*.16*s,r*(1+.2*np.sin(i*3.7)),i*1.3+S[i]*2.2,i,glint if glint>0 and i==2 else 0.)
    return pr
_B={}
LAT=Ry(90)   # camera on his right side: front of head = viewer's right
