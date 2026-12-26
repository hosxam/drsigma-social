import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/chickenwire')
from kit import *
HERE='/home/claude/px/vid/chickenwire/'
C,DUR=cues('chickenwire',dict(two=('two weeks',0,0.),bad=('a bad',0,-.10),din=('dinner',0,0.),today=('today',0,-.08),climb=('climb the',0,0.),what=('what does',0,-.10),stom=('stomach',0,-.02),legq=('legs',0,-.05),germ=('the germ',0,-.10),coat=('wore a',0,0.),like=('and that coat',0,-.08),own=('like his',0,0.),
 body=('his body',0,-.08),against=('against it',0,0.),clear=('they cleared',0,-.02),then=('then they',0,-.10),nerve=('a nerve',0,-.10),wrap=('wrapped in',0,-.03),gaps=('tiny gaps',0,-.05),sig=('the signal',0,-.10),now=('now antibodies',0,-.08),sit=('sit in',0,0.),short=('and the signal',0,-.03),falls=('falls short',0,0.),
 toes=('first tingling',0,-.10),legs=('then his',0,-.02),arms=('then his',1,-.02),its=('its climbing',0,-.02),anx=('just anxious',0,-.10),tap=('tap his',0,0.),noth=('nothing',0,-.05),anx2=('an anxious',0,-.10),kick=('still kicks',0,0.),xc=('still kicks',0,.30),cw=('climbing weakness',0,-.10),lost=('and lost',0,.05),gbs=('thats guillain',0,-.08),hosp=('hospital today',0,-.10),
 because=('because',0,-.10),fail0=('muscles that',0,0.),oxy=('and his oxygen',0,-.06),fail=('while they',0,0.),meas=('so measure',0,-.10),blow=('he can blow',0,-.02),again=('again and',0,-.05),again2=('again',1,0.),treat=('with treatment',0,-.10),most=('most people',0,-.08),better=('much better',0,0.),months=('over months',0,-.05),never=('it was',0,-.10),dinner=('it was',1,-.10)),tail=1.05)
c=C;A=lambda n:pickle.load(open(HERE+f'a/{n}.pkl','rb'))
HK,RISE,WD,KN,BL,WR,CHS=[A(n) for n in('hook','rise','wide','knee','blow','ward','chest')];FR=A('front')[0];NV=A('nerve');GM=A('germ');AB=A('abs');PLT=A('plate');PRP=A('props');GUT=A('gut')
TL=np.tile(B8+.5,(66,38))[:H,:W];X,Y=X_,Y_;TV=TL[:VH,:VW];XV,YV=X[:VH,:VW],Y[:VH,:VW]
CYN=(50,170,200);RD=(255,74,88);GN=(70,240,170);YL=(255,214,70)
def edge2(v,x0,y0,x1,y1,bg=(8,20,28),top=None):
    v[max(0,y0+3):y1+3,x0+3:x1+3]=(6,6,10);v[max(0,y0-2):y1+2,x0-2:x1+2]=(18,16,24);v[max(0,y0):y1,x0:x1]=bg
    if top is not None:v[max(0,y0):y0+2,x0:x1]=top
def glow(im,x,y,r,k,col=(255,210,80),yy=None):
    if k<=0:return
    h,w=im.shape[:2];a,b,e,f=max(0,int(y-3*r)),min(h,int(y+3*r)+1),max(0,int(x-3*r)),min(w,int(x+3*r)+1)
    if b<=a or f<=e:return
    q=np.exp(-((X_[a:b,e:f]-x)**2+(Y_[a:b,e:f]-y)**2)/(2.*r*r))*k;m=TL[a:b,e:f]*.92<q;s=im[a:b,e:f];s[m]=np.clip(s[m]*.5+np.array(col)*.58,0,255).astype(np.uint8)
def px_(im,x,y,r,col):
    x,y=int(round(x)),int(round(y));im[max(0,y-r):max(0,y+r+1),max(0,x-r):max(0,x+r+1)]=col
def paste(im,d,x,y):
    """sprite centre at x,y, no scaling (fast)"""
    h,w=d['m'].shape;x0,y0=int(round(x-w/2)),int(round(y-h/2));a,b=max(0,-y0),min(h,im.shape[0]-y0);e,f=max(0,-x0),min(w,im.shape[1]-x0)
    if b<=a or f<=e:return
    m=d['m'][a:b,e:f];im[y0+a:y0+b,x0+e:x0+f][m]=d['im'][a:b,e:f][m]
# ------------------------------------------------ the score : a small body, the weakness line climbing it
def level(t):
    K=[(0,-.93),(c['toes']+.1,-.93),(c['toes']+.45,-.84),(c['legs'],-.82),(c['legs']+.55,-.02),(c['arms'],.0),(c['arms']+.5,.24),(c['its']+.4,.30),(c['because'],.30),(c['oxy'],.36),(c['meas'],.38),(c['most'],.38),(c['months']+.25,-.80),(DUR,-.93)]
    return float(np.interp(t,[a for a,_ in K],[b for _,b in K]))
yF=lambda Yb:260-(Yb*np.cos(np.radians(2)))*FR['s']
_l=(FR['im']@np.array([.3,.59,.11]))/255.;_sm=FR['m'];_G=ramp(np.clip(_l*1.0+.10,0,.99),hx('06202a 0a3440 124a56 1c6470 2a808a 409ca2 66bab8 98d6cc'),.8);_R=ramp(np.clip(_l*1.0+.12,0,.99),hx('28040e 480a18 6e1424 942232 b83a42 d65c58 ee8878 fcbaa0'),.8)
_e=_sm&~(cv2.erode(_sm.astype(np.uint8),np.ones((3,3)))>0);NVm=FR['in']['n'][1];NVi=FR['in']['n'][0]
def ic():
    s=.215;f=lambda a,i=cv2.INTER_AREA:cv2.resize(a,None,fx=s,fy=s,interpolation=i);m=f(_sm.astype(np.float32))>.45;return f(_G),f(_R),m
IG,IR,IM=ic();ys_,xs_=np.nonzero(IM);IB=(ys_.min(),ys_.max()+1,xs_.min(),xs_.max()+1);IG,IR,IM=[q[IB[0]:IB[1],IB[2]:IB[3]] for q in(IG,IR,IM)]
def score(v,t,t0=None):
    u=1. if t0 is None else ss(t,t0,t0+.2)
    if u<=0:return
    h,w=IM.shape;x1=VW-12;x0=x1-w-12;y0=int(lp(-140,26,u));y1=y0+h+12
    if y1<8:return
    edge2(v,x0,y0,x1,y1,(8,22,30),RD);ly=int(round((yF(level(t))*.215)-IB[0]));Yr=np.arange(h)[:,None];r=IM&(Yr>=ly);a=max(0,-(y0+6));s=v[y0+6+a:y0+6+h,x0+6:x0+6+w];g=IM[a:];s[g]=IG[a:][g];s[r[a:]]=IR[a:][r[a:]]
    yy=y0+6+max(-3,min(h+2,ly))
    if yy>2:v[yy-1:yy+2,x0+1:x1-1]=(60,6,18);v[yy,x0+1:x1-1]=(255,120,110) if int(t*4)%2 else (255,190,160)
