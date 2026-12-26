"""roof tank: dinner table, the building in section, one follicle as a tank, the heart's receptors"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/rooftank']
from kit import *
HERE='/home/claude/px/vid/rooftank/';A=pickle.load(open(HERE+'a/m.pkl','rb'));X,Y=X_,Y_;LG=np.array([.3,.59,.11]);INK=(18,8,24)
def cache(f,fn):
    p=HERE+'a/c_'+f+'.pkl'
    if os.path.exists(p) and os.path.getmtime(p)>os.path.getmtime(HERE+'scen.py'):return pickle.load(open(p,'rb'))
    r=fn();pickle.dump(r,open(p,'wb'));return r
BB=lambda h,w:np.tile(B8,(h//8+1,w//8+1))[:h,:w]
DZ=BB(H,W)+.5
u8=lambda a:np.clip(a,0,255).astype(np.uint8)
def P(v,p,d=.8):
    p=hx(p) if isinstance(p,str) else p;return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+BB(*v.shape)*d),0,len(p)-1).astype(int)].astype(np.uint8)
def pt(im,k,v,p,d=.8):im[k]=P(v,p,d)[k]
def out(im,k,c=INK,n=3):e=cv2.dilate(k.astype(np.uint8),np.ones((n,n)))>0;im[e&~k]=c
def spr(im,a,m,x,y,sc=1.,rot=0.,sh=0,al=None,tint=None,ol=False):
    h,w=m.shape;M_=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);M_[0,2]+=x-w/2;M_[1,2]+=y-h/2;s=(im.shape[1],im.shape[0]);aa=cv2.warpAffine(a,M_,s,flags=0);mm=cv2.warpAffine(m.astype(np.uint8),M_,s,flags=0)>0
    if al is not None:mm&=BB(*mm.shape)+.5<al
    if sh:q=np.roll(np.roll(mm,sh,0),int(sh*.8),1)&~mm;q[:sh]=0;q[:,:int(sh*.8)]=0;im[q]=(im[q]*.5).astype(np.uint8)
    if ol:out(im,mm)
    if tint is not None:aa=u8(aa*(1-tint[1])+np.array(tint[0])*tint[1])
    im[mm]=aa[mm];return mm
def _ball(r,p,l=(50,20,10)):n=int(r+3);a=np.zeros((2*n+1,2*n+1,3),np.uint8);M.blob(a,n,n,r,r,hx(p),l);return a,a.any(-1)
GOLD={r:_ball(r,'7a3e06 b87410 eeb02c ffdc6a fff6c4 ffffff') for r in(2,3,4,5,6)};SIG={r:_ball(r,'6a1008 b02a10 f0601c ffa040 ffdc90 ffffff',(40,6,8)) for r in(4,5,6,8)}
def bl(im,S_,r,x,y):
    a,m=S_[r];n=m.shape[0]//2;x,y=int(round(x))-n,int(round(y))-n;h,w=im.shape[:2];x0,y0,x1,y1=max(0,x),max(0,y),min(w,x+2*n+1),min(h,y+2*n+1)
    if x1>x0 and y1>y0:q=m[y0-y:y1-y,x0-x:x1-x];im[y0:y1,x0:x1][q]=a[y0-y:y1-y,x0-x:x1-x][q]
R5=np.random.default_rng(4).random((300,5))
def motes(im,t,n=20,col=(255,214,150)):
    for a,b,c,d,e in R5[:n]:
        x,y=int((a*W+t*(4+8*c))%W),int((b*H-t*5*(.4+c))%H)
        if math.sin(t*2+d*20)>-.3:im[y,x]=u8(im[y,x]*.4+np.array(col)*.6)
def pipe(im,pts,r,pal,line=INK):
    h,w=im.shape[:2];pts=np.array(pts,float);x0,x1=int(max(0,pts[:,0].min()-r-4)),int(min(w,pts[:,0].max()+r+5));y0,y1=int(max(0,pts[:,1].min()-r-4)),int(min(h,pts[:,1].max()+r+5))
    yy,xx=np.mgrid[y0:y1,x0:x1].astype(float);best=np.full(xx.shape,1e9);sg=np.zeros(xx.shape)
    for a,b in zip(pts,pts[1:]):
        d=b-a;L=max(1e-6,d@d);u=np.clip(((xx-a[0])*d[0]+(yy-a[1])*d[1])/L,0,1);ex,ey=xx-a[0]-u*d[0],yy-a[1]-u*d[1];q=np.hypot(ex,ey);k=q<best;best[k]=q[k];sg[k]=((ex+ey)*.72)[k]
    z=im[y0:y1,x0:x1];z[best<r+2]=line;k=best<r;v=np.clip(.62-.42*sg/r-.25*(best/r)**3+.25*np.exp(-((sg/r+.45)/.18)**2),0,.99);z[k]=P(v,pal)[k]
STEEL='1c2438 38465e 5c6e88 8a9cb4 b8c8d8 e2ecf4 ffffff';COPR='3a1410 6a2a18 a04c26 cc7a3c eeaa62 fcd8a0 fff4dc'
def wheel(im,x,y,r,a,on=0.):
    """red hand wheel of the valve"""
    pal=hx('4a0610 8a1020 cc2230 f04c48 ff9a88')
    for th,c in((8,INK),(5,pal[2]),(2,pal[3])):cv2.circle(im,(int(x),int(y)),int(r),tuple(map(int,c)),th)
    for i in range(5):
        q=a+i*math.tau/5;p=(int(x+math.cos(q)*r),int(y+math.sin(q)*r))
        for th,c in((6,INK),(4,pal[1]),(2,pal[3])):cv2.line(im,(int(x),int(y)),p,tuple(map(int,c)),th)
    cv2.circle(im,(int(x),int(y)),7,INK,-1);cv2.circle(im,(int(x),int(y)),5,(250,210,110),-1);cv2.ellipse(im,(int(x),int(y)),(int(r),int(r)),0,200,280,(255,190,180),2)
# ------------------------------------------------------------- dinner table
def _sky(w,h,hz,night):
    y,x=np.mgrid[0:h,0:w].astype(float);v=np.clip(y/hz,0,1);a=P(np.clip(v*.96,0,.99),'06081e 0a1030 121a48 1c2860 2a3a7a 3a4e90' if night else '1a1448 34206a 5e2e80 943e86 cc5676 f07c58 ffac54 ffd77e',1.);r=np.random.default_rng(3)
    for i in range(int(w*h/(900 if night else 2600))):
        yy,xx=int(r.random()*hz*.6),int(r.random()*w);a[yy,xx]=(236,232,255)
    return a
def _city(a,hz,night,seed=2,s=1.):
    h,w=a.shape[:2];r=np.random.default_rng(seed)
    for lay,(col,hh) in enumerate((((96,46,112) if not night else (18,24,66),70),((50,26,84) if not night else (10,14,44),44))):
        x=-6
        while x<w:
            ww=int(r.integers(16,34)*s);t=int(hz-r.integers(int(hh*.35),hh)*s);a[t:hz,max(0,x):x+ww]=col
            if r.random()<.6:                                          # little tanks on other roofs
                q=x+ww//2;tw=int(5*s);a[max(0,t-int(9*s)):t-int(2*s),max(0,q-tw):max(0,q+tw)]=u8(np.array(col)*1.25);a[max(0,t-int(2*s)):t,max(0,q-tw+1):max(0,q-tw+2)]=col;a[max(0,t-int(2*s)):t,max(0,q+tw-2):max(0,q+tw-1)]=col
            for yy in range(t+4,hz-3,6):
                for xx in range(x+3,x+ww-3,6):
                    if 0<=xx<w-2 and r.random()<(.5 if lay else .35):a[yy:yy+3,xx:xx+2]=(255,206,110)
            x+=ww+int(r.integers(0,5))
def _dining(night):
    im=np.zeros((H,W,3),np.uint8);n=noise(H,W,14,3);n2=noise(H,W,2,5);lamp=np.exp(-(((X-206)/120)**2+((Y-70)/150)**2))
    pt(im,Y>-1,np.clip(.26+.46*lamp*(1-.35*night)+.04*n+.02*n2+.05*(np.abs((X+Y)%36-18)<1.2)+.05*(np.abs((X-Y)%36-18)<1.2),0,.99),'0e1a2c 14304a 1c4a62 2c6a7a 4a8e92 7cb4a4 b8d8b4')
    s=_sky(116,190,150,night);_city(s,166,night,2,1.);s[166:]=(24,14,44);im[36:226,18:134]=s
    fr=((np.abs(X-18)<5)|(np.abs(X-134)<5)|(np.abs(X-76)<2.5))&(Y>30)&(Y<232)|((np.abs(Y-34)<5)|(np.abs(Y-229)<5))&(X>12)&(X<140);pt(im,fr,.55+.1*n-.002*(X-60),'2a1420 5a3428 8c5c3c bc8a58 e2ba80 f8e2b0');out(im,fr)
    k=(Y>-1)&(Y<46)&(np.abs(X-206)<2);im[k]=INK;k=(Y>44)&(Y<78)&(np.abs(X-206)<14+(Y-44)*.9);pt(im,k,.78-.35*(X-206)/44*1.-.1*(Y-60)/20,'7a2410 c0501c f0902c ffc85a ffeea8 fffbe0');out(im,k);k=(((X-206)/42)**2+((Y-79)/6)**2)<1;im[k]=(255,250,214)
    ty=286;k=Y>ty;D=np.maximum(Y-ty+58,1);uu=(X-150)/D*100;zz=9000/D;a_=np.floor(uu/20)%2;b_=np.floor(zz/20)%2;lz=.30*np.exp(-(((X-196)/110)**2+((Y-370)/80)**2))
    v=.60-.13*a_-.13*b_+.02*n2+lz-(.12 if night else 0);pt(im,k,np.clip(v,0,.99),'3a1030 6a1a3a a02e44 cc5454 e88a72 f8c4a0 fff0d8',.7);im[(Y>ty-3)&(Y<=ty)]=(40,10,34);im[(Y>ty)&(Y<ty+2)]=(255,210,170);return im
DIN=cache('din',lambda:[_dining(0),_dining(1)])
def ell(im,cx,cy,a,b,v0,pal,olc=INK):
    d=((X-cx)/a)**2+((Y-cy)/b)**2;k=d<1;out(im,k,olc);pt(im,k,np.clip(v0-.16*(X-cx)/a-.10*(Y-cy)/b,0,.99),pal);return d
WHT='56588a 8488b4 b0b6d4 d6dcea f2f4fa ffffff'
def saucer(im,x,y):
    k=(((X-x-10)/88)**2+((Y-y-10)/30)**2)<1;im[k]=(im[k]*.5).astype(np.uint8);d=ell(im,x,y,84,28,.74,WHT);k=(d>.72)&(d<.84);pt(im,k,.5-.2*(X-x)/84,'14286a 2a50a8 4c84dc 9cc8ff');k=(d<.44)&(d>.38);im[k]=(150,158,196)
def blister(im,x,y,full=5,sc=1.):
    """flat strip lying on the cloth, plain tablets; pockets from the left are empty"""
    c=[(-46,-8),(38,-20),(54,14),(-34,28)];q=np.array([(x+a*sc,y+b*sc) for a,b in c]);kk=np.zeros((H,W),np.uint8);cv2.fillPoly(kk,[(q+[6,7]).astype(np.int32)],1);im[kk>0]=(im[kk>0]*.5).astype(np.uint8);kk[:]=0;cv2.fillPoly(kk,[q.astype(np.int32)],1);k=kk>0;out(im,k);pt(im,k,.60+.12*np.sin((X+Y)*.22)-.002*(X-x),'3a4260 6a7898 9caac4 ccd6e6 f0f6fc')
    for i in range(6):
        r,cc=divmod(i,3);u=(cc+.5)/3;w=(r+.5)/2;a=q[0]*(1-u)+q[1]*u;b=q[3]*(1-u)+q[2]*u;p=a*(1-w)+b*w;px,py=int(p[0]),int(p[1])
        cv2.ellipse(im,(px,py),(int(11*sc),int(7*sc)),-8,0,360,INK,-1)
        if i>=6-full:cv2.ellipse(im,(px,py),(int(10*sc),int(6*sc)),-8,0,360,(206,212,232),-1);cv2.ellipse(im,(px,py-1),(int(8*sc),int(4*sc)),-8,0,360,(255,255,255),-1)
        else:cv2.ellipse(im,(px,py),(int(10*sc),int(6*sc)),-8,0,360,(70,76,104),-1);cv2.line(im,(px-6,py-2),(px+1,py+2),(16,18,34),2);cv2.line(im,(px+1,py+2),(px+6,py-1),(16,18,34),2);cv2.line(im,(px-5,py+3),(px+1,py+2),(214,222,238),1)
def glass(im,t,x,y,shk,sc=.9):
    """hand and tea glass; x,y = foot of the glass"""
    jx=shk*(3.6*math.sin(t*57)+2.2*math.sin(t*83+1));jy=-abs(shk*(5.5*math.sin(t*36)+2*math.sin(t*61)));ro=shk*3.4*math.sin(t*51+.6);a,m=A['cup'];a=a.copy()
    if shk>.05 or 1:                                                  # the tea rocks in the glass
        k=A['tea'];yy,xx=np.nonzero(k);w=.55+.22*np.sin((xx-152)/9.+t*(6+34*shk))*(.3+shk)*.6+.10*np.sin(yy*.6+t*4)-.1*(yy-178)/25;p=hx('6a140c 9c2c10 cc5418 ee8a34 ffc468 fff0c0');a[yy,xx]=p[np.clip(np.floor(w*6+(B8[yy%8,xx%8])*.8),0,5).astype(int)]
    X0,Y0=x+(220-152)*sc+jx,y-(346-220)*sc+jy;sh=(((X-x-14)/66)**2+((Y-y-6)/17)**2)<1;im[sh]=(im[sh]*.6).astype(np.uint8);spr(im,a,m,X0,Y0,sc,ro,8,ol=True)
    for i in range(int(t*16) if shk>.3 else 0):                       # drops over the rim
        z=np.random.default_rng(i);q=t-i/16.-.05
        if 0<q<.6:
            sd=1 if i%2 else -1;px=x+sd*z.uniform(14,60)+sd*z.uniform(10,70)*q;py=y-178*sc-z.uniform(70,170)*q+560*q*q
            if 4<py<H-6 and 4<px<W-6:cv2.circle(im,(int(px),int(py)),3,INK,-1);cv2.circle(im,(int(px),int(py)),2,(232,112,36),-1);im[int(py)-1,int(px)-1]=(255,226,170)
    return X0,Y0
def table(t,shk=1.,night=0,lift=0.,full=5,dish=True):
    im=DIN[night].copy();motes(im,t)
    if dish:
        a,m=A['soup']['im'],A['soup']['m'];spr(im,a,m,60,316,96/m.shape[1]*1.25,0,5)
        for i in range(3):
            for j in range(26):
                yy=int(296-j*2-((t*16+i*9)%8));xx=int(44+i*14+4*math.sin(j*.3+t*2.4+i));im[yy,xx]=u8(im[yy,xx]*.6+np.array([250,236,220])*.4)
    saucer(im,176,404);blister(im,62,404,full);glass(im,t,176,398-lift,shk);return im
CLO=P(np.clip(.46-.11*(np.floor((X+Y*.25)/52)%2)-.11*(np.floor((Y-X*.25)/52)%2)+.03*noise(H,W,2,5)+.05*noise(H,W,14,3)+.18*np.exp(-(((X-120)/130)**2+((Y-190)/160)**2)),0,.99),'2a0a28 541430 862640 b44450 dc766a f4b094 ffe6cc',.8)
def blistershot(t,t0):
    im=CLO.copy();z=1+.03*math.sin(t*2);blister(im,140,236,5,2.5*z);motes(im,t);return im
# ------------------------------------------------------------- him
def man(t,st='worry',bg=None,y0=26,cupx=None,shk=1.,night=0,blink=True):
    im=(DIN[night] if bg is None else bg).copy();motes(im,t)
    if blink and (t*.37+.2)%1>.955:st={'worry':'worryb','calm':'calmb'}.get(st,st)
    a=A['man'][st];m=A['mm'];b=int(round(1.3*math.sin(t*2.4)))+y0;q=np.zeros((H,W),bool);p=np.zeros((H,W,3),np.uint8);n=H-b;q[b:]=m[:n,40:340];p[b:]=a[:n,40:340]
    if night:p=u8(p*np.array([.86,.84,1.0]))
    s=np.roll(np.roll(q,9,1),6,0)&~q;im[s]=(im[s]*.55).astype(np.uint8);out(im,q);im[q]=p[q]
    if cupx is not None:glass(im,t,cupx,452,shk,.62)
    return im
def _ghost():
    im=bgd('060a22 0c1438 142250 1e326a 2c4886 3e62a2',4,(150,260,150)).astype(np.uint8);a=A['man']['calm'];m=A['mm'];q=np.zeros((H,W),bool);p=np.zeros((H,W,3),np.uint8);q[10:]=m[:510,40:340];p[10:]=a[:510,40:340];g=(p@LG)/255.;out(im,q,(150,214,255));k=q;im[k]=P(np.clip(g*.75+.04,0,.99),'081030 10225a 1c3c86 2e5cac 4a82cc 7cb0e4 b6dcf6')[k];return im
GHO=cache('gho',_ghost)
def _gthy():
    a,m=A['thy'][:2];a=a.astype(float);g=(a@LG)/255.;blue=a[...,2]>a[...,0]*.95;o=P(np.clip(g*1.35-.02,0,.99),'4a1404 8a3408 c4640e ee9c24 ffc850 ffe898 fffbe0');o[blue]=a[blue].astype(np.uint8);return o
GTHY=cache('gthy',_gthy)
def neckbase():
    im=bgd('0a0820 140e36 20184e 30246a 443488',5,(150,250,150)).astype(np.uint8);b,m=A['neck'][:2];im[m]=u8(b[m]*np.array([.80,.80,.95]));return im
NKB=cache('nkb',neckbase)
def neckin(t,k=1.,bead=1.):
    im=NKB.copy();m=A['thy'][1];p=.5+.5*math.sin(t*5);im[m]=u8(GTHY*(1+.10*p))[m];motes(im,t,26,(200,190,255))
    for i in range(int(18*bead)):                                    # stored hormone still leaving, into the veins
        a,b,c,d,e=R5[40+i];u=(t*.42+a)%1;s=1 if b>.5 else -1;x=150+s*lp(20+34*c,112,u**.8);y=lp(270+60*d,205-40*e,u)-14*math.sin(u*3.1);bl(im,GOLD,3 if u<.8 else 2,x,y)
    return im
def ghost(t,k):
    im=GHO.copy();a,m=GTHY,A['thy'][1];s=.40;gl=np.hypot(X-150,(Y-346)*1.1);z=(gl<70)&(DZ<.7*np.clip(1-gl/70,0,1)*(1+.3*math.sin(t*5)));im[z]=(255,190,80);m=m.copy();m[:172]=False;m[392:]=False;spr(im,a,m,151,331,s*k,0,ol=True);motes(im,t,24,(170,220,255));return im
# ------------------------------------------------------------- the building in section
TH_=1010
def _build(night):
    h=TH_;y,x=np.mgrid[0:h,0:W].astype(float);im=np.zeros((h,W,3),np.uint8);s=_sky(W,520,430,night);im[:520]=s;_city(im,470,night,7,1.5);n=noise(h,W,10,5);n2=noise(h,W,2,6)
    if night:d=np.hypot(x-236,y-52);im[d<17]=(246,240,210);im[(np.hypot(x-229,y-47)<15)]=im[20,20]
    def tx(k,v,p,d=.8):im[k]=P(np.clip(v+0*x,0,.99),p,d)[k]
    WL='2a1a34 4a2e48 74505a a47c70 cca88a eed2aa fcecd0' if not night else '0e1030 1a2048 2c3664 444f82 6270a0 8a98c0 b8c4de'
    k=(y>424);tx(k,.52+.05*n+.03*n2-.12*(x-150)/150+.10*((y%14)<1.5),WL);k=(y>404)&(y<430);tx(k,.72-.2*(x-150)/150+.03*n2,WL);im[(np.abs(y-404)<1.5)|(np.abs(y-430)<1.5)]=INK
    for i,(a,b,p) in enumerate(((468,690,'0e2c3a 14485a 1f6c7a 3a949a 6cbcb4 aadcca e0f4e2'),(730,1000,'3a1c10 6a3818 a05e28 d08c44 ecb870 fadca4 fff4d8'))):
        k=(x>22)&(x<278)&(y>a)&(y<b);lt=.34*np.exp(-(((x-110)/90)**2+((y-a-40)/110)**2));v=.40+lt+.04*n+.02*n2;t_=((x%26)<1.4)|(((y-a)%26)<1.4);tx(k,v-.10*t_-(.10 if night else 0),p);out(im,k,INK,5)
        fl=k&(y>b-26);tx(fl,.45+.1*(np.floor(x/20)%2)+.02*n2,'2a1424 54283a 8a4a4c bc7c64 e4b48c');im[k&(np.abs(y-b+26)<1.5)]=INK
        k=(np.abs(x-110)<3)&(y>a)&(y<a+18);im[k]=INK;k=(((x-110)/18)**2+((y-a-22)/9)**2)<1;im[k]=(255,240,180);out(im,k)
    # tank legs and base, tank in section
    for lx in(74,128,182,236):pipe(im,[(lx,330),(lx,404)],4,STEEL)
    pipe(im,[(74,398),(128,340)],2,STEEL);pipe(im,[(236,398),(182,340)],2,STEEL);k=(x>54)&(x<256)&(y>326)&(y<338);tx(k,.6-.3*(x-150)/110,STEEL);out(im,k)
    tnk=(x>62)&(x<248)&(y>118)&(y<326)&~((np.abs(x-155)>93-14)&(y<118+14)&(np.hypot(np.abs(x-155)-79,y-132)>14));tx(tnk,.70-.30*(x-155)/93+.04*n+.06*np.sin(y*.45),'3a2a4a 6a5672 9a88a0 c8bac4 e8e0de fffaf0' if not night else '141a3a 28325c 46547e 6c7ca4 98a8c6 c6d2e4');out(im,tnk,INK,5)
    lid=(np.abs(x-155)<34)&(y>104)&(y<120);tx(lid,.6-.3*(x-155)/34,STEEL);out(im,lid);ins=(x>76)&(x<234)&(y>134)&(y<314);im[ins]=P(np.clip(.30-.12*(x-155)/80+.03*n,0,.99),'06101e 0c2036 143450 1e4a68 2e6480')[ins];out(im,ins)
    IN='0e2a1a 1a5232 2c8250 54b478 96dca8 dcf8e0'
    pipe(im,[(34,TH_),(34,92),(108,92),(108,150)],7,IN);k=(np.abs(x-108)<10)&(np.abs(y-151)<4);tx(k,.6-.03*(x-108),IN);out(im,k)
    pipe(im,[(214,312),(214,366),(262,366),(262,820),(190,820),(190,834)],7,COPR);pipe(im,[(262,560),(190,560),(190,574)],7,COPR)
    # basins with their taps
    for by in(612,872):
        k=(((x-176)/62)**2+((y-by)/46)**2<1)&(y>by);tx(k,.72-.35*(x-176)/62-.3*(y-by)/46,WHT);out(im,k);k=(np.abs(x-176)<68)&(np.abs(y-by)<6);tx(k,.8-.3*(x-176)/68,WHT);out(im,k);k=(((x-176)/50)**2+((y-by+1)/4)**2)<1;im[k]=(60,110,150)
        pipe(im,[(214,by-48),(176,by-48),(176,by-32)],5,STEEL);k=(np.abs(x-176)<8)&(np.abs(y-by+31)<3);tx(k,.7,STEEL);out(im,k);pipe(im,[(198,by-58),(198,by-48)],3,STEEL);pipe(im,[(188,by-60),(208,by-60)],3,STEEL)
        pipe(im,[(176,by+44),(176,by+(52 if by<700 else 100))],6,STEEL)
    k=(x>40)&(x<104)&(y>612)&(y<664);tx(k,.55+.05*n-.2*(x-70)/40,'3a1040 6a2468 a04490 d078b4 f4b4d4');out(im,k)
    k=(((x-72)/26)**2+((y-600)/14)**2)<1;tx(k,.7-.02*(x-72),'aa8060 d8b088 f4dcb4 fff6e0');out(im,k)                      # towel on a stool
    k=(x>40)&(x<104)&(y>880)&(y<974);tx(k,.5-.2*(x-70)/40+.03*n,'0c2a4a 184a7a 2c74ac 5aa4d4 a0d4f0');out(im,k);k=(x>40)&(x<104)&(np.abs(y-920)<1.2);im[k]=INK;im[(np.hypot(x-94,y-908)<3)|(np.hypot(x-94,y-934)<3)]=(255,230,150)
    k=(np.abs(x-72)<17)&(y>846)&(y<880);tx(k,.6-.03*(x-72),STEEL);out(im,k);pipe(im,[(88,856),(98,848)],3,STEEL)                 # kettle on a cupboard
    return im
BLD=cache('bld',lambda:[_build(0),_build(1)])
SURF=lambda t:1.6*math.sin(t*3)
def wat(im,k,v):p=hx('062a5e 0c4c94 1a78c4 3aa8e4 7cd8f8 d4f8ff');yy,xx=np.nonzero(k);im[yy,xx]=p[np.clip(np.floor(v*6+B8[yy%8,xx%8]*.8),0,5).astype(int)]
def stream(im,t,x,y0,y1,w,f,top=0):
    """falling water; f 1 full .. .1 single drops"""
    if f<=0 or y1<=y0:return
    if f<.35:
        for j in range(2):
            u=((t*(1.0+f*2)+j*.5)%1);yy=int(y0+(y1-y0)*max(0,(u-.35)/.65)**2);r=2 if u>.35 else 1
            if 4<yy<im.shape[0]-4:cv2.ellipse(im,(int(x),yy),(3,4),0,0,360,INK,-1);cv2.ellipse(im,(int(x),yy),(2,3),0,0,360,(110,206,246),-1);im[yy-1,int(x)-1]=(240,255,255)
        return
    h,ww=im.shape[:2];y0,y1=int(max(0,y0)),int(min(h,y1))
    if y1-y0<2:return
    yy,xx=np.mgrid[y0:y1,int(x-w-3):int(x+w+4)];hw=w*f*(1+.12*np.sin(yy*.25-t*22));d=np.abs(xx-x);z=im[y0:y1,int(x-w-3):int(x+w+4)];z[d<hw+1.4]=(10,40,90);k=d<hw;p=hx('1a78c4 3aa8e4 7cd8f8 d4f8ff ffffff');v=.5+.28*np.sin(yy*.35-t*30+xx)-.2*(xx-x)/w;z[k]=p[np.clip(np.floor(v*5+B8[yy%8,xx%8]*.8),0,4).astype(int)][k]
    for j in range(7):
        a,b,c,d_,e=R5[(int(t*14)*7+j)%300];px,py=int(x+(a-.5)*w*7),int(y1-b*10)
        if 0<=px<ww and 0<py<h:im[py,px]=(230,250,255)
def tank(t,cy,inn=1.,tap=1.,lev=1.,turn=0.,night=0):
    """window 520 high of the tall section with its middle at cy"""
    y0=int(cl(cy-260,0,TH_-H));im=BLD[night][y0:y0+H].copy();ty=lambda y:y-y0;L=lp(304,180,lev)
    if ty(134)<H and ty(314)>0:
        a=slice(77,234);k=np.zeros((H,W),bool);yw=np.arange(H)[:,None]+y0;xw=np.arange(W)[None];sf=L+1.6*np.sin(xw*.11+t*3)+1.1*np.sin(xw*.23-t*4.4)*(.4+inn);k=(xw>76)&(xw<234)&(yw<314)&(yw>sf);yy,xx=np.nonzero(k);dp=(yy+y0-L);v=.62-.0022*dp+.10*np.sin(xx*.09+yy*.05+t*1.6)*np.sin(yy*.12-t)+.35*(dp<3.5);wat(im,k,v)
        stream(im,t,108,ty(156),ty(L+4),6,inn)
        if inn>.2:
            for j in range(14):
                a_,b,c,d,e=R5[100+j];u=(t*1.3+a_)%1;px,py=int(108+(b-.5)*44*u*1.6),int(ty(L+8+u*50*c));cv2.circle(im,(px,py),1+int(c*2),(200,244,255),1) if 4<py<H-4 else 0
        for j in range(9):
            a_,b,c,d,e=R5[120+j];u=(t*.5*(.3+tap)+a_)%1;px,py=int(lp(100+90*b,214,u)),int(ty(lp(L+30+90*c,312,u)));im[py:py+2,px:px+4]=(170,232,255) if 0<py<H-3 else im[py:py+2,px:px+4]
    if -40<ty(230)<H+40:wheel(im,36,ty(230),21,turn)
    for by in(612,872):
        if -60<ty(by-28)<H and tap>0:
            stream(im,t+by,176,ty(by-27),ty(by-1),4.4,tap)
            if tap>.35:
                for j in range(6):
                    a_,b,c,d,e=R5[140+j];u=(t*2+a_)%1;px,py=int(176+(b-.5)*80*u),int(ty(by-3)-16*math.sin(u*3.1)*c);im[py:py+2,px:px+2]=(220,248,255) if 0<py<H-2 else im[py:py+2,px:px+2]
    return im
# ------------------------------------------------------------- one follicle is a tank
FX,FY=122,238
def _fol():
    n=noise(H,W,20,7);n1=noise(H,W,6,8);n2=noise(H,W,2,9);f=A['fol'];bg=cv2.resize(f,(420,728),interpolation=0)[90:610,60:360];g=(bg@LG)[...,None];im=u8((bg*.6+g*.4)*np.array([.36,.30,.52])+np.array([10,4,22]))
    th=np.arctan2(Y-FY,X-FX);R=np.hypot((X-FX)/1.0,(Y-FY)/1.13);R0=107+5*np.sin(th*3+.6)+4*np.sin(th*5+2)+2*n;ou=R0;inr=R0-31;ring=(R<ou)&(R>=inr);lum=R<inr
    sh=(np.roll(np.roll(R<ou+3,10,0),8,1));im[sh]=(im[sh]*.45).astype(np.uint8);k=R<ou+4;pt(im,k,.55-.3*np.cos(th+2.3)*-1*.6+.1*n1,'3a0820 7a1838 b83850 e87a78 ffc0b0');out(im,k,INK,5)
    N=30;q=(th+math.pi)/math.tau*N+.10*np.sin(R*.2);ci=np.floor(q).astype(int)%N;fr=q-np.floor(q);dp=(R-inr)/31.;v=.56-.22*np.abs(fr-.5)*1.6+.10*n1+.04*n2+.12*(1-dp)-.16*np.cos(th-.7)*.8;pt(im,ring,np.clip(v,0,.99),'2a0c40 521a68 823090 b254ac dc86c4 f6bcd8 ffe6ee')
    w=np.minimum(fr,1-fr)*math.tau/N*R;im[ring&(w<1.0)]=(58,12,66)
    for i in range(N):
        a=-math.pi+(i+.5)/N*math.tau;rr=R0[int(np.clip(FY+110*math.sin(a),0,H-1)),int(np.clip(FX+105*math.cos(a),0,W-1))]-13;x,y=FX+rr*math.cos(a),FY+1.13*rr*math.sin(a);M.blob(im,x,y,6.2,6.6,hx('1a0a48 34208a 5a42bc 9080e4 d0c8ff'),(20,6,44));im[int(y)-1:int(y)+1,int(x)-1:int(x)+1]=(28,12,70)
    br=lum&(R>inr-5);pt(im,br,.6+.35*np.sin(th*120),'8a2a50 d86a80 ffb8a8 fff0dc');out(im,lum&~br,(70,20,30))
    # the vein beside it
    vx=250+7*np.sin(Y*.018+.5);d=np.abs(X-vx);ve=d<30;wl=(d>=30)&(d<40);pt(im,ve|wl,.45-.4*(X-vx)/40+.06*n1,'3a0a1c 7a1a2c b83c40 e27064 f8b0a0');k=ve;pt(im,k,.36-.25*np.abs(X-vx)/30+.05*n+.1*np.exp(-((X-vx+12)/8)**2),'2a0410 4c0818 7a1022 a81e30 d04048');out(im,ve,(40,4,14));k=(d>=39)&(d<41);im[k]=INK
    return im,lum&~br,vx[:,0]
FOL,FLU,FVX=cache('fol',_fol);_fy=np.nonzero(FLU.any(1))[0];FT,FB_=_fy.min(),_fy.max()
CN=noise(H,W,9,12);CN2=noise(H,W,3,13)
GATES=[(208,214),(214,250),(206,286)]
def rbc(im,t,sp=1.):
    for j in range(17):
        a,b,c,d,e=R5[160+j];y=(b*580+t*62*sp*(.7+.5*c))%580-30;x=250+7*math.sin(y*.018+.5)+(a-.5)*38
        M.spr(im,RB[0][int(j+t*3)%8],x,y) if -20<y<H+20 else None
def fol(t,store=1.,inn=1.,out_=1.,turn=0.,new=1.):
    im=FOL.copy();L=lp(FB_,FT+14,store);sf=L+1.3*np.sin(X[0]*.12+t*2.4);k=FLU&(Y>=sf[None]);v=.60+.10*CN+.05*CN2+.10*np.sin(X*.05+Y*.04+t*.8+CN*2)-.0012*(Y-FT)-.10*(X-FX)/90+.30*(Y<sf[None]+3);im[k]=P(np.clip(v,0,.99),'7a3204 b45a0a e08a18 f8b43a ffd66e fff0b0',.8)[k];e=FLU&~k;im[e]=P(np.clip(.4+.1*CN,0,.99),'1c0a20 2e1230 442044',.8)[e]
    for j in range(46):                                               # stored hormone, drifting in the gold
        a,b,c,d,e=R5[180+j];x=FX+(a-.5)*150+5*math.sin(t*.9+d*9);y=FY+(b-.5)*176+4*math.cos(t*.8+e*9);yi,xi=int(y),int(x)
        if FLU[yi,xi] and FLU[yi-6,xi] and FLU[min(H-1,yi+6),xi] and y>L+8:bl(im,GOLD,3+int(c*2.9),x,y)
    rbc(im,t)
    # feed pipe with its valve, dropping new hormone in
    IN='0e2a1a 1a5232 2c8250 54b478 96dca8 dcf8e0';pipe(im,[(-10,92),(104,92),(104,162)],9,IN);pipe(im,[(94,164),(114,164)],5,IN)
    if inn>0:
        for j in range(7):
            u=(t*1.5+j/7)%1;y=lp(170,L+4,u*u) if L>176 else 170+u*22
            if u<inn+.02 or inn>.95:bl(im,GOLD,4,104+3*math.sin(j*2),y)
    wheel(im,48,92,23,turn)
    for g,(gx,gy) in enumerate(GATES):                                # old stock leaves between the cells
        for j in range(3):
            u=(t*.62+j/3+g*.21)%1
            if u<.62:q=u/.62;x=lp(gx-46,gx+32,q);y=gy+5*math.sin(q*5+g);r=4
            else:q=(u-.62)/.38;x=lp(gx+32,250,min(1,q*1.6));y=gy+q*q*170;r=3
            if out_>0:bl(im,GOLD,r+1,x,y)
    return im
def tabl(im,x,y,sc=1.,rot=0.,blue=False,sh=6):
    a,m=A['tab'];a=BTAB if blue else a;return spr(im,a,m,x,y,sc,rot,sh,ol=True)
_t=A['tab'][0];BTAB=P(np.clip((_t@LG)/255.*.80-.16,0,.99),'0a1a4a 143a8a 2468cc 4c9cf0 90ccff e0f4ff')
# ------------------------------------------------------------- the heart
HBG=cache('hbg',lambda:bgd('0c0618 1c0a2c 300f3e 4a1850 6a2664 8c3c78',6,(150,250,150)).astype(np.uint8))
def hrt(t,ph,gold=1.,shield=0.,x=140,y=250):
    im=HBG.copy();motes(im,t,24,(255,190,210));i=int((ph%1)*16)%16;a,m=A['heart'][i];q=math.exp(-((ph%1)-.1)**2/.006)
    for j in range(2):
        r=130+30*((ph%1)+j*.5)%60+20;cv2.ellipse(im,(x,y+34),(int(r+20*q),int(r*1.1+20*q)),0,0,360,(150,50,100),1)
    spr(im,a,m,x,y,1.26,0,8)
    for j in range(int(26*gold)):
        a_,b,c,d,e=R5[230+j];u=(t*.55+a_)%1;px=lp(150+(b-.5)*280,150+(b-.5)*120,u);py=lp(-10,190+150*c,u)
        if u<.93:bl(im,GOLD,4 if c>.5 else 3,px+4*math.sin(t*2+j),py)
    if shield>0:shieldspr(im,x+4,y+44+(1-shield)*-260,1.9)
    return im
def _shield():
    h,w=60,52;y,x=np.mgrid[0:h,0:w].astype(float);u=(x-26)/22;v=(y-5)/50;hw=np.where(v<.35,1.,np.sqrt(np.clip(1-((v-.35)/.65)**2,0,1)));k=(np.abs(u)<hw)&(v>0)&(v<1);d=cv2.distanceTransform(k.astype(np.uint8),cv2.DIST_L2,3);a=np.zeros((h,w,3),np.uint8);a[k]=P(np.clip(.60-.30*u-.22*v+.20*(u<0)*(np.abs(u)<.9)*.6,0,.99),'0a1a4a 143a8a 2468cc 4c9cf0 90ccff e0f4ff')[k];r=k&(d<4.5);a[r]=P(np.clip(.7-.3*u-.2*v,0,.99),STEEL)[r];o=k&(d<1.6);a[o]=INK
    c=k&(d>5)&((np.abs(x-26)<1.6));a[c]=(200,232,255);return a,k
SHD=_shield()
def shieldspr(im,x,y,sc=1.,rot=0.):return spr(im,SHD[0],SHD[1],x,y,sc,rot,5,ol=True)
RX=(46,115,184,253);MY=300
def _mem():
    n=noise(H,W,16,3);n1=noise(H,W,5,4);n2=noise(H,W,2,5);im=P(np.clip(.30+.10*n+.03*n2+.25*np.exp(-((Y-120)/120)**2),0,.99),'08061e 120c34 20164e 32246c 48388e 6652ac');my=MY+5*np.sin(X*.03+.5);k=Y>my;st=np.sin((X+6*np.sin(Y*.05))*.55);v=.46+.16*st+.09*n1+.05*n2-.0008*(Y-my)-.18*(np.abs(((Y+7*np.sin(X*.03))%44)-22)>19);pt(im,k,np.clip(v,0,.99),'38060e 6a0e18 a41e24 d23c34 ee6e54 fca888 ffdcc4')
    for i in range(6):M.blob(im,30+i*56,392+22*(i%2),15,8,hx('1a0a48 34208a 5a42bc 9080e4 d0c8ff'),(20,6,44))
    for s,o in((-1,0),(1,13)):                                        # double layer
        for x in range(-3,W+6,7):
            y=MY+5*math.sin(x*.03+.5)+o;cv2.line(im,(x,int(y)),(x,int(y-s*7)),(196,120,60),1);cv2.circle(im,(x,int(y)),3,INK,-1);cv2.circle(im,(x,int(y)),2,(255,206,130),-1)
    return im
MEM=cache('mem',_mem)
def _rec():
    h,w=92,58;y,x=np.mgrid[0:h,0:w].astype(float);u=np.abs(x-29);cup=((u/25)**2+((y-20)/30)**2<1)&(y>6)&~((u/14)**2+((y-8)/21)**2<1);st=(u<10)&(y>44)&(y<88)&~((u<2)&(y>54));k=cup|st;v=.62-.25*(x-29)/25-.004*(y-20)+.12*np.sin(y*.5)*(y>46);a=np.zeros((h,w,3),np.uint8);a[k]=P(np.clip(v,0,.99),'04302e 0a5a54 169084 3cc4ac 90ecd0 e4fff2')[k];return a,k
REC=_rec()
def recep(t,ph,block=0.,sig=1.,t0=None):
    """signals to race fall on the receptors; block 0..1 the shields arrive"""
    q=math.exp(-((ph%1)-.12)**2/.008);im=MEM.copy();z=im[MY+14:].copy();s=1+.10*q;xs=np.clip((np.arange(W)-150)*s+150,0,W-1).astype(int);im[MY+14:]=z[:,xs]
    if q>.3:k=(Y>MY+16)&(DZ<.20*q);im[k]=u8(im[k]*.6+np.array([255,190,130])*.4)
    for i,x in enumerate(RX):
        y=MY-14+5*math.sin(x*.03+.5);bk=block>=(i+1)/4.-.001
        spr(im,REC[0],REC[1],x,y,1.,0,0,ol=True)
        for j in range(3):                                            # signals to race
            u=(t*1.15+j/3+i*.27)%1;a,b=R5[270+i*3+j][:2];sx=x+(a-.5)*50*(1-u)
            if not bk:
                yy=lp(20,y-36,u/.8) if u<.8 else y-36
                if u<.93:bl(im,SIG,8,sx if u<.8 else x,yy)
                if u>.8:r=int(18+40*(u-.8));cv2.circle(im,(x,int(y-34)),r,(255,190,90),2)
            else:
                g=y-66
                if u<.62:bl(im,SIG,8,sx,lp(20,g,u/.62))
                else:w=(u-.62)/.38;bl(im,SIG,6,sx+(46 if (i+j)%2 else -46)*w,g-70*math.sin(w*2.4)+16*w)
        if block>i/4.:
            v=cl((block*4-i));shieldspr(im,x,lp(-50,y-42,v**.7),1.)
            if v>=1 and t0 is not None:pass
    motes(im,t,20,(220,200,255));return im
# ------------------------------------------------------------- meter, calendar, warning
def hud(v,t,t0,store,ph,fast=1.,up=1.):
    """STORE bar on the left, heart with its trace on the right"""
    u=ss(t,t0,t0+.18);y0=int(lp(-44,22,u));x0,w,h=12,246,34
    if y0<4:return
    v[y0+3:y0+h+3,x0+3:x0+w+3]=(6,4,14);v[y0-2:y0+h+2,x0-2:x0+w+2]=(246,214,140);v[y0:y0+h,x0:x0+w]=(22,14,44);txt(v,(x0+8,y0+h//2+1),'STORE',VT(32),(255,236,196),'lm');a=x0+77;f=store*12
    for i in range(12):
        x=a+i*7;v[y0+8:y0+h-8,x:x+5]=(58,40,74);k=cl(f-i)
        if k>0:hh=int((h-16)*k);v[y0+h-8-hh:y0+h-8,x:x+5]=(246,176,48);v[y0+h-8-hh:y0+h-8-hh+2,x:x+5]=(255,238,170)
    cx=x0+179;v[y0+4:y0+h-4,cx-15:cx-14]=(120,100,140);b=math.exp(-((ph%1)-.1)**2/.01);s=1+.22*b;yy,xx=np.mgrid[-13:14,-13:14]/(8.6*s);hq=(xx**2+(yy*-1.05-.0)**2-1)**3-xx**2*(-yy*1.05)**3<0;z=v[y0+h//2-13:y0+h//2+14,cx-13:cx+14];z[hq]=(255,86,96) if fast>.5 else (110,226,190)
    n=49;x1=cx+14;col=(255,110,110) if fast>.5 else (110,226,190);per=lp(34,17,fast);xs=np.arange(n);pp=((xs/per)+ph-n/per)%1;yq=np.where(np.abs(pp-.12)<.05,-11,np.where(np.abs(pp-.22)<.05,5,np.where(np.abs(pp-.5)<.09,-3,0)));cv2.polylines(v,[np.stack([x1+xs,y0+h//2+yq],1).astype(np.int32)],False,col,2)
def calendar(t,wk,store):
    """eight weeks, one row each, ticking by; the small tank beside it"""
    im=cv2.resize(DIN[0][240:286,150:300],(W,H),interpolation=0);im=P(np.clip(.34+.05*CN+.02*CN2+.30*np.exp(-(((X-90)/130)**2+((Y-150)/160)**2)),0,.99),'0c2036 123452 1c5070 2e7290 5298ac 8cc4c4')
    x0,y0,w,rh=39,86,166,31;s=np.s_[y0-30:y0+rh*8+8,x0-6:x0+w+6];im[y0-22:y0+rh*8+18,x0+2:x0+w+14]=(im[y0-22:y0+rh*8+18,x0+2:x0+w+14]*.5).astype(np.uint8);im[y0-33:y0+rh*8+9,x0-9:x0+w+9]=INK;im[s]=(248,242,226);im[y0-30:y0-4,x0-6:x0+w+6]=(196,44,60);im[y0-30:y0-27,x0-6:x0+w+6]=(255,130,130)
    for i in range(7):cv2.circle(im,(x0+8+i*25,y0-30),5,INK,-1);cv2.circle(im,(x0+8+i*25,y0-31),3,(214,224,236),-1)
    for r in range(8):
        for d in range(7):
            q=r*7+d;x,y=x0+4+d*23,y0+4+r*rh;done=q<wk*7;c=(224,218,206) if not done else ((120,214,160) if r<3 else (250,200,96));im[y:y+26,x:x+20]=(150,140,150);im[y+1:y+25,x+1:x+19]=c
            if done:cv2.line(im,(x+5,y+13),(x+9,y+18),(30,60,50),2);cv2.line(im,(x+9,y+18),(x+15,y+7),(30,60,50),2)
            if q==int(wk*7):cv2.rectangle(im,(x-1,y-1),(x+20,y+26),(226,40,60),2)
    # small tank
    k=(X>221)&(X<265)&(Y>84)&(Y<316);out(im,k,INK,5);pt(im,k,(.7-.4*(X-243)/22),STEEL);k=(X>227)&(X<259)&(Y>92)&(Y<308);im[k]=(24,12,36);L=lp(306,98,store)+1.2*np.sin(X*.2+t*3);k&=Y>L;pt(im,k,.62+.1*CN+.3*(Y<L+3)-.004*(X-243),'7a3204 b45a0a e08a18 f8b43a ffd66e fff0b0');pipe(im,[(243,316),(243,338)],6,COPR);[bl(im,GOLD,4,243,340+((t*1.2+j*.5)%1)**2*90) for j in range(2)];motes(im,t);return im
def warn(t,q1,q2):
    """q1 thermometer rises, q2 the sore throat opens"""
    a,b=A['thr'];im=u8(b*np.array([1.,.92,.92])).copy();p=.5+.5*math.sin(t*6);im=u8(im*(1+.05*p));k=X<lp(320,112,q2);im[k]=P(np.clip(.34+.05*CN+.25*np.exp(-(((X-80)/90)**2+((Y-200)/150)**2)),0,.99),'2a0a1c 4c1428 7a2434 a83c3c d06850')[k];e=np.abs(X-lp(320,112,q2))<3;im[e]=(246,241,226)
    x=lp(150,56,q2);y0,y1=92,330;k=(np.abs(X-x)<15)&(Y>y0)&(Y<y1)|(np.hypot(X-x,Y-y1)<26);out(im,k,INK,5);pt(im,k,.75-.4*(X-x)/26,WHT);k=(np.abs(X-x)<6)&(Y>y0+10)&(Y<y1)|(np.hypot(X-x,Y-y1)<19);im[k]=(54,34,60);L=lp(300,118,q1);r=k&(Y>L);pt(im,r,.62-.03*(X-x),'6a0414 a80c1c e02830 ff6a58 ffc0a8')
    for i in range(9):yy=y0+22+i*22;im[yy:yy+2,int(x)+8:int(x)+(15 if i%2 else 13)]=INK
    motes(im,t);return im
def stopshot(t,q):
    im=blistershot(t,0);im=im
    if q>0:
        for th,c in((17,INK),(12,(226,34,52)),(3,(255,140,140))):cv2.circle(im,(150,240),112,c,th);a=math.radians(225);p0=np.array([150+112*math.cos(a),240+112*math.sin(a)]);p1=np.array([150-112*math.cos(a),240-112*math.sin(a)]);cv2.line(im,tuple(p0.astype(int)),tuple((p0+(p1-p0)*q).astype(int)),c,th)
    return im
def _tb():
    a,m,p=A['tube'];a=a.copy();h,w=m.shape;y,x=np.mgrid[0:h,0:w].astype(float);xs=np.nonzero(m[250])[0];c=xs.mean();r=(xs.max()-xs.min())/2;k=m&(y>130)&(np.abs(x-c)<r-5)&(y<402)&(np.hypot(np.maximum(0,y-350)*1.05,x-c)<r-4);v=.5-.3*(x-c)/r+.25*np.exp(-((x-c+r*.5)/5)**2);a[k]=P(np.clip(v,0,.99),'3a0410 6a0818 a01424 cc2a34 ee6a60 ffc4b8')[k];a[k&(y<134)]=(255,130,120)
    k=m&(y>196)&(y<300)&(np.abs(x-c)<r-1);a[k]=P(np.clip(.8-.3*(x-c)/r,0,.99),'8c88a0 c4c0cc ece8e4 fffdf6')[k];return a,m
TBE=_tb()
def tubeshot(t,q):
    im=P(np.clip(.32+.05*CN+.35*np.exp(-(((X-150)/120)**2+((Y-220)/170)**2)),0,.99),'06202a 0a3640 125660 1e7a80 40a4a0 84d0c4');spr(im,TBE[0],TBE[1],150,lp(-260,226,ss(q,0,.3)),.82,-7+2*math.sin(t*2),10,ol=True);motes(im,t,24,(200,255,240));return im
def air(t,k):
    L=A['air'];return L[int(cl(k)*(len(L)-1))].copy()
