from art import *
import cv2
W,H=300,520
LUM=(96,196)  # lumen y range
MEM=262
PINK=hx('4a1030 7c1f45 a93358 cf5570 ea8289 f9b3a8 ffe0cf');WALL=hx('3b0d1f 5f1530 8a2340 b23b50 d35e66 ee8f88');MUS=hx('571328 7b1e35 a13144 c24c55 dc6d6a f0968a ffc4b0');MUSD=hx('22101f 331729 472036 5c2d44 744057 8d5a6c a87c88')
DK=hx('070b12 0c141c 122029 1a2e38 254049 35555c 4d7274')
def static():
    im=np.zeros((H,W,3),np.uint8);Y,X=np.mgrid[0:H,0:W].astype(float)
    top=74+4*np.sin(X/31)+2*np.sin(X/13+1);
    dk,_,_=cells(H,W,21,16,DK,(4,6,10),3,nuc=(3.2,2.4,[(60,48,30),(96,74,40),(130,104,58)],.8));im[:]=dk
    # upper wall
    warp=-(4*np.sin(X/31)+2*np.sin(X/13+1))
    ws,_,_=cells(H,W,40,6.5,WALL,(38,8,22),5,warp=warp,nuc=(7,1.7,[(60,14,44),(88,28,62),(120,50,84)],.5))
    a=(Y>top-22)&(Y<LUM[0]-7);im[a]=ws[a]
    for o,c in((-22,(250,190,180)),(-21,(214,110,120)),(-19,(245,170,165)),(-16,(190,84,104)),(-14,(240,160,158))):
        k=np.abs(Y-(top+o+1.2*np.sin(X/9+o)))<.6;im[k]=c
    def endo(y0,y1,flip,seed):
        e,i,g=cells(H,W,17,60,PINK[2:],(120,30,58),seed,jit=.18,lw=.8);
        for y in range(y0,y1):
            u=(y-y0)/(y1-y0-1);u=1-u if flip else u;row=e[int(MEM/2)+0:int(MEM/2)+1].copy();gg=(np.arange(W)+seed*5)%17;c=PINK[[6,5,5,4,3,2][min(5,int(u*6))]]
            im[y]=c;im[y,(gg==0)]=(122,34,60);im[y,(gg==1)&(u<.6)]=PINK[6]
            nu=(abs(gg-9)<3)&(.3<u<.8);im[y,nu]=(140,48,84)
    endo(LUM[0]-7,LUM[0],True,1)
    # lumen
    v=np.clip((Y-LUM[0])/(LUM[1]-LUM[0]),0,1);v=.28+.5*np.sin(v*np.pi)+.07*noise(H,W,3,8,6);a=(Y>=LUM[0])&(Y<LUM[1]);im[a]=ramp(np.clip(v*.95,0,.99),hx('1d040c 2b0711 3a0a16 4a0e1b 5b1220'),.9)[a]
    endo(LUM[1],LUM[1]+8,False,3)
    im[LUM[1]+8]=(250,205,190);im[LUM[1]+9]=(176,70,90)
    # interstitium
    a=(Y>=LUM[1]+10)&(Y<MEM-9);v=.42+.12*noise(H,W,4,11,4)+.12*np.sin((Y-LUM[1])/12);im[a]=ramp(np.clip(v,0,.99),hx('2a1430 3a1d40 4b2950 5f3a62 775078'),.9)[a]
    r=np.random.default_rng(4)
    for k in range(16):
        x0=r.uniform(-20,W);p=bez([(x0,LUM[1]+12+r.uniform(0,38)),(x0+30,LUM[1]+12+r.uniform(0,38)),(x0+70,LUM[1]+12+r.uniform(0,38))],12);d,_=polyd(X,Y,p);q=(d<.7)&a;im[q]=(150,104,140);q=(d<.7)&a&((X.astype(int)%3)==0);im[q]=(196,150,176)
    return im
def interior(pal,seed=9,line=(52,10,26)):
    Y,X=np.mgrid[0:H,0:W].astype(float)
    wv=5*np.sin(X/40)+3*np.sin(X/17+2)
    # myofibrils: long bundles with sarcomere banding
    y=(Y+wv+X*.16);b=np.floor(y/15);u=(y/15-b);r=np.random.default_rng(seed);off=r.uniform(0,40,400)[(b+100).astype(int)]
    v=.30+.5*np.sin(np.pi*np.clip(u,0,1))**.7+.05*noise(H,W,1.3,seed,3)-.12*(u>.7)
    s=(X+off)%19;v-=.2*(s<2.2);v+=.10*((s>7)&(s<13));v+=r.uniform(-.06,.06,400)[(b+100).astype(int)]
    im=ramp(np.clip(v,0,.99),pal,.7);im[(u<.08)]=line;k=(u>.16)&(u<.26)&(s>5)&(s<15);im[k]=pal[-1]
    # cytoplasm strip near membrane
    a=Y<MEM+34+4*np.sin(X/22);v=.62+.1*noise(H,W,3,seed+3,3)-.25*np.clip((Y-MEM-10)/40,0,1);c=ramp(np.clip(v,0,.99),pal,.8);im[a]=c[a];d=np.abs(Y-(MEM+34+4*np.sin(X/22)))<.8;im[d]=line
    return im
