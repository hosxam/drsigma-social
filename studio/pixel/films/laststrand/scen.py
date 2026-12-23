import sys;sys.path[:0]=['/home/claude/px']
from kit import *
from art import cells
HERE='/home/claude/px/vid/laststrand/';LD=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'))
DM=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];N1=noise(H,W,1.6,31);N2=noise(H,W,7,32);N3=noise(H,W,20,33);OL=(18,7,14)
def mixc(im,k,c,a):im[k]=np.clip(im[k]*(1-a)+np.array(c)*a,0,255).astype(np.uint8)
def dith(im,k,c,a,p):mixc(im,k&(DM[:im.shape[0],:im.shape[1]]<p),c,a)
def shadow(im,m,dx,dy,a=.42):
    s=np.roll(np.roll(m,dy,0),dx,1);s[:max(0,dy)]=0;im[s]=(im[s]*(1-a)).astype(np.uint8)
def paste(im,d,x=150,y=260,sc=1.,rot=0.,sh=(9,8),al=None,tint=None,ol=True,flip=False):
    a,m=d['im'],d['m']
    if flip:a,m=a[:,::-1],m[:,::-1]
    t=np.zeros_like(im);mm=put(t,np.ascontiguousarray(a),np.ascontiguousarray(m),x,y,sc,rot,al,tint)
    if sh:shadow(im,mm,*sh)
    if ol:o=cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0;im[o]=OL
    im[mm]=t[mm];return mm
AMB=hx('3a1604 7a3408 b85c14 e08c2c f8b850 ffd884 fff0c0 fffbe8')
CLR=hx('1c3a48 34647a 5a94a8 88c0cc b4e0e4 d8f4f2 f4fffc ffffff')
BLUG=hx('100c30 201c58 34308a 4c4cb8 6a70d8 8c98ee b4c0fa d8e0ff f2f6ff')
def tube(im,P,r=7,pal=AMB,sh=(7,7),tip=False,hole=True,ol=True):
    """a shaded flexible tube along points P (n,2); tip = rounded closed end at P[-1] with a side eye"""
    P=np.asarray(P,float);q=[np.round(P*4).astype(np.int32)];L=lambda o,w,c:cv2.polylines(im,[np.round((P+o)*4).astype(np.int32)],False,tuple(int(x) for x in c),max(1,int(w)),shift=2)
    if sh:
        m=np.zeros(im.shape[:2],np.uint8);cv2.polylines(m,[np.round((P+np.array(sh))*4).astype(np.int32)],False,1,int(2*r),shift=2);k=m>0;im[k]=(im[k]*.6).astype(np.uint8)
    n=len(pal)
    if ol:L(0,2*r+3,OL)
    for w,o,i in((2*r,0,1),(1.72*r,-.08*r,2),(1.4*r,-.16*r,3),(1.0*r,-.25*r,4),(.55*r,-.36*r,5),(.22*r,-.42*r,min(7,n-1))):L(np.array([o,o]),max(1,w),pal[i])
    if tip and hole:
        a=P[-1]-P[-4];a/=np.linalg.norm(a)+1e-9;c=P[-1]-a*r*1.7;ang=math.degrees(math.atan2(a[1],a[0]));cv2.ellipse(im,(int(c[0]),int(c[1])),(max(2,int(r*.75)),max(1,int(r*.34))),ang,0,360,(60,24,8),-1);cv2.ellipse(im,(int(c[0]),int(c[1])),(max(2,int(r*.75)),max(1,int(r*.34))),ang,20,160,tuple(int(x) for x in pal[5]),1)
def cloth(pal,seed,ang,wl=30.,amp=5.):
    w=noise(H,W,60,seed);p=(X_*math.cos(ang)+Y_*math.sin(ang))/wl+w*1.7;h=np.sin(p)+.4*np.sin(p*2.3+w*3);gy,gx=np.gradient(h*amp+.35*N2);v=.58-.55*gy-.40*gx+.05*N1-.14*np.hypot((X_-120)/220,(Y_-210)/330)
    im=ramp(np.clip(v,0,.99),hx(pal),.9);k=((X_.astype(int)+Y_.astype(int))%4==0)&(N1>.3);im[k]=(im[k]*.90).astype(np.uint8);return im
