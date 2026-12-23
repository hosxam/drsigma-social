import sys;sys.path[:0]=['/home/claude/px']
from kit import *
from art import cells
D_='/home/claude/px/vid/boneclock/a/';LD=lambda n:pickle.load(open(D_+n+'.pkl','rb'))
DM=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];xx=X_[0];N1=noise(H,W,1.6,21);N2=noise(H,W,7,22);N3=noise(H,W,20,23);OL=(20,8,14)
HK,CR,PR,LG,LI,ER,EC,FT,HN,NK,PA,LP=[LD(n) for n in('hook','crash','prop','leg','lid','er','erc','foot','hand','nick','pat','lamp')]
def mixc(im,k,c,a):im[k]=np.clip(im[k]*(1-a)+np.array(c)*a,0,255).astype(np.uint8)
def dith(im,k,c,a,p):
    """k mask, p field 0..1 of coverage"""
    z=k&(DM[:im.shape[0],:im.shape[1]]<p);mixc(im,z,c,a)
def shadow(im,m,dx,dy,a=.42):
    s=np.roll(np.roll(m,dy,0),dx,1);s[:max(0,dy)]=0;im[s]=(im[s]*(1-a)).astype(np.uint8)
def paste(im,d,x=150,y=260,sc=1.,rot=0.,sh=(9,8),al=None,tint=None,ol=True):
    a,m=d['im'],d['m'];t=np.zeros((H,W,3),np.uint8);mm=put(t,a,m,x,y,sc,rot,al,tint)
    if sh:shadow(im,mm,*sh)
    if ol:o=cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0;im[o]=OL
    im[mm]=t[mm];return mm
# ---------------------------------------------------------------- places
def _sand():
    w=1.5*noise(H,W,44,5)+.25*noise(H,W,12,6);p=Y_/6.4+.05*X_+w*2.2;h=np.abs(np.sin(p))**.8;gy,gx=np.gradient(h*3+.4*N1);v=.60-.27*gy-.12*gx+.07*N3+.05*N1-.10*np.hypot((X_-110)/220,(Y_-200)/300)
    im=ramp(np.clip(v,0,.99),hx('3a1a1c 6a3424 98542e c47c40 e4a65c f6ca84 fde6b4'),.9);r=np.random.default_rng(3)
    for _ in range(60):x,y,q=r.integers(3,W-4),r.integers(3,H-4),r.integers(1,3);im[y:y+q+1,x:x+q+1]=(74,40,34);im[y:y+q,x:x+q]=(168,122,88)
    return im
SAND=_sand()
def _road():
    v=np.clip(Y_/235,0,1);im=ramp(np.clip(v*.96+.04*N3,0,.99),hx('241a4a 3c2460 6a3272 a8486e dc6a58 f49a50 fcc868 ffe8a0'),.95)
    d=np.hypot(X_-212,Y_-196);k=d<27;im[k]=hx('fff4c8')[0];k=(d>=27)&(d<74)&(DM<.62*(1-(d-27)/47));mixc(im,k,(255,226,140),.6)
    for i,(y0,a,f,p,c) in enumerate(((214,16,52,1,'5a2a5c 7c3a64 9c4c66 b8605e'),(238,15,38,2.5,'5a2838 86402e b0602e d08840'),(262,8,70,.3,'7a4028 a8602e d08a44 ecb868'))):
        s=y0-a*np.sin(X_/f+p)-a*.5*np.sin(X_/f*2.3+p*2);dd=Y_-s;k=(dd>0)&(Y_<292);sl=np.cos(X_/f+p);im[k]=ramp(np.clip(.42+.30*sl+.08*N1+.10*np.sin(dd/3+N2),0,.99),hx(c),.9)[k];im[np.abs(dd)<.8]=hx(c)[-1]
    k=Y_>=272;im[k]=SAND[k]
    k=(Y_>=292)&(Y_<470);im[k]=ramp(np.clip(.44+.10*N1+.06*N3+.0006*(Y_-292),0,.99),hx('14121e 201e2c 302e3e 444254 5c5a6c 7c7a8a'),.9)[k]
    for y,c in((292,(240,220,170)),(293,(236,206,150)),(294,(60,50,60)),(470,(40,30,40)),(468,(240,220,170)),(469,(230,200,150))):im[y]=c
    for x in range(-20,300,92):
        q=np.array([(x,384),(x+52,384),(x+48,391),(x-5,391)],np.int32);cv2.fillPoly(im,[q],(214,206,190));cv2.polylines(im,[q],True,(120,112,112),1)
    k=(Y_>292)&(Y_<470)&(DM<np.clip(.5-np.hypot((X_-212)/80,(Y_-300)/70)*.45,0,1));mixc(im,k,(255,170,100),.30)
    return im
