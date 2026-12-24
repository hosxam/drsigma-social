"""The cold baby: a quiet three day old girl. No fever, no crying, and that is the alarm."""
import sys;sys.path[:0]=['/home/claude/px/vid/coldbaby','/home/claude/px']
from kit import *
import kit
A_='/home/claude/px/vid/coldbaby/a/'
_l=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
BB=_l('baby');LG=_l('legs');MC=_l('mic');PR=_l('prop');NU=_l('nur');DO=_l('door');HM_=_l('home')['im'];WK=_l('walk')
C,DUR=cues('coldbaby',dict(quiet=('so quiet',0,-.10),nof=('no fever',0,-.06),noc=('no crying',0,-.06),why=('so why',0,-.10),yes=('yesterday',0,-.10),hung=('up hungry',0,-.10),tod=('today',0,-.08),suck=('hardly',0,-.06),arms=('her arms',0,-.10),cool=('and her skin',0,-.08),go=('go inside',0,-.10),bact=('bacteria',0,-.06),old=('an older',0,-.10),scr=('and scream',0,-.04),but=('but a',0,-.10),brand=('brand new',0,-.06),inst=('so instead',0,-.10),fade=('she fades',0,-.06),warm=('her warmth',0,-.10),sug=('her sugar',0,-.06),bre=('and her breathing',0,-.06),paus=('pause',0,-.04),some=('someone',0,-.10),relx=('and relaxes',0,-.04),dont=('dont',0,-.06),few=('in newborn',0,.40),ten=('fewer',0,-.04),bel=('below',0,-.08),abv=('just like',0,-.06),all=('so do it',0,-.10),w2=('warm her',0,-.06),chk=('check her',0,-.06),fix=('fix it',0,-.06),cul=('take a blood',0,-.10),anti=('then give',0,-.06),wait=('dont wait',0,-.10),if_=('if shes',0,-.10),let=('dont let',0,-.06),good=('shes just',0,-.08),take=('take her',0,-.10),cry=('a newborn who',0,-.10),lis=('listen',0,-.12),who=('who doesnt',0,-.05)),tail=1.15)
c=C;LOOP=DUR-.36
RD=(224,52,74);GN=(24,160,120);GD=(236,160,30);BL=(60,130,230);PUR=(150,80,190)
u8=lambda a:np.clip(a,0,255).astype(np.uint8)
XF=X_.astype(np.float32);YF=Y_.astype(np.float32);BMK=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];RN=np.random.default_rng(11).random((200,6))
def pin(im,a,ax,ay,x,y,sc=1.,rot=0.,fl=False,sh=0,al=None):
    """paste rgba with its own point (ax,ay) at x,y"""
    if fl:a=a[:,::-1];ax=a.shape[1]-1-ax
    M_=cv2.getRotationMatrix2D((ax,ay),rot,sc);M_[0,2]+=x-ax;M_[1,2]+=y-ay;q=cv2.warpAffine(a,M_,(im.shape[1],im.shape[0]),flags=0);m=q[...,3]>0
    if sh:s=np.roll(np.roll(m,sh,0),sh//2,1);im[s]=(im[s]*.62).astype(np.uint8)
    if al is not None and al<1:m&=BMK<al
    im[m]=q[...,:3][m]
def sp(im,a,x,y,al=None):
    h,w=a.shape[:2];x0=int(round(x-w/2));y0=int(round(y-h/2));X0,Y0=max(0,x0),max(0,y0);X1,Y1=min(W,x0+w),min(H,y0+h)
    if X1<=X0 or Y1<=Y0:return
    q=a[Y0-y0:Y1-y0,X0-x0:X1-x0];m=q[...,3]>0
    if al is not None and al<1:m&=BMK[Y0:Y1,X0:X1]<al
    im[Y0:Y1,X0:X1][m]=q[...,:3][m]
def tintk(im,col,k,mask=None):
    m=BMK<k if mask is None else mask&(BMK<k);im[m]=u8(im[m]*.62+np.array(col)*.38)
# ------------------------------------------------ nursery
LITN,DIMN=NU['lit'].astype(np.float32),NU['dim'].astype(np.float32);SKY=NU['sky']
_s=ramp(np.clip(.15+.0035*YF+.05*noise(H,W,14,3),0,.99),hx('0a1238 141e54 243278 3c4a9c 5c68b8'),.9).astype(np.float32)
for i in range(14):_s[int(8+RN[i,0]*120),int(20+RN[i,1]*125)]=(230,236,255)
_m=np.hypot(XF-112,YF-52)<13;_s[_m]=(250,240,206);_s[_m&(np.hypot(XF-117,YF-49)<11)]=(20,30,84)
LITN[SKY]=_s[SKY];DIMN[SKY]=_s[SKY]*.9
SH0=np.exp(-(((XF-150)/125)**2+((YF-252)/9)**2)*1.2)
TF=np.array(NU['tub']).round().astype(np.int32);TB=np.array(NU['tubb']).round().astype(np.int32);MX,MY=NU['mat']
TFM=np.zeros((H,W),np.uint8);cv2.fillPoly(TFM,[TF],1);TFM=TFM>0
def bg_n(k):return u8(DIMN*(1-k)+LITN*k)
def dimit(a,k):return a if k>=1 else np.dstack([u8(a[...,:3]*(np.array([.30,.32,.60])*(1-k)+k)),a[...,3]])
SIDE={}
def rg(d):return np.dstack([d['im'],(d['m']*255).astype(np.uint8)])
for n in list(BB):BB[n]['a']=rg(BB[n])
for k in(0,1,2,3):LG['r%d'%k]=[rg(d) for d in LG[k]];LG['t%d'%k]=rg(LG['s%d'%k])
RUN=[(0,-60,42,.00,1,False),(1,372,262,.05,1.02,True),(2,-150,112,.22,1.,False),(3,440,196,.28,.98,True)]   # who, from x, to x, start, scale, faces left
def staff(im,t,k,run=True,out=0.):
    for w,x0,x1,d,sc,fl in(RUN[2],RUN[3],RUN[0],RUN[1]):
        q=cl((t-d)/.95);x=lp(x0,x1,1-(1-q)**1.6);a=LG['t%d'%w] if q>=1 else LG['r%d'%w][int((t*2.9+w*.27)*10)%10];y=196+(3 if w<2 else -3)+(0 if q>=1 else 2*abs(math.sin(t*18+w)));pin(im,dimit(a,k*.94),210,240,x,y,1.16*sc,0,fl)
CAB=NU['cab'];CAB=cv2.dilate(CAB.astype(np.uint8),np.ones((3,3)))>0
def cot(im,t,k,key,al=1.):
    bb_=bg_n(k);im[CAB]=bb_[CAB]
    cv2.polylines(im,[TB],True,tuple(int(q) for q in np.array([150,190,214])*(.35+.65*k)),1)
    s=BMK<SH0*.7;im[s]=(im[s]*.55).astype(np.uint8);b=BB[key];pin(im,dimit(b['a'],k),150,100,MX+2,MY-27,.80)
    f=TFM&(BMK<.16);im[f]=u8(im[f]*.6+np.array([190,226,240])*.4*(.4+.6*k));g=TFM&(np.abs((XF+YF*.6-250-3*math.sin(t))%400-20)<9)&(BMK<.34);im[g]=u8(im[g]*.5+np.array([230,248,255])*.5*(.35+.65*k))
    cv2.polylines(im,[TF],True,(24,26,58),3);cv2.polylines(im,[TF],True,tuple(int(q) for q in np.array([214,240,250])*(.4+.6*k)),1);cv2.line(im,tuple(TF[3]),tuple(TF[2]),tuple(int(q) for q in np.array([250,255,255])*(.4+.6*k)),2)
def dust(im,t,n=22,col=(255,240,214)):
    for i in range(n):x=int((RN[i,0]*W+t*6*(1+RN[i,1]))%W);y=int((RN[i,2]*H-t*7+5*math.sin(t+i))%H);im[y,x:x+1+(i%4==0)]=col
def br6(t,per=2.6):return int(((t/per)%1)*6)
def hook(t):
    if t>=c['why']:return feet(t)
    k=ss(t,.18,.62);im=bg_n(k);staff(im,t+.12,k);cot(im,t,k,'side%d'%br6(t));dust(im,t)
    v,p=view(im,*keys(t,[(0,(150,268,1.12)),(1.1,(150,262,1.14)),(c['quiet']+.35,(120,228,1.62)),(c['nof'],(114,224,1.72)),(c['noc'],(110,222,1.95)),(c['why'],(108,222,2.10))]))
    LB(v,t,.05,c['quiet']-.03,'3 DAYS OLD','',None,GD);LB(v,t,c['quiet'],c['nof']-.03,'AND SO QUIET','',None,GD);LB(v,t,c['nof'],c['noc']-.03,'NO FEVER','',None,BL);LB(v,t,c['noc'],c['why']-.03,'NO CRYING','',None,BL);return v
_z=cv2.resize(NU['lit'][300:470,60:240],None,fx=1.72,fy=1.72,interpolation=0);_f=np.zeros((H,W,3),np.uint8)
_f[:]=NU['lit'][495:496].repeat(H,0);_f[0:H]=cv2.resize(NU['lit'][286:520,66:201],(W,H),interpolation=0)
def feet(t):
    a=c['why'];q=t-a;im=_f.copy()
    for j,(w,x0,vx,sc,y) in enumerate(((2,-20,330,1.12,176),(1,-190,345,1.2,188),(3,-370,360,1.28,200),(0,-560,380,1.38,214))):
        x=x0+vx*(q*1.22+.12);
        if -230<x<530:
            g=LG['r%d'%w][int((t*3.1+w*.3)*10)%10];s=(np.hypot((XF-x)/80,(YF-y-218)/9)<1)&(BMK<.6);im[s]=(im[s]*.6).astype(np.uint8);pin(im,g,210,430,x,y+216,sc)
            for i in range(5):yy=int(y+60+RN[i+j*7,0]*150);xx=int(x-100-RN[i+j*7,1]*60);cv2.line(im,(xx-26,yy),(xx,yy),(255,236,220),1)
    dx,dy=shake((q*3.1)%.33,2.2);v,p=view(im,150+dx,276+dy,1.14);LB(v,t,a+.03,c['yes']-.03,'SO WHY IS','EVERYONE RUNNING?',None,RD,40);return v
# ------------------------------------------------ cot from above
def sheetbg(warm):
    n=noise(H,W,26,4)+.5*noise(H,W,9,5);P=hx('5a2a2c 8a4a3c b87450 dca070 f2c898 fce6c4 fff6e4') if warm else hx('1c2048 323a6c 505a94 7482b8 9caed6 c6d4ee ecf4fe')
    v=.60+.05*n+.03*np.sin((XF+YF*.4)/9+n*2)+.10*(1-np.hypot((XF-120)/260,(YF-200)/360));st=((XF.astype(int)//30+YF.astype(int)//30)%2==0)&(np.hypot(XF%30-15,YF%30-15)<4.2);d=np.hypot(XF%30-12.4,YF%30-14)<3.6;v=v+.13*(st&~d)
    im=ramp(np.clip(v,0,.99),P,.9);e=np.maximum(np.abs(XF-150)-118,np.abs(YF-262)-226)+0;r=np.hypot(np.maximum(np.abs(XF-150)-96,0),np.maximum(np.abs(YF-262)-204,0))
    k=r>22;im[k]=u8(im[k]*.55);k=(r>24)&(r<33);im[k]=u8(ramp(np.clip(.7-.01*(XF-150)*.4-.0006*(YF-260),0,.99),hx('4a6a88 7ca2bc aed0e0 dcf0f8 ffffff'),.9)[k]);k=((r>22.8)&(r<24.2))|((r>32.6)&(r<34));im[k]=(26,30,66);k=r>=34;im[k]=ramp(np.clip(.36+.05*n,0,.99),hx('2a1640 40245c 5a3a7a 785698') if not warm else hx('3a1430 5a2442 7c3a54 a0566a'),.9)[k];return im
SW,SCO=sheetbg(True),sheetbg(False)
def lay(im,key,x=150,y=260,sc=1.,al=None,sh=8):pin(im,BB[key]['a'],150,260,x,y,sc,0,False,sh,al)
def rings(v,x,y,q,mx=130,n=3,d=.8,col=(255,226,120)):
    for i in range(n):
        z=q-i*.13
        if 0<z<d:
            k=z/d;r=14+mx*k**.8;L=[np.array([(x+math.cos(a)*r*(1+.05*math.sin(a*12+z*22)),y+math.sin(a)*r*(1+.05*math.sin(a*12+z*22))) for a in np.linspace(0,6.283,60)]).round().astype(np.int32)];cv2.polylines(v,L,True,(60,16,40),4 if k<.7 else 3);cv2.polylines(v,L,True,col if i%2==0 else (255,250,230),2 if k<.7 else 1)
def bottlefeed(im,x,y,rot,bub):
    a=MC['feed'][int((bub%1)*8)] if bub>=0 else MC['feed'][8];pin(im,a,85,250,x,y,.72,rot,False,6);r=math.radians(-rot);px,py=x+math.sin(r)*104,y-math.cos(r)*104;pin(im,PR['pin'],82,72,px+8,py+4,.84,-8,False,5)
def comp(t):
    y_,h_,d_,s_,a_,k_,e=[c[k] for k in('yes','hung','tod','suck','arms','cool','go')]
    if t<h_:
        im=SW.copy();lay(im,'yest%d'%(int((t-y_)*7)%8));dust(im,t);v,p=view(im,*keys(t,[(y_,(150,220,1.55)),(h_,(150,246,1.16))]));LB(v,t,y_+.02,h_-.03,'YESTERDAY','',None,GD);return v
    if t<d_:
        im=SW.copy();i=int((t-h_)*11)%4;lay(im,'suck%d'%i);x,y=BB['suck0']['mouth'];bottlefeed(im,x+2,y+3,-58+1.5*math.sin(t*22),(t*2.2)%1);dust(im,t);v,p=view(im,*keys(t,[(h_,(160,262,1.18)),(d_,(165,262,1.26))]));LB(v,t,h_,d_-.03,'SHE WAS HUNGRY','',None,GD);return v
    if t<a_:
        im=SCO.copy();i=(0,0,1,1,2,3,3,0)[int((t-d_)*3.2)%8];lay(im,'weak%d'%i);x,y=BB['weak0']['mouth'];dr=ss(t,s_+.1,a_);bottlefeed(im,x+2+4*dr,y+3-5*dr,-58-8*dr,-1);
        if t>s_+.25:
            z=((t-s_-.25)*.9)%1;yy=y+10+34*z;cv2.circle(im,(int(x-7),int(yy)),3,(60,60,110),-1);cv2.circle(im,(int(x-7),int(yy)),2,(250,250,255),-1)
        dust(im,t,22,(220,230,255));v,p=view(im,*keys(t,[(d_,(160,262,1.18)),(a_,(158,258,1.30))]));LB(v,t,d_,a_-.03,'TODAY','SHE HARDLY SUCKS',None,BL);return v
    im=SCO.copy();q=ss(t,a_+.18,a_+.72);i=int(round(q*7));lay(im,'fall%d'%i if t<a_+.85 else 'quiet%d'%br6(t));dust(im,t,22,(220,230,255))
    if t>k_:
        d=np.hypot((XF-150)/90,(YF-255)/170);kk=ss(t,k_,k_+.7);m=BB['quiet0']['m']&(BMK<np.clip(d*1.1-.25,0,.8)*kk);im[m]=u8(im[m]*.62+np.array([90,150,250])*.38)
        for i in range(10):z=((t-k_)*.8+RN[i,3])%1;x=70+RN[i,4]*170;y=130+RN[i,5]*260-24*z;snow(im,x,y,2+i%2)
    v,p=view(im,*keys(t,[(a_,(158,240,1.16)),(a_+.8,(176,250,1.34)),(k_,(172,236,1.34)),(e-.25,(158,196,1.6)),(e,(210,300,3.2))]));LB(v,t,a_,k_-.03,'HER ARMS','HANG LOOSE',None,BL);LB(v,t,k_,e-.03,'HER SKIN IS COOL','',None,BL);return v
def snow(im,x,y,r,col=(214,240,255)):
    x,y=int(x),int(y);cv2.line(im,(x-r,y),(x+r,y),col,1);cv2.line(im,(x,y-r),(x,y+r),col,1);im[y-r+1:y-r+2,x-r+1:x-r+2]=col;im[y+r-1:y+r,x+r-1:x+r]=col
# ------------------------------------------------ inside a small vessel
def vbg(warm):
    n=noise(H,W,20,8);n2=noise(H,W,5,9);P=hx('1a0826 3a0e3c 641a4e 8c2c58 b04a62') if not warm else hx('2a0612 5a0e1c 922018 c4441c ee7c2c');cy=260;u=np.abs(YF-cy)/150
    return ramp(np.clip(.62-.42*u**2+.06*n+.02*n2+.05*np.sin(XF/38+n*2),0,.99),P,.9)
VP=hx('30082c 5c1440 8e2852 bc4868 de7480 f4a69c fcd4c0');VN=hx('240a3a 44185c 6c2e86 9452aa bc84cc e2bce6')
def wall(im,t,sh=0.):
    """two walls of flat lining cells with lens-shaped nuclei"""
    for s in(-1,1):
        yb=260+s*(150+3*np.sin(XF/44+s+t*1.3));d=(YF-yb)*s;k=d>-8*np.abs(np.cos((XF+s*20)/82*math.pi))-1;v=.50+.012*np.minimum(d,30)*-1+.16*np.exp(-((d-3)/5)**2)+(.10 if s<0 else -.08)+.05*NZ;v=np.where(d>26,.30+.06*NZ+.05*np.sin(YF/3.2+3*NZ),v);im[k]=ramp(np.clip(v,0,.99),VP,.9)[k]
        e=k&(d<-8*np.abs(np.cos((XF+s*20)/82*math.pi))+1.5);im[e]=(30,6,24);e=k&(np.abs(((XF+s*20)/82+.5)%1-.5)<.010)&(d<26);im[e]=(60,12,40)
        ex=np.hypot((((XF+s*20)/82)%1-.5)*82/20,(d-8)/6);m=ex<1;im[m]=ramp(np.clip(.78-.35*ex-.01*d+.05*NZ,0,.99),VN,.9)[m];m=(ex>=1)&(ex<1.18);im[m]=(40,8,44)
NZ=noise(H,W,7,21);VB,VW_=vbg(False),vbg(True)
def rbcs(im,t,n=26,spd=60,back=True):
    for i in range(n):
        r=RN[i];z=i%3;s=(7,10,14)[z];x=(r[0]*380+t*spd*(.6+.25*z+.2*r[1]))%380-40;y=260+(r[2]-.5)*235+5*math.sin(t*1.4+i);sp(im,MC['r'][s][int(t*3*(.5+r[3])+i)%8],x,y)
# doubling family
def family():
    r=np.random.default_rng(6);G=[[(150.,262.,.3)]]
    for g in range(5):
        L=[]
        for x,y,a in G[-1]:
            for s in(-1,1):d=(15,34,32,26,20)[g];b=a+(0 if g==0 else r.uniform(-.9,.9));L.append([x+s*math.cos(a)*d,y+s*math.sin(a)*d,b+r.uniform(-.5,.5)])
        P=np.array(L)
        for _ in range(120):
            D=P[:,None,:2]-P[None,:,:2];d=np.hypot(D[...,0]*.85,D[...,1]*1.25)+np.eye(len(P))*99;f=np.clip(33-d,0,33)[...,None]*D/d[...,None]*.12;P[:,:2]+=f.sum(1);P[:,0]=np.clip(P[:,0],36,264);P[:,1]=np.clip(P[:,1],142,378)
        G.append([tuple(q) for q in P])
    return G
FAM=family();ROT={}
def rod(im,q,ph,ang,x,y,big=False,al=None):
    i=int(round(cl(q)*8));k=(big,i,int(ph)%4,int(round(math.degrees(ang)/15))%12)
    if k not in ROT:
        a=MC['B' if big else 'b'][i][k[2]];n=max(a.shape[:2])+2;b=np.zeros((n,n,4),np.uint8);b[(n-a.shape[0])//2:(n-a.shape[0])//2+a.shape[0],(n-a.shape[1])//2:(n-a.shape[1])//2+a.shape[1]]=a;ROT[k]=cv2.warpAffine(b,cv2.getRotationMatrix2D((n/2,n/2),-k[3]*15,1),(n,n),flags=0)
    sp(im,ROT[k],x,y,al)
def bugs(im,t,g,al=None,big=False,keep=1.):
    """g = generation clock 0..5"""
    i=min(int(g),4);f=cl(g-i);n=len(FAM[i])
    if g>=5:i=5;f=0;n=32
    for j in range(n):
        x,y,a=FAM[i][j];jx=1.6*math.sin(t*2.2+j*1.7);jy=1.6*math.cos(t*1.9+j)
        if (j*7%32)/32>=keep:continue
        if f<.62 or i==5:rod(im,f/.62 if i<5 else .15+.12*math.sin(t*3+j),t*7+j,a,x+jx,y+jy,big,al)
        else:
            u=ss(f,.62,1.)
            for s in(0,1):X2,Y2,a2=FAM[i+1][2*j+s];x0=x+(s*2-1)*math.cos(a)*9;y0=y+(s*2-1)*math.sin(a)*9;rod(im,0,t*7+j+s,lp(a,a2,u),lp(x0,X2,u)+jx,lp(y0,Y2,u)+jy,big,al)
def blood(t):
    a=c['go'];b=c['bact'];e=c['old'];im=VB.copy();rbcs(im,t,24);g=lp(0,.9,ss(t,a+.3,b)) if t<b else .9+4.1*cl((t-b)/(e-b-.15));bugs(im,t,min(5,g));wall(im,t);tintk(im,(120,190,60),.16*cl(g/5))
    v,p=view(im,*keys(t,[(a,(150,262,3.6)),(a+.55,(150,262,2.1)),(b,(150,262,1.9)),(b+.9,(150,260,1.2)),(e,(150,258,1.12))]));LB(v,t,a+.05,b-.03,'INSIDE HER BLOOD','',None,RD);LB(v,t,b,e-.03,'BACTERIA','ARE MULTIPLYING',None,GN);return v
GP=[(52,372),(112,430),(176,382),(238,424),(278,362),(24,440),(146,350),(214,470)]
def split(im,top,yb):
    k=YF<yb+4*np.sin(XF/30);im[k]=top[k];e=np.abs(YF-yb-4*np.sin(XF/30))<2.4;im[e]=(20,8,24);e=np.abs(YF-yb-4*np.sin(XF/30))<.9;im[e]=(255,240,214)
def hotbg(t):
    d=np.hypot(XF-150,(YF-170)*.9);v=.80-.0030*d+.05*np.sin(d/9-t*9)+.04*NZ;return ramp(np.clip(v,0,.99),hx('5a0c14 942018 cc4418 f07c20 fcb440 fee28c'),.9)
def coldbg(t):
    d=np.hypot(XF-150,(YF-170)*.9);v=.62-.0026*d+.04*NZ+.02*np.sin(YF/14+t*.6);return ramp(np.clip(v,0,.99),hx('0c1030 1a2250 2e3a78 4a5ca0 7288c4 a4b8e2'),.9)
def low(im,t,warm):
    """the vessel strip under the face"""
    b=(VW_ if warm else VB);im[270:]=np.roll(b,130,0)[270:];
    for i in range(14):r=RN[i+30];s=(7,10)[i%2];sp(im,MC['r'][s][int(t*3+i)%8],(r[0]*380+t*50*(.6+r[1]))%380-40,320+r[2]*170)
def kid(t):
    a=c['old'];s=c['scr'];e=c['but'];q=t-a;im=np.zeros((H,W,3),np.uint8);low(im,t,True)
    for i in range(12):                      # bacteria being eaten one after another
        x=20+RN[i+60,0]*262;y=338+RN[i+60,1]*130;al=1-ss(t,a+.5+i*.13,a+.75+i*.13)
        if al>.05:rod(im,.3,t*7+i,RN[i,2]*3,x+2*math.sin(t*3+i),y,False,al)
    for i,(x,y) in enumerate(GP):
        u=ss(t,a+.05+.05*i,a+.55+.05*i);sp(im,MC['g'][27 if i%3 else 18][int(t*9+i*3)%8],lp(x+(160 if x>150 else -160),x,u)+5*math.sin(t*3.2+i*2),y+5*math.cos(t*2.7+i)-6)
    top=hotbg(t);j=ss(t,s-.10,s+.18);f=int(round(lp(0,4,j)))
    if t>s+.18:f=3+int(t*9)%2
    pin(top,PR['kid'][f],150,250,150+(1.5*math.sin(t*46) if t>s else 0),246,.80,0,False,0);rings(top,150,258,t-s-.02,170,3,.7,(255,244,180));k=BMK<.20+.12*math.sin(t*5);top[k&(YF>60)]=u8(top[k&(YF>60)]*.9+np.array([255,90,30])*.10)
    for i in range(16):z=(t*.8+RN[i,0])%1;x=10+RN[i,1]*280+5*math.sin(z*9+i);y=300-270*z;cv2.line(top,(int(x),int(y)),(int(x+3*math.sin(z*12+i)),int(y-9)),(255,226,130),2)
    split(im,top,306);v,p=view(im,*keys(t,[(a,(150,250,1.40)),(a+.4,(150,258,1.13)),(e,(150,254,1.17))]));LB(v,t,a+.02,s-.03,'AN OLDER CHILD','TURNS UP THE HEAT',None,GD);LB(v,t,s,e-.03,'AND SCREAMS','',None,RD);return v
def newg(t):
    a=c['but'];i_=c['inst'];f_=c['fade'];e=c['warm']
    if t<i_:
        im=VB.copy();rbcs(im,t,18,45);bugs(im,t,5);im=u8(im*.92)
        for i,(x,y) in enumerate(((78,220),(206,196),(142,300),(232,322))):
            u=ss(t,a+.1+.12*i,a+.6+.12*i);xx,yy=x+4*math.sin(t*1.6+i*2),lp(120,y,u)+3*math.sin(t*2+i);k=np.hypot(XF-xx,YF-yy)<27;im[k&(BMK<.5)]=u8(im[k&(BMK<.5)]*.5+np.array([190,220,250])*.3);sp(im,cv2.resize(MC['n'][int(t*5+i)%8],None,fx=1.25,fy=1.25,interpolation=0),xx,yy)
        wall(im,t);tintk(im,(120,190,60),.14);v,p=view(im,*keys(t,[(a,(150,262,1.14)),(c['brand'],(148,262,1.22)),(i_,(142,290,1.6))]));LB(v,t,a+.02,c['brand']-.03,"A NEWBORN'S",'DEFENCES',None,BL);LB(v,t,c['brand'],i_-.03,'ARE BRAND NEW','',None,BL);return v
    im=np.zeros((H,W,3),np.uint8);low(im,t,False)
    for i in range(24):rod(im,.2,t*7+i,RN[i,2]*3,16+RN[i+60,0]*268+2*math.sin(t*2+i),334+RN[i+60,1]*140)
    for i,(x,y) in enumerate(((80,372),(214,392))):sp(im,MC['n'][int(t*5+i)%8],x+3*math.sin(t+i),y)
    top=coldbg(t);pin(top,BB['weak%d'%(int(t*1.6)%2)]['a'],150,250,150,214,.92)
    for i in range(14):z=(t*.22+RN[i,0])%1;snow(top,10+RN[i,1]*280,20+280*z,2+i%2)
    split(im,top,306);k=ss(t,f_,e-.02)
    if k>0:g=(im@np.array([.3,.59,.11]))[...,None];im=u8(im*(1-.6*k)+g*np.array([.70,.78,1.08])*.6*k);im=u8(im*(1-.26*k))
    v,p=view(im,*keys(t,[(i_,(150,250,1.13)),(f_,(150,250,1.17)),(e,(150,226,1.36))]));LB(v,t,i_+.02,f_-.03,'NOT HOT','NOT LOUD',None,BL);LB(v,t,f_,e-.03,'SHE FADES','',None,BL);return v
# ------------------------------------------------ three gauges
def hud(v,t,lv,t0=-9.,pul=None):
    y=int(lp(-90,27,ss(t,t0,t0+.2)));x,w,h=13,244,76
    if y<-80:return
    y0=max(0,y);v[max(0,y+3):y+h+3,x+3:x+w+3]=(8,6,20);v[max(0,y-2):y+h+2,x-2:x+w+2]=(14,12,36);v[y0:y+h,x:x+w]=(36,30,74);v[y0:max(0,y+2),x:x+w]=(160,150,220)
    for i,(n,l) in enumerate(zip(('WARMTH','SUGAR','BREATHING'),lv)):
        yy=y+14+i*24;
        if yy<8:continue
        col=((255,150,60),(255,212,80),(120,220,255))[i];lowc=(255,86,106);cc=lowc if l<.34 else col;txt(v,(x+8,yy),n,VT(32),(244,240,255),'lm');X0=x+134;v[yy-7:yy+7,X0-2:X0+102]=(12,10,30);n_=int(round(10*l))
        for j in range(10):
            b=cc if j<n_ else (62,54,104);v[yy-5:yy+5,X0+j*10:X0+j*10+8]=b
            if j<n_:v[yy-5:yy-3,X0+j*10:X0+j*10+8]=u8(np.array(b)*.6+100)
        if pul==i:cv2.rectangle(v,(x+3,yy-11),(x+w-4,yy+11),(255,240,190),1)
def win(im,x,y,r,src,ox=0,oy=0):
    q=np.hypot(XF-x,YF-y);k=q<r;im[k]=np.roll(np.roll(src,int(y-260+oy),0),int(x-150+ox),1)[k];k=(q>=r)&(q<r+3);im[k]=(240,232,255);k=(q>=r+3)&(q<r+5);im[k]=(30,20,60)
def gauges(t):
    a,s,b,p_,e=[c[k] for k in('warm','sug','bre','paus','some')];lv=[lp(.9,.2,ss(t,a+.15,a+.95)),lp(.9,.2,ss(t,s+.1,s+1.05)),lp(.9,.2,ss(t,b+.5,p_+.2))]
    im=SCO.copy();stop=t>p_-.05;lay(im,'quiet%d'%(br6(t,1.7) if not stop else 0),150,300);kk=ss(t,a+.1,a+.9);d=np.hypot((XF-150)/95,(YF-295)/180);m=np.roll(BB['quiet0']['m'],40,0)&(BMK<np.clip(d*1.25-.30*(1-kk),0,.72)*kk);im[m]=u8(im[m]*.62+np.array([90,150,250])*.38)
    if t<s:
        for i in range(16):z=((t-a)*.9+RN[i,0])%1;x=70+RN[i,1]*160;y=lp(300,120,z)+RN[i,2]*50;cv2.line(im,(int(x),int(y)),(int(x+3*math.sin(z*10+i)),int(y-7)),(255,170,80) if z<.7 else (255,214,150),2)
    dust(im,t,16,(220,230,255))
    if s<=t<b+.15:
        src=VB.copy();rbcs(src,t,18,50);n=int(round(lp(26,2,ss(t,s+.15,s+1.1))))
        for i in range(26):
            r=RN[i+90];z=0 if i<n else 1
            if z:continue
            sp(src,MC['c'][9 if i%2 else 6][int(t*6+i)%8],90+r[0]*120+4*math.sin(t*2+i),205+r[1]*110)
        r_=int(lp(6,64,ss(t,s,s+.22))*(1-ss(t,b,b+.14)))
        if r_>4:win(im,150,312,r_,src)
    v,p=view(im,*keys(t,[(a,(150,250,1.30)),(a+.5,(150,238,1.14)),(s,(150,242,1.14)),(s+.4,(150,262,1.26)),(b,(150,240,1.16)),(e,(150,226,1.30))]))
    if t>b:                                     # one breath line across the bed
        x0,x1,yy=24,246,330;v[yy-22:yy+22,x0-6:x1+6]=u8(v[yy-22:yy+22,x0-6:x1+6]*.25+np.array([14,12,40])*.75);cv2.rectangle(v,(x0-6,yy-22),(x1+5,yy+21),(160,150,220),1)
        P=[];hd=x0+(x1-x0)*cl((t-b)/(e-b))
        for x in range(x0,int(hd)):u=(x-x0)/(x1-x0);A=16*(1-ss(u,.45,.72));P.append((x,int(yy+A*math.sin(u*34))))
        if len(P)>2:cv2.polylines(v,[np.array(P,np.int32)],False,(20,60,110),4);cv2.polylines(v,[np.array(P,np.int32)],False,(140,230,255),2);cv2.circle(v,P[-1],4,(255,255,255),-1)
    hud(v,t,lv,a,0 if t<s else 1 if t<b else 2);LB(v,t,a+.05,s-.03,'HER WARMTH GOES','',None,GD);LB(v,t,s,b-.03,'HER SUGAR','CAN GO TOO',None,GD);LB(v,t,b,e-.03,'HER BREATHING','MAY PAUSE',None,BL);return v
# ------------------------------------------------ the thermometer
def thermo(t):
    a,r,d,e=[c[k] for k in('some','relx','dont','few')];im=SCO.copy();lay(im,'quiet%d'%br6(t),150,350,1.);im=u8(im*.84);k=ss(t,a,a+.32);dn=ss(t,r+.05,r+.55);x=lp(430,196,k)+lp(0,300,dn);y=118+lp(0,40,dn)+2*math.sin(t*2.4);sc=1.0
    pin(im,PR['th'],135,45,x-46,y,1.0,0,False,9);
    if t>a+.35:txt(im,(int(x-46+.45*46),int(y-0)),'35.8',VT(32),(20,44,34),'mm')
    else:txt(im,(int(x-46+.45*46),int(y)),'--.-',VT(32),(20,44,34),'mm')
    pin(im,PR['pin'],76,62,x+38,y-2,1.02,0,False,6);v,p=view(im,*keys(t,[(a,(150,250,1.13)),(a+.6,(152,226,1.20)),(r,(152,226,1.22)),(r+.5,(150,256,1.14)),(d,(150,262,1.18)),(e,(150,262,1.2))]));LB(v,t,a+.03,r-.03,'SOMEONE CHECKS','THE THERMOMETER',None,BL)
    if t>r+.08:
        q=card(v,t-r-.08,'NO FEVER,','NO INFECTION',52)
        if t>d:cross(v,t-d-.02,*q)
    return v
MI2=cv2.resize(BB['mini0']['a'],None,fx=.88,fy=.88,interpolation=0)
def ten(t):
    a,b,e=c['few'],c['ten'],c['bel'];im=bgd('140c2c 221644 342260 4c347e',5,(150,200,160)).astype(np.uint8);mi=BB['mini0']['a'];n=0
    for r in range(5):
        for q in range(2):
            i=r*2+q;x=91+118*q;y=64+58*r;u=ss(t,a+.035*i,a+.2+.035*i);x=lp(x+(200 if q else -200),x,u);X0,X1,Y0,Y1=int(x-56),int(x+56),y-25,y+25
            if X1<4 or X0>296:continue
            hot=i==5;cv2.rectangle(im,(X0+3,Y0+4),(X1+3,Y1+4),(10,6,24),-1);cv2.rectangle(im,(X0,Y0),(X1,Y1),(20,16,44),-1);s=(slice(Y0+2,Y1-1),slice(max(0,X0+2),min(W,max(0,X1-1))));im[s]=SCO[200:200+Y1-Y0-3,60:60+s[1].stop-s[1].start]
            g=ss(t,b+.35,b+.75)
            if hot and g>0:                       # not even one whole cot in ten
                k=(BMK<.80*g)&(XF<X0+78)&(YF>Y0+1)&(YF<Y1-1)&(XF>X0+1);im[k]=u8(im[k]*.42+np.array([255,120,40])*.58)
            sp(im,MI2,x+1,y+1)
            if hot and g>0:
                k=(BMK<.42*g)&(XF<X0+78)&(YF>Y0+1)&(YF<Y1-1)&(XF>X0+1);im[k]=u8(im[k]*.6+np.array([255,110,40])*.4);cv2.rectangle(im,(X0-2,Y0-2),(X1+2,Y1+2),(255,190,80),2)
            cv2.rectangle(im,(X0,Y0),(X1,Y1),(196,216,240),1);z=math.sin(t*2+i);im[Y0+4:Y0+5,max(0,int(X0+20+14*z)):max(0,int(X0+40+14*z))]=(255,255,255)
    v,p=view(im,*keys(t,[(a,(150,222,1.11)),(b+.3,(150,228,1.12)),(e,(150,228,1.16))]));LB(v,t,a+.05,b-.03,'NEWBORN SEPSIS','',None,RD);LB(v,t,b,e-.03,'FEWER THAN 1 IN 10','HAS A FEVER',None,GD);return v
def scale(t):
    a,b,e=c['bel'],c['abv'],c['all'];im=bgd('140c2c 221644 342260 4c347e',5,(150,200,160)).astype(np.uint8);wy=lambda T:316-(T-34.5)/5*236;T=lp(37,35.4,ss(t,a+.1,a+.65)) if t<b else lp(35.4,38.7,ss(t,b+.02,b+.42))
    x0,x1=128,168;lo=ss(t,a+.2,a+.7);hi=ss(t,b+.2,b+.5)
    for Y0,Y1,cc,k in((wy(36),326,(60,120,240),.30+.45*lo),(70,wy(38),(240,80,50),.10+.62*hi)):m=(YF>Y0)&(YF<Y1)&(XF>30)&(XF<270)&(BMK<k);im[m]=u8(im[m]*.35+np.array(cc)*.65)
    im[62:338,x0-6:x1+7]=(14,10,34);im[64:336,x0-4:x1+5]=(222,232,248);im[68:332,x0:x1+1]=(40,32,80);yl=int(wy(T));cc=(90,150,255) if T<36 else (255,96,60) if T>38 else (120,220,160);q=ramp(np.clip(.75-.016*(XF-x0)+.05*np.sin(YF/4-t*8),0,.99),np.array([np.array(cc)*f for f in(.45,.65,.85,1.)]+[np.minimum(255,np.array(cc)*.6+110)]),.9);im[yl:332,x0+3:x1-2]=q[yl:332,x0+3:x1-2];im[yl:yl+2,x0+3:x1-2]=255;im[72:328,x0+5:x0+8]=u8(im[72:328,x0+5:x0+8]*.5+120)
    for d in range(35,40):
        y=int(wy(d));L=20 if d in(36,38) else 9;im[y-1:y+1,x1+6:x1+6+L]=(240,240,255)
        if d in(36,38):im[y-1:y+1,30:x0-6]=(255,244,200);txt(im,(x1+34,y),str(d),VT(48),(255,240,170),'lm',(20,12,40))
    if lo>.3:pin(im,BB['mini0']['a'],60,32,76,int(wy(max(35.2,min(38.75,T))))-2,.82);
    v,p=view(im,*keys(t,[(a,(150,226,1.12)),(b,(150,240,1.16)),(e,(150,214,1.16))]))
    for k,y in((lo,wy(35.25)),(hi,wy(38.8))):
        if k>.6:x,yy=p(232,y);z=2*math.sin(t*9);cv2.circle(v,(x,yy),int(13+z),(20,8,30),-1);cv2.circle(v,(x,yy),int(11+z),(255,70,90),-1);txt(v,(x+1,yy),'!',VT(32),(255,255,255),'mm')
    LB(v,t,a+.02,b-.03,'BELOW 36','COUNTS',None,BL);LB(v,t,b,e-.03,'JUST LIKE','ABOVE 38',None,RD);return v
# ------------------------------------------------ all together
def treat(t):
    a,w,k_,f,e=[c[k] for k in('all','w2','chk','fix','cul')];on=ss(t,w-.05,w+.35);im=u8(SCO*(1-.0)*1.);im=u8(im*(1-on)+SW*on);lay(im,'hat%d'%br6(t),150,306,.94);y=lp(-70,72,ss(t,a+.05,a+.45));g=on*np.clip(1-np.abs(XF-150)/(60+.42*(YF-y)),0,1)*(YF>y+22)*.55;m=BMK<g;im[m]=u8(im[m]*.80+np.array([255,150,50])*.26)
    if on>.2:
        for i in range(14):z=(t*.7+RN[i,0])%1;x=60+RN[i,1]*180;yy=y+34+z*250;cv2.line(im,(int(x+3*math.sin(z*9+i)),int(yy)),(int(x+3*math.sin(z*9+i+1)),int(yy+8)),(255,196,90),2)
    pin(im,PR['l1' if on>.4 else 'l0'],150,55,150,y,1.0,0,False,5)
    lv=[lp(.2,.8,ss(t,w+.1,w+1.1)),lp(.2,.9,ss(t,f,f+.5)),.3]
    if t>k_-.02:
        src=VB.copy();rbcs(src,t,18,60);n=int(round(lp(2,30,ss(t,f-.05,f+.45))))
        for i in range(n):r=RN[i+90];u=ss(t,f-.05+i*.015,f+.18+i*.015) if i>1 else 1;sp(src,MC['c'][9 if i%2 else 6][int(t*6+i)%8],lp(60,88+r[0]*126,u)+3*math.sin(t*2+i),lp(180,202+r[1]*114,u))
        win(im,150,322,int(lp(6,62,ss(t,k_,k_+.2))),src)
    v,p=view(im,*keys(t,[(a,(150,260,1.13)),(w,(150,250,1.13)),(k_,(150,262,1.15)),(e,(150,272,1.22))]))
    if t>=k_:hud(v,t,lv,k_-.02,1)
    LB(v,t,a+.02,w-.03,'DO IT ALL','TOGETHER',None,GN);LB(v,t,w,k_-.03,'WARM HER','',None,GD);LB(v,t,k_,e-.03,'CHECK HER SUGAR','AND FIX IT',None,GD);return v
LBG=bgd('081a2c 0e2c40 164458 226274 3a8490',7,(110,190,130)).astype(np.uint8)
def lab(t):
    a,b,e=c['cul'],c['anti'],c['wait'];im=LBG.copy();dust(im,t,26,(170,230,236));f=ss(t,a+.18,b-.02);im[344:348]=(200,220,230);im[348:]=u8(LBG[348:]*.55);k=ss(t,a,a+.18)
    i=int(round(f*4));x=92;y=int(lp(330,236,k));pin(im,MC['bot'][i],60,115,x,y,1.08,0,False,7)
    if t<b+.2:                                  # blood drops through a line into the cap
        z=1-ss(t,b,b+.2);P=np.array([(x,y-112),(x,40),(x+30,-10)],np.int32);cv2.polylines(im,[P],False,(40,10,24),5);cv2.polylines(im,[P],False,(206,40,56),3);cv2.polylines(im,[P-[1,0]],False,(255,130,130),1)
    g=ss(t,b-.05,b+.3);bx=214;by=int(lp(-120,128,g))
    if g>0:
        pin(im,MC['bag'],65,95,bx,by,.98,0,False,6);cy=by+118;cv2.line(im,(bx,by+84),(bx,cy-30),(20,40,60),5);cv2.line(im,(bx,by+84),(bx,cy-30),(170,230,230),3);pin(im,MC['ch'],30,65,bx,cy+16,.95);cv2.line(im,(bx,cy+62),(bx,H),(20,40,60),6);cv2.line(im,(bx,cy+62),(bx,H),(120,226,220) if t>b+.45 else (150,170,190),3)
        if t>b+.40:
            for j in range(1):z=((t-b-.4)*3.2)%1;yy=int(cy-14+34*z*z);cv2.circle(im,(bx,yy),4,(14,60,72),-1);cv2.circle(im,(bx,yy),3,(180,255,244),-1)
            for j in range(6):yy=int(cy+70+((t*150+j*34)%200));im[yy:yy+8,bx-1:bx+2]=(236,255,250)
    v,p=view(im,*keys(t,[(a,(100,222,1.5)),(b-.1,(100,224,1.42)),(b+.3,(152,236,1.13)),(e,(156,232,1.17))]))
    if t>b-.1:
        X0,Y0=p(x+44,y+72);q=ss(t,b-.1,b+.12);r=int(15*q)
        if r>2:
            cv2.circle(v,(X0,Y0),r+2,(8,30,30),-1);cv2.circle(v,(X0,Y0),r,(30,180,130),-1)
            if r>12:cv2.polylines(v,[np.array([(X0-7,Y0),(X0-2,Y0+6),(X0+8,Y0-6)],np.int32)],False,(255,255,255),3)
    LB(v,t,a+.02,b-.03,'BLOOD CULTURE','FIRST',None,RD);LB(v,t,b,e-.03,'THEN THE','ANTIBIOTICS',None,GN);return v
def nowait(t):
    a,e=c['wait'],c['if_'];im=VB.copy();q=t-a;rbcs(im,t,22);keep=1-.92*ss(t,a+.05,e-.1);bugs(im,t,5,None,False,keep)
    for j in range(32):                         # rods burst where the drug lands
        th=1-(j*7%32)/32;tt=a+.05+(e-.15-a)*(.12+.76*th);z=(t-tt)/.28
        if 0<z<1:
            x,y,_=FAM[5][j]
            for i in range(7):an=i*.9+j;cv2.circle(im,(int(x+math.cos(an)*18*z),int(y+math.sin(an)*18*z)),2 if z<.5 else 1,(190,255,150),-1)
    for i in range(46):r=RN[i+100];x=(r[0]*340+t*150)%340-20;y=260+(r[1]-.5)*250;cv2.circle(im,(int(x),int(y)),3,(10,60,70),-1);cv2.circle(im,(int(x),int(y)),2,(130,244,232),-1);im[int(y)-1,int(cl(x-1,0,W-1))]=255
    wall(im,t);v,p=view(im,*keys(t,[(a,(150,256,1.40)),(a+.35,(150,256,1.14)),(e,(150,254,1.2))]))
    qd=card(v,q,'WAIT FOR','THE RESULTS',52)
    if t>a+.34:cross(v,t-a-.36,*qd)
    LB(v,t,a+.05,e-.03,"DON'T WAIT",'FOR THE RESULTS',None,GN);return v
def home(t):
    a,l,g,e=[c[k] for k in('if_','let','good','take')];bl=((t-a)%2.1)<.12 and t>a+.5;im=HM_[1 if bl else 0].copy();w=np.exp(-(((XF-10)/90)**2+((YF-250)/120)**2));k=BMK<w*(.40+.04*math.sin(t*5));im[k]=u8(im[k]*.86+np.array([255,190,90])*.16);dust(im,t)
    v,p=view(im,*keys(t,[(a,(150,250,1.15)),(l,(140,264,1.42)),(g,(140,246,1.34)),(e,(142,240,1.26))]));LB(v,t,a+.02,l-.03,'TOO SLEEPY','TO FEED?',None,RD);LB(v,t,l,g+.0,"DON'T LET ANYONE",'TELL YOU',None,RD)
    if t>g:
        qd=card(v,t-g,"SHE'S JUST",'A GOOD BABY',342)
        if t>g+.62:cross(v,t-g-.62,*qd)
    return v
def door(t):
    a,e=c['take'],c['cry'];im=DO['im'].copy();q=t-a;x,y=DO['sign'];y=int(y)-0
    gl=np.clip(1-np.hypot((XF-150)/110,(YF-400)/60),0,1);m=BMK<gl*.35;im[m]=u8(im[m]*.85+np.array([255,230,160])*.2);u=(t-a)/(e-a);xx=lp(236,146,u);yy=lp(300,286,u);s=lp(.80,.72,u);sh=np.hypot((XF-xx)/52,(YF-yy-248*s*1.0+0)/8)<1;im[sh&(BMK<.6)]=u8(im[sh&(BMK<.6)]*.5);w=rg(WK[int(q*8.5)%8]);pin(im,w,150,260,xx,yy,s)
    sx=int(x);sx=150;im[66:106,sx-74:sx+74]=(16,20,54);im[68:104,sx-72:sx+72]=(36,96,190);im[68:70,sx-72:sx+72]=(150,200,255);txt(im,(sx+1,87),'HOSPITAL',VT(32),(255,255,255),'mm');dust(im,t)
    v,p=view(im,*keys(t,[(a,(156,258,1.12)),(e,(146,250,1.24))]));LB(v,t,a+.02,e-.03,'TAKE HER','TO HOSPITAL',None,GN);return v
def cry(t):
    a,e=c['cry'],c['lis'];im=SW.copy();g=np.clip(1-np.hypot((XF-150)/170,(YF-60)/330),0,1);m=BMK<g*.35;im[m]=u8(im[m]*.86+np.array([255,170,70])*.18);i=int((t-a)*8)%4;lay(im,'bcry%d'%i,150+1.2*math.sin(t*31),272);x,y=BB['bcry0']['mouth'];y+=12;rings(im,x,y,(t-a-.02)%.85,190,3,.8);dust(im,t)
    v,p=view(im,*keys(t,[(a,(150,250,1.45)),(a+.3,(150,250,1.14)),(e,(150,250,1.2))]));hud(v,t,[lp(.6,1,ss(t,a,a+.9)),lp(.7,1,ss(t,a,a+.9)),lp(.4,1,ss(t,a+.1,a+1.1))],a);LB(v,t,a+.03,e-.03,'A CRYING NEWBORN','IS TALKING TO YOU',None,GN);return v
def end(t):
    a,w=c['lis'],c['who'];k=1-ss(t,a+.05,a+.95);im=bg_n(k);cot(im,t,k,'side%d'%br6(t));dust(im,t,22,(190,200,250))
    q=ss(t,LOOP,DUR)
    if t>LOOP:staff(im,.12*q,0.)
    v,p=view(im,*keys(t,[(a,(120,232,1.75)),(w,(122,234,1.62)),(LOOP,(136,250,1.34)),(DUR,(150,268,1.12))]));LB(v,t,a+.03,LOOP+.02,'LISTEN TO THE ONE',"WHO DOESN'T",None,GD);return v
SC=[('yes',hook),('go',comp),('old',blood),('but',kid),('warm',newg),('some',gauges),('few',thermo),('bel',ten),('all',scale),('cul',treat),('wait',lab),('if_',nowait),('take',home),('cry',door),('lis',cry)]
CUTS=['why','yes','hung','tod','arms','go','old','but','inst','warm','some','few','bel','all','cul','wait','if_','take','cry','lis']
def frame(t):
    for k,f in SC:
        if t<c[k]:v=f(t);break
    else:v=end(t)
    return cuts(v,t,C,CUTS)
if __name__=='__main__':main('coldbaby',frame,DUR,sys.argv)
