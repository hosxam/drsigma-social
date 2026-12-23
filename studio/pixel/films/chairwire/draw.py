"""chairwire: everything that is drawn live"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/chairwire']
from kit import *
import functools
DD='/home/claude/px/vid/chairwire/a/';LD=lambda n:pickle.load(open(DD+n+'.pkl','rb'))
DM=np.tile(B8+.5,(66,38))[:H,:W];BV=np.tile(B8+.5,(66,38))[:VH,:VW]
N1=noise(H,W,1.3,41);N2=noise(H,W,5,42);N3=noise(H,W,16,43)
TEAL=(20,150,138);AMB=(230,150,30);VIO=(140,90,220);BLUE=(60,130,220)
dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
def glow(im,x,y,r,c,a,pw=1.,mask=None):
    h,w=im.shape[:2];x0,x1,y0,y1=int(max(0,x-r)),int(min(w,x+r+1)),int(max(0,y-r)),int(min(h,y+r+1))
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/r;k=np.clip(1-d,0,1)**pw*a>np.tile(DM,(2,2))[y0:y1,x0:x1]*.9
    if mask is not None:k&=mask[y0:y1,x0:x1]
    s=im[y0:y1,x0:x1];s[k]=np.clip(s[k]*.45+np.array(c)*.62,0,255).astype(np.uint8)
def dust(im,t,n=24,col=(255,226,190),s=1,mask=None):
    r=np.random.default_rng(s)
    for i in range(n):
        x,y=int((r.uniform(0,W)+t*r.uniform(-8,8)+4*math.sin(t+i))%W),int((r.uniform(0,H)-t*r.uniform(3,10))%H)
        if mask is None or mask[y,x]:im[y,x]=col
# ------------------------------------------------ gauge: how much signal reaches the wrist
def panel(v,x,y,w,h):v[y+3:y+h+3,x+3:x+w+3]=(6,6,12);v[y-2:y+h+2,x-2:x+w+2]=(10,8,18);v[y-1:y+h+1,x-1:x+w+1]=(104,112,136);v[y:y+h,x:x+w]=(18,18,32)
def signal(v,t,k,y=26,x=14):
    dead=k<.06;panel(v,x,y,186,26);txt(v,(x+7,y+13),'SIGNAL',VT(32),(255,150,140) if dead else (246,240,226),'lm');n=9;m=int(round(k*n))
    for i in range(n):
        a=x+92+i*10;on=i<m;c=((250,190,60) if k<.75 else (80,226,190)) if on else (46,44,64);v[y+6:y+20,a:a+8]=c
        if on:v[y+6:y+8,a:a+8]=tuple(min(255,q+50) for q in c)
    if dead and int(t*5)%2:v[y+5:y+21,x+91:x+182]=np.clip(v[y+5:y+21,x+91:x+182].astype(int)+np.array([100,0,0]),0,255).astype(np.uint8)
def tick(v,x,y,q,r=15):
    if q<=0:return
    r=int(r*(1.25-.25*ss(q,.08,.2))*min(1,q/.08));cv2.circle(v,(x,y),r+2,(14,12,20),-1);cv2.circle(v,(x,y),r,(26,160,120),-1);cv2.polylines(v,[np.array([(x-r*.45,y+r*.05),(x-r*.1,y+r*.4),(x+r*.5,y-r*.35)],np.int32)],False,(255,255,255),3)
# ------------------------------------------------ him, in the room
ROOM={k:LD(k) for k in('wake','hang','look','sleep','wide','doze')}
def clockhands(im,o,hh):
    x,y=o['pt']['clk'];p=o['pt']['ppm'];c=.85
    for i in range(12):
        a=i*math.pi/6;q=.135;X,Y=x+c*p*q*math.sin(a),y-p*q*math.cos(a)
        if 1<X<W-2 and 1<Y<H-2:im[int(Y)-(i%3==0):int(Y)+1,int(X):int(X)+1+(i%3==0)]=(50,36,40)
    for a,L,w,cc in((hh/12*2*math.pi,.080,3,(30,20,30)),((hh%1)*2*math.pi,.122,2,(30,20,30))):cv2.line(im,(int(x),int(y)),(int(x+c*p*L*math.sin(a)),int(y-p*L*math.cos(a))),cc,w)
    cv2.circle(im,(int(x),int(y)),2,(200,50,50),-1)
def rm(o,t,mode='a',hh=6.6,amt=None):
    im=o[mode].copy()
    if amt is not None:q=DM<amt;im[q]=o['a'][q]
    clockhands(im,o,hh);dust(im,t,26,(255,232,200) if mode=='a' else (150,170,220),3,~o['man']);return im
def soft(a,k=1.,r=7):
    l=cv2.GaussianBlur(a,(0,0),r)[::3,::3].astype(float)*k;l=np.floor((l+(BM[:l.shape[0],:l.shape[1],None]-.5)*26)/18)*18;return np.clip(l,0,255).astype(np.uint8).repeat(3,0).repeat(3,1)[:H,:W]
_a=ROOM['wide'][0]['a'];DBG=soft(cv2.resize(_a[10:205,18:130],(W,H),interpolation=1),.80);NBG=soft(cv2.resize(ROOM['wide'][0]['n'][60:320,20:170],(W,H),interpolation=1),.8)
_w=ROOM['wake'][0]['a'];HBG=soft(cv2.resize(_w[40:300,150:300],(W,H),interpolation=1),np.array([.62,.72,.82]),9)
# ------------------------------------------------ hands (real left hand, MakeHuman mesh)
SKN=hx('2a0d12 4c1a1c 74302a 9a4a38 ba664a d48660 e6a67c f2c29a fadcb8 fff0d8');RDN=hx('340c14 5e1a22 8a3030 ae4840 ca6452 de826a eca088 f6bca4 fcd6c0 ffecdc');GRY=hx('0e1022 1c1f3c 2e335a 454c78 5e6794 7a84ac 98a2c2 b6bfd6 d2d9e8 ecf0f8');GLV=hx('061a30 0a2c4c 10426a 185c8c 2478ac 3a94c6 5cb0da 8accea bce4f6 ecfaff')
class Hand:
    def __init__(s,o,nonail=()):
        h,w=o['m'].shape;bb=DM[:h,:w]-.5;v=o['v']*.96;ix=np.clip(np.floor(np.clip(v,0,.999)*10+bb*.62),0,9).astype(int)
        im=np.where((o['red']+bb*.7>.46)[...,None],RDN[ix],SKN[ix])*np.array([.93,.90,.90]);g=GRY[ix].copy();b=GLV[ix].copy();n=(o['nail']>0)&~np.isin(o['nail'],nonail);ne=o['ne']&~(np.isin(cv2.dilate(o['nail'].astype(np.uint8),np.ones((5,5))),nonail))
        for q,c in((im,(255,226,220)),(g,(206,214,240))):q[n]=np.clip(q[n]*.75+np.array(c)*.27,0,255);q[ne]=q[ne]*.72;q[o['e']]=(30,10,22)
        b[o['e']]=(6,14,34);s.skin,s.grey,s.glove=(q.clip(0,255).astype(np.uint8) for q in(im,g,b));s.m=o['m'];s.part=o['part'].astype(int);s.jp=o['jp'];s.wr=o['wr'];s.a=o['a'];s.b=o['b'];s.sh=np.roll(np.roll(s.m,9,0),7,1)&~s.m
    def draw(s,im,grey=None,sh=True):
        if sh:im[s.sh]=(im[s.sh]*.6).astype(np.uint8)
        a=s.skin
        if grey is not None:a=a.copy();a[grey]=s.grey[grey]
        im[s.m]=a[s.m]
SD=[Hand(o) for o in LD('side')];OP=[Hand(o,(4,)) for o in LD('opp')];DR=Hand(LD('dors')[0])
sidx=lambda q:int(round(cl(q)*14))
# numb patch: back of the hand, the web between thumb and index
_c,_s=math.cos(math.radians(-62)),math.sin(math.radians(-62));_u=((X_-204)*_c+(Y_-246)*_s)/36;_v=(-(X_-204)*_s+(Y_-246)*_c)/22;_R=np.hypot(_u,_v)+.06*np.sin(np.arctan2(_v,_u)*5)
def dorsal(t,k,im=None):
    im=HBG.copy() if im is None else im;dust(im,t,20);p=.5+.5*math.sin(t*6)
    g=DR.m&(_R<1.)&(DM<k*1.1);DR.draw(im,g)
    if k>.3:
        e=DR.m&(np.abs(_R-1)<.055);im[e]=(236,226,255);z=DR.m&(np.abs(_R-1.18-.12*p)<.05)&(DM<.6);im[z]=(170,130,250)
        r=np.random.default_rng(int(t*10));ys,xs=np.nonzero(g)
        for i in r.integers(0,len(ys),14):x,y=xs[i],ys[i];im[y,x-1:x+2]=(230,220,255);im[y-1:y+2,x]=(230,220,255)
    return im
def side(t,q,bg=None,dy=0,grey=0.,helper=None,cush=False):
    """q 0 lifted .. 1 hanging"""
    h=SD[sidx(q)];im=(DBG if bg is None else bg).copy();dust(im,t,22)
    if cush:im[CUM]=CUI[CUM]
    if helper is not None:                                 # a gloved hand under the palm lifts it
        g=SD[4];hx_,hy_=helper;put(im,g.glove*0+np.array([6,12,30],np.uint8),dil(g.m),hx_,hy_,1.,180);put(im,g.glove,g.m,hx_,hy_,1.,180)
    h.draw(im,None)
    if dy:im=np.roll(im,int(dy),0)
    return im
def cushion():
    im=np.zeros((H,W,3),np.uint8);u=np.abs((X_-14)/92);v=np.abs((Y_-294)/70);r=(u**3.1+v**3.1)**(1/3.1)+.02*np.sin(X_*.09)+.02*np.sin(Y_*.11);k=r<1;v_=.70-.0030*(X_-20)-.0036*(Y_-246)+.05*N2+.02*N1-.16*np.clip((r-.75)*4,0,1)+.10*np.sin((X_*.6+Y_)*.09+N3)*np.exp(-((Y_-264)/50)**2);im[k]=ramp(np.clip(v_,0,.99),hx('30080e 5a141e 8a2832 b84648 da6e60 f09a82 fcc6aa ffe8d4'),.8)[k];e=k&(r>.97);im[e]=(40,8,18);return im,k
CUI,CUM=cushion()
# ------------------------------------------------ the see-through left arm
AR=LD('arm');L0=AR['L0'];_q=min(AR['hum'],key=lambda o:abs(o['th']-180))['nerve'];_k=_q['m'][258:263]&(_q['b'][258:263]==0);_U=float(np.median(_q['u'][258:263][_k]));US={'full':_U,'hum':_U}
GOLDP=hx('3a1c04 6c3a08 9c5e10 cc861c ecac30 fccc50 ffe27c fff0ac fffad8 ffffff');DEADP=hx('16141e 2a2836 403e50 58566a 727086 8e8ca0 acaabc cac8d6 e4e2ec ffffff')
ABG=bgd('03060f 060d1e 0a1830 102444 18345c 224878',7,(150,220,150));GLP=hx('0a1834 122a54 1a3e74 285a98 3e7ebc 62a6d8 9cd4f0')
@functools.lru_cache(90)
def abase(kind,i,mus):
    o=AR[kind][i];im=ABG.copy();s=o['skin'];k=s['m'];v=np.clip((1-s['nz'].astype(float))**1.35*1.05+.08+.03*N3,0,.99);im[k]=ramp(v,GLP,.9).astype(np.uint8)[k];e=dil(k)&~k;im[e]=(130,206,240)
    b=o['bone'];im[b['m']]=np.clip(b['im'][b['m']]*np.array([.86,.86,.90]),0,255).astype(np.uint8);z=np.where(b['m'],b['z'].astype(float),-9)
    if mus:
        m=o['mus'];k=m['m']&(m['z']>z-.002);im[k]=m['im'][k] if mus==1 else (np.array([[.42,.42,.52]])*(m['im'][k]@np.array([.3,.59,.11]))[:,None]*1.5).clip(0,255)
    return im,z
def th2i(kind,th):A=AR[kind];return min(range(len(A)),key=lambda i:abs(A[i]['th']-th))
TS={}
def arm(t,kind,th,block=0.,grow=99.,mus=0,pulse=1.,sq=0.,sp=2.2,col=(255,255,236),t0=0.,first=False):
    """block 0..1: nothing passes the bruised spot. grow: nerve drawn up to this length. returns image, squeeze point"""
    i=th2i(kind,th);o=AR[kind][i];im,z=abase(kind,i,mus);im=im.copy();n=o['nerve'];u=n['u'].astype(float);us=US[kind];k=n['m']&(u<grow);fr=k&(n['z'].astype(float)>z-.0012);hid=k&~fr;v=n['v'].astype(float)
    ix=np.clip((v*10+DM*.8-.2),0,9).astype(int);dead=(u>us+.05)&(DM<block);im[hid&(DM<.42)]=(210,150,40);im[hid&dead&(DM<.42)]=(110,108,130)
    im[fr]=np.where(dead[...,None],DEADP[ix],GOLDP[ix])[fr].astype(np.uint8)
    if pulse>0:
        per=1.55;f=(t-t0)*sp-u
        q=((f%per)<(.17 if kind=='hum' else .30))&((f>0) if first else True)&((u<us) | (DM>=block));w=k&q;im[w&fr]=col;im[w&hid&(DM<.7)]=(255,240,170);im[dil(w&fr)&~k&(DM<.55)]=(255,206,90)
    im[fr&n['e']]=(50,22,4);tip=None
    if grow<L0[0]+L0[1]+1.2:
        g=k&(u>grow-.10);ys,xs=np.nonzero(g)
        if len(ys):tip=(xs.mean(),ys.mean());glow(im,*tip,20,(255,236,150),1.);im[int(tip[1])-2:int(tip[1])+3,int(tip[0])-2:int(tip[0])+3]=(255,255,255)
    if (kind,i) not in TS:ys,xs=np.nonzero(n['m']&(np.abs(u-us)<.05)&(n['b']==0));TS[(kind,i)]=(xs.mean(),ys.mean()) if len(ys) else (150,250)
    P=TS[(kind,i)]
    if sq>0:
        R=16 if kind=='full' else 34;p=(t*1.6)%1;glow(im,*P,R*1.5,(214,40,90),.75*sq);g=fr&(np.abs(u-us)<.20)&(DM<.7*sq);im[g]=(150,40,110);cv2.circle(im,(int(P[0]),int(P[1])),int(R*(.6+.8*p)),(255,90,110),1)
    return im,P,tip
# ------------------------------------------------ head: the order starts in the right half of the brain
GHP='050c20 0a1a38 12305a 1c4a7e 2e6ca4 4c94c8 7cc0e4 c0ecfc'
HD=LD('head');BR=HD['brain']
def _head():
    im=bgd('03060f 060d1e 0a1830 102444 18345c 224878',7,(150,220,150));m=HD['m'];g=ramp(np.clip(HD['v']*.80,0,.99),hx(GHP),.9);im[m]=(im[m]*.25+g[m]*.62).astype(np.uint8);o=dil(m)&~m;im[o]=(120,206,246);im[HD['e']&m]=(80,150,196)
    c=HD['cord'];im[dil(c['m'])]=(8,8,22);im[c['m']]=(c['im']*np.array([.75,.75,.85])).astype(np.uint8)[c['m']];k=BR['m'];im[dil(k)]=(6,6,18);im[k]=np.clip(BR['im']*np.array([.86,.80,.92]),0,255).astype(np.uint8)[k];return im
HBASE=_head();ys,xs=np.nonzero(BR['m']);BB=(xs.min(),xs.max(),ys.min(),ys.max());MOT=(BB[0]+.50*(BB[1]-BB[0]),BB[2]+.17*(BB[3]-BB[2]))
ORD=np.array(list(bez([MOT,(MOT[0]+4,MOT[1]+50),(HD['pt'][0]-4,HD['pt'][1]+10),(HD['pt'][0]-12,HD['pt'][1]+44)],40))+list(bez([(HD['pt'][0]-12,HD['pt'][1]+44),(124,300),(112,350),(92,519)],60))[1:],float)
def head(t,q):
    """q seconds since the order leaves"""
    im=HBASE.copy();p=.5+.5*math.sin(t*9);glow(im,*MOT,26+6*p,(255,220,110),.95);cv2.circle(im,(int(MOT[0]),int(MOT[1])),int(6+16*((t*1.7)%1)),(255,244,190),1)
    P=ORD.round().astype(np.int32);cv2.polylines(im,[P],False,(60,30,6),6);cv2.polylines(im,[P],False,(226,164,44),3);cv2.polylines(im,[P-[1,0]],False,(255,226,130),1)
    for j in range(5):
        i=int((q-.10-.42*j)*150)
        if 0<=i<len(ORD):x,y=ORD[i];glow(im,x,y,15,(255,236,150),1.);cv2.circle(im,(int(x),int(y)),4,(255,255,240),-1)
    return im
# ------------------------------------------------ slice: bone above, nerve, wood below
WOOD='2a0f08 4a1e10 6e341c 92502c b26e40 ca8c58 e0ac7a f2ceA2';WOOD=WOOD.lower()
CORT='6a5a44 948266 bca888 dccaa8 f0e4c8 fffaea';MARR='5a2416 8a4424 b86c3a dc9a58 f2c484'
MUSC='3a0a10 62141a 8c2626 b43e36 d2604c ea8a6e f8b89a';FATC='7a4a10 a8721e cc9a36 e8c05c f8e094'
NBG_=None
_ro=np.random.default_rng(12);CELL=[(x+_ro.uniform(-3,3)+(9 if j%2 else 0),y+_ro.uniform(-3,3)) for j,y in enumerate(range(0,140,13)) for x in range(0,320,17)]
TRAB=np.abs(noise(H,W,4.2,77,1.6));FIB=noise(H,W,1.4,78,9.);RING=None
def squeeze(t,k,heat=0.):
    """k 0..1: how hard the edge presses. returns image, nerve centre (x,y,rx,ry), wood top"""
    j=.7*math.sin(t*3.1);wt=lp(452,254,k)+j;x=X_;y=Y_;im=bgd('0a0a1c 101430 1a2044 262e5c',5,(150,470,140)).copy()
    R=62;wy=wt+R-np.sqrt(np.clip(R*R-np.clip(np.abs(x-150)-26,0,R)**2,0,None))      # rounded top of the rail
    wood=(y>wy)&(np.abs(x-150)<26+R)
    flat_=356+4*np.sin(x*.03+1);bot=np.minimum(flat_,wy+(np.abs(x-150)>84)*400);bot=cv2.GaussianBlur(bot.astype(np.float32),(0,0),9).astype(float);bot=np.minimum(bot,np.where(np.abs(x-150)<84,wy,999))
    b0=196+3*np.sin(x*.021)                                # under surface of the bone
    H_=np.maximum(bot-b0,1);f=(y-b0)/H_                    # 0 at the bone, 1 at the sleeve
    dark=lambda m,c=(26,8,16):im.__setitem__(m,c)
    # layers
    m=(y>=b0)&(f<.985);im[m]=ramp(np.clip(.44+.12*np.sin(f*34+N2*.9+.6*np.sin(x*.05))+.10*FIB+.05*N1-.12*k*np.exp(-((x-150)/60)**2),0,.99),hx(MUSC),.8)[m]
    m=(f>.70)&(f<.86);im[m]=ramp(np.clip(.52+.14*np.sin(x*.42+3*np.sin(f*20))*np.sin(f*60+x*.1)+.08*N1,0,.99),hx(FATC),.8)[m];m=np.abs(f-.70)<.012;dark(m,(96,30,24))
    m=(f>.86)&(f<.945);im[m]=ramp(np.clip(.62-.9*(f-.86)*3+.05*N1,0,.99),hx('6a2c22 a8583e d48a60 efb88a fde0bc'),.7)[m]
    m=(f>.945)&(f<1.0);im[m]=ramp(np.clip(.55+.2*np.sin(x*1.1)*np.sin(y*1.1)+.08*N2,0,.99),hx('10204c 1e3a7e 365eb0 5e8cd6 9cc0f2'),.7)[m];m=(np.abs(f-.86)<.010)|(np.abs(f-.945)<.012);dark(m,(40,10,20))
    # bone
    up=26+4*np.sin(x*.02+1);m=(y<b0)&(y>up);dc=np.minimum(b0-y,y-up);c=dc<27;im[m&c]=ramp(np.clip(.66-.010*dc+.07*np.sin(y*.9+N2)+.06*N1+.10*(dc<4),0,.99),hx(CORT),.8)[m&c]
    q=m&~c;im[q]=ramp(np.clip(.50+.10*N2+.08*N1,0,.99),hx(MARR),.8)[q];q&=TRAB<.17+.35*np.clip((40-dc)/14,0,1);im[q]=ramp(np.clip(.60+.12*N1+.10*N2,0,.99),hx(CORT),.8)[q];e=m&(np.abs(dc-27)<1.1);dark(e,(120,64,40));e=(np.abs(y-b0)<1.6)|(np.abs(y-up)<1.6);dark(e,(44,20,20));m=(y>b0+1.6)&(y<b0+4.5);im[m]=(236,214,190)
    m=y<up-1.6;im[m]=ramp(np.clip(.42+.12*np.sin(y*.9+N2)+.10*FIB,0,.99),hx(MUSC),.8)[m]
    # nerve, cut across: it lies on the bone in its groove
    gap=float((wt-196)*.70);ry=max(8.,min(25,gap*.21+1));rx=lp(33,49,cl((25-ry)/16.));cx=150;cy=float(b0[0,150])+5+ry
    d=((x-cx)/(rx+7))**2+((y-cy)/(ry+4.5))**2;m=d<1;im[m]=ramp(np.clip(.6+.1*N1,0,.99),hx('7a3a16 b87030 e6aa58 fcdc9c'),.7)[m];dark((d>=1)&(d<1.12))
    d=((x-cx)/rx)**2+((y-cy)/ry)**2;m=d<1;im[m]=(120,50,24);dead=ss(k,.75,1.)*heat
    FA=[(0,0,.36),(-.60,-.05,.30),(.60,.04,.30),(-.28,-.58,.26),(.32,-.56,.26),(-.30,.58,.26),(.30,.58,.27)]
    for i,(a,b,r) in enumerate(FA):
        fx,fy=cx+a*rx*.98,cy+b*ry*.98;dd=((x-fx)/(r*rx))**2+((y-fy)/(r*ry*1.12))**2;s=dd<1;ax=np.sin((x-fx)*1.5/(rx/33)+i)*np.sin((y-fy)*1.5*(24/ry)+i*2);v=np.clip(.60-.22*dd+.22*ax+.12*np.clip((fx-x)/rx+(fy-y)/ry,-1,1),0,.99);A=ramp(v,hx('4a2404 9c5e10 e0a02a fcd65c fff4b0'),.8);B_=ramp(v*.8,hx('1c0c24 3c1c48 64346e 90588e bc8cb4'),.8);u=s&(DM>=dead);im[u]=A[u];u=s&(DM<dead);im[u]=B_[u];dark((dd>=1)&(dd<1.22)&(d<1),(70,30,14))
    # vessels beside it
    for vx,cc in((-1,'4a0a10 9a1a20 d83c38 ff8a78'),(1,'101a44 26408c 4a70c8 90b4f0')):
        X0,Y0=cx+vx*(rx+20),cy+2;r=8*lp(1,.55,k);dd=((x-X0)/9.)**2+((y-Y0)/r)**2;s=dd<1;im[s]=ramp(np.clip(.75-.5*dd-.02*(x-X0),0,.99),hx(cc),.7)[s];dark((dd>=1)&(dd<1.35))
    # the rail: end grain
    rr=np.hypot(x-128,(y-wt-120)*.8);im[wood]=ramp(np.clip(.52+.15*np.sin(rr*.62+N2*1.2)+.05*N1-.0022*(x-150)-.16*np.clip((y-wy-60)/120,0,1)+.18*(y-wy<5),0,.99),hx(WOOD),.8)[wood];dark(dil(wood)&~wood,(30,8,8))
    return im,(cx,cy,rx,ry),wt
# ------------------------------------------------ the nerve cut lengthwise: an insulated cable
LANE=[-.76,-.38,0,.38,.76]
TIS=ramp(np.clip(.40+.10*N3+.10*np.sin(Y_*.16+X_*.03+N2)+.12*FIB.T[:H,:W] if FIB.T.shape==(H,W) else np.clip(.42+.10*N3+.14*np.sin(X_*.33+1.2*np.sin(Y_*.02)+N2*.7)+.04*N1,0,.99),0,.99),hx('16060e 2c0c18 481424 681e30 8a3040 ac4c54'),.9)
def cable(t,pinch=0.,bruise=0.,gap=0.,sig=0.,thin=0.,sp=230,t0=0.,only=None):
    """vertical nerve. pinch: waist, bruise: purple, gap: torn (px), sig 0 blocked..1 passes, thin: insulation lost at the bruise"""
    im=TIS.copy().astype(np.uint8);cy=250.;g=np.exp(-((Y_-cy)/44)**2);yy=Y_
    if gap>0:yy=np.where(Y_<cy,Y_+gap*np.clip((Y_-60)/190,0,1),Y_-gap*np.clip((440-Y_)/190,0,1))
    w=74*(1-.42*pinch*np.exp(-((Y_-cy)/38)**2))+(3*np.sin(Y_*.03+1));cx=150+7*np.sin(Y_*.013+.4)+.8*math.sin(t*2);x=(X_-cx)/w
    fr=np.zeros((H,W));cutm=np.ones((H,W),bool)
    if gap>0:e=gap+7*np.sin(X_*.55)+5*np.sin(X_*1.3+1)+3*np.sin(X_*.21);cutm=np.abs(Y_-cy)>e;x=x*(1+.10*np.exp(-((np.abs(Y_-cy)-gap)/22)**2))
    sh=(np.abs(np.roll(x,(8,8),(0,1)))<1.12);im[sh&(np.abs(x)>1.1)]=(im[sh&(np.abs(x)>1.1)]*.5).astype(np.uint8)
    m=(np.abs(x)<1.13)&cutm;v=np.clip(.62-.30*x-.30*np.abs(x)**6+.06*N1,0,.99);im[m]=ramp(v,hx('5a2a10 9a5a24 d08c44 f0be78 fee6b4'),.7)[m]
    q=(np.abs(x)<1.0)&cutm;im[q]=ramp(np.clip(.4+.06*N1+.1*N2,0,.99),hx('3a1620 5c2430 803a42 a85a58'),.8)[q]
    for i,l in enumerate(LANE):
        d=(x-l)/.158;s=np.abs(d)<1;node=np.abs(((yy+i*37)%86)-43)<3.2;my=s&cutm&~node;ed=np.abs(d)
        loss=thin*np.exp(-((Y_-cy)/40)**2);ok=ed<1-.52*loss
        A=ramp(np.clip(.70-.28*d-.35*ed**4+.05*N1,0,.99),hx('6a3c08 a86c14 dca22e f8cc5a ffeb9c fffbe0'),.75);u=my&ok;im[u]=A[u]
        cap=my&(np.abs(np.abs(((yy+i*37)%86)-43)-4.6)<1.2);im[cap]=(110,60,16);im[(np.abs(ed-1)<.10)&cutm&~node]=(70,30,14)
        ax=(ed<.27)&cutm;im[ax]=ramp(np.clip(.62-.3*d,0,.99),hx('16365c 2e6ea0 62b0dc bcecff'),.6)[ax]
    if bruise>0:
        rr=np.hypot(x*1.0,(Y_-cy)/58)+.10*N2;k=(rr<1)&(np.abs(x)<1.13)&(DM<bruise*np.clip(1.35-rr*1.1,0,.92));im[k]=np.clip(im[k]*np.array([.52,.34,.60])+np.array([52,10,62]),0,255).astype(np.uint8)
    # orders: beads of light
    for i,l in enumerate(LANE):
        for j in range(4):
            p=((t-t0)*sp+j*150+i*61)
            if only is not None and p<0:continue
            y=p%600-40;pas=((int(p//600)*7+i*3+j*5)%10)/10.<sig
            if y>cy-26-8*pinch and not pas:
                q=(y-(cy-26))/60.
                if q<.45 and gap==0:xx=float(cx[int(cl(cy-26,0,H-1)),0]+w[int(cy-26),0]*l);r=4+30*q;cv2.circle(im,(int(xx),int(cy-24)),int(r),(255,120,100) if q<.25 else (170,60,90),1)
                continue
            if gap>0 and abs(y-cy)<gap+4:continue
            if 0<y<H-1:xx=float(cx[int(y),0]+w[int(y),0]*l);glow(im,xx,y,17,(255,246,190),.95);im[max(0,int(y)-8):int(y)+8,int(xx)-2:int(xx)+3]=(255,255,244)
    e=(np.abs(np.abs(x)-1.13)<.022)&cutm;im[e]=(40,14,12)
    if gap>0:
        e=dil(m)&~dil(~m,1)&(np.abs(np.abs(Y_-cy)-gap)<16);b=(np.abs(x)<1.1)&(np.abs(Y_-cy)<gap+16)&~cutm&(dil(cutm&(np.abs(x)<1.1),5));im[b]=(74,10,22)
    return im,(150,cy)
def forceps(im,x,y,s=1,k=0.):
    """steel tips from the side, s=+1 from the right"""
    for o_,z in((-1,0),(1,1)):
        p=np.array([(x,y+o_*(3+5*k)),(x+s*60,y+o_*(9+7*k)-18),(x+s*220,y+o_*13-74)],float);a=np.array(bez([tuple(q) for q in p],14)).round().astype(np.int32)
        for w,cc in((13,(12,14,26)),(9,(110,126,150)),(5,(186,200,218)),(1,(250,252,255))):cv2.polylines(im,[a+[0,-1 if w<9 else 0]],False,cc,w)
def torn(t,q,close):
    """q seconds; close 0..1 the surgeon brings the ends together"""
    g=lp(46,2.5,close);im,_=cable(t,0,.25*(1-close),g,0.);d=np.hypot((X_-150)/1.05,(Y_-250));L=np.clip(1.25-d/185,.26,1.)if q>.0 else np.full((H,W),.8);im=np.clip(im*np.floor(L*7+DM)[...,None]/7*(1.12),0,255).astype(np.uint8)
    if close>.55:
        for i in range(int(6*ss(close,.55,1.)+.01)):
            x=96+i*21;y=250;cv2.line(im,(x-2,y-15),(x+3,y+15),(14,18,40),4);cv2.line(im,(x-2,y-15),(x+3,y+15),(110,170,250),2)
    return im,g
# ------------------------------------------------ face
exec((lambda s:s[s.index('SKP='):])(open('/home/claude/px/vid/sleeppar/sp_face.py').read()))
FDS=LD('face')
def groom(d):
    im=d['im'];s_=d['view']['s'];h,w=d['m'].shape;r=np.random.default_rng(7);hr=d['hr'];bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];K=s_/1120.;P=hx('0a0403 160906 24110a 361a10 4c2a1a 684028')
    n=gaussian_filter(r.standard_normal((h,w)),(2.0*K,.7*K));n/=n.std();lum=im.mean(-1)/60.;im[hr]=P[np.clip((lum*2.0+n*1.0+1.1+bb*.8).astype(int),0,5)][hr]
    y,x=np.mgrid[0:h,0:w];X=((x+.5-w/2)/s_)*1000;Yy=(d['view']['c'][1]-(y+.5-h/2)/s_)*1000
    sk=d['skin']
    for sd in(-1,1):e=((X-sd*8.6)/4.8)**2+((Yy-757.5+.12*(X*sd-8.6))/2.5)**2;im[sk&(e<1)]=(58,20,20);k=sk&(np.abs(((X-sd*12.5)/6.8)**2+((Yy-761)/7.2)**2-1)<.16)&(X*sd>13)&(Yy>755);im[k]=(im[k]*.66).astype(np.uint8)
    return d
from scipy.ndimage import gaussian_filter
FACE=Man(groom(FDS['face']));_fc={}
def face(t,talk=0.,blink=0.,brow=.3,gaze=(0,0),pain=0.,smile=0.):
    key=(round(talk,1),round(blink,1),round(brow,1),round(gaze[0]),round(pain,1),round(smile,1))
    if key not in _fc:
        o=1.-blink;a=FACE.face(open=(o,o),pup=(2.2,2.2),gaze=(key[3],0),mouth=key[0],brow=key[2],pain=key[4],smile=key[5]).astype(np.float32);d=FACE.d;_fc[key]=np.clip(a*(d['gn'].astype(np.float32)*.86+d['gl'].astype(np.float32)*.7),0,255).astype(np.uint8)
    im=HBG.copy();dust(im,t,20);m=FACE.m;im[dil(m)]=(14,8,16);im[m]=_fc[key][m];return im
# ------------------------------------------------ ambulance
AM=LD('amb')
def ambul(t,q):
    """q seconds since it appears: it brakes into the picture"""
    e=1-(1-cl(q/.55))**3;dx=int(lp(-300,0,e));b=AM['bg'];im=(b['im']*np.array([.40,.42,.66])).astype(np.uint8);im[~b['m']]=(16,14,40);rd=b['road'];f=int(t*7)%2;V_=AM['van']
    for k,cc,o in((0,(255,60,70),V_['red']),(1,(80,130,255),V_['blu'])):
        on=(f==k);L=np.zeros((H,W))
        ys,xs=np.nonzero(o);cx_,cy_=xs.mean()+dx,ys.mean()
        if on:d=np.hypot((X_-cx_)/1.3,Y_-cy_);g=(b['m'])&(DM<np.clip(1-d/210,0,1)*.75);im[g]=np.clip(im[g]*.75+np.array(cc)*.42,0,255).astype(np.uint8)
    m=np.roll(V_['m'],dx,1);a=np.roll(V_['im'],dx,1)
    if dx<0:m[:,W+dx:]=False
    a=(a*np.array([.80,.82,.98])).astype(np.uint8);im[dil(m)]=(8,8,20);im[m]=a[m]
    for k,cc,o in((0,(255,96,96),V_['red']),(1,(120,170,255),V_['blu'])):
        z=np.roll(o,dx,1)&m
        if f==k:im[z]=np.clip(im[z]*.4+np.array(cc)*.8,0,255).astype(np.uint8);ys,xs=np.nonzero(z);(glow(im,xs.mean(),ys.mean(),44,cc,.95),im.__setitem__((slice(int(ys.mean())-2,int(ys.mean())+3),slice(int(xs.mean())-4,int(xs.mean())+5)),(255,255,255))) if len(ys) else 0
    z=np.roll(V_['head'],dx,1)&m;ys,xs=np.nonzero(z)
    if len(ys):glow(im,xs.mean(),ys.mean(),34,(255,240,190),.9)
    r=np.random.default_rng(5)
    return im
def calendar(v,x,y,wk,flip,done=False):
    w,h=112,86;v[y+4:y+h+4,x+4:x+w+4]=(8,8,16);v[y-2:y+h+2,x-2:x+w+2]=(18,16,24);v[y:y+h,x:x+w]=CREAM[y:y+h,x:x+w];v[y:y+24,x:x+w]=(206,52,56);txt(v,(x+w//2,y+12),'WEEK',VT(32),(255,246,230),'mm')
    for i in(22,w-22):v[y-8:y+6,x+i-2:x+i+2]=(180,190,206)
    txt(v,(x+w//2+1,y+55),str(wk),VT(48),(24,150,110) if done else (24,18,32),'mm')
    if flip<1:k=int(60*(1-flip));v[y+24:y+24+k,x:x+w]=(214,208,190);v[y+24+k:y+26+k,x:x+w]=(90,84,90)
def zs(v,x,y,t,n=3):
    for i in range(n):
        p=((t*.55+i/n)%1);X_z,Y_z=int(x+26*p+6*math.sin(p*7+i)),int(y-86*p)
        if .04<p<.92 and 20<Y_z<430:txt(v,(X_z,Y_z),'z',VT(48 if p>.45 else 32),(246,240,255),'mm',(30,22,60))
