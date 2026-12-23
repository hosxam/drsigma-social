"""The seizure was the lightning. The storm starts in the placenta, and it is still there when the shaking stops."""
import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/afterstorm')
from kit import *
import kit
from facepe import paint
D_='/home/claude/px/vid/afterstorm/';ld=lambda n:pickle.load(open(D_+'a/'+n+'.pkl','rb'));X,Y=X_,Y_
TL=np.tile(B8+.5,(140,40)).astype(np.float32);RIM=TL[:H,:W];OL=(14,12,26);TEAL=(70,226,200);GOL=(255,206,92);HOT=(255,84,92);VIO=(186,104,255)
C,DUR=cues('afterstorm',dict(why=('so why',0,-.06),weeks=('shes 37',0,-.10),morn=('this morning',0,-.10),head=('headache',0,-.05),fl=('and flashing',0,-.06),then=('then her whole',0,-.10),shook=('shook',0,0),now=('and now shes',0,-.05),still=('still',0,0),only=('that was only',0,-.10),light=('lightning',0,-.02),find=('find the',0,-.08),storm=('storm',0,0),beg=('it begins',0,-.10),plac=('placenta',0,-.05),ves=('the vessels that',0,-.08),never=('never opened',0,-.05),short=('short of',0,-.10),sends=('it sends',0,-.05),dam=('and those damage',0,-.08),lin=('lining',0,-.05),kid=('kidneys',0,-.12),liv=('liver',0,-.05),brn=('and in the brain',0,-.08),fluid=('fluid leaks',0,-.10),tis=('and the tissue',0,-.08),swells=('swells',0,0),shak=('the shaking',0,-.10),none=('none of',0,-.06),press=('her pressure',0,-.05),climb=('climbing',0,0),again=('and it can',0,-.08),clear=('so clear',0,-.08),air=('airway',0,0),mag=('then magnesium',0,-.08),vein=('into the vein',0,-.06),makes=('it makes',0,-.10),less=('less likely',0,-.05),bring=('then bring',0,-.10),down=('down',0,0),hour=('within the hour',0,-.05),stroke=('before it',0,-.06),steady=('and once',0,-.10),deliv=('deliver the',0,-.10),pout=('the placenta comes',0,-.10),out=('comes out',0,0),lives=('thats where',0,-.10),keep=('keep watching',0,-.10),still2=('a seizure can',0,-.06),six=('up to 6',0,-.04),end=('the lightning has',0,-.10),eyes=('keep your',0,-.08),sky=('sky',0,0)),1.15)
c=C;HEAD,AFT,SIDE,ORG,PT=ld('head'),ld('after')[0],ld('side'),ld('org'),ld('paint');CL=PT['cl'];CL=np.tile(CL,(2,2))
import boxv;BOX=boxv.Box('big',bg='060a18 0c1428 14203c 1e3054 2c4470')
z=lambda t,K:keys(t,K)
def cp(im,s,dx=0,dy=0,al=None,k=None):
    a,m=s;dx,dy=int(round(dx)),int(round(dy));h,w=m.shape;x0,x1=max(0,dx),min(im.shape[1],dx+w);y0,y1=max(0,dy),min(im.shape[0],dy+h)
    if x1<=x0 or y1<=y0:return
    q=m[y0-dy:y1-dy,x0-dx:x1-dx]
    if al is not None and al<1:q=q&(TL[y0:y1,x0:x1]<al)
    r=a[y0-dy:y1-dy,x0-dx:x1-dx]
    if k is not None:r=np.clip(r*np.array(k),0,255).astype(np.uint8)
    im[y0:y1,x0:x1][q]=r[q]
# ---------------------------------------------------------------- weather
SKY=hx('060818 0b1026 121a38 1c284e 2a3a68 405484 6074a4 8c9cc6');SKYC=hx('0a1430 10204a 182e64 264480 3c629c 6088b8 94b4d6 c8dcee');CLP=hx('08061a 120c2a 1e143e 2e1e56 442c74 624494 8a66b8 b894dc e4ccfa')
def cloudn(h,w,x,y,s=1.):
    x=int(x)%640;y=int(y)%640;return CL[y:y+h,x:x+w] if x+w<=1280 and y+h<=1280 else CL[:h,:w]
def sky(h,w,t,lit=0.,cx=80,cy=60,calm=0.):
    """a bank of storm cloud, two layers sliding past each other; lit = lightning inside it; calm = it breaks up over stars"""
    a=cloudn(h,w,t*16,0);b=cloudn(h,w,300-t*9,200+t*2);n=.62*a+.55*b;e=n-np.roll(n,(3,3),(0,1));y=np.arange(h)[:,None]/h
    v=.40+.19*n+.80*e-.12*y+lit*.62*np.exp(-(((np.arange(w)[None]-cx)/70.)**2+((np.arange(h)[:,None]-cy)/60.)**2))+lit*.12;im=ramp(np.clip(v,0,.99),SKY,.9)
    if calm>0:
        s=ramp(np.clip(.18+.30*y+0*n,0,.99),SKYC,.95);r=np.random.default_rng(7)
        for i in range(46):
            sx,sy=int(r.integers(w)),int(r.integers(h));tw=math.sin(t*(2+i%5)+i)
            s[sy:sy+2,sx:sx+2]=(255,250,220) if tw>-.3 else (130,150,200)
            if i%9==0 and tw>0:s[sy,max(0,sx-1):sx+2]=(255,250,220);s[max(0,sy-1):sy+2,sx]=(255,250,220)
        k=(n*.5+TL[:h,:w]*.5)<lp(-1.6,2.2,calm);im[k]=s[k]
    return im
def lightn(im,p0,p1,seed,wd=3,br=3,col=(170,190,255)):
    r=np.random.default_rng(seed)
    def go(a,b,w,dep):
        n=12;u=np.linspace(0,1,n)[:,None];L=math.hypot(b[0]-a[0],b[1]-a[1]);P=np.array(a,float)*(1-u)+np.array(b,float)*u;P[1:-1]+=np.cumsum(r.normal(0,L*.045,(n-2,2)),0)*np.sin(np.pi*u[1:-1]);q=[P.round().astype(np.int32)];cv2.polylines(im,q,False,col,w+4 if dep==0 else w+1);cv2.polylines(im,q,False,(250,252,255),w)
        if dep<2:
            for _ in range(br-dep):i=r.integers(3,n-2);d=(P[-1]-P[0])*r.uniform(.25,.42);an=r.uniform(.4,.9)*r.choice([-1,1]);d=np.array([d[0]*math.cos(an)-d[1]*math.sin(an),d[0]*math.sin(an)+d[1]*math.cos(an)]);go(P[i],P[i]+d,max(1,w-1),dep+1)
    go(p0,p1,wd,0)
def puff(im,t,cx,cy,rx,ry,den=1.,lit=0.,seed=0):
    """the storm inside her: a heavy violet cloud, dithered at its edge, flickering"""
    if den<=.02 or rx<3:return
    h0,w0=im.shape[:2];x0,x1=int(max(0,cx-rx*1.35)),int(min(w0,cx+rx*1.35));y0,y1=int(max(0,cy-ry*1.4)),int(min(h0,cy+ry*1.4))
    if x1-x0<4 or y1-y0<4:return
    h,w=y1-y0,x1-x0;xx=(np.arange(x0,x1)[None]-cx)/rx;yy=(np.arange(y0,y1)[:,None]-cy)/ry;n=.6*cloudn(h,w,x0+seed*97+t*13,y0+200+t*7)+.5*cloudn(h,w,x0+300+seed*31-t*10,y0+60-t*11);d=1-np.sqrt(xx**2+yy**2)+.26*n
    e=n-np.roll(n,(3,3),(0,1));v=.40+.15*n+.85*e-.15*yy-.08*xx+.16*np.clip(.35-d,0,1)+lit*.5*np.exp(-((xx*1.6-.2)**2+(yy*2)**2));k=(d*2.6*den>TL[:h,:w]*.95);a=ramp(np.clip(v,0,.99),CLP,.9);s=im[y0:y1,x0:x1];s[k]=a[k]
