"""places and things: balcony with a washing line, the blood pool, the cell with seats, jars, chart, skin"""
import sys;sys.path[:0]=['/home/claude/px/vid/stillflicker','/home/claude/px']
from kit import *
import kit;_b=kit._b
from common import rope,spline,arr,tick,ring
from scipy.ndimage import gaussian_filter
A_='/home/claude/px/vid/stillflicker/a/';ld=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
PR,HER,FACE,CLIN,WO=ld('props'),ld('her'),ld('face'),ld('clin'),ld('womb')
X,Y=X_,Y_;BB=np.tile(B8+.5,(66,38))[:H,:W];nz=lambda s,k,ax=1.:noise(H,W,s,k,ax);u8=lambda a:np.clip(a,0,255).astype(np.uint8)
MINT=(64,214,178);GO=(255,190,70);HOT=(255,92,84);INK=(20,12,30);SKYB=(84,176,240)
GR=hx('16181e 363a44 5e646c 8e949c c4c8ce f0f2f4');NIC=hx('4a2404 8a4c08 cc8414 f4bc34 ffe68a fffbe0');FOOD=hx('0c3a1c 1a6a30 3aa04c 74d070 b8f0a0 f0ffe0')
def spr(im,q,x,y,al=1.,mul=None):
    a,m=q[:2];h,w=m.shape;x0,y0=int(round(x-w/2)),int(round(y-h/2));ya,yb,xa,xb=max(0,y0),min(im.shape[0],y0+h),max(0,x0),min(im.shape[1],x0+w)
    if ya>=yb or xa>=xb or al<=0:return
    s=(slice(ya-y0,yb-y0),slice(xa-x0,xb-x0));D=(slice(ya,yb),slice(xa,xb));k=m[s]>0
    if al<1:k=k&(BB[ya%8:ya%8+yb-ya,xa%8:xa%8+xb-xa]<al)
    p=a[s][k];im[D][k]=p if mul is None else u8(p*np.array(mul))
def shade(im,k,s=.5):im[k]=u8(im[k]*s)
def oval(im,x,y,a,b,s=.5,d=.75):shade(im,(((X-x)/a)**2+((Y-y)/b)**2<1)&(BB<d),s)
def ball(im,x,y,r,p,l=INK):
    if -r<x<W+r and -r<y<H+r:_b(im,int(round(x)),int(round(y)),r,p,l)
def pair(im,x,y,p,r=6,rot=0.):
    dx,dy=math.cos(rot)*r*.75,math.sin(rot)*r*.75
    if r<x<W-r and r<y<H-r:_b(im,x-dx,y-dy,r,p,INK);_b(im,x+dx,y+dy,r*(1 if p is OX else .82),p,INK)
def along(P,u):i=cl(u)*(len(P)-1.001);j=int(i);return P[j]+(P[j+1]-P[j])*(i-j)
# ------------------------------------------------ cigarette, drawn flat topped
def _cig(L,r,lit=0.):
    w,h=2*r+7,L+10;y,x=np.mgrid[0:h,0:w].astype(float);cx=w/2-.5;u=(x-cx)/r;m=(np.abs(u)<=1)&(y>=5)&(y<L+5+1.6*np.sqrt(np.clip(1-u*u,0,1)));bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w]
    v=np.clip(.86-.30*(u+.25)**2-.30*np.clip(u,0,1)**2,0,.99);q=lambda p:p.astype(float)[np.clip((v*len(p)+bb*.7).astype(int),0,len(p)-1)]
    a=q(hx('4a4660 7a768e a6a2b4 cccad2 e6e4e4 f6f4ee fffef8 ffffff'));f=y>5+L*.70;n=noise(h,w,1,4);F=q(hx('4a1a08 803410 b05a1c d48434 eeac5a fcd08c'));F[(n>1.0)]*=.86;a[f]=F[f];e=np.abs(y-5-L*.70)<max(1,L/60);a[e]=(230,184,60)
    t=((x-cx)/r)**2+((y-5)/(r*.42))**2;k=t<1;m|=k;a[k&(t<1)]=(222,216,214);a[t<.72]=(120,72,40) if not lit else (255,140,50);a[(t<.72)&(n>.4)]=(74,40,24) if not lit else (255,220,120)
    e=m&~(cv2.erode(m.astype(np.uint8),np.array([[0,1,0],[1,1,1],[0,1,0]],np.uint8),borderValue=0)>0);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;a[o&~m]=(24,12,28);return u8(a),o
