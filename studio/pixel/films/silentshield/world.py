"""inside the liver: blood on top, the workshop, the wall of blue shield tiles, the liver cells behind it. everything timed from the cue table"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import kit
_DC={}
def _b(im,x,y,r,p,l):
    """shaded ball, baked once per size and pasted"""
    r=round(r*2)/2
    if r<1:return
    k=(id(p),r)
    if k not in _DC:
        n=int(2*r+8);a=np.zeros((n,n,3),np.uint8);b=a+255;kit._b(a,n/2,n/2,r,p,l);kit._b(b,n/2,n/2,r,p,l);_DC[k]=(a,(a==b).all(-1),n)
    a,m,n=_DC[k];blit(im,a,m,x,y)
def blit(im,a,m,x,y):
    h,w=m.shape;x0,y0=int(round(x-w/2)),int(round(y-h/2));xa,xb,ya,yb=max(0,x0),min(im.shape[1],x0+w),max(0,y0),min(im.shape[0],y0+h)
    if xa<xb and ya<yb:s=(slice(ya-y0,yb-y0),slice(xa-x0,xb-x0));q=m[s];im[ya:yb,xa:xb][q]=a[s][q]
def bput(im,a,m,x,y,sc=1.,rot=0.):
    """small sprite with scale and turn, only its own box is touched"""
    if sc==1. and rot==0:return blit(im,a,m,x,y)
    h,w=m.shape;n=int(max(h,w)*sc*1.45)+2;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=(n-w)/2;A[1,2]+=(n-h)/2;blit(im,cv2.warpAffine(a,A,(n,n),flags=0),cv2.warpAffine(m.astype(np.uint8),A,(n,n),flags=0)>0,x,y)
BT=np.tile(B8+.5,(66,38))[:H,:W];n1=noise(H,W,1.2,2);n2=noise(H,W,4,5);n3=noise(H,W,14,6);n5=noise(H,W,30,8)
TY=318;NC=9;CW_=34
def hexp(x,y,r):return np.array([(x+r*math.cos(math.radians(60*i+30)),y+r*math.sin(math.radians(60*i+30))) for i in range(6)])
def tpos(c,r):return (11+CW_*c+(17 if r%2 else 0),TY+r*29)
NR_=2
TPAL=hx('06204a 0c3a7c 1660b4 2c8ee0 5cbcf6 a4e4ff e8fbff')
def tilespr(on=True):
    n=40;Y,X=np.mgrid[0:n,0:n].astype(float);x,y=X-19.5,Y-19.5;d=np.max([np.abs(x*math.cos(a)+y*math.sin(a)) for a in np.radians([0,60,120])],0);R=16.2;m=d<R;v=.50-.012*(x+y*1.3)+.05*noise(n,n,1.5,3);v=np.where(d>R-3.2,.72-.030*(x+y*1.2),v);v+=.30*np.exp(-(((x+5)/6)**2+((y+6)/3.4)**2));im=ramp(np.clip(v,0,.99),TPAL,.8);im[(d>R-3.9)&(d<=R-3.2)]=(8,36,84);im[m&(d>R-1.1)]=(4,12,34)
    k=np.abs(d-7.5)<.7;im[k&(BT[:n,:n]<.8)]=(120,206,250);return im.astype(np.uint8),m
TI,TM_=tilespr();_g=(TI@np.array([.3,.59,.11]))
HEP=hx('2c0a10 521a1c 7c2e22 a4482a c86a36 e69450 f8bf7c ffe6b8');DEAD=hx('0e0c16 1c1a2a 2e2c40 444258 5c5a70 787688 98969f bcb8bc')
def cellfield():
    a,i,g=cells(H,W,58,50,HEP,(44,8,14),7,nuc=(11,10,hx('32124a 62358c b088d8'),1.),lw=1.6,jit=.34);b,_,_=cells(H,W,58,50,DEAD,(10,6,16),7,nuc=(7,6,hx('08060e 14101e 2a2438'),1.),lw=2.4,jit=.34);a=a.astype(np.uint8);b=b.astype(np.uint8);r=np.random.default_rng(4)
    for im,p,l in((a,hx('6a1c14 a83c20 e07838 ffc070'),(60,12,14)),(b,hx('1a1826 343246 56546a 807e92'),(12,10,18))):
        r=np.random.default_rng(4)
        for k in range(210):
            x,y=r.uniform(4,296),r.uniform(TY+30,516);ro=r.uniform(0,3.14)
            if g[int(y),int(x)]<7:continue
            u=((X_-x)*math.cos(ro)+(Y_-y)*math.sin(ro));w=(-(X_-x)*math.sin(ro)+(Y_-y)*math.cos(ro));q=(u/5.2)**2+(w/2.7)**2;s=q<1.45;im[s]=l;s=q<1;im[s]=ramp(np.clip(.62-.09*(Y_-y)-.05*(X_-x)+.22*np.sin(u*2.2),0,.99),p,.6)[s]
    ck=(np.abs(n2)<.10)&(g>3);b[ck]=(10,8,16);return a,b,i
CA,CB,CI=cellfield();LO=Y_>TY+4+6*np.sin(X_/23);LE=np.abs(Y_-(TY+4+6*np.sin(X_/23)))<1.2
def backdrop():
    im=np.zeros((H,W,3));v=.40+.10*n5+.08*n3-.0004*(Y_-120)+.30*np.exp(-(((X_-150)/130)**2+((Y_-190)/90)**2));im[:]=ramp(np.clip(v,0,.99),hx('1c0818 34101e 561c24 7c2e2a a04a34 c26c44'),.95)
    # folded sheets, like the inside of a busy cell
    for j in range(7):
        yc=140+j*24+7*np.sin(X_/31+j*1.7)+4*n5;e=np.abs(Y_-yc);sd=np.exp(-((X_-(10 if j%2 else 290))/92)**2);k=(e<5.5)&(BT<sd*1.15);im[k]=ramp(np.clip(.62-.07*(Y_-yc)+.06*n1,0,.99),hx('4a1428 7a2838 a84a48 d07a5e f0b088'),.8)[k];k=(np.abs(e-6)<.8)&(sd>.35);im[k]=(44,10,24);dt=(e<2)&(((X_+j*5)%9)<2.4)&(sd>.35);im[dt]=(120,50,120)
    # blood on top
    k=Y_<92+3*np.sin(X_/27);v=.42+.10*np.sin((Y_+5*n3)/6)+.06*n1+.16*np.exp(-((Y_-46)/22)**2);im[k]=ramp(np.clip(v,0,.99),hx('240410 460a18 6e1420 962430 b83a3c'),.9)[k]
    w=Y_-(92+3*np.sin(X_/27));k=(w>=0)&(w<17);v=.62-.030*w+.12*np.sin(X_/3.1+n2)+.05*n1;im[k]=ramp(np.clip(v,0,.99),hx('5a1430 903050 c45a68 ec9484 ffd0ae'),.8)[k];k=(np.abs(w)<1)|(np.abs(w-17)<1);im[k]=(40,6,22)
    for x in(52,150,248):
        d=np.abs(X_-x);k=(w>-1.5)&(w<18.5)&(d<13+1.6*np.sin(w/2));im[k]=ramp(np.clip(.32+.012*w,0,.99),hx('240410 561c24 7c2e2a a04a34'),.8)[k];k=(w>-1)&(w<18)&(np.abs(d-13.5)<1.1);im[k]=(255,214,176)
        u=(X_-x);k=(np.hypot((np.abs(u)-24)/8,(w-8)/4.6)<1);im[k]=ramp(np.clip(.6-.05*w-.02*u*0,0,.99),hx('32124a 62358c 9a70c8'),.6)[k]
    return im.clip(0,255).astype(np.uint8)
BK_=backdrop()
def rbcs():
    o=[]
    for r,sq in((12,1.),(12,.6),(10,.8),(11,.42)):
        n=30;Y,X=np.mgrid[0:n,0:n].astype(float);x,y=X-14.5,(Y-14.5)/sq;d=np.hypot(x,y)/r;m=d<1;v=.66-.35*(x+y*1.2)/r*.5-.42*np.exp(-(d/.42)**2)*(sq>.5)+.2*np.exp(-((d-.75)/.12)**2);im=ramp(np.clip(v,0,.99),hx('4a0610 8a1220 c82a30 ec5a4c ffa088'),.7);im[m&(d>.86)]=(60,4,14);o.append((im.astype(np.uint8),m))
    return o
RBC=rbcs()
# enzymes: folded violet machines on which the drug is worked
def enz():
    n=70;im=np.zeros((n,n,3),np.uint8);r=np.random.default_rng(8)
    for i in range(34):
        a=r.uniform(0,6.283);d=r.uniform(6,24);x,y=35+d*math.cos(a),35+d*math.sin(a)*.8
        if abs(x-35)<8 and y<35:continue
        _b_=M.blob(im,x,y,r.uniform(6,10),r.uniform(6,10),hx('240a44 48207c 7644b4 a678dc d8b8f6 fff0ff'),(20,4,36),i)
    m=im.sum(-1)>0;return im,m
EN_=enz();EX=[(70,196),(158,176),(244,200)]
DRG=hx('5a5464 a09cac d8d4dc f6f4f6 ffffff');SAFE=hx('0a4a44 1c8a78 4cc8a8 a4f0d4 f0fff8');TOX=hx('6a1804 b83808 f0701a ffae48 ffe8a8')
def toxic(im,x,y,r,t,s=0):
    a0=t*5+s
    for i in range(7):
        a=a0+i*.8976;p=(int(x+(r+4)*math.cos(a)),int(y+(r+4)*math.sin(a)));cv2.line(im,(int(x),int(y)),p,(74,16,4),3);cv2.line(im,(int(x),int(y)),p,(255,150,50),1)
    _b(im,x,y,r,TOX,(74,16,4))
class Sim:
    """beads, tiles and cells, solved once from the cue times"""
    def __init__(s,normal,flood,gone,hurt,end,rebuild,rend):
        r=np.random.default_rng(11);s.tox=[];s.tl={(c,q):[] for q in range(NR_) for c in range(NC)};s.dm=np.full(CI.max()+1,1e9);s.hit=[];tl=list(s.tl)
        FALL=.62
        # normal life: one at a time, always caught, tile comes back
        t=normal;i=0
        while t<flood-.1:
            c=[2,6,4,7,1,5,3,8][i%8];s.tox.append((t,EX[i%3],tpos(c,0),FALL,1));s.tl[(c,0)].append((t+FALL,t+FALL+.75));t+=.52;i+=1
        # flood: every bead takes a tile for good
        order=[(c,0) for c in r.permutation(NC)]+[(c,1) for c in r.permutation(NC)];n=len(order);T=np.interp(np.arange(n),[0,n*.55,n-1],[flood+.30,lp(flood,gone,.62),gone])
        for (c,q),th in zip(order,T):s.tox.append((th-FALL,EX[int(r.integers(3))],tpos(c,q),FALL,1));s.tl[(c,q)].append((th,1e9))
        # nothing left: they land on the cells
        ids=np.unique(CI[TY+20:H-4]);ys={k:Y_[CI==k].mean() for k in ids};xs={k:X_[CI==k].mean() for k in ids};od=sorted([k for k in ids if (CI[TY+10:]==k).sum()>60],key=lambda k:ys[k]+r.uniform(-24,24));m=int(len(od)*.75)
        for k,th in zip(od[:m],np.linspace(hurt+.12,end-.1,m)):
            s.dm[k]=th;s.tox.append((th-FALL,EX[int(r.integers(3))],(xs[k],max(TY-6,ys[k]-8)),FALL,0));s.hit.append((th,xs[k],ys[k]))
        for j in range(26):th=r.uniform(hurt,end+.6);s.tox.append((th-FALL,EX[int(r.integers(3))],(r.uniform(10,290),r.uniform(TY,TY+110)),FALL,0));s.hit.append((th,)+s.tox[-1][2])
        # rebuild
        s.rt={k:rebuild+(rend-rebuild)*(j/(n-1)) for j,k in enumerate([(c,1) for c in range(NC)]+[(c,0) for c in range(NC)])};s.reb=rebuild
        t=rebuild+.75;i=0
        while t<rend+3:
            c=[2,6,4,7,1,5,3,8][i%8];s.tox.append((t,EX[i%3],tpos(c,0),FALL,1));s.tl[(c,0)].append((t+FALL,t+FALL+.55)) if t+FALL>s.rt[(c,0)] else None;t+=.45;i+=1
        s.r0=rebuild-1.
    def tile(s,k,t):
        """(present 0..1, seconds since last change)"""
        if t>s.r0:
            q=t-s.rt[k]
            if q<0:return 0,9
            for a,b in s.tl[k]:
                if a>s.r0 and a<=t<b:return 0,t-a
                if a>s.r0 and b<=t<b+.2:return 1,t-b
            return 1,q
        for a,b in s.tl[k]:
            if a<=t<b and a<s.r0:return 0,t-a
            if b<=t<b+.2:return 1,t-b
        return 1,9
    def level(s,t):
        a=[s.tile(k,t)[0] for k in s.tl];return sum(a)/len(a)
def flowrbc(im,t,seed=2,n=15,sp=70,dense=1.):
    r=np.random.default_rng(seed)
    for i in range(n):
        x=(r.uniform(0,340)+t*sp*r.uniform(.8,1.25))%340-20;y=r.uniform(8,76)+3*math.sin(t*2+i);a,m=RBC[i%4];X0,Y0=int(x)-15,int(y)-15;xa,xb,ya,yb=max(0,X0),min(W,X0+30),max(0,Y0),min(H,Y0+30)
        if xa<xb and ya<yb:q=m[ya-Y0:yb-Y0,xa-X0:xb-X0];im[ya:yb,xa:xb][q]=a[ya-Y0:yb-Y0,xa-X0:xb-X0][q]
def workshop(S,t,rate=1.,heal=None,nac=False):
    im=BK_.copy();flowrbc(im,t)
    # cells behind the wall
    lo=LO;dead=S.dm[CI]<t if heal is None else np.zeros((H,W),bool);im[lo]=CA[lo];dl=dead&lo;im[dl]=CB[dl];im[LE]=(44,8,16)
    fresh=dead&(t-S.dm[CI]<.16) if heal is None else None
    if fresh is not None and fresh.any():k=fresh&lo;im[k]=np.clip(im[k]*.4+np.array([255,170,70])*.6,0,255)
    # drug beads: down through the gaps, over the machine, away to the right, changed and harmless
    r=np.random.default_rng(21);N_=int(16*rate)
    for i in range(N_):
        j=i%3;ex,ey=EX[j];gx=(52,150,248)[j];per=1.9/max(1.,rate**.4);u=(r.uniform()+t/per)%1;ox=r.uniform(-7,7);oy=r.uniform(-7,7)
        if u<.45:k=u/.45;x=lp(gx,ex,k)+ox;y=lp(20 if u>.03 else 0,ey-14,k)+oy;p=DRG;l=(50,44,60)
        else:k=(u-.45)/.55;x=lp(ex,ex+200,k**1.3)+ox;y=lp(ey-14,ey+30-20*math.sin(k*3.1),k)+oy;p=SAFE;l=(4,40,40)
        if -8<x<W+8:_b(im,x,y,5.2,p,l)
    for j,(x,y) in enumerate(EX):bput(im,EN_[0],EN_[1],x+math.sin(t*9+j)*.8,y+math.sin(t*3+j)*2,1.,5*math.sin(t*2.6+j*2))
    # tiles
    for (c,q) in sorted(S.tl,key=lambda k:-k[1]):
        on,since=S.tile((c,q),t);x,y=tpos(c,q);y+=1.2*math.sin(t*2.2+c*.7+q)
        if on:
            sc=1+.35*max(0,1-since/.15) if since<.15 else 1.;bput(im,TI,TM_,x,y,sc)
            if since<.12:cv2.circle(im,(int(x),int(y)),20,(230,250,255),2)
        else:
            if since<.10:bput(im,np.full_like(TI,255),TM_,x,y,1.12)
            elif since<.45:
                k=(since-.1)/.35
                for z in range(6):a=z*1.047+.3;px_,py=x+(8+24*k)*math.cos(a),y+(8+24*k)*math.sin(a)+30*k*k;cv2.fillPoly(im,[np.array([(px_-3*(1-k)-1,py),(px_+1,py-4*(1-k)-1),(px_+3*(1-k)+1,py+2)]).astype(np.int32)],(120,210,250))
            pts=[hexp(x,y,17).astype(np.int32)];cv2.polylines(im,pts,True,(40,70,110) if (t*3+c)%1<.8 else (70,110,160),1)
    # toxic beads
    for i,(t0,a,b,d,c) in enumerate(S.tox):
        k=(t-t0)/d
        if 0<=k<1:
            x=lp(a[0]+6,b[0],k);y=lp(a[1]+16,b[1]-(12 if c else 0),k*k*.6+k*.4)
            for z in range(1,4):q=max(0,k-.05*z);im[int(np.clip(lp(a[1]+16,b[1]-12,q*q*.6+q*.4),0,H-3)):,][:2,int(np.clip(lp(a[0]+6,b[0],q),0,W-3)):][:,:2]=(255,170,80)
            toxic(im,x,y,5.2,t,i)
        elif 1<=k<1.35 and c:       # wrapped up: a dull blue-grey crumb
            z=(k-1)/.35;_b(im,b[0],b[1]-12-16*z,4.6*(1-.5*z),hx('2c3c54 5c7490 98b0c4 d4e4ec'),(12,20,36))
    if heal is None:
        for th,x,y in S.hit:
            if 0<=t-th<.2:z=(t-th)/.2;cv2.circle(im,(int(x),int(y)),int(4+18*z),(255,220,130) if z<.5 else (220,90,40),2)
    if nac:                          # the antidote arrives and becomes tiles
        for k,rt in S.rt.items():
            q=(t-rt+.55)/.55
            if 0<=q<1:x,y=tpos(*k);x0=(52,150,248)[k[0]%3];xx,yy=lp(x0,x,q),lp(70,y,q**1.4);_b(im,xx,yy,6,hx('04383c 0c7c7c 34c4b8 a0f4e4 ffffff'),(2,24,28));im[int(yy)-12:int(yy)-8,int(xx)-1:int(xx)+1]=(150,250,236)
    return np.ascontiguousarray(im)
if __name__=='__main__':
    S=Sim(12.3,16.34,18.3,19.1,21.2,35.7,36.9);o=[workshop(S,14.6),workshop(S,16.9,2),workshop(S,17.7,2.4),workshop(S,19.0,2.4),workshop(S,20.8,2.),workshop(S,36.4,1,True,True)];print([round(S.level(x),2) for x in(14.6,16.9,17.4,17.7,18,18.4,20,35.8,36.4,37.2)])
    import time;a=time.time();[workshop(S,18+i/30,2.4) for i in range(5)];print((time.time()-a)/5)
    cv2.imwrite('/home/claude/px/vid/silentshield/ref/w.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.1,fy=1.1,interpolation=0))
