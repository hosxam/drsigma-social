"""A quiet cell. She feels wonderful, and that is the day to look."""
import sys;sys.path.insert(0,'/home/claude/px/vid/quietcell')
from kit import *
import kit
from facepe_q import paint
AD='/home/claude/px/vid/quietcell/a/';_l=lambda n:pickle.load(open(AD+n+'.pkl','rb'))
HR=_l('her');WL=_l('wall');PR=_l('props');CW=_l('cutw');PV=_l('pelv')
C,DUR=cues('quietcell',dict(four=('shes 34',0,-.05),feels=('and she feels',0,-.05),why=('so why',0,-.08),virus=('because of',0,-.08),met=('she may',0,-.04),common=('its common',0,-.08),called=('its called',0,-.06),neck=('hpv it gets',0,.36),into=('a cell at',0,.24),most=('most of',0,-.08),clears=('body clears',0,-.02),yr=('a year or',0,-.02),never=('she would',0,-.06),but=('but sometimes',0,-.08),stays=('it stays',0,-.05),rew=('it rewrites',0,-.08),div=('the cell divides',0,-.08),div1=('divides its',0,.02),cop=('its copies',0,-.06),div2=('divide and',0,.02),slow=('and slowly',0,-.08),layer=('layer by',0,-.05),take=('they take',0,-.04),pain=('no pain',0,-.10),bleed=('no bleeding',0,-.04),fift=('it usually',0,.28),num=('15',0,-.05),canc=('cancer that',0,-.02),sil=('that silence',0,-.10),dang=('danger',0,-.05),also=('its also',0,-.08),chance=('chance',0,-.05),allt=('all that',0,-.10),found=('found',0,-.05),watch=('watched',0,-.05),rem=('removed',0,-.06),wait=('so if',0,-.10),late=('she may be',0,-.06),toolong=('too long',0,-.05),abu=('in abu',0,-.10),test=('the test starts',0,-.05),t25=('25',0,-.05),runs=('and runs',0,.35),t65=('65',0,-.05),least=('at least',0,-.06),five=('5 years a',0,-.03),brush=('a small brush',0,-.12),few=('a few minutes',0,-.05),end=('she feels',1,-.10),day=('thats exactly',0,-.06)),tail=1.05)
c=C;LOOP=DUR-.36;BMx=np.tile(B8+.5,(66,38))[:H,:W];MINT=(60,214,180);RN=np.random.default_rng(12).random((120,4));LILA=(150,110,230)
TOPY,BASEY=WL['top'],WL['base'];CX0=150
def dim(v,k):return (v*k).astype(np.uint8)
def ring(im,x,y,r,col,th=2):
    if r>0:cv2.circle(im,(int(x),int(y)),int(r),(10,12,24),th+2);cv2.circle(im,(int(x),int(y)),int(r),col,th)
def glow(im,x,y,r,col=(200,255,120),a=.8):
    x0,x1,y0,y1=max(0,int(x-r)),min(W,int(x+r)),max(0,int(y-r)),min(H,int(y+r))
    if x1<=x0 or y1<=y0:return
    s=(slice(y0,y1),slice(x0,x1));d=np.hypot(X_[s]-x,Y_[s]-y)/r;k=BMx[s]<np.clip(1-d,0,1)**1.4*a;R=im[s];R[k]=(R[k]*.45+np.array(col)*.55).astype(np.uint8)
def sp(im,s,x,y,sc=1.,rot=0,al=None):
    if -60<x<W+60 and -60<y<H+60:put(im,s[...,:3],s[...,3]>0,x,y,sc,rot,al)
# ---------------------------------------------------------------- her front door
def her(im,t,side,x,y,sc,blink=True):
    e=1 if blink and (t*.45)%1>.95 else 0;a,m=HR[side][e];s=np.roll(np.roll(m,14,1),6,0)&~m;put(im,a,m,x,y+1.2*math.sin(t*2.3),sc*(1+.004*math.sin(t*2.3)))
def house(t,op):
    """op 1 = door wide open, 0 = shut"""
    im=PR['house'].copy();a=PR['arch'];x0,x1,y0,y1=PR['dbox'];w=x1-x0;h=y1-y0;z=PR['hall'].copy();L=PR['leaf']
    ww=max(5,int(w*math.cos(op*1.25)));hh=int(h*(1-.05*op));l=cv2.resize(L,(ww,hh),interpolation=0);l=(l*(1-.38*op)).astype(np.uint8);yy=y0+(h-hh)//2;z[yy:yy+hh,x0:x0+ww]=l
    if op>.02:z[yy:yy+hh,x0+ww:x0+ww+3]=(6,40,34)
    im[a]=z[a]
    if op>.05:k=(Y_>436)&(np.abs(X_-90-(Y_-436)*.5)<40*op+(Y_-436)*.2)&(BMx<.45*op);im[k]=(im[k]*.6+np.array([255,214,140])*.4).astype(np.uint8)
    for i in range(9):          # petals and dust
        q,b,e,f=RN[i];u=(t*.13*(1+b)+q)%1;x=int((e*340+60*u+10*math.sin(t*1.6+f*6))%W);y=int(u*H);im[y:y+3,x:x+4]=(150,20,96);im[y:y+2,x:x+3]=(244,96,166)
    return im
def _page():
    w,h=176,198;s=np.zeros((h,w,4),np.uint8);s[6:,4:]=(40,24,40,120);s[4:h-6,:w-6]=(30,20,36,255);p=ramp(np.clip(.72+.05*noise(h,w,2,3)-.10*np.mgrid[0:h,0:w][0]/h,0,.99),hx('b8a48c d8c6a8 eee0c4 fbf3de fffcf0'),.7);s[6:h-8,2:w-8,:3]=p[6:h-8,2:w-8]
    s[6:48,2:w-8,:3]=(204,40,66);s[6:9,2:w-8,:3]=(255,130,130);s[45:48,2:w-8,:3]=(120,14,40);I=Image.fromarray(s[...,:3].copy());d=ImageDraw.Draw(I);d.fontmode='1';d.text((84,27),'TEST DUE',font=VT(48),fill=(255,246,226),anchor='mm');s[...,:3]=np.array(I)
    for x in(34,134):s[0:16,x-3:x+4]=(30,20,36,255);s[0:14,x-2:x+3]=(206,214,224,255);s[0:14,x-1:x]=(255,255,255,255)
    # a round window: a few cells
    yy,xx=np.mgrid[0:h,0:w];d=np.hypot(xx-84,yy-118);q=cv2.resize(WL['h'][186:294,96:204],(116,116),interpolation=0);k=d<56;s[d<60]=(30,20,36,255);s[d<58]=(236,176,60,255);s[k,:3]=q[np.clip(yy-60,0,115),np.clip(xx-26,0,115)][k]
    return s