def blob(im,cx,cy,rx,ry,pal,line,seed=0,fn=None,rot=0):
    Y,X=np.mgrid[0:im.shape[0],0:im.shape[1]].astype(float);c,s=math.cos(rot),math.sin(rot);U=((X-cx)*c+(Y-cy)*s)/rx;V=(-(X-cx)*s+(Y-cy)*c)/ry;d=U*U+V*V
    nz=np.sqrt(np.clip(1-d,0,1));v=.5+.38*(-U*.5-V*.75)+.3*(nz-.6)
    if fn is not None:v=fn(U,V,v)
    r=ramp(np.clip(v,0,.99),pal,.6);a=d<1;im[a]=r[a];e=(d>=1)&(d<(1+1.3/min(rx,ry))**2);im[e]=line
def organelles(im,dead=False):
    p=hx('2b1748 40256a 59378c 7752ad 9a78cc c3a8e8') if not dead else hx('1a1226 281c38 38294a 4a3a5e 5f4f74 7b6c90')
    r=np.random.default_rng(2)
    def nuc(U,V,v):return v+.10*noise(im.shape[0],im.shape[1],2,3)-.3*((U-.2)**2+(V-.1)**2<.09)
    blob(im,214,402,44,27,p,(20,8,34),fn=nuc,rot=-.1)
    m=hx('6d2a12 97431a c46a28 e6963f f8c56a ffe6a4') if not dead else hx('2e1d1d 412a28 583b35 6f4f46 87685c a18577')
    for x,y,t in((52,330,.2),(128,460,-.15),(262,322,-.25),(40,432,.35),(150,356,.1)):
        blob(im,x,y,19,9,m,(44,12,14),rot=t,fn=lambda U,V,v:np.where((np.abs(V)<.62)&(((U*7+.35*np.sin(V*5))%1.)<.34)&(np.abs(U)<.84),v-.34,v+.08))
def membrane(im):
    Y,X=np.mgrid[0:H,0:W]
    for y0,s in((MEM-8,1),(MEM+3,-1)):
        for x in range(-2,W+4,6):
            cx=x+(3 if s<0 else 0);d=(X-cx)**2+(Y-(y0+2.5))**2;im[d<=11]=(60,26,40);im[d<=7]=(244,178,84);im[(X-cx+1)**2+(Y-(y0+1.6))**2<=2.2]=(255,238,186)
    a=(Y>=MEM-2)&(Y<=MEM+2);im[a]=(92,40,58);k=a&((X%3)==0);im[k]=(226,160,120)
def rbc(n=26,lev=0):
    out=[];pal=[hx('3a0710 6d1019 a11a22 cf2f2d ee5646 ff9277'),hx('28050d 470b14 6a111b 8c1a22 a92a2c c5483f')][lev]
    for k,(tilt,ang) in enumerate(((.95,0),(.7,.5),(.45,-.6),(.3,1.1),(.8,-.3),(.38,.2),(.6,1.3),(.9,.8))):
        R=8.4 if lev==0 else 6.6;Y,X=np.mgrid[0:22,0:22]-10.5;c,s=math.cos(ang),math.sin(ang);U=(X*c+Y*s)/R;V=(-X*s+Y*c)/(R*tilt);d=np.sqrt(U*U+V*V);im=np.zeros((22,22,4),np.uint8)
        ring=1-np.abs(d-.68)/.36;v=.32+.42*np.clip(ring,0,1)-.26*(X*.5+Y*.8)/R-.16*(d<.34);a=d<1;im[a,:3]=pal[np.clip((v*6).astype(int),0,5)][a];im[a,3]=255
        e=(d>=1)&(d<1+1.25/(R*tilt));im[e]=(26,3,10,255);out.append(im)
    return out
