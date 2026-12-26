"""everything painted: scan screen, the opened ovary with its tube, the close view, calendar, checks, tablet, plate"""
from cutp import *
import cutp as CP;from cutp import _N1,_N2,_N3
V_='/home/claude/px/vid/pearlstring/';pk=lambda n:pickle.load(open(V_+'a/'+n+'.pkl','rb'))
OG=pk('org');GR=(40,150,96);GO=(232,150,24);RD=(214,44,66);SK_=(70,140,190);PU=(150,76,152)
dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
R0=np.random.default_rng(3).random((240,5))
def dot(im,x,y,c):
    if 0<=x<im.shape[1]-1 and 0<=y<im.shape[0]-1:im[int(y),int(x)]=c
def motes(im,t,n=30,c=(246,214,130)):
    for i in range(n):a,b,e,f,g=R0[i];x=(a*W+t*(4+9*e))%W;y=(b*H-t*(3+8*f))%H;k=.5+.5*math.sin(t*2+g*6.3);dot(im,x,y,tuple(int(q*(.45+.55*k)) for q in c));(e>.7) and dot(im,x+1,y,c)
def glow(im,x,y,r,cc,a):
    x0,x1,y0,y1=int(max(0,x-r)),int(min(W,x+r+1)),int(max(0,y-r)),int(min(H,y+r+1))
    if x1<=x0 or y1<=y0:return
    xx,yy=grid(x0,x1,y0,y1);k=np.clip(1-np.hypot(xx-x,yy-y)/r,0,1)*a>TQ[y0:y1,x0:x1];s=im[y0:y1,x0:x1];s[k]=(s[k]*.55+np.array(cc)*.45).astype(np.uint8)
# ------------------------------------------------ the opened ovary at life scale, tube above it
FR=OG['fr'];LGm=FR['m']&(FR['pid']==2);TBm=FR['m']&(FR['pid']!=2)
BGO=MAL.copy();_s=np.roll(np.roll(FR['m'],13,0),8,1);BGO[_s&(TQ<.55)]=(BGO[_s&(TQ<.55)]*.55).astype(np.uint8);BGO[LGm]=FR['im'][LGm]
BASE,DEP=tex(1.,*C1,bg=BGO);_s=np.roll(np.roll(TBm,12,0),7,1)&(DEP>-6)&(TQ<.5);BASE[_s]=(BASE[_s]*.6).astype(np.uint8)
RPc=RP+np.array(C1);D_=int(np.argmax(RP[:,0]*.66-RP[:,1]*.75))
def near_a(p):a=np.linspace(-np.pi,np.pi,720);Q=np.array([surf(q)[0] for q in a]);return a[np.argmin(((Q-p)**2).sum(1))]
AD=near_a(RP[D_]);SP,NP=surf(AD);SPc=(C1[0]+SP[0],C1[1]+SP[1]);NA=math.atan2(NP[1],NP[0])
MOUTH=(252.,176.)
def big(r):
    """where the leading bubble sits when its radius is r: it bulges out as it grows"""
    k=ss(r,11,34);x0,y0=RPc[D_];x1,y1=SPc[0]-NP[0]*r*.42,SPc[1]-NP[1]*r*.42;return lp(x0,x1,k),lp(y0,y1,k)
def skin(im,x,y,r,open_=None):
    R=int(r+7);x0,x1,y0,y1=max(0,int(x-R)),min(W,int(x+R)),max(0,int(y-R)),min(H,int(y+R));xx,yy=grid(x0,x1,y0,y1);d=np.hypot(xx-x,yy-y);k=(d<r+4.4)&(DEP[y0:y1,x0:x1]<1.5)
    if open_:a=np.arctan2(yy-y,xx-x);k&=~(np.abs((a-open_[0]+np.pi)%(2*np.pi)-np.pi)<open_[1])
    s=im[y0:y1,x0:x1];s[k]=(44,10,26);k&=d<r+3.4;s[k]=ramp(cl_(.62+.35*(-(xx-x)*.6-(yy-y)*.7)/r+.1*np.sin(d*3)),TUN,.8)[k] if 0 else TUN[np.clip(((.62+.35*(-(xx-x)*.6-(yy-y)*.7)/r+.12*np.sin(d*2.6))*7+(TQ[y0:y1,x0:x1]-.5)*.8),0,6).astype(int)][k]