DRAPE=cloth('0a1238 12205a 1c3280 2a48a6 4064c6 6488de 94b2f0 ccdefc',8,1.15)
WHITE=cloth('4a5476 76809e a0a8c0 c2c8da dce0ec eef0f6 fbfbfd ffffff',12,2.2,34,3.2)
def gauze(im,x0,y0,x1,y1,seed=3):
    """folded white cloth square with a woven grid and a shadow"""
    m=np.zeros((H,W),bool);e=(1.6*np.sin(Y_/9.+seed)+1.2*N2);f=(1.6*np.sin(X_/11.+seed)+1.2*N2);m=(X_>x0+e)&(X_<x1+e)&(Y_>y0+f)&(Y_<y1+f);shadow(im,m,8,9);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(40,44,70);im[m]=WHITE[m]
    g=m&(((X_.astype(int)%4)==0)|((Y_.astype(int)%4)==0));im[g]=(im[g]*.93).astype(np.uint8)
    for a in(.5,):
        k=m&(np.abs(X_-lp(x0,x1,a)-e)<1);im[k]=(im[k]*.82).astype(np.uint8);k=m&(np.abs(Y_-lp(y0,y1,a)-f)<1);im[k]=(im[k]*.84).astype(np.uint8)
    return m
def tray(im,x0,y0,x1,y1):
    k=(X_>=x0)&(X_<x1)&(Y_>=y0)&(Y_<y1);shadow(im,k,8,9);v=.62+.05*np.sin(Y_*1.3+N1)+.10*np.sin((X_+Y_)/38.)+.04*N1;im[k]=ramp(np.clip(v,0,.99),hx('28324a 4a5874 74849c 9eacc0 c6d0dc e6ecf2 ffffff'),.7)[k]
    d=np.minimum(np.minimum(X_-x0,x1-1-X_),np.minimum(Y_-y0,y1-1-Y_));im[k&(d<1)]=(16,20,34);im[k&(d>=1)&(d<4)]=(226,234,242);im[k&(d>=4)&(d<6)]=(88,102,126)
    z=k&(d>=6)&(d<14)&((X_-x0<14)|(Y_-y0<14));im[z]=(im[z]*.78).astype(np.uint8)
# ---------------------------------------------------------------- night road after rain
def _road():
    v=np.clip(Y_/262,0,1);im=ramp(np.clip(v*.90+.05*N3,0,.99),hx('060818 0c1030 141a48 222a62 38407c 585a92 8078a4'),.9);r=np.random.default_rng(5)
    for _ in range(50):x,y=r.integers(0,W),r.integers(0,150);im[y,x]=(200,210,240)
    x=0
    while x<W:                                             # far city blocks
        w,h=int(r.integers(18,38)),int(r.integers(50,130));c=hx('0a0e24 10142e 161a38')[r.integers(3)];im[262-h:262,x:x+w]=c;im[262-h:262,x:x+1]=(30,36,66);im[262-h:262-h+1,x:x+w]=(36,42,76)
        for yy in range(262-h+5,254,7):
            for xx in range(x+4,min(W-3,x+w-4),6):
                if r.random()<.42:im[yy:yy+3,xx:xx+3]=hx('f8c860 e89a48 78a8d8 fae8a8')[r.integers(4)]
        x+=w
    g=(Y_>=262);d=(Y_-262)/258;tx=.36+.055*N1+.05*N2+.05*N3+.14*(1-d);im[g]=ramp(np.clip(tx,0,.99),hx('0a0c1c 12162a 1c223a 2a3250 3c4668 566286 7e8cae'),.9)[g]
    im[262:266]=(70,78,104);im[266:270]=(26,30,50);im[262]=(120,128,156)
    for y0,h0,s in((300,3,0),(372,5,40),):
        for x in range(-60+s,W,110):q=np.array([(x,y0),(x+62,y0),(x+60,y0+h0),(x-5,y0+h0)],np.int32);cv2.fillPoly(im,[q],(170,172,190))
    for lx,ly in((62,96),(236,96)):                          # two lamps and their wet reflections
        cv2.line(im,(lx,ly),(lx,262),(8,10,22),4);cv2.line(im,(lx-1,ly),(lx-1,262),(70,78,110),1);cv2.line(im,(lx,ly),(lx+22,ly-6),(8,10,22),4);cv2.ellipse(im,(lx+26,ly-4),(9,4),0,0,360,(255,236,170),-1)
        hx_=lx+26;dd=np.hypot(X_-hx_,(Y_-ly)*.9);dith(im,(dd<70)&(Y_<262),(255,190,90),.42,np.clip(.62-dd/110,0,1));c=(np.abs(X_-hx_)<(Y_-ly)*.36)&(Y_>ly)&(Y_<262);dith(im,c,(255,200,110),.22,.35)
        w=9+12*d+5*np.sin(Y_/4.+N2*2);k=g&(np.abs(X_-hx_)<w);dith(im,k,(255,184,92),.62,np.clip(.95-d*.75-np.abs(X_-hx_)/w*.45,0,1))
    r=np.random.default_rng(8)
    for cx,cy,rx_,ry in((40,424,60,10),(250,452,70,13),(150,500,90,14),(210,342,44,6)):
        e=((X_-cx)/rx_)**2+((Y_-cy)/ry)**2+.18*N2;k=e<1;im[k]=ramp(np.clip(.40+.25*np.sin(X_/14.+N3)-.1*N1,0,.99),hx('141a38 243060 3c4c86 6476b0 a0a8d0 f0d8a8'),.8)[k];im[(e>=1)&(e<1.10)]=(8,10,22)
    return im
