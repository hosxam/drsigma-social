"""beltmark: everything that is drawn"""
from kit import *
import kit
Q_='/home/claude/px/vid/beltmark/';_l=lambda n:pickle.load(open(Q_+'a/%s.pkl'%n,'rb'))
HK=_l('hook');SIT=_l('sit');XR=_l('xr');SD=_l('side');SEC=_l('sec');CLO=_l('cl');LYE=_l('ex');PN=_l('pain');PPL=_l('ppl');CTR=_l('ct');SUR=_l('surg');CTS=_l('ctslice')['well']
X,Y=X_,Y_;BB=np.tile(B8+.5,(66,38))[:H,:W];BV_=np.tile(B8+.5,(61,35))[:VH,:VW];INK=(18,14,28);CREAMC=(246,241,226);AMB=(255,186,60);MINT=(96,232,176);REDC=(255,76,84);CORAL=(255,122,70)
u8=lambda a:np.clip(a,0,255).astype(np.uint8)
MK=np.array(hx('1a0826 32103e 52205a 743674 965090 b878ac')).astype(float)
NZ=noise(H,W,14,5);NZ2=noise(H,W,40,8);NZ=(NZ-NZ.mean())/NZ.std();NZ2=(NZ2-NZ2.mean())/NZ2.std()
def mark(im,mk,a=1.,wipe=None,hot=0.):
    """the bruise line as it shows through the cloth: dark violet core, uneven soft edges"""
    if a<=0:return im
    h,w=mk.shape;v=mk*1.25*a+(.10*NZ[:h,:w]+.05*NZ2[:h,:w])*(mk>.05)
    if wipe is not None:v=v*np.clip((wipe-X[:h,:w])/16.,0,1)
    v=np.clip(v,0,1);k=v>.16+.16*BB[:h,:w];lum=(im@np.array([.3,.59,.11]))/255.;i=np.clip(np.floor((1-v)*3.2+lum*1.6+BB[:h,:w]*.8),0,5).astype(int);c=MK[i];q=np.clip(v*1.5,0,.92)[...,None];o=im.copy();o[k]=u8(im*(1-q)+(c+hot*np.array([70,0,10]))*q)[k];return o
def dis(a,b,k):
    """dithered dissolve a -> b"""
    if k<=0:return a.copy()
    if k>=1:return b.copy()
    return np.where((BB[:a.shape[0],:a.shape[1]]<k)[...,None],b,a)
# ------------------------------------------------ gauges
def box(v,x,y,w,h,edge=(96,86,128)):v[y+3:y+h+3,x+3:x+w+3]=(8,6,14);v[y-1:y+h+1,x-1:x+w+1]=edge;v[y:y+h,x:x+w]=(16,14,30)
def bar(v,name,val,n=9,x=14,y=34,w=0,al=1.):
    """name + cells; val 0..1"""
    if al<=.02:return
    y=int(lp(-40,y,al));nw=int(len(name)*13)+12;w=w or VW-28;
    if y<2:return
    box(v,x,y,w,30);txt(v,(x+7,y+15),name,VT(32),CREAMC,'lm');x0=x+nw;cw=(w-nw-8)//n
    for i in range(n):
        f=cl(val*n-i);c=np.array([(80,220,170),(250,200,70),(255,120,60),(240,50,66)][min(3,int(i/n*4))]);a=x0+i*cw;v[y+7:y+23,a:a+cw-2]=(40,36,62)
        if f>0:q=int((cw-2)*f);v[y+7:y+23,a:a+q]=c;v[y+7:y+10,a:a+q]=u8(c*.5+128)
def clock(v,x,y,hr,r=19):
    cv2.circle(v,(x+2,y+3),r+2,(8,6,14),-1);cv2.circle(v,(x,y),r+2,(18,14,28),-1);cv2.circle(v,(x,y),r,(246,241,226),-1)
    for i in range(12):a=i*math.pi/6;p=(int(round(x+math.sin(a)*(r-3))),int(round(y-math.cos(a)*(r-3))));v[p[1],p[0]]=(90,80,110)
    for a,l,th in((hr*2*math.pi,r-5,1),(hr*2*math.pi/12,r-9,2)):cv2.line(v,(x,y),(int(round(x+math.sin(a)*l)),int(round(y-math.cos(a)*l))),(200,50,50) if th==1 else (30,24,44),th)
    v[y-1:y+2,x-1:x+2]=(30,24,44)
