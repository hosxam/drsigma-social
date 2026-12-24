from kit import *
import art
_b=kit_b=__import__('kit')._b
D_='/home/claude/px/vid/leakyladder/';LD=lambda n:pickle.load(open(D_+'a/'+n+'.pkl','rb'))
DM=np.tile(B8+.5,(66,38))[:H,:W];S_=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
N1=noise(H,W,2.0,21);N2=noise(H,W,7,22);N3=noise(H,W,20,23);NV=noise(H,W,1.2,5,8);NH=noise(H,W,1.,6,14)
def glow(im,x,y,r,c,a,mask=None):
    h,w=im.shape[:2];x0,x1,y0,y1=int(max(0,x-r)),int(min(w,x+r+1)),int(max(0,y-r)),int(min(h,y+r+1))
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/r;k=np.clip(1-d,0,1)*a>B8[yy%8,xx%8]*.9+.45
    if mask is not None:k&=mask[y0:y1,x0:x1]
    s=im[y0:y1,x0:x1];s[k]=np.clip(s[k]*.45+np.array(c)*.6,0,255).astype(np.uint8)
def paste(im,d,x,y,m=None,al=1.):
    m=d['m'] if m is None else m;h,w=m.shape;x,y=int(round(x)),int(round(y));a,b,c,e=max(0,x),max(0,y),min(im.shape[1],x+w),min(im.shape[0],y+h)
    if c<=a or e<=b:return
    m=m[b-y:e-y,a-x:c-x]
    if al<1:m=m&(DM[b:e,a:c]<al)
    im[b:e,a:c][m]=d['im'][b-y:e-y,a-x:c-x][m]
def shadow(im,cx,cy,rx,ry,a=.5):
    k=(np.hypot((X_-cx)/rx,(Y_-cy)/ry)<1)&(DM<a+.2);im[k]=(im[k]*.5).astype(np.uint8)
def checker(im,y0,hor,cx=150,s=1.,A='f2e6c8',B='8a2c34'):
    k=Y_>=y0;u=np.maximum(Y_-hor,1);a=np.floor((X_-cx)/u*2.4*s+50);b=np.floor(900*s/u+.3);q=((a+b)%2>0);v=.60+.10*S_(Y_,y0,H)+.05*N1+.05*N2;fa=(X_-cx)/u*2.4*s%1
    f1=ramp(np.clip(v,0,.99),hx('6a5a50 9a8670 c8b494 e6d6b4 f8eed4 fffcf0'),.9);f2=ramp(np.clip(v-.08,0,.99),hx('2a0a18 4c1424 742430 983a3e b85a52 d88a78'),.9);im[k]=np.where(q[...,None],f1,f2)[k]
    e=k&((np.abs(fa-.0)<.02*1)|(fa>.985));im[e]=(im[e]*.6).astype(np.uint8);return im
def pole(im,x,y0,y1,t,r=15):
    im[y0-12:y1+12,x-r-2:x+r+3]=(20,14,24);q=slice(y0,y1),slice(x-r,x+r+1);xx=X_[q]-x;yy=Y_[q];z=np.sqrt(np.clip(1-(xx/(r+.5))**2,0,1));w=((yy+np.arcsin(np.clip(xx/(r+.5),-1,1))*22-t*34)/54)%1;b=.30+.62*z-.22*(xx/r)-.05*(xx>r*.6);c=np.zeros(xx.shape+(3,),np.uint8)
    for a,bb,p in((0,.34,'5a0a18 9c1a28 d83a3c f47a68 ffc4b0'),(.34,.5,'6a6a80 a8acbe d8dce6 f6f8fa ffffff'),(.5,.84,'0a1a4a 1a348a 3460c0 6a98e0 b8d4f8'),(.84,1.01,'6a6a80 a8acbe d8dce6 f6f8fa ffffff')):
        p=hx(p);k=(w>=a)&(w<bb);c[k]=p[np.clip(np.floor(np.clip(b,0,.99)*len(p)+(DM[q]-.5)*.8),0,len(p)-1).astype(int)][k]
    im[q]=c
    for y in(y0-12,y1):
        g=slice(y,y+12),slice(x-r-3,x+r+4);v=.35+.6*np.sqrt(np.clip(1-((X_[g]-x+4)/(r+6))**2,0,1))-.2*((X_[g]-x)/r);im[g]=ramp(np.clip(v,0,.99),hx('3a2008 7a4a12 b8802a e4b850 fbe49a fffbe0'),.7);im[y,x-r-3:x+r+4]=(20,14,24);im[y+11,x-r-3:x+r+4]=(20,14,24)
