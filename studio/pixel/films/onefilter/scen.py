"""pieces for the film: blood, the sieve, coated germs, white cell, him, cards"""
import sys;sys.path[:0]=['/home/claude/px/vid/onefilter','/home/claude/px/vid/repairclock','/home/claude/px']
from kit import *
import kit,facea as FA
from functools import lru_cache
D_='/home/claude/px/vid/onefilter/';pk=lambda n:pickle.load(open(D_+'a/'+n+'.pkl','rb'))
sin,cos,pi=math.sin,math.cos,math.pi;INK=(14,6,20);u8=lambda a:np.clip(a,0,255).astype(np.uint8);X,Y=X_,Y_
RED,AM,GRN,BLU,PNK=(226,34,52),(255,190,60),(60,200,140),(80,190,240),(255,96,190)
BT=np.tile(B8+.5,(130,130));bt=lambda h,w,y=0,x=0:BT[y%8:y%8+h,x%8:x%8+w];BB=bt(H,W);nz=lambda s,k,a=1.:noise(H,W,s,k,a)
def rp(v,p):P=hx(p) if isinstance(p,str) else p;return P[np.clip(np.floor(np.clip(v,0,.99)*len(P)+(bt(*v.shape)-.5)*.85),0,len(P)-1).astype(int)].astype(np.uint8)
key=lambda t,ks:float(np.interp(t,[a for a,_ in ks],[b for _,b in ks]))
def vE(im,cx,cy,z,sh=(0,0)):
    eh,ew=im.shape[:2];w,h=VW/z,VH/z;cx=cl(cx+sh[0],w/2,ew-w/2);cy=cl(cy+sh[1],h/2,eh-h/2);A=np.array([[1/z,0,cx-w/2],[0,1/z,cy-h/2]],np.float32)
    return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:(int((x-cx+w/2)*z),int((y-cy+h/2)*z)))
def paste(im,s,x,y,al=1.,sh=0,mul=None):
    a,m=s[:2];h,w=m.shape;x0,y0=int(round(x-w/2)),int(round(y-h/2));H_,W_=im.shape[:2];X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W_,x0+w),min(H_,y0+h)
    if X1<=X0 or Y1<=Y0 or al<=0:return
    k=(slice(Y0-y0,Y1-y0),slice(X0-x0,X1-x0));d=im[Y0:Y1,X0:X1];mm=m[k]
    if al<1:mm=mm&(bt(Y1-Y0,X1-X0,Y0,X0)<al)
    if sh:s_=np.zeros_like(mm);s_[sh:,sh:]=mm[:-sh,:-sh];s_&=~mm;d[s_]=(d[s_]*.5).astype(np.uint8)
    d[mm]=a[k][mm] if mul is None else u8(a[k][mm]*np.array(mul))
def glow(im,x,y,r,k,col):
    h,w=im.shape[:2];x0,x1,y0,y1=max(0,int(x-r)),min(w,int(x+r)),max(0,int(y-r)),min(h,int(y+r))
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/r;d_=im[y0:y1,x0:x1];m=(d<1)&(bt(y1-y0,x1-x0,y0,x0)<k*(1-np.minimum(d,1)**1.4));d_[m]=u8(d_[m]*.45+np.array(col)*.6)
def lit3(h,pal,amb=.30,gl=.4,k=1.):
    """shade a height map, light from the upper left"""
    gy,gx=np.gradient(h);n=1/np.sqrt(1+gx*gx+gy*gy);L=(gx*.55+gy*.62+.62)*n;v=amb+.52*np.clip(L,0,1.2)*k+gl*np.clip((gx*.45+gy*.50+.74)*n,0,1)**26;return v
# ------------------------------------------------ red cells
HOT='2a040c 5c0a18 941620 c82a2c e84a3c f47858 fcac88 ffdcc4 fff6ee'
@lru_cache(900)
def rbc(R,tl=0,rot=0):
    """tl 0 face on .. 3 edge on"""
    S=int(R*2.4)|1;c=S//2;yy,xx=np.mgrid[:S,:S]-c;a=math.radians(rot);x=xx*cos(a)+yy*sin(a);y=(-xx*sin(a)+yy*cos(a))/(1,.80,.58,.40)[tl];q=np.hypot(x,y)/R;m=q<1;h=np.where(m,np.sqrt(np.clip(1-q*q,0,1))-.62*np.exp(-(q/.42)**2),0)*R*.62
    im=rp(lit3(cv2.GaussianBlur(h.astype(np.float32),(0,0),max(.6,R*.05)),HOT)-.06,HOT);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o&~m]=INK;return im,o
