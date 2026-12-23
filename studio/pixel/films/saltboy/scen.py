"""newborn scale, her finger, the gland as a small factory, kidney, tubule wall, blood, two cots, lab, heel card"""
import sys;sys.path[:0]=['/home/claude/px/vid/saltboy','/home/claude/px']
from kit import *
import functools
from facep import paint
A_='/home/claude/px/vid/saltboy/a/';X,Y=X_,Y_
pk=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
BM=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];VX,VY=np.meshgrid(np.arange(VW),np.arange(VH))
ker=lambda n:np.ones((n,n),np.uint8)
dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),ker(n))>0;er=lambda m,n=3:cv2.erode(m.astype(np.uint8),ker(n))>0
def sh(im,m,dy,dx,f=.6):s=np.roll(np.roll(m,dy,0),dx,1)&~m;im[s]=(im[s]*f).astype(np.uint8)
def mix(im,k,c,a):im[k]=np.clip(im[k]*(1-a)+np.array(c)*a,0,255).astype(np.uint8)
def R(im,k,v,p,d=.8):p=hx(p) if isinstance(p,str) else p;im[k]=ramp(np.clip(v,0,.99),p,d)[k]
def sp(im,s,x,y):
    """paste a small (rgb,mask) sprite centred"""
    a,m=s;h,w=m.shape;x0,y0=int(round(x-w/2)),int(round(y-h/2));x1,y1=max(0,x0),max(0,y0);x2,y2=min(im.shape[1],x0+w),min(im.shape[0],y0+h)
    if x2<=x1 or y2<=y1:return
    q=m[y1-y0:y2-y0,x1-x0:x2-x0];im[y1:y2,x1:x2][q]=a[y1-y0:y2-y0,x1-x0:x2-x0][q]
def scale(s,k):a,m=s;return cv2.resize(a,None,fx=k,fy=k,interpolation=0),cv2.resize(m.astype(np.uint8),None,fx=k,fy=k,interpolation=0)>0
def tone(s,pal):
    a,m=s;g=(a@np.array([.35,.5,.15]))/255.;p=hx(pal);return p[np.clip((g*len(p)).astype(int),0,len(p)-1)].astype(np.uint8),m
def ball(r,p,l=(16,6,24)):
    n=int(r*2+7)|1;a=np.zeros((n,n,3),np.uint8);a[:]=(1,2,3);M.blob(a,n//2,n//2,r,r,hx(p),l);return a,(a!=(1,2,3)).any(-1)
LI=pk('lib');SD=pk('sdf')
n2,n6,n14,n30=[noise(H,W,a,b) for a,b in((2,3),(7,4),(14,5),(30,6))]
VIOK='200838 441474 7c30b8 b464ec dca8fc f8e6ff';KB=[ball(r,VIOK) for r in(4.2,5.6,7.4)]
SALT=LI['salt'];SALTL=LI['saltL'];WB=[ball(r,'06285a 1458a8 3c98e4 90d0fa eefaff',(4,20,50)) for r in(2.2,3.2,4.4)]
RAWp='3a1c02 7a4408 c07c14 eab03a fcd880 fff6d0';CORp='06184a 103c94 2a74d8 6cb0f8 bce2ff ffffff';ALDp='023630 08685a 14a48c 50d8bc a8f6e0 ffffff';MALp='46060c 8a1418 d0342a f46a40 fcae78 ffeac8'
MOL={k:[tone(s,p) for s in LI['gold']] for k,p in dict(raw=RAWp,cor=CORp,ald=ALDp,mal=MALp).items()}
# ------------------------------------------------ baby
BA=pk('baby');PAL=BA.pop('PAL');TAB=np.zeros((256,16,3));NN=np.ones(256)
for i,p in PAL.items():NN[i]=len(p);TAB[i]=p[np.minimum(np.arange(16),len(p)-1)]
def bcol(d,T=None):
    pid,v=d['pid'],d['v'];n=NN[pid];l=np.clip(np.floor(np.minimum(v/255.,.999)*n+(BM-.5)*.75),0,n-1).astype(np.intp);return (TAB if T is None else T)[pid,l].astype(np.uint8),pid!=255
BC={k:[bcol(d) for d in L] for k,L in BA.items()};SKP={k:[(d['pid']==30)|(d['pid']==31) for d in L] for k,L in BA.items()}
TG=TAB.copy()
for i,p in((36,'2a1046 4c2478 7440a8 9c68cc c094e4 dcbcf4 f0e0fc fcf6ff'),(39,'7a5a20 b08a3c dcb868 f2d898 fcecc4 fffbea')):p=hx(p);TG[i]=p[np.minimum(np.arange(16),len(p)-1)]
GIRL=bcol(BA['cot'][0],TG);BOY=BC['cot'][1]
def pale(a,k,s):                                      # cool, grey skin
    if s<=0:return a
    a=a.copy();g=(a[k]@np.array([.35,.5,.15]))[:,None];a[k]=np.clip(a[k]*(1-s)+(g*np.array([.90,.97,1.12])+np.array([14,18,30]))*s,0,255).astype(np.uint8);return a
def baby(im,kind,i,t,dx=0,dy=0,br=.006,cold=0.,rot=0.,cy=500):
    a,m=BC[kind][i];a=pale(a,SKP[kind][i],cold);A=cv2.getRotationMatrix2D((150,cy),rot,1.);A=np.diag([1.,1+br*math.sin(t*3.4)])@A;A[0,2]+=dx;A[1,2]+=cy*(-br*math.sin(t*3.4))+dy
    a=cv2.warpAffine(a,A,(W,H),flags=0);m=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;sh(im,m,8,7,.62);im[m]=a[m];return m
MO=pk('mom')
def _fb(d):ys,xs=np.nonzero(d['face']);return max(0,ys.min()-2),ys.max()+3,max(0,xs.min()-2),xs.max()+3
@functools.lru_cache(120)
def _mom(n,o,wo,sm,gx,gy):
    d=MO[n];a,b,c_,e=_fb(d);z=(slice(a,b),slice(c_,e));f=d['face'][z];r=d['im'].copy();q=np.clip(d['im'][z]*1.10+6,0,255);r[z]=np.where(f[...,None],paint(q,d['P'][z],f,o=o,worry=wo,smile=sm,gaze=(gx,gy)),d['im'][z]);return r.astype(np.uint8)
def mom(im,x,y,rot=0.,o=.8,wo=.4,sm=0.,g=(0,0),sc=1.,n='big'):
    q=lambda v,k:round(v*k)/k;a=_mom(n,q(o,8),q(wo,5),q(sm,5),q(g[0],10),q(g[1],10));m=MO[n]['m'];h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h),rot,sc);A[0,2]+=x-w/2;A[1,2]+=y-h
    a=cv2.warpAffine(a,A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);m=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;sh(im,m,8,-8,.55);im[m]=a[m]