def tiles(im,y0,y1,w=34,h=22,pal='1c4a48 2e6a64 4a8e84 70b0a2 9ccebe c6e6d8 ecfaf0',hi=.0):
    k=(Y_>=y0)&(Y_<y1);r=np.floor((Y_-y0)/h);xx=X_+(r%2)*w/2;fx,fy=(xx%w)/w,((Y_-y0)%h)/h;rr=np.random.default_rng(3).uniform(-.05,.05,(64,64))[r.astype(int)%64,np.floor(xx/w).astype(int)%64]
    v=.62+rr-.0010*(X_-60)+.03*N1+.10*((fy<.12)|(fx<.07))-.16*((fy>.88)|(fx>.94))+hi;im[k]=ramp(np.clip(v,0,.99),hx(pal),.8)[k];g=k&((fy>.955)|(fx>.97));im[g]=(30,66,64)
FY=338
def floorshop():
    """the shop at shoe level"""
    im=np.zeros((H,W,3),np.uint8);im[:]=ramp(np.clip(.60+.05*N3+.02*N1-.10*S_(X_,140,320)+.14*np.exp(-((X_-70)**2+(Y_-60)**2)/14000),0,.99),hx('6a3a10 9a5e1c c4862e e2ac4c f4cc78 fde8b0'),.9)
    tiles(im,120,FY-20);im[112:120]=(250,240,214);im[118:121]=(70,36,24);im[FY-22:FY]=ramp(np.clip(.55+.05*NV[FY-22:FY]-.02*(Y_[FY-22:FY]-FY+22),0,.99),hx('180810 34141c 58242a 7c3a38 a05a50'),.8);im[FY-22]=(200,130,110)
    checker(im,FY,250,130,1.0)
    # foot of the chair, far left
    q=(Y_>40)&(Y_<FY+34)&(np.abs(X_-20)<13);v=.35+.6*np.sqrt(np.clip(1-((X_-15)/16)**2,0,1))-.015*(X_-20);im[q]=ramp(np.clip(v,0,.99),hx('141a28 34405a 667894 a2b2c6 dce6ee ffffff'),.7)[q];q=np.hypot((X_-20)/62,(Y_-FY-36)/13)<1;im[q]=ramp(np.clip(.75-.006*(X_+20)+.2*np.sin(X_*.09),0,.99),hx('141a28 34405a 667894 a2b2c6 dce6ee ffffff'),.7)[q];q=(np.hypot((X_-20)/62,(Y_-FY-41)/13)<1)&(np.hypot((X_-20)/62,(Y_-FY-36)/13)>=1);im[q]=(40,48,68)
    r=np.random.default_rng(5)           # cut hair on the tiles
    for i in range(60):
        x,y=r.uniform(0,W),r.uniform(FY+14,515);a=r.uniform(0,6.3);l=r.uniform(3,8)*(y-250)/200;p=bez([(x,y),(x+l*math.cos(a),y+l*.4*math.sin(a)-2),(x+l*1.6*math.cos(a+.7),y+l*.5*math.sin(a+.7))],6).astype(np.int32);cv2.polylines(im,[p],False,[(40,24,24),(84,54,44),(150,146,150)][i%3],1)
    return im
def clock(im,x,y,h,R=33):
    cv2.circle(im,(x+3,y+5),R+3,(90,50,24),-1);cv2.circle(im,(x,y),R+3,(26,18,28),-1);cv2.circle(im,(x,y),R+1,(200,60,60),-1);cv2.circle(im,(x,y),R-3,(26,18,28),-1);cv2.circle(im,(x,y),R-4,(252,246,226),-1)
    for i in range(12):a=i*math.pi/6;r0=R-(11 if i%3==0 else 8);cv2.line(im,(int(x+r0*math.sin(a)),int(y-r0*math.cos(a))),(int(x+(R-6)*math.sin(a)),int(y-(R-6)*math.cos(a))),(60,50,60),2 if i%3==0 else 1)
    for a,L,w,c in((h/12*2*math.pi,R*.44,4,(30,22,36)),(h*2*math.pi,R*.68,2,(30,22,36))):cv2.line(im,(x,y),(int(round(x+L*math.sin(a))),int(round(y-L*math.cos(a)))),c,w)
    cv2.circle(im,(x,y),3,(206,40,48),-1)
