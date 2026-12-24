"""one artery cut across, drawn like a stained slide on ivory: outer coat, muscle ring, elastic line, lining, and the open middle"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/hungryjaw']
from kit import *
import kit
from scipy.ndimage import gaussian_filter as gf
u8=lambda a:np.clip(a,0,255).astype(np.uint8);DZ=np.tile(B8+.5,(66,38))[:H,:W];X,Y=X_,Y_
CX,CY=150,232;TH=np.arctan2(Y-CY,X-CX);RR=np.hypot(X-CX,Y-CY)*(1+.030*np.sin(3*TH+.6)+.016*np.sin(5*TH+2));NT=720
TI=((TH/(2*np.pi))%1*NT).astype(int)%NT
def pn(h,s,seed,ax=1.):g=gf(np.random.default_rng(seed).standard_normal((h,NT)),(s,s*ax),mode='wrap');return g/g.std()
q_=lambda v,p,b=DZ:p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+(b-.5)*.8),0,len(p)-1).astype(int)]
SMC=hx('4a1030 7a2048 a83a5e c85a76 de8294 efaeb4 f9d4d0 fff0e8');ADV=hx('5a2a4a 8a4a6a b4748a d09cA8 e6c0c0 f4dcd4 fcf0e6');INT=hx('5a2050 8c3c74 b8649a d694ba ecc0d4 f8dee4 fff4ee');HOT=hx('5a1408 902c0c c44e14 e8782a f8a450 ffcc84 ffecc0');BLD=hx('22040c 42081a 66101f 8c1a26 b02a30 ce4840');LAM=hx('5a3a10 b08430 f0d070 fff4c0')
_m=np.clip(.52+.15*np.sin(np.arange(200)[:,None]*.62+2.2*pn(200,18,3)+1.6*pn(200,6,31,3))+.09*pn(200,1.6,4,5),0,.99)
_nu=np.random.default_rng(8);NUC=np.zeros((200,NT),bool)
for _ in range(330):
    a,b=_nu.integers(6,194),_nu.integers(0,NT);l=_nu.integers(5,10)
    for k in range(-l,l+1):
        for e in range(-3,4):
            if (k/l)**2+(e/3.2)**2<1:NUC[a+e,(b+k)%NT]=True
_a=np.clip(.62+.16*np.sin(np.arange(200)[:,None]*.36+3.*pn(200,16,5))+.13*pn(200,3,6,4)-.30*(np.abs(pn(200,7,7,3))<.10),0,.99)
_i=np.clip(.58+.13*pn(200,5,9,1.4)+.12*pn(200,1.7,10,1.6)-.20*(np.abs(pn(200,6,12,1.5))<.12),0,.99)
def _bg():
    """fat and loose tissue round the vessel"""
    g=np.random.default_rng(4);n=150;px,py=g.uniform(-20,W+20,n),g.uniform(-20,H+20,n)
    for _ in range(4):
        d=np.stack([np.hypot(X-a,Y-b) for a,b in zip(px,py)]);k=d.argmin(0)
        for i in range(n):
            m=k==i
            if m.any():px[i],py[i]=X[m].mean(),Y[m].mean()
    d=np.sort(np.stack([np.hypot(X-a,Y-b) for a,b in zip(px,py)]),0);e=d[1]-d[0];v=.60+.30*np.clip(e/22,0,1)-.10*(Y/H)+.10*(1-X/W)+.03*noise(H,W,3,3);im=ramp(np.clip(v,0,.99),hx('b07a78 cc9c90 e2bca8 f0d6c0 f9e9d6 fef6e8'),.9);im[e<2.2]=ramp(np.clip(.4+.1*noise(H,W,4,5),0,.99),hx('8a4a5c a86474 c4848c'),.9)[e<2.2];return im.astype(np.uint8)
BG=_bg()
def _cell(r,pal,nuc,npal,seed,kid=False,multi=0):
    s=int(r*2+8);im=np.zeros((s,s,3),np.uint8);c=s/2;y,x=np.mgrid[0:s,0:s]+.5;x,y=x-c,y-c;a=np.arctan2(y,x);g=np.random.default_rng(seed);ph=g.uniform(0,6.3,4);R=r*(1+.07*np.sin(3*a+ph[0])+.06*np.sin(5*a+ph[1])+(.05*np.sin(9*a+ph[2]) if multi else 0));d=np.hypot(x,y);m=d<R;b=np.tile(B8+.5,(s//8+1,s//8+1))[:s,:s];n=gf(g.standard_normal((s,s)),1.1);n/=n.std()
    v=.60+.28*(-x*.5-y*.6)/r+.07*n-.22*np.clip((d-R+3)/3,0,1);im[m]=q_(v,pal,b)[m];im[m&(d>R-1.2)]=(46,16,56)
    N=[(g.uniform(-.1,.1)*r,g.uniform(-.1,.1)*r,nuc*r,.86)] if not multi else [(r*.66*np.cos(t),r*.66*np.sin(t),r*.185,.8) for t in np.linspace(.3,.3+2*np.pi*.86,multi)]
    for nx,ny,nr,sq in N:
        q=np.hypot(x-nx,(y-ny)/sq)<nr
        if kid:q&=~(np.hypot(x-nx-nr*.8,y-ny+nr*.2)<nr*.62)
        w=.50+.30*(-(x-nx)*.5-(y-ny)*.6)/nr+.12*n;im[q&m]=q_(w,npal,b)[q&m]
    return im,m
LC=hx('3c4a8a 6a7cb8 98a8d6 c4cef0 e8ecfc');LN=hx('1a1046 30207a 4a36a2 6e58c4 9c8ae0');MCp=hx('7a4a86 a472ac c89cca e4c4e0 f6e4f2');GP=hx('8a3a5a b85c78 dc8894 f0b4b0 fcdcd0')
LY=[_cell(6.2,LC,.70,LN,i) for i in range(6)];MA=[_cell(9.5,MCp,.56,LN,20+i,True) for i in range(5)];GI=[_cell(25,GP,0,LN,40+i,False,n) for i,n in enumerate((13,11,14,12))]
RBC=[]
for i in range(8):
    s=30;y,x=np.mgrid[0:s,0:s]+.5-s/2.;f=.42+.58*abs(math.cos(i/8*math.pi));a=i*.7;u,w=x*math.cos(a)+y*math.sin(a),-x*math.sin(a)+y*math.cos(a);d=np.hypot(u,w/f)/12.5;m=d<1;im=np.zeros((s,s,3),np.uint8);v=.55+.30*(-x*.5-y*.6)/12-.30*np.exp(-(d/.42)**2)*f+.18*np.exp(-((d-.72)/.2)**2);im[m]=q_(v,hx('5a0814 8a1220 b8222a dc443c f07858 ffb090'),np.tile(B8+.5,(4,4))[:s,:s])[m];im[m&(d>.90)]=(60,6,18);RBC.append((im,m))
def spr(im,a,m,x,y,sc=1.,al=1.,msk=None):
    h,w=m.shape
    if sc!=1:h,w=max(2,int(h*sc)),max(2,int(w*sc));a=cv2.resize(a,(w,h),interpolation=0);m=cv2.resize(m.astype(np.uint8),(w,h),interpolation=0)>0
    x0,y0=int(round(x-w/2)),int(round(y-h/2));a0,b0,a1,b1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h)
    if a1<=a0 or b1<=b0:return
    q=m[b0-y0:b1-y0,a0-x0:a1-x0]
    if al<1:q=q&(DZ[b0:b1,a0:a1]<al)
    if msk is not None:q=q&msk[b0:b1,a0:a1]
    im[b0:b1,a0:a1][q]=a[b0-y0:b1-y0,a0-x0:a1-x0][q]
g_=np.random.default_rng(11);CEL=[(g_.uniform(0,2*np.pi),g_.uniform(),g_.uniform(),g_.uniform(0,6.3),i%5==2,int(g_.integers(5))) for i in range(118)];FL=[(g_.uniform(0,2*np.pi),g_.uniform(.05,1)**.5,g_.uniform(),int(g_.integers(8)),g_.uniform(.7,1.3)) for _ in range(70)];TEA=[(g_.uniform(0,2*np.pi),g_.uniform(),g_.uniform(),g_.uniform(0,6.3)) for _ in range(90)]
GA=np.radians([-62,28,128,208]);RO,RM,RL0,RI0=134.,114.,88.,79.
def pt(a,r):k=1+.030*math.sin(3*a+.6)+.016*math.sin(5*a+2);return CX+r/k*math.cos(a),CY+r/k*math.sin(a)
def ring(t,inv=0.,sw=0.,giant=0.,calm=0.,teal=0.,flow=1.,glow=None):
    """inv 0..1 cells move in; sw 0..1 wall swells inward; calm fades the anger; teal steroid"""
    glow=sw*(1-calm) if glow is None else glow;im=BG.copy();RL=lp(RL0,66,sw);RI=lp(RI0,17,sw);r=np.maximum(0,RR+.8*np.sin(6*TH+t*2)*sw*(1-calm))
    lay=lambda r0,r1:np.clip(((r-r1)/(r0-r1)*199),0,199).astype(int)
    out=r<RO;d=(r>RO)&(r<RO+7)&(DZ<.5);im[d]=u8(im[d]*np.array([.80,.62,.66]))
    k=out&(r>=RM);im[k]=q_(_a[lay(RO,RM)[k],TI[k]],ADV,DZ[k])
    L=lay(RM,RL);k=(r<RM)&(r>=RL);v=_m[L[k],TI[k]];im[k]=q_(v,SMC,DZ[k]);nu=k&NUC[L,TI];im[nu]=q_(_m[L[nu],TI[nu]]*.6+.05,hx('2a1048 43206a 63388e 8a5cb2'),DZ[nu])
    L=lay(RL,RI);k=(r<RL)&(r>=RI);im[k]=q_(_i[L[k],TI[k]]+.05*np.sin(t*2),INT,DZ[k])
    if glow>0:
        k=(r<RM)&(r>=RI)&(DZ<glow*(.40+.25*np.sin(t*3.2-(RM-r)*.09)));g=(im[k]@np.array([.3,.59,.11]))/255.;im[k]=q_(g*1.0+.06,HOT,DZ[k])
    wv=RL+2.6*np.sin(TH*46+.6*np.sin(TH*5));gap=np.zeros((H,W),bool)
    if sw>0:gap=(np.sin(TH*4+1.3)+.6*np.sin(TH*9)>lp(3,.55,sw))
    e=np.abs(r-wv);im[(e<3.2)&~gap]=LAM[0];im[(e<2.)&~gap]=LAM[2];im[(e<.8)&~gap]=LAM[3]
    # blood: a tunnel going away from us
    lu=r<RI;s=r/RI;v=.20+.52*s**1.6+.06*np.sin(18*np.log(np.maximum(s,.03))+t*7)*s+.05*np.sin(TH*7+t);im[lu]=q_(v,BLD)[lu];e=(r>=RI)&(r<RI+2.4);im[e]=(255,226,206);e=(r<RI)&(r>RI-1.8);im[e]=(40,4,16)
    n=int(len(FL)*(.18+.82*(RI/RI0)**1.3)*min(1,.35+flow))
    for a,q,p0,j,sp in FL[:n]:
        p=(p0+t*(.55 if sw<.5 else .8)*sp)%1;z=.12+.88*p**1.7;rr=q*z*RI*1.02;sc=(.22+.78*z)*lp(.42,.85,RI/RI0);x,y=pt(a+t*.15,rr);spr(im,*RBC[(j+int(t*7*sp))%8],x,y,sc,min(1,p*5),lu)
    # her own immune cells walk in from outside
    for i,(a,q,dl,ph,mac,sd) in enumerate(CEL):
        p=cl((inv*1.55-dl*.55));
        if p<=0:continue
        fade=cl(1.25-calm*1.6-dl*.3) if calm>0 else 1.
        if fade<=0:continue
        r1=lp(RI+8,RO-6,q**.75);r0=RO+70+50*dl;pp=ss(p,0,1);rr=lp(r0,max(r1,RI+9),pp);aa=a+.35*(1-pp)*math.sin(ph)+.012*math.sin(t*3+ph);x,y=pt(aa,rr);x+=1.0*math.sin(t*5+ph);y+=1.0*math.cos(t*4+ph)
        spr(im,*(MA[sd] if mac else LY[sd]),x,y,1.,fade)
    for i,a in enumerate(GA):
        g=cl(giant*1.5-i*.16)
        if g<=.05:continue
        fade=cl(1.1-calm*1.2);x,y=pt(a,RL+6);spr(im,*GI[i],x+math.sin(t*2+i),y+math.cos(t*1.7+i),.35+.65*ss(g,0,1)+.03*math.sin(t*4+i),fade)
    if teal>0:
        for i,(a,q,dl,ph) in enumerate(TEA):
            p=(teal*1.7-dl*.7)
            if p<=0:continue
            p=min(1,p);rr=lp(4,lp(RI,RO-8,q),ss(p,0,1));x,y=pt(a+.2*math.sin(t+ph),rr);x,y=int(x),int(y)
            if not(5<x<W-5 and 5<y<H-5):continue
            cv2.circle(im,(x,y),4,(6,52,60),-1);cv2.circle(im,(x,y),3,(40,196,190),-1);im[y-1:y+1,x-2:x]=(206,255,246)
    return im
if __name__=='__main__':
    import time;t0=time.time();o=[ring(1,0),ring(1.3,.6,.1),ring(2,1,1,1),ring(3,1,.35,1,.6,.8)];print((time.time()-t0)/4);cv2.imwrite('/home/claude/px/vid/hungryjaw/t/ring.png',np.concatenate(o,1)[...,::-1])