def ring(v,x,y,r,q,col=AMB,th=2):
    if q<=0:return
    a=int(360*cl(q/.3));cv2.ellipse(v,(x,y),(int(r),int(r)),-90,0,a,INK,th+3);cv2.ellipse(v,(x,y),(int(r),int(r)),-90,0,a,col,th)
def chev(v,x,y,dx,dy,s,col):
    px,py=-dy,dx;P=np.array([(x-dx*s*.6+px*s,y-dy*s*.6+py*s),(x+dx*s*.6,y+dy*s*.6),(x-dx*s*.6-px*s,y-dy*s*.6-py*s)]).round().astype(np.int32);cv2.polylines(v,[P],False,INK,6);cv2.polylines(v,[P],False,col,3)
def tick(v,x,y,q,col=MINT,s=1.):
    if q<=0:return
    P=[(x-8*s,y),(x-2*s,y+7*s),(x+10*s,y-9*s)];k=cl(q*2);a=(lp(P[0][0],P[1][0],k),lp(P[0][1],P[1][1],k));L=[P[0],a]
    if q>.5:k=cl(q*2-1);L.append((lp(P[1][0],P[2][0],k),lp(P[1][1],P[2][1],k)))
    L=[np.array(L).round().astype(np.int32)];cv2.polylines(v,L,False,INK,7);cv2.polylines(v,L,False,col,4)
# ------------------------------------------------ in the car, from the front
_r=np.random.default_rng(6);_ST=[(int(_r.integers(0,300)),int(_r.integers(20,300)),int(_r.integers(10,60)),i%4) for i in range(46)]
_sky=ramp(np.clip(.30+.5*(1-Y/300)+.05*NZ2,0,.99),hx('2a3a6a 3c5690 5a7ab4 88a4d0 b8cbe6 e2ebf6'),.9).astype(np.uint8)
def street(d,sp=1.):
    """what runs past the windows; d = distance travelled in px"""
    im=_sky.copy();c=[(70,92,140),(96,120,168),(232,196,140),(60,110,104)]
    for x,y,w,k in _ST:
        w=int(w*(.4+sp*1.3));a=int((x+d*(1+.4*k))%(W+120))-60;im[y:y+5+k*3,max(0,a):max(0,a+w)]=c[k]
    return im
def carf(o,d=0.,sp=0.):im=o['out'].copy();k=o['hole'];im[k]=street(d,sp)[k];return im
def belly(o):return o['out'].copy()
def dust(im,t,n=16,seed=3,col=(255,250,236)):
    r=np.random.default_rng(seed)
    for i in range(n):x=(r.uniform(0,300)+t*r.uniform(-7,7))%300;y=(r.uniform(0,520)-t*r.uniform(3,12))%520;x,y=int(x),int(y);im[y:y+1+i%2,x:x+1+i%2]=u8(im[y:y+1+i%2,x:x+1+i%2]*.5+np.array(col)*.5)
def breathe(im,t,x0=.0,cy=300,a=1.2):
    """tiny chest rise so nobody freezes: rows shift by a pixel"""
    s=math.sin(t*2.1);
    if abs(s)<.35:return im
    k=int(np.sign(s));o=im.copy();o[cy-90:cy+10]=im[cy-90-k:cy+10-k] if k>0 else im[cy-90-k:cy+10-k];return o
# ------------------------------------------------ x-ray look, from the front
def _gh():
    a=XR['her']['out'].astype(float);g=(a@np.array([.3,.59,.11]))/255.;m=XR['her']['m'];bg=ramp(np.clip(.22+.05*NZ2+.25*np.exp(-(((X-150)/130)**2+((Y-260)/170)**2)),0,.99),hx('060616 0c0c26 14163c 1e2454 2c386e 42558c'),.9).astype(float);gx=np.abs(np.gradient(g,axis=0))+np.abs(np.gradient(g,axis=1));p=ramp(np.clip(g*.62+.10+gx*1.6,0,.99),hx('080c22 0e1636 16244e 1e3668 2a4c84 3e6ca4 6296c6 9cc6e4'),.9).astype(float);o=bg.copy();o[m]=p[m];e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);o[e]=(150,220,250);o[:, ::20]*=.93;o[::20]*=.93;return u8(o)