ROAD=_road()
def _er():
    w=noise(H,W,60,8);p=(X_*.55+Y_)/30+w*1.5;h=np.sin(p)+.35*np.sin(p*2.3+w*3);gy,gx=np.gradient(h*5+.5*N2);v=.60-.55*gy-.35*gx+.05*N1-.16*np.hypot((X_-130)/220,(Y_-210)/330)
    im=ramp(np.clip(v,0,.99),hx('0c2a34 16424c 22606a 358088 54a0a2 80bfba b2dcd2'),.9)
    for x0,s in((0,1),(W-15,-1)):
        k=(X_>=x0)&(X_<x0+15);c=(X_-x0)/15;im[k]=ramp(np.clip(.15+.8*np.sin(np.pi*np.clip(c,0,1))**1.0-.25*c,0,.99),hx('10141e 283040 4a566a 7a889c b0bcca e6eef4'),.8)[k]
    im[:,15:17]=(8,20,28);im[:,W-17:W-15]=(8,20,28);return im
SHEET=_er()
# ---------------------------------------------------------------- the big view of the wound
CX=176
def SB(x):return 350+5*np.sin(np.asarray(x)/31.)+3*np.sin(np.asarray(x)/13.+1)
SBX=SB(X_)
VES=[bez([(-4,262),(20,266),(34,300),(66,322)],30),bez([(34,280),(40,300),(38,325),(58,341)],24),bez([(304,250),(276,262),(262,290),(236,316)],30),bez([(268,275),(262,305),(262,325),(244,343)],24),bez([(-4,462),(80,440),(200,476),(304,446)],50),bez([(96,449),(104,420),(98,390),(106,356)],26),bez([(206,464),(222,430),(212,396),(222,354)],26)]
def vessel(im,P,r=4):
    q=[np.round(np.array(P)).astype(np.int32)];cv2.polylines(im,q,False,(40,4,14),2*r+3);cv2.polylines(im,q,False,(150,24,40),2*r+1);cv2.polylines(im,[q[0]-[1,1]],False,(214,56,60),r+1);cv2.polylines(im,[q[0]-[1,2]],False,(255,140,120),1)
def _layers():
    warp=3*np.sin(X_/23)+2*N2
    epi,_,_=cells(H,W,9,5,hx('5a2418 8c4428 b86a3c dc9458 f4c288 ffe4bc'),(70,24,20),1);fat,_,_=cells(H,W,19,16,hx('8a5a16 b8862a dcae44 f0cc68 fbe498 fff6cc'),(110,60,16),2,warp=warp)
    d=np.sin(X_*.10+Y_*.55+3*N2)*.5+np.sin(X_*.045-Y_*.35+2*N3)*.5;der=ramp(np.clip(.52+.24*d+.06*N1,0,.99),hx('7a2c34 a84850 cc6c68 e8948a f8bcac ffdccc'),.8)
    q=(Y_+warp*1.5)/11.;b=np.abs(((q%1)-.5)*2);mus=ramp(np.clip(.66-.50*b**2.4+.10*np.sin(X_*.9+np.floor(q)*2)*(b<.8)+.05*N1,0,.99),hx('300612 5c0e1e 8a1c2a b23438 d4564c ee8468 fcb898'),.8);mus[b>.93]=(48,8,20)
    return epi,der,fat,mus
EPI,DER,FAT,MUS=_layers()
def stack(top):
    """skin, fat, muscle by depth under a wavy surface"""
    d=Y_-top;im=MUS.copy();k=d<86+4*np.sin(X_/17);im[k]=FAT[k];e=np.abs(d-86-4*np.sin(X_/17))<1.2;im[e]=(90,30,24);k=d<33+3*np.sin(X_/9);im[k]=DER[k];k=d<11+2.4*np.sin(X_/4.5);im[k]=EPI[k];e=np.abs(d-11-2.4*np.sin(X_/4.5))<.9;im[e]=(96,30,34);k=(d>=0)&(d<2);im[k]=(255,226,184);im[(d<0)&(d>-1.6)]=OL;return im,d
