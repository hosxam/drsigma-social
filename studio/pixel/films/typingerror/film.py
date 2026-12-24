"""A pea-sized polyp: a copying mistake in the lining of the bowel, two more over the years, and the wire loop that ends the story on page one."""
import sys;sys.path.insert(0,'/home/claude/px/vid/typingerror')
from kit import *
import kit
from lining import lining,UM
import gut as G
from facepe import paint
from hface import age
import os;os.chdir('/home/claude/px')
AD='/home/claude/px/vid/typingerror/a/';_l=lambda n:pickle.load(open(AD+n+'.pkl','rb'))
PR=_l('props');FA=_l('face');COL=_l('colon');HK=_l('t_hook');GR=_l('t_grow');LO=_l('t_loop');AW=_l('t_away')
from props import GL
C,DUR=cues('typingerror',dict(hurt=('and it',0,-.04),why=('so why',0,-.08),shes=('shes',0,-.10),feels=('she feels',0,-.04),just=('its just',0,-.06),look=('look at',0,-.08),renew=('the lining',0,-.10),every0=('every few',0,-.04),cells=('cells make',0,-.10),once=('and once',0,-.04),mist=('mistake',0,-.02),most=('most go',0,-.08),this=('this one',0,-.10),keep=('keep growing',0,-.06),bump=('a little',0,-.10),polyp=('a polyp',0,-.04),every=('now every',0,-.08),years=('and over',0,-.04),add=('add another',0,-.04),ign=('ignore',0,-.10),ref=('refuse',0,-.10),big=('the bump',0,-.08),day=('and one',0,-.08),push=('push down',0,-.06),floor=('floor',0,0),canc=('now its',0,-.02),cword=('cancer',0,-.04),ten=('that usually',0,-.10),tenn=('10',0,0),mostp=('most polyps',0,-.08),never=('never get',0,-.03),feel=('but she',0,-.08),which=('which one',0,-.04),nob=('so nobody',0,-.10),tiny=('its tiny',0,-.08),leave=('leave it',0,-.02),out=('it comes',0,-.06),loop=('small loop',0,-.05),wire=('wire',0,-.05),story=('the story',0,-.10),stops=('stops on',0,.0),page=('page one',0,0),size=('the size',1,-.08),size1=('size and',0,0),num=('number',0,-.02),decide=('decide',0,0),nxt=('her next',0,-.05),fine=('feeling fine',0,-.10),good=('good',0,-.04),l2=('thats when',0,-.10),uae=('in the',0,-.12),forty=('from 40',0,-.04)),tail=1.35)
c=C;_X,_Y=X_,Y_;BMV=np.tile(B8+.5,(60,34))[:VH,:VW];BMW=np.tile(B8+.5,(66,38))[:H,:W]
AMB=(248,176,44);MAG=(250,96,166);LIM=(170,230,64);MINT=(90,216,180);DK=(14,12,28);INK=(18,16,28);RN=np.random.default_rng(4).random((90,5))
dim=lambda v,k:(v*k).astype(np.uint8)
def dither(im,k):
    """multiply by a map in 6 dithered steps"""
    q=np.clip(np.floor(k*7+BMW-.5),0,7)/7;return (im*q[...,None]).astype(np.uint8)
def sp(im,s,x,y,al=1.):
    x,y=int(round(x)),int(round(y));h,w=s.shape[:2];x0,y0=x-w//2,y-h//2;a,b=max(0,-x0),max(0,-y0);e,d=min(w,im.shape[1]-x0),min(h,im.shape[0]-y0)
    if e<=a or d<=b or al<=0:return
    q=s[b:d,a:e];k=q[...,3]>0;T=im[y0+b:y0+d,x0+a:x0+e]
    if al<1:k=k&(BMW[y0+b:y0+d,x0+a:x0+e]<al)
    T[k]=q[...,:3][k]
rsz=lambda s,k:cv2.resize(s,None,fx=k,fy=k,interpolation=0)
def panel(v,x0,y0,x1,y1,col=(14,18,36),top=None):
    v[max(0,y0+3):y1+4,max(0,x0+3):x1+4]=(6,6,12);v[max(0,y0-1):y1+2,max(0,x0-1):x1+2]=(8,6,14);v[max(0,y0):y1+1,max(0,x0):x1+1]=col
    if top is not None and y0>=0:v[y0:y0+2,x0:x1+1]=top
