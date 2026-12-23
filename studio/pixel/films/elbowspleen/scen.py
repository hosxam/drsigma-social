"""places and props: a bright morning pitch, blood, scoreboard, locker, bench"""
import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/elbowspleen')
from kit import *
import kit
HERE='/home/claude/px/vid/elbowspleen/';PI2=2*math.pi
TL=np.tile(B8+.5,(W//8+80,W//8+120))
RIM=TL[:H,:W]
def ID_(im):I=Image.fromarray(im);return I,ImageDraw.Draw(I)
def cache(f,fn):
    p=HERE+'a/'+f
    if not os.path.exists(p):pickle.dump(fn(),open(p,'wb'))
    return pickle.load(open(p,'rb'))
HZ=352;PW=1100
def _pan():
    """long strip of sky, low houses, palms, fence: slides past as the camera circles"""
    X,Y=np.meshgrid(np.arange(PW,dtype=float),np.arange(H,dtype=float));
    # make tiles seamless enough by mirroring
    def wrap(a):
        w=PW+200;q=noise(H,w,a[0],a[1]);k=np.linspace(0,1,200)[None];o=q[:,:PW].copy();o[:,:200]=(q[:,:200]*k+q[:,PW:PW+200]*(1-k))/np.sqrt(k*k+(1-k)**2);return o
    n,n2=wrap((22,3)),wrap((7,8))
    v=.10+.80*(Y/HZ)**1.15;cl_=np.clip((n*.55+n2*.30+.25*np.sin(Y/26.))-.28,0,1)*(Y<HZ-60)*np.clip(Y/80,0,1);v=v+cl_*.55
    im=ramp(np.clip(v,0,.99),hx('1c86b4 34a0c6 54b8d4 7ccde0 a6e0ea ccefee eef8ee fffdf4'),.95);r=np.random.default_rng(12);I,d=ID_(im)
    x=-20
    while x<PW:                                 # far town in haze
        w=int(r.integers(26,62));h=int(r.integers(18,66));y=HZ-26-h;c=[(214,196,170),(226,208,182),(200,186,172),(232,220,200)][int(r.integers(4))];d.rectangle((x,y,x+w,HZ),fill=c);d.rectangle((x+w-7,y,x+w,HZ),fill=tuple(int(q*.86) for q in c));d.line((x,y,x+w,y),fill=(250,240,222))
        for a in range(x+5,x+w-10,9):
            for b in range(y+7,HZ-28,11):d.rectangle((a,b,a+3,b+5),fill=(120,150,166))
        if r.random()<.4:d.rectangle((x+6,y-9,x+17,y),fill=(236,236,232),outline=(150,150,150))
        x+=w+int(r.integers(-4,16))
    for x in range(30,PW,int(97)):              # date palms
        x+=int(r.integers(-14,14));h=int(r.integers(70,112));y=HZ-14-h
        for j in range(h):w=3+int(j%6<2);xx=x+int(4*math.sin(j/40));d.line((xx-w//2,HZ-14-j,xx+w//2,HZ-14-j),fill=(112,84,64) if j%6 else (74,52,42))
        tx=x+int(4*math.sin(h/40))
        for k in range(11):
            a=math.pi*(k/10)*1.24-.38;P=[(tx+math.cos(a)*q*30,y-math.sin(a)*q*22+22*q*q) for q in np.linspace(0,1,9)]
            for (a0,b0),(a1,b1) in zip(P,P[1:]):
                d.line((a0,b0,a1,b1),fill=(24,86,70),width=2);[d.line((a0,b0,a0+s*4,b0+6),fill=(40,124,84) if s>0 else (18,70,62)) for s in(-1,1)]
        d.ellipse((tx-5,y+1,tx+5,y+9),fill=(214,120,40))
    im=np.array(I);k=(Y>=HZ-30)&(Y<HZ-2);b=((X+Y)%8<1)|((X-Y)%8<1);im[k&b]=(214,226,226);I,d=ID_(im)
    for x in range(0,PW,55):d.rectangle((x,HZ-34,x+2,HZ),fill=(96,116,124))
    d.rectangle((0,HZ-34,PW,HZ-32),fill=(236,242,240))
    for i,x in enumerate(range(0,PW,110)):      # plain boards, no brands
        c=[(250,140,34),(20,110,120),(246,240,226)][i%3];d.rectangle((x,HZ-14,x+108,HZ),fill=c,outline=(24,34,44));[d.polygon([(x+q,HZ-2),(x+q+8,HZ-12),(x+q+13,HZ-12),(x+q+5,HZ-2)],fill=tuple(int(p*.86) for p in c)) for q in range(6,98,22)]
    return np.array(I)
PAN=cache('c_pan.pkl',_pan)
_g=noise(256,1024,1.1,5)*.55+noise(256,1024,5,6)*.45;GP=hx('0c4a3a 126044 1c7a4c 2f9656 50b060 7ac86a a8dc7c d2ec9c');DP=(np.arange(HZ,H)-HZ)/(H-HZ)
def pitch(off,gs=1.,lines=True,side=0.):
    """off = pan of the backdrop in px; ground nearer to us slides faster"""
    im=np.empty((H,W,3),np.uint8);o=int(off)%PW;im[:HZ]=np.take(PAN[:HZ],(np.arange(W)+o)%PW,1);z=.5+1.0*DP;xw=(np.arange(W)[None]-150)*(1/z)[:,None]+off*gs*1.0+side;row=(DP**.7*230).astype(int)
    tx=_g[row[:,None],(xw*1.2).astype(int)%1024];st=(np.floor((xw+60*DP[:,None])/64)%2);v=.50+.12*st+.085*tx-.16*DP[:,None];g=ramp(np.clip(v,0,.99),GP,.85)
    if lines:
        l=np.abs(np.arange(H-HZ)-13)<1.5;g[l]=(238,248,232);k=(np.abs(xw%560-300-120*DP[:,None])<4.2);g[k&(RIM[HZ:]<.9)]=(236,246,230)
    g[:2]=(g[:2]*.5).astype(np.uint8);im[HZ:]=g;return im
def paste(im,d,dx=0,dy=0,al=None,k=None):
    x,y=d['o'];x+=int(dx);y+=int(dy);h,w=d['m'].shape;x0,y0,x1,y1=max(0,x),max(0,y),min(im.shape[1],x+w),min(im.shape[0],y+h)
    if x1<=x0 or y1<=y0:return
    m=d['m'][y0-y:y1-y,x0-x:x1-x]
    if al is not None and al<1:m=m&(TL[y0:y1,x0:x1]<al)
    a=d['im'][y0-y:y1-y,x0-x:x1-x];im[y0:y1,x0:x1][m]=(a if k is None else np.clip(a*np.array(k),0,255).astype(np.uint8))[m]
def shadow(im,x,y,rx,ry,k=.5):
    q=(((X_-x)/rx)**2+((Y_-y)/ry)**2<1)&(RIM<.85);im[q]=(im[q]*k).astype(np.uint8)
# ---- football
_t=(1+5**.5)/2;_IC=np.array([(0,a,b*_t) for a in(-1,1) for b in(-1,1)]+[(a,b*_t,0) for a in(-1,1) for b in(-1,1)]+[(b*_t,0,a) for a in(-1,1) for b in(-1,1)],float);_IC/=np.linalg.norm(_IC,axis=1)[:,None]
def ball(im,x,y,r,rot,ink=(24,34,60)):
    r=float(r);x0,x1,y0,y1=max(0,int(x-r-2)),min(im.shape[1],int(x+r+3)),max(0,int(y-r-2)),min(im.shape[0],int(y+r+3))
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1].astype(float);u,v=(xx-x)/r,(y-yy)/r;q=u*u+v*v;m=q<1;z=np.sqrt(np.clip(1-q,0,1));N=np.stack([u,v,z],-1);a,b=rot,rot*.6+.4;R=np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]])@np.array([[math.cos(b),0,math.sin(b)],[0,1,0],[-math.sin(b),0,math.cos(b)]])
    D=np.sort(N@(R@_IC.T),-1);d1,d2=D[...,-1],D[...,-2];l=np.clip(N@np.array([-.48,.6,.64]),0,1);im_=im[y0:y1,x0:x1];w=ramp(np.clip(.30+.68*l,0,.99),hx('5a6a86 8494ac aebccc d2dce4 eef2f4 ffffff ffffff'),.7);p=np.clip(np.array(ink)*(.6+1.3*l)[...,None],0,255);w=np.where((d1>.925)[...,None],p,w);w=np.where(((d1-d2<.035)&(d1<=.925))[...,None],w*.62,w)
    o=(q<(1+1.6/r)**2);im_[o]=(14,20,34);im_[m]=w[m].astype(np.uint8)
