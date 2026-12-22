"""the arm, the rash, the glass, the gloved hand"""
import sys;sys.path[:0]=["/home/claude/px","/home/claude/px/vid/glassrash"]
from kit import *
A_='/home/claude/px/vid/glassrash/a/'
LD=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
DM=np.tile(B8+.5,(66,38))[:H,:W]
AR=LD('arm');SY=78
_r=lambda a:np.roll(a,SY,0)
AM=_r(AR['m']);AM[:SY]=False;AI=_r(AR['im']);AV=_r(AR['v'])
N1=noise(H,W,1.2,3);N2=noise(H,W,3.2,4);N3=noise(H,W,9,5);N4=noise(H,W,24,6)
def shift(m,dx,dy):return cv2.warpAffine(m.astype(np.uint8),np.float32([[1,0,dx],[0,1,dy]]),(W,H),flags=0)>0
def blanket(pal,seed=0):
    r=np.random.default_rng(seed);v=np.full((H,W),.36)
    for i in range(9):
        x0,sl,am,wd=r.uniform(-60,330),r.uniform(-.7,.7),r.uniform(.12,.30),r.uniform(9,24);q=(X_-x0-sl*(Y_-260)-14*np.sin(Y_/r.uniform(38,80)+i))/wd;v+=am*np.exp(-q*q)-am*.95*np.exp(-(q-1.5)**2)
    kn=.045*np.sin(X_*1.05+Y_*.5)*np.sin(Y_*1.05-X_*.4);v+=kn+.02*N1+.14*np.exp(-((X_-60)**2+(Y_-60)**2)/2/150**2)
    im=ramp(np.clip(v,0,.99),hx(pal),.8);s=shift(AM,8,16)&~AM;im[s]=(im[s]*.36).astype(np.uint8);s=shift(AM,3,24)&~AM&(DM<.5);im[s]=(im[s]*.6).astype(np.uint8);return im
NIGHT=blanket('080a20 0f1434 182050 24306e 34468e 4c62ae 6e86cc 9cb0e4',2)
PLUM=blanket('0c1c18 12302a 1a463c 26604e 387e64 549c7c 7cbc9a b0dcbe',5)
def purp(im,m,v,k=0.):
    """bleeding into skin: dark purple red, shaded like the skin under it"""
    im[m]=ramp(np.clip(v*.80+.02+k,0,.99),hx('16040e 300a1c 4e1028 6e1634 8a1e3e a42c48 bc4456 d0646c e08c88'),.75)[m]
# ---- purpura: fixed list of spots in order of appearance
def _spots(mask,n,seed,first,rmax=8.5):
    r=np.random.default_rng(seed);o=[(x,y,s) for x,y,s in first];dt=cv2.distanceTransform(mask.astype(np.uint8),cv2.DIST_L2,5);tr=0
    while len(o)<n and tr<20000:
        tr+=1;x,y=r.uniform(4,W-4),r.uniform(4,H-4);s=float(np.clip(r.gamma(1.3,1.25)+.9,1.1,rmax))
        if dt[int(y),int(x)]<s+3:continue
        if all(math.hypot(x-a,y-b)>s+c+1.6 for a,b,c in o):o.append((x,y,s))
    return o
def spotmask(sp,n):
    """n may be fractional: spots grow in one after another. returns mask, core"""
    m=np.zeros((H,W),bool);c=np.zeros((H,W),bool)
    for i,(x,y,s) in enumerate(sp):
        g=cl(n-i)
        if g<=0:break
        s=s*(.45+.55*g);R=int(s*1.5+3);x0,x1,y0,y1=max(0,int(x)-R),min(W,int(x)+R+1),max(0,int(y)-R),min(H,int(y)+R+1);xx,yy=X_[y0:y1,x0:x1]-x,Y_[y0:y1,x0:x1]-y;th=np.arctan2(yy,xx);d=np.hypot(xx,yy*1.12)/(s*(1+(.13*np.sin(th*3+i)+.09*np.sin(th*5+i*2.3)+.05*np.sin(th*2+i))*(s>2.6)));m[y0:y1,x0:x1]|=d<1;c[y0:y1,x0:x1]|=d<.55
    return m,c
SP=_spots(AM&(X_>8),104,11,[(150,292,7.6),(118,318,5.4),(182,300,4.6),(140,268,3.4),(168,322,3.),(128,290,2.2),(163,276,2.),(150,318,2.4),(186,274,3.2),(110,296,3.4)])
_cache={}
def armB(n=104.,k=0.):
    key=('B',round(n*2)/2,round(k,1))
    if key not in _cache:
        im=NIGHT.copy();im[AM]=AI[AM];m,c=spotmask(SP,key[1]);m&=AM;c&=AM
        h=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;h&=AM&~m&(DM<.5);im[h]=(im[h]*.62+np.array([150,40,60])*.38).astype(np.uint8);purp(im,m,AV);purp(im,c,AV,-.10)
        if len(_cache)>40:_cache.pop(next(iter(_cache)))
        _cache[key]=im
    return _cache[key].copy()