def cut1(t,rad,egl=None,pearl=None,lead=None,op=0.,dim=0.,fr=True,door=None):
    """rad[i] radius of every ring bubble; lead = (radius, egg inside?, wobble) of the leading one"""
    im=BASE.copy()
    for i in range(24):
        if lead is not None and i==D_:continue
        x,y=RPc[i];bub(im,x,y,rad[i],t,RE[i]+.25*math.sin(t*1.3+i),1.,0. if pearl is None else pearl[i],gl=1. if egl is None else egl[i],dim=dim)
    if lead is not None:
        r,eg,wb=lead;x,y=big(r);o=(NA,op) if op>0 else None
        if r>13:skin(im,x,y,r,o)
        bub(im,x,y,r,t,NA+2.9-.9*ss(r,14,34),eg,open_=o,wob=wb)
    if door is not None:hatch(im,SPc[0]+NP[0]*(8 if lead is None else lp(8,.58*lead[0]+7,ss(lead[0],11,34))),SPc[1]+NP[1]*(8 if lead is None else lp(8,.58*lead[0]+7,ss(lead[0],11,34))),NA,1.,door)
    if fr:im[TBm]=FR['im'][TBm]
    return im
def eggpath(k):
    x0,y0=big(34);P=[(x0,y0),(SPc[0]+NP[0]*26,SPc[1]+NP[1]*26),(MOUTH[0]-14,MOUTH[1]+16),(262,150)];u=1-k;c=(u**3,3*u*u*k,3*u*k*k,k**3);return sum(a*p[0] for a,p in zip(c,P)),sum(a*p[1] for a,p in zip(c,P))
# ------------------------------------------------ a little wooden hatch in the surface
def _hatch(S):
    w,h=int(26*S),int(34*S);o=[]
    for op in(0,1):
        a=np.zeros((h+8,w+8,4),np.uint8);yy,xx=np.mgrid[0:h+8,0:w+8].astype(float);xx-=(w+8)/2-.5;yy-=4;hw=w/2
        ins=lambda g:(np.abs(xx)<hw-g)&(yy<h-g*.4)&(np.where(yy<hw,np.hypot(xx,yy-hw)<hw-g,True))
        k=ins(-2);a[k]=(20,8,16,255);k=ins(0);v=.55-.012*xx/S-.006*yy/S;a[k,:3]=R_(cv2.resize(v,(W,H)) if 0 else np.pad(v,((0,H-h-8),(0,W-w-8))),hx('6a4a34 96704c c49c6c e4c490 f8e4b8'),.8)[:h+8,:w+8][k];k=ins(3.2*S);a[k]=(20,8,16,255);k=ins(3.2*S+1)
        if op:a[k,:3]=(18,6,20);g=k&(np.hypot(xx,yy-h*.6)<w*.6);a[g,:3]=(120,60,20);g=k&(np.hypot(xx,yy-h*.7)<w*.4);a[g,:3]=(250,190,80)
        else:
            pl=np.floor((xx+hw)/(5.2*S));v=.52+.10*(pl%2)+.05*np.sin(yy*1.1/S+pl*2)-.006*yy/S-.010*xx/S;a[k,:3]=R_(np.pad(v,((0,H-h-8),(0,W-w-8))),hx('0a2c50 124a7c 1e6ea8 3a94cc 74bce4 b8e4f8'),.8)[:h+8,:w+8][k];e=k&(((xx+hw)%(5.2*S))<1);a[e,:3]=(8,30,60)
            for y0 in(.34,.74):e=k&(np.abs(yy-h*y0)<1.6*S);a[e,:3]=(52,44,60);e=k&(np.abs(yy-h*y0+1*S)<.6);a[e,:3]=(150,146,166)
            e=np.hypot(xx-w*.22,yy-h*.56)<2.6*S;a[e,:3]=(90,40,6);e=np.hypot(xx-w*.22,yy-h*.56)<1.9*S;a[e,:3]=(255,206,80)
        o.append(a)
    return o