def turf(im,q,x,y,n=20,seed=4):
    if not 0<=q<.8:return
    r=np.random.default_rng(seed)
    for i in range(n):
        a=r.uniform(-2.8,-.35);s=r.uniform(60,190);X,Y=int(x+r.uniform(-40,40)+math.cos(a)*s*q),int(y+math.sin(a)*s*q+300*q*q)
        if 2<X<W-3 and 2<Y<H-3 and Y<y+30:cv2.line(im,(X,Y),(X+2,Y-3),[(150,220,110),(40,130,76),(100,74,46)][i%3],1)
# ---- glass body
GLP=hx('03181c 06282c 0c3c3e 145654 22766e 3c9c8c 74c8ae b8ecd4')
def glass(im,d,k=1.,own=None,tint=None,q=.72):
    """turn a body sprite (cropped d with o) into dark sea-green glass, k = how far"""
    x,y=d['o'] if 'o' in d else(0,0);h,w=d['m'].shape;x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h);s=(slice(y0-y,y1-y),slice(x0-x,x1-x));m=d['m'][s] if own is None else d['own'][s]&d['m'][s];a=d['im'][s];g=(a.astype(float)@np.array([.3,.59,.11]))/255.;b=RIM[y0:y1,x0:x1]
    z=GLP[np.clip(np.floor(g*q*8+b*.8-.5),0,6).astype(int)];e=m&(cv2.erode(m.astype(np.uint8),np.ones((3,3)))==0);z[e]=(150,255,214);t=m&(b<k);im[y0:y1,x0:x1][t]=z[t]