TOP=150+3*np.sin(X_/19)+2*np.sin(X_/8);STK,DEP=stack(TOP)
def _bone():
    im=np.zeros((H,W,3),np.uint8);d=Y_-SBX
    v=.70+.05*np.sin(d*.8+N2*1.5)+.07*N1+.05*N3-.0022*d;im[:]=ramp(np.clip(v,0,.99),hx('6a4c34 94724c bc9c6c dcc294 f2e2bc fdf6e0'),.8)
    r=np.random.default_rng(5)
    for _ in range(34):          # canals of hard bone, with their rings
        x,y=r.uniform(4,W-4),r.uniform(364,404);y+=0;L=r.uniform(6,13);
        for a,c in((5,(176,144,98)),(3,(226,204,160)),(1.6,(116,72,56))):cv2.ellipse(im,(int(x),int(y)),(int(L*(.6+a*.10)),int(a)),r.uniform(-6,6),0,360,c,1 if a>2 else -1)
    sp,_,gap=cells(H,W,25,21,hx('5a1020 7e1c2a a43038 c45048 de7a62 f2a88c'),(236,218,176),9,jit=.46);b=ramp(np.clip(.72+.08*N1-.05*np.sin(gap),0,.99),hx('8a6c48 b89868 dcc090 f2e0b6 fdf4da'),.7);k=gap<5.2;sp[k]=b[k];sp[(gap>=5.2)&(gap<6.4)]=(70,24,24);dd=408+7*np.sin(X_/21)+4*N2;k=Y_>dd;im[k]=sp[k];k=(d<3.6);im[k]=(226,150,130);k=(d<1.4);im[k]=(255,214,190);im[(d<0)&(d>-1.7)]=OL
    return im
BON=_bone()
_cy=np.clip((Y_-342)/140,0,1);_cx=CX+5*(np.abs(((Y_/19)%2)-1)*2-1)+3*(np.abs(((Y_/7.3)%2)-1)*2-1)-.12*(Y_-350);_cw=np.maximum(0,15*(1-_cy)**.8+3+1.5*np.sin(Y_/3.));CLEFT=(np.abs(X_-_cx)<_cw)&(Y_>SBX-1)&(Y_<486)
CLE=(cv2.dilate(CLEFT.astype(np.uint8),np.ones((3,3)))>0)&~CLEFT&(Y_>SBX)
def _macro(crack=True):
    im=np.zeros((H,W,3),np.uint8);bg=.26+.09*N3+.05*N2+.0009*(Y_-150);im[:]=ramp(np.clip(bg,0,.99),hx('14040e 2a0a18 46121f 681e2a 8c343a'),.9)
    xl=60+5*np.sin(Y_/11)+3*np.sin(Y_/5)-.12*(Y_-150);xr=243+5*np.sin(Y_/13+2)+3*np.sin(Y_/6)+.10*(Y_-150);tis=((X_<xl)|(X_>xr))&(Y_>TOP-2);im[tis]=STK[tis]
    e=((np.abs(X_-xl)<1.2)|(np.abs(X_-xr)<1.2))&(Y_>TOP);im[e]=OL;k=(((xl-X_)>1.2)&((xl-X_)<4.5)|((X_-xr)>1.2)&((X_-xr)<4.5))&(Y_>TOP+3);im[k]=np.clip(im[k]*1.18+14,0,255).astype(np.uint8)
    for P in VES[:4]:vessel(im,P,3)
    b=Y_>SBX-1.7;im[b]=BON[b]
    for P in VES[4:]:vessel(im,P,3)
    if crack:
        c=ramp(np.clip(.20+.10*N1+.2*(1-_cy),0,.99),hx('14040c 2a0a14 48141c 70262a'),.8);im[CLEFT]=c[CLEFT];im[CLE]=(250,236,204)
    return im,(~tis)&~b&(im.astype(int).sum(-1)<230),tis,xl,xr
MAC,CAV,TIS,XL,XR=_macro();SKYK=(Y_<TOP-1.6)
def _sky(kind):
    if kind=='sand':v=.45+.20*Y_/150+.10*N3;return ramp(np.clip(v,0,.99),hx('6a3444 a05448 cc7c4c eaa85e f8cf88 fdeac0'),.95)
    if kind=='er':v=.40+.2*Y_/150+.10*N3;return ramp(np.clip(v,0,.99),hx('0c2a38 164654 246a76 3c9098 6cb8b8 b0e0d8'),.95)
    v=.25+.60*np.exp(-(((X_-150)/90)**2+((Y_-60)/110)**2))+.05*N3;return ramp(np.clip(v,0,.99),hx('0a2430 124450 20707a 46a4a4 98d8cc eafcec'),.95)
SKY={k:_sky(k) for k in('sand','er','or')}
_mc={}
def macro(sky='sand',lid=0.,light=0.):
    """lid 0 open .. 1 flaps meet"""
    key=(sky,int(round(lid*20)),int(light*4))
    if key in _mc:return _mc[key].copy()
    im=MAC.copy();im[SKYK]=SKY[sky][SKYK]
    if light:k=CAV&~SKYK;im[k]=np.clip(im[k]*(1+.9*light)+np.array([4,14,14])*light,0,255).astype(np.uint8)
    q=key[1]/20
    if q>0:
        g=92*(1-q);thick=64+6*np.sin(X_/9);k=(np.abs(X_-150)>g)&(Y_>TOP-1.7)&(DEP<thick)&~TIS
        sh=int(g);L=np.roll(STK,-0,1);im[k]=L[k];e=(np.abs(np.abs(X_-150)-g)<1.3)&k;im[e]=OL;e=(np.abs(DEP-thick)<1.3)&(np.abs(X_-150)>g)&~TIS;im[e]=OL
        d=CAV&(DEP>=thick);im[d]=(im[d]*(1-.45*q)).astype(np.uint8)
    if len(_mc)>14:_mc.pop(next(iter(_mc)))
    _mc[key]=im;return im.copy()
