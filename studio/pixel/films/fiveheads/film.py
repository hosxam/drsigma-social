"""Five heads: what a p value is. 32 people, 32 ordinary coins, one lucky woman."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/fiveheads']
from kit import *
import kit,functools
from facepe import paint
from coin import coin,BR,GOLDP
AD='/home/claude/px/vid/fiveheads/a/';_l=lambda n:pickle.load(open(AD+n+'.pkl','rb'))
SM,MI,HN,FC,PR=[_l(n) for n in('small','mid','hand','face','prop0')]
C,DUR=cues('fiveheads',dict(so=('so theres',0,-.04),ch=('96 %',0,-.10),no1=('no',0,-.03),coin=('and a coin',0,-.12),put=('put 32',0,-.10),ppl=('32 people',0,-.05),give=('give each',0,-.06),ord=('ordinary',0,0),eve=('everyone',0,-.08),avg=('on average',0,-.06),fh=('five heads',0,-.05),she=('does she',0,-.10),mag=('magic',0,-.05),no2=('no',1,-.02),some=('somebody',0,-.10),one=('for one person',0,-.10),hap=('it happens',0,-.02),abt=('about three',0,-.05),all=('thats all',0,-.10),beg=('you begin',0,-.10),noth=('does nothing',0,-.02),then=('then you',0,-.10),how=('how often',0,-.05),luck=('luck alone',0,-.04),big=('a result',0,-.04),here=('here',0,-.02),four=('about four',0,-.04),tells=('so it tells',0,-.10),cant=('it cant',0,-.10),can2=('cant tell',0,.12),you=('you assumed',0,-.10),nob=('and it says',0,-.10),pat=('or whether',0,-.10),look=('for that',0,-.08),size=('size',0,-.05),rng=('range',0,-.08),end=('five heads',1,-.32),nice=('nice',0,0),now=('now toss',0,-.05),toss=('toss it',0,.12)),.92)
c=C;BT=np.tile(B8+.5,(60,34))[:VH,:VW];SY,SX=np.mgrid[0:VH,0:VW].astype(float);RN=np.random.default_rng(7).random((200,4))
MINT=(70,214,170);AMB=(255,190,64);COR=(236,110,92);TEA=(64,176,172);CRE=(246,241,226);INK=(18,16,30)
# ------------------------------------------------ the numbers, checked
N32=32;COL=np.arange(32)%8;ROW=np.arange(32)//8;WIN=2*8+4
_p=np.random.default_rng(12).permutation(31);SEQ=np.zeros(32,int);SEQ[[i for i in range(32) if i!=WIN]]=_p;SEQ[WIN]=31      # all 32 possible runs of five, one each
HEAD=np.array([[(s>>k)&1 for k in range(5)] for s in SEQ]);OUT=np.array([next((k for k in range(5) if not h[k]),5) for h in HEAD])
assert len(set(SEQ))==32 and [int((OUT>=k).sum()) for k in range(6)]==[32,16,8,4,2,1] and OUT[WIN]==5
from statistics import NormalDist
_z=np.array([NormalDist().inv_cdf((i+.5)/100) for i in range(100)]);ZT=NormalDist().inv_cdf(.98);Z=_z[np.random.default_rng(31).permutation(100)];LIT=np.abs(Z)>=ZT      # two-sided p = .04
assert len(Z)==100 and LIT.sum()==4 and abs(2*(1-NormalDist().cdf(ZT))-.04)<1e-9
LOOK=np.array([[0,1,2,3,4,5,6,7],[5,6,3,4,1,2,7,0],[2,7,4,1,0,3,6,5],[3,0,5,6,7,4,1,2]]).ravel();YAW=(COL*3+ROW)%2;assert len(LOOK)==32 and LOOK[WIN]==0
# ------------------------------------------------ drawing helpers
def sp(v,s,x,y,al=1.,k=1.,mul=None):
    """RGBA sprite centred on x,y"""
    x,y=int(round(x)),int(round(y));h,w=s.shape[:2];x0,y0=x-w//2,y-h//2;a,b=max(0,-x0),max(0,-y0);e,d=min(w,v.shape[1]-x0),min(h,v.shape[0]-y0)
    if e<=a or d<=b or al<=0:return
    q=s[b:d,a:e];m=q[...,3]>0;T=v[y0+b:y0+d,x0+a:x0+e]
    if al<1:m=m&(np.tile(B8+.5,(VH//8+9,VW//8+9))[y0+b:y0+d,x0+a:x0+e]<al)
    r=q[...,:3] if mul is None else np.clip(q[...,:3]*np.array(mul),0,255).astype(np.uint8);T[m]=r[m]
def foot(v,q,x,y,al=1.,mul=None):s=q['s'];h,w=s.shape[:2];sp(v,s,x-q['ax']+w//2,y-q['ay']+h//2,al,1,mul)
rsz=lambda s,k:cv2.resize(s,(max(1,int(round(s.shape[1]*k))),max(1,int(round(s.shape[0]*k)))),interpolation=0)
def shade(v,x,y,a,b,k=.55):
    y0,y1,x0,x1=max(0,int(y-b)),min(VH,int(y+b+1)),max(0,int(x-a)),min(VW,int(x+a+1))
    if y0<y1 and x0<x1:s=(slice(y0,y1),slice(x0,x1));m=((SX[s]-x)/a)**2+((SY[s]-y)/b)**2<1-.5*BT[s]*.6;v[s][m]=(v[s][m]*k).astype(np.uint8)
def glow(v,x,y,r,col=(255,214,110),a=.9):
    y0,y1,x0,x1=max(0,int(y-r)),min(VH,int(y+r)),max(0,int(x-r)),min(VW,int(x+r))
    if y0>=y1 or x0>=x1:return
    s=(slice(y0,y1),slice(x0,x1));d=np.hypot(SX[s]-x,SY[s]-y)/r;k=BT[s]<np.clip(1-d,0,1)**1.4*a;v[s][k]=np.clip(v[s][k]*.5+np.array(col)*.58,0,255).astype(np.uint8)
def rays(v,x,y,r,t,col=(255,226,120),n=12):
    y0,y1,x0,x1=max(0,int(y-r)),min(VH,int(y+r)),max(0,int(x-r)),min(VW,int(x+r));s=(slice(y0,y1),slice(x0,x1));a=np.arctan2(SY[s]-y,SX[s]-x);d=np.hypot(SX[s]-x,SY[s]-y)/r;k=(np.sin(a*n+t*2.2)>.35)&(d<1)&(BT[s]<.75*(1-d));v[s][k]=np.clip(v[s][k]*.45+np.array(col)*.58,0,255).astype(np.uint8)
def T_(v,x,y,s,col,f=32,a='mm',sh=(8,8,14)):
    if y<-30:return
    txt(v,(x+2,y+2),s,VT(f),sh,a);txt(v,(x,y),s,VT(f),col,a)
def board(v,t,t0,s,name='',col=AMB,f=64,y=30,h=82,x0=12,x1=258,hit=True):
    """hanging scoreboard: dark glass, brass frame, amber figures"""
    y=int(y);v[0:max(0,y),44:47]=(20,16,24);v[0:max(0,y),224:227]=(20,16,24);v[y+4:y+h+4,x0+4:x1+4]=(v[y+4:y+h+4,x0+4:x1+4]*.4).astype(np.uint8);v[y-4:y+h+4,x0-4:x1+4]=(26,12,8);v[y-3:y+h+3,x0-3:x1+3]=(168,108,40);v[y-3:y-1,x0-3:x1+3]=(248,212,128);v[y+h+1:y+h+3,x0-3:x1+3]=(92,50,18);v[y-1:y+h+1,x0-1:x1+1]=(30,14,10);P=v[y:y+h,x0:x1];P[:]=(24,18,34);P[(SY[y:y+h,x0:x1].astype(int)%4==0)]=(18,13,27);g=(SX[y:y+h,x0:x1]+SY[y:y+h,x0:x1]);P[(g%180>150)&(BT[y:y+h,x0:x1]<.18)]=(64,56,84)
    if name:txt(v,(x0+9,y+6),name,SK,(196,164,120))
    if s:
        q=t-t0;dy=int(-22*(1-ss(q,0,.07))) if hit else 0;cy=y+h//2+(5 if name else 0)+dy;cx=(x0+x1)//2
        if hit and 0<=q<.12:v[y:y+h,x0:x1]=np.clip(v[y:y+h,x0:x1].astype(int)+int(150*(1-q/.12)),0,255)
        for d_ in((3,3),(2,2)):txt(v,(cx+d_[0],cy+d_[1]),s,VT(f),tuple(int(a*.32) for a in col),'mm')
        txt(v,(cx,cy),s,VT(f),col,'mm')
def tag(v,x,y,s,col=(20,150,138),on=1.):
    if on<=0:return
    w=len(s)*13+12;h=max(2,int(28*on));x0=int(cl(x-w/2,3,VW-w-4));y=int(y);v[y-h//2+2:y+h//2+2,x0+2:x0+w+2]=(8,8,12);v[y-h//2-1:y+h//2+1,x0-1:x0+w+1]=INK;v[y-h//2:y+h//2,x0:x0+w]=CRE;v[y+h//2-3:y+h//2-1,x0+5:x0+w-5]=col
    if on>.9:txt(v,(x0+w//2,y-2),s,VT(32),(22,18,30),'mm')
def zoom(v,cx,cy,z):
    if z<=1.001:return v
    w,h=VW/z,VH/z;cx=cl(cx,w/2,VW-w/2);cy=cl(cy,h/2,VH-h/2);return cv2.warpAffine(v,np.array([[1/z,0,cx-w/2],[0,1/z,cy-h/2]],np.float32),(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP)
def motes(v,t,n=26,col=(255,226,160)):
    for i in range(n):a,b,e,f=RN[i];x=int((a*VW+t*6*(.5+e))%VW);y=int((b*VH-t*9*(.4+f))%VH);v[y,x:x+1+(i%4==0)]=col
def shift(v,dx,dy):return np.roll(v,(int(round(dy)),int(round(dx))),(0,1)) if abs(dx)+abs(dy)>.5 else v
dim=lambda v,k,tint=(1,1,1):np.clip(v*(k*np.array(tint)),0,255).astype(np.uint8)
@functools.lru_cache(900)
def CN(r,tilt,az,face,gold=0,roll=0):a=math.radians(tilt);b=math.radians(az);return coin(r,(math.sin(a)*math.sin(b),math.sin(a)*math.cos(b),math.cos(a)),face,math.radians(roll),GOLDP if gold else BR)
def spin(r,ph,az=8,gold=0,roll=0):
    """coin turning head over tail, ph in turns, 24 steps"""
    k=int(round(ph*24))%24;return CN(int(r),k*15+4,az,0,gold,roll)
# small round chips for the hall : the face that came up
def _chip(ch,p):
    s=np.zeros((13,13,4),np.uint8);y,x=np.mgrid[-6:7,-6:7];r=np.hypot(x,y);k=r<6.6;s[k,:3]=(20,10,14);s[k,3]=255;k=r<5.5;q=np.clip(((.62-.05*x-.07*y)*len(p)).astype(int),0,len(p)-1);s[k,:3]=p[q[k]]
    g=dict(H=['1..1','1..1','1111','1..1','1..1'],T=['11111','..1..','..1..','..1..','..1..'])[ch];h=len(g);w=len(g[0]);x0=6-w//2+(1 if w==4 else 0)
    for j,l in enumerate(g):
        for i,z in enumerate(l):
            if z=='1':s[4+j,x0+i,:3]=(56,22,8) if ch=='H' else (236,242,250)
    return s
CHH=_chip('H',hx('a8600c d88c18 f2b430 ffd75c fff0a4'));CHT=_chip('T',hx('28304c 3a4668 526288 6e80a8 90a4c6'))
EDGE_=[CN(5,k,8,0) for k in(4,34,62,84)]
# ------------------------------------------------ the sports hall
def _hall():
    v=np.zeros((VH,VW));F0=128;im=ramp(np.clip(.40+.10*noise(VH,VW,34,3)-.0010*SY+.05*noise(VH,VW,3,5),0,.99),hx('04121c 08202e 0e3242 164858 20606c 327c84 52989a'),.8)
    for x in range(-6,VW,46):                                                  # tall windows
        im[6:84,x+4:x+42]=(16,30,40);q=ramp(np.clip(.95-(SY[8:82,x+6:x+40]-8)/120+.06*noise(74,34,12,x+9),0,.99),hx('7ab8c8 a0d4d4 c8e8dc eef4dc fff6d8 fffdf0'),.8);im[8:82,x+6:x+40]=q;im[8:82,x+22:x+24]=(30,50,60);im[42:44,x+6:x+40]=(30,50,60)
    im[88:91]=(180,224,214);im[91:93]=(6,26,34)
    for x in range(3,VW,12):im[96:F0-4,x:x+2]=(196,132,72);im[96:F0-4,x+2]=(70,34,18)   # wall bars
    for y in range(98,F0-4,6):im[y:y+2]=(226,166,98);im[y+2]=(84,44,22)
    im[F0-4:F0]=(30,14,14)
    yy=np.maximum(SY-F0,0);dep=1/(1+yy/150.);wx=(SX-VW/2)*(.55+.9*dep);b=np.floor(wx/11.);bn=np.random.default_rng(3).random(200);n=noise(VH,VW,30,8);st=np.floor((SY+bn[(b.astype(int)+60)%200]*90)/(34+yy*.05));tone=bn[((b*7+st*13).astype(int)+400)%200]
    f=.50+.11*(tone-.5)+.035*np.sin(wx*2.1+st*3+n*8)+.07*n+.16*np.exp(-((SX-60)**2/9000+(SY-250)**2/16000))-.10*(SY>400);gap=(np.abs(wx/11.-np.round(wx/11.))<.055);f=f-.16*gap
    sh=((SX+.72*(SY-F0))%92<46)&(SY>F0+8);f=f+.10*sh*np.clip((SY-F0-8)/40,0,1)
    fl=ramp(np.clip(f,0,.99),hx('3c160c 5e2612 843c1a aa5826 c87636 e0944a f0b266 fbd08c ffe8b8'),.8);k=SY>=F0;im[k]=fl[k]
    lay=lambda m,col,a=.72:im.__setitem__(m&k,np.clip(im[m&k]*(1-a)+np.array(col)*a,0,255).astype(np.uint8))
    e=lambda cx,cy,rx,ry,w:np.abs(np.hypot((SX-cx)/rx,(SY-cy)/ry)-1)<w/rx
    lay(e(135,270,104,58,3.2),(232,84,74));lay(np.abs(SY-270)<1.6,(232,84,74));lay(np.abs(SY-140)<1.3,(246,240,224));lay(np.abs(SX-(14-(SY-F0)*.05))<1.8,(246,240,224));lay(np.abs(SX-(256+(SY-F0)*.05))<1.8,(246,240,224));lay(e(135,452,88,54,3.),(30,120,140))
    return im
HALL=_hall()
def _soft():
    a=cv2.resize(cv2.GaussianBlur(HALL,(0,0),7),(VW,VH)).astype(float);n=(BT-.5)[...,None]*16;return np.clip(np.floor((a*np.array([.62,.58,.74])+n)/14)*14,0,255).astype(np.uint8)
SOFT=_soft();SOFTT=cv2.resize(SOFT,(VW,600),interpolation=0);NIGHT=ramp(np.clip(.30+.12*noise(VH,VW,40,12)+.38*np.exp(-(((SX-135)/130)**2+((SY-230)/170)**2)),0,.99),hx('0a0c1e 10142c 1a2042 26305a 364674 4a5e90'),.9)
PX=lambda i,gap=0:135+(COL[i]-3.5)*(29.2+ROW[i]*.9)+(gap if COL[i]>3 else -gap)
PY=lambda i:182+ROW[i]*56.
ORD=sorted(range(32),key=lambda i:(ROW[i],COL[i]))
def hall(t,pose,y_off=None,lit=None,gap=0,coins=None,chips=None,bg=None,mul=None):
    """pose(i)->'st','rd','up','si' or None; lit(i) 0..1; coins(i)->(height,phase) ; chips(i)->(str,alpha)"""
    v=(HALL if bg is None else bg).copy();motes(v,t)
    for i in ORD:
        x,y=PX(i,gap),PY(i);p=pose(i)
        if p is None:continue
        dy=0 if y_off is None else y_off(i);l=1. if lit is None else lit(i);shade(v,x+5,y-1,13,4,.62)
        if p!='si':foot(v,SM['seat'],x+4,y-7,mul=(.72*l+.1,)*3)
        q=SM[LOOK[i],YAW[i],p];br=1 if p!='si' and math.sin(t*3.1+i*1.7)>.55 else 0
        foot(v,q,x,y-dy+br*0,mul=((l,l*.98,min(1.,l*1.12)) if l<1 else None) if mul is None else mul(i))
        if br:                                         # breathing: the upper half sits one pixel lower
            pass
    for i in ORD:
        x,y=PX(i,gap),PY(i)
        if coins:
            q=coins(i)
            if q:h_,ph=q;sp(v,EDGE_[int(ph*8+i)%4],x-9,y-30-h_)
        if chips:
            q=chips(i)
            if q:
                s,yy=q;n=len(s)
                for j,ch in enumerate(s):sp(v,CHH if ch=='H' else CHT,x+(j-(n-1)/2)*(11 if n<5 else 10.5),y-yy)
    return v
# ------------------------------------------------ hero: the back of her hand
def _sleeve():
    q=HN[0];h,w=q['m'].shape;m=q['m'];a=q['a'].astype(float);cy=q['wr'][1]+34;S=np.zeros((h,w,4),np.uint8);yy,xx=np.mgrid[0:h,0:w].astype(float);X=[];
    for y in range(h):
        r=np.flatnonzero(m[y]);X.append((r.min(),r.max()) if len(r) and y>cy-50 else (np.nan,np.nan))
    X=np.array(X,float);g=~np.isnan(X[:,0]);ys=np.arange(h);k=g&(ys>cy-10)&(X[:,0]>1);A=np.polyfit(ys[k],X[k,0],1);k2=g&(ys>cy-10);B_=np.polyfit(ys[k2],X[k2,1],1);l=np.polyval(A,yy)-24-3*np.sin(yy/11.)-.05*(yy-cy);r=np.polyval(B_,yy)+26+3*np.sin(yy/9.+1)+.05*(yy-cy);u=(xx-l)/(r-l);top=cy-5+10*(2*u-1)**2*-1+ .20*(xx-150)*-1*0
    k=(u>0)&(u<1)&(yy>top);v=.16+.72*np.sin(np.pi*np.clip(u*.86+.02,0,1))**1.0*(1-.45*u)+.07*np.sin((yy-top)/7.5+3.5*u+1.5*np.sin(yy/23))+.05*np.sin((yy+xx*.6)/4.1);cf=k&(yy<top+15);v=np.where(cf,v+.12,v);v=np.where(k&(np.abs(yy-top-15)<1.4),v*.35,v)
    im=ramp(np.clip(v,0,.99),hx('04181c 08282e 0e3e44 16565c 227076 348a8c 50a4a2 78bcb6 a4d6cc ceebe2'),.8);S[k,:3]=im[k];S[k,3]=255;o=cv2.dilate(k.astype(np.uint8),np.ones((3,3),np.uint8))>0;o&=~k;S[o]=(10,8,18,255);sh=m&(yy>top-9)&~k;return S,sh
SLV_,SHV=_sleeve();HAND=[]
for q in HN:
    s=np.zeros(q['m'].shape+(4,),np.uint8);s[...,:3]=q['im'];s[SHV&q['m'],:3]=(s[SHV&q['m'],:3]*.55).astype(np.uint8);s[q['m'],3]=255;k=SLV_[...,3]>0;s[k]=SLV_[k];HAND.append(s)
HC=HN[0]['c'];HX,HY=138,280            # where the coin lies on screen
def hero(t,bx,coinf,hit,extra=None):
    """bx(v) draws the board; coinf -> (height,phase) or None ; hit = time of the slap"""
    q=t-hit;dip=9*math.exp(-q*9)*math.cos(q*26) if q>=0 else -1.5*ss(t,hit-.25,hit);v=SOFT.copy();motes(v,t);br=1.6*math.sin(t*2.3);s=HAND[1 if 0<=q<.12 else 0];h,w=s.shape[:2]
    ox,oy=HX-HC[0],HY-HC[1]+dip+br
    k=np.zeros((VH,VW),np.uint8);A=np.float32([[1,0,ox+14],[0,1,oy+16]]);k=cv2.warpAffine((s[...,3]>0).astype(np.uint8),A,(VW,VH),flags=0)>0;v[k]=(v[k]*.55).astype(np.uint8);sp(v,s,ox+w//2,oy+h//2);z=1+.16*ss(t,.9,5.6)+.05*ss(t,2.3,2.6) if hit<1 else 1.21-.21*ss(t,c['toss'],DUR-.12);front=z<=1.001
    if front:bx(v)
    x,y=HX,HY+dip+br;ht,ph=coinf
    if ht<=0:
        shade(v,x+6,y+8,50,47,.5);wb=22*math.exp(-q*3.2);sp(v,CN(46,int(12+wb*abs(math.cos(q*19))),int(round((10+wb*4*math.sin(q*19))/6)*6),0,0,-8),x,y)
        g=(t*.45)%1
        if g<.16:
            m=(np.hypot(SX-x,(SY-y)/.98)<43)&(np.abs(SX+SY*.6-x-y*.6+90-g*1100)<9)&(BT<.6);v[m]=np.clip(v[m].astype(int)+70,0,255)
    else:
        kk=cl(1-ht/300,0,1);
        if kk>.05:shade(v,x+6+ht*.12,y+8+ht*.05,50*kk,46*kk,.70)
        sp(v,spin(46+ht*.05,ph,8),x,y-ht)
    if 0<=q<.30:
        r=48+q*230;e=np.abs(np.hypot(SX-x,(SY-y))-r)<5*(1-q/.3);v[e&(BT<1-q/.3)]=(255,240,200)
        for i in range(12):a=i*.5236+.2;R0=50+q*260;x_,y_=int(x+R0*math.cos(a)),int(y+R0*math.sin(a));cv2.line(v,(x_,y_),(int(x_+10*math.cos(a)),int(y_+10*math.sin(a))),(255,214,110),2)
    if not front:v=zoom(v,x,y-40,z);bx(v)
    if extra:extra(v)
    return v
HIT0=.30
def fallh(t,hit,h0=330,T=.34):q=(hit-t);return max(0.,h0*(q/T)) if q>0 else 0.
# ------------------------------------------------ faces, live
FKEY={}
def face(who,o=1.,worry=0.,gaze=(0,0),smile=0.,lift=(1.,1.,1.),warm=None):
    k=(who,round(o,1),round(worry,1),round(gaze[0],1),round(gaze[1],1),round(smile,1))
    if k not in FKEY:q=FC[who];FKEY[k]=np.clip(paint(q['im'],q['P'],q['face'],k[1],k[2],(k[3],k[4]),1,0,k[5],0,.10),0,255).astype(np.uint8)
    return FKEY[k],FC[who]['m']
def faceon(v,who,x,y,**kw):
    a,m=face(who,**kw);s=np.dstack([a,m.astype(np.uint8)*255]);sp(v,s,x,y);return m
blink=lambda t,p=2.3,o=0:.05 if ((t+o)%p)<.11 else 1.
# ------------------------------------------------ tablets, box
def recol(q,pal,k_=1.):
    im,m=q['im'],q['m'];g=(im@np.array([.3,.59,.11]))/255.;g=(g-.18)/.72;s=np.zeros(m.shape+(4,),np.uint8);s[...,:3]=ramp(np.clip(g*k_,0,.99),pal,.6);dk=(im.max(-1)<60)&m;s[dk,:3]=im[dk];s[m,3]=255;return s
CORP=hx('4a0818 7a1020 a81c28 cc3032 e44a3e f26a52 fa9070 ffc0a0 ffeedc');CREP=hx('4a4048 6e6268 968a8a b8aca6 d4cabe e8e0d2 f4eee2 fbf8f0 ffffff')
TABC,TABW=recol(PR['tab'],CORP,.80),recol(PR['tab'],CREP,.9);BOX=recol(dict(im=PR['box']['im'],m=PR['box']['m']),CREP,.80);_r=(PR['box']['im'][...,0].astype(int)-PR['box']['im'][...,1]>40)&PR['box']['m'];_b2=recol(PR['box'],CORP);BOX[_r]=_b2[_r]
def small(k,p,g):
    q=PR['tab'];f=lambda a,i:cv2.resize(a,None,fx=k,fy=k,interpolation=i);return recol(dict(im=f(q['im'],cv2.INTER_AREA),m=f(q['m'].astype(np.uint8),0)>0),p,g)
TAB9,TAB4=small(.88,CORP,.8),small(.46,CORP,.8)
def tini(p):
    s=np.zeros((11,13,4),np.uint8);y,x=np.mgrid[-5:6,-6:7].astype(float);r=np.hypot(x/6.4,y/5.2);k=r<1;s[k]=(24,10,16,255);k=np.hypot(x/5.3,y/4.1)<1;g=np.clip(((.56-.04*x-.07*y)*len(p)).astype(int),1,len(p)-1);s[k,:3]=p[g[k]];s[5,3:10,:3]=(p[2]*.8).astype(np.uint8);return s
TC,TW=tini(CORP),tini(CREP)
def box(v,x,y,s1,col,on,sc=1.):
    b=BOX if sc==1 else rsz(BOX,sc);shade(v,x+4,y+62*sc,96*sc,10,.55);sp(v,b,x,y)
    if s1 and on>0:
        w=len(s1)*13+14;h=max(2,int(32*on));x0=int(x-w/2-12);y0=int(y-8);S=v[y0-h//2-1:y0+h//2+1,x0-1:x0+w+1];S[:]=INK;v[y0-h//2:y0+h//2,x0:x0+w]=col;v[y0-h//2:y0-h//2+2,x0:x0+w]=np.minimum(255,np.array(col)+40)
        if on>.85:txt(v,(x0+w//2,y0-1),s1,VT(32),(255,250,238),'mm')
# ------------------------------------------------ bars
def bar(v,x,y,w,h,p):
    """round-shouldered block, lit from the left; stands on y"""
    x,y,w,h=int(x),int(y),int(w),int(round(h))
    if h<1:return
    v[y-h-1:y+1,x-1:x+w+1]=(14,10,22);g=np.linspace(.92,.35,w)[None]+(BT[:h,:w]-.5)*.16+np.linspace(.10,-.10,h)[:,None];v[y-h:y,x:x+w]=p[np.clip((g*len(p)).astype(int),0,len(p)-1)];v[y-h:y-h+max(1,w//14),x:x+w]=p[-1]
BT_=hx('0e3e44 16565c 227076 348a8c 50a4a2 78bcb6 b8e4da');BC_=hx('541420 7c2430 a63a40 cc584e e67a62 f59c7c fdcfb4')
def tiles(v,t,fill,litn,y0=128):
    """100 replays of the trial, ten by ten"""
    for i in range(100):
        q=fill-i
        if q<=0:continue
        r,c_=divmod(i,10);x=int(16+c_*24);y=int(y0+r*23);L=LIT[i] and LITO[i]<litn;k=ss(q,0,3)
        P=v[y:y+21,x:x+22];P[:]=(14,10,22);f=(255,196,60) if L else (54,60,96) if litn<=0 else (36,40,68);P[1:-1,1:-1]=f
        if L:P[2:-2,2:-2]=(92,48,10)
        else:P[2:-2,2:-2]=(26,30,56) if litn<=0 else (18,21,40)
        a,b=9+Z[i]*1.95,9-Z[i]*1.95;a,b=max(1,round(a*k)),max(1,round(b*k));dk=1. if (L or litn<=0) else .55
        v[y+19-a:y+19,x+4:x+10]=(np.array(TEA)*dk).astype(np.uint8);v[y+19-b:y+19,x+12:x+18]=(np.array(COR)*dk).astype(np.uint8);v[y+19-a:y+20-a,x+4:x+10]=(np.array((180,240,228))*dk).astype(np.uint8);v[y+19-b:y+20-b,x+12:x+18]=(np.array((255,206,180))*dk).astype(np.uint8)
        if q<2.5:P[:]=np.clip(P.astype(int)+70,0,255)
LITO=np.full(100,99);LITO[np.flatnonzero(LIT)]=np.arange(4)
def trialcard(v,x,y,w,h,k,za=ZT,name='YOUR TRIAL',brk=0.):
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,12);v[y-2:y+h+2,x-2:x+w+2]=(168,108,40);v[y:y+h,x:x+w]=(24,18,34);txt(v,(x+7,y+5),name,SK,(196,164,120));B=y+h-6;u=(h-26)/2;a,b=u*(1+za*.36)*k,u*(1-za*.36)*k;bw=int(w*.24);xa,xb=x+int(w*.14),x+int(w*.50);bar(v,xa,B,bw,a,BT_);bar(v,xb,B,bw,b,BC_);v[B:B+1,x+5:x+w-5]=(200,180,150)
    if brk>0:
        X=x+w-9;y1,y2=int(B-a),int(B-b);m=(y1+y2)/2;y1=int(lp(m,y1,brk));y2=int(lp(m,y2,brk));cv2.line(v,(X,y1),(X,y2),(255,220,110),2);cv2.line(v,(X-4,y1),(X+4,y1),(255,220,110),2);cv2.line(v,(X-4,y2),(X+4,y2),(255,220,110),2)
# ------------------------------------------------ scenes
TK=[c['eve']+.12+.62*k for k in range(5)]
def toss_state(t):
    """round k, phase q inside it"""
    k=int((t-TK[0])//.62);return k,(t-TK[0]-.62*k) if k>=0 else 0.
def standing(t):
    k,q=toss_state(t);
    if k<0:return 32
    k=min(k,5);return int((OUT>=min(5,k+(q>.42))).sum()) if k<5 else 1
def s_rounds(t):
    k,q=toss_state(t);done=k>=5;kk=min(k,4)
    def pose(i):
        if k<0:return 'rd'
        if done:return 'si' if i!=WIN else 'st'
        if OUT[i]<k:return 'si'
        if q<.30:return 'up'
        if q>.42 and OUT[i]==k:return 'si'
        return 'rd'
    def lit(i):
        if k<0:return 1.
        a=OUT[i]<kk or (OUT[i]==kk and q>.42) or (done and i!=WIN);return .53 if a else 1.
    def yo(i):
        if k>=0 and not done and OUT[i]==k and .36<q<.5:return -3
        return 2*math.sin(cl(q/.3,0,1)*math.pi) if 0<=k<5 and OUT[i]>=k else 0
    co=lambda i:((38 if OUT[i]>=k else 24)*math.sin(math.pi*cl(q/.32,0,1)),q*9) if 0<=k<5 and q<.32 else None      # everybody tosses all five
    ch=lambda i:('H'*5,57) if done and i==WIN else (('H' if HEAD[i][k] else 'T',54) if 0<=k<5 and OUT[i]>=k and q>=.30 else None)
    if k<0:co=lambda i:(0,1.)
    v=hall(t,pose,yo,lit,coins=co,chips=ch)
    if done or (k==4 and q>.42):
        z=ss(t,TK[4]+.42,c['she']-.05);x,y=PX(WIN),PY(WIN);glow(v,x,y-26,46,(255,226,130),.34*z);foot(v,SM[0,YAW[WIN],'st'],x,y)
        for j in range(5):sp(v,CHH,x+(j-2)*10.5,y-57)
        v=zoom(v,x,y-34,1+.95*z)
    n=standing(t);last=TK[min(4,max(0,k))]+(.42 if (k>=0 and q>.42) or done else -.2)
    board(v,t,last,str(n),'STILL STANDING',f=64,hit=k>=0)
    if 0<=k<5 or done:
        for j in range(5):                              # the five tosses, bottom of the board
            x=176+j*15;v[96:103,x:x+11]=(255,190,64) if (j<k or (j==k and q>.3) or done) else (62,48,70)
        txt(v,(176,84),'TOSS',SK,(196,164,120))
    return v
def s_people(t):
    a=c['put'];n=int(cl((t-c['ppl']+.10)/.90*32,0,32));g=c['give']
    pose=lambda i:None if i>=n else ('st' if t<g+.05+.02*i else 'rd')
    yo=lambda i:26*max(0,1-(t-(c['ppl']-.10+(i+1)*.90/32))/.12)
    co=lambda i:(max(0,60*(1-(t-g-.10-.02*i)/.28)),t*2.+i*.3) if t>g+.10+.02*i else None
    v=hall(t,pose,yo,coins=co)
    if n==0:v[:]=v
    board(v,t,a+.1,str(max(n,0)) if n else '0','PEOPLE',f=64,hit=False);return v
SEED_ROOMS=[(1,(13,)),(2,(6,25)),(0,()),(1,(19,))]
def s_rooms(t):
    q=t-c['some'];k=min(3,int(q/.39));n,W_=SEED_ROOMS[k];u=q-k*.39
    v=hall(t,lambda i:'st' if i in W_ else 'si',lambda i:8*max(0,1-u/.10) if i in W_ else 0,lambda i:1. if i in W_ else .53,chips=lambda i:('HHHHH',57) if i in W_ else None)
    for i in W_:glow(v,PX(i),PY(i)-26,40,(255,226,130),.30);foot(v,SM[LOOK[i],YAW[i],'st'],PX(i),PY(i)-8*max(0,1-u/.10));[sp(v,CHH,PX(i)+(j-2)*10.5,PY(i)-57) for j in range(5)]
    if u<.05 and k:v=mosaic(v,.5)
    board(v,t,c['some']+k*.39,str(n),'FIVE HEADS IN ROOM %d'%(k+1),f=64);return v
def s_one(t):
    a=c['one'];q=t-a-.12;n=int(cl(q/.30+1,0,5)) if q>=0 else 0;v=dim(HALL,.40,(.8,.8,1.15));x,y=135,352;sp0=1
    m=np.hypot((SX-x)/ (34+(SY-110)*.20),1)<0;k=(np.abs(SX-x)<18+np.maximum(0,SY-112)*.27)&(SY>112)&(SY<y+8)&(BT<.42);v[k]=np.clip(v[k]*1.+np.array([96,78,40]),0,255).astype(np.uint8);k=((SX-x)/86)**2+((SY-y)/20)**2<1;v[k]=HALL[k];motes(v,t)
    shade(v,x+6,y,44,10,.55);p='up' if q>=0 and (q%.30)<.13 and n<5 else 'rd';foot(v,MI[0,0,p],x,y)
    if n<5 and q>=0:u=(q%.30)/.30;sp(v,spin(11,u*1.5),x-30,y-84-52*math.sin(math.pi*u))
    for j in range(n):
        u=q-j*.30;r=21;X=135+(j-2)*48;Y=158;ov=1+.35*max(0,1-u/.12);sp(v,CN(int(r*ov),12,10,0,0,-6),X+0,Y)
        if u<.14:glow(v,X,Y,36,(255,240,190),.7)
    board(v,t,a+.12+.30*max(0,n-1),'1 IN %d'%(2**n) if n else '','CHANCE OF ALL HEADS',f=64,hit=n>0);return v
def s_morph(t):
    a=c['all'];q=(t-a)/(c['beg']-a);v=NIGHT.copy();motes(v,t,30,(150,170,220));x,y=135,238;ph=lp(0,2.25,ss(q,0,.62));flip=ph>=1.25;glow(v,x,y,130,(120,140,220),.35)
    shade(v,x,y+104,70,9,.5);w=abs(math.cos(2*math.pi*ph))
    if not flip:sp(v,spin(66,ph),x,y-10*math.sin(q*3))
    else:
        s=rsz(TABC,.86);hh=max(4,int(s.shape[0]*max(.10,w)));s=cv2.resize(s,(s.shape[1],hh),interpolation=0)
        for d in range(int(12*(1-w))+2,0,-1):sp(v,np.dstack([np.full(s.shape[:2]+(3,),0)+np.array([150,44,44]),s[...,3:]]).astype(np.uint8),x,y+d)
        sp(v,s,x,y)
    board(v,t,0,'P = 0.04','P VALUE',f=64,hit=False);return v
def trial(t,on,stick,label='NEW DRUG',flash_=None):
    g=9;v=hall(t,lambda i:'rd',gap=g)
    for s,x0,x1,col in((0,4,131,(255,150,120)),(1,139,266,(236,230,214))):
        pass
    for i in ORD:
        L=COL[i]<4;x,y=PX(i,g)-9,PY(i)-31;u=t-on-.02*i
        if u<0:continue
        w_=L and (stick>0 and stick*32>i);sp(v,(TC if (L and not w_) else TW),x,y-30*max(0,1-u/.18));
        if L and 0<stick*32-i<4:glow(v,x,y,12,(255,250,230),.8)
    v[:124]=dim(v[:124],.55,(.8,.9,1.1));v[128:366,134:136]=(246,241,226);v[128:366,133]=INK;v[128:366,136]=INK
    box(v,135,72,None,None,0,.70)
    if stick>0:box_l(v,t,'DOES NOTHING',(70,74,96),ss(stick,0,.25))
    else:box_l(v,t,label,(196,62,58),1.)
    return v
def box_l(v,t,s,col,on):
    w=len(s)*13+14;h=max(2,int(32*on));x0=135-w//2;y0=72;v[y0-h//2+2:y0+h//2+3,x0+2:x0+w+2]=(20,14,24);v[y0-h//2-1:y0+h//2+1,x0-1:x0+w+1]=INK;v[y0-h//2:y0+h//2,x0:x0+w]=col
    if on>.85:txt(v,(135,y0-1),s,VT(32),(255,250,238),'mm')
def s_trial(t):
    v=trial(t,c['beg']+.10,cl((t-c['noth'])/.45,0,1));
    for x,s,k in((67,'DRUG',0),(203,'DUMMY',1)):tag(v,x,117,s,(214,84,72) if not k else (120,116,130),ss(t,c['beg']+.18,c['beg']+.34))
    return v
FT=lambda t:cl((t-c['how']+.15)/2.35,0,1)*112
def litn(t):return int(cl((t-c['four']+.10)/.24+1,0,4)) if t>=c['four']-.10 else 0
def top(v,t,n):
    k=ss(t,c['then']+.05,c['then']+.35);trialcard(v,14,28,92,84,max(.05,k),brk=ss(t,c['big'],c['big']+.25));x0,x1=118,256;v[31:115,x0+3:x1+3]=(6,6,12);v[26:114,x0-2:x1+2]=(168,108,40);v[28:112,x0:x1]=(24,18,34);f=min(100,int(FT(t)));txt(v,(x0+7,33),'REPLAYS, NO REAL EFFECT',SK,(196,164,120)) if False else txt(v,(x0+7,33),'REPLAYS BY LUCK',SK,(196,164,120))
    T_(v,(x0+x1)//2,56,str(f),(236,226,206),32);
    v[70:71,x0+8:x1-8]=(92,70,60)
    if n or t>c['here']:T_(v,(x0+x1)//2,92,'%d IN 100'%n,(255,200,70),32)
    else:txt(v,((x0+x1)//2,92),'THIS BIG?',VT(32),(150,130,130),'mm')
def s_tiles(t):
    v=NIGHT.copy();motes(v,t,20,(120,140,200));n=litn(t);tiles(v,t,FT(t),n);
    if t<c['how']+.05:
        a=1-ss(t,c['how']-.30,c['how']+.05);w=trial(t,-9,1.);k=lp(.10,1.,a);s=cv2.resize(w,(max(8,int(VW*k)),max(8,int(VH*k))),interpolation=0);h_,w_=s.shape[:2];x=int(lp(16,0,a));y=int(lp(128,0,a));s=s[:VH-y,:VW-x];v[y:y+s.shape[0],x:x+s.shape[1]]=s
    top(v,t,n)
    for i in np.flatnonzero(LIT):
        u=t-(c['four']-.10+.24*LITO[i])
        if 0<=u<.4 and LITO[i]<n:r,q=divmod(int(i),10);rr=12+u*90;cv2.circle(v,(27+q*24,138+r*23),int(rr),(255,220,110),2)
    return v
# where each replay lands in the pile
def _pile():
    b=np.floor(Z/.5).astype(int);o=np.zeros((100,2));cnt={}
    for i in np.argsort(np.abs(Z)):j=int(b[i]);n=cnt.get(j,0);cnt[j]=n+1;o[i]=(135+(j+.5)*21,316-n*9.4)
    return o,cnt
PILE,PCNT=_pile();assert all((abs(PILE[i][0]-135)>84)==bool(LIT[i]) for i in range(100)) and sum(PCNT.values())==100
def s_pile(t):
    a=c['tells'];v=NIGHT.copy();motes(v,t,20,(120,140,200));v[322:325,8:262]=(214,180,130);v[325:327,8:262]=(80,50,40)
    for s in(-1,1):
        x=135+s*84;z=ss(t,a+.55,a+.8);k=(SX-x)*s>0;k&=(SY>200)&(SY<322)&(BT<.30*z);v[k]=np.clip(v[k]*.7+np.array([110,74,14]),0,255).astype(np.uint8)
        for y in range(int(lp(322,200,z)),322,8):v[y:y+4,x-1:x+1]=(255,200,70)
    for i in range(100):
        r,q=divmod(i,10);x0,y0=27+q*24,138+r*23;d=a+.04+.30*RN[i][0];k=ss(t,d,d+.38);x=lp(x0,PILE[i][0],k);y=lp(y0,PILE[i][1],k)-30*math.sin(math.pi*k)*(k<1);L=LIT[i];
        if L:glow(v,x,y,15+3*math.sin(t*9),(255,200,70),.7)
        cv2.circle(v,(int(x),int(y)),4,(12,10,24),-1);cv2.circle(v,(int(x),int(y)),3,(255,206,80) if L else (104,122,178),-1);v[int(y)-2,int(x)-2:int(x)]=(255,250,220) if L else (176,192,232)
    tag(v,135,345,'NO EFFECT',(104,122,178),ss(t,a+.5,a+.65));board(v,t,0,'P = 0.04','4 REPLAYS IN 100 THIS BIG',f=64,hit=False);return v
def s_card(t):
    a=c['cant'];v=dim(HALL,.55,(.8,.85,1.15));motes(v,t);s=TAB9;y=290+3*math.sin(t*2.4);glow(v,135,y,118,(255,190,150),.35);shade(v,135,372,70,9,.5);sp(v,s,135,y)
    board(v,t,0,'P = 0.04','P VALUE',f=64,hit=False);b=card(v,t-a-.02,'96% SURE','IT WORKS',124);cross(v,t-c['can2'],*b);return v
def s_back(t):
    v=trial(t,-9,1.) if t>c['you']+.42 else trial(t,-9,0.);v=film(v)
    # film running backwards
    o=int(-t*120)%30
    for y in range(-30+o,VH,30):
        for x in(6,VW-18):v[max(0,y):max(0,y+16),x:x+12]=(236,230,214)
    for j in range(2):x=205+j*20-int(3*math.sin(t*12));cv2.fillPoly(v,[np.array([(x-3,40),(x+19,26),(x+19,54)],np.int32)],(20,14,14));cv2.fillPoly(v,[np.array([(x+2,40),(x+16,31),(x+16,49)],np.int32)],(250,240,214))
    return v
def s_same(t):
    a=c['nob'];v=NIGHT.copy();motes(v,t,20,(120,140,200))
    for j,(za,x) in enumerate(((.16,12),(2.35,140))):
        d=a+.05+.30*j;k=ss(t,d,d+.32);y=int(lp(VH,134,ss(t,d-.05,d+.15)))
        if y<VH-215:
            w,h=118,214;v[y+4:y+h+4,x+4:x+w+4]=(6,6,12);v[y-2:y+h+2,x-2:x+w+2]=(168,108,40);v[y:y+h,x:x+w]=(24,18,34);B=y+h-34;u=78;za_=za*(1+.04*math.sin(t*5+j));A,Q_=u*(1+za_*.36)*k,u*(1-za_*.36)*k;bar(v,x+18,B,34,A,BT_);bar(v,x+66,B,34,Q_,BC_);v[B:B+2,x+8:x+w-8]=(214,180,130)
            if k>.9:
                X=x+58;y1,y2=int(B-A),int(B-Q_)
                if j:cv2.line(v,(X,y1),(X,y2),(255,220,110),2);cv2.line(v,(X-5,y1),(X+5,y1),(255,220,110),2);cv2.line(v,(X-5,y2),(X+5,y2),(255,220,110),2)
            txt(v,(x+w//2,y+h-17),'TINY' if j==0 else 'BIG',VT(32),(240,226,196),'mm')
    board(v,t,0,'P = 0.04','THE SAME P VALUE',f=64,hit=False);return v
def s_pat(t):
    a=c['pat'];q=t-a;v=SOFT.copy();motes(v,t);g=ss(q,.25,.5)-2*ss(q,.85,1.05);faceon(v,'P',135,262+1.5*math.sin(t*2.3),o=blink(t,1.9,.4),worry=.6,gaze=(round(.4*g,1),round(.2*ss(q,.5,.8),1)))
    s=TAB4;x,y=212,330-3*math.sin(t*3);shade(v,x+4,y+42,34,6,.6);glow(v,x,y,52,(255,210,170),.35);sp(v,s,x,y);k=ss(q,.45,.6)
    if k>0:
        for r,cx,cy in((5,176,96),(8,190,80),):cv2.circle(v,(cx,cy),r+1,INK,-1);cv2.circle(v,(cx,cy),r,CRE,-1)
        r=int(27*k);cv2.circle(v,(226,58),r+2,INK,-1);cv2.circle(v,(226,58),r,CRE,-1)
        if k>.9:txt(v,(227,56),'?',VT(64),(196,62,58),'mm')
    return v
def s_plot(t):
    a=c['look'];v=dim(HALL,.50,(.75,.85,1.2));motes(v,t);y=236;x0=62;xd=164;q=t-a
    v[y-92:y+72,x0-1:x0+3]=INK
    for yy in range(y-92,y+72,10):v[yy:yy+6,x0:x0+2]=(246,241,226)
    v[y+70:y+73,14:256]=(214,180,130);tag(v,62,y+90,'NO EFFECT',(120,116,130),ss(q,.05,.2))
    k=ss(t,c['rng'],c['rng']+.40);HWD=(xd-x0-1)/ZT*1.96;L,R_=lp(xd,xd-HWD,k),lp(xd,xd+HWD,k)      # p = .04, so the 95% range just clears the line
    if k>0:
        for th,cc in((13,INK),(9,(30,120,118)),(4,(96,214,200))):cv2.line(v,(int(L),y),(int(R_),y),cc,th)
        for X in(L,R_):v[y-17:y+18,int(X)-4:int(X)+4]=INK;v[y-15:y+16,int(X)-2:int(X)+2]=(140,236,220)
    z=lp(-60,xd,ss(q,0,.42));sp(v,spin(24,ss(q,0,.42)*2) if q<.42 else CN(24,10,10,0,1,-6),z,y)
    k2=ss(t,c['size'],c['size']+.12)
    if k2>0:
        X=int(lp(x0+4,xd-26,ss(t,c['size'],c['size']+.3)));Y=y-46;cv2.line(v,(x0+4,Y),(X,Y),INK,6);cv2.line(v,(x0+4,Y),(X,Y),(255,200,70),3);cv2.fillPoly(v,[np.array([(X+9,Y),(X-2,Y-7),(X-2,Y+7)],np.int32)],(255,200,70));tag(v,132,y-76,'HOW BIG?',(230,160,30),k2)
    tag(v,176,y+42,'HOW SURE?',(20,150,138),ss(t,c['rng']+.1,c['rng']+.25));board(v,t,0,'P = 0.04','P VALUE ALONE IS NOT ENOUGH',col=(150,118,72),f=64,hit=False);return v
ES=c['end']+.36                                      # the slap at the end
def frame(t):
    t=float(t)
    if t<c['coin']-.0:                               # hook
        up=t-(c['no1']+.22);ht=(fallh(t,HIT0),t*3.4) if t<HIT0 else ((0,0) if up<0 else (1+900*up,up*3.4))
        v=hero(t,lambda v:board(v,t,HIT0,'P = 0.04' if t>=HIT0 else '','P VALUE'),ht,HIT0)
        if HIT0+.45<t<c['ch']-.08:tag(v,138,352,'HEADS',(230,160,30),ss(t,HIT0+.45,HIT0+.6)*(1-ss(t,c['ch']-.2,c['ch']-.08)))
        if t>c['ch']:b=card(v,t-c['ch'],'96% CHANCE','IT WORKS?',354);cross(v,t-c['no1'],*b)
        dx,dy=shake(t-HIT0,6);d2=shake(t-c['no1']-.05,5);v=shift(v,dx+d2[0],dy+d2[1]);flash(v,t-HIT0+.07) if t-HIT0<.10 and t>=HIT0 else None
        if t>=c['no1']:edge(v,(224,30,50)) if t<c['no1']+.35 else None
    elif t<c['put']:                                 # the coin fills the picture
        q=t-c['coin'];L_=c['put']-c['coin'];v=SOFTT[int(110-60*q):][:VH].copy();motes(v,t*4);y=lp(560,226,1-(1-min(1,q/.55))**2) if q<.55 else 226-5*math.sin(q*4);glow(v,135,y,150,(255,214,130),.35);u=max(0,1-q/1.05);sp(v,spin(92,round((2.2*u*u)*24)/24),135,y)
        for i in range(10):x=int(RN[i][0]*VW);yy=int((RN[i][1]*VH+q*420)%VH);v[yy:yy+int(26*u)+1,x:x+1]=(255,232,180)
        LB(v,t,c['coin']+.15,c['put']-.05,'A COIN CAN','SHOW YOU WHY',None,GOLD)
    elif t<c['eve']:
        v=s_people(t);LB(v,t,c['put']+.05,c['give']-.02,'32 PEOPLE','IN A ROOM',None,GOLD);LB(v,t,c['give']+.02,c['eve']-.02,'EVERYONE GETS','AN ORDINARY COIN',None,GOLD)
    elif t<c['she']:
        v=s_rounds(t);LB(v,t,c['eve']+.02,c['avg']-.02,'5 TOSSES EACH','TAILS? SIT DOWN',None,BLU);LB(v,t,c['avg']+.02,c['she']-.02,'ON AVERAGE,','1 GETS 5 HEADS',None,GOLD)
    elif t<c['some']:                                # magic?
        q=t-c['she'];m=t<c['no2'];g=ss(t,c['she']+.1,c['mag'])*(1-ss(t,c['no2'],c['no2']+.12));v=SOFT.copy();motes(v,t);z=ss(t,c['no2']+.05,c['no2']+.3)
        faceon(v,'W',135,252+1.5*math.sin(t*2.3),o=.66 if (blink(t,2.1,1.2)==1. and t<c['no2']+.55) else blink(t,2.1,1.2),worry=0.,gaze=(0,-.2 if t<c['no2']+.55 else 0),smile=round(.9*(1-z)*ss(q,.0,.2),1))
        if g>0:k=(SY>150)&(BT<.30*g*np.clip((SY-150)/200,0,1));v[k]=np.clip(v[k]*.8+np.array([110,80,16]),0,255).astype(np.uint8)
        d=t-c['no2']-.06;y=292-6*math.sin(t*3.4) if d<0 else min(321,292+700*d*d);b=abs(math.sin((d-.2)*20))*7*math.exp(-(d-.2)*9) if d>.2 else 0;y-=b
        if g>0:rays(v,135,y,118,t,n=9);glow(v,135,y,96,(255,214,90),.8*g)
        else:shade(v,140,364,40,5,.6)
        sp(v,spin(44,round(q*18)/24*.35+0,8,1) if False else CN(44,int(10+6*math.sin(t*3)),10,0,1 if g>.35 else 0,-6),135,y)
        if g>0:
            for i in range(9):a_=RN[i][0]*6.28+t*.9;r_=62+26*RN[i][1];s_=int(2+3*abs(math.sin(t*6+i)));x_,y_=int(135+r_*math.cos(a_)),int(y+r_*math.sin(a_)*.9);cv2.line(v,(x_-s_,y_),(x_+s_,y_),(255,250,214),1);cv2.line(v,(x_,y_-s_),(x_,y_+s_),(255,250,214),1)
        LB(v,t,c['she']+.12,c['no2']-.01,'A MAGIC COIN?','',None,GOLD);LB(v,t,c['no2']+.01,c['some']-.02,'NO. JUST AN','ORDINARY COIN',None,RED)
    elif t<c['one']:v=s_rooms(t);LB(v,t,c['some']+.05,c['one']-.02,'SOMEBODY LIKELY','GETS LUCKY',None,GOLD)
    elif t<c['all']:v=s_one(t);LB(v,t,c['one']+.05,c['abt']-.02,'BUT FOR','ONE PERSON',None,BLU);LB(v,t,c['abt']+.02,c['all']-.02,'ABOUT 3 TIMES','IN 100',None,GOLD)
    elif t<c['beg']:v=s_morph(t);LB(v,t,c['all']+.08,c['beg']-.02,"THAT'S ALL",'A P VALUE IS',None,GOLD)
    elif t<c['then']:v=s_trial(t);LB(v,t,c['beg']+.08,c['then']-.02,'PRETEND THE DRUG','DOES NOTHING',None,RED)
    elif t<c['tells']:
        v=s_tiles(t);LB(v,t,c['how']+.0,c['big']-.02,'HOW OFTEN WOULD','LUCK ALONE GIVE',None,BLU);LB(v,t,c['big']+.02,c['four']-.06,'A RESULT','AT LEAST THIS BIG',None,GOLD);LB(v,t,c['four']-.02,c['tells']-.02,'ABOUT 4 TIMES','IN 100',None,GOLD)
    elif t<c['cant']:v=s_pile(t);LB(v,t,c['tells']+.10,c['cant']-.02,'HOW SURPRISING','YOUR DATA IS',None,GOLD,y=122) if False else LB(v,t,c['tells']+.10,c['cant']-.02,'HOW SURPRISING','YOUR DATA IS',None,GOLD,374)
    elif t<c['you']:v=s_card(t);LB(v,t,c['can2']+.25,c['you']-.02,'P CAN\'T','TELL YOU THAT',None,RED)
    elif t<c['nob']:v=s_back(t);LB(v,t,c['you']+.06,c['nob']-.02,'YOU ASSUMED','IT DOES NOTHING',None,RED)
    elif t<c['pat']:v=s_same(t);LB(v,t,c['nob']+.10,c['pat']-.02,'IT DOESN\'T SAY','HOW BIG',None,RED)
    elif t<c['look']:v=s_pat(t);LB(v,t,c['pat']+.06,c['look']-.02,'OR IF A PATIENT','WOULD FEEL IT',None,RED)
    elif t<c['end']:v=s_plot(t);LB(v,t,c['look']+.08,c['end']-.02,'LOOK AT THE SIZE','AND THE RANGE',None,GRN)
    else:
        up=t-c['toss'];T0=DUR-t
        ht=(fallh(t,ES),t*3.4) if t<ES else ((0,0) if up<0 else (1+620*up,up*3.4))
        if up>0 and T0<.12:ht=(330*((HIT0+T0)/.34),(-T0)*3.4)
        s='' if up>.18 else '5 HEADS';v=hero(t,lambda v:board(v,t,ES,s if t>=ES else '','FIVE IN A ROW' if up<=.18 else 'P VALUE'),ht,ES)
        dx,dy=shake(t-ES,6);v=shift(v,dx,dy);LB(v,t,c['now']-.02,DUR-.12,'NOW TOSS','IT AGAIN',None,GOLD)
    return cuts(v,t,c,['coin','put','she','some','one','all','beg','cant','you','nob','pat','look','end'])
if __name__=='__main__':main('fiveheads',frame,DUR,sys.argv)