def anat(im,c,sp,al=1.,rib=(1,1,1),so=None,dx=0,dy=0,spk=None):
    """ribs and spleen, sorted by depth"""
    b=RIM<al;s=sp
    if dx or dy:s=dict(im=np.roll(np.roll(sp['im'],dy,0),dx,1),m=np.roll(np.roll(sp['m'],dy,0),dx,1),z=np.roll(np.roll(sp['z'],dy,0),dx,1))
    f=c['m']&~(s['m']&(s['z']>c['z']));q=s['m']&~f;k=c['m']&b;im[k]=(c['im'][k]*np.array(rib)).clip(0,255).astype(np.uint8);k=q&b;a=s['im'][k]
    if spk is not None:a=np.clip(a*(1-spk[1])+np.array(spk[0])*spk[1],0,255).astype(np.uint8)
    im[k]=a;return q&b
def glow(im,x,y,r,col=(255,120,60),a=.9,m=None):
    d=np.hypot(X_-x,Y_-y)/r;k=RIM<np.clip(1-d,0,1)**1.3*a
    if m is not None:k&=m
    im[k]=np.clip(im[k]*.45+np.array(col)*.60,0,255).astype(np.uint8)
BGA=bgd('04141a 082228 0e343a 184c4e 28686a',5,(180,220,140));BGV=bgd('0a0a20 12143a 1c2256 2a3676 405098',8,(170,200,150))
# ---- cells (made once, big and small)
def _cell(R,nr,pal,npal,seed,rough=.05,skirt=0.,nx=0.,ny=0.):
    s=int(R*2*1.35)//2*2+6;yy,xx=np.mgrid[0:s,0:s].astype(float);c=s/2;u,v=(xx-c)/R,(yy-c)/R;a=np.arctan2(v,u);r=np.hypot(u,v);rg_=np.random.default_rng(seed);ph=rg_.uniform(0,6.28,6);e=1+sum(rough*(1/(i+1)**.5)*np.sin((i+2)*a+ph[i]) for i in range(5))+skirt*np.maximum(0,np.sin(a*2+ph[5]))**3;m=r<e;n=noise(s,s,max(1.5,R/14),seed);z=np.sqrt(np.clip(1-(r/e)**2,0,1));l=np.clip((-.5*u/np.maximum(e,.1)-.55*v/np.maximum(e,.1)+.70*z),0,1);b=np.tile(B8+.5,(s//8+1,s//8+1))[:s,:s]
    val=.16+.66*l+.08*n+.22*np.clip((r/e-.86)/.14,0,1)*(l>.3);P=hx(pal);im=P[np.clip(np.floor(np.clip(val,0,.99)*len(P)+b*.8-.3),0,len(P)-1).astype(int)]
    un,vn=(u-nx)/nr,(v-ny)/nr;an=np.arctan2(vn,un);rn=np.hypot(un,vn);en=1+.06*np.sin(3*an+ph[1])+.05*np.sin(5*an+ph[2]);k=rn<en;zn=np.sqrt(np.clip(1-(rn/en)**2,0,1));ln=np.clip(-.45*un-.5*vn+.74*zn,0,1);N_=hx(npal);n2=noise(s,s,max(1.2,R/20),seed+5);vv=.18+.52*ln+.20*n2+.12*(noise(s,s,max(2,R/7),seed+9)>.5);q=N_[np.clip(np.floor(np.clip(vv,0,.99)*len(N_)+b*.8-.3),0,len(N_)-1).astype(int)];im=np.where(k[...,None],q,im);ed=(rn>=en-.02)&(rn<en+1.6/(R*nr));im[ed&m]=N_[0]
    o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o&~m]=(10,8,24);return dict(im=im.astype(np.uint8),m=o)
