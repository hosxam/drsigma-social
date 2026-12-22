"""Thirty weeks by her calendar, twenty-six by her first scan. One row of the long calendar is one week, so every gap can be counted on screen.
Last period Mon 2 Mar; egg expected 16 Mar, really 13 Apr; first scan Mon 15 Jun (15 by calendar, 11 by scan); today Mon 28 Sep (30 / 26). Due 7 Dec by period, 4 Jan by scan."""
import sys;sys.path.insert(0,'/home/claude/px/vid/pe')
from kit import *
import kit
from facepe import paint
AD='/home/claude/px/vid/twodates/a/';_l=lambda n:pickle.load(open(AD+n+'.pkl','rb'))
FE=_l('fet');WO=_l('womb');PR=_l('props');HE=_l('her')
C,DUR=cues('twodates',dict(thirty=('30 weeks',0,-.03),scan=('by her first',0,-.08),t26=('26',0,-.03),which=('which one',0,-.08),counts=('the calendar',0,-.08),last=('last period',0,-.10),trusts=('it trusts',0,-.06),later=('two weeks',0,0),eggs=('but eggs',0,-.08),ifone=('if this',0,-.06),late=('late',0,-.22),wrong=('the count',0,-.06),now=('now go',0,-.08),at11=('at 11',0,-.06),tiny=('a tiny',0,-.08),meas=('measured from',0,-.10),head=('head to',0,-.02),bott=('bottom',0,0),early=('this early',0,-.05),babies=('babies grow',0,-.08),so1=('so the length',0,-.05),age=('the age',0,-.05),later2=('later one',0,-.08),big=('one baby',0,-.03),small=('another stays',0,-.04),lscan=('so a late',0,.06),nota=('not the age',0,-.04),does=('so does',0,-.10),every=('win every',0,-.05),few=('not for',0,-.06),dubai=('in dubai',0,-.08),change=('you change',0,-.06),ten=('10 days',0,-.03),hers=('hers is',0,-.06),four=('four weeks',0,-.03),wins=('the scan wins',0,-.08),write=('write it',0,-.08),leave=('leave it',0,-.04),alone=('alone',0,.04),next=('the next',0,-.08),timed=('timed by',0,-.04),isnt=('so she',0,-.08),not30=('30 weeks',1,-.03),shes=('shes 26',0,-.08),was=('the calendar',1,-.08)),1.05)
c=C;LOOP=DUR-.42;_X,_Y=X_,Y_;BM=np.tile(B8+.5,(66,38))[:H,:W];MINT=(60,214,180);GO=(255,206,90);CAL=(226,70,64);INK=(18,16,28)
RN=np.random.default_rng(4).random((90,5));dim=lambda v,k:(v*k).astype(np.uint8)
def sp(im,s,x,y,al=1.):
    """paste an rgba sprite, centre at x,y"""
    x,y=int(round(x)),int(round(y));h,w=s.shape[:2];x0,y0=x-w//2,y-h//2;a,b=max(0,-x0),max(0,-y0);e,d=min(w,im.shape[1]-x0),min(h,im.shape[0]-y0)
    if e<=a or d<=b or al<=0:return
    q=s[b:d,a:e];k=q[...,3]>0;T=im[y0+b:y0+d,x0+a:x0+e]
    if al<1:k=k&(BM[y0+b:y0+d,x0+a:x0+e]<al)
    T[k]=q[...,:3][k]
rsz=lambda s,k:cv2.resize(s,None,fx=k,fy=k,interpolation=0)
def panel(v,x0,y0,x1,y1,col=(12,20,34),top=None):
    v[max(0,y0+3):y1+4,max(0,x0+3):x1+4]=(6,6,12);v[max(0,y0-1):y1+2,max(0,x0-1):x1+2]=(10,8,16);v[max(0,y0):y1+1,max(0,x0):x1+1]=col
    if top is not None and y0>=0:v[y0:y0+2,x0:x1+1]=top
def hud(v,t,cal,scan=None,t0=-9,x30=0.,glow=False):
    """the score: weeks by the calendar, weeks by the scan"""
    dy=int(-60*(1-ss(t,t0,t0+.16)))
    for i,(n,val,col) in enumerate((('BY CALENDAR',cal,(240,96,84)),('BY SCAN',scan,MINT))):
        if val is None:continue
        x=8+130*i;y=26+dy;w=124
        if y<-40:continue
        cc=col if not(i==1 and glow and int(t*6)%2) else (220,255,244);panel(v,x,y,x+w-1,y+37,(16,22,38),cc)
        if y>4:txt(v,(x+8,y+6),n,SK,(168,184,206));txt(v,(x+w-10,y+24),str(int(val+1e-6)),VT(32),cc,'rm');txt(v,(x+8,y+25),'WEEKS',VT(16),(210,216,230),'lm')
        if i==0 and x30>0:
            for a,b,q in(((x+w-44,y+10),(x+w-4,y+36),0),((x+w-4,y+10),(x+w-44,y+36),.5)):
                k=cl((x30-q)*2);e=(int(lp(a[0],b[0],k)),int(lp(a[1],b[1],k)))
                if k>0:
                    for th,cl_ in((6,(60,6,16)),(3,(255,60,70))):cv2.line(v,a,e,cl_,th)
def ring(im,x,y,r,col,th=2):cv2.circle(im,(int(x),int(y)),int(r),(20,10,24),th+2);cv2.circle(im,(int(x),int(y)),int(r),col,th)
def dring(v,x,y,r,t,col,n=10,th=2):
    for i in range(n):a=math.degrees(i*2*math.pi/n+t*1.6);cv2.ellipse(v,(int(x),int(y)),(int(r),int(r)),0,a,a+360/n*.55,(20,10,24),th+2);cv2.ellipse(v,(int(x),int(y)),(int(r),int(r)),0,a,a+360/n*.55,col,th)
