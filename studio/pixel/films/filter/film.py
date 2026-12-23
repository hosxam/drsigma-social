"""The lump is a filter that caught a message: neck node from a hidden tumour at the back of the tongue."""
import sys;sys.path.insert(0,'/home/claude/px/vid/filter')
from scen import *
C,DUR=cues('filter',dict(why=('so why',0,-.08),down=('looking down',0,-.05),smokes=('he smokes',0,-.08),firm=('the lump is firm',0,-.08),away=('and it isnt',0,-.05),told=('its a swollen',0,-.08),true=('true',0,-.03),what=('but what',0,-.06),gland=('a gland',0,-.08),mouth=('the mouth',0,-.08),sore=('a sore',0,-.08),swell=('makes it',0,-.02),settle=('and then it',0,-.03),didnt=('this one',0,-.08),swim=('so swim',0,-.06),tonsil=('the tonsil',0,-.30),tongue=('down to',0,-.05),there=('and there',0,-.08),small=('a small',0,-.05),noidea=('he had',0,-.08),
 cells=('a few',0,-.08),loose=('broke loose',0,-.04),drift=('they drifted',0,-.08),caught=('the filter',0,-.08),grow=('and they started',0,-.05),isnt=('so the lump',0,.10),began=('where this',0,-.05),msg=('its the message',0,-.06),rule=('a firm',0,-.08),cancer=('is cancer',0,-.05),until=('until',0,-.05),look=('look in',0,-.08),scan=('scan him',0,-.08),sample=('take a',0,-.08),without=('and without',0,-.08),virus=('a virus',0,-.08),hpv=('hpv',0,-.05),start=('can start',0,-.06),last=('the lump was',0,-.08),sender=('was in his',1,-.36)),tail=1.05)
c=C;_vy,_vx=np.mgrid[0:VH,0:VW].astype(float)
# ---------------------------------------------------------------- the man, close
SLN=(slice(10,530),slice(10,310));NM=[M_.m[SLN] for M_ in NR];NO=[cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0 for m in NM]
def _clin():
    im=ramp(np.clip(.44+.08*n3+.10*(1-Y/H)+.20*np.exp(-((X-40)**2+(Y-90)**2)/2/90**2),0,.99),hx('1c1838 2e2858 463e7c 645c9e 8880ba b4aed6 dcd8ee'),.9);k=(X>206)&(Y>30)&(Y<250);im[(X>201)&(Y>25)&(Y<255)]=(24,18,44);b=(Y%14)/14.;w=ramp(np.clip(.80-.45*b+.05*n1,0,.99),hx('3a5a74 6a92a8 a4c8d2 d8eef0 ffffff'),.7);im[k]=w[k];k=(Y>300)&(Y<309);im[k]=(230,190,120);im[(Y>=309)&(Y<312)]=(30,20,40);return im
CLB=dim(_clin(),.72);BTB=dim(BTH,.80)
def onto(bg,f,i=0):
    im=bg.copy();im[NO[i]]=INK;a=f[SLN];im[NM[i]]=a[NM[i]];return im
def npx(x,y,i=0):q=NR[i].px(x,y);return q[0]-10,q[1]-10
LPN=(NR[4].lp[0]-10-27,NR[4].lp[1]-10-28)
FO=Foam(NR[4]);RZ=pk('razor');_yy=NR[4].Y;_xx=NR[4].X;WOB=noise(NR[4].h,NR[4].w,2.2,8)
def razor(im,x,y,sc=.80,rot=0.):
    a,m,(tx,ty)=RZ['im'],RZ['m'],RZ['tip'];an=math.radians(rot);ox,oy=(tx-210)*sc,(ty-230)*sc;ox,oy=ox*math.cos(an)+oy*math.sin(an),-ox*math.sin(an)+oy*math.cos(an);sh=np.zeros((H,W,3),np.uint8);k=put(sh,a,m,x-ox+7,y-oy+9,sc,rot);im[k&(TL<.75)]=(im[k&(TL<.75)]*.55).astype(np.uint8);put(im,a,m,x-ox,y-oy,sc,rot)