GY=452
def bigshop():
    im=np.zeros((H,W,3),np.uint8);im[:]=ramp(np.clip(.60+.05*N3+.02*N1-.12*S_(X_,140,320)+.12*np.exp(-((X_-90)**2+(Y_-90)**2)/18000),0,.99),hx('6a3a10 9a5e1c c4862e e2ac4c f4cc78 fde8b0'),.9);tiles(im,250,404,30,20);im[242:250]=(250,240,214);im[248:251]=(70,36,24)
    im[404:420]=ramp(np.clip(.55+.05*NV[404:420],0,.99),hx('180810 34141c 58242a 7c3a38 a05a50'),.8);im[404]=(200,130,110)
    # mirror with bulbs
    x0,x1,y0,y1=14,150,58,232;im[y0-9:y1+9,x0-9:x1+9]=(30,16,20);im[y0-7:y1+7,x0-7:x1+7]=ramp(np.clip(.6+.06*NH[y0-7:y1+7,x0-7:x1+7]-.001*(Y_[y0-7:y1+7,x0-7:x1+7]-60),0,.99),hx('4a1c18 7a3626 a85a38 d08a5a f0c090'),.8);q=slice(y0,y1),slice(x0,x1);v=.42+.22*(((X_[q]+Y_[q]*.7)%150)/150<.34)+.10*(1-(Y_[q]-y0)/170)+.03*N2[q];im[q]=ramp(np.clip(v,0,.99),hx('2c5260 47788a 72a4b0 a4ccd0 d6eeec ffffff'),.8);im[y0-1]=im[y1]=(30,16,20)
    for y in range(y0+4,y1,28):
        for x in(x0-4,x1+3):glow(im,x,y,15,(255,238,176),1.3);cv2.circle(im,(x,y),5,(70,34,20),-1);cv2.circle(im,(x,y),4,(255,244,196),-1);im[y-2:y,x-2:x]=(255,255,255)
    # shelf and bottles
    im[214:220,176:296]=(250,236,206);im[219:222,176:296]=(80,40,24)
    for x,w,h,c in((182,14,40,'0c3a5c 1c6a9c 48a4d0 a0dcf0'),(201,12,30,'5a1020 a02838 d8605c f8b4a0'),(218,16,46,'0a4030 1c7a5c 4cb48c b0ecd0'),(240,11,28,'6a4a0c b0842a e8c25c fff0b4'),(256,15,38,'341458 6a349c a470d0 dcc0f4'),(276,13,32,'5a1020 a02838 d8605c f8b4a0')):
        q=slice(214-h,214),slice(x,x+w);v=.9-.75*np.abs((X_[q]-x-w*.35)/w);im[q]=ramp(np.clip(v,0,.99),hx(c),.8);im[214-h-7:214-h,x+w//2-3:x+w//2+3]=(230,234,240);im[214-h-8,x+w//2-3:x+w//2+3]=(30,20,30);cv2.rectangle(im,(x-1,214-h-1),(x+w,214),(30,16,26),1);im[214-h//2:214-h//2+6,x+2:x+w-2]=(250,246,232)
    checker(im,420,330,150,.8);return im
STRIP=None
def shopstrip():
    a=np.concatenate([BIG,BIG[:,::-1]],1);return a
BIG=bigshop();FLO=floorshop();STRIP=shopstrip()
CLIN=None
def clinic():
    im=ramp(np.clip(.62+.05*N3+.02*N1-.12*S_(X_,150,320)+.14*np.exp(-((X_-60)**2+(Y_-90)**2)/15000),0,.99),hx('2a2c58 444a80 6a74aa 98a4cc c4cee6 e8eef8'),.9);im[:]=im
    im[300:304]=(236,240,250);im[304:307]=(50,54,96);k=Y_>=307;im[k]=ramp(np.clip(.5+.04*N1+.05*N3,0,.99),hx('24264c 3a3f70 5a6498 8490be b0bcdc'),.9)[k]
    # lamp
    for y in range(0,64):im[y,226:230]=(40,44,80)
    cv2.ellipse(im,(228,70),(40,18),0,180,360,(30,32,60),-1);cv2.ellipse(im,(228,70),(38,16),0,180,360,(250,190,90),-1);im[70:74,188:268]=(255,246,206);glow(im,228,84,90,(255,240,200),.9)
    # padded stool
    k=(Y_>=446)&(Y_<486)&(X_>34)&(X_<288);v=.78-.012*(Y_-446)+.05*N2+.03*N1;im[k]=ramp(np.clip(v,0,.99),hx('2a0a18 5a1c2c 8c3440 b85858 dc8a7c f8c8b4'),.9)[k];im[444:447,36:286]=(255,226,208);im[486:489,34:288]=(24,10,20);k=(Y_>=489);im[k&(np.abs(X_-160)>104)&(np.abs(X_-160)<116)]=(200,210,226);return im
CLIN=clinic()
def ink(glo=(150,280,170),pal='07040f 100a20 1c1436 2c2250 40346e'):
    im=bgd(pal,4,glo);r=np.random.default_rng(3)
    for i in range(120):x,y=r.integers(0,W),r.integers(0,H);im[y,x]=(112,96,160)
    return im
INK=ink()
def glass(im,sm,nz,b=None,tint=(150,140,232),lite=(226,216,255)):
    k=sm&(DM<.62);im[k]=np.clip(im[k]*.70+np.array([26,18,54]),0,255).astype(np.uint8)
    if b is not None:im[b['m']]=b['im'][b['m']]
    f=np.clip(1-nz.astype(float),0,1)**1.3;lv=np.round((f*1.25+(DM-.5)*.25)*5)/5;k=sm&(lv>.2);im[k]=np.clip(im[k]*(1-.6*lv[k][:,None])+np.array(tint)*lv[k][:,None]*.95,0,255).astype(np.uint8);e=(cv2.dilate(sm.astype(np.uint8),np.ones((3,3)))>0)&~sm;im[e]=lite;return im
def leg(im,d,br=1.,ul=1.,dress=0.,x=0,y=0):
    """skin sprite + brown stain (br 0..1.3) + patch (ul radius factor) + white dressing (0..1 dropped in)"""
    a=d['im'].copy();b=d['br'].astype(float)/255*br;q=b+(DM-.5)*.42
    k=q>.40;a[k]=(a[k]*np.array([.74,.62,.60])).astype(np.uint8);k=q>.72;a[k]=(a[k]*np.array([.76,.70,.74])).astype(np.uint8)
    if ul>0:
        u=d['ul'].astype(float)/(ul*.70);lum=(a.astype(float)@[.3,.59,.11]/255)
        k=u<1.24;a[k]=(112,58,58);k=u<1.06;a[k]=(196,126,112);k=u<.94;p=hx('e2aa98 eebca8 f6cdb8 fbdecb ffecdc');v=.62-.25*u+.16*N1+.1*(DM-.5);a[k]=p[np.clip((v*5).astype(int),0,4)][k].astype(np.uint8);k=(u<.94)&(u>.72)&(Y_*.8+X_*.5<np.median((Y_*.8+X_*.5)[u<1]) if (u<1).any() else False);a[k]=(214,150,134)
    if dress>0:
        r=d['dr'];k=r<dress;v=.80+.07*np.sin(X_*1.5)*np.sin(Y_*1.5)+.05*N2;a[k]=ramp(np.clip(v,0,.99),hx('8890a8 b4bcd0 dce2ec f6f8fc ffffff'),.7)[k];k=k&(r>dress*.90);a[k]=(170,178,200);k=(r>=dress)&(r<dress*1.06);a[k]=(70,40,44)
    paste(im,dict(im=a,m=d['m']),x,y)
# ------------------------------------------------------------------ the ladder : one long vein between calf muscles
SP=190;TH_=SP*9;CX=150;HW0=62
def _tall():
    s=np.arange(TH_)[:,None]*1.;o=[]
    for sd in(0,1):
        d=np.arange(190)[None]*1.+0*s;S=s+0*d;nn=lambda sc,seed:noise(TH_,190,sc,seed+sd*40)
        n,n3=nn(2,1),nn(7,2);im=np.zeros((TH_,190,3),np.uint8)
        # muscle of the calf: long bundles
        u=d-26+7*np.sin(S/83.+sd*2)+4*np.sin(S/31.);bn=np.floor(u/21);f=(u/21)%1;v=.20+.55*np.sin(np.pi*f)**.8+.05*n+.06*np.sin(S*.52+bn*2.2+1.6*n3)-.10*(f>.74);m=ramp2(v,'1a0408 3a0a14 641620 90282c b8443e d87058 eca48a',S,d);im[:]=m;im[f<.06]=(22,4,12);k=(np.sin(S/23.+bn*2.4)>.95)&(f>.68)&(f<.88);im[k]=(80,28,92)
        # outer coat, thin muscle coat, lining
        k=(d>17)&(d<=27);v=.55+.28*np.sin(d*.9+2.2*np.sin(S*.045+sd)+n3)+.05*n;im[k]=ramp2(v,'2a2450 463e7c 6a62a8 968fcc c4bfe8 eeeafc',S,d)[k]
        k=(d>7)&(d<=17);v=.46+.22*np.sin(d*1.25+1.6*np.sin(S*.055)+n3)+.07*n;im[k]=ramp2(v,'18143e 2c2866 484694 6c6cc0 9a9ce0 ccd0f8',S,d)[k]
        k=d<=7;p=(S/26+sd*.5)%1;v=.60+.22*np.cos((p-.5)*6.28)+.04*n-.05*(d-2);im[k]=ramp2(v,'5a2a5c 90507e c07c98 e6b0b8 fadcd6 fff4ec',S,d)[k];nu=(np.abs(p-.5)<.17)&(np.abs(d-4)<1.7);im[nu]=(86,44,120);im[d<1.4]=(255,232,226);im[(np.abs(d-7)<.6)|(np.abs(d-17)<.6)|(np.abs(d-27)<.9)]=(20,10,36);o.append(im)
    return o
def ramp2(v,p,S,d):
    p=hx(p);b=B8[S.astype(int)%8,d.astype(int)%8];return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+b*.8),0,len(p)-1).astype(int)].astype(np.uint8)
