"""the world in the skin: finger web cut open at night. Big canvas SW x SH.
surface ~ y 170, dead top layer (stratum corneum) to ~300, living cells to ~440, dermis below"""
from kit import *
HERE='/home/claude/px/vid/deadtenants/'
SW,SH=860,700
YY,XX=np.mgrid[0:SH,0:SW].astype(float);BB=np.tile(B8+.5,(SH//8+1,SW//8+1))[:SH,:SW]
x1=np.arange(SW).astype(float)
SURF=172+7*np.sin(x1*.021+.6)+3.5*np.sin(x1*.047)+9*np.exp(-((x1-150)/26)**2)+7*np.exp(-((x1-560)/22)**2)
BASE=304+5*np.sin(x1*.017+1)+2.5*np.sin(x1*.05)
GRAN=BASE+17
DEJ=452+26*np.sin(x1*.058+.4)+5*np.sin(x1*.021)          # wavy floor: papillae push up
TX0,TX1=96,742;RT=33
def ty(x):return 238+7*np.sin(x*.0135+.3)+3*np.sin(x*.041)-np.clip((190-x)/70,0,2.4)**1.5*46     # burrow centre line, climbs to the surface at its mouth
def pl(s):return hx(s)
def build():
    o={}
    # ---- dead top layer: flat plates, stacked like bricks. taller than needed so that it can travel up
    h=SH;c,i,g=cells(h,SW,46,8.2,pl('2c1d2e 47303f 684a52 8c6864 b08a76 cfac8c e6caa4 f4e2c2'),(34,20,34),seed=3,warp=7*np.sin(XX*.021)+4*np.sin(XX*.05+1),jit=.40,lw=.75,tone=.10+.07*noise(h,SW,20,5,2.))
    o['sc']=c
    # ---- living cells: purple rooms, nuclei are windows
    r=np.random.default_rng(6);pal=pl('140c2c 21163f 312256 44306c 5b4184 7756a0 9a78bc c4a6da')
    c,i,g=cells(h,SW,33,25,pal,(12,6,24),seed=9,warp=None,jit=.40,lw=1.1,tone=-.10*np.clip((YY-330)/120,0,1)+.03);o['live']=c
    n=i.max()+1;cx=np.bincount(i.ravel(),XX.ravel(),n)/np.maximum(1,np.bincount(i.ravel(),minlength=n));cy=np.bincount(i.ravel(),YY.ravel(),n)/np.maximum(1,np.bincount(i.ravel(),minlength=n));cnt=np.bincount(i.ravel(),minlength=n)
    N=[(cx[k],cy[k]) for k in range(n) if cnt[k]>380 and 10<cx[k]<SW-10 and GRAN[int(cx[k])]+9<cy[k]<DEJ[int(cx[k])]-22]
    # basal row, tall cells standing on the floor
    x=4.
    B=[]
    while x<SW-4:
        B.append((x,DEJ[int(x)]-11));x+=13.5
    I=Image.fromarray(o['live']);d=ImageDraw.Draw(I);d.fontmode='1';o['basal']=B;o['nuc']=N
    im=np.array(I)
    k=(YY>DEJ[None]-22)&(YY<=DEJ[None]);u=((XX-4)/13.5+.5)%1;v=.52-.5*np.abs(u-.38)+.10*noise(h,SW,2,8);im[k]=ramp(np.clip(v,0,.99),pl('1a0f38 2c1c52 422c6e 5c418a 7c5cac a486cc'),.7)[k];im[k&((u<.09))]=(12,6,24);kk=np.abs(YY-(DEJ[None]-22))<.7;im[kk]=(12,6,24)
    # granular layer
    k=(YY>=BASE[None])&(YY<GRAN[None]);cg,_,_=cells(h,SW,36,8.5,pl('1c1236 2e1e50 45306a 604684 8060a0 a686be'),(14,8,26),seed=12,warp=7*np.sin(XX*.02),lw=.8,tone=.03);im[k]=cg[k];dt=k&(r.random((h,SW))<.10);im[dt]=(26,14,50);dt=k&(r.random((h,SW))<.03);im[dt]=(196,160,214)
    o['live']=im
    # ---- dermis: collagen ropes
    w=9*np.sin(XX*.018+1)+6*np.sin(XX*.043+YY*.02);f=np.sin((YY+w)*.42+3*noise(h,SW,18,3,2.5));f2=np.sin((YY*.8+XX*.35+w)*.33+2*noise(h,SW,14,4,2.));q=noise(h,SW,30,7);v=np.where(q>.0,f,f2)*.20+.42+.08*noise(h,SW,2,2,3.)-.12*np.clip((YY-480)/200,0,1);de=ramp(np.clip(v,0,.99),pl('1a0a20 2e1230 4a1e40 6c2f50 924862 b86a78 da9490'),.8);k=(np.where(q>0,f,f2)<-.93);de[k]=(20,8,24);o['derm']=de
    return o
def glow(im,x,y,r,col,a=1.,k=None):
    x,y=float(x),float(y);x0,x1_,y0,y1=int(max(0,x-r*2)),int(min(im.shape[1],x+r*2)),int(max(0,y-r*2)),int(min(im.shape[0],y+r*2))
    if x1_<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1_];g=np.exp(-((xx-x)**2+(yy-y)**2)/(r*r*.8))*a+(BM_[y0:y1,x0:x1_]-.5)*.10;g=np.floor(np.clip(g,0,1)*7)/7
    if k is not None:g=g*k[y0:y1,x0:x1_]
    s=im[y0:y1,x0:x1_];s[:]=np.clip(s+np.array(col)*g[...,None],0,255).astype(np.uint8)
BM_=np.tile(B8+.5,(100,120))
def rgba(im,m,ol=(14,6,16)):
    h,w=m.shape;a=np.zeros((h+2,w+2,4),np.uint8);k=np.pad(m,1);o=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0
    if ol is not None:a[o]=(*ol,255)
    a[1:-1,1:-1][m]=np.dstack([im,np.full(m.shape,255,np.uint8)])[m];return a
def rsz(a,s,rot=0,flip=False):
    if flip:a=a[:,::-1]
    h,w=a.shape[:2]
    if rot:
        L=int(math.hypot(h,w)*s)+4;A=cv2.getRotationMatrix2D((w/2,h/2),rot,s);A[0,2]+=L/2-w/2;A[1,2]+=L/2-h/2;return cv2.warpAffine(a,A,(L,L),flags=0)
    return cv2.resize(a,(max(1,int(w*s)),max(1,int(h*s))),interpolation=0)
def ballr(r,pal,ol=(16,6,20),ry=None,rot=0.,fn=None,seed=0):
    ry=ry or r;L=int(max(r,ry)*2+7);im=np.zeros((L,L,3),np.uint8);im[:]=(1,2,3);M.blob(im,L/2-.5,L/2-.5,r,ry,hx(pal),ol,seed,fn,rot);k=(im!=(1,2,3)).any(-1);return np.dstack([im,k.astype(np.uint8)*255])
def shade(a,g,t=(0,0,0)):
    b=a.copy();b[...,:3]=np.clip(a[...,:3]*np.array(g)+np.array(t),0,255).astype(np.uint8);return b
K_=pickle.load(open(HERE+'a/skin.pkl','rb')) if os.path.exists(HERE+'a/skin.pkl') else None
if K_ is None:
    K_=build();pickle.dump(K_,open(HERE+'a/skin.pkl','wb'))
MT=pickle.load(open(HERE+'a/mite.pkl','rb'))
NT_=(.96,.90,.92)
def _set(k,s,g=(1,1,1),rot=0):return [rsz(shade(rgba(d['im'],d['m'],(20,8,14)),g),s,rot) for d in MT[k]]
WALK=_set('walk',1.);ROLL=_set('roll',1.);DEADG=[shade(a,(.74,.72,.80)) for a in ROLL]
EGG=[ballr(12.5,'5a4a5e 8c7c8a b8aab0 dcd0cc f2eae0 ffffff',ry=8.2,rot=q,fn=lambda U,V,v:v+.10*np.sin(U*5+V*3)*.3+(.25*((U+.35)**2+(V+.35)**2<.05))) for q in(-.25,.15,.4,-.5)]
POO=[ballr(a,'120806 26120c 422214 643820 8c5632',ol=(8,3,4),ry=b,rot=q) for a,b,q in((4.6,3.0,.3),(3.8,2.8,-.5),(5.,3.2,1.),(3.4,2.6,0.))]
RBC=[ballr(5.2,'3a0610 6d0f1c a81e2a d63f3f f07a66',ry=b,rot=q) for b,q in((4.8,0),(3.2,.5),(2.4,-.4),(4.2,1.))]
def nucfn(two=False):
    def f(U,V,v):return v
    return f
def cellspr(r,pal,npal,lob=1,gran=None,seed=1,dend=0):
    """immune cell with its nucleus; dend = star arms"""
    L=int(r*2+ (r*2.2 if dend else 8))|1;c=L/2;yy,xx=np.mgrid[0:L,0:L].astype(float);dx,dy=xx-c,yy-c;a=np.arctan2(dy,dx);R=np.hypot(dx,dy);rg_=np.random.default_rng(seed)
    ed=r*(1+.05*np.sin(a*7+seed)+.03*np.sin(a*13))
    if dend:ed=r*(.62+.95*np.clip(np.cos(a*dend/2.+seed)**2,0,1)**5*(1+.35*np.sin(a*2+seed)))
    k=R<ed;z=np.sqrt(np.clip(1-(R/ed)**2,0,1));v=.42+.34*(-dx*.5-dy*.75)/r+.30*(z-.5)+.05*noise(L,L,1.2,seed);im=ramp(np.clip(v,0,.99),hx(pal),.7)
    if gran is not None:
        for _ in range(int(r*3.2)):
            q,u=rg_.uniform(0,6.28),rg_.uniform(.1,.86)*r;x,y=int(c+u*math.cos(q)),int(c+u*math.sin(q));im[y:y+2,x:x+2]=gran[0];im[y,x]=gran[1]
    N=[(0,0,.56)] if lob==1 else [(-.32,-.08,.36),(.34,.10,.36)]
    if dend:N=[(0,0,.42)]
    for nx,ny,nr in N:
        q=((dx-nx*r)**2+((dy-ny*r)*1.08)**2)/(nr*r)**2;w=.45+.40*(-(dx-nx*r)*.5-(dy-ny*r)*.75)/(nr*r)+.12*noise(L,L,1.4,seed+5);p=ramp(np.clip(w,0,.99),hx(npal),.7);im[(q<1.25)&k]=hx(npal)[0];im[(q<1)&k]=p[(q<1)&k]
    if lob==2:q=(np.abs(dy)<r*.10)&(np.abs(dx)<r*.3);im[q]=hx(npal)[1]
    return rgba(im,k,(10,6,22))
LYM=[cellspr(15,'0e3a4c 176074 2a8c9c 58bcc0 9ce4dc e2fff6','160c3a 2a1a5e 443088 6a50b0 9a84d6',seed=s) for s in(1,2)]
EOS=[cellspr(15,'5a1c26 8c3038 bc4e4c de7a68 f4b096 ffe2ca','20103e 382060 583a8a 8260b2',2,((220,60,44),(255,170,120)),seed=s) for s in(3,4)]
DEN=[cellspr(19,'4a3408 7a5a10 b0861c dcb23c f6d878 fff4c2','2c1a40 4a3064 70508e 9c7cb8',seed=s,dend=7) for s in(2,5)]
def pst(im,s,x,y,mask=None):
    x,y=int(round(x)),int(round(y));h,w=s.shape[:2];x0,y0=x-w//2,y-h//2;a,b=max(0,-x0),max(0,-y0);c,d=min(w,im.shape[1]-x0),min(h,im.shape[0]-y0)
    if c<=a or d<=b:return
    q=s[b:d,a:c];k=q[...,3]>0
    if mask is not None:k=k&mask[y0+b:y0+d,x0+a:x0+c]
    im[y0+b:y0+d,x0+a:x0+c][k]=q[...,:3][k]
# ---- static composites
SCM=(YY>=SURF[None])&(YY<BASE[None]);LIV=(YY>=BASE[None])&(YY<=DEJ[None]);DER=YY>DEJ[None]
def night():
    """the dark room over his skin: lamp light far away, dust"""
    v=.24+.10*noise(SH,SW,34,3)+.30*np.exp(-(((XX-250)**2)/90000+((YY-20)**2)/9000))+.10*YY/200;im=ramp(np.clip(v,0,.99),hx('070b18 0c1426 142036 20304a 344660 566478 8a8a84'),.9);r=np.random.default_rng(3)
    for i in range(26):
        x,y,R=r.uniform(0,SW),r.uniform(0,150),r.uniform(5,15);k=((XX-x)**2+(YY-y)**2<R*R)&(BB<.30);im[k]=np.clip(im[k]*.6+np.array([[255,186,96],[120,150,210],[255,220,160]][i%3])*.35,0,255).astype(np.uint8)
    return im
def windows(im,on,t):
    """nuclei; on(i,x,y)->0 dark..1 lit"""
    for i,(x,y) in enumerate(K_['nuc']):
        pst(im,(NUL if on(i,x,y)>.5 else NUD)[i%3],x,y)
NUD=[ballr(6.6,'0c0824 1a1244 2c2064 44348a 6654ac',ol=(8,4,20),ry=5.2,rot=q) for q in(.2,-.3,.6)]
NUL=[ballr(6.6,'5a2608 9c4c0c dc8418 ffbc48 ffe696 fffbe0',ol=(30,10,12),ry=5.2,rot=q) for q in(.2,-.3,.6)]
def lit(i):return (i*7919%100)<34
CAPS=[]   # capillary loops rise in the papillae (where DEJ is high)
_c=np.array([x for x in range(20,SW-20) if DEJ[x]==DEJ[max(0,x-30):x+30].min()]);CAPS=[int(x) for x in _c]
def caploop(x):y=DEJ[x]+15;return np.array([(x-15,SH+20),(x-13,y+120),(x-9,y+50),(x-8,y+16),(x-4,y+4),(x+2,y+3),(x+7,y+14),(x+9,y+50),(x+14,y+120),(x+18,SH+20)],float)
LOOPS=[];
def smooth_(P,n=90):
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];u=np.linspace(0,s[-1],n);P=P.copy();q=np.stack([np.interp(u,s,P[:,0]),np.interp(u,s,P[:,1])],1);from scipy.ndimage import gaussian_filter1d as g;q=g(q,1.6,axis=0,mode='nearest');e=np.clip((q[:,1]-500)/80,0,1);q[:,0]+=e*(9*np.sin(q[:,1]*.032+q[0,0])+3*np.sin(q[:,1]*.09+q[0,0]*2));return q
LOOPS=[smooth_(caploop(x)) for x in CAPS]
def static():
    im=night();im[LIV]=K_['live'][LIV];im[DER]=K_['derm'][DER]
    k=np.abs(YY-DEJ[None]-1)<1.6;im[k]=(236,170,190);im[np.abs(YY-DEJ[None]-3.6)<1.1]=(60,20,50)
    for (x,y) in K_['basal']:pst(im,rsz(NUD[0],.82,90),x+7,y)
    for i,L in enumerate(LOOPS):
        q=[np.round(L).astype(np.int32)]
        for w,c in((15,(24,6,16)),(13,(214,96,104)),(11,(146,34,54)),(8,(74,10,30))):cv2.polylines(im,q,False,c,w)
    for i,(x,y) in enumerate(K_['nuc']):pst(im,(NUL if lit(i) else NUD)[i%3],x,y)
    sh=np.clip(1-(YY-BASE[None])/26,0,1)*(YY>=BASE[None]);im[:]=(im*(1-.35*sh[...,None])).astype(np.uint8);im[np.abs(YY-BASE[None])<1.]=(18,8,26);return im