MCOL=(AMB,MAG,LIM)
def hud(v,t,n,t0=-9,x=12,y=26):
    """the score: how many mistakes this cell line carries. n = [(time each arrived)]"""
    y=int(y-70*(1-ss(t,t0,t0+.18)))
    if y<-40:return
    k=sum(t>=a for a in n);panel(v,x,y,x+183,y+36,(14,18,36),MCOL[max(0,k-1)] if k else (90,100,130))
    if y<0:return
    txt(v,(x+7,y+20),'MISTAKES',VT(32),(222,226,238),'lm')
    for i in range(3):
        x0=x+112+24*i;q=t-n[i] if i<len(n) else -1;r=9
        if q>=0:
            r=int(9+5*max(0,1-q/.25));v[y+20-r:y+20+r,x0+9-r:x0+9+r]=INK;v[y+20-r+1:y+20+r-1,x0+9-r+1:x0+9+r-1]=MCOL[i];txt(v,(x0+10,y+20),str(i+1),VT(16),INK,'mm')
        else:v[y+11:y+29,x0:x0+18]=(40,46,72);v[y+13:y+27,x0+2:x0+16]=(22,26,46)
def leaf(v,t,t0,t1,x=198,y=20):
    """a year calendar losing its pages"""
    y=int(y-90*(1-ss(t,t0,t0+.18)))
    if y<-20:return
    w,h=60,62;panel(v,x,y,x+w,y+h,(246,240,226));v[max(0,y):max(0,y+15),x:x+w+1]=(206,60,70)
    if y<0:return
    txt(v,(x+w//2+1,y+8),'YEARS',VT(16),(255,244,232),'mm')
    q=max(0,t-t0-.2)*3.2;n=int(q);f=q-n
    for i in range(12):
        a,b=x+7+(i%4)*13,y+21+(i//4)*13;v[b:b+9,a:a+9]=(214,204,190) if (i>n%12) else (226,140,130)
    if f<.6 and t<t1:                                       # page tearing off
        z=f/.6;hh=int(h*(1-z*.75));yy=y+int(6*z)-int(30*z);xx=x+int(30*z);b=slice(max(0,yy+15),max(0,yy+15+hh-15));e=slice(min(VW,xx),min(VW,xx+w));T=v[b,e];k=BMV[b,e]<1.1-z;T[k]=(252,248,238)
def yearsbar(v,t,k,t0):
    y=int(26-70*(1-ss(t,t0,t0+.15)))
    if y<-40:return
    panel(v,12,y,257,y+36,(14,18,36),(255,120,90) if k>.85 else AMB)
    if y<0:return
    txt(v,(19,y+20),'YEARS',VT(32),(222,226,238),'lm');n=int(round(k*10))
    for i in range(10):x0=88+13*i;v[y+11:y+29,x0:x0+10]=((90+16*i,216-14*i,170-12*i) if i<n else (36,42,66))
    txt(v,(250,y+20),str(n),VT(32),(255,240,214),'rm')
# ---------------------------------------------------------------- the tunnel, lit by the camera light
def lamp(im,x,y,r=120,soft=150,lo=.16):
    d=np.hypot((_X-x),(_Y-y)*.86);return dither(im,np.clip(1-(d-r)/soft,lo,1))
PB=(205.,274.);PE=(121.,303.)
def sway(t):return 2.2*math.sin(t*1.7),1.8*math.sin(t*2.3+1)
def tun(im,t,z,fx=None,r=120,lo=.16,ty=0):
    sx,sy=sway(t);x,y=fx if fx else PB;im=lamp(im,x+sx*3,y-20+sy*3,r,150,lo);return view(im,x+sx,y+sy+ty,z)
def hook(t):
    i=int(min(len(HK)-1,t*30*.92+1));im=HK[i];k=ss(t,.05,.62);lx,ly=lp(40,PB[0],k)+30*math.sin(k*math.pi),lp(90,PB[1]-14,k);sx,sy=sway(t);im=lamp(im,lx+sx*2,ly+sy*2,lp(84,118,k),lp(150,150,k),lp(.24,.16,k))
    m=((PB[0]+PE[0])/2,(PB[1]+PE[1])/2);zz=lp(1.12,1.60,ss(t,.75,3.4));x,y=lp(150,m[0]+7,ss(t,.4,1.6)),lp(250,m[1],ss(t,.4,1.6));v,p=view(im,x+sx,y+sy+10*ss(t,.8,3),zz)
    if t<c['why']+.1:                                        # the same width, bracketed
        q=ss(t,1.0,1.2)*(1-ss(t,c['why']-.05,c['why']+.1))
        if q>0:
            for (px,py) in(PE,PB):
                a,b=p(px,py);w=int(37*zz/1.45*q);yy=b-int(52*zz/1.45)
                for th,cc in((3,INK),(1,(255,240,200))):cv2.line(v,(a-w,yy),(a+w,yy),cc,th);cv2.line(v,(a-w,yy-4),(a-w,yy+4),cc,th);cv2.line(v,(a+w,yy-4),(a+w,yy+4),cc,th)
    return v,p
def growf(t,a,b,i0,i1):
    k=cl((t-a)/(b-a));return GR[int(round(lp(i0,i1,k)))]
# ---------------------------------------------------------------- her, at her desk
RM=PR['room'];RMD=dim(RM,.62)
_fc={}
def her(t,view_='F',gaze=(0,0),smile=.7,dx=0,dy=0,im=None,eye=.80):
    f=FA[view_];bl=(t%2.6)>2.48;key=(view_,round(gaze[0],1),round(gaze[1],1),round(smile,1),bl)
    if key not in _fc:
        a=paint(f['im'],f['P'].astype(float),f['face'],.08 if bl else eye,0.,gaze,1.,0.,smile,0.,.22);b=age(a,f['P'],f['face']);q=(a*.74+b*.26).astype(np.uint8);o=(cv2.dilate(f['m'].astype(np.uint8),np.ones((3,3)))>0)&~f['m'];_fc[key]=(q,o)
    q,o=_fc[key];im=(RMD if im is None else im).copy();dy=int(round(dy+1.5*math.sin(t*1.9)));dx=int(dx);A=np.float32([[1,0,dx],[0,1,dy]])
    m=cv2.warpAffine(f['m'].astype(np.uint8),A,(W,H),flags=0)>0;s=np.roll(np.roll(m,5,0),8,1)&(BMW<.55)&~m;im[s]=(im[s]*.4).astype(np.uint8);oo=cv2.warpAffine(o.astype(np.uint8),A,(W,H),flags=0)>0;im[oo]=(24,12,34);im[m]=cv2.warpAffine(q,A,(W,H),flags=0)[m]
    for i in range(14):                                     # dust in the lamp light
        a,b,e,g,_=RN[i];x=int((a*W+9*math.sin(t*.7+g*6)+t*4)%W);y=int((b*300-t*7*(.5+e))%300);im[y,x]=(255,214,150)
    return im
def appt(v,t,t0):
    """a small appointment card"""
    k=ss(t,t0,t0+.2)
    if k<=0:return
    x,y=140,int(lp(-80,28,k));w,h=112,66;panel(v,x,y,x+w,y+h,(246,240,226));v[max(0,y):max(0,y+4),x:x+w+1]=(60,150,136)
    if y<0:return
    txt(v,(x+10,y+22),'ROUTINE',VT(16),INK,'lm');txt(v,(x+10,y+40),'CHECK',VT(16),INK,'lm');v[y+54:y+56,x+10:x+66]=(206,196,180);cv2.rectangle(v,(x+78,y+18),(x+100,y+40),INK,2)
    q=ss(t,t0+.35,t0+.6)
    if q>0:
        P=[(x+80,y+28),(x+88,y+38),(x+106,y+12)];a=min(1,q*2);b=max(0,q*2-1)
        for th,cc in((6,(10,60,50)),(3,(40,190,150))):
            cv2.line(v,P[0],(int(lp(P[0][0],P[1][0],a)),int(lp(P[0][1],P[1][1],a))),cc,th)
            if b>0:cv2.line(v,P[1],(int(lp(P[1][0],P[2][0],b)),int(lp(P[1][1],P[2][1],b))),cc,th)
# ---------------------------------------------------------------- her large bowel
BGB=bgd('070a1c 0e1836 18294e 28406c',5,(120,210,120))
_m=COL['m'][262:300,150:];CP=(150+np.nonzero(_m)[1].mean(),259);CPS=None
def bowel(t,a,b):
    im=BGB.copy();s=COL['m'];q=np.roll(np.roll(s,-14,0),9,1);im[q]=(im[q]*.45).astype(np.uint8)
    for r in range(60,300,60):cv2.circle(im,(150,250),r+int(6*math.sin(t*2)),(30,48,86),1)
    put(im,COL['im'],s,150,238);k=ss(t,a+.25,b+.12)**1.5;return view(im,lp(150,CP[0],ss(t,a+.1,b)),lp(255,CP[1],ss(t,a+.1,b)),lp(1.12,4.8,k))
# ---------------------------------------------------------------- the typewriter
TX,TY,TS=150,408,.93;SYK=300;RH=24;CWP=21;PX0=150-105;NM=64;RATE=10.
def kpos(i):kx,ky=PR['keys'][i];return TX+(kx-150)*TS,TY+(ky-125)*TS
_tw=np.zeros((H,W,3),np.uint8);TWM=put(_tw,PR['up'],PR['m'],TX,TY,TS);_td=np.zeros((H,W,3),np.uint8);TWD=put(_td,PR['dn'],PR['md'],TX,TY,TS)
_pn=noise(H,W,1.4,31);PAPER=np.clip(np.array([246,238,220])+(_pn[...,None]*3)-((BMW>.75)*7)[...,None],0,255).astype(np.uint8)
DESK=dim(RM,.55)
def typer(t,n,kind=lambda i:0,strike=0.):
    """n = cells typed so far (float); the last one lands when n crosses an integer"""
    im=DESK.copy();N=int(n);f=n-N;row=N//10;col=N%10;sc=0
    if col==0 and f<.6 and N>0:sc=RH*(1-f/.6)               # line feed
    im[TWM]=_tw[TWM]
    ki=(N*7+3)%40
    if f<.45:                                               # key goes down
        kx,ky=kpos(ki);x0,y0=int(kx-13),int(ky-11);b=(slice(max(0,y0),min(H,y0+24)),slice(max(0,x0),min(W,x0+27)));im[b]=np.where(TWD[b][...,None],_td[b],im[b])
    x0,x1=PX0-12,PX0+10*CWP+12;top=0;pm=np.zeros((H,W),bool);pm[top:SYK+8,x0:x1]=True;im[pm]=PAPER[pm];im[top:SYK+8,x0-1]=INK;im[top:SYK+8,x1]=INK;im[SYK+8:SYK+10,x0:x1]=INK;im[top:SYK+8,x1-3:x1]=(214,200,180)
    k=pm&(_Y>SYK-14);im[k]=(im[k]*(1-.03*(_Y[k]-SYK+14))[...,None]).astype(np.uint8)
    for i in range(N):
        r,q=divmod(i,10);y=SYK-12-(row-r)*RH+sc
        if y<-14:continue
        kd=kind(i);sp(im,GL[kd][(i*5+r)%6],PX0+q*CWP+CWP//2,y+(2 if kd else 0))
    tx=PX0+col*CWP+CWP//2;h_=max(0,1-abs(f-.93)/.30) if N<NM or strike else 0   # type bar swings up
    if h_>0:
        bx,by=150,SYK+42;ex,ey=lp(150,tx,h_),lp(by-8,SYK-8,h_)
        for th,cc in((6,INK),(3,(150,160,184)),(1,(236,240,248))):cv2.line(im,(bx,by),(int(ex),int(ey)),cc,th)
        cv2.rectangle(im,(int(ex)-6,int(ey)-6),(int(ex)+6,int(ey)+4),INK,-1);cv2.rectangle(im,(int(ex)-4,int(ey)-4),(int(ex)+4,int(ey)+2),(196,204,220),-1)
    return im
MX,MY=PX0+(NM%10)*CWP+CWP//2,SYK-12
def typing(t):
    tm=c['mist'];hit=t>=tm;n=NM-(tm-t)*RATE if not hit else NM+1.0
    im=typer(t,n if not hit else NM+1,lambda i:1 if i==NM else 0);k=ss(t,tm-.45,tm+.22);q=t-tm
    if hit:
        g=max(0,1-q/.3);
        for i in range(8):
            a=i*math.pi/4+.3;r0,r1=13+8*(1-g),13+18*(1-g)
            if g>0:cv2.line(im,(int(MX+r0*math.cos(a)),int(MY+r0*math.sin(a))),(int(MX+r1*math.cos(a)),int(MY+r1*math.sin(a))),(220,120,20),1)
        cv2.circle(im,(MX,MY),int(16+1.5*math.sin(t*7)),(200,40,40),1)
    sx,sy=shake(q,3) if 0<=q<.3 else (0,0);return view(im,lp(150,MX,k)+sx,lp(lp(262,232,ss(t,c['cells'],c['once'])),MY-14,k)+sy,lp(1.12,2.9,k))
# ---------------------------------------------------------------- pages one, two, three
def mkpage(n):
    im=np.zeros((226,170,4),np.uint8);im[...,3]=255;im[...,:3]=PAPER[20:246,30:200];im[:2]=im[-2:]=(24,16,26,255);im[:,:2]=im[:,-2:]=(24,16,26,255);q=im[...,:3].copy();txt(q,(85,20),f'PAGE {n}',VT(32),INK,'mm');im[...,:3]=q;im[36:38,14:156]=(200,70,70,255)
    r=np.random.default_rng(n+3)
    for j in range(7):
        for i in range(7):
            x,y=22+i*21,54+j*24;d=math.hypot(i-3,(j-3)*1.1);k=0
            if n==1:k=int(i==3 and j==3)
            if n==2:k=1 if d<1.6 else 0;k=2 if d<1.6 and i>=3 and j>=3 else k
            if n==3:k=(0 if d>2.9 else 1+int(r.integers(0,3)));k=3 if d<1.2 else k
            s=GL[k][(i*3+j)%6];b=s[...,3]>0;im[y-11:y+11,x-10:x+10][b]=s[b]
    return im
PG=[mkpage(i) for i in(1,2,3)]
def stampend():
    z=np.zeros((44,120,3),np.uint8);z[:]=(18,140,120);cv2.rectangle(z,(3,3),(116,40),(240,255,248),2);txt(z,(61,23),'THE END',VT(32),(244,255,250),'mm');return np.dstack([z,np.full((44,120),255,np.uint8)])
END=stampend()
def pages(t):
    im=DESK.copy();a=c['story'];q=t-a;s=ss(t,c['stops']+.12,c['stops']+.55)
    for i in(2,1):
        k=ss(t,a+.0,a+.16);x=150+i*22*k+230*s**1.4*(1+.2*i);y=236-i*16*k+30*s;put(im,np.zeros((226,170,3),np.uint8),np.ones((226,170),bool),x+6,y+7,1.,-5*i*k-18*s,al=.5*(1-s));put(im,PG[i][...,:3],PG[i][...,3]>0,x,y,1.,-5*i*k-18*s,al=1.05-s*1.05)
    y=244+1.5*math.sin(t*2);put(im,np.zeros((226,170,3),np.uint8),np.ones((226,170),bool),132+5,y+6,1.,2,al=.5);put(im,PG[0][...,:3],PG[0][...,3]>0,132,y,1.,2)
    e=t-c['page']-.05
    if e>0:k=cl(e/.12);put(im,END[...,:3],END[...,3]>0,136,y+62,lp(2.2,1.15,k),-7,al=.3+.8*k)
    return view(im,150,250,lp(1.1,1.16,ss(q,0,1.3)))
# ---------------------------------------------------------------- round windows on small bumps
def port(v,x,y,r,src,col,t=0,ph=0,zz=1.,off=6):
    x,y=int(x),int(y);R=int(r)
    if R<3:return
    yy,xx=np.mgrid[-R:R+1,-R:R+1];k=np.hypot(yy,xx)<=R;a=slice(max(0,y-R),min(VH,y+R+1));b=slice(max(0,x-R),min(VW,x+R+1));kk=k[a.start-(y-R):a.stop-(y-R),b.start-(x-R):b.stop-(x-R)]
    s=1.75*zz*36/r;sx=np.clip(PB[0]+1.5*math.sin(t*1.6+ph)+off*.6+xx*s,0,W-1).astype(int);sy=np.clip(PB[1]+off+yy*s,0,H-1).astype(int);q=src[sy,sx];q=q[a.start-(y-R):a.stop-(y-R),b.start-(x-R):b.stop-(x-R)];v[a,b][kk]=q[kk]
    cv2.circle(v,(x,y),R+2,INK,3);cv2.circle(v,(x,y),R+1,col,2);cv2.ellipse(v,(x,y),(max(1,R-4),max(1,R-4)),0,200,250,(255,236,230),1)
def grid(t):
    v=dim(view(lamp(GR[7],60,120,60,240,.2),150,250,1.12)[0],.35);a=c['mostp'];g=ss(t,a+.45,c['feel']-.1)
    for i in range(9):
        k=ss(t,a-.05+i*.035,a+.12+i*.035);x,y=53+82*(i%3),78+88*(i//3);bad=i==5;src=GR[int(round(7+9*g))] if bad else GR[(4,6,5,7,5,7,6,4,6)[i]];col=(255,96,84) if bad and g>.3 else ((90,216,180) if t>c['never']+.03*i else (226,190,190));port(v,x,y,35*k,src,col,t,i*1.3,off=lp(6,-20,g) if bad else (14,4,8,4,8,4,4,14,4)[i],zz=lp(1,1.35,g) if bad else 1)
    return v
# ---------------------------------------------------------------- size, number, next check
HEAL=dim(lamp(LO[-1],PB[0],PB[1],90,200,.2),.45)
def tiles(t):
    v=view(HEAL,150+4*math.sin(t),250,1.14)[0].copy()
    def tile(t0,x,y,w,h,name,col):
        k=ss(t,t0,t0+.16)
        if k<=0:return None
        y=int(lp(VH,y,k));panel(v,x,y,x+w,min(VH-1,y+h),(16,20,40),col)
        if y+h<VH:txt(v,(x+w//2+1,y+h-16),name,VT(32),(255,244,226),'mm')
        return y if k>.95 else None
    y=tile(c['size1']-.12,14,34,116,140,'SIZE',AMB)
    if y:
        port(v,42,y+50,17,GR[5],(226,190,190),t,0,.7);port(v,92,y+46,28,GR[13],(226,190,190),t,1,1.0,-16);w=int(28*ss(t,c['size1'],c['size1']+.3))
        for th,cc in((3,INK),(1,AMB)):cv2.line(v,(92-w,y+90),(92+w,y+90),cc,th);cv2.line(v,(92-w,y+86),(92-w,y+94),cc,th);cv2.line(v,(92+w,y+86),(92+w,y+94),cc,th);cv2.line(v,(25,y+90),(59,y+90),cc,th);cv2.line(v,(25,y+86),(25,y+94),cc,th);cv2.line(v,(59,y+86),(59,y+94),cc,th)
    y=tile(c['num']-.08,140,34,116,140,'NUMBER',MAG)
    if y:
        for i,(a,b) in enumerate(((170,36),(226,36),(170,82),(226,82))):port(v,a,y+b,19*ss(t,c['num']+.08*i,c['num']+.12+.08*i),GR[(5,6,7,5)[i]],(226,190,190),t,i,.75)
    y=tile(c['nxt']-.1,14,186,242,150,'NEXT CHECK',MINT)
    if y:
        panel(v,62,y+12,208,y+108,(246,240,226));v[y+12:y+28,62:209]=(206,60,70)
        for i in range(6):v[y+17:y+23,74+i*24:78+i*24]=(255,236,220)
        for i in range(21):a,b=74+(i%7)*18,y+38+(i//7)*22;v[b:b+12,a:a+12]=(218,208,192)
        q=ss(t,c['nxt']+.12,c['nxt']+.35);a,b=74+4*18+6,y+38+22+6;v[b-6:b+6,a-6:a+6]=MINT
        if q>0:cv2.ellipse(v,(a,b),(15,13),0,-90,-90+360*q,(200,40,50),3)
    return v
BIG=np.zeros((44,64,3),np.uint8);txt(BIG,(32,22),'40',VT(48),(255,)*3,'mm');_ys,_xs=np.nonzero(BIG[...,0]);BIG=cv2.resize((BIG[_ys.min():_ys.max()+1,_xs.min():_xs.max()+1,0]>0).astype(np.uint8),None,fx=3,fy=3,interpolation=0)>0
def forty(v,t):
    k=ss(t,c['uae'],c['uae']+.18);x,w=118,140;y=int(lp(-170,34,k));h=148
    if y+h<4:return
    panel(v,x,y,x+w,y+h,(12,60,62),MINT)
    if y<0:return
    txt(v,(x+w//2+1,y+20),'IN THE UAE',VT(32),(214,250,238),'mm');q=ss(t,c['forty'],c['forty']+.14)
    if q>0:
        bh,bw=BIG.shape;a,b=y+42,x+(w-bw)//2+1;m=BIG&(BMV[a:a+bh,b:b+bw]<q*1.1);s=v[a+3:a+3+bh,b+3:b+3+bw];s[m]=(4,24,28);s=v[a:a+bh,b:b+bw];s[m]=(255,214,110);txt(v,(x+w//2+1,y+h-16),'FROM AGE 40',VT(32),(214,250,238),'mm')
# ---------------------------------------------------------------- the film
one=lambda ids:(lambda q,s,r:np.isin(q*2+(s>0),[2*i+j for i,j,_ in ids])&np.any([(q==i)&((s>0)==bool(j))&(r==k) for i,j,k in ids],0))
def spread(n):return lambda q,s,r:(r==0)&(np.abs(np.where(s>0,q-5,-(q+6)))<=n)
def frame(t):
    N1=[c['mist']]
    if t<c['shes']:
        v,p=hook(t);LB(v,t,.12,c['hurt']-.03,'SIZE OF A PEA','',None,AMB);LB(v,t,c['hurt'],c['why']-.03,"IT DOESN'T HURT",'',None,GRN);LB(v,t,c['why'],c['shes']-.04,'SO WHY','TAKE IT OUT?',None,RED)
    elif t<c['look']:
        k=ss(t,c['shes'],c['look']);v,p=view(her(t,'F',(.0,0) if t<c['just'] else (.3,.0),.7,0,8),150,lp(226,222,k),lp(1.12,1.2,k));LB(v,t,c['shes']+.08,c['just']-.03,"SHE'S 50",'SHE FEELS WELL',None,GRN);appt(v,t,c['just']);LB(v,t,c['just'],c['look']-.04,'JUST A','ROUTINE CHECK',None,GRN)
    elif t<c['renew']:
        v,p=bowel(t,c['look'],c['renew']);LB(v,t,c['look']+.06,c['renew']-.03,'LOOK INSIDE','HER LARGE BOWEL',None,RED)
    elif t<c['cells']:
        q=t-c['renew'];z=keys(t,[(c['renew'],(150,330,2.5)),(c['every0'],(118,205,1.9)),(c['cells'],(150,226,1.3))]);v,p=view(lining(t,26*q),*z);LB(v,t,c['renew']+.05,c['every0']-.03,'THE LINING','RENEWS ITSELF',None,BLU);LB(v,t,c['every0'],c['cells']-.04,'EVERY FEW DAYS','',None,BLU)
    elif t<c['most']:
        v,p=typing(t);LB(v,t,c['cells']+.05,c['once']-.03,'CELLS MAKE','COPIES OF COPIES',None,BLU,24);LB(v,t,c['once'],c['mist']-.06,'ONCE IN A WHILE...','' ,None,AMB,24);hud(v,t,N1,c['mist']+.05);LB(v,t,c['mist'],c['most']-.04,'A TYPING','MISTAKE',p(MX,MY+14),AMB)
    elif t<c['this']:
        q=t-c['most'];dr=100+100*q;ids=[(1,1,0),(0,0,-1),(-1,1,1)];ids=[(int((s-100)//10),j,k) for s,j,k in((138,1,0),(112,0,1),(124,1,-1),(96,0,0))];im=lining(t,dr,mut=lambda a,s,r:np.any([(a==i)&((s>0)==bool(j))&(r==k) for i,j,k in ids],0))
        for (i,j,k) in ids:                                # they are shed with the rest
            tt=(UM-(i*10+100)-5)/100;w=q-tt
            if 0<w<.9:x,y=150+100*k+(50 if j else -50)+6*math.sin(w*5+i),206-26-95*w;r=6*(1-.6*w);cv2.circle(im,(int(x),int(y)),int(r)+1,(60,24,10),-1);cv2.circle(im,(int(x),int(y)),max(1,int(r)),AMB if w<.45 else (150,110,70),-1)
        v,p=view(im,150,lp(236,214,ss(q,0,1)),1.18);hud(v,t,N1);LB(v,t,c['most']+.04,c['this']-.04,'MOST','GO NOWHERE',None,GRN)
    elif t<c['bump']:
        q=t-c['this'];im=lining(t,0,mut=lambda a,s,r:(r==0)&(s>0)&(a==5),glow=.5+.5*math.sin(t*7));x,y=172,321;R=17+2.0*math.sin(t*6);cv2.circle(im,(x,y),int(R),(60,20,10),3);cv2.circle(im,(x,y),int(R),(255,214,90),1)
        if t>c['keep']:
            for n in range(3):
                g=((t-c['keep'])*1.5+n/3)%1;cv2.circle(im,(x,y),int(18+34*g),(255,200,80) if g<.5 else (190,120,50),1)
        v,p=view(im,lp(155,x,ss(q,0,.4)),lp(285,y,ss(q,0,.4)),lp(1.4,2.8,ss(q,0,.45)));hud(v,t,N1);LB(v,t,c['this']+.05,c['keep']-.02,'THIS ONE SAID','',p(x,y+16),AMB);LB(v,t,c['keep'],c['bump']-.03,'"KEEP GROWING"','',p(x,y+16),AMB)
    elif t<c['every']:
        k=ss(t,c['bump'],c['every']);v,p=tun(growf(t,c['bump']+.12,c['polyp']+.12,0,7),t,lp(1.45,1.75,k));hud(v,t,N1);LB(v,t,c['bump']+.05,c['polyp']-.02,'A LITTLE BUMP','',p(PB[0],PB[1]+18),AMB);LB(v,t,c['polyp'],c['every']-.03,'A POLYP','',p(PB[0],PB[1]+18),RED)
    elif t<c['big']:
        a=c['every'];g=keys(t,[(a+.5,(0,)),(c['years'],(.34,)),(c['ign'],(.60,)),(c['ref'],(.84,)),(c['big'],(1.,))])[0];g2=keys(t,[(c['add'],(0,)),(c['ign'],(.42,)),(c['big'],(.95,))])[0];g3=ss(t,c['ref'],c['big'])*.72
        n=int(1+14*ss(t,a,a+1.1));z=keys(t,[(a,(160,300,2.3)),(c['years'],(150,250,1.5)),(c['ign'],(152,226,1.35)),(c['ign']+.25,(178,190,2.0)),(c['ref'],(176,188,2.05)),(c['ref']+.25,(150,190,2.0)),(c['big'],(150,196,1.6))]);v,p=view(lining(t,3*(t-a),mut=spread(n),g=g,g2=g2,g3=g3),*z)
        hud(v,t,[N1[0],c['add']+.1,c['ref']+.05]);leaf(v,t,c['years'],c['ign'])
        LB(v,t,a+.05,c['years']-.03,'EVERY COPY','CARRIES IT',None,AMB);LB(v,t,c['years']+.02,c['add']-.03,'OVER THE YEARS','',None,RED);LB(v,t,c['add'],c['ign']-.03,'SOME ADD ANOTHER','',None,MAG);LB(v,t,c['ign']+.03,c['ref']-.03,'"IGNORE YOUR','NEIGHBOURS"',None,MAG);LB(v,t,c['ref']+.03,c['big']-.03,'"REFUSE TO DIE"','',None,(120,190,40))
    elif t<c['day']:
        k=ss(t,c['big'],c['day']);v,p=tun(growf(t,c['big']+.15,c['day']-.2,7,14),t,lp(1.4,1.16,k),ty=-14);hud(v,t,[0,0,0]);LB(v,t,c['big']+.05,c['day']-.03,'THE BUMP','GETS BIGGER',None,RED)
    elif t<c['ten']:
        inv=ss(t,c['push']-.05,c['canc'])*1.;z=keys(t,[(c['day'],(150,250,1.5)),(c['push'],(150,330,2.0)),(c['canc']-.1,(150,392,1.7)),(c['canc']+.35,(150,300,1.14)),(c['ten'],(150,292,1.18))]);v,p=view(lining(t,8,mut=spread(20),g=1,g2=.95,g3=.72,inv=inv),*z);hud(v,t,[0,0,0])
        LB(v,t,c['day']+.05,c['push']-.03,'ONE DAY,','ITS CELLS...',None,RED);LB(v,t,c['push'],c['canc']-.03,'PUSH THROUGH','THE FLOOR',None,AMB)
        if t>c['canc']:edge(v,(214,40,56))
        LB(v,t,c['canc'],c['ten']-.03,"NOW IT'S CALLED",'CANCER',None,RED)
    elif t<c['mostp']:
        k=ss(t,c['ten'],c['tenn']+.25);v,p=tun(GR[int(round(17*k**1.2))],t,1.2,ty=-14);yearsbar(v,t,k,c['ten']);LB(v,t,c['ten']+.05,c['mostp']-.03,'USUALLY TAKES','ABOUT 10 YEARS',None,AMB)
    elif t<c['feel']:
        v=grid(t);LB(v,t,c['mostp']+.05,c['feel']-.03,'MOST POLYPS','NEVER GET THERE',None,GRN)
    elif t<c['nob']:
        im=her(t,'B',(-.1,.25),.4,10,138);v,p=view(im,150,262,1.12)
        for i in range(3):
            k=ss(t,c['feel']+.08*i,c['feel']+.15+.08*i);port(v,52+83*i,76+3*math.sin(t*2+i),34*k,GR[(5,7,6)[i]],(226,190,190),t,i)
            if t>c['which']+.07*i:txt(v,(53+83*i,130),'?',VT(48),(255,214,110),'mm',INK)
        LB(v,t,c['feel']+.05,c['nob']-.03,"SHE CAN'T FEEL",'WHICH ONE WILL',None,RED)
    elif t<c['out']:
        r=(t-c['nob'])/.45;im=GR[int(round(lp(16,7,cl(r))))] if r<1 else HK[-1];v,p=tun(im,t,1.4,ty=-34,fx=(lp(PB[0],(PB[0]+PE[0])/2,ss(t,c['nob']+.3,c['nob']+.8))+6,PB[1]))
        q=t-c['tiny']
        if q>=0:
            b=card(v,q,"IT'S TINY",'LEAVE IT' if t>c['leave'] else '',74);q2=t-c['leave']-.33
            if q2>0:cross(v,q2,*b)
        LB(v,t,c['nob']+.05,c['tiny']-.02,'SO NOBODY SAYS','',None,RED)
    elif t<c['story']:
        a=c['out'];i=keys(t,[(a,(0,)),(c['loop']+.0,(9,)),(c['wire']+.02,(14,)),(c['wire']+.05,(15,)),(c['wire']+.36,(24.4,)),(c['story'],(29,))])[0];im=LO[int(min(len(LO)-1,i))];k=ss(t,a,c['loop']);v,p=tun(im,t,lp(1.25,1.6,k),ty=lp(20,0,k),r=135);LB(v,t,a+.05,c['loop']-.05,'OUT THROUGH THE','SAME CAMERA',None,BLU);LB(v,t,c['loop'],c['story']-.03,'SMALL LOOP','OF WIRE',None,BLU)
    elif t<c['size']:
        v,p=pages(t);LB(v,t,c['story']+.04,c['size']-.03,'THE STORY STOPS','ON PAGE 1',None,GRN)
    elif t<c['fine']:
        v=tiles(t);LB(v,t,c['size']+.05,c['fine']-.03,'SIZE AND NUMBER','DECIDE NEXT CHECK',None,GRN)
    elif t<c['l2']:
        k=ss(t,c['fine'],c['l2']);v,p=view(her(t,'F',(0,0),.5 if t<c['good'] else 1.,0,8),150,206,lp(1.22,1.12,k));LB(v,t,c['fine']+.04,c['good']-.02,'FEELING FINE?','',None,GRN);LB(v,t,c['good'],c['l2']-.03,'GOOD','',None,GRN)
    elif t<c['uae']:
        k=ss(t,c['l2'],c['uae']);x=lp(40,220,k);im=lamp(HK[-1],lp(30,PB[0],k),lp(120,PB[1],k),80,140,.08);v,p=view(im,PB[0]-38,PB[1],1.4);LB(v,t,c['l2']+.04,c['uae']-.03,"THAT'S WHEN",'TO LOOK',None,AMB)
    elif t<c['forty']+.85:
        k=t-c['uae'];im=her(t,'B',(.1,.15),.9,-30,128);v,p=view(im,150,262,1.12);forty(v,t);LB(v,t,c['uae']+.05,c['forty']+.83,'FEELING FINE?','CHECK FROM 40',None,GRN)
    else:
        a=c['forty']+.85;u=cl((t-a)/(DUR-a));e=1-(1-u)**1.8;im=AW[int(min(len(AW)-1,e*len(AW)))];v,p=view(lamp(im,150+90*math.sin(u*2.6),250-60*u,lp(110,70,u),lp(150,110,u),lp(.14,.05,u)),150,250,1.12)
        if t>DUR-.10:v=mosaic(v,cl(1-(DUR-t)/.10)*.8)
    v=cuts(v,t,c,['shes','look','renew','cells','most','this','bump','every','big','day','ten','mostp','feel','nob','out','story','size','fine','l2','uae',c['forty']+.85]);return v
if __name__=='__main__':main('typingerror',frame,DUR,sys.argv)
