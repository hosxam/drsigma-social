"""table, faces, chest, copying, lock, calendar, rain and gauge"""
from world import *
from world import _z,_v,_m,_i
import facea as FA,functools
from facep import paint as paintw
X,Y=X_,Y_;_b=lambda im,x,y,r,p,l:M.blob(im,x,y,r,r,p,l)
pk=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'));BMW=TL[:H,:W]
TAB=pk('prop');HND=pk('hand');HND['cc']=(HND['cc'][0]+10,HND['cc'][1]+36)
BLU_,YEL_,WHT_,PNK_=(70,170,255),(255,208,50),(240,246,252),(255,96,170)
DC=dict(b=((10,40,110),BLU_,(214,240,255)),y=((90,50,0),YEL_,(255,250,206)),w=((60,72,96),(206,220,234),(255,255,255)),p=((100,8,56),PNK_,(255,220,238)))
AMB=(236,130,20);JAD=(20,150,140);NAV=(50,96,210)
def spr(v,a,m,x,y,al=None):
    h,w=m.shape;x,y=int(round(x)),int(round(y));a0,b0,c0,d0=max(0,y),min(v.shape[0],y+h),max(0,x),min(v.shape[1],x+w)
    if a0<b0 and c0<d0:
        q=v[a0:b0,c0:d0];k=m[a0-y:b0-y,c0-x:d0-x]
        if al is not None and al<1:k=k&(TL[a0:b0,c0:d0]<al)
        q[k]=a[a0-y:b0-y,c0-x:d0-x][k]
def big(im,d,x,y,sc=1.,rot=0.,sh=None,at=None,al=None):
    a,m=d['im'],d['m'];h,w=m.shape;p=at or (w/2,h/2);A=cv2.getRotationMatrix2D(p,rot,sc);A[0,2]+=x-p[0];A[1,2]+=y-p[1];s=(im.shape[1],im.shape[0]);a=cv2.warpAffine(a,A,s,flags=0);m=cv2.warpAffine(m.astype(np.uint8),A,s,flags=0)>0
    if al is not None and al<1:m&=TL[:s[1],:s[0]]<al
    if sh:k=np.roll(np.roll(m,sh[1],0),sh[0],1)&~m;im[k]=(im[k]*np.array([.56,.52,.62])).astype(np.uint8)
    im[m]=a[m];return m
def rl(v,p,k=.9):return ramp(np.clip(v,0,.99),hx(p),k)
def bevel(im,mask,pal,R=9,k=1.,tex=None,line=(16,4,20)):
    """a mask becomes a rounded solid lit from the upper left"""
    m=mask.astype(np.uint8);d=cv2.distanceTransform(m,cv2.DIST_L2,5);h=np.sqrt(np.clip(1-(1-np.clip(d/R,0,1))**2,0,1))*R*.9;h=cv2.GaussianBlur(h,(0,0),1.1)
    gy,gx=np.gradient(h);n=np.sqrt(gx*gx+gy*gy+1);l=(gx*.52+gy*.62+.60)/n;sp_=np.clip((gx*.40+gy*.46+.80)/n,0,1)**26;v=(.10+.72*np.clip(l,0,1)+.24*sp_*(d<R*1.3))*k
    if tex is not None:v=v+tex
    e=cv2.dilate(m,np.ones((3,3)))>0;im[e&~mask]=line;c=ramp(np.clip(v,0,.99),hx(pal) if isinstance(pal,str) else pal,.9);im[mask]=c[mask]
