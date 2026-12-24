"""all the drawing for 'behind the cup'"""
import sys;sys.path[:0]=['/home/claude/px/vid/behindthecup','/home/claude/px']
from folk import *
from folk import _SX,_SY
import folk as FK
ME='/home/claude/px/vid/behindthecup/';pk=lambda n:pickle.load(open(ME+'a/%s.pkl'%n,'rb'))
WLD=pk('world');HAND=pk('hand');PROP=pk('prop');CAR=pk('car');MAN=pk('man');CHEST=pk('chest')
INK=(24,8,26);CRE=(248,240,226);AMB=(240,164,40);COR=(236,72,92);VIO=(140,96,220);MINT=(40,190,160);SKYB=(84,132,224)
SMK=hx('4a3a6a 6e5c92 988ab8 beb2d4 dcd4e8 f8f4fc');STM=hx('c8a8b0 e0c4c4 f4e2d8 fffaf0')
FK.NL=14
def viewL(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2) if a<w else w/2;cy=cl(cy,b/2,h-b/2) if b<h else h/2;A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
_BIG=np.tile(B8+.5,(120,80))
def paste_(im,d,x,y,sc=1.,rot=0.,al=None,tint=None,sx=1.):
    """sprite dict centred at x,y on any canvas"""
    a,m=d['im'],d['m'];h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0]*=1.
    if sx!=1.:A[0]*=sx
    q=A@np.array([w/2,h/2,1]);A[0,2]+=x-q[0];A[1,2]+=y-q[1];s=(im.shape[1],im.shape[0]);aa=cv2.warpAffine(a,A,s,flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,s,flags=0)>0
    if al is not None and al<1:mm&=_BIG[:s[1],:s[0]]<al
    if tint is not None:aa=np.clip(aa*(1-tint[1])+np.array(tint[0])*tint[1],0,255).astype(np.uint8)
    im[mm]=aa[mm];return A
def at(A,p):q=A@np.array([p[0],p[1],1]);return float(q[0]),float(q[1])
def puff(im,x,y,r,al,pal,lit=.6):
    H_,W_=im.shape[:2];x0,x1,y0,y1=max(0,int(x-r)),min(W_,int(x+r)+1),max(0,int(y-r)),min(H_,int(y+r)+1)
    if x1<=x0 or y1<=y0 or al<=0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];u,w=(xx-x)/r,(yy-y)/r;d=np.hypot(u,w);b=_BIG[y0:y1,x0:x1];k=b<al*np.clip(1.25-d*1.25,0,1)
    if k.any():n=len(pal);im[y0:y1,x0:x1][k]=pal[np.clip(((lit-.32*u-.38*w)*n+(b-.5)*.9).astype(int),0,n-1)][k]
def plume(im,x,y,t,L=90,wd=14,r0=2.,r1=13.,n=16,al=.75,rate=.42,pal=SMK,drift=0.,seed=0,k=1.):
    """a curl of smoke that starts at x,y and climbs L pixels"""
    for i in range(n):
        a=(t*rate+i/n)%1;j=math.floor(t*rate+i/n);ph=i*1.7+seed+j*.9;X=x+drift*a+wd*a**.8*math.sin(a*5.2-t*1.5+seed)+wd*.35*a*math.sin(ph);puff(im,X,y-L*a*k,lp(r0,r1,a**.8),al*min(1,a*9)*(1-a)**.7*k,pal)
def steam(im,x,y,t,w=30,L=60,seed=0,al=.42):
    for s in(-1,0,1):plume(im,x+s*w*.5,y,t+s*.37,L*(1-.12*abs(s)),7,2.5,8,8,al,.5,STM,0,seed+s*2.1)