def shave(t):
    """one stroke down the neck; the blade bumps into the lump and stops"""
    hit=.36;q=ss(t,-.12,hit);y=lp(752,697,q) if t<hit else 697+5.5*math.exp(-(t-hit)*9)*abs(math.sin((t-hit)*17));out=ss(t,.72,1.12);ye=min(y,697+0*t);w=17+1.2*WOB
    clr=(np.abs(_xx-55-1.5*WOB)<w)&(_yy>ye-1.)&(_yy<757) if t<hit else ((np.abs(_xx-55-1.5*WOB)<w)&(_yy>696+1.2*WOB))|(((_xx-66)/17)**2+((_yy-687)/(15*ss(t,.70,.95)+.1))**2<1.+.1*WOB)
    sc=ss(t,hit,hit+.12);f=NR[4].face(open=(lp(.8,1.06,sc),)*2,gaze=(2.5*sc,-3+0*sc),brow=(round(.5*sc,1),)*2,worry=round(.7*sc,1),pup=1.75).copy();FO.put(f,clr);im=onto(BTB,f,4)
    x_,y_=npx(55,y,4);dx=16*math.exp(-(t-hit)*8)*math.sin((t-hit)*22)*.4 if t>hit else 0;razor(im,x_+4+dx+out*150,y_+6+out*140,.80,-8*out)
    if .02<t<1.:                                   # flecks of foam
        r=np.random.default_rng(4)
        for i in range(16):
            t0=r.uniform(-.05,.42);u=t-t0
            if 0<u<.6:a=r.uniform(-2.6,-.4);s_=r.uniform(40,150);fx,fy=npx(55,lp(752,697,ss(t0,-.12,hit)),4);px,py=int(fx+math.cos(a)*s_*u+r.uniform(-30,30)),int(fy+math.sin(a)*s_*u+260*u*u);z=r.integers(2,5);im[max(0,py-1):max(0,py+z+1),max(0,px-1):max(0,px+z+1)]=(110,124,146);im[max(0,py):max(0,py+z),max(0,px):max(0,px+z)]=(248,252,255)
    return im
def ring(v,x,y,t,col=(255,226,120),r0=16,r1=34,n=2,sp=1.3):
    for j in range(n):u=(t*sp+j/n)%1;r=int(lp(r0,r1,u));cv2.circle(v,(int(x),int(y)),r,INK,3) if u<.75 else 0;cv2.circle(v,(int(x),int(y)),r,col,1 if u>.5 else 2) if u<.85 else 0