def darkwin(im):return im
BGS=static()
# ---- the tunnel, as part of a slab that can ride up
_cy=ty(XX);TD=np.abs(YY-_cy)/np.sqrt(1+(np.gradient(ty(x1))[None])**2)
def tunnel_tex():
    n=noise(SH,SW,5,21,1.6);v=.26+.10*n+.24*np.clip((YY-_cy)/RT,-1,1)*-.6+.06*np.sin(XX*.35+4*n);im=ramp(np.clip(v,0,.99),hx('180a16 2c1420 44222a 603634 80503e a27050'),.8);return im
TT=tunnel_tex();RG=2.2*noise(1,SW,7,5)[0]+1.6*np.sin(x1*.19)
RAD=RT+RG[None]
FLOORY=lambda x:ty(x)+RT-2
LAMPS=[210,330,450,570,690]
def slab(q):
    """dead layer with the tunnel dug as far as x=q; returns rgb + open mask"""
    im=K_['sc'].copy();d=TD.copy();e=XX>q-RT*.9
    ex=np.hypot((XX-(q-RT*.9))*.95,YY-ty(q-RT*.9));d=np.where(e,ex,TD);op=(d<RAD)&(XX>TX0-60)
    if q<=TX0:op[:]=False;return im,op
    rim=(d>=RAD)&(d<RAD+5)&(XX>TX0-60);im[rim]=np.clip(im[rim]*.62,0,255).astype(np.uint8);im[(d>=RAD)&(d<RAD+1.6)&(XX>TX0-60)]=(30,12,20);im[op]=TT[op]
    k=op&(d>RAD-3)&(YY<_cy);im[k]=(18,8,14);k=op&(d>RAD-3.2)&(YY>_cy);im[k]=(196,146,110);k=op&(d>RAD-5)&(d<=RAD-3.2)&(YY>_cy);im[k]=(120,78,66);return im,op
SL_FULL=slab(TX1);SL_NONE=slab(0)
def ty_open(q):return SL_FULL if q>=TX1 else slab(q)
NMK=dict(eggs=[(268,0),(306,1),(352,2),(398,3),(446,0),(497,1)],poo=[(238,0),(286,1),(292,2),(328,0),(336,3),(372,1),(380,2),(420,3),(424,0),(470,1),(476,2),(520,3),(528,0),(548,1),(566,2)])
if __name__=='__main__':
    im=BGS.copy();a,op=SL_FULL;im[SCM]=a[SCM]
    cv2.imwrite(HERE+'t/sk.png',im[...,::-1]);print(CAPS)
