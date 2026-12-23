"""the fork of his right carotid, cut open. left = internal (eye and brain), right = external. front of the neck is to the right"""
from geo import *
X,Y=X_,Y_
def axis(P,R):
    d,u=polyd(X,Y,P);return d-np.interp(u,np.linspace(0,1,len(R)),R)
CC=bez([(156,580),(150,450),(152,335)],10);IC=bez([(148,345),(118,300),(84,215),(104,120),(84,-40)],24);EC=bez([(158,345),(186,300),(228,215),(214,100),(232,-40)],20)
d1=axis(CC,[45,45,47]);d2=axis(IC,[46,45,46,42,37,34,33,33]);d3=axis(EC,[38,31,27,25,24,24])
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
DL=smin(smin(d1,d2,14),d3,10)
LUM=DL<0
def edge_(m):
    return m&~er(m)
def _base():
    n=noise(H,W,3,3);nb=noise(H,W,14,5)
    fat,=[cells(H,W,17,15,hx('1c1230 2c1c48 402a62 583c80 7454a0'),(10,6,20),seed=4,jit=.4)][:1]
    fat=fat[0] if isinstance(fat,tuple) else fat
    im=np.asarray(fat).astype(np.uint8).copy()
    im=np.clip(im*np.clip(.62+.16*nb[...,None],.4,1.),0,255).astype(np.uint8)
    adv=(DL>=25)&(DL<37);v=.46+.22*np.sin(DL*1.3+1.5*n+Y*.06)+.10*n+.1*np.cos(Y*.2+nb*3);im[adv]=ramp(np.clip(v,0,.99),hx('3a2410 6a451c 9a6c2c c69644 e6c070 f8e2a6'),.8)[adv]
    med=(DL>=6)&(DL<25);v=.50+.16*np.sin(DL*1.02+.8*n)+.09*n-.012*(DL-14)+.10*np.sin(Y*.35+X*.12+2*nb)*(np.sin(DL*1.02)>0);im[med]=ramp(np.clip(v,0,.99),hx('3a0a18 6a1424 96243a be3c44 dc5c54 f28672 fdb49a'),.8)[med]
    inn=(DL>=0)&(DL<6);v=.62-.05*DL+.10*np.sin(Y*.55+X*.2);im[inn]=ramp(np.clip(v,0,.99),hx('8a3448 c2606a e89a92 fbc8b4 ffe8da'),.7)[inn]
    for a in(6,25,37):im[np.abs(DL-a)<.7]=(34,8,20)
    v=np.clip(.40+.006*np.clip(-DL,0,40)+.05*noise(H,W,9,8)-.16*np.exp(DL/5.),0,.99);im[LUM]=ramp(v,hx('16040c 2a0712 440b1a 641222 86202c a83238'),.85)[LUM]
    im[np.abs(DL)<.9]=(30,6,14);return im
BASE=_base()
# left wall of the inner road, row by row, and the free lumen
YY=np.arange(H);XL=np.array([np.flatnonzero(LUM[y])[0] if LUM[y].any() else 0 for y in YY]).astype(float)
def _split():
    A=np.zeros(H);B=np.zeros(H);C_=np.zeros(H);D=np.zeros(H);last=None
    for y in range(H):
        k=np.flatnonzero(LUM[y]);br=np.flatnonzero(np.diff(k)>1)
        if len(br):A[y],B[y],C_[y],D[y]=k[0],k[br[0]],k[br[0]+1],k[-1];last=(B[y]+C_[y])/2
        else:A[y],D[y]=k[0],k[-1];B[y]=C_[y]=-1
    y0=np.flatnonzero(B<0)[0];tip=(B[y0-1]+C_[y0-1])/2
    for y in range(y0,H):q=min(1,(y-y0)/60);m=lp(tip,A[y]+.62*(D[y]-A[y]),q);B[y]=C_[y]=m
    return A,B,C_,D,y0
IA_,IB_,EA_,EB_,YT=_split()
PY0,PH=236,1.
def thick(g):return g*52*np.exp(-np.abs((YY-PY0)/58.)**2.6)
_co=cells(H,W,11,10,hx('8a5a14 b88422 dcae3a f4d468 fff0a8'),(96,58,14),seed=9,jit=.42);_co=(_co[0] if isinstance(_co,tuple) else _co).astype(np.uint8)
CR1=(None,)
def plaque(g,notch=0.):
    """g 0..1 grown over the years; notch = the raw hole left by the first crumb"""
    im=BASE.copy();T=thick(g);s=X-XL[:,None];q=T[:,None]-s;pl=(q>0)&(T[:,None]>2.5)&(DL<7*np.clip(T[:,None]/14,0,1))&(Y>120)&(Y<350)&(X<XL[:,None]+60)
    if g<.02:return im,T
    wob=2.2*noise(H,W,5,11);pl&=(q+wob>0)|(DL>-3)
    hole=np.hypot((X-HOLE[0])/15.,(Y-HOLE[1])/13.)<notch if notch>0 else np.zeros((H,W),bool)
    im[pl]=_co[pl];r=np.random.default_rng(6)
    for i in range(16):
        y=r.uniform(PY0-44,PY0+46);t=float(np.interp(y,YY,T));x=XL[int(y)]+r.uniform(-2,max(1,t-15));a=r.uniform(-.7,.7)+1.2
        if t>17:
            m=np.zeros((H,W),np.uint8);cv2.ellipse(m,(int(x),int(y)),(6,1),math.degrees(a),0,360,1,-1);m=(m>0)&pl;im[m]=(255,252,232)
    sh=pl&(DL<0)&(s<6);im[sh]=(im[sh]*.8).astype(np.uint8)
    cap=pl&(q<7)&(DL<0);v=.66-.05*q+.16*np.sin(Y*.5+q);im[cap]=ramp(np.clip(v,0,.99),hx('8a4038 c07458 e6a67e fad4aa fff0d6'),.7)[cap]
    e=(dil(pl)&~pl)&LUM;im[e]=(28,8,12)
    if notch>0:
        k=hole&(pl|e);im[k]=ramp(np.clip(.35+.2*noise(H,W,2,4)+.02*(X-HOLE[0]),0,.99),hx('3a0610 7a1018 b8242a e4503c ffa060'),.8)[k];k=dil(hole)&~hole&pl;im[k]=(90,14,18)
        out=hole&(s>T[:,None]-4)&LUM;im[out]=(68,18,34)
    return im,T