BP='0a1c4a 123270 1c4e9c 2c70c2 4a96dc 78bcee b0dcfa e4f6ff';BN='1c0e44 2c1a66 44288a 6040aa 8260c4 a88adc ccb6ee';TP='4a2004 7c3c04 b06208 dc8c14 f6b434 ffd468 ffeca4 fffbe0';TN='3a0a2e 5c1444 82225a a83a70 c85e8a e08eac f4c2d2'
def _virus(R):
    s=int(R*2.6)//2*2+4;yy,xx=np.mgrid[0:s,0:s].astype(float);c=s/2;im=np.zeros((s,s,3),np.uint8);o=np.zeros((s,s),np.uint8)
    for i in range(26):a=i*PI2/26;p=(int(round(c+math.cos(a)*R*1.10)),int(round(c+math.sin(a)*R*1.10)));cv2.line(o,(int(c),int(c)),p,1,max(2,int(R/8)));cv2.line(im,(int(c),int(c)),p,(170,226,90),1)
    u,v=(xx-c)/R,(yy-c)/R;r=np.hypot(u,v);k=r<.92;l=np.clip(-.5*u-.55*v+.7*np.sqrt(np.clip(1-r*r,0,1)),0,1);b=np.tile(B8+.5,(s//8+1,s//8+1))[:s,:s];P=hx('0c3a10 1c6018 3a8c1e 68b82c a2dc48 d6f87e f8ffce');im[k]=P[np.clip(np.floor((.2+.7*l)*7+b*.8-.3),0,6).astype(int)][k];o[r<.98]=1
    h=np.max([np.abs(u*math.cos(t)+v*math.sin(t)) for t in(0,PI2/6,PI2/3)],0);k=h<.60;im[k]=(hx('062a2a 0c4a40 127058 22a07a 5ad2a0 b0f4d0')[np.clip(np.floor((.05+.75*l)*6+b*.8),0,5).astype(int)]).astype(np.uint8)[k];e=np.abs(h-.60)<.06;im[e]=(240,255,160);return dict(im=im,m=o>0)
CELLS=cache('c_cells.pkl',lambda:dict(B=_cell(96,.62,BP,BN,3,.03,0,.05,.04),b=_cell(26,.66,BP,BN,4,.03),T=[_cell(40,.60,TP,TN,20+i,.06,.22,(-1)**i*.10,.06) for i in range(5)],t=[_cell(13,.60,TP,TN,40+i,.07,.2,0,0) for i in range(5)],v=_virus(24),w=_virus(9)))
def bl(im,d,x,y,sc=1.,rot=0.,k=None,clip=None):
    h,w=d['m'].shape
    if x<-w*sc or x>im.shape[1]+w*sc or y<-h*sc or y>im.shape[0]+h*sc:return
    if sc==1 and rot==0:
        x0,y0=int(x-w/2),int(y-h/2);a0,b0,a1,b1=max(0,x0),max(0,y0),min(im.shape[1],x0+w),min(im.shape[0],y0+h)
        if a1<=a0 or b1<=b0:return
        m=d['m'][b0-y0:b1-y0,a0-x0:a1-x0];s=d['im'][b0-y0:b1-y0,a0-x0:a1-x0]
        if clip is not None:m=m&clip[b0:b1,a0:a1]
        im[b0:b1,a0:a1][m]=s[m] if k is None else np.clip(s[m]*np.array(k),0,255).astype(np.uint8);return
    put(im,d['im'] if k is None else np.clip(d['im']*np.array(k),0,255).astype(np.uint8),d['m'],x,y,sc,rot)
RBG=ramp(np.clip(.34+.22*noise(H,W,22,31)+.12*noise(H,W,6,2)+.25*np.exp(-((X_-150)**2+(Y_-230)**2)/26000.),0,.99),hx('16041a 2a0826 440e34 661640 8c224c b0385a'),.9)
def rbc(im,x,y,r,a,sq,k=1.,clip=None):
    r2=max(2,r*sq);c=(int(x),int(y));A=int(math.degrees(a))
    for g,col in((1.6,(30,2,14)),(0,(206,34,48)),(-r*.22,(230,62,62)),(-r*.52,(150,14,34))):cv2.ellipse(im,c,(max(1,int(r+g)),max(1,int(r2+g))),A,0,360,tuple(int(q*k) for q in col),-1)
    cv2.ellipse(im,(int(x-r*.3),int(y-r2*.45)),(max(1,int(r*.25)),1),A,0,360,tuple(int(q*k) for q in(255,180,160)),-1)
_R=np.random.default_rng(9).random((80,6))
def blood(im,t,n=26,k=.8,sp=20):
    for i in range(n):
        a,b,c,d,e,f=_R[i];x=(a*400+t*(sp+sp*c))%400-50;y=b*560-20+8*math.sin(t*1.3+d*6);rbc(im,x,y,9+7*c,d*6+t*.6*(e-.5),.55+.4*abs(math.sin(t*.8+f*6)),k*(.45+.35*c))
# ---- operating lamp
def lamp(im,q,x=150,big=1.):
    """dark room, lamp comes down, cone of light"""
    if q<=0:return
    y=int(lp(-70,46,ss(q,0,1)));d=np.abs(X_-x)/(38+(Y_-y)*.36+.01);cone=(Y_>y+8)&(d<1);im[:]=np.where(cone[...,None],np.clip(im*(1-.12*q)+np.array([26,34,28])*q,0,255),im*(1-.74*q)+np.array([2,16,20])*.74*q).astype(np.uint8);k=cone&(RIM<.16*(1-d));im[k]=np.clip(im[k]*.5+np.array([255,255,230])*.5,0,255)
    I,dr=ID_(im);dr.rectangle((x-4,-90,x+4,y-10),fill=(120,140,150),outline=(10,18,26));dr.ellipse((x-74,y-20,x+74,y+18),fill=(34,50,60),outline=(8,14,22),width=2);dr.ellipse((x-68,y-14,x+68,y+18),fill=(200,214,216),outline=(8,14,22));
    for a,b in((-46,3),(-23,-5),(0,5),(23,-5),(46,3),(-23,10),(23,10)):dr.ellipse((x+a-10,y+b-5,x+a+10,y+b+5),fill=(255,255,236),outline=(150,170,170));dr.ellipse((x+a-5,y+b-2,x+a+5,y+b+2),fill=(255,255,255))
    im[:]=np.array(I)
# ---- scoreboard
SX,SY=20,66
def board(v,t,t0,thr,spl,win=0.,today=None,tq=0.,y0=SY):
    """days run left to right from the first visit. thr/spl 0..1 = how much of each row has lit"""
    u=ss(t,t0,t0+.28);y=int(lp(-300,y0,u));w,h=234,214;x=SX-2
    I,d=ID_(v)
    for a in(x+26,x+w-32):d.rectangle((a,y+h-4,a+8,y+h+150),fill=(92,104,112),outline=(12,20,26))
    d.rectangle((x+5,y+6,x+w+5,y+h+6),fill=(6,16,20));d.rectangle((x-3,y-3,x+w+3,y+h+3),fill=(226,232,230),outline=(12,20,26));d.rectangle((x,y,x+w,y+h),fill=(10,34,36));d.rectangle((x,y,x+w,y+26),fill=(250,140,34))
    v[:]=np.array(I);txt(v,(x+w//2,y+14),'DAYS SINCE DOCTOR',VT(32),(24,16,12),'mm');N=24;bx=x+9;bw=9;dx=lambda k:bx+k*bw+bw//2
    if win>0:
        a,b=dx(10)-5,dx(21)+5;yy0,yy1=y+36,y+h-8;xx=int(lp(a,b,win));k=np.zeros(v.shape[:2],bool);k[max(0,yy0):yy1,a:xx]=True;k&=(BM[:VH,:VW]<.42);v[k]=np.clip(v[k]*.4+np.array([230,40,60])*.6,0,255);cv2.rectangle(v,(a,yy0),(xx,yy1),(255,96,104),1)
    for r,(nm,yy,fr) in enumerate((('THROAT',y+42,thr),('SPLEEN',y+118,spl))):
        txt(v,(x+9,yy+8),nm,VT(32),(236,246,236),'lm',(10,30,30))
        for k in range(N):
            cx,cy=dx(k),yy+36;on=fr*N>k;q=cl((k-3)/5.);g=(255,70,78) if r==1 or q<.35 else (255,190,60) if q<.85 else (70,236,140)
            if r==1 and win>0 and 10<=k<=21 and int(t*4+k*.0)%2:g=(255,140,130)
            c=g if on else (28,60,60);cv2.rectangle(v,(cx-3,cy-13),(cx+3,cy+13),(4,16,18),-1);cv2.rectangle(v,(cx-2,cy-12),(cx+2,cy+12),c,-1)
            if on:v[cy-11:cy-7,cx-2:cx]=(255,250,230)
    if win>.05:
        txt(v,(dx(10)+1,y+h-20),'10',VT(32),(255,240,230),'mm',(60,6,16))
        if win>.9:txt(v,(dx(21)-1,y+h-20),'21',VT(32),(255,240,230),'mm',(60,6,16));cv2.line(v,(dx(10)+16,y+h-20),(dx(21)-17,y+h-20),(255,150,140),2)
    return x,y,w,h,dx
# ---- changing room locker
def _room():
    im=ramp(np.clip(.56+.05*noise(H,W,3,2)+.10*(1-Y_/H),0,.99),hx('0c2e38 14464e 1e6066 2e7c80 48999a 74b8b4'),.8);k=(X_%34<1.2)|((Y_+17*(np.floor(X_/34)%2))%34<1.2);im[k&(Y_<430)]=(16,64,70);k=Y_>=430;im[k]=ramp(np.clip(.4+.06*noise(H,W,3,8)-.2*(Y_-430)/90,0,.99),hx('1a1e2a 2a3242 3c485c 566478'),.8)[k];I,d=ID_(im)
    for x in(-52,268):locker_(d,x,30,80,400)
    d.rectangle((62,28,240,432),fill=(26,48,66),outline=(8,14,24),width=3);d.rectangle((70,36,232,424),fill=(14,28,42));d.rectangle((70,36,232,44),fill=(8,16,26));d.rectangle((70,36,78,424),fill=(9,20,32));d.rectangle((72,330,230,338),fill=(70,104,128),outline=(6,12,20));d.rectangle((72,120,230,126),fill=(70,104,128),outline=(6,12,20))
    for x in(100,150,200):d.line((x,126,x,136),fill=(150,170,184),width=2);d.arc((x-5,132,x+5,144),0,180,fill=(170,190,200),width=2)
    return np.array(I)
def locker_(d,x,y,w,h):
    d.rectangle((x,y,x+w,y+h),fill=(238,138,44),outline=(10,14,24),width=2);d.line((x+3,y+3,x+w-3,y+3),fill=(255,196,110));d.line((x+3,y+3,x+3,y+h-3),fill=(255,186,96));d.line((x+w-3,y+3,x+w-3,y+h-3),fill=(170,82,18),width=2)
    for i in range(5):d.rectangle((x+w*.25,y+20+i*9,x+w*.75,y+23+i*9),fill=(140,64,14))
    d.rectangle((x+w-15,y+h*.50,x+w-9,y+h*.50+24),fill=(214,222,226),outline=(20,24,34))
ROOM=cache('c_room.pkl',_room)
def door(im,k):
    """k 0 open (edge on) .. 1 shut"""
    if k<=.03:x1=80
    else:x1=int(lp(72,234,k))
    I,d=ID_(im);sh=.62+.38*k;y0,y1=36,424;s=int(16*(1-k));P=[(70,y0),(x1,y0-s),(x1,y1+s),(70,y1)];C=lambda c:tuple(int(q*sh) for q in c);d.polygon(P,fill=C((244,146,50)),outline=(10,14,24));w=x1-70
    if w>26:
        d.line((72,y0+4,x1-3,y0+4-s),fill=C((255,206,124)),width=2);d.line((x1-3,y0-s+4,x1-3,y1+s-4),fill=C((160,76,18)),width=3)
        for yy in(60,374):
            for i in range(4):d.rectangle((70+w*.28,yy+i*9,70+w*.72,yy+3+i*9),fill=C((146,68,16)))
        d.rectangle((70+w*.86,238,70+w*.93,270),fill=C((220,228,232)),outline=(20,24,34))
    im[:]=np.array(I)
def padlock(im,x,y,q):
    I,d=ID_(im);u=int(8*(1-ss(q,.0,.10)));d.arc((x-10,y-20-u,x+10,y+6-u),180,360,fill=(16,20,30),width=8);d.arc((x-9,y-19-u,x+9,y+5-u),180,360,fill=(214,224,230),width=4);d.rounded_rectangle((x-16,y-6,x+16,y+22),4,fill=(250,206,66),outline=(16,20,30),width=2);d.rectangle((x-13,y-3,x-9,y+19),fill=(255,240,160));d.ellipse((x-4,y+3,x+4,y+11),fill=(40,28,10));d.rectangle((x-1,y+8,x+1,y+16),fill=(40,28,10));im[:]=np.array(I)
def _page(v,x,y,w,h,flip=1.,a='AT LEAST',b='1',c='MONTH'):
    v[y+5:y+h+5,x+5:x+w+5]=(v[y+5:y+h+5,x+5:x+w+5]*.4).astype(np.uint8);v[y-2:y+h+2,x-2:x+w+2]=(18,16,24);v[y:y+h,x:x+w]=CREAM[40:40+h,x:x+w];v[y:y+26,x:x+w]=(214,48,58);txt(v,(x+w//2,y+13),a,VT(32),(255,248,236),'mm')
    for i in(18,w-18):v[y-7:y+6,x+i-2:x+i+2]=(190,200,210)
    I=Image.new('L',(40,48));ImageDraw.Draw(I).text((20,24),b,font=VT(48),fill=255,anchor='mm');q=np.kron(np.array(I)>90,np.ones((2,2)))>0;hh,ww=q.shape;x0,y0=x+w//2-ww//2,y+30;s=v[y0:y0+hh,x0:x0+ww];s[q[:s.shape[0],:s.shape[1]]]=(22,18,30);txt(v,(x+w//2,y+h-16),c,VT(32),(22,18,30),'mm')
    if flip<1:k=int((h-26)*(1-flip));v[y+26:y+26+k,x:x+w]=(222,214,194);v[y+26+k:y+29+k,x:x+w]=(110,100,104)
def page(v,x,y,w,h,flip=1.):
    b=np.zeros((VH+400,VW,3),np.uint8);b[200:200+VH]=v;_page(b,x,y+200,w,h,flip);v[:]=b[200:200+VH]
# ---- fever thermometer
def thermo(im,x,y,rot,ok):
    a=np.zeros((90,300,3),np.uint8);a[:]=(1,2,3);I,d=ID_(a);d.rounded_rectangle((60,14,286,76),18,fill=(16,24,40));d.rounded_rectangle((63,17,283,73),16,fill=(240,246,248));d.rounded_rectangle((66,19,280,34),10,fill=(255,255,255));d.polygon([(66,24),(24,38),(24,52),(66,66)],fill=(16,24,40));d.polygon([(66,28),(24,41),(24,49),(66,62)],fill=(206,218,224));d.rounded_rectangle((4,38,30,52),6,fill=(16,24,40));d.rounded_rectangle((6,40,30,50),5,fill=(196,204,210));d.rectangle((92,26,206,64),fill=(16,24,40));d.rectangle((95,29,203,61),fill=(150,226,176) if ok else (110,140,130));d.ellipse((222,28,260,64),fill=(16,24,40));d.ellipse((225,31,257,61),fill=(250,140,34));d.ellipse((230,34,244,44),fill=(255,206,130));a=np.array(I)
    if ok:txt(a,(149,46),'NO FEVER',VT(32),(10,54,36),'mm')
    m=(a!=(1,2,3)).any(-1);put(im,a,m,x,y,.88,rot)
# ---- side of the pitch
def bench(im,y=404,x0=20,x1=290,back=True):
    I,d=ID_(im);ol=(12,24,34)
    if back:
        for i in range(2):d.rectangle((x0,y-74+i*22,x1,y-58+i*22),fill=(24,120,128),outline=ol);d.line((x0+1,y-73+i*22,x1-1,y-73+i*22),fill=(110,210,206))
        for x in(x0+14,(x0+x1)//2,x1-18):d.rectangle((x,y-78,x+5,y+2),fill=(200,210,214),outline=ol)
    d.polygon([(x0+4,y-10),(x1-4,y-10),(x1+4,y+6),(x0-4,y+6)],fill=(34,146,150),outline=ol);d.line((x0+2,y-2,x1-2,y-2),fill=(120,220,212));d.rectangle((x0-4,y+6,x1+4,y+12),fill=(14,82,92),outline=ol)
    for x in(x0+10,x1-16):d.rectangle((x,y+12,x+6,y+46),fill=(188,200,206),outline=ol)
    im[:]=np.array(I)
sys.path.insert(0,'/home/claude/px/vid/heatstroke')
def _amb():
    import importlib.util,re as _r;s=open('/home/claude/px/vid/heatstroke/scen.py').read();a=s.index('def ambulance');b=s.index('def ',a+5);g=dict(np=np,ID_=ID_,math=math,Image=Image,ImageDraw=ImageDraw);exec(s[a:b],g);return g['ambulance']()
AMB=cache('c_amb.pkl',_amb)
if __name__=='__main__':
    a=pitch(120);ball(a,150,100,24,.5);bench(a);b=pitch(620);q=RBG.copy();blood(q,.3);bl(q,CELLS['B'],150,220);bl(q,CELLS['v'],166,226);[bl(q,CELLS['T'][i],50+50*i,420) for i in range(5)];[bl(q,CELLS['t'][i],50+40*i,60) for i in range(5)]
    r=ROOM.copy();r2=ROOM.copy();door(r2,1.);padlock(r2,214,250,1);v=a[:480,:270].copy();board(v,5,0,1,1,1);l=a.copy();lamp(l,1);th=b.copy();thermo(th,150,200,-14,True);v2=r2[:480,:270].copy();page(v2,90,130,120,130);P=np.zeros((520,270,3),np.uint8);P[:480]=v;P2=P.copy();P2[:480]=v2
    cv2.imwrite(HERE+'t/s.png',np.concatenate([a,q,r,P,P2,l,th],1)[...,::-1])
