"""the one place: two rows of liver cells, a green bile channel between them, blood on both outer sides.
u across, v along (tilted). bake(S,cu,cv) paints the still layers at any magnification; tissue(t,...) puts life on it."""
import sys;sys.path.insert(0,'/home/claude/px/vid/yellowlunch')
from kit import *
import micro as MI
from scipy.ndimage import gaussian_filter as gf
A_='/home/claude/px/vid/yellowlunch/a/';PR=pickle.load(open(A_+'prop.pkl','rb'))
TH=math.radians(13);CT,ST_=math.cos(TH),math.sin(TH);BB=np.tile(B8+.5,(66,38))[:H,:W]
_r=np.random.default_rng(5);ROW={0:np.array([-420+70*k for k in range(13)],float)+_r.uniform(-6,6,13),1:np.array([-385+70*k for k in range(13)],float)+_r.uniform(-6,6,13)}
CID=[(c,j) for c in(0,1) for j in range(12)];NC=len(CID)
wob=lambda v:4.5*np.sin(v*.031)+2.5*np.sin(v*.077+1)
def cbox(i):
    c,j=CID[i];a,b=ROW[c][j],ROW[c][j+1];return ((-79,-7) if c==0 else (7,79))+(a,b)
def cen(i):x0,x1,a,b=cbox(i);return (x0+x1)/2,(a+b)/2
HL=hx('2c080c 4c1214 742420 9a3a2c bc5638 d8764a ec9c68 f8c494 ffe4c4');SK_=hx('14101c 261e2e 3c3044 54445a 6e5c70 8a7886 a8989e c8babc e4dcda')
BL0=hx('18030e 300616 500c20 74142a 961f34 b63242 d25256');BL1=hx('2c1002 562404 864406 b46c0c d89618 f0be34 fce070')
NUC=hx('0c0624 1c1046 34206c 503898 6e56be 9480da c0b2f0');NUD=hx('0a0812 1a1628 2c263e 423a56 5c5270 7c728c a49cae');BI=hx('06240a 0e4412 1c6c1a 389a24 62c434 9ce654 d6fa94')
WALL=hx('3a0c24 6a1e40 9a3c5c c4627a e0909a f6c4be ffe8dc')
def bake(S,cu,cv,seed=0):
    """S magnification, (cu,cv) tissue point in the middle of the canvas"""
    x=(X_-150)/S;y=(Y_-260)/S;U=x*CT-y*ST_+cu;V=x*ST_+y*CT+cv;w=wob(V);u=U-w;ns=lambda s,k:(lambda g:g/g.std())(gf(np.random.default_rng(k+seed).standard_normal((H,W)),s,mode='wrap'))
    n1,n3,n8=ns(.7*S**.5,1),ns(2.2*S,2),ns(7*S,3);u=u+.9*n3*.6
    cid=np.full((H,W),-1);D=np.full((H,W),-99.);NX=np.zeros((H,W));NY=np.zeros((H,W));LU=np.zeros((H,W));LV=np.zeros((H,W))
    for i in range(NC):
        x0,x1,a,b=cbox(i);tilt=(u-(x0+x1)/2)*.10*(1 if i%2 else -1);vv=V+tilt;cx,cy,hx_,hy=(x0+x1)/2,(a+b)/2,(x1-x0)/2-.6,(b-a)/2-1.0;r=13.;qx,qy=np.abs(u-cx)-(hx_-r),np.abs(vv-cy)-(hy-r);d=r-(np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0));k=d>0
        cid[k]=i;D[k]=d[k];LU[k]=(u-cx)[k];LV[k]=(vv-cy)[k]
    incell=cid>=0;gy,gx=np.gradient(gf(np.where(incell,np.minimum(D,9),0),.8*S**.5));gl=np.hypot(gx,gy)*S+1e-6;bev=(-gx*.62-gy*.78)*S*np.clip(1-D/9,0,1)*-1
    r_=np.random.default_rng(9);jit=r_.uniform(-1,1,(NC+1,5));C=cid
    # inside: grains, bean-shaped powerhouses, folded membranes
    q=ns((.9*S,2.1*S),6);q2=ns((2.1*S,.9*S),7);mito=np.where(ns(9*S,8)>0,q,q2);mk=mito>1.35;er=np.abs(np.sin((n8*3.2+LU*.14+LV*.09)*2.2))<.20
    v=.50+.035*n1+.05*n3+.05*jit[C,0]+.30*bev-.20*np.clip(1-D/2.2,0,1)+.0016*(-LU-LV);v=np.where(er,v-.07,v);v=np.where(mk,v+.15,v);v=np.where((mito>1.1)&~mk,v-.09,v)
    im=ramp(np.clip(v,0,.99),HL,.85).astype(np.uint8);ik=ramp(np.clip(v-.05+.03*n3,0,.99),SK_,.85).astype(np.uint8)
    # nuclei (some cells carry two, as liver cells do)
    nuc=np.zeros((H,W),bool)
    for i in range(NC):
        two=i%4==1;L=[(-11,-9),(12,10)] if two else [(jit[i,1]*6,jit[i,2]*6)];R=10.5 if two else 15.
        for ox,oy in L:
            dx,dy=(LU-ox)/R,(LV-oy)/R;dd=np.hypot(dx,dy);k=(cid==i)&(dd<1);nuc|=k;z=np.sqrt(np.clip(1-dd**2,0,1));sh=.20+.50*np.clip(-dx*.55-dy*.62+z*.55,0,1)+.05*n3+.04*n1;hd=((dx-.22)**2+(dy-.12)**2<.075);sh=np.where(hd,sh-.18,sh)
            im[k]=ramp(np.clip(sh+.10,0,.99),NUC,.8)[k].astype(np.uint8);ik[k]=ramp(np.clip(sh+.05,0,.99),NUD,.8)[k].astype(np.uint8);e=(cid==i)&(np.abs(dd-1)<1.3/R/min(S,1.6));im[e]=(26,8,34);ik[e]=(14,10,22)
    e=incell&(D<1.5/min(S,1.5));im[e]=(30,6,14);ik[e]=(14,8,18);hl=incell&(D>1.5/min(S,1.5))&(D<3.0)&(bev>.18);im[hl]=np.minimum(255,im[hl].astype(int)+42).astype(np.uint8);ik[hl]=np.minimum(255,ik[hl].astype(int)+22).astype(np.uint8)
    gap=~incell&(np.abs(u)<82);im[gap]=(26,6,16);ik[gap]=(16,8,18)
    # green channel between the rows, with short side arms
    edge=5.2+1.2*np.sin(V*.9)*(np.sin(V*.21)>-.2)+.6*n3;ch=np.abs(u)<edge+1.6;arm=~incell&(np.abs(u)<26)&~ch
    bv=.50+.30*(1-(u/6.5)**2)-.20*(u>2)+.05*n1+.10*n3;g=ramp(np.clip(bv,0,.99),BI,.85).astype(np.uint8);im[ch]=g[ch];ik[ch]=(g[ch]*np.array([.62,.55,.60])).astype(np.uint8);im[arm]=(28,92,26);ik[arm]=(24,52,24);e=ch&(np.abs(np.abs(u)-edge-.8)<.9);im[e]=(8,34,14);ik[e]=(8,20,14)
    mv_=~ch&(np.abs(u)<edge+4.6)&(np.sin(V*2.6)>.1);im[mv_]=(238,166,118);ik[mv_]=(130,112,124)
    # blood on both outer sides behind a thin lining with holes
    s=np.abs(u);bl=s>82;f=.40+.12*np.clip((s-82)/50,0,1)+.06*n8+.03*n1;b0=ramp(np.clip(f,0,.99),BL0,.9).astype(np.uint8);b1=ramp(np.clip(f+.06,0,.99),BL1,.9).astype(np.uint8)
    lin=(s>=82)&(s<88.5);hole=(np.sin(V*.47+(u>0)*2)>.72);wl=lin&~hole;wv=.40+.35*np.cos((s-85.2)/3.3*1.4)-.12*((s>85.6))+.05*n1;W0=ramp(np.clip(wv,0,.99),WALL,.8).astype(np.uint8);e=(np.abs(s-82)<.7)|((np.abs(s-88.5)<.7)&~hole);W0[e]=(44,6,26)
    for a in(im,ik):a[bl]=b0[bl]
    for a in(im,ik,b1):a[wl]=W0[wl]
    ed=np.maximum(np.abs((X_-150)/150),np.abs((Y_-260)/260))
    return dict(S=S,cu=cu,cv=cv,h=im,s=ik,b1=b1,cid=cid,blood=bl&~wl,ch=ch,u=u,V=V,nuc=nuc)