def chip(v,x,y,s,col,bg=(30,14,44),fnt=32,al=None):
    w=int(_tl(s,fnt))+14;h=26 if fnt==32 else 40
    x=int(x-w/2);y=int(y-h/2);a,b=max(0,y),min(VH,y+h)
    if b<=a or x>=VW or x+w<=0:return
    q=v[max(0,y+3):max(0,min(VH,y+h+3)),max(0,x+3):max(0,x+w+3)];q[:]=(q*.4).astype(np.uint8);cv2.rectangle(v,(x-2,y-2),(x+w+1,y+h+1),INK,-1);cv2.rectangle(v,(x,y),(x+w-1,y+h-1),bg,-1);cv2.rectangle(v,(x,y),(x+w-1,y+1),col,-1);txt(v,(x+w//2,y+h//2+1),s,VT(fnt),col,'mm')
_tl=functools.lru_cache(200)(lambda s,f:ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=VT(f)))
# ------------------------------------------------ the score: two bars, many cups against few cups
BM_=0.80;BF_=0.68       # modest gap, as in the pooled studies: no scale, no number
def cupicon(v,x,y,n):
    for i in range(n):
        Y=int(y-i*7);cv2.rectangle(v,(x-7,Y-10),(x+7,Y),INK,-1);cv2.rectangle(v,(x-6,Y-9),(x+6,Y-1),(248,176,32),-1);cv2.rectangle(v,(x+3,Y-9),(x+6,Y-1),(208,116,10),-1);cv2.rectangle(v,(x-6,Y-9),(x+6,Y-8),(255,246,226),-1);v[Y-7:Y-1,x-6:x-4]=(255,224,130)
def column(v,x,w,base,h,pal,t):
    h=int(h);
    if h<2:return
    y=base-h;cv2.rectangle(v,(x-2,y-2),(x+w+1,base),INK,-1);yy,xx=np.mgrid[y:base,x:x+w];vv=.70-.42*(xx-x)/w+.10*np.sin(yy*.35+t*3)+.10*np.clip(1-(yy-y)/8,0,1);b=_BIG[y:base,x:x+w];n=len(pal);v[y:base,x:x+w]=pal[np.clip((vv*n+(b-.5)*.9).astype(int),0,n-1)];v[y:y+2,x:x+w]=pal[-1]
RP=hx('5a0e26 941c34 cc3448 ec5c60 ff948a ffd2c0');BP=hx('141c56 24348a 3c58c0 5c84e4 90b4fa d0e2ff')
def bars(v,t,a,b,y0=28,title='LUNG CANCER',whisk=None,paper=False,line=0.,H_=118,pop=1.):
    """panel with two bars. a many cups, b few cups (0..1). whisk = half length of the error bars"""
    x0,x1=16,254;h=H_+66;yb=int(lp(-h-10,y0,pop));bg,fg,gr=((248,240,226),(40,18,50),(214,196,196)) if paper else ((34,16,52),(255,226,206),(62,36,86))
    if yb<0 and yb+h<0:return
    I=np.zeros((VH+300,VW,3),np.uint8);o=300;I[o:]=v;y=yb+o;I[y+4:y+h+4,x0+4:x1+4]=(I[y+4:y+h+4,x0+4:x1+4]*.35).astype(np.uint8);I[y-3:y+h+3,x0-3:x1+3]=INK;I[y:y+h,x0:x1]=bg
    for i in range(5):I[y+30+int(i*H_/5),x0+12:x1-12]=gr
    txt(I,((x0+x1)//2,y+15),title,VT(32),fg if not paper else (190,30,56),'mm');base=y+30+H_;I[base:base+2,x0+10:x1-10]=fg
    for k,(c,val,pal,nm,n) in enumerate(((78,a,RP,'MANY',3),(192,b,BP,'FEW',1))):
        column(I,c-24,48,base,val*H_,pal,t);cupicon(I,c-26,base+27,n);txt(I,(c+12,base+17),nm,VT(32),fg,'mm')
        if whisk is not None:
            yy=int(base-val*H_);w_=int(whisk);cv2.line(I,(c,yy-w_),(c,yy+w_),INK,5);cv2.line(I,(c-9,yy-w_),(c+9,yy-w_),INK,5);cv2.line(I,(c-9,yy+w_),(c+9,yy+w_),INK,5);cv2.line(I,(c,yy-w_),(c,yy+w_),(255,236,150),2);cv2.line(I,(c-8,yy-w_),(c+8,yy-w_),(255,236,150),2);cv2.line(I,(c-8,yy+w_),(c+8,yy+w_),(255,236,150),2)
    if line>0:
        yy=int(base-a*H_)-5
        for x in range(x0+14,int(lp(x0+14,x1-14,line)),9):cv2.line(I,(x,yy),(x+4,yy),(110,255,205) if not paper else (20,140,110),2)
    v[:]=I[o:]
# ------------------------------------------------ the square and its 64 people: 32 smokers (men), 32 who never smoked
_r=np.random.default_rng(320);N=64
SMO=np.zeros(N,bool);SMO[:32]=True
_ml=[0,4,5,9,12];_al=[0,1,2,3,4,5,6,7,8,9,10,11,12,13]
LKS=[int(_r.choice(_ml)) for _ in range(32)]+[int(_al[(i*5+3)%14]) for i in range(32)]
assert all(LOOK[LKS[i]][0]==0 for i in range(32))         # nobody in a hijab smokes
CUPS=np.array([3 if _r.random()<.72 else 1 for _ in range(32)]+[3 if i%2 else 1 for i in range(32)])        # smokers tend to drink more
GX=[48+29.2*(i%8) for i in range(N)];GY=[166+35*(i//8) for i in range(N)];_p=_r.permutation(N);JIT=_r.uniform(-3,3,(N,2));PH=_r.uniform(0,9,N)
MIX=[(GX[_p[i]]+JIT[i,0],GY[_p[i]]+JIT[i,1]) for i in range(N)]
_q=[_r.permutation(32),_r.permutation(32)]
HALF=[((46+26*(j%4)+JIT[i,0]) if i<32 else (176+26*(j%4)+JIT[i,0]),166+35*(j//4)+JIT[i,1]) for i in range(N) for j in[int(_q[i//32][i%32])]]
# never smokers, sorted: many cups in front, few behind
_m=[i for i in range(32,64) if CUPS[i]==3];_f=[i for i in range(32,64) if CUPS[i]==1];assert len(_m)==len(_f)==16
SORT=list(HALF)
for L,yy in((_f,308),(_m,352)):
    for j,i in enumerate(L):SORT[i]=(166+14.0*(j%8)+(j//8%2)*6,yy+16*(j//8))
# the coin: 16 smokers and 16 never smokers on each side
_c=np.concatenate([_r.permutation(np.repeat([0,1],16)),_r.permutation(np.repeat([0,1],16))]);assert all((_c[:32]==s).sum()==16 and (_c[32:]==s).sum()==16 for s in(0,1))
COIN=[None]*N
for s in(0,1):
    J=_r.permutation([i for i in range(N) if _c[i]==s])
    for j,i in enumerate(J):COIN[i]=((46 if s==0 else 176)+26*(j%4)+JIT[i,0],166+35*(j//4)+JIT[i,1])
P_=lambda cx,cy,z:(lambda x,y:(int(round((x-cx)*z+VW/2)),int(round((y-cy)*z+VH/2))))
def cam(cx,cy,z):a,b=VW/2/z,VH/2/z;return cl(cx,a,300-a),cl(cy,b,520-b),z
def ground(cx,cy,z):
    S=next((s for s in(1.,2.,4.) if s>=z*.8),4.);return cv2.warpAffine(WLD[S],np.float32([[z/S,0,VW/2-cx*z],[0,z/S,VH/2-cy*z]]),(VW,VH),flags=0,borderMode=cv2.BORDER_REPLICATE)
def folk(v,p,z,t,L,smoke=1.):
    """L: (x,y,look,h,phase,cups,cig,seed)"""
    L=sorted(L,key=lambda a:a[1]);R=[(*p(a[0],a[1]),max(6,int(round(a[3]*z)))) for a in L]
    for a,(X,Y,h) in zip(L,R):
        if -h<X<VW+h and -4<Y<VH+h:lshadow(v,X,Y,h)
    for a,(X,Y,h) in zip(L,R):
        if -h<X<VW+h and -4<Y<VH+int(h*1.5):
            paste(v,person(a[2],h,a[4],'',0,a[5],a[6]),X,Y)
            if a[6] and smoke>0 and h>=12:plume(v,X+.44*h,Y-.54*h,t+a[7],h*1.15,h*.14,max(1.3,h*.06),h*.24,9 if h<60 else 14,.88*smoke,.55,SMK,-h*.1,a[7])
def lshadow(v,X,Y,h):
    """long early-morning shadow, down and to the right"""
    q=np.array([(X-h*.13,Y-1),(X+h*.13,Y-1),(X+h*.62,Y+h*.24),(X+h*.42,Y+h*.27)],np.int32);x0,y0=np.maximum(q.min(0),0);x1,y1=q.max(0)+1
    if x0>=VW or y0>=VH or x1<=x0 or y1<=y0:return
    s=v[y0:y1,x0:x1];m=np.zeros(s.shape[:2],np.uint8);cv2.fillPoly(m,[q-np.array([x0,y0])],1);k=m>0;s[k]=(s[k]*np.array([.52,.44,.62])).astype(np.uint8)
idle=lambda t,k:int((t*.9+PH[k%N])%2.2>1.5)
def people(t,A,B=None,u=0.,cups=None,cig=None,enter=None,h=25.):
    """from places A to places B, u 0..1; enter=time they start to run in"""
    L=[]
    for i in range(N):
        x,y=A[i];w=idle(t,i)
        if B is not None:
            k=cl((u*1.35-PH[i]/9*.35));k=k*k*(3-2*k);x2,y2=B[i];x,y=lp(x,x2,k),lp(y,y2,k)-(5*abs(math.sin(k*9)) if 0<k<1 else 0)*.5
            if 0<k<1:w=2+int(t*13+i)%4
        if enter is not None:
            k=cl((t-enter-PH[i]*.055)/.75);k=1-(1-k)**2;s=[(-1,0),(1,0),(0,1)][i%3];x+=s[0]*190*(1-k);y+=s[1]*300*(1-k)
            if k<1:w=2+int(t*13+i)%4
        L.append((x,y,LKS[i],h,w,int(CUPS[i]) if cups is None else int(cups[i]),int(SMO[i]) if cig is None else int(cig[i]),float(PH[i])))
    return L
def chalk(v,p,z,k,t):
    """chalk line down the middle of the square; k 0..1"""
    if k<=0:return
    y0,y1=128,430;n=int(150*k)
    for i in range(n):
        u=i/150;x=150+.8*math.sin(i*.6)+.5*math.sin(i*1.7);X,Y=p(x,lp(y0,y1,u));w=max(2,int(2.2*z))
        if X+w<1 or X-w>=VW:continue
        r=np.random.default_rng(i);hh=max(2,int(302/150*z)+1);x0=max(0,X-w)
        if 0<=Y<VH:
            s=v[Y:Y+hh,x0:X+w+1];m=r.random(s.shape[:2])<.82;s[m]=(255,250,240)
    X,Y=p(150,lp(y0,y1,k))
    if k<1:
        a=np.array([(X-3,Y),(X+4,Y+1),(X+int(16*z**.5),Y-int(30*z**.5)),(X+int(9*z**.5),Y-int(33*z**.5))]);cv2.fillPoly(v,[a+2],INK);cv2.fillPoly(v,[a],(255,252,244));cv2.polylines(v,[a],True,INK,1);cv2.line(v,tuple(int(q) for q in a[1]),tuple(int(q) for q in a[2]),(206,190,206),2)
        r=np.random.default_rng(int(t*30))
        for _ in range(14):x,y=X+int(r.normal(0,8)),Y+int(r.normal(0,5));v[max(0,y):y+2,max(0,x):x+2]=(255,246,236)
# ------------------------------------------------ hero: the hand and the cup
def hero(t,dx=0,dy=0,rot=0.,bgx=0.,st=1.,blur='s1'):
    b=WLD[blur];x0=int(cl(96+bgx,0,140));im=b[30:550,x0:x0+300].copy();d=HAND['cup'];sc=.86;x,y=192+dx,258+dy
    A=paste_(im,d,x,y,sc,rot);cx,cy=at(A,d['ce'][:2]);r=d['ce'][2]*sc
    # coffee surface: a soft moving glint
    yy,xx=np.mgrid[int(cy-18):int(cy+18),int(cx-r):int(cx+r)];q=((xx-cx)/(r*.92))**2+((yy-cy)/(d['ce'][3]*sc*.86))**2;g=(q<1)&(np.sin((xx-cx)*.09+(yy-cy)*.42+t*2.6)>.86);im[yy[g],xx[g]]=(176,112,62)
    steam(im,cx,cy-4,t,r*.9,86,0,.46*st);return im,(cx,cy),r
def stamp(v,x,y,k,rot=-9,drop=0.):
    """LUNG CANCER? slammed on. k 1 = landed, above 1 = still coming"""
    w,h=150,76;s=np.zeros((h+40,w+40,3),np.uint8);s[:]=(1,2,3);a=s[20:20+h,20:20+w];a[:]=(200,24,46);a[4:-4,4:-4]=(255,244,232);a[7:-7,7:-7]=(200,24,46);txt(a,(w//2,h//2-14),'LUNG',VT(48),(255,244,232),'mm');txt(a,(w//2,h//2+17),'CANCER?',VT(48),(255,244,232),'mm')
    m=(s!=(1,2,3)).any(-1);r=np.random.default_rng(3).random(m.shape);sc=lp(1.,2.3,cl(k-1))
    d=dict(im=s,m=m);o=dict(im=np.full_like(s,24),m=cv2.dilate(m.astype(np.uint8),np.ones((5,5)))>0);sh=dict(im=s,m=m)
    paste_(v,o,x+5,y+6+drop,sc,rot,.55);paste_(v,o,x,y+drop,sc,rot);paste_(v,d,x,y+drop,sc,rot)
# ------------------------------------------------ street, him, the other hand
def cigstick(im,x,y,a,L=17,t=0.,w=3):
    x2,y2=x+math.cos(a)*L,y+math.sin(a)*L;q=lambda k:(int(round(lp(x,x2,k))),int(round(lp(y,y2,k))));cv2.line(im,q(0),q(1),INK,w+2);cv2.line(im,q(0),q(.32),(226,150,74),w);cv2.line(im,q(.32),q(.9),(252,248,244),w);cv2.line(im,q(.9),q(1),(255,110,30) if math.sin(t*7)>-.3 else (255,170,70),w);return x2,y2
def him(t,who='A',x=220,smoke=1.,q=0.):
    im=WLD['st'].copy();L=MAN[who];d=L[int(round(cl(q)*(len(L)-1)))];h,w=d['m'].shape;oy=-34;yb=oy+h
    s=np.array([(x-70,yb-22),(x+60,yb-20),(x+250,yb+30),(x+150,yb+44)],np.int32);m=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(m,[s],1);k=m>0;im[k]=(im[k]*np.array([.55,.46,.64])).astype(np.uint8)
    hx_,hy_=d['lh'][0]+x-w/2,d['lh'][1]+oy;tx,ty=hx_+8,hy_-9
    plume(im,tx-2,ty-3,t,250,30,3,24,26,.8*smoke,.33,SMK,-52,1.)                      # the smoke climbs behind him
    paste_(im,d,x,oy+h/2);e=cigstick(im,hx_-9,hy_-3,-.30,20,t);plume(im,e[0],e[1]-2,t,54,7,2,7,12,.8*smoke,.6,SMK,6,2.);cx,cy=d['cup'][0]+x-w/2,d['cup'][1]+oy;steam(im,cx,cy-3,t,12,34,3,.5);return im,(cx,cy),(hx_,hy_)
def cighand(t,dx=0,dy=0,blur='s1',L=150):
    im=WLD[blur][30:550,20:320].copy();d=HAND['cig'];A=paste_(im,d,128+dx,330+dy,.86);x,y=at(A,d['tip']);g=.5+.5*math.sin(t*5.2)
    puff(im,x,y,16+5*g,.55,hx('ff6a1c ff9a34 ffc45c ffe698'),.6);A=paste_(im,d,128+dx,330+dy,.86);plume(im,x-1,y-4,t,L,20,2.5,20,26,.85,.42,SMK,-10,.4);return im,(x,y)
# ------------------------------------------------ cafe table
def _table():
    b=WLD['s2'][60:580,60:360];im=np.zeros((H,W,3),np.uint8);im[:]=np.pad(b,((0,520-b.shape[0]),(0,0),(0,0)),mode='edge');y0=262;Y,X=Y_,X_;k=Y>y0;n=noise(H,W,16,31);n2=noise(H,W,5,32);vein=np.abs(np.sin((X*.6+Y*1.1)/38.+n*1.7));v=.66+.07*n+.03*n2-.22*np.exp(-(vein/.055)**2)-.16*(X/300)+.10*np.exp(-((X-70)**2+(Y-300)**2)/9000.);im[k]=ramp(np.clip(v,0,.99),hx('46305c 6e5080 9a7ca0 c4a6bc e4ccd0 f8e8de fffaf2'),.9)[k]
    e=(Y>y0-7)&(Y<=y0);im[e]=(255,240,222);im[(Y>y0-9)&(Y<=y0-7)]=INK;im[(Y>y0)&(Y<=y0+2)]=(150,116,150);return im
TABLE=_table()
def tshadow(im,x,y,rx,ry,L=70):
    k=((X_-x)/rx)**2+((Y_-y)/ry)**2<1;q=(Y_>262)&(np.abs((Y_-y)-(X_-x)*.32)<ry*.9)&(X_>x)&(X_<x+L+rx);k|=q;im[k]=(im[k]*np.array([.60,.50,.68])).astype(np.uint8)
def tray(im,x,y,t,sc=.80,sm=1.,L=190):
    d=PROP['tray'];tshadow(im,x+4,y+16*sc,96*sc,42*sc,50);A=paste_(im,d,x,y,sc);p=at(A,d['tip']);plume(im,p[0],p[1]-3,t,L,20,2.5,22,28,.85*sm,.40,SMK,8,.9);return p
def tcup(im,x,y,sc,t,st=1.,seed=0,sq=0.):
    d=PROP['cup'];tshadow(im,x+3,y+64*sc,40*sc,15*sc,58*sc);A=paste_(im,d,x,y+sq*6,sc);c=at(A,d['ce'][:2]);
    if st>0:steam(im,c[0],c[1]-2,t,d['ce'][2]*sc,62*sc+10,seed,.42*st)
    return c
# ------------------------------------------------ glass body: smoke to the lung, coffee behind it to the stomach
def _glass():
    b=CHEST['body'];h,w=b['m'].shape;N_=b['N'].astype(float);rim=np.clip(1-np.abs(N_[...,2]),0,1)**1.5;lit=np.clip(N_@np.array([-.55,.6,.55]),0,1);yy,xx=np.mgrid[0:h,0:w].astype(float);n=cv2.resize(noise(520,300,18,4).astype(np.float32),(w,h));bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w]
    pal=hx('08061a 100a28 1a1038 26184c 342260');v=.30+.18*n+.30*np.exp(-((xx-230)**2+(yy-330)**2)/60000);im=pal[np.clip((v*5+bb*.9).astype(int),0,4)].copy()
    g=hx('120e38 1c164e 2a2068 3c3088 544aac 7a72d0 b0aaf0 e8e4ff');v=.12+.55*rim+.34*lit*b['v'].astype(float)+.07*b['skin'];m=b['m'];im[m]=g[np.clip((np.clip(v,0,.99)*8+bb*.9).astype(int),0,7)][m];im[b['e']&m]=(176,168,250)
    k=CHEST['back'];im[k['m']]=k['im'][k['m']];k=CHEST['lung'];im[k['m']]=(im[k['m']]*.42+k['im'][k['m']]*.58).astype(np.uint8);k=CHEST['back'];l=CHEST['lung']['m']&k['m'];im[l]=(im[l]*.35+k['im'][l]*.65).astype(np.uint8);k=CHEST['air'];im[k['m']]=k['im'][k['m']];return im
GLASS=_glass();LUNGM=CHEST['lung']['m'];_ly,_lx=np.mgrid[0:760,0:460].astype(float)
_dl=np.min([np.hypot(_lx-x,_ly-y) for x,y in list(CHEST['p']['R'][::6])+list(CHEST['p']['L'][::6])],0)
def along(P,u):P=np.asarray(P);q=cl(u)*(len(P)-1);i=int(min(q,len(P)-2));f=q-i;return P[i]*(1-f)+P[i+1]*f
AIRP=[np.concatenate([CHEST['p']['air'],CHEST['p'][s][1:]]) for s in('R','L')]
_br=np.argwhere(CHEST['air']['m']&LUNGM)[::97]
def chest(t,u,uc):
    """u how far the smoke front has gone 0..1.6 ; uc coffee 0..1.2"""
    im=GLASS.copy();fill=cl((u-1)/.55)
    if fill>0:
        k=LUNGM&(_dl<fill*150)&(_BIG[:760,:460]<.62*np.clip(1.25-_dl/(fill*150+1),0,1)*min(1,fill*2));im[k]=(im[k]*.35+np.array([150,130,186])*.65).astype(np.uint8);a=CHEST['air'];im[a['m']]=(a['im'][a['m']]*(1-.35*fill)+np.array([120,84,180])*.35*fill).astype(np.uint8)
    # coffee: drops down the food pipe, into the stomach
    G=CHEST['p']['gul']
    for i in range(12):
        q=uc-i*.085-.05*math.sin(i*2.)
        if 0<q<1.0:
            x,y=along(G,q);r=5.2-1.*(i%3);cv2.circle(im,(int(x),int(y)),int(r)+1,(40,12,8),-1);cv2.circle(im,(int(x),int(y)),int(r),(150,78,30),-1);cv2.circle(im,(int(x-1),int(y-2)),max(1,int(r*.35)),(244,196,130),-1)
    if uc>.9:
        S_=CHEST['p']['sto'];lv=cl((uc-.9)/.6);m=CHEST['back']['m']&(_ly>S_[:,1].max()-lv*78+2*np.sin(_lx*.22+t*6))&(_ly>470);im[m]=(im[m]*.35+np.array([112,54,20])*.65).astype(np.uint8);e=m&~np.roll(m,1,0);im[e]=(240,190,120)
    for s,P in enumerate(AIRP):
        for i in range(44):
            q=u-i*.022-.01*math.sin(i*3.1+s)
            if q<0:continue
            q=((q+t*.0)%1.0) if u<=1.02 else ((t*.75+i/44+.13*s)%1.0)
            x,y=along(P,q);w_=4+4*math.sin(i*2.4)*(.4+q*.8);puff(im,x+2.4*math.sin(i*1.9+t*4),y+2*math.cos(i*2.7+t*3),9.5+3*math.sin(i*1.3),.95,SMK,.78)
    if fill>.1:
        for i,(y,x) in enumerate(_br):
            if _dl[y,x]<fill*150:puff(im,x+3*math.sin(t*2+i),y+3*math.cos(t*1.7+i*2),6+2*math.sin(i+t*2),.50*fill,SMK,.6)
    return im
# ------------------------------------------------ the puppets
_n9=noise(H,W,20,77);_cu=np.sin(X_/9.+1.2*np.sin(Y_/90.)+_n9*.5)
STAGE=ramp(np.clip(.26+.13*_cu+.05*_n9+.34*np.exp(-((X_-150)**2/14000+(Y_-370)**2/12000))-.10*(Y_<120),0,.99),hx('0a0418 180a2e 2a1248 401c62 5a2a7c 7c4298'),.9).astype(np.uint8)
STAGE[452:]=ramp(np.clip(.34+.10*np.sin(Y_*.5)+.10*np.sin(X_/2.+3*_n9)+.30*np.exp(-((X_-150)/110)**2),0,.99),hx('1c0c1e 341a34 562c48 7c445c a86470'),.9).astype(np.uint8)[452:];STAGE[450:453]=INK
def puppets(t,hk,pull,link=1.,brk=0.):
    """hk smoke hand visible 0..1 ; pull = strings tug ; link: the chain between cup and lung"""
    im=STAGE.copy();f=HAND['pup'][int((t*7)%10) if pull else 0];ph=((t*.7)%1)*2*math.pi;b1=9*math.sin(ph)*pull;b2=-9*math.sin(ph)*pull;tl=5*math.sin(t*2.1);cx,cy=78+2*math.sin(t*1.3),322+b1;lx,ly=213+2*math.sin(t*1.1+1),318+b2
    hx0,hy0=176,104+3*math.sin(t*1.6);sc=.72;ty=lambda q:((q[0]-210)*sc+hx0,(q[1]-210)*sc+hy0);A_=ty(f['tips'][2]);B_=ty(f['tips'][3])
    if hk>0:
        r=np.random.default_rng(5)
        for i in range(26):a=i*2.4+t*.5;R=60+34*math.sin(i*1.7);puff(im,hx0+R*math.cos(a)*1.2,hy0-20+R*.8*math.sin(a),22+8*math.sin(i+t),.38*hk,SMK,.42)
        g=dict(im=f['im'],m=f['m']);paste_(im,g,hx0,hy0,sc,0,min(1,hk*1.1),None)
        for i in range(12):q=(t*.35+i/12)%1;P=((f['tips'][1+i%5]));x,y=ty(P);puff(im,x+10*math.sin(i*2+t*2)*q,y-60*q,5+9*q,.5*hk*(1-q),SMK,.7)
    top=lambda a,b:(a[0]*hk+b[0]*(1-hk),a[1]*hk+b[1]*(1-hk));A_=top(A_,(cx,-6));B_=top(B_,(lx,-6))
    for (x,y),q in(((cx-19,cy-43),A_),((cx+19,cy-43),A_),((lx,ly-78),B_)):
        c=(int(x),int(y));d_=(int(q[0]),int(q[1]));cv2.line(im,c,d_,INK,4);cv2.line(im,c,d_,(236,220,255),1 if hk<.5 else 2)
    if link>0:
        a,b=(cx+33,cy+6),(lx-54,ly+16);n=6
        for i in range(n):
            u=(i+.5)/n;x=lp(a[0],b[0],u);y=lp(a[1],b[1],u)+14*math.sin(math.pi*u)+brk*(150*(u*.4+.6)*brk);col=(255,206,90) if brk<=0 else (150,120,140)
            cv2.ellipse(im,(int(x),int(y)),(9,5),18*math.cos(math.pi*u)*(1 if i%2 else .6)+brk*90*(i%3-1),0,360,INK,5);cv2.ellipse(im,(int(x),int(y)),(9,5),18*math.cos(math.pi*u)*(1 if i%2 else .6)+brk*90*(i%3-1),0,360,col,2)
    A=paste_(im,PROP['cup'],cx,cy,.61,tl);c=at(A,PROP['cup']['ce'][:2]);steam(im,c[0],c[1],t,30,40,5,.4);paste_(im,PROP['lung'],lx,ly,.54,-tl*.8);return im,(cx,cy),(lx,ly),(hx0,hy0)
# ------------------------------------------------ the car
def _sky():
    im=np.zeros((560,900,3),np.uint8);s=WLD['st'];im[:,:440]=s;im[:,440:880]=s[:,::-1];im[:,880:]=s[:,:20];return im
ROAD=_sky()
def car(t,x,y,bob=0.,sm=1.):
    off=int((t*150)%880);L=np.concatenate([ROAD[:,:880],ROAD[:,:880]],1)[:,off:off+460];im=np.empty((560,460,3),np.uint8);im[:]=L;im[352:]=0
    Y,X=np.mgrid[352:560,0:460].astype(float);sp=t*330;bb=_BIG[352:560,:460];v=.34+.05*np.sin((X+sp*1.)*.7+Y*3)+.07*np.sin(Y*1.9)-.10*(Y>500);im[352:560]=hx('1c1230 2c1e48 40305f 5a4680 7c66a0')[np.clip((v*5+bb*.9).astype(int),0,4)];im[352:362]=(236,214,210);im[362:366]=INK
    k=((X+sp)%120<62)&(np.abs(Y-516)<5);im[352:560][k]=(255,236,190)
    for r_,a in((1.,.5),):k=((X-x-10)/206)**2+((Y-(y+78))/20)**2<1;im[352:560][k]=(im[352:560][k]*.38).astype(np.uint8)
    y=y+bob;sp_=lambda k:paste_(im,CAR[k],x,y);A=sp_('far');q=lambda n:at(A,CAR['p'][n])
    l=q('b2');paste_(im,PROP['lung'],l[0]+12,l[1]-26+1.5*math.sin(t*9),.40,3*math.sin(t*5));c=q('b1');tc=paste_(im,PROP['cup'],c[0]-6,c[1]-22+1.5*math.sin(t*9+1),.50,-3*math.sin(t*5));cc=at(tc,PROP['cup']['ce'][:2]);plume(im,cc[0],cc[1],t,34,6,2,6,8,.45,.7,STM,-46,1.)
    d=q('d');paste_(im,PROP['fag'],d[0]+4,d[1]-34+1.5*math.sin(t*9+2),.62,3);fx,fy=d[0]+2,d[1]-34;tip=(fx+2,fy-60)
    for e in(-6,8):cv2.circle(im,(int(fx+e+3),int(fy-16)),4,INK,-1);cv2.circle(im,(int(fx+e+3),int(fy-16)),3,(255,255,255),-1);cv2.circle(im,(int(fx+e+4),int(fy-16)),1,INK,-1)
    cv2.line(im,(int(fx-2),int(fy-24)),(int(fx+4),int(fy-21)),INK,2);cv2.line(im,(int(fx+16),int(fy-24)),(int(fx+10),int(fy-21)),INK,2);cv2.line(im,(int(fx),int(fy-4)),(int(fx+10),int(fy-6)),INK,2)
    sp_('whl');wh=q('wh')
    for dy_ in(0,9):                                                 # smoke arms on the wheel
        for i in range(9):u=i/8;puff(im,lp(fx+12,wh[0]+2,u),lp(fy+8,wh[1]-8+dy_*1.6,u)+6*math.sin(u*3.1),5,.8,SMK,.6)
    plume(im,tip[0],tip[1],t,70,12,3,20,24,.85*sm,.62,SMK,-190,.3);sp_('win');sp_('near')
    for hb in CAR['p']['hub']:
        X0,Y0=at(A,hb);a=t*9
        for j in range(5):b=a+j*2*math.pi/5;cv2.line(im,(int(X0+6*math.cos(b)),int(Y0+6*math.sin(b))),(int(X0+16*math.cos(b)),int(Y0+16*math.sin(b))),(70,60,96),2)
    return im,c,l,(fx,fy)