CG,CGs,CGt=_cig(82,6),_cig(54,4),_cig(27,2)
def stand(im,x,y,q=CG,fall=0.,sh=True):
    """filter end on the table at x,y. fall in degrees"""
    a,m=q;h,w=m.shape;L=h-10
    if sh and abs(fall)<80:
        for i in range(1,18):
            xx,yy=int(x+3+i*1.7),int(y+1-i*.25);
            if 0<xx<W-4 and 0<yy<H-3:k=BB[yy:yy+3,xx:xx+3]<.7;im[yy:yy+3,xx:xx+3][k]=u8(im[yy:yy+3,xx:xx+3][k]*.72)
    f=math.radians(fall);cx,cy=x+math.sin(f)*L/2,y-math.cos(f)*L/2;put(im,a,m,cx,cy,1.,-fall)
def _lay(lit=True):
    """a lit cigarette lying in the notch, ember to the upper left"""
    a,m=_cig(120,9,1);h,w=m.shape;return a,m
CGl=_cig(118,9,1)
# ------------------------------------------------ balcony
def _sky():
    n1,n2=nz(16,3,3.4),nz(6,8,3.);v=.08+.80*(Y/300)**1.1+.05*n1+.10*(n1>.5)*np.clip(n1-.5,0,.6)*2;im=ramp(np.clip(v,0,.99),hx('2c8ea6 48aab6 72c4c2 9edcd0 c8eed8 ecf6d6 fff0bc ffe0a0'),.9).astype(np.uint8)
    r=np.random.default_rng(8)
    for j,(c,y0,h0,h1) in enumerate((((176,206,206),268,30,86),((240,176,150),282,18,58),((214,120,120),300,14,40))):
        x=-8
        while x<W:
            w=int(r.integers(18,40));h=int(r.integers(h0,h1));a=y0-h;xa,xb=max(0,x),min(W,x+w)
            if xb>xa:
                c_=np.array(c);im[a:320,xa:xb]=c_;im[a:320,xa:xa+3]=np.minimum(255,c_+34);im[a:a+2,xa:xb]=np.minimum(255,c_+44);k=(X>xb-8)&(X<xb)&(Y>a)&(BB<.5)&(Y<320);im[k]=u8(c_*.84)
                for yy in range(a+6,300,9):
                    for xx in range(xa+5,xb-5,7):
                        if r.random()<.6:im[yy:yy+4,xx:xx+3]=u8(c_*.62) if r.random()<.7 else (255,244,190)
            x+=w+int(r.integers(-3,5))
    return im
def _balc(y0=306):
    im=_sky();wh=hx('5c7c8c 8cacb4 bcd4d4 e2eeea f8fcf6')
    for x in range(-4,W,21):
        for dx in range(9):
            xx=x+dx
            if 0<=xx<W:im[236:y0,xx]=wh[(1,4,4,3,3,2,2,1,0)[dx]]
        for yy in(252,280):
            k=(np.abs(X-x-4)<8-np.abs(Y-yy)*.9)&(np.abs(Y-yy)<8);im[k]=wh[3];im[k&(X>x+7)]=wh[1];im[k&(X<x)]=wh[4]
    for a,b,c in((222,238,3),(222,225,4),(234,238,1),(238,240,0)):im[a:b]=wh[c]
    # table: cobalt enamel
    yy=Y-y0;k=yy>=0;p=np.clip(yy/214,0,1);v=.36+.10*np.sin(yy*.9)*.15+.05*nz(3,31,3)+.26*np.exp(-(((X-84)/110)**2+((yy-50)/60)**2))-.12*p;T=ramp(np.clip(v,0,.99),hx('060e34 0c1c58 14307e 2248a4 3a68c8 6492e4 a0c0f6'),.85);im[k]=T[k]
    sp=k&(nz(1.0,41)>2.3);im[sp]=(150,184,240);im[y0:y0+2]=(206,226,255);im[y0+2:y0+5]=(30,60,140);im[y0-1]=(10,16,50);return im