PAGE=_page()
def _small():
    w,h=126,142;s=np.zeros((h,w,4),np.uint8);s[4:h-4,:w-4]=(30,20,36,255);p=ramp(np.clip(.72+.05*noise(h,w,2,3)-.10*np.mgrid[0:h,0:w][0]/h,0,.99),hx('b8a48c d8c6a8 eee0c4 fbf3de fffcf0'),.7);s[4:h-6,2:w-6,:3]=p[4:h-6,2:w-6];s[4:36,2:w-6,:3]=(204,40,66);s[4:6,2:w-6,:3]=(255,130,130);s[34:36,2:w-6,:3]=(120,14,40)
    I=Image.fromarray(s[...,:3].copy());d=ImageDraw.Draw(I);d.fontmode='1';[d.text((60+o,21),'TEST DUE',font=VT(32),fill=(255,246,226),anchor='mm') for o in(0,1)];s[...,:3]=np.array(I)
    for x in(24,96):s[0:11,x-2:x+4]=(30,20,36,255);s[0:10,x-1:x+3]=(206,214,224,255);s[0:10,x:x+1]=(255,255,255,255)
    yy,xx=np.mgrid[0:h,0:w];d=np.hypot(xx-60,yy-85);q=WL['h'][198:282,112:196];s[d<45]=(30,20,36,255);s[d<43]=(236,176,60,255);k=d<41;s[k,:3]=q[np.clip(yy-43,0,83),np.clip(xx-18,0,83)][k];return s
PAGES=_small()
def page(im,x,y,sc,rot):
    s=PAGE if sc>.9 else PAGES;sc=1.08 if sc>1 else 1.;sh=np.zeros((H,W),np.uint8);A=np.zeros((H,W,3),np.uint8);m=put(A,s[...,:3],s[...,3]>200,x,y,sc,rot);k=np.roll(np.roll(m,7,0),6,1)&~m;im[k]=(im[k]*.5).astype(np.uint8);im[m]=A[m]
def drop(q,h=-260):            # snaps down, bounces, swings
    if q<0:return h,0.
    if q<.13:return lp(h,0,(q/.13)**2),0.
    z=q-.13;return -16*abs(math.sin(z*14))*math.exp(-z*8),5*math.sin(z*11)*math.exp(-z*3.2)
def tick(im,x,y,k,s=1.):
    a,b,d=(x-16*s,y),(x-4*s,y+13*s),(x+20*s,y-17*s);P=lambda u,v,q:(int(lp(u[0],v[0],q)),int(lp(u[1],v[1],q)))
    for w,cc in((11,(6,44,40)),(7,(50,214,164)),(2,(200,255,232))):
        if k>0:cv2.line(im,P(a,b,0),P(a,b,cl(k*2.5)),cc,int(w))
        if k>.4:cv2.line(im,P(b,d,0),P(b,d,cl((k-.4)/.6)),cc,int(w))
FBG=PR['house'].copy();FBG=cv2.resize(FBG[60:320,120:270],(W,H),interpolation=0)
_FC={}
def face(t,bg=None,eye=.92,smile=1.,gaze=(0,0),dx=0,dy=0,sc=1.):
    if (t*.43)%1>.955:eye=.1
    key=(round(eye,1),round(smile,1),round(gaze[0]*12),round(gaze[1]*12));f=HR['face']
    if key not in _FC:
        if len(_FC)>40:_FC.clear()
        _FC[key]=paint(f['im'],f['P'],f['face'],key[0],-.12,(key[2]/12,key[3]/12),1.,0.,key[1],0.,.18)
    im=(FBG if bg is None else bg).copy();put(im,_FC[key],f['m'],150+dx,262+dy+1.6*math.sin(t*2.1),sc);return im
# ---------------------------------------------------------------- the lining
_r=np.random.default_rng(6);_h=np.clip(WL['pa'][:,1],0,1);_x=np.abs(WL['pa'][:,0]-CX0)/150
TA=.74*_h+.30*_x*(1-.35*_h)+_r.uniform(-.05,.05,len(_h));TA=(TA-TA.min())/(TA.max()-TA.min());TA=np.where(TA<.02,0,TA);FIRST=int(TA.argmin());TMAP=np.where(WL['inside'],TA[WL['aid']],9.)
FX,FY=WL['ap'][FIRST];FY=float(np.interp(FX,np.arange(W),BASEY)-9)
HID=WL['hid'];FH=int(HID[int(FY)-4,int(FX)]);INF=[int(q) for q in np.argsort(np.hypot(WL['hp'][:,0]-FX,(WL['hp'][:,1]-FY)))[:7]]
PATCH=WL['inside']&((WL['ap'][WL['aid']][...,0]>84)&(WL['ap'][WL['aid']][...,0]<214));PATCHT=np.where(PATCH,.6*np.clip(WL['pa'][:,1],0,1)[WL['aid']],9.)
def motes(im,t,y1=120,n=20):
    for i in range(n):a,b,e,f=RN[(i*3)%110];x=int((a*W+t*7*(1+e))%W);y=int(8+b*(y1-16)+4*math.sin(t+f*6));im[y,x:x+1+i%2]=(120,196,186)