red=lambda R,tl=0,rot=0:rbc(int(max(3,R)),int(tl)%4,int(rot/15)*15%180)
# ------------------------------------------------ the germ: a pointed pair in a slippery coat
GV=hx('1a0630 340c56 561a80 7c2ca6 a244c4 c468da de94ea f2c4f6 fff0ff');CT=hx('0a5a72 1690a0 3cc4c8 84ecdf ccfff2 ffffff')
@lru_cache(2600)
def germ(R,rot=0,coat=8):
    """R radius of one half, coat 0..8 thickness"""
    k=coat/8;S=int(R*5.0+6)|1;c=S//2;yy,xx=np.mgrid[:S,:S]-c;a=math.radians(rot);u=(xx*cos(a)+yy*sin(a))/R;w=(-xx*sin(a)+yy*cos(a))/R;h=np.zeros((S,S))
    for s in(-1,1):
        q=(u*s-.80);q=np.where(q>0,q/1.18,q/.84);W_=.84*np.sqrt(np.clip(1-q*q,0,1))*(1-.30*np.clip(q,0,1)-.04);h=np.maximum(h,np.sqrt(np.clip(W_**2-w*w,0,None)))
    m=h>.05;im=rp(lit3(cv2.GaussianBlur((h*R).astype(np.float32),(0,0),max(.5,R*.05)),GV,.24,.5),GV);d=cv2.distanceTransform((~m).astype(np.uint8),cv2.DIST_L2,5);t=.50*R*k;im[(d>0)&(d<1.6)]=INK;out=m|(d<1.6)
    if t>1:
        z=(d>=1.6)&(d<t+1.2);e=(d/max(t,1));gy,gx=np.gradient(d);n=-(gx*.62+gy*.72);v=.24+.30*e+.42*np.clip(n,0,1)*e+.10*np.sin(d*.8/max(1,R*.06));ci=rp(v,CT);rim=(d>t-max(1,R*.05))&(d<=t+1.2);B=bt(S,S);k1=z&((B<.62)|rim|(R<9));im[k1]=ci[k1];gl=(np.abs(d-t*.55)<max(.8,t*.16))&(n>.80);im[gl]=(255,255,255);out=out|k1;o=cv2.dilate((d<=t+1.2).astype(np.uint8),np.ones((3,3)))>0;ol=o&(d>t+1.2);im[ol]=INK;out|=ol
    return im,out
gm=lambda R,rot=0,coat=1.:germ(int(R),int(round(rot/12)*12)%360,int(round(cl(coat)*8)))
# ------------------------------------------------ white cell with arms
WP='2a2050 4c3c80 7664a8 a494c8 ccc0e2 e8e0f2 faf6fc ffffff'
def wcell(im,x,y,R,t,arms=(),pal=WP,nuc='3a1470 5e289c 8644c0 b070dc d8a8f0'):
    """arms: list of point lists, thick at the body, thin at the tip"""
    H_,W_=im.shape[:2];P=[(x,y)]+[p for a in arms for p in a];x0=int(max(0,min(p[0] for p in P)-R*1.4));x1=int(min(W_,max(p[0] for p in P)+R*1.4));y0=int(max(0,min(p[1] for p in P)-R*1.4));y1=int(min(H_,max(p[1] for p in P)+R*1.4))
    if x1-x0<4 or y1-y0<4:return
    m=np.zeros((y1-y0,x1-x0),np.uint8);th=np.linspace(0,2*pi,60,endpoint=False);r=R*(1+.07*np.sin(3*th+t*2.1)+.05*np.sin(5*th-t*2.9)+.03*np.sin(9*th+t*4));cv2.fillPoly(m,[np.stack([x-x0+r*np.cos(th),y-y0+r*np.sin(th)],1).round().astype(np.int32)],1)
    for a in arms:
        Q=bez([(x,y)]+list(a),46)
        for i,(a_,b_) in enumerate(Q):cv2.circle(m,(int(a_-x0),int(b_-y0)),int(max(2,R*lp(.50,.17,(i/45)**.7)+ (R*.05 if i>42 else 0))),1,-1)
    d=cv2.distanceTransform(m,cv2.DIST_L2,5);h=np.sqrt(np.clip(1-(1-np.minimum(d/(R*.42),1))**2,0,1))*R*.42;h=cv2.GaussianBlur(h,(0,0),R*.05+.6);yy,xx=np.mgrid[y0:y1,x0:x1];g=np.sin(xx*.9+np.sin(yy*.7)*2)*np.sin(yy*.8+np.sin(xx*.6)*2);v=lit3(h,pal,.26,.35)+.05*g;a=rp(v,pal);D=im[y0:y1,x0:x1];s_=np.zeros_like(m);q=max(2,int(R*.12));s_[q:,q:]=m[:-q,:-q];z=(s_>0)&(m==0);D[z]=(D[z]*.5).astype(np.uint8);k=m>0
    for i,(ax,ay,ar) in enumerate(((-.30,-.18,.34),(.12,-.30,.30),(.34,.10,.33),(-.02,.24,.26))):
        dd=np.hypot(xx-x-ax*R-1.5*sin(t*2+i),yy-y-ay*R-1.5*cos(t*1.7+i));q=(dd<ar*R)&k;a[q]=rp(.80-.55*dd/(ar*R)-.012*(xx-x-ax*R)-.012*(yy-y-ay*R),nuc)[q];a[(np.abs(dd-ar*R)<.8)&k]=(44,18,84)
    o=cv2.dilate(m,np.ones((3,3)))>0;D[o]=INK;D[k]=a[k]