# ---------------------------------------------------------------- the table
FR=PR['frond']
def tabl(t):
    im=PR['table'].copy();dx=int(70+16*math.sin(t*.9));dy=int(60+9*math.sin(t*1.3+1));m=FR[dy:dy+H,dx:dx+W]/255.;k=m*.62>BM*.62+.0;sh=im[k];im[k]=(sh*np.array([.50,.52,.64])).astype(np.uint8);g=PR['glass'];sp(im,_shw(g),262,86);sp(im,g,255,78)
    for i in range(9):                                     # steam
        q=(t*.45+i/9)%1;x=255+7*math.sin(q*6+i*2)-q*16;y=78-q*58;r=int(2+4*q)
        yy,xx=np.mgrid[int(y)-r:int(y)+r+1,int(x)-r:int(x)+r+1];ok=(yy>=0)&(xx>=0)&(xx<W);yy,xx=yy[ok],xx[ok];z=(np.hypot(yy-y,xx-x)<r)&(BM[yy,xx]<.30*(1-q));im[yy[z],xx[z]]=(226,232,240)
    return im
def _shw(s):q=np.zeros_like(s);q[...,:3]=(8,12,28);q[...,3]=s[...,3];return q
def sheetp(im,s,x,y,sc=1.,rot=0.,lift=0.):
    """a paper with its shadow; lift = height above the table"""
    m=s[...,3]>0;d=5+34*lift;A=cv2.getRotationMatrix2D((s.shape[1]/2,s.shape[0]/2),rot,sc);A[0,2]+=x+d-s.shape[1]/2;A[1,2]+=y+d-s.shape[0]/2;q=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;q&=BM<.86-.35*lift;im[q]=(im[q]*.34).astype(np.uint8);put(im,s[...,:3],m,x,y,sc,rot)