def wall(t,prog=-1.,tm=None,inf=0.,inv=0.):
    im=WL['h'].copy();T=TMAP if tm is None else tm
    if inf>0:
        for j,i in enumerate(INF[:max(1,int(round(inf*7)))]):
            k=(HID==i)&WL['inside'];im[k]=np.clip(im[k]*np.array([.62,.98,.42])+np.array([20,44,10]),0,255).astype(np.uint8)
    if prog>=0:
        k=T<=prog;im[k]=WL['a'][k];z=np.clip(1-(prog-T)/.07,0,1)*k;n=k&(BMx<z*.75);im[n]=np.clip(im[n]*.5+np.array([255,214,255])*.5,0,255).astype(np.uint8)
        e=k&~(cv2.erode(k.astype(np.uint8),np.ones((3,3)))>0)&WL['inside'];im[e]=(18,4,36)
    if inv>0:
        for cx_,w_,d_ in((92,20,34),(178,30,58)):
            b=BASEY[None]+d_*inv*np.exp(-((X_-cx_)/w_)**2);k=(Y_>=BASEY[None]-3)&(Y_<b)&(np.abs(X_-cx_)<w_*1.5);src=WL['a'][np.clip(Y_.astype(int)-74,0,H-1),X_.astype(int)];im[k]=src[k];e=np.abs(Y_-b)<1.3;e&=np.abs(X_-cx_)<w_*1.5;im[e]=(14,2,28)
    motes(im,t)
    for cx_,cy_,rx in((62,452,22),(216,466,29),(140,498,16)):   # red cells moving in the little vessels below
        for i in range(4):
            u=((t*.35+i/4)%1)*2-1;x=int(cx_+u*rx*.86);y=int(cy_+2*math.sin(i*2+t));cv2.ellipse(im,(x,y),(4,3),0,0,360,(60,4,16),-1);cv2.ellipse(im,(x,y),(3,2),0,0,360,(220,52,52),-1)
    return im
def vin(im,t,x,y,k='v7',sc=1.,al=None):S_=PR[k];sp(im,S_[int(t*9+x)%len(S_)],x,y,sc,0,al)
# ---------------------------------------------------------------- instruments
def hud(v,yr,q=1.,warn=False,t=0):
    x,w,h=12,246,44;y=int(lp(-60,24,q));
    if y<-46:return
    a=lambda s,e:slice(max(0,s),max(0,e));col=(255,186,70);v[a(y+3,y+h+3),x+3:x+w+3]=(6,6,10);v[a(y-1,y+h+1),x-1:x+w+1]=(8,8,14);v[a(y,y+h),x:x+w]=(12,26,32);v[a(y,y+2),x:x+w]=col
    if y<4:return
    txt(v,(x+8,y+6),'YEARS',SK,(150,200,200));txt(v,(x+8,y+27),yr,VT(32),(255,226,150),'lm');v[y+6:y+h-5,x+88:x+89]=(50,70,80);txt(v,(x+98,y+6),'SYMPTOMS',SK,(150,200,200))
    for i in range(8):v[y+20:y+36,x+98+i*13:x+109+i*13]=(34,48,56);v[y+20:y+21,x+98+i*13:x+109+i*13]=(56,74,84)
    f=warn and int(t*6)%2;txt(v,(x+w-8,y+27),'0',VT(48),(255,255,255) if f else MINT,'rm')
def chipyr(v,t,t0,s):
    y=int(lp(-60,24,ss(t,t0,t0+.15)))
    if y<0:return
    x,w,h=162,96,44;v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(8,8,14);v[y:y+h,x:x+w]=(12,26,32);v[y:y+2,x:x+w]=MINT;txt(v,(x+8,y+7),'YEARS',SK,(150,200,200));txt(v,(x+w-10,y+24),s,VT(48),(246,241,226),'rm')
def plaque(im,x,y,s,col,bg_):
    w=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=VT(32)))+16;x0=int(x-w/2);im[y+3:y+31,x0+3:x0+w+3]=(8,4,14);im[y-2:y+28,x0-2:x0+w+2]=(16,10,24);im[y:y+26,x0:x0+w]=bg_;im[y:y+2,x0:x0+w]=tuple(min(255,q+60) for q in bg_);txt(im,(int(x),y+13),s,VT(32),col,'mm')
def redge(v,t):return edge(v,(224,30,50)) if int(t*5)%2==0 else v
# ---------------------------------------------------------------- the opened womb, on its own
BG=bgd('0a0a22 141436 20204c 303066 444688',5,(150,190,150))
CUTI=BG.copy();_m=CW['im'][...,3]>0;_s=np.roll(np.roll(_m,8,0),6,1)&~_m;CUTI[_s]=(CUTI[_s]*.45).astype(np.uint8);CUTI[_m]=CW['im'][_m][:,:3]
def womb(t):
    im=CUTI.copy()
    for i in range(24):a,b,e,f=RN[(i*7+3)%110];x=int((a*W+t*9*(1+e))%W);y=int(b*510+5*math.sin(t+f*6));im[y,x:x+1+(i%4==0)]=(150,150,220) if not _m[y,x] else im[y,x]
    return im