# ------------------------------------------------ the sieve inside the spleen, seen along the flow
def _net():
    r=np.random.default_rng(23);S_=[];n=0
    while len(S_)<17 and n<90000:
        n+=1;p=(r.uniform(-24,324),r.uniform(-24,544))
        if all(math.hypot(p[0]-a,p[1]-b)>84 for a,b in S_):S_.append(p)
    n1,n2=nz(18,3),nz(18,4);d=np.sort(np.stack([np.hypot(X-a+11*n1,Y-b+11*n2) for a,b in S_]),0);e=(d[1]-d[0])/2.;wd=7.5+2.4*nz(26,8)+7*np.exp(-((d[2]-d[0])/16.)**2);h=np.sqrt(np.clip(1-(e/wd)**2,0,1))*wd;m=e<wd
    v=lit3(cv2.GaussianBlur(h.astype(np.float32),(0,0),1.),None,.20,.35)+.07*np.sin((X*.6+Y*.8)*.55+3*n1)+.05*nz(2,9);im=rp(v,'2a0820 56143c 8c2656 bc4470 dc6e8c f29eac fcd0ce fff4ec');im[np.abs(e-wd)<1.2]=INK;ed=np.abs(e-wd)<1.3
    bg=rp(.10+.10*nz(24,5)+.22*np.exp(-(((X-150)/130)**2+((Y-240)/190)**2)),'0c0210 1e061c 380c28 581434 7c2040 a03448');sh=np.roll(m,(9,7),(0,1))&~m;bg2=bg.copy();bg2[sh]=(bg2[sh]*.55).astype(np.uint8);k=np.array([q for q in S_ if 20<q[0]<280 and 40<q[1]<440])
    # knots of the net: where three holes meet
    j=(d[2]-d[0]);z=[];jj=j.copy()
    for _ in range(26):
        y,x=np.unravel_index(np.argmin(jj),jj.shape);z.append((x,y));jj[max(0,y-34):y+34,max(0,x-34):x+34]=99
    return im,m,ed,bg,bg2,k,[q for q in z if 24<q[0]<276 and 50<q[1]<430]
NET,NM,NE,NBG,NBG2,HOLE,KNOT=_net();_r=np.random.default_rng(4)
FC=[(int(_r.integers(0,len(HOLE))),_r.uniform(),_r.uniform(-13,13),_r.uniform(-13,13),int(_r.integers(0,4)),_r.uniform(0,180)) for _ in range(46)]
KN=sorted(KNOT,key=lambda p:(p[0]-150)**2+(p[1]-225)**2)
KS_=[]
for _p in KN:
    if all(math.hypot(_p[0]-a,_p[1]-b)>56 for a,b in KS_):KS_.append(_p)