HOLE=(0,0)
T1=thick(1.);HY=214;HOLE=(float(XL[HY]+T1[HY]-6),HY);HOLE2=(float(XL[252]+T1[252]-7),252)
def crumb_():
    s=48;y,x=np.mgrid[0:s,0:s].astype(float);a=np.arctan2(y-24,x-24);r=np.hypot(x-24,y-24);R=17+2.4*np.sin(a*3+1)+1.8*np.sin(a*5+2)+1.*np.sin(a*9);m=r<R;c=_co[150:150+s,120:120+s].copy()
    v=np.clip(.60+.35*(-(x-24)*.5-(y-24)*.75)/18+.10*noise(s,s,2,3),0,.99);im=ramp(v,hx('6a3a0c a06a18 d09c2c f0c850 fff0a0 fffbe0'),.7).astype(np.uint8);seam=(c.sum(-1)<330);im[seam]=(im[seam]*.62).astype(np.uint8)
    red=m&(x>30+3*np.sin(y*.6));im[red]=ramp(v,hx('5a0a14 981c22 d03c34 f47a58'),.7)[red];im[m&(r>R-1.6)]=(52,22,8);return im,m
CRB=crumb_()
def crumb(v,x,y,s,rot,glow=0.,t=0.):
    """s = size in pixels on the given canvas"""
    h,w=v.shape[:2]
    if glow>0:
        xx,yy=np.ogrid[0:h,0:w];d=np.hypot(yy-x,xx-y);R=s*.95+3*math.sin(t*9);q=(d<R)&(BB(h,w)<glow*(1.1-d/R));v[q]=np.clip(v[q]*.5+np.array([255,214,110])*.55,0,255).astype(np.uint8)
    im,m=CRB;sc=s/36.;A=cv2.getRotationMatrix2D((24,24),rot,sc);A[0,2]+=x-24;A[1,2]+=y-24;a=cv2.warpAffine(im,A,(w,h),flags=0);k=cv2.warpAffine(m.astype(np.uint8),A,(w,h),flags=0)>0;v[k]=a[k]
from kit import RB as _RB
RCS=[[cv2.resize(q,(z,z),interpolation=0) for q in _RB[0]] for z in(13,17,21)]
_r=np.random.default_rng(8);CEL=[(_r.uniform(),_r.uniform(),_r.integers(3),_r.integers(8),_r.uniform(.8,1.2)) for i in range(100)]
def flow(im,t,T,rate=1.,skip=None):
    for p,u,z,j,sp in CEL:
        q=(p+t*.42*rate*sp)%1;y=H+16-q*(H+34);iy=int(cl(y,0,H-1));a,b,c_,d=IA_[iy]+T[iy],IB_[iy],EA_[iy],EB_[iy];pad=[7,9,11][z]
        if y>YT:
            f=cl((y-YT)/130.);X0,X1=a,d;full=a+pad+u*(d-a-2*pad)
            x=a+pad+u/.62*(b-a-2*pad) if u<.62 else c_+pad+(u-.62)/.38*(d-c_-2*pad);x=lp(x,full,f)
        elif u<.62:x=a+pad+u/.62*max(0,b-a-2*pad)
        else:x=c_+pad+(u-.62)/.38*max(0,d-c_-2*pad)
        M.spr(im,RCS[z][int(j+t*5)%8],x,y+3*math.sin(t*3+j))
_PC={}
def scene(t,g,notch=0.,rate=1.,flowing=True):
    k=(round(g*20)/20,round(notch*4)/4)
    if k not in _PC:_PC[k]=plaque(*k)
    im,T=_PC[k];im=im.copy()
    if flowing:flow(im,t,T,rate)
    return im
if __name__=='__main__':
    o=[scene(.3,.1),scene(.4,.55),scene(1,1.),scene(1.2,1.,1.)];crumb(o[2],*HOLE,28,0);crumb(o[3],HOLE[0]+20,170,28,50,.8,1.);cv2.imwrite('/home/claude/px/vid/crumb/t/fork.png',np.concatenate(o,1)[...,::-1])
