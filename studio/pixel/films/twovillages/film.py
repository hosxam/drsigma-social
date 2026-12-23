import sys;sys.path.insert(0,'/home/claude/px/vid/twovillages')
from folk2 import *
from folk2 import _SX,_SY,_BT
import world as Wd
from facep import paint
ME='/home/claude/px/vid/twovillages/'
C,DUR=cues('twovillages',dict(vil=('two villages',0,-.10),one=('one test',0,-.06),both=('both are',0,-.08),why=('so why',0,-.05),test=('the test',0,-.08),nine=('9 out',0,-.05),flag1=('and it',0,-.06),inten=('1 in',0,-.02),v1=('first village',0,-.08),h1=('100 people',0,-.08),half=('and half',0,-.05),c45=('it catches',0,-.06),n45=('45',0,0),w5=('it wrongly',1,-.05),n5=('5',0,0),so50=('so 50',0,-.06),r45=('and 45',0,-.05),bel=('believe it',0,-.05),v2=('second village',0,-.08),h2=('100 people',1,-.08),but=('but here',0,-.06),only=('only one',1,-.05),say=('say the',0,-.08),her=('catches her',0,0),then=('then it',0,-.06),n99=('99',0,0),and10=('and it',1,-.05),n10=('about 10',0,.05),p11=('11',0,-.04),one1=('one of',1,-.05),worse=('the test',2,-.08),just=('it just',0,-.08),more=('so it',0,-.05),good=('a good',0,-.08),isnt=('isnt always',0,0),trust=('so before',0,-.06),how=('ask how',0,-.08),like=('in people',0,-.05),rare=('if its',0,-.08),conf=('confirm it',0,-.06),end=('two women',1,-.08),paper=('same paper',0,-.04),word=('same word',0,-.04),ask=('now ask',0,-.06),live=('they live',0,-.0)),tail=1.05)
LOOP=DUR-.05
WLD=pickle.load(open(ME+'world.pkl','rb'));WA,WB,WG=pickle.load(open(ME+'assets_local/women.pkl','rb'))
WHT=(246,241,226);AMB=(230,150,30);MNT=(40,190,150);AM=(255,190,70);RD=(255,84,92);PL=(196,214,232);VIO=(150,110,240)
BT=np.tile(B8+.5,(66,38))[:H,:W]
# ------------------------------------------------ ground + people
def bg(k,cx,cy,z,light=1.):
    S=next((s for s in Wd.LV if s>=z*.8),4.);v=cv2.warpAffine(WLD[k,S],np.float32([[z/S,0,VW/2-cx*z],[0,z/S,VH/2-cy*z]]),(VW,VH),flags=0)
    if light!=1.:v=np.clip(v*light,0,255).astype(np.uint8)
    return v