def _grip(a):
    """a resident cell of the net: body behind, two arms that close over a germ lying at angle a"""
    a=math.radians(a+90);n=np.array([cos(a),sin(a)]);u=np.array([-sin(a),cos(a)]);c_=np.array([60.,60.]);b=c_+n*19;o=[];pa='3a0a28 6e1c46 a43c62 d0647c ec94a0 facac8 fff0ea'
    f=lambda s:[tuple(b+u*s*20-n*8),tuple(c_+u*s*15-n*10),tuple(c_+u*s*6-n*9)]
    for w in(0,1):
        z=np.full((120,120,3),7,np.uint8);wcell(z,b[0],b[1],13,1.,[f(1),f(-1)] ,pa,'3a1470 5e289c 8644c0 b070dc');m=np.any(z!=7,-1)
        if w:yy,xx=np.mgrid[:120,:120];h=(xx-60)*n[0]+(yy-60)*n[1];k=np.abs((xx-60)*u[0]+(yy-60)*u[1]);m&=(h<5)
        z[~m]=0;o.append((z,m))
    return (0,0),o
GRIP=[_grip(i*45) for i in range(8)]
def sieve(t,net=1.,catch=None,slip=0,zoomy=1.,coat=1.):
    """net 1 there, 0 only its dotted ghost. catch: seconds since germs began to land. slip: how many germs race straight through"""
    im=(NBG2 if net>.5 else NBG).copy();fr=[]
    def pos(h,u,dx,dy):f=abs(u-.5)*2;cx,cy=HOLE[h];s=1 if u<.5 else -1;return cx+dx*(1+f)+(cx-150)*(.34*f if s>0 else -.16*f),cy+dy*(1+f)+(cy-230)*(.34*f if s>0 else -.16*f)
    L=[(0,)+c for c in FC]+[(1,i%len(HOLE),(i*.618)%1,((i*37)%17)-8,((i*53)%17)-8,0,i*40) for i in range(slip)]
    for g,h,ph,dx,dy,tl,ro in L:
        u=(t*.62+ph)%1;x,y=pos(h,u,dx,dy);R=lp(21,10,min(1,u*2)) if u<.5 else lp(10,5,(u-.5)*2)
        if u>.5:
            q=gm(max(4,R*.62),ro+t*60,coat) if g else red(R,tl,ro);paste(im,q,x,y,1 if u<.88 else 1-(u-.88)/.12,0,(.62,.55,.66) if not g else (.8,.8,.85))
        else:fr.append((u,g,x,y,R,tl,ro))
    if net>.5:im[NM]=NET[NM]
    else:
        k=NE&((X+Y+int(t*14)).astype(int)%9<5);im[k]=(255,150,196);k=NM&(BB<.10);im[k]=(120,50,92)
    if catch is not None:
        for i,(x,y) in enumerate(KS_):
            q=catch-.16*i-.05
            if q<0:continue
            f=min(1,q/.34);R=lp(24,11,ss(f,0,1));q0=q;X0=x+(x-150)*.5*(1-f);Y0=y+(y-230)*.5*(1-f);j=2.2*math.exp(-max(0,q-.34)*3)*sin(q*46)+.8*sin(t*5+i);A,(b0,f0)=GRIP[i%8];
            paste(im,b0,x+A[0],y+A[1],1,3);paste(im,gm(R,i*45+30*(1-f),coat),X0+j,Y0,1,3)
            if f>=.8:paste(im,f0,x+A[0],y+A[1])
            if f>=1:
                if 0<=q-.34<.25:cv2.circle(im,(int(x),int(y)),int(14+60*(q-.34)),(255,240,170),1)
    for u,g,x,y,R,tl,ro in sorted(fr,key=lambda a:-a[0]):paste(im,gm(max(4,R*.62),ro+t*60,coat) if g else red(R,tl,ro),x,y,min(1,u/.10),3)
    return im
