"""rooms and props: dining table with a window of seasons, wall clock, belt, slip, list, scope view, barium film"""
import sys;sys.path[:0]=['/home/claude/px/vid/steaksoup','/home/claude/px']
from kit import *
import functools
A_='/home/claude/px/vid/steaksoup/a/';T_='/home/claude/px/vid/steaksoup/t/'
pk=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
FD=pk('food');HN=pk('hand');X,Y=X_,Y_
BB=lambda h,w:np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
BM=BB(H,W);dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),np.ones((n,n),np.uint8))>0;er=lambda m,n=3:cv2.erode(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
def tile(im,m,v,pal,d=.8):im[m]=ramp(np.clip(v,0,.99),hx(pal),d)[m]
def ell(cx,cy,rx,ry):return ((X-cx)/rx)**2+((Y-cy)/ry)**2<1
def poly(p):k=np.zeros((H,W),np.uint8);cv2.fillPoly(k,[np.round(np.array(p)).astype(np.int32)],1);return k>0
edge_=lambda m:dil(m)&~m
WX0,WX1,WY0,WY1=74,240,-6,142
# ---------------------------------------------------- four windows
def season(k):
    im=np.zeros((H,W,3),np.uint8);n=noise(H,W,2,3);sky=('9adcf0 c0ecf4 e4f6ee fdf2d8','2a94dc 58b8ec 9adcf6 fdf0b8','8a7ea6 c49a9c eab88c fbd8a0')[k];tile(im,Y<200,.05+Y/150+.05*noise(H,W,(5),6),sky,.9)
    if k==1:
        d=np.hypot(X-204,Y-30);im[d<17]=(255,246,200);q=(d>=17)&(d<46)&(BM<.6*(1-(d-17)/29));im[q]=(255,244,180)
    hill=Y>104-14*np.sin(X/34.)-8*np.sin(X/15.+1);tile(im,hill,.72-.008*(Y-96)+.05*n,('2e6a3c 4c9a4c 7cc45c b8e480','1e5a34 2e8240 52aa46 90d058','6a3c1c 9a5c24 c88834 ecbc5c')[k],.9)
    d,u=polyd(X,Y,bez([(116,150),(120,110),(112,78),(122,48)],14));t=d<8-4*u;tile(im,t,.55-.05*(X-116)+.1*np.sin(Y*.7+n),'2a1614 4e2c20 7a4a30 a87048',.8)
    for p in([(117,86),(140,66),(156,44)],[(115,78),(96,58),(84,40)],[(120,62),(128,40),(132,22)]):d,u=polyd(X,Y,bez(p,8));q=d<3-2*u;im[q]=(72,42,32)
    r=np.random.default_rng(5);C_=[('f090b4 f8b8cc fdd8e0 fff2f2','c8587c'),('1c5a2c 2e8038 54a83e 8ed052','0e3a20'),('a83c14 d8641c f49a2c fcd060','6a2010')][k]
    for i in range(60 if k<2 else 40):
        a=r.uniform(0,6.28);R=r.uniform(0,1)**.6;cx=120+R*58*math.cos(a);cy=42+R*38*math.sin(a);rr=r.uniform(7,13);q=np.hypot(X-cx,Y-cy)+1.5*n<rr;tile(im,q,.55-.045*(Y-cy)-.02*(X-cx)+.1*n,C_[0],.8);im[edge_(q)&(Y<cy+rr)&(BM<.5)&(Y>cy)]=hx(C_[1])[0]
    return im
SEA=[season(k) for k in range(3)]
def _room():
    im=np.zeros((H,W,3),np.uint8);n=noise(H,W,2,3);nb=noise(H,W,20,4)
    v=.46+.05*nb+.02*n+.0*X+.10*np.exp(-((X-157)/90)**2);pat=(np.abs(((X+(np.floor(Y/22)%2)*14)%28)-14)+np.abs((Y%22)-11)<5);tile(im,Y>=0,v+.05*pat,'0c2a2e 164044 205a58 30766c 4c9482 7cb49c',.8)
    fr=(X>WX0-9)&(X<WX1+9)&(Y<WY1+9);inn=(X>WX0)&(X<WX1)&(Y<WY1);f=fr&~inn;tile(im,f,.70+.05*n-.10*(X>WX1)-.14*(Y>WY1),'6a5a4c 9c8a70 ccb694 ecdcbc fdf6e2',.8)
    m=inn&((np.abs(X-157)<4)|(np.abs(Y-62)<3));tile(im,m,.66-.05*(X-157)*(np.abs(X-157)<4),'6a5a4c 9c8a70 ccb694 ecdcbc fdf6e2',.8);win=inn&~m
    im[edge_(fr)]=(16,20,26);im[edge_(win)&fr]=(70,50,40)
    s=(np.abs(X-157)<100)&(Y>WY1+9)&(Y<WY1+18);tile(im,s,.8-.05*(Y-WY1-9),'6a5a4c 9c8a70 ccb694 ecdcbc fdf6e2');im[edge_(s)&~fr]=(16,20,26)
    # curtains
    for sd,x0 in((-1,34),(1,280)):
        k=np.abs(X-x0-4*np.sin(Y*.02))<28+4*np.sin(Y*.03+sd);k&=Y<176;fo=np.sin((X-x0)*.42+.5*np.sin(Y*.03));tile(im,k,.48+.24*fo+.02*n,'4a1a10 7c3014 b0501c d87a30 f4aa54 fcd894',.8);im[edge_(k)]=(28,12,14)
    ty=172;tb=Y>=ty;d=np.maximum(.2,(Y-ty+60)/60.);u=(X-150)/d;pl=np.floor(u/26+.5);gr=noise(H,W,(2.2),9);wv=np.sin((u*1.7+2.5*np.sin(np.log(d)*9+pl*2.1)+pl*7)*.9);tile(im,tb,.52+.05*np.sin(pl*2.7)+.09*wv+.04*gr-.05*nb-.0006*(Y-250),'3a180e 62301a 8c4e24 b47236 d89a50 f2c47c',.85)
    sm=tb&(np.abs(((u/26+.5)%1)-.0)<.035);im[sm]=(66,32,20)
    # runner
    rn=tb&(np.abs(u)<84);lv=np.log(d)*36;st=(np.abs((u%28)-14)<3.2)*1.+(np.abs((lv%10)-5)<1.1)*1.;tile(im,rn,.70+.035*n+.02*nb+.035*((np.floor(u/2.2)+np.floor(lv*1.6))%2)-.20*st-.0004*(Y-250),'5a3420 966038 c89c64 e6c694 f6e4c0 fff8e4',.8);b=rn&(np.abs(np.abs(u)-74)<4);tile(im,b,.5+.12*(np.floor(np.log(d)*22)%2)+.04*n,'5a1420 8c2434 b84450 dc7c74',.7);im[tb&(np.abs(np.abs(u)-84)<.8)]=(70,40,24)
    im[tb&(Y<ty+2)]=(30,14,14);k=tb&(Y>=ty+2)&(Y<ty+5);im[k]=np.minimum(255,im[k].astype(int)+40)
    # water glass, folded napkin
    def sh(cx,cy,rx,ry):k=ell(cx,cy,rx,ry)&tb;im[k]=(im[k]*.5).astype(np.uint8)
    sh(270,226,26,8);g=poly([(240,168),(278,168),(273,222),(245,222)])|ell(259,222,14,5)|ell(259,168,19,6);tile(im,g,.52-.010*(X-240)+.03*n,'5c8c9c 8cbac4 bce0e4 e8f8f8',.8);l=g&(Y>186);tile(im,l,.60-.012*(X-240)+.03*n,'3a7ea0 64a8c4 9ad0e0 d4f2f4',.8);k=ell(259,186,16.5,5);tile(im,k,.8+0*X,'9ad0e0 d4f2f4 f4ffff');im[edge_(g)]=(20,40,56);im[(np.abs(X-248)<1.3)&(Y>176)&(Y<216)]=(255,255,255);im[np.abs(np.hypot((X-259)/19,(Y-168)/6)-1)<.10]=(240,252,252)
    return im,win
ROOM,WIN=_room()
_r=np.random.default_rng(6);PT=[(_r.uniform(WX0,WX1),_r.uniform(0,150),_r.uniform(.6,1.3),_r.uniform(0,6.28)) for _ in range(16)]
@functools.lru_cache(8)
def roomk(k):
    im=ROOM.copy();im[WIN]=SEA[k][WIN];t=(np.array([1.02,1.02,1.0]),np.array([1.10,1.05,.93]),np.array([.90,.82,.92]))[k];im=np.clip(im*t,0,255).astype(np.uint8);im[WIN]=SEA[k][WIN]
    q=(Y>176)&(np.abs((X-(Y-176)*.55-128)%200-60)<44)&(np.abs((X-(Y-176)*.55-128)%200-60)>4)&(BM<(.30,.5,.12)[k]);im[q]=np.minimum(255,im[q].astype(int)+34);return im
def paste(im,a,m,x,y):
    h,w=m.shape;x0,y0=int(round(x-w/2)),int(round(y-h/2));a0,b0=max(0,-x0),max(0,-y0);c,d=min(w,im.shape[1]-x0),min(h,im.shape[0]-y0)
    if c<=a0 or d<=b0:return
    k=m[b0:d,a0:c];im[y0+b0:y0+d,x0+a0:x0+c][k]=a[b0:d,a0:c][k]
PX,PY=150,274
def dish(im,k,x,y):
    d=FD[k];q=((X-x-10)/112)**2+((Y-y-18)/76)**2<1;q&=(Y>172);im[q]=(im[q]*.52).astype(np.uint8);paste(im,d['im'],d['m'],x,y)
def steam(im,t,x,y,a=.6,h=100,n=3):
    yy=np.arange(max(4,int(y-h)),int(y))
    for j in range(n):
        xx=x+(j-(n-1)/2)*26+6*np.sin(yy*.075+t*2.6+j*2)+3*np.sin(yy*.16+t*4+j);al=a*np.clip((yy-y+h)/50,0,1)*np.clip((y-yy)/14,0,1)
        for d in range(-4,5):
            xi=np.clip((xx+d).astype(int),0,W-1);k=BM[(yy)%H,xi]<al*(1-abs(d)/5);im[yy[k],xi[k]]=(im[yy[k],xi[k]]*.4+np.array([255,250,240])*.6).astype(np.uint8)
def table(t,k,items):
    """items: [(kind,x,y)]"""
    im=roomk(k).copy()
    for x,y,s,p in PT:                      # petals / birds of light / leaves
        yy=(y+t*(16,5,30)[k]*s)%150;xx=WX0+(x-WX0+t*(9,3,-16)[k]+7*math.sin(t*2*s+p))%(WX1-WX0);ix,iy=int(xx),int(yy)
        if WIN[iy,min(W-2,ix)] and k!=1:im[iy:iy+2,ix:ix+(3 if k==2 else 2)]=((255,226,236),(255,255,220),(230,120,36))[k]
    if k==1:
        q=WIN&(np.hypot(X-204,Y-30)<30+8*math.sin(t*3))&(np.hypot(X-204,Y-30)>20)&(BM<.25);im[q]=(255,255,226)
    for kd,x,y in items:
        dish(im,kd,x,y)
        if kd in('soup','steak'):steam(im,t,x,y-34,.62 if kd=='soup' else .4)
    return im
def hand(im,kind,x,y,rot=0.,sc=1.,al=None):
    """tip of the fork or spoon at x,y"""
    d=HN[kind];h,w=d['m'].shape;tx,ty=d['tip'];A=cv2.getRotationMatrix2D((float(tx),float(ty)),rot,sc);A[0,2]+=x-tx;A[1,2]+=y-ty;s=(im.shape[1],im.shape[0]);a=cv2.warpAffine(d['im'],A,s,flags=0);m=cv2.warpAffine(d['m'].astype(np.uint8),A,s,flags=0)>0
    q=np.roll(np.roll(m,20,0),14,1)&~m;q[:176]=False;q[:,:16]=False
    if im.shape[0]==H:im[q]=(im[q]*.62).astype(np.uint8)
    im[m]=a[m]
@functools.lru_cache(200)
def chk(kind,i,s):
    a,m=FD['chunk'][kind][i%10];return cv2.resize(a,(s,s),interpolation=0),cv2.resize(m.astype(np.uint8),(s,s),interpolation=0)>0
def chunk(im,kind,i,x,y,s,dk=1.):
    a,m=chk(kind,int(i),max(6,int(s)));paste(im,a if dk>=1 else (a*dk).astype(np.uint8),m,x,y)
# ---------------------------------------------------- icons for the score (small sprites of the same food)
def _ico(k):
    if k=='soup':a,m=FD['soup']['im'],FD['soup']['m']
    else:a,m=FD['chunk'][k][0 if k=='steak' else 0]
    ys,xs=np.nonzero(m);a=a[ys.min():ys.max()+1,xs.min():xs.max()+1];m=m[ys.min():ys.max()+1,xs.min():xs.max()+1];s=34/max(m.shape)*(1.12 if k=='soup' else 1);z=(int(m.shape[1]*s),int(m.shape[0]*s));return cv2.resize(a,z,interpolation=cv2.INTER_AREA),cv2.resize(m.astype(np.float32),z,interpolation=cv2.INTER_AREA)>.5
ICO={k:_ico(k) for k in('steak','bread','soup')}
def icon(v,k,x,y,on=1.):
    a,m=ICO[k];paste(v,np.zeros_like(a)+8,dil(np.pad(m,2))[2:-2,2:-2],x,y);b=a if on>=1 else (a@np.array([.3,.59,.11]))[...,None].repeat(3,-1).astype(np.uint8)//2;paste(v,b,m,x,y)
def xx_(v,x,y,q,r=15):
    for a,b,t0 in(((x-r,y-r),(x+r,y+r),0),((x+r,y-r),(x-r,y+r),.10)):
        k=cl((q-t0)/.09)
        if k>0:
            e=(int(lp(a[0],b[0],k)),int(lp(a[1],b[1],k)))
            for th,c in((7,(50,4,12)),(4,(232,40,56)),(1,(255,150,150))):cv2.line(v,(int(a[0]),int(a[1])),e,c,th)
def tick(v,x,y):
    p=np.array([(x-9,y),(x-2,y+8),(x+11,y-9)],np.int32);cv2.polylines(v,[p],False,(6,40,30),7);cv2.polylines(v,[p],False,(70,226,150),3)
def hud(v,t,t0,hole,cr,title='HOLE',ok=None):
    """hole 0..1 diameter ; cr: dict kind->time it stopped fitting"""
    y=int(lp(-60,28,ss(t,t0,t0+.2)));x0,x1=14,256;h=50
    if y<-48:return
    a,b=max(0,y),y+h;v[a:b+3,x0-1:x1+4]=(6,6,12);v[a:b,x0:x1]=(20,16,28);v[a:max(a,y+2),x0:x1]=(238,130,120)
    if y<4:return
    cx,cy=x0+33,y+26
    if hole is not None:
        cv2.circle(v,(cx,cy),20,(120,52,66),-1);cv2.circle(v,(cx,cy),20,(240,170,156),1);r=max(2,int(round(18*hole)));cv2.circle(v,(cx,cy),r,(6,3,8),-1);cv2.circle(v,(cx,cy),r+1,(255,226,206),1)
    else:txt(v,(cx+2,cy),title,VT(32),(246,241,226),'mm')
    for i,k in enumerate(('steak','bread','soup')):
        x=x0+92+i*58;g=t>cr.get(k,99);icon(v,k,x,cy,.4 if g else 1.);
        if g:xx_(v,x,cy,t-cr[k])
        elif ok and t>ok.get(k,99):tick(v,x+10,cy+8)
# ---------------------------------------------------- the wall behind him, with a clock
def _wall():
    n=noise(H,W,2,3);nb=noise(H,W,24,8);im=np.zeros((H,W,3),np.uint8);pat=(np.abs(((X+(np.floor(Y/30)%2)*19)%38)-19)+np.abs((Y%30)-15)<7);tile(im,Y>=0,.40+.06*nb+.02*n+.05*pat+.14*np.exp(-((X-60)**2+(Y-120)**2)/18000),'0c2a2e 164044 205a58 30766c 4c9482 7cb49c',.85);k=Y>356;tile(im,k,.42+.05*n,'2a140e 4c281a 744228 a0683e',.8);im[np.abs(Y-356)<3]=(196,150,104);im[np.abs(Y-360)<1]=(20,12,14);return im
WALL=_wall()
def clock(im,x,y,r,h):
    for q,c in((r+5,(18,14,20)),(r+3,(150,92,48)),(r+1,(214,150,84)),(r-2,(60,34,26)),(r-3,(250,244,226))):cv2.circle(im,(x,y),q,c,-1)
    for i in range(12):a=i*math.pi/6;p=(int(x+(r-8)*math.sin(a)),int(y-(r-8)*math.cos(a)));cv2.circle(im,p,2 if i%3==0 else 1,(40,30,40),-1)
    for L,a,w in((r*.45,h/12,4),(r*.74,h,2)):a*=2*math.pi;cv2.line(im,(x,y),(int(x+L*math.sin(a)),int(y-L*math.cos(a))),(30,22,34),w)
    cv2.circle(im,(x,y),3,(200,50,50),-1)
# ---------------------------------------------------- belt
def _cloth(pal,s,seed,f):n=noise(H,W,2,seed);nb=noise(H,W,16,seed+1);w=((X.astype(int)+Y.astype(int))%3==0)*.05;return ramp(np.clip(f+.05*nb+.025*n-w,0,.99),hx(pal),.8).astype(np.uint8)
def _belt():
    fold=.10*np.sin(X*.055+1.5*np.sin(Y*.02))+.10*np.sin(X*.021-Y*.03);sh=_cloth('260a1a 3e1024 5a1830 78223c 96324a b04c5c c86e76 de9a98',1,3,.56+fold+.10*np.sin((Y-190)*.09+X*.03)*np.exp(-((Y-200)/40)**2)-.0008*(X-100));tr_=_cloth('0a0c18 141a2c 1e2842 2c3a5a 3e5074 546a90 7088ac',1,9,.50+.10*np.sin(X*.045+.4*np.sin(Y*.03))+.05*np.sin(Y*.02)-.0009*(X-100))
    im=sh.copy();wl=Y>232;im[wl]=tr_[wl];k=(Y>216)&(Y<=232);im[k]=(im[k]*.55).astype(np.uint8)
    # button line, trouser fly and loops
    im[np.abs(X-150)<1]=(im[np.abs(X-150)<1]*.6).astype(np.uint8)
    for y in(40,110,180):
        k=np.hypot(X-157,Y-y)<6;im[k]=(236,224,206);im[edge_(k)]=(40,14,24);
        for a,b in((-1.6,-1.6),(1.6,-1.6),(-1.6,1.6),(1.6,1.6)):im[int(y+b),int(157+a)]=(90,60,60)
    k=(np.abs(X-150-.06*(Y-320))<1)&(Y>320);im[k]=(14,18,30);return im
BELT0=_belt()
HX=[214,190,166]                       # old holes
def belt(t,pull,n1,n2):
    """pull 0..1: the strap slides left through the buckle; n1,n2: 0..1 punch progress of the fresh holes"""
    im=BELT0.copy();n=noise(H,W,2,5);nb=noise(H,W,(9),6);y0,y1=262,316;yc=(y0+y1)/2;bow=0
    k=(Y>y0)&(Y<y1);q=(Y>=y1)&(Y<y1+10);im[q]=(im[q]*.5).astype(np.uint8);v=.50+.16*np.exp(-((Y-y0-10)/7)**2)-.18*np.clip((Y-yc)/27,0,1)+.05*n+.05*nb;tile(im,k,v,'1c0a06 38180c 5c2c14 844620 ac6832 d09454 f0c48c',.8);im[(np.abs(Y-y0)<1.2)|(np.abs(Y-y1)<1.2)]=(16,6,8)
    dx=-46*pull;xu=X-dx
    for y in(y0+6,y1-6):s=k&(np.abs(Y-y)<1)&((xu%9)<5);im[s]=(236,196,130)
    for x in(16,290):                  # belt loops of the trousers
        l=(np.abs(X-x)<8)&(Y>y0-10)&(Y<y1+10);a=ramp(np.clip(.56-.04*(X-x)+.04*n,0,.99),hx('0a0c18 141a2c 1e2842 2c3a5a 3e5074 546a90 7088ac'),.8);im[l]=a[l];im[edge_(l)]=(6,8,16)
    def ho(x,r=1.,raw=False):
        if raw:
            z=(np.hypot(X-x,(Y-yc))+1.8*np.sin(np.arctan2(Y-yc,X-x)*5+x))<7.5*r+1;im[z]=(226,168,112);z=(np.hypot(X-x,(Y-yc))+1.2*np.sin(np.arctan2(Y-yc,X-x)*7+x))<5*r;im[z]=(10,4,6);return
        z=np.hypot(X-x,(Y-yc))<7;im[z]=(176,136,70);z=np.hypot(X-x+1,(Y-yc)+1)<5.6;im[z]=(240,210,140);z=np.hypot(X-x,(Y-yc))<4.4;im[z]=(12,5,6)
    for x in HX:ho(x+dx+0)
    # wear mark at the old place
    w=k&(np.abs(X-(HX[2]+dx-8))<2.5)&(BM<.6);im[w]=(im[w]*.6).astype(np.uint8)
    for j,q in enumerate((n1,n2)):
        if q>0:ho(HX[0]+24+j*24+dx,min(1,q*1.3),True)
    # buckle
    bx=96
    for r,c in(((30,40),(14,12,18)),((27,37),(120,92,44)),((25,35),(214,176,96)),((23,33),(250,226,160)),((21,31),(180,140,70))):
        o=(np.abs(X-bx)<r[0])&(np.abs(Y-yc)<r[1]);i=(np.abs(X-bx)<17)&(np.abs(Y-yc)<27);z=o&~i;im[z]=c
    z=(np.abs(X-bx)<30)&(np.abs(Y-yc)<40)&~((np.abs(X-bx)<17)&(np.abs(Y-yc)<27));vv=.70-.012*(Y-yc)-.008*(X-bx)+.05*n;b=z&er(z,5);tile(im,b,vv,'4a3010 8a6424 c89c44 ecca78 fff2c0',.8)
    p=(np.abs(Y-yc)<3.6)&(X>bx-26)&(X<bx+24);im[dil(p)]=(20,12,14);tile(im,p,.75-.10*(Y-yc),'6a4a1c b08838 ecca78 fff2c0',.7);return im,(lambda j:(HX[0]+24+j*24+dx,yc))
def awl(im,x,y,q):
    """a hole punch comes down on the leather: q 0..1 down, back up"""
    d=lp(-120,0,ss(q,0,.35))+lp(0,-160,ss(q,.62,1.));y=y+d
    P=[((x-4,y-34),(x+4,y-34),(x+2,y+1),(x-2,y+1))];k=poly(P[0]);tile(im,k,.7-.12*(X-x),'3a4252 707c90 b0bccc f0f6fa',.7);im[edge_(k)]=(10,12,18);k=(np.abs(X-x)<11-3*np.cos((Y-y+60)*.06))&(Y<y-33)&(Y>y-112);tile(im,k,.6-.045*(X-x)+.05*np.sin(Y*.4),'4a1c0c 84361a bc5e2a e8944c fccc8c',.8);im[edge_(k)]=(24,8,8)
# ---------------------------------------------------- paper things
PAP='b8a888 d8cbaa efe5cb faf4e2 fffdf4'
def desk():
    im=np.zeros((H,W,3),np.uint8);n=noise(H,W,2,3);nb=noise(H,W,20,4);u=X+.12*Y;p=np.floor(u/62);wv=np.sin((Y*.02+2.2*np.sin(u*.11+p*2)+p*5+.6*nb)*3.);tile(im,Y>=0,.44+.06*np.sin(p*2.7)+.09*wv+.03*n-.0005*(Y-150),'2a1210 48201a 6c3424 90502e b47440 d4a060',.85);im[np.abs((u%62)-1)<1]=(40,18,16);return im
DESK=desk()
def slip(t,q):
    im=DESK.copy();dy=lp(300,0,ss(q,0,.18));k=poly([(50,130+dy),(250,122+dy),(256,330+dy),(56,340+dy)]);s=np.roll(np.roll(k,9,0),8,1);im[s]=(im[s]*.45).astype(np.uint8);tile(im,k,.80+.04*noise(H,W,2,4)-.0008*(X-150),PAP,.6);im[edge_(k)]=(40,30,34)
    b=k&(Y<166+dy-.04*(X-50));im[b]=(38,108,116);I=Image.fromarray(im);d=ImageDraw.Draw(I);d.fontmode='1';d.text((153,146+dy),'CAMERA TEST',font=VT(32),fill=(250,246,232),anchor='mm')
    for i,w in enumerate((150,120,140)):d.line((72,192+i*22+dy,72+w,190+i*22+dy),fill=(170,156,140),width=2)
    im=np.array(I)
    # little drawing of a scope
    p=bez([(80,316+dy),(110,262+dy),(150,330+dy),(196,276+dy)],20).round().astype(np.int32);cv2.polylines(im,[p],False,(26,26,36),7);cv2.polylines(im,[p],False,(96,104,124),3);cv2.circle(im,(196,int(276+dy)),6,(255,226,120),-1);cv2.circle(im,(196,int(276+dy)),6,(40,30,34),1)
    z=q-.36
    if z>-.12:                           # stamp
        sc=lp(2.2,1.,ss(z,-.12,.0));st=np.zeros((90,220),np.uint8);cv2.rectangle(st,(6,14),(213,75),1,5);J=Image.fromarray(st);d=ImageDraw.Draw(J);d.fontmode='1';d.text((110,45),'URGENT',font=VT(64) if False else ImageFont.truetype('/home/claude/px/vt.ttf',64),fill=1,anchor='mm');st=np.array(J);A=cv2.getRotationMatrix2D((110,45),12,sc*.86);A[0,2]+=160-110;A[1,2]+=236-45;m=cv2.warpAffine(st,A,(W,H),flags=0)>0;m&=(noise(H,W,1.4,7)<1.3);im[m]=(206,34,44)
    return im
ROWS=(176,236,296)
def notepad(t,ts,tring,tn=0):
    """the answer is a list. ts: when each line is written ; first two get struck"""
    im=DESK.copy();k=(X>48)&(X<252)&(Y>112)&(Y<352);s=np.roll(np.roll(k,9,0),8,1);im[s]=(im[s]*.45).astype(np.uint8);tile(im,k,.82+.04*noise(H,W,2,4)-.0006*(X-150),PAP,.6);im[edge_(k)]=(40,30,34);b=k&(Y<134);tile(im,b,.6-.03*(Y-112),'5a1420 8c2434 b84450 dc7c74',.7)
    for i in range(9):
        x=66+i*21;cv2.circle(im,(x,124),3,(30,16,22),-1);cv2.line(im,(x,106),(x,122),(220,224,232),2)
    for y in ROWS:cv2.line(im,(60,y+24),(240,y+24),(170,190,206),1)
    for i,(kd,y) in enumerate(zip(('steak','bread','soup'),ROWS)):
        q=t-ts[i]
        if q<0:
            if t>tn+i*.3:z=t-tn-i*.3;cv2.circle(im,(86,y),int(16*min(1,z/.1)),(150,32,48),-1);txt(im,(88,y+1),str(i+1),VT(32),(255,246,230),'mm') if z>.08 else None;x1=int(lp(112,226,cl((z-.1)/.3)));[cv2.line(im,(112+j*12,y+8),(min(x1,118+j*12),y+8),(170,156,140),2) for j in range(10) if 112+j*12<x1]
            continue
        z=lp(1.5,1.,ss(q,0,.1));a,m=ICO[kd];sz=(int(a.shape[1]*z*1.25),int(a.shape[0]*z*1.25));paste(im,cv2.resize(a,sz,interpolation=0),cv2.resize(m.astype(np.uint8),sz,interpolation=0)>0,88,y);txt(im,(122,y+2),('STEAK','BREAD','SOUP')[i][:max(1,int(q*30))],VT(48),(34,26,44),'lm')
        if i<2 and q>.16:u=cl((q-.16)/.14);cv2.line(im,(64,y+3),(int(lp(64,226,u)),int(lp(y+3,y-2,u))),(60,6,16),5);cv2.line(im,(64,y+3),(int(lp(64,226,u)),int(lp(y+3,y-2,u))),(226,40,54),3)
    if t>tring:u=cl((t-tring)/.25);cv2.ellipse(im,(144,ROWS[2]),(88,28),0,-100,-100+360*u,(226,40,54),3)
    return im
# ---------------------------------------------------- blister of tablets
def blister(im,x,y,rot,sc=1.):
    k=np.zeros((84,130,3),np.uint8);yy,xx=np.mgrid[0:84,0:130];m=(xx>2)&(xx<127)&(yy>2)&(yy<81);v=.62+.10*np.sin((xx+yy)*.5)+.10*np.sin(xx*.12);k[:]=ramp(np.clip(v,0,.99),hx('5a6478 8c98ac bcc8d6 e6eef4'),.8)
    for j in range(2):
        for i in range(4):
            cx,cy=20+i*30,24+j*36;d=np.hypot(xx-cx,yy-cy);q=d<12.5;k[q]=(110,120,138);q=d<11;k[q]=ramp(np.clip(.78-.035*(xx-cx)-.04*(yy-cy),0,.99),hx('a86a78 d898a0 f4c4c4 ffecec'),.8)[q];k[(d<11)&(np.abs(xx-cx)<1)]=(190,120,130);k[(np.hypot(xx-cx+4,yy-cy+4)<2.4)]=(255,255,255)
    A=cv2.getRotationMatrix2D((65,42),rot,sc);A[0,2]+=x-65;A[1,2]+=y-42;a=cv2.warpAffine(k,A,(W,H),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;s=np.roll(np.roll(mm,6,0),5,1);im[s]=(im[s]*.5).astype(np.uint8);im[dil(mm)]=(20,22,34);im[mm]=a[mm]
# ---------------------------------------------------- barium film
XRY=pickle.load(open('/home/claude/px/vid/pe/a/xray.pkl','rb'))
def barium(t,q):
    im=XRY.copy() if isinstance(XRY,np.ndarray) else XRY['im'].copy();cx=156+5*np.sin(Y*.018)-.02*(Y-250);w=11+2*np.sin(Y*.05-t*3)+1.2*np.sin(Y*.13);na=np.exp(-np.abs((Y-250)/25.)**3);irr=2*np.sin(Y*.5)+1.4*np.sin(Y*.83+1);w=w*(1-na)+(3.0+irr*.7)*na;cx=cx+na*3.*np.sin(Y*.22)
    f=lp(20,540,q);m=(np.abs(X-cx)<w)&(Y<min(f,322))&(Y>30);z=((X-190-.35*(Y-345))/30)**2+((Y-342)/27)**2<1;m|=z&(Y>375-1.6*max(0,f-322));m|=(np.abs(Y-318-.5*(X-157))<7)&(X>150)&(X<186)&(f>330);v=.93-.25*(np.abs(X-cx)/np.maximum(w,1))**3+.03*noise(H,W,2,5);v=np.where(z,.86+.05*noise(H,W,3,6)-.10*(((X-190)/30)**2+((Y-342)/27)**2),v);a=ramp(np.clip(v,0,.99),hx('5a7a92 8aa6b8 bcd0da e4eef2 ffffff'),.8);im[dil(m,5)&~m]=np.clip(im[dil(m,5)&~m]*.8,0,255).astype(np.uint8);im[m]=a[m];return im,(int(156+5*math.sin(250*.018)),250)
if __name__=='__main__':
    o=[table(.2,0,[('steak',PX,PY)]),table(.5,1,[('bread',PX,PY)]),table(.9,2,[('soup',PX,PY)])];hand(o[0],'fork',120,150);chunk(o[0],'steak',0,112,152,44);hand(o[2],'spoon',150,262)
    w=WALL.copy();clock(w,56,110,44,.3);b,f=belt(1,1,1,.6);awl(b,*f(1),.35);n=notepad(5,(1,2,3),4);s=slip(1,1.);x=barium(1,1.)[0]
    for i in range(2):hud(o[i],3,0,.5,dict(steak=1))
    cv2.imwrite(T_+'scen.png',np.concatenate([np.concatenate(o+[w],1),np.concatenate([b,n,s,x],1)],0)[...,::-1])