_HT={}
def hatch(im,x,y,na,S,op,sh=0.):
    if S not in _HT:_HT[S]=_hatch(S)
    a=_HT[S][1 if op>.5 else 0];rot=-(math.degrees(na)+90)+sh;put(im,a[...,:3],a[...,3]>0,x,y,1.,rot)
    if op>.5:                                   # the leaf, swung aside
        b=_HT[S][0];m=b[...,3]>0;w=b.shape[1];n=max(3,int(w*.42));c=cv2.resize(b,(n,b.shape[0]),interpolation=0);tx,ty=-math.sin(na),math.cos(na);put(im,(c[...,:3]*.8).astype(np.uint8),c[...,3]>0,x-tx*w*.66,y-ty*w*.66,1.,rot)
# ------------------------------------------------ scan screen
UP=hx('0a0705 241810 48321e 745434 a67e50 d4ac78 f4d8a8 fff6e0');UC=(150,258)
def _us():
    dx,dy=X_-UC[0],Y_-UC[1];d=sd(dx/1.02,dy/1.02);n1,n2,n3=_N1[60:60+H,80:80+W],_N2[60:60+H,:W],_N3[100:100+H,60:60+W];r=np.hypot(X_-150,Y_+60);sp=np.clip(np.abs(n1*.75+.4*n2),0,2.2)
    v=.20+.13*sp+.05*n3+.05*np.sin(r*.16+2*n3)*(sp>.5);o=d>0;v=np.where(o,.30+.15*sp+.05*n3+.10*(d>36)*np.clip((d-36)/20,0,1),v);e=np.abs(d)<2.2;v=np.where(e,.60+.16*sp,v);v=np.where((d>-13)&(d<-2),v+.05,v);a=np.degrees(np.arctan2(X_-150,Y_+60));f=(np.abs(a)<27.5)&(r>112)&(r<560);v=v*(1-.00045*np.abs(Y_-250))
    return v,f,sp,r
UV,UF,USP,UR=_us();URP=np.array([(UC[0]+1.02*p[0],UC[1]+1.02*p[1]) for p in RP])
def usraw(on,extra=None,t=0.,S_=None):
    """on[i] 0..1 how far bubble i has popped"""
    v=UV+.022*np.roll(_N1[:H,:W],int(t*9)*7,0)
    L=[(URP[i][0],URP[i][1],RR[i]*1.02*k,k) for i,k in enumerate(on) if k>0.02]+(list(extra) if extra else [])
    for x,y,r,k in L:
        r=r*(1+.35*math.sin(min(1,k)*math.pi)*(k<1));R=int(r+4);x0,x1,y0,y1=int(max(0,x-R)),int(min(W,x+R+1)),int(max(0,y-R)),int(min(H,y+R*2.4));xx,yy=grid(x0,x1,y0,y1);d=np.hypot(xx-x,yy-y);s=v[y0:y1,x0:x1];q=USP[y0:y1,x0:x1]
        k2=(np.abs(xx-x)<r*.7)&(yy>y)&(d>r);s[k2]+=.10*(1-np.clip((yy-y-r)/(r*1.4),0,1))[k2];k2=d<r+2.2;s[k2]=(.52+.20*q+.16*(yy-y)/r)[k2];k2=d<r;s[k2]=(.03+.03*q)[k2]
    im=ramp(np.clip(v,0,.99),UP,.9);im[~UF]=(12,9,10);return im