# ------------------------------------------------ ward: scale tray seen from above on small rose tiles
def _ward():
    im=np.zeros((H,W,3),np.uint8);s=26.;j=np.floor(Y/s);u=((X+(j%2)*s/2)%s)/s-.5;w=(Y%s)/s-.5;i=np.floor((X+(j%2)*s/2)/s);r=np.sin(i*12.9+j*78.2)*.5
    v=.44+.09*r-.16*(u+w)*.8+.05*n2+.10*n30-.0006*(Y-200);R(im,np.ones((H,W),bool),v,'2a0a20 4c1434 74244a 9c3c62 c05c7c de869a f4b8c0',.9);g=(np.abs(u)>.465)|(np.abs(w)>.465);im[g]=(34,10,28);h=((u<-.40)&(u>-.465)|(w<-.40)&(w>-.465))&~g;mix(im,h,(255,200,206),.35)
    a,m=SD['tray'];sh(im,m,12,10,.45);im[m]=a[m];return im
WARD=_ward()
def dial(im,ang):
    c=(150,467);
    for q in range(-120,121,24):a=math.radians(q-90);cv2.line(im,(int(c[0]+27*math.cos(a)),int(c[1]+27*math.sin(a))),(int(c[0]+31*math.cos(a)),int(c[1]+31*math.sin(a))),(70,60,80),1)
    a=math.radians(ang-90);e=(int(c[0]+25*math.cos(a)),int(c[1]+25*math.sin(a)));cv2.line(im,c,e,(120,10,30),3);cv2.line(im,c,e,(230,50,60),1);cv2.circle(im,c,4,(40,30,40),-1);cv2.circle(im,(149,466),1,(230,220,230),-1)
def _tag(l1='PERFECT',red=False):
    w,h=126,54;im=np.zeros((h,w,3),np.uint8);y,x=np.mgrid[0:h,0:w].astype(float);m=(x>2)&(x<w-3)&(y>2)&(y<h-3)&(x+y>16)&((w-x)+y>16);v=.70-.004*(x-60)-.008*(y-27)+.05*n2[:h,:w]+.05*np.sin(x*.16+y*.3);b=B8;im[:]=hx('5c3a04 926010 c88e1e ecba3c fad870 fff0b0')[np.clip((np.clip(v,0,.99)*6+np.tile(b,(7,16))[:h,:w]*.8).astype(int),0,5)]
    e=m&~er(m);i=er(m,7)&~er(m,9);im[i]=(146,96,16);im[e]=(40,20,4);k=np.hypot(x-w/2,y-9)<4;im[k]=(40,20,10);im[(np.hypot(x-w/2,y-9)<6)&~k]=(255,246,200);txt(im,(w//2,33),l1,VT(32),(60,26,4),'mm');return im,m
TAG=_tag()
def tag(v,px,py,L,ang,s=TAG):
    """tag on a string from (px,py), length L, swinging; drawn on the screen"""
    a=math.radians(ang);x,y=px+L*math.sin(a),py+L*math.cos(a);im,m=s;h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,9),ang,1.);A[0,2]+=x-w/2;A[1,2]+=y-9
    P=(int(px),int(py)),(int(x),int(y));cv2.line(v,*P,(40,14,20),4);cv2.line(v,*P,(250,236,200),2);q=cv2.warpAffine(im,A,(VW,VH),flags=0);k=cv2.warpAffine(m.astype(np.uint8),A,(VW,VH),flags=0)>0;z=np.roll(np.roll(k,6,0),5,1)&~k;v[z]=(v[z]*.5).astype(np.uint8);v[k]=q[k]