ROAD=_road()
def rain(im,t,n=46,q=1.):
    r=np.random.default_rng(6)
    for i in range(n):
        x=(r.uniform(0,W)-t*60*q)%W;y=(r.uniform(0,H)+t*r.uniform(420,620)*q)%H;cv2.line(im,(int(x),int(y)),(int(x-2),int(y+11)),(150,166,206),1)
    for i in range(12):
        p=(t*2.2+r.uniform())%1;x,y=r.integers(5,W-5),r.integers(300,H-20);cv2.ellipse(im,(int(x),int(y)),(int(1+7*p),int(1+2*p)),0,0,360,(140,156,200),1)
# ---------------------------------------------------------------- backdrop for the bony ring
def _deep(pal,seed,cx,cy):
    v=.34+.09*N3+.05*N2+.42*np.exp(-(((X_-cx)/120)**2+((Y_-cy)/170)**2));im=ramp(np.clip(v,0,.99),hx(pal),.9);return im
DEEP=_deep('04121c 08202c 0c3040 144454 1e5a68 2c727c',1,150,230)
def motes(im,t,c=(120,210,210),n=26,sd=3):
    r=np.random.default_rng(sd)
    for i in range(n):x=int((r.uniform(0,W)+t*r.uniform(-9,9))%(W-2));y=int((r.uniform(0,H)-t*r.uniform(4,16))%(H-2));im[y:y+1+i%2,x:x+1+i%2]=c