def usscreen(t,on,eg=0.,extra=None):
    im=usraw(on,extra,t);e=np.abs(UR-112)<1.2;im[e&(np.abs(X_-150)<56)]=(120,90,60)
    if eg>0:
        for i in range(24):
            q=cl(eg*1.6-R0[i][0]*.6)
            if q>0:x,y=URP[i];egg(im,x+math.cos(RE[i])*RR[i]*.4,y+math.sin(RE[i])*RR[i]*.4,2.9*q,t,q)
    for j in range(12):y=126+j*30;im[y:y+1,272:277+(j%4==0)*4]=(150,120,84)
    for j in range(16):im[380-j*7:386-j*7,20:26]=UP[min(7,j//2)]
    return im
# ------------------------------------------------ close view: the row under the surface
MS=2.7;MC=(172.,322.);MB=tex(MS,*MC)[0]
MP=np.array([(MC[0]+MS*p[0],MC[1]+MS*p[1]) for p in RP]);MI=[i for i in range(24) if -30<MP[i][0]<330 and -20<MP[i][1]<300];ML=[i for i in range(24) if -30<MP[i][0]<330 and i not in MI and MP[i][1]<560]
_c=[]
for i in range(150):
    j=MI[i%len(MI)];_c.append((MP[j],R0[i%240][0]*6.283,R0[i%240][1],R0[i%240][2],R0[i%240][3]))
VP=[np.array([(MC[0]+MS*p[0],MC[1]+MS*p[1]) for p in v]) for v in VES]
def macro(t,k,am,ins,stop=0.,ghost=0.):
    """k growth of the row 0..1, am amount of amber, ins amount of blue 0..1"""
    im=MB.copy()
    # blood ticking through the vessels
    for j,P in enumerate(VP[:3]):
        for i in range(10):u=(t*.42+i/10+j*.3)%1;q=P[int(u*(len(P)-1))];r=(3.4,2.4,2.2)[j];bead(im,q[0]+3*math.sin(i*2.+t),q[1]+3*math.cos(i*3.),r,hx('5a0414 a01424 dc3a40 ff8c78'))
    for i in ML:bub(im,*MP[i],RR[i]*MS,t,RE[i])
    for n,i in enumerate(MI):
        x,y=MP[i];tr=math.sin(t*5.2+n*1.3);r=RR[i]*MS*lp(.34,1.,cl(k*1.15-.05*(n%3)))
        if ghost>0 and 60<x<270 and n%2==0:
            for a in np.arange(0,6.283,.30):
                g=(a+t*.25);X0,Y0=x+math.cos(g)*44*lp(.6,1,ghost),y+math.sin(g)*44*lp(.6,1,ghost)
                if 0<X0<W-3 and 0<Y0<H-3:cv2.line(im,(int(X0),int(Y0)),(int(x+math.cos(g+.15)*44*lp(.6,1,ghost)),int(y+math.sin(g+.15)*44*lp(.6,1,ghost))),(255,246,210),2)
        r*=1+.045*max(0,tr)*(1-stop);bub(im,x,y,r,t,RE[i]+.3*math.sin(t*1.4+i),1.,dim=.8*stop)
    # blue insulin leaves the vessel and docks on the rims
    N=int(46*ins)
    for i in range(N):
        (q,a,b,e,f)=_c[(i*7+3)%150];u=(t*.55+b)%1;P=VP[i%3];s=P[int((.25+.7*e)*(len(P)-1))];tx,ty=q[0]+math.cos(a)*33,q[1]+math.sin(a)*33;m=ss(u,0,.7);x,y=lp(s[0],tx,m)+9*math.sin(u*7+f*6)*(1-m),lp(s[1],ty,m)+6*math.cos(u*6+e*6)*(1-m);bead(im,x,y,5.4,BLB,True,t*.8+i)
        if u>.7:glow(im,tx,ty,18,(255,196,70),1.6*(1-u)/.3)
    # amber hormone fills the ground between them
    N=int(130*am)
    for i in range(N):
        q,a,b,e,f=_c[i];u=min(1,(am*150-i)/26.);R=30+95*b*ss(u,0,1);x=q[0]+math.cos(a)*R*1.05+5*math.sin(t*1.7+f*6);y=q[1]+abs(math.sin(a))*R*(1 if b>.25 else math.copysign(1,math.sin(a)))+5*math.cos(t*1.5+e*6)
        if sd((x-MC[0])/MS,(y-MC[1])/MS)>4 if 0 else True:
            if 0<=x<W and 0<=y<H and MD[int(y),int(x)]>3 and ((MP[MI]-np.array([x,y]))**2).sum(1).min()>30**2:bead(im,x,y,4.2+2.*e,AMB)
    return im
MD=tex(MS,*MC)[1]
# ------------------------------------------------ very close: one egg at a shut door
XS=5.2;XC=(138-XS*(SP[0]-NP[0]*17),262-XS*(SP[1]-NP[1]*17));XB=tex(XS,*XC)[0]
def shut(t,t0):
    im=XB.copy();q=t-t0;b=abs(math.sin(q*6.2))**3;x,y=XC[0]+XS*(SP[0]-NP[0]*(18-2.6*b)),XC[1]+XS*(SP[1]-NP[1]*(18-2.6*b))
    for i in(-2,-1,1,2):
        p=RP[(D_+i)%24];bub(im,XC[0]+XS*p[0],XC[1]+XS*p[1],RR[(D_+i)%24]*XS*.95,t,RE[(D_+i)%24],dim=.4)
    bub(im,x,y,58,t,NA+.05*math.sin(t*3),1.,dim=.1,wob=.012*b);n=8.5
    hatch(im,XC[0]+XS*(SP[0]+NP[0]*n)+1.2*b*math.sin(t*50),XC[1]+XS*(SP[1]+NP[1]*n),NA,3.,0.);return im
# ------------------------------------------------ calendar leaf
def leaf(im,x,y,big_,small,s=1.,rot=0.,hc=(150,60,40),w=92,h=96):
    a=np.zeros((h,w,3),np.uint8);a[:]=(250,242,224);a[(TQ[:h,:w]>.7)]=(240,228,204);a[:26]=hc;a[24:26]=tuple(int(q*.5) for q in hc);cv2.rectangle(a,(0,0),(w-1,h-1),(34,14,26),2)
    for q in(-20,20):cv2.rectangle(a,(w//2+q-3,2),(w//2+q+3,12),(250,242,224),-1);cv2.rectangle(a,(w//2+q-1,0),(w//2+q+1,9),(34,14,26),-1)
    txt(a,(w//2,26+(h-26)//2-(8 if small else 0)),big_,VT(48),(40,18,30),'mm')
    if small:txt(a,(w//2,h-17),small,VT(32),(130,70,60),'mm')
    m=np.ones((h,w),bool);put(im,np.zeros_like(a)+np.array([16,8,14],np.uint8),m,x+4,y+6,s,rot,.5);put(im,a,m,x,y,s,rot)
# ------------------------------------------------ table top with props
_n9=noise(H,W,14,9)
TOP=ramp(np.clip(.60+.06*_n9+.03*_N1[:H,:W]+.10*(np.abs(np.sin((X_*.8+Y_*.5)*.022+1.6*_n9))<.05)-.0005*(Y_-200)-.0004*X_,0,.99),hx('5a3426 8a5438 b87850 d89c70 ecc096 f8dcb8 fff0d8'),.9)
def stickim(lines=1):
    a=np.zeros((70,250,4),np.uint8);yy,xx=np.mgrid[0:70,0:250].astype(float);yy-=35
    def rr(x0,x1,h,r):dx=np.maximum(np.maximum(x0+r-xx,xx-(x1-r)),0);dy=np.maximum(np.abs(yy)-(h-r),0);return np.hypot(dx,dy)<r
    k=rr(2,248,21,14);a[k]=(30,20,36,255);k=rr(4,246,19,13);a[k,:3]=R_(np.pad(.74-.012*yy-.0*xx,((0,H-70),(0,W-250))),hx('8a94a8 b0bccc d2dce6 eef4f8 ffffff'),.8)[:70,:250][k];k=rr(170,246,19,13);a[k,:3]=R_(np.pad(.62-.016*yy,((0,H-70),(0,W-250))),hx('0e5460 18707c 2a8e96 48aaac 9cdad2'),.8)[:70,:250][k]
    k=rr(48,122,12,5);a[k,:3]=(60,60,84);k=rr(50,120,10,4);a[k,:3]=(250,246,236)
    for j in range(lines):x=70+j*26;k=(np.abs(xx-x)<3)&(np.abs(yy)<9);a[k,:3]=(206,40,96)
    return a
ST1,ST2=stickim(1),stickim(2)
def tick(v,x,y,k,s=1.):
    if k<=0:return
    P=np.array([(x-17*s,y),(x-5*s,y+13*s),(x+19*s,y-16*s)]);q=[P[0],P[0]+(P[1]-P[0])*cl(k*2),P[1]+(P[2]-P[1])*cl(k*2-1)];q=[np.array(q[:3 if k>.5 else 2],np.int32)];cv2.polylines(v,q,False,(16,40,30),int(11*s));cv2.polylines(v,q,False,(84,220,136),int(6*s))
def testsc(t,t0):
    im=TOP.copy();a=ST1;y=lp(-60,232,ss(t,t0-.05,t0+.16));r=-24+2*math.sin(t*2.2);put(im,np.zeros_like(a[...,:3])+np.array([60,26,18],np.uint8),a[...,3]>0,156,y+9,1.,r,.6);put(im,a[...,:3],a[...,3]>0,150,y,1.,r);return im
NK=pk('neck')['f'][0];TBE=pk('tube');_nn=np.array(NK['names']+[''])[NK['pid']] if 'names' in NK else None
def thy(t,t0):
    im=TOP.copy();im=(im*np.array([.50,.62,.70])).astype(np.uint8);m=NK['m'];s=np.roll(np.roll(m,9,0),7,1)&~m;im[s]=(im[s]*.5).astype(np.uint8);im[m]=NK['im'][m]
    k=_nn=='thy'
    if k.any():
        w=(.5+.5*math.sin(t*6))*.35;im[k]=np.clip(im[k]*(1+.35*w)+np.array([40,24,0])*w,0,255).astype(np.uint8)
    q=ss(t,t0+.10,t0+.34);b=TBE['im'].copy();mm=TBE['m'];h,wd=mm.shape;yy=np.mgrid[0:h,0:wd][0];pi=TBE['pid']
    lv=lp(h,h*.45,ss(t,t0+.25,t0+.75));f=mm&(yy>lv)&(yy<h*.965)&(cv2.erode(mm.astype(np.uint8),np.ones((9,9)))>0);g=(b@np.array([.3,.59,.11]))/255.;c=hx('3a0410 6c0a1c a01828 cc3038 ee6a60 ffb0a0')[np.clip((g*5.2),0,5).astype(int)];b[f]=c[f]
    sc=.52;x=lp(360,232,q);put(im,np.zeros_like(b)+np.array([20,10,20],np.uint8),mm,x+6,258,sc,-9,.5);put(im,b,mm,x,250,sc,-9+2*math.sin(t*3));return im
# ------------------------------------------------ food: a plate, a bowl of leaves, a glass of water, from above
def dish(im,x,y,r,rim='white'):
    p=hx('5a5a74 8c90a8 bcc2d0 e0e4ea f8f8f8 ffffff');d=np.hypot(X_-x,Y_-y);k=np.hypot(X_-x-7,Y_-y-10)<r;im[k]=(im[k]*.55).astype(np.uint8);k=d<r+1.6;im[k]=(40,24,40);k=d<r;lt=((X_-x)*.55+(Y_-y)*.7)/r;v=.70-.14*lt+.22*np.exp(-((d-r*.93)/2.2)**2)-.20*np.exp(-((d-r*.76)/2.4)**2)+.16*lt*(d>r*.7)*(d<r*.8);im[k]=ramp(np.clip(v,0,.99),p,.8)[k]
def blobs(im,L):
    for x,y,rx,ry,rot,p in L:
        a=math.radians(rot);u=(X_-x)*math.cos(a)+(Y_-y)*math.sin(a);w=-(X_-x)*math.sin(a)+(Y_-y)*math.cos(a);d=np.hypot(u/rx,w/ry);k=np.hypot((u-1.5)/rx,(w-2.5)/ry)<1.05;im[k]=(im[k]*.6).astype(np.uint8);k=d<1+1.2/min(rx,ry);im[k]=(26,14,16);k=d<1;v=.62-.30*((X_-x)*.5/rx+(Y_-y)*.7/ry)-.18*d*d+.05*_N1[:H,:W];im[k]=ramp(np.clip(v,0,.99),p,.8)[k]
def _food():
    im=ramp(np.clip(.55+.10*np.sin(X_*.42)*np.sin(Y_*.42)+.05*_N1[:H,:W]+.05*_n9,0,.99),hx('0e4450 186470 2a848c 4aa4a6 86c8c2 c8ece2'),.9);r=np.random.default_rng(4)
    LE=hx('0a2c12 16501c 2a7a28 4aa43a 86cc5c c8f09c');TM=hx('4a0808 8c1410 cc2c1c f05a38 ffa078');FI=hx('5a2414 944a28 c87a48 e8a870 f8d0a0 fff0d4');RI=hx('6a4a24 a07a44 ceaa6c ecd29c fcf0cc');CU=hx('2a5a20 5a9a3c 9ed070 d8f4b4 f8ffe4')
    dish(im,150,196,92);L=[]
    for i in range(26):a=r.uniform(1.75,4.55);q=r.uniform(8,60);L.append((150+math.cos(a)*q-4,196+math.sin(a)*q,r.uniform(11,17),r.uniform(6,9),r.uniform(0,180),LE))
    for i in range(6):a=r.uniform(2.0,4.3);q=r.uniform(20,52);L.append((146+math.cos(a)*q,196+math.sin(a)*q,7.5,7.5,0,TM))
    for i in range(4):a=r.uniform(2.0,4.3);q=r.uniform(18,50);L.append((146+math.cos(a)*q,196+math.sin(a)*q,8,7,r.uniform(0,90),CU))
    L.append((186,160,38,17,-38,FI))
    for i in range(3):L.append((178+i*9,167-i*8,2,12,-38,FI[2:]))
    for i in range(60):a=r.uniform(.1,1.5);q=r.uniform(8,56)*1.;L.append((153+math.cos(a)*q,202+math.sin(a)*q*.95,3.6,2.,r.uniform(0,180),RI))
    blobs(im,L);dish(im,72,366,56);L=[]
    for i in range(20):a=r.uniform(0,6.3);q=38*math.sqrt(r.uniform(0,1));L.append((72+math.cos(a)*q,366+math.sin(a)*q,r.uniform(9,12),r.uniform(8,10),0,(TM,CU,FI,LE)[i%4]))
    blobs(im,L);x,y=226,340;d=np.hypot(X_-x,Y_-y);k=np.hypot(X_-x-8,Y_-y-12)<40;im[k]=(im[k]*.6).astype(np.uint8);k=d<41;im[k]=(24,30,50);k=d<39;im[k]=ramp(np.clip(.8-.2*((X_-x)*.5+(Y_-y)*.7)/39,0,.99),hx('7ab0c8 b0dae8 e4f8fc ffffff'),.8)[k];k=d<33;im[k]=ramp(np.clip(.5+.25*((X_-x)*.5+(Y_-y)*.7)/33+.06*np.sin(d*.7),0,.99),hx('2a7ea4 4aa4c8 86ccE4 c8eefa ffffff'.lower()),.8)[k];return im
FOOD=_food()
# ------------------------------------------------ promenade for the walk
def _prom():
    im=np.zeros((H,W*2,3),np.uint8);xx,yy=np.meshgrid(np.arange(W*2),np.arange(H));n=np.concatenate([_n9,_n9[:,::-1]],1);t9=np.tile(B8+.5,(H//8+1,W*2//8+1))[:H,:W*2];pa=lambda v,p:p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+(t9-.5)*.85),0,len(p)-1).astype(int)]
    im[:]=pa(yy/250.*.9+.06*n,hx('3c9cd0 64b8dc 94d2e4 c4e6e4 f2ecd0 fed8a4'));k=yy>=236;w=np.sin(yy*1.6+2*np.sin(xx*2*math.pi/75+yy*.3));im[k]=pa(.55-.004*(yy-236)+.14*(w>.72)+.05*n,hx('0c5a6c 187c8c 2c9ca6 58bcbc 94dcd2 dcfaf0'))[k]
    k=yy>=336;im[k]=pa(.60+.05*n-.0016*(yy-336)-.18*((xx-(yy-336)*.5)%60<1.6)-.18*(np.abs((yy-336)%34)<1.4),hx('7a4c34 a87450 cc9c70 e8c498 f8e2c0'))[k];k=(yy>=330)&(yy<337);im[k]=(250,236,210);k=(yy>=337)&(yy<339);im[k]=(96,56,40)
    for x in range(0,W*2,50):im[286:331,x+4:x+9]=(248,240,226);im[286:331,x+9:x+11]=(150,130,130)
    im[284:289]=(255,250,238);im[289:291]=(140,120,124);im[304:307]=(248,240,226);return im
PROM=_prom()
# ------------------------------------------------ tablet and its strip
TBP=hx('5a4a1c 94802e c8b048 ecd874 fcf0ac fffce0 ffffff')
def pill(im,x,y,r,rot=0.,sh=True,p=None,m=None):
    p=TBP if p is None else p;xx,yy=X_[:im.shape[0],:im.shape[1]],Y_[:im.shape[0],:im.shape[1]];x0,x1,y0,y1=int(max(0,x-r-6)),int(min(im.shape[1],x+r+16)),int(max(0,y-r-6)),int(min(im.shape[0],y+r+22))
    if x1<=x0 or y1<=y0:return
    xx,yy=grid(x0,x1,y0,y1);s=im[y0:y1,x0:x1];q=TQ[y0:y1,x0:x1];e=.80;th=r*.30
    if sh:k=np.hypot(xx-x-r*.12,(yy-y-th-r*.18)/e)<r*1.04;s[k]=(s[k]*.55).astype(np.uint8)
    k=(np.hypot(xx-x,(yy-y)/e)<r+1.6)|(np.hypot(xx-x,(yy-y-th)/e)<r+1.6)|((np.abs(xx-x)<r+1.6)&(yy>y)&(yy<y+th));s[k]=(50,28,16);lt=((xx-x)*.5+(yy-y)*.7)/r;P=lambda v:p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+(q-.5)*.8),0,len(p)-1).astype(int)]
    k=(np.hypot(xx-x,(yy-y-th)/e)<r)|((np.abs(xx-x)<r)&(yy>y)&(yy<y+th));s[k]=P(.40-.25*(xx-x)/r)[k];d=np.hypot(xx-x,(yy-y)/e)/r;k=d<1;s[k]=P(.70-.20*lt-.22*np.clip((d-.80)/.2,0,1)*np.sign(lt)+.02*np.sin(xx*3))[k];k=(np.hypot((xx-x+r*.42)/(r*.28),(yy-y+r*.36)/(r*.10))<1);s[k]=(255,255,255)
# ------------------------------------------------ score board
def hud(v,t,n,t0=-9.,col=GO,hit=9.):
    y=int(lp(-60,20,ss(t,t0,t0+.18)));x,w,h=12,246,42;a=max(0,y);b=y+h
    if b<=4:return
    v[a+3:b+3,x+3:x+w+3]=(v[a+3:b+3,x+3:x+w+3]*.35).astype(np.uint8);v[a:b,x:x+w]=(250,240,222);v[a+2:b-2,x+2:x+w-2]=(20,44,40)
    if y>=0:
        x2=x+w-44;txt(v,(x+10,y+h//2+1),'EGGS RELEASED',VT(32),(252,242,222),'lm');g=n>0;s=int(3*math.exp(-hit*9)) if hit>=0 else 0;v[y+3-s:y+h-3+s,x2-s:x+w-3+s]=(60,170,104) if g else (206,60,40);v[y+3-s:y+5-s,x2-s:x+w-3+s]=(170,240,190) if g else (255,150,120);txt(v,(x2+21,y+h//2+1),str(n),VT(48),(255,255,246),'mm',(16,20,24))