@functools.lru_cache(200)
def sheetspr(n,q=0):
    """the paper a flagged person holds up. always the same paper"""
    w=max(5,int(n*.80))|1;h=max(6,n)|1;im=np.zeros((h+2,w+2,4),np.uint8);im[...,3]=255;im[...,:3]=(18,10,20);im[1:-1,1:-1,:3]=(250,246,232);im[-2,1:-1,:3]=(206,194,170);c=w//2+1;m=h//2+1
    if q:
        t=np.zeros((h+2,w+2,3),np.uint8);txt(t,(c,m+1),'?',VT(48) if n>26 else VT(32),(255,255,255),'mm');im[t[...,0]>120,:3]=(110,70,220);return im
    if n>16:im[2:max(3,n//7)+1,2:-2,:3]=(40,60,110)
    t=max(0,n//12);l=max(1,int(n*.26));im[m-t:m+t+1,c-l:c+l+1,:3]=(222,26,46);im[m-l:m+l+1,c-t:c+t+1,:3]=(222,26,46);return im
def crowd(v,p,z,t,L,bar=None,col=(110,255,214),fine=False):
    """L: dicts-as-tuples (x,y,look,h,tint,paper 0..1+,phase,halo,q) ; bar = world y of the scanner"""
    L=sorted(L,key=lambda a:a[1]);R=[(*p(a[0],a[1]),max(8,int(round(a[3]*z)))) for a in L]
    for a,(X,Y,h) in zip(L,R):
        if a[7] and -h<X<VW+h:halo(v,X,Y,h*(1.05+.14*math.sin(t*7+X)),{1:(255,40,50),2:(255,196,60),3:(255,240,200),4:(255,40,50)}[a[7]],.30 if a[7]==4 else .72)
        if a[7]==2 and 22<h<40:cv2.ellipse(v,(X,Y),(int(h*.52),int(h*.24)),0,0,360,(20,8,16),4);cv2.ellipse(v,(X,Y),(int(h*.52),int(h*.24)),0,0,360,(255,206,70),2)
    for a,(X,Y,h) in zip(L,R):
        if -h<X<VW+h and -4<Y<VH+h:shadow(v,X,Y,h)
    dn=bar is None
    for a,(X,Y,h) in zip(L,R):
        if not dn and a[1]>bar:gate(v,t,p,bar,z,col,fine);dn=True
        if -h<X<VW+h and -4<Y<VH+int(h*1.5):paste(v,person(a[2],h,a[6],a[4],2 if a[5]>.5 else 0),X,Y+(0))
    if not dn:gate(v,t,p,bar,z,col,fine)
    for a,(X,Y,h) in zip(L,R):
        if a[5]>.05 and -h<X<VW+h and -4<Y<VH+int(h*1.5):paste(v,sheetspr(max(7,int(h*.42*min(a[5],1.5))),a[8]),X+int(round(h*.20)),Y-int(h*.93))
def gate(v,t,p,ys,z,col,fine=False):
    x0,y0=p(20,ys);x1,_=p(280,ys);H_=int(21*z);xa,xb=max(0,x0),min(VW,x1);a,b=max(0,y0-H_),min(VH,max(0,y0))
    if b>a and xb>xa:
        q=v[a:b,xa:xb];yy=((np.arange(a,b)-(y0-H_))/H_)[:,None];xx=np.arange(xa,xb)[None];r=np.arange(a,b)[:,None]
        k=BTs[a:b,xa:xb]<(.16+.20*np.sin(yy*math.pi));q[k]=np.clip(q[k]*.45+np.array(col)*.62,0,255).astype(np.uint8)
        g=(((xx+r+int(t*40))%5<1)|((xx-r-int(t*40))%5<1)) if fine else ((r+int(t*60))%7<1)&(xx%2==0);g=np.broadcast_to(g,k.shape);q[g]=np.clip(q[g]*.35+np.array(col)*.75,0,255).astype(np.uint8)
    g0,g1=max(0,y0-1),min(VH,y0+int(8*z))
    if g1>g0 and xb>xa:q=v[g0:g1,xa:xb];k=BTs[g0:g1,xa:xb]<(.7*(1-(np.arange(g0,g1)-y0)/(8*z)))[:,None];q[k]=np.clip(q[k]*.55+np.array(col)*.42,0,255).astype(np.uint8)
    th=max(4,int(3.6*z));yt=y0-H_
    if -th<yt<VH+th:cv2.rectangle(v,(x0,yt-th-1),(x1,yt+1),(14,8,20),-1);cv2.rectangle(v,(x0,yt-th),(x1,yt),(222,226,232),-1);cv2.rectangle(v,(x0,yt-1),(x1,yt),(120,126,150),-1);[cv2.rectangle(v,(x,yt-th+1),(x+3,yt-2),col if (x//12+int(t*10))%3 else (255,255,255),-1) for x in range(x0+6,x1-4,12)]
    if 0<=y0<VH+2:cv2.line(v,(x0,y0),(x1,y0),tuple(int(c) for c in col),max(2,int(z)));cv2.line(v,(x0,y0),(x1,y0),(255,255,255),1)
    w=max(5,int(5*z))
    for x in(x0,x1):cv2.rectangle(v,(x-w//2-1,yt-th-3),(x+w//2+1,y0+3),(14,8,20),-1);cv2.rectangle(v,(x-w//2,yt-th-2),(x+w//2,y0+2),(150,156,176),-1);cv2.rectangle(v,(x-w//2,yt-th-2),(x-w//2+max(0,w//4),y0+2),(246,248,250),-1)
# ------------------------------------------------ the two villages: exactly 100 people each
_r=np.random.default_rng(323)
GX=np.array([33.+(i%10)*26+(5 if (i//10)%2 else -1) for i in range(100)])+_r.uniform(-1.5,1.5,100);GY=np.array([171.+(i//10)*24.4 for i in range(100)])+_r.uniform(-1.5,1.5,100)
PH=_r.uniform(0,9,100);PO=_r.permutation(100)
LKA=_r.integers(0,NL,100);LKB=_r.integers(0,NL,100)
# village one: 50 ill, 45 of them caught, 5 of the 50 healthy flagged
ILA=np.zeros(100,bool)
for r in range(10):ILA[r*10+_r.permutation(10)[:5]]=True
_ia=np.nonzero(ILA)[0];_ha=np.nonzero(~ILA)[0];MISA=np.array([_ia[j*10+_r.integers(10)] for j in range(5)]);FPA=np.zeros(100,bool);FPA[[_ha[j*10+_r.integers(10)] for j in range(5)]]=True;TPA=ILA.copy();TPA[MISA]=False;POA=TPA|FPA
# village two: 1 ill (a woman), caught; 10 of the 99 healthy flagged, none in the first two rows
ILB=np.zeros(100,bool);HERB=16;ILB[HERB]=True;LKB[HERB]=2;_c=[20,27,34,41,48,53,62,69,75,87];FPB=np.zeros(100,bool);FPB[_c]=True;TPB=ILB.copy();POB=TPB|FPB
assert ILA.sum()==50 and (~ILA).sum()==50 and TPA.sum()==45 and FPA.sum()==5 and POA.sum()==50 and not(FPA&ILA).any()
assert ILB.sum()==1 and (~ILB).sum()==99 and TPB.sum()==1 and FPB.sum()==10 and POB.sum()==11 and not(FPB&ILB).any() and LOOK[2][0]==2
# where the positives gather
def slots(pos,ill,cols,x0,dx,y0,dy,seed,force=None):
    idx=list(np.nonzero(pos)[0]);n=len(idx);S=[]
    for k in range(n):r=k//cols;m=min(cols,n-r*cols);S.append((150+(k%cols-(m-1)/2)*dx,y0+r*dy))
    q=np.random.default_rng(seed).permutation(n);idx=[idx[j] for j in q]
    if force is not None:j=idx.index(force[0]);idx[j],idx[force[1]]=idx[force[1]],idx[j]
    return {i:S[k] for k,i in enumerate(idx)}
SLA=slots(POA,ILA,10,0,25,206,41,5);SLB=slots(POB,ILB,6,0,38,262,88,4,(HERB,8));assert len(SLA)==50 and len(SLB)==11
idle=lambda t,k:int((t*.9+PH[k])%2.2>1.5)
P_=lambda cx,cy,z:(lambda x,y:(int(round((x-cx)*z+VW/2)),int(round((y-cy)*z+VH/2))))
def village(t,cam,k,tint,paper,hal=None,bar=None,enter=None,light=1.):
    cx,cy,z=cam;v=bg(k,cx,cy,z,light);p=P_(cx,cy,z);LK=LKA if k=='A' else LKB;L=[];n=0
    for i in range(100):
        x,y=GX[i],GY[i]
        if enter is not None:
            u=(t-enter-PO[i]*.0085)/.20
            if u<0:continue
            y-=16*(1-min(1,u))**2;n+=1
        else:n+=1
        L.append((x,y,int(LK[i]),24.5,tint[i],paper[i],idle(t,i),hal[i] if hal is not None else 0,0))
    crowd(v,p,z,t,L,bar);return v,p,n
def gather(t,cam,k,t0,h1,hal=None,bar=None,q=None,light=1.,real=None,only=False):
    """the ones without a paper leave, the positives step forward"""
    cx,cy,z=cam;v=bg(k,cx,cy,z,light);p=P_(cx,cy,z);A=k=='A';PO_,IL,SL,LK=(POA,ILA,SLA,LKA) if A else (POB,ILB,SLB,LKB);L=[];n=0
    for i in range(100):
        x,y=GX[i],GY[i];u=(t-t0-(PH[i]/9)*.12)/.62
        if PO_[i]:
            b=cl(u);b=b*b*(3-2*b);X,Y=SL[i];x,y=lp(x,X,b),lp(y,Y,b);h=lp(24.5,h1,b);w=2+int(t*13+i)%4 if 0<u<1 else idle(t,i);n+=1
            L.append((x,y,int(LK[i]),h,'r' if IL[i] else 'd' if only else 'p',1.,w,(hal(i) if hal else 0),q(i) if q else 0))
        elif u<1.25:
            s=-1 if x<150 else 1;b=max(0,u);L.append((x+s*190*b*b,y+6*b,int(LK[i]),24.5,'r' if IL[i] else 'p',0,2+int(t*13+i)%4 if u>0 else idle(t,i),0,0))
    crowd(v,p,z,t,L,bar,VIO if bar is not None else (110,255,214),bar is not None);return v,p,n
# ------------------------------------------------ HUD
_TW=functools.lru_cache(400)(lambda s:int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=VT(32))))
def chip3(v,t,t0,s,col,al='l',y=27,pulse=None,x=None,s2=None):
    """HUD chip, width fits the words. al l/r/c"""
    if t<t0:return
    y=int(lp(-60 if y<100 else y-26,y,ss(t,t0,t0+.15)));h=30 if s2 is None else 54;w=max(_TW(s),_TW(s2 or ''))+12
    if x is None:x={'l':14,'r':256-w,'c':(VW-w)//2}[al]
    else:x=int(x-w/2)
    if y<3:return
    if pulse is not None and 0<=t-pulse<.14:col=(255,255,255)
    v[y+3:y+h+3,x+3:x+w+3]=(10,6,14);v[y-1:y+h+1,x-1:x+w+1]=(12,8,18);v[y:y+h,x:x+w]=(34,24,44);v[y:y+2,x:x+w]=col;v[y+h-1,x:x+w]=(60,46,72);txt(v,(x+w//2,y+16),s,VT(32),col,'mm')
    if s2:txt(v,(x+w//2,y+40),s2,VT(32),col,'mm')
def gauge(v,t,t0,n,N,k=1.,y=27):
    """REAL POSITIVES: one block for every positive person"""
    if t<t0:return
    y=int(lp(-66,y,ss(t,t0,t0+.15)));x,w,h=14,242,54
    if y<3:return
    good=n/N>.5;col=RD;v[y+3:y+h+3,x+3:x+w+3]=(10,6,14);v[y-1:y+h+1,x-1:x+w+1]=(12,8,18);v[y:y+h,x:x+w]=(34,24,44);v[y:y+2,x:x+w]=col;txt(v,(x+8,y+16),'REAL',VT(32),(236,226,238),'lm');m=int(round(n*k));txt(v,(x+w-8,y+16),f'{m} OF {N}',VT(32),col,'rm')
    a=x+8;bw=w-16;v[y+30:y+47,a-1:a+bw+1]=(12,8,18)
    for i in range(N):
        x0,x1=a+int(i*bw/N),a+int((i+1)*bw/N)-1;c=np.array(RD if i<m else (104,112,136));v[y+31:y+46,x0:x1]=c;v[y+31:y+34,x0:x1]=np.clip(c+60,0,255);v[y+43:y+46,x0:x1]=(c*.65)
# ------------------------------------------------ papers, desk, faces
_INK=noise(120,220,2.2,9)+.6*noise(120,220,1,3);X3=lambda a:np.repeat(np.repeat(a,3,0),3,1)
def sheetart(who,w=122,h=104,st=True,big=False):
    y,x=np.mgrid[0:h,0:w];im=ramp(np.clip(.84-.10*x/w-.08*y/h+.03*noise(h,w,2,2),0,.99),hx('b8a88e d2c6ac e6dcc4 f2ecda faf6ea fffef8'),.7);im[:22]=ramp(np.clip(.60-.2*x[:22]/w-.012*y[:22],0,.99),hx('141c40 202c5c 30427e 4a60a0 7088c0'),.7);im[22:24]=(12,14,34);txt(im,(w//2,11),'TEST RESULT' if w>140 else 'RESULT',VT(32),(250,250,240),'mm')
    im[28:62,8:40]=(26,24,40);z=ramp(np.clip(.8-.016*np.mgrid[0:32,0:30][0],0,.99),(hx('6c3838 a86c48 d8aa74 ecca98') if who==0 else hx('164872 3a84b2 90c8e2 c8e8f4')),.7);s=person(LW[who],54)[:32];m=s[...,3]>0;c=(s.shape[1]-30)//2;s=s[:,c:c+30];m=m[:,c:c+30];z[:s.shape[0]][m]=s[...,:3][m];im[29:61,9:39]=z
    for i,l in enumerate((.9,.6,.8)):im[32+i*10:35+i*10,47:47+int(l*(w-58))]=(50,56,80) if i==0 else (132,134,148)
    for i in range(max(0,(h-70)//9)):im[70+i*9:72+i*9,9:w-12-(i*17)%30]=(172,172,178)
    im[0]=im[-1]=(90,80,70);im[:,0]=im[:,-1]=(90,80,70);im[-3:-1,1:-1]=(196,182,156);o=X3(im)
    if st:
        N=168;k=np.zeros((44,N,3),np.uint8);k[1:43,1:N-1]=255;k[5:39,5:N-5]=0;txt(k,(N//2,23),'POSITIVE',VT(48),(255,255,255),'mm');k=k[...,0]>110;k[:,1:]|=k[:,:-1].copy();k&=_INK[:44,:N]>-1.8;k=np.repeat(np.repeat(k.astype(np.uint8),3,0),3,1);a=(w-10)/N*.97;A=cv2.getRotationMatrix2D((N*1.5,66),-5 if who==0 else 4,a);A[0,2]+=w*1.5-N*1.5;A[1,2]+=(h-23)*3-66;m=cv2.warpAffine(k,A,(w*3,h*3),flags=0)>0;o[m]=(o[m]*.10+np.array([214,22,40])*.90).astype(np.uint8)
    return o
LW=[NL+1,NL+2];CLO.append(hx('4a220a 9c5410 c47218 e0922a f8c670 fff0cc'));CLO.append(hx('083630 166c5e 208a78 34a892 82d6c0 d8f6ec'));LOOK.append((2,8,8,0));LOOK.append((2,9,9,0))
SHT=[sheetart(0),sheetart(1)];SHB=sheetart(1,150,112)
WDP=hx('140810 2a1218 461e20 66302a 884a36 aa6a4a c88e68 e6b88e')
def wood(seed=4):
    y,x=np.mgrid[0:H,0:W].astype(float);r=np.random.default_rng(seed);b=(y//34).astype(int);off=r.uniform(0,90,40)[b];g=np.sin((y+3*np.sin(x/37+off)+1.5*np.sin(x/13+off))*1.15)+.6*np.sin((y+4*np.sin(x/61+off))*2.7);v=.52+.07*g+r.uniform(-.06,.06,40)[b]+.05*noise(H,W,2,seed)-.14*(x/W);v[(y%34)<1.5]-=.24;v[((y%34)>=1.5)&((y%34)<3)]+=.10;return ramp(np.clip(v,0,.99),WDP,.8)
WOOD=wood();DY=332
def warp(im,s,q):
    h,w=s.shape[:2];A=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),np.float32(q));z=(im.shape[1],im.shape[0]);return cv2.warpPerspective(s,A,z,flags=0),cv2.warpPerspective(np.ones((h,w),np.uint8),A,z,flags=0)>0
def lay(im,s,q,lift=0.):
    b,m=warp(im,s,q);d=int(4+36*lift);sh=np.roll(np.roll(m,d,0),int(d*.7),1)&~m;sh[:DY]=False;im[sh]=(im[sh]*.42).astype(np.uint8);im[cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0]=(24,14,18);im[m]=b[m]
@functools.lru_cache(400)
def _face(who,i,o,wo,sm,gx,gy):
    a=(WA,WB,[WG])[who][i];ys,xs=np.nonzero(a['face']);z=(slice(ys.min()//8*8,ys.max()+1),slice(xs.min()//8*8,xs.max()+1));r=a['im'].copy();r[z]=paint(a['im'][z],a['P'][z],a['face'][z],o=o,worry=wo,gaze=(gx,gy),smile=sm,nz=a['nz'][z]);m=a['m']
    if who==1:w=int(r.shape[1]*1.08);r=cv2.resize(r,(w,r.shape[0]),interpolation=0);m=cv2.resize(m.astype(np.uint8),(w,m.shape[0]),interpolation=0)>0
    return r,m
def face(im,who,i,x,y,o=1.,wo=.6,sm=0.,g=(0,0),clip=None):
    q=lambda x,n:round(x*n)/n;a,m=_face(who,i,q(o,8),q(wo,5),q(sm,4),q(g[0],10),q(g[1],10));h,w=m.shape;x0,y0=int(round(x-w/2)),int(round(y));c0,c1=(0,W) if clip is None else clip;A,B,C_,D=max(0,y0),min(H,y0+h),max(c0,x0),min(c1,x0+w)
    if A<B and C_<D:u=(slice(A-y0,B-y0),slice(C_-x0,D-x0));k=m[u];im[A:B,C_:D][k]=a[u][k]
def blink(t,o=1.,f=.9):p=(t+f)%2.9;return o*(1-math.sin(math.pi*p/.17)) if p<.17 else o
def backs():
    o=[]
    for k,cx in(('A',178),('B',128)):
        v=cv2.warpAffine(WLD[k,2.],np.float32([[1.05,0,75-cx*2.1],[0,1.05,0-8*2.1]]),(150,H),flags=0);v=(v*np.array([.66,.62,.70])).astype(np.uint8);o.append(v)
    return np.concatenate(o,1)
BACK=backs();QDL=[[(29,352),(136,350),(141,444),(20,447)],[(163,350),(270,352),(280,447),(159,444)]]
def desk(t,fall=(1.,1.),turn=0.,o=(1.,1.),wo=(.6,.6),g=((0,0),(0,0)),lit=0.,sm=(0,0),hop=(0,0),dy=(0,0)):
    im=BACK.copy()
    if lit>0:im=np.clip(im*(1+.55*lit),0,255).astype(np.uint8)
    i=min(2,int(turn*2.99));face(im,0,i,82+3*turn,86+dy[0],o[0],wo[0],sm[0],g[0],(0,150));face(im,1,i,219-3*turn,86+dy[1],o[1],wo[1],sm[1],g[1],(150,W))
    im[:,147:153]=(18,10,20);im[:,148:152]=WHT;im[:,151]=(180,168,150)
    s=im[DY-7:DY+1];s[:]=(s*.55).astype(np.uint8);im[DY:]=WOOD[DY:];im[DY:DY+2]=(255,214,166);im[DY+2:DY+4]=(120,60,44);im[DY-1]=(18,8,10)
    for j in(0,1):
        k=1-fall[j];Q=QDL[j];cx,cy=(82,400) if j==0 else (218,400);s=1+.35*k+.07*hop[j];d=(-1 if j==0 else 1)
        if k>=1.6:continue
        q=[((x-cx)*s+cx+d*10*k,(y-cy)*(s+.2*k)+cy-190*k-5*hop[j]) for x,y in Q]
        if k>0:q[1]=(q[1][0],q[1][1]-26*k*d);q[3]=(q[3][0],q[3][1]+20*k*d)
        lay(im,SHT[j],q,min(1,k)+.12*hop[j])
    return im
def dust(im,t,t0,x,n):
    q=t-t0;r=np.random.default_rng(n)
    if 0<q<.5:
        for i in range(34):
            a=r.uniform(-1,1);X=x+a*(50+120*q*r.uniform(.4,1));Y=(448 if i%2 else 352)-90*q*r.uniform(.2,1)+160*q*q
            if q<r.uniform(.2,.5):cv2.circle(im,(int(X),int(Y)),1 if i%3 else 2,(240,216,180),-1)
F0,F1=.17,.34
def hook(t):
    f=[ss(t,-.10,F0)**1.7,ss(t,-.02,F1)**1.7];w=ss(t,.3,.5);im=desk(t,f,0,(1.05+.2*w,1.05+.2*w),(w,w),((0,-.24*ss(t,.1,.3)),)*2,0,(0,0),(0,0),[-3*math.exp(-max(0,t-q)*7)*(t>q) for q in(F0,F1)]);dust(im,t,F0,82,12);dust(im,t,F1,218,20);a=shake(t-F0,7);b=shake(t-F1,8);return im,a[0]+b[0],a[1]+b[1]
# ------------------------------------------------ the map
def mapart():
    y,x=np.mgrid[0:H,0:W].astype(float);n0,n1,n2=noise(H,W,22,3),noise(H,W,6,4),noise(H,W,1.6,5);s=(x-60)*.55+(y-250)*1.0+34*n0;im=ramp(np.clip(.60+.16*n0+.07*n1+.05*n2+.05*np.sin((y+7*np.sin(x/21)+x*.3)*.8)-.12*y/H,0,.99),Wd.SAND,.85);g=ramp(np.clip(.42+.2*n0+.09*n1+.08*n2,0,.99),Wd.GRAS,.85);k=s+(BT-.5)*46>12;im[k]=g[k]
    pts=np.concatenate([bez([(83,262),(86,330),(40,380),(92,430)],30),bez([(92,430),(140,476),(218,486),(219,410)],30)]);d,_=polyd(x,y,pts)[:2];im[d<9.5]=(im[d<9.5]*.45).astype(np.uint8);r=ramp(np.clip(.74+.1*n1+.05*n2-.10*(np.abs(d-4)<.8),0,.99),Wd.SAND,.8);im[d<8]=r[d<8]
    for k,ox,oy in(('A',20,96),('B',156,246)):
        a=cv2.resize(WLD[k,2.][92:900],(126,170),interpolation=cv2.INTER_AREA);a=np.clip(a*1.12,0,255).astype(np.uint8);yy,xx=np.mgrid[0:170,0:126];e=np.minimum(np.minimum(xx,125-xx),np.minimum(yy,169-yy))+3.5*n1[:170,:126];m=e>4;b=(e<=4)&(e>2.2);im[oy:oy+170,ox:ox+126][b]=(im[oy:oy+170,ox:ox+126][b]*.45).astype(np.uint8);im[oy:oy+170,ox:ox+126][m]=a[m]
    q=Wd.P(1.);q.im=im
    for i,(X,Y,h) in enumerate(((22,300,22),(118,300,20),(150,130,24),(196,90,22),(262,120,20),(30,350,20),(170,180,22),(240,200,20))):Wd.palm(q,X,Y,h,10,i)
    for i,(X,Y) in enumerate(((150,330),(136,386),(262,466),(170,450),(290,300),(24,470),(60,496),(280,500),(140,504))):Wd.tree(q,X,Y,8,i)
    return q.im,pts
MAP,ROAD=mapart()
def mapscene(t,cam,lit=0):
    im=MAP.copy()
    for k,ox,oy in(('A',20,96),('B',156,246)):
        LK=LKA if k=='A' else LKB
        for i in np.argsort(GY):
            X,Y=int(ox+GX[i]*.42),int(oy+(GY[i]-46)*.42);im[Y,X:X+4]=(im[Y,X:X+4]*.5).astype(np.uint8);paste(im,person(int(LK[i]),10,0),X,Y-(int((t*2+PH[i])%4)==0))
    for i in range(3):       # clouds pass under us
        x=(60+i*130+t*26)%420-60;y=(70,250,430)[i];m=np.zeros((H,W),np.uint8);[cv2.ellipse(m,(int(x+a),int(y+b)),(r,r//2),0,0,360,1,-1) for a,b,r in((0,0,26),(22,-6,20),(-22,3,16))];s=np.roll(np.roll(m,26,0),18,1)>0;im[s]=(im[s]*.68).astype(np.uint8)
    return view(im,*cam)
# ------------------------------------------------ what the test does: ten ill, ten healthy
_pl=hx('120c24 1e1438 2e2050 40306c 58468a 7662a6 9a86c0 c4b4dc')
def plumbg():
    a=WLD['A',2.][300:300+VH,40:40+VW].astype(float)@np.array([.3,.59,.11])/255;y,x=np.mgrid[0:VH,0:VW];return ramp(np.clip(a*1.05+.08-.10*x/VW,0,.99)[:VH,:VW],_pl,.6)
PLUM=plumbg();TX=[34,84,135,186,236];TLK=[0,2,1,9,6,8,5,3,4,11,10,0,7,2,9,1,6,3,8,5];MIS1=7;WR1=12
def tenscene(t):
    c=C;v=PLUM.copy();L=[];a=lp(70,214,cl((t-c['test']-.45)/1.45));b=lp(214,362,cl((t-c['flag1']-.02)/1.35));ys=a if t<c['flag1'] else b;p=lambda x,y:(int(x)-0 if 21<x<279 else (4 if x<150 else 265),int(y));n=m=0
    cv2.line(v,(12,212),(258,212),(24,16,40),4);cv2.line(v,(12,212),(258,212),(150,130,190),1)
    for k in range(20):
        r=k//5;x,y=TX[k%5]+(4 if r%2 else -4),(142,202,284,346)[r];ill=k<10;hit=ys>y+3 and t>c['test']+.45;pos=hit and ((ill and k!=MIS1) or k==WR1);n+=pos and ill;m+=pos and not ill;pop=1+.5*math.exp(-(ys-y)/14) if pos else 0;L.append((x,y,TLK[k],50,'r' if ill else 'p',pop,int((t*1.1+k*.7)%2.2>1.5),(1 if ill else 2) if pos else 0,0))
    crowd(v,p,1.,t,L,ys if 72<ys<360 else None);w=v
    if ys>202+3 and t>c['nine']-.0:pass
    return v,n,m
# ------------------------------------------------ the road
def ride(t,t0,t1):
    k=cl((t-t0)/(t1-t0));y,x=_SY,_SX;hz=250;f=ss(k,.15,.85);sky=lambda pal,l:ramp(np.clip(l,0,.99),hx(pal),.8)
    s=.25+.62*(y/hz)**1.2+.08*np.sin(x/40+y/9+t)*np.exp(-((y-120)/60)**2);v=sky('341c44 5c2a54 96405a cc6452 f09a5a fcd08c',s);w=sky('123058 1c4c80 3274a8 5ca0c8 98cce0 d4f0f0',s);m=BTs<f;v[m]=w[m]
    sx,sy=200-20*k,int(lp(196,150,k));cv2.circle(v,(int(sx),sy),25,(255,196,110),-1);cv2.circle(v,(int(sx),sy),21,(255,240,190),-1)
    q=t-t0
    for sp,b,am,wl,pa,pb,lt in((26,226,16,60,'5c2a54 7c3c58 a05a60','1c4c60 2a6470 3e8080',.5),(60,250,20,44,'5a2830 8c4a3c b87850','123c30 1e5a3c 34804c',.55)):
        X=x+q*sp;h=b-am*(np.sin(X/wl)+.5*np.sin(X/wl*2.3+1));k1=y>h;vv=np.clip(lt+.35*np.exp(-(y-h)/8)-.004*(y-h)+.08*np.sin(X/5+y/3),0,.99);A,B_=ramp(vv,hx(pa),.8),ramp(vv,hx(pb),.8);v[k1&~m]=A[k1&~m];v[k1&m]=B_[k1&m]
    X=x+q*170;k1=y>272;n=Wd._n[1][y.astype(int)%512,X.astype(int)%512];vv=np.clip(.58+.14*n-.0012*(y-272),0,.99);A,B_=ramp(vv,Wd.SAND,.85),ramp(vv*.85,Wd.GRAS,.85);v[k1&~m]=A[k1&~m];v[k1&m]=B_[k1&m];k1=(y>300)&(y<372);vv=.50+.07*n-.14*(np.abs(y-318)<3)-.14*(np.abs(y-352)<4)+.2*(y<303);v[k1]=ramp(np.clip(vv,0,.99),Wd.SAND,.85)[k1]
    im=np.zeros((H,W,3),np.uint8);im[:VH,:VW]=v;S=Wd.P(1.);S.im=im
    for j in range(5):
        xx=(j*96-q*170+60)%480-90
        if xx<290:(Wd.palm(S,xx,300,44,20,j) if (xx/270+.0)>f*1.25-.05 else Wd.tree(S,xx,300,20,j))
    v=S.im[:VH,:VW].copy();bx=int(118+8*math.sin(q*3));by=int(342+1.6*math.sin(q*31));I=Image.fromarray(v);d=ImageDraw.Draw(I);ol=(18,8,16)
    d.ellipse((bx-92,by+4,bx+112,by+20),fill=(66,34,40))
    # the scanner, standing on the bed
    x0,x1,yt,yb=bx-82,bx+10,by-150,by-36
    d.rectangle((x0-5,yt-14,x1+5,yt+2),fill=(222,226,232),outline=ol);d.rectangle((x0-4,yt-2,x1+4,yt+1),fill=(120,126,150))
    for xx in range(x0+4,x1-4,12):d.rectangle((xx,yt-10,xx+5,yt-6),fill=(110,255,214) if (xx//12+int(t*10))%3 else (255,255,255))
    for xx in(x0,x1):d.rectangle((xx-5,yt+2,xx+5,yb),fill=(150,156,176),outline=ol);d.rectangle((xx-4,yt+3,xx-2,yb-1),fill=(246,248,250))
    # pickup
    d.rectangle((bx-96,by-36,bx+22,by-4),fill=(214,92,48),outline=ol);d.rectangle((bx-95,by-35,bx+21,by-30),fill=(250,160,96));d.rectangle((bx-95,by-12,bx+21,by-5),fill=(142,48,36))
    for xx in range(bx-84,bx+14,20):d.line((xx,by-28,xx,by-13),fill=(170,64,40))
    d.polygon([(bx+22,by-4),(bx+22,by-70),(bx+62,by-70),(bx+78,by-38),(bx+108,by-34),(bx+112,by-4)],fill=(226,104,54),outline=ol);d.polygon([(bx+30,by-64),(bx+58,by-64),(bx+71,by-38),(bx+30,by-38)],fill=(60,92,128),outline=ol);d.polygon([(bx+34,by-62),(bx+42,by-62),(bx+34,by-46)],fill=(170,212,232));d.line((bx+24,by-68,bx+60,by-68),fill=(255,186,120));d.line((bx+80,by-35,bx+106,by-32),fill=(255,186,120));d.rectangle((bx+23,by-12,bx+111,by-5),fill=(142,48,36));d.rectangle((bx+104,by-28,bx+111,by-20),fill=(255,244,190),outline=ol);d.rectangle((bx+106,by-9,bx+118,by-2),fill=(150,156,176),outline=ol);d.line((bx+68,by-36,bx+68,by-8),fill=(142,48,36));d.rectangle((bx+34,by-32,bx+40,by-30),fill=(60,24,24))
    for xx in(bx-62,bx+82):
        d.ellipse((xx-18,by-17,xx+18,by+19),fill=ol);d.ellipse((xx-16,by-15,xx+16,by+17),fill=(44,38,52));d.ellipse((xx-8,by-7,xx+8,by+9),fill=(176,180,196),outline=ol)
        for a in range(4):an=q*14+a*1.571;d.line((xx,by+1,xx+7*math.cos(an),by+1+7*math.sin(an)),fill=(70,66,86))
    v=np.array(I);yy=np.arange(yt+2,yb);g=v[yt+2:yb,x0+6:x1-5];kk=BTs[yt+2:yb,x0+6:x1-5]<.34;g[kk]=np.clip(g[kk]*.45+np.array((110,255,214))*.6,0,255).astype(np.uint8);g[(yy+int(t*60))%7<1]=(170,255,230)
    r=np.random.default_rng(3)
    for j in range(20):
        u=(t*r.uniform(1.5,3)+r.uniform())%1;X_0=bx-80-90*u;R=int(2+9*u)
        if r.uniform()>u*.6:cv2.circle(v,(int(X_0),int(by+12-26*u*r.uniform(.3,1))),R//2+1,(214,170,124) if f<.5 else (170,176,150),-1 if j%2 else 1)
    x_=(yt+0)
    return v,(bx-36,yt)
# ------------------------------------------------ fifty healthy against ninety nine
CA=[int(i) for i in np.nonzero(~ILA)[0]];CB=[int(i) for i in np.nonzero(~ILB)[0]]
def compare(t):
    a,b=C['just'],C['more'];v=bg('B',150,279,1.);u=bg('A',150,279,1.);v[:228]=u[60:288];cv2.rectangle(v,(0,226),(VW,231),(18,10,20),-1);cv2.rectangle(v,(0,227),(VW,230),WHT,-1);L=[];wa=wb=0;na=nb=0
    for S,IDX,FP,LK,y0 in((0,CA,FPA,LKA,96),(1,CB,FPB,LKB,266)):
        cc=0
        cols=10 if S==0 else 20;tot=0
        for n,i in enumerate(IDX):
            r,q=n//cols,n%cols;x=(10 if S==0 else 18)+q*(11.4 if S==0 else 12.3);y=y0+r*24+(q%2)*3;tq=a+.08+(q/20)*.62+.02*r;e=(t-tq)/.14
            if e<0:continue
            y-=10*(1-min(1,e))**2;cc+=1;po=0
            if FP[i]:
                tt=b+.06+(q/20)*.7+.02*r;po=0 if t<tt else 1+.7*math.exp(-(t-tt)*9);tot+=t>=tt
            L.append((x,y,int(LK[i]),22,'p',po,idle(t,i),2 if po else 0,0))
        if S==0:na,wa=cc,tot
        else:nb,wb=cc,tot
    crowd(v,lambda x,y:(int(round(x)),int(round(y))),1.,t,L);assert len(CA)==50 and len(CB)==99
    chip3(v,t,a,f'HEALTHY {na}',PL,y=84,x=197);chip3(v,t,a,f'HEALTHY {nb}',PL,y=200,x=76)
    if t>b:chip3(v,t,b,f'WRONG {wa}',AM,'r',122);chip3(v,t,b,f'WRONG {wb}',AM,y=200,x=209)
    return v
# ------------------------------------------------ the film
WIDE=(150,279,1.)
def frame(t):
    c=C;N='';bA=lambda:lp(140,428,cl((t-c['c45']-.02)/.95))
    if t<c['vil'] or t>=LOOP:
        T=0. if t>=LOOP else t;im,dx,dy=hook(T);v,p=view(im,150+dx,260+dy,lp(1.,1.05,ss(T,.4,c['vil'])));LB(v,t,.08,c['vil']-.03,'TWO WOMEN','',None,RED,30)
    elif t<c['both']:
        a=c['vil'];v,p=mapscene(t,keys(t,[(a,(150,262,1.45)),(a+.55,(150,262,1.03)),(c['both'],(150,266,1.0))]));LB(v,t,a+.02,c['one']-.03,'TWO VILLAGES','',None,BLU,30);LB(v,t,c['one'],c['both']-.03,'ONE TEST','',None,MNT,30)
    elif t<c['test']:
        a=c['both'];w=c['why'];tn=ss(t,w+.25,w+.75);gz=.26*ss(t,a+.35,a+.6)*(1-.4*tn);im=desk(t,(1,1),tn,(blink(t,1.15,.3),blink(t+.5,1.15)),(.9,.9),((gz,0),(-gz,0)),0,(0,0),[math.sin(math.pi*cl((t-a-.05-.1*j)/.3)) for j in(0,1)],(.8*math.sin(t*2.6),.8*math.sin(t*2.3+1)));v,p=view(im,*keys(t,[(a,(150,262,1.06)),(w,(150,262,1.0)),(c['test'],(150,258,1.06))]));LB(v,t,a+.02,w-.04,'BOTH POSITIVE','',None,RED,30);LB(v,t,w,c['test']-.05,'WHY IS ONLY ONE','LIKELY TO BE ILL?',None,BLU,30)
    elif t<c['v1']:
        v,n,m=tenscene(t);chip3(v,t,c['test']+.1,f'CAUGHT {n}',RD);chip3(v,t,c['flag1'],f'WRONG {m}',AM,'r');LB(v,t,c['test']+.03,c['flag1']-.04,'IT CATCHES 9','OUT OF 10 ILL',None,RED);LB(v,t,c['flag1'],c['v1']-.05,'IT WRONGLY FLAGS','1 IN 10 WHO ARE',None,AMB) if 0 else LB(v,t,c['flag1'],c['v1']-.05,'WRONGLY FLAGS','1 IN 10 HEALTHY',None,AMB)
    elif t<c['so50']:
        a=c['v1'];hf=c['half'];ys=bA();on=lambda i:t>hf+.05+(GX[i]+GY[i]*.4)/460*.55;ps=lambda i:t>c['c45'] and ys>GY[i]+3
        ti=[('r' if ILA[i] else 'p') if on(i) else '' for i in range(100)];pa=[1+.6*math.exp(-(ys-GY[i])/16) if POA[i] and ps(i) else 0 for i in range(100)];wr=t>c['w5'];hl=[2 if FPA[i] and wr else 0 for i in range(100)];g=c['w5']
        cam=keys(t,[(a,(150,268,1.35)),(a+.9,(150,279,1.)),(g-.05,(150,279,1.)),(c['so50'],(150,279,1.05))]);v,p,n=village(t,cam,'A',ti,pa,hl,ys if c['c45']<t<c['c45']+.97 else None,a+.12)
        nr=sum(1 for i in range(100) if ILA[i] and on(i));nc=sum(1 for i in range(100) if TPA[i] and ps(i));nw=5 if t>c['n5']-.02 else sum(1 for j in range(5) if t>g+.05+j*.12)
        if t<c['c45']:chip3(v,t,a+.1,f'PEOPLE {n}',WHT)
        else:chip3(v,t,c['c45'],f'CAUGHT {nc}',RD,pulse=c['n45'])
        if t<g:chip3(v,t,hf,f'ILL {nr}',RD,'r')
        else:chip3(v,t,g,f'WRONG {nw}',AM,'r')
        LB(v,t,a+.03,hf-.04,'FIRST VILLAGE','100 PEOPLE' if t>c['h1'] else '100 PEOPLE',None,AMB);LB(v,t,hf,c['c45']-.04,'HALF OF THEM','ARE ILL',None,RED);LB(v,t,c['c45'],g-.04,'IT CATCHES 45','',None,RED);LB(v,t,g,c['so50']-.05,'IT WRONGLY','FLAGS 5',None,AMB)
    elif t<c['v2']:
        a=c['so50'];b=c['r45'];w=c['bel'];hl=lambda i:4 if t>b+.0 and ILA[i] and (t-b)*1.6>SLA[i][0]/300 else 0
        v,p,n=gather(t,keys(t,[(a,(150,279,1.05)),(a+.7,(150,279,1.)),(w-.02,(150,279,1.)),(w+.12,(150,282,1.05)),(c['v2'],(150,282,1.05))]),'A',a,34,hl)
        if t<b:chip3(v,t,a,'POSITIVE 50',WHT,'c')
        else:gauge(v,t,b,45,50,ss(t,b+.05,b+.62))
        LB(v,t,a+.02,b-.04,'50 PEOPLE','HOLD A POSITIVE',None,BLU);LB(v,t,b,w-.03,'45 REALLY','HAVE IT',None,RED);LB(v,t,w,c['v2']-.03,'BELIEVE IT','',None,GRN)
    elif t<c['p11']:
        a=c['v2'];b=c['but'];o=c['only'];s=c['say'];th=c['then'];n9=c['and10']
        yh=GY[HERB];ys=lp(140,yh+9,ss(t,s+.05,c['her']+.05)) if t<th else lp(yh+9,428,cl((t-th)/(n9-th-.05)));ps=lambda i:t>s and ys>GY[i]+3;on=lambda i:t>b+.05+(GX[i]+GY[i]*.4)/460*.5
        ti=[('r' if ILB[i] else 'p') if on(i) else '' for i in range(100)];pa=[1+.6*math.exp(-(ys-GY[i])/16) if POB[i] and ps(i) else 0 for i in range(100)];fl=sum(1 for j,i in enumerate(_c) if t>n9+.05+j*.07);hl=[1 if ILB[i] and t>o else 2 if FPB[i] and _c.index(i)<fl else 0 for i in range(100)]
        cam=keys(t,[(a,(150,268,1.35)),(a+.9,WIDE),(o-.05,WIDE),(o+.45,(GX[HERB],yh-8,3.4)),(th-.02,(GX[HERB],yh-8,3.7)),(th+.5,WIDE),(c['p11'],WIDE)]);v,p,n=village(t,cam,'B',ti,pa,hl,ys if s<t<n9-.04 else None,a+.12)
        if t<th:chip3(v,t,a+.1,f'PEOPLE {n}',WHT)
        elif t>=n9:chip3(v,t,n9,'CAUGHT 1',RD)
        else:chip3(v,t,th,f'HEALTHY {sum(1 for i in range(100) if not ILB[i] and ps(i))}',PL)
        if t>=o and t<n9:chip3(v,t,o,'ILL 1',RD,'r')
        if t>=n9:chip3(v,t,n9,f'WRONG {fl}',AM,'r',pulse=c['n10']+.3)
        LB(v,t,a+.03,b-.04,'SECOND VILLAGE','100 PEOPLE AGAIN',None,BLU);LB(v,t,b,s-.04,'BUT HERE','ONLY 1 IS ILL',None,RED);LB(v,t,s,th-.04,'SAY THE TEST','CATCHES HER',None,MNT);LB(v,t,th,n9-.04,'THEN IT MEETS','99 HEALTHY PEOPLE',None,BLU);LB(v,t,n9,c['p11']-.05,'IT WRONGLY','FLAGS ABOUT 10',None,AMB)
    elif t<c['worse']:
        a=c['p11'];b=c['one1'];v,p,n=gather(t,keys(t,[(a,WIDE),(a+.7,(150,279,1.)),(b,(150,279,1.)),(c['worse'],(150,300,1.1))]),'B',a,58,lambda i:1 if ILB[i] and t>b else 0,light=1-.5*ss(t,b,b+.2),only=t>b+.08)
        if t>b:
            gauge(v,t,b,1,11,1.)
        else:chip3(v,t,a,'POSITIVE 11',WHT,'c')
        LB(v,t,a+.02,b-.04,'11 POSITIVES','',None,BLU);LB(v,t,b,c['worse']-.04,'ONLY 1','IS REAL',None,RED)
    elif t<c['just']:
        a=c['worse'];v,q=ride(t,a,c['just']);chip3(v,t,a+.05,'SAME TEST',MNT,'c');LB(v,t,a+.03,c['just']-.04,'THE TEST','DID NOT GET WORSE',None,MNT)
    elif t<c['good']:
        v=compare(t);LB(v,t,c['just']+.03,c['more']-.04,'IT JUST MET MORE','HEALTHY PEOPLE',None,BLU);LB(v,t,c['more'],c['good']-.04,'MORE CHANCES','TO BE WRONG',None,AMB)
    elif t<c['trust']:
        a=c['good'];v,p,n=gather(t,(150,279,1.+.05*(t-a)),'B',a-5,58,None,None,None,.62);u=t-a-.04;z=card(v,u,'A GOOD TEST','IS ALWAYS RIGHT',176);cross(v,t-c['isnt'],*z);dx=shake(t-c['isnt']-.1,6);v=np.roll(v,int(dx[0]),1)
    elif t<c['how']:
        a=c['trust'];im=np.zeros((H,W,3),np.uint8);im[:]=BIGB;face(im,2,0,150,14+.9*math.sin(t*2.4),blink(t-a+.2,1.05),.9,0,(0,lp(0,-.22,ss(t,a+.3,a+.55))));s=im[DY+14:DY+22];s[:]=(s*.55).astype(np.uint8);im[DY+22:]=WOOD[DY+22:];im[DY+22:DY+24]=(255,214,166);k=1-ss(t,a,a+.22);lay(im,SHB,[(74+0*k,362-160*k),(226,360-130*k),(238,462-110*k),(62,465-120*k)],k);v,p=view(im,*keys(t,[(a,(150,262,1.02)),(c['how'],(150,268,1.10))]));LB(v,t,a+.03,c['how']-.04,'BEFORE YOU TRUST','A POSITIVE',None,RED,30)
    elif t<c['rare']:
        a=c['how'];l=c['like'];hl=[1 if ILB[i] else (3 if t>l and abs(((t-l)*330)-math.hypot(GX[i]-GX[HERB],GY[i]-GY[HERB]))<26 else 0) for i in range(100)];v,p,n=village(t,keys(t,[(a,(GX[HERB],GY[HERB]+20,2.2)),(a+.85,WIDE),(c['rare'],(150,279,1.03))]),'B',['r' if ILB[i] else 'p' for i in range(100)],[0]*100,hl);chip3(v,t,a+.05,'ILL 1',RD);chip3(v,t,a+.05,'PEOPLE 100',WHT,'r');LB(v,t,a+.02,l-.04,'ASK HOW COMMON','THE DISEASE IS',None,BLU);LB(v,t,l,c['rare']-.04,'IN PEOPLE','LIKE HER',None,BLU)
    elif t<c['end']:
        a=c['rare'];b=c['conf'];ys=lp(190,392,cl((t-b-.05)/(c['end']-b-.1)));ks=list(SLB);v,p,n=gather(t,keys(t,[(a,(150,279,1.12)),(b,(150,279,1.)),(c['end'],(150,279,1.))]),'B',a-5,58,None,ys if t>b else None,lambda i:1 if t>a+.12+ks.index(i)*.035 else 0)
        if t>b:chip3(v,t,b,'TEST 2',(196,170,255),'c')
        LB(v,t,a+.02,b-.04,'IF IT IS RARE','',None,BLU);LB(v,t,b,c['end']-.04,'CONFIRM IT WITH','ANOTHER TEST',None,VIO)
    else:
        a=c['end'];pp,w,q,l=c['paper'],c['word'],c['ask'],c['live'];e=LOOP;up=ss(t,e-.34,e+.12);tn=.45*(1-ss(t,q,q+.3));lit=ss(t,q,q+.35)*(1-ss(t,e-.25,e-.02));gz=.22*(1-ss(t,pp-.1,pp+.1));gy=-.24*(ss(t,pp-.1,pp+.1)-ss(t,q-.05,q+.15))
        f0=hook(0)[0] if t>e-.05 else None;im=desk(t,(1-.66*up,1-1.0*up),tn if tn>.05 else 0,(blink(t,1.1,.5),blink(t+.4,1.1,.2)),(.7,.7),((gz,gy),(-gz,gy)),lit,(0,0),[max(math.sin(math.pi*cl((t-u-.02-.06*j)/.28)) for u in(pp,w)) for j in(0,1)],(.8*math.sin(t*2.6),.8*math.sin(t*2.3+1)));v,p=view(im,*keys(t,[(a,(150,262,1.06)),(pp,(150,262,1.0)),(pp+.3,(150,268,1.06)),(q-.05,(150,270,1.07)),(q+.4,(150,260,1.0)),(DUR,(150,260,1.))]))
        LB(v,t,a+.02,pp-.03,'TWO WOMEN','',None,RED,30);LB(v,t,pp,w-.03,'SAME PAPER','',None,BLU,30);LB(v,t,w,q-.03,'SAME WORD','',None,RED,30);LB(v,t,q,e-.05,'NOW ASK WHERE','THEY LIVE',None,GRN,30)
        if t<e-.2:chip3(v,t,l-.05,'45 OF 50',RD,y=248,x=68,s2='ARE ILL');chip3(v,t,l+.03,'1 OF 11',PL,y=248,x=203,s2='IS ILL')
    return cuts(v,t,c,CUTS)
CUTS=['vil','both','test','v1','v2','worse','just','good','trust','how','rare','end']
BIGB=(cv2.warpAffine(WLD['B',4.],np.float32([[.8,0,150-150*3.2],[0,.8,-4*3.2]]),(W,H),flags=0)*np.array([.6,.6,.68])).astype(np.uint8)
if __name__=='__main__':main('twovillages',frame,DUR,sys.argv)
