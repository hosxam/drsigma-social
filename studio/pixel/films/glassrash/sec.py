"""skin cut open: glass on top, vessels in the dermis. kind A blood inside, kind B blood outside"""
from arm import *
SF=170.                                    # skin surface when not pressed
def main_y(x):return 318+9*np.sin(np.asarray(x)/31.+.6)+4*np.sin(np.asarray(x)/13.)
LOOPS=[(28,14),(84,-10),(142,12),(204,-12),(262,10)]
XS=np.arange(-30,331,6.)
MAINP=np.stack([XS,main_y(XS)],1)
def loop_pts(x,b):
    y=float(main_y(x-10));y2=float(main_y(x+10));return bez([(x-14,y),(x-17+b*.3,y-30),(x-15+b,SF+66),(x+b*.8,SF+22),(x+15+b*.8,SF+66),(x+16+b*.2,y2-32),(x+14,y2)],40)
LP=[loop_pts(*q) for q in LOOPS]
FLT=26.                                    # how far the glass sinks in
def under(x):return np.clip((108-np.abs(np.asarray(x,float)-150))/26,0,1)
def sink(x,y,p):
    """downward shift of tissue that rests at y"""
    u=under(x);u=u*u*(3-2*u);bul=.16*np.exp(-((np.abs(np.asarray(x,float)-150)-128)/18)**2);return p*((FLT+SF-surf(x))*u-FLT*bul)*np.clip((470-np.asarray(y,float))/300,0,1)
def surf(x):return SF+3.2*np.sin(np.asarray(x)/17.)+2.2*np.sin(np.asarray(x)/7.3+1)
def _src():
    im=np.zeros((H,W,3),np.uint8);d=Y_-surf(X_);pap=26+9*np.sin(X_/9.2)+4*np.sin(X_/4.1+2)          # epidermis thickness with pegs
    der=.42+.11*N3*.8+.05*N2;f=np.zeros((H,W));im[:]=ramp(np.clip(der-.0007*(Y_-SF),0,.99),hx('4a1c30 6c2c40 8e4450 ae6262 c88278 dea496 f0c6b4'),.9)
    r=np.random.default_rng(8)
    for i in range(210):                   # collagen bundles
        x0,y0=r.uniform(-50,W),r.uniform(SF+24,H-70);L=r.uniform(40,100);a=r.uniform(-.28,.28);q=[np.round(bez([(x0,y0),(x0+L*.3,y0+L*a+r.uniform(-9,9)),(x0+L*.7,y0+L*a+r.uniform(-9,9)),(x0+L,y0+L*a*1.2)],10)).astype(np.int32)];cv2.polylines(im,q,False,(92,38,54),3);cv2.polylines(im,q,False,[(222,150,136),(238,176,158),(204,124,120)][i%3],1 if i%4 else 2)
    for i in range(16):x,y=r.uniform(8,292),r.uniform(SF+58,H-90);M.blob(im,x,y,8,2.8,hx('3c1640 5c2a5c 84447c ac6a9c d09cc0'),(40,12,34),rot=r.uniform(-.5,.5))
    ft,_,_=cells(H,W,30,25,hx('7a4a16 a8721f cf9c3a e8c060 f6dc92 fff2c8'),(96,50,14),15,nuc=None);fb=446+8*np.sin(X_/26.)+4*np.sin(X_/9.);k=Y_>fb;im[k]=ft[k];k=np.abs(Y_-fb)<1.4;im[k]=(110,46,40)
    e=(d<pap)&(d>=0);w=d/pap;ce,_,_=cells(H,W,9,8,hx('9c4a44 c06c58 dc9072 f0b490 fcd4b2'),(150,70,60),6);im[e]=ce[e];k=e&(w>.80);im[k]=ramp(np.clip(.45+.16*np.sin(X_*1.3)+.1*N1,0,.99),hx('5a2434 843a48 ac5a5c d08478'),.6)[k];k=np.abs(d-pap)<1.2;im[k]=(70,18,34)
    k=(d>=0)&(d<9);im[k]=ramp(np.clip(.62+.22*np.sin(d*2.2+N2)+.05*N1,0,.99),hx('c08a64 dcae84 f2d0a6 fce8c8 fff6e0'),.7)[k];k=np.abs(d)<1.;im[k]=(74,30,28)
    return im,d>=0
SRC,SKM=_src();BGS=bgd('070a18 0d1228 141c3c 1e2a54 2c3c70',4,(110,60,120))
def _dist(P):
    d,_=polyd(X_,Y_,P);return d.astype(np.float32)
