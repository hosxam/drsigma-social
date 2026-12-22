"""A boy says it is his stomach. The lamp over his bed shows what is really happening."""
import sys;sys.path.insert(0,'/home/claude/px/vid/twistedlamp')
from scen import *
import people as PP
C,DUR=cues('twistedlamp',dict(says=('he says',0,-.04),bec=('because',0,-.08),why=('why does',0,-.06),pain=('the pain',0,-.08),came=('it came',0,-.08),vom=('and he',0,-.05),hang=('a testicle',0,-.08),like=('like a',0,-.10),blood=('all its',0,-.08),ton=('tonight',1,-.08),one=('one turn',0,-.04),two=('then another',0,-.04),veins=('the soft',0,-.08),inn=('blood comes',1,-.08),cant=('but cant',0,-.05),swell=('it swells',0,-.06),art=('then the',0,-.08),every=('every twist',0,-.08),sits=('the testicle',0,-.08),side=('and lies',0,-.05),tor=('thats torsion',0,-.08),after=('after about',0,-.08),four=('four',0,-.03),dam=('the damage',0,-.05),later=('later than',0,-.06),still=('still go',0,-.06),scan=('get a',0,-.08),can=('a scan can',0,-.06),flow=('in a cord',0,-.05),queue=('and the',0,-.08),call=('call the',0,-.08),thea=('in theater',0,-.08),unt=('untwisted',0,-.05),stitch=('and stitch',0,-.06),other=('and the other',0,-.08),because2=('because it',0,-.05),end=('hes fourteen',1,-.08),tell=('tell him',0,-.05),this=('this is',0,-.10),loud=('you say',0,-.05)),tail=1.0)
c=C;PI2=2*math.pi;CYN=(50,150,220);SD=-1            # SD: the painful side is his left, on the viewer's right, all the way through
LIT,DRK=split_light(room(),120,112);WALLP=wallbg();WL,WD=split_light(WALLP,150,250);ANA=anat();THE=theatre();WAI=waiting();ENT=entrance();MOM=mother()
FOLD,HURT,SHY,VOM,UP=[pk(n) for n in('fold','hurt','shy','vom','up')];BOY=PP.Man('bust')
FBG=cv2.GaussianBlur(cv2.resize(LIT[60:320,110:260],(W,H)),(0,0),6);FBG=(np.floor((FBG*.62+BB[...,None]*22)/18)*18).clip(0,255).astype(np.uint8)
# ---------------------------------------------------------------- what the cord is doing
def phi(t):
    if t>=c['unt']:return 2*PI2*(1-ss(t,c['unt'],c['unt']+.62))
    a=ss(t,c['one']+.02,c['one']+.62);b=ss(t,c['two']+.02,c['two']+.56);return PI2*(a+b+.05*math.sin((t-c['one']-.62)*16)*math.exp(-max(0,t-c['one']-.62)*7)*(t>c['one']+.62)*(t<c['two'])+.06*math.sin((t-c['two']-.56)*16)*math.exp(-max(0,t-c['two']-.56)*6)*(t>c['two']+.56))
def st(t):
    """pinch of veins, pinch of artery, swelling, congestion, dusk"""
    u=c['unt'];pv=ss(t,c['veins']+.35,c['inn']-.1);pa=ss(t,c['art']+.15,c['art']+.75);sw=ss(t,c['swell']-.05,c['art']+.1);cg=ss(t,c['cant'],c['art']-.05);dd=ss(t,c['after']+.2,c['dam']+.5)
    if t>=u:k=ss(t,u+.12,u+.6);pv*=1-k;pa*=1-k;dd=1-ss(t,u+.25,u+.55);cg=1-ss(t,u+.5,u+.95);sw=1-.7*ss(t,u+.5,u+1.3)
    return pv,pa,sw,cg,dd
_T=np.arange(0,DUR+1,.02);_S=np.array([st(x)[:2] for x in _T]);_FA=np.cumsum(1.9*(1-_S[:,1])*(1+.5*np.maximum(0,np.sin(_T*7.5)))*.02);_FV=np.cumsum(1.5*(1-_S[:,0])*.02)
fa=lambda t:float(np.interp(t,_T,_FA));fv=lambda t:float(np.interp(t,_T,_FV))
power=lambda t:1-st(t)[1]
def organ(im,t,x=150,y0=36,y1=286,k=1.45,healthy=False,phase=None,tilt=0.,lift=None,side=None,wob=0.,s=None,cf=True):
    p=0. if healthy else phi(t) if phase is None else phase;pv,pa,sw,cg,dd=(0,0,0,0,0) if healthy else (s or st(t));L=(16*k*p/(2*PI2)) if lift is None else lift;a=.035*math.sin(t*2.1+x)+wob;A=(x,y0,0);R=y1-y0-L;E=(x+R*math.sin(a),y0+R*math.cos(a),0);B=Buf()
    if cf:cuff(B,A,k*.92)
    cord(B,A,E,p,k*.92,pv,pa,sw,fa(t),fv(t),dd,bend=2*math.sin(t*1.3));gland(B,E,p*(1 if side is None else 1),tilt-a,k,sw,cg,dd,SD if side is None else side,.05*math.sin(t*1.7));m=B.draw(im);return E,m