GHO=_gh()
def _mixin(b,s,a):o=b.copy();k=s['m'];o[k]=u8(b*(1-a)+s['out'].astype(float)*a)[k];return o
XB=_mixin(_mixin(GHO,XR['bone'],.94),XR['gut'],.94)
def xfront(t,lo,soft=0.,hip=0.):
    """lo 0 = belt on the hip bones, 1 = on the soft part"""
    im=XB.copy()
    if soft>0:
        k=XR['gut']['m']&(BB<soft*(.40+.15*math.sin(t*5)));im[k]=u8(im[k]*.45+np.array([255,150,70])*.6)
    if hip>0:
        k=XR['bone']['m']&(np.abs(X-152)>26)&(BB<hip*(.50+.1*math.sin(t*5))*np.clip((Y-225)/40.,0,1)*np.clip((400-Y)/60.,0,1));im[k]=u8(im[k]*.5+np.array([140,255,214])*.55)
    b=XR['belt'][int(round(cl(lo)*8))];m=b['m'];s=np.roll(m,5,0)&~m;im[s]=u8(im[s]*.4);im[m]=b['out'][m];return im
# ------------------------------------------------ the side section
YB_=.208;PY=lambda y:260-(y-.21)*1000;PX=lambda z:150-(z-.022)*1000
def dent(y,k):return .084*k*np.exp(-((y-YB_)/.036)**2)+.012*k*np.exp(-((y-YB_)/.10)**2)
FW=lambda y:np.interp(y,[-.05,.0,.05,.10,.15,.20,.25,.30,.35,.40,.48],[.118,.128,.137,.146,.151,.154,.152,.147,.143,.139,.134]);BW=lambda y:np.interp(y,[-.05,.0,.05,.10,.15,.20,.25,.30,.40,.48],[-.128,-.132,-.134,-.126,-.112,-.103,-.110,-.119,-.131,-.136])
P_SKY=hx('1c2a50 2c4270 425e90 5c7cae 7a9ac8 98b4da b4cae8 ceddf2 e4edf9');P_FAT=hx('6a3a08 9a5e10 c8861c e6ac38 f6ca5c fce28c fff2be');P_MUS=hx('3a0610 5e0e1a 861c24 ae3230 cc4e42 e6705a f69a7c');P_CAV=hx('12060f 1e0a18 2c1022 3c182e 50223a 64304a');P_SKN=hx('64341e 844c2e a2663e bc8254 d29e70 e4ba90')
def _cellt():
    from scipy.spatial import cKDTree
    r=np.random.default_rng(2);P=np.array([(x*9+r.uniform(-3.2,3.2)+(y%2)*4.5,y*8+r.uniform(-2.8,2.8)) for y in range(-2,70) for x in range(-3,36)]);d,i=cKDTree(P).query(np.stack([X.ravel(),Y.ravel()],1),k=2);e=(d[:,1]-d[:,0]).reshape(H,W);sh=((X.ravel()-P[i[:,0],0])*-.06+(Y.ravel()-P[i[:,0],1])*-.07).reshape(H,W);return e,sh+r.uniform(-.08,.08,len(P))[i[:,0]].reshape(H,W)