_BK={}
def base(S,cu,cv):
    k=(round(S,3),cu,cv)
    if k not in _BK:
        f=A_+'tis_%s_%s_%s.pkl'%k
        if not os.path.exists(f):pickle.dump(bake(*k),open(f,'wb'))
        _BK[k]=pickle.load(open(f,'rb'))
    return _BK[k]
def pt(b,u,v):
    """tissue point to canvas"""
    U=u+float(wob(v))-b['cu'];V=v-b['cv'];return 150+(U*CT+V*ST_)*b['S'],260+(-U*ST_+V*CT)*b['S']
_g=np.random.default_rng(21);RBC=[(sd*_g.uniform(97,170),_g.uniform(-420,420),int(_g.integers(8)),_g.uniform(34,52),_g.uniform(.85,1.15),sd) for sd in(-1,1) for _ in range(54)]
VP=[[(_g.uniform(-27,27),_g.uniform(-25,25),_g.uniform(0,6.28)) for _ in range(40)] for _ in range(NC)]
for i in range(NC):VP[i]=[(a,b,p) for a,b,p in VP[i] if (a/19)**2+(b/19)**2>1][:22]
def bead(im,x,y,r,pal=((120,62,6),(250,190,40),(255,248,196))):
    x,y=int(round(x)),int(round(y))
    if -9<x<W+9 and -9<y<H+9:
        cv2.circle(im,(x,y),r+1,pal[0],-1);cv2.circle(im,(x,y),r,pal[1],-1);q=max(1,r//3);cv2.circle(im,(x-q,y-q),max(0,r//3),pal[2],-1)
def spr_(im,q,x,y,sc=1.):
    a,m=q;h,w=m.shape
    if sc!=1:a=cv2.resize(a,None,fx=sc,fy=sc,interpolation=0);m=cv2.resize(m.astype(np.uint8),None,fx=sc,fy=sc,interpolation=0)>0;h,w=m.shape
    x0,y0=int(round(x-w/2)),int(round(y-h/2));a0,b0,a1,b1=max(0,x0),max(0,y0),min(im.shape[1],x0+w),min(im.shape[0],y0+h)
    if a1>a0 and b1>b0:q=m[b0-y0:b1-y0,a0-x0:a1-x0];im[b0:b1,a0:a1][q]=a[b0-y0:b1-y0,a0-x0:a1-x0][q]
def shd(im,x,y,r,k=.55):
    z=np.zeros(im.shape[:2],np.uint8);cv2.circle(z,(int(x),int(y)),int(r),1,-1);q=(z>0)&(BB<.8);im[q]=(im[q]*k).astype(np.uint8)
def virus(im,b,x,y,t,s=0.,big=None):
    n=('v1' if b['S']<1.5 else 'v2' if b['S']<2.3 else 'v3') if big is None else big;L=PR[n];spr_(im,L[int(t*7+s*5)%len(L)],x,y)
def tissue(t,S=1.,cu=0,cv=0,hurt=None,vir=None,yb=0.,tc=(),swept=1.,flow=1.,wash=0.,rate=1.,redraw=0.):
    """hurt[NC] 0..1 ; vir[NC] particles shown ; yb 0..1 yellow in the blood ; tc = [(u,v,phase)] white cells ; swept 0..1 how many beads still go across to the green channel"""
    b=base(S,cu,cv);im=b['h'].copy();h_=np.zeros(NC+1);h_[:NC]=0 if hurt is None else hurt;k=(BB<h_[b['cid']]*1.02)&(b['cid']>=0);im[k]=b['s'][k];av=float(np.mean(h_[:NC]))
    k=(b['cid']<0)&~b['blood']&(BB<av);im[k]=b['s'][k]
    # bile runs down the channel
    c=b['ch'];q=c&(np.abs(np.sin(b['V']*.16-t*7.*flow+.6*np.sin(b['u'])))>.90)&(BB<.7*(.25+.75*flow));im[q]=(222,250,150)
    if yb>0:k=b['blood']&(BB<yb*(1.0+.12*np.sin(b['V']*.05-t*2)));im[k]=b['b1'][k]
    # red cells
    for (u,v,k,sp,s,sd) in RBC:
        v=(v+t*sp*rate+420)%840-420;u2=u+2.5*math.sin(t*1.3+k+v*.02);x,y=pt(b,u2,v)
        if -30<x<W+30 and -30<y<H+30:
            a=RB[0][(k+int(t*2.4))%8];a=cv2.resize(a,None,fx=s*S*.92,fy=s*S*.92,interpolation=0);MI.spr(im,a,x,y)
    # yellow waste: blood -> cell -> green channel ; or stranded in the blood
    nb=44;r=2 if S<1.4 else 3 if S<2 else 5
    for i in range(nb):
        i0=i%NC;x0,x1,a,b_=cbox(i0);sd=-1 if CID[i0][0]==0 else 1;ph=(i*.618+t*.42)%1;vv=(a+b_)/2+((i*.37)%1-.5)*46
        if (i*.291)%1<swept*(1-h_[i0]):
            if ph<.25:uu=sd*lp(120,84,ph/.25)
            elif ph<.85:uu=sd*lp(84,5,(ph-.25)/.6);vv+=9*math.sin(ph*9+i)*(1 if abs(uu)<70 else .3)
            else:uu=sd*2*math.sin(i);vv+=(ph-.85)*300
            x,y=pt(b,uu,vv);bead(im,x,y,r)
    n=int(130*yb)
    for i in range(n):
        sd=-1 if i%2 else 1;u=sd*(91+66*((i*.618)%1));v=((i*.417)%1*840+t*(30+26*((i*.23)%1))*rate)%840-420;x,y=pt(b,u+2*math.sin(t*2+i),v);bead(im,x,y,r)
    if vir is not None:
        for i in range(NC):
            for j in range(min(len(VP[i]),int(vir[i]))):
                a,c_,p=VP[i][j];cx,cy=cen(i);x,y=pt(b,cx+a+1.6*math.sin(t*1.7+p),cy+c_+1.6*math.cos(t*1.4+p))
                if -20<x<W+20 and -20<y<H+20:virus(im,b,x,y,t,p)
    for u,v,p in tc:
        x,y=pt(b,u,v);n='t1' if S<1.5 else 't2';sc=1. if S in(1.,2.) else (S/1. if S<1.5 else S/2.1);w=PR[n][0][1].shape[0]*sc*.42
        if -40<x<W+40 and -40<y<H+40:shd(im,x+3*S,y+4*S,w);spr_(im,PR[n][int(t*3+p*8)%8],x,y,sc)
    return im,b
if __name__=='__main__':
    import time;h=np.zeros(NC);h[[3,4,16,17]]=1;vi=np.full(NC,6.);t0=time.time();o=[tissue(1.,1.,0,0,vir=vi)[0],tissue(1.,1.,0,0,hurt=h,yb=.8,tc=[(-60,-20,0),(50,40,.3)])[0],tissue(1.,2.4,-43,0,vir=vi*0+3)[0],tissue(1.,1.7,60,20,hurt=h*0+.6,yb=1.)[0]];print(time.time()-t0)
    t0=time.time();tissue(1.2,1.,0,0,hurt=h,vir=vi,yb=.8);print(time.time()-t0);cv2.imwrite('/home/claude/px/vid/yellowlunch/t/tis.png',np.concatenate(o,1)[...,::-1])