def poly(p,h=H,w=W):z=np.zeros((h,w),np.uint8);cv2.fillPoly(z,[np.round(np.array(p)).astype(np.int32)],1);return z>0
# ------------------------------------------------ kitchen wall, soft
def _kit():
    v=.50+.05*noise(H,W,20,51)+.30*np.exp(-((X-70)**2+(Y-120)**2)/26000)-.10*Y/H;im=rl(v,'6a3a14 8e5418 b4741e d2962e e8b648 f6d070 fee6a0 fff4cc').astype(np.uint8)
    g=((X.astype(int)%34<2)|(Y.astype(int)%34<2));im[g]=(im[g]*.80).astype(np.uint8);im[((X.astype(int)%34==2)|(Y.astype(int)%34==2))&~g]=dclip(im[((X.astype(int)%34==2)|(Y.astype(int)%34==2))&~g]*1.08+8)
    w=(X>12)&(X<112)&(Y>-5)&(Y<190);sky=rl(.35+.0030*Y+.05*noise(H,W,14,7),'3a8ad0 5aa8e2 86c6f0 b2def6 d8f0fa f4fafc');im[w]=sky[w]
    r=np.random.default_rng(4)
    for i in range(60):       # leaves outside
        x,y=r.uniform(12,112),r.uniform(112,190);k=(((X-x)/r.uniform(6,13))**2+((Y-y)/r.uniform(4,8))**2<1)&w;im[k]=[(34,110,70),(56,146,84),(98,178,96),(22,84,62)][i%4]
    f=(X>4)&(X<120)&(Y<200)&~w|((np.abs(X-62)<3)&(Y<190))|((np.abs(Y-92)<3)&(X>12)&(X<112));im[f]=(246,240,226);im[((np.abs(X-119)<1.5)&(Y<200))|((np.abs(Y-199)<1.5)&(X>4)&(X<120))]=(150,110,70)
    s=(Y>300)&(Y<310)&(X>170);im[s]=(120,70,40)
    for x,c in((196,(40,140,130)),(226,(220,90,60)),(258,(240,236,224))):   # jars on the shelf
        k=(np.abs(X-x)<12)&(Y>264)&(Y<300);im[k]=c;im[k&(X<x-5)]=dclip(np.array(c)*1.2+20);im[(np.abs(X-x)<9)&(Y>257)&(Y<=264)]=(90,56,40)
    a=cv2.GaussianBlur(im,(0,0),2.2);q=np.floor(a/18.+BMW[...,None]*.9)*18;return dclip(q)