BAL=_balc()
def _cloth(kind,pal):
    h,w=64,56;yy,xx=np.mgrid[0:h,0:w].astype(float);m=np.zeros((h,w),np.uint8)
    if kind=='vest':P=[(14,2),(21,2),(23,9),(33,9),(35,2),(42,2),(54,14),(47,23),(41,19),(42,46),(35,50),(28,58),(21,50),(14,46),(15,19),(9,23),(2,14)]
    elif kind=='sleep':P=[(16,2),(40,2),(54,24),(47,29),(40,19),(42,62),(30,62),(28,44),(26,62),(14,62),(16,19),(9,29),(2,24)]
    elif kind=='sock':P=[(4,2),(15,2),(15,20),(25,27),(25,34),(12,34),(4,27)]
    else:P=[(6,30),(8,14),(20,4),(28,2),(36,4),(48,14),(50,30),(50,37),(6,37)]
    cv2.fillPoly(m,[np.array(P,np.int32)],1);
    if kind=='sock':m|=np.roll(m,28,1)
    m=m>0;g=gaussian_filter(m.astype(float),3);gy,gx=np.gradient(g);v=np.clip(.62-(-gx*.6-gy*.6)*-3+.07*np.sin(xx*.6+yy*.15)-.0012*yy*4,0,.99);p=hx(pal).astype(float);b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];a=p[np.clip((v*len(p)+b*.7).astype(int),0,len(p)-1)]
    if kind=='vest':k=(yy.astype(int)//5%2==0)&(yy>10);a[k]=a[k]*.55+np.array([255,255,255])*.45
    if kind=='sleep':k=((xx-28)%9-4)**2+((yy-4)%9-4)**2<3;a[k]=(255,250,220);a[(np.abs(xx-28)<1)&(yy>6)&(yy<44)]=(250,240,220)
    if kind=='hat':a[yy>30]=(255,246,220)
    if kind=='sock':a[(yy<8)]=(255,250,236)
    o=cv2.dilate(np.pad(m,1).astype(np.uint8),np.ones((3,3)))>0;A=np.zeros((h+2,w+2,3));A[1:-1,1:-1]=a;A[o&~np.pad(m,1)]=(26,16,44);return u8(A),o
CLO=[_cloth('vest','7a5008 b8800c e8b020 ffd450 ffeea0'),_cloth('sock','7c1c30 b83848 ec6858 fca080 fed4b8'),_cloth('sleep','0c5a58 188480 34b0a4 74d8c4 c0f4e2'),_cloth('hat','5a2a72 8446a0 b070ca d8a4ea f4d8fc')]
def wash(im,t):
    f=lambda x:62+16*(1-((x-150)/150)**2);p=np.array([(x,f(x)) for x in range(0,301,10)],np.int32);cv2.polylines(im,[p],False,(30,40,70),3);cv2.polylines(im,[p-[0,1]],False,(250,248,236),1)
    for i,(c,x) in enumerate(((0,34),(1,84),(2,222),(3,272))):
        a,m=CLO[c];s=math.sin(t*1.9+i*1.3);y=f(x);h,w=m.shape;al=4*s;put(im,a,m,x+math.sin(math.radians(al))*h/2,y+h/2-3,1.,al)
        for dx in((-9,9) if c!=1 else (-18,10)):xx=int(x+dx);im[int(y)-4:int(y)+4,xx:xx+3]=(236,160,80);im[int(y)-4:int(y)+4,xx+2]=(150,80,40)
def mum(im,t,x=184,y=211,s=.67,look=False):
    b=[0,1,2,1][int(t*2.4)%4] if not look else [4,5][int(t*2.4)%2]
    if (t%2.9)>2.78 and not look:b=3
    d=HER['up'][b];put(im,d['im'],d['m'],x,y,s)
def balcony(t,her=True,look=False):
    im=BAL.copy();wash(im,t)
    if her:mum(im,t,look=look);im[306:]=BAL[306:];oval(im,184,318,74,10,.6)
    return im
ROWS=[(7,330,0),(6,343,1),(7,356,2)]
SLOT=[(150+(i-(n-1)/2)*36,y,r) for n,y,r in ROWS for i in range(n)]
KEEP=[SLOT.index(s) for s in SLOT if s[2]==2 and abs(s[0]-150)<80]          # five in front
assert len(SLOT)==20 and len(KEEP)==5,(len(SLOT),len(KEEP))
_r=np.random.default_rng(3);ORD=[i for i in np.argsort([abs(s[0]-150)*-1+_r.uniform(0,30) for s in SLOT]) if i not in KEEP]
def crowd(im,q,keepq=-1.,seen=20):
    """q seconds since the push; keepq seconds since the last five are pushed"""
    L=[]
    for i,(x,y,r) in enumerate(SLOT):
        if i in KEEP:t=keepq-.06*KEEP.index(i)
        else:t=q-.055*ORD.index(i)
        L.append((y,i,x,t))
    for y,i,x,t in sorted(L):
        if t<=0:stand(im,x,y);continue
        s=1 if x>=150 else -1
        if i in KEEP and abs(x-150)<4:s=1
        a=min(90,900*t*t*.9+40*t);
        if a<90:stand(im,x,y,fall=s*a);continue
        e=t-.30;xx=x+s*(10+230*max(0,e));yy=y+130*max(0,e)**1.5
        if xx<-60 or xx>360:continue
        put(im,CG[0],CG[1],xx+s*41,yy-4-10*abs(math.sin(e*14))*math.exp(-e*7),1.,-s*(90+ (0 if e<0 else 26*math.sin(e*9))))
def plate(v,val,name,x=14,y=28,hit=0.,col=HOT):
    f=VT(96) if 0 else F96;w,h=104,72;y+=int(4*hit);v[y+4:y+h+4,x+4:x+w+4]=(12,16,40);v[y-2:y+h+2,x-2:x+w+2]=INK;v[y:y+h,x:x+w]=(255,248,226);v[y+h-22:y+h,x:x+w]=col;txt(v,(x+w//2+1,y+24),val,F64,(28,18,44),'mm');txt(v,(x+w//2+1,y+h-12),name,VT(32),(28,14,30),'mm')
F96=VT(96);F64=VT(64)
# ------------------------------------------------ smoke
_n5=nz(7,5)
def paintsmoke(im,D,t,col=((238,234,246),(178,170,206)),k=1.):
    D=cv2.GaussianBlur(D,(0,0),2.2);o=int(t*26)%H;D=D*(.80+.28*np.roll(_n5,-o,0));w=BB<D*1.05*k;im[w]=(im[w]*.32+np.array(col[0])*.68).astype(np.uint8);w=(BB<D*.75*k)&~w;im[w]=(im[w]*.5+np.array(col[1])*.5).astype(np.uint8)
def curl(D,x,y,t,h=230,q=1.,w=1.,seed=0.,al=.8,dx=0.):
    P=[]
    for i in range(46):
        u=i/45*q;P.append((x+dx*u*u+(4+30*u)*math.sin(u*6.5-t*2.1+seed)+10*u*math.sin(u*15-t*3.2+seed*2),y-h*u,u))
    for (a,b,u),(c,d,_) in zip(P,P[1:]):cv2.line(D,(int(a),int(b)),(int(c),int(d)),float(al*(1-.62*u)),max(1,int((3+13*u)*w)))
    for (a,b,u),(c,d,_) in zip(P[8:],P[9:]):cv2.line(D,(int(a+16*u*math.sin(u*9-t*1.5)),int(b)),(int(c+16*u*math.sin(u*9-t*1.5)),int(d)),float(al*.8*(1-.7*u)),max(1,int(2+4*u)))
# dusk table for the single cigarette
def _night():
    v=.18+.07*nz(28,2,2)+.30*np.exp(-(((X-120)/110)**2+((Y-250)/120)**2));im=ramp(np.clip(v,0,.99),hx('0a0c26 14183e 202a5a 34447c 5468a4 86a0cc'),.95).astype(np.uint8);y0=322;im[y0:]=BAL[306:306+H-y0];k=Y>=y0;im[k]=u8(im[k]*np.array([.72,.70,.86]));im[y0:y0+2]=(150,176,230);return im
NIGHT=_night()
def tray(im,x=150,y=350,burn=1.,glow=.5,t=0.):
    """tin tray, a cigarette resting in it: ember up left. burn = length left. returns the ember point"""
    oval(im,x+12,y+42,112,26,.5);spr(im,PR['tray'],x,y);a,m=CGl;h,w=m.shape;cut=int((1-burn)*56);m2=m.copy();m2[:cut]=False;a2=a.copy();r=9
    for j in range(16):
        yy=5+cut+j
        if yy<h:
            z=m[yy]&m2[yy]
            if j<9:c=np.array([255,130+90*glow*(j%3>0),40+60*glow]) if j<7 else np.array([120,30,20])
            else:c=np.array([70,60,66])
            a2[yy][z]=u8(a2[yy][z]*.25+c*.75*(.62+.38*glow if j<9 else 1))
    an=math.radians(180+62);put(im,a2,m2,x-50,y-36,1.,242);d=h/2-cut-8;ex,ey=x-50-math.sin(an)*d,y-36-math.cos(an)*d;g=np.hypot(X-ex,Y-ey);k=(g<16+14*glow+2*math.sin(t*23))&(g>6)&(BB<.20+.35*glow);im[k]=u8(im[k].astype(int)+np.array([110,46,6]));return ex,ey
# ------------------------------------------------ the pool: her blood round the placenta's branches
YW=352;ART=[62,152,242]
MYO=hx('300612 5c0e20 8c1c2c b8343a d8504a ee7258 fa9a76 fec09c fee0c4');BLD=hx('16020c 2c0614 460a1e 641228 861c32 aa2c3c')
def apath(x):return spline([(x-14,540),(x+16,500),(x-16,462),(x+15,426),(x-12,392),(x,YW-4)],30)
AP=[apath(x) for x in ART]
def _pool():
    v=.42+.12*nz(24,3)+.10*nz(7,4)+.18*np.exp(-((Y-300)/90)**2);im=ramp(np.clip(v,0,.99),BLD,.95).astype(np.uint8);a,m=PR['villi'];z=np.zeros((H,W),bool);z[26:426]=m;A=np.zeros((H,W,3),np.uint8);A[26:426]=a;k=z&(Y<YW-6);s=np.roll(k,(7,6),(0,1))&~k;shade(im,s,.6);im[k]=A[k];im[:30]=A[60:90];return im,k
POOL,VIL=_pool()
def _wall(k):
    """k 0 open .. 1 tight"""
    z=np.zeros((H,W,3),np.uint8);bank=YW+4*np.sin(X/17)+3*np.sin(X/7.3+1);m=Y>bank;f=.44+.12*np.sin((Y-bank)*.55+5*np.sin(X/60)+nz(12,6)*1.5)+.05*nz(1.4,7);v=f+.20*np.exp(-(Y-bank)/9)-.0008*(Y-bank);im=ramp(np.clip(v,0,.99),MYO,.85)
    c=cells(H,W,15,9,hx('5c0e20 8c1c2c b8343a d8504a ee7258 fa9a76'),(60,8,24),3)[0];im=im*.62+c*.38;im[m&(Y<bank+5)]=ramp(np.clip(.8+.1*np.sin(X),0,.99),hx('c06878 e89a98 fccfbe fff0e0'),.7)[m&(Y<bank+5)];lum=np.zeros((H,W),bool)
    for P in AP:
        g=np.ones((H,W),np.uint8);cv2.polylines(g,[P.round().astype(np.int32)],False,0,1);d=cv2.distanceTransform(g,cv2.DIST_L2,5);r=lp(14.,3.4,k);w=lp(6.,12.,k);tp=np.clip((Y-YW+2)/16,0,1);r=r+(1-tp)*lp(4,1,k)
        gy,gx=np.gradient(gaussian_filter(d,1.));e=(d<r+w+1.5)&m;im[e]=(40,4,18);q=(d<r+w)&m;u=(d-r)/w;vv=.50+.30*(-gx*.5-gy*.6)+.20*np.sin(np.pi*np.clip(u,0,1))-.10+.10*np.sin(Y*1.25+X*.3);im[q]=ramp(np.clip(vv,0,.99),hx('6a1430 9c2848 cc4a62 ee7c80 fcb0a4 ffe0d0'),.8)[q]
        i=(d<r+1.2)&(Y>bank-3);im[i]=(48,4,20);i=(d<r)&(Y>bank-3);im[i]=ramp(np.clip(.55+.25*(-gx*.5-gy*.6)*-1,0,.99),BLD,.8)[i];lum|=i
    m=m|lum;z[m]=u8(im)[m];return z,m,lum
import os
_f=A_+'wall.pkl'
if os.path.exists(_f):WAL=pickle.load(open(_f,'rb'))
else:WAL=[_wall(k) for k in np.linspace(0,1,8)];pickle.dump(WAL,open(_f,'wb'))
RCF=PR['rc']
def rcell(im,x,y,r,i,grey=0.,al=1.,lad=True):
    spr(im,RCF[r][i%6],x,y,al)
    if al<.6 or not lad:return
    for j in range(4):
        a=j*math.pi/2+i*.7;dx,dy=math.cos(a)*r*.46,math.sin(a)*r*.40;g=((i*7+j*3)%8)/8<grey;c=(150,156,164) if g else (96,196,250);s=2 if r>=12 else 1;xx,yy=int(x+dx),int(y+dy)
        if 2<xx<W-4 and 2<yy<H-4:im[yy-1:yy+s+1,xx-1:xx+s+1]=(16,14,34);im[yy:yy+s,xx:xx+s]=c;im[yy,xx]=(230,234,238) if g else (220,246,255)
def pool(t,ph,flow,tight,grey,nic=0.):
    """ph = travelled distance, flow 0..1 = how many cells"""
    im=POOL.copy();w,m,lum=WAL[int(round(cl(tight)*7))];im[m]=w[m]
    for a,P in enumerate(AP):
        n=17
        for i in range(n):
            hs=((i*5+a*3)%n)/n;u=(i/n+ph*.30+a*.13)%1;al=1. if hs<flow else 0.
            if al<=0:continue
            if u<.42:
                x,y=along(P,u/.42);r=5 if tight>.55 else 8 if tight>.25 else 10;rcell(im,x+(3*math.sin(i*3) if tight<.4 else 0),y,r,i+int(t*3),grey,1.,r>5)
            else:
                z=(u-.42)/.58;s=math.sin(i*2.4+a)*1.;x=ART[a]+s*(20+58*z**.8)*(1 if tight<.5 else .8)+4*math.sin(t*2+i);y=YW-4-lp(176,150,tight)*(1-(1-z)**1.7)+26*max(0,z-.7);rcell(im,x,y,(12,14)[i%2],i+int(t*2.2+i*.3),grey,1-ss(z,.86,1.))
    if nic>0:
        r=np.random.default_rng(6)
        for i in range(24):
            P=AP[i%3];p=along(P,r.uniform(.12,.95));s=(-1)**i*r.uniform(12,20);q=cl(nic*2.2-r.uniform(0,1.1))
            if q>0:ball(im,p[0]+s*lp(2.2,1.,ss(q,0,1)),p[1]+lp(-60,0,ss(q,0,1))+1.5*math.sin(t*5+i),4,NIC)
    return im
# ------------------------------------------------ womb
PSURF=(104.,98.)
def cord(nv,sc=1.):x,y=nv;return spline([PSURF,(168,92),(214,112),(240,160),(236,206),(206,214),(x+10,y+2),(x,y)],26)
CORDS={k:cord(WO[k][0][2]) for k in('F','big','early')}
def womb(t,sup=1.,who='F',heart=0.,kick=0.):
    im=WO['bg'].copy();b=WO['back'];k=b[...,3]>0;im[k]=b[...,:3][k];dull=cl((.62-sup)/.4)
    if dull>0:im[k&(BB<dull*.7)]=u8(im[k&(BB<dull*.7)]*.72)
    P=CORDS[who];fr=WO[who];i=[0,0,3,1,2,1,3,0][int(t*2.2)%8] if kick else [0,0,3,3][int(t*1.6)%4];a,m,_=fr[i];r={'F':8,'big':8,'early':5}[who]*lp(.80,1.,cl(sup*1.3));rope(im,P,r,t*lp(8,34,sup),dusk=1. if sup<.45 else 0.)
    n=11
    for j in range(n):
        u=(j/n+FLOWT(t)*.32)%1
        if ((j*7)%n)/n<sup*1.05 and .03<u<.90:
            x,y=along(P,u);p=OX if j%2 else FOOD;ball(im,x,y,5 if who!='early' else 4,p)
    q=m&WO['ins'];im[q]=a[q]
    if dull>0:z=q&(BB<dull*.45);im[z]=u8(im[z]*np.array([.66,.66,.90]))
    a=WO['pl'];k=a[...,3]>0;im[k]=a[...,:3][k];g=(.5+.5*math.sin(t*6))*sup
    im[k&(BB<.5)]=u8(im[k&(BB<.5)]*(1+.30*g)) if sup>.45 else u8(im[k&(BB<.5)]*.72);a=WO['wall'];k=a[...,3]>0;im[k]=a[...,:3][k];return im
FLOWT=lambda t:t
# ------------------------------------------------ the supply bar
def hud(v,t,sup,up=1.,hot=False):
    y=int(lp(-46,24,up));w,h,x=250,30,10
    if y<4:return
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,12);v[y-2:y+h+2,x-2:x+w+2]=INK;v[y:y+h,x:x+w]=(30,22,52);v[y:y+2,x:x+w]=(130,106,190);txt(v,(x+7,y+15),'SUPPLY',VT(32),(255,250,232),'lm');x0,x1=x+92,x+w-8;c=(70,220,160) if sup>.62 else GO if sup>.40 else (255,84,84);v[y+7:y+24,x0-1:x1+1]=(12,8,24);n=16;s=(x1-x0)/n
    for i in range(n):
        q=cl(sup*n-i);a,b=int(x0+i*s),int(x0+(i+1)*s)-1;v[y+8:y+23,a:b]=(52,42,78)
        if q>.15:
            bl=1+.18*math.sin(t*9-i*.8);v[y+8:y+23,a:b]=u8(np.array(c)*bl);v[y+8:y+11,a:b]=u8(np.array(c)*bl+50);v[y+20:y+23,a:b]=u8(np.array(c)*.62)
# ------------------------------------------------ the cell with seats
def _plas():
    v=.36+.12*nz(30,5,2)+.06*nz(8,6,2)+.16*np.exp(-(((X-110)/120)**2+((Y-170)/150)**2));return ramp(np.clip(v,0,.99),hx('2a0a1c 4c1428 742034 a03844 c85c58 e88a74 fcb898'),.95).astype(np.uint8)
PLAS=_plas();SEAT=[(100,196),(150,186),(200,196),(100,262),(150,272),(200,262)]
_s=lambda q,s:(cv2.resize(q[0],None,fx=s,fy=s,interpolation=0),cv2.resize(q[1].astype(np.uint8),None,fx=s,fy=s,interpolation=0)>0)
ST_=[_s(PR['seat'][i],.72) for i in(0,1,2)]
def seats(t,st,fly=()):
    """st: list of six: 'o' oxygen, 'g' gas, None. fly: [(kind,x,y,rot)]"""
    im=PLAS.copy()
    for i in range(9):
        x=((i*61+t*(26+5*(i%3)))%380)-40;y=(i*97)%500+10;rcell(im,x,y,(14,17)[i%2],i+int(t*2),0,.99,False)
    dy=3*math.sin(t*1.6);oval(im,160,254+dy,140,138,.55,.6);spr(im,PR['cell'],150,234+dy)
    for i,(x,y) in enumerate(SEAT):
        spr(im,ST_[i%3],x,y+dy)
        if st[i]:pair(im,x,y+dy-3,OX if st[i]=='o' else GR,9,.15*math.sin(t*3+i))
    for k,x,y,r in fly:pair(im,x,y,OX if k=='o' else GR,9,r)
    return im
# ------------------------------------------------ jars
def _jar():
    h,w=170,112;y,x=np.mgrid[0:h,0:w].astype(float);hw=np.interp(y,[16,26,40,156,164,168],[40,40,52,52,46,30]);u=(x-56)/hw;m=(np.abs(u)<1)&(y>18)&(y<168);return m,u,y,x
JM,JU,JY,JX=_jar();JB=np.tile(B8+.5,(22,15))[:170,:112];_jn=[noise(170,112,10,3),noise(170,112,4,4)]
def jar(im,x,y,lev,t,lid=True):
    """glass jar, smoke up to lev 0..1"""
    a=np.zeros((170,112,3),np.uint8);a[:]=(40,60,110);top=162-lev*128;s=int(t*14);n=np.roll(_jn[0],-s,0)+.6*np.roll(_jn[1],-2*s,0);w=JM&(JY>top+4*np.sin(JX/9+t*3)+5*_jn[1]*.5);v=np.clip(.50+.17*n-.15*JU**2+.12*np.exp(-(JY-top)/12),0,.99);a[JM]=ramp_c(np.clip(.30+.12*(1-JU**2),0,.99),hx('101c44 1c3064 2c4a88 4a70b0'),JB)[JM];a[w]=ramp_c(v,hx('38323e 5a5260 7e7688 a49cae c8c2ce e8e4ea'),JB)[w]
    for c,l in((-.80,60),(-.66,30)):k=JM&(np.abs(JU-c)<.045)&(JY>44)&(JY<44+l)|(JM&(np.abs(JU-c)<.045)&(JY>112)&(JY<112+l/2));a[k]=(240,250,255)
    k=JM&(np.abs(JU)>.93);a[k]=(170,200,232);e=JM&~(cv2.erode(JM.astype(np.uint8),np.ones((3,3)))>0);a[e]=(14,16,40);m=JM.copy()
    k=(np.abs(JX-56)<45)&(JY>4)&(JY<24);a[k]=ramp_c(np.clip(.75-((JX-40)/60)**2,0,.99),hx('5a1420 8c2432 bc3c44 e05c54 f4846c fcb094'),JB)[k];m|=k;e=k&~(cv2.erode(k.astype(np.uint8),np.ones((3,3)))>0);a[e]=(40,8,24)
    oval(im,x+8,y+84,58,10,.55);put(im,a,m,x,y)
def ramp_c(v,p,b):return p[np.clip(np.floor(v*len(p)+(b-.5)*.8),0,len(p)-1).astype(int)].astype(np.uint8)
# ------------------------------------------------ growth chart
def _chart():
    h,w=250,214;a=np.zeros((h,w,3),np.uint8);y,x=np.mgrid[0:h,0:w].astype(float);b=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w];a[:]=ramp_c(np.clip(.78+.05*noise(h,w,5,3)-.12*x/w,0,.99),hx('b4a498 d2c4b2 e6dac6 f2e8d6 faf4e6 fffcf2'),b);g=(x>22)&(x<196)&(y>46)&(y<222);a[g&((x-22)%22<1)]=(206,214,206);a[g&((y-46)%22<1)]=(206,214,206)
    md=GY(x);k=g&(np.abs(y-md)<8+.13*(x-22));a[k]=(a[k]*.35+np.array([110,206,180])*.65).astype(np.uint8);a[k&(np.abs(y-md)<1)]=(30,130,110);a[46:223,21:23]=(40,30,60);a[221:223,21:197]=(40,30,60);txt(a,(w//2,24),"BABY'S GROWTH",VT(32),(34,22,50),'mm');a[:2]=a[-2:]=INK;a[:,:2]=a[:,-2:]=INK;return a
GY=lambda x:206-150*(np.clip((x-22)/174,0,1))**1.15
CHA=_chart()
def gpt(i,flat=5):
    x=36+20*i;return (x,GY(x)) if i<flat else (x,GY(36+20*(flat-1))-1.5*(i-flat+1))
def chart(im,x,y,n,rot=0.,sc=1.,lift=0.,t=0.,al=True):
    a=CHA.copy();P=[gpt(i) for i in range(int(n)+1) if i<8];f=n-int(n)
    if int(n)+1<8 and n<7:q=gpt(int(n)+1);p=P[-1];P.append((lp(p[0],q[0],f),lp(p[1],q[1],f)))
    if lift>0:p=P[-1];P=P+[(lp(p[0],194,lift),lp(p[1],p[1]-34,lift))]
    for i,(p,q) in enumerate(zip(P,P[1:])):
        c=(224,52,64) if q[0]>118 and not(lift>0 and i==len(P)-2) else (30,110,200) if q[0]<=118 else (20,170,120)
        cv2.line(a,(int(p[0]),int(p[1])),(int(q[0]),int(q[1])),INK,7);cv2.line(a,(int(p[0]),int(p[1])),(int(q[0]),int(q[1])),c,4)
    for i,p in enumerate(P):
        c=(224,52,64) if i>=5 else (30,110,200)
        if lift>0 and i==len(P)-1:c=(20,170,120)
        cv2.circle(a,(int(p[0]),int(p[1])),6,INK,-1);cv2.circle(a,(int(p[0]),int(p[1])),4,c,-1);a[int(p[1])-2:int(p[1]),int(p[0])-2:int(p[0])]=(255,255,255)
    m=np.ones(a.shape[:2],bool);z=np.zeros((H,W,3),np.uint8);k=put(z,a,m,x,y,sc,rot);s=np.roll(k,(7,7),(0,1))&~k;shade(im,s&(BB<.8),.45);im[k]=z[k]
# ------------------------------------------------ skin with the patch
def _skin():
    im=ramp(np.clip(.55+.10*nz(24,4,2)+.25*np.exp(-(((X-80)/120)**2+((Y-60)/110)**2)),0,.99),hx('2a7a8c 48a0a8 78c4bc aee2d0 dcf4e0'),.95).astype(np.uint8);b=lambda x:210+3*np.sin(X/23);s=Y-b(0)
    ep=cells(H,W,13,7,hx('8a4a3a b4705a d8967a eebc9c fcdcc0 fff0de'),(110,50,46),3)[0];de=ramp(np.clip(.52+.12*np.sin(Y*.5+4*np.sin(X/40)+nz(10,3)*2)+.06*nz(1.5,5)-.0006*s,0,.99),hx('5a1c34 8a3048 b84c5c dc7674 f2a496 fcd0be'),.85)
    k=(s>0)&(s<44+5*np.sin(X/11));im[k]=u8(ep)[k];k=s>=44+5*np.sin(X/11);im[k]=u8(de)[k];im[(s>0)&(s<4)]=(255,236,214);im[np.abs(s)<1]=(70,26,30);e=np.abs(s-44-5*np.sin(X/11))<1.5;im[e]=(96,30,50);return im
SKN=_skin();VSK=spline([(-10,420),(50,392),(96,330),(130,300),(160,330),(196,356),(240,330),(310,372)],24)
def skinvessel(im,t,grey=0.):
    q=[VSK.round().astype(np.int32)]
    for w,c in((44,(48,8,24)),(40,(190,54,70)),(34,(236,124,116)),(28,(70,8,28)),(25,(116,20,40))):cv2.polylines(im,q,False,c,w)
    for i in range(16):p=along(VSK,(i/16+t*.10)%1);rcell(im,p[0],p[1]+4*math.sin(i*2.3),10,i+int(t*3),grey)