def kion():
    R=6.6;Y,X=np.mgrid[0:17,0:17]-8.;d=np.hypot(X,Y);im=np.zeros((17,17,4),np.uint8);v=.55-.42*(X*.5+Y*.8)/R;p=hx('2f1163 4a1f96 6a35c9 8f5cf0 b48cff ded0ff');a=d<R;im[a,:3]=p[np.clip((v*6).astype(int),0,5)][a];im[a,3]=255;e=(d>=R)&(d<R+1.2);im[e]=(22,6,46,255)
    for y,row in enumerate(("1.1","1.1","11.","1.1","1.1")):
        for x,c in enumerate(row):
            if c=='1':im[6+y,6+x]=(255,255,255,255)
    for dx in(-1,0,1):im[5,12+dx-1]=(255,240,140,255)
    im[4,11]=im[6,11]=(255,240,140,255);return im
def insulin():
    im=np.zeros((17,17,4),np.uint8);Y,X=np.mgrid[0:17,0:17]-8.
    for i in range(6):
        a=i*math.pi/3;cx,cy=4.2*math.cos(a),4.2*math.sin(a);d=np.hypot(X-cx,Y-cy);e=d<3.6;im[e&(im[...,3]==0)]=(74,40,6,255)
    for i in range(6):
        a=i*math.pi/3;cx,cy=4.2*math.cos(a),4.2*math.sin(a);d=np.hypot(X-cx,Y-cy);im[d<2.7]=(232,160,32,255);im[np.hypot(X-cx+.7,Y-cy+.8)<1.5]=(255,226,110,255)
    im[np.hypot(X,Y)<1.6]=(150,90,14,255);return im
def spr(im,s,x,y):
    x,y=int(round(x)),int(round(y));h,w=s.shape[:2];x0,y0=x-w//2,y-h//2;a,b=max(0,-x0),max(0,-y0);c,d=min(w,im.shape[1]-x0),min(h,im.shape[0]-y0)
    if c<=a or d<=b:return
    q=s[b:d,a:c];k=q[...,3]>0;im[y0+b:y0+d,x0+a:x0+c][k]=q[...,:3][k]
def pump(im,x,on,ph):
    pal=hx('06343a 0b5157 12797a 1fa79c 4fd6c0 b0fff0') if on else hx('1a262e 26363f 354851 476069 61808a 8aa8ae')
    for sx in(-1,1):blob(im,x+sx*9,MEM-1,10,17,pal,(4,18,24),rot=sx*(.12+.10*math.sin(ph)*on))
    Y,X=np.mgrid[0:H,0:W];w=3.2+1.6*math.sin(ph)*on;a=(np.abs(X-x)<w-abs(Y-MEM)*.06)&(np.abs(Y-MEM)<14);im[a]=(3,14,20)
def channel(im,x,op):
    pal=hx('3b0e2c 641a45 942c60 c44c7c e9809e ffc0c8')
    for sx in(-1,1):blob(im,x+sx*(7+op*2.5),MEM-1,6,15,pal,(34,6,24))
def receptor(im,x,bound,t):
    pal=hx('5b3204 8a5208 bd7a14 e8a92e ffd866 fff6c4') if bound else hx('2a2c36 3a3e4a 505662 6b7380 8c95a0 b4bcc4')
    Y,X=np.mgrid[0:H,0:W].astype(float)
    for sx in(-1,1):
        d,_=polyd(X,Y,[(x+sx*3,MEM+16),(x+sx*3,MEM-12),(x+sx*9,MEM-25)]);im[d<4]=(24,14,10);im[d<2.9]=pal[3];im[(d<2.9)&(X<x+sx*4-.5)]=pal[4]
        blob(im,x+sx*10,MEM-28,5,5,pal,(24,14,10));blob(im,x+sx*4,MEM+17,5,6,pal,(24,14,10))
if __name__=='__main__':
    im=static();it=interior(MUS);organelles(it);a=np.arange(H)>=MEM;im[a]=it[a];membrane(im);pump(im,70,1,0);channel(im,236,1);receptor(im,152,1,0)
    R0,R1=rbc(),rbc(lev=1);rg=np.random.default_rng(1)
    for i in range(26):spr(im,R1[i%8],rg.uniform(0,W),rg.uniform(102,190))
    for i in range(30):spr(im,R0[i%8],rg.uniform(0,W),rg.uniform(104,188))
    for i in range(6):spr(im,kion(),rg.uniform(20,280),rg.uniform(106,186))
    for i in range(22):spr(im,kion(),rg.uniform(20,280),rg.uniform(290,470))
    for i in range(4):spr(im,insulin(),rg.uniform(20,280),rg.uniform(106,186))
    cv2.imwrite('m.png',cv2.resize(im[:480,15:285,::-1],None,fx=3,fy=3,interpolation=0))
