"""the night office: everything on the desk is ray traced live by rt.c"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import ctypes,functools
ME='/home/claude/px/vid/firstdomino/'
_L=ctypes.CDLL(ME+'rt.so');_f=lambda a:a.ctypes.data_as(ctypes.POINTER(ctypes.c_float));_i=lambda a:a.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
MATS=dict(
 desk=('1a0906 2e1009 48190c 662712 85391a a24e26 bc6a38 d38a54 e6ae7c f4d2aa fff0d8',1),
 hide=('10030a 1e0610 320a18 4a1020 641a2a 7e2634 963840 b05450 c87a6c e0ac94 f8dcc8',2),
 paper=('5a4a44 7c6a5c 9e8c78 bcaa92 d2c2a8 e2d6bc eee6ce f6f1de fbf8ec ffffff ffffff',0),
 ivory=('4a3426 6c5138 8e7150 ae926c c8b088 dccaa4 ebdfc0 f5eed8 fcf8ea ffffff ffffff',4),
 brass=('2c1404 4e2806 78430a a26412 c4861e e0a834 f2c654 fbdc80 fff0b4 fffade ffffff',0),
 glass=('021812 04281c 083e2a 0c583a 12744a 1e925c 38b074 62cc92 98e4b8 ccf6da ffffff',0),
 wall=('0a0e24 101732 182244 213058 2c406c 3a5280 4c6894 6482a8 84a0bc aec2d0 dce8ec',3),
 dark=('05050a 0a0b14 11131f 191c2c 24283c 32384e 444c64 5c667e 7c879c a6b0c0 dce2ea',0),
 shelf=('10060a 1e0c0e 301514 46211c 5e3024 764230 8e583e a67454 c0956e dcbe98 f4e4cc',5),
 bred=('24040a 40080e 640e14 8c181c b02824 cc4030 e06044 ee8864 f8b290 fcd6be fff2e8',0),
 bteal=('021a20 052c34 0a444c 125e64 1e7a7c 329694 52b0aa 7cc8be aedcd2 d8f0e8 ffffff',0),
 bmust=('2e1602 502a04 784508 a0660e c48a1a e0aa30 f0c654 f8dc82 fdeeb4 fff8de ffffff',0),
 bplum=('140820 241036 3a1a52 522870 6c3c8c 8656a6 a076be ba9ad2 d4c0e4 eae0f2 ffffff',0),
 steel=('10141e 1c2230 2c3446 404a5e 586478 748094 929eb0 b0bac8 ced6de e8edf0 ffffff',0),
 bulb=('fff0b0 fff0b0 fff0b0 fff0b0 fff0b0 fff0b0 fff0b0 fff0b0 fff2c0 fffbe0 ffffff',0),
 floor=('0c0c1c 141528 1e2036 2a2e48 3a405c 4c5472 626c88 7c88a0 9ca8ba c2ccd6 eaf0f4',3),
 day=('6a5a4c 88745e a69074 c2ac8c d6c2a2 e6d6b8 f0e4cc f7f0de fcf9ee ffffff ffffff',3))
MI={k:i for i,k in enumerate(MATS)};PALA=np.concatenate([hx(v[0]).astype(np.float32).ravel() for v in MATS.values()]).astype(np.float32);STY=np.array([v[1] for v in MATS.values()],np.int32);BAY=(B8+.5).astype(np.float32).copy()
def Rm(rx=0,ry=0,rz=0):
    x,y,z=np.radians([rx,ry,rz]);cx,sx,cy,sy,cz,sz=math.cos(x),math.sin(x),math.cos(y),math.sin(y),math.cos(z),math.sin(z)
    return np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])@np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])
I3=np.eye(3)
NOSH,UNLIT,HALF,GLOSS,OPEN,REFL,NOLINE=1,2,4,8,16,64,128
class Sc:
    def __init__(s):s.p=[];s.q=[];s.t=[]
    def tex(s,a):
        if a is None:return -1
        for i,x in enumerate(s.t):
            if x is a:return i
        s.t.append(a);return len(s.t)-1
    def add(s,ty,c,h,mat,R=I3,t0=None,t1=None,tm=None,fl=0,bev=0.):
        s.p.append([ty,*c,*h,*np.asarray(R).T.ravel(),bev,0]);s.q.append([MI[mat],s.tex(t0),s.tex(t1),s.tex(tm),fl,0]);return s
    def box(s,c,h,m,**k):return s.add(0,c,h,m,**k)
    def cyl(s,c,r,hh,m,**k):return s.add(1,c,(r,hh,r),m,**k)
    def ell(s,c,h,m,**k):return s.add(2,c,h,m,**k)
    def card(s,c,h,m,t,**k):return s.add(3,c,(h[0],h[1],.001),m,t0=t,**k)
    def copy(s):o=Sc();o.p=list(s.p);o.q=list(s.q);o.t=list(s.t);return o
LAMP=(-.40,.335,-.30)
NIGHT=[[*LAMP,1.62,1.34,.78,.62,.05,.05,.12],[-1.2,1.5,.9,.16,.24,.46,2.2,.25,0,.25],[.55,.75,1.5,.62,.50,.36,1.1,.12,0,.30]];AMB=(.40,.38,.55)
class Cam:
    def __init__(s,pos,tgt,foc=330,roll=0,off=(0,0)):
        p,t=np.array(pos,float),np.array(tgt,float);f=t-p;f/=np.linalg.norm(f);r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f);a=math.radians(roll);r,u=r*math.cos(a)+u*math.sin(a),u*math.cos(a)-r*math.sin(a);s.p,s.r,s.u,s.f,s.foc,s.off=p,r,u,f,foc,off
    def __call__(s,q):
        d=np.asarray(q,float)-s.p;z=max(1e-3,d@s.f);return int(round(VW/2+s.off[0]+s.foc*(d@s.r)/z)),int(round(VH/2+s.off[1]-s.foc*(d@s.u)/z))
    def z(s,q):return max(1e-3,(np.asarray(q,float)-s.p)@s.f)
def shoot(S,cam,lights=NIGHT,amb=AMB,ns=4):
    P=np.array(S.p,np.float32);Q=np.array(S.q,np.int32);L=np.array(lights,np.float32);c=np.array([*cam.p,*cam.r,*cam.u,*cam.f,cam.foc,*cam.off],np.float32);A=np.array(amb,np.float32)
    n=len(S.t);T=[np.ascontiguousarray(a) for a in S.t];td=(ctypes.POINTER(ctypes.c_ubyte)*max(1,n))(*[a.ctypes.data_as(ctypes.POINTER(ctypes.c_ubyte)) for a in T]);tw=np.array([a.shape[1] for a in T] or [0],np.int32);th=np.array([a.shape[0] for a in T] or [0],np.int32)
    out=np.zeros((VH,VW,3),np.uint8);zb=np.zeros((VH,VW),np.float32);ib=np.zeros((VH,VW),np.int32)
    _L.render(VW,VH,_f(c),len(P),_f(P),_i(Q),n,td,_i(tw),_i(th),len(L),_f(L),_f(A),_f(PALA),_i(STY),_f(BAY),ns,out.ctypes.data_as(ctypes.POINTER(ctypes.c_ubyte)),_f(zb),_i(ib),0);return out
# ------------------------------------------------ flat art used as textures (RGBA)
def rgba(a,m=None):o=np.zeros(a.shape[:2]+(4,),np.uint8);o[...,:3]=a;o[...,3]=255 if m is None else np.where(m,255,0);return o
def sp(d,sm=True):return rgba(d['im'],d['m'])
INK=(26,32,96);TEAL=(12,74,84);PAPC=(246,238,216);GREYL=(188,178,160)
FW_,FH_=320,430;FHX,FHZ=.155,.208    # form texture, half size in metres
def shear(a,k=.18):h,w=a.shape[:2];return cv2.warpAffine(a,np.float32([[1,-k,k*h*.5],[0,1,0]]),(w,h),flags=0,borderValue=(0,0,0))
@functools.lru_cache(400)
def inkm(s,big=True):
    f=VT(48);im=np.zeros((60,FW_,3),np.uint8);txt(im,(8,4),s,f,(255,255,255));return shear(im)[...,0]>0
def fpt(u,v,c=(0,.004,0),ry=0.):
    """form texture pixel -> world"""
    q=np.array([(u/FW_*2-1)*FHX,0,(v/FH_*2-1)*FHZ]);return Rm(0,ry,0)@q+np.array(c)
RA,RB_=112,250                                   # y of the two written lines
@functools.lru_cache(700)
def form(a='',an=99,b='',bn=99,due=0,strike=0,hla=0,hlb=0,qm=0,stamp=0,hd=1):
    im=np.zeros((FH_,FW_,3),np.uint8);im[:]=PAPC;im[::7]=(240,231,206);im[0:52]=TEAL;im[52:55]=(226,170,60);txt(im,(FW_//2,27),'CAUSE OF DEATH',VT(48),(250,244,226),'mm')
    for y,h in((RA,hla),(RB_,hlb)):
        if h:im[y-34:y+58,6:FW_-6]=(255,224,120) if h==1 else (255,196,70)
        txt(im,(12,y-34),'A' if y==RA else 'B',VT(32),(255,250,236) if 0 else TEAL);cv2.rectangle(im,(6,y-32),(28,y-4),TEAL,2);im[y+50:y+53,10:FW_-10]=(90,84,92)
    txt(im,(40,RB_-34),'DUE TO',VT(32),(140,126,112))
    if due:
        n=int(due);y0=RA+62;y1=RB_-28;e=int(lp(y0,y1,n/10));im[y0:e,FW_-58:FW_-48]=(208,40,52)
        if n>=9:cv2.fillPoly(im,[np.array([(FW_-74,y1-14),(FW_-32,y1-14),(FW_-53,y1+6)])],(208,40,52))
    y=350
    for i,w in enumerate((210,150,250)):im[y+i*16:y+i*16+3,12:12+w]=GREYL
    im[404:407,150:306]=(90,84,92);p=np.array([(164,400),(172,384),(180,402),(190,380),(196,400),(212,390),(222,402),(240,386),(250,398),(276,392)],np.int32)
    if hd:cv2.polylines(im,[p],False,INK,2)
    for y,s,n in((RA,a,an),(RB_,b,bn)):
        if s:
            m=inkm(s);xs=np.nonzero(m.any(0))[0];w=int(lp(xs[0],xs[-1]+2,min(1,n/40)));m=m.copy();m[:,w:]=False;im[y-4:y+56][m]=INK
    if qm:txt(im,(FW_//2,RA+20),'?',VT(80),(208,40,52),'mm');txt(im,(FW_//2,RB_+12),'?',VT(80),(208,40,52),'mm')
    if strike:
        e=lp(6,FW_-6,strike/20);y=lambda x:RA+34-(x-6)*.05;cv2.line(im,(6,int(y(6))),(int(e),int(y(e))),(120,8,24),11);cv2.line(im,(6,int(y(6))),(int(e),int(y(e))),(226,34,52),7);cv2.line(im,(6,int(y(6))-1),(int(e),int(y(e))-1),(255,130,120),2)
    if stamp:
        t=np.zeros((90,290,3),np.uint8);cv2.rectangle(t,(5,5),(284,84),(255,255,255),6);txt(t,(145,46),'RETURNED',cv48(),(255,255,255),'mm');q=np.random.default_rng(5).random((90,290))<.10;t[q]=0
        A=cv2.getRotationMatrix2D((145,45),9,1.0);A[0,2]+=15;A[1,2]+=165;g=cv2.warpAffine(t,A,(FW_,FH_),flags=0)[...,0]>0;im[g]=(206,26,44)
    return rgba(im)
def cv48():return VT(64)
# domino faces : a window with a live picture above, the word below
DW,DH=240,440;DHX,DHY,DHZ=.080,.147,.019
_base={}
def base(col):
    if col not in _base:
        im=np.zeros((DH,DW,3),np.uint8);n=noise(DH,DW,18,3);im[:]=np.clip(np.array([244,234,208])+(n[...,None]*14),0,255);im[4:DH-4,4:8]=im[4:DH-4,-8:-4]=(196,176,140);im[4:8,4:-4]=im[-8:-4,4:-4]=(196,176,140);im[318:325,14:-14]=(70,40,30);cv2.circle(im,(DW//2,321),9,(70,40,30),-1);cv2.circle(im,(DW//2,321),7,(226,168,60),-1);cv2.circle(im,(DW//2-2,319),2,(255,240,190),-1);_base[col]=im
    return _base[col]
def dface(pic,w1,w2='',col=(150,24,40),lit=1.):
    im=base(0).copy();im[16:308,14:-14]=(18,10,18);im[19:305,17:-17]=pic[:286,:206] if lit==1 else np.clip(pic[:286,:206]*lit,0,255);f=VT(48)
    if w2:txt(im,(DW//2,356),w1,f,col,'mm');txt(im,(DW//2,400),w2,f,col,'mm')
    else:txt(im,(DW//2,378),w1,f,col,'mm')
    return rgba(im)
def pips(a,b,col=(60,30,30)):
    im=np.zeros((160,86,3),np.uint8);im[:]=(244,234,208);im[3:5,3:-3]=im[-5:-3,3:-3]=(196,176,140);im[3:-3,3:5]=im[3:-3,-5:-3]=(196,176,140);im[78:82,8:-8]=col
    G={0:[],1:[(1,1)],2:[(0,0),(2,2)],3:[(0,0),(1,1),(2,2)],4:[(0,0),(0,2),(2,0),(2,2)],5:[(0,0),(0,2),(2,0),(2,2),(1,1)],6:[(0,0),(0,1),(0,2),(2,0),(2,1),(2,2)]}
    for n,o in((a,0),(b,80)):
        for i,j in G[n]:c=(22+i*21,19+o+j*21);cv2.circle(im,c,7,col,-1);cv2.circle(im,(c[0]+1,c[1]+2),4,(110,66,52),-1)
    return rgba(im)
PIP=[pips(a,b) for a,b in((3,5),(6,2),(1,4),(5,5),(2,6),(4,3),(6,1),(2,2),(5,4),(3,6),(1,5))]
def word(s,col=(150,24,40),w=300,h=84,fs=48):
    im=np.zeros((h,w,3),np.uint8);im[:]=(246,236,210);im[3:6,3:-3]=im[-6:-3,3:-3]=(196,176,140);im[3:-3,3:6]=im[3:-3,-6:-3]=(196,176,140);txt(im,(w//2,h//2),s,VT(fs),col,'mm');return rgba(im)
# live pictures 206 x 286
MR=pickle.load(open(ME+'a/more.pkl','rb'))
def fit(im,m,sc,cx,cy,bg):
    A=np.float32([[sc,0,cx],[0,sc,cy]]);a=cv2.warpAffine(im,A,(206,286),flags=0);k=cv2.warpAffine(m.astype(np.uint8),A,(206,286),flags=0)>0;o=bg.copy();s=np.roll(np.roll(k,6,0),4,1);o[s]=(o[s]*.45).astype(np.uint8);o[k]=a[k];return o
def back(pal,seed,g):y,x=np.mgrid[0:286,0:206];return ramp(np.clip(.25+.12*noise(286,206,22,seed)+.5*np.exp(-(((x-g[0])**2+(y-g[1])**2)/(2*g[2]**2))),0,.99),hx(pal),.9)
BGL=back('060c22 0c1836 14284e 1e3c6a 2c5688 4478a4',2,(100,120,90));BGH=back('14060e 260a18 3c1024 541a30 70283e 8c3c50',4,(100,130,90))
def p_lung(t,sick=1.):
    b=1+.022*math.sin(t*2.0)*(1-.4*sick);im,m=MR['lung']['im'],MR['lung']['m'];s=MR['sick']['im'];k=max(0,min(1,sick));g=np.tile(B8+.5,(41,33))[:320,:260]<k;a=np.where(g[...,None],s,im);o=fit(a,m,1.0*b,-27-130*(b-1),28-120*(b-1),BGL)
    if sick>0:   # infected lobe : a slow pulse of heat
        y,x=np.mgrid[0:286,0:206];q=np.exp(-(((x-52)/34.)**2+((y-214)/22.)**2))*(.35+.25*math.sin(t*5));o=np.clip(o+(q[...,None]*np.array([150,90,0])*k),0,255).astype(np.uint8)
    return o
def _hp(i,still):
    a,m=(STILL if still else HB[i]);return a,m
def p_heart(t,mode='still'):
    a,m=(STILL if mode=='still' else HB[int((((t*1.7)%1-.15)%1)*24)]);ys,xs=np.nonzero(m);cx,cy=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2;s=min(196/(xs.max()-xs.min()),272/(ys.max()-ys.min()));return fit(a,m,s,103-cx*s,143-cy*s,BGH)
_rc=np.random.default_rng(8);CELLS=[(_rc.uniform(0,1),_rc.uniform(46,162),_rc.uniform(.5,1.1),_rc.uniform(8,13),_rc.uniform(0,3)) for _ in range(30)];BUG=[(_rc.uniform(0,1),_rc.uniform(44,164),_rc.uniform(.4,.9),_rc.uniform(0,180)) for _ in range(24)]
def _ves():
    y,x=np.mgrid[0:286,0:206].astype(float);n=noise(286,206,14,5);w=8*np.sin(y/40)+4*n;d=np.abs(x-103+w*.4);o=ramp(np.clip(.30+.14*n+.25*(1-d/72),0,.99),hx('1e0410 340818 4e0e22 6c182c 882838'),.9)
    wl=d>72;v=.55+.25*np.sin((d-72)*.55+n)+.12*n-.012*(d-72);q=ramp(np.clip(v,0,.99),hx('3a0c14 62161c 8c2a28 b0463a cc6a50 e4946e f4bf96'),.9);o[wl]=q[wl];o[(d>70)&(d<74)]=(252,206,170);o[(d>74)&(d<76)]=(40,6,14);return o
VES=_ves()
def p_sep(t):
    o=VES.copy()
    for u,x,s,r,a in CELLS:
        y=((u+t*s*.42)%1)*326-20;w=r*(.55+.45*abs(math.cos(a+t*1.6*s)));c=(int(x+3*math.sin(t*2+a)),int(y));ax=(int(r),max(3,int(w)));ro=math.degrees(a+t*.5)
        cv2.ellipse(o,c,(ax[0]+1,ax[1]+1),ro,0,360,(40,2,10),-1);cv2.ellipse(o,c,ax,ro,0,360,(176,24,38),-1);cv2.ellipse(o,(c[0]-1,c[1]-1),(int(ax[0]*.8),int(ax[1]*.75)),ro,0,360,(214,52,52),-1);cv2.ellipse(o,c,(int(ax[0]*.45),int(ax[1]*.4)),ro,0,360,(140,14,30),-1);cv2.circle(o,(c[0]-int(r*.5),c[1]-int(w*.5)),1,(255,190,170),-1)
    for i,(u,x,s,a) in enumerate(BUG):
        y=((u+t*s*.36)%1)*326-20;q=math.radians(a+40*math.sin(t*2+i));d=(6*math.cos(q),6*math.sin(q));c=(x+5*math.sin(t*1.7+i),y)
        for k in(-.55,.55):
            z=(int(c[0]+d[0]*k*1.4),int(c[1]+d[1]*k*1.4));cv2.circle(o,z,6,(8,30,10),-1);cv2.circle(o,z,5,(70,170,60),-1);cv2.circle(o,(z[0]-1,z[1]-1),3,(130,220,90),-1);cv2.circle(o,(z[0]-2,z[1]-2),1,(236,255,200),-1)
    return o
def T_(x,q=12):return int(x*q)/q
@functools.lru_cache(40)
def _fc(kind,k,extra=1.):
    t=k/12
    if kind=='heart':return dface(p_heart(t),'HEART','STOPPED',(96,40,60))
    if kind=='sep':return dface(p_sep(t),'SEPSIS','',(160,20,40))
    return dface(p_lung(t,extra),'PNEUMONIA','',(18,70,120))
def face(kind,t,extra=1.):return _fc(kind,int(t*12),extra)
@functools.lru_cache(4)
def rot180(kind):return np.ascontiguousarray(_fc(kind,0)[::-1,::-1])
# ------------------------------------------------ night city, clock
def _city(w=360,h=300,day=0):
    r=np.random.default_rng(12);y,x=np.mgrid[0:h,0:w].astype(float);o=ramp(np.clip(y/h*.95+.05*noise(h,w,30,2),0,.99),hx('050818 080d26 0e1636 172248 24325e 3a4678 5a5a8c') if not day else hx('4a90c8 6cacd8 90c4e2 b6d8ea dceaea f8ecd2 ffe6b0'),.9)
    if not day:
        for _ in range(60):a,b=r.integers(w),r.integers(int(h*.6));o[b,a]=(200,214,240)
        cv2.circle(o,(286,54),17,(240,232,200),-1);cv2.circle(o,(280,50),15,(252,248,226),-1);cv2.circle(o,(284,58),3,(216,206,176),-1)
    L=[]
    for lay_,(c0,hm,ws) in enumerate((((26,32,66),(60,130),(16,30)),((16,18,42),(40,105),(20,40)),((8,9,24),(24,70),(26,50)))):
        if day:c0=tuple(int(v*.5+g) for v,g in zip(c0,((128,150,176),(100,124,152),(74,96,122))[lay_]))
        a=-8
        while a<w:
            b=int(r.integers(*ws));q=int(r.integers(*hm));top=h-q;cv2.rectangle(o,(a,top),(a+b,h),c0,-1);o[max(0,top):h,max(0,a):max(0,a)+2]=tuple(min(255,int(v*1.5)+8) for v in c0)
            if r.random()<.4:cv2.line(o,(a+b//2,top),(a+b//2,top-int(r.integers(6,20))),c0,1)
            for yy in range(top+5,h-3,6):
                for xx in range(a+4,a+b-3,5):
                    if 0<=xx<w-2 and r.random()<(.36 if not day else .5):
                        c=[(255,214,120),(255,240,190),(120,200,230)][int(r.integers(3))] if not day else (200,220,232);o[yy:yy+2,xx:xx+2]=c;L.append((yy,xx))
            a+=b+int(r.integers(1,6))
        if lay_==0:      # one very tall stepped tower
            cx=118;c=(34,42,84) if not day else (120,144,172)
            for wd,tp in((19,150),(15,112),(11,80),(7,52),(3,26)):cv2.rectangle(o,(cx-wd,tp),(cx+wd,h),c,-1);o[tp:h,cx-wd:cx-wd+2]=(70,84,140) if not day else (190,206,220)
            cv2.line(o,(cx,26),(cx,4),c,2)
            for yy in range(40,h,7):
                for xx in range(cx-14,cx+15,5):
                    if tuple(o[yy,xx])==c and r.random()<.6:o[yy:yy+2,xx:xx+2]=(255,226,150) if not day else (220,234,240)
    return o,L
CITY,CLT=_city();CDAY,_=_city(day=1)
def city(t,day=0):
    if day:return rgba(CDAY)
    o=CITY.copy();k=int(t*4)
    for i in range(0,len(CLT),3):
        if (i*7919+k//((i%5)+3))%11==0:y,x=CLT[i];o[y:y+2,x:x+2]=(24,26,54)
    if int(t*1.4)%2:o[3:6,117:120]=(255,60,60)
    return rgba(o)
@functools.lru_cache(200)
def clock(h12,m,s):
    o=np.zeros((120,120,3),np.uint8);k=np.zeros((120,120),np.uint8);cv2.circle(k,(60,60),58,1,-1);cv2.circle(o,(60,60),58,(20,18,30),-1);cv2.circle(o,(60,60),55,(190,140,60),-1);cv2.circle(o,(60,60),50,(20,18,30),-1);cv2.circle(o,(60,60),48,(248,240,218),-1)
    for i in range(12):a=math.radians(i*30);q=38 if i%3 else 34;cv2.line(o,(int(60+q*math.sin(a)),int(60-q*math.cos(a))),(int(60+44*math.sin(a)),int(60-44*math.cos(a))),(40,34,50),2 if i%3 else 4)
    for a,l,w,c in((h12*30+m*.5,24,6,(26,24,40)),(m*6,38,4,(26,24,40)),(s*6,40,1,(214,40,50))):a=math.radians(a);cv2.line(o,(60,60),(int(60+l*math.sin(a)),int(60-l*math.cos(a))),c,w)
    cv2.circle(o,(60,60),4,(214,40,50),-1);return rgba(o,k>0)
# ------------------------------------------------ set
RW=Rm(0,0,90)
def lamp(S,on=1):
    x,y,z=LAMP;S.cyl((x,.010,z),.075,.010,'brass',fl=GLOSS);S.cyl((x,.024,z),.045,.006,'brass',fl=GLOSS);S.cyl((x,.18,z),.0085,.16,'brass',fl=GLOSS|NOSH);S.ell((x,.10,z),(.017,.022,.017),'brass',fl=GLOSS)
    S.add(1,(x,.332,z),(.066,.135,.066),'glass',R=Rm(-90,0,0)@Rm(0,0,90),fl=HALF|GLOSS|NOSH);S.box((x,.332,z+.066),(.137,.004,.004),'brass',fl=GLOSS|NOSH);S.add(1,(x,.332,z),(.016,.11,.016),'bulb',R=RW,fl=UNLIT|NOSH|NOLINE);S.cyl((x,.404,z),.010,.012,'brass',fl=GLOSS|NOSH);S.cyl((x+.09,.27,z+.03),.0022,.05,'brass',fl=NOSH);S.ell((x+.09,.215,z+.03),(.007,.009,.007),'brass',fl=GLOSS|NOSH)
def desk(S,form_=None,fc=(0,.003,.02),fry=0.,refl=0):
    S.box((0,-.03,0),(1.15,.03,.58),'desk',fl=(REFL if refl else 0),bev=.012);S.box((0,-.45,.50),(1.10,.39,.02),'desk',fl=NOSH);[S.box((x,-.17,.523),(.30,.085,.008),'desk',bev=.01,fl=NOSH) for x in(-.72,0,.72)];[S.ell((x,-.17,.54),(.016,.016,.014),'brass',fl=GLOSS|NOSH) for x in(-.72,0,.72)];S.box((0,.0005,.05),(.62,.001,.42),'hide');
    for z in(-.36,.46):S.box((0,.0012,z),(.61,.001,.004),'brass',fl=GLOSS)
    for x in(-.61,.61):S.box((x,.0012,.05),(.004,.001,.41),'brass',fl=GLOSS)
    if form_ is not None:S.box(fc,(FHX,.0012,FHZ),'paper',R=Rm(0,fry,0),tm=form_)
def room(S,t,clk=(2,0,0),day=0):
    k0=len(S.q);S.box((0,-.90,1.),(3,.05,3),'floor');S.box((-2.0,.9,0),(.05,2.4,2.),'wall' if not day else 'day');S.box((2.6,.9,0),(.05,2.4,2.),'wall' if not day else 'day')
    zb=-1.75;S.box((0,.9,zb-.05),(3.2,2.4,.05),'wall' if not day else 'day')
    S.card((.50,.86,zb+.012),(.52,.46),'wall',city(t,day),fl=UNLIT|NOLINE)
    for x in(-.04,.50,1.04):S.box((x,.86,zb+.03),(.022,.50,.03),'shelf')
    for y in(.38,.80,1.34):S.box((.50,y,zb+.03),(.56,.020,.03),'shelf')
    S.box((.50,.35,zb+.08),(.62,.018,.09),'shelf')
    s=np.random.default_rng(6)
    S.box((-.86,.72,zb+.02),(.50,1.3,.01),'dark')
    for y in(-.10,.28,.66,1.04,1.42):S.box((-.86,y,zb+.17),(.50,.014,.16),'shelf')
    for x in(-1.36,-.36):S.box((x,.72,zb+.17),(.018,1.3,.17),'shelf')
    for y in(-.086,.294,.674,1.054):
        x=-1.32
        while x<-.46:
            w=s.uniform(.022,.045);h=s.uniform(.11,.155);m=('bred','bteal','bmust','bplum','ivory','bteal','dark')[int(s.integers(7))]
            if s.random()<.86:S.box((x+w,y+h,zb+.18),(w-.002,h,.11),m,bev=.006);
            if s.random()<.86 and w>.03:S.box((x+w,y+h*1.25,zb+.292),(w*.55,h*.22,.002),'paper',fl=NOSH)
            x+=2*w+.002
    S.card((-.10,1.62,zb+.02),(.15,.15),'paper',clock(*clk),fl=NOSH)
    for q in S.q[k0:]:q[4]|=NOSH
def clutter(S):
    # mug of tea, stack of files, pen pot
    S.cyl((.50,.045,-.18),.036,.045,'bteal',fl=GLOSS);S.cyl((.50,.0905,-.18),.030,.0012,'bred');S.cyl((.50,.004,-.18),.058,.004,'steel',fl=GLOSS)
    for i,(m,a) in enumerate((('bplum',6),('bmust',-4),('bteal',9),('paper',2))):S.box((.80,.014+i*.026,-.16),(.12,.011,.16),m,R=Rm(0,a,0),bev=.003)
    S.cyl((-.76,.05,-.10),.036,.05,'brass',fl=GLOSS|OPEN)
    for i,(m,a,b) in enumerate((('bred',8,5),('dark',-7,9),('bmust',5,-9))):S.cyl((-.76+a*.0016,.10,-.10+b*.0012),.0045,.075,m,R=Rm(b,0,-a))
def dom(S,c,ang=0.,kind=None,tx=None,tb=None,h=(DHX,DHY,DHZ),ry=0.,lift=0.,mat='ivory',fl=8):
    """a slab standing at c (centre of its base) that tips toward +z about its front lower edge by ang degrees"""
    R=Rm(0,ry,0)@Rm(ang,0,0);pv=np.array([0,0,h[2]]);ce=np.array([0,h[1],0]);q=Rm(0,ry,0)@(pv+Rm(ang,0,0)@(ce-pv))+np.array(c)+[0,lift+.0015,0];S.box(q,h,mat,R=R,t0=tx,t1=tb,bev=.005,fl=fl);return q,R
def dust(v,cam,t,n=46,seed=2,c=(-.25,.22,-.1),r=(.5,.24,.4),col=(255,226,160)):
    g=np.random.default_rng(seed)
    for i in range(n):
        a=g.uniform(-1,1,3);s=g.uniform(.3,1);p=np.array(c)+np.array(r)*a+[.03*math.sin(t*.5*s+i),((t*.012*s+a[1])%2-1)*r[1]-a[1]*r[1],.02*math.cos(t*.4+i)]
        if cam.z(p)<.05:continue
        x,y=cam(p)
        if 0<=x<VW and 0<=y<VH and math.sin(t*1.3*s+i*2)>-.2:v[y,x]=np.clip(v[y,x]*.35+np.array(col)*.65,0,255)
# ------------------------------------------------ sprites in front of the camera
PEN=pickle.load(open(ME+'a/pen.pkl','rb'));DOC=pickle.load(open(ME+'a/doc.pkl','rb'))
def hand(v,xy,k='a',sc=1.,rot=0.,warm=1.):
    """pen tip at screen xy; its shadow falls to the right"""
    d=PEN[k];h,w=d['m'].shape;A=cv2.getRotationMatrix2D(d['tip'],rot,sc);A[0,2]+=xy[0]-d['tip'][0];A[1,2]+=xy[1]-d['tip'][1];a=cv2.warpAffine(d['im'],A,(VW,VH),flags=0);m=cv2.warpAffine(d['m'].astype(np.uint8),A,(VW,VH),flags=0)
    B=A.copy();B[0,2]+=16*sc;B[1,2]+=13*sc;s=(cv2.warpAffine(d['m'].astype(np.uint8),B,(VW,VH),flags=0)>0)&(m==0);v[s]=(v[s]*np.array([.42,.38,.50])).astype(np.uint8);m=m>0;v[m]=np.clip(a[m]*np.array([1.06,.95,.80])*warm,0,255).astype(np.uint8)
def spr2(v,a,m,x,y,sc=1.,rot=0.,mul=(1,1,1)):
    h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x-w/2;A[1,2]+=y-h/2;b=cv2.warpAffine(a,A,(VW,VH),flags=0);k=cv2.warpAffine(m.astype(np.uint8),A,(VW,VH),flags=0)>0;v[k]=np.clip(b[k]*np.array(mul),0,255).astype(np.uint8);return k