# ------------------------------------------------ stairs
def stair(d):return d['im'].copy()
def motes(im,t,n=16,col=(255,226,160)):
    r=np.random.default_rng(2)
    for i in range(n):
        x=(r.uniform(0,W)+t*r.uniform(4,9)+6*math.sin(t*.8+i))%W;y=(r.uniform(0,H)-t*r.uniform(5,12))%H
        if (t*.7+i*.37)%1<.7:im[int(y),int(x)]=col
# ------------------------------------------------ the table and the calendar
def tablebg():
    n=noise(H,W,1.2,3);u=(X+Y*.0)/26.;q=(np.abs(u-np.round(u))<.10)*.10+(np.abs((Y/26.)-np.round(Y/26.))<.10)*.10+.06*np.sin(X*2.2)*np.sin(Y*2.2);v=.30+.03*n+q+.34*np.exp(-(((X-110)/150)**2+((Y-190)/200)**2));im=ramp(np.clip(v,0,.99),hx('1a0a1e 2e1230 481c42 66284e 863a58 a65464 c47674 de9e8c f2c8ae'),.8)
    k=(((X-158)/136)**2+((Y-296)/84)**2)<1;k&=TL<.75;im[k]=(im[k]*.42).astype(np.uint8);return im
TBG=tablebg();TBP=TBG.copy();put(TBP,PLT['im'],PLT['m'],150,280,.97)
def table(t):
    im=TBP.copy();r=np.random.default_rng(3)
    for i in range(3):                                      # warm steam
        for j in range(26):
            q=(j/26+t*.35+i*.3)%1;x=120+i*34+9*math.sin(q*7+t*1.5+i);y=236-q*110
            if r.random()<.8*(1-q):im[int(y):int(y)+2,int(x):int(x)+2]=np.clip(im[int(y):int(y)+2,int(x):int(x)+2]*.6+92,0,255).astype(np.uint8)
    return im
def calendar(v,t,k,y=34,x=128,lab=True):
    """k 0 today .. 1 fourteen days earlier"""
    w,h=128,112;edge2(v,x,y,x+w,y+h,(246,241,226));v[y:y+24,x:x+w]=(198,44,52);v[y+22:y+24,x:x+w]=(140,20,34)
    for i in(24,64,104):v[y-6:y+6,x+i-2:x+i+3]=(18,16,24);v[y-5:y+5,x+i-1:x+i+2]=(190,200,210)
    p=24-14*k
    for i in range(28):
        a,b=i%7,i//7;X0,Y0=x+7+a*17,y+30+b*20;v[Y0:Y0+15,X0:X0+13]=(214,204,182) if i!=24 else (236,190,120);v[Y0:Y0+2,X0:X0+13]=(176,164,144)
        if p<i<=24:v[Y0+6:Y0+9,X0+2:X0+11]=(200,120,90)
    i=int(round(p));a,b=i%7,i//7;X0,Y0=x+13+a*17,y+37+b*20;cv2.circle(v,(X0,Y0),10,(18,16,24),4);cv2.circle(v,(X0,Y0),10,(224,40,56),2)
# ------------------------------------------------ gut and germ
GUTB=np.zeros((H,W,3),np.uint8);GUTB[:]=ramp(np.clip(.25+.10*noise(H,W,20,2)+.5*np.exp(-((X-150)**2+(Y-260)**2)/(2*90**2)),0,.99),hx('16040f 240818 340e22 481830 5e2640 763850'),.9)
def gut(t):
    s=1.02+.02*math.sin(t*1.7);im=GUTB.copy();r=np.random.default_rng(9)
    for i in range(70):
        x=(r.uniform(0,W)+t*r.uniform(-14,14))%W;y=(r.uniform(0,H)+t*r.uniform(10,30))%H;c_=[(236,170,90),(250,214,150),(170,110,70)][i%3];px_(im,x,y,int(i%3==0),c_)
    put(im,GUT['im'],GUT['m'],150,260,s,1.2*math.sin(t*1.1));return im
