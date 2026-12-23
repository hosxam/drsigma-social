"""painted things: the cobalt track, batons, sperm, egg, tubule, folders, calendar, score board"""
from kit import *
X,Y=X_,Y_;BM=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W]
AD='/home/claude/px/vid/bothnames/a/';ld=lambda n:pickle.load(open(AD+n+'.pkl','rb'))
PK=(255,92,170);TL=(60,230,180);OL=(12,10,26);CRM=(246,241,226)
COB=hx('060a2c 0c1448 12206a 1a3290 2446b4 3460d2 5080e8 78a4f4 a8ccfc');MAGP=hx('2a0420 5a0e42 8c1c5e c83c8c f070b0 ffacd4 ffe4f2');TEAP=hx('04201a 0a4436 14705a 28a482 58d4ae a0f0d6 ecfffa')
def ID_(im):I=Image.fromarray(im);d=ImageDraw.Draw(I);d.fontmode='1';return I,d
def glow(im,x,y,r,col,a=.8):
    x0,x1,y0,y1=max(0,int(x-r)),min(W,int(x+r)),max(0,int(y-r)),min(H,int(y+r))
    if x1<=x0 or y1<=y0 or a<=0:return
    s=(slice(y0,y1),slice(x0,x1));d=np.hypot(X[s]-x,Y[s]-y)/r;k=BM[s]<np.clip(1-d,0,1)**1.4*a;R=im[s];R[k]=(R[k]*.42+np.array(col)*.58).astype(np.uint8)
def stick(im,d,dx=0,dy=0,k_=1.):
    x,y=d['o'];x=int(x+dx);y=int(y+dy);h,w=d['m'].shape;x0,x1,y0,y1=max(0,x),min(W,x+w),max(0,y),min(H,y+h)
    if x1<=x0 or y1<=y0:return
    s=(slice(y0,y1),slice(x0,x1));q=(slice(y0-y,y1-y),slice(x0-x,x1-x));k=d['m'][q];im[s][k]=d['im'][q][k] if k_==1 else (d['im'][q][k]*k_).astype(np.uint8)
# ------------------------------------------------ track seen from above, lanes sweep behind the anatomy
def _lanes():
    r=np.hypot(X+330,Y-300);n=noise(H,W,2,5);n9=noise(H,W,26,6);u=(r-300)/58.;v=.36+.07*n9+.035*n+.05*(np.floor(u)%2)-.16*np.hypot((X-150)/210,(Y-250)/300);im=ramp(np.clip(v,0,.99),COB,.9);e=np.abs(u-np.round(u))*58;k=(e<1.7);im[k]=ramp(np.clip(.62+.1*n,0,.99),hx('4460b0 86a4dc c4d8f6 ffffff'),.8)[k];return (im*.86).astype(np.uint8),r
LANE,LR=_lanes();LA_=np.arctan2(Y-300,X+330)
def lanes(t):
    im=LANE.copy();u=(LR-300)/58.;f=np.floor(u);p=(LA_*2.6-t*.55-f*.37)%1;k=(np.abs(u-f-.5)<.05)&(p<.16)&(BM<p*5);im[k]=(120,160,240);return im