CE_,CS_=_cellt()
_yb=.21-(np.arange(H)-260)/1000.
def _wall(i):
    k=i/8.;xf=PX(FW(_yb)-dent(_yb,k))[:,None];xb=PX(BW(_yb))[:,None];d=X-xf;b=xb-X;im=ramp(np.clip(.30+.06*NZ2+.28*np.exp(-(((X-20)/60)**2+((Y-262)/150)**2)),0,.99),hx('0e1030 171a46 24295e 343c7a 4a5696 6a78b2'),.9).astype(np.uint8)
    sq=1-.42*k*np.exp(-((_yb-YB_)/.03)**2)[:,None];d=d/sq                             # layers thin out under the belt
    cv=(d>=26)&(b>=20);im[cv]=ramp(np.clip(.34+.10*NZ+.10*NZ2-.0012*(X-60),0,.99),P_CAV,.9).astype(np.uint8)[cv]
    di=np.clip(d,0,60).astype(int);yi=Y.astype(int);ft=np.clip(.62+CS_[yi,di]-.45*(CE_[yi,di]<1.5),0,.99);fr=ramp(ft,P_FAT,.8).astype(np.uint8);ms=ramp(np.clip(.50+.20*np.sin(d*1.9+NZ*.9)+.07*np.sin(Y*.55+NZ)-.05*(d-16)/8,0,.99),P_MUS,.8).astype(np.uint8)
    def lay(q,sgn):
        im_=[(q>=-6)&(q<0),(q>=0)&(q<3),(q>=3)&(q<14),(q>=14)&(q<24),(q>=24)&(q<26)];im[im_[0]]=ramp(np.clip(.62+.16*np.sin(Y*.9)*np.sin(q*2.2)+(.10*q/6 if sgn>0 else -.25),0,.99),P_SKY,.8).astype(np.uint8)[im_[0]];im[im_[1]]=ramp(np.clip(.7-.15*q,0,.99),P_SKN,.8).astype(np.uint8)[im_[1]];im[im_[2]]=fr[im_[2]];im[im_[3]]=ms[im_[3]];im[im_[4]]=(250,190,170)
        for e in(-6,0,3,14,24,26):im[np.abs(q-e)<.5]=(28,8,20)
    lay(d,1);bi=np.clip(b,0,60).astype(int);ft=np.clip(.55+CS_[yi,bi]-.45*(CE_[yi,bi]<1.5),0,.99);fr=ramp(ft,P_FAT,.8).astype(np.uint8);lay(b,-1)
    k_=(b>=14)&(X>PX(-.022))&(b<200)&cv|((b>=14)&(b<20));im[k_]=ramp(np.clip(.40+.18*np.sin((X+Y*.22)*1.1+NZ)+.05*NZ2,0,.99),P_MUS[:5],.8).astype(np.uint8)[k_]
    s=SEC['b'][i];m=s['m']&(d>27)&(b>3);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o&~m&(d>26)&(b>14)]=(20,6,18);im[m]=s['im'][m];l=SEC['l'][i];ml=l['m']&(d>27);sh=np.roll(np.roll(ml,4,0),4,1)&~ml&(d>27);im[sh]=u8(im[sh]*.45);im[ml]=l['im'][ml]
    # belt on the outside of the dress
    ys=np.arange(int(PY(YB_+.027)),int(PY(YB_-.027)));bl=np.zeros((H,W),bool);dd=X-(xf-6)
    k_=(dd<=0)&(dd>-9)&(Y>=ys[0])&(Y<ys[-1]);bl|=k_;im[cv2.dilate(k_.astype(np.uint8),np.ones((3,3)))>0]=INK;im[k_]=ramp(np.clip(.55+.18*np.sin(Y*1.25)-.03*dd*0+.25*(dd<-6),0,.99),hx('2c2630 403844 584e5c 746876 948896 b4a8b4 d2c8d0 ece4ea'),.8).astype(np.uint8)[k_];z=k_&((np.abs(Y-ys[0]-7)<1.2)|(np.abs(Y-ys[-1]+7)<1.2));im[z]=(248,120,62)
    return im,ml,bl
WALL=[_wall(i) for i in range(9)]
def section(t,k,hot=None):
    """k 0..1 squeeze, tiny breathing; hot in ('belt','spine','loop')"""
    i=int(round(cl(k)*8));im,ml,bl=WALL[i];im=im.copy();a=.42+.14*math.sin(t*5)
    if hot=='belt':q=cv2.dilate(bl.astype(np.uint8),np.ones((5,5)))>0;e=q&~bl;im[e]=AMB
    if hot=='spine':q=SEC['b'][i]['m']&(X>PX(-.004))&(X<PX(-.10))&(Y<PY(.165));e=q&(BB<a);im[e]=u8(im[e]*.55+np.array([150,230,255])*.45)
    if hot=='loop':e=ml&(BB<a*.8);im[e]=u8(im[e]*.6+np.array([255,226,120])*.42)
    r=np.random.default_rng(11)                       # moisture drifting in the gap
    for j in range(14):
        y=int((r.uniform(60,470)+t*r.uniform(3,9))%430+40);x=int(PX(FW(.21-(y-260)/1000)-dent(.21-(y-260)/1000,k))+30+r.uniform(4,70)+3*math.sin(t+j))
        if 0<x<200:im[y,x]=(240,190,170)
    return im
# ------------------------------------------------ the closed loop
_cb=ramp(np.clip(.26+.10*NZ2+.05*NZ+.30*np.exp(-(((X-150)/120)**2+((Y-290)/150)**2)),0,.99),hx('10061a 1c0c2a 2c143c 401e4e 5a2c60 783e70'),.9).astype(np.uint8)
def _belt2(im,y,t):
    """belt edge pinching the neck of the loop"""
    k=(np.abs(Y-y)<17);e=np.abs(Y-y)<19;im[e]=INK;c=ramp(np.clip(.52+.13*np.sin(X*1.25)+.10*np.sin(Y*1.1)-.008*(Y-y),0,.99),hx('2c2630 403844 584e5c 746876 948896 b4a8b4 d2c8d0 ece4ea'),.8).astype(np.uint8);im[k]=c[k];z=k&(np.abs(np.abs(Y-y)-10)<1.2);im[z]=(248,120,62)