_CONE=np.zeros((H,W))
def clinic(t,q):
    """q 0 torch on the lump .. 1 down the throat"""
    j=ss(q,.15,.8);i=int(round(j*3));M_=NR[i];lx,ly=lp(66,1.5,ss(q,.25,1.)),lp(690,711,ss(q,.25,1.))+.6*math.sin(t*7);f=M_.face(open=(.92,.92),brow=(.2,.2),gaze=(0,1.6)).copy()
    if i:f=mouth(f,M_,[0,.35,.7,1.][i],t,lx,ly,12.5)
    d2=((M_.X-lx)**2+((M_.Y-ly)*1.05)**2);b_=np.tile(B8+.5,(M_.h//8+1,M_.w//8+1))[:M_.h,:M_.w];g=np.exp(-d2/2/17.**2);lv=np.floor((.66+.50*g)*9+b_*.9)/9;f=np.clip(f*lv[...,None]*np.array([1.+0*0,.97,.98]),0,255).astype(np.uint8);im=onto((CLB*.74).astype(np.uint8),f,i)
    tx,ty=npx(lx,ly,i);bx,by=lp(tx,40,.0)-0,0;hx_,hy=lp(262,206,ss(q,.2,1.)),lp(440,408,ss(q,.2,1.));a=math.atan2(ty-hy,tx-hx_);L=math.hypot(tx-hx_,ty-hy)
    P=[(hx_-math.cos(a)*150,hy-math.sin(a)*150),(hx_-math.cos(a)*60,hy-math.sin(a)*60),(hx_,hy)];n_=np.array([-math.sin(a),math.cos(a)])
    u=(X-hx_)*math.cos(a)+(Y-hy)*math.sin(a);w=np.abs((X-hx_)*n_[0]+(Y-hy)*n_[1]);k=(u>0)&(u<L)&(w<9+u*.20)&(TL<.20*(1-u/L*.55));im[k]=np.clip(im[k].astype(int)+[90,84,60],0,255).astype(np.uint8)
    tube(im,P,11,hx('101420 262e40 465268 7484a0 aebccc e8f0f6 ffffff'));tube(im,[(hx_-math.cos(a)*16,hy-math.sin(a)*16),(hx_,hy)],14,hx('1c1420 4a3a30 8a6c40 c8a45c f0d890 fff8d8'));cv2.circle(im,(int(hx_),int(hy)),9,(255,250,214),-1);cv2.circle(im,(int(hx_),int(hy)),12,(255,228,140),2);return im,(tx,ty)
PRS=pk('press')
def neckc(t,k,bg=None):
    d=PRS[int(round(cl(k)*(len(PRS)-1)))];im=(CLB if bg is None else bg).copy();a,m=d['im'][10:530,10:310],d['m'][10:530,10:310];im[cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0]=INK;im[m]=a[m];return im,(d['lp'][0]-33,d['lp'][1]-75)
def wide_man(t,smile=0.,worry=0.,open_=1.,gaze=(0,0)):
    f=FW.face(open=(.92*open_,)*2,smile=smile,worry=worry,gaze=gaze,brow=(.15,.15) if worry else (0,0));im=CLB.copy();a,m=f[0:520,20:320],FW.m[0:520,20:320];dy=int(round(1.2*math.sin(t*2.4)));a,m=np.roll(a,dy,0),np.roll(m,dy,0);im[cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0]=INK;im[m]=a[m];return im
LPW=(FW.lp[0]-20-5,FW.lp[1]-20+2)
def blink(t,p=2.7,o=1.):u=(t%p);return o*(1-.95*max(0,1-abs(u-.12)/.10))
def lens(im,src,x,y,r,col=(248,206,110)):
    if r<3:return
    d=np.hypot(X-x,Y-y);k=d<r;im[(d>=r)&(d<r+6)]=INK;k2=(d>=r+1)&(d<r+4.5);im[k2]=ramp(np.clip(.6-.35*((X-x)+(Y-y))/r/1.4,0,.99),hx('6a3a10 a8701c e0ac3c fcde88 fffbe0'),.7)[k2];im[k]=src[k];q=(np.abs(d-r*.86)<1.2)&((X-x)+(Y-y)<-r*.95);im[q]=(255,255,255)
# ---------------------------------------------------------------- the score: how big the gland is
def sizeof(t):
    return float(np.interp(t,[0,c['swell'],c['swell']+.45,c['settle']+.08,c['settle']+.55,c['didnt'],c['didnt']+.5,c['cells'],c['cells']+.01,c['grow'],c['grow']+.9,99],[.40,.40,.78,.78,.40,.40,.96,.96,.52,.52,1.,1.]))
def hud(v,t,g=None,can=0.):
    g=sizeof(t) if g is None else g;x,y,w,h=201,24,58,70;v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(18,16,24);v[y:y+h,x:x+w]=(12,26,32);col=(70,232,170) if g<.5 else (255,190,70) if g<.85 else (255,74,88);v[y:y+2,x:x+w]=col;txt(v,(x+w//2,y+9),'GLAND SIZE',SK,(170,214,214),'mm') if 0 else txt(v,(x+w//2+1,y+9),'SIZE',SK,(190,226,226),'mm');cx,cy=x+w//2,y+41;cv2.circle(v,(cx,cy),22,(38,58,66),4);cv2.ellipse(v,(cx,cy),(22,22),-90,0,int(360*cl((g-.1)/.92)),col,4);r=4+11*g;yy,xx=np.mgrid[cy-18:cy+19,cx-18:cx+19];d=np.hypot((xx-cx)/.8,yy-cy)/r;s=v[cy-18:cy+19,cx-18:cx+19];s[d<1+1.2/r]=(8,8,14);q=.55-.35*((xx-cx)+(yy-cy))/r/1.6;p=TUP if can>.5 else PAL_N;s[d<1]=ramp(np.clip(q,0,.99),p,.6)[d<1]
    if g>.85 and int(t*6)%2:cv2.circle(v,(cx,cy),26,(255,74,88),1)
def ticks(v,n,t0,t):
    """three steps, ticked one after another"""
    for i in range(3):
        x,y=14+i*30,28;v[y+2:y+26,x+2:x+26]=(6,6,10);v[y-1:y+25,x-1:x+25]=(18,16,24);v[y:y+24,x:x+24]=CREAM[y:y+24,x:x+24] if i<n else (40,54,62)
        if i<n:
            q=1. if i<n-1 else cl((t-t0-.18)/.16);P=np.array([(x+5,y+12),(x+10,y+18),(x+20,y+5)]);cv2.polylines(v,[P[:2]],False,(20,150,110),3);cv2.line(v,tuple(int(a) for a in P[1]),(int(lp(P[1][0],P[2][0],q)),int(lp(P[1][1],P[2][1],q))),(20,150,110),3) if q>0 else 0
# ---------------------------------------------------------------- flow through the node
def nodescene(t,cells_=0):
    im=ND[0].copy();r=np.random.default_rng(7);H_=[]
    for i in range(44):
        A=AFF[i%3];jx,jy=r.uniform(-34,34),r.uniform(-60,56);P=np.concatenate([A,bez([A[-1],(150+jx*.6,205+jy*.4),(150+jx,262+jy*.5),EFF[0]],22)[1:],EFF[1:]]);n=len(P)-1;u=(t*.30+r.uniform())%1;f=u*n;k=int(min(f,n-1));x,y=P[k]*(1-f+k)+P[k+1]*(f-k);inside=ND[2][int(np.clip(y,0,H-1)),int(np.clip(x,0,W-1))];x+=r.uniform(-4,4)+(1.5*math.sin(t*6+i) if inside else 0);spr(im,DR[(4,5,3)[i%3]],x,y+(2*abs(math.sin(t*9+i)) if inside else 0))
    return im
TINT=None
def redden(im,n,k,t):
    """sore throat: the open lining and the tonsils flush"""
    if k<=0:return
    S,cx,cy=CR[n][1:];U=(X-150)/S+cx;V=cy-(Y-260)/S;d=np.minimum(np.hypot((np.abs(U)-24.5)/8.5,(V-14.5)/15),np.hypot(U/9,(V-32)/12));q=TL<np.clip(1.15-d,0,.8)*k*(.85+.15*math.sin(t*9));im[q]=np.clip(im[q]*np.array([.62,.34,.34])+np.array([96,16,12]),0,255).astype(np.uint8)
def swimmer(im,x,y,t):
    k=(np.hypot(X-x,Y-y)<15+2*math.sin(t*12))&(TL<.5);im[k]=np.clip(im[k].astype(int)+[90,80,40],0,255).astype(np.uint8);cv2.circle(im,(int(x),int(y)),6,INK,-1);cv2.circle(im,(int(x),int(y)),5,(255,250,214),-1);cv2.circle(im,(int(x),int(y)),8,(255,236,150),1)
def onroute(n,u):Q=ROUTE;f=cl(u)*(len(Q)-1);k=int(min(f,len(Q)-2));return cp(n,*(Q[k]*(1-f+k)+Q[k+1]*(f-k)))
def chev(v,x,y,t,up=True,col=(255,232,130)):
    for i in range(3):
        a=((t*2.6-i*.24)%1);yy=int(y-(i*13 if up else -i*13));cc=tuple(int(q*(.45+.55*(1-a))) for q in col);s=1 if up else -1
        for w,k in((5,INK),(2,cc)):cv2.polylines(v,[np.array([(x-9,yy+7*s),(x,yy),(x+9,yy+7*s)],np.int32)],False,k,w)
# ---------------------------------------------------------------- the cells let go
def birth(t,q):
    im=BI[0].copy();r=np.random.default_rng(3);P=BI[1]
    for i in range(26):u=(t*.32+r.uniform())%1;f=u*4;Q=bez(CAN,20);j=int(min(u*19,18));x,y=Q[j]*(1-u*19+j)+Q[j+1]*(u*19-j);spr(im,DR[(3,4,5)[i%3]],x,y+r.uniform(-20,20))
    for i,(x,y) in enumerate(P[::5]):spr(im,TC[15][(i+2)%6],x+1.3*math.sin(t*5+i),y+1.3*math.cos(t*4.3+i*2))
    for i in range(7):          # these ones go
        t0=.18+.17*i;u=q-t0;x0,y0=(140+9*i,286+6*(i%3));
        if u<0:x,y=x0+1.6*math.sin(t*20+i)*cl(q*3),y0
        else:
            k=cl(u/.42);x,y=lp(x0,168+4*(i%3),k),lp(y0,356+7*(i%3-1),k*k);w=max(0,u-.42);x+=w*165;y+=w*58
        spr(im,TC[12 if i%2 else 15][int(i+t*5)%6],x,y)
    return im
MP=[(float(x),float(y)) for x,y in MS[1] if 62<x<238 and 150<y<330]
def meshscene(t,q,g):
    """q: time since they arrive; g 0..1 growth"""
    im=MS[0].copy();r=np.random.default_rng(5)
    for i in range(30):x,y0=r.uniform(0,W),r.uniform(0,H);spr(im,DR[(3,4,5,7)[i%4]],x+3*math.sin(t*3+i),(y0+t*r.uniform(90,150))%H)
    S_=[MP[i] for i in(3,7,12,16,20,9)] if len(MP)>20 else MP[:6];L=[]
    for i,(x,y) in enumerate(S_):
        a=.02+.10*i;k=cl((q-a)/.34);yy=lp(-40-20*i,y,k)+(7*math.exp(-(q-a-.34)*8)*math.sin((q-a-.34)*24) if q>a+.34 else 0);L.append((x+(1-k)*14*math.sin(i+q*9),yy,i,0))
        n=int(round(13*g**1.3))
        for j in range(1,n+1):u=cl(g*14-j+0.);R=15*math.sqrt(j)*u**.5;b=j*2.4+i;L.append((x+math.cos(b)*R,yy+math.sin(b)*R*.92,i+j,1))
    for x,y,i,d in sorted(L,key=lambda p:p[1]):spr(im,TC[15 if not d else (12,15,12)[i%3]][i%6],x+.8*math.sin(t*6+i),y+.8*math.cos(t*5+i))
    return im
# ---------------------------------------------------------------- tools
def scope(t,q):
    im=EN[0].copy();k=.5+.5*math.sin(t*1.3);v,p=view(im,lp(150,196,ss(q,0,.5)),lp(230,366,ss(q,0,.5)),lp(1.12,1.50,ss(q,0,.6)));cx,cy=135,205;d=np.hypot(_vx-cx,_vy-cy);g=np.clip(1.12-(d/150)**2*.75,0,1.1);v=np.clip(v*(np.floor(g*8+TV*.8)/8)[...,None],0,255).astype(np.uint8);v[d>122]=(8,10,16);v[(d>122)&(d<126)]=(70,90,104);v[(np.abs(_vx-cx)<4)&(np.abs(_vy-(cy-118))<8)]=(250,220,120);return v,p
HOT=hx('2a0010 6a0418 b01414 ee4a10 ffa020 ffe860 ffffff')
def scan(t,q):
    im=CR['ct'][0].copy();yl=lp(-10,H,cl(q/.55))
    for (u,v_,a,b,k0) in((NODE[0],NODE[1],9.5,12.5,1.),(TUM[0],TUM[1]+.4,7,6,.95)):
        x,y=cp('wide',u,v_);d=((X-x)/(a*1.98))**2+((Y-y)/(b*1.98))**2;h=np.exp(-d*1.6)*k0*(.93+.07*math.sin(t*10))+.03*n2;k=(h>.16)&(Y<yl)&(TL<h*4);im[k]=ramp(np.clip(h,0,.99),HOT,.7)[k]
    y=int(yl)
    if 0<=y<H-3:im[y:y+3]=(140,240,255);im[max(0,y-10):y][TL[max(0,y-10):y]<.35]=(60,140,160)
    return im
FRG=[ballspr(9,TUP,3,.22,None)]
def pot(t,q):
    im=POT.copy();q-=.12;y=lp(60,232,cl(q/.22)**1.6) if q<.22 else lp(232,280,1-math.exp(-(q-.22)*3.2));spr(im,FRG[0],150+6*math.sin(t*5)*(q>.22),y)
    if 0<=q-.22<.4:
        u=(q-.22)/.4;cv2.ellipse(im,(150,238),(int(8+54*u),int(2+7*u)),0,0,360,(255,255,255),1)
        for i in range(7):a=-2.7+i*.36;im[int(238+math.sin(a)*70*u+90*u*u)-1:int(238+math.sin(a)*70*u+90*u*u)+2,int(150+math.cos(a)*60*u)-1:int(150+math.cos(a)*60*u)+2]=(240,252,255)
    if q>.25:
        for i in range(6):im[int(340-((t*60+i*37)%96)),int(110+i*15)]=(255,255,255)
    return im
def fade(a,b,k):
    m=TL<k;o=a.copy();o[m]=b[m];return o
def frame(t):
    t=float(t);v=None
    if t<c['why']:
        lx,ly=LPN;im=shave(t);v,p=view(im,*keys(t,[(0,(150,262,1.14)),(.36,(156,268,1.20)),(.75,(172,282,1.36)),(c['why'],(196,300,1.72))]));LB(v,t,.30,c['why']-.06,'A LUMP','IN HIS NECK',p(lx,ly) if t>.72 else None)
        if t>.85:ring(v,*p(lx,ly),t,r0=26,r1=48)
    elif t<c['smokes']:
        a=c['why'];q=cl((t-a)/.95);im,(tx,ty)=clinic(t,q);v,p=view(im,*keys(t,[(a,(170,300,1.22)),(a+.25,(168,298,1.22)),(a+1.0,(146,286,1.50)),(c['smokes'],(144,284,1.92))]));LB(v,t,a+.02,c['smokes']-.05,'SO WHY LOOK','DOWN HIS THROAT?',None,RED,34)
    elif t<c['firm']:
        a=c['smokes'];v,p=view(TBL[1],*keys(t,[(a,(150,276,1.14)),(c['firm'],(150,280,1.42))]));r=np.random.default_rng(2)
        for i in range(14):x,y=int((r.uniform(0,VW)+t*9)%VW),int((r.uniform(0,VH)+t*r.uniform(8,20))%VH);v[y,x]=(190,204,220)
        LB(v,t,a+.02,c['firm']-.05,'HE SMOKES','')
    elif t<c['told']:
        a=c['firm'];k=ss(t,a,a+.42);k=k if t<a+.42 else .90+.10*math.sin((t-a-.42)*9);im,(lx,ly)=neckc(t,k);z=keys(t,[(a,(170,280,1.18)),(a+.5,(186,280,1.42)),(c['away'],(188,276,1.50)),(c['told'],(194,268,1.72))]);v,p=view(im,*z);LB(v,t,a+.02,c['away']-.03,'THE LUMP','IS FIRM',None,RED,40);LB(v,t,c['away'],c['told']-.05,"IT ISN'T","GOING AWAY",None,GOLD,40);hud(v,t,.96)
        if t>c['away']:ring(v,*p(lx,ly),t,r0=28,r1=50)
    elif t<c['gland']:
        a=c['told'];w=c['what'];z=c['gland']-.55
        if t<w:
            v,p=view(wide_man(t,0,0,blink(t+1.),(0,0)),*keys(t,[(a,(150,212,1.12)),(w,(152,226,1.22))]));x,y,ww,h=card(v,t-a-.05,'JUST A','SWOLLEN GLAND',338)
            if t>c['true']:q=cl((t-c['true'])/.14);P=[(222,330),(231,341),(251,314)];cv2.circle(v,(236,328),21,INK,-1);cv2.circle(v,(236,328),19,(24,150,112),-1);cv2.line(v,P[0],P[1],(255,255,255),4);cv2.line(v,P[1],(int(lp(231,251,q)),int(lp(341,314,q))),(255,255,255),4)
        else:
            f=NR[4].face(open=(blink(t,9.),)*2,worry=.3).copy();im=onto(CLB,f,4);lx,ly=LPN
            if t>z:src=CR['faceS'][0].copy();chan(src,'faceS',t,1);nodeb(src,'faceS',.96);lens(im,src,*cp('faceS',*NODE),70*ss(t,z,z+.35))
            v,p=view(im,*keys(t,[(w,(170,284,1.25)),(z,(182,320,1.7)),(c['gland']-.12,(178,344,2.2)),(c['gland'],(177,350,5.))]));LB(v,t,w+.02,c['gland']-.10,'WHAT MADE','IT SWELL?',None,GOLD,40);ring(v,*p(lx,ly),t,r0=30,r1=56) if t<z else 0;hud(v,t,.96)
    elif t<c['mouth']:
        a=c['gland'];v,p=view(nodescene(t),*keys(t,[(a,(150,250,2.6)),(a+.4,(148,246,1.22)),(c['mouth'],(148,240,1.12))]));LB(v,t,a+.08,c['mouth']-.05,'A GLAND','IS A FILTER',None,GOLD);hud(v,t,.40)
    elif t<c['sore']:
        a=c['mouth'];im=CR['wide0'][0].copy();chan(im,'wide0',t,1.6,lit=1);nodeb(im,'wide0',.40);v,p=view(im,*keys(t,[(a,(150,200,1.12)),(c['sore'],(176,214,1.75))]));LB(v,t,a+.02,c['sore']-.05,'YOUR THROAT','DRAINS THROUGH IT',p(*cp('wide0',*NODE)),GOLD);hud(v,t)
    elif t<c['didnt']:
        a=c['sore'];g=sizeof(t);r=ss(t,a+.05,a+.5)*(1-ss(t,c['settle'],c['settle']+.5));im=CR['mid0'][0].copy();redden(im,'mid0',r,t);chan(im,'mid0',t,1.2,lit=1);nodeb(im,'mid0',g,0,r);v,p=view(im,*keys(t,[(a,(150,190,1.14)),(c['swell'],(176,220,1.24)),(c['swell']+.5,(188,262,1.36)),(c['didnt'],(188,262,1.40))]));LB(v,t,a+.02,c['swell']+.02,'SORE THROAT?','',None,RED,34);LB(v,t,c['swell']+.05,c['settle']-.03,'THE GLAND','SWELLS',None,RED,34);LB(v,t,c['settle'],c['didnt']-.05,'THEN IT','SETTLES',None,GRN,34);hud(v,t)
    elif t<c['tonsil']:
        a=c['didnt'];s=c['swim'];g0=s+.28
        if t<g0:
            g=sizeof(t);im=CR['midb'][0].copy();chan(im,'midb',t,1.,lit=1);nodeb(im,'midb',g,0,0);nx,ny=cp('midb',*NODE);ox,oy=onroute('midb',.02);v,p=view(im,*keys(t,[(a,(196,280,1.40)),(s,(200,300,1.60)),(g0-.04,(ox-3,oy-8,3.6)),(g0,(ox-4,oy-10,6.))]));LB(v,t,a+.02,s-.03,'THIS ONE',"DIDN'T",p(nx,ny));hud(v,t)
        else:
            sp=3.0;v,cc=tunnel(t,sp);swarm(v,cc,t,sp);chev(v,135,150,t);LB(v,t,s+.30,c['tonsil']-.04,'SWIM UPSTREAM','',None,GOLD)
    elif t<c['there']:
        a=c['tonsil'];b=c['tongue'];e=c['there'];im=CR['close0'][0].copy();chan(im,'close0',t,1.2,lit=1);u=lp(.22,.50,ss(t,a-.1,b+.05)) if t<b+.05 else lp(.50,.97,ss(t,b+.05,e-.35));x,y=onroute('close0',u);swimmer(im,x,y,t);tx,ty=cp('close0',24,16);mx,my=cp('close0',11,-3);v,p=view(im,*keys(t,[(a,(205,200,1.35)),(b,(196,214,1.42)),(e-.45,(128,300,1.62)),(e,(110,310,2.5))]));LB(v,t,a+.03,b-.03,'PAST THE TONSIL','',p(tx,ty),GOLD);LB(v,t,b,e-.05,'DOWN THE BACK','OF THE TONGUE',None,GOLD)
    elif t<c['cells']:
        a=c['there'];s=c['small'];n=c['noidea']
        if t<n:
            if t<s:v,p=view(EN[0],*keys(t,[(a,(150,230,1.12)),(s,(180,300,1.55))]));tx,ty=205,346
            else:v,p=view(EN[1],*keys(t,[(s,(165,270,1.14)),(n,(172,284,1.36))]));tx,ty=175,288
            LB(v,t,a+.02,s-.04,'AND THERE IT IS','',None,RED,34);LB(v,t,s,n-.05,'A SMALL TUMOUR','',p(tx,ty));x,y=p(tx,ty);r=int(56+4*math.sin(t*9));cv2.ellipse(v,(x,y),(r+18,r-2),-10,0,360,INK,4);cv2.ellipse(v,(x,y),(r+18,r-2),-10,0,360,(255,226,120),2)
        else:
            f=NR[0].face(open=(blink(t,1.9,.95),)*2,smile=.7,gaze=(0,0)).copy();im=onto(BTB,f);src=CR['face'][0].copy();x,y=cp('face',10,-2);lens(im,src,x,y,37*ss(t,n+.08,n+.3));v,p=view(im,*keys(t,[(n,(150,244,1.12)),(c['cells'],(150,250,1.17))]));LB(v,t,n+.02,c['cells']-.05,'HE HAD NO IDEA','',None,GOLD)
            if t>n+.3:ring(v,*p(x,y-2),t,r0=14,r1=30)
    elif t<c['drift']:
        a=c['cells'];v,p=view(birth(t,t-a),*keys(t,[(a,(150,214,1.14)),(c['loose'],(160,276,1.36)),(c['drift'],(182,330,1.62))]));LB(v,t,a+.02,c['drift']-.05,'A FEW CELLS','BROKE LOOSE',None,RED,34);hud(v,t,.52)
    elif t<c['caught']:
        a=c['drift'];im=CR['midb'][0].copy();im=CR['mid'][0].copy();chan(im,'mid',t,1.4,lit=1);nodeb(im,'mid',.52)
        for i in range(6):u=1-(t-a+.10-.055*i)/.85;x,y=onroute('mid',u);spr(im,TC[7][i],x+1.5*math.sin(i*2.),y+1.5*math.cos(i*3.)) if u<1 and u>.0 else 0
        x,y=onroute('mid',1-(t-a)/.85);v,p=view(im,*keys(t,[(a,(150,250,1.30)),(c['caught'],(200,290,1.75))]));LB(v,t,a+.02,c['caught']-.05,'THEY DRIFTED DOWN','',None,RED);hud(v,t)
    elif t<c['isnt']:
        a=c['caught'];g=c['grow'];k=ss(t,g+.05,c['isnt']);v,p=view(meshscene(t,t-a,k),*keys(t,[(a,(150,230,1.50)),(g,(150,240,1.36)),(c['isnt'],(150,250,1.12))]));LB(v,t,a+.02,g-.03,'THE FILTER','CAUGHT THEM',None,GOLD);LB(v,t,g,c['isnt']-.04,'THEY STARTED','TO GROW');hud(v,t,None,k)
    elif t<c['rule']:
        a=c['isnt'];m=c['msg'];b=c['began'];im=CR['wide'][0].copy();chan(im,'wide',t,.9,lit=1);nodeb(im,'wide',1.,.75);nx,ny=cp('wide',*NODE);tx,ty=cp('wide',*TUM);q=cl((t-m-.02)/.42)
        if t>m:x,y=onroute('wide',1-ss(q,0,1));letter(im,x,y,.55+.45*ss(q,.6,1) if q<1 else 1+.05*math.sin(t*9),8*math.sin(t*6)*(1-q))
        v,p=view(im,*keys(t,[(a,(214,232,2.0)),(b,(206,226,1.9)),(b+.45,(174,216,1.95)),(m,(176,216,1.9)),(m+.45,(204,232,2.05)),(c['rule'],(212,236,2.4))]))
        if t<m:
            z=card(v,t-a-.02,'JUST A','SWOLLEN GLAND',340);cross(v,t-b-.12,*z);X_t,Y_t=p(tx,ty);ring(v,X_t,Y_t,t,(255,90,100),18,40) if t>b+.2 else 0
        LB(v,t,m+.02,c['rule']-.05,'THE LUMP','IS THE MESSAGE')
        if t<b+.1:hud(v,t,1.,1)
    elif t<c['look']:
        a=c['rule'];k=c['cancer'];u=c['until']
        if t<k-.12:
            i=min(2,int((t-a)/.50)) if 0 else 0;im,(lx,ly)=neckc(t,.93);v,p=view(im,*keys(t,[(a,(180,250,1.25)),(k,(190,262,1.52))]));LB(v,t,a+.02,k-.16,'FIRM NECK LUMP','IN A SMOKER',None,RED,40);ring(v,*p(lx,ly),t,r0=28,r1=50)
        else:
            f=NR[4].face(open=(blink(t,2.2,1.),)*2,worry=1.,brow=(.4,.4)).copy();im=onto(CLB,f,4);v,p=view(im,*keys(t,[(k-.12,(152,262,1.14)),(c['look'],(166,286,1.34))]));LB(v,t,k-.08,u-.03,'THINK CANCER','');LB(v,t,u,c['look']-.05,'UNTIL SOMEONE',"PROVES IT ISN'T");ring(v,*p(*LPN),t,(255,90,100),r0=26,r1=48);
            if t<u and int(t*7)%2:edge(v,(224,30,50))
    elif t<c['without']:
        a,b,s=c['look'],c['scan'],c['sample']
        if t<b:v,p=scope(t,t-a);LB(v,t,a+.02,b-.05,'LOOK','IN THE THROAT',None,GRN);ticks(v,1,a,t)
        elif t<s:v,p=view(scan(t,t-b),*keys(t,[(b,(150,220,1.12)),(s,(168,224,1.30))]));LB(v,t,b+.02,s-.05,'SCAN HIM','',None,GRN);ticks(v,2,b,t)
        else:v,p=view(pot(t,t-s),*keys(t,[(s,(150,240,1.12)),(c['without'],(150,262,1.30))]));LB(v,t,s+.02,c['without']-.05,'TAKE A SAMPLE','',None,GRN);ticks(v,3,s,t)
    elif t<c['last']:
        a=c['without'];b=c['virus'];s=c['start']
        if t<b:v,p=view(fade(TBL[1],TBL[0],ss(t,a+.12,a+.85)),*keys(t,[(a,(150,276,1.36)),(b,(150,280,1.16))]));LB(v,t,a+.02,b-.05,'AND WITHOUT','THE SMOKING?',None,GOLD)
        else:
            k=ss(t,s+.10,s+.65);im=fade(CR['close0'][0],CR['close'][0],k) if k<1 else CR['close'][0].copy();r=np.random.default_rng(8);mx,my=cp('close',*TUM)
            for i in range(9):
                t0=b+.1+i*.13;u=cl((t-t0)/.9);x0,y0=r.uniform(10,190),r.uniform(20,150);ex,ey=mx+(i-4)*9,my-26-(4-abs(i-4))*1.6;x,y=lp(x0,ex,u**1.6),lp(y0,ey,u**1.6);f=VI[12 if i%3 else 20][int(t*7+i)%8]
                if u<1 or k<.8:spr(im,f,x+3*math.sin(t*4+i)*(1-u),y,1-ss(k,.3,.9) if u>=1 else 1.)
            if t<s+.15:q=ss(t,b-.05,b+.25)*(1-ss(t,s-.12,s+.12));spr(im,VI[46][int(t*9)%8],lp(250,150,q),lp(90,190,q)) if q>.02 else 0
            v,p=view(im,*keys(t,[(b,(140,220,1.16)),(s,(126,236,1.28)),(c['last'],(112,290,1.62))]));LB(v,t,b+.02,s-.05,'A VIRUS: HPV','',None,GRN);LB(v,t,s,c['last']-.05,'CAN START IT','THERE TOO',None,GRN)
    else:
        a=c['last'];s=c['sender'];e=DUR-.42
        f=NR[4].face(open=(blink(t,1.7,.95),)*2,gaze=(0,-1.)).copy();im=onto(BTB,f,4);src=CR['faceS'][0].copy();chan(src,'faceS',t,.9,lit=1);nodeb(src,'faceS',1.,.75);n=cp('faceS',NODE[0]-3,NODE[1]);m=cp('faceS',TUM[0],TUM[1]);k=ss(t,s+.02,s+.42);x,y=lp(n[0],m[0],k),lp(n[1],m[1],k);r=lp(54,60,k)*ss(t,a+.05,a+.3)*(1-ss(t,e-.10,e+.10))
        lq=ss(t,s+.12,s+.60);lx,ly=onroute('faceS',lq);letter(src,lx+6*(1-lq),ly+26*(1-lq),.8+.05*math.sin(t*8)) if lq<.99 else None
        lens(im,src,x,y,r);v,p=view(im,*keys(t,[(a,(168,290,1.30)),(s,(170,296,1.36)),(s+.45,(112,286,1.36)),(e,(112,280,1.36)),(DUR,(150,262,1.14))]));LB(v,t,a+.02,s-.04,'THE LUMP WAS','IN HIS NECK',None,GOLD,34);LB(v,t,s,e-.04,'THE SENDER WAS','IN HIS THROAT',None,RED,34);X_t,Y_t=p(*m);ring(v,X_t,Y_t,t,(255,90,100),14,34) if k>=1 and r>30 else 0
        if t>e+.10:v,p=view(shave(t-DUR),150,262,1.14)
    return cuts(v,t,C,['why','smokes','firm','told','mouth','sore','didnt','there','small','noidea','cells','drift','caught','isnt','rule','look','scan','sample','without','virus','last'])if t<DUR-.6 else cuts(v,t,C,[DUR-.32])
if __name__=='__main__':main('filter',frame,DUR,sys.argv)