def pendant(im,t,x=150,y0=34,L=190,k=1.6,p=None,on=None,a=0.,lift=None,glowr=110):
    p=phi(t) if p is None else p;on=power(t) if on is None else on;l=(16*k*abs(p)/(2*PI2)) if lift is None else lift;A=(x,y0,0);R=L-l;E=(x+R*math.sin(a),y0+R*math.cos(a),0);B=Buf();cable(B,A,E,p,k*.82);cc=lamp(B,E,p,on,k,tilt=-a);B.draw(im,7);rose(im,x,y0-6,k*.8);glow(im,cc,on,glowr);return E,cc
def flick(t,rate=1.):return 1-.55*(math.sin(t*41)*math.sin(t*17+1)>.45)*rate
def bedroom(t,boy,mom=None,on=1.,a=0.,p=0.,bx=126,mx=244,dx=0,dy=0,behind=None):
    im=blend(LIT,DRK,on).copy()
    if mom is not None:
        m=MOM[mom] if isinstance(mom,int) else mom;put(im,(m['im']*(.45+.55*on)).astype(np.uint8),m['m'],mx,276,.80)
    if boy is not None:
        k=(((X-bx-2)/64.)**2+((Y-478)/11.)**2<1)&(RIM<.7);im[k]=(im[k]*.45).astype(np.uint8);put(im,(boy['im']*np.array([1.04,.97,.86])*(.42+.58*on)+np.array([0,2,12])*(1-on)).clip(0,255).astype(np.uint8),boy['m'],bx+dx,322+dy,.80)
    A=(120,20,0);R=44-6*abs(p)/PI2;E=(120+R*math.sin(a),20+R*math.cos(a),0);B=Buf();cable(B,A,E,p,.75);cc=lamp(B,E,p,on,.76,tilt=-a);B.draw(im,7);rose(im,120,18,.7);glow(im,cc,on,58);dust(im,t,on);return im
def dust(im,t,on=1.):
    if on<.3:return
    for i in range(20):
        x=int((i*47+9*math.sin(t*.7+i)+t*5)%200+20);y=int((i*83+t*8)%260+120);im[y,x]=(255,236,180)
def kf(t,*q):return keys(t,list(q))
def bucket(v,x,y,s=1.):
    ol=(12,10,24);P=lambda q:np.array([(x+a*s,y+b*s) for a,b in q]).round().astype(np.int32)
    cv2.fillPoly(v,[P([(-37,0),(37,0),(28,66),(-28,66)])],ol);bx=P([(-34,2),(34,2),(26,63),(-26,63)]);m=np.zeros(v.shape[:2],np.uint8);cv2.fillPoly(m,[bx],1);m=m>0;h,w=m.shape;xx=np.arange(w)[None]*np.ones((h,1));b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];q=np.clip(.70-.011*(xx-x)/s-.25*(np.abs((xx-x)/s+20)<3)*-1,0,.99);im_=ramp(q,hx('5a1a2a 8c2a3c bc4450 e0706c f6a494 ffd8c8'),.8) if v.shape[:2]==(H,W) else None;v[m]=im_[m];cv2.ellipse(v,(int(x),int(y+1)),(int(37*s),int(11*s)),0,0,360,ol,-1);cv2.ellipse(v,(int(x),int(y+1)),(int(34*s),int(8*s)),0,0,360,(74,22,38),-1);cv2.ellipse(v,(int(x),int(y+1)),(int(36*s),int(10*s)),0,0,180,(246,170,156),2)