HOLE=(26,-6)
def closed(t,s,split=0.,leak=0.,belt=1.,ts=0.):
    im=_cb.copy();i=int(round(cl(s)*8));d=CLO[i];m=d['m'];jx=int(round(1.2*math.sin(t*37)*max(0,s-.75)*4*(split<=0)))
    sh=np.roll(np.roll(m,7,0),6,1)&~m;im[sh]=u8(im[sh]*.5)
    if s>.15:                                         # pressure glow behind the wall
        q=np.exp(-(((X-150)/118)**2+((Y-262)/128)**2)**2)*s*(.62+.10*math.sin(t*6));k=(BB<q*.8)&~m;im[k]=u8(im[k]*.45+np.array([255,90,60])*.55)
    im2=im;kk=m;im2[kk]=d['im'][kk]
    if s>.2:
        k=m&(Y>180)&(BB<.30*s);im2[k]=u8(im2[k]*.6+np.array([255,236,200])*.42)
    hx_,hy_=d['apex'][0]+HOLE[0],d['apex'][1]+HOLE[1]
    if split>0:
        r=np.hypot((X-hx_)*.9,(Y-hy_));an=np.arctan2(Y-hy_,X-hx_);R=7.5*split*(1+.16*np.sin(an*3+1)+.10*np.sin(an*7+2));k=(r<R*1.75)&m;im2[k]=u8(im2[k]*.55+np.array([150,20,50])*.45);k=r<R*1.35;im2[k]=(255,196,176);k=r<R;im2[k]=(44,6,26);k=r<R*.55;im2[k]=(18,2,14)
    if leak>0:
        rg=np.random.default_rng(8)
        for j in range(26):
            f=rg.uniform(.45,.8);p=((t-ts)*f+j*.137)
            if p<0 or (t-ts)<j*.10*(2-leak):continue
            p=p%1;a=rg.uniform(.45,1.75);x=hx_+math.cos(a)*(8+p*52)*1.0+3*math.sin(t*2+j);y=hy_+math.sin(a)*p*50+p*p*85;rr=1.6+2.4*(1-abs(p-.45));c=(255,238,186);cv2.circle(im2,(int(x),int(y)),int(rr+1.4),(96,58,40),-1);cv2.circle(im2,(int(x),int(y)),int(rr),c,-1);im2[min(H-1,int(y)-1),min(W-1,int(x)-1)]=(255,255,244)
    if belt>0:_belt2(im2,int(lp(60,114,belt)),t)
    return np.roll(im2,jx,1),(hx_,hy_)
# ------------------------------------------------ people with the mark
PG=ramp(np.clip(.38+.05*NZ2+.26*np.exp(-(((X-150)/150)**2+((Y-230)/170)**2)),0,.99),hx('0c2430 123644 1c4c5a 286672 3a828a 58a0a2'),.9).astype(np.uint8)
for _y in(188,346):PG[_y:_y+4]=(12,30,40);PG[_y+4:_y+10]=u8(PG[_y+4:_y+10]*.7)
HIT=5
def eight(t,t0,tl):
    im=PG.copy();k2=ss(t,tl,tl+.3)
    for i,p in enumerate(PPL):
        q=ss(t,t0+i*.055,t0+i*.055+.16)
        if q<=0:continue
        cx=61+(i%4)*59;y0=(46 if i<4 else 204)+int((1-q)*18);a=p['out'].copy();mk_=p['mk'];a=mark(a,mk_,1.);m=p['m'];x0=cx-33;j=int(round(math.sin(t*2+i)*.6));lit=i==HIT
        if lit and k2>0:
            g=np.exp(-(((X-cx)/42)**2+((Y-(y0+70))/80)**2)**2)*k2*(.75+.1*math.sin(t*6));k=BB<g;im[k]=u8(im[k]*.3+np.array([255,120,56])*.7)
        if not lit:a=u8(a*(1-.50*k2)+np.array([14,34,46])*.50*k2)
        yy=slice(y0+j,y0+j+150);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[yy,x0:x0+66][o]=INK;im[yy,x0:x0+66][m]=a[m]
        if lit and k2>0:
            ys,xs=np.nonzero(mk_>.5);bx,by=x0+int(xs.mean()),y0+j+int(ys.mean());cv2.circle(im,(bx,by),int(13+1.5*math.sin(t*7)),INK,5);cv2.circle(im,(bx,by),int(13+1.5*math.sin(t*7)),(255,236,130),2)
    return im