DMN=_dist(MAINP);DLP=np.min([_dist(q) for q in LP],0)
WALLP=hx('4a0a1c 7c1a2c b03840 dc6660 f49a88 ffd0bc');LUMP=hx('24040c 3a0814 540e1c 701826')
def _bake(kind,p):
    im=SRC.copy();rm,rl=(18.,8.) if kind=='A' else (12.,5.4);u=under(X_)*np.clip((470-Y_)/60,0,1);sq=1-.90*p*u;rm=rm*sq;rl=rl*sq
    d=np.minimum(DMN-rm,DLP-rl)
    if kind=='A':                          # redness glows through the skin over full vessels
        g=np.exp(-np.maximum(d,0)/22)*(1-.9*p*u);k=(DM<g*.85)&SKM&(d>3);im[k]=np.clip(im[k]*.66+np.array([214,44,52])*.36,0,255).astype(np.uint8)
        ep=(Y_-surf(X_)<30)&SKM&(DM<.80*(1-p*u)*(.55+.45*np.sin(X_/19.)));im[ep]=np.clip(im[ep]*.62+np.array([232,60,62])*.40,0,255).astype(np.uint8)
    else:
        g=np.exp(-((X_-150)/118)**2*1.0)*np.exp(-((Y_-252)/62)**2)*(1+.35*N3);k=(DM<g*.62)&SKM&(Y_-surf(X_)>14);im[k]=np.clip(im[k]*.52+np.array([96,10,44])*.50,0,255).astype(np.uint8)
    if p>.2:                               # squeezed skin looks pale
        k=(DM<.55*p*u*np.clip(1-(Y_-SF)/170,0,1))&SKM&(d>3);im[k]=np.clip(im[k]*.62+np.array([255,232,206])*.38,0,255).astype(np.uint8)
    k=(d<4.2)&(d>=0);gy,gx=np.gradient(d);L=-(gx*-.6+gy*-.75);im[k]=ramp(np.clip(.55+.32*L+.06*N1,0,.99),WALLP,.7)[k];im[(d<5.4)&(d>=4.2)]=(44,6,20);im[(d<.0)&(d>-1.2)]=(44,6,20);k=d<=-1.2;im[k]=ramp(np.clip(.45+.12*N2,0,.99),LUMP,.8)[k]
    # tissue sinks under the glass (inverse map)
    sy=Y_.copy()
    for _ in range(4):sy=Y_-sink(X_,sy,p)
    o=cv2.remap(im,X_.astype(np.float32),sy.astype(np.float32),0,borderMode=cv2.BORDER_REPLICATE);m=cv2.remap(SKM.astype(np.uint8),X_.astype(np.float32),sy.astype(np.float32),0,borderMode=cv2.BORDER_REPLICATE)>0;z=BGS.copy();z[m]=o[m];return z
def frames():
    f=A_+'sec.pkl'
    if os.path.exists(f) and '-b' not in sys.argv:return pickle.load(open(f,'rb'))
    d={k:[_bake(k,i/10) for i in range(11)] for k in'AB'};pickle.dump(d,open(f,'wb'));return d
FR=frames()
# ---- blood
def _path(i,side):
    """from the top of a loop, down, then along the big vessel to the edge"""
    q=LP[i];a=q[:20][::-1] if side<0 else q[20:];x0=a[-1][0];xs=np.arange(x0,-40,-5.) if side<0 else np.arange(x0,341,5.);return np.concatenate([a,np.stack([xs,main_y(xs)],1)])
PTH={(i,s):_path(i,s) for i in range(5) for s in(-1,1)}
_g=np.random.default_rng(21);CA=[]
for i in range(5):
    for s in(-1,1):
        for j in range(7):CA.append(((i,s),1+j*2.8+_g.uniform(0,2),_g.uniform(-2.5,2.5),int(_g.integers(8)),_g.uniform(0,9)))
CM=[(_g.uniform(0,340),_g.uniform(-13,13),int(_g.integers(8)),_g.uniform(0,9)) for i in range(92)]
_o=[]
while len(_o)<118:                         # cells lying loose in the skin, in clumps
    c=[(96,250),(150,236),(206,256),(128,284),(180,290),(150,262)][int(_g.integers(6))];x,y=c[0]+_g.normal(0,19),c[1]+_g.normal(0,14)
    if surf(x)+36<y<300 and all(math.hypot(x-a,y-b)>7.2 for a,b,_ in _o):_o.append((x,y,int(_g.integers(8))))