def day(v,q,a,b,x=188,y=30):
    """calendar leaf: a flips up and away, b is under it"""
    w,h=66,72;v[y+4:y+h+4,x+4:x+w+4]=(12,4,14)
    def leaf(n):
        L=np.zeros((h,w,3),np.uint8);L[:]=(250,244,230);L[:22]=(196,40,56);L[:3]=(240,110,110);L[-3:]=(206,196,180);txt(L,(w//2,12),'DAY',VT(32),(255,246,236),'mm');txt(L,(w//2,47),str(n),VT(48),(30,20,34),'mm');L[:,0]=L[:,-1]=L[0]=L[-1]=(30,14,24);return L
    v[y:y+h,x:x+w]=leaf(b);k=cl(q)
    if k<1:
        h2=max(1,int(h*(1-k)));L=cv2.resize(leaf(a),(w,h2),interpolation=0);o=int(10*math.sin(k*3.1));yy=y-int(12*k);v[yy:yy+h2,x+0:x+w]=L if k<.05 else (L*(1-.3*k)).astype(np.uint8)
    for i in(14,w-15):cv2.rectangle(v,(x+i-2,y-6),(x+i+2,y+5),(60,60,76),-1);v[y-5:y+4,x+i-1]=(220,226,236)
# ------------------------------------------------ her finger, his fist
def _cloth(p,s):
    n=noise(H,W,34,s);v=.42+.17*np.sin((X*.5+Y*.7)/22+3*n)+.08*np.sin((X*.9-Y*.4)/9+3*n)+.05*(((X//2)+(Y//2))%2)+.03*n2;return ramp(np.clip(v,0,.99),hx(p),.8)
SHEET=_cloth('2a1c44 443266 66508c 8c76b0 b2a0d0 d6c8ea f2ecfc',15);HAND=pk('hand')
def grip(t,q):
    im=SHEET.copy();a,m=HAND['im'],HAND['m'];put(im,np.zeros_like(a)+20,m,240,276+1.2*math.sin(t*2),1.,0,al=.45);put(im,a,m,230,264+1.2*math.sin(t*2),1.);i=int(cl(q)*6+.5);a,m=SD['grip'][i];A=np.float32([[1,0,-14],[0,1,6+1.5*math.sin(t*2)]]);a=cv2.warpAffine(a,A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);m=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE)>0;sh(im,m,9,7,.55);im[m]=a[m];return im
MILK='8c8494 b8b0b8 dcd6d6 f2eeea fdfbf8';MBL=[ball(r,MILK,(90,80,110)) for r in(2.,3.,4.4,6.)]
def dribble(im,q,x,y):
    """a mouthful of milk runs from the corner of his mouth to the sheet"""
    if q<=0:return
    P=bez([(x,y),(x+10,y+10),(x+20,y+36),(x+16,y+74),(x+34,y+108)],30);n=max(2,int(30*cl(q/.55)));p=[np.round(P[:n]).astype(np.int32)]
    for w,c in((14,(104,92,120)),(11,(206,198,206)),(7,(246,242,238)),(2,(255,255,255))):cv2.polylines(im,p,False,c,w)
    e=P[n-1];sp(im,MBL[2],e[0],e[1])
    if q>.45:
        z=min(1,(q-.45)/.5);k=((X-P[-1][0]-8)/(34*z+1))**2+((Y-P[-1][1]-4)/(13*z+1))**2+.12*np.sin(X/5.+Y/3.)<1;R(im,k,.8-.012*(Y-P[-1][1])+.05*n2,MILK,.6);im[dil(k)&~k]=(104,92,120)
    for i in range(3):
        u=(q*1.4+i/3)%1
        if u<n/30:a=P[min(29,int(u*30))];im[int(a[1])-2:int(a[1])+1,int(a[0])-1:int(a[0])+2]=(255,255,255)
def cold(im,k,t):
    if k<=0:return
    d=np.hypot((X-150)/150,(Y-260)/260);q=BM<k*np.clip(d*1.1-.35,0,.8);mix(im,q,(120,170,236),.42)
    for i in range(26):x,y=(i*53+t*9*(1+i%3)+8*math.sin(t+i))%300,(i*97+t*22)%520;r=2 if i%3 else 3;c=(236,246,255);cv2.line(im,(int(x-r),int(y)),(int(x+r),int(y)),c,1);cv2.line(im,(int(x),int(y-r)),(int(x),int(y+r)),c,1)
# ------------------------------------------------ the gland on the kidney
AD=LI['adr'];ADM=pickle.load(open('/home/claude/px/vid/fasthair/a/adr.pkl','rb'))['adm'] if not os.path.exists(A_+'adm.pkl') else pk('adm')
if not os.path.exists(A_+'adm.pkl'):pickle.dump(ADM,open(A_+'adm.pkl','wb'))
_ys,_xs=np.nonzero(ADM);AC_=(_xs.mean(),_ys.mean());DEEP=bgd('0c0a22 161436 24204e 383268 524a88',8,(140,200,130))
def gland(t,glow=0.,dim=0.):
    im=DEEP.copy()
    for i in range(26):x,y=(i*61+t*5*(1+i%3))%300,(i*89-t*7)%520;im[int(y)%H,int(x)%W]=(150,140,210)
    s=1+.008*math.sin(t*5);m=AD['m'];a=AD['im'];sh(im,m,10,8,.5);im[m]=a[m]
    if dim>0:k=ADM&m;g=(im[k]@np.array([.35,.5,.15]))[:,None];im[k]=np.clip(im[k]*(1-dim)+g*np.array([.72,.72,.86])*dim,0,255).astype(np.uint8)
    if glow>0:
        k=ADM&(BM<glow*(.30+.22*math.sin(t*7)));mix(im,k,(255,250,190),.55);e=dil(ADM,5)&~dil(ADM,3)&(BM<1.1*glow);im[e]=(255,232,130)
        for j in range(3):r=34+((t*.8+j/3)%1)*70;q=(np.abs(np.hypot(X-AC_[0],Y-AC_[1])-r)<1.2)&(BM<glow*(1-(r-34)/80));im[q]=(255,226,130)
    return im
def window(im,k,t,cx=172,cy=286):
    """round x-ray window on the sleepsuit: kidney with its yellow cap"""
    if k<=0:return
    r=44*k;d=np.hypot(X-cx,Y-cy);q=d<r;z=np.zeros_like(im);z[:]=(18,16,48);z[(X.astype(int)%9==0)|(Y.astype(int)%9==0)]=(32,32,78);put(z,AD['im'],AD['m'],cx+2,cy+4,.20);im[q]=z[q];e=(d>=r)&(d<r+3);im[e]=(255,226,120);e=(d>=r+3)&(d<r+4.4);im[e]=(40,14,20)
# ------------------------------------------------ the factory inside the gland
MY,B1,B2,B3=170,330,398,466                         # main belt and the three lines
def _wall():
    im,_,_=cells(H,W,30,30,hx('4a2404 7a4408 b0700e dc9c24 f6c84c fce890'),(44,16,4),seed=5,jit=.42,lw=1.6)[:3];q=np.zeros((H,W),bool)
    d=np.minimum(np.minimum(X-6-6*np.sin(Y/31.),294+5*np.sin(Y/27.)-X),Y-24-7*np.sin(X/33.));r=np.random.default_rng(5)
    for i in range(420):x,y=r.uniform(0,300),r.uniform(0,520);sp(im,FAT[i%2],x,y)
    k=d>10;v=.30+.09*n30+.03*n2+.10*np.exp(-((X-110)**2+(Y-120)**2)/9000);bx=((X+((Y//16)%2)*17)%34);g=(Y.astype(int)%16==0)|(bx.astype(int)==0);v=v+.06*np.sin((Y//16)*7.7+((X+((Y//16)%2)*17)//34)*3.1);R(im,k,v,'120a2a 1e1440 302258 463474 604c92 8068b0',.9);im[k&g]=(14,8,34);mix(im,k&(Y.astype(int)%16==1)&~g,(140,120,200),.25)
    e=(d>6)&(d<=10);R(im,e,.6-.1*(d-8)+.05*n2,'5a1c28 8c343c c05c54 e8927a fcc8a4',.7);im[(np.abs(d-6)<.8)|(np.abs(d-10)<.8)]=(30,8,20)
    # three hanging lamps
    for x in(60,150,240):
        cv2.line(im,(x,30),(x,52),(20,12,30),3);cv2.fillPoly(im,[np.array([(x-15,64),(x-6,51),(x+6,51),(x+15,64)],np.int32)],(16,60,66));cv2.fillPoly(im,[np.array([(x-12,62),(x-5,53),(x+1,53),(x-2,62)],np.int32)],(60,140,146));cv2.rectangle(im,(x-10,64),(x+10,66),(255,240,170),-1);k=(np.abs(X-x)<(Y-64)*.42+10)&(Y>66)&(Y<166)&(BM<.30*(1-(Y-66)/110));mix(im,k&(d>10),(255,226,150),.35)
    return im
FAT=[ball(r,'8a5608 c88c1c f4c848 fff0a8 fffce8',(70,30,4)) for r in(2.2,3.2)];FW=_wall()
def plate(im,x0,y0,x1,y1,p,s=0.):k=(X>=x0)&(X<x1)&(Y>=y0)&(Y<y1);R(im,k,.62-.30*(Y-y0)/(y1-y0)-.0012*(X-x0)+.04*n2+s,p,.7);e=dil(k)&~k;im[e]=(10,8,18);im[k&(Y<y0+1)]=np.clip(im[k&(Y<y0+1)].astype(int)+50,0,255).astype(np.uint8)
STL='1a2434 304054 50667c 7c94a8 aabecc d8e6ee';NAV='0a1428 142444 223a68 345690 4c76b4'
SIGN={'cor':('CORTISOL',CORp,(150,206,255)),'ald':('SALT HORMONE',ALDp,(150,250,222)),'mal':('MALE HORMONES',MALp,(255,190,130))}
def belt(im,y,x0,x1,ph,key=None,on=1.,lamp=True):
    """belt top at y; ph travelled px"""
    plate(im,x0,y+7,x1,y+29,NAV);k=(X>=x0-3)&(X<x1+3)&(Y>=y)&(Y<y+7);s=((X-ph)%14<3);R(im,k,.55-.08*(Y-y)+.05*n2,'08080e 16161f 2a2a36 444452 6c6c7c',.7);mix(im,k&s,(150,150,166),.55);im[k&(Y<y+1)]=(120,122,140);e=dil(k)&~k;im[e]=(6,5,12)
    for x in range(int(x0)+8,int(x1),22):
        if key is None:a=ph/6.;c=(x,y+18);cv2.circle(im,c,7,(8,10,18),-1);cv2.circle(im,c,6,(120,140,160),-1);cv2.circle(im,c,4,(60,76,96),-1);e=(int(x+4*math.cos(a)),int(y+18+4*math.sin(a)));cv2.line(im,c,e,(230,240,246),1)
    if key:
        n,p,c=SIGN[key];c=tuple(int(q*(.45+.55*on)) for q in c);txt(im,((x0+x1)//2-(6 if lamp else 0),y+18),n,VT(32),c,'mm')
        if lamp:o=(80,250,150) if on>.5 else (255,60,60);cv2.circle(im,(int(x1)-12,y+18),6,(8,8,14),-1);cv2.circle(im,(int(x1)-12,y+18),4,o,-1);im[y+16:y+18,int(x1)-14:int(x1)-12]=(255,255,255)
def _fac():
    im=FW.copy()
    # hopper, press and pipes
    k=(Y>78)&(Y<140)&(np.abs(X-34)<26-.28*(Y-78));R(im,k,.55-.012*(X-34)+.05*n2,STL,.7);im[dil(k)&~k]=(8,8,16);plate(im,4,72,64,80,STL)
    for y in(B1,B2):
        for w,c in((17,(8,8,16)),(14,(70,92,112)),(9,(128,152,170)),(3,(220,234,242))):cv2.polylines(im,[np.array([(30,206),(30,y-22),(48,y-22)],np.int32)],False,c,w)
    for w,c in((25,(8,8,16)),(21,(70,92,112)),(14,(24,20,40))):cv2.polylines(im,[np.array([(276,MY+4),(276,B3-34)],np.int32)],False,c,w)
    cv2.line(im,(267,MY+6),(267,B3-34),(190,210,222),2);plate(im,12,196,48,222,STL)
    for x in(18,42):cv2.circle(im,(x,209),2,(20,24,36),-1)
    return im
FBG=_fac();WK=SD['worker'];ST_=SD['stool'];HLM=SD['helmet']
_hr=np.random.default_rng(6);HEAP=[]
for row in range(6):
    for i in range(11-row*2):HEAP.append((62+row*13+i*12.5+_hr.uniform(-2,2),MY-6-row*10+_hr.uniform(-2,2)))
HEAP=[HEAP[i] for i in sorted(range(len(HEAP)),key=lambda i:-HEAP[i][1]*3+_hr.uniform(0,34))]
def factory(t,stop=1e9,worker=True,pile=0.,spill=0.,helm=9.,look=0.,mph=0.):
    """stop: time the first two lines stop getting anything; pile 0..1 heap; spill 0..1 stream into the third line; mph its travelled px"""
    im=FBG.copy();v0=46.;run=min(t,stop+1.15)*v0;belt(im,MY,52,266,t*v0*(1 if t<stop else 1) if pile<.98 or spill>0 else 0);on=1. if t<stop+.55 else 0.
    belt(im,B1,48,232,run,'cor',on);belt(im,B2,48,232,run,'ald',on);belt(im,B3,58,288,mph if spill>0 else t*22,'mal',1.,False)
    # raw material: out of the hopper, along the belt to the worker
    D_=.62
    for i in range(int(t/D_)-8,int(t/D_)+1):
        q=t-i*D_;y=min(MY-10,140+260*q*q);x=36+max(0,q-.3)*v0*1.0
        lim=104 if t<stop else 150-0*i
        if pile>0 or t>stop:
            if x<60+0*pile:sp(im,MOL['raw'][i%12],x+18 if x>36 else 40,y)
        elif x<lim:sp(im,MOL['raw'][i%12],x+4,y)
    if t<stop or not worker:                            # a little always leaks past to the third line
        for i in range(int(t/1.5)-4,int(t/1.5)+1):
            q=t-i*1.5;x=140+q*v0
            if worker and q>0 and x<276:sp(im,MOL['raw'][i%12],x,MY-10)
    # finished goods on lines 1 and 2
    for y,k,o in((B1,'cor',0.),(B2,'ald',.36)):
        for i in range(int((t-o)/.80)-7,int((t-o)/.80)+1):
            b=i*.80+o;q=min(t,stop+1.15)-b if t>stop+1.15 else t-b
            if b<stop and q>=0:
                x=54+q*v0
                if x<232:sp(im,MOL[k][i%12],x,y-10)
        plate(im,222,y-22,246,y+7,STL,.05);c=(90,170,255) if k=='cor' else (80,230,190);im[y-16:y-4,227:241]=c if on else (50,40,60);im[y-16:y-14,227:241]=(230,250,255) if on else (80,70,90)
    # heap and spill
    n=int(len(HEAP)*cl(pile))
    for i,(x,y) in enumerate(HEAP[:n]):j=1.2*math.sin(t*9+i) if spill>0 else 0;sp(im,MOL['raw'][i%12],x+j,y)
    if spill>0:
        for i in range(34):
            u=(t*.85+i/34)%1
            if u>spill*1.5+.02:continue
            if u<.42:x=lp(110,276,u/.42);y=MY-12-30*max(0,1-u/.14)-3*abs(math.sin(i+t*9));k='raw'
            elif u<.68:q=(u-.42)/.26;x=276+3*math.sin(i*2);y=lp(MY,B3-30,q*q);k='raw' if q<.5 else 'mal'
            else:q=(u-.68)/.32;x=lp(270,56,q);y=B3-10-2*abs(math.sin(i*2+t*12));k='mal'
            sp(im,MOL[k][i%12],x,y)
    elif t<stop or pile<=0:
        for i in range(3):x=278-((t*22+i*88)%240);sp(im,MOL['mal'][i*3],x,B3-10) if x>62 else None
    cv2.rectangle(im,(266,B3-38),(286,B3-32),(130,152,170),-1)
    # the worker, or his empty stool
    if worker:a,m=WK[int(t*7)%8];sh_=True;put(im,a,m,112,232+.8*math.sin(t*7),1.)
    else:
        a,m=ST_;put(im,a,m,112,232,1.)
        if helm<5:y=lp(150,238,min(1,(helm/.28)**2)) if helm<.28 else 238-7*abs(math.sin((helm-.28)*13))*math.exp(-(helm-.28)*6);put(im,HLM[0],HLM[1],113,y,1.,60*math.exp(-helm*5)*math.sin(helm*24))
        if look>0:
            for r in(56,60):q=np.abs(np.hypot((X-112),(Y-232)*.8)-r-3*math.sin(t*6))<1;q&=(np.arctan2(Y-232,X-112)*6+t*4)%2<1.2;im[q&(BM<look*1.2)]=(255,90,80)
    return im
# ------------------------------------------------ kidney, cut
KW=LI['kw'];KI=KW['im'].copy()
def _cap():
    a,m=AD['im'],ADM;y0,y1,x0,x1=_ys.min(),_ys.max()+1,_xs.min(),_xs.max()+1;a,m=a[y0:y1,x0:x1],m[y0:y1,x0:x1];return scale((a[:,::-1].copy(),m[:,::-1].copy()),1.25)
CAP=_cap();_g=(CAP[0]@np.array([.35,.5,.15]))[...,None];CAPG=(np.clip(_g*np.array([.62,.62,.80]),0,255).astype(np.uint8),CAP[1])
_K0=KI.copy();sp(KI,(np.zeros_like(CAP[0])+8,dil(CAP[1],3)),226,62);sp(KI,CAPG,226,62);_yy,_xx=np.mgrid[0:1000,0:460];_in=(KW['sd'].astype(float)<0)|(((_xx-236)/104)**2+((_yy-243)/167)**2<1);KI[_in]=_K0[_in]
UPT=bez([(302,262),(326,284),(338,310)],8)+[] if False else np.array([(300,262),(322,280),(335,304),(346,340),(351,372),(347,410),(345,440),(351,476),(357,510),(358,560),(352,606),(343,650),(332,694),(326,740),(324,790),(319,830),(311,856)],float)
CAL=[[(278,158),(277,184),(290,222)],[(243,182),(264,204),(288,238)],[(222,218),(256,234),(286,250)],[(218,262),(256,262),(288,262)],[(226,302),(254,286),(286,272)],[(248,336),(272,308),(298,280)],[(280,350),(278,322),(300,286)]]
def _rs(P,n=160):P=np.array(P,float);u=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];w=np.linspace(0,u[-1],n);return np.stack([np.interp(w,u,P[:,i]) for i in(0,1)],1),u[-1]
ROAD=[_rs(np.concatenate([c,UPT])) for c in CAL];_kj=KW['j'];_ky,_kx=_kj//460,_kj%460;_kn=noise(1000,460,5,9).ravel()[_kj];_kb=np.tile(B8+.5,(126,58))[:1000,:460].ravel()[_kj]
WP=hx('041a44 0a3a80 1864bc 3c98e4 88ccf8 dcf4ff')
def kidney(t,ox,oy,salt=.3,water=0.,sp_=90.,front=9e9):
    """salt: how many crystals ; water 0..1 how blue ; front: how far down the road (px) things have got"""
    im=KI[oy:oy+H,ox:ox+W].copy();q=(_ky>=oy)&(_ky<oy+H)&(_kx>=ox)&(_kx<ox+W)&(KW['b']==0)
    if water>0:
        S_=KW['S'][q];w=.10*np.sin(S_*.16-t*13+_kn[q])+.30*(np.sin(S_*.07-t*9+_kn[q])>.86)*KW['dp'][q];v=KW['v'][q]*.75+.10+w;k=(_kb[q]<water*1.5)&(S_<front);c=WP[np.clip((np.clip(v,0,.99)*6+(_kb[q]-.5)*.8).astype(int),0,5)];im[_ky[q][k]-oy,_kx[q][k]-ox]=c[k]
    r=np.random.default_rng(7);N=int(110*salt)
    for i in range(N):
        P,L=ROAD[i%7];u=(r.uniform()+t*sp_/L*r.uniform(.85,1.15))%1;j=r.uniform(-4,4);z=.62+.28*r.uniform();k=int(r.integers(6))
        if u*L>front:continue
        a=P[int(u*159)];sp(im,SMALLS[k][int(z>.76)],a[0]-ox+j,a[1]-oy+2*math.sin(t*5+i))
    return im
SMALLS=[(scale(s,.62),scale(s,.85)) for s in SALT]
# ------------------------------------------------ close: the wall that should take the salt back
WL=LI['wall'][0].copy();WL=np.clip(WL*np.array([.92,1.0,1.10]),0,255).astype(np.uint8);_ly=6*np.sin(X/38)+2*np.sin(X/13)
def _lum():
    im=np.zeros((H,W,3),np.uint8);u=np.clip((174-(Y+_ly))/174,0,1);v=.30+.12*n30+.10*np.sin(Y/7.+2*np.sin(X/40.))+.03*n2+.10*u;R(im,np.ones((H,W),bool),v,'04142c 08244a 103c70 1c5a98 3480bc 62a8d8',.9);return im
LUM=_lum();LK_=(Y+_ly)<174
SCL=[(scale(s,1.),scale(s,1.4)) for s in SALT]
def tub(t,rush=.35,water=0.,ph=None):
    ph=t*22 if ph is None else ph
    im=WL.copy();im[LK_]=LUM[LK_];o=int(ph)
    if water>0:
        w=np.roll(LUM,o%W,1);v=.45+.14*np.sin((X-ph)/11+3*n14)+.12*np.sin(Y/6.+2*np.sin((X-ph*.8)/30))+.05*n2;q=ramp(np.clip(v,0,.99),WP,.9);k=LK_&(BM<water);im[k]=q[k];im[LK_&(np.sin(Y*.55+3*n14)+np.sin((X-ph*1.2)/26)>1.62)]=(220,244,255)
    # red cells in the vessel under the cells
    for i in range(12):x=(i*47+t*40)%380-40;y=350+(i*61)%140;sp(im,LI['rbc'][int(i+t*3)%12],x,y+3*math.sin(t*2+i))
    # three doors in the wall, shut; bell over each stays dark
    for j,x in enumerate((52,150,248)):
        y=int(178-(6*math.sin(x/38)+2*math.sin(x/13)));cv2.rectangle(im,(x-24,y-8),(x+24,y+13),(12,8,22),-1);cv2.rectangle(im,(x-22,y-6),(x+22,y+11),(92,112,134),-1);cv2.rectangle(im,(x-22,y-6),(x+22,y-4),(196,214,226),-1)
        for g in range(-18,20,9):cv2.line(im,(x+g,y-3),(x+g,y+10),(44,56,76),2)
        c=(255,64,60) if math.sin(t*6+j)>-.2 else (130,20,30);cv2.circle(im,(x,y+22),7,(10,8,20),-1);cv2.circle(im,(x,y+22),5,c,-1);im[y+19:y+21,x-3:x-1]=(255,220,210)
    r=np.random.default_rng(3);n=int(16+64*rush)
    for i in range(n):
        s=r.uniform(.8,1.25);x=(r.uniform(0,390)+ph*(1+int(s*3)%2))%390-45;y=r.uniform(56,150);b=(t*1.3+r.uniform())%1;y=y+4*math.sin(t*3+i)
        if rush<.5 and i%4==0:x0=(52,150,248)[i//4%3];q=abs(math.sin(math.pi*b));x=x0+r.uniform(-14,14);y=lp(154,96,q)
        sp(im,SCL[i%6][int(i%3==0)],x,y)
    return im
# ------------------------------------------------ blood vessel (runs across)
def _bl():
    im=np.zeros((H,W,3),np.uint8);c=cells(H,W,28,15,hx('3a0a1c 641630 902a40 bc4c54 e07c70 f8b49c'),(34,4,22),seed=11,jit=.4)[0];im[:]=c;return im
BLB=_bl();CY_=236;_br=np.random.default_rng(9);BCQ=[(_br.uniform(-.88,.88),_br.uniform(),_br.uniform(.75,1.2),int(_br.integers(12))) for _ in range(44)];RBL=[scale(s,1.35) for s in LI['rbc']]
def blood(t,k=0.,na=1.,squeeze=0.,flow=None):
    """k 0..1 potassium ; na 0..1 sodium ; squeeze 0..1 the vessel slackens and empties"""
    im=BLB.copy();h=132-62*squeeze+3*math.sin(t*5)*(1-squeeze);d=np.abs(Y-CY_-4*np.sin(X/40.));L=d<h;v=.42-.16*(d/h)**2+.08*n14+.03*n2;R(im,L,v,'22040e 42081a 6a1222 94202e bc3a3c',.9);w=(d>=h)&(d<h+13);R(im,w,.55+.2*np.sin(d*1.3)+.05*n2,'5a1c30 90384a c4666a eca08e fcd4b8',.7);im[(np.abs(d-h)<1)|(np.abs(d-h-13)<1)]=(40,6,20)
    ph=t*120*(1-.72*squeeze) if flow is None else flow;N=int(44*(1-.45*squeeze))
    for i,(a,b,s,f) in enumerate(BCQ[:N]):sp(im,RBL[(f+int(t*4))%12],(b*400+ph*s)%400-50,CY_+a*(h-18)+4*math.sin(t*2+i))
    r=np.random.default_rng(4)
    for i in range(46):
        a,b,s=r.uniform(-.9,.9),r.uniform(),r.uniform(.7,1.1);x=(b*380+ph*s*.9)%380-40;y=CY_+a*(h-12)+5*math.sin(t*2.4+i)
        if i<4+42*k:sp(im,KB[i%3],x,y)
    for i in range(24):
        a,b,s=r.uniform(-.9,.9),r.uniform(),r.uniform(.7,1.1)
        if i<24*na:sp(im,SMALLS[i%6][1],(b*380+ph*s)%380-40,CY_+a*(h-12))
    return im
def pgauge(v,t,t0,val,cx=135,cy=112):
    """brass pressure dial, no numbers"""
    y=int(lp(-60,cy,ss(t,t0,t0+.16)));c=(cx,y);cv2.circle(v,(cx+4,y+5),47,(8,4,14),-1)
    for r,q in((46,(40,22,4)),(44,(196,140,40)),(41,(250,214,120)),(38,(110,70,14)),(36,(248,242,226))):cv2.circle(v,c,r,q,-1)
    for a in range(-130,131,20):
        z=math.radians(a-90);q=(210,40,50) if a<-60 else (40,150,110) if a>-10 else (200,150,40);cv2.line(v,(int(cx+28*math.cos(z)),int(y+28*math.sin(z))),(int(cx+33*math.cos(z)),int(y+33*math.sin(z))),q,3)
    z=math.radians(lp(-122,50,val)-90+2*math.sin(t*23));e=(int(cx+27*math.cos(z)),int(y+27*math.sin(z)));cv2.line(v,c,e,(30,20,40),4);cv2.line(v,c,e,(220,40,56),2);cv2.circle(v,c,5,(40,30,50),-1);cv2.circle(v,(cx-1,y-1),2,(220,220,232),-1)
# ------------------------------------------------ score
def hud(v,t,t0,na,k,y=26,big=False):
    y=int(lp(-60,y,ss(t,t0,t0+.18)))
    if y<0:return
    v[y+3:y+61,13:261]=(4,4,10);v[y-1:y+57,9:259]=(124,136,160);v[y:y+56,10:258]=(12,16,34)
    for r,(n,q,c) in enumerate((('SODIUM',na,(120,196,255)),('POTASSIUM',k,(196,120,255)))):
        yy=y+4+r*25;bad=abs(q-.5)>.17;hot=bad and int(t*5)%2;txt(v,(16,yy+11),n,VT(32),(255,110,100) if hot else c,'lm');x0,x1=140,250;v[yy+3:yy+19,x0-2:x1+2]=(40,46,70);v[yy+5:yy+17,x0:x1]=(20,24,44);a,b=x0+int(110*.40),x0+int(110*.60);v[yy+5:yy+17,a:b]=(20,70,60)
        e=x0+int(110*cl(q));cc=(255,84,74) if bad else c;v[yy+6:yy+16,x0:e]=cc;v[yy+6:yy+8,x0:e]=tuple(min(255,z+60) for z in cc);v[yy+14:yy+16,x0:e]=tuple(int(z*.6) for z in cc)
        for x in range(x0+8,x1,9):v[yy+5:yy+17,x]=(12,16,34)
        v[yy+2:yy+20,a]=v[yy+2:yy+20,b]=(90,230,170);v[yy+3:yy+19,max(x0,e-1):e+1]=(255,255,255)
# ------------------------------------------------ two cots
def _cots():
    im=_cloth('0c2434 143a50 20566e 347a90 58a0b0 90c8cc',21)
    for cx in(78,222):
        k=(((X-cx)/66)**8+((Y-250)/150)**8)<1;sh(im,k,12,9,.45);R(im,k,.62-.0016*(X-cx)-.0010*(Y-250)+.03*n2,'5a3418 8a5628 b8803c dcaa60 f4d296 fff0cc',.8);im[dil(k)&~k]=(20,10,10);k=(((X-cx)/57)**8+((Y-250)/141)**8)<1;s=(((X+Y)//7)%2);R(im,k,.66+.05*s+.03*n2-.12*((X-cx)/57)**4-.10*((Y-250)/141)**4,'7a7296 a49cbc c8c2da e4e0f0 faf8ff',.7);im[k&~er(k)]=(70,40,40)
    return im
COTS=_cots()
def quilt(im,cx,y0,p,t,s):
    n=.5+.012*math.sin(t*2.4);k=(np.abs(X-cx)<(50+2*np.sin(Y/9.)))&(Y>y0+3*np.sin(X/6.))&(Y<382);v=.55+.12*np.sin((X-cx)*.24+Y*.10)*np.sin(Y*.20-(X-cx)*.08)+.05*n2-.14*((X-cx)/50)**2;sh(im,k,5,5,.6);R(im,k,v,p,.8);im[k&~er(k)]=(24,12,30);h=k&(Y<y0+15+3*np.sin(X/6.));R(im,h,.75-.02*(Y-y0-6)+.05*n2,'9a90b4 c8c0d8 ece8f4 ffffff',.6);im[k&(np.abs(Y-y0-15-3*np.sin(X/6.))<.8)]=(60,40,80)
def cots(t,flag=0.,hi=0.):
    im=COTS.copy()
    for (a,m),cx,p,s in((GIRL,78,'2a1450 482a78 6e4ca4 9874c8 c2a2e4 e4d0f6',0),(BOY,222,'0a3222 125038 1e7a54 38a676 70cca0 b4ecd0',1)):A=np.float32([[1.0,0,cx-150],[0,1.0,-30+.8*math.sin(t*2.6+s)]]);q=cv2.warpAffine(a,A,(W,H),flags=0);z=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;sh(im,z,5,4,.65);im[z]=q[z];quilt(im,cx,262+.8*math.sin(t*2.6+s),p,t,s)
    if flag>0:a,m=SD['flag'];a,m=a[:,::-1],m[:,::-1];put(im,a,m,99,lp(190,106,min(1,flag)),1.15,4+5*math.sin(t*7)*math.exp(-3*max(0,flag-1)))
    if hi>0:k=(((X-(222))/66)**8+((Y-250)/150)**8);q=(np.abs(k-1.15)<.12)&(BM<hi*(.8+.2*math.sin(t*8)));im[q]=(255,240,170);q=(X<148)&(BM<.55*hi);im[q]=(im[q]*.45).astype(np.uint8)
    return im
# ------------------------------------------------ lab
LAB=bgd('061a24 0c2c3a 144456 206478 3a8c9c',31,(150,230,130))
def tubef(im,x,y,lev,t,sc=1.,kind='blood',na=0.,k=0.,seed=2):
    """glass tube with contents"""
    d=LI['tube'];a=d['im'].copy();m=d['m'];h,w=m.shape;gy,gx=np.mgrid[0:h,0:w];g=er(m,13)&(gy>86);top=lp(398,120,lev)+2*np.sin(gx/8.+t*5);b=g&(gy>top);sh_=(a@np.array([.3,.5,.2]))/255.
    if kind=='blood':q=hx('3a0410 700a1c a81a2a d43c3c f07a60')[np.clip((np.clip(sh_*.80+.05*np.sin(gy/9.+t),0,.99)*5+np.tile(B8,(h//8+1,w//8+1))[:h,:w]*.8).astype(int),0,4)];a[b]=(q[b]).astype(np.uint8);e=g&(np.abs(gy-top)<1.5);a[e]=(255,150,130)
    r=np.random.default_rng(seed)
    for i in range(30):
        px,py=w/2+r.uniform(-24,24)+3*math.sin(t*2+i),lp(385,min(384,float(np.mean(top))+12),r.uniform())+4*math.sin(t*1.7+i*2)
        if i<16:(sp(a,KB[1+i%2],px,py) if i<16*k else None)
        elif i-16<14*na:sp(a,SMALLS[i%6][1],px,py)
    gl=m&(np.abs(gx-w*.27)<3)&(gy>90)&(gy<360);a[gl]=(a[gl]*.4+np.array([255,255,255])*.6).astype(np.uint8);put(im,(a*0+6).astype(np.uint8),m,x+7,y+9,sc,al=.5);put(im,a,m,x,y,sc)
def clock(im,cx,cy,r,a):
    for q,c in((r+5,(16,12,26)),(r+3,(196,150,50)),(r,(250,244,230))):cv2.circle(im,(cx,cy),q,c,-1)
    for i in range(12):z=i*math.pi/6;cv2.line(im,(int(cx+(r-6)*math.cos(z)),int(cy+(r-6)*math.sin(z))),(int(cx+(r-2)*math.cos(z)),int(cy+(r-2)*math.sin(z))),(50,40,60),2)
    for q,l,w in((a,r-9,3),(a/12,r-17,4)):z=q-math.pi/2;cv2.line(im,(cx,cy),(int(cx+l*math.cos(z)),int(cy+l*math.sin(z))),(30,20,40),w)
    cv2.circle(im,(cx,cy),3,(210,40,50),-1)
def bag(im,x,y,sc,t,lab='SALINE'):
    d=LI['bag'];a=d['im'].copy();cxl,cyl=[int(q) for q in d['lab']];txt(a,(cxl,cyl),lab,VT(32),(16,80,110),'mm');put(im,a*0+8,d['m'],x+8,y+9,sc,al=.45);put(im,a,d['m'],x,y,sc)
def syr(im,x,y,p,sc=1.,rot=0.):q=LI['syr'][min(7,int(p*7.99))];a,m=q[...,:3],q[...,3]>0;put(im,a*0+8,m,x+7,y+9,sc,rot,al=.45);put(im,a,m,x,y,sc,rot)
def meter(im,x,y,sc,t,on):
    d=LI['meter'];a=d['im'].copy();s=np.array(d['scr'],float);x0,y0=s.min(0);x1,y1=s.max(0);a[int(y0)+3:int(y1)-2,int(x0)+3:int(x1)-2]=(10,34,40)
    c=(110,250,200);txt(a,(int((x0+x1)/2),int(y0)+22),'SUGAR',VT(32),c,'mm');n=int(t*4)%4
    if on:
        for i in range(3):cv2.circle(a,(int((x0+x1)/2)-22+22*i,int(y1)-26),5,c if i<n else (30,80,80),-1)
    put(im,a*0+8,d['m'],x+8,y+9,sc,al=.45);put(im,a,d['m'],x,y,sc);return x+(d['tip'][0]-110)*sc,y+(d['tip'][1]-180)*sc
DR=ball(6,'4a0410 8a0c1c c82030 f05048 ffb0a0',(40,2,12))
# ------------------------------------------------ heel and card
PINKB=_cloth('123a48 1c5668 307c8c 54a0a8 8cc8c6 c8ecE4'.lower(),41)
def card_(im,x,y,spots,t,glow=0.,rot=-4):
    w,h=230,112;c=np.zeros((h,w,3),np.uint8);yy,xx=np.mgrid[0:h,0:w];c[:]=(248,240,220);c[(xx*7+yy*13)%17==0]=(238,228,204);c[:22]=(200,60,80);txt(c,(w//2,12),'NEWBORN TEST',VT(32),(255,246,232),'mm')
    for i in range(4):
        cx,cy=36+i*53,66;cv2.circle(c,(cx,cy),21,(120,90,110),1);cv2.circle(c,(cx,cy),20,(236,224,204),1);r=19*cl(spots-i)
        if r>1:d=np.hypot(xx-cx,yy-cy)+.5*np.sin(np.arctan2(yy-cy,xx-cx)*7+i);k=d<r;c[k]=(150,20,34);c[d<r-3]=(184,34,44);c[(d<r-3)&(((xx+yy)%5)==0)]=(206,64,64)
        if glow>0 and i==0:
            for q in(23,26):cv2.circle(c,(cx,cy),q+int(1.5*math.sin(t*8)),(255,190,40),2)
    for j in(96,102):c[j,20:210]=(196,184,176)
    c[0]=c[-1]=c[:,0]=c[:,-1]=(40,20,30);m=np.ones((h,w),bool);put(im,c*0+8,m,x+6,y+8,1.,rot,al=.5);put(im,c,m,x,y,1.,rot)
FT=SD['foot'];FHP=FT[2]
FS,FX,FY=.60,160,204;HP=((FHP[0]-150)*FS+FX,(FHP[1]-260)*FS+FY)
def heel(t,q,spots,glow=0.):
    """q time since the prick; the drop swells, falls, lands in the first ring"""
    im=PINKB.copy();card_(im,150,404,spots,t,glow);a,m,_=FT;dy=1.2*math.sin(t*2.2);k=np.zeros((H,W),bool);put(im,a*0+8,m,FX+8,FY+dy+10,FS,al=.5);put(im,a,m,FX,FY+dy,FS)
    if q>0:
        x,y=HP[0],HP[1]+dy;tx,ty=72,408;c=q%1.15;g=ss(c,0,.30)
        if c<.34:sp(im,scale(DR,max(.15,g*1.1)),x,y+5*g)
        elif c<.60:u=(c-.34)/.26;sp(im,DR,lp(x,tx,u),lp(y+6,ty,u*u))
        elif c<.75:cv2.circle(im,(tx,ty),int(8+80*(c-.60)),(240,90,90),1)
    return im