_bl=N3*.8+.45*N2+.12*N1;_bl=_bl-_bl[AM].mean()
def pink(im,a=1.,where=None):
    """wide-vessel rash: soft pink-red blotches, fades with a"""
    th=.42;k=AM&(_bl>th);e=AM&(_bl>th-.42)&~k
    if where is not None:k&=where;e&=where
    v=ramp(np.clip(AV*.92+.03,0,.99),hx('4a0c12 7a1a1e a82e2e cc4640 e6665a f48a78 fcae98 ffd0bc'),.75);q=k&(DM<a*1.05);im[q]=v[q];q=e&(DM<a*.42);im[q]=v[q]
AIM=AI[:, ::-1]
def armA(a=1.):
    key=('A',round(a*12)/12)
    if key not in _cache:im=PLUM.copy();im[AM]=AI[AM];pink(im,key[1]);_cache[key]=im
    return _cache[key].copy()
def armC():
    if 'C' not in _cache:im=NIGHT.copy();im[AM]=AI[AM];_cache['C']=im
    return _cache['C'].copy()
# ---- the glass (a clear tumbler lying on its side, mouth up under the hand)
GX,GY,GR,GL,GA=150.,262.,56.,176.,math.radians(9)      # centre, half width, half length, tilt
GLOVE=hx('04222e 083a4a 0e566a 16768a 2298a6 44bcbe 7cdcd4 b8f2e8 ecfffa')
COAT=hx('3a4254 5a6478 7c889c 9ca8b8 bcc6d0 d8dee4 eef0f2 ffffff')
def _glove():
    d=LD('grip');im=d['im'].copy();m=d['m'];h,w=m.shape;x=np.mgrid[0:h,0:w][1];wr=d['wr'][0];b=np.tile(B8,(38,38))[:h,:w];v=d['v'];L=(d['im'].astype(float)@np.array([.3,.59,.11]))/255
    g=m&(x<wr+26);vv=np.clip(v*.84-.04,0,.99);im[g]=GLOVE[np.clip(np.floor(vv*9+b*.7),0,8).astype(int)][g];ed=(L<.16)&g;im[ed]=(2,20,28)
    for k,c in((26,1),(22,6),(25,3)):q=m&(np.abs(x-wr-k)<.8);im[q]=GLOVE[c]
    # white coat sleeve, a little wider than the arm
    s=np.zeros_like(m);ys,xs=np.nonzero(m)
    out=im.copy();mm=m&(x<wr+44)
    for X in range(int(wr+40),w):
        c=np.nonzero(m[:,X])[0];y0,y1=c.min()-9-int(2*math.sin(X/7)),c.max()+10+int(2*math.sin(X/9+1));yy=np.arange(y0,y1);u=(yy-y0)/(y1-y0);f=.80-.62*u**1.4+.13*np.sin(X/5.5+u*5+1.2*math.sin(X/13))-.10*np.exp(-(u/.07)**2)*0+.18*np.exp(-((u-.18)/.12)**2);out[y0:y1,X]=COAT[np.clip(np.floor(np.clip(f,0,.99)*8+b[y0:y1,X]*.7),0,7).astype(int)];mm[y0:y1,X]=True;out[[y0,y1-1],X]=(26,28,44)
        if X<wr+42:out[y0:y1,X]=(26,28,44)
        elif X<wr+44:out[y0:y1,X]=(250,250,250)
        elif abs(X-wr-52)<1:out[y0+1:y1-1,X]=(130,142,160)
    return out,mm,d['tips'],d['wr']
GH,GHM,GT,GW=_glove()
def _gmap(x,y,s):
    c,sn=math.cos(GA),math.sin(GA);dx,dy=X_-x,Y_-y;U=(dx*c+dy*sn)/(GR*s);V=(-dx*sn+dy*c)/(GL*s);return U,V
