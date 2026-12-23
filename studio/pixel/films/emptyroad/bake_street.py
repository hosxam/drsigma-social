"""one tall map of the night street: artery trunk, a fork, two air sacs drawn as lit shops, a road (capillary) round each"""
import sys,time;sys.dont_write_bytecode=True;t0=time.time();sys.path.insert(0,'/home/claude/px')
from kit import *
from scipy.ndimage import gaussian_filter as gf
import art
OUT='/home/claude/px/vid/emptyroad/a/';CW,CH=580,1000
Y,X=np.mgrid[0:CH,0:CW].astype(float);BD=np.tile(B8,(CH//8+1,CW//8+1))[:CH,:CW]
def nz(s,seed):n=gf(np.random.default_rng(seed).standard_normal((CH,CW)),s);return n/n.std()
def rp(v,p,d=.8):p=hx(p) if isinstance(p,str) else p;return p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+BD*d),0,len(p)-1).astype(int)].astype(np.uint8)
def pd(P):
    """distance to a polyline, signed side, and length along it"""
    P=np.array(P,float);best=np.full((CH,CW),1e9);S=np.zeros((CH,CW));L=0
    for a,b in zip(P,P[1:]):
        d=b-a;l=np.hypot(*d)
        if l<1e-6:continue
        u=np.clip(((X-a[0])*d[0]+(Y-a[1])*d[1])/l/l,0,1);q=np.hypot(X-a[0]-u*d[0],Y-a[1]-u*d[1]);k=q<best;best[k]=q[k];S[k]=(L+u*l)[k];L+=l
    return best,S,L
def smooth(P,n):
    from scipy.interpolate import CubicSpline
    P=np.array(P,float);u=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];return CubicSpline(u,P)(np.linspace(0,u[-1],n))
CA,CB_,R=(150.,800.),(428.,800.),78.;RR=103.
arcA=[(CA[0]+RR*math.cos(a),CA[1]+RR*math.sin(a)) for a in np.linspace(0,math.pi,40)]
PA=np.concatenate([smooth([(289,215),(280,290),(258,380),(253,480),(253,640),(253,800)],60)[:-1],arcA,smooth([(47,800),(47,690),(36,600),(-4,510),(-60,450)],24)[1:]])
PB=PA.copy();PB[:,0]=578-PB[:,0]
PT=np.array([(289,-40),(289,80),(289,225)],float)
n1,n2,n3,n8=nz(1.0,1),nz(2.2,2),nz(5,3),nz(18,4)
# ---- tissue at night
im=art.cells(CH,CW,25,21,hx('04101c 07192a 0b263c 11364e 1a4a62 2a647a'),(2,6,14),7,warp=6*n8,nuc=(3.6,3.0,[(20,40,78),(34,62,108),(58,94,146)],.5))[0].astype(np.uint8)
gl=np.exp(-((X-CA[0])**2+(Y-CA[1])**2)/(2*120**2))+np.exp(-((X-CB_[0])**2+(Y-CB_[1])**2)/(2*120**2));k=gl[...,None]*.55;im=np.clip(im*(1+k)+np.array([46,26,4])*k,0,255).astype(np.uint8)
# ---- roads
dA,sA,LA=pd(PA);dB,sB,LB_=pd(PB);dT,sT,LT=pd(PT)
def hw(s):return np.interp(s,[0,80,200,330,470],[29,27,23,19,19])
eA,eB=dA-hw(sA),dB-hw(sB);eT=dT-36
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
ART=smin(eT,np.minimum(eA,eB),10);ink=np.minimum(eA,eB)
s=np.where(eT<np.minimum(eA,eB),sT,np.where(eA<eB,sA+LT,sB+LT));wide=np.clip(1-(s-LT-60)/300,0,1);WT=lp(8.,22.,wide)
def road(im):
    d=ART;k=(d>=0)&(d<WT)
    # kerb: plump lining cells, then muscle bands on the big pipes
    p=(s/19.)%1;v=.62+.24*np.cos((p-.5)*2*np.pi)-.045*d+.04*n1;q=rp(v,'3a1428 6a2440 9c4458 cc7678 eeaea0 ffdcc8');a=k&(d<6);im[a]=q[a];im[a&((p<.07))]=(60,14,36);nu=a&(np.abs(p-.5)<.17)&(np.abs(d-3)<1.6);im[nu]=(112,52,124)
    v=.48+.26*np.sin(d*1.15+1.6*np.sin(s*.06)+n3)+.06*n2-.012*d;q=rp(v,'2c0612 541020 821e2c ae363c d25c54 f09078');a=k&(d>=6);im[a]=q[a];im[a&(np.sin(s*.17+d*.9)>.92)]=(86,24,70);im[(d>=6)&(d<7.2)&k]=(50,8,24);im[np.abs(d-WT)<1.1]=(6,4,14);im[(d>=0)&(d<1.2)]=(255,222,200)
road(im)
im[(ART>=WT)&(ART<WT+5)]=(im[(ART>=WT)&(ART<WT+5)]*.55).astype(np.uint8)
live=im.copy()
lum=ART<0
u=np.clip(-ART/30.,0,1)
dead_=rp(.18+.42*u+.05*n3+.03*n1,'0b0a18 141226 1f1b36 2c2748 3b355c 4c4674');live_=rp(.12+.50*u+.05*n3+.03*n1,'1c0412 34081c 540f28 781a34 9c2c40 bc4a50')
isA=(eA<=eB)
dn=np.clip((s-LT-190)/40.,0,1)*isA                                   # below the clot the left road is dark
kk=lum&((BD+.5)<dn);im[lum]=live_[lum];im[kk]=dead_[kk]
# lane line
for d_,s_,col in((dA,sA,(150,146,190)),(dB,sB,(255,190,120))):
    m=lum&(d_<1.1)&((s_%20)<10)&(s_>200);im[m]=col
