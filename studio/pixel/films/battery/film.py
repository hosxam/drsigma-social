import sys;sys.path.insert(0,'/home/claude/px/vid/battery')
import rend as Q
from kit import *
import kit
from functools import lru_cache
AD='/home/claude/px/vid/battery/assets_local/';_l=lambda n:pickle.load(open(AD+n+'.pkl','rb'))
C,DUR=cues('battery',dict(why=('so why',0,-.08),two=('shes two',0,-.08),coin=('it looks like a coin',0,-.05),swal=('she swallowed',0,-.08),stop=('it stopped',0,.05),pipe=('in the food',0,-.05),walls=('now both',0,-.08),wet=('and the walls',0,-.05),circ=('so the circuit',0,-.05),cur=('a tiny',0,-.06),edge=('and at one',0,-.05),turns=('it turns',0,-.05),like=('something like',0,-.05),leak=('it isnt leaking',0,-.08),sharp=('it isnt sharp',0,-.05),cook=('its cooking',0,-.08),every=('that everyone',0,-.04),behind=('and right',0,-.08),wind=('the windpipe',0,-.05),aorta=('and the biggest',0,-.05),xray=('on the',0,-.08),look=('look closer',0,-.06),rings=('two rings',0,-.04),wait=('so you',0,-.08),vomit=('you dont make',0,-.05),out=('you get',0,-.08),hrs=('within two',0,-.05),over=('over one',0,-.08),ready=('and the team',0,-.05),honey=('honey',0,-.05),way=('on the way',0,-.30),never=('it never',0,-.08),dead=('a dead',0,-.08),only=('it only',0,-.05)),tail=1.15)
FL,HN,BD,MD,SE,PR=[_l(n) for n in('floor','hands','body','med','sec','prop')]
DM=np.tile(B8+.5,(66,60))[:H,:W];XR=hx('060a16 0a1426 10203a 183050 24466c 346088 4c80a6 74a6c4')
lum=lambda a:(a.astype(float)@np.array([.3,.59,.11]))/255
bat=lru_cache(600)(lambda ax,ay,az,px,lt=1.:Q.battery(Q.rx(ax)@Q.ry(ay)@Q.rz(az),px,None,0.,lt))
def paste(im,a,m,x,y,al=1.,dm=None):
    h,w=m.shape;x0,y0=int(round(x-w/2)),int(round(y-h/2));a0,b0=max(0,-x0),max(0,-y0);c,d=min(w,im.shape[1]-x0),min(h,im.shape[0]-y0)
    if c<=a0 or d<=b0:return
    k=m[b0:d,a0:c];s=im[y0+b0:y0+d,x0+a0:x0+c]
    if al<1:k=k&(np.tile(B8+.5,(70,70))[:k.shape[0],:k.shape[1]]<al)
    s[k]=a[b0:d,a0:c][k]