def glass(im,x,y,press=1.,lift=0.,blanch=None,sk=None,bare=False):
    """draws glass over im. lift 0 touching .. 1 high. blanch(img,mask,amount) is called on the skin under the contact"""
    s=1+.16*lift;U,V=_gmap(x,y,s);R=np.interp(V,[-1,1],[1.04,.94]);u=U/R
    # rounded base
    bx=1-.05*np.clip(np.abs(u),0,1)**2.4;inside=(np.abs(u)<1)&(V>-1)&(V<bx+0)
    sh=shift(inside,int(8+44*lift),int(10+52*lift))&~inside;d_=DM<(.75-.35*lift);im[sh&d_]=(im[sh&d_]*.42).astype(np.uint8)
    if press>0 and blanch is not None:
        q=np.sqrt((u/.62)**4+((V-.0)/.99)**8);k=inside&(q<1)&AM&(DM<press*(1.25-.9*np.clip((q-.55)/.45,0,1)));blanch(im,k,press)
    # refraction: middle is a mild lens, edges squeeze
    au=np.abs(u);f=np.where(au<.80,.93+.04*au,np.clip(.93-(au-.80)*2.6,.35,1));c,sn=math.cos(GA),math.sin(GA);du=(U*f-U)*GR*s;mx=(X_+du*c).astype(np.float32);my=(Y_+du*sn).astype(np.float32);J=cv2.remap(im,mx,my,0,borderMode=cv2.BORDER_REPLICATE);K=J[inside].astype(float);K=K*.90+np.array([18,30,34]);im[inside]=np.clip(K,0,255)
    def mixc(k,c,a):k=k&inside;im[k]=np.clip(im[k]*(1-a)+np.array(c)*a,0,255).astype(np.uint8)
    mixc((au>.86),(10,40,58),.42);mixc((au>.955),(8,22,36),.75);mixc((au>.84)&(au<.875),(216,244,250),.55)
    # light bands from the upper left
    w=.012*np.sin(V*9);mixc((u>-.80+w)&(u<-.60+w)&(V>-.90)&(V<.84)&(DM<.62),(255,255,255),.80);mixc((u>-.755+w)&(u<-.70+w)&(V>-.88)&(V<.80),(255,255,255),.92);mixc((u>-.53)&(u<-.49)&(V>-.7)&(V<.55),(236,250,255),.55);mixc((u>.66)&(u<.74)&(V>-.8)&(V<.80)&(DM<.5),(214,246,255),.6)
    # thick base
    b=V>.875-.03*np.clip(au,0,1)**2;mixc(b,(20,70,92),.45);bv=(V-.88)/.10;mixc(b&(np.sin(u*9+bv*3)>.55),(206,244,250),.55);mixc(np.abs(V-(.875-.03*np.clip(au,0,1)**2))<.008,(240,252,255),.85);mixc(V>bx-.014,(8,24,40),.8);mixc((V>bx-.034)&(V<bx-.016)&(u<.3),(255,255,255),.8)
    # rim ellipse at the mouth
    ev=(V+1)/.075;el=np.sqrt(np.clip(au,0,1)**2+((V+.955)/.052)**2);mixc(np.abs(el-.93)<.09,(228,248,252),.75);mixc((np.abs(el-1.03)<.05),(10,34,50),.6)
    o=cv2.dilate(inside.astype(np.uint8),np.ones((3,3)))>0;im[o&~inside]=(8,14,28)
    if press>.6:                       # wet looking contact patch
        q=np.sqrt((u/.60)**4+(V/.99)**8);k=AM&inside&(np.abs(q-1)<.035)&(au<.62)&(DM<.6);mixc(k,(255,250,246),.6)
    return U,V
def glove(im,x,y,lift=0.):
    """hand holding the glass near its mouth"""
    s=1+.16*lift;sc=1.24*s;h,w=GHM.shape;c,sn=math.cos(GA),math.sin(GA);vx,vy=-(-.60*GL*s)*sn*1,(-.60*GL*s)*c;tx,ty=x+vx-GR*s*1.10,y+vy;px=GT[3][0]-6-w/2;py=GT[3][1]-h/2+0
    X=tx-px*sc;Y=ty-py*sc;sx,sy=int(6+40*lift),int(9+48*lift);A=cv2.getRotationMatrix2D((w/2,h/2),-4,sc);A[0,2]+=X-w/2;A[1,2]+=Y-h/2;B=A.copy();B[0,2]+=sx;B[1,2]+=sy;m=cv2.warpAffine(GHM.astype(np.uint8),B,(W,H),flags=0)>0;k=m&(DM<.7);im[k]=(im[k]*.45).astype(np.uint8);put(im,GH,GHM,X,Y,sc,-4)
def pale(im,k,a):im[k]=ramp(np.clip(AV*.84+.09,0,.99),hx('6a3a30 94604c ba8868 d6aa88 eac8a6 f4dcc0 fbead4 fff6e6'),.7)[k]
def blB(n):
    """pressing on bleeding: skin pales, spots stay"""
    m,c=spotmask(SP,n)
    def f(im,k,a):pale(im,k&~m,a);q=k&m;purp(im,q,AV,.02);purp(im,k&c,AV,-.10)
    return f
def press(im,x,y,p,lift,bl):glass(im,x,y,p,lift,bl);glove(im,x,y,lift);return im
if __name__=='__main__':
    o=[]
    for im,b,p,l,dx in((armB(),blB(104),1,0,0),(armA(),pale,1,0,0),(armB(3),blB(3),0,.8,20),(armC(),pale,1,0,0)):
        im=press(im,GX+dx,GY-dx,p,l,b);o.append(view(im,150,262,1.12)[0])
    cv2.imwrite('/tmp/gr/arm.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.7,fy=1.7,interpolation=0))