# ---------------------------------------------------------------- instruments
def dial(v,t,h,x,y,r=30,a=1.):
    """hours since it began: green, then red from four to six"""
    y=int(lp(-r-20,y,a));ol=(8,8,16)
    if y<-r:return
    cv2.circle(v,(x+3,y+4),r+4,(4,6,8),-1) if 0 else None;cv2.circle(v,(x,y),r+5,ol,-1);cv2.circle(v,(x,y),r+3,(150,164,172),-1);cv2.circle(v,(x,y),r+1,(10,24,30),-1);ang=lambda q:-225+270*cl(q/8)
    for lo,hi,col in((0,4,(60,200,140)),(4,6,(250,150,50)),(6,8,(226,40,56))):
        c_=col if h>=lo else tuple(int(q*.42) for q in col);cv2.ellipse(v,(x,y),(r-3,r-3),0,ang(lo)+2,ang(hi)-2,c_,max(4,r//6))
    for i in range(9):b=math.radians(ang(i));cv2.line(v,(int(x+math.cos(b)*(r-1)),int(y+math.sin(b)*(r-1))),(int(x+math.cos(b)*(r-4-r//8)),int(y+math.sin(b)*(r-4-r//8))),(236,240,240),1)
    b=math.radians(ang(h));q=(int(x+math.cos(b)*(r*.62)),int(y+math.sin(b)*(r*.62)));cv2.line(v,(x,y),q,ol,5);cv2.line(v,(x,y),q,(255,244,220),2);cv2.circle(v,(x,y),max(3,r//9),(255,244,220),-1);col=(60,230,160) if h<4 else (255,170,70) if h<6 else (255,80,90)
    txt(v,(x,y+int(r*.62)),str(int(h+.02)),VT(32),col,'mm',ol);txt(v,(x,y-int(r*.34)),'HOURS',SK,(170,200,204),'mm')
def turnarrow(v,x,y,rx_,ry_,q,n=1):
    if q<=.10:return
    a0,a1=200,200-330*q;P=[(x+n*rx_*math.cos(math.radians(a)),y-ry_*math.sin(math.radians(a))) for a in np.linspace(a0,a1,30)];P=np.array(P).round().astype(np.int32);cv2.polylines(v,[P],False,(30,14,10),7);cv2.polylines(v,[P],False,(255,214,90),4);d=P[-1]-P[-4];d=d/(np.linalg.norm(d)+1e-6);nn=np.array([-d[1],d[0]]);tip=P[-1]+d*12;T=np.array([tip,P[-1]+nn*9,P[-1]-nn*9]).round().astype(np.int32);cv2.fillPoly(v,[T],(255,214,90));cv2.polylines(v,[T],True,(30,14,10),2)
def dashes(v,x0,x1,y,col=(255,226,110)):
    for x in range(int(x0),int(x1),9):cv2.line(v,(x,y),(x+4,y),(20,10,16),4);cv2.line(v,(x,y),(x+4,y),col,2)
def uparrow(v,x,y0,y1,col=(255,226,110)):
    if y0-y1<8:return
    P=np.array([(x-3,y0),(x+3,y0),(x+3,y1+10),(x+9,y1+10),(x,y1),(x-9,y1+10),(x-3,y1+10)],np.int32);cv2.fillPoly(v,[P],col);cv2.polylines(v,[P],True,(24,12,16),2)
def pulse(v,x,y,t,r=20,col=(255,80,80)):
    for i in range(3):q=(t*1.6+i/3)%1;cv2.circle(v,(int(x),int(y)),int(r+q*34),tuple(int(a*(1-q*.6)) for a in col),2 if q<.6 else 1)
def split(v1,v2,k=1.,x=135):
    """v2 pushes in from the left edge as a leaning panel"""
    e=lp(-60,x,k)+ (np.arange(VH)-240)*-.06;m=np.arange(VW)[None]<e[:,None];o=v1.copy();o[m]=v2[m];d=np.arange(VW)[None]-e[:,None];o[np.abs(d)<3.2]=(14,10,20);o[np.abs(d)<1.6]=(246,241,226);return o
def shiftx(v,dx):return np.roll(v,int(dx),1)
# ---------------------------------------------------------------- stitches
def tissue(im,x0,s=1,seed=5):
    """a strip of the inner wrapping layer the coat is sewn to"""
    d=(X-x0-5*np.sin(Y/31.)-2*np.sin(Y/9.))*s;k=(d>0)&(d<34);v=.62-.014*d+.10*np.sin(d*.9+1.5*np.sin(Y/23.))+.05*noise(H,W,2,seed);q=ramp(np.clip(v,0,.99),hx('4a1420 7a2a34 ae5050 d8867a f2b8a4 ffe2d2'),.8);im[k]=q[k];im[(d>-1.5)&(d<=0)]=(24,6,14);im[(d>=34)&(d<36)]=(24,6,14)
def sew(im,pts,t,t0,dt=.24):
    """each stitch: thread goes in, comes out, is pulled tight"""
    TH=(80,226,232)
    for i,(xa,ya,xb,yb) in enumerate(pts):
        q=cl((t-t0-i*dt)/dt)
        if q<=0:continue
        n=np.linspace(0,min(1,q*1.6),16);P=np.stack([xa+(xb-xa)*n,ya+(yb-ya)*n-(9*(1-.75*ss(q,.6,1)))*np.sin(np.pi*n)],1).round().astype(np.int32);cv2.polylines(im,[P],False,(6,40,54),5);cv2.polylines(im,[P],False,TH,3);cv2.polylines(im,[P-[0,1]],False,(214,255,255),1)
        for x,y in((xa,ya),(xb,yb)):
            if q>.6 or x==xa:cv2.circle(im,(int(x),int(y)),3,(40,8,16),-1);cv2.circle(im,(int(x),int(y)),1,TH,-1)
        if q>=.8:
            for s in(-1,1):cv2.line(im,(int(xb),int(yb)),(int(xb+6),int(yb+s*5-3)),TH,2)
        if q<.95:                                      # curved needle
            x,y=P[-1];N=np.array([(x+15*math.cos(a)-13,y+15*math.sin(a)) for a in np.linspace(-2.2,.2,14)]).round().astype(np.int32);cv2.polylines(im,[N],False,(20,24,36),5);cv2.polylines(im,[N],False,(226,236,244),2)
# ---------------------------------------------------------------- close scenes
def face(t,**k):
    im=FBG.copy();f=BOY.face(**k);m=BOY.m;dy=int(round(2*math.sin(t*2.6)));put(im,(f*np.array([1.05,.97,.86])).clip(0,255).astype(np.uint8),m,150,320+dy,.94);r=np.random.default_rng(6)
    if k.get('pain',0)>.3:
        for i in range(9):
            x,y=int(r.uniform(82,218)),int(r.uniform(128,160)+(t*r.uniform(3,9)+i*3)%14);im[y-2:y+2,x-1:x+1]=(238,222,208);im[y+2,x-1:x+1]=(120,66,44);im[y-1,x-1]=(255,255,255)
    return im
def scanscreen(t):
    """ultrasound of a twisted cord, with a few colour flecks still in it"""
    J=np.zeros((H,W,3),np.uint8);B=Buf();E=(150,292,0);cord(B,(150,40,0),E,2*PI2,1.7,.75,.3,.6,0,0,0,z0=.30,z1=.80,beads=False);gland(B,E,2*PI2,.5,1.25,.6,1,0,SD);m=B.draw(J);g=(J@np.array([.3,.59,.11]))/255.;r=np.random.default_rng(int(t*11));n=cv2.GaussianBlur(r.standard_normal((H,W)).astype(np.float32),(0,0),1.1);n/=n.std();q0=np.random.default_rng(1).standard_normal((H,W)).astype(np.float32);n0=cv2.GaussianBlur(q0,(0,0),2.2);n0/=n0.std();v=np.where(m,.10+1.35*cv2.GaussianBlur(g.astype(np.float32),(0,0),.7)**1.25,.16+.05*n0)+.05*n+.06*n0*m;e=cv2.dilate(m.astype(np.uint8),np.ones((7,7)))>0;v=np.where(e&~m,.52+.08*n,v)
    R_=np.hypot(X-150,Y+130);A_=np.abs(np.arctan2(X-150,Y+130));sec=(R_>168)&(R_<556)&(A_<.40);v=np.where(sec,v*(1-.25*((R_-168)/390)),0);im=ramp(np.clip(v,0,.99),hx('04060a 10161c 242c34 424c56 6a7680 98a4ac c8d2d6 f2f8f8'),.8);im[~sec]=(4,6,10)
    s=np.linspace(0,1,90);k=0
    for i in range(16):                              # flow flecks at the twist
        q=(i/16+t*.34)%1;y=lp(92,262,q);x=150+9*math.sin(q*13+(i%2)*3.1);on=(math.sin(t*7.5+i*.4)>-.35)
        if on:
            c_=(255,92,50) if i%2 else (70,130,255);kk=((X-x)/5.2)**2+((Y-y)/7.5)**2+.35*n<1;im[kk]=c_;kk=((X-x)/2.4)**2+((Y-y)/3.8)**2<1;im[kk]=(255,206,110) if i%2 else (150,214,255)
    for a,b in(((104,84),(196,84)),((196,84),(204,268)),((204,268),(96,268)),((96,268),(104,84))):cv2.line(im,a,b,(230,236,120),1)
    return im
def monitor(v,t):
    ol=(8,10,18);o=np.zeros_like(v);o[:]=(24,30,42);o[(BM[:VH,:VW]>.7)]=(30,38,52);x0,y0,x1,y1=16,112,VW-16,352;cv2.rectangle(o,(x0-8,y0-8),(x1+8,y1+20),ol,-1);cv2.rectangle(o,(x0-6,y0-6),(x1+6,y1+18),(196,206,214),-1);cv2.rectangle(o,(x0-6,y0-6),(x1+6,y0-4),(244,248,250),-1);cv2.rectangle(o,(x0-2,y0-2),(x1+2,y1+2),ol,-1);o[y0:y1,x0:x1]=v[y0:y1,x0:x1];txt(o,(x0+6,y0+6),'BLOOD FLOW',SK,(150,220,220));cv2.circle(o,(x1-6,y1+10),3,(60,230,150) if int(t*3)%2 else (20,90,60),-1)
    for i in range(16):o[y0+20+i*4:y0+24+i*4,x1-12:x1-6]=(255,60+i*22 if i<8 else 0,40) if i<8 else (30,(i-8)*24,255)
    for i in range(4):cv2.rectangle(o,(x0+4+i*18,y1+7),(x0+16+i*18,y1+13),(110,124,140),-1)
    cv2.rectangle(o,(105,372),(165,VH),(120,132,146),-1);cv2.rectangle(o,(105,372),(111,VH),(180,192,204),-1);return o
def phone(t,q):
    im=THE.copy();im=(im*.5).astype(np.uint8);ol=(8,10,18);j=int(round(2*math.sin(t*70)))*(1 if (t*2.2)%1<.55 else 0);cx=150+j;cy=int(lp(620,232,q));I,d=ID_(im)
    d.rounded_rectangle((cx-74,cy-136,cx+78,cy+142),18,fill=(4,8,12));d.rounded_rectangle((cx-76,cy-140,cx+76,cy+138),18,fill=ol);d.rounded_rectangle((cx-73,cy-137,cx+73,cy+135),16,fill=(150,162,176));d.rounded_rectangle((cx-69,cy-133,cx+69,cy+131),13,fill=ol);d.rounded_rectangle((cx-65,cy-128,cx+65,cy+126),10,fill=(14,52,60));d.ellipse((cx-24,cy-96,cx+24,cy-48),fill=(238,190,150),outline=ol);d.pieslice((cx-26,cy-100,cx+26,cy-52),180,360,fill=(40,150,140),outline=ol);d.rectangle((cx-15,cy-70,cx+15,cy-52),fill=(120,214,206),outline=ol);d.pieslice((cx-44,cy-50,cx+44,cy+24),180,360,fill=(40,150,140),outline=ol);d.rectangle((cx-65,cy-13,cx+65,cy+126),fill=(14,52,60));im=np.array(I)
    txt(im,(cx,cy+12),'SURGEON',VT(48) if 0 else VT(32),(246,250,246),'mm');txt(im,(cx,cy+34),'CALLING'+'.'*(1+int(t*5)%3),VT(32),(120,230,200),'mm')
    for i in range(3):r=int(26+((t*1.8+i/3)%1)*40);cv2.circle(im,(cx,cy+86),r,(40,150,110),2)
    cv2.circle(im,(cx,cy+86),24,ol,-1);cv2.circle(im,(cx,cy+86),22,(40,200,120),-1);P=bez([(cx-10,cy+78),(cx-8,cy+92),(cx+2,cy+98),(cx+12,cy+94)],10).round().astype(np.int32);cv2.polylines(im,[P],False,(255,255,255),5);cv2.circle(im,(cx-10,cy+78),4,(255,255,255),-1);cv2.circle(im,(cx+12,cy+94),4,(255,255,255),-1);return im
HOOKCAM=[(0,(150,262,1.12)),(.55,(146,268,1.18))]
def hook(t):
    q=cl((t-.06)/.40);f=FOLD[int(q*13)] if t<.50 else HURT[int(t*7)%8];a=.10*math.sin(t*4.2+.2)*math.exp(-t*.5)+.02*math.sin(t*2);on=flick(t) if .1<t<.75 else 1.;m=0 if t<1 else min(3,int(0+(t-1)*0));im=bedroom(t,f,2 if t<1.1 else 1,on,a);return im
def frame(t):
    t=float(t)
    if t<c['bec']:                                  # night, he folds forward
        im=hook(t);dx,dy=shake(t-.42,6);v,p=view(im,*[a+b for a,b in zip(kf(t,*HOOKCAM,(c['bec'],(140,290,1.42))),(dx,dy,0))]);LB(v,t,.04,c['says']-.05,"HE'S 14",'',None,GOLD);LB(v,t,c['says'],c['bec']-.05,"HE SAYS IT'S",'HIS STOMACH',None,GOLD)
    elif t<c['why']:                                # his eyes slide away
        a=c['bec'];g=ss(t,a+.45,a+.80);b=(t-a-1.35);bl=1-max(0,1-abs(b)/.09);im=face(t,gaze=(lp(0,-4.4,g),lp(0,-2.0,g)),open=(lp(1.05,.86,g)*bl,)*2,pain=.8,brow=.6,mouth=0.,pale=.10);v,p=view(im,*kf(t,(a,(150,236,1.12)),(c['why'],(144,226,1.34))));LB(v,t,a+.30,c['why']-.05,'TOO EMBARRASSED','TO TELL THE TRUTH')
    elif t<c['pain']:                               # up to the lamp
        a=c['why'];tw=.9*ss(t,a+.45,a+.9)-.25*ss(t,a+.95,a+1.2);im=bedroom(t,SHY[6+int(t*5)%6],1,flick(t) if a+.5<t<a+.95 else 1.,.05*math.sin(t*5),tw);v,p=view(im,*kf(t,(a,(140,280,1.30)),(a+.35,(140,270,1.30)),(c['pain'],(126,140,1.85))));LB(v,t,a+.05,c['pain']-.05,'WHY DOES THAT','MATTER TONIGHT?')
    elif t<c['came']:                               # the pair, on a dark plate; one of them hurts
        a=c['pain'];im=ANA.copy();organ(im,t,88,10,226,1.02,True,side=1);h=ss(t,a+.5,a+.8);E,m=organ(im,t,212,10,226,1.02,True,side=SD,wob=.03*h*math.sin(t*38));
        if h>0:
            k=m&(Y>222)&(RIM<.42*h*(.6+.4*math.sin(t*12)));im[k]=np.clip(im[k]*.5+np.array([255,40,50])*.5,0,255)
        v,p=view(im,*kf(t,(a,(150,226,1.12)),(a+.4,(150,226,1.12)),(c['came'],(158,232,1.24))));x,y=p(E[0],E[1]+48)
        if h>0:pulse(v,x,y,t,46)
        LB(v,t,a+.05,c['came']-.05,'THE PAIN IS IN','ONE TESTICLE',(x-10,y+30))
    elif t<c['hang']:                               # sudden, then sick
        a,b=c['came'],c['vom'];
        if t<b:q=cl((t-a-.10)/.2);im=bedroom(t,FOLD[int(q*13)] if q<1 else HURT[int(t*9)%8],None,flick(t) if t<a+.5 else 1.,.12*math.sin(t*6));sh=shake(t-a-.25,9);v,p=view(im,*[i+j for i,j in zip(kf(t,(a,(134,250,1.50)),(b,(134,258,1.62))),(*sh,0))]);edge(v,(224,30,50)) if int((t-a)*9)%2 and t<a+.7 else None
        else:
            u=t-b;h=max(ss(u,.12,.26)*(1-ss(u,.36,.50)),ss(u,.50,.62)*(1-ss(u,.74,.90)));im=bedroom(t,VOM[int(h*5)],None,1.,.03*math.sin(t*4),bx=112);bucket(im,150,316+int(2*h),.92);v,p=view(im,*[i+j for i,j in zip(kf(t,(b,(140,262,1.56)),(c['hang'],(142,264,1.74))),(0,3*h,0))])
        LB(v,t,a+.05,b-.04,'IT CAME','SUDDENLY');LB(v,t,b,c['hang']-.05,'AND HE','VOMITED',None,GOLD)
    elif t<c['blood']:                              # it hangs on a cord, like a lamp
        a,b=c['hang'],c['like'];im=ANA.copy();E,m=organ(im,t,150,2,214,1.42,wob=.05*math.sin(t*2.9));q=ss(t,b-.05,b+.28);v,p=view(im,*kf(t,(a,(150,270,1.45)),(a+.55,(150,250,1.18)),(b,(150,246,1.18)),(c['blood'],(150,246,1.18))));v1=shiftx(v,66*q);v1[:,:int(66*q)]=v[:,:1] if q>0 else v1[:,:int(66*q)]
        if q>0:
            im2=WL.copy();pendant(im2,t,150,52,176,1.12,0.,1.,.05*math.sin(t*2.9),glowr=74);v2,_=view(im2,150,246,1.18);v=split(v1,shiftx(v2,-66),q)
        LB(v,t,a+.05,b-.04,'IT HANGS','ON A CORD',p(150,120) if t<b-.1 else None,GRN);LB(v,t,b+.02,c['blood']-.05,'LIKE A LAMP','ON ITS CABLE',None,GOLD)
    elif t<c['ton']:                                # blood in, blood out
        a=c['blood'];im=ANA.copy();E,m=organ(im,t,150,-10,218,1.55,wob=.01*math.sin(t*2.9));v,p=view(im,*kf(t,(a,(150,120,1.9)),(a+.25,(150,120,1.9)),(c['ton'],(150,256,1.18))));LB(v,t,a+.05,c['ton']-.05,'ALL ITS BLOOD','DOWN THAT CORD')
    elif t<c['veins']:                              # tonight it twisted
        a,o,w=c['ton'],c['one'],c['two'];ph=phi(t);sp=(phi(t+.02)-phi(t-.02))/.04;on=1. if t<o else flick(t,.8) if sp>1 else .92;sw=.05*math.sin(t*3)*(1-ss(t,o,o+.3));im=blend(WL,WD,.35+.65*on).copy();E,cc=pendant(im,t,150,52,146,1.62,ph,on,sw,glowr=112);z=kf(t,(a,(150,246,1.12)),(o-.1,(150,250,1.26)),(o+.25,(150,246,1.18)),(c['veins'],(150,246,1.18)));v,p=view(im,*z);q=ss(t,o-.12,o+.14)
        if q>0:
            j=ANA.copy();organ(j,t,150,2,214,1.42);v1,_=view(j,150,246,1.18);im2=blend(WL,WD,.35+.65*on).copy();pendant(im2,t,150,52,176,1.12,ph,on,0.,glowr=74);v2,_=view(im2,150,246,1.18);v=split(shiftx(v1,66*q),shiftx(v2,-66*q),1.,lp(VW+40,135,q))
            for x in(68,202):turnarrow(v,x,150,30,10,ss(t,o,o+.5) if t<w else ss(t,w,w+.45))
        LB(v,t,a+.05,o-.05,'TONIGHT THE CORD','TWISTED');LB(v,t,o,w-.03,'ONE TURN','');LB(v,t,w,c['veins']-.05,'THEN ANOTHER','')
    elif t<c['every'] and not(t>=c['art']+.86):     # veins, swelling, artery
        a,b,g,s_,r=c['veins'],c['inn'],c['cant'],c['swell'],c['art'];im=ANA.copy();dx,dy=shake(t-r-.62,6);E,m=organ(im,t,150,-20,272,1.75)
        v,p=view(im,*[i+j for i,j in zip(kf(t,(a,(150,205,1.55)),(b-.1,(150,212,2.05)),(b+.25,(150,130,1.62)),(g,(150,190,1.62)),(s_-.1,(150,316,1.13)),(s_+.3,(150,318,1.13)),(r-.05,(150,320,1.18)),(r+.28,(150,205,2.0)),(r+.9,(150,205,2.2))),(dx,dy,0))])
        if s_<t<r:
            q=(t-s_)/(r-s_);e=int(8+10*q);x,y=p(150,E[1]+78)
            for sg in(1,-1):
                x_=int(x+sg*(88+e*.8));P=np.array([(x_,y-9),(x_+sg*13,y),(x_,y+9)],np.int32);cv2.fillPoly(v,[P],(255,226,110));cv2.polylines(v,[P],True,(24,12,16),2)
        if t>r+.62:edge(v,(224,30,50))
        LB(v,t,a+.05,b-.05,'THE SOFT VEINS','CLOSE FIRST',p(146,186),CYN);LB(v,t,b,g-.04,'BLOOD COMES IN','');LB(v,t,g,s_-.04,"BUT CAN'T",'GET OUT',None,CYN);LB(v,t,s_,r-.05,'IT SWELLS','');LB(v,t,r,c['every']-.05,'THEN THE ARTERY','CLOSES TOO')
    elif t<c['sits']:                               # the lamp goes dark ; then every twist shortens the cable
        r,a=c['art']+.86,c['every']
        if t<a:on=0. if t>r+.16 else flick(t,1.6);on=max(0,on);im=blend(WL,WD,.30*on).copy();pendant(im,t,150,52,156,1.62,2*PI2,on,.03*math.sin(t*5),glowr=112);v,p=view(im,150,246,1.18);LB(v,t,c['art'],a-.05,'THEN THE ARTERY','CLOSES TOO')
        else:
            u=t-a;ph=PI2*(ss(u,.10,.55)+ss(u,.62,1.02)+ss(u,1.08,1.46));im=blend(WL,WD,.10).copy();l=17*ph/PI2;E,cc=pendant(im,t,150,52,180,1.5,ph,0.,.0,l);v,p=view(im,*kf(t,(a,(150,246,1.14)),(c['sits'],(150,240,1.18))));y0=p(0,52+180+118)[1];y1=p(0,E[1]+118)[1];dashes(v,18,VW-18,y0-2);uparrow(v,232,y0-6,y1);uparrow(v,38,y0-6,y1);turnarrow(v,135,p(0,150)[1],34,11,(u%.5)/.5 if u<1.46 else 1.);LB(v,t,a+.05,c['sits']-.05,'EVERY TWIST','SHORTENS THE CORD',None,GOLD,378)
    elif t<c['tor']:                                # high, and on its side
        a,b=c['sits'],c['side'];im=ANA.copy();organ(im,t,82,-6,232,1.0,True,side=1);u=ss(t,a+.1,a+.55);q=ss(t,b,b+.45);E,m=organ(im,t,206,-6,232,1.0,lift=lp(6,74,u),tilt=1.36*q+.05*math.sin((t-b)*14)*math.exp(-max(0,t-b-.4)*5)*q);v,p=view(im,*kf(t,(a,(150,226,1.12)),(b,(150,226,1.14)),(c['tor'],(152,206,1.30))));y=p(0,322)[1];y1=p(0,E[1]+(100 if q<.5 else 66))[1]
        if t<b+.1:dashes(v,16,VW-16,y);uparrow(v,p(258,0)[0],y-6,int(y1))
        LB(v,t,a+.05,b-.04,'IT SITS HIGH','',None,GOLD,380);LB(v,t,b,c['tor']-.05,'AND LIES','ON ITS SIDE',None,GOLD,370)
    elif t<c['later']:                              # torsion, and the hours
        a,b,f,d_=c['tor'],c['after'],c['four'],c['dam'];im=ANA.copy();dx,dy=shake(t-a-.10,7);E,m=organ(im,t,204,6,206,1.42,lift=0,tilt=1.30);h=float(np.interp(t,[a,b,f,f+.55,d_+.8,c['later']],[2.,2.6,4.,6.,6.4,6.8]));v,p=view(im,*[i+j for i,j in zip(kf(t,(a,(150,226,1.20)),(b-.05,(150,226,1.30)),(b+.3,(150,210,1.12)),(c['later'],(150,206,1.24))),(dx,dy,0))]);dial(v,t,h,62,76,44,ss(t,a+.25,a+.55))
        if t<b or h>5.9 and int(t*6)%2:edge(v,(224,30,50))
        LB(v,t,a+.04,b-.05,"THAT'S TORSION",'');LB(v,t,b,d_-.05,'AFTER ABOUT','4 TO 6 HOURS',None,GOLD);LB(v,t,d_,c['later']-.04,'THE DAMAGE CAN','BE PERMANENT')
    elif t<c['scan']:                               # later than that? still go
        a,b=c['later'],c['still'];im=ENT.copy();o=ss(t,b-.15,b+.25)
        if o>0:                                     # doors slide, light comes out
            k=(X>90)&(X<210)&(Y>267)&(Y<398)&(np.abs(X-150)<58*o);im[k]=ramp(np.clip(.75+.2*np.cos((X-150)/50)-.001*(Y-267),0,.99),hx('8ab4b0 c4e0d4 f0faea ffffff'),.8)[k];k=(np.abs(np.abs(X-150)-58*o)<2)&(Y>267)&(Y<398);im[k]=(60,70,96);k=(Y>400)&(np.abs(X-150)<50*o+(Y-400)*.8)&(RIM<.55*o);im[k]=np.clip(im[k]*.5+np.array([255,246,214])*.5,0,255)
        if int(t*4)%2:k=(Y>200)&(Y<254)&(X>54)&(X<246)&(RIM<.12);im[k]=(255,150,140)
        for s in(-1,1):                             # headlights on the wet road
            k=(np.hypot((X-150-s*86)/26,(Y-498)/16)<1)&(RIM<.8);im[k]=np.clip(im[k]*.4+np.array([255,244,200])*.6,0,255)
        v,p=view(im,*kf(t,(a,(150,286,1.12)),(b-.1,(150,290,1.24)),(c['scan'],(150,300,1.5))));dial(v,t,7+.3*ss(t,a,b),62,76,44,1-ss(t,b-.1,b+.12));LB(v,t,a+.04,b-.05,'LATER THAN THAT?','',None,GOLD);LB(v,t,b,c['scan']-.04,'STILL GO','',None,GRN)
    elif t<c['queue']:                              # a scan first?
        a,b,f=c['scan'],c['can'],c['flow'];im=scanscreen(t);v,p=view(im,*kf(t,(a,(150,250,1.10)),(b,(150,246,1.12)),(f,(150,232,1.3)),(c['queue'],(150,226,1.45))));v=monitor(v,t);LB(v,t,b,f-.04,'IT CAN STILL','SHOW FLOW',None,GOLD);LB(v,t,f,c['queue']-.04,'IN A CORD',"THAT'S TWISTED");x=card(v,t-a-.02,'GET A SCAN','FIRST?',24);cross(v,t-f-.55,*x)
    elif t<c['call']:                               # the queue eats his hours
        a=c['queue'];u=t-a;h=2+3.2*ss(u,.1,1.25);im=WAI.copy();wallclock(im,210,112,46,h);b=HURT[int(t*7)%8];k=(((X-94)/62.)**2+((Y-466)/9.)**2<1)&(RIM<.7);im[k]=(im[k]*.5).astype(np.uint8);put(im,b['im'],b['m'],92,316,.76);v,p=view(im,*kf(t,(a,(150,264,1.12)),(c['call'],(144,250,1.26))));dial(v,t,h,52,66,34);LB(v,t,a+.04,c['call']-.05,'THE QUEUE','EATS HIS HOURS')
    elif t<c['thea']:                               # call
        a=c['call'];im=phone(t,ss(t,a,a+.22));v,p=view(im,*kf(t,(a,(150,256,1.12)),(c['thea'],(150,262,1.26))));LB(v,t,a+.05,c['thea']-.05,'CALL THE','SURGEON NOW',None,GRN,392)
    elif t<c['stitch']:                             # theatre: untwist, and the light comes back
        a,b=c['thea'],c['unt'];on=ss(t,a+.10,a+.2);pw=ss(t,b+.40,b+.62);im=(THE*(.35+.65*on)).astype(np.uint8);k=np.exp(-(((X-150)/140)**2+((Y-290)/170)**2));q=RIM<.55*k;im[q]=(im[q]*.45).astype(np.uint8);orlight(im,150,44,on,70);ph=phi(t);L=10*ph/PI2;E,m=organ(im,t,226,40,226,1.0,lift=L*1.6,tilt=1.10*(1-ss(t,b+.2,b+.6)));E2,cc=pendant(im,t,78,84,150,.92,ph,pw,.02*math.sin(t*3),L*1.2,glowr=66);v,p=view(im,*kf(t,(a,(150,216,1.12)),(b,(150,220,1.15)),(c['stitch'],(150,228,1.19))))
        if b<t<b+.75:
            for x in(78,226):turnarrow(v,p(x,0)[0],p(0,150)[1],28,9,ss(t,b,b+.45),-1)
        LB(v,t,a+.05,b-.04,'IN THEATRE','',None,GRN);LB(v,t,b,c['stitch']-.05,'UNTWIST IT','',None,GRN)
    elif t<c['other']:                              # stitch it in place
        a=c['stitch'];im=ANA.copy();tissue(im,258);E,m=organ(im,t*0+a,178,-20,206,1.62,True,side=SD);sew(im,[(222,238,266,234),(228,282,266,280),(216,326,266,326)],t,a+.06,.27);v,p=view(im,*kf(t,(a,(176,270,1.35)),(c['other'],(196,282,1.72))));LB(v,t,a+.05,c['other']-.05,'STITCH IT','IN PLACE',None,GRN)
    elif t<c['because2']:                           # and the other side
        a=c['other'];im=ANA.copy();tissue(im,20,-1);tissue(im,280);organ(im,a,98,-6,214,1.10,True,side=1);organ(im,a,202,-6,214,1.10,True,side=SD);sew(im,[(232,236,284,234),(236,266,284,266),(230,296,284,298)],99,0);sew(im,[(68,236,16,234),(64,266,16,266),(70,296,16,298)],t,a+.12,.22);v,p=view(im,*kf(t,(a,(160,250,1.14)),(a+.25,(146,250,1.14)),(c['because2'],(138,252,1.22))));LB(v,t,a+.05,c['because2']-.05,'AND THE OTHER','SIDE TOO',None,GRN)
    elif t<c['end']:                                # because it usually hangs the same way
        a=c['because2'];im=WL.copy();s=.16*math.sin((t-a)*5.2)*math.exp(-(t-a)*.5);pendant(im,t,84,44,150,.98,0,1.,s,glowr=60);pendant(im,t,216,44,150,.98,0,1.,s,glowr=60);v,p=view(im,*kf(t,(a,(150,232,1.12)),(c['end'],(150,214,1.18))));LB(v,t,a+.05,c['end']-.05,'IT USUALLY HANGS','THE SAME WAY',None,GOLD)
    elif t<c['this']:                               # back in his room
        a,b=c['end'],c['tell'];i=UP[int(t*5)%6];mx=lp(246,226,ss(t,a+.2,b+.1));im=bedroom(t,i,3,1.,.03*math.sin(t*3),mx=mx);v,p=view(im,*kf(t,(a,(150,262,1.14)),(c['this'],(160,232,1.50))));LB(v,t,a+.05,b-.04,"HE'S 14",'',None,GOLD);LB(v,t,b,c['this']-.04,'TELL HIM EARLY','',None,GRN)
    else:                                           # say it out loud ; then the first frame again
        a=c['this'];e=DUR-.36
        if t<e:
            sp=t<45.3 and t>a+.05;mo=max(0,.10+.80*abs(math.sin(t*11.5))*(.6+.4*math.sin(t*5.1))) if sp else 0.;g=ss(t,a,a+.3);bl=1-max(0,1-abs(t-a-1.0)/.09);im=face(t,gaze=(lp(-4.0,0,g),lp(-2,0,g)),open=(1.05*bl,)*2,pain=.25*(1-g),brow=.9,mouth=mo,smile=.18*ss(t,45.2,45.6));v,p=view(im,*kf(t,(a,(148,230,1.22)),(e,(150,236,1.12))));LB(v,t,a+.05,c['loud']-.02,'THIS IS A PAIN','',None,GRN);LB(v,t,c['loud'],e-.02,'YOU SAY','OUT LOUD',None,GRN)
        else:v,p=view(hook(0.),150,262,1.12)
    return cuts(v,t,C,['bec','why','pain','came','vom','hang','blood','ton','veins','every','sits','tor','later','scan','queue','call','thea','stitch','other','because2','end','this',c['art']+.86,DUR-.36])
if __name__=='__main__':main('twistedlamp',frame,DUR,sys.argv)