# ---------------------------------------------------------------- small things
def _rod(ang,L=18,R=4.8,pal=hx('0c3a12 1c6a1c 38a028 6cd23c b4f268 f0ffc0'),line=(6,24,10)):
    n=26;y,x=np.mgrid[0:n,0:n].astype(float);x-=n/2-.5;y-=n/2-.5;c,s=math.cos(ang),math.sin(ang);u=x*c+y*s;w=-x*s+y*c;a=np.clip(u,-(L/2-R),L/2-R);d=np.hypot(u-a,w)/R;nz=np.sqrt(np.clip(1-d*d,0,1));lx=(-(x-a*c)*.55-(y-a*s)*.75)/R;v=.16+.46*nz+.34*lx;im=np.zeros((n,n,3),np.uint8);m=d<1;b=np.tile(B8+.5,(4,4))[:n,:n];im[m]=pal[np.clip(np.floor(np.clip(v,0,.99)*len(pal)+(b-.5)*.6),0,len(pal)-1).astype(int)][m]
    q=(np.abs(np.abs(u)-L*.20)<.8)&m&(d<.8)&(np.abs(w)<R*.7);im[q]=pal[1];o=(d>=1)&(d<1+1.5/R);im[o]=line;return im,m|o
RODS=[_rod(i*math.pi/16) for i in range(16)];RODP=[_rod(i*math.pi/16,pal=hx('3a4a3e 5c7060 82988a a8bcae ccdccf f2faf2'),line=(20,28,30)) for i in range(16)]
def spr(im,s,x,y,al=1.):
    a,m=s;h,w=m.shape;x0,y0=int(round(x))-w//2,int(round(y))-h//2;a0,b0=max(0,-x0),max(0,-y0);a1,b1=min(w,im.shape[1]-x0),min(h,im.shape[0]-y0)
    if a1<=a0 or b1<=b0:return
    k=m[b0:b1,a0:a1]
    if al<1:k=k&(DM[b0:b1,a0:a1]<al)
    im[y0+b0:y0+b1,x0+a0:x0+a1][k]=a[b0:b1,a0:a1][k]
def rod(im,x,y,ang,pale=0,al=1.):spr(im,(RODP if pale else RODS)[int(round(ang/(math.pi/16)))%16],x,y,al)
def ball(im,x,y,r,p,l):
    n=int(r+4);a,b=int(x)-n,int(y)-n;q=im[max(0,b):b+2*n+1,max(0,a):a+2*n+1]
    if q.size and a+2*n+1>0 and b+2*n+1>0:M.blob(q,x-max(0,a),y-max(0,b),r,r,p,l)
GOLDP=hx('8a4a08 c87c14 f4b42c ffde6c fffbd0')
def gold(im,x,y,r=2.8):ball(im,x,y,r,GOLDP,(70,34,4))
SNDP=hx('5a3018 94602c c8924c ecc47c ffeab8')
def grain(im,x,y,s,seed=0):
    x,y=int(x),int(y);r=np.random.default_rng(seed);n=5;a=np.sort(r.uniform(0,6.28,n));q=np.stack([x+s*np.cos(a),y+s*.8*np.sin(a)],1).astype(np.int32);cv2.fillPoly(im,[q],tuple(map(int,SNDP[2+seed%2])));cv2.polylines(im,[q],True,(56,26,20),1)
    if 1<x<W-2 and 1<y<H-2:im[y-1,x-1]=(255,240,200)
def thread(im,x,y,a,L,ph,wv=1.):
    u=np.linspace(-.5,.5,14);dx=u*L;dy=(3.5*np.sin(u*9+ph)+2*np.sin(u*17+ph*2))*wv;c,s=math.cos(a),math.sin(a);q=[np.round(np.stack([x+dx*c-dy*s,y+dx*s+dy*c],1)).astype(np.int32)];cv2.polylines(im,q,False,(10,14,34),4);cv2.polylines(im,q,False,(74,98,150),2);cv2.polylines(im,[q[0]-[0,1]],False,(150,176,220),1)
