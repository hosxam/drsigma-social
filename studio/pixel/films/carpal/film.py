import sys;sys.path.insert(0,'/home/claude/px/vid/carpal')
from tunnel import *
import kit
C,DUR=cues('carpal',dict(why=('why does',0,-.08),go=('go into',0,-.08),tun=('theres a',0,-.06),bone=('bone underneath',0,-.06),band=('and a tough',0,-.04),nine=('and through',0,-.05),one=('and one',0,.02),room=('there was',0,-.08),lining=('then the lining',0,-.05),sleep=('and while',0,-.08),bends=('wrist bends',0,.0),tight=('the tunnel gets',0,-.08),only=('and the only',0,-.05),quiet=('so it goes',0,-.08),thumb=('thumb',0,-.10),index=('index',0,-.06),middle=('middle',0,-.06),half=('and half',0,-.05),little=('but look',0,-.08),fine=('it feels',0,-.05),its=('because',0,-.04),bad=('bad blood',0,-.08),trap=('a trapped',0,-.08),that=('and that one',0,-.05),told=('just told',0,-.05),keep=('so keep',0,-.08),straight=('wrist straight',0,-.05),splint=('a simple',0,-.05),still=('its still',0,-.08),ster=('a steroid',0,-.08),muscle=('but if',0,-.08),melt=('is melting',0,-.05),dont=('dont wait',0,-.08),open=('open the',0,-.02),three=('three in',1,-.08),shake=('shake it',0,-.05),check=('and check',0,-.05)),tail=1.05)
TEAL=(20,150,138);AMB=(230,150,30);VIO=(140,90,220);BLUE=(60,130,220)
D_='/home/claude/px/vid/carpal/';LD=lambda n:pickle.load(open(D_+n+'.pkl','rb'))
# ------------------------------------------------ hand sprites -> skin + numb versions
SKN=hx('2a0d12 4c1a1c 74302a 9a4a38 ba664a d48660 e6a67c f2c29a fadcb8 fff0d8');RDN=hx('340c14 5e1a22 8a3030 ae4840 ca6452 de826a eca088 f6bca4 fcd6c0 ffecdc');GRY=hx('0e1022 1c1f3c 2e335a 454c78 5e6794 7a84ac 98a2c2 b6bfd6 d2d9e8 ecf0f8');PLE=hx('1c1c26 34343e 50505a 6c6c76 888890 a2a2a8 bab9bc d0cecd e4e1dc f6f3ec')
SPL=hx('04121c 08242e 0c3a46 12525e 1a6c76 2a8a90 4caaaa 80c8c2 b8e4da ecfaf2')
class Hand:
    def __init__(s,o):
        h,w=o['m'].shape;bb=DM[:h,:w]-.5;v=o['v'];ix=np.clip(np.floor(np.clip(v,0,.999)*10+bb*.62),0,9).astype(int);s.ix=ix
        im=np.where((o['red']+bb*.7>.46)[...,None],RDN[ix],SKN[ix]);g=GRY[ix].copy();pl=PLE[ix].copy();n=o['nail']>0
        for q,c in((im,(255,226,220)),(g,(206,214,240)),(pl,(230,230,230))):q[n]=np.clip(q[n]*.75+np.array(c)*.27,0,255);q[o['ne']]=q[o['ne']]*.72;q[o['e']]=(30,10,22)
        s.skin,s.grey,s.pale=(q.astype(np.uint8) for q in(im,g,pl));s.m=o['m'];s.part=o['part'].astype(int);s.part[(s.part==1)&(np.abs(o['side'])>.118)]=0;s.half=(s.part==4)&(o['side']<=0);s.jp=o['jp'];s.wr=o['wr'];s.a=o['a'];s.b=o['b'];s.o=o
        s.sh=np.roll(np.roll(s.m,9,0),7,1)&~s.m
    def draw(s,im,num=(0,0,0,0),pale=None,shade=1.):
        """num = numbness 0..1 of thumb, index, middle, thumb-side half of the ring finger"""
        im[s.sh]=(im[s.sh]*.55).astype(np.uint8);a=s.skin.copy()
        for f,k in zip((1,2,3,4),num):
            if k>0:q=(s.half if f==4 else s.part==f)&(DM<k*1.02);a[q]=s.grey[q]
        if pale is not None:q=(s.a<pale)&(DM<1.02);a[q]=s.pale[q]
        im[s.m]=a[s.m]
SH=[Hand(o) for o in LD('shake')];WG=[SH[6]]+[Hand(o) for o in LD('wig')];TH=[Hand(o) for o in LD('thenar')];SD=[Hand(o) for o in LD('side')]
PH=SH[6]
def pins(im,h,num,t,n=70):
    """tingling: tiny sparks all over the numb skin"""
    r=np.random.default_rng(int(t*12));
    for f,k in zip((1,2,3,4),num):
        if k<.3:continue
        ys,xs=np.nonzero(h.half if f==4 else h.part==f)
        for i in r.integers(0,len(ys),n//(8 if f==4 else 5)):
            x,y=xs[i],ys[i];
            if 1<x<W-2 and 1<y<H-2:im[y,x-1:x+2]=(226,214,255);im[y-1:y+2,x]=(226,214,255);im[y,x]=(255,255,255)
def halo(im,h,mask,col,t,k=1.):
    """soft light round one part"""
    x0,x1,y0,y1=0,W,40,330;z=mask[y0:y1].astype(np.uint8);p=.5+.5*math.sin(t*7)
    for r,a in((13,.30),(9,.55),(5,1.)):
        q=(cv2.dilate(z,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)))>0)&~(h.m[y0:y1])&(DM[y0:y1]<a*k*(.65+.35*p));im[y0:y1][q]=col
    q=(z>0)&(DM[y0:y1]<.30*k*(.6+.4*p));im[y0:y1][q]=np.clip(im[y0:y1][q]*.6+np.array(col)*.45,0,255).astype(np.uint8)