TL,TR=_tall();LUMP=hx('0c0416 1a0826 2c0f38 42184a 5a245c')
VY=[SP*k+150 for k in range(9)]                       # height where each pair of doors is fixed
RCB=[]
for s in RB[0]:q=s.copy();g=q[...,:3].astype(float);q[...,:3]=np.clip(g*[.66,.46,.95]+[10,0,40],0,255);RCB.append(q)
_r=np.random.default_rng(3);VC=[(_r.uniform(-1,1),k+_r.uniform(0,1),_r.integers(8),_r.uniform(0,6.3)) for k in range(9) for _ in range(27)]
def leafpts(yv,sd,op,hw):
    x0=CX+sd*(hw(yv)+1);w=hw(yv);return bez([(x0,yv),(x0-sd*lp(w*.55,w*.10,op),yv+lp(6,0,op)),(x0-sd*lp(w*.97,w*.26,op),yv-lp(26,44,op)),(x0-sd*lp(w*1.0,w*.24,op),yv-lp(78,92,op))],22)
def thick(im,P,w0,w1,cols=((2.0,(26,6,30)),(0,(150,84,120)),(-1.7,(222,164,176)),(-3.3,(255,236,226)))):
    n=len(P);q=np.round(P).astype(int)
    for o,c in cols:
        for i in range(n-1):
            w=lp(w0,w1,i/(n-1))+o
            if w>.5:cv2.line(im,tuple(q[i].tolist()),tuple(q[i+1].tolist()),c,max(1,int(round(w))))