def dust(im,x,y,q,n=26,v=90,seed=1,g=60,c=((246,208,140),(214,160,96),(255,236,190))):
    if not 0<=q<1.1:return
    r=np.random.default_rng(seed)
    for i in range(n):
        a=r.uniform(-3.0,-.14);s=r.uniform(.3,1)*v;k=(1-math.exp(-q*3))/3*3;xx_,yy_=x+math.cos(a)*s*k,y+math.sin(a)*s*.75*k+g*q*q;R=int(r.uniform(2,7)*(1+q)*(1-q/1.1)**.5)
        if R<1 or not(-R<xx_<W+R-1 and -R<yy_<H+R-1):continue
        x0,y0=int(xx_),int(yy_);l,t_=max(0,x0-R),max(0,y0-R);yy,xq=np.mgrid[t_:min(H,y0+R+1),l:min(W,x0+R+1)]
        if yy.size==0:continue
        k2=(np.hypot(xq-x0,yy-y0)<R)&(DM[t_:min(H,y0+R+1),l:min(W,x0+R+1)]<1-q/1.1);im[t_:min(H,y0+R+1),l:min(W,x0+R+1)][k2]=c[i%3]
def chips(im,x,y,q,n=16,v=170,seed=2,cols=((168,220,216),(90,168,176),(236,252,246))):
    if not 0<=q<.9:return
    r=np.random.default_rng(seed)
    for i in range(n):
        a=r.uniform(-2.9,-.2);s=r.uniform(.4,1)*v;xx_,yy_=int(x+math.cos(a)*s*q),int(y+math.sin(a)*s*q+330*q*q);z=2+i%3
        if 2<xx_<W-5 and 2<yy_<H-5:im[yy_-1:yy_+z+1,xx_-1:xx_+z+1]=(20,14,24);im[yy_:yy_+z,xx_:xx_+z]=cols[i%3]
def glint(im,x,y,q,R=6,c=(255,255,255)):
    if not 0<q<1:return
    z=int(R*math.sin(math.pi*q));x,y=int(x),int(y)
    if 0<=y<im.shape[0] and 0<=x<im.shape[1]:im[y,max(0,x-z):x+z+1]=c;im[max(0,y-z):y+z+1,x]=c
# ---------------------------------------------------------------- the stopwatch
_wd=PR['w']['nm']=='dial';WCX,WCY=PR['wc'];WR=PR['wr']-1
def watch_im(frac,t,run=True,done=False):
    a=PR['w']['im'].copy();y,x=np.mgrid[0:230,0:200].astype(float);dx,dy=x-WCX,y-WCY;d=np.hypot(dx,dy);an=(np.arctan2(dx,-dy)/(2*np.pi))%1;b=np.tile(B8+.5,(30,26))[:230,:200]
    c=np.where((b>.5)[...,None],np.array([250,244,226]),np.array([240,232,210])).astype(np.uint8);k=_wd;a[k]=c[k];s=k&(an<frac)&(d<WR*.80)&(d>WR*.30);rd=(60,190,120) if done else (228,62,58);a[s]=np.where((b>.35)[...,None],np.array(rd),np.clip(np.array(rd)*1.18,0,255)).astype(np.uint8)[s]
    sh=k&(d>WR-5)&(dx+dy<0);a[sh]=(a[sh]*.80).astype(np.uint8)
    for i in range(60):
        q=i/60*2*np.pi;r0=WR*(.86 if i%5 else .80);cv2.line(a,(int(round(WCX+math.sin(q)*r0)),int(round(WCY-math.cos(q)*r0))),(int(round(WCX+math.sin(q)*(WR-3))),int(round(WCY-math.cos(q)*(WR-3)))),(40,36,50),1 if i%5 else 2)
    q=2*np.pi*((t*1.0)%1 if run else frac);
    for r1,w,cc in((WR*.88,4,(30,22,34)),(WR*.86,2,(240,110,30))):cv2.line(a,(int(WCX-math.sin(q)*12),int(WCY+math.cos(q)*12)),(int(WCX+math.sin(q)*r1),int(WCY-math.cos(q)*r1)),cc,w)
    I=Image.fromarray(a);D=ImageDraw.Draw(I);D.fontmode='1';a=np.array(I);cv2.circle(a,(int(WCX),int(WCY)),6,(30,22,34),-1);cv2.circle(a,(int(WCX),int(WCY)),4,(250,170,70),-1)
    k=k&(np.abs(dx-dy*-.6-14)<5)&(d<WR-4);a[k]=np.clip(a[k].astype(int)+16,0,255).astype(np.uint8);return a
def stopwatch(v,x,y,sc,frac,t,rot=0.,run=True,done=False):
    a=watch_im(frac,t,run,done);h,w=v.shape[:2];A=cv2.getRotationMatrix2D((WCX,WCY),rot,sc);A[0,2]+=x-WCX;A[1,2]+=y-WCY;aa=cv2.warpAffine(a,A,(w,h),flags=0);m=cv2.warpAffine(PR['w']['m'].astype(np.uint8),A,(w,h),flags=0)>0;s=np.roll(np.roll(m,7,0),6,1);v[s]=(v[s]*.45).astype(np.uint8);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;v[o]=OL;v[m]=aa[m];return v