# ------------------------------------------------ the bedroom (plum dark, moon through a blind, teal clock)
def bedroom():
    im=ramp(np.clip(.34+.06*N3+.04*N2-.12*(Y_/H)+.14*np.exp(-((X_-230)**2+(Y_-120)**2)/2/110**2),0,.99),hx('10081a 1a0e2a 28163c 382050 4a2c66 60407e'),.9)
    k=((X_+0).astype(int)%34==0);im[k]=(im[k]*.72).astype(np.uint8)
    # moonlight bars thrown on the wall by the blind
    u=(Y_-40+.42*(X_-150));bar=((u%26)<12)&(X_+.25*Y_>150)&(X_+.25*Y_<330)&(Y_>24)&(Y_<300);k=bar&(DM<.62);im[k]=np.clip(im[k]*.62+np.array([150,140,226])*.42,0,255).astype(np.uint8)
    # window with blind, left
    x0,y0,x1,y1=-6,20,74,178;im[y0-6:y1+8,0:x1+7]=(14,8,24);im[y0-4:y1+5,0:x1+5]=(120,96,140);im[y0-4:y0-2,0:x1+5]=(186,164,204);im[y0:y1,0:x1]=ramp(np.clip(.25+.5*(Y_[y0:y1,0:x1]-y0)/160,0,.99),hx('0a0c2c 141a4c 24306e 3c4c94'),.8)
    M.blob(im,42,66,15,15,hx('9aa0c0 c6cce0 eceef6 ffffff'),(30,34,70))
    for y in range(y0,y1,11):im[y:y+5,0:x1]=(96,76,128);im[y:y+1,0:x1]=(178,158,214);im[y+5:y+6,0:x1]=(18,10,34)
    for x in(14,58):im[y0:y1,x:x+2]=(210,196,230)
    im[y1+5:y1+11,0:x1+10]=(146,120,162);im[y1+11:y1+13,0:x1+10]=(24,12,34)
    # night stand with the clock
    im[352:H,0:104]=ramp(np.clip(.5-.25*(Y_-352)/150+.10*np.sin(Y_*.5+2*np.sin(X_*.05))+.06*N2,0,.99),hx('1a0c14 32161e 4e242a 6e3836 8e5046'),.8)[352:H,0:104];im[350:356,0:108]=(166,98,78);im[350:351,0:108]=(226,156,118);im[356:358,0:108]=(24,10,18);im[392:394,6:98]=(24,10,18);M.blob(im,52,412,5,5,hx('8a6a30 d8b05a fff0b0'),(24,10,18))
    # lamp, off
    k=(np.abs(X_-262)<20+.30*(Y_-300))&(Y_>296)&(Y_<336);im[k]=ramp(np.clip(.5-.02*(X_-258)+.05*N1,0,.99),hx('2c1c40 4a3464 6c528a 9276b0'),.7)[k];im[336:396,260:264]=(90,70,110);im[394:H,216:W]=ramp(np.clip(.4+.08*N2,0,.99),hx('1a0c14 32161e 4e242a 6e3836'),.8)[394:H,216:W];im[392:396,214:W]=(150,88,74)
    return im