def brokenleaf(im,yv,sd,hw,t,k,amt=1.):
    """scarred stub: short, thick, curled back to the wall, with torn threads"""
    fl=3*math.sin(t*5+k*1.7+sd);x0=CX+sd*(hw(yv)+1);L=(1.,.8,1.12,.9)[(k*2+(sd>0))%4];P=bez([(x0,yv-6),(x0-sd*14*L,yv-26*L),(x0-sd*(31*L),yv-14),(x0-sd*(33*L+fl),yv+13*L)],14)
    cv2.ellipse(im,(int(x0+sd*2),int(yv-6)),(8,17),0,0,360,(26,6,30),-1);cv2.ellipse(im,(int(x0+sd*2),int(yv-6)),(6,15),0,0,360,(170,150,172),-1);cv2.ellipse(im,(int(x0),int(yv-10)),(2,8),0,0,360,(228,214,222),-1)
    for j in range(4):
        a=P[-1-j];e=(a[0]+sd*(7*j-9)+fl*1.5,a[1]+(15-2*j)+3*math.sin(t*7+j));p=bez([tuple(a),(a[0]+sd*(2*j-3),a[1]+7),e],7).astype(np.int32);cv2.polylines(im,[p],False,(26,6,30),4);cv2.polylines(im,[p],False,(240,206,206),2)
    thick(im,P,11,6)