# ---------------------------------------------------------------- the tube, cut lengthwise
TC=262                                               # height of the tear
def ax(y):return 150+4*np.sin(np.asarray(y)/62.)
R0,R1=21.,64.
_ep,_,_=cells(H+200,W,8,5,hx('8a3444 b85060 de7a80 f8a8a0 ffd2c4 fff0e6'),(110,34,56),2);_bg,_,_=cells(H,W,21,15,hx('16061a 260a26 380f30 4c163c 621e46'),(12,4,16),4)
_YY,_XX=np.mgrid[0:H+200,0:W].astype(float);_n1=noise(H+200,W,1.6,41);_n2=noise(H+200,W,7,42)
_sub=ramp(np.clip(.52+.22*np.sin(_YY*.32+_n2*2.4)+.12*_n1+.10*np.sin(_XX*.7+_n2*3),0,.99),hx('4e1024 7a1e34 a83848 cc5a60 e88880 fab8a4'),.8)
_q=(_YY+3*_n2)/10.;_bb=np.abs(((_q%1)-.5)*2);_mus=ramp(np.clip(.74-.55*_bb**2.2+.09*_n1+.07*np.sin(_XX*.8+np.floor(_q)*2),0,.99),hx('30081a 5a1428 8a2438 b43c48 d8605c f08c78 ffc0a0'),.8)
_adv=ramp(np.clip(.52+.16*np.sin(_YY*.5+_XX*.2+_n2*3)+.1*_n1,0,.99),hx('6a3a3c 9a6258 c69080 e8bca4 fce2cc'),.8)
_tb=noise(H+200,W,9,43);_BONE=ramp(np.clip(.62+.16*_n1+.12*_n2,0,.99),hx('6a5a50 988470 c4b090 e6d6b0 faf0d0'),.8);_hole=(_tb>.35);_BONE[_hole]=ramp(np.clip(.4+.25*_n1,0,.99),hx('3a1420 5e2430 8a3c40 b46058'),.8)[_hole]
_je=np.random.default_rng(4);_ju=gaussian=cv2.GaussianBlur(_je.standard_normal((1,W)).astype(np.float32),(0,0),1.5)[0]*13+cv2.GaussianBlur(_je.standard_normal((1,W)).astype(np.float32),(0,0),6)[0]*18;_jl=cv2.GaussianBlur(_je.standard_normal((1,W)).astype(np.float32),(0,0),1.5)[0]*13+cv2.GaussianBlur(_je.standard_normal((1,W)).astype(np.float32),(0,0),6)[0]*18
def macro(gap=0.,pull=0.,lat=0.,bone=0.):
    """gap = px between the two torn edges; pull = thinning; lat = sideways slip of the ends; bone = the ring moved up on one side"""
    im=_bg.copy();h=.5*gap+0.
    if gap>1:
        d=np.hypot((X_-150)/115,(Y_-TC)/(gap*.8+18));dith(im,d<1.25,(120,14,34),.75,np.clip(1.25-d,0,.85))
    for side,x0,dy in((-1,30,bone),(1,270,0)):
        e=x0+4*np.sin((Y_+dy)/33.)+2*np.sin((Y_+dy)/12.);k=(X_<e) if side<0 else (X_>e);yi=(Y_+100+dy).astype(int).clip(0,H+199);im[k]=_BONE[yi,X_.astype(int)][k];dd=np.abs(X_-e);im[k&(dd<9)]=ramp(np.clip(.75+.12*N1,0,.99),hx('8a7862 bca888 e4d4b0 fdf6de'),.7)[k&(dd<9)];im[dd<1.2]=OL
        s=(~k)&(X_>e)&(X_-e<7) if side<0 else (~k)&(e-X_<5);im[s]=(im[s]*.55).astype(np.uint8)
    nar=1-.30*pull*np.exp(-((Y_-TC)/70)**2)
    for s,ju in((-1,_ju),(1,_jl)):
        xc=ax(Y_)-s*lat;d=(X_-xc);a=np.abs(d);r1=R1*nar;r0=R0*nar;hal=(Y_<TC) if s<0 else (Y_>=TC);edge=(TC-h-ju[None]*min(1,gap/14)*1. if s<0 else TC+h+ju[None]*min(1,gap/14));bod=(Y_<=edge) if s<0 else (Y_>=edge)
        if gap<=1:bod=hal
        fl=1+.10*np.clip(gap/40,0,1)*np.exp(-((Y_-edge)/22)**2);r1=r1*fl;k=bod&(a<r1);
        m8=k.astype(np.uint8);o=(cv2.dilate(m8,np.ones((5,5)))>0)&~k&((gap>1)|hal);im[o]=OL
        yi=(Y_+100-s*h*.9).astype(int).clip(0,H+199);xi=(X_+s*lat).astype(int).clip(0,W-1);u=(a-r0)/(r1-r0)
        lum=k&(u<0);im[lum]=ramp(np.clip(.30+.34*(1-a/np.maximum(r0,1))*(1-.25*np.sign(d))+.05*N1,0,.99),hx('1a0512 300a1e 4a1230 681e40 8a3250'),.8)[lum]
        for lo,hi,tx in((0,.17,_ep),(.17,.44,_sub),(.44,.88,_mus),(.88,2,_adv)):z=k&(u>=lo)&(u<hi);im[z]=tx[yi,xi][z]
        for q in(0,.17,.44,.88):z=k&(np.abs(a-(r0+q*(r1-r0)))<.75);im[z]=(im[z]*.45).astype(np.uint8)
        z=k&(d<0)&(u>.9);im[z]=np.clip(im[z]*1.12+10,0,255).astype(np.uint8);z=k&(d>0)&(u>.55);im[z]=(im[z]*.80).astype(np.uint8);z=k&(d<0)&(u>0)&(u<.09);im[z]=(im[z]*.8).astype(np.uint8)
        if gap>1:
            z=k&(np.abs(Y_-edge)<7)&(a>=r0);mixc(im,z,(150,16,34),.55);z=k&(np.abs(Y_-edge)<2.2)&(a>=r0);im[z]=(255,150,130);im[z&(DM<.5)]=(226,84,84)
    return im