def quilt(y0,seed=2,amp=10):
    """patchwork cover; returns image and mask"""
    top=y0+amp*np.sin(X_*.021+1.)+4*np.sin(X_*.06);m=Y_>top;c=((X_+.18*Y_)//44).astype(int);r_=((Y_-top)//40).astype(int);z=(c*3+r_*5)%4;v=.52+.10*N2+.05*N1+.16*np.sin(X_*.045+.6*np.sin(Y_*.03))-.10*((Y_-top)/140);P=[hx(q) for q in('2a0a1e 56163a 8a2852 b84a6c e07e8e','241030 40205a 643a86 8c5cae b68ad2','3a1a10 6c3418 a05a24 cc8a3a f0c06c','0c2030 143c50 206074 3c8a94 74bcb8')];im=np.zeros((H,W,3),np.uint8)
    for i in range(4):k=m&(z==i);im[k]=ramp(np.clip(v,0,.99),P[i],.8)[k]
    e=m&((((X_+.18*Y_)%44)<1.3)|(((Y_-top)%40)<1.3));im[e]=(im[e]*.45).astype(np.uint8);st=m&(((((X_+.18*Y_)%44)-5)**2<.6)&((Y_.astype(int)%6)<3)|((((Y_-top)%40)-5)**2<.6)&((X_.astype(int)%6)<3));im[st]=(246,214,190);k=m&(Y_<top+3);im[k]=(240,196,196);k=(~m)&(Y_>top-2);im[k]=(20,8,20);return im,m
ROOM=bedroom();QI,QM=quilt(462)
def clock(im,t,x0=12,y0=310,s='3:00'):
    x1,y1=x0+72,y0+40;im[y0-2:y1+1,x0-2:x1+2]=(8,6,16);im[y0:y1,x0:x1]=(52,40,70);im[y0:y0+2,x0:x1]=(136,116,164);im[y0+5:y1-6,x0+4:x1-4]=(2,22,24);glow(im,x0+36,y0+20,50,(30,190,180),.30);im[y0+5:y1-6,x0+4:x1-4]=(2,22,24);a,b=s.split(':');txt(im,(x0+30,y0+19),a,VT(32),(90,250,226),'rm');txt(im,(x0+40,y0+19),b,VT(32),(90,250,226),'lm')
    if int(t*2.5)%2==0:im[y0+14:y0+17,x0+34:x0+37]=(90,250,226);im[y0+23:y0+26,x0+34:x0+37]=(90,250,226)
def dust(im,t,n=22,col=(170,160,230)):
    r=np.random.default_rng(8)
    for i in range(n):
        x=(r.uniform(0,W)+6*math.sin(t*.7+i)+t*r.uniform(2,6))%W;y=(r.uniform(20,330)-t*r.uniform(2,8))%330;
        if math.sin(t*2+i*1.7)>-.2:im[int(y),int(x)]=col
def night(t,h,num,lit=0.,pin=True,gh=()):
    im=ROOM.copy();clock(im,t);dust(im,t)
    for g,a in gh:q=g.m&(DM<a);im[q]=(g.skin[q]*.62).astype(np.uint8)
    if lit>0:halo(im,h,h.part==5,(120,250,214),t,lit)
    h.draw(im,num);
    if lit>0:halo(im,h,h.part==5,(120,250,214),t,lit)
    if pin:pins(im,h,num,t)
    im[QM]=QI[QM];return im
def swing(t,a,b,f=4.6,A=4.9):
    """index into the shake frames; eases in after a, out before b"""
    k=ss(t,a-.06,a+.10)*(1-ss(t,b-.25,b));return 6+A*k*math.sin(2*math.pi*f*(t-a))+.35*math.sin(t*1.8)*(1-k),k
def ghosts(t,a,b):return [(sh_(swing(t-d,a,b)[0]),k) for d,k in((.07,.16),(.035,.34))]
def sh_(i):return SH[int(round(cl(i,0,12)))]
# ------------------------------------------------ gauge: room left in the tunnel
def panel(v,x,y,w,h):v[y+3:y+h+3,x+3:x+w+3]=(6,6,12);v[y-2:y+h+2,x-2:x+w+2]=(10,8,18);v[y-1:y+h+1,x-1:x+w+1]=(104,112,136);v[y:y+h,x:x+w]=(18,18,32)
def space(v,t,k,y=26):
    j=int(round(1.6*math.sin(t*50))) if k<.06 else 0;x=14+j;panel(v,x,y,172,26);txt(v,(x+7,y+13),'SPACE',VT(32),(255,170,150) if k<.12 else (206,226,226),'lm');n=9
    for i in range(n):
        a=x+77+i*10;on=k*n>i+.35;c=((250,70,60),(250,120,50),(246,180,60),(220,210,80),(160,216,96),(100,210,130),(70,206,160),(60,210,186),(80,226,214))[i] if on else (46,44,64);v[y+6:y+20,a:a+8]=c
        if on:v[y+6:y+8,a:a+8]=tuple(min(255,q+50) for q in c)
    if k<.06 and int(t*6)%2:v[y+5:y+21,x+76:x+76+n*10]=np.clip(v[y+5:y+21,x+76:x+76+n*10].astype(int)+np.array([90,0,0]),0,255).astype(np.uint8)
def tag(v,x,y,s,col=(246,241,226),bg=(18,16,24)):
    f=VT(32);w=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=f))+12;x=int(cl(x-w/2,4,VW-w-4));y=int(y);v[y-1:y+29,x-1:x+w+1]=(230,224,206);v[y:y+28,x:x+w]=bg;txt(v,(x+w//2+1,y+14),s,f,col,'mm')
# ------------------------------------------------ nerve map on the palm
_s=float(np.hypot(*(PH.wr-np.array(PH.jp[3][0])))) 
_i=np.nonzero(PH.m&(np.abs(PH.a)<.01)&(np.abs(PH.b)<.02));_j=np.nonzero(PH.m&(np.abs(PH.a-.5)<.01)&(np.abs(PH.b)<.02));SC=(np.mean(_i[0])-np.mean(_j[0]))/.5
Q=lambda a,b:(PH.wr[0]-SC*b,PH.wr[1]-SC*a)
def fside(f,s,r=5.5):
    """line up one side of a finger; s=-1 thumb side, +1 little-finger side (screen x)"""
    J=[np.array(p,float) for p in PH.jp[f]];o=[]
    for i,p in enumerate(J):
        d=(J[min(3,i+1)]-J[max(0,i-1)]);d/=np.linalg.norm(d);nn=np.array([-d[1],d[0]]);rr=r*(1 if i<3 else .3);o.append(p+nn*s*rr*(1.35 if f==1 else 1)-(d*7 if i==3 else 0))
    return o
def smooth(P,n=60):
    P=np.array(P,float)
    for _ in range(3):P=np.concatenate([P[:1],np.stack([P[:-1]*.75+P[1:]*.25,P[:-1]*.25+P[1:]*.75],1).reshape(-1,2),P[-1:]])
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];u=np.linspace(0,d[-1],max(8,int(d[-1]/2)));return np.stack([np.interp(u,d,P[:,0]),np.interp(u,d,P[:,1])],1)
TK=[Q(-1.3,.02),Q(-.6,.01),Q(-.05,.02),Q(.30,.03)]
MED={1:[smooth([Q(.30,.03),Q(.42,.10),Q(.48,.20)]+fside(1,s)[1:]) for s in(-1,1)],2:[smooth([Q(.30,.03),Q(.55,.08),Q(.80,.17)]+fside(2,s)) for s in(-1,1)],3:[smooth([Q(.30,.03),Q(.60,.03),Q(.82,.0)]+fside(3,s)) for s in(-1,1)],4:[smooth([Q(.30,.03),Q(.55,-.03),Q(.78,-.11)]+fside(4,-1))]}
TRK=smooth(TK);UTK=smooth([Q(-1.3,-.20),Q(-.6,-.19),Q(0,-.19),Q(.32,-.18)]);ULN=[smooth([Q(.32,-.18),Q(.56,-.22),Q(.76,-.25)]+fside(5,s,4.5)) for s in(-1,1)]+[smooth([Q(.32,-.18),Q(.56,-.18),Q(.74,-.18)]+fside(4,1))]
def ln(im,P,c0,c1,w=2):P=[np.round(P).astype(np.int32)];cv2.polylines(im,P,False,(40,14,18),w+2);cv2.polylines(im,P,False,c0,w);cv2.polylines(im,[P[0]-np.array([1,0],np.int32)],False,c1,1)
def pulse(im,P,t,n=2,sp=90,col=(255,255,210),ph=0.):
    """signals run from the finger tip down to the wrist"""
    L=len(P)
    for i in range(n):
        j=int(L-1-((t*sp/2+ph+i*L/n)%L));x,y=P[j];x,y=int(x),int(y)
        if 2<x<W-3 and 2<y<H-3:im[y-2:y+3,x-2:x+3]=(120,70,10);im[y-1:y+2,x-2:x+3]=col;im[y-2:y+3,x-1:x+2]=col
_bn=np.zeros((H,W),bool);_bn[:]=PH.m&(PH.a>.02)&(PH.a<.30)&(PH.b<.27)&(PH.b>-.27)
def bandover(im):
    v=.62+.18*np.sin(PH.a*95+N2*.8)+.05*N1;k=_bn&(DM<.80);im[k]=ramp(np.clip(v,0,.99),hx('786a80 a89cac d4ccd0 f4eeea'),.6)[k];e=_bn&~(cv2.erode(_bn.astype(np.uint8),np.ones((3,3)))>0);im[e]=(56,30,46)
def nervehand(im,t,num,med=1.,band=True,uln=1.,h=None):
    h=h or PH;h.draw(im,num);Y=((236,176,30),(255,236,140));G=((104,104,128),(160,160,182))
    for f,k in zip((1,2,3,4),num):
        for P in MED[f]:ln(im,P,*(G if k>.5 else Y))
        if k<=.5:
            for i,P in enumerate(MED[f]):pulse(im,P,t,2,ph=f*13+i*9)
    dead=min(num)>.5;ln(im,TRK,*(Y if not dead else G),4)
    if not dead:pulse(im,TRK,t,3)
    if band:bandover(im)
    if uln>0:
        for P in ULN+[UTK]:ln(im,P,(40,190,170),(190,255,236))
        for i,P in enumerate(ULN+[UTK]):pulse(im,P,t,2,col=(230,255,246),ph=i*17)
HBG=bgd('0c0a20 16122e 221c44 32285e 483a7c',23,(150,200,110))
def lab(t):im=HBG.copy();dust(im,t,30,(120,110,190));return im
# ------------------------------------------------ side view: asleep
def sleepbg():
    im=ROOM.copy();im=np.roll(im,-70,0);im[-70:]=im[-71:-70];im=(im*.8).astype(np.uint8)
    d=np.zeros((H,W));cx,cy=40,214;u=np.abs((X_-cx)/124);v=np.abs((Y_-cy)/74);r=(u**3.2+v**3.2)**(1/3.2)+.02*np.sin(X_*.09)+.02*np.sin(Y_*.11);k=r<1;sh=(np.roll(r,(10,8),(0,1))<1)&~k;im[sh]=(im[sh]*.5).astype(np.uint8);V_=.72-.0030*(X_-20)-.0036*(Y_-166)+.05*N2+.02*N1-.16*np.clip((r-.75)*4,0,1)+.10*np.sin((X_*.6+Y_)*.07+N3)*np.exp(-((Y_-196)/60)**2);bars=(((Y_+.4*X_)%26)<12)&(DM<.5);im[k]=ramp(np.clip(V_+.10*bars,0,.99),hx('1e1a3c 38305e 584e86 7e74ac a69ccc cec6e6 f0ecfa'),.8)[k];e=k&(r>.975);im[e]=(24,18,44);k=(X_>180)&(Y_>320);im[k]=ramp(np.clip(.44+.08*N2+.10*np.sin(Y_*.5+2*np.sin(X_*.05)),0,.99),hx('1a0c14 32161e 4e242a 6e3836'),.8)[k];im[318:323,176:]=(150,88,74);im[323:325,176:]=(20,8,16);return im
SBG=sleepbg();Q2,Q2M=quilt(404,5,8)
def splintmask(h,k):
    a1=lp(-1.05,.60,k);J=[np.array(q,float) for q in h.jp[1]];p0=J[0]*.25+J[1]*.75;d=J[3]-p0;L=np.linalg.norm(d);d/=L;al=np.clip((X_-p0[0])*d[0]+(Y_-p0[1])*d[1],0,L);hole=np.hypot(X_-p0[0]-al*d[0],Y_-p0[1]-al*d[1])<17
    return h.m&(h.a<a1)&(h.a>-1.05)&(h.part!=2)&(h.part<3)&~hole,hole
def side(t,i,num=(0,0,0,0),spl=0.,nv=0.,s='1:20',dead=0.):
    h=SD[int(round(cl(i,0,8)))];im=SBG.copy();clock(im,t,194,278,s);dust(im,t,16);b=1.6*math.sin(t*1.9);dy=int(round(b));tmp=im.copy();h.draw(tmp,num)
    if spl>0:
        z,hole=splintmask(h,spl);z2=(cv2.dilate(z.astype(np.uint8),np.ones((7,7)))>0)&~(h.m&~z)&~hole;o=(cv2.dilate(z2.astype(np.uint8),np.ones((3,3)))>0);tmp[o]=(4,10,18);v=np.where(h.m,h.o['v'],0.);v=cv2.dilate(v.astype(np.float32),np.ones((7,7)));v=cv2.blur(v,(5,5));u=.92*v+.04*np.sin(X_*1.5)*np.sin(Y_*1.5);tmp[z2]=ramp(np.clip(u-.04,0,.99),SPL,.7)[z2]
        x=X_-0
        for c in(-.80,-.40,.10,.44):         # straps
            if lp(-1.05,.60,spl)<c+.05:continue
            xx=h.wr[0]+c*SDS;q=z2&(np.abs(X_-xx)<8);tmp[q]=ramp(np.clip(v+.02,0,.99),hx('0c0a18 1c1a30 302c4c 4a4470 6e6898 a49cc8'),.6)[q];q=z2&((np.abs(X_-xx-8.6)<1)|(np.abs(X_-xx+8.6)<1));tmp[q]=(4,8,16);q=z2&(np.abs(X_-xx)<5)&(np.abs(Y_-h.wr[1]+2)<6);tmp[q]=(196,206,226)
    if nv>0:                                  # the nerve under the skin, kinked at the wrist
        P=nervepath(h);ln(tmp,P,*(((236,176,30),(255,236,140)) if dead<.5 else ((104,104,128),(160,160,182))),4)
        if dead<.5:pulse(tmp,P,t,3)
    if dy:tmp=np.roll(tmp,dy,0);tmp[:4]=im[:4]
    im=tmp;im[Q2M]=Q2[Q2M];return im
SDS=520/4.3
def nervepath(h):
    w=np.array(h.wr);m3=np.array(h.jp[3][0]);d=(m3-w)/np.linalg.norm(m3-w);pn=np.array([-d[1],d[0]]);J2=[np.array(q) for q in h.jp[2]];return smooth([(w[0]-1.0*SDS,w[1]+4),(w[0]-.45*SDS,w[1]+5),tuple(w+np.array([-8,7])),tuple(w+d*.12*SDS+pn*8),tuple(w+d*.42*SDS+pn*8),tuple(m3+pn*4),tuple(J2[1]),tuple(J2[2]),tuple(J2[3])])
# ------------------------------------------------ syringe
def syr(NL=150):
    n=np.zeros((60,300,3),np.uint8);m=np.zeros((60,300),bool);c=30
    def R(x0,x1,h,pal):
        y=np.arange(60)[:,None]-c;k=(np.abs(y)<h)&np.ones((1,300),bool);k[:,:x0]=False;k[:,x1:]=False;u=y/h*np.ones((1,300));n[k]=ramp(np.clip(.62-.42*u-.25*np.abs(u)**3,0,.99),hx(pal),.6)[k];m[k]=True
    def Bx(x0,x1,h):R(x0-2,x1+2,h+2,'140e1c 140e1c')
    Bx(4,NL,1);R(4,NL,1.8,'8494a8 dce8f2 ffffff');Bx(NL,NL+16,7);R(NL,NL+16,7,'0c4a50 1a8088 38b8b4 98ece0');Bx(NL+16,300,17);R(NL+16,300,17,'50707e 86a8b4 b8d4da e2f2f4 ffffff');n[c-13:c+13,NL+18:300]=ramp(np.clip(.6-.03*(np.arange(-13,13)[:,None]*np.ones((1,300-NL-18))),0,.99),hx('8a92a8 b8c2d4 dfe6f0 ffffff'),.7);
    for i in range(1,10):n[c-16:c-(6 if i%4 else 1),NL+16+i*12:NL+18+i*12]=(24,28,44)
    return n,m
SYI,SYM=syr()
def syringe3(im,x,y,rot):
    ca,sa=math.cos(math.radians(rot)),math.sin(math.radians(rot));put(im,SYI,SYM,x+148*ca,y+148*sa,1.,-rot)
def hilite(im,k,t,col):
    q=k&(DM<.34+.22*math.sin(t*10));im[q]=np.clip(im[q]*.5+np.array(col)*.55,0,255).astype(np.uint8)
_B,_G,_rin=bones();_BE=(cv2.dilate(_B.astype(np.uint8),np.ones((3,3)))>0)&~(cv2.erode(_B.astype(np.uint8),np.ones((3,3)))>0)
_tt=top(X_);_BD=(Y_<_tt)&(Y_>_tt-13)&(X_>56)&(X_<246)
# ------------------------------------------------ wasting thumb muscle
def thenar(t,k):
    f=k*6;h=TH[int(round(f))];im=lab(t);h.draw(im,(.8,.8,.8,.8));sc=520/2.05;w=np.array(h.wr);q=lambda a,b:(w[0]-sc*b,w[1]-sc*a)
    # the muscle itself, seen through the skin: a fan from the band to the thumb
    a,b=h.a,h.b;u=((a-.35)*.62+(b-.22)*.78)/.31;sp=np.clip(1.02-.42*u,.3,1.5);v0=(-(a-.35)*.78+(b-.22)*.62)/(.165*sp);v_=v0/lp(1,.26,k);rf=np.abs(u)**2.4+v0**2;r=np.abs(u)**2.4+v_**2
    g=h.m&(rf<1)&(DM<1.25*k*(1-rf*.6));im[g]=(im[g]*.70).astype(np.uint8)
    lum=.60+.17*np.sin(v_*11*lp(1,.55,k)+.8*np.sin(u*4)+N3*.5)+.07*np.sin(v_*23)-.20*r+.05*N1-.10*(v_-.3)*0+.12*np.exp(-((v_+.35)/.3)**2);z=h.m&(r<1)&(DM<np.clip((1-r)*5,0,1)*lp(.90,.80,k));A_=ramp(np.clip(lum,0,.99),hx('4a0a16 861a22 bc3a34 e06a50 fca884'),.7);B_=ramp(np.clip(lum,0,.99),hx('4a2a2a 7a4a40 a87860 d0a888 ecd0b0'),.7);im[z]=np.where((DM<k*.7)[...,None],B_,A_)[z]
    if k>.12:dsh=h.m&(np.abs(rf-1)<.09)&((np.arctan2(v0,u)*9%1.2)<.72);im[dsh]=(255,240,220)
    rr=np.random.default_rng(3)
    for i in range(26):          # fibres crumble off
        p=(t*rr.uniform(.6,1.1)+rr.uniform())%1;an=rr.uniform(0,6.28);x,y=q(.36+.20*math.sin(an)*.6,.24+.18*math.cos(an)*.7);y2=y+46*p*p+4;x2=x+10*math.sin(an)*p
        if .02<k<.98 and p<.85 and 2<x2<W-3 and 2<y2<H-3:im[int(y2):int(y2)+3,int(x2)-2:int(x2)+2]=(196,70,60) if i%2 else (120,30,36)
    return im,q(.36,.24)
# ------------------------------------------------ film
def sec(t,cam,**kw):
    im,nv,P=tunnel(t,**kw);v,p=view(im,*cam);return im,v,p,nv
def frame(t):
    c=C;ptr=None
    if t<c['tun']:
        i,k=swing(t,.0,c['go']-.2);h=sh_(i);dn=ss(t,.10,.42);num=(dn,)*4 if t<1.2 else tuple(1-.32*max(0,math.sin(t*3+j)) *(t>2.6) for j in range(4))
        if t<c['go']+.12:im=night(t,h,num,gh=ghosts(t,.0,c['go']-.2))
        else:im=night(t,PH,(1,)*4)
        s_=shake(t-.12,6);z=keys(t,[(0,(150,250,1.12)),(.5,(150,240,1.14)),(c['why']-.1,(150,244,1.10)),(c['why']+.3,(150,236,1.15)),(c['go'],(150,240,1.12)),(c['tun'],(PH.wr[0],PH.wr[1]-22,3.0))]);v,p=view(im,z[0]+s_[0],z[1]+s_[1],z[2])
        if t>c['go']+.1:
            q=(t-c['go']-.1)/(c['tun']-c['go']-.1);x,y=p(PH.wr[0],PH.wr[1]-22);r=int(lp(60,118,q))
            for w_,cc in((5,(10,6,20)),(2,(110,240,220))):cv2.line(v,(max(0,x-r),y),(min(VW-1,x+r),y),cc,w_)
        LB(v,t,.04,c['why']-.04,'YOUR HAND','IS DEAD',None,VIO);LB(v,t,c['why'],c['go']-.03,'WHY DOES SHAKING','IT HELP?',None,AMB);LB(v,t,c['go'],c['tun']-.05,'GO INTO','THE WRIST',None,TEAL)
    elif t<c['sleep']:
        s=ss(t,c['lining'],c['lining']+1.0);hot=0
        if c['nine']<=t<c['one']-.05:hot=1+int(8.99*cl((t-c['nine']-.18)/1.05))
        cam=keys(t,[(c['tun'],(150,236,2.3)),(c['tun']+.55,(150,262,1.14)),(c['bone'],(150,282,1.16)),(c['band'],(150,280,1.20)),(c['band']+.5,(150,226,1.36)),(c['nine'],(148,256,1.40)),(c['one'],(148,254,1.46)),(c['one']+.5,(126,224,1.95)),(c['room'],(130,230,1.8)),(c['room']+.5,(147,252,1.46)),(c['sleep'],(147,248,1.62))])
        im,nv,P=tunnel(t,s,0.,0.,1-.25*s,hot,gap=(ss(t,c['room']+.25,c['room']+.5)*(1-ss(t,c['lining']-.1,c['lining']+.3))))
        if c['bone']<t<c['band']:hilite(im,_BE,t,(120,250,226));hilite(im,_B&(DM<.4),t,(255,255,230))
        if c['band']<t<c['nine']:hilite(im,_BD,t,(120,250,226))
        v,p=view(im,*cam)
        if hot:
            od=np.array([0,3,1,7,2,4,5,6,8])
            for i in range(hot):q=TP[od[i]];x,y=p(*q);txt(v,(x+1,y),str(i+1),VT(32),(255,255,255),'mm',(6,30,44))
        if t>c['room']:space(v,t,lp(.24,.10,s)+.012*math.sin(t*6))
        LB(v,t,c['tun'],c['bone']-.03,'THERE IS A TUNNEL','',None,TEAL);LB(v,t,c['bone'],c['band']-.03,'BONE UNDERNEATH','',p(150,336),AMB);LB(v,t,c['band'],c['nine']-.03,'A TOUGH BAND','ON TOP',p(150,167),AMB);LB(v,t,c['nine'],c['one']-.03,'NINE TENDONS','RUN THROUGH IT',None,BLUE);LB(v,t,c['one'],c['room']-.03,'AND ONE','SOFT NERVE',p(nv[0],nv[1]),GOLD);LB(v,t,c['room'],c['lining']-.03,'THERE WAS NEVER','ANY SPARE ROOM',None,RED);LB(v,t,c['lining'],c['sleep']-.03,'THEN THE LINING','SWELLS',None,RED)
    elif t<c['tight']:
        k=ss(t,c['sleep']+.45,c['bends']+.35);im=side(t,8*k,(0,0,0,0),0,1.,'2:14' if t<c['bends'] else '2:58',0. if t<c['bends']+.25 else 1.);v,p=view(im,*keys(t,[(c['sleep'],(150,226,1.10)),(c['bends']+.2,(142,220,1.16)),(c['tight'],(116,160,1.75))]));space(v,t,lp(.10,.04,k))
        LB(v,t,c['sleep'],c['bends']-.22,'WHILE YOU SLEEP','',None,VIO);LB(v,t,c['bends']-.18,c['tight']-.03,'YOUR WRIST BENDS','',None,RED)
    elif t<c['quiet']:
        b=ss(t,c['tight']+.05,c['tight']+.85);lv=1-ss(t,c['only'],c['only']+1.4);im,nv,P=tunnel(t,1.,b,0.,.75*lv)
        if t>c['only']+.6:
            for i in range(3):          # squeeze arrows, above and below the nerve
                pass
        z=keys(t,[(c['tight'],(147,248,1.36)),(c['only'],(140,236,1.5)),(c['only']+.8,(118,214,2.1)),(c['quiet'],(112,206,2.5))]);v,p=view(im,*z);j=.9*math.sin(t*46)*b
        if t>c['only']+.5:
            x,y=p(nv[0],nv[1]);g=int(6+3*math.sin(t*12));gy=int((nv[3]+3)*z[2])
            for s_ in(-1,1):
                for w_,cc in((9,(16,8,20)),(5,(255,86,70))):
                    for dx in(-26,0,26):cv2.arrowedLine(v,(x+dx,y+s_*(gy+30+g)),(x+dx,y+s_*(gy+4+g)),cc,w_,tipLength=.5)
        space(v,t,lp(.05,.0,b));edge(v,(214,30,40)) if t>c['only'] and int(t*6)%2 else 0
        LB(v,t,c['tight'],c['only']-.03,'THE TUNNEL','GETS TIGHTER',None,RED);LB(v,t,c['only'],c['quiet']-.03,'ONLY SOFT THING:','THE NERVE',None,GOLD)
    elif t<c['its']:
        im=lab(t);N=lambda k:ss(t,c[k]+.02,c[k]+.24);num=(N('thumb'),N('index'),N('middle'),N('half'));lit=ss(t,c['little'],c['little']+.3)
        w=0
        if t>c['fine']:w=2*abs(math.sin((t-c['fine'])*7))
        h=WG[int(round(w))]
        if lit>0:halo(im,h,h.part==5,(120,250,214),t,lit)
        nervehand(im,t,num,h=h) if w<.5 else (h.draw(im,num),pins(im,h,num,t))
        if w>=.5:
            for f in(1,2,3,4):
                for P in MED[f]:ln(im,P,(104,104,128),(160,160,182))
            ln(im,TRK,(104,104,128),(160,160,182),4);bandover(im)
            for P in(ULN[2],UTK):ln(im,P,(40,190,170),(190,255,236));pulse(im,P,t,2,col=(230,255,246))
        if lit>0:halo(im,h,h.part==5,(120,250,214),t,lit);pins(im,h,num,t,40)
        v,p=view(im,*keys(t,[(c['quiet'],(150,300,1.7)),(c['quiet']+.6,(150,226,1.14)),(c['little']-.1,(150,222,1.14)),(c['little']+.6,(196,206,1.62)),(c['its'],(196,210,1.7))]))
        tip=lambda f:p(*(np.array(PH.jp[f][2])))
        LB(v,t,c['quiet'],c['thumb']-.03,'SO IT GOES','QUIET',None,VIO);LB(v,t,c['thumb'],c['index']-.02,'THUMB','',tip(1),VIO);LB(v,t,c['index'],c['middle']-.02,'INDEX','',tip(2),VIO);LB(v,t,c['middle'],c['half']-.02,'MIDDLE','',tip(3),VIO);LB(v,t,c['half'],c['little']-.03,'HALF OF THE','RING FINGER',p(PH.jp[4][2][0]-4,PH.jp[4][2][1]),VIO);LB(v,t,c['little'],c['fine']-.03,'BUT LOOK AT THE','LITTLE FINGER',None,TEAL);LB(v,t,c['fine'],c['its']-.03,'IT FEELS FINE','',None,TEAL)
    elif t<c['bad']:
        im,nv,P=tunnel(t,1.,1.,0.,0.,guy=1.);v,p=view(im,*keys(t,[(c['its'],(196,190,1.5)),(c['its']+.6,(178,182,1.9)),(c['bad'],(172,186,1.85))]));LB(v,t,c['its'],c['bad']-.03,'ITS NERVE RUNS','OUTSIDE IT',p(*UN),TEAL)
    elif t<c['keep']:
        q=t-c['bad'];im=lab(t);back=ss(t,c['trap'],c['trap']+.35);pl=lp(-1.7,1.9,ss(q,.05,.75))
        w=3*abs(math.sin((t-c['that'])*6.5)) if t>c['that'] else 0;h=WG[int(round(w))];lit=ss(t,c['that'],c['that']+.2)
        if lit:halo(im,h,h.part==5,(120,250,214),t,lit)
        if t<c['trap']:h.draw(im,(0,)*4,pale=pl)
        else:
            h.draw(im,(1,)*4)
            if back<1:k=h.m&(DM>back)&~((h.part>0)&(h.part<4)|h.half);im[k]=h.pale[k]
            pins(im,h,(1,)*4,t)
        if lit:halo(im,h,h.part==5,(120,250,214),t,lit)
        v,p=view(im,*keys(t,[(c['bad'],(150,224,1.12)),(c['trap'],(150,226,1.16)),(c['that'],(150,224,1.14)),(c['that']+.6,(188,206,1.5)),(c['keep'],(192,208,1.56))]))
        if t<c['that']-.1:b=card(v,q-.30,'IT IS POOR','CIRCULATION',282);cross(v,t-c['trap']-.25,*b);j=shake(t-c['trap']-.3,4);v=np.roll(v,(int(j[1]),int(j[0])),(0,1))
        LB(v,t,c['bad'],c['trap']-.03,'BAD BLOOD FLOW:','THE WHOLE HAND',None,RED);LB(v,t,c['trap'],c['that']-.03,'A TRAPPED NERVE:','ITS OWN FINGERS',None,VIO);LB(v,t,c['that'],c['told']-.03,'THAT ONE FINGER','',None,TEAL);LB(v,t,c['told'],c['keep']-.03,'TOLD YOU: CARPAL','TUNNEL SYNDROME',None,TEAL)
    elif t<c['still']:
        k=1-ss(t,c['keep']+.15,c['straight']+.45);sp=ss(t,c['splint']+.05,c['splint']+.62);im=side(t,8*k,(k,)*4,sp,1. if sp<.05 else 0.,'3:00',1. if k>.4 else 0.);s_=shake(t-c['splint']-.62,4);z=keys(t,[(c['keep'],(136,214,1.2)),(c['straight']+.4,(164,216,1.11)),(c['splint'],(156,206,1.15)),(c['still'],(136,190,1.40))]);v,p=view(im,z[0]+s_[0],z[1]+s_[1],z[2]);space(v,t,lp(.24,.04,k))
        LB(v,t,c['keep'],c['splint']-.03,'KEEP THE WRIST','STRAIGHT AT NIGHT',None,TEAL);LB(v,t,c['splint'],c['still']-.03,'A SIMPLE SPLINT','',None,TEAL)
    elif t<c['muscle']:
        q=t-c['ster'];g=ss(q,.45,1.1);s=lp(1.,.30,g);im,nv,P=tunnel(t,s,.0,0.,.45+.45*g if (g>0 or int(t*7)%3) else .2);k=ss(q,-.05,.38);tx,ty=lp(168,139,k),lp(20,206,k)
        if q>.36:
            r=np.random.default_rng(6);e=cl((q-.36)/.75);x,y=X_[146:312,48:252],Y_[146:312,48:252];d=np.hypot(x-139,(y-208)*1.1);kk=(d<120*e)&(cav(x,y)<0)&(DM[146:312,48:252]<.42*(1-.75*e));im[146:312,48:252][kk]=(226,240,255)
            for i in range(26):a=r.uniform(-.4,3.5);dd=(t*1.3+i/26)%1;X1,Y1=139+dd*80*math.cos(a),208+dd*70*math.sin(a);cv2.circle(im,(int(X1),int(Y1)),2,(240,248,255),-1) if (cav(np.array(X1),np.array(Y1))<-3) else 0
        if q>-.05:syringe3(im,tx,ty,-81)
        v,p=view(im,*keys(t,[(c['still'],(147,246,1.6)),(c['ster'],(147,236,1.36)),(c['muscle'],(146,226,1.5))]));space(v,t,lp(.12,.42,g))
        LB(v,t,c['still'],c['ster']-.03,'STILL THERE?','',None,AMB);LB(v,t,c['ster'],c['muscle']-.03,'A STEROID','INJECTION',None,TEAL)
    elif t<c['dont']:
        k=ss(t,c['muscle']+.35,c['dont']-.15);im,m0=thenar(t,k);v,p=view(im,*keys(t,[(c['muscle'],(140,262,1.12)),(c['dont'],(112,280,1.42))]));LB(v,t,c['muscle'],c['melt']-.03,'BUT IF THE','THUMB MUSCLE',p(*m0),RED);LB(v,t,c['melt'],c['dont']-.03,'IS MELTING AWAY','',p(*m0),RED)
    elif t<c['three']:
        o=ss(t,c['open']+.10,c['open']+.50);im,nv,P=tunnel(t,lp(1.,.35,o),lp(.75,0,o),o,cl(o*1.3));pre=t<c['open']+.1
        if c['open']-.12<t<c['open']+.22:
            y0,y1=150,200;x=147;kk=(np.abs(X_-x)<2.2)&(Y_>150)&(Y_<150+50*cl((t-c['open']+.12)/.2));im[kk]=(255,255,255);glow(im,x,174,26,(190,255,246),.8)
        if o>.5:
            for i in range(16):a=i*math.pi/8+t;r=34+30*((t*1.6+i*.31)%1);x,y=nv[0]+r*1.2*math.cos(a),nv[1]+r*.7*math.sin(a);im[int(y)-1:int(y)+2,int(x)-1:int(x)+2]=(255,240,150)
        s_=shake(t-c['open']-.15,5);z=keys(t,[(c['dont'],(124,216,1.9)),(c['open']-.1,(136,218,1.6)),(c['open']+.6,(140,226,1.42)),(c['three'],(140,226,1.42))]);v,p=view(im,z[0]+s_[0],z[1]+s_[1],z[2]);space(v,t,lp(0,1.,o))
        if pre and int(t*7)%2:edge(v,(214,30,40))
        LB(v,t,c['dont'],c['open']-.05,"DON'T WAIT",'',None,RED);LB(v,t,c['open'],c['three']-.03,'OPEN THE TUNNEL','',None,TEAL)
    else:
        i,k=swing(t,c['shake'],c['check']+.35);h=sh_(i);w=ss(t,c['shake']+.1,DUR-.25);num=tuple(cl(1.1-1.25*ss(t,c['shake']+.15+.22*j,c['shake']+1.0+.22*j)) for j in range(4));lit=ss(t,c['check'],c['check']+.3)*(1-ss(t,DUR-.3,DUR-.05))
        if t>DUR-.10:h=sh_(6+3*(t-DUR+.10)/.10*0)
        im=night(t,h,num,lit,gh=ghosts(t,c['shake'],c['check']+.35));v,p=view(im,*keys(t,[(c['three'],(130,262,1.3)),(c['three']+.7,(150,236,1.14)),(c['check'],(150,232,1.14)),(c['check']+.6,(168,216,1.30)),(DUR-.45,(170,216,1.32)),(DUR,(150,250,1.12))]))
        LB(v,t,c['three'],c['shake']-.03,'3 IN THE MORNING','',None,VIO);LB(v,t,c['shake'],c['check']-.03,'SHAKE IT OUT','',None,AMB);LB(v,t,c['check'],DUR-.12,'THEN CHECK YOUR','LITTLE FINGER',p(*h.jp[5][2]) if t<DUR-.4 else None,TEAL)
    return cuts(v,t,C,['tun','sleep','tight','quiet','its','bad','keep','still','muscle','dont','three'])
if __name__=='__main__':main('carpal',frame,DUR,sys.argv)