# ------------------------------------------------ his blood tonight: a wide vessel of straw-gold plasma
def _ves():
    c=262+9*np.sin(X/62.);d=np.abs(Y-c)/196.;v=.20+.50*np.sqrt(np.clip(1-d**2,0,1))+.06*nz(18,3,3.)+.14*np.exp(-((X-80)/110)**2-((Y-170)/90)**2);im=rp(v,'2a0e08 4e200c 7a3c14 a65e1e cc8630 e6b04e f4d27c');k=d>1;im[k]=rp(.36+.16*np.sin(d*46+2*nz(20,5,3.))+.06*nz(2,6),'240a26 40123a 6a2048 963654 c0586a e08a88')[k]
    for s in(-1,1):
        for i in range(-1,6):
            x=i*64+(26 if s>0 else 4);p=(int(x),int(262+9*sin(x/62.)+s*201));cv2.ellipse(im,p,(34,11),0,0,360,INK,-1);cv2.ellipse(im,p,(32,9),0,0,360,(196,84,120),-1);cv2.ellipse(im,(p[0]-3,p[1]-3),(25,4),0,0,360,(244,150,164),-1);cv2.ellipse(im,p,(10,5),0,0,360,(66,32,116),-1);cv2.ellipse(im,(p[0]-2,p[1]-2),(5,2),0,0,360,(150,104,206),-1)
    return im
VES=_ves();VR=[(_r.uniform(0,380),_r.uniform(86,436),_r.uniform(.7,1.3),int(_r.integers(0,4)),_r.uniform(0,180)) for _ in range(30)]
def stream(t,v=46,n=30):
    im=VES.copy()
    for i,(x,y,s,tl,a) in enumerate(VR[:n]):paste(im,red(15*s,tl,a+20*sin(t+i)),(x+t*v*s)%390-45,y+5*sin(t*1.5+i),1,3)
    return im
SPO=None
def double(im,t,T,x0=150,y0=250,R0=27):
    """one germ that splits at each time in T; every split pulls apart along another direction"""
    s=[ss(t,a,a+.30) for a in T];O=((50,0),(0,60),(25,5),(-5,29));R=R0*(1-.10*s[0]-.14*s[1]-.16*s[2]-.16*s[3]);n=sum(1 for q in s if q>0)
    for i in range(2**n):
        x,y=x0,y0
        for j in range(n):b=1 if (i>>j)&1 else -1;x+=b*O[j][0]*s[j];y+=b*O[j][1]*s[j]
        a=20+(i*67*s[1])%180+8*sin(t*2.3+i);w=max([sin(pi*q) for q in s]+[0]);paste(im,gm(R*(1+.10*w),a),x+3*sin(t*1.9+i),y+3*cos(t*1.6+i*2),1,5)
    for a in T[:1]:
        q=t-a
        if 0<=q<.22:cv2.circle(im,(int(x0),int(y0)),int(26+200*q),(255,250,210),2)
# ------------------------------------------------ him, close up
exec(open('/home/claude/px/vid/repairclock/scen.py').read().split("# ------------------------------------------------ him\n")[1].split("def blink")[0].replace("def him(","tint=lambda im,a:np.clip(im*np.array(a),0,255).astype(np.uint8)\ndef him("))
def sweat(v,p,t,n,al=1.):
    r=np.random.default_rng(3)
    for i in range(n):
        x,y=r.uniform(-62,62),r.uniform(-104,-52) if i%3 else r.uniform(-10,40);y+=(t*14*(i%3==0)+i*7)%26
        if i%3==0:x=(66 if x>0 else -66)
        a,b=p(150+x,y);cv2.circle(v,(a,b),3,(60,60,90),-1);cv2.circle(v,(a,b),2,(196,226,246),-1);v[b-1:b+1,a-1:a+1]=255
def blur(a,box,mul,q=14.):
    x0,y0,x1,y1=box;b=cv2.resize(cv2.resize(a[y0:y1,x0:x1],(24,42),interpolation=cv2.INTER_AREA),(W,H),interpolation=cv2.INTER_LINEAR).astype(float)*np.array(mul);return u8(np.floor(b/q+BB[...,None]*.9)*q)
def dash(im,m,t,col=PNK,w=2,fill=.0):
    """dotted outline of a missing thing, dots crawl round it"""
    e=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))-cv2.erode(m.astype(np.uint8),np.ones((3,3) if w<3 else (5,5)));ys,xs=np.nonzero(e)
    if len(ys)==0:return
    a=np.arctan2(ys-ys.mean(),xs-xs.mean());k=((a*7/pi+t*1.6)%1)<.62
    if fill:q=m&(bt(*m.shape)<fill);im[q]=u8(im[q]*.35+np.array(col)*.55)
    im[ys[k],xs[k]]=col