def hud(v,t,t0,g,ck,done=False,ab=None):
    """germ bar and one-hour clock side by side ; g 0..1 ; ck 0..1 of the hour"""
    if t<t0:return
    y=int(lp(-46,26,ss(t,t0,t0+.18)));h=36
    if y<2:return
    for x0,x1 in((8,140),(146,262)):v[y+3:y+h+3,x0+3:x1+3]=(6,6,10);v[y-2:y+h+2,x0-2:x1+2]=(8,8,14);v[y-1:y+h+1,x0-1:x1+1]=(108,128,136);v[y:y+h,x0:x1]=(10,24,30)
    hot=g>.45;c=(120,226,70) if not hot else (190,240,60);txt(v,(17,y+6),'GERMS ON THE BONE',SK,(176,220,196));n=16;f=g*n
    for i in range(n):
        xx_=16+i*7.6;xx_=int(xx_);on=i<f-.02;v[y+19:y+30,xx_:xx_+6]=c if on else (28,46,46)
        if on:v[y+19:y+21,xx_:xx_+6]=(236,255,170);v[y+28:y+30,xx_:xx_+6]=(60,140,40)
    cx,cy,R=166,y+18,14;yy,xq=np.mgrid[cy-R-1:cy+R+2,cx-R-1:cx+R+2];d=np.hypot(xq-cx,yy-cy);an=(np.arctan2(xq-cx,-(yy-cy))/(2*np.pi))%1;q=v[cy-R-1:cy+R+2,cx-R-1:cx+R+2];q[d<=R]=(200,212,220);q[d<R-1.4]=(246,240,222);k=(d<R-3)&(an<ck);q[k]=(60,190,120) if done else (228,62,58)
    a=2*np.pi*ck;cv2.line(v,(cx,cy),(int(round(cx+math.sin(a)*(R-3))),int(round(cy-math.cos(a)*(R-3)))),(20,14,24),1)
    if ab is not None:a=2*np.pi*ab;x,y_=int(round(cx+math.sin(a)*(R-1))),int(round(cy-math.cos(a)*(R-1)));v[y_-2:y_+3,x-2:x+3]=(20,14,24);v[y_-1:y_+2,x-1:x+2]=(255,200,60)
    if done:q=np.array([(204,y+19),(214,y+27),(232,y+8)],np.int32);cv2.polylines(v,[q],False,(8,40,24),6);cv2.polylines(v,[q],False,(90,240,150),3)
    else:txt(v,(183,y+17),'1 HOUR',VT(32),(255,120,104) if ck>.3 and int(t*3)%2 else (255,196,176),'lm')
# ---------------------------------------------------------------- theatre
def _nurse():
    d=asset('headm_f');im=d['im'].copy();P=d['P'];x,y,z=P[...,0],P[...,1],P[...,2];m=d['m'];g=(im@np.array([.3,.59,.11]))/255.;b=np.tile(B8+.5,(40,40))[:im.shape[0],:im.shape[1]];pal=hx('0a2c34 125058 1c7478 34989a 62bcb8 a0dcd2 dcf6ee');sk=d['pid']==0;hr=d['pid']==1
    f=lambda v:pal[np.clip(np.floor(np.clip(v,0,.99)*len(pal)+(b-.5)*.8),0,len(pal)-1).astype(int)];cap=(hr|(sk&(y>.846)))&m;im[cap]=f(np.clip(.30+.5*np.clip((-x+.05)*5+.3,0,1)+.05*np.sin(x*260+y*90),0,1))[cap]
    mk=sk&(y<.775-.10*np.abs(x))&(y>.705)&(np.abs(x)<.075);im[mk]=f(g*.8+.24+.06*np.sin(y*520))[mk];e=mk&~(cv2.erode(mk.astype(np.uint8),np.ones((3,3)))>0);im[e]=(16,60,66)
    gw=m&(y<.705)&sk;im[gw]=f(g*.6+.1)[gw]
    for s in(-1,1):
        q=sk&(np.abs(x-s*.032)<.013)&(np.abs(y-.806)<.0058*np.sqrt(np.clip(1-((x-s*.032)/.013)**2,0,1))+.0004);im[q]=(240,232,224);q2=q&(np.hypot(x-s*.032,y-.806)<.0052);im[q2]=(52,28,18);q=sk&(np.abs(x-s*.032)<.015)&(np.abs(y-.8125)<.0012);im[q]=(34,16,16)
    return dict(im=im,m=m)