def glow(im,x,y,r,c,a,pw=1.,mask=None,rx_=1.,ry_=1.):
    HH,WW=im.shape[:2];x0,x1,y0,y1=int(max(0,x-r*rx_)),int(min(WW,x+r*rx_+1)),int(max(0,y-r*ry_)),int(min(HH,y+r*ry_+1))
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot((xx-x)/rx_,(yy-y)/ry_)/r;b=np.tile(B8+.5,((y1-y0)//8+2,(x1-x0)//8+2))[y0%8:y0%8+y1-y0,x0%8:x0%8+x1-x0];k=np.clip(1-d,0,1)**pw*a>b*.95
    if mask is not None:k&=mask[y0:y1,x0:x1]
    s=im[y0:y1,x0:x1];s[k]=np.clip(s[k]*.45+np.array(c)*.62,0,255).astype(np.uint8)
def bl(im,x,y,r,p,l):
    x,y=int(round(x)),int(round(y));q=int(r+3);x0,y0,x1,y1=max(0,x-q),max(0,y-q),min(im.shape[1],x+q+1),min(im.shape[0],y+q+1)
    if x1-x0<2 or y1-y0<2:return
    M.blob(im[y0:y1,x0:x1],x-x0,y-y0,r,r,p,l)
def tag(v,x,y,s,col=(246,241,226),bg=(18,16,24),b=(230,224,206)):
    f=VT(32);w=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=f))+10;x=int(cl(x-w/2,4,VW-w-4));y=int(y);v[y-1:y+29,x-1:x+w+1]=b;v[y:y+28,x:x+w]=bg;txt(v,(x+w//2+1,y+13),s,f,col,'mm');return x,y,w,28
def spark(im,x,y,t,sd,n=4,L=14,c=(120,220,255)):
    r=np.random.default_rng(int(t*18)+sd*77)
    for j in range(n):
        a=r.uniform(0,6.28);p=[(x,y)]
        for k in range(3):a+=r.normal(0,.7);p.append((p[-1][0]+L/3*math.cos(a),p[-1][1]+L/3*math.sin(a)))
        g=[np.round(p).astype(np.int32)];cv2.polylines(im,g,False,c,2);cv2.polylines(im,g,False,(250,255,255),1)
# ------------------------------------------------ 2-hour dial + BURN bar
def dial(v,x,y,r,k,col=(255,150,60),txt_='2 H',stop=False):
    I=Image.fromarray(v);d=ImageDraw.Draw(I);d.ellipse((x-r-2,y-r+1,x+r+4,y+r+7),fill=(8,8,14));d.ellipse((x-r-3,y-r-3,x+r+3,y+r+3),fill=(18,16,24));d.ellipse((x-r-1,y-r-1,x+r+1,y+r+1),fill=(150,164,172));d.ellipse((x-r+2,y-r+2,x+r-2,y+r-2),fill=(246,241,226));q=max(3,r//5)
    d.pieslice((x-r+q,y-r+q,x+r-q,y+r-q),-90,-90+360*cl(k,.004,.999),fill=col)
    n=8
    for i in range(n):
        a=math.radians(i*360/n);R=r-q*.75;px,py=x+R*math.sin(a),y-R*math.cos(a);z=1 if i%2==0 else 0;d.rectangle((px-z,py-z,px+z,py+z),fill=(40,34,48))
    a=2*math.pi*k;L=r-q-1;d.line((x,y,x+L*math.sin(a),y-L*math.cos(a)),fill=(18,16,24),width=2 if r<30 else 4);z=2 if r<30 else 4;d.ellipse((x-z,y-z,x+z,y+z),fill=(18,16,24));v[:]=np.array(I)
def hud(v,t,burn,k,t0=0.):
    y=int(lp(-50,28,ss(t,t0,t0+.2)));x0,x1=14,196
    if y<-34:return
    v[max(0,y-1):y+33,x0-1:x1+1]=(8,8,14);v[max(0,y):y+32,x0:x1]=(26,14,20)
    if y<4:return
    hot=burn>.6 and int(t*6)%2;v[y:y+2,x0:x1]=(255,120,60);txt(v,(x0+7,y+1),'BURN',VT(32),(255,214,150) if not hot else (255,120,90));n=14
    for i in range(n):
        xx=x0+70+i*8;on=i<burn*n;c=hx('ffd25a ffb43c ff8a30 f85a2c d8302c')[min(4,int(i/n*5))];v[y+8:y+25,xx:xx+6]=c if on else (60,36,42)
        if on:v[y+8:y+10,xx:xx+6]=(255,244,214)
    dial(v,226,y+15,19,k);txt(v,(226,y+46),'2 H',VT(32),(246,241,226),'mm',(18,16,24))
# ------------------------------------------------ toys
BX,BYY=146,300
def bump(t):
    """height, tilt, spin of the falling battery"""
    if t<.16:h=78*(1-(t/.16)**2);return h,t*900-30,t*300
    q=t-.16
    if q<.24:return 30*4*(q/.24)*(1-q/.24),114+q*1025,60+q*500
    q-=.24
    if q<.15:return 9*4*(q/.15)*(1-q/.15),30-q*60,180+q*500
    return 0,None,q-.15
def floorbat(im,t,gone=False,px=48):
    if gone:return
    h,a,s=bump(t);x=BX;y=BYY
    if a is None:       # Euler's disc: it rocks round and settles
        q=s;tl=26*max(0,1-q/.75)**.6;ph=q*(20+14*q);az=ph;R_=Q.rx(-52)@Q.rx(tl*math.sin(ph))@Q.ry(tl*math.cos(ph));b=Q.battery(R_@Q.rz(-24+8*math.sin(ph*.3)*max(0,1-q)),px) if q<.8 else bat(-52,0,-24,px);
    else:b=Q.battery(Q.rx(-52-a)@Q.ry(s*.3)@Q.rz(s),px)
    sx,sy=x+7+h*.55,y+7+h*.30;d=((X_-sx)/(px*.52))**2+((Y_-sy)/(px*.36))**2;k=(d<1)&(DM<.85-min(.4,h*.006));im[k]=(im[k]*.42).astype(np.uint8);paste(im,*b,x,y-h)
def hand(im,kind,x,y,sc,rot=0.,lift=10):
    d=HN[kind];h,w=d['m'].shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x-w/2+lift;A[1,2]+=y-h/2+lift*1.1;m=cv2.warpAffine(d['m'].astype(np.uint8),A,(W,H),flags=0)>0;im[m]=(im[m]*.5).astype(np.uint8);put(im,d['im'],d['m'],x,y,sc,rot)
def toys(t,tb,h0=None,gone=1e9):
    im=FL['im'].copy();floorbat(im,tb,t>gone)
    if h0 is not None:
        q=t-h0;k=ss(q,0,.34);o=ss(q,.50,.86)      # in, close, out
        x=lp(lp(330,186,k),350,o);y=lp(lp(470,322,k),520,o);g=q>.40;hand(im,'grab' if g else 'reach',x+(3 if .40<q<.50 else 0),y+(3 if .40<q<.50 else 0),.74,0,lp(26,8,k)+20*o)
    return im
# ------------------------------------------------ see-through child
GH=bgd('05070e 090d18 0e1524 152034',4)
def _ghost():
    im=GH.copy();m=BD['skin']['m'];l=cv2.GaussianBlur(lum(BD['skin']['im']).astype(np.float32),(0,0),2.2);d=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,5);rim=np.clip(1-d/11,0,1)
    hd=np.clip((158-Y_)/26,0,1);l=l*(1-hd)+(.42+.10*(150-X_)/110)*hd;v=.02+.50*l+.36*rim**1.4+.03*noise(H,W,3,3);im[m]=ramp(np.clip(v,0,.99),XR,.8)[m]
    e=m&(d<1.5);im[e]=(150,206,232)
    T=np.array([.62,.70,.86])
    for k,g in(('lung',.42),('heart',.46),('aorta',.62)):
        z=BD[k];mm=z['m'].copy()
        if k=='aorta':mm&=(Y_<330)
        a=z['im']*(T if k!='aorta' else np.array([.9,.7,.8]))*g;im[mm]=np.clip(im[mm]*.34+a[mm]*1.02,0,255).astype(np.uint8);ed=mm&~(cv2.erode(mm.astype(np.uint8),np.ones((3,3)))>0);im[ed]=np.clip(im[ed]*.6+np.array([90,120,160])*.35,0,255).astype(np.uint8)
    g=bez([(77,128),(98,154),(202,154),(219,130)],40);yy=np.interp(X_[0],g[:,0],g[:,1]);k=m&(X_>77)&(X_<219)&(Y_>yy)&(Y_<yy+15)&(DM<1-(Y_-yy)/15);im[k]=(im[k]*.45).astype(np.uint8);k=(X_>77)&(X_<219)&(np.abs(Y_-yy)<.9);im[k]=(96,150,186);return im
GHOST=_ghost();GEO=[]
for k in('eso','eso2'):
    a=GHOST.copy();m=BD[k]['m'];s=np.roll(np.roll(m,4,0),3,1)&~m;a[s]=(a[s]*.5).astype(np.uint8);m=m&(DM<(Y_-136)/26);a[m]=np.clip(BD[k]['im'][m]*np.array([.98,.80,.80])*.86,0,255).astype(np.uint8);am=BD['air']['m'];q=am&(DM<.62);a[q]=np.clip(BD['air']['im'][q]*np.array([.55,.72,.86])*.8,0,255).astype(np.uint8);GEO.append(a)
PTH=BD['path'];UB=BD['ub'];BPT=BD['bat'];BPX=28
def body(t,u=None,hot=0.,arrow=0.):
    """u 0..1: battery on its way down; None: stuck"""
    im=GEO[1 if u is None else 0].copy();im=im.copy()
    # breathing shimmer and pulse in the aorta
    m=BD['aorta']['m']&(Y_<330);k=m&(((Y_*.06-t*1.9)%1)<.22)&(DM<.55)&~BD['eso']['m'];im[k]=np.clip(im[k]*.6+np.array([200,60,60])*.5,0,255).astype(np.uint8)
    j=UB if u is None else u*UB;p=PTH[int(j*(len(PTH)-1))] if u is not None else BPT
    if u is not None:glow(im,p[0],p[1],24,(255,190,170),.5)
    if hot>0:
        f=.8+.2*math.sin(t*9);glow(im,*BPT,96,(170,20,24),.55*hot*f,1.1);glow(im,*BPT,56,(250,80,30),.85*hot*f,1.);glow(im,*BPT,30,(255,214,110),.95*hot,.8)
    b=bat(-6,10*math.sin(t*1.5)//2*2 if u is None else int(u*50)//5*5,0,BPX);o=cv2.dilate(b[1].astype(np.uint8),np.ones((3,3)))>0;paste(im,np.zeros(b[0].shape,np.uint8)+10,o,*p);paste(im,*b,*p)
    if hot>0:
        for i in range(3):spark(im,BPT[0]+15*math.cos(i*2.1+t),BPT[1]+15*math.sin(i*2.1+t),t,i,2,10,(255,190,80))
        for i in range(9):          # wisps
            q=(t*.7+i/9)%1;x=BPT[0]+10*math.sin(i*2.4)+5*math.sin(q*7+i);y=BPT[1]-10-46*q
            if q<.85:s=2 if q<.5 else 1;im[int(y):int(y)+s,int(x):int(x)+s]=(255,220,160) if q<.3 else (190,150,150)
    return im
# ------------------------------------------------ palm
PB=cv2.GaussianBlur(FL['im'],(0,0),3.2);PB=ramp(np.clip(lum(PB)*.62-.02,0,.99),hx('120a12 24141a 3a2022 54302a 704634 8e6042'),.8)
def palm(t,q):
    im=PB.copy();d=HN['palm'];b=2.5*math.sin(t*2.1);x,y=150,300+b+lp(60,0,ss(q,0,.25));hh=d['m'];m=np.roll(hh,(16,14),(0,1));put(im,(im[:hh.shape[0],:hh.shape[1]]*0).astype(np.uint8)+8,m,x,y,1.,0,.55);put(im,d['im'],hh,x,y);px,py=x+d['pc'][0]-150,y+d['pc'][1]-210-14
    a=6*math.sin(t*2.6);k=((X_-px-6)/47)**2+((Y_-py-10)/45)**2<1;k&=DM<.8;im[k]=(im[k]*.55).astype(np.uint8);bt=bat(-10+round(a),round(6*math.cos(t*2.6)),-12,92);paste(im,*bt,px,py)
    g=((t*1.05)%1.3)*150-70;n=bt[1].shape[0];yy,xx=np.mgrid[0:n,0:n];s=bt[1]&(np.abs(xx+yy*.5-g-20)<5);z=np.zeros((n,n,3),np.uint8)+255;paste(im,z,s,px,py,.7);return im,(px,py)
# ------------------------------------------------ the section
WW=470;SX,SYC,RBp=232,250,106;sY,sX=np.mgrid[0:H,0:WW].astype(float);SDM=np.tile(B8+.5,(66,60))[:H,:WW];SW=SE['w'].astype(float)
rg=np.random.default_rng(4);CE=[(rg.uniform(372,468),rg.uniform(0,560),int(rg.integers(8)),rg.uniform(.8,1.25),int(rg.random()<.0)) for _ in range(46)]
def viewS(im,cx,cy,z):
    w,h=VW/z,VH/z;cx=cl(cx,w/2,WW-w/2);cy=cl(cy,h/2,H-h/2);A=np.array([[1/z,0,cx-w/2],[0,1/z,cy-h/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:(int((x-cx+w/2)*z),int((y-cy+h/2)*z)))
LP=[]       # current paths from the positive face (right) round the rim to the negative cap (left)
for s in(-1,1):
    for j in range(5):
        r=j*9;y0=SYC+s*(RBp-12-j*13);yt=SYC+s*(RBp+10+r*1.05);LP.append((bez([(SX+19,y0),(SX+30+r,y0+s*8),(SX+34+r*1.1,yt+s*6),(SX,yt+s*14),(SX-36-r*1.1,yt+s*6),(SX-32-r,y0+s*6),(SX-19,y0-s*2)],40),j,s))
WTR=hx('0c3a78 2a7cc8 74c0f4 d4f2ff');ALK=hx('2c4a06 6a9a0c b4e02c f0ffa0')
def sec(t,sq=None,a=0.,cur=0.,alk=0.,wet=0.,hon=0.,scope=0.,near=True):
    im=(SE['sq'][int(round(cl(sq)*6))] if sq is not None and sq<1 else SE['burn'][int(round(cl(a)*18))]).copy();ex=(1-cl(sq))*12 if sq is not None else 0
    pu=1+1.1*max(0,math.sin(t*2*math.pi*1.9))**3                 # aorta
    for x,y,k,sp,_ in CE:M.spr(im,RB[0][int(k+t*2)%8],x+1.5*math.sin(t*2+y),(y+t*150*sp+12*math.sin(t*2*math.pi*1.9))%560-20)
    br=math.sin(t*2.2)                                          # air
    for i in range(26):
        y=(i*41+t*90*(1 if br>0 else -1)*abs(br)*1.0+i*i*7)%540-10;x=4+(i*37)%84;L=5+(i%4)*3;y=int(y)
        if 0<y<H-L:im[y:y+L,x]=(150,206,226);im[y+L//2,x]=(226,246,252)
    if wet>0:
        for i in range(30):                                     # saliva film
            s=-1 if i%2 else 1;y=(i*36.7+t*(9+i%5*4))%520;g=4+(14.5+ex)*float(ss(-abs(y-SYC),-(RBp+34),-(RBp-10)));x=SX+s*(g+1.0);r=2.2+(i%3)*.8
            if (i/30)<wet and not(a>.25 and s<0 and abs(y-SYC)<100):bl(im,x,y,r,WTR,(8,24,60))
        k=(np.abs(SW)<.022)&(((sY*.021+sX*.01-t*.55)%1)<.16)&(SDM<.9*wet);im[k]=(226,246,255)
    if cur>0:
        ph=t*1.35
        for p,j,s in LP:
            n=max(2,int(40*cl(cur*1.15-j*.03)));g=[np.round(p[:n]).astype(np.int32)];w=.5+.5*math.sin(t*13+j*1.7+s);cv2.polylines(im,g,False,(16,60,130),5 if j<3 else 3);cv2.polylines(im,g,False,(50,150,240) if w>.3 else (36,110,210),3 if j<3 else 1);cv2.polylines(im,g,False,(190,240,255),1)
            for z in range(3):
                q=(ph+z/3+j*.13)%1
                if q*39<n-1:e=p[int(q*39)];cv2.circle(im,(int(e[0]),int(e[1])),3,(60,170,255),-1);cv2.circle(im,(int(e[0]),int(e[1])),2,(240,252,255),-1)
    if scope<=0 or True:
        b=SE['bat'];dx=.6*math.sin(t*3) if ex==0 else 0;paste(im,*b,SX+dx,SYC)
    if hon>0:       # honey runs down and coats the coin and the wall
        lim=lp(-30,430,hon);g=4+14.5*np.array([ss(-abs(y-SYC),-(RBp+34),-(RBp-10)) for y in range(H)]);d=np.abs(sX-SX);wob=2.2*np.sin(sY*.11+t*3)+1.4*np.sin(sY*.27-t*2);fr=lim+10*np.cos((sX-SX)*.17)+4*np.sin(sX*.6)
        inn=(d<g[:,None]+3.5+wob+7*(sX<SX)*(np.abs(sY-SYC)<96));bb=np.zeros((H,WW),bool);h=b[1].shape[0];y0,x0=SYC-h//2,SX-h//2;bb[y0:y0+h,x0:x0+h]=b[1];er=cv2.erode(bb.astype(np.uint8),np.ones((5,5)))>0
        k=inn&(sY<fr)&~er;v=.52+.16*np.sin(sY*.09-t*4+sX*.12)+.22*(sX<SX-2)*.4-.2*(fr-sY<6)+.05*np.sin(sX*.9);a_=ramp(np.clip(v,0,.99),hx('5a2606 96480a cc7a16 f0a82c ffd05c fff0ac'),.8);im[k]=a_[k];e=k&~(cv2.erode(k.astype(np.uint8),np.ones((3,3)))>0);im[e]=(110,54,10);k2=k&(np.abs(((sY*.7-t*42)%64)-10)<4)&(np.abs(sX-SX+g[:,None]*.6)<2);im[k2]=(255,250,220)
    if alk>0:
        r=np.random.default_rng(9);cy=164
        for i in range(int(46*min(1,alk*1.4))):
            sp=r.uniform(.5,1.1);q=(t*sp+r.random())%1;y0=lp(cy+r.normal(0,8),SYC+r.uniform(-94,98),1 if a>.45 and i%3 else 0);x=SX-18-q*r.uniform(5,8+44*a)-1;y=y0-q*r.uniform(-4,16)+2*math.sin(t*5+i);rr=r.uniform(1.4,3.6)*(.6+.8*q)
            if q<.16:bl(im,x+3,y,2.6,WTR,(8,24,60))
            elif q<.92:
                if rr>3.0:cv2.circle(im,(int(x),int(y)),int(rr),(60,90,10),1);cv2.circle(im,(int(x),int(y)),max(1,int(rr)-1),(226,255,150),1);im[int(y)-1,int(x)-1]=(255,255,255)
                else:bl(im,x,y,rr,ALK,(30,44,6))
        glow(im,SX-22,cy if a<.4 else SYC-20,26+30*a,(216,255,90),.42*alk*(.85+.15*math.sin(t*11)),1.,None,.7,1+1.4*a)
    if scope>0:
        y=lp(-60,98,scope);x=SX;k=(sY>y+4)&(np.abs(sX-SX)<7+(sY-y)*.42)&(sY<y+150)&(SDM<.62*np.clip(1-(sY-y)/150,0,1));im[k]=np.clip(im[k]*.72+np.array([255,250,214])*.42,0,255).astype(np.uint8)
        k=(np.abs(sX-x-3*np.sin(sY*.02))<17)&(sY<y);u=(sX-x-3*np.sin(sY*.02))/17;v=.42-.30*u+.35*np.exp(-((u+.45)/.16)**2)-.12*(np.abs(((sY-y)%13)-6)<1);a_=ramp(np.clip(v,0,.99),hx('08080e 14141e 22222e 343444 505064 7c7c92 b4b4c8'),.7);im[k]=a_[k]
        k=(np.abs(sX-x-3*np.sin(y*.02))<18)&(sY>=y-9)&(sY<y+3);u=(sX-x)/18;a_=ramp(np.clip(.62-.3*u,0,.99),hx('20222c 4a5060 7c8698 b0bcca e6eef6'),.7);im[k]=a_[k];k=(np.abs(np.abs(sX-x)-18)<1)&(sY<y+3);im[k]=(8,8,14);
        for o in(-9,0,9):cv2.circle(im,(int(x+o),int(y+2)),3,(255,255,230) if o else (40,60,110),-1)
    return im
def stage(t):
    """burn 0..1 and clock 0..1 over the whole story"""
    a=keys(t,[(C['turns']-.2,(0,)),(C['leak'],(.34,)),(C['cook']-.1,(.40,)),(C['behind'],(.86,)),(C['wind'],(1.,)),(99,(1.,))])[0];k=keys(t,[(C['circ']+.5,(0,)),(C['leak'],(.22,)),(C['behind'],(.46,)),(C['xray'],(.56,)),(C['hrs'],(.80,)),(99,(.80,))])[0];return a,k
# ------------------------------------------------ macro coin, 3D neighbours
TB=None
def tunnel(t,burn=0.,z=0.):
    dx,dy=X_-150-6*math.sin(t*.9),Y_-235-5*math.cos(t*.7);th=np.arctan2(dy,dx);r=np.hypot(dx,dy*.92)+1e-3;fo=1+.10*np.sin(th*5+.6)+.06*np.sin(th*9+2+t*.6);rr=r/fo;d=np.log(rr/9);ri=np.sin(d*8.2-z*9);v=.10+.62*np.clip(rr/175,0,1)**.8+.075*ri+.07*np.sin(th*11+2.2*np.sin(d*3))*(rr>28)+.025*np.sin(th*31+3*np.sin(d*4))*(rr>50)+.10*np.cos(th+2.2)-.30*np.clip((rr-190)/90,0,1)
    im=ramp(np.clip(v,0,.99),hx('100308 260810 45101c 6c1c2a 963440 bc5458 da7c78 f0a89c fcd4c4'),.8)
    return im,rr,th
def macro(t):
    im,rr,th=tunnel(t*.5,0,t*.05);im=(im*np.array([.50,.40,.50])).astype(np.uint8);glow(im,150,236,150,(150,60,70),.5);q=t-C['leak'];b=bat(-14+int(6*math.sin(t*1.7)),int(q*88)%360//3*3,0,176,1.2);k=((X_-158)/92)**2+((Y_-262)/92)**2<1;im[k&(DM<.6)]=(im[k&(DM<.6)]*.5).astype(np.uint8);paste(im,*b,150,236);return im
MBG=bgd('0a0812 160e1e 26162c 3c2440 583658',14,(150,240,150))
def med(t,k,air=0.,ao=0.):
    d=MD[int(round(cl(k)*15))];im=MBG.copy();m=d['pid']>=0;s=np.roll(np.roll(m,9,0),8,1)&~m;im[s]=(im[s]*.5).astype(np.uint8);im[m]=np.clip(d['im'][m]*.84,0,255).astype(np.uint8)
    es=d['pid']==2;bx,by=d['bc'];f=.8+.2*math.sin(t*10)
    dd=np.hypot((X_-bx)/1.,(Y_-by)/1.25);q=es&(dd<92)&(DM<1.25-dd/80);im[q]=np.clip(im[q]*.42+np.array([120,30,22])*.75,0,255).astype(np.uint8);q=es&(dd<58)&(DM<(1.1-dd/62)*f);im[q]=np.clip(im[q]*.3+np.array([250,110,40])*.7,0,255).astype(np.uint8)
    q=d['bm']&es&(DM<.93);im[q]=d['b'][q]
    for on,p,c,z in((air,0,np.array([120,220,255]),(Y_*.03+t*1.6)),(ao,1,np.array([255,70,60]),(Y_*.018-t*1.9))):
        if on>0:
            g=d['pid']==p;w=np.clip(1-np.abs((z%1)-.5)/.30,0,1);h=g&(DM<.62*on*w);im[h]=np.clip(im[h]*.72+c*np.array([.18,.10,.10])*1.0,0,255).astype(np.uint8);im[h]=(im[h]*np.array([1.,.74,.74])).astype(np.uint8) if p==1 else im[h];e=(cv2.dilate(g.astype(np.uint8),np.ones((5,5)))>0)&~(g)&(DM<on);im[e&~es]=(255,250,226)
    return im,(bx,by)
# ------------------------------------------------ x-ray
XP=hx('04060a 0a0e16 141c28 22303e 364a5a 526a7a 768e9c 9fb4be c8d6da eef4f4')
def _film():
    f=np.zeros((H,W));sk=BD['skin']['m'];d=cv2.distanceTransform(sk.astype(np.uint8),cv2.DIST_L2,5);f=.05+.30*np.clip(d/34,0,1)**.6*sk+.05*sk;f=cv2.GaussianBlur(f,(0,0),1.5)
    lg=cv2.GaussianBlur(BD['lung']['m'].astype(np.float32),(0,0),3.);f-=.24*lg;ht=BD['heart']['m'].astype(np.uint8);ht=cv2.GaussianBlur((cv2.dilate(ht,np.ones((9,9)))).astype(np.float32),(0,0),3);f+=.17*ht
    n=noise(H,W,3,9)*.012+noise(H,W,1,8)*.012;f+=lg*(.02*np.abs(noise(H,W,2.4,5)));
    ab=np.clip((Y_-338)/26,0,1)*sk;dm=338+16*np.cos((X_-95)/36);f+=.12*np.clip((Y_-dm)/8,0,1)*sk*(np.abs(X_-150)<100);f-=.10*np.exp(-((X_-200)/22)**2-((Y_-372)/16)**2)
    B=np.zeros((H,W),np.float32)
    def line(p,w,a):
        c=np.zeros((H,W),np.float32);q=[np.round(np.array(p)*8).astype(np.int32)];cv2.polylines(c,q,False,1.,w,cv2.LINE_AA,3);i=np.zeros((H,W),np.float32);cv2.polylines(i,q,False,1.,max(1,w-3),cv2.LINE_AA,3);np.maximum(B,c*a-i*a*.45,out=B) if False else B.__iadd__(c*a-i*a*.42)
    for i in range(10):                     # ribs: behind (down and out) then front (up and in)
        y=190+i*17.5;w=[42,60,72,80,85,88,90,90,88,84][i]
        for s in(-1,1):
            line(bez([(150+s*9,y),(150+s*w*.62,y-11),(150+s*w*1.05,y+10),(150+s*w,y+34)],24),6,.20)
            if i<7:line(bez([(150+s*w,y+34),(150+s*w*.86,y+54),(150+s*w*.52,y+56),(150+s*w*.34,y+44)],20),5,.10)
    for s in(-1,1):
        line(bez([(150+s*10,196),(150+s*46,176),(150+s*70,196),(150+s*98,182)],24),7,.30);line(bez([(150+s*118,204),(150+s*128,250),(150+s*140,330),(150+s*146,380)],20),13,.30)
        x,y=150+s*113,196;c=np.zeros((H,W),np.float32);cv2.circle(c,(int(x),int(y)),11,1.,-1,cv2.LINE_AA);B.__iadd__(c*.26)
        line(bez([(150+s*98,182),(150+s*100,230),(150+s*84,270),(150+s*78,232),(150+s*88,204)],24),4,.12)
    for i in range(24):                     # spine
        y=150+i*14.6;c=np.zeros((H,W),np.float32);cv2.rectangle(c,(142,int(y)),(158,int(y+11)),1.,-1);cv2.rectangle(c,(144,int(y+2)),(156,int(y+9)),.62,-1);cv2.line(c,(136,int(y+4)),(164,int(y+4)),.7,3);cv2.circle(c,(150,int(y+6)),2,1.1,-1);B+=c*.20
    f=f+B*(.5+.5*sk);tr=np.exp(-((X_-150)/5.5)**2)*np.clip((Y_-165)/12,0,1)*np.clip((236-Y_)/12,0,1);f-=.15*tr
    hd=np.clip((158-Y_)/14,0,1)*sk;f+=.20*hd
    return f+n
XF=_film()
def disc(f,cx,cy,r,kind,op=1.):
    d=np.hypot(X_-cx,Y_-cy)
    if kind=='coin':return np.where(d<r,np.maximum(f,.965-.03*(d>r-1.5)),f)
    q=np.where(d<r*.80,.975,np.where(d<r*.885,.70,.90));return np.where(d<r,np.maximum(f,q),f)
XFULL=ramp(np.clip(disc(XF,BPT[0],BPT[1],14,'bat'),0,.99),XP,.8);txt(XFULL,(244,160),'L',VT(32),(238,244,244),'mm')
_xb=cv2.warpAffine(XF.astype(np.float32),np.float32([[3.4,0,150-3.4*BPT[0]],[0,3.4,232-3.4*BPT[1]]]),(W,H),flags=cv2.INTER_CUBIC);_xb=np.clip(cv2.GaussianBlur(_xb,(0,0),1.6)*.78+.02*noise(H,W,1,4),0,.62)
CMPX=ramp(np.clip(disc(disc(_xb,92,232,45,'coin'),208,232,45,'bat'),0,.99),XP,.8)
def lightbox(im,t):
    if int(t*30)%47==0:im=np.clip(im.astype(int)+10,0,255).astype(np.uint8)
    y=int((t*70)%(H+80))-40;im=im.copy();k=np.abs(Y_-y)<14;im[k]=np.clip(im[k].astype(int)+9,0,255).astype(np.uint8);return im
def ring(v,p,r,q,c):
    if q<=0:return
    n=int(360*cl(q));cv2.ellipse(v,p,(r,r),-90,0,n,(18,16,24),5);cv2.ellipse(v,p,(r,r),-90,0,n,c,3)
# ------------------------------------------------ scope picture
def scopecam(t):
    q=t-C['out'];im,rr,th=tunnel(t,0,-q*.8);bd=np.maximum(np.abs(((th-2.75+math.pi)%(2*math.pi))-math.pi)/.62,np.abs(rr-94)/44)+.10*np.sin(th*17+rr*.1)+.07*np.sin(rr*.4+th*9);bn=bd<1;l=lum(im);a=ramp(np.clip(l*.62-.02,0,.99),hx('0c0608 1a0c0a 2c160e 442414 60361e 80502e a27248 c49c70'),.9);im[bn]=a[bn];k=(bd>=.88)&(bd<1.0);im[k]=(214,186,150);k=(bd>=1.0)&(bd<1.35)&(DM<(1.35-bd)*2.4);im[k]=np.clip(im[k]*.6+np.array([230,40,40])*.45,0,255).astype(np.uint8)
    g=ss(q,.12,.34);pull=ss(q,.42,.86);px=int(lp(80,150,pull))//4*4;bx,by=lp(150,150,pull)+3*math.sin(t*4),lp(238,262,pull);b=bat(-28+int(10*pull)//2*2,int(24-10*pull)//2*2,-20,px);glow(im,bx+6,by+8,px*.62,(20,4,8),.9,.4);paste(im,*b,bx,by)
    r=np.random.default_rng(5);n=b[1].shape[0]
    for i in range(26):                     # brown residue on the coin
        a_=r.uniform(0,6.28);w=r.uniform(.30,.46)*px;x,y=bx+w*math.cos(a_),by+w*.86*math.sin(a_);s=int(r.integers(2,5)*px/110)+1;im[int(y):int(y)+s,int(x):int(x)+s+1]=(58,34,24) if i%2 else (96,62,40)
    ex,ey=bx+px*.10,by+px*.44;x0,y0=206,440;u=lp(.35,1,g);tx,ty=lp(x0,ex,u),lp(y0,ey,u);J=Image.fromarray(im);d=ImageDraw.Draw(J)
    for w,c in((15,(10,12,18)),(11,(96,106,122)),(5,(168,180,194)),(2,(236,244,250))):d.line((x0,y0,tx+(x0-tx)*.10,ty+(y0-ty)*.10),fill=c,width=w)
    op=lp(17,7,ss(q,.32,.42))
    for s in(-1,1):
        p=[(tx+(x0-tx)*.12,ty+(y0-ty)*.12),(tx+s*op,ty+10),(tx+s*(op-3),ty-14),(tx+s*max(1,op-9),ty-20)]
        for w,c in((9,(10,12,18)),(6,(150,162,178)),(2,(240,246,252))):d.line(p,fill=c,width=w,joint='curve')
    im=np.array(J);R=np.hypot(X_-150,Y_-240);k=R>117;im[k]=(6,6,10);k=(R>114)&(R<=117);im[k]=(40,26,34);k=(R<=114)&(R>84)&(DM<(R-84)/36);im[k]=(im[k]*.5).astype(np.uint8);k=(np.hypot((X_-112)/1.3,(Y_-178))<6)&(DM<.6);im[k]=(255,246,232);return im
def dish(t):
    q=t-C['hrs'];im=PR['dish'].copy();h=0 if q>.22 else 190*(1-(q/.22)**2) if q>0 else 190;b2=0 if not .22<q<.40 else 16*4*((q-.22)/.18)*(1-(q-.22)/.18);y=258-h-b2;px=66
    k=((X_-158-h*.4)/36)**2+((Y_-266-h*.1)/24)**2<1;k&=DM<.75;im[k]=(im[k]*.45).astype(np.uint8);b=Q.battery(Q.rx(-46-(q*700 if h>0 else 14*math.sin(q*50)*max(0,1-(q-.22)/.4)))@Q.ry(10*math.cos(q*44)*max(0,1-q/.7))@Q.rz(20),px);paste(im,*b,152,y)
    if h==0:
        r=np.random.default_rng(5)
        for i in range(20):a=r.uniform(0,6.28);w=r.uniform(.28,.45)*px;x,yy=152+w*math.cos(a),y-2+w*.66*math.sin(a);im[int(yy):int(yy)+2,int(x):int(x)+3]=(58,34,24) if i%2 else (96,62,40)
        for i in range(8):
            z=(q-.22)*(90+i*14);a=i*.8;x,yy=152+z*math.cos(a),266+z*.6*math.sin(a)
            if q<.6 and np.hypot((x-150)/98,(yy-222)/72)<1:im[int(yy):int(yy)+2,int(x):int(x)+2]=(150,200,230)
    return im
# ------------------------------------------------ ambulance shelf with honey
AMB=np.zeros((H,W,3),np.uint8);AMB[:]=ramp(np.clip(.60+.05*noise(H,W,20,3)-.22*(Y_/H)+.16*(1-X_/W),0,.99),hx('1c2c38 34505e 54788a 7ea2b0 aecad2 dcebee f6fbfb'),.8)
for x in(60,240):AMB[:,x:x+2]=(70,96,110);AMB[:,x+2]=(230,242,244)
AMB[300:308]=(196,60,56);AMB[308:310]=(110,24,34);AMB[312:315]=(214,170,60)
WN=(Y_>46)&(Y_<172)&(X_>26)&(X_<274);WR=(Y_>38)&(Y_<180)&(X_>18)&(X_<282);AMB[WR]=(40,52,64);k=(Y_>40)&(Y_<44)&(X_>20)&(X_<280);AMB[k]=(150,172,184)
def amb(t,sp):
    im=AMB.copy();sky=ramp(np.clip(.12+.55*np.clip((Y_-46)/126,0,1)**1.6,0,.99),hx('0a1028 141c42 26305e 44487c 74608e b07c8c'),.9);im[WN]=sky[WN]
    for L,(v,c,hh) in enumerate(((60,(22,26,50),70),(150,(12,14,30),44))):    # city goes past
        off=t*v
        for i in range(-1,9):
            w=44+L*14;x0=int(i*w-off%w);j=int(off//w)+i;r=np.random.default_rng(j*7+L*999+5000);h=int(hh*r.uniform(.5,1.2));a,b=max(26,x0),min(274,x0+w-5)
            if b<=a:continue
            im[172-h:172,a:b][WN[172-h:172,a:b]]=c
            for yy in range(172-h+5,168,8):
                for xx in range(x0+4,x0+w-9,8):
                    if 27<xx<270 and r.random()<.45:im[yy:yy+3,xx:xx+3]=(255,214,120) if r.random()<.8 else (160,214,255)
    for i in range(4):
        x=int(330-(t*420+i*95)%400);a,b=max(27,x),min(273,x+26)
        if b>a:im[150+i*3%9:152+i*3%9,a:b]=(255,236,190)
    f=.5+.5*math.sin(t*9);e=WN&(DM<.20*f)&(X_>150);im[e]=(255,70,70);e=WN&(DM<.20*(1-f))&(X_<=150);im[e]=(80,130,255)
    jy=int(round(1.0*math.sin(t*23)+.6*math.sin(t*41)));J=PR['jar'];m=np.roll(J['m'],jy,0);a=np.roll(J['im'],jy,0);im[m]=a[m]
    q=sp;k0=ss(q,.1,.55);k1=ss(q,.75,1.25);sx,sy=lp(lp(290,150,k0),196,k1)-40*0,lp(lp(150,196,k0),170,k1);jx,jyy=PR['jpix']
    dip=ss(q,.0,.45)*(1-ss(q,.62,1.05));x=lp(330,jx+48,ss(q,-.2,.4));x=lp(x,jx+104,k1);y=lp(150,206,dip);tilt='sp0' if q<1.35 else 'sp1' if q<1.6 else 'sp2';s=PR[tilt]
    M_=s['m'];A=np.zeros((H,W),bool)
    if dip>.55 and q<1.0:
        tmp=im.copy();paste(tmp,s['im'],M_,x+30,y);keep=(np.abs(X_-jx)>=64)|(Y_<jyy+jy+10*np.sqrt(np.clip(1-((X_-jx)/64)**2,0,1)));im[keep]=tmp[keep]
    else:paste(im,s['im'],M_,x+30,y)
    lx,ly=x+30-150+s['lip'][0],y-150+s['lip'][1]
    if q>1.2:
        n=1 if q<1.35 else 3 if q<1.6 else 6;L=int(min(1,(q-1.2)/.2)*(H));ytop=int(ly+ (4 if tilt!='sp2' else 0));yb=int(min(jyy+4+jy,ytop+L*.4)) if q<1.5 else int(min(jyy+4+jy,ytop+400))
        for yy in range(ytop,yb):
            w=max(1,int(n*(.7+.3*math.sin(yy*.12-t*16))));xx=int(lx+1.2*math.sin(yy*.07-t*5));im[yy,xx-w-1:xx+w+2]=(130,66,10);im[yy,xx-w:xx+w+1]=(240,160,36);im[yy,xx-w]=(255,226,130)
        cv2.ellipse(im,(int(lx),yb),(n+4,2),0,0,360,(255,214,110),-1)
    return im
# ------------------------------------------------
c=C;AMBER=(230,150,30);BLUE=(60,150,230)
CK=['why','two','swal','walls','leak','cook','aorta','xray','look','wait','out','hrs','over','honeyin','dead'];c['honeyin']=c['way']-.02
T2=lambda t,k,d=0.:t-c[k]-d
def frame(t):
    a,k=stage(t);b_,k_=cl(a),k
    if t<c['why']:
        im=toys(t,t,.80,1.21);dx,dy=shake(t-.16,4);v,p=view(im,*keys(t,[(0,(148+dx,268+dy,1.42)),(.5,(150+dx,280+dy,1.62)),(1.05,(160,292,1.62)),(c['why'],(170,300,1.45))]))
        LB(v,t,.10,c['why']-.02,"IT'S FLAT.","IT'S DEAD.",None,AMBER)
        if .62<t<1.06:pass
    elif t<c['two']:
        q=t-c['why'];v,p=view(body(t,None,ss(q,0,.6)),*keys(q,[(0,(150,262,1.12)),(c['two']-c['why'],(151,232,2.0))]));LB(v,t,c['why']+.12,c['two']-.05,'WHY IS IT BURNING','A HOLE IN HER?',None,RED)
    elif t<c['swal']:
        im,pp=palm(t,t-c['two']);v,p=view(im,*keys(t,[(c['two'],(150,262,1.12)),(c['swal'],(pp[0],pp[1]+10,1.42))]));LB(v,t,c['two']+.05,c['coin']-.03,"SHE'S TWO",'',None,BLUE);LB(v,t,c['coin'],c['swal']-.05,'IT LOOKS LIKE','A COIN',None,AMBER)
    elif t<c['walls']:
        u=ss(t,c['swal']+.15,c['stop']+.12)**.9;st=t>c['stop']+.12;im=body(t,None if st else u,0);dx,dy=shake(t-c['stop']-.12,5);v,p=view(im,*keys(t,[(c['swal'],(150,215,1.2)),(c['stop'],(150+dx,215,1.25)),(c['pipe'],(150+dx,228+dy,1.7)),(c['walls'],(151,226,2.1))]))
        if st:
            q=t-c['stop']-.12;R=int(16+34*min(1,q*2.5));z=p(*BPT)
            if q<.45:cv2.circle(v,z,int(R*1.4),(255,244,214),2)
        LB(v,t,c['swal']+.08,c['stop']+.05,'SHE SWALLOWED IT','',None,AMBER);LB(v,t,c['stop']+.14,c['pipe']-.02,'IT STOPPED HERE','',p(BPT[0],BPT[1]+10),RED);LB(v,t,c['pipe']+.02,c['walls']-.04,'THE FOOD PIPE','',p(*PTH[int(len(PTH)*min(.95,UB+.09))]),RED)
    elif t<c['leak']:
        sq=ss(t,c['walls']+.15,c['walls']+1.0);cu=ss(t,c['circ']+.1,c['circ']+.62);al=ss(t,c['turns']-.1,c['turns']+.8);im=sec(t,sq,a if t>c['edge'] else 0,cu,al,ss(t,c['wet']-.3,c['wet']+.4))
        dx,dy=shake(t-c['walls']-.95,4);f=t-c['circ']-.6
        v,p=viewS(im,*keys(t,[(c['walls'],(232+dx,250,1.12)),(c['wet'],(232+dx,250+dy,1.3)),(c['circ'],(232,236,1.42)),(c['circ']+.7,(232,170,1.5)),(c['cur']+.4,(232,150,1.75)),(c['edge'],(226,156,1.8)),(c['turns'],(206,168,2.3)),(c['like']+.5,(204,176,2.2)),(c['leak'],(208,210,1.6))]))
        if 0<=f<.16:v=flash(v,f+.04)
        if t>c['circ']+.55:hud(v,t,b_*.9+(.03 if t>c['turns'] else 0),k_,c['circ']+.55)
        LB(v,t,c['walls']+.25,c['wet']-.03,'BOTH WALLS','TOUCH IT',None,RED);LB(v,t,c['wet']+.03,c['circ']-.03,'AND THE WALLS','ARE WET',p(SX+20,300),BLUE);LB(v,t,c['circ']+.04,c['cur']-.04,'SO THE CIRCUIT','CLOSES',None,BLUE);LB(v,t,c['cur'],c['edge']-.03,'A TINY CURRENT','RUNS THROUGH HER',None,BLUE);LB(v,t,c['edge']+.03,c['turns']+.25,'AT ONE EDGE...','',p(SX-19,163),AMBER);LB(v,t,c['turns']+.30,c['like']+.05,'WATER CHANGES','',p(SX-24,170),(120,180,20));LB(v,t,c['like']+.09,c['leak']-.05,'NOW IT ACTS LIKE','DRAIN CLEANER',None,(120,180,20))
    elif t<c['cook']:
        v,p=view(macro(t),150,238,lp(1.12,1.26,ss(t,c['leak'],c['cook'])));q=t-c['leak']
        for ky,s,y in(('leak','LEAKING?',34),('sharp','SHARP?',352)):
            if t>c[ky]:
                j=t-c[ky];w=196;yy=int(lp(y-24 if y<200 else y+24,y,ss(j,0,.12)));x=(VW-w)//2;v[yy+4:yy+58,x+4:x+w+4]=(10,8,14);v[yy-2:yy+56,x-2:x+w+2]=(18,16,24);v[yy:yy+54,x:x+w]=CREAM[yy:yy+54,x:x+w];txt(v,(136,yy+26),s,VT(48),(22,18,30),'mm');cross(v,j-.42,x,yy,w,54)
    elif t<c['aorta']:
        im=sec(t,None,a,1,1-.3*ss(t,c['behind'],c['wind']),.5);v,p=viewS(im,*keys(t,[(c['cook'],(222,226,1.35)),(c['every']-.2,(196,236,1.75)),(c['behind'],(186,240,1.8)),(c['wind']-.15,(168,244,1.8)),(c['wind']+.25,(112,244,1.25)),(c['aorta'],(108,244,1.25))]));hud(v,t,b_*.95,k_)
        LB(v,t,c['cook']+.10,c['every']-.05,"IT'S COOKING",'THE WALL',p(SX-34,250),RED);LB(v,t,c['every']+.0,c['behind']-.05,'A COIN EVERYONE','CALLS DEAD',None,AMBER);LB(v,t,c['behind']+.10,c['wind']-.06,'RIGHT BEHIND','THAT WALL?',None,RED);LB(v,t,c['wind'],c['aorta']-.04,'THE WINDPIPE','',p(60,262),BLUE)
    elif t<c['xray']:
        q=(t-c['aorta'])/(c['xray']-c['aorta']);im,bp=med(t,q,0,1);v,p=view(im,*keys(t,[(c['aorta'],(165,250,1.12)),(c['xray'],(160,262,1.3))]));hud(v,t,.95,k_);LB(v,t,c['aorta']+.12,c['xray']-.04,'AND THE BIGGEST','ARTERY',p(*((118,262) if q<.5 else (104,262))),RED)
    elif t<c['look']:
        v,p=view(lightbox(XFULL,t),*keys(t,[(c['xray'],(150,262,1.12)),(c['xray']+.5,(150,255,1.2)),(c['look'],(151,222,2.9))]));LB(v,t,c['xray']+.10,c['look']-.05,'ON THE X-RAY IT','LOOKS LIKE A COIN',None,AMBER)
    elif t<c['wait']:
        z=lp(1.12,1.16,ss(t,c['look'],c['rings']));v,p=view(lightbox(CMPX,t),150,240,z);A,B=p(92,232),p(208,232);tag(v,A[0],150-36,'COIN');tag(v,B[0],150-36,'BATTERY',(22,18,30),(255,196,80),(18,16,24));q=t-c['rings'];r=45*z;pl=1 if q<.9 or int(t*5)%2 else 0
        if pl:ring(v,B,int(r+1),(q-.02)/.28,(255,120,60));ring(v,B,int(r*.80),(q-.32)/.28,(60,200,230))
        LB(v,t,c['look']+.06,c['rings']-.03,'LOOK CLOSER','',None,BLUE);LB(v,t,c['rings']+.02,c['wait']-.05,'TWO RINGS,','NOT ONE',None,RED)
    elif t<c['out']:
        v,p=view(body(t,None,1),*keys(t,[(c['wait'],(150,238,1.35)),(c['out'],(150,232,1.55))]));v=(v*.62).astype(np.uint8);x=card(v,t-c['wait']-.02,'WAIT FOR IT','TO PASS',56);cross(v,t-c['wait']-.62,*x)
        if t>c['vomit']:x=card(v,t-c['vomit'],'MAKE HER','VOMIT',300);cross(v,t-c['vomit']-.40,*x)
    elif t<c['hrs']:
        v,p=view(scopecam(t),*keys(t,[(c['out'],(150,240,1.12)),(c['hrs'],(150,250,1.2))]));LB(v,t,c['out']+.06,c['hrs']-.04,'GET IT OUT','',None,GRN)
    elif t<c['over']:
        q=t-c['hrs'];dx,dy=shake(q-.22,4);v,p=view(dish(t),150+dx,262+dy,1.14);dial(v,135,82,40,lp(.60,.80,ss(q,0,.24)),(70,210,150) if q>.24 else (255,150,60));LB(v,t,c['hrs']+.05,c['over']-.04,'WITHIN 2 HOURS','',None,GRN)
    elif t<c['honeyin']:
        v,p=view(amb(t,t-c['ready']-.15),*keys(t,[(c['over'],(150,215,1.12)),(c['ready'],(150,222,1.14)),(c['honey']+.3,(128,218,1.4)),(c['honeyin'],(122,220,1.5))]));LB(v,t,c['over']+.08,c['ready']-.03,'OVER 1 YEAR OLD','',None,AMBER);LB(v,t,c['ready']+.03,c['honey']-.03,'SCOPE TEAM NOT','READY YET?',None,AMBER);LB(v,t,c['honey']+.02,c['honeyin']-.03,'HONEY','EVERY 10 MINUTES',None,AMBER)
    elif t<c['dead']:
        q=t-c['honeyin'];im=sec(t,None,.86,.55,.25,0,ss(q,-.1,.75),ss(t,c['never']+.05,c['never']+.75));v,p=viewS(im,*keys(t,[(c['honeyin'],(222,190,1.35)),(c['never'],(224,230,1.25)),(c['dead'],(228,170,1.35))]));LB(v,t,c['honeyin']+.05,c['never']-.03,'ON THE WAY','TO THE SCOPE',None,AMBER);LB(v,t,c['never']+.05,c['dead']-.04,'IT NEVER REPLACES','THE SCOPE',None,RED)
    else:
        e=DUR-t;im=FL['im'].copy()
        if e>.20:
            q=t-c['only'];hot=ss(q,0,.3)
            if hot>0:glow(im,BX,BYY,54,(255,130,40),.5*hot*(.8+.2*math.sin(t*12)),1.,None,1.,.75)
            floorbat(im,9)
            if hot>0:
                for i in range(5):an=i*1.257+t*2.2;spark(im,BX+23*math.cos(an),BYY+15*math.sin(an),t,i,2,12,(90,200,255))
        else:floorbat(im,.16*(e/.20)) if e>0 else None
        v,p=view(im,*keys(t,[(c['dead'],(150,286,1.30)),(DUR-.3,(147,294,1.95)),(DUR,(148,268,1.42))]));LB(v,t,c['dead']+.06,c['only']-.03,'A DEAD BATTERY','',None,AMBER);LB(v,t,c['only']+.02,DUR-.22,'IT ONLY LOOKS','DEAD',None,RED)
    return cuts(v,t,C,CK)
if __name__=='__main__':main('battery',frame,DUR,sys.argv)