KITW=_kit()
# ------------------------------------------------ his face
FA.LA=HERE+'a/';FA.PAL['L']=dict(SK=hx('2a100e 4c1e18 743826 985036 b66a48 cc845a dea074 eebc96 f8d6b6 feeacc'),LIP=hx('360e12 662424 903e38 b05a4e c8786a dc9c86 f0c0aa'),IR=hx('140a06 2a160c 44260f 64391a 865026 a86c36 c8904e'),BR=hx('08060a 14100f 241a18 382a26 50403a'))
BRD=hx('0a080c 141013 201a1c 30282a 443a3a 5c504e')
class Man(FA.Man):
    def __init__(s,n):
        super().__init__(n,'L');ax=np.abs(s.X);b=np.tile(B8,(s.h//8+1,s.w//8+1))[:s.h,:s.w]+.5;n_=noise(s.h,s.w,1.2,8,.6) if False else noise(s.h,s.w,1.2,8);top=np.interp(ax,[0,9,20,28,38,50,60,68,76],[742,741,739,727,716,732,764,792,808]);low=687+15*np.clip(ax/60,0,1.4)**2.6
        mo=(ax/26.)**2+((s.Y-728)/7.5)**2<1;q=np.clip(np.minimum((top-s.Y)/6.,(s.Y-low)/4.),0,1);k=s.m&~mo&(q>.05)&(q*1.15+.20*n_>b);lum=(s.im@np.array([.3,.59,.11]))/255.;s.im[k]=FA.q_(.04+.62*lum+.09*n_,BRD,b-.5)[k]
HEAD=Man('head');MOU=HEAD.px(0,728)
def dil(m,n=3):return cv2.dilate(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
_HO=dil(np.pad(HEAD.m,2))
def face(t,dx=0,dy=0,gulp=None,**k):
    im=KITW.copy();a=HEAD.face(**{q:(tuple(round(z,1) for z in w) if isinstance(w,tuple) else round(w,1)) for q,w in k.items()})
    if gulp is not None and 0<gulp<1:       # the swallow runs down the throat
        a=a.copy();x,y=HEAD.px(0,lp(672,640,gulp));yy,xx=np.mgrid[0:HEAD.h,0:HEAD.w];d=((xx-x)/15)**2+((yy-y)/12)**2;w=math.sin(math.pi*gulp);up_=(d<1)&(yy<y)&HEAD.m;dn=(d<1.5)&(yy>=y+3)&HEAD.m;b=TL[:HEAD.h,:HEAD.w];q=up_&(b<.8*w*(1.2-d));a[q]=dclip(a[q]*1.10+16);q=dn&(b<.8*w*(1.6-d));a[q]=dclip(a[q]*.72)
    br=1.3*math.sin(t*2.2);h,w=HEAD.m.shape;x,y=150+dx-w/2,260+dy+br-h/2;spr(im,np.zeros(_HO.shape+(3,),np.uint8)+np.array([20,8,14],np.uint8),_HO,x-2,y-2);spr(im,a,HEAD.m,x,y);return im
def mouthxy(t,dx=0,dy=0):return 150+dx-HEAD.w/2+MOU[0],260+dy+1.3*math.sin(t*2.2)-HEAD.h/2+MOU[1]
# ------------------------------------------------ the woman who looks after him, smiling
def _wom():
    d=pickle.load(open('/home/claude/px/vid/quietmanager/a/woman.pkl','rb'))[0];a=paintw(np.clip(d['im']*1.10+6,0,255),d['P'],d['face'],o=.80,worry=-.35,smile=.8,gaze=(0,-.02)).astype(int);m=d['m'];sk=d['face']|d['hand'];g=(d['im']@np.array([.3,.59,.11]))/255.
    r,gg,b=d['im'][...,0].astype(int),d['im'][...,1].astype(int),d['im'][...,2].astype(int);yy=np.mgrid[0:m.shape[0],0:m.shape[1]][0];tun=(gg>r+4)&m&~sk;tun=cv2.morphologyEx(tun.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)))>0;tun&=(yy>300)&~sk;sc=m&~sk&~tun
    q=TL[:m.shape[0],:m.shape[1]]-.5;f=lambda p,k:hx(p)[np.clip(np.floor(np.clip(g*k,0,.99)*9+q*.8),0,8).astype(int)]
    z=f('1c1838 342e5c 504a84 7068a8 948cc6 b6b0dc d4d0ec ece8f8 fcfaff',1.25);a[sc]=z[sc];z=f('2c0a20 501436 7a2248 a2345a c44c6a de6e80 f09698 fac0b8 ffe4da',1.35);a[tun]=z[tun];return dict(im=dclip(a),m=m)
WOM=_wom()
def woman(t):im=KITW[:,::-1].copy();big(im,WOM,150,262+1.4*math.sin(t*2.1),1.02);return im
# ------------------------------------------------ the table: a plane under a real camera
def _terr():
    n=1024;r=np.random.default_rng(12);im=np.full((n,n),255,np.uint8);P=r.uniform(0,n,(900,2)).astype(int);lab=np.zeros((n,n),np.int32)
    for i,(x,y) in enumerate(P):im[y,x]=0
    d,lb=cv2.distanceTransformWithLabels(im,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);R=r.uniform(5,15,2000);C=[(236,120,92),(246,196,96),(40,110,120),(252,250,240),(150,90,120),(90,176,160)];Q=np.array([C[i] for i in r.integers(0,6,2000)])
    wob=1+.25*wn(n,n,4,3);k=d*wob<R[lb%2000];base=np.array([196,226,214])*(1+.035*wn(n,n,2,4)+.025*wn(n,n,30,5))[...,None];out=np.where(k[...,None],Q[lb%2000]*(1+.05*wn(n,n,2,8))[...,None],base);return dclip(out)
TER=_terr();TEDGE=-3.1
_vv,_uu=np.mgrid[0:VH,0:VW].astype(np.float32);_FL=np.zeros((768,768),np.float32)
FLOOR=dclip(cv2.resize(KITW[60:330],(VW,VH),interpolation=0)*np.array([.86,.80,.84]))
class Tb:
    """camera 32 degrees down on the table"""
    def __init__(s,x=0.,y=2.05,z=2.6,yaw=0.,pitch=-32.,f=300.):s.C=Cam(x,y,z,yaw,pitch,f)
    def base(s):
        C=s.C;u=(_uu+.5-C.cx)/C.f;w=(C.cy-_vv-.5)/C.f;d=C.F[:,None,None]+u*C.R[:,None,None]+w*C.U[:,None,None];t=np.where(d[1]<-1e-3,-C.p[1]/np.minimum(d[1],-1e-3),1e6);x=C.p[0]+t*d[0];z=C.p[2]+t*d[2];on=(z>TEDGE)&(t<60)
        i=(np.floor(x*140)).astype(np.int64)%1024;j=(np.floor(z*140)).astype(np.int64)%1024;im=FLOOR.copy().astype(np.float32);q=TER[j,i].astype(np.float32)
        l=1.02-.055*(z*-1)*.6;sun=((x*.55+z)*.9)%2.6;sh=np.where((sun<.42)|(((z-x*.55)*.9)%3.1<.30),.80,1.03)      # window bars thrown across the table
        q*=(l*sh)[...,None];im[on]=q[on];e=(z<=TEDGE)&(z>TEDGE-.16)&(t<60);im[e]=(120,92,84);k=on&(z<TEDGE+.05);im[k]=(250,250,240);s.v=dclip(np.floor(im/10.+(BV[...,None])*.9)*10);return s.v
    def pj(s,x,y,z):return s.C.pj((x,y,z))
    def shadow(s,x,z,rx,ry,k=.55,h=0.):
        X_0,Y_0,d=s.pj(x+.35*h+.06,0,z+.12*h+.03);sc=s.C.f/d;m=np.zeros((VH,VW),np.uint8);cv2.ellipse(m,(int(X_0),int(Y_0)),(max(1,int(rx*sc*(1+.3*h))),max(1,int(ry*sc*(1+.3*h)))),0,0,360,1,-1);q=(m>0)&(BV<cl(1.2-.5*h));s.v[q]=(s.v[q]*np.array([k,k*.92,k*1.08])).astype(np.uint8)
    def tab(s,n,x,z,y=0.,i=0,size=1.):
        d=TAB[n][i%12];X0,Y0,dd=s.pj(x,y+.13,z);sc=s.C.f/dd/93.75*size;s.shadow(x,z,.50*size,.30*size,h=y);a=cv2.resize(d['im'],None,fx=sc,fy=sc,interpolation=0);m=cv2.resize(d['m'].astype(np.uint8),(a.shape[1],a.shape[0]),interpolation=0)>0;spr(s.v,a,m,X0+d['off'][0]*sc,Y0+d['off'][1]*sc);return X0,Y0,sc
    def rods(s,G):
        for g in G:
            xm,zm=(g[0]+g[3])/2,(g[2]+g[5])/2;s.shadow(xm+.08,zm,.07+abs(g[3]-g[0])/2+.05,.07+abs(g[5]-g[2])/2,.6)
        _z[:]=1e3;_i[:]=-1;R_.caps(s.C.a,f32([-2,3,3,14.,.55]),VW,VH,len(G),f32(G),_v,_m,_z,_i);k=_i>=0;q=np.clip(np.floor(np.clip(_v,0,.999)*12+(BV-.5)*.85),0,11).astype(int);e=k&~(cv2.erode(k.astype(np.uint8),np.ones((3,3)))>0);c=PAL[_m,q];s.v[k]=c[k];s.v[e]=(6,20,26)
def fall(q,T0=.20,h=3.4):
    """height and tumbling step of a tablet: q = time since release"""
    if q<T0:u=q/T0;return h*(1-u*u),int(12-u*6)%12
    w=q-T0
    for a,d in((.42,.20),(.14,.13),(.04,.08)):
        if w<d:u=w/d;return a*4*u*(1-u),(int(u*3) if a>.3 else 0)
        w-=d
    return 0.,0
# ------------------------------------------------ chest and the hole
BU=pk('bustL');BUF=Man('bust').face(open=(.9,.9),smile=.3);LW=pk('lungW');LC=pk('lungC')
def _chest():
    v=.30+.06*noise(H,W,24,4)+.40*np.exp(-((X-110)**2+(Y-170)**2)/16000.);return rl(v,'0c2a34 12404a 1c5a62 2c787c 469a98 74bcb4').astype(np.uint8)
CHB=_chest();_wr=wn(H,W,20,31)
def chest(t,k):
    """the shirt opens on a round window, k 0..1"""
    im=CHB.copy();dy=20;h,w=BU['m'].shape;x0,y0=150-w//2,250-h//2-60+dy+int(round(1.4*math.sin(t*2.2)));sh=np.roll(np.roll(BU['m'],10,0),12,1);spr(im,np.zeros((h,w,3),np.uint8)+np.array([10,34,44],np.uint8),sh,x0,y0);spr(im,BUF,BU['m'],x0,y0)
    cx,cy=150,y0+470;R=118*k
    if R>3:
        d=np.hypot(X-cx,Y-cy)+1.5*_wr*(k<1);w_=d<R;bg=rl(.22+.30*np.exp(-((X-cx+30)**2+(Y-cy+50)**2)/9000.)+.03*_wr,'1c0620 340c34 541848 78285c a03c70 c45c86');im[w_]=bg[w_]
        a=np.zeros_like(im);m=np.zeros((H,W),bool);spr(a,LW['im'],LW['m'],x0,y0);z=np.zeros((h,w,3),np.uint8)+1;z2=np.zeros_like(im);spr(z2,z,LW['m'],x0,y0);m=z2[...,0]>0;q=m&w_;im[q]=a[q]
        for r_,c,th in((R,(14,10,30),7),(R,(255,240,214),3)):cv2.circle(im,(int(cx),int(cy)),int(r_),c,th)
    p=LW['view'];return im,(x0,y0)
AP=LC['pid']==LC['names'].index('VH_M_right_apical_bronchopulmonary_segment');ys,xs=np.nonzero(AP);HX,HY=float(xs.mean())-4,float(ys.mean())+12
def _hole():
    r=np.random.default_rng(9);th=np.linspace(0,2*math.pi,60,endpoint=False);w=sum(r.normal(0,.045)*np.cos(k*th+r.uniform(0,6)) for k in range(2,6));f=lambda R:[(HX+R*(1+w[i])*math.cos(a),HY+R*.92*(1+w[i])*math.sin(a)) for i,a in enumerate(th)];h,w_=LC['m'].shape;return poly(f(58),h,w_),poly(f(43),h,w_)
HO,HI=_hole()
def lungclose(t,room):
    """right lung with the cavity cut open; room = a frame of the inside"""
    h,w=LC['m'].shape;im=np.zeros((h,w,3),np.uint8);yy,xx=np.mgrid[0:h,0:w];im[:]=ramp(np.clip(.22+.34*np.exp(-((xx-130)**2+(yy-200)**2)/24000.),0,.99),hx('1c0620 340c34 541848 78285c a03c70 c45c86'),.9);im[LC['m']]=LC['im'][LC['m']]
    s=dil(HO,9)&~HO&LC['m'];im[s]=(im[s]*.62).astype(np.uint8);bevel(im,HO,'5a2014 8a3e20 b8682e d89a4a ecc070 f8dc9c fff0cc fffaea',8,1.,.03*np.sin(xx*.7+yy*.5));q=cv2.resize(room,(108,192),interpolation=cv2.INTER_AREA);y0,x0=int(HY-104),int(HX-54);k=HI[y0:y0+192,x0:x0+108];z=im[y0:y0+192,x0:x0+108];z[k]=q[k]
    e=dil(HI,3)&~HI;im[e]=(40,8,20);u=HI&~np.roll(np.roll(HI,7,0),5,1);im[u]=(im[u]*.35).astype(np.uint8);return im
def vw(im,cx,cy,z):
    h_,w_=im.shape[:2];w,h=VW/z,VH/z;cx=min(max(cx,w/2),w_-w/2);cy=min(max(cy,h/2),h_-h/2);A=np.array([[1/z,0,cx-w/2],[0,1/z,cy-h/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REFLECT_101),(lambda x,y:(int((x-cx+w/2)*z),int((y-cy+h/2)*z)))
# ------------------------------------------------ copying
def _cyt():
    v=.30+.07*noise(H,W,16,3)+.05*noise(H,W,3,4)+.22*np.exp(-((X-120)**2+(Y-230)**2)/16000.);im=rl(v,'021a22 042e36 084a50 0e666a 188684 36a89e').astype(np.uint8);r=np.random.default_rng(2)
    for i in range(70):
        x,y,s=r.uniform(0,W),r.uniform(70,450),r.uniform(3,6)
        if abs(y-240)>62:_b(im,x,y,s,hx('0a3c46 14606a 268a8c 4cb4ac'),(2,24,30))
    for y0,s in((52,1),(468,-1)):    # the waxy coat, cut through
        d=(Y-(y0+5*np.sin(X/26.)))*s;k=(d<16);q=rl(.45+.030*d+.20*(np.sin(X*.9)>0)*(d>2)+.02*noise(H,W,2,5),'06343a 0c5a5c 1c8a84 46b8a8 86dcc8 c8f4e6');im[k]=q[k];im[np.abs(d-16)<1.4]=(2,18,24);im[d<-14]=(20,6,26)
    return im
CYT=_cyt();_r=np.random.default_rng(21);SEQ=_r.integers(0,4,40);NC=['12306e 2456a8 4486da 82b8f6 d2ecff','5a1240 902260 c44688 ea82b4 ffd0e6','16502c 28804a 4eb06c 90d89a dcf8d8','5c5a6a 8c8a9c b8b8c8 dee0ea ffffff'];NC=[hx(q) for q in NC];BAD=hx('6a2a02 a85206 e88418 ffb840 ffe8a8');IBAD=9
BX=lambda i:22+i*27
def copying(t,x):
    """x = how far the copier has got (canvas px); above the original, below the copy"""
    im=CYT.copy();r=np.random.default_rng(4)
    for i in range(14):
        a=r.uniform(0,6.28);px,py=(r.uniform(0,340)+t*18*(1+i%3))%330-10,r.uniform(90,430)+4*math.sin(t*2+a)
        if abs(py-240)>58:_b(im,px,py,6,NC[i%4],(4,20,26))
    yA=lambda q:208+5*math.sin(q/34.+t*1.4);yB=lambda q:276+5*math.sin(q/34.+t*1.4)
    xs=np.arange(0,W,3)
    for f,lim in((yA,W+9),(yB,x)):
        p=np.array([(q,f(q)+(-13 if f is yA else 13)) for q in xs if q<lim])
        if len(p)>1:
            p=[p.round().astype(np.int32)];cv2.polylines(im,p,False,(20,6,26),11);cv2.polylines(im,p,False,(148,110,196),8);cv2.polylines(im,[p[0]-[0,2]],False,(206,180,238),2)
    for i in range(11):
        q=BX(i);bad=i==IBAD;_b(im,q,yA(q)+2,10,NC[SEQ[i]],(16,4,22))
        if q<x:
            _b(im,q,yB(q)-2,10,BAD if bad else NC[SEQ[i]],(16,4,22));cv2.line(im,(q,int(yA(q)+14)),(q,int(yB(q)-14)),(20,6,26),5);cv2.line(im,(q,int(yA(q)+14)),(q,int(yB(q)-14)),(240,150,40) if bad else (190,170,220),2)
    if x<W+30:       # the copier
        m=(((X-x)/25)**2+((Y-244)/58)**2<1+.05*np.sin(np.arctan2(Y-244,X-x)*5+t*7));bevel(im,m,'3a1450 5c2476 843c9e ac5ec0 cc88da e6b8ee f8e4fc',14,.95,.03*noise(H,W,3,6))
        cv2.ellipse(im,(int(x),244),(9,24),0,0,360,(40,12,56),-1)
    return im,(BX(IBAD),yB(BX(IBAD))-2)
# ------------------------------------------------ lock: the drug's landing place
def drugpts(x,y,a,s=1.):
    c,z=math.cos(a),math.sin(a);p=[(-34,-34),(34,-34),(40,-10),(15,2),(15,40),(0,52),(-15,40),(-15,2),(-40,-10)];return [(x+s*(u*c-v*z),y+s*(u*z+v*c)) for u,v in p]
def lock(t,xy,rot,mut,hit=0.):
    """mut 0..1: the slot is changed and an amber bead sits in it"""
    im=CYT.copy();wob=1.5*math.sin(t*3);r=np.random.default_rng(4)
    for i in range(12):px,py=(r.uniform(0,340)+t*16*(1+i%3))%330-10,r.uniform(80,240)+4*math.sin(t*2+i);_b(im,px,py,4,NC[i%4],(4,20,26))
    th=np.linspace(0,2*math.pi,80,endpoint=False);w=1+.05*np.cos(3*th+.6)+.04*np.cos(5*th+2)+.012*np.sin(t*3+4*th);b=poly([(150+116*w[i]*math.cos(a),350+88*w[i]*math.sin(a)+wob) for i,a in enumerate(th)])
    g=lp(19,8,mut);dep=lp(60,26,mut);ty=262+wob;n=poly([(150-g,ty-40),(150+g,ty-40),(150+g,ty+dep-14),(150,ty+dep),(150-g,ty+dep-14)]);n2=poly([(150-46,ty-40),(150+46,ty-40),(150+44,ty+8),(150+g,ty+20),(150-g,ty+20),(150-44,ty+8)]) ;b&=~n&~n2
    bevel(im,b,'082c30 0e4a4c 16706c 28968a 54baa6 94dcc6 d8f8ea',16,.92,.05*noise(H,W,5,16)+.03*noise(H,W,2,17))
    if mut>.05:_b(im,150,ty+dep+14,13*mut+1,BAD,(40,12,4));halo2(im,150,ty+dep+14,40,(255,190,70),.5*mut)
    bevel(im,poly(drugpts(*xy,rot)),'081c50 123a8c 2060c8 3c8cf0 7cbcfc c4e4ff ffffff',9,1.)
    if hit>0:
        for j in range(9):a=-2.9+j*.33;R=lp(16,70,hit);cv2.circle(im,(int(150+R*math.cos(a)),int(ty+2+R*.8*math.sin(a))),max(1,int(4*(1-hit))),(255,226,130),-1)
    return im
def halo2(im,x,y,r,col,k):
    x0,x1,y0,y1=max(0,int(x-r)),min(im.shape[1],int(x+r)+1),max(0,int(y-r)),min(im.shape[0],int(y+r)+1)
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/r;q=(d<1)&(TL[y0:y1,x0:x1]<k*(1-d**1.2));s=im[y0:y1,x0:x1];s[q]=dclip(s[q]*.45+np.array(col)*.62)
# ------------------------------------------------ months
MX=(96,204);MY=(96,222,316)
def _tile(col):
    z=np.zeros((86,96,3),np.uint8);z[:]=(250,244,228);n=TL[:86,:96];z[n>.62]=(240,232,212);z[:16]=col;z[14:16]=(np.array(col)*.7).astype(np.uint8);z[:2]=dclip(np.array(col)*1.2+20)
    for x in(22,74):cv2.circle(z,(x,7),4,(60,40,50),-1);cv2.circle(z,(x,6),2,(230,226,220),-1)
    return z
def months(t,k,ta,tb,run):
    MY=(lp(212,88,ss(t,tb-.05,tb+.22)),196,288)
    """k = tiles shown 0..6 ; run = months lived 0..6"""
    im=KITW.copy();o=(im@np.array([.3,.59,.11]))[...,None];im=dclip(im*.55+o*.25+np.array([20,16,30]))
    for i in range(6):
        a=(ta+i*.16) if i<2 else (tb+.10+(i-2)*.13);q=t-a
        if q<=0:continue
        u=cl(q/.14);x,y=MX[i%2],MY[i//2];s=lp(1.5,1.,ss(u,0,1));z=_tile((30,120,200) if i<2 else (226,120,40));L=('b','y','w','p') if i<2 else ('y','p')
        w=run-i;n=int(cl(w)*20)
        for j in range(20):
            cx,cy=10+(j%10)*8,62+(j//10)*10;z[cy:cy+7,cx:cx+6]=(60,186,130) if j<n else (214,204,190)
            if j<n:z[cy+1,cx+1:cx+5]=(170,240,200)
        h_,w_=int(86*s),int(96*s);z=cv2.resize(z,(w_,h_),interpolation=0);x0,y0=int(x-w_/2),int(y-h_/2)
        sh=im[max(0,y0+6):y0+h_+6,max(0,x0+5):x0+w_+5];sh[:]=(sh*np.array([.5,.46,.56])).astype(np.uint8);r=im[max(0,y0-2):y0+h_+2,max(0,x0-2):x0+w_+2];r[:]=(24,14,30);d=im[max(0,y0):y0+h_,max(0,x0):x0+w_];d[:]=z[max(0,-y0):max(0,-y0)+d.shape[0],max(0,-x0):max(0,-x0)+d.shape[1]]
        for j,n_ in enumerate(L):
            qq=q-.16-j*.05
            if qq>0:
                e=TAB[n_+'f'];sc=(.185 if i<2 else .235)*(1+.5*(1-ss(qq,0,.10)))*(1.25 if i>1 else 1);px=x+((j-1.5)*22. if i<2 else (j-.5)*36);im_=cv2.resize(e['im'],None,fx=sc,fy=sc,interpolation=cv2.INTER_NEAREST);m_=cv2.resize(e['m'].astype(np.uint8),(im_.shape[1],im_.shape[0]),interpolation=0)>0;hh,ww=m_.shape;px,py=px-ww/2,y-7-hh/2+1.2*math.sin(t*3+i+j);spr(im,np.zeros_like(im_)+np.array([150,140,140],np.uint8),m_,px+2,py+3);spr(im,im_,m_,px,py)
    return im
# ------------------------------------------------ drugs falling as rain
def rain(v,z,C,t,col,t0,t1,n=70,zr=(-1.8,1.6),xr=1.2,seed=1,shield=(),avoid=()):
    """drops from the ceiling; shield=[(x,z,r)] throw them off; only drops released in t0..t1"""
    r=np.random.default_rng(seed);dk,mid,hi=DC[col];P=.42
    for i in range(n):
        ph=r.uniform();x0,z0=r.uniform(-xr,xr),r.uniform(*zr);u=t/ (P*1.9)+ph;k=math.floor(u);born=(k-ph)*P*1.9;q=(u-k)*1.9
        if not(t0<=born<=t1) or (x0/1.36)**2+(z0/1.92)**2>.9:continue
        x0+=.13*math.sin(k*7.+i);hs=None
        if any(math.hypot(x0-sx,z0-sz)<sr for sx,sz,sr in avoid):continue
        for sx,sz,sr in shield:
            if math.hypot(x0-sx,z0-sz)<sr:hs=FY+.50
        top=1.05;fl=FY if hs is None else hs
        if q<1:
            y=lp(top,fl,q**1.35);a=C.pj((x0,y,z0));b=C.pj((x0,min(top,y+.07+.08*q),z0));X0,Y0=int(a[0]),int(a[1]);w=max(1,int(round(C.f*.017/a[2]))) if a[2]>.12 else 0
            if not w or w>7 or not(-20<X0<VW+20) or not(-20<Y0<VH+20):continue
            yy,xx=min(VH-1,max(0,Y0)),min(VW-1,max(0,X0))
            if z[yy,xx]<a[2]-.03:continue
            p1=(int(b[0]),int(b[1]));L_=max(w*3,min(w*6,Y0-p1[1]));dx_=(p1[0]-X0)*L_/max(1,Y0-p1[1]);tl=(int(X0+dx_),Y0-int(L_));cv2.fillPoly(v,[np.array([(X0-w-1,Y0),(X0+w+1,Y0),(tl[0]+1,tl[1]-1),(tl[0]-1,tl[1]-1)],np.int32)],dk);cv2.fillPoly(v,[np.array([(X0-w,Y0),(X0+w,Y0),tl],np.int32)],mid);cv2.circle(v,(X0,Y0),w+1,dk,-1);cv2.circle(v,(X0,Y0),w,mid,-1);cv2.circle(v,(X0-w//3,Y0-w//3),max(1,w//2),hi,-1)
        elif hs is None:
            e=(q-1)/.9;a=C.pj((x0,FY+.005,z0))
            if a[2]<.12 or e>.8:continue
            X0,Y0=int(a[0]),int(a[1]);R=C.f*.10*e/a[2]
            if 0<=X0<VW and 0<=Y0<VH and z[Y0,X0]>a[2]-.06 and R<60:cv2.ellipse(v,(X0,Y0),(int(R)+1,int(R*.38)+1),0,0,360,mid if e<.5 else dk,1)
        else:                                       # thrown off: two beads arc away
            e=(q-1)/.9
            for s in(-1,1):
                a=C.pj((x0+s*.36*e,hs+.42*e-1.25*e*e,z0+.10*e))
                if a[2]<.12:continue
                w=max(1,int(round(C.f*.013/a[2])));X0,Y0=int(a[0]),int(a[1]);cv2.circle(v,(X0,Y0),w+1,dk,-1);cv2.circle(v,(X0,Y0),w,mid,-1);cv2.circle(v,(X0,Y0),max(0,w//2),hi,-1)
# ------------------------------------------------ gauge
def gauge(v,t,k,odd,t0=-9,y=24):
    """twelve little rods: how many germs are left; odd 0..1 = share wearing the other coat"""
    y=int(lp(-50,y,ss(t,t0,t0+.16)))
    if y<0:return
    v[y+4:y+38,18:260]=(10,4,14);v[y-2:y+36,12:258]=(24,10,28);v[y-1:y+35,13:257]=(196,150,110);v[y+1:y+33,15:255]=(34,14,34);txt(v,(20,y+1),'GERMS',VT(32),(250,232,204))
    n=k*12
    for i in range(12):
        x=94+i*13;on=n>i+.02;c=((250,160,52),(140,60,10),(255,226,160)) if (i<odd*12-.01) else ((52,190,178),(8,86,90),(200,250,238))
        if not on:c=((62,34,58),(48,24,46),(74,44,70))
        cv2.line(v,(x,y+8),(x+3,y+26),(10,2,14),9);cv2.line(v,(x,y+8),(x+3,y+26),c[1],7);cv2.line(v,(x,y+8),(x+3,y+26),c[0],5);cv2.line(v,(x-1,y+9),(x,y+15),c[2],1)

def stripe(v,z,C,z0,col,k=1.):
    """a coloured line lies on the floor under each curtain"""
    dk,mid,hi=DC[col]
    for x in np.arange(-1.25,1.25,.012):
        a=C.pj((x,FY+.004,z0))
        if a[2]<.12 or (x/1.36)**2+(z0/1.95)**2>.88:continue
        X0,Y0=int(a[0]),int(a[1]);w=max(1,int(C.f*.012/a[2]))
        if 0<=X0<VW and 0<=Y0<VH and z[Y0,X0]>a[2]-.05:
            q=v[max(0,Y0-w-1):Y0+w+2,max(0,X0-1):X0+2];q[:]=dk;q=v[max(0,Y0-w):Y0+w+1,max(0,X0-1):X0+2];q[:]=mid