NUR=_nurse()
def _roomin():
    im=ramp(np.clip(.22+.55*np.exp(-(((X_-150)/80)**2+((Y_-210)/170)**2))+.04*N2,0,.99),hx('061c24 0c343e 14525c 22787e 46a4a2 90d4c6'),.95)
    k=(X_.astype(int)%34<1)|(Y_.astype(int)%34<1);im[k&(Y_<370)]=(im[k&(Y_<370)]*.75).astype(np.uint8)
    d=Y_-(350+3*np.sin(X_/20));k=(d>0);v=.52+.20*np.sin(X_/9+2*N2)+.05*N1-.0016*d;im[k]=ramp(np.clip(v,0,.99),hx('062c34 0c4a50 146a6c 24908c 48b4a8 8cdcc8'),.9)[k];im[(d>0)&(d<2.4)]=(190,244,226);im[(d>-1.6)&(d<=0)]=OL
    return im
RIN=_roomin()
RINL=RIN.copy();_k=(np.abs(X_-150)<(20+100*((Y_-190)/300)))&(Y_>200)&(DM<.38);mixc(RINL,_k,(236,255,240),.42);put(RINL,LP['im'],LP['m'],150,196,.62)
def _wall():
    im=ramp(np.clip(.52+.05*N3+.04*N1-.10*np.hypot((X_-150)/200,(Y_-220)/300),0,.99),hx('1a2a3c 28405a 3c5a78 5a7c98 86a4ba bcd0dc'),.9);im[430:]=ramp(np.clip(.4+.1*N3+.05*N1,0,.99),hx('10141e 1c2430 2c3846 445464 68788a'),.9)[430:];im[428:431]=OL;im[300:309]=(120,150,176);im[309:311]=(30,44,64);im[298:300]=OL
    im[104:432,34:266]=(20,26,40);im[107:430,37:263]=(150,166,182);im[107:430,37:39]=(214,226,236);im[112:430,43:257]=(12,16,26);return im
WALL=_wall()
def _door():
    n=(318,106);y,x=np.mgrid[0:n[0],0:n[1]].astype(float);b=np.tile(B8+.5,(41,15))[:n[0],:n[1]];v=.55+.10*np.cos(x/106*2.6)-.0004*y+.05*noise(*n,2,4);p=hx('123a4a 1c5666 2c7684 4698a2 74bcc0 b4e2de');im=p[np.clip(np.floor(np.clip(v,0,.99)*6+(b-.5)*.8),0,5).astype(int)]
    im[226:290]=hx('8a98a8')[0];im[226:290][(x[226:290]+y[226:290])%23<2]=(170,184,196);im[226:228]=(222,232,240);im[288:290]=(50,60,76);im[:2]=im[:,:2]=(186,226,226);im[-2:]=im[:,-2:]=(12,34,46);im[140:200,8:15]=(210,220,230);im[140:200,14:16]=(40,50,66);im[198:201,8:16]=(40,50,66)
    d=np.hypot(x-53,y-78);w=d<30;im[(d>=30)&(d<36)]=(176,190,204);im[(d>=34.5)&(d<36.5)]=OL;im[(d>=29)&(d<30.6)]=OL;im[(d>=31)&(d<33)&(x+y<131)]=(240,248,252);return im,w
DOOR,DWIN=_door()
def doors(t,op=0.,lit=0.,ready=False):
    """op 0 shut .. 1 swung open"""
    im=WALL.copy();ins=RINL.copy()
    if lit<1:ins=(ins*(.25+.75*lit)).astype(np.uint8)
    if op>0:im[112:430,43:257]=ins[112:430,43:257]
    for s in(0,1):
        w=int(round(106*(1-.80*op)));D=DOOR.copy()
        # someone scrubbed walks past behind the glass
        g=np.zeros((318,106,3),np.uint8);g[:]=RIN[112:430,97:203]
        if lit<1:g=(g*(.45+.5*lit)).astype(np.uint8)
        g2=np.zeros((H,W,3),np.uint8);mm=np.zeros((H,W),bool)
        for j in range(4):mm|=put(g2,NUR['im'],NUR['m'],((t*34+j*92)%368)-60-(0 if s==0 else 106),84+1.5*math.sin(t*7+j*2),.36);g2=g2[:318,:106];mm=mm[:318,:106];g[mm]=g2[mm];z=(np.arange(106)[None]+np.arange(318)[:,None])%46<7;g[z&DWIN]=np.clip(g[z&DWIN].astype(int)+34,0,255).astype(np.uint8);D[DWIN]=g[DWIN]
        if s:D=D[:,::-1].copy();
        if s:D[DWIN[:,::-1]]=g[:,:][DWIN[:,::-1]]
        A=cv2.resize(D,(max(4,w),318),interpolation=0)
        if op>0:A=(A*(1-.35*op)).astype(np.uint8)
        if s==0:im[112:430,43:43+A.shape[1]]=A;im[112:430,43+A.shape[1]-1]=OL
        else:im[112:430,257-A.shape[1]:257]=A;im[112:430,257-A.shape[1]]=OL
    # sign
    c=(80,240,150) if ready else ((255,176,60) if int(t*3)%2 else (190,110,30));im[52:96,72:230]=(8,10,18);im[54:94,74:228]=(16,26,36);im[54:56,74:228]=c;im[92:94,74:228]=c;txt(im,(150,74),'THEATRE',VT(32),c,'mm');cv2.circle(im,(88,74),5,OL,-1);cv2.circle(im,(88,74),4,c,-1);cv2.circle(im,(213,74),5,OL,-1);cv2.circle(im,(213,74),4,c,-1);return im