CLT=hx('16040e 300816 520e20 78182a a02a34 c44c48 e4887a')
def ladder(t,Y0,travel=0.,sq=0.,op=0.,broken=0.,clot=0.,wrapk=0.,hold=0.,dens=1.,narrow=1.,red=False):
    """one picture of the long vein. Y0 world row at the top of the canvas; travel px climbed so far; sq calf squeeze; op doors open 1 / shut 0"""
    yw=np.arange(H)+Y0;vy=np.array(VY)
    def hw(y):y=np.asarray(y,float);b=np.exp(-((y[...,None]-vy+34)/30.)**2).sum(-1);return HW0*narrow*(1-.34*sq)*(1+.13*b*(1-.5*broken))+2.2*np.sin(y/41.)
    h_=hw(yw)[:,None];xx=np.arange(W)[None]-CX-0.;a=np.abs(xx);d=a-h_;y=np.clip(np.arange(H)+int(Y0),0,TH_-1)[:,None];di=np.clip((d*(1-.10*sq)),0,189).astype(int);im=np.where((xx<0)[...,None],TL[y,di],TR[y,di])
    if sq>.02:im=np.where((d>27)[...,None],np.clip(im*(1+.30*sq),0,255),im).astype(np.uint8)
    k=d<=0;v=np.clip(.66-.52*(a/h_)**2+.12*np.cos((xx+18)/36.)+.05*N2,0,.99);lum=LUMP[np.clip(np.floor(v*5+(DM-.5)*.9),0,4).astype(int)];im[k]=lum[k]
    on=[i for i,q in enumerate(VY) if -40<q-Y0<H+100];TT=SP*9
    for i,(u,y0,kk,ph) in enumerate(VC):
        if (i*7)%27>=27*dens:continue
        wy=(y0*SP-travel)%TT;y=wy-Y0
        if not -14<y<H+14:continue
        hv=float(hw(wy));f=min(((q-wy) for q in VY if q-wy>=-6),default=200)       # distance above the next lower door hinge
        if broken<.5 and -6<=f<96:                    # doors: keep clear of the flaps
            wd=lp(max(.0,1-max(0,f)/80.),1.,0)            # width under shut flaps at this height
            if op<.45:u_=(u*.0+math.copysign(max(abs(u)*.35+wd*0,0),u)) if False else u;x=CX+u_*(hv-11);lim=(hv)*(1-min(1,max(0,f)/74.))            # shut: blood under the flaps sits in the middle cone, blood above in the cups
            else:x=CX+u*(hv*.62-6);lim=None
            if lim is not None and abs(abs(x-CX)-lim)<10:x=CX+math.copysign(max(0,lim-11) if abs(x-CX)<lim else lim+11,u)
            if abs(x-CX)>hv-7:continue
        else:x=CX+u*(hv-11)
        M.spr(im,(RB[0] if red else RCB)[int(kk+t*1.3+ph)%8],x+1.5*math.sin(t*1.7+ph),y+1.4*math.sin(t*2.3+ph))
    for i in on:
        yv=VY[i]-Y0;hh=lambda y,o=Y0:float(hw(y+o))
        if clot>0 and i in CLOTAT:clotblob(im,yv-26,clot,hh,t)
        if broken<1:
            for sd in(-1,1):thick(im,leafpts(yv,sd,op,hh),9,3.4)
        if broken>0:
            for sd in(-1,1):brokenleaf(im,yv,sd,hh,t,i)
    if wrapk>0:bandedge(im,wrapk,Y0,t)
    return im
CLOTAT=(2,3)
_ct,_,_=art.cells(H,W,9,8,CLT,(30,4,16),8,jit=.45);_cn=noise(H,W,5,21)+.4*noise(H,W,11,22)
def clotblob(im,yc,k,hh,t):
    f=np.hypot((X_-CX)/(HW0*1.12),(Y_-yc)/66.)+.13*_cn;m=(f<k)&(np.abs(X_-CX)<hh(yc)+2);T=np.where((DM<.7)[...,None],_ct,CLT[3]).astype(int);z=np.abs(_cn);T[z<.12]=(232,176,150);d=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,3);gy,gx=np.gradient(cv2.GaussianBlur(np.minimum(d,9).astype(np.float32),(5,5),0));l=np.clip((gx+gy)*70,-60,60);T=T+(l*(d<9))[...,None].astype(int)*[1,.62,.55];im[m]=np.clip(T,0,255).astype(np.uint8)[m];e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[e]=(20,2,14)
def bandedge(im,k,Y0,t):
    """bandage layers pressing in from both sides"""
    for sd in(-1,1):
        e=lp(-6,66,k);a=(X_ if sd<0 else W-1-X_);m=a<e+2*np.sin((Y_+Y0)*.19);y=Y_+Y0+a*.22*1.;f=(y/38.)%1;v=.62+.12*np.sin(a*1.1)*np.sin(y*1.1)+.16*(f>.86)-.26*(f<.09)-.006*(e-a)*0+.05*N1-.20*(a>e-5);q=ramp(np.clip(v,0,.99),hx('062c34 0c4a52 167078 28989a 50bcb4 8adacc c4f2e4'),.8);im[m]=q[m];g=(np.abs(a-e-2*np.sin((Y_+Y0)*.19))<1.4);im[g]=(8,20,30)
def arrow(v,x,y,dx,dy,s=1.,col=(255,206,60)):
    n=math.hypot(dx,dy)+1e-6;u=np.array([dx/n,dy/n]);w=np.array([-u[1],u[0]]);c=np.array([x,y],float);P=np.array([c+u*16*s,c+w*12*s,c+w*5*s,c-u*14*s+w*5*s,c-u*14*s-w*5*s,c-w*5*s,c-w*12*s]).astype(np.int32);cv2.fillPoly(v,[P],col);cv2.polylines(v,[P],True,(30,10,24),2)