# ------------------------------------------------ the stadium
HY=196
_z=60./np.maximum(Y-HY,.6);_wx=(X-150)*_z/60.
def _stad():
    n=noise(H,W,2,5);im=ramp(np.clip(.25+.6*(Y/HY)**2+.05*noise(H,W,20,3),0,.99),hx('060818 0c1030 161a4c 24246a 3a3084 5a409a'),.9)
    r=np.random.default_rng(5)
    for i in range(70):im[int(r.integers(0,90)),int(r.integers(0,W))]=(180,190,240)
    # stands, two tiers with a crowd
    for y0,y1,b in((112,150,.30),(154,190,.40)):
        k=(Y>=y0)&(Y<y1);v=b+.10*n;im[k]=ramp(np.clip(v,0,.99),hx('0a0a22 141638 22244e 343466 4a4a84'),.8)[k]
        for y in range(y0+3,y1-2,4):
            for x in range(1+(y//4%2)*2,W,4):
                if r.random()<.82:c=[(214,90,150),(70,180,150),(230,190,90),(200,206,230),(110,120,210),(190,110,90)][int(r.integers(6))];g=.45+.5*r.random();im[y,x]=[int(q*g) for q in c];im[y+1,x-1:x+2]=[int(q*g*.6) for q in c]
        im[y1:y1+3,:]=(150,160,200);im[y1+3,:]=(16,16,40)
    im[104:112,:]=(30,32,74);im[104:106,:]=(120,130,190);im[193:196,:]=(210,220,244)
    return im
STAD=_stad();_rng=np.random.default_rng(9);_nn=noise(H,W,1.1,8);_FAR=np.clip((Y-HY)/90.,0,1)
def stadium(t,z=0.,lit=1.,lamps=1.,hers=1.,his=1.):
    """z: distance run (in lane units)"""
    im=STAD.copy();g=Y>=HY;d=_z*6+z;v=.34+.10*_FAR+.05*_nn*_FAR+.04*np.sin(d*2.2)*(_z<4);lane=np.floor(_wx/ .62+.5);w=np.abs(_wx/.62-np.floor(_wx/.62)-.0);w=np.minimum(w,1-w)*.62
    v=v+.05*(lane%2);im[g]=ramp(np.clip(v,0,.99),COB,.9)[g]
    a=g&(np.abs(_wx/.62+.5)<.5);b=g&(np.abs(_wx/.62-.5)<.5)
    for k,c,s in((a,MAGP,hers),(b,TEAP,his)):
        if s>0:q=k&(BM<.80*s);im[q]=ramp(np.clip(v*.95,0,.99),c,.8)[q]
    lw=np.maximum(.022,.0*_z);ln=g&(w<lw)&(np.abs(_wx)<2.6);im[ln]=(236,242,255);cr=g&((d%5.)<.16+_z*.02)&(_z<9)&(np.abs(_wx)<.64);im[cr]=(236,242,255)
    out=g&(np.abs(_wx)>2.6);im[out]=ramp(np.clip(v,0,.99),hx('062018 0c3826 145238 20704a 34905e 5cb47c'),.9)[out]
    if lamps>0:
        for x in(38,262):
            glow(im,x,40,90,(210,226,255),.55*lamps)
    for x in(38,262):
        im[44:112,x-2:x+3]=(60,66,110);cv2.rectangle(im,(x-22,24),(x+22,50),OL,-1);cv2.rectangle(im,(x-20,26),(x+20,48),(44,50,90),-1)
        for i in range(4):
            for j in range(2):cv2.circle(im,(x-14+i*9,32+j*10),3,(255,255,236) if lamps*4>i+.1 else (70,76,110),-1)
    if lit<1:k=BM<(1-lit)*.86;im[k]=(im[k]*.30).astype(np.uint8)
    return im
def arch(im,t,s,on=8,y=HY+4):
    """finish gate standing on the track; s = scale; on = lamps lit out of 8"""
    w,h=int(84*s),int(92*s);x0,x1=150-w,150+w;yt=int(y-h);b=max(3,int(9*s))
    for x in(x0,x1-b):cv2.rectangle(im,(x,yt),(x+b,int(y)),OL,-1);cv2.rectangle(im,(x+1,yt+1),(x+b-1,int(y)-1),(226,232,246),-1);cv2.rectangle(im,(x+b//2,yt+1),(x+b-1,int(y)-1),(150,160,196),-1)
    bh=int(34*s);cv2.rectangle(im,(x0-3,yt-bh//2),(x1+3,yt+bh//2),OL,-1);cv2.rectangle(im,(x0-1,yt-bh//2+2),(x1+1,yt+bh//2-2),(250,206,70) if on>0 else (70,70,96),-1)
    if s>.75:txt(im,(150,yt+1),'FINISH',VT(48) if s>1.2 else VT(32),(30,20,40) if on>0 else (36,36,56),'mm')
    n=8
    for i in range(n):
        x=int(x0+(x1-x0)*(i+.5)/n);r=max(2,int(5*s));l=i<on;yy=yt-bh//2-r;cv2.circle(im,(x,yy),r+1,OL,-1);cv2.circle(im,(x,yy),r,(255,244,170) if l else (58,58,84),-1)
        if l:glow(im,x,yy,r*4,(255,226,120),.6)
def baton(im,x,y,L,r,ang,pal,gl=1.,end=.0,shade=None):
    """a ringed relay baton. ang degrees, end: how much of the round end we see"""
    a=math.radians(ang);ca,sa=math.cos(a),math.sin(a);R=int(L/2+r+4);x0,x1,y0,y1=max(0,int(x-R)),min(W,int(x+R)),max(0,int(y-R)),min(H,int(y+R))
    if x1<=x0 or y1<=y0:return
    if gl>0:glow(im,x,y,L*.75+r*2,pal[4],.62*gl)
    s=(slice(y0,y1),slice(x0,x1));dx,dy=X[s]-x,Y[s]-y;u=dx*ca+dy*sa;w=(-dx*sa+dy*ca)/r;e=r*end
    lim=L/2+e*np.sqrt(np.clip(1-w*w,0,1));k=(np.abs(w)<1)&(u<lim)&(u>-lim);ol=(np.abs(w)<1+1.6/r)&(u<lim+1.6)&(u>-lim-1.6)&~k;nz=np.sqrt(np.clip(1-w*w,0,1));up=(-ca if ca>0 else ca)*w*-1
    ly=np.clip(nz*.62+w*(.55 if ca<0 else -.55),0,1);v=.12+.62*ly+.35*np.exp(-((w*(1 if ca>=0 else -1)+.42)/.13)**2);b=BM[s]-.5;c=pal[np.clip(np.floor(np.clip(v,0,.99)*len(pal)+b*.7),0,len(pal)-1).astype(int)]
    wt=hx('5a5a86 9a9cc4 d0d4ec f8f8ff ffffff');cw=wt[np.clip(np.floor(np.clip(v,0,.99)*5+b*.7),0,4).astype(int)];ring=(np.abs(np.abs(u)-L*.30)<L*.055)|(np.abs(u)>L/2-L*.06);c[ring]=cw[ring]
    T=im[s];T[ol]=OL;T[k]=c[k]
    if end>.15:
        q=((u-L/2)/max(e,1))**2+w*w<1;T[q]=pal[1];q=((u-L/2)/max(e*.72,1))**2+(w/.72)**2<1;T[q]=pal[0]
# ------------------------------------------------ sperm, eggs
def sperm(im,x,y,ang,s,ph,pal=0,dim=1.):
    """ang = heading in radians; s = head half length in px"""
    ca,sa=math.cos(ang),math.sin(ang);C=((222,240,255),(150,190,236),(70,104,180)) if pal==0 else ((236,255,246),(130,232,196),(24,120,96));C=[tuple(int(q*dim) for q in c) for c in C]
    P=[]
    for i in range(16):u=i/15;d=-s*.9-u*s*7.2;w=math.sin(ph-u*8.5)*s*(.20+.95*u);P.append((x+ca*d-sa*w,y+sa*d+ca*w))
    P=np.array(P)
    if s>3.4:cv2.polylines(im,[np.round(P).astype(np.int32)],False,tuple(int(q*.25) for q in C[2]),4 if s>7 else 3)
    cv2.polylines(im,[np.round(P[:6]).astype(np.int32)],False,C[1],3 if s>7 else 2 if s>5 else 1);cv2.polylines(im,[np.round(P[5:]).astype(np.int32)],False,C[1],2 if s>8 else 1)
    c=(int(round(x)),int(round(y)));D=math.degrees(ang);a,b=max(2,int(round(s*1.25))),max(1,int(round(s*.78)));cv2.ellipse(im,c,(a+1,b+1),D,0,360,(10,14,40),-1);cv2.ellipse(im,c,(a,b),D,0,360,C[1],-1)
    if s>3:cv2.ellipse(im,(int(round(x+ca*s*.25)),int(round(y+sa*s*.25))),(max(1,int(s*.8)),max(1,int(s*.5))),D,0,360,C[0],-1)
    if s>6:cv2.ellipse(im,(int(round(x-ca*s*.35)),int(round(y-sa*s*.35))),(int(s*.42),int(s*.42)),D,0,360,C[2],-1);cv2.circle(im,(int(x+ca*s*.4-2),int(y+sa*s*.4-2)),max(1,int(s*.16)),(255,255,255),-1)
def _egg(R=84):
    n=2*R+40;y,x=np.mgrid[0:n,0:n]-n/2+.5;r=np.hypot(x,y)/R;b=np.tile(B8,(n//8+1,n//8+1))[:n,:n];o=np.zeros((n,n,3),np.uint8);nz=cv2.resize(noise(H,W,1.5,12)[:n,:n] if n<=W else noise(H,W,1.5,12),(n,n));n6=noise(H,W,7,13)[:n,:n];lt=(-x*.5-y*.62)/R/.8
    def rm(v,p,k):p=hx(p);o[k]=p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+b*.8),0,len(p)-1).astype(int)][k]
    k=r<1;v=.50+.22*lt+.16*np.sin(r*46)*(r>.8)+.05*nz;rm(v,'3a4c86 5a74b0 86a2d4 b4cdee dcecfc ffffff',k);o[(r>.982)&k]=(24,28,70)
    k=r<.80;o[k]=(28,34,86);k=r<.765;sph_=np.sqrt(np.clip(1-(r/.765)**2,0,1));v=.22+.34*sph_+.30*lt+.055*nz+.06*n6;rm(v,'4a1c10 7a3818 aa5e24 d48c38 f0b656 fcd884 fff0be fffbe8',k);o[(r>.752)&k]=(70,26,16)
    k=np.hypot(x-R*.02,y+R*.775)<R*.085;o[k]=(230,170,90);e=np.abs(np.hypot(x-R*.02,y+R*.775)-R*.085)<1.2;o[e]=(70,26,16)
    hl=(np.hypot((x+R*.40)/1.7,(y+R*.46))<R*.07);o[hl]=(255,255,244);return o,r<1
EGG=_egg()
def _cor(R=30):
    """the egg as it leaves the ovary: wrapped in its small cells"""
    n=2*R+26;y,x=np.mgrid[0:n,0:n]-n/2+.5;o=np.zeros((n,n,3),np.uint8);m=np.zeros((n,n),bool);r=np.random.default_rng(6)
    for i in range(96):
        a=r.uniform(0,6.283);d=R*(.70+.36*math.sqrt(r.random()));cx,cy=math.cos(a)*d,math.sin(a)*d;q=np.hypot(x-cx,y-cy)
        rr=r.uniform(3.6,5.2);k=q<rr;m|=k;o[k]=(110,46,70);k=q<rr-1;o[k]=(240,170,130);k=np.hypot(x-cx+1.2,y-cy+1.2)<rr*.42;o[k]=(255,226,190)
    e=cv2.resize(EGG[0],None,fx=R*.80/84,fy=R*.80/84,interpolation=cv2.INTER_AREA);em=cv2.resize(EGG[1].astype(np.uint8),(e.shape[1],e.shape[0]),interpolation=0)>0;a=(n-e.shape[0])//2;T=o[a:a+e.shape[0],a:a+e.shape[1]];T[em]=e[em];m[a:a+e.shape[0],a:a+e.shape[1]]|=em;return o,m
COR=_cor()
# ------------------------------------------------ a sperm-making tubule, cut across
def _tub():
    th=np.arctan2(Y-236,X-150);r=np.hypot(X-150,Y-236)*(1+.03*np.sin(th*3+1)+.015*np.sin(th*7));w=720
    A=[]
    for sx,sy,p,nu,sd in((30,30,'2c0a22 5a1a44 8a3060 b84c78 dc7a96 f6b4c0','a',3),(27,25,'3a1020 6c2036 9c3c4c c86464 e89488 fcc8b4','b',4),(17,16,'4a2030 7e3c4a b06068 d88c8a f4bcb0 ffe4d8','c',5)):A.append(cells(H,w,sx,sy,hx(p),(40,8,30),sd,nuc=(sx*.22,sx*.20,hx('240a44 4a1e78 7a48ac b48cd8'),.8))[0])
    im=ramp(np.clip(.36+.12*noise(H,W,9,3)+.06*noise(H,W,2,4)+.10*np.sin(X/7.+3*noise(H,W,20,8)),0,.99),hx('1a0818 34102a 54203c 78344e 9c5464 c08484'),.9)
    # neighbours
    for cx,cy,R in((-22,66,92),(318,70,86),(-14,430,96),(322,424,96),(150,500,70)):
        q=np.hypot(X-cx,Y-cy);k=q<R;t_=cells(H,W,17,16,hx('3a1020 6c2036 9c3c4c b85a60 d88880 f0b8a8'),(40,8,30),int(abs(cx)),nuc=(4,3.6,hx('240a44 4a1e78 7a48ac'),.8))[0];im[k]=(t_[k]*.72).astype(np.uint8);im[(np.abs(q-R)<3)]=(230,190,180);im[np.abs(q-R-3)<1]=OL;im[q<R*.34]=(30,10,34)
    u=((th+np.pi)/(2*np.pi)*w).astype(int)%w
    for a,(r0,r1) in zip(A,((101,136),(72,101),(48,72))):
        k=(r<r1)&(r>=r0);im[k]=a[np.clip((r-r0+40*(r0%7)).astype(int),0,H-1)%H,u][k]
    for R_ in(101,72):im[np.abs(r-R_)<.9]=(60,14,40)
    k=(r>=136)&(r<141);im[k]=ramp(np.clip(.6+.2*np.sin(th*60),0,.99),hx('8a5a5c c89a90 f4d4c4 fff4ea'),.8)[k];im[(r>=141)&(r<143)]=OL
    k=r<48;im[k]=ramp(np.clip(.5-.008*r[k].reshape(1,-1)+0,0,.99),hx('12081e 1e1236 2c1e54 40307a'),.9)[0] if 0 else ramp(np.clip(.75-.012*r,0,.99),hx('12081e 1e1236 2c1e54 40307a 5a48a0'),.9)[k];im[np.abs(r-48)<1]=(70,16,50)
    return im
TUB=_tub()
# ------------------------------------------------ paper things
FP=dict(her=hx('5a0e3a 8c1c5a bc3a80 de68a4 f290c0 ffbcdc ffe6f2'),his=hx('04342a 0c5a48 1c866a 38ae8c 66d0ae a4ead0 e4fff4'))
def slab(im,x,y,nm,who='her',w=236,h=31,rot=0.,tabx=40):
    """a folder lying flat, seen from its spine side: cover, papers, cover, name tab"""
    n=h+16;S=np.zeros((n,w+8,3),np.uint8);m=np.zeros((n,w+8),bool);p=FP[who];b=np.tile(B8,(n//8+1,w//8+3))[:n,:w+8];yy,xx=np.mgrid[0:n,0:w+8]
    def box(x0,y0,x1,y1,v):S[y0:y1,x0:x1]=p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+b*.8),0,len(p)-1).astype(int)][y0:y1,x0:x1];m[y0:y1,x0:x1]=1
    S[8:8+h,2:w+6]=OL;m[8:8+h,2:w+6]=1;box(4,10,w+4,18,.86-.0014*xx-.04*(yy-10));pv=(yy%2)*.22+.55+.04*np.sin(xx*.7);pp=hx('8a7e74 b8ac9c dcd2c0 f4eede ffffff');k=(yy>=19)&(yy<h+1)&(xx>=9)&(xx<w-1);S[k]=pp[np.clip(np.floor(np.clip(pv,0,.99)*5+b*.6),0,4).astype(int)][k];box(4,h+1,w+4,h+6,.60-.0014*xx)
    S[6:h+4,tabx:tabx+92]=OL;m[6:h+4,tabx:tabx+92]=1;S[8:h+2,tabx+2:tabx+90]=CRM;S[8:11,tabx+2:tabx+90]=p[3];txt(S,(tabx+46,8+(h-6)//2+2),nm,VT(32),(40,20,50),'mm');put(im,S,m,x,y,1.,rot)
def folder(im,x,y,nm,who,s=1.,rot=0.,flag=None,tick=0.):
    """a folder standing up, front view"""
    w,h=int(122*s),int(150*s);S=np.zeros((h+40,w+20,3),np.uint8);m=np.zeros(S.shape[:2],bool);p=FP[who];n,wd=m.shape;b=np.tile(B8,(n//8+1,wd//8+1))[:n,:wd];yy,xx=np.mgrid[0:n,0:wd]
    def bx(x0,y0,x1,y1,pal,v):S[y0-2:y1+2,x0-2:x1+2]=OL;m[y0-2:y1+2,x0-2:x1+2]=1;S[y0:y1,x0:x1]=pal[np.clip(np.floor(np.clip(v,0,.99)*len(pal)+b*.8),0,len(pal)-1).astype(int)][y0:y1,x0:x1]
    bx(12,6,12+int(w*.45),26,p,.50+0*xx);bx(14,14,w+6,h+16,hx('b8ac9c dcd2c0 f4eede ffffff'),.8-.1*(xx%3==0));bx(8,20,w+2,h+20,p,.74-.0016*xx-.0012*yy);bx(20,38,w-10,72,hx('f0e6d2 fcf6ea ffffff'),.6+0*xx);txt(S,((w+10)//2,56),nm,VT(48) if len(nm)<5 else VT(32),(40,20,50),'mm')
    for i in range(3):S[int(92+i*16)*1:int(95+i*16),24:w-14-(i==2)*30]=p[1]
    if tick>0:
        P=np.array([(w*.30,h*.80),(w*.46,h*.92),(w*.80,h*.62)]);q=int(2+tick*0);a=P[:2] if tick<.5 else P;cv2.polylines(S,[a.astype(np.int32)],False,OL,13);cv2.polylines(S,[a.astype(np.int32)],False,(255,240,120),8)
    put(im,S,m,x,y,1.,rot)
def calendar(im,x,y,big,sub,flip=0.,acc=(214,60,120),s=1.):
    """big wall calendar with a flipping page"""
    w,h=188,206;x0,y0=int(x-w/2),int(y-h/2);im[y0+7:y0+h+7,x0+6:x0+w+6]=(im[y0+7:y0+h+7,x0+6:x0+w+6]*.5).astype(np.uint8)
    for i in range(3,0,-1):cv2.rectangle(im,(x0-2+i*2,y0+i*3),(x0+w+1+i*2,y0+h+1+i*3),OL,-1);cv2.rectangle(im,(x0+i*2,y0+2+i*3),(x0+w-1+i*2,y0+h-1+i*3),(222,212,192),-1)
    cv2.rectangle(im,(x0-2,y0-2),(x0+w+1,y0+h+1),OL,-1);im[y0:y0+h,x0:x0+w]=np.where((BM[y0:y0+h,x0:x0+w]>.5)[...,None],np.array(CRM),np.array((238,231,212)));im[y0:y0+40,x0:x0+w]=acc;im[y0:y0+3,x0:x0+w]=tuple(min(255,q+60) for q in acc);im[y0+38:y0+41,x0:x0+w]=OL
    for i in range(7):cx=x0+20+i*25;cv2.rectangle(im,(cx-3,y0-9),(cx+3,y0+9),OL,-1);cv2.rectangle(im,(cx-1,y0-8),(cx+1,y0+7),(214,220,232),-1)
    bigtxt(im,big,x0+w//2,y0+104,5 if len(big)<3 else 4);txt(im,(x0+w//2,y0+176),sub,VT(32),(60,40,70),'mm')
    if flip>0:
        e=int((h-44)*(1-flip));yb=y0+42+e
        if flip<1:q=im[y0+42:yb,x0:x0+w];im[y0+42:yb,x0:x0+w]=(np.array([250,246,236])*(.72+.28*(1-flip))).astype(np.uint8);im[max(y0+42,yb-3):yb,x0:x0+w]=(150,140,130)
_BT={}
def bigtxt(im,s,cx,cy,k,col=(40,24,56),sh=(230,120,170)):
    if (s,k) not in _BT:
        d=ImageDraw.Draw(Image.new('1',(1,1)));w=int(d.textlength(s,font=VT(32)))+4;a=np.zeros((34,w,3),np.uint8);txt(a,(2,2),s,VT(32),(255,255,255));m=a[...,0]>128;ys,xs=np.nonzero(m);m=m[ys.min():ys.max()+1,xs.min():xs.max()+1];_BT[(s,k)]=np.kron(m,np.ones((k,k)))>0
    m=_BT[(s,k)];h,w=m.shape;x0,y0=int(cx-w/2),int(cy-h/2);im[y0+4:y0+h+4,x0+4:x0+w+4][m]=sh;im[y0:y0+h,x0:x0+w][m]=col
def tickbox(v,x,y,s,on,col,q=1.):
    v[y-1:y+s+1,x-1:x+s+1]=(8,8,16);v[y:y+s,x:x+s]=(236,238,246) if on else (34,40,64)
    if on:
        P=np.array([(x+s*.18,y+s*.52),(x+s*.42,y+s*.78),(x+s*1.02,y+s*.02)]).astype(np.int32);cv2.polylines(v,[P],False,(8,8,16),6);cv2.polylines(v,[P],False,col,3)
    else:v[y+2:y+s-2,x+2:x+s-2]=(20,24,44)
def board(v,t,t0,her,him,y=26,blink=False):
    """the score: who has been checked"""
    y=int(lp(-80,y,ss(t,t0,t0+.18)));x,w,h=14,242,62
    if y<2:return
    v[y+4:y+h+4,x+4:x+w+4]=(6,6,14);v[y-2:y+h+2,x-2:x+w+2]=OL;v[y:y+h,x:x+w]=(22,26,52);v[y:y+2,x:x+w]=(250,206,70)
    txt(v,(x+w-9,y+9),'CHECKED',SK,(170,180,220),'ra')
    for j,(nm,n,N,c) in enumerate((('HER',her,3,PK),('HIM',him,1,TL))):
        yy=y+5+j*28;txt(v,(x+10,yy),nm,VT(32),c)
        for i in range(N):tickbox(v,x+62+i*32,yy+4,20,i<n,c if c is not TL else (20,170,130))
        if j==1 and n<N and blink and int(t*5)%2==0:cv2.rectangle(v,(x+59,yy+1),(x+85,yy+27),(255,206,70),2)