# ---------------------------------------------------------------- drip
def bag(im,x,y,t,lv=.8):
    """antibiotic bag, chamber below"""
    x0,x1,y0,y1=x-66,x+66,y,y+150;k=(X_>x0)&(X_<x1)&(Y_>y0)&(Y_<y1)&~((np.abs(X_-x)>56)&(Y_<y0+10))&~((Y_>y1-16)&(np.abs(X_-x)>66-1.0*(Y_-y1+16)));o=cv2.dilate(k.astype(np.uint8),np.ones((5,5)))>0;s=np.roll(np.roll(o,9,0),8,1);im[s]=(im[s]*.5).astype(np.uint8);im[o]=OL
    c=(X_-x0)/132;lvl=y0+16+(1-lv)*100+1.5*np.sin(X_/9+t*3);v=.80-.5*np.abs(c-.32)+.05*np.sin(Y_/6+N2)+.04*N1;im[k]=ramp(np.clip(v*.7+.2,0,.99),hx('7a98a4 a4c0c8 c8dce0 e6f2f2 ffffff'),.8)[k];q=k&(Y_>lvl);im[q]=ramp(np.clip(v,0,.99),hx('8a4c0c b87418 e0a02c f6c450 fde28c fff8d0'),.9)[q];q=k&(np.abs(Y_-lvl)<1.2);im[q]=(255,250,220)
    cv2.rectangle(im,(x-20,y0-12),(x+20,y0),OL,-1);cv2.rectangle(im,(x-18,y0-10),(x+18,y0),(210,226,232),-1);cv2.ellipse(im,(x,y0-5),(6,3),0,0,360,OL,-1)
    im[y0+44:y0+102,x-58:x+58]=(250,248,240);im[y0+44:y0+47,x-58:x+58]=(224,60,50);cv2.rectangle(im,(x-59,y0+43),(x+58,y0+102),(60,40,30),1);txt(im,(x,y0+64),'ANTI-',VT(32),(40,30,40),'mm');txt(im,(x,y0+86),'BIOTIC',VT(32),(40,30,40),'mm');im[y0+20:y1-16,x0+9:x0+13][:, :]=np.clip(im[y0+20:y1-16,x0+9:x0+13].astype(int)+50,0,255)
def chamber(im,x,y,t,on=1):
    cv2.rectangle(im,(x-5,y-18),(x+5,y),OL,-1);cv2.rectangle(im,(x-3,y-18),(x+3,y),(220,232,238),-1);cv2.rectangle(im,(x-14,y),(x+14,y+54),OL,-1);cv2.rectangle(im,(x-12,y+2),(x+12,y+52),(170,204,214),-1);cv2.rectangle(im,(x-12,y+34),(x+12,y+52),(246,188,64),-1);im[y+34:y+36,x-12:x+13]=(255,240,170);im[y+3:y+51,x-10:x-7]=(236,250,252)
    if on:
        for j in range(2):
            q=(t*3.2+j*.5)%1;yy=int(y+4+30*q*q);im[yy:yy+5,x-1:x+3]=(255,214,90);im[yy,x]=(255,250,220)
        if (t*3.2)%1<.2:im[y+33,x-6:x+8]=(255,250,220)
    cv2.rectangle(im,(x-4,y+54),(x+4,y+62),OL,-1)
def tubeline(im,P,t,on=1.,r=3):
    q=[np.round(np.array(P)).astype(np.int32)];cv2.polylines(im,[q[0]+[4,5]],False,(10,34,42),2*r);cv2.polylines(im,q,False,OL,2*r+3);cv2.polylines(im,q,False,(200,224,230),2*r+1);n=len(P);k=max(2,int(n*on));cv2.polylines(im,[q[0][:k]],False,(244,184,60),r+1);cv2.polylines(im,[q[0]-[1,1]],False,(255,255,255),1)
    if on>=.99:
        for j in range(9):u=((t*.9+j/9)%1)*(n-1);p=P[int(u)];gold(im,p[0],p[1],2.6)