def mkstamp(a,b,col,dk):
    """a solid ink block, slightly worn"""
    w,h=88,28;u=np.zeros((h,w,3),np.uint8);u[:]=col;cv2.rectangle(u,(2,2),(w-3,h-3),(255,248,232),1);txt(u,(w//2+1,h//2+1),a+' '+b,VT(32) if 0 else VT(16),(255,248,232),'mm');u=np.zeros((58,152,3),np.uint8);u[:]=col;cv2.rectangle(u,(4,4),(147,53),(255,248,232),2);z=np.zeros((22,64,3),np.uint8);txt(z,(0,11),a,VT(32),(255,)*3,'lm');z=cv2.resize(z[:,:28],(56,44),interpolation=0);k=z[...,0]>0;u[8:52,12:68][k]=(255,248,232);txt(u,(74,30),b,VT(32),(255,248,232),'lm');n=noise(58,152,1.1,5)>1.9;u[n]=dk;return np.dstack([u,np.full((58,152),255,np.uint8)])
S30=mkstamp('30','WEEKS',(200,28,46),(150,16,34));S26=mkstamp('26','WEEKS',(12,128,110),(8,92,84))
_c=PR['card'][0].copy();_d=PR['card'][1];_q=_c[...,:3].copy();cv2.circle(_q,(_d[0]-1,_d[1]),11,(206,30,48),2);_c[...,:3]=_q
def onpaper(c0,s,x,y,rot):a=c0.copy();q=a[...,:3].copy();put(q,s[...,:3],s[...,3]>0,x,y,1.,rot);m=c0[...,3]>0;a[...,:3][m]=q[m];return a
CARD0=_c;CARD1=onpaper(_c,S30,112,174,3);PRT0=PR['prt'];
def darkstamp(s):                                          # the green stamp needs a dark edge on the picture
    a=s.copy();m=a[...,3]>0;o=(cv2.dilate(m.astype(np.uint8),np.ones((5,5)))>0)&~m;a[o]=(10,30,40,255);return a
PRT1=onpaper(PRT0,darkstamp(S26),88,152,-4)
def pressed(im,s,px,py,w,h,x,y,sc,rot,r2,q):
    """a stamp coming down on the paper of size w,h that lies at x,y"""
    if 0<=q<.12:
        r=math.radians(rot);dx,dy=(px-w/2)*sc,(py-h/2)*sc;put(im,s[...,:3],s[...,3]>0,x+math.cos(r)*dx+math.sin(r)*dy,y-math.sin(r)*dx+math.cos(r)*dy,sc*(1.9-.9*q/.12),rot+r2,al=.35+.65*q/.12)
def hook(t):
    q=t if t<LOOP else None;im=tabl(t)
    if q is None:u=1-(t-LOOP)/(DUR-LOOP);lift=(1-u)**1.4;sheetp(im,CARD1 if u>.5 else CARD0,140,254+10*lift,1.08*(1+.62*lift),-4,lift);sheetp(im,PRT1,168+260*lift,322-30*lift,1.02,9+30*lift,.2+lift*.6);return im
    lift=cl(1-(q+.03)/.17)**1.3 if q<c['scan'] else 0;sheetp(im,CARD1 if q>c['thirty']+.10 else CARD0,140,254+10*lift,1.08*(1+.62*lift),-4,lift);pressed(im,S30,112,174,196,206,140,254,1.08,-4,3,q-c['thirty'])
    if q>c['scan']:
        k=ss(q,c['scan'],c['scan']+.30);l=1-k;sheetp(im,PRT1 if q>c['t26']+.10 else PRT0,lp(400,168,k),lp(290,322,k),1.02,lp(40,8,k),.5*l);pressed(im,darkstamp(S26),88,152,176,206,168,322,1.02,8,-4,q-c['t26'])
    return im
# ---------------------------------------------------------------- her
CI,LI=PR['city'][:2]
def city(t):
    im=CI.copy()
    for i in range(0,len(LI),7):
        x,y=LI[i]
        if int(t*1.6+RN[i%90,0]*9)%4==0:im[y:y+2,x:x+1]=(70,40,90)
    for i in range(34):
        a,b,e,f,g=RN[i];y=int(380+b*134);x=int((a*W+7*math.sin(t*1.3+f*6))%W);L=int(3+9*b)
        if math.sin(t*3.1+e*9)>.1:im[y,x:x+L]=(255,206,150) if e>.4 else (180,120,170)
    return im
_n=noise(H,W,2.4,3);_n2=noise(H,W,30,5);WALL=ramp(np.clip(.44+.10*_n2+.03*_n+.16*np.exp(-((_X-150)**2+(_Y-200)**2)/26000),0,.99),hx('1e1030 38204a 583062 7c4676 a26284 c88a96 e8b8a8'),.9)
_cu=ramp(np.clip(.46+.27*np.sin(_X/5.6+.6*np.sin(_Y/70))+.04*_n,0,.99),hx('0a2430 12404c 1e6468 34908a 62bcac a4e0cc'),.9)
WX0,WX1,WY0,WY1=112,268,40,396
def room(t):
    im=WALL.copy();ct=city(t);w=(slice(WY0,WY1),slice(WX0,WX1));im[WY0-8:WY1+10,WX0-8:WX1+8]=(236,222,214);im[WY0-9:WY0-8,WX0-8:WX1+8]=(50,24,50);im[w]=ct[4:4+WY1-WY0,60:60+WX1-WX0];im[WY0:WY1,188:193]=(236,222,214);im[WY0:WY1,193:194]=(110,80,110);im[WY1+10:WY1+13,WX0-14:WX1+14]=(60,30,60)
    s=int(3*math.sin(t*1.1));k=_X>250+s+4*np.sin(_Y/50+t);im[k]=_cu[k];im[26:32,96:]=(206,170,110);im[32:33,96:]=(60,34,50);return im
def her(im,i,x,y,sc,t):
    a,m=HE['body'][i];b=int(round(1.2*math.sin(t*2)));s=np.roll(np.roll(m,6,0),-7,1)
    kk=np.zeros((H,W),bool);A=cv2.getRotationMatrix2D((150,260),0,sc);A[0,2]+=x-150-8;A[1,2]+=y-260+7+b;q=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;im[q&(BM<.6)]=(im[q&(BM<.6)]*.5).astype(np.uint8);put(im,a,m,x,y+b,sc)
_fc={}
FBG=cv2.resize(CI[150:400,20:165],(W,H),interpolation=0);FBG=dim(FBG,.62)
def face(t,worry=.3,gaze=(0,0),smile=.1,eye=.95):
    f=HE['face'];bl=(t%2.3)>2.18;k=(round(worry,1),round(gaze[0]/.06),round(gaze[1],1),round(smile,1),bl)
    if k not in _fc:
        q=paint(f['im'],f['P'],f['face'],.08 if bl else eye,worry,(round(gaze[0]/.06)*.06,gaze[1]),1.,0.,smile,0.,.25);o=(cv2.dilate(f['m'].astype(np.uint8),np.ones((3,3)))>0)&~f['m'];_fc[k]=(q,o)
    q,o=_fc[k];im=FBG.copy();dy=int(round(1.6*math.sin(t*2)))+10;m=np.roll(f['m'],dy,0);m[:dy]=False;im[np.roll(o,dy,0)&(_Y>dy)]=(24,12,30);im[m]=np.roll(q,dy,0)[m];return im
# ---------------------------------------------------------------- the long calendar, one row a week
RO=PR['roll'];R0,RH,CW,CX0=-4,36,35,23;Y00=96;DAYS='MTWTFSS';_sh=np.clip(np.minimum((np.arange(VH)-88)/26,(VH-np.arange(VH))/46),0,1)
def cell(r,d,s):return CX0+d*CW+CW//2,int(Y00+(r-s)*RH+RH//2)
def cal(t,s,wind=0.):
    """s = the week row at the top of the page"""
    v=np.zeros((VH,VW,3),np.uint8);o=int(round((s-R0)*RH))-Y00;y=np.arange(VH)
    if wind>.02:                                           # it runs: streaks
        n=max(1,int(wind*26));src=np.mean([RO[np.clip(y+o+j,0,len(RO)-1)] for j in range(-n,n+1,max(1,n//3))],0).astype(np.uint8)
    else:src=RO[np.clip(y+o,0,len(RO)-1)]
    v[:]=src;k=np.tile(B8+.5,(60,34))[:VH,:VW]>(.35+.65*_sh)[:,None];v[k]=(v[k]*.52).astype(np.uint8)
    v[:92]=PR['table'][20:112,15:285];v[:92]=(v[:92]*.55).astype(np.uint8);v[70:92]=(52,36,62);v[92:94]=INK;v[68:70]=(196,150,90)
    for i,a in enumerate(DAYS):txt(v,(CX0+i*CW+CW//2+1,82),a,VT(32),(244,232,216) if i<5 else (190,150,170),'mm')
    return v
def tintc(v,r,d,s,col,k=.5):
    x,y=CX0+d*CW,int(Y00+(r-s)*RH)
    if y<94 or y>VH-4:return
    q=v[y:y+RH-1,x:x+CW-1];m=np.tile(B8+.5,(60,34))[:q.shape[0],:q.shape[1]]<k;q[m]=(q[m]*.45+np.array(col)*.55).astype(np.uint8)
EG=PR['egg'];EGS=[rsz(e,.60) for e in EG]
def ghost(v,x,y,t):
    dring(v,x,y,17,t,(120,70,150),8,2)
def tag(v,x,y,s,col,tc=(255,246,232),w=None,off=0):
    f=VT(32);d=ImageDraw.Draw(Image.new('1',(1,1)));w=w or int(d.textlength(s,font=f))+12;x,y=int(x),int(y);panel(v,x,y,x+w,y+27,col);txt(v,(x+w//2+1-off,y+15),s,f,tc,'mm');return w
# ---------------------------------------------------------------- the ovary
def ovary(t,q,ex=None):
    i=int(round(cl(q)*5));im=PR['ov'][i].copy();j=int(t*5)%6;f=PR['fimb'][j]
    for n in range(20):a,b,e,g,h_=RN[n+20];x=int((a*W+t*7)%W);y=int(b*230+4*math.sin(t+g*6));im[y,x:x+1+(n%3==0)]=(130,110,190)
    if q<.4:                                              # small lights in the fluid
        for n in range(12):a,b,e,g,h_=RN[n];an=a*6.28+t*.3;r=38*math.sqrt(b);x,y=int(152+r*math.cos(an)),int(230+r*math.sin(an));im[y:y+1+(n%2),x:x+1]=(255,248,210)
    ep=(137,258+1.5*math.sin(t*3))
    if ex is not None:
        P=bez([(137,256),(160,214),(196,172),(222,140)],40);u=cl(ex);p=P[int(u*39)];ep=(p[0],p[1])
        for n in range(26):                               # the fluid that carries it out
            a,b,e,g,h_=RN[n+40];z=cl(ex*1.3-b*.45);
            if 0<z<1:x=182+(34+50*a)*z+10*math.sin(g*6);y=178-(14+60*e)*z+50*z*z*b;r=int(1+3*h_*(1-z));cv2.circle(im,(int(x),int(y)),r+1,(120,50,60),-1);cv2.circle(im,(int(x),int(y)),r,(255,214,140),-1)
    e=EG[int(t*(4 if ex is None else 14))%6]
    if ex is not None and ex>.93:sp(im,f,150,260);return im,ep
    if ex is None or ex<.55:sp(im,e,*ep);sp(im,f,150,260)
    else:sp(im,f,150,260);sp(im,e,*ep,1-.0*ex)
    return im,ep
# ---------------------------------------------------------------- the womb, and the scan of it
WB=WO['womb']
def womb(t):
    im=WB.copy()
    for n in range(26):a,b,e,g,h_=RN[n+30];an=a*6.28;r=math.sqrt(b)*.80;x=int(150+118*r*math.cos(an)+5*math.sin(t+g*6));y=int(252+78*r*math.sin(an)+3*math.cos(t*.8+e*6));im[y,x:x+1+(n%4==0)]=(206,170,220)
    f=FE['big'][int(t*5)%8][0];sp(im,f,150,260+round(1.4*math.sin(t*1.7)));return im
def us(t):return WO['us'][int(t*8)%8]
def ushud(v,t,l='FIRST SCAN',r='11 WEEKS',bot='CRL'):
    for y in range(110,430,20):v[y,VW-6:VW-2 if y%100 else VW-1]=(150,170,176)
    txt(v,(14,74),l,VT(16),(130,226,216));txt(v,(VW-14,74),r,VT(16),(130,226,216),'ra')
    v[96:104,VW-22:VW-14]=np.linspace(240,30,8).astype(np.uint8)[:,None,None]
def caliper(v,p,col=GO,s=6):
    x,y=p
    for w,cc in((5,(20,14,10)),(2,col)):cv2.line(v,(x-s,y),(x+s,y),cc,w);cv2.line(v,(x,y-s),(x,y+s),cc,w)
def dots(v,a,b,k,col=GO):
    n=int(math.hypot(b[0]-a[0],b[1]-a[1])/6)
    for i in range(n+1):
        u=i/max(1,n)
        if u>k:break
        x,y=int(lp(a[0],b[0],u)),int(lp(a[1],b[1],u));v[y-2:y+2,x-2:x+3]=(20,14,10);v[y-1:y+1,x-1:x+2]=col
# ---------------------------------------------------------------- three babies, one above the other
_m=[noise(108,254,s,k) for s,k in((14,3),(2.,4))];_yy,_xx=np.mgrid[0:108,0:254].astype(float);_r=((np.abs(_xx-127)/127)**3.2+(np.abs(_yy-54)/54)**3.2)+.02*_m[0]
CAP=np.zeros((108,254,4),np.uint8);CAP[...,:3]=ramp(np.clip(.26+.34*np.exp(-(((_xx-80)/80)**2+((_yy-30)/30)**2))+.03*_m[0],0,.99),hx('16102e 2a1a48 442a62 643e78 8a5a8c b4829e'),.9);_k=_r>.80;CAP[...,:3][_k]=ramp(np.clip(.56+.14*np.sin(_r*52+_m[0]*2)+.08*_m[1]-.18*_yy/108,0,.99),hx('441020 681c30 8c3040 ac4a52 c86c6a de9284 f0b8a2'),.8)[_k];CAP[...,:3][np.abs(_r-.80)<.018]=(250,206,190);CAP[...,3]=(_r<1.06)*255;CAP[(_r>=1)&(_r<1.06)]=(18,4,16,255)
RBG=bgd('0a0820 141236 221e52 34306e 4c4a8c',7,(150,120,150))
def rows(t,fn):
    im=RBG.copy();v=im[20:20+VH,15:15+VW].copy();P=[]
    for i,y in enumerate((68,182,296)):sp(v,CAP,135,y);P.append(fn(v,i,133,y))
    return v,P
# ---------------------------------------------------------------- tape measure: 1 day = 7 px
def tape(v,t,day,y=236,hot=False):
    x0=62;x1=int(x0+day*7);col=(255,236,150) if not hot else (150,246,206);h=34
    v[y+4:y+h+5,x0:x1+6]=(v[y+4:y+h+5,x0:x1+6]*.35).astype(np.uint8);v[y-1:y+h+1,x0:x1+1]=INK;b=v[y:y+h,x0:x1];b[:]=col;b[:4]=(255,250,214);b[-5:]=tuple(int(q*.72) for q in col)
    for d in range(1,int(day+1e-6)+1):
        x=x0+d*7;L=15 if d%7==0 else 7;cl_=(196,30,50) if d%7==0 else (60,44,50);v[y:y+L,x-1:x+(1 if d%7==0 else 0)]=cl_
        if d%7==0 and x-26>x0:txt(v,(x-3,y+22),str(d),VT(16),(60,30,50),'rm')
    v[y-5:y+h+6,x1:x1+5]=INK;v[y-4:y+h+5,x1+1:x1+4]=(206,214,226);s=PR['tape'];sp(v,s,36,y-1);txt(v,(36,y+1),'GAP',VT(16),(255,244,220),'mm');return x1
def flag(v,x,y,s,col,k):
    """a peg that drops on the tape"""
    yy=int(lp(-80,y,k))
    if yy>-40:v[max(0,yy+27):yy+66,x-1:x+2]=INK;v[max(0,yy+27):yy+66,x]=col
    if yy>0:tag(v,x-51,yy,s,col,(24,14,28),102)
def tick(v,x,y,q,col=MINT,s=1.):
    if q<=0:return
    P=[(int(x),int(y+6*s)),(int(x+6*s),int(y+13*s)),(int(x+18*s),int(y-3*s))]
    for w,cc in((8,INK),(4,col)):
        cv2.line(v,P[0],P[1],cc,w)
        if q>.5:cv2.line(v,P[1],P[2],cc,w)
def ex(v,x,y,q,s=10,col=(255,60,70)):
    for a,b,z in(((x-s,y-s),(x+s,y+s),0),((x+s,y-s),(x-s,y+s),.5)):
        k=cl((q-z)*2);e=(int(lp(a[0],b[0],k)),int(lp(a[1],b[1],k)))
        if k>0:
            for w,cc in((7,(50,6,20)),(4,col)):cv2.line(v,(int(a[0]),int(a[1])),e,cc,w)
# ---------------------------------------------------------------- her notes
def notes(t,kw):
    """the page with the date; kw = how much of it is written"""
    im=tabl(t);x0,y0,x1,y1=34,96,266,300;im[y0+7:y1+8,x0+7:x1+8]=(im[y0+7:y1+8,x0+7:x1+8]*.35).astype(np.uint8);im[y0-2:y1+2,x0-2:x1+2]=INK;im[y0:y1,x0:x1]=PR['paper'][y0:y1,x0:x1];im[y0:y0+34,x0:x1]=(28,104,110);im[y0:y0+2,x0:x1]=(90,190,186);txt(im,((x0+x1)//2,y0+19),'DUE DATE',VT(32),(255,246,226),'mm')
    for y in range(y0+80,y1-8,34):im[y,x0+10:x1-10]=(176,196,204)
    txt(im,(x0+24,y0+58),'7 DEC',VT(32),(150,120,124),'lm');cv2.line(im,(x0+18,y0+60),(x0+92,y0+56),(206,40,56),3);txt(im,(x0+104,y0+58),'CALENDAR',VT(16),(150,120,124),'lm')
    u=np.zeros((40,100,3),np.uint8);txt(u,(6,20),'4 JAN',VT(32),(255,)*3,'lm');u=cv2.resize(u,(200,80),interpolation=0);k=u[...,0]>0;k&=np.arange(200)[None]<kw*160;q=im[y0+90:y0+170,x0+18:x0+218];k=k[:,:q.shape[1]];q[k]=(20,40,120);return im,(x0+18+int(min(1,kw)*148),y0+132)
# ---------------------------------------------------------------- the film
def frame(t):
    t=float(t)
    if t<c['which'] or t>=LOOP:
        q=t if t<LOOP else 0;dx,dy=shake(t-.15,5) if t<1 else shake(t-c['thirty']-.12,5) if t<c['scan'] else shake(t-c['t26']-.12,5) if t<LOOP else (0,0);k=keys(q,[(0,(150,262,1.12)),(1.1,(146,258,1.14)),(c['scan']+.1,(150,264,1.12)),(c['which'],(156,276,1.17))]);v,p=view(hook(t),k[0]+dx,k[1]+dy,k[2])
        if t<LOOP:LB(v,t,.06,c['thirty']-.02,'HER CALENDAR','SAYS',None,CAL,30);LB(v,t,c['thirty'],c['scan']-.05,'HER CALENDAR','SAYS 30 WEEKS',None,CAL,30);LB(v,t,c['scan']+.05,c['which']-.05,'HER FIRST SCAN','SAYS 26 WEEKS',None,GRN,30)
    elif t<c['counts']:                                    # her eyes go from one to the other
        a=c['which'];g=.42*(1 if t<a+.42 else -1)*ss(abs(t-a-.42),0,.12);im=face(t,.5,(g,0),0.);v,p=view(im,*keys(t,[(a,(150,240,1.14)),(c['counts'],(150,232,1.26))]));hud(v,t,30,26,a);LB(v,t,a+.05,c['counts']-.05,'WHICH ONE','IS GUESSING?')
    elif t<c['eggs']:                                      # the calendar's story
        a=c['counts'];k=ss(t,a+.05,c['last']-.12);s=lp(26.8,0,k);w=abs(ss(t+.03,a+.05,c['last']-.12)-k)*27/.03;v=cal(t,s,cl(w/70));n=30*(1-k)
        if t>c['last']-.1:
            q=(t-c['last'])/.18;x,y=cell(0,0,0);r=16+30*(1-cl(q));ring(v,x,y,r,(214,30,50),3)
        d=14*ss(t,c['trusts']+.25,c['later']+.12)
        for i in range(0,int(d)+1):
            if t>c['last'] and i<14:tintc(v,i//7,i%7,0,(230,110,96),.55)
        if t>c['trusts']+.2:
            x,y=cell(2,0,0);z=ss(t,c['later']-.05,c['later']+.22)
            if z>0:ghost(v,x,y,t);sp(v,EGS[int(t*4)%6],lp(300,x+30,z),y+2-26*math.sin(math.pi*z),.62)
            for i,yy in enumerate((0,1)):
                if d>7*(yy+1)-.5:tag(v,CX0+7*CW-34,Y00+yy*RH+4,str(yy+1),(226,70,64),w=26)
            n=d/7
        if t>c['last']-.1:x,y=cell(0,0,0);ring(v,x,y,16 if t>c['last']+.2 else 16,(214,30,50),3) if t>c['last']+.12 else None
        hud(v,t,n if t<c['last'] or t>c['trusts'] else 0);LB(v,t,a+.05,c['last']-.04,'IT COUNTS FROM','',None,CAL);LB(v,t,c['last'],c['trusts']-.04,'HER LAST PERIOD','',None,CAL);LB(v,t,c['trusts']+.02,c['eggs']-.05,'EGG EXPECTED','2 WEEKS LATER',None,CAL)
    elif t<c['wrong']:                                     # but the egg is not ready
        a=c['eggs'];b=c['late'];q=ss(t,b,b+.45);e=None if t<b else cl((t-b)/.60);im,ep=ovary(t,q*1. if t>=b else 0,e);dx,dy=shake(t-b,5);k=keys(t,[(a,(150,250,1.12)),(c['ifone']-.1,(148,240,1.62)),(b,(160,226,1.50)),(c['wrong'],(186,190,1.40))]);v,p=view(im,k[0]+dx,k[1]+dy,k[2]);flash(v,(t-b)*1.6) if t>=b else None
        n=2+4*ss(t,a+.3,b-.02);hud(v,t,n);LB(v,t,a+.05,c['ifone']-.05,"EGGS DON'T",'READ CALENDARS',None,(220,120,60));LB(v,t,c['ifone'],c['wrong']-.04,'THIS ONE','CAME LATE',None,(220,120,60))
    elif t<c['now']:                                       # four rows too early
        a=c['wrong'];v=cal(t,0);x,y=cell(0,0,0);ring(v,x,y,16,(214,30,50),3);x,y=cell(2,0,0);k=ss(t,a+.05,a+.42);yy=lp(y,y+4*RH,k)
        for i in range(14,14+int(28*k)):tintc(v,i//7,i%7,0,(150,96,190),.50)
        ghost(v,x,y,t);ex(v,x,y,(t-a-.45)/.2,13);sp(v,EGS[int(t*8)%6],x+30,yy+2)
        if k>.9:
            dring(v,x,y+4*RH,19,t,(30,150,120),10,2);xx=CX0+7*CW-20
            for w,cc in((7,INK),(3,GO)):cv2.line(v,(xx,y),(xx,y+4*RH),cc,w);[cv2.line(v,(xx-8,z),(xx+8,z),cc,w) for z in(y,y+4*RH)]
            tag(v,xx-84,y+2*RH-13,'4 WEEKS',GO,(24,14,28))
        hud(v,t,6);LB(v,t,a+.05,c['now']-.05,'COUNT WRONG','FROM THE START')
    elif t<c['tiny']:                                      # wind back to the scan
        a=c['now'];b=c['at11']+.06;f=lambda t:lp(27.,12.,ss(t,a+.10,b));s=f(t);v=cal(t,s,cl(abs(f(t+.03)-s)/.03/45));n=15*(1-ss(t,a+.10,b))
        if t>b-.02:
            x,y=cell(15,0,12);ring(v,x,y,16+26*(1-cl((t-b)/.16)),(20,160,130),3);z=ss(t,b+.05,b+.24);pr=rsz(PR['prt'],.62);h,w=pr.shape[:2];q=np.zeros_like(pr);q[...,3]=255;xx=lp(330,170,z);yy=236;v[int(yy-h//2+5):int(yy+h//2+5),max(0,int(xx-w//2+5)):min(VW,int(xx+w//2+5))]=dim(v[int(yy-h//2+5):int(yy+h//2+5),max(0,int(xx-w//2+5)):min(VW,int(xx+w//2+5))],.4);sp(v,pr,xx,yy)
            if z>.95:cv2.line(v,(x+18,y),(int(xx-w//2-2),y),INK,5);cv2.line(v,(x+18,y),(int(xx-w//2-2),y),(60,214,180),2)
        hud(v,t,15+n,11+n);LB(v,t,a+.05,c['at11']-.05,'BACK TO HER','FIRST SCAN',None,GRN);LB(v,t,c['at11'],c['tiny']-.05,'AT 11 WEEKS','',None,GRN)
    elif t<c['babies']:                                    # head to bottom
        a=c['tiny'];b=c['meas'];im=womb(t);sw=ss(t,b-.02,b+.30)
        if sw>0:
            u=us(t);x=int(sw*W);im=im.copy();im[:,:x]=u[:,:x]
            if sw<1:
                for j in range(14):
                    xx=x-j
                    if 0<=xx<W:kk=BM[:,xx]<1-j/14;im[kk,xx]=(150,255,236)
        v,p=view(im,*keys(t,[(a,(150,256,1.14)),(b,(150,262,1.26)),(b+.3,(158,262,1.13)),(c['babies'],(160,263,1.17))]));d=FE['big'][0][1];A,B_=p(*d['crown']),p(*d['rump']);A=(A[0],A[1]+2);B_=(B_[0],B_[1]-2)
        if sw>=1:ushud(v,t)
        if t>c['head']:
            k=ss(t,c['head']+.1,c['bott']+.12);z=ss(t,c['head']-.02,c['head']+.10);dots(v,A,B_,k,(255,255,255) if t>c['early'] and int(t*6)%2 else GO);caliper(v,A,GO,int(6+16*(1-z)));caliper(v,(int(lp(A[0],B_[0],k)),int(lp(A[1],B_[1],k))),GO,6)
            for (x,y) in((A,B_) if k>=1 else (A,)):v[y+10:y+44:3,x]=GO
            if k>=1:
                y=A[1]+50
                for w,cc in((5,INK),(2,GO)):cv2.line(v,(A[0],y),(B_[0],y),cc,w);[cv2.line(v,(x,y-6),(x,y+6),cc,w) for x in(A[0],B_[0])]
        hud(v,t,15,11);LB(v,t,a+.05,b-.04,'A TINY BODY','',None,GRN);LB(v,t,b+.02,c['early']-.04,'MEASURED FROM','HEAD TO BOTTOM',None,(210,150,30));LB(v,t,c['early'],c['babies']-.05,'THIS EARLY...','',None,GRN)
    elif t<c['later2']:                                    # the same speed
        a=c['babies'];g=lp(0,4.,ss(t,a-.1,c['so1']-.1));i0=int(round(g))
        def fn(v,i,x,y):s,A,B_=FE['row'][i0][(int(t*5)+i)%4];sp(v,s,x,y);return x-125+int(A[0]),x-125+int(B_[0])
        v,P=rows(t,fn);x0,x1=P[0][0],P[0][1]
        for x in(x0,x1):
            for y in range(20-int(t*24)%10,352,10):v[max(0,y):y+6,x-1:x+2]=INK;v[max(0,y):y+5,x:x+1]=GO
        if t>c['so1']:
            for i,y in enumerate((68,182,296)):
                k=ss(t,c['so1']+i*.05,c['so1']+.18+i*.05);yy=y+42;xx=int(lp(x0,x1,k))
                for w,cc in((5,INK),(2,GO)):cv2.line(v,(x0,yy),(xx,yy),cc,w);cv2.line(v,(x0,yy-5),(x0,yy+5),cc,w);cv2.line(v,(xx,yy-5),(xx,yy+5),cc,w)
        if t>c['age']-.45:
            for i,y in enumerate((68,182,296)):
                k=ss(t,c['age']-.45+i*.08,c['age']-.30+i*.08)
                if k>0:tag(v,lp(290,178,k),y-50,'11 WKS',(20,120,108))
        LB(v,t,a+.05,c['so1']-.05,'ALMOST THE','SAME SPEED',None,GRN);LB(v,t,c['so1'],c['later2']-.05,'LENGTH GIVES','AWAY THE AGE',None,(210,150,30))
    elif t<c['lscan']:                                     # later they part
        a=c['later2']
        def fn(v,i,x,y):
            k=(4*ss(t,c['big'],c['big']+.75),2*ss(t,c['big'],c['big']+.75),0)[i];j=int(round(k));s=FE['late'][j][int(1+1.4*math.sin(t*2.3+i*2))%3];sp(v,s,x,y);sz=(28,31,35,39,43)[j];return x-int(2.15*sz),x+int(1.95*sz)
        v,P=rows(t,fn)
        if t>c['big']+.5:
            for i,y in enumerate((68,182,296)):
                x0,x1=P[i];yy=y+46;cc0=(255,140,90) if i==0 else MINT if i==2 else GO;hot=(i==0 and t<c['small']) or (i==2 and t>=c['small'])
                for w,cc in((5,INK),(2,cc0 if not(hot and int(t*8)%2) else (255,255,255))):cv2.line(v,(x0,yy),(x1,yy),cc,w);cv2.line(v,(x0,yy-5),(x0,yy+5),cc,w);cv2.line(v,(x1,yy-5),(x1,yy+5),cc,w)
        LB(v,t,a+.03,c['small']-.04,'LATER, ONE','GROWS BIG',None,(230,110,60));LB(v,t,c['small'],c['lscan']-.04,'ANOTHER','STAYS SMALL',None,GRN)
    elif t<c['does']:                                      # a late scan: only size
        a=c['lscan'];g=2+2*math.sin((t-a)*3.4-1.57);j=int(round(cl(g,0,4)));im=WO['hd'][j][int(t*8)%3];v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['does'],(150,262,1.24))]));ushud(v,t,'LATE SCAN','','');sz=(.72,.81,.90,1.,1.1)[j];x,y=p(150,262);z=p(151,262)[0]-p(150,262)[0];zz=(p(250,262)[0]-p(150,262)[0])/100
        for i in range(26):
            an=i*2*math.pi/26+t*.5;u,w=97*sz*math.cos(an),75*sz*math.sin(an);xx=int(x+(u*math.cos(.1)+w*math.sin(.1)*1)*zz);yy=int(y+(w*math.cos(.1)-u*math.sin(-.1))*zz);v[yy-2:yy+3,xx-2:xx+3]=INK;v[yy-1:yy+2,xx-1:xx+2]=GO
        q=ss(t,a+.45,a+.6);w0=int(lp(-120,14,q));tag(v,w0,28,'SIZE',(196,132,20),w=108,off=16) if q>0 else None;tick(v,w0+78,35,(t-a-.6)/.12,(255,255,255),.9) if q>=1 else None
        q=ss(t,c['nota']-.06,c['nota']+.08);w1=int(lp(300,152,q));tag(v,w1,28,'AGE',(110,30,60),w=104,off=16) if q>0 else None;ex(v,w1+86,42,(t-c['nota']-.08)/.16,8) if q>=1 else None
        LB(v,t,a+.05,c['nota']-.04,'A LATE SCAN','SHOWS THE SIZE',None,(210,150,30));LB(v,t,c['nota'],c['does']-.05,'NOT THE AGE','')
    elif t<c['dubai']:                                     # the trap: the early scan always wins?
        a=c['does'];im=room(t);bl=(t%2.1)>1.98;her(im,1 if bl else 0,92,300,.84,t);v,p=view(im,*keys(t,[(a,(112,206,1.55)),(c['every'],(136,250,1.18)),(c['dubai'],(142,254,1.12))]));LB(v,t,a+.05,c['few']-.04,'DOES IT WIN','EVERY TIME?',None,(210,150,30));LB(v,t,c['few'],c['dubai']-.05,'NOT FOR','A FEW DAYS')
        q=t-c['every']+.22
        if q>0:z=card(v,q,'EARLY SCAN','ALWAYS WINS',262);cross(v,t-c['few']-.02,*z)
    elif t<c['wins']:                                      # the gap on the tape
        a=c['dubai'];b=c['hers'];im=city(t);dx,dy=shake(t-c['four']-.24,7);k=keys(t,[(a,(150,216,1.24)),(c['change'],(150,240,1.13)),(c['wins'],(150,240,1.17))]);v,p=view(im,k[0]+dx,k[1]+dy,k[2]);v=dim(v,1-.22*ss(t,a+.3,a+.7))
        d=3*ss(t,a+.10,a+.42);d+=7*ss(t,c['ten']-.55,c['ten']+.05);d+=18*ss(t,b+.12,c['four']+.22);hot=t>c['ten']+.05;x1=tape(v,t,d,240,hot)
        flag(v,62+70,172,'10 DAYS',GO if not(c['ten']<t<c['ten']+.5 and int(t*10)%2) else (255,255,255),ss(t,c['change']+.02,c['change']+.22))
        if t>c['four']+.2:
            z=ss(t,c['four']+.2,c['four']+.32);tag(v,VW-14-92,lp(330,286,z),'4 WEEKS',(206,30,60),w=92)
        hud(v,t,30,26,a+.05);LB(v,t,a+.05,c['change']-.04,'THE DUBAI RULE','',None,GRN);LB(v,t,c['change'],b-.04,'10-DAY GAP?','CHANGE THE DATE',None,(210,150,30));LB(v,t,b,c['wins']-.05,'HER GAP','IS 4 WEEKS')
    elif t<c['write']:                                     # the scan lands on top
        a=c['wins'];q=ss(t,a+.04,a+.24);im=tabl(t);sheetp(im,CARD1,122,232,1.06,-5);
        l=1-q;sheetp(im,PRT1,lp(420,178,q),lp(150,284,q),1.02*(1+.35*l),lp(40,8,q),l*.8);dx,dy=shake(t-a-.22,8);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(150,258,1.12)),(c['write'],(154,262,1.22))]),(dx,dy,0))]);
        if t>a+.36:
            x,y=p(92,172);ex(v,x,y,(t-a-.36)/.2,46)
        hud(v,t,30,26,-9,cl((t-a-.4)/.25),t>a+.4);LB(v,t,a+.05,c['write']-.05,'THE SCAN WINS','',None,GRN)
    elif t<c['next']:                                      # write it once, lock it
        a=c['write'];kw=ss(t,a+.05,a+.62);im,tip=notes(t,kw);pe=PR['pen'];k=ss(t,a+.66,a+.86);wob=(0 if kw>=1 else 7*math.sin(t*34));x,y=tip[0]+k*180,tip[1]+wob-k*160;sp(im,_shd(pe),x+57+8,y-70+9,.6);sp(im,pe,x+57,y-70)
        b=c['alone'];z=ss(t,c['leave']-.08,c['leave']+.12);lk=PR['lock'][0 if t<b else 1];lx,ly=lp(360,234,z),262+(3*math.exp(-(t-b)*12) if t>=b else -2);sp(im,_shd(lk),lx+6,ly+7,.7) if z>0 else None;sp(im,lk,lx,ly) if z>0 else None
        dx,dy=shake(t-b,5) if t>=b else (0,0);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(150,226,1.13)),(c['leave'],(152,232,1.14)),(c['next'],(156,238,1.18))]),(dx,dy,0))]);LB(v,t,a+.05,c['leave']-.04,'WRITE IT DOWN','',None,(40,80,190));LB(v,t,c['leave'],c['next']-.05,'LEAVE IT ALONE','',None,GRN)
    elif t<c['isnt']:                                      # the next tests hang from that date
        a=c['next'];im,_=notes(t,1);k=ss(t,a-.05,a+.2);o=int(lp(0,40,k));im[:H-40]=im[o:H-40+o] if o else im[:H-40];sp(im,PR['lock'][1],234,262-o)
        v,p=view(im,*keys(t,[(a,(150,242,1.12)),(c['isnt'],(150,252,1.16))]))
        yb=272
        for i in range(3):
            q=ss(t,a+.12+i*.20,a+.30+i*.20);x=lp(330,50+i*85,q);y=yb+48
            if q<=0:continue
            x0,x1=int(x-34),int(x+34)
            if x1>VW-2:x1=VW-2
            if x0>=VW-4:continue
            panel(v,x0,yb,x1,yb+84,(30,44,84),MINT);sp(v,PR['things'][i],x,yb+44)
            if q>=1:
                n=int(40*0+12)
                for j in range(0,14,4):v[yb-16+j:yb-14+j,int(x)-1:int(x)+1]=GO
                tick(v,x+8,yb+66,(t-c['timed']-i*.12)/.12,MINT,.9)
        if t>a+.5:
            y=yb-17;kk=int(170*ss(t,a+.2,a+.7));v[y-1:y+3,50:50+kk]=INK;v[y:y+2,50:50+kk]=GO;v[y-12:y,133:137]=GO
        LB(v,t,a+.05,c['isnt']-.05,'NEXT TESTS ARE','TIMED BY IT',None,(210,150,30))
    elif t<c['was']:                                       # her answer
        a=c['isnt'];b=c['shes']
        if t<b:im=face(t,0,(.0,.0),.6);v,p=view(im,*keys(t,[(a,(150,246,1.20)),(b,(150,240,1.13))]))
        else:im=room(t);bl=(t%1.7)>1.6;her(im,3 if bl else 2,100,304,.84,t);v,p=view(im,*keys(t,[(b,(122,236,1.24)),(c['was'],(138,252,1.12))]))
        hud(v,t,30,26,-9,cl((t-c['not30'])/.25),t>b);LB(v,t,a+.05,b-.04,"SHE ISN'T","30 WEEKS",None,CAL);LB(v,t,b,c['was']-.05,"SHE'S 26 WEEKS",'',None,GRN)
    else:                                                  # the calendar goes back under the print
        a=c['was'];im=tabl(t);k=ss(t,a+.1,a+.75);z=1-k;sheetp(im,CARD1,lp(40,140,k),lp(190,254,k),1.08,lp(-16,-4,k));sheetp(im,PRT1,168,322,1.02,8);v,p=view(im,*keys(t,[(a,(156,276,1.22)),(LOOP,(150,262,1.12))]));LB(v,t,a+.05,LOOP-.04,'THE CALENDAR','WAS GUESSING',None,CAL,30)
    return cuts(v,t,C,['which','counts','eggs','wrong','now','tiny','babies','later2','lscan','does','dubai','wins','write','next','isnt','shes','was',LOOP])
def _shd(s):q=np.zeros_like(s);q[...,:3]=(22,20,40);q[...,3]=np.where(np.tile(B8+.5,(30,30))[:s.shape[0],:s.shape[1]]<.7,s[...,3],0);return q
if __name__=='__main__':main('twodates',frame,DUR,sys.argv)