LO=sorted(_o,key=lambda q:q[1])
def _tint(a):
    a=a.copy();g=(a[...,:3].astype(float)@np.array([.3,.59,.11]))[...,None]/255;a[...,:3]=np.clip(a[...,:3]*np.array([.70,.42,.62])+np.array([14,0,20]),0,255).astype(np.uint8);return a
RS=RB[0];_z=lambda a,s:cv2.resize(a,None,fx=s,fy=s,interpolation=0);RSs=[_z(a,.72) for a in RS];RD=[_tint(_z(a,.80)) for a in RS]
def section(t,kind,p,gl=None):
    """p 0..1 pressed. gl: height of the glass above the skin (0 touching)"""
    p=cl(p);im=FR[kind][int(round(p*10))].copy()
    n=CM if kind=='A' else CM[:34]
    for x,o,k,ph in n:
        X=(x+t*17*(1-.0*p))%340-20;q=(X-150);
        if p>0:q=math.copysign(lp(abs(q),118+abs(q)*.35,p),q) if abs(q)<150 else q
        X=150+q;hw=(1-.86*p*float(under(X)));y=float(main_y(X))+o*(1. if kind=='A' else .55)*hw
        if p>.35 and under(X)>.35:continue
        M.spr(im,RS[int(k+t*1.4)%8],X,y+float(sink(X,y,p)))
    for (key,d,o,k,ph) in CA if kind=='A' else CA[::2]:
        P=PTH[key];i=cl(d+1.6*math.sin(t*2+ph)+p*42,0,len(P)-1.01);a=P[int(i)]*(1-i%1)+P[int(i)+1]*(i%1)
        if p>.5 and under(a[0])>.5:continue
        M.spr(im,RSs[int(k+t)%8],a[0]+o*.4,a[1]+float(sink(a[0],a[1],p)))
    if kind=='B':
        for j,(x,y,k) in enumerate(LO):M.spr(im,RD[k],x+.9*math.sin(t*2.1+j*1.7),y+float(sink(x,y,p))+.9*math.cos(t*1.7+j*2.3))
    if gl is not None:slab(im,gl,p,t)
    return im
def slab(im,h,p,t):
    """thick glass wall coming down flat on the skin"""
    y1=int(SF-5*(1-p)+FLT*p-h+1);y0=y1-62;x0,x1=42,258;a,b=max(0,y0),y1
    if b<=2:return
    s=im[max(0,b):min(H,b+9),x0+4:x1+6];s[DM[:s.shape[0],:s.shape[1]]<.5]=(s[DM[:s.shape[0],:s.shape[1]]<.5]*.6).astype(np.uint8) if h>3 else s[DM[:s.shape[0],:s.shape[1]]<.5]
    yy,xx=np.mgrid[a:b,x0:x1];u=(yy-y0)/62.;w=(xx-x0)/(x1-x0);v=.42-.20*u+.10*np.sin(xx/23.+yy/11.)+.14*(np.abs((xx+yy*.9)%74-20)<6)+.20*(np.abs((xx+yy*.9)%74-33)<2);c=ramp(np.clip(v,0,.99),hx('0a3448 12586e 2488a0 58bccc a4e6ec e6fcff'),.8);z=im[a:b,x0:x1];z[:]=np.clip(z*.18+c*.82,0,255).astype(np.uint8)
    im[b-3:b,x0:x1]=(226,252,255);im[b:b+1,x0:x1]=(8,24,38);im[a:b,x0-1:x0+1]=(8,24,38);im[a:b,x1-1:x1+1]=(8,24,38);im[a:b,x0+2:x0+5]=(236,254,255)
    if y0>0:im[y0-1:y0+1,x0:x1]=(8,24,38);im[y0+1:y0+3,x0:x1]=(200,242,248)
def arrows(im,t,p,out=True):
    if p<.15:return
    for s in(-1,1):
        for j in range(3):
            q=(t*1.5+j/3)%1;x=150+s*(30+q*104);y=float(main_y(x)+sink(x,318,p));z=np.array([(x,y-9),(x+s*12,y),(x,y+9)],np.int32);cv2.fillPoly(im,[z],(255,226,140));cv2.polylines(im,[z],True,(60,14,10),2)
if __name__=='__main__':
    import time;o=[]
    for k,p,g in(('A',0,60),('A',.6,0),('A',1,0),('B',0,40),('B',1,0)):
        q=time.time();im=section(2.3,k,p,g);print(time.time()-q);arrows(im,2.3,p) if k=='A' else 0;o.append(view(im,150,262,1.12)[0])
    cv2.imwrite('/tmp/gr/sec.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