# ------------------------------------------------------------------ skin in section: swollen, short of oxygen
def _skin():
    im=np.zeros((H,W,3),np.uint8);sy=150+3*np.sin(X_*.06)+1.5*np.sin(X_*.21+1);ju=192+7*np.sin(X_*.16)+3*np.sin(X_*.31+2)
    im[:]=ramp(np.clip(1-Y_/330+.05*N3,0,.99),hx('2a2046 463668 6c5890 9a86b8 cabce0'),.9)
    k=Y_>=sy;p=(np.floor((X_+4*np.floor((Y_-sy)/8))/11));e=ramp(np.clip(.92-.016*(Y_-sy)+.06*N1-.13*(((X_+5*(np.floor((Y_-sy)/8)%2))%11<1.3)|(((Y_-sy)%8)<1.2)),0,.99),hx('5a3020 885038 b47c58 d4a680 ecccaa faead4'),.9);im[k]=e[k]
    d=ramp(np.clip(.52+.10*N1+.13*np.sin(X_*.07+Y_*.22+3*N2)-.0006*(Y_-ju),0,.99),hx('4a1c34 74304a a04c60 c4747c de9e9c f4c8be'),.9);k=Y_>=ju;im[k]=d[k];im[np.abs(Y_-ju)<1.3]=(90,30,50);im[np.abs(Y_-sy)<1.4]=(34,14,22)
    return im,sy[0],ju[0]
SKS,SKY,SKJ=_skin()
OXR=np.random.default_rng(12).uniform(0,W,40);OXQ=np.random.default_rng(13).uniform(0,1,40);CPR=np.random.default_rng(14).uniform(0,1,(60,2))
def starve(t,k):
    """k 0 fed .. 1 starving. A swollen capillary at the bottom, fluid between, oxygen gives up on the way"""
    im=SKS.copy();y0=356;w=.42+.14*np.sin(X_*.05+t*1.3+2*N2)+.12*np.sin(Y_*.09-t*1.6+2*N3);j=(Y_>SKJ[None]+18)&(Y_<y0-40)&(DM<.30+.50*k);im[j]=np.clip(im[j]*.42+ramp(np.clip(w,0,.99),hx('143058 285a90 4a8cc0 8cc4e4 d0ecf8'),.8)[j]*.60,0,255).astype(np.uint8)
    g=(Y_<SKJ[None]+14)&(Y_>=SKY[None])&(DM<k*.85);L=(im@np.array([.3,.59,.11]))[...,None];im[g]=(L*np.array([.62,.60,.78]))[g].clip(0,255).astype(np.uint8)
    d=np.abs(Y_-y0-5*np.sin(X_*.03))-44;m=d<=0;v=.6-.5*((d+44)/44)**2+.05*N1;im[m]=ramp(np.clip(v,0,.99),hx('1a0826 34103e 541a54 7a2c6a'),.9)[m];m=(d>0)&(d<9);im[m]=ramp(np.clip(.65+.25*np.cos(X_*.24)-.04*d+.05*N1,0,.99),hx('5a2a5c 90507e c07c98 e6b0b8 fadcd6'),.8)[m];im[(np.abs(d)<1)|(np.abs(d-9)<1)]=(30,8,36)
    for i in range(40):x=(CPR[i,0]*330+t*26)%(W+30)-15;M.spr(im,RCB[int(i+t*1.4)%8],x,y0+5*math.sin(x*.03)+(CPR[i,1]*66-33))
    for i in range(34):
        q=(t*.42+OXQ[i])%1;x=OXR[i]+6*math.sin(t*1.6+i);tp=lp(SKY.mean()+12,262,k*(.72+.28*((i*29)%10)/10));y=lp(y0-46,tp,1-(1-q)**1.4);f=1-q
        r=6.*(1 if k<.2 else max(0,min(1,f*2.2)))
        if r>1.2:mol(im,x,y,OX,max(2,r),t+i)
    return im