# ---------------------------------------------------------------- inside the nucleus
NBG=ramp(np.clip(.30+.13*noise(H,W,7,31)+.10*noise(H,W,2.4,32)+.34*np.exp(-(((X_-150)/110)**2+((Y_-250)/190)**2)),0,.99),hx('10041e 1e0a36 301452 482070 643290 844cb0'),.9);NBD=ramp(np.clip(.22+.16*noise(H,W,5,33)+.10*noise(H,W,2,34)+.22*np.exp(-(((X_-150)/110)**2+((Y_-250)/190)**2)),0,.99),hx('08020e 12061c 1e0a2c 2e123e 401c52 58306c'),.9)
PH,VY0,VY1=.052,190,322
def helix(im,t,slot,fly,col):
    """two sugar chains with rungs; slot opens a gap, fly 0..1 brings the virus piece in, col 0..1 how far the change has spread"""
    rot=t*1.5;items=[]
    for y in range(-10,540,7):
        a=y*PH+rot;v=VY0<=y<=VY1;gx=0.
        if v:
            if fly<=0:continue
            gx=lp(230,0,ss(fly,0,1))
        spread=(not v) and abs(y-256)<66+230*col and col>0
        x1,z1=150+gx+58*math.cos(a),math.sin(a);x2,z2=150+gx-58*math.cos(a),-z1;kn=('V','V') if v else (('K','K') if spread else ('A','B'));items.append((min(z1,z2)-1.5,'r',x1,x2,y,v or spread,z1));items.append((z1,'b',x1,y,kn[0]));items.append((z2,'b',x2,y,kn[1]))
    for q in sorted(items,key=lambda q:q[0]):
        if q[1]=='r':
            _,_,x1,x2,y,v,z=q;m=(x1+x2)/2;ca,cb=((150,230,60),(230,255,140)) if (VY0<=y<=VY1) else ((120,80,170),(80,50,130)) if v else (((250,196,80),(70,190,170)) if (y//7)%2 else ((236,110,120),(110,150,240)))
            cv2.line(im,(int(x1),y),(int(x2),y),(8,6,20),5);cv2.line(im,(int(x1),y),(int(m),y),ca,3);cv2.line(im,(int(m),y),(int(x2),y),cb,3)
        else:_,_,x,y,k=q;sp(im,PR['b'+k][int(np.clip((q[0]+1)*2,0,3))],x,y)
# ---------------------------------------------------------------- one cell, then two, then four
DBG=cv2.resize(WL['h'][240:420,98:202],(W,H),interpolation=0);DBG=dim(cv2.GaussianBlur(DBG,(0,0),3),.42);_dv=np.clip((DBG.mean(-1)/255*2.2),0,.99);DBG=ramp(_dv,hx('200616 3a0c26 5a1a34 7c3040 9c4c4c'),1.)
CP_=hx('20104a 3c2278 5c36a4 8052c8 a67ce0 cca8f4 f0dcff');NP=hx('08020e 160820 260e34 3c1a50 5a2e74 8250a0')
_n1=noise(H,W,2.2,41);_n2=noise(H,W,1.1,42)
def cellsim(im,t,cs):
    """cs: list of (x,y,r)"""
    D=np.stack([np.hypot(X_-x,Y_-y)/r for x,y,r in cs]);n=len(cs);wob=.018*np.sin(np.arctan2(Y_-250,X_-150)*5+t*2);K=11.;f=-np.log(np.exp(-K*D).sum(0))/K+wob;i=D.argmin(0);S_=np.sort(D,0);m=f<1;x=np.array([q[0] for q in cs])[i];y=np.array([q[1] for q in cs])[i];r=np.array([q[2] for q in cs])[i]
    dx,dy=(X_-x)/r,(Y_-y)/r;v=.55-.30*(dx*.5+dy*.8)-.42*np.clip((f-.72)/.28,0,1)+.05*_n2+.04*_n1
    o=(f<1+.05);im[o]=(10,3,22);im[m]=ramp(np.clip(v,0,.99),CP_,.7)[m];h=m&(f>.86)&(f<.91)&(dx+dy<-.4);im[h]=(255,238,255)
    if n>1:
        for a in range(n):
            for b in range(a+1,n):
                gap=math.hypot(cs[a][0]-cs[b][0],cs[a][1]-cs[b][1])/(cs[a][2]+cs[b][2]);k=m&(np.abs(D[a]-D[b])<.075*cl((gap-.55)/.2))&(np.minimum(D[a],D[b])<=S_[0]+1e-9);im[k]=(20,6,40)
    d=np.hypot(dx*1.0,dy*1.08)+.03*_n1;k=m&(d<.60);im[k]=(8,2,16);k=m&(d<.555);im[k]=ramp(np.clip(.42-.34*(dx*.5+dy*.8)+.15*_n1+.05*_n2,0,.99),NP,.8)[k]
    for j,(x,y,r) in enumerate(cs):
        for q in range(3):a=t*.9+q*2.1+j;vin(im,t,x+r*.30*math.cos(a),y+r*.28*math.sin(a),'v7',.9*r/70)
# ---------------------------------------------------------------- twenty years, one tile each
def years(t):
    a,b=c['sil'],c['also'];im=bgd_y.copy();g=ss(t,b,b+.45)
    for i in range(20):
        x,y=36+(i%4)*59,84+(i//4)*56;x0,y0=x+0,y;f=(t-a+.05)*26-i;h=min(1,max(0,f/2.))
        if h<=0:continue
        w=52;hh=int(50*h);yy=y0+(50-hh)//2;k=(BMx[yy:yy+hh,x0:x0+w]<cl(g*1.6-(i%4+i//4)*.08))[...,None];q=.55+.35*(i/19)
        bad=np.array([int(70+130*i/19),18,int(46+10*i/19)]);ok=np.array([22,130,116]);im[yy+4:yy+hh+4,x0+4:x0+w+4]=(8,6,14);im[yy-2:yy+hh+2,x0-2:x0+w+2]=(14,10,22);im[yy:yy+hh,x0:x0+w]=np.where(k,ok,bad);im[yy:yy+2,x0:x0+w]=np.where(k[:2],(130,240,210),(250,120,120)) if hh>=2 else 0
        if h>=1:txt(im,(x0+27,y0+26),str(i+1),VT(48),(255,246,226),'mm',(20,8,20))
    if g>.3:
        i=((t-b)*10)%20;j=int(i);x,y=36+(j%4)*59+26,84+(j//4)*56+25;ring(im,x,y,34,(255,236,150),3);cv2.line(im,(x+24,y+24),(x+44,y+44),(20,10,24),9);cv2.line(im,(x+24,y+24),(x+43,y+43),(255,214,110),5)
    return im
bgd_y=bgd('0c0818 181030 261a48 382a62 4c3c7c',9,(150,220,140))
# ---------------------------------------------------------------- found, watched, removed
CUTM=WL['inside']|((Y_>=BASEY[None]-1)&(Y_<BASEY[None]+16));CUTM&=((X_-149)/72)**2+(np.clip(Y_-300,0,None)/118)**4<1;CUTM&=(Y_>TOPY[None]-1)
BED=WL['h'].copy();_q=ramp(np.clip(.60+.10*noise(H,W,2,51)-.12*np.clip((Y_-380)/40,0,1),0,.99),hx('5a1436 8a2848 b84a5c dc7674 f4a690 ffd6bc'),.8);_lum=WL['h'][np.clip(Y_.astype(int)-262,0,110),X_.astype(int)];BED[CUTM]=_lum[CUTM]
_e=CUTM&~(cv2.erode(CUTM.astype(np.uint8),np.ones((13,13)))>0)&(Y_>TOPY[None]+4);BED[_e]=_q[_e];_e2=CUTM&~(cv2.erode(CUTM.astype(np.uint8),np.ones((3,3)))>0)&(Y_>TOPY[None]+2);BED[_e2]=(50,8,30)
def patchsc(t):
    a=c['allt'];r=c['rem'];w=wall(t,.62,PATCHT)
    if t<r+.02:im=w
    else:
        q=t-r;im=BED.copy();motes(im,t);k=ss(q,.02,.40);dy=-int(250*k);dx=int(40*k);S_=np.zeros((H,W,3),np.uint8);M_=np.zeros((H,W),np.uint8);A=np.float32([[1,0,dx],[0,1,dy]]);sm=cv2.warpAffine(CUTM.astype(np.uint8),A,(W,H),flags=0)>0;s=cv2.warpAffine(w,A,(W,H),flags=0);o=(cv2.dilate(sm.astype(np.uint8),np.ones((5,5)))>0)&~sm;im[o]=(255,240,190);im[sm]=s[sm]
        g=ss(q,.20,.56)   # fresh, healthy lining closes the bed
        if g>0:n=CUTM&(Y_>BASEY[None]+18-300*g+7*np.sin(X_/9.));im[n]=WL['h'][n]
    return im
# ---------------------------------------------------------------- ages 25 to 65
def ages(t):
    im=PR['city'].copy()
    for i in range(3):x=int((40+i*120+t*(9+3*i))%340-20);y=50+i*26+int(3*math.sin(t*3+i));f=int(3*math.sin(t*9+i));cv2.polylines(im,[np.array([(x-6,y-f),(x,y),(x+6,y-f)],np.int32)],False,(30,70,96),1)
    for i in range(16):a,b,e,f=RN[i+30];y=int(334+b*170);x=int((a*W+t*12*(1+b))%W);im[y,x:x+3+int(6*b)]=(214,250,236)
    return im
def ageline(v,t):
    a,b,z=c['t25'],c['t65'],c['least'];q=ss(t,c['test']-.02,c['test']+.16)
    if q<=0:return
    y0=int(lp(-120,34,q));x0,x1=34,236;h=112;v[max(0,y0+4):max(0,y0+h+4),14:VW-6]=(10,20,34);v[max(0,y0-2):max(0,y0+h+2),8:VW-8]=(14,20,36);v[max(0,y0):max(0,y0+h),10:VW-10]=(20,44,66)
    if y0<0:return
    y=y0+76;cv2.line(v,(x0,y),(x1,y),(70,100,124),5);u=lp(0,1,ss(t,a+.25,b+.12))
    if t>a:cv2.line(v,(x0,y),(int(lp(x0,x1,u)),y),MINT,5)
    for i in range(9):
        x=int(lp(x0,x1,i/8));on=t>z+.02+i*.095;r=6+int(4*max(0,1-abs(t-z-.05-i*.095)/.1)) if on else 4;cv2.circle(v,(x,y),r+2,(10,18,30),-1);cv2.circle(v,(x,y),r,(255,214,90) if on else (120,150,170),-1)
        if on:cv2.circle(v,(x-1,y-1),2,(255,252,220),-1)
    if t>a:txt(v,(x0-12,y0+32),'25',VT(64),(255,246,226),'lm')
    if t>b-.05:txt(v,(x1+13,y0+32),'65',VT(64),(255,246,226),'rm')
    if t>c['runs']-.3:x=int(lp(82,184,.5));cv2.arrowedLine(v,(98,y0+32),(int(lp(110,172,ss(t,c['runs']-.3,b))),y0+32),(255,214,90),4,tipLength=.25)
    if t>a:txt(v,(135,y0+99),'YEARS OLD',SK,(170,210,214),'mm')
# ---------------------------------------------------------------- the brush, against the tissue only
def brushsc(t):
    a=c['brush'];q=t-a;im=wall(t);dn=ss(q,-.05,.35);up=ss(q,.85,1.3);x=150+13*math.sin(q*9)*(dn>=1)*(1-up);y=lp(-70,48,dn)-34*up;S_=PR['brush'][1 if .3<q<.9 else 0][int(q*16)%8]
    n=0
    for i in range(9):
        t0=.42+i*.05;k=ss(q,t0,t0+.22);px=104+i*11.5;py=float(TOPY[int(px)])+3
        if k<=0:continue
        g=k;tx=x+(RN[i+9][0]-.5)*46;ty=y+16+RN[i+9][1]*52;cx_,cy_=lp(px,tx,g),lp(py,ty,g)-10*math.sin(math.pi*g);r=8;n+=1
        cv2.ellipse(im,(int(px),int(py+1)),(9,3),0,0,360,(226,124,112),-1)
        PR.setdefault('_l',[]).append((cx_,cy_,i))
    sp(im,S_,x,y,1.18)
    for cx_,cy_,i in PR.pop('_l',[]):
        cv2.ellipse(im,(int(cx_),int(cy_)),(11,7),12*(i%3)-10,0,360,(70,14,40),-1);cv2.ellipse(im,(int(cx_),int(cy_)),(9,5),12*(i%3)-10,0,360,(255,190,150),-1);cv2.ellipse(im,(int(cx_)-2,int(cy_)-2),(5,2),12*(i%3)-10,0,360,(255,232,204),-1);cv2.circle(im,(int(cx_),int(cy_)),2,(104,44,132),-1)
    return im
# ================================================================ the film
def hook(t):
    s=.20;op=1-(t/s)**2 if t<s else 0.;return house(t,max(0,op))
def frame(t):
    t=float(t)
    if t>=LOOP:
        q=t-LOOP;im=house(t,ss(q,.10,.34));her(im,0,'R',222,306,.80,False);return cuts(view(im,150,262,1.12)[0],t,C,[])
    if t<c['four']:
        im=hook(t);y,r=drop(t-.42);her(im,t,'R',222,306,.80,False);
        if t>.42:page(im,108,172+y,.70,r)
        dx,dy=shake(t-.20,7);e,f=shake(t-.55,5);v,p=view(im,*[a+b for a,b in zip(keys(t,[(0,(150,262,1.12)),(.5,(150,256,1.14)),(c['four'],(150,236,1.24))]),(dx+e,dy+f,0))]);LB(v,t,.06,c['four']-.03,'NOTHING HURTS','',None,GRN)
    elif t<c['why']:
        a=c['four'];b=c['feels'];im=face(t,gaze=(.10*math.sin(t*1.5),-.03),smile=1. if t>b-.2 else .7,dy=0)
        for i in range(7):q,w,e,f=RN[i+20];u=(t*.35*(1+w)+q)%1;x,y=int(q*W),int(u*H);im[y:y+3,x:x+4]=(150,20,96);im[y:y+2,x:x+3]=(244,96,166)
        v,p=view(im,*keys(t,[(a,(150,236,1.14)),(b,(150,232,1.20)),(b+.25,(150,206,1.42)),(c['why'],(150,204,1.50))]));LB(v,t,a+.03,b-.03,"SHE'S 34",'',None,GRN);LB(v,t,b,c['why']-.03,'SHE FEELS','WONDERFUL',None,GRN)
    elif t<c['virus']:
        a=c['why'];y,r=drop(t-a+.03,-340);im=house(t,0);her(im,t,'R',222,306,.80);page(im,147,214+y,1.08,r);dx,dy=shake(t-a-.10,8);v,p=view(im,*[q+w for q,w in zip(keys(t,[(a,(146,250,1.12)),(a+.4,(146,240,1.18)),(c['virus'],(146,234,1.36))]),(dx,dy,0))]);LB(v,t,a+.12,c['virus']-.03,'SO WHY TEST','A FEW CELLS?',None,GOLD)
    elif t<c['common']:
        a=c['virus'];b=c['met'];im=BGV.copy()
        for i in range(12):          # calendar leaves falling backwards into the past
            q,w,e,f=RN[i+44];u=(t*.42*(1+.5*w)+q)%1;x=int(20+e*260);y=int(H+30-u*(H+80));s=.6+.8*f;ww=int(24*s*abs(math.cos(t*2.2+f*6)))+3;hh=int(28*s);cv2.rectangle(im,(x-ww//2,y-hh//2),(x+ww//2,y+hh//2),(92,88,120),-1);cv2.rectangle(im,(x-ww//2,y-hh//2),(x+ww//2,y-hh//2+int(7*s)),(140,52,86),-1)
        r=lp(.1,2.05,ss(t,a-.05,a+.25))+.05*math.sin(t*3);glow(im,150,220,150,(170,240,110),.5);x,y=150+7*math.sin(t*1.7),220+6*math.sin(t*2.3);S_=PR['v44'];sp(im,S_[int(t*11)%20],x,y,r);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['common'],(150,244,1.24))]));LB(v,t,a+.05,b-.03,'A VIRUS','',None,GRN);LB(v,t,b,c['common']-.03,'MAYBE MET','YEARS AGO',None,GOLD)
    elif t<c['neck']:
        a=c['common'];b=c['called'];im=BGV.copy();k=ss(t,a-.1,a+.4)
        for i in range(34):
            q,w,e,f=RN[(i*2+3)%118];z=.25+.75*(i/33);u=ss(t,a-.05+.35*q,a+.25+.35*q)
            if u<=0:continue
            x=(w*340-20+14*math.sin(t*1.3+f*6)*z);y=(e*540-10+12*math.cos(t*1.1+q*6)*z);S_=PR['v14'];sp(im,S_[int(t*9+i*3)%12],x,y,(.35+1.25*z)*u)
        sp(im,PR['v44'][int(t*11)%20],150+5*math.sin(t*2),222,1.35+.03*math.sin(t*4));v,p=view(im,*keys(t,[(a,(150,244,1.40)),(c['neck'],(150,240,1.12))]));LB(v,t,a+.03,b-.03,"IT'S COMMON",'',None,GOLD);LB(v,t,b,c['neck']-.03,"IT'S CALLED",'HPV',None,GRN)
    elif t<c['into']:
        a=c['neck'];q=t-a;im=womb(t);x,y=lp(212,150,ss(q,0,.75)),lp(400,322,ss(q,0,.75))+3*math.sin(t*5);r=(q*1.7)%1
        ring(im,150,316,20+18*r,(255,226,110),2);glow(im,x,y,20,(190,255,120),.8);vin(im,t,x,y,'v7',.8);v,p=view(im,*keys(t,[(a,(150,254,1.30)),(a+.5,(150,262,1.42)),(c['into'],(150,322,2.7))]));LB(v,t,a+.03,c['into']-.03,'THE NECK','OF HER WOMB',p(150,316),GOLD,366)
    elif t<c['most']:
        a=c['into'];b=c['most']-.32;u=ss(t,a-.05,b);x=FX+7*math.sin(u*9)*(1-u);y=lp(96,FY-2,u);im=wall(t,inf=.2*ss(t,b,b+.2));pts=np.array([(FX+7*math.sin(q*9)*(1-q),lp(float(TOPY[int(FX)])-1,FY-6,q)) for q in np.linspace(0,max(.02,min(1,u*1.06)),24)],np.int32)   # a tiny break in the lining
        if y>TOPY[int(FX)]:cv2.polylines(im,[pts],False,(84,16,44),2)
        glow(im,x,y,26,(190,255,120),.8);vin(im,t,x,y,'v14',lp(.95,.50,u));
        if t>b:ring(im,x,y,8+40*ss(t,b,b+.3),(200,255,120),2)
        v,p=view(im,*keys(t,[(a,(150,214,1.35)),(b,(FX,356,2.0)),(c['most'],(FX,360,2.25))]));LB(v,t,a+.04,c['most']-.03,'INTO ONE CELL','AT THE BASE',None,RED,40)
    elif t<c['never']:
        a=c['most'];b=c['clears'];k=ss(t,a,b)*(1-ss(t,b+.35,c['yr']+.55));im=wall(t,inf=k);n=5
        for i in range(8):
            q=RN[i+10];x=FX+(i-3.5)*13+3*math.sin(t*3+i);y=FY-18-24*q[1]+3*math.cos(t*3+i);al=1-ss(t,b+.25+.06*i,b+.5+.06*i)
            if al>0:vin(im,t,x,y,'v7',.75*(.4+.6*al))
        for i in range(7):
            q=ss(t,a+.10+.07*i,b+.25+.07*i);x=lp(30+i*40,FX+(i-3)*17,q)+3*math.sin(t*4+i);y=lp(500,FY-12-13*(i%3),q)+2.5*math.sin(t*5+i*2);z=ss(t,c['yr']+.1,c['yr']+.6);y+=90*z;sp(im,PR['imm'],x,y,.62*(1+.05*math.sin(t*6+i)))
        v,p=view(im,*keys(t,[(a,(FX,372,2.0)),(b,(FX,356,1.62)),(c['never'],(150,300,1.18))]));LB(v,t,a+.04,c['yr']-.03,'MOST OF THE TIME','BODY CLEARS IT',None,GRN);LB(v,t,c['yr'],c['never']-.03,'GONE IN A YEAR','OR TWO',None,GRN);chipyr(v,t,b,'0' if t<c['yr'] else '1' if t<c['yr']+.22 else '2')
    elif t<c['but']:
        a=c['never'];im=face(t,gaze=(.22,-.10),smile=1.);v,p=view(im,*keys(t,[(a,(150,210,1.34)),(c['but'],(150,206,1.42))]));LB(v,t,a+.03,c['but']-.03,'SHE WOULD','NEVER KNOW',None,GRN)
    elif t<c['rew']:
        a=c['but'];b=c['stays'];im=dim(wall(t,inf=.15),.80 if t>b else 1.);glow(im,FX,FY-6,34+5*math.sin(t*9),(190,255,90),.95);vin(im,t,FX,FY-5+1.2*math.sin(t*6),'v14',.62);
        r=((t-a)*1.5)%1;ring(im,FX,FY-5,14+30*r,(255,90,96),2)
        v,p=view(im,*keys(t,[(a,(150,330,1.45)),(b,(FX,FY-14,2.3)),(c['rew'],(FX,FY-8,3.4))]));v=redge(v,t) if t>b else v;LB(v,t,a+.04,b-.02,'BUT SOMETIMES','',None,GOLD,40);LB(v,t,b,c['rew']-.03,'IT STAYS','',None,RED,40)
    elif t<c['div']:
        a=c['rew'];s=a+.42;f=ss(t,a+.10,s);g=ss(t,s+.05,c['div']);im=NBG.copy();k=BMx<g*1.1;im[k]=NBD[k];helix(im,t,1,max(.001,f),g)
        for i in range(18):q,w,e,h_=RN[i+70];x=int((q*W+t*8)%W);y=int((w*H+t*13*(1+e))%H);im[y:y+2,x:x+2]=(150,110,190)
        if s<t<s+.3:ring(im,150,256,60+160*(t-s),(210,255,130),3)
        dx,dy=shake(t-s,6);v,p=view(im,*[q+w for q,w in zip(keys(t,[(a,(166,256,1.50)),(s,(152,256,1.30)),(c['div'],(150,256,1.12))]),(dx,dy,0))]);LB(v,t,a+.04,c['div']-.03,'IT REWRITES','THE INSTRUCTIONS',None,GRN)
    elif t<c['slow']:
        a=c['div'];b=c['div1'];d=c['div2'];k=ss(t,b-.12,b+.26);j=ss(t,d-.14,d+.22);im=DBG.copy();o=1+.012*math.sin(t*7);sx=lp(0,50,k);r=lp(lp(80,56,k),50,j);sy=lp(0,51,j);sx=lp(sx,50,j)
        cs=[(150,232,r*o)] if k<=0 else [(150-sx,232,r*o),(150+sx,232,r/o)] if j<=0 else [(150+u*sx,232+w*sy,r*(o if u*w>0 else 1/o)) for u in(-1,1) for w in(-1,1)]
        cellsim(im,t,cs);v,p=view(im,*keys(t,[(a,(150,240,1.62)),(b+.2,(150,240,1.24)),(c['slow'],(150,242,1.14))]));LB(v,t,a+.03,c['cop']-.03,'THE CELL DIVIDES','',None,RED);LB(v,t,c['cop'],c['slow']-.03,'ITS COPIES','DIVIDE TOO',None,RED)
    elif t<c['pain']:
        a=c['slow'];q=(t-a)/(c['pain']-.12-a);pr=.04+.96*cl(q)**1.05;im=wall(t,pr);y=lp(FY-20,250,cl(q));v,p=view(im,*keys(t,[(a,(150,370,2.1)),(c['layer'],(150,338,1.62)),(c['pain'],(150,276,1.14))]));LB(v,t,a+.04,c['take']-.03,'LAYER BY LAYER','',None,LILA);LB(v,t,c['take'],c['pain']-.03,'THEY TAKE OVER','THE LINING',None,RED)
    elif t<c['fift']:
        a=c['pain'];b=c['bleed'];im=face(t,gaze=(-.18+.3*ss(t,a+.3,b),-.02),smile=1.,sc=.92,dy=34);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['fift'],(150,242,1.24))]));hud(v,'0',ss(t,a,a+.12),True,t);LB(v,t,a+.04,b-.03,'NO PAIN','',None,GRN);LB(v,t,b,c['fift']-.03,'NO BLEEDING','',None,GRN)
    elif t<c['sil']:
        a=c['fift'];z=c['canc'];q=cl((t-a)/(z-.05-a));iv=ss(t,z,z+.35);n=int(q*15);s='15-20' if n>=15 or t>z-.35 else str(n);im=wall(t,.03+.97*q,inv=iv)
        dx,dy=shake(t-z,8)
        if t<z:plaque(im,150,424,'NOT CANCER YET',(255,244,214),(24,110,100))
        v,p=view(im,*[u+w for u,w in zip(keys(t,[(a,(150,300,1.20)),(z,(150,296,1.24)),(z+.25,(168,330,1.42)),(c['sil'],(168,334,1.46))]),(dx,dy,0))]);hud(v,s,1-ss(t,z-.05,z+.12),False,t);LB(v,t,c['num'],z-.02,'15 TO 20 YEARS','TO BECOME',None,GOLD,82);LB(v,t,z,c['sil']-.03,'A CANCER','',None,RED,40);v=redge(v,t) if t>z else v
    elif t<c['allt']:
        a=c['sil'];b=c['also'];im=years(t);v,p=view(im,*keys(t,[(a,(150,258,1.17)),(b,(150,262,1.11)),(c['allt'],(150,262,1.14))]));LB(v,t,a+.04,b-.03,'THAT SILENCE','IS THE DANGER',None,RED);LB(v,t,b,c['allt']-.03,"IT'S ALSO",'THE CHANCE',None,GRN);v=redge(v,t) if t<b else v
    elif t<c['wait']:
        a=c['allt'];im=patchsc(t);f,w,r=c['found'],c['watch'],c['rem']
        if t<r:
            x=lp(20,149,ss(t,a,f));y=250;R=70;d=np.hypot(X_-x,Y_-y);k=d>R;im[k]=(im[k]*.45).astype(np.uint8);k=(d<R)&(BMx<.22);im[k]=np.clip(im[k].astype(int)+(46,42,10),0,255);ring(im,x,y,R,(255,226,130),4);cv2.line(im,(int(x+50),int(y+50)),(int(x+92),int(y+92)),(20,12,24),15);cv2.line(im,(int(x+51),int(y+51)),(int(x+90),int(y+90)),(230,170,70),9)
        v,p=view(im,*keys(t,[(a,(130,262,1.14)),(f,(150,268,1.24)),(r,(150,270,1.28)),(c['wait'],(150,262,1.14))]))
        for i,(s,q) in enumerate((('FOUND',f),('WATCHED',w),('REMOVED',r))):
            pass
        LB(v,t,a+.04,w-.03,'IT CAN BE','FOUND',None,GOLD);LB(v,t,w,r-.02,'WATCHED','',None,GOLD);LB(v,t,r,c['wait']-.03,'OR REMOVED','',None,GRN)
    elif t<c['abu']:
        a=c['wait'];b=c['late'];z=c['toolong'];im=house(t,0);q=ss(t,a,c['abu']);x=BMx<.95;im=np.clip(im*np.array([lp(1,.62,q),lp(1,.48,q),lp(1,.70,q)]),0,255).astype(np.uint8)   # the light goes while she waits
        her(im,t,'L',118,320,.92);v,p=view(im,*keys(t,[(a,(140,240,1.12)),(c['abu'],(134,214,1.34))]));k=card(v,t-a-.05,'NO SYMPTOMS,','NO TEST',250) if t>a+.05 else None
        if k:cross(v,t-b-.1,*k)
        LB(v,t,a+.10,b-.03,'WAITING FOR','A SYMPTOM?',None,GOLD);LB(v,t,b,c['abu']-.03,'MAY BE','TOO LONG',None,RED);v=redge(v,t) if t>b else v
    elif t<c['brush']:
        a=c['abu'];im=ages(t);v,p=view(im,*keys(t,[(a,(130,240,1.30)),(c['test'],(160,262,1.14)),(c['brush'],(176,262,1.14))]));ageline(v,t);LB(v,t,a+.04,c['test']-.03,'IN ABU DHABI','',None,GRN);LB(v,t,c['test']+.02,c['least']-.03,'TEST FROM 25','TO 65',None,GRN);LB(v,t,c['least'],c['brush']-.03,'AT LEAST EVERY','5 YEARS',None,GOLD)
    elif t<c['end']:
        a=c['brush'];im=brushsc(t);v,p=view(im,*keys(t,[(a,(150,210,1.16)),(a+.6,(150,176,1.55)),(c['end'],(150,190,1.42))]));LB(v,t,a+.04,c['few']-.03,'A SMALL BRUSH','',None,GRN);LB(v,t,c['few'],c['end']-.03,'A FEW CELLS,','A FEW MINUTES',None,GRN)
    else:
        a=c['end'];b=c['day'];im=house(t,0);her(im,t,'R',222,306,.80)
        y,r=drop(t-b+.04);page(im,108,172+y,.70,r) if t>b-.04 else 0;z=ss(t,b+.32,b+.62)
        if z>0:
            tick(im,104,184,z,1.5)
            if z>=1:ring(im,106,182,40+60*(((t-b)*.9)%1),(120,250,210),2)
        v,p=view(im,*keys(t,[(a,(206,186,1.66)),(b,(200,192,1.50)),(b+.3,(152,236,1.22)),(LOOP,(150,262,1.12))]));LB(v,t,a+.04,b-.03,'SHE FEELS','WONDERFUL',None,GRN);LB(v,t,b,LOOP-.04,'EXACTLY THE DAY','TO LOOK',None,GRN)
    return cuts(v,t,C,CUTS)
BGV=bgd('06121c 0c2230 143848 1e5260 306e78',7,(150,220,130))
CUTS=['four','why','virus','common','neck','into','most','never','but','rew','div','slow','pain','fift','sil','allt','wait','abu','brush','end']
if __name__=='__main__':main('quietcell',frame,DUR,sys.argv)