def germ(im,t,x,y,sc=1.,rot=0.,al=None):d=GM[int(t*14)%10];put(im,d['im'],d['m'],x,y,sc,rot,al)
def ab(im,x,y,i,big=True):paste(im,AB['b' if big else 's'][int(i)%12],x,y)
# docking places on the germ sprite (offsets from its centre, clock step so that the arms face it)
def docks():
    """twelve points on the outline of the germ (without its tail), with the outward normal"""
    m=cv2.morphologyEx((GM[0]['mat']>0).astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9)));m=cv2.GaussianBlur((m*255).astype(np.uint8),(0,0),6)>120;K=max(cv2.findContours(m.astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=len)[:,0].astype(float);n=len(K);L=[]
    for q in range(12):
        i=int((q+.4)*n/12);T_=K[(i+9)%n]-K[i-9];T_/=np.linalg.norm(T_)+1e-9;N_=np.array([T_[1],-T_[0]]);a,b=(K[i]+N_*12).astype(int);
        if m[min(299,max(0,b)),min(299,max(0,a))]:N_=-N_
        L.append((K[i][0]-150+N_[0]*21,K[i][1]-150+N_[1]*21,N_[0],N_[1]))
    return L
DOCK=docks();KD=int(np.argmax([d[1]-abs(d[0])*.4 for d in DOCK]))
def ang(dx,dy):
    """clock index of an antibody whose open arms look along (dx,dy) on screen; the sprites turn anticlockwise by 30 a step"""
    return int(round(math.degrees(math.atan2(-dx,-dy))/30))%12
# ------------------------------------------------ the nerve
NH=NV['im'].shape[0];NOD=NV['nodes'];PTH=NV['path']
def nbg():
    h=NH;n=noise(h,W,3,4);n2=noise(h,W,30,5);yy,xx=np.mgrid[0:h,0:W].astype(float);v=.20+.05*n2+.02*n
    for x0,w,a,ph in((40,20,.20,.4),(258,24,.24,2.1),(8,15,.14,4.),(294,14,.14,1.2)):
        x=x0+9*np.sin(yy*.009+ph);d=np.abs(xx-x)/w;seg=((yy+ph*60)%170)/170;g=np.where((seg>.93),.38,1.);v+=a*np.clip(1-(d/g)**2,0,1)*(.8+.2*np.sin(yy*.3)*0+.2*(1-np.clip((xx-x)/w,-1,1)))
    for i in range(26):
        r=np.random.default_rng(i);x=r.uniform(-20,320)+14*np.sin(yy*.012*r.uniform(.6,1.6)+r.uniform(0,6));v+=.09*(np.abs(xx-x)<1.2)
    b=np.tile(B8,(h//8+1,W//8+1))[:h,:W];p=hx('020c0c 04181a 08282a 0e3a3a 164e4a 20645a 327e6c 509a82');return p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+b*.8),0,len(p)-1).astype(int)]
NB=nbg()
def nerve(oy,t):
    oy=int(cl(oy,0,NH-H));im=NB[oy:oy+H].copy();m=NV['m'][oy:oy+H];s=np.roll(np.roll(m,9,0),7,1);im[s]=(im[s]*.5).astype(np.uint8);im[m]=NV['im'][oy:oy+H][m];r=np.random.default_rng(3)
    for i in range(16):
        x=(r.uniform(0,W)+5*math.sin(t+i))%W;y=(r.uniform(0,NH)+t*r.uniform(4,16)-oy)%H;px_(im,x,y,0,(120,190,170))
    return im
def hop(a,b,q,side=1):
    """arc through the fluid from gap a to gap b, q 0..1 (strip coordinates)"""
    (x0,y0),(x1,y1)=a,b;e=q;return x0+(x1-x0)*e+side*84*math.sin(math.pi*e)**.8,y0+(y1-y0)*e
def spark(im,x,y,t,k=1.,r=9):
    glow(im,x,y,r*1.6,.75*k,(255,196,60))
    for i in range(8):
        a=i*math.pi/4+t*3;l=r*(1.5 if i%2 else .9)*k;cv2.line(im,(int(x),int(y)),(int(x+math.cos(a)*l),int(y+math.sin(a)*l)),(255,226,110),1)
    cv2.circle(im,(int(x),int(y)),max(1,int(4*k)),(255,250,214),-1)
def signal(im,oy,s,t,upto=99.,side=1):
    """s = hop number along the gaps (float); a resting pause on every gap, then the jump"""
    n=int(math.floor(s));q=s-n
    if n<0 or n>=len(NOD)-1:return
    e=cl((q-.30)/.70);a,b=NOD[n],NOD[n+1];e=min(e,upto)
    for i in range(16):
        g=e-i*.028
        if g>0 and e<1:x,y=hop(a,b,g,side);r=max(0,3-i//4);px_(im,x,y-oy,r,[(255,250,214),(255,226,110),(248,176,50),(200,104,36)][min(3,i//4)])
    if e<=0:spark(im,a[0],a[1]-oy,t,.7+.5*ss(q,0,.2));return a
    x,y=hop(a,b,e,side);spark(im,x,y-oy,t,.9,7);glow(im,a[0],a[1]-oy,14,.6*(1-e));return x,y
# antibodies sitting on the knobs of one gap
SEAT=[(-31,-15),(31,-12),(-34,7),(33,12),(-22,-1),(20,2),(2,-6)]
def seated(im,oy,node,t,k,n=7,away=0.,seed=0):
    x0,y0=NOD[node]
    for i in range(n):
        a,b=SEAT[i];r=np.random.default_rng(seed*50+node*10+i);q=cl(k*1.5-i*.07);q=q*q*(3-2*q);sx=(-1 if a<0 else 1);far=np.array([x0+sx*r.uniform(120,190),y0+r.uniform(-120,120)]);home=np.array([x0+a*1.08,y0+b]);
        p=far*(1-q)+home*q+np.array([0,14*math.sin(q*math.pi)])
        if away>0:z=cl(away*1.6-i*.08);z=z*z;p=p+np.array([sx*150*z+10*math.sin(t*4+i)*z,170*z])
        w=(1-q)+away;j=ang(-sx,0) if i<4 else ang(-sx*.6,.8 if i%2 else -.8);j=int(round(j+(math.sin(t*3+i)*2.4+3)*min(1,w)));ab(im,p[0],p[1]-oy+.8*math.sin(t*5+i),j,i<4 or True)
# ------------------------------------------------ big body
BBG=bgd('030c12 06161e 0a222c 10303a 183f48',4,(150,230,130))
def bigbody(t,lev,al=1.,pulse=True,shiftx=0):
    im=BBG.copy();
    for yy in range(0,H,26):im[yy]=np.clip(im[yy].astype(int)+10,0,255)
    ly=yF(lev);up=_sm&(Y<ly);dn=_sm&(Y>=ly);g=TL<.92;im[up]=(_G[up]*.78).astype(np.uint8);im[dn]=(_R[dn]*.80).astype(np.uint8);o=_e;im[o&(Y<ly)]=(120,226,214);im[o&(Y>=ly)]=(255,120,112)
    nm=NVm;o=cv2.dilate(nm.astype(np.uint8),np.ones((3,3)))>0;im[o&~nm]=(8,12,20);a=nm&(Y<ly);im[a]=NVi[a];b=nm&(Y>=ly);im[b]=(NVi[b]*np.array([.46,.34,.40])).astype(np.uint8)
    if pulse:                                               # signals run down the wires and die at the line
        for k in range(3):
            q=((t*.95+k/3)%1);yp=60+q*430;m=nm&(np.abs(Y-yp)<4)&(Y<ly);im[m]=(255,255,220)
            if yp<ly:
                yx=np.nonzero(m)
                if len(yx[0]):
                    for x_ in np.unique(yx[1]//22):s=yx[1]//22==x_;glow(im,yx[1][s].mean(),yp,5,.8)
    return im
def line_(v,p,lev,t):
    _,y=p(150,yF(lev));y=int(y)
    if 4<y<VH-4:
        k=(np.abs(YV-y)<7)&(TV*7>np.abs(YV-y)+1.);v[k]=(v[k]*.4+np.array([150,26,40])).clip(0,255).astype(np.uint8);v[y-2:y+2]=(70,6,20);v[y-1:y+1]=(255,150,130)
def tingle(im,t,k):
    r=np.random.default_rng(int(t*12))
    for s in(-1,1):
        for i in range(int(16*k)):
            x,y=150+s*(46)+r.normal(0,14),yF(-.885)+r.normal(-2,7);cv2.line(im,(int(x)-2,int(y)),(int(x)+2,int(y)),(255,236,130),1);cv2.line(im,(int(x),int(y)-2),(int(x),int(y)+2),(255,236,130),1)
# ------------------------------------------------ gauges
def oxy(v,t,t0,x=14,y=26):
    u=ss(t,t0,t0+.18)
    if u<=0:return
    y=int(lp(-60,y,u));w,h=134,56;edge2(v,x,y,x+w,y+h,(8,26,30),GN)
    if y>0:
        txt(v,(x+8,y+4),'OXYGEN',VT(32),(170,214,214));txt(v,(x+w-8,y+27),'98',VT(32),GN,'ra');P=[(x+8+i,int(y+42-9*max(0,math.sin((i/22.-t*1.5)*2*math.pi))**2-3*max(0,math.sin((i/22.-t*1.5)*2*math.pi+1.6)))) for i in range(78)];cv2.polylines(v,[np.array(P,np.int32)],False,GN,2)
BLW=[(c['meas']+.42,.92),(c['blow']+.55,.66),(c['again2']+.0,.38)]
def airout(v,t,t0,x=14,y=252):
    u=ss(t,t0,t0+.18)
    if u<=0:return
    x=int(lp(-160,x,u));w,h=134,104
    if x<0:return
    edge2(v,x,y,x+w,y+h,(28,12,20),RD);txt(v,(x+8,y+4),'AIR OUT',VT(32),(255,190,180));b0,b1=y+h-9,y+36
    v[b0:b0+2,x+8:x+w-8]=(120,70,80)
    for i,(tb,f) in enumerate(BLW):
        q=ss(t,tb,tb+.42);xx=x+14+i*38;v[b1:b0,xx:xx+28]=(46,20,30);hh=int((b0-b1)*f*q);cc=[(255,206,90),(255,146,70),(255,74,88)][i]
        if hh>0:v[b0-hh:b0,xx:xx+28]=cc;v[b0-hh:b0-hh+3,xx:xx+28]=tuple(min(255,z+70) for z in cc);v[b0-hh:b0,xx+25:xx+28]=tuple(int(z*.65) for z in cc)
        if i and t>tb+.1:
            pb=int(b0-(b0-b1)*BLW[i-1][1]);k=int(38*ss(t,tb+.1,tb+.4));v[pb:pb+2,xx-10:xx-10+k:3]=(255,240,220)
def months(v,t,k,x=14,y=26):
    """a pile of month pages: one flies off after the other"""
    for i in range(4,-1,-1):
        q=cl(k*5-i)
        if q>=1:continue
        a=q*q;X0,Y0=int(x+a*70),int(y-a*150);w,h=84,74
        if Y0<-h:continue
        s=np.zeros((h+10,w,3),np.uint8);s[:]=(246,241,226);s[:20]=[(198,44,52),(214,120,40),(60,130,90),(50,110,180),(120,70,160)][i]
        for d in range(20):a_,b_=d%5,d//5;s[27+b_*13:35+b_*13,8+a_*14:18+a_*14]=(204,194,172)
        y0=max(0,Y0);edge2(v,X0,y0,X0+w,Y0+h,(246,241,226)) if Y0+h>y0 else None;v[y0:Y0+h,X0:X0+w]=s[y0-Y0:h]
def tickmark(v,x,y,k,col=(46,200,120)):
    if k>0:
        a,b,d=(x,y),(x+8,y+9),(x+24,y-12);e=(int(lp(a[0],b[0],cl(k*2))),int(lp(a[1],b[1],cl(k*2))))
        for w_,cc in((8,(8,40,28)),(4,col)):
            cv2.line(v,a,e,cc,w_)
            if k>.5:cv2.line(v,b,(int(lp(b[0],d[0],k*2-1)),int(lp(b[1],d[1],k*2-1))),cc,w_)
# ------------------------------------------------ hammer
def hammer(v,t,hit,kx,ky,sc=.86):
    """swings in from the upper right, strikes the tendon at time hit"""
    q=t-hit;a=lp(34,0,ss(q,-.34,0)) if q<0 else 9*math.sin(min(1,q/.25)*math.pi/2)+18*ss(q,.3,.7);d=PRP['ham'];h,w=d['m'].shape;off=ss(q,.45,.85)*150+(1-ss(q,-.62,-.30))*170;g=-(47+a)+0;pv=np.array([kx+128,ky-92]);R=158*sc;th=math.radians(54-a)
    hx_,hy=pv[0]-R*math.sin(th),pv[1]+R*math.cos(th);ang_=-math.degrees(th)
    # the head sits 22 px below the top of the sprite; rotate about it
    M_=cv2.getRotationMatrix2D((45,20),ang_+180,sc);M_[0,2]+=hx_-45+off;M_[1,2]+=hy-20-off*.7;aa=cv2.warpAffine(d['im'],M_,(VW,VH),flags=0);mm=cv2.warpAffine(d['m'].astype(np.uint8),M_,(VW,VH),flags=0)>0;v[mm]=aa[mm]
    if 0<=q<.22:
        for i in range(7):b=i*.9+.3;r0,r1=9+60*q,15+100*q;cv2.line(v,(int(kx+math.cos(b)*r0),int(ky+math.sin(b)*r0)),(int(kx+math.cos(b)*r1),int(ky+math.sin(b)*r1)),(255,240,190),2)
# ------------------------------------------------ chest
CHB=bgd('050a1a 0a1430 122048 1c305e 2a4474',8,(150,230,120))
def chest_(t,amp,rate=1.25,weak=0.):
    b=(.5-.5*math.cos(2*math.pi*t*rate))*amp;d=CHS[int(round(cl(b)*5))];im=CHB.copy();m,di=d['m'],d['dia'];a=d['im'].copy()
    if weak>0:g=(a@np.array([.3,.59,.11]))[...,None]*np.array([.86,.74,.84]);k=di&(TL<weak);a[k]=g[k].astype(np.uint8)
    oy=70;S=np.zeros_like(m);S[oy:]=m[:-oy];s=np.roll(np.roll(S,8,0),6,1);im[s]=(im[s]*.55).astype(np.uint8);im[S]=a[:-oy][m[:-oy]];return im,b,(150,oy+282)
def arrow(v,x,y,dx,dy,s=1.,col=(255,226,110)):
    P=np.array([(0,-3),(11,-3),(11,-9),(23,0),(11,9),(11,3),(0,3)],float)*s;a=math.atan2(dy,dx);P=[np.round(P@np.array([[math.cos(a),math.sin(a)],[-math.sin(a),math.cos(a)]])+[x,y]).astype(np.int32)];cv2.fillPoly(v,P,col);cv2.polylines(v,P,True,(30,14,10),2)
def lens(v,x,y,r,src,cx,cy,z,ring=(246,241,226)):
    w,_=view(src,cx,cy,z);d=np.hypot(XV-x,YV-y);k=d<r;s=np.roll(np.roll(w,int(y)-VH//2,0),int(x)-VW//2,1);v[d<r+5]=(18,16,24);v[d<r+3]=ring;v[k]=s[k]
def split(a,b,cut=240,sl=.16,u=1.):
    """a above, b below a slanted white line"""
    q=lp(VH+60,cut,u);L=q-(XV-135)*sl;v=np.where((YV<L)[...,None],a,b).astype(np.uint8);v[np.abs(YV-L)<4]=(18,16,24);v[np.abs(YV-L)<2]=(246,241,226);return v
# ------------------------------------------------ the bag
BGW=bgd('0a1c2c 12304a 1c4664 2a607e 3e7c98',6,(110,170,120))
def drip(t,t0):
    im=BGW.copy();d=PRP['bag'];x,y=150,170;h,w=d['m'].shape;lv=(d['Y']<1.9-.35*ss(t,t0,t0+1.2)+.04*np.sin(d['X']*6+t*7))&d['m']&(d['Y']>-.8);b=dict(im=d['im'].copy(),m=d['m']);b['im'][lv]=np.clip(b['im'][lv]*np.array([1.0,.86,.52])+np.array([18,10,0]),0,255).astype(np.uint8);k=((np.abs(d['X'])<.95)&(np.abs(d['Y']-1.05)<.62));b['im'][k&d['m']]=(246,241,226);b['im'][k&((np.abs(np.abs(d['X'])-.95)<.05)|(np.abs(np.abs(d['Y']-1.05)-.62)<.05))]=(40,60,90)
    S=np.zeros((H,W),bool);cv2.line(im,(150,0),(150,60),(18,24,40),5);cv2.line(im,(150,0),(150,60),(180,196,210),3);put(im,b['im'],b['m'],x,y,1.25)
    x0=150-.45*40*1.25;X0=int(round(x0));y0=int(170+(.6+1.35)*40*1.25);cv2.rectangle(im,(X0-13,y0),(X0+13,y0+70),(14,24,44),-1);cv2.rectangle(im,(X0-11,y0+2),(X0+11,y0+68),(96,140,168),-1);cv2.rectangle(im,(X0-9,y0+46),(X0+9,y0+68),(250,214,130),-1);im[y0+2:y0+68,X0-9:X0-6]=(200,226,236)
    q=((t-t0)*2.3)%1;yy=y0+6+int(42*q*q);cv2.circle(im,(X0,yy),4,(120,80,20),-1);cv2.circle(im,(X0,yy),3,(255,226,140),-1);im[yy-1,X0-1]=(255,255,255)
    if q<.3:cv2.ellipse(im,(X0,y0+47),(int(3+q*22),2),0,0,360,(255,246,200),1)
    P=np.round(bez([(X0,y0+70),(X0-6,y0+130),(X0+40,y0+170),(X0+70,H+20)],24)).astype(np.int32);cv2.polylines(im,[P],False,(14,24,44),9);cv2.polylines(im,[P],False,(250,214,130),5);cv2.polylines(im,[P-[1,0]],False,(255,244,206),1)
    return im
# ------------------------------------------------ the film
def frame(t):
    t=float(t);sh=(0,0)
    if t<c['bad']:                                         # 1 the foot stops half way
        i=int(cl(t/.9,0,.999)*24) if t<.9 else 24;d=HK[i];im=stair(d);q=t-.40;sh=shake(q,7);fx,fy=d['pts']['foot'];motes(im,t)
        glow(im,d['pts']['shin'][0],d['pts']['shin'][1],34,.55*ss(t,.24,.36),(255,60,60));v,p=view(im,*[a+b for a,b in zip(keys(t,[(0,(150,300,1.22)),(.34,(152,304,1.26)),(c['bad'],(150,286,1.16))]),(*sh,0))])
        if t>.42:x,y=p(fx,fy+16);r=(t-.42)*150;[cv2.line(v,(int(x+s*(12+r)),y+4),(int(x+s*(26+r*1.3)),y-4),(236,240,250),2) for s in(-1,1)]
        LB(v,t,.02,c['bad']-.05,'2 WEEKS AGO...','',None,GOLD,40)
    elif t<c['today']:                                     # 2 the dinner
        a=c['bad'];k=ss(t,a+.05,a+.72);im=table(t);v,p=view(im,*keys(t,[(a,(150,250,1.35)),(a+.35,(150,256,1.12)),(c['today'],(140,292,1.42))]));calendar(v,t,k);LB(v,t,a+.04,c['today']-.05,'A BAD','CHICKEN DINNER',p(105,322) if t>a+.35 else None)
    elif t<c['germ']:                                      # 3 he cannot climb, 4 the question
        a,w=c['today'],c['what'];u=(t-a-.10)/1.3;i=int(cl(u,0,.999)*28) if u<1 else 28+int((t-a-1.4)*5)%6;i=28 if t>=w else i;d=WD[i];im=stair(d);motes(im,t)
        if t>=w:
            k=ss(t,w,w+.30);im=np.where((TL<k)[...,None],(im*np.array([.26,.30,.42])).astype(np.uint8),im);hm=np.isin(d['pid'],[j for j,n in enumerate(d['names']) if n.startswith('h_')])&d['m'];g=ramp(np.clip((d['im']@np.array([.3,.59,.11]))/255+.08,0,.99),hx('061c26 0a2e3a 12444e 1c5e68 2c7a82 46989c 74b8b4'),.8);q=hm&(TL<k);im[q]=g[q];In=WD[28]['in'];ks=ss(t,c['stom'],c['stom']+.2);kl=ss(t,c['legq'],c['legq']+.2);bi,bm=In['b'];q=bm&(TL<k);im[q]=(bi[q]*lp(.55,1.1,ks)).clip(0,255).astype(np.uint8);ni,nm,nz=In['n'];lo=nm&(nz<FL_+.95);q=nm&(TL<k);im[q]=(ni[q]*.55).astype(np.uint8);q=lo&(TL<k);im[q]=(ni[q]*lp(.55,1.12,kl)).clip(0,255).astype(np.uint8)
            bx,by=d['pts']['belly'];sx,sy=d['pts']['shin'];glow(im,bx,by,24,.5*ks*(.7+.3*math.sin(t*8)),(255,130,110))
            if t>c['stom']+.2:
                for j in range(9):
                    q=(j/9+t*1.1)%1;P=bez([(bx,by),(bx+64,by+50),(sx+50,sy-20),(sx,sy)],30);x,y=P[int(q*29)];
                    if j/9<ss(t,c['stom']+.15,c['legq']+.2):px_(im,x,y,2,(18,16,24));px_(im,x,y,1,(255,226,110))
            glow(im,sx,sy,26,.5*kl*(.7+.3*math.sin(t*8+1)),(255,214,90))
        v,p=view(im,*keys(t,[(a,(150,260,1.11)),(a+1.2,(146,262,1.15)),(w,(144,264,1.17)),(w+.3,(134,290,1.58)),(c['germ'],(132,294,1.70))]))
        LB(v,t,a+.02,w-.05,"TODAY HE CAN'T",'CLIMB THE STAIRS',None,RED,28);LB(v,t,w,c['germ']-.05,'WHAT DOES HIS','STOMACH HAVE TO',None,GOLD,30) if t<c['legq']-.12 else LB(v,t,c['legq']-.12,c['germ']-.05,'DO WITH','HIS LEGS?',None,GOLD,30)
    elif t<c['like']:                                      # 5 the germ and its coat
        a,k=c['germ'],c['coat'];im=gut(t);x,y=150+6*math.sin(t*1.9),250+5*math.sin(t*2.7);germ(im,t,x,y,lp(.62,1.,ss(t,a,a+.45)),3*math.sin(t*2));v,p=view(im,*keys(t,[(a,(150,260,1.9)),(a+.4,(150,258,1.13)),(k,(150,256,1.18)),(c['like'],(134,236,1.95))]))
        LB(v,t,a+.02,k-.05,'THE GERM IN','THAT CHICKEN',None,(150,110,220));LB(v,t,k-.02,c['like']-.04,'WORE A COAT','',p(x-8,y-24) if t>k+.2 else None,CYN)
    elif t<c['body']:                                      # 6 the same coat on his nerve
        a,o=c['like'],c['own'];g=gut(t);germ(g,t,150,250,1.);v1,_=view(g,152,lp(290,306,ss(t,a,a+.3)),2.0);oy=NOD[1][1]-260;n=nerve(oy,t);v2,_=view(n,NOD[1][0],231,2.1);v=split(v1,v2,232,.16,ss(t,o-.36,o-.12));k=ss(t,o+.05,o+.25)
        if k>0:
            for i,(x,y) in enumerate(((96,136),(135,300))):r=int(lp(80,46,k));cv2.circle(v,(x,y),r,(18,16,24),5);cv2.circle(v,(x,y),r,(255,226,110),2)
        LB(v,t,a+.02,o-.16,'THAT COAT','LOOKS A LOT LIKE',None,CYN,384-18);LB(v,t,o-.10,c['body']-.04,'HIS OWN NERVES','',None,CYN,392)
    elif t<c['then']:                                      # 7 antibodies
        a,ag,cr=c['body'],c['against'],c['clear'];im=gut(t);z=ss(t,cr+.05,cr+.72);x,y=150+4*math.sin(t*1.9),250+4*math.sin(t*2.7);germ(im,t if z==0 else cr,x,y,lp(1.,.55,z),3*math.sin(t*2)+20*z,1-z if z>0 else None)
        if z>0:
            r=np.random.default_rng(4)
            for i in range(60):b,l=r.uniform(0,6.28),r.uniform(20,120);px_(im,x+math.cos(b)*l*(.6+z),y+math.sin(b)*l*.7*(.6+z),int(i%3==0),[(170,140,222),(70,202,190),(108,74,174)][i%3]) if r.random()>z*.9 else None
        for i,(dx,dy,nx,ny) in enumerate(DOCK):
            r=np.random.default_rng(i);b=math.atan2(ny,nx);q=ss(t,a+.05+i*.045,a+.75+i*.05);R0=260;px0,py0=x+math.cos(b)*R0,y+math.sin(b)*R0*1.2;hx_,hy=x+dx,y+dy;X1,Y1=lp(px0,hx_,q),lp(py0,hy,q);X1+=math.cos(b)*34*z+0;Y1+=math.sin(b)*34*z;j=ang(-math.cos(b),-math.sin(b))+(math.sin(t*6+i)*2 if q<.9 else 0)+(4*z*math.sin(i*2.1));ab(im,X1,Y1,round(j))
        v,p=view(im,*keys(t,[(a,(150,256,1.12)),(ag,(150,254,1.16)),(cr,(150,254,1.22)),(c['then'],(150,254,1.12))]))
        LB(v,t,a+.02,cr-.05,'HIS BODY MADE','ANTIBODIES',p(x+DOCK[KD][0],y+DOCK[KD][1]) if t>a+.95 else None);LB(v,t,cr,c['then']-.05,'THEY CLEARED','THE GERM',None,GRN)
    elif t<c['nerve']:                                     # 8 then they found his nerves
        a=c['then'];oy=60;im=nerve(oy,t);n=NOD[1]
        for i in range(13):
            r=np.random.default_rng(i+20);q=cl((t-a)*.80-i*.012);x0,y0=r.uniform(-20,40) if i%2 else r.uniform(262,320),30+i*38;sx=-1 if i%2 else 1;x1,y1=n[0]+sx*(58+r.uniform(0,34)),n[1]-oy-96+i*16;x,y=lp(x0,x1,ss(q,0,1)),lp(y0,y1,ss(q,0,1))+4*math.sin(t*6+i);ab(im,x,y,ang(n[0]-x,n[1]-oy-y)+round(1.2*math.sin(t*7+i)))
        v,p=view(im,*keys(t,[(a,(150,260,1.12)),(c['nerve'],(n[0],n[1]-oy,1.42))]));LB(v,t,a+.02,c['nerve']-.05,'THEN THEY FOUND','HIS NERVES')
    elif t<c['now']:                                       # 9 wire, insulation, gaps, the signal
        a,w,g,s=c['nerve'],c['wrap'],c['gaps'],c['sig'];hp=1+(t-s)/.42;hy=np.interp(hp-.15,range(len(NOD)),[q[1] for q in NOD]);oy=168 if t<s else lp(168,min(NH-H,hy-215),ss(t,s,s+.5));im=nerve(oy,t);cy=(NOD[1][1]+NOD[2][1])/2
        if t>=s-.02:signal(im,oy,hp,t)
        cw=float(PTH[int(cy/NH*599)][0]);cop=np.array([cw+15,cy-oy]);z=keys(t,[(a,(cw,cop[1],2.3)),(w-.08,(cw+6,cop[1],2.0)),(w+.2,(cw,cop[1]-6,1.5)),(g-.05,(cw-2,cop[1]-14,1.5)),(g+.25,(NOD[1][0]+4,NOD[1][1]-oy+20,1.9)),(s-.04,(NOD[1][0]+4,NOD[1][1]-oy+20,1.9)),(s+.25,(158,262,1.12)),(c['now'],(158,258,1.12))]);v,p=view(im,*z)
        LB(v,t,a+.02,w-.04,'A NERVE','IS A WIRE',p(cop[0]-1,cop[1]+18),(224,142,60));LB(v,t,w,g-.04,'WRAPPED IN','INSULATION',p(cw-22,cop[1]+32),(150,110,170));LB(v,t,g,s-.04,'WITH TINY GAPS','',p(NOD[1][0]+3,NOD[1][1]-oy+8),CYN);LB(v,t,s,c['now']-.04,'THE SIGNAL JUMPS','GAP TO GAP',None,GOLD,384)
    elif t<c['toes']:                                      # 10 antibodies in the gaps
        a,b,f=c['now'],c['short'],c['falls'];oy=660;im=nerve(oy,t);k=ss(t,a+.05,a+.95)
        if t>b-.05:
            q=(t-b)/.62;n0,n1=NOD[3],NOD[4];e=cl((q-.2)/.8)
            if q<.2:spark(im,n0[0],n0[1]-oy,t,.9)
            else:
                m=min(e,.52);x,y=hop(n0,n1,m*.9,1);d_=max(0,e-.52)/.48;y+=70*d_**2;x+=10*d_
                for i in range(14):
                    g=m*.9-i*.03
                    if g>0 and d_<.6:X1,Y1=hop(n0,n1,g,1);px_(im,X1,Y1-oy,max(0,2-i//5),[(255,226,110),(248,176,50),(200,104,36)][min(2,i//5)])
                if e<1:spark(im,x,y-oy,t,lp(.9,.35,e),7)
                r=np.random.default_rng(2);d2=cl((t-b-.38)/.6)
                if d2>0:
                    X0,Y0=hop(n0,n1,.47,1)
                    for i in range(18):px_(im,X0+r.uniform(-26,34)*d2,Y0-oy+r.uniform(10,150)*d2**1.6+r.uniform(-8,8),int(i%4==0 and d2<.5),(200,104,36) if r.random()<d2 else (255,206,90)) if r.random()>d2**3 else None
        seated(im,oy,3,t,k,3);seated(im,oy,4,t,k,7);seated(im,oy,5,t,k,5)
        n=NOD[4];v,p=view(im,*keys(t,[(a,(158,258,1.12)),(c['sit'],(n[0],n[1]-oy-6,1.45)),(b-.12,(n[0],n[1]-oy-4,1.62)),(b+.14,(165,n[1]-oy-86,1.22)),(c['toes'],(165,n[1]-oy-80,1.26))]))
        LB(v,t,a+.02,b-.05,'NOW ANTIBODIES','SIT IN THE GAPS',p(n[0]+3,n[1]-oy+4) if t>c['sit']+.3 else None);LB(v,t,b,c['toes']-.05,'THE SIGNAL','FALLS SHORT',None,GOLD)
    elif t<c['anx']:                                       # 11 the climb
        a,l,r,s=c['toes'],c['legs'],c['arms'],c['its'];lv=level(t);im=bigbody(t,lv);tingle(im,t,1-.7*ss(t,l+.2,l+.6));v,p=view(im,*keys(t,[(a,(150,440,1.95)),(l-.1,(150,430,1.75)),(l+.5,(150,340,1.24)),(s,(150,268,1.11)),(c['anx'],(150,262,1.10))]));line_(v,p,lv,t)
        LB(v,t,a+.02,l-.03,'FIRST','TINGLING TOES',None,GOLD,46);LB(v,t,l,r-.03,'THEN HIS LEGS','',None,RED,46);LB(v,t,r,s-.03,'THEN HIS ARMS','',None,RED,366);LB(v,t,s,c['anx']-.04,"IT'S CLIMBING",'')
        if t>s:arrow(v,30,250,0,-1,1.3,(255,120,110));arrow(v,240,250,0,-1,1.3,(255,120,110))
    elif t<c['anx2']:                                      # 12 the knee
        a,tp,n=c['anx'],c['tap'],c['noth'];hit=tp+.42;d=KN['h'][int(t*3)%3];im=d['im'].copy();kx,ky=d['pts']['knee'];v,p=view(im,*keys(t,[(a,(140,196,1.14)),(tp-.05,(140,208,1.2)),(tp+.25,(kx-6,ky+16,1.75)),(c['anx2'],(kx-6,ky+20,1.85))]));X0,Y0=p(kx+8,ky+13);hammer(v,t,hit,X0+4,Y0)
        if t<tp+.02:card(v,t-a,'JUST','ANXIOUS?',330) if t>a else None
        LB(v,t,tp+.03,n-.03,'TAP HIS KNEE','',None,GOLD);LB(v,t,n,c['anx2']-.04,'NOTHING','');score(v,t,a-.05)
    elif t<c['xc']:                                        # 13 an anxious man's knee
        a,k=c['anx2'],c['kick'];hit=k-.38;q=(t-hit)/.60;d=KN['a'][int(cl(q,0,.999)*12)];im=d['im'].copy();kx,ky=KN['h'][0]['pts']['knee'];v,p=view(im,*keys(t,[(a,(158,226,1.13)),(hit,(kx-8,ky-18,1.42)),(c['xc'],(kx-6,ky-14,1.5))]));X0,Y0=p(kx+8,ky+13);hammer(v,t,hit,X0+4,Y0)
        LB(v,t,a+.02,c['xc']-.03,'AN ANXIOUS KNEE','STILL KICKS',None,GRN,384)
    elif t<c['cw']:
        a=c['xc'];d=KN['h'][int(t*3)%3];im=d['im'].copy();v,p=view(im,*keys(t,[(a,(150,236,1.13)),(c['cw'],(146,232,1.2))]));xx=card(v,1.,'JUST','ANXIOUS?',330);cross(v,t-a-.06,*xx);score(v,t)
    elif t<c['gbs']:                                       # 14 two signs
        a,l=c['cw'],c['lost'];lv=lp(-.85,.30,ss(t,a,a+.75));im=bigbody(t,lv);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(l,(150,262,1.14)),(l+.25,(150,300,1.22)),(c['gbs'],(150,300,1.24))]));line_(v,p,lv,t)
        k=ss(t,l,l+.22)
        if k>0:
            d=KN['h'][int(t*3)%3];kx,ky=d['pts']['knee'];w=d['im'].copy();x,y=int(lp(330,178,k)),268;lens(v,x,y,82,w,kx-4,ky+12,1.75);X0,Y0=x+16,y+4;q=l+.62
            tmp=v.copy();hammer(tmp,t,q,X0+4,Y0+4,.72);m=np.hypot(XV-x,YV-y)<82;v[m]=tmp[m];cv2.circle(v,(x,y),84,(246,241,226),3)
        LB(v,t,a+.02,l-.04,'CLIMBING','WEAKNESS');LB(v,t,l,c['gbs']-.05,'LOST','REFLEXES')
    elif t<c['hosp']:                                      # 15 the name
        a=c['gbs'];oy=660;im=nerve(oy,t);seated(im,oy,3,t,1.,7);seated(im,oy,4,t,1.,7);seated(im,oy,5,t,1.,7);n=NOD[4];q=((t-a)/.8)
        spark(im,NOD[3][0],NOD[3][1]-oy-30,t,.5+.3*math.sin(t*9),6);v,p=view(im,*keys(t,[(a,(n[0],n[1]-oy,1.6)),(a+.35,(155,n[1]-oy-20,1.13)),(c['hosp'],(155,n[1]-oy-20,1.2))]));LB(v,t,a+.12,c['hosp']-.05,'GUILLAIN-BARRÉ','SYNDROME');score(v,t)
    elif t<c['because']:                                   # 16 hospital, today
        a=c['hosp'];d=WR[int(t*3.2)%4];im=d['im'].copy();x,y=d['pts']['head'];v,p=view(im,*keys(t,[(a,(150,270,1.12)),(c['because'],(146,258,1.24))]));LB(v,t,a+.02,c['because']-.04,'HOSPITAL','TODAY');score(v,t)
    elif t<c['meas']:                                      # 17 the breathing muscle, 18 perfect oxygen
        a,m,o,f=c['because'],c['fail0'],c['oxy'],c['fail'];am=lp(1,.22,ss(t,m+.2,f+.3));wk=.85*ss(t,m+.3,f+.3);im,b,(dx,dy)=chest_(t,am,1.3,wk);r=ss(t,a+.2,m+.4);ly=lp(500,dy-10,r);k=(Y>=ly)&(TL<.34);im[k]=(im[k]*.4+np.array([120,16,34])).clip(0,255).astype(np.uint8)
        v,p=view(im,*keys(t,[(a,(150,262,1.12)),(m,(150,300,1.35)),(o,(150,300,1.36)),(c['meas'],(150,272,1.13))]));_,y=p(150,ly)
        if 0<y<VH-4:v[y-2:y+2]=(70,6,20);v[y-1:y+1]=(255,150,130)
        LB(v,t,a+.02,m-.03,'THE NEXT STOP','');LB(v,t,m,o-.03,'THE MUSCLES','THAT BREATHE',p(dx,dy-4) if t>m+.2 else None);LB(v,t,o,f-.03,'HIS OXYGEN CAN','LOOK PERFECT',None,GRN);LB(v,t,f,c['meas']-.04,'WHILE THEY FAIL','',p(dx,dy-4));oxy(v,t,o+.02);score(v,t)
        if t>o+.3:tickmark(v,120,22+10,0)
    elif t<c['treat']:                                     # 19 blow, again and again
        a,b,g=c['meas'],c['blow'],c['again'];ts=[x for x,_ in BLW];q=-1
        for x in ts:
            if t>=x-.10:q=(t-x+.10)/.62
        k=ss(q,.10,1.) if 0<=q<1 else (1. if q<0 and False else 0.)
        if q>=1:k=1-ss(q,1.0,1.35)
        d=BL[int(round(cl(k)*9))];im=d['im'].copy();x,y=d['tip'];hx_,hy=d['pts']['mouth']
        v,p=view(im,*keys(t,[(a,(136,260,1.12)),(b,(138,252,1.17)),(c['treat'],(138,250,1.2))]))
        oxy(v,t,-1);airout(v,t,a+.05);score(v,t)
        LB(v,t,a+.02,g-.04,'MEASURE THE AIR','HE CAN BLOW OUT');LB(v,t,g,c['treat']-.04,'AGAIN','AND AGAIN',None,GOLD)
    elif t<c['most']:                                      # 20 treatment
        a=c['treat'];im=drip(t,a);v,p=view(im,*keys(t,[(a,(150,240,1.12)),(c['most'],(134,300,1.35))]));LB(v,t,a+.02,c['most']-.04,'WITH TREATMENT','',None,GRN);score(v,t)
    elif t<c['never']:                                     # 21 the gaps clear
        a,m=c['most'],c['months'];oy=lp(560,700,ss(t,a+.5,c['never']));im=nerve(oy,t);aw=ss(t,a+.05,a+.95)*1.05
        if t>a+.45:signal(im,oy,2.6+(t-a-.45)/.40,t) if t<a+1.6 else signal(im,oy,3+((t-a-1.6)/.40),t)
        for j,s in((3,6),(4,7),(5,5)):seated(im,oy,j,t,1.,s,cl(aw*1.15)) if aw<1.04 else None
        v,p=view(im,*keys(t,[(a,(150,270,1.3)),(a+.5,(155,260,1.12)),(c['never'],(155,262,1.14))]));LB(v,t,a+.02,m-.04,'MOST PEOPLE GET','MUCH BETTER',None,GRN);LB(v,t,m,c['never']-.04,'OVER MONTHS','',None,GRN);months(v,t,ss(t,a+.2,c['never'])*.95);score(v,t)
    elif t<c['dinner']:                                    # 22 never the stairs
        a=c['never'];i=int(cl((t-a)/1.25,0,.999)*22);d=WD[i];im=stair(d);motes(im,t);v,p=view(im,*keys(t,[(a,(150,260,1.11)),(c['dinner'],(146,262,1.15))]));LB(v,t,a+.02,c['dinner']-.04,'IT WAS NEVER','THE STAIRS',None,RED,28)
    elif t<c['dinner']+.98:                                # 23 it was the dinner
        a=c['dinner'];im=table(t);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(a+.98,(118,308,1.7))]));LB(v,t,a+.02,a+.94,'IT WAS','THE DINNER')
    else:                                                  # 24 the foot goes up again
        a=c['dinner']+.98;d=RISE[int(cl((t-a)/(DUR-a),0,.999)*12)];im=stair(d);motes(im,t);v,p=view(im,150,300,lp(1.16,1.22,ss(t,a,DUR)))
    return cuts(v,t,C,['bad','today','germ','like','body','then','nerve','now','toes','anx','anx2','xc','cw','gbs','hosp','because','meas','treat','most','never','dinner',c['dinner']+.98])
FL_=-.915
if __name__=='__main__':main('chickenwire',frame,DUR,sys.argv)