# ------------------------------------------------ score, clock, thermometer
def hud(v,t,n,lab,q=1.,ang=0.):
    y=int(lp(-60,26,q))
    if y<-40:return
    v[y+3:y+37,13:263]=(6,3,12);v[y-2:y+34,8:262]=INK;v[y:y+32,10:260]=(30,18,44);v[y:y+2,10:260]=(96,214,204);c=(27,y+17);cv2.circle(v,c,12,(240,234,220),-1);cv2.circle(v,c,12,(150,130,170),1)
    for L,a,w in((9,ang*12,1),(6,ang,2)):cv2.line(v,c,(int(c[0]+L*sin(a)),int(c[1]-L*cos(a))),(40,24,60),w)
    txt(v,(44,y+17),lab,VT(32),(255,232,170),'lm');b=n>4;x0=140 if len(lab)<8 else 146;paste(v,gm(5,20),x0+12,y+17)
    for i in range(26):x=x0+27+i*3;v[y+9:y+25,x:x+2]=((255,84,96) if n>8 else (255,190,70) if n>1 else (96,214,204)) if i<n else (62,44,82)
def thermo(v,x,y,k,L=150):
    cv2.line(v,(x,y),(x,y-L),INK,26);cv2.circle(v,(x,y+8),22,INK,-1);cv2.line(v,(x,y),(x,y-L),(214,230,240),21);cv2.circle(v,(x,y+8),19,(214,230,240),-1);cv2.line(v,(x,y),(x,y-L),(150,176,196),11);cv2.line(v,(x-7,y-4),(x-7,y-L),(255,255,255),2);c=(236,44,48);cv2.circle(v,(x,y+8),14,(150,14,30),-1);cv2.circle(v,(x-1,y+7),12,c,-1);cv2.circle(v,(x-5,y+3),4,(255,170,160),-1);cv2.line(v,(x,y),(x,int(y-L*k)),c,7);cv2.line(v,(x-2,y),(x-2,int(y-L*k)),(255,140,130),1)
    for i in range(1,9):cv2.line(v,(x+6,y-int(i*L/9.)),(x+11 if i%2 else x+14,y-int(i*L/9.)),(40,40,64),1)
# ------------------------------------------------ hospital entrance by night (from quietstones)
_q=open('/home/claude/px/vid/quietstones/scen.py').read();_q=_q[_q.index('def entrance():'):_q.index('def flag(')].replace("'HOSPITAL',VT(48)","'EMERGENCY',VT(48)").replace('fill=(24,116,122)','fill=(186,30,46)').replace('fill=(120,220,210)','fill=(255,150,140)').replace("'10081e 221036 3c1c50 643064 a04a68 d87860'","'060a20 0c1636 162850 24406c 385c86 5480a0'").replace('fill=(226,214,196)','fill=(150,164,190)').replace('fill=(250,244,230)','fill=(206,216,232)').replace('(255,236,180)','(236,250,240)')
n20,n6,n2,n1=nz(20,3),nz(6,4),nz(2,5),nz(1.4,6);exec(_q)
def _inside():
    a,b,x,y=256,401,80,221;Z=ENT;Z[a:352,x:x+141]=rp(.75-.2*(Y[a:352,x:x+141]-256)/96.,'5a9c98 82bcb2 a8d6c8 ccebe0 ecfaf4');Z[352:b,x:x+141]=rp(.5+.4*(Y[352:b,x:x+141]-352)/50.,'6a7c94 8c9eb2 b0bfce d4dee6');f=lambda p,q,c:(cv2.rectangle(Z,(p[0]-1,p[1]-1),(q[0]+1,q[1]+1),INK,-1),cv2.rectangle(Z,p,q,c,-1))
    f((104,322),(196,336),(240,246,250));f((104,336),(196,341),(60,110,150));f((104,314),(126,322),(200,226,240));f((112,342),(115,372),(150,166,184));f((184,342),(187,372),(150,166,184));f((204,272),(206,372),(170,184,200));f((199,268),(214,292),(176,220,244));cv2.line(Z,(206,292),(186,322),(230,250,255),1)
    for i,c in enumerate(((60,110,190),(150,90,180))):f((136+i*14,300),(142+i*14,321),(150,30,44));f((136+i*14,296),(142+i*14,302),c)
_inside()
