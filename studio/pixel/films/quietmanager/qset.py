"""painted places for quietmanager"""
import sys;sys.path.insert(0,"/home/claude/px");sys.path.insert(0,"/home/claude/px/vid/quietmanager")
from kit import *
import kit
from scipy.ndimage import gaussian_filter,distance_transform_edt
Q_='/home/claude/px/vid/quietmanager/';A_=Q_+'a/'
X,Y=X_,Y_;TL=np.tile(B8+.5,(300,60))
def pk(n):return pickle.load(open(A_+n+'.pkl','rb'))
def cache(f,fn):
    p=A_+f+'.pkl'
    if not os.path.exists(p):pickle.dump(fn(),open(p,'wb'))
    return pickle.load(open(p,'rb'))
def dz(h,w):return TL[:h,:w]
def viewT(im,cx,cy,z,rot=0.):
    h_,w_=im.shape[:2];w,h=VW/z,VH/z;cx=cl(cx,w/2,w_-w/2);cy=cl(cy,h/2,h_-h/2);A=np.array([[1/z,0,cx-w/2],[0,1/z,cy-h/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:(int((x-cx+w/2)*z),int((y-cy+h/2)*z)))
def paste(im,a,m,x0,y0):
    x0,y0=int(x0),int(y0);h,w=m.shape;H_,W_=im.shape[:2];a0,b0,a1,b1=max(0,-y0),max(0,-x0),min(h,H_-y0),min(w,W_-x0)
    if a0>=a1 or b0>=b1:return
    q=im[y0+a0:y0+a1,x0+b0:x0+b1];k=m[a0:a1,b0:b1];q[k]=a[a0:a1,b0:b1][k]
def spr(im,d,x,y,sc=1.,rot=0.,anchor=None,al=None,shade=True):
    """scaled/rotated sprite whose anchor (sprite px) lands on x,y; works on any canvas; soft shadow"""
    a,m=d['im'],d['m'];h,w=m.shape;ax,ay=anchor if anchor else (w/2,h/2);H_,W_=im.shape[:2];A=cv2.getRotationMatrix2D((ax,ay),rot,sc);A[0,2]+=x-ax;A[1,2]+=y-ay
    aa=cv2.warpAffine(a,A,(W_,H_),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(W_,H_),flags=0)>0
    if al is not None:mm&=dz(H_,W_)<al
    if shade:s=np.roll(np.roll(mm,7,0),6,1)&~mm&(dz(H_,W_)<.7);im[s]=(im[s]*.5).astype(np.uint8)
    im[mm]=aa[mm];return mm
GHP=hx('04122a 08244a 0e3e70 1a629a 3090c4 66c2e4 b0ecfa f2ffff')
def glass(d,gain=.62,dim=None):
    a=d['im'];h,w=d['m'].shape;g=(a.astype(float)@np.array([.3,.59,.11]))/255.;z=GHP[np.clip(np.floor(np.clip(g*gain,0,.99)*8+(dz(h,w)-.5)*.8),0,7).astype(int)].astype(np.uint8);m=d['m'];e=m&(cv2.erode(m.astype(np.uint8),np.ones((3,3)))==0);z[e]=(150,240,255);return dict(im=z,m=m)
# ------------------------------------------------------------- inside the factory: thyroid follicles
def _foll():
    r=np.random.default_rng(11);pts=[]
    for j in range(-1,6):
        for i in range(-1,4):pts.append((i*112+(j%2)*56+r.uniform(-17,17)+4,j*98+r.uniform(-15,15)+34,r.uniform(.86,1.16)))
    D=np.stack([np.hypot(X-a,(Y-b)*1.06)*c for a,b,c in pts]);s=np.sort(D,0);g=gaussian_filter((s[1]-s[0])/2,2.2);ins=g>8.5;e=distance_transform_edt(ins)-distance_transform_edt(~ins);e=gaussian_filter(e,.8);idx=D.argmin(0)
    n1,n2,n3=noise(H,W,1.2,3),noise(H,W,6,4),noise(H,W,20,5);im=ramp(np.clip(.40+.16*n2+.08*n1+.12*np.sin((X+Y*.6)/5+3*n3),0,.99),hx('2a0a30 481648 6a2a5e 8e4474 b46a8c d898a8'),.8).astype(np.uint8)
    # capillary along the seams
    c=(s[1]-s[0])/2;c=gaussian_filter(c,1.6);k=c<5.2;im[k]=(46,6,22);k=c<4.2;im[k]=ramp(np.clip(.72-.13*c+.05*n1,0,.99),hx('5a0c1c 8e1a28 c03634 e05e4c f68c70 ffc2a4'),.6)[k]
    r2=np.random.default_rng(4)
    for i in range(260):
        x,y=int(r2.integers(4,W-4)),int(r2.integers(4,H-4))
        if -6<e[y,x]<-1.5 and c[y,x]>5.5:cv2.ellipse(im,(x,y),(3,1),int(r2.integers(180)),0,360,(60,16,70),-1)
    # epithelium: one row of block cells, each with a round nucleus
    R=15.;k=(e>-1.6)&(e<=0);im[k]=(40,8,34);nuc=np.zeros((H,W),bool);col=np.array(im);th=np.zeros((H,W));pr=np.zeros((H,W))
    for q in range(len(pts)):
        z=(idx==q)&(e>0)
        if z.sum()<300:continue
        ys,xs=np.nonzero(z);cx,cy=xs.mean(),ys.mean();rr=np.sqrt(z.sum()/np.pi);a=np.arctan2(Y-cy,X-cx);n=max(12,int(2*np.pi*(rr-7)/12.5));u=(a/(2*np.pi)*n)%1;ci=np.floor(a/(2*np.pi)*n).astype(int)+n;rv=np.random.default_rng(q).uniform(-1,1,3*n+3);th=np.where(z,u,th);pr=np.where(z,rv[ci%len(rv)],pr)
    k=(e>0)&(e<=R+1.2*pr);v=.62+.10*pr-.020*(e-4)-.16*(np.abs(th-.5)>.40)+.05*n1;im[k]=ramp(np.clip(v,0,.99),hx('6a2050 963a68 c05e80 dc8a98 f2b8b4 fcdcd0'),.7)[k];k2=k&((th<.075)|(th>.925));im[k2]=(98,26,70)
    d=np.hypot((th-.5)*12.5,e-6.8-.8*pr);k2=k&(d<3.9);im[k2]=(58,12,72);k2=k&(d<3.);im[k2]=(112,46,130);k2=k&(np.hypot((th-.5)*12.5+1,e-6)<1.2);im[k2]=(206,150,206)
    lim=R+1.2*pr;k=(e>lim)&(e<=lim+1.4);im[k]=(70,14,44)
    # colloid: honey, scalloped where it is being eaten
    q=e-lim-1.4;k=q>0;v=.44+.010*np.clip(q,0,30)+.07*n3+.03*n1+.10*np.sin((X*.5+Y)/9+2*n3)*.4;im[k]=ramp(np.clip(v,0,.99),hx('8a3a1a b65c20 dc862c f2ac44 fccf74 fff0b8'),.8)[k];sc_=k&(q<5.5)&(np.abs(((th*2)%1)-.5)<.28);im[sc_&(q<4.6)]=(255,238,206);im[sc_&(q>=4.6)]=(190,104,48)
    # bead courses: out of a cell, into the seam, along it
    gy,gx=np.gradient(gaussian_filter(c,2));P=[];r3=np.random.default_rng(8)
    ys,xs=np.nonzero((e>8)&(e<11)&(X>12)&(X<W-12)&(Y>30)&(Y<H-20))
    for _ in range(90):
        i=r3.integers(len(ys));x,y=float(xs[i]),float(ys[i]);T=[(x,y)];dr=None
        for s_ in range(150):
            xi,yi=int(cl(x,0,W-1)),int(cl(y,0,H-1));G=np.array([gx[yi,xi],gy[yi,xi]]);l=np.linalg.norm(G)+1e-6;G/=l
            if c[yi,xi]>3.2 and dr is None:x-=G[0]*1.6;y-=G[1]*1.6
            else:
                t=np.array([-G[1],G[0]]);
                if dr is None:dr=t if t[1]<0 else -t
                if t@dr<0:t=-t
                dr=dr*.8+t*.2+np.array([0,-.03]);dr/=np.linalg.norm(dr);x+=dr[0]*2.0-G[0]*max(0,c[yi,xi]-1.5)*.35;y+=dr[1]*2.0-G[1]*max(0,c[yi,xi]-1.5)*.35
            T.append((x,y))
        P.append(np.array(T,np.float32))
    return dict(im=im,P=P)
FOL=cache('fol',_foll)
# ------------------------------------------------------------- ultrasound of the neck, across, skin on top
def _usm():
    n2,n3=noise(H,W,5,21),noise(H,W,16,22);v=.34+.05*n3+.05*np.sin((Y+4*np.sin(X/40.))/3.1)*(Y<190);E=lambda x,y,a,b,r=0:np.hypot(((X-x)*math.cos(r)+(Y-y)*math.sin(r))/a,((Y-y)*math.cos(r)-(X-x)*math.sin(r))/b)
    v=np.where(Y<74+3*np.sin(X/50.),.62+.05*n2,v);v=np.where((Y>=74)&(Y<104),.30+.10*np.sin(X/7.+n3*2)*np.sin(Y/2.),v)
    for y0,a in((112,.55),(150,.40),(176,.62)):v=np.where(np.abs(Y-y0-9*((X-150)/150)**2*(1 if y0>120 else .3)+2*n3)<1.7,a,v)
    st=(Y>116+9*((X-150)/150)**2*.3)&(Y<174+9*((X-150)/150)**2);v=np.where(st,.28+.07*np.sin(X/3.+Y/9.)+.03*n2,v)
    lob=np.minimum(E(88,238,50,52,.12),E(212,238,50,52,-.12));ist=(np.abs(X-150)<52)&(np.abs(Y-200-.004*(X-150)**2)<11);g=(lob<1)|ist;v=np.where(g,.66+.035*n2+.03*n3,v);ed=(np.abs(lob-1)<.035)&~ist;v=np.where(ed&(Y<262),.80,v)
    tr=E(150,258,38,40);v=np.where(tr<1,.05+.18*np.exp(-((Y-232)%13-6)**2/6)*np.clip((300-Y)/70,0,1),v);v=np.where((np.abs(tr-1)<.10)&(Y<262),.95,v);v=np.where((np.abs(X-150)<34+(Y-258)*.08)&(Y>272),.05+.015*n2,v)
    for x in(22,278):
        c=E(x,262,21,21);v=np.where(c<1.22,.72,v);v=np.where(c<1,.02,v);v=np.where((np.abs(X-x)<13)&(Y>284)&(Y<400),v+.20,v)
    for x in(8,292):c=E(x,212,26,13,.2 if x<150 else -.2);v=np.where(c<1.16,.60,v);v=np.where(c<1,.03,v)
    sp=(Y>322+.0016*(X-60)**2)&(X<120)|(Y>322+.0016*(X-240)**2)&(X>180);v=np.where(sp,.25+.05*n3+.07*np.sin(X/4.-Y/11.),v);v=np.where((np.abs(Y-322-.0016*(np.where(X<150,X-60,X-240))**2)<2.5)&((X<120)|(X>180)),.85,v)
    # the lump and the nodes
    l=E(218,246,29,25,-.15)*(1+.035*np.sin(4*np.arctan2(Y-246,X-218)));v=np.where(l<1.09,.86,v);v=np.where(l<1,.27+.05*n2+.03*n3,v);v=np.where((np.abs(X-218)<20)&(Y>274)&(Y<318)&(lob>=1),v+.08,v)
    N=[]
    for x,y,a,b,r in((236,308,25,13,-.25),(276,176,24,12,-.15),(280,322,17,10,.3)):
        c=E(x,y,a,b,r);v=np.where(c<1.18,.92,v);v=np.where(c<1,.24+.03*n2,v);v=np.where(E(x,y,a*.58,b*.30,r)<1,.78,v);N.append((x,y,a,b,r))
    v=v*(1.06-.00075*Y);return np.clip(v,0,1).astype(np.float32),l.astype(np.float32),N
USV,USL,USN=cache('usm',_usm)
SPK=gaussian_filter(np.random.default_rng(7).standard_normal((3,H,W)),(0,.7,1.7));SPK/=SPK.std()
USP=hx('04060a 0c1420 1c2a3a 34485c 566e84 8aa2b2 c2d2da f4fafc')
def echo(t):
    i=int(t*12);v=USV*(.95+.42*SPK[i%3])+.045*SPK[(i+1)%3];im=np.zeros((H,W,3),np.uint8);im[:]=ramp(np.clip(v,0,.99),USP,.9)
    y=int((t*260)%H);im[y:y+2]=np.clip(im[y:y+2].astype(int)+34,0,255);return im
# ------------------------------------------------------------- night-shift colours: backdrop of the works
WORK=ramp(np.clip(.24+.08*noise(1040,W,24,31)+.26*np.exp(-(((np.arange(W)[None]-90)**2)+(np.arange(1040)[:,None]-330)**2)/26000)+.30*np.exp(-(((np.arange(W)[None]-150)**2)+(np.arange(1040)[:,None]-800)**2)/30000),0,.99),hx('0e0a1c 1a122e 2a1c44 3e2a5c 563c74 74548e'),.9).astype(np.uint8)
def brick_stack(h,w0,w1,seed=1):
    """brick chimney, narrower at the top, iron bands"""
    w=w1+8;y,x=np.mgrid[0:h,0:w].astype(float);hw=lp(w0/2,w1/2,y/h);u=(x-w/2+.5)/hw;m=np.abs(u)<1;row=np.floor(y/5);bx=(np.arcsin(np.clip(u,-1,1))*hw*1.1+(row%2)*4.5)/9;r=np.random.default_rng(seed).uniform(-1,1,(400,));v=.60-.36*u-.18*u*u+.07*r[((row*13+np.floor(bx)*7)%400).astype(int)]+.10*(np.abs(u+.45)<.16)
    im=ramp(np.clip(v,0,.99),hx('2a0a0c 561a18 8a3024 b84e34 dc7a50 f4ae80'),.8).astype(np.uint8);mo=((y%5)<1)|((bx%1)<.12);im[mo&m]=(im[mo&m]*.62).astype(np.uint8)
    for yb in(9,h//2):k=(np.abs(y-yb)<2.5)&m;im[k]=ramp(np.clip(.62-.5*u,0,.99),hx('14161e 303846 5a6678 94a4b4 dce8f0'),.7)[k]
    k=(y<6)&(np.abs(x-w/2+.5)<w0/2+3);im[k]=ramp(np.clip(.66-.4*u+.0*y,0,.99),hx('2a0a0c 561a18 8a3024 b84e34 dc7a50 f4ae80'),.7)[k];m|=k;e=m&(cv2.erode(np.pad(m,1).astype(np.uint8),np.ones((3,3)))[1:-1,1:-1]==0);im[e]=(20,3,10);im[(y>=0)&(y<2)&m&(np.abs(x-w/2)<w0/2-1)]=(16,4,8);return dict(im=im,m=m)
CHM=[brick_stack(92,17,24,1),brick_stack(74,14,20,2)]
if __name__=='__main__':
    im=FOL['im'].copy()
    for p in FOL['P'][:40]:cv2.polylines(im,[p.astype(np.int32)],False,(255,240,90),1)
    w=WORK[300:820].copy();spr(w,CHM[0],80,200);spr(w,CHM[1],180,200)
    cv2.imwrite(Q_+'p1.png',cv2.resize(np.concatenate([FOL['im'],im,echo(.3),w],1),None,fx=1.4,fy=1.4,interpolation=0)[...,::-1])