LUM=lum
# ---- airways and sacs
def sac(im,C,seed):
    cx,cy=C;th=np.arctan2(Y-cy,X-cx);r=np.hypot(X-cx,Y-cy);ds=r-(R-1.6-1.6*np.cos(th*7+seed));mir=-1 if cx>289 else 1
    P=smooth([(289-mir*169,-20),(289-mir*172,200),(289-mir*160,420),(cx,620),(cx,740)],60);dd,sd,_=pd(P);dh=dd-np.interp(Y,[0,500,640,722],[21,19,17,20]);d=np.where(Y<760,smin(ds,dh,9),ds)
    k=(d>0)&(d<7)&~(LUM&(d>5.5));up=np.clip((740-Y)/200,0,1);T=lp(6.,11.,up)
    k=(d>0)&(d<T);p=((th*R if True else 0)/26)%1;v=.70-.07*d+.05*n1+.10*np.cos(p*2*np.pi);q=rp(v,'5a3040 8c5054 bc7c6c e4b090 fcdcb4 fff4dc');im[k]=q[k]
    cart=k&(up>.55)&(d>3)&(((Y+4*np.sin(X*.2))%30)<19);q=rp(.5-.05*(d-6)**2*.2+.05*n1+.25*(d<5),'3a5a78 5c86a0 8ab4c4 bcdce0 eafaf6');im[cart]=q[cart]
    nu=(d>1.5)&(d<4.4)&(np.abs(p-.5)<.13)&(Y>740);im[nu]=(134,74,120);im[(d>0)&(d<1.1)]=(255,246,214);im[np.abs(d-T)<.8]=(8,4,16)
    # lit inside: a warm little shop
    k=d<=0;lamp=np.exp(-((X-cx)**2/(2*52**2)+(Y-cy+44)**2/(2*46**2)));v=.20+.62*lamp+.10*np.clip(-d/60,0,1)+.035*n3+.02*n1-.12*np.clip((Y-cy-20)/60,0,1);v2=.20+.34*np.clip((Y-420)/270,0,1)**2+.04*n3+.16*np.clip(-d/20,0,1);w_=np.clip((Y-640)/85,0,1);v=v2*(1-w_)+v*w_
    q=rp(v,'22100c 3c1c10 602f14 8a4a1a b46a24 d89038 f2b858 ffdc8c fff0c0',.9);im[k]=q[k]
    e=k&(d>-3);im[e]=(im[e]*.72).astype(np.uint8)
    return d,P
DA,DUA=sac(im,CA,0.);DB,DUB=sac(im,CB_,2.)
# ---- shelves (their own layer so they can pop in)
SHY=(-34,-6,22,48);sh=np.zeros((CH,CW,4),np.uint8);BE=[]
for ci,C in enumerate((CA,CB_)):
    for i,dy in enumerate(SHY):
        y=int(C[1]+dy);w=int(math.sqrt(R*R-(dy+4)**2)-5);x0,x1=int(C[0]-w),int(C[0]+w)
        if i==3:segs=((x0,int(C[0]-21)),(int(C[0]+21),x1))                  # the lowest shelf stops at the door
        else:segs=((x0,x1),)
        for a,b in segs:
            sh[y:y+6,a:b]=(24,10,8,255);sh[y+1:y+5,a:b,:3]=rp(.62-.12*np.tile(np.arange(4)[:,None],(1,CW))[:,:]+.10*np.sin(np.arange(CW)*.5+i)[None],np.array([[70,34,14],[112,58,24],[158,92,40],[206,136,66],[244,190,110]]),0)[:4][:,a:b] if 0 else (150,86,36);sh[y+1,a:b,:3]=(250,204,130);sh[y+4,a:b,:3]=(96,48,20)
            for x in range(a+3,b,11):sh[y+2:y+4,x:x+3,:3]=(122,66,28)
            for x in(a+6,b-9):sh[y+6:y+12,x:x+3]=(70,36,18,255);sh[y+6:y+9,x+3:x+5]=(70,36,18,255)
            n=int((b-a-4)//12.2);off=(b-a-(n-1)*12.2)/2
            for j in range(n):BE.append((ci,i,a+off+j*12.2,y-6.0))
pickle.dump(dict(im=im,shelf=sh,PA=PA,PB=PB,PT=PT,DUA=DUA,DUB=DUB,LUM=LUM,DA=DA.astype(np.float32),DB=DB.astype(np.float32),sA=sA.astype(np.float32),dA=dA.astype(np.float32),eA=eA.astype(np.float32),beads=BE,LA=LA,LT=LT,CA=CA,CB=CB_,R=R,n=(n1.astype(np.float32),n2.astype(np.float32),n3.astype(np.float32))),open(OUT+'street.pkl','wb'))
z=im.copy();k=sh[...,3]>0;z[k]=sh[k][:,:3];cv2.imwrite(OUT+'../t/street.png',z[...,::-1]);print(time.time()-t0,len(BE),LA,LT)