def beads(im,t,path,n,k=1.,r=3,sp=.22,wob=5,seed=1):
    """purple signal beads carried along a path"""
    P=np.asarray(path,float);R=np.random.default_rng(seed)
    for i in range(n):
        u=(t*sp*R.uniform(.7,1.2)+R.random())%1;o=R.uniform(-wob,wob,2);q=P[int(u*(len(P)-1))]+o
        if R.random()<k and 2<q[0]<im.shape[1]-3 and 2<q[1]<im.shape[0]-3:x,y=int(q[0]),int(q[1]);cv2.circle(im,(x,y),r+1,(30,6,50),-1);cv2.circle(im,(x,y),r,(170,76,236),-1);im[y-1,x-1]=(250,220,255)
# ---------------------------------------------------------------- the gauge: a mercury column, always there
PK=[(0,.50),(c['why'],.60),(c['weeks'],.66),(c['morn'],.66),(c['morn']+.15,.42),(c['fl'],.50),(c['then'],.56),(c['shook'],.70),(c['find'],.70),(c['sends'],.71),(c['kid'],.73),(c['shak'],.77),(c['press'],.79),(c['climb'],.89),(c['again']+.8,.92),(c['mag'],.92),(c['bring'],.93),(c['down'],.90),(c['stroke'],.72),(c['steady'],.52),(c['pout'],.46),(c['keep'],.38),(c['six'],.40),(c['end'],.38),(c['eyes'],.38),(DUR-.1,.50),(DUR+1,.50)]
pres=lambda t:float(np.interp(t,[a for a,_ in PK],[b for _,b in PK]))+.008*math.sin(t*9)
def gauge(v,t):
    k=0.
    for a,b in((c['press'],c['again']),(c['bring'],c['stroke'])):k=max(k,ss(t,a,a+.18)*(1-ss(t,b-.15,b+.05)))
    p=pres(t);hot=p>.68;w=int(lp(15,25,k));h=int(lp(160,200,k));x1=258;x0=x1-w;y0=92;y1=y0+h;jx=int(round(1.4*math.sin(t*50)))*(hot and k>.5);x0+=jx;x1+=jx
    v[62:85,196:264]=(6,8,16);v[63:84,197:263]=(20,28,48);v[63:65,197:263]=HOT if hot else (90,200,190);txt(v,(230,71),'BLOOD',SK,(210,226,246),'mm');txt(v,(230,79),'PRESSURE',SK,(210,226,246),'mm')
    v[y0-3:y1+4,x0-3:x1+4]=(6,8,16);v[y0-1:y1+2,x0-1:x1+2]=(150,170,196);v[y0:y1+1,x0:x1+1]=(18,24,42);yr=int(y1-h*.72);z_=v[y0+1:yr,x0+1:x1];z_[:]=(70,20,40);z_[(np.add.outer(np.arange(z_.shape[0]),np.arange(z_.shape[1]))//3)%2==0]=(44,14,32)
    yt=int(y1-(h-4)*cl(p));xs=np.arange(x0+2,x1-1);u=(xs-x0)/w
    for i,x in enumerate(xs):v[yt:y1,x]=((255,150,140) if .18<u[i]<.36 else (232,44,64) if u[i]<.8 else (150,20,48)) if hot else ((170,255,236) if .18<u[i]<.36 else (50,196,176) if u[i]<.8 else (24,120,124))
    v[yt:yt+2,x0+2:x1-1]=(255,245,240)
    for i in range(1,12):yy=int(y1-h*i/12);v[yy,x0-6:x0-3]=(210,226,246);v[yy,x1-3:x1]=(120,140,170)
    if k>.3:
        up=t<c['bring'];ax=x0-16
        for j in range(3):
            yy=yt+14+j*13-int((t*26)%13) if up else yt-26+j*13+int((t*26)%13);s=-1 if up else 1;q=np.array([(ax,yy+5*s),(ax-7,yy-4*s),(ax+7,yy-4*s)],np.int32);cv2.polylines(v,[q],True,OL,4);cv2.fillPoly(v,[q],HOT if up else TEAL)
    if hot and int(t*5)%2:cv2.rectangle(v,(x0-4,y0-4),(x1+4,y1+4),HOT,1)
TILES=[('1','AIRWAY','clear'),('2','MAGNESIUM','mag'),('3','PRESSURE','bring'),('4','BIRTH','deliv')]
def tick(v,x,y,s=1.,col=(255,255,246)):
    P=[(int(x),int(y)),(int(x+5*s),int(y+6*s)),(int(x+14*s),int(y-7*s))]
    for w,cc in((7,OL),(3,col)):cv2.line(v,P[0],P[1],cc,w);cv2.line(v,P[1],P[2],cc,w)
def tiles(v,t):
    if t<c['clear'] or t>c['keep']-.02:return
    x=12
    for i,(n,s,k) in enumerate(TILES):
        a=c[k];b=c[TILES[i+1][2]] if i<3 else c['lives'];q=ss(t,a,a+.16)
        if q<=0:continue
        on=t<b;g=1-ss(t,b-.02,b+.14);w=int(lp(38,20+13*(len(s)+2),g)) ;y=int(lp(-40,24,q))
        if y<1:continue
        w=min(w,182);col=GOL if on else (48,190,166);v[y+3:y+33,x+3:x+w+3]=(6,8,16);v[y-1:y+31,x-1:x+w+1]=OL;v[y:y+30,x:x+w]=col;v[y:y+2,x:x+w]=(255,255,240)
        txt(v,(x+6,y+1),(n+' '+s)[:max(1,int(lp(1,len(s)+2,g)))],VT(32),(16,14,30))
        if not on:tick(v,x+20,y+16,.9)
        x+=w+5
# ---------------------------------------------------------------- the ward
EV=[(.18,.42,(66,40),(104,250),5),(c['then']+.12,.3,(200,30),(150,240),8),(c['then']+.55,.28,(60,30),(30,230),12),(c['light']-.02,.34,(150,14),(96,330),21),(c['light']+.36,.24,(60,14),(40,330),27),(c['none']+.02,.3,(170,20),(196,240),31),(c['again']+.35,.35,(90,20),(140,240),44),(c['sky']+.22,.3,(150,20),(110,200),9)]
GLOW={0:.55,1:.42,3:.45,5:.32,6:.30,7:.34}       # how much each strike lights the room; the others are only a thin bolt
def flick(t):
    """one slow swell of light per strike, never a blink. returns brightness and which bolt is showing"""
    L=0.;e=-1
    for i,(a,d,*q) in enumerate(EV):
        u=t-a
        if 0<=u<1.0:
            L=max(L,GLOW.get(i,0.)*ss(u,0,.16)*(1-ss(u,.22,1.0)))
            if u<d:e=i
    return L,e
def sigh(t):return 0 if t<.95 else 1 if t<1.18 else 2
def shiver(t):
    if t<.18:return 0,0,0
    if t<.72:g=1-.6*ss(t,.45,.72)
    elif c['then']+.05<t<c['now']-.02:g=1.
    else:return 0,0,0
    return (0,3,4)[int(t*15)%3],int(round(2.4*g*math.sin(t*58))),int(round(1.8*g*math.cos(t*47)))
def ward(t,o=None,calm=0.,lamp=.85,extra=0.):
    L,ei=flick(t);L=max(L,extra);n,dx,dy=shiver(t)
    if o is None:o=HEAD[n if (dx or dy or n) else sigh(t)]
    w=.16+.10*max(0,math.sin(t*3.1)*math.sin(t*1.7))+1.05*L;fl=.92+.04*math.sin(t*2.2);im=np.clip(o['n']*fl+o['w']*w+o['l']*lamp*.75,0,255).astype(np.uint8)
    if dx or dy:q=np.roll(im,(dy,dx),(0,1));k=o['bed']|np.roll(o['bed'],(dy,dx),(0,1));im=np.where(k[...,None],q,im)
    s=sky(300,W,t,L,EV[ei][2][0] if ei>=0 else 90,60,calm);S=np.zeros((H,W,3),np.uint8);S[:300]=s
    if ei>=0 and t-EV[ei][0]<.22:lightn(S,EV[ei][2],EV[ei][3],EV[ei][4],3)
    r=np.random.default_rng(3)
    if calm<.5:
        for i in range(70):                               # rain past the glass
            x=int(r.integers(-20,W));v0=r.uniform(330,520);y=int((r.uniform(0,340)+t*v0)%340)-20;cv2.line(S,(x,y),(x-3,y+12),(96,116,168) if i%3 else (150,170,214),1)
    k=o['sky'];im[k]=S[k]
    if calm<.5:
        for i in range(26):                               # drops running down the pane
            x=int(8+r.integers(210));y=int((r.uniform(0,250)+t*r.uniform(8,46))%250)
            if k[y,x]:im[y:y+3,x:x+2]=(176,196,232);im[max(0,y-6):y,x]=(im[max(0,y-6):y,x]*.7+np.array([40,46,60])).astype(np.uint8)
    return im
# ---------------------------------------------------------------- her face
FC=PT['face'];_fc={}
def face(t,eye=.8,worry=.6,smile=-.2,gaze=(0,0),glow=0.,warm=0.,hurt=0.):
    e=.05 if (t%2.3)>2.18 else eye;key=(round(e,1),round(worry,1),round(smile,1),round(gaze[0],1),round(gaze[1],1))
    if key not in _fc:_fc[key]=paint(FC['im'],FC['P'],FC['face'],key[0],key[1],(key[3],key[4]),1.,0.,key[2],0.,.06,.12)
    bg=np.clip(sky(H,W,t*.6,.10*glow)*np.array([1.05,1.0,1.1])+(np.array([64,40,18])*warm),0,255).astype(np.uint8) if warm<.5 else ramp(np.clip(.46+.0011*(X-150)-.0009*(Y-200)+.05*np.sin(X/23+Y/60.),0,.99),hx('3a2a3e 6a4450 9c6860 cc9674 eec48e fce6b8 fffae6'),.95)
    m=FC['m'];dy=int(round(1.6*math.sin(t*1.8)));a=_fc[key];im=bg.copy();mm=np.roll(m,dy,0);im[cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0]=OL;aa=np.roll(a,dy,0)
    if glow>0:aa=np.clip(aa*(1+.35*glow)+np.array([26,26,10])*glow,0,255).astype(np.uint8)
    if warm<.5:aa=np.clip(aa*np.array([.84,.86,1.02]),0,255).astype(np.uint8)
    im[mm]=aa[mm];return im
def zig(im,cx,cy,R,t,q,seed=0):
    """flashing lights in front of her eyes: jagged arc that flickers"""
    n=26;A=np.linspace(-2.2,1.1,n)+seed;P=[]
    for i,a in enumerate(A):r=R*(1+(.15 if i%2 else -.15));P.append((cx+r*math.cos(a),cy+r*.86*math.sin(a)))
    P=np.array(P).round().astype(np.int32)
    for i in range(n-1):
        if i/(n-1)>q:break
        j=(i+int(t*7))%4;cc=((255,255,255),(255,232,110),(130,236,255),(255,255,255))[j];cv2.line(im,tuple(map(int,P[i])),tuple(map(int,P[i+1])),(20,20,50),7);cv2.line(im,tuple(map(int,P[i])),tuple(map(int,P[i+1])),cc,3)
# ---------------------------------------------------------------- the womb and the bed of the placenta
from vid_common import rope,spline
WB=PT['womb'];_bgw=None
def wombv(t,cloud=0.,pale=0.):
    global _bgw
    if _bgw is None:_bgw=ramp(np.clip(.26+.10*noise(H,W,34,2)+.05*noise(H,W,9,3)+.30*np.exp(-(((X-60)/130)**2+((Y-70)/190)**2)),0,.99),hx('070a1c 0e1430 182046 26305e 3a467c 586aa0'),.95).astype(np.uint8)
    im=_bgw.copy();o=WB['high'];cp(im,o['back']);m=o['back'][1];b=im.copy();s=1.6*math.sin(t*1.7);rope(b,spline([WB['navH'],(196,238+s),(228,206+s),(214,150-s),(168,126+s),(126,118),(100,100)],20),4.6,t*30);cp(b,WB['FH'][int(t*2.2)%4],0,1.4*math.sin(t*1.5));im[m]=b[m];cp(im,o['front'])
    k=WB['plhigh']
    if pale>0:g=(im[k]@np.array([.3,.59,.11]))[:,None];im[k]=np.clip(im[k]*(1-.6*pale)+(g*np.array([.98,.84,1.02])+22)*.6*pale,0,255).astype(np.uint8)
    puff(im,t,lp(100,104,cloud),lp(96,40,cloud),18+84*cloud,12+34*cloud,cloud*1.0,.6*max(0,math.sin(t*4)));return im
BD,BM_,GP,_=PT['bed'];WIDE=PT['wide'];PLC,PLM=PT['plc'];_dash=cv2.dilate(WIDE.astype(np.uint8),np.ones((3,3)))>0;_dash=_dash&~(cv2.erode(WIDE.astype(np.uint8),np.ones((3,3)))>0)&(Y>300);_bd=np.where(BM_[...,None],BD,PLC).astype(np.uint8);_g=(_bd@np.array([.3,.59,.11]))[...,None];_pl=np.clip(_bd*.30+(_g*np.array([.96,.86,1.06])+18)*.70,0,255).astype(np.uint8)
def bedv(t,pale=0.,ghost=0.,sig=0.):
    k=(~BM_)&(Y>88)&(TL[:H,:W]<pale);im=_bd.copy();im[k]=_pl[k];r=np.random.default_rng(4)
    if ghost>0:
        q=_dash&(((Y+(X>150)*0-t*26)%14)<9)&(TL[:H,:W]<ghost);qq=cv2.dilate(q.astype(np.uint8),np.ones((3,3)))>0;im[qq]=(20,30,40);im[q]=(150,255,232)
    for i,P in enumerate(GP):                              # a thin queue of red cells, and only a few get through
        for j in range(9):
            u=(j/9+t*.16+i*.07)%1;x,y=P[int((1-u)*139)];cv2.ellipse(im,(int(x),int(y)),(4,3),20*j,0,360,(60,2,14),-1);cv2.ellipse(im,(int(x),int(y)),(3,2),20*j,0,360,(240,70,66),-1)
        for j in range(3):
            u=(t*.5+j/3+i*.21)%1;x=P[0][0]+(j-1)*16*u;y=290-60*u
            if TL[int(y)%8,int(x)%8]<1-u:cv2.circle(im,(int(x),int(y)),2,(236,60,60),-1)
    if sig>0:
        for i in range(int(64*sig)):
            u=(t*r.uniform(.28,.5)+r.random())%1;x0=r.uniform(10,290);a=int(np.argmin([abs(x0-g[0][0]) for g in GP]));q=GP[a]
            if u<.4:x=lp(x0,q[0][0]+18,(u/.4)**1.5);y=lp(r.uniform(150,240),296,u/.4)
            else:w=(u-.4)/.6;x=q[int(w*139)][0]+19;y=lp(296,520,w)
            x,y=int(x),int(y)
            if 2<x<W-3 and 2<y<H-3:cv2.circle(im,(x,y),4,(34,6,54),-1);cv2.circle(im,(x,y),3,(176,80,240),-1);im[y-1,x-1]=(255,226,255)
    return im
# ---------------------------------------------------------------- inside one of her vessels
LN=PT['lin'];cx0,cy0=150.,232.;_r=np.hypot((X-cx0),(Y-cy0)*.92)+1e-3;_th=np.arctan2((Y-cy0)*.92,X-cx0);_z=9200./(_r+12);_iu=((_th/(2*np.pi)+.25)%1*512).astype(int)%512;_dk=np.clip((_r-14)/150.,0,1)**.75
def tunnel(t,dmg,sp=60):
    off=t*sp;iv=((_z*2.0+off)%512).astype(int);ok=LN['ok'][iv,_iu];rk=LN['rank'][iv,_iu];ed=LN['edge'][iv,_iu];kk=np.clip(dmg*1.25-_z/420.*.35,0,1)*.62;gone=(rk<kk);a=ok.copy();raw=LN['raw'][iv,_iu];gl=gone&(TL[:H,:W]<.18+.06*math.sin(t*4));a[gone]=raw[gone];rim=gone&(ed<6);a[rim]=(255,226,200);sh=gone&(ed>=6)&(ed<10);a[sh]=(24,4,34);a[gl&~rim]=np.minimum(255,a[gl&~rim].astype(int)+[60,20,80]).astype(np.uint8)
    loose=(rk>=kk)&(rk<kk+.10)&(dmg>.05);q=loose&(ed<5);a[q]=(255,150,214)
    q=np.clip(np.floor((_dk*1.12)*9+(TL[:H,:W]-.5)*.9)/9,0,1);im=np.clip(a*q[...,None]*np.array([1,.96,.98])+np.array([16,2,14])*(1-q[...,None]),0,255).astype(np.uint8);r=np.random.default_rng(8);L=[]
    for i in range(34):                                    # cells and beads carried past us
        zz=1-((t*r.uniform(.30,.42)+r.random())%1);th=r.uniform(0,6.28);ro=r.uniform(.15,.78);kind=i%3==0;L.append((zz,th,ro,kind,i))
    for zz,th,ro,kind,i in sorted(L,reverse=True):
        rr=22/(zz*.95+.05);x=cx0+math.cos(th)*rr*ro*2.6;y=cy0+math.sin(th)*rr*ro*2.6;s=1.7/(zz+.12)
        if not(-30<x<W+30 and -30<y<H+30):continue
        if kind:
            if dmg>0:R_=max(1,int(s*1.0));cv2.circle(im,(int(x),int(y)),R_+1,(34,6,54),-1);cv2.circle(im,(int(x),int(y)),R_,(176,80,240),-1);cv2.circle(im,(int(x-R_*.35),int(y-R_*.35)),max(1,R_//4),(255,226,255),-1)
        else:a_=int(i*40+t*70);b=(int(s*1.5)+1,int(s*(.8+.5*abs(math.sin(t*2+i))))+1);cv2.ellipse(im,(int(x),int(y)),(b[0]+1,b[1]+1),a_,0,360,(50,2,12),-1);cv2.ellipse(im,(int(x),int(y)),b,a_,0,360,(214,40,48),-1);cv2.ellipse(im,(int(x),int(y)),(max(1,b[0]//2),max(1,b[1]//2)),a_,0,360,(140,14,30),-1);cv2.ellipse(im,(int(x-b[0]*.25),int(y-b[1]*.45)),(max(1,b[0]//3),1),a_,0,360,(255,160,140),-1)
    if dmg>.05:                                            # flakes of lining lifting off
        for i in range(int(16*dmg)):
            u=(t*r.uniform(.5,.8)+r.random())%1;th=r.uniform(0,6.28);rr=lp(120,210,u)*(1-.35*u*r.random());x,y=cx0+math.cos(th)*rr*(1-.4*u),cy0+math.sin(th)*rr*(1-.4*u);a0=t*4+i;s=lp(10,5,u);P=[(x+s*math.cos(a0+j*1.05)*(1 if j%2 else .7),y+s*.7*math.sin(a0+j*1.05)) for j in range(6)];P=np.array(P,np.int32);cv2.polylines(im,[P],True,(60,8,30),3);cv2.fillPoly(im,[P],(246,164,136));cv2.circle(im,(int(x),int(y)),2,(130,70,170),-1)
    return im
# ---------------------------------------------------------------- the map of her: tall sheet, 300 x 1330
MH=1330
def _map():
    v=.22+.09*np.tile(noise(MH//2,W,30,2),(2,1))+.04*np.tile(noise(MH//2,W,8,3),(2,1));b=ramp(np.clip(v,0,.99),hx('060a1a 0b1230 121d46 1c2c60 2c427e 46629c'),.95).astype(np.uint8);yy,xx=np.mgrid[0:MH,0:W]
    g=((xx%30==0)|(yy%30==0));b[g]=np.minimum(255,b[g].astype(int)+[6,12,22]).astype(np.uint8)
    def tube(P,r,pal):
        P=np.asarray(P,float);n=len(P);
        for i in range(n-1):
            pass
        q=[P.round().astype(np.int32)];cv2.polylines(b,q,False,(20,3,10),2*r+3);
        for k,cc in enumerate(pal):w=max(1,int(2*r*(1-k/len(pal))));cv2.polylines(b,[(P-[k*.5,k*.35]).round().astype(np.int32)],False,cc,w)
    AR=((120,22,32),(176,44,48),(214,78,70),(244,128,108));VE=((38,54,112),(60,88,156),(98,130,196),(150,182,226))
    hm=lambda P:np.array(bez(P,60))
    tube(hm([(139,810),(140,900),(120,980),(140,1090)]),7,VE);tube(hm([(166,805),(168,900),(190,980),(166,1090)]),6,AR)
    for P in([(186,300),(190,262),(176,226),(168,204)],[(186,300),(184,268),(196,240),(208,190)],[(128,378),(120,320),(130,250),(140,204)],[(128,378),(112,330),(104,260),(98,190)]):tube(hm(P),3,AR)
    for n in('ves','kid','liv','brn'):a,m=ORG[n]['im'],ORG[n]['m'];b[:1090][m]=a[m]
    return np.concatenate([b[::-1][:OFF][::1]*0+b[:1][:, :1],b],0)
OFF=150
MAP=_map();MH+=OFF;PLA=PT['pl'][0];_pm=cv2.resize(PLA[0],(186,186),interpolation=0),cv2.erode(cv2.resize(PLA[1].astype(np.uint8),(186,186),interpolation=0),np.ones((5,5)))>0
MK={n:ORG[n]['m'] for n in('kid','liv','brn')}
RISE=np.array(bez([(150,1130),(184,960),(150,820),(168,640),(170,460),(180,330),(150,150)],200))+[0,150]
def mapv(t,cy,zoom,hits=(),cloud=1.,pl=1.,cy_=None,lit=0.,sig=1.,cx=150):
    """a window 520 high out of the tall sheet"""
    y0=int(np.clip(cy-260,0,MH-520));im=MAP[y0:y0+520].copy();pu=max(0,1-((t*1.6)%1)*3)
    for n,t0 in hits:                                     # struck: the organ flashes violet, then stays bruised
        q=t-t0
        if q>=0:
            m=np.zeros((MH,W),bool);m[OFF:OFF+1090]=MK[n];m=m[y0:y0+520];a=ss(q,0,.16)*(.72-.30*ss(q,.2,.7))+.04*math.sin(t*4);k=m&(TL[:520,:W]<a);im[k]=np.clip(im[k]*.55+np.array([150,60,210])*.62,0,255).astype(np.uint8)
    if pl>0:cp(im,_pm,57,1052+OFF-y0+(1-pl)*34,al=pl*1.02)
    beads(im,t,RISE-[0,y0],int(56*sig),1,3,.20,9);r=np.random.default_rng(2)
    for i in range(30):q=RISE[int(((t*.24+r.random())%1)*199)]+r.uniform(-4,4,2)-[0,y0];x,y=int(q[0]),int(q[1]);(2<y<517) and cv2.circle(im,(x,y),2,(240,70,66),-1)
    return im,y0
# ---------------------------------------------------------------- the leaking capillary
CPD,CPG,CPJ,CPS=PT['capd'];CP=PT['capP']
def capv(t,k):
    im=PT['cap'][min(3,int(k*3.99))].copy();n_=cloudn(H,W,40,90);w=(CPD>46)&(CPD<46+74*k*(1.0+.32*np.cos(CPG/54.*2*np.pi)+.25*n_));tl=TL[:H,:W];q=w&(tl<.62);im[q]=np.clip(im[q]*.42+np.array([84,150,220])*.62,0,255).astype(np.uint8);e=w^(cv2.erode(w.astype(np.uint8),np.ones((3,3)))>0);im[e]=(190,234,255)
    r=np.random.default_rng(6);L=np.r_[0,np.cumsum(np.hypot(*np.diff(CP,axis=0).T))]
    for i in range(16):
        u=(i/16+t*.30)%1;p=CP[int(u*59)]+[0,r.uniform(-20,20)];M.spr(im,_RB[int(i+t*5)%8],int(p[0]),int(p[1]))
    if k>0:
        for g in range(27,int(L[-1]),54):
            for s in(1,-1):
                g_=g if s<0 else g+27;i=int(np.clip(np.searchsorted(L,g_),1,58));d=CP[i+1]-CP[i-1];d=d/np.hypot(*d);nr=np.array([-d[1],d[0]])*s
                for j in range(3):
                    u=(t*.9+j/3+g*.013)%1
                    if u>k*1.4:continue
                    q=CP[i]+nr*(36+u*64);x,y=int(q[0]),int(q[1]);R_=int(5-3*u)
                    if 6<x<W-7 and 6<y<H-7:cv2.circle(im,(x,y),R_+1,(14,40,90),-1);cv2.circle(im,(x,y),R_,(130,206,255),-1);im[y-1,x-1]=(255,255,255)
    return im
def _rs(a,f):return cv2.resize(a,(max(3,int(round(a.shape[1]*f))),max(3,int(round(a.shape[0]*f)))),interpolation=0)
_RB=[_rs(a,.85) for a in RB[0]]
# ---------------------------------------------------------------- treating her
def sidev(t):
    L,_=flick(t);o=SIDE[int(round(1+math.sin(t*2.2)))];im=np.clip(o['n']*1.05+o['w']*(.42+.08*math.sin(t*2.6)+L)+o['l']*.75,0,255).astype(np.uint8);im[o['sky']]=(20,26,46);return im
_FB=(cv2.GaussianBlur(HEAD[0]['n'],(0,0),4)*.62).astype(np.uint8);_FB=ramp(np.clip((_FB@np.array([.3,.59,.11]))/255.*1.5+.04*noise(H,W,3,2),0,.99),hx('050816 0a1028 121c40 1e2e5c 304678 486496'),.95).astype(np.uint8)
def bag(t,q):
    im=_FB.copy();a,m=PT['drip'];cp(im,(a,m),0,-26);x0,y0=81,100;im[y0:y0+44,x0:x0+138]=OL;im[y0+2:y0+42,x0+2:x0+136]=(246,248,242);im[y0+2:y0+7,x0+2:x0+136]=(40,190,170);txt(im,(150,y0+25),'MAGNESIUM',VT(32),(18,30,52),'mm')
    for i in range(9):x=int(98+(i*37)%104);y=int(236-((t*18+i*23)%80));cv2.circle(im,(x,y),2,(214,246,255),1)
    p=(t*2.6)%1;y=int(lp(272,322,p**1.7));cv2.circle(im,(150,y),4,(20,70,110),-1);cv2.circle(im,(150,y),3,(110,240,220),-1)
    for i in range(16):y=int(356+((t*150+i*13)%170));im[min(H-1,y):min(H,y+6),148:151]=(110,240,220)
    return im
def handv(t,q):
    """into the vein: the hand on the sheet, a small tube under a clear dressing"""
    im=SHEET.copy();a,m=RUBS;s=np.roll(m,(8,6),(0,1));im[s]=(im[s]*.5).astype(np.uint8);im[cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0]=OL;im[m]=a[m];im[SLV]=SLI[SLV]
    P=np.array(bez([(128,196),(92,120),(210,130),(236,-10)],60));q0=[P.round().astype(np.int32)];cv2.polylines(im,[q0[0]+[5,8]],False,(40,58,104),6)
    b=np.array([(98,206),(140,178),(166,212),(124,242)],np.int32);k=np.zeros((H,W),np.uint8);cv2.fillPoly(k,[b],1);k=k>0;im[k]=(im[k]*.45+np.array([226,240,246])*.55).astype(np.uint8);cv2.polylines(im,[b],True,(90,110,140),1)
    cv2.polylines(im,q0,False,OL,9);cv2.polylines(im,q0,False,(170,214,236),6);cv2.line(im,(128,196),(142,214),OL,9);cv2.line(im,(128,196),(142,214),(70,200,186),6)
    V=np.array(bez([(142,214),(168,246),(206,282),(262,330)],50))
    for i in range(18):u=(i/18+t*.8)%1;x,y=P[int((1-u)*59)];cv2.circle(im,(int(x),int(y)),2,(90,244,216),-1)
    for i in range(14):                                    # it goes in, and up the vein
        u=(i/14+t*.7)%1
        if u<cl(q*2.2):x,y=V[int(u*49)];(not SLV[int(y),int(x)]) and (cv2.circle(im,(int(x),int(y)),3,(20,100,110),-1),cv2.circle(im,(int(x),int(y)),2,(110,255,228),-1))
    return im
def _hand():
    a,m=PT['rub'];A=np.float32([[.98,0,-24],[0,.98,88]]);a=cv2.warpAffine(a,A,(W,H),flags=0);m=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;n=noise(H,W,26,3,.35);sh=ramp(np.clip(.54+.15*n+.06*noise(H,W,9,4)+.03*noise(H,W,1.2,5),0,.99),hx('2c1c06 5a3a0a 8c6418 b88a2a dab044 f0cc6c fae6a4'),.9).astype(np.uint8)
    e=(X-186)*.72+(Y-262)*.70;sl=cv2.dilate(m.astype(np.uint8),np.ones((25,25)))>0;sl&=e>0;v=.52-.006*((X-230)*-.7+(Y-300)*.72)+.09*np.sin(e/9.+noise(H,W,12,3))+.03*noise(H,W,1.5,4);si=ramp(np.clip(v,0,.99),hx('0c1a30 16294a 223c66 325484 466ea2 6089bc 80a4d0 a4c0e0'),.85).astype(np.uint8);ed=sl&((e<3)|~(cv2.erode(sl.astype(np.uint8),np.ones((5,5)))>0));si[ed]=OL;si[sl&(e>=3)&(e<14)]=np.clip(si[sl&(e>=3)&(e<14)].astype(int)+36,0,255);return (a,m),sl,si,sh
RUBS,SLV,SLI,SHEET=_hand()
BF=ORG['bside'];BFP=(np.pad(BF['im'],((110,110),(0,0),(0,0))),np.pad(BF['m'],((110,110),(0,0))));_bdep=cv2.distanceTransform(BFP[1].astype(np.uint8),cv2.DIST_L2,5)
_nu=np.where(BFP[1],1,0);_sph=np.sqrt(np.clip(1-((X-150)/150.)**2-((Y-262)/126.)**2,0.02,1));_na=(X-150)/(_sph+.55)*.75;_nb=(Y-262)/(_sph+.55)*.75
def brainnet(t,q,spk):
    im=_FB.copy();cp(im,(BFP[0],BFP[1]));r=np.random.default_rng(int(t*7));calm=ss(q,.45,1.)
    for i in range(int(7*spk*(1-.86*calm))+1):             # wild sparks running over the surface
        if calm>.97:break
        ys,xs=_SPT;j=r.integers(len(ys));x,y=xs[j],ys[j]
        lightn(im,(x,y),(x+r.integers(-46,46),y+r.integers(-34,34)),int(r.integers(9999)),1,1,(255,196,70))
    yf=lp(120,400,ss(q,0,.62));m=cv2.dilate(BFP[1].astype(np.uint8),np.ones((5,5)))>0;ln=((np.abs(((_na+_nb*.6)/17.)%1-.5)<.075)|(np.abs(((_na-_nb*.6)/17.)%1-.5)<.075));sag=yf+10*np.sin(X/24.+t*3);k=ln&m&(Y<sag);sh=np.roll(k,(2,2),(0,1))&m&(Y<sag);im[sh]=(im[sh]*.45).astype(np.uint8);im[k]=(120,250,226);e=m&(np.abs(Y-sag)<1.6);im[e]=(230,255,250)
    up=(~m)&(Y<sag-20)&(Y>sag-150)&ln&(q<.62)&(np.abs(X-150)<136);im[up]=(60,150,150);return im
ys_,xs_=np.nonzero(_bdep>26);_SPT=(ys_,xs_)
def card2(v,q,s,y):
    x,w,h=22,180,62;hh=max(3,int(h*ss(q,0,.13)));y0=y+(h-hh)//2;v[y0+4:y0+hh+4,x+4:x+w+4]=(10,8,14);v[y0-2:y0+hh+2,x-2:x+w+2]=(18,16,24);v[y0:y0+hh,x:x+w]=CREAM[y0:y0+hh,x:x+w]
    if q>.12:txt(v,(x+w//2,y+31),s,VT(48),(22,18,30),'mm')
    return x,y,w,h
def clock(v,x,y,r,q,t):
    cv2.circle(v,(x+3,y+4),r+3,(6,8,16),-1);cv2.circle(v,(x,y),r+3,OL,-1);cv2.circle(v,(x,y),r+1,(190,206,226),-1);cv2.circle(v,(x,y),r-3,(244,240,224),-1);cv2.ellipse(v,(x,y),(r-6,r-6),-90,0,360*q,(74,206,184),-1)
    for i in range(12):a=i*math.pi/6;cv2.line(v,(int(x+(r-7)*math.sin(a)),int(y-(r-7)*math.cos(a))),(int(x+(r-4)*math.sin(a)),int(y-(r-4)*math.cos(a))),(30,34,60),2 if i%3==0 else 1)
    a=2*math.pi*q;cv2.line(v,(x,y),(int(x+(r-9)*math.sin(a)),int(y-(r-9)*math.cos(a))),(30,34,60),3);cv2.line(v,(x,y),(x,y-r+10),(30,34,60),2);cv2.circle(v,(x,y),3,HOT,-1)
_dawn=None
def babyv(t):
    global _dawn
    if _dawn is None:_dawn=ramp(np.clip(.40+.34*np.exp(-(((X-60)/140)**2+((Y-90)/170)**2))+.04*noise(H,W,22,3)+.02*noise(H,W,2,5)-.0003*(Y-200),0,.99),hx('1c2a4c 34466c 5c6284 94829a c8a4a0 eec8a8 fce6c0 fff8e2'),.95).astype(np.uint8)
    im=_dawn.copy();a=PT['baby'][min(5,int(round(2.5+2.5*math.sin(t*2.1))))];cp(im,(a[...,:3],a[...,3]>0),0,1.5*math.sin(t*2.1));r=np.random.default_rng(3)
    for i in range(30):y=int((r.uniform(0,H)-t*r.uniform(6,18))%H);x=int(r.uniform(0,W)+5*math.sin(t+i))%W;im[y:y+2,x:x+2]=(255,244,206)
    return im
def placv(t,q):
    """the placenta alone; the storm sits in it, and thins"""
    im=_bgw.copy();a,m=PLA;puff(im,t,150,250,150,128,1-.7*q,.8*(1-q)*(.4+.4*math.sin(t*4)));dk=lp(.80,1.,q);y=112+3*math.sin(t*2);cp(im,(a,m),0,y,k=(dk,dk*.94,dk*1.04))
    puff(im,t+9,lp(120,90,q),lp(330,350,q),lp(96,50,q),lp(50,26,q),(1-q)*.9,.4,3);puff(im,t+4,lp(196,230,q),lp(166,150,q),lp(84,40,q),lp(40,20,q),(1-q)*.9,.5,5)
    if .08<t-c['lives']<.34:lightn(im,(120,150),(176,330),int(t*8),2,2,(190,110,255))
    return im
def weeks(v,t,a,b):
    """six weeks on one sheet; a small cloud walks along them"""
    q=ss(t,a,a+.22);x0,w,h=14,168,208;y0=int(lp(-230,34,q))
    if y0<-200:return
    s=np.zeros((h+8,w+8,3),np.uint8);s[:]=OL;s[2:h+2,2:w+2]=(244,238,220);s[2:30,2:w+2]=(222,70,72);txt(s,(w//2+2,16),'AFTER BIRTH',VT(32),(255,248,232),'mm');u=ss(t,a+.35,b)*6
    for i in range(6):
        yy=36+i*29;on=u>i+.05;s[yy:yy+25,8:36]=(40,60,104) if on else (196,190,176);txt(s,(22,yy+13),str(i+1),VT(32),(255,250,236) if on else (120,116,116),'mm')
        for j in range(7):xx=42+j*17;d=u-i-j/7.;s[yy+3:yy+21,xx:xx+14]=(120,150,204) if d>0 else (222,214,196);s[yy+3:yy+5,xx:xx+14]=(176,200,236) if d>0 else (240,234,220)
    i=int(min(5,u));j=(min(u,5.999)-i)*7;cx_,cy_=int(42+j*17),36+i*29+12
    for dx,dy,r_ in((-9,2,7),(0,-3,10),(10,2,8)):cv2.circle(s,(cx_+dx,cy_+dy),r_+2,OL,-1)
    for dx,dy,r_ in((-9,2,7),(0,-3,10),(10,2,8)):cv2.circle(s,(cx_+dx,cy_+dy),r_,(112,78,176),-1);cv2.circle(s,(cx_+dx-2,cy_+dy-2),max(2,r_-4),(166,130,220),-1)
    if int(t*7)%5==0:cv2.polylines(s,[np.array([(cx_+2,cy_+6),(cx_-3,cy_+14),(cx_+3,cy_+14),(cx_-2,cy_+22)],np.int32)],False,(255,226,90),2)
    ya=max(0,y0);p=s[ya-y0:];p=p[:479-ya];sh=v[ya+4:ya+4+p.shape[0],x0+5:x0+5+p.shape[1]];sh[:]=(sh*.4).astype(np.uint8);v[ya:ya+p.shape[0],x0:x0+p.shape[1]]=p
# ---------------------------------------------------------------- the film
CUT=['weeks','morn','fl','then','only','find','ves','dam','kid','fluid','tis','shak','again','clear','mag','vein','makes','bring','steady','deliv','pout','lives','keep','end',DUR-.55]
def frame(t):
    t=float(t);L=[]
    lab=lambda a,b,s1,s2='',acc=RED,y=366,ptr=None:L.append((a,b,s1,s2,acc,y,ptr))
    if t<c['weeks']:                                                     # the last jerk, then stillness
        sh=shake(t-.18,7);im=ward(t);v,p=view(im,*[a+b for a,b in zip(z(t,[(0,(146,294,1.16)),(c['why'],(146,297,1.17)),(c['weeks'],(142,318,1.30))]),(*sh,0))])
        lab(.03,c['why']-.03,'HER SEIZURE','IS OVER',GRN);lab(c['why'],c['weeks']-.05,"SO WHY ISN'T","SHE SAFE?",RED)
    elif t<c['morn']:
        a=c['weeks'];im=ward(t);v,p=view(im,*z(t,[(a,(134,368,1.66)),(c['morn'],(138,366,1.92))]));lab(a+.05,c['morn']-.05,'37 WEEKS','PREGNANT',GOLD)
    elif t<c['fl']:                                                      # this morning: the headache
        a=c['morn'];im=face(t,.62,1.0,-.5,(0,-.05),warm=1.);q=ss(t,c['head']-.1,c['head']+.2);v,p=view(im,*z(t,[(a,(150,236,1.14)),(c['fl'],(150,214,1.34))]))
        if q>0:
            for j in range(3):R=int(26+((t*1.7+j/3)%1)*70);x,y=p(196,112);cv2.ellipse(v,(x,y),(R,int(R*.8)),0,180,360,OL,5);cv2.ellipse(v,(x,y),(R,int(R*.8)),0,180,360,HOT,2)
        lab(a+.05,c['head']-.04,'THIS MORNING','',GOLD);lab(c['head'],c['fl']-.04,'A HEADACHE','',RED)
    elif t<c['then']:                                                    # flashing lights
        a=c['fl'];g=.6;im=face(t,1.0,.9,-.4,(.25*math.sin(t*6),0),glow=.3+.5*g);v,p=view(im,*z(t,[(a,(150,196,1.62)),(c['then'],(150,190,1.9))]));k=TL[:VH,:VW]<.10*g;v[k]=np.minimum(255,v[k].astype(int)+90).astype(np.uint8);zig(v,74,176,58,t,ss(t,a+.05,a+.45));zig(v,196,206,44,t+.4,ss(t,a+.25,a+.7),.8)
        lab(a+.05,c['then']-.05,'FLASHING LIGHTS','IN HER EYES',GOLD)
    elif t<c['only']:                                                    # seen only from the bed end and the window
        a=c['then'];im=ward(t);g=shake(t-a-.1,3) if t<c['now'] else (0,0);v,p=view(im,*[x+y for x,y in zip(z(t,[(a,(118,250,1.60)),(c['now'],(120,268,1.52)),(c['only'],(140,290,1.24))]),(*g,0))]);lab(a+.05,c['now']-.04,'HER WHOLE BODY','SHOOK',RED);lab(c['now'],c['only']-.05,'NOW SHE IS','STILL',BLU)
    elif t<c['find']:                                                    # the window
        a=c['only'];im=np.zeros((H,W,3),np.uint8);lt,ei=flick(t);im[:]=sky(H,W,t,lt,150,120)
        if ei>=0 and t-EV[ei][0]<.26:lightn(im,(160,30),(120,420),21,5,4) if EV[ei][4]==21 else lightn(im,(220,60),(236,300),27,3,3)
        r=np.random.default_rng(3)
        for i in range(80):x=int(r.integers(W));y=int((r.uniform(0,H)+t*r.uniform(420,620))%H);cv2.line(im,(x,y),(x-3,y+14),(110,130,180),1)
        v,p=view(im,*z(t,[(a,(150,240,1.5)),(c['find'],(150,220,1.14))]));lab(a+.05,c['find']-.04,'THAT WAS ONLY','THE LIGHTNING',GOLD)
    elif t<c['ves']:                                                     # follow the cloud down to where it starts
        a=c['find'];b=c['beg'];im=wombv(t,ss(t,a,a+.7)*(1-.25*ss(t,b,c['ves'])));v,p=view(im,*z(t,[(a,(120,120,1.75)),(b,(142,220,1.16)),(c['plac'],(128,150,1.45)),(c['ves'],(112,116,2.0))]))
        if t<a+.45:k=TL[:VH,:VW]>ss(t,a-.05,a+.45);s=sky(VH,VW,t,.1);v[k]=s[k]
        lab(a+.05,b-.04,'FIND','THE STORM',RED);lab(b,c['ves']-.05,'IT BEGINS IN','THE PLACENTA',RED,366,p(108,92) if t>c['plac']-.2 else None)
    elif t<c['dam']:                                                     # the bed of the placenta
        a=c['ves'];s=c['short'];im=bedv(t,ss(t,c['never'],s+.7),ss(t,c['never']-.1,c['never']+.2)*(1-ss(t,s-.1,s+.1)),ss(t,c['sends']-.05,c['sends']+.5));v,p=view(im,*z(t,[(a,(150,360,1.44)),(c['never'],(150,372,1.34)),(s,(150,300,1.14)),(c['sends'],(150,262,1.12)),(c['dam'],(150,330,1.36))]))
        lab(a+.05,c['never']-.03,'THE VESSELS','THAT FEED IT',GOLD,366);lab(c['never'],s-.05,'NEVER OPENED','PROPERLY',RED,366);lab(s,c['sends']-.03,'SHORT OF BLOOD','',RED);lab(c['sends'],c['dam']-.04,'IT SENDS OUT','SIGNALS',BLU)
    elif t<c['kid']:                                                     # the lining frays
        a=c['dam'];im=tunnel(t,ss(t,a+.15,c['kid']-.2));v,p=view(im,*z(t,[(a,(150,236,1.14)),(c['kid'],(150,232,1.46))]));lab(a+.05,c['kid']-.06,'THEY DAMAGE HER','VESSEL LINING',RED)
    elif t<c['fluid']:                                                   # kidneys, liver, brain
        a=c['kid'];hk=a+.13;hl=c['liv']+.06;hb=c['brn']+.42;cy=z(t,[(a,(150,820,1.12)),(c['liv']-.12,(150,800,1.2)),(c['liv']+.2,(150,730,1.26)),(c['brn']-.05,(150,700,1.2)),(c['brn']+.45,(150,300,1.12)),(c['fluid'],(150,296,1.30))]);im,y0=mapv(t,cy[1],1,[('kid',hk),('liv',hl),('brn',hb)])
        for h_,(x,y),sd in((hk,(236,844),3),(hk,(86,872),4),(hl,(96,762),5),(hb,(150,250),7)):
            if 0<=t-h_<.2:lightn(im,(x+(-30 if x>150 else 60),y-250-y0),(x,y-y0),sd+int(t*20)%3,3,3,(190,110,255))
        yc=float(np.interp(t,[a,hk,c['liv'],hl,c['brn'],hb,c['fluid']],[700,690,620,600,420,120,116]))-y0;puff(im,t,150,yc,170,60,1.2,.7*(.4+.4*math.sin(t*4)),2);v,p=view(im,cy[0],cy[1]-y0,cy[2]);
        lab(a+.04,c['liv']-.03,'KIDNEYS','',RED);lab(c['liv'],c['brn']-.02,'LIVER','',RED);lab(c['brn'],c['fluid']-.05,'AND THE BRAIN','',RED)
    elif t<c['tis']:
        a=c['fluid'];im=capv(t,ss(t,a,c['tis']-.1));v,p=view(im,*z(t,[(a,(150,262,1.14)),(c['tis'],(160,270,1.42))]));lab(a+.05,c['tis']-.05,'FLUID LEAKS OUT','',BLU,320)
    elif t<c['shak']:                                                    # inside a closed skull
        a=c['tis'];q=ss(t,a+.05,c['swells']+.35);im=BOX.draw(t,0.,.9*q,1-.92*q,.5+.4*q,.75*ss(t,c['swells'],c['swells']+.3));v,p=view(im,*z(t,[(a,(150,230,1.16)),(c['shak'],(150,214,1.30))]));lab(a+.05,c['shak']-.05,'THE TISSUE','SWELLS',RED)
    elif t<c['again']:                                                   # she looks fine. she is not
        a=c['shak'];im=ward(t);v,p=view(im,*z(t,[(a,(146,296,1.18)),(c['none'],(146,290,1.15)),(c['press'],(148,280,1.13)),(c['again'],(150,268,1.24))]))
        if t<c['press']:b=card2(v,t-a-.04,"IT'S OVER",206);cross(v,t-c['none']-.02,*b)
        lab(c['none']+.02,c['press']-.04,'NONE OF THAT','STOPPED',RED);lab(c['press'],c['again']-.05,'HER PRESSURE IS','STILL CLIMBING',RED)
    elif t<c['clear']:                                                   # the cloud is loading again
        a=c['again'];im,y0=mapv(t,300,1,[('brn',-9)]);puff(im,t,150,z(t,[(a,(0,110,1)),(c['clear'],(0,150,1))])[1]-y0,170,62,1.3,(.4+.4*math.sin(t*4))*.9,2)
        if (t-a)%1.0>.35 and (t-a)%1.0<.62:lightn(im,(118,150-y0),(168,270-y0),int(t*8),2,2,(190,110,255))
        v,p=view(im,*z(t,[(a,(150,250,1.14)),(c['clear'],(150,240,1.34))]));lab(a+.05,c['clear']-.05,'IT CAN HAPPEN','AGAIN',RED)
    elif t<c['mag']:                                                     # 1
        a=c['clear'];im=sidev(t);v,p=view(im,*z(t,[(a,(160,240,1.14)),(c['mag'],(204,262,1.36))]))
        for i in range(9):                                 # oxygen in through the mask
            u=(t*1.3+i/9)%1;x,y=p(lp(206,254,u),lp(250,288,u)+6*math.sin(u*7+i));1<x<VW-2 and 1<y<VH-2 and (cv2.circle(v,(x,y),3,(8,60,80),-1),cv2.circle(v,(x,y),2,(150,246,255),-1))
        lab(a+.05,c['mag']-.05,'CLEAR HER','AIRWAY',GRN)
    elif t<c['vein']:
        a=c['mag'];im=bag(t,t-a);v,p=view(im,*z(t,[(a,(156,190,1.16)),(c['vein'],(156,210,1.24))]))
    elif t<c['makes']:
        a=c['vein'];im=handv(t,t-a);v,p=view(im,*z(t,[(a,(142,226,1.14)),(c['makes'],(144,226,1.34))]));lab(a+.04,c['makes']-.05,'INTO THE VEIN','',GRN)
    elif t<c['bring']:
        a=c['makes'];im=brainnet(t,(t-a)/(c['bring']-a-.25),1);v,p=view(im,*z(t,[(a,(150,250,1.12)),(c['bring'],(150,256,1.2))]));lab(a+.05,c['bring']-.05,'ANOTHER SEIZURE','IS LESS LIKELY',GRN)
    elif t<c['steady']:                                                  # 3: down within the hour
        a=c['bring'];q=1-ss(t,c['down'],c['steady']-.2);im=BOX.draw(t,0.,.6+.25*q,.18,.35+.6*q,.8*q*(.7+.2*math.sin(t*4)),0,rate=1+q);v,p=view(im,*z(t,[(a,(150,214,1.20)),(c['hour'],(140,232,1.12)),(c['stroke']-.01,(140,230,1.16)),(c['stroke'],(196,214,1.9)),(c['steady'],(200,210,2.15))]))
        h_=c['hour']
        if h_-.05<t<c['stroke']:k=ss(t,h_-.05,h_+.15);clock(v,int(lp(-50,52,k)),104,32,ss(t,h_,c['stroke']+.4)*.98,t)
        lab(a+.05,h_-.04,'BRING THAT','PRESSURE DOWN',GRN);lab(h_,c['stroke']-.03,'WITHIN THE HOUR','',GOLD);lab(c['stroke'],c['steady']-.05,'BEFORE IT CAUSES','A STROKE',RED)
    elif t<c['deliv']:
        a=c['steady'];im=face(t,.85,.05,.55,(0,0),warm=.2);v,p=view(im,*z(t,[(a,(150,226,1.30)),(c['deliv'],(150,232,1.16))]));lab(a+.05,c['deliv']-.04,"ONCE SHE'S",'STEADY',GRN)
    elif t<c['pout']:
        a=c['deliv'];im=babyv(t);v,p=view(im,*z(t,[(a,(140,200,1.40)),(c['pout'],(146,230,1.16))]));lab(a+.05,c['pout']-.05,'DELIVER','THE BABY',GRN)
    elif t<c['lives']:                                                   # the source goes
        a=c['pout'];q=ss(t,c['out']-.05,c['lives']-.1);im,y0=mapv(t,2000,1,[],pl=1-q,sig=1-.8*q);puff(im,t,lp(150,170,q),1010+OFF-y0-60*q,150*(1-.5*q),70*(1-.4*q),1.2*(1-.85*q),.5*(.4+.4*math.sin(t*4)),2);v,p=view(im,*z(t,[(a,(150,290,1.30)),(c['lives'],(150,270,1.12))]));lab(a+.05,c['lives']-.05,'THE PLACENTA','COMES OUT TOO',GRN)
    elif t<c['keep']:
        a=c['lives'];q=ss(t,a+.45,c['keep']);im=placv(t,q);v,p=view(im,*z(t,[(a,(150,262,1.36)),(c['keep'],(150,254,1.14))]));lab(a+.05,c['keep']-.05,"THAT'S WHERE THE",'STORM LIVES',RED)
    elif t<c['end']:                                                     # still watching
        a=c['keep'];im=ward(t,AFT,calm=.9,lamp=1.1);puff(im_:=im,t,150+10*math.sin(t*.7),70,46,20,1.,.5*max(0,math.sin(t*9)),4);k=~AFT['sky'];b=ward(t,AFT,calm=.9,lamp=1.1);im[k]=b[k];v,p=view(im,*z(t,[(a,(150,262,1.12)),(c['six'],(158,300,1.18)),(c['end'],(160,310,1.26))]));weeks(v,t,a+.02,c['end']-.3)
        lab(a+.05,c['still2']-.03,'KEEP WATCHING','',GOLD);lab(c['still2'],c['six']-.03,'A SEIZURE CAN','STILL COME',RED);lab(c['six'],c['end']-.05,'UP TO 6 WEEKS','AFTER BIRTH',RED)
    else:                                                                # the sky closes in again, and we are back at the start
        a=c['end'];q=ss(t,c['eyes'],c['sky']+.5);bk=t>DUR-.55;im=ward(t,HEAD[0] if bk else AFT,calm=.9*(1-q),lamp=lp(1.1,.85,q));v,p=view(im,*z(t,[(a,(150,250,1.12)),(c['eyes'],(146,220,1.2)),(c['sky']+.1,(120,150,1.85)),(DUR-.55,(120,148,1.9)),(DUR,(146,294,1.16))]))
        if t<c['sky']+.6 and q<.95:pass
        None
        lab(a+.05,c['eyes']-.04,'THE LIGHTNING','HAS STOPPED',BLU);lab(c['eyes'],DUR-.42,'KEEP YOUR EYES','ON THE SKY',GOLD)
    gauge(v,t);tiles(v,t)
    for a,b,s1,s2,acc,y,ptr in L:LB(v,t,a,b,s1,s2,ptr,acc,y)
    return cuts(v,t,C,CUT)
if __name__=='__main__':main('afterstorm',frame,DUR,sys.argv)