SX=(-42,45,-56,31,58,-29)                            # strands: the first one is the last to go
def strand(im,x0,y0,x1,y1,w=9,bow=0.,t=0.,seed=0,glow=0.):
    """twisted fibre bundle; bow bends it sideways"""
    n=26;u=np.linspace(0,1,n);x=x0+(x1-x0)*u+bow*np.sin(np.pi*u);y=y0+(y1-y0)*u;ww=w*(1-.42*np.sin(np.pi*u)**.8);pts=np.stack([x,y],1)
    if glow:
        for g,c in((w*2.0,(90,30,40)),):pass
    pl=np.concatenate([np.stack([x-ww/2-1.6,y],1),np.stack([x+ww/2+1.6,y],1)[::-1]]);cv2.fillPoly(im,[np.round(pl).astype(np.int32)],OL)
    for j,c in enumerate(hx('8a2438 c84c50 f08c78 ffd0a8 f49c82 b43c48')):
        f=(j+.5)/6-.5;tw=.16*np.sin(u*9+j*1.3+seed);xx=x+ww*(f+tw*.6);cv2.polylines(im,[np.round(np.stack([xx,y],1)).astype(np.int32)],False,tuple(int(v) for v in c),max(1,int(w/5)))
    return pts
def stump(im,x,y,s,w,t,L=20,seed=0):
    """a snapped strand curled back; s=-1 hangs from the upper edge"""
    u=np.linspace(0,1,12);a=.25*math.sin(t*5+seed);X=x+(10*np.sin(u*2.6)+a*8*u)*(1 if seed%2 else -1);Y=y-s*(L*np.sin(u*1.9)*.8);P=np.round(np.stack([X,Y],1)).astype(np.int32);cv2.polylines(im,[P],False,OL,int(w)+2);cv2.polylines(im,[P],False,(178,60,72),int(w));cv2.polylines(im,[P-[1,0]],False,(250,160,130),max(1,int(w/3)))
def rbcs(im,t,n,gap,sd=2,spread=1.):
    r=np.random.default_rng(sd)
    for i in range(n):
        x=150+r.uniform(-85,85)*spread+6*math.sin(t*1.1+i);y=TC+r.uniform(-.5,.5)*max(6,gap-10)+4*math.sin(t*1.6+i*2);rr=r.uniform(3,4.6);M.blob(im,x,y,rr,rr*.8,RBP,(50,4,14));cv2.circle(im,(int(x),int(y)),1,(130,14,26),-1)
RBP=hx('5a0814 9a1422 d0303a f06a5c ffb4a0')
if __name__=='__main__':
    a=time.time() if 0 else 0;Z=[macro(),macro(12,.7,0,14),macro(62,1,0,26),macro(112,.4,14,26)]
    im=Z[2];x=150+SX[0];strand(im,x-0,TC-34,x,TC+34);rbcs(im,1,20,62);P=bez([(150,540),(150,420),(150,340),(148,300)],30);tube(im,P,13,sh=None,tip=True)
    for i,q in enumerate(SX[1:]):stump(im,150+q,TC-26,-1,6,0,seed=i);stump(im,150+q,TC+28,1,6,0,seed=i+1)
    g=DRAPE.copy();tray(g,20,20,280,150);gauze(g,60,250,240,430);tube(g,bez([(300,500),(200,420),(100,300),(150,200)],40),7,tip=True)
    cv2.imwrite(HERE+'w/scen.png',np.concatenate(Z+[g,ROAD,DEEP],1)[...,::-1])