# ------------------------------------------------------------------ a column of blood standing on a tube of cream
def column(t,yb,wob=0.):
    """yb: bottom edge of the column"""
    im=np.zeros((H,W,3),np.uint8);im[:]=ramp(np.clip(.42+.10*N3+.02*N1-.0008*np.abs(X_-150)*1.2+.12*(1-Y_/H),0,.99),hx('10081e 1e1034 321c50 4c2e70 6c4a92'),.9);k=Y_>=452;im[k]=ramp(np.clip(.6-.006*(Y_-452)+.06*N1+.05*N2,0,.99),hx('1a0e2c 38224e 5c3c74 86629c b492c0'),.9)[k];im[450:453]=(220,196,232)
    hw=78;yy=Y_+0.;x=X_-150-wob*np.sin(Y_*.03+t*4);inb=(Y_<yb-14+14*np.sqrt(np.clip(1-(x/(hw+16))**2,0,1)));d=np.abs(x)-hw;m=inb&(d<=16)
    v=.62-.50*(x/hw)**2+.18*np.exp(-((x+34)/12)**2)+.04*N2;im[m]=ramp(np.clip(v,0,.99),hx('220636 420c44 6c1650 98285c c04c70 e4889a'),.9)[m]
    r=np.random.default_rng(3)
    for i in range(90):
        yq=(r.uniform(0,470)+t*r.uniform(28,60))%470-10;xq=150+r.uniform(-1,1)*(hw-9)
        if yq<yb-16:M.spr(im,RCB[int(i+t*1.5)%8],xq,yq)
    w=inb&(d>0)&(d<=16);im[w]=ramp(np.clip(.62+.18*np.cos(Y_*.24)-.035*d-.10*(X_>150)+.05*N1,0,.99),hx('18143e 2c2866 484694 6c6cc0 9a9ce0 ccd0f8'),.8)[w];im[inb&(np.abs(d)<1.2)]=(250,222,232);im[inb&(np.abs(d-16)<1.2)]=(14,8,28)
    b=(np.abs(Y_-(yb-14+14*np.sqrt(np.clip(1-(x/(hw+16))**2,0,1))))<5)&(d<16);im[b]=(108,108,192);b=(np.abs(Y_-(yb-9+14*np.sqrt(np.clip(1-(x/(hw+16))**2,0,1))))<1.2)&(d<16);im[b]=(14,8,28);return im
# ------------------------------------------------------------------ biopsy pot
def potscene(t,q):
    im=CLIN.copy();im[:]=(im*.92).astype(np.uint8);k=Y_>=392;im[k]=ramp(np.clip(.72-.0030*(Y_-392)+.03*N1+.06*np.sin(X_*.05+Y_*.02),0,.99),hx('2c3450 54607e 8a98b4 bccadb e8eff5 ffffff'),.8)[k];im[388:392]=(255,255,255);im[386:388]=(40,46,74)
    x0,x1,yt,yb=84,216,226,420;drop=lp(-260,0,ss(q,0,.22))+3*math.exp(-max(0,q-.22)*12)*math.sin(q*60)*(q>.22);dy=int(drop)
    shadow(im,156,424,86,10,.7)
    a=np.zeros((H,W,3),np.uint8);m=(X_>x0)&(X_<x1)&(Y_>yt)&(Y_<yb-0+6*np.sqrt(np.clip(1-((X_-150)/66)**2,0,1)));u=(X_-x0)/(x1-x0);v=.62+.20*np.exp(-((u-.16)/.07)**2)-.35*np.clip(u-.75,0,1)-.35*np.clip(.08-u,0,1);a[m]=ramp(np.clip(v,0,.99),hx('5a7c98 8cb0c8 bcd8e6 e2f2f8 ffffff'),.8)[m]
    l=m&(Y_>262+2*np.sin(X_*.08+t*3));a[l]=ramp(np.clip(v-.08,0,.99),hx('3a86a0 66b2c4 9cd6de ccf0f0 f6ffff'),.8)[l]
    # the small sample sinks in
    g=ss(q,.30,.85);sx,sy=150+5*math.sin(t*3),lp(200,392,g)
    if q>.28:
        P=np.array([(sx-12,sy-7),(sx+9,sy-9),(sx+13,sy+5),(sx-7,sy+8)]).astype(np.int32);cv2.fillPoly(a,[P],(214,132,118));cv2.line(a,tuple(P[0].tolist()),tuple(P[1].tolist()),(250,206,178),4);cv2.polylines(a,[P],True,(74,26,36),2);m=m|(cv2.fillPoly(np.zeros((H,W),np.uint8),[P],1)>0)
    e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;a[e]=(24,34,58);m|=e
    # lid
    ly=int(lp(120,206,ss(q,.85,1.02))) if q>.0 else 120;L=(np.abs(X_-150)<74)&(Y_>=ly)&(Y_<ly+30);w=.55+.35*np.cos((X_-126)/50)-.12*((X_%8)<2);a[L]=ramp(np.clip(w,0,.99),hx('4a2008 8a3c0c cc6418 f09034 fcc070 ffe8b8'),.8)[L];a[(np.abs(X_-150)<75)&((np.abs(Y_-ly)<1)|(np.abs(Y_-ly-30)<1))]=(40,16,14);m|=L
    # paper label
    P=slice(300,360),slice(100,200);a[P]=(248,242,224);cv2.rectangle(a,(100,300),(199,359),(40,34,50),1);txt(a,(150,331),'BIOPSY',VT(32),(40,34,50),'mm')
    paste(im,dict(im=a,m=m),0,dy);return im