# ------------------------------------------------ scan
def ctview(t,scan=1.,z=1.):
    s=.31*z;A=np.array([[1/s,0,480-VW/2/s],[0,1/s,372-196/s]],np.float32);g=cv2.warpAffine(CTS,A,(VW,VH),flags=cv2.INTER_AREA|cv2.WARP_INVERSE_MAP,borderValue=.03);v=ramp(np.clip(g*.95+.02,0,.99),hx('04060c 0a1018 121c28 1e2e3e 304656 4a6474 6c8894 94aeb4 bed2d2 e4f0ee ffffff'),.9).astype(np.uint8)
    if scan<1:y=int(60+270*scan);v[y:]=u8(v[y:]*.12);v[max(0,y-2):y+2]=(120,240,220)
    for x,y,a,b in((16,54,1,1),(VW-17,54,-1,1),(16,340,1,-1),(VW-17,340,-1,-1)):cv2.line(v,(x,y),(x+14*a,y),(90,200,190),2);cv2.line(v,(x,y),(x,y+14*b),(90,200,190),2)
    return v
def _icon(i,sc=.27):
    d=CLO[i];a=cv2.resize(d['im'],None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA);m=cv2.resize(d['m'].astype(np.float32),None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA)>.5;return a[:int(520*sc*.93)],m[:int(520*sc*.93)]
ICO=_icon(4)
SB=ramp(np.clip(.26+.04*NZ2+.20*np.exp(-(((X-150)/140)**2+((Y-210)/150)**2)),0,.99),hx('060a14 0c1424 142236 1e344a 2c4a62 40667c'),.9).astype(np.uint8);SB[:, ::15]=u8(SB[:, ::15]*.82);SB[::15]=u8(SB[::15]*.82)
POS=[(82,130),(218,130),(82,268),(218,268),(150,199)];POS=[(70,122),(150,122),(230,122),(108,264),(192,264)];MISS=3
def five(t,t0,t1,tm):
    """a beam runs down; four light up, one stays dark and slides past"""
    im=SB.copy();u=cl((t-t0)/(t1-t0));by=int(lp(46,350,u));a,m=ICO;h,w=m.shape
    for i,(x,y) in enumerate(POS):
        f=by>y+6;q=cl((by-y-6)/22.);miss=i==MISS;dx=0
        if miss:dx=-0;g=u8(a*.40+np.array([20,34,56])*.45)
        else:g=u8(a*lp(.52,1.,q)+np.array([10,20,34])*(1-q)*.6)
        y0=y-h//2+int(round(1.4*math.sin(t*2.4+i)));x0=x-w//2+dx;o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0
        if miss and t>tm:
            k=(np.hypot(X-x,Y-y)<58+3*math.sin(t*6))&(BB<.42*ss(t,tm,tm+.25));im[k]=u8(im[k]*.4+np.array([240,50,70])*.6)
        im[y0:y0+h,x0:x0+w][o]=(6,8,18);im[y0:y0+h,x0:x0+w][m]=g[m]
        hx0,hy0=x+7,y+h//2-20+int(round(1.4*math.sin(t*2.4+i)));cv2.circle(im,(hx0,hy0),4,(30,6,20),-1);cv2.circle(im,(hx0,hy0),4,(255,210,180),1)
        if f and not miss:cv2.circle(im,(x+27,y-36),11,INK,-1);cv2.circle(im,(x+27,y-36),9,(24,120,100),-1);tick(im,x+26,y-36,q,(230,255,240),.55)
    if 0<u<1:im[by-1:by+2]=(150,255,236);k=(np.abs(Y-by)<14)&(BB<.4*(1-np.abs(Y-by)/14));im[k]=u8(im[k]*.6+np.array([90,230,220])*.4)
    return im
def rewind(v,t,k):
    """old tape running back: torn rows and lines, no flicker"""
    o=v.copy()
    for j in range(3):
        y=int((VH-(t*330+j*170)%(VH+60)));
        for r in range(max(0,y),min(VH,y+26)):s=int(9*math.sin((r-y)*.5)*k);o[r]=np.roll(v[r],s,0);
        if 0<y<VH-3:o[y:y+2]=u8(o[y:y+2]*.5+np.array([210,220,255])*.45)
    o=u8(o*np.array([.86,.92,1.08]));o[1::4]=u8(o[1::4]*.86);return o
def pman(f,h=0):return f
