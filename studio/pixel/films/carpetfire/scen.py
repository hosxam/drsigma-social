import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/carpetfire']
from kit import *
import sec as S_
from sec import EMB,view2
AA='/home/claude/px/vid/carpetfire/a/'
pk=lambda n:pickle.load(open(AA+n+'.pkl','rb'))
LEGS=pk('leg');PEEL=pk('peel');WARD=pk('ward');RUG=pk('rug');RUN=pk('run')
PC=PEEL['PC'];CAM=PEEL['CAM'];TLc=np.tile(B8+.5,(66,38))[:H,:W];INK=(16,8,20)
_R=CAM['R'][2];VD=np.array([_R[2],_R[0],_R[1]]);TD=-(np.array([0,1.,0])-VD*VD[1]);TD/=np.linalg.norm(TD);SD=np.cross(VD,TD)
NZ=noise(H,W,5,3);NZ2=noise(H,W,2.2,8);LF=noise(256,256,9,21);LF=(LF-LF.min())/np.ptp(LF)
def prep(o,leg):
    q=o['A']-PC;o['u']=(q@TD).astype(np.float32);o['w']=(q@SD).astype(np.float32);o['ok']=leg&(np.abs(q@VD)<.055);return o
for k in('A','B'):
    for o in LEGS[k]:prep(o,o['leg'])
for o in PEEL['f']:prep(o,o['p']==1)
# irregular edge fixed to the skin, not to the screen
def rad(o):
    if 'r' not in o:a=np.arctan2(o['w'],o['u']);o['r']=np.hypot(o['u']/1.22,o['w'])*(1+.07*np.sin(a*3+1)+.05*np.sin(a*5+2)+.03*np.sin(a*9))
    return o['r']
def pink(im,o,s=1.):
    d=rad(o)/.0215;a=np.clip(1.12-d**2.6,0,1)*.86*s;k=o['ok']&(a>TLc);im[k]=np.clip(im[k]*.60+np.array([236,46,74])*.40,0,255).astype(np.uint8)
def under(im,o,t,sp,g=1.):
    """the fire below, seen through the skin like a glow"""
    if sp<=0:return
    u,w=o['u'],o['w'];i=((u*2600+t*3)%256).astype(int);j=((w*2600+t*7)%256).astype(int);n=LF[j,i];e=np.clip((sp-np.abs(u))/.016,0,1);b=np.clip(1-(np.abs(w+.002)/(.017+.012*n))**2,0,1);fr=np.exp(-((np.abs(u)-sp+.008)/.010)**2);v=e*b*(.45+.5*n+.35*fr)*g;k=o['ok']&(v*1.05>TLc);im[k]=(im[k]*.25+ramp(np.clip(v*1.05,0,.99),EMB,.7)[k]*.75).astype(np.uint8)
def pen(im,o,q):
    if q<=0:return
    a=(np.arctan2(o['w'],o['u'])/(2*np.pi)+.15)%1;r=rad(o);k=o['ok']&(np.abs(r-.0275)<.00165)&(a<q);im[k]=(34,28,96);k=o['ok']&(np.abs(r-.0275)<.0008)&(a<q);im[k]=(74,70,190)
def penpt(o,q):
    a=(q-.15)*2*np.pi;u,w=.0275*1.22*math.cos(a),.0275*math.sin(a);d=np.hypot(o['u']-u,o['w']-w)+(~o['ok'])*9;j=int(d.argmin());return j%W,j//W
BL=((.004,-.004,.0105),(-.016,.006,.0075),(.020,.006,.0065),(-.004,.014,.0060),(.012,-.017,.0052),(-.024,-.010,.0050))
def blist(im,o,q):
    """clear, smooth water blisters: nothing broken"""
    for i,(a,b,R) in enumerate(BL):
        r=R*ss(q,i*.10,i*.10+.4)
        if r<.001:continue
        du,dw=(o['u']-a)/r,(o['w']-b)/(r*.9);d=du*du+dw*dw;k=o['ok']&(d<1);e=o['ok']&(d>=1)&(d<1.32);im[e]=(im[e]*.55).astype(np.uint8);z=np.sqrt(np.clip(1-d,0,1));v=.52-.30*du+.05*z-.26*dw*-1+.10*(d>.75);im[k]=(im[k]*.32+ramp(np.clip(v,0,.99),hx('a86a4a d09868 ecc490 fae2b4 fff6de'),.6)[k]*.68).astype(np.uint8);h=o['ok']&(np.hypot(du-.34,dw+.36)<.20);im[h]=(255,255,250)
DK=((.0,.0,.0125),(-.026,.008,.0085),(.027,-.007,.0095),(.004,-.021,.0055))
def dusk(im,o,q):
    """dark, dry, flat patches: the skin is whole"""
    v=np.full(o['u'].shape,-9.,np.float32)
    for i,(a,b,R) in enumerate(DK):
        r=R*ss(q,i*.14,i*.14+.5)
        if r>.001:an=np.arctan2(o['w']-b,o['u']-a);v=np.maximum(v,1-np.hypot((o['u']-a)/1.25,o['w']-b)/(r*(1+.08*np.sin(an*3+i)+.05*np.sin(an*5))))
    k2=o['ok']&(v>-.34)&(TLc<.6);im[k2]=np.clip(im[k2]*.66+np.array([110,44,92])*.28,0,255).astype(np.uint8);k=o['ok']&(v>0);g=(im@np.array([.3,.59,.11]))/255.;c=ramp(np.clip(g*.95+.10,0,.99),hx('120e1c 221a2e 342a42 4a3c58 665672 867690'),.7);im[k]=c[k].astype(np.uint8)
HD=pickle.load(open('/home/claude/px/vid/boneclock/a/hand.pkl','rb'))
def glove(n):
    d=HD[n];a=d['im'][...,[0,2,1]].copy();a=np.clip(a*.42+d['im']*.44+18,0,255).astype(np.uint8);return a,d['m'],d['tips'][2]
GP,GR=glove('pt'),glove('gr')
def hand(im,g,x,y,rot,sc=.8,tip=None,sh=(10,14),penq=None):
    a,m,tp=g;tp=tp if tip is None else tip;A=cv2.getRotationMatrix2D(tp,rot,sc);A[0,2]+=x-tp[0];A[1,2]+=y-tp[1];h,w=m.shape
    if h<900:m=np.pad(m,((0,0),(0,0)))
    aa=cv2.warpAffine(a,A,(W,H),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;s=np.roll(np.roll(mm,sh[1],0),sh[0],1)&~mm;im[s]=(im[s]*np.array([.56,.56,.68])).astype(np.uint8)
    if penq is not None:
        P=lambda p:tuple(int(round(v)) for v in A@np.array([p[0],p[1],1.]));a0,b0,c0=P(tp),P((lp(tp[0],178,.16),lp(tp[1],190,.16))),P((160,250));q=[(c0,b0,13,INK),(c0,b0,10,(236,240,248)),(b0,a0,6,INK),(b0,a0,3,(60,56,170))]
        for u,v,wd,c in q:cv2.line(im,u,v,c,wd)
        cv2.line(im,(b0[0]-2,b0[1]),(c0[0]-2,c0[1]),(255,255,255),2)
    e=cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0;im[e]=INK;im[mm]=aa[mm]
PX=lambda o:(lambda d:(int(d.argmin())%W,int(d.argmin())//W))(np.hypot(o['u'],o['w'])+(~o['ok'])*9)
def leg(t,k=0.,who='A',day=0.,red=1.,sp=0.,penq=0.,bl=0.,du=0.,g=1.):
    L=LEGS[who];o=L[int(round(cl(k)*(len(L)-1)))];im=o['n'].copy()
    if day>0:q=TLc<day;im[q]=o['d'][q]
    if red:pink(im,o,red)
    if du>0:dusk(im,o,du)
    if sp>0:under(im,o,t,sp,g)
    if penq>0:pen(im,o,penq)
    if bl>0:blist(im,o,bl)
    r=np.random.default_rng(5)                              # dust in the lamp light
    for i in range(16):x=int((r.uniform(0,W)+t*r.uniform(-9,9))%(W-2));y=int((r.uniform(0,300)+t*r.uniform(3,9))%300);im[y:y+1,x:x+2]=np.minimum(255,im[y:y+1,x:x+2].astype(int)+46)
    return im,o
# ---------------------------------------------------------------- the score
def hud(v,t,see,feel,below=None,y=24,x=11,on=1.):
    R=[('YOU SEE',see,(255,120,140)),('HE FEELS',feel,(255,214,74))]+([('BELOW',below,(255,138,40))] if below is not None else []);w,h=220,len(R)*19+8;x=int(lp(-w-10,x,on));
    if x<-w:return
    a=max(0,x);v[y+3:y+h+3,max(0,x+3):x+w+3]=(6,6,12);v[y-1:y+h+1,max(0,x-1):x+w+1]=(18,16,24);v[y:y+h,a:x+w]=(16,18,40)
    for i,(n,q,c) in enumerate(R):
        yy=y+4+i*19;txt(v,(x+7,yy+8),n,VT(32),(232,236,250),'lm');z=q*10
        for j in range(10):
            a=x+117+j*10;f=cl(z-j);v[yy+3:yy+14,a:a+8]=(40,42,70)
            if f>.15:v[yy+3:yy+14,a:a+8]=c if f>.8 else tuple(int(m*.7) for m in c);v[yy+3:yy+5,a:a+8]=tuple(min(255,m+50) for m in c)
def shout(v,x,y,t,g=1.):
    """jagged rings: loud"""
    for i in range(3):
        q=(t*1.15+i/3)%1;R=50+72*q;a=np.linspace(-2.9,-.2,34);z=R+(5+5*q)*np.where(np.arange(34)%2,1,-1);P=np.stack([x+z*np.cos(a)*1.0,y+z*np.sin(a)],1).round().astype(np.int32)
        if q<.86:cv2.polylines(v,[P],False,(60,20,10),4);cv2.polylines(v,[P],False,(255,232,110) if q<.5 else (255,170,60),2)
def ward(t,kind,i,sky=0.):
    o=WARD[kind][i];im=o['n'].copy();k=o['sky'];im[k]=ramp(np.clip(.15+.55*(Y_/300),0,.99),hx('060a20 0c1638 162858 26407c'),.9).astype(np.uint8)[k];r=np.random.default_rng(3)
    for j in range(60):
        x,y=int(r.integers(0,W)),int(r.integers(0,300))
        if k[y,x]:im[y,x]=(255,226,150) if y>120 else (210,220,255)
    return im,o
# ---------------------------------------------------------------- carpet
def rug(t,q):
    """q 0..1 how far the ember ring has crept under the rug"""
    o=RUG;im=o['im'].copy();X,Z=o['X'],o['Z'];d=np.hypot(X+.35,(Z-.15)*1.1);R=.10+1.15*q;i=((X*230+t*5)%256).astype(int);j=((Z*230+t*8)%256).astype(int);n=LF[j,i];r_=d+.10*(n-.5);ring=np.exp(-((r_-R)/.075)**2);ins=np.clip((R-r_)/.12,0,1);v=ring*(.62+.4*n)+ins*(.20+.36*n);k=o['rug']&(v>TLc*.9+.08);im[k]=np.clip(im[k]*.42+ramp(np.clip(v*.92,0,.99),EMB,.8)[k]*.66,0,255).astype(np.uint8)
    hem=o['rug']&~(cv2.erode(o['rug'].astype(np.uint8),np.ones((9,9)))>0);lick=hem&(r_<R+.03)&(n+.25*ring>.52);im[lick]=ramp(np.clip(.45+.5*n,0,.99),EMB,.8).astype(np.uint8)[lick]
    near=(o['fl']|o['fr']);dd=np.maximum(np.abs(X)-.98,0)+np.maximum(np.abs(Z)-.74,0);l=np.exp(-dd/.22)*np.clip((R-d+.35)/.5,0,1);k=near&(l*.8>TLc);im[k]=np.clip(im[k]*1.05+np.array([84,34,6]),0,255).astype(np.uint8)
    r=np.random.default_rng(4)
    for a in range(22):                                     # thin smoke from the hem
        u=(t*.45+r.uniform())%1;x=70+r.uniform(0,220)+10*math.sin(t*1.3+a+u*4);y=330-r.uniform(-60,60)-130*u;s=int(3+8*u);z=(slice(max(0,int(y)-s),int(y)+s),slice(max(0,int(x)-s),int(x)+s));b=im[z]
        if b.size:yy,xx=np.mgrid[0:b.shape[0],0:b.shape[1]];m=(np.hypot(yy-s,xx-s)<s)&(TLc[:b.shape[0],:b.shape[1]]<.20*(1-u)*(q>.15));b[m]=np.clip(b[m]*.6+np.array([150,150,180])*.42,0,255).astype(np.uint8)
    return im
# ---------------------------------------------------------------- corridor
def sign(im,x,y,s,c,bad=0.):
    w=64;x,y=int(x),int(y);cv2.rectangle(im,(x-w-2,y-20),(x+w+2,y+20),INK,-1);cv2.rectangle(im,(x-w,y-18),(x+w,y+18),(14,18,44),-1);cv2.rectangle(im,(x-w,y-18),(x+w,y-16),c,-1);txt(im,(x,y+1),s,VT(32),c,'mm')
    if bad>0:
        for a,b,z in(((x-w,y-20),(x+w,y+20),0),((x+w,y-20),(x-w,y+20),.5)):
            q=cl((bad-z)*2)
            if q>0:e=(int(lp(a[0],b[0],q)),int(lp(a[1],b[1],q)));cv2.line(im,a,e,(60,6,16),8);cv2.line(im,a,e,(236,40,56),5)
def bag(im,x,y,sw,lab,pal,lv):
    c,s=math.cos(sw),math.sin(sw);f=lambda u,v:(int(round(x+u*c-v*s)),int(round(y+u*s+v*c)));Q=lambda *p:np.array([f(*q) for q in p],np.int32);w=36
    cv2.fillPoly(im,[Q((-w,8),(w,8),(w+3,14),(w+3,92),(w-6,102),(6-w,102),(-w-3,92),(-w-3,14))],INK);cv2.fillPoly(im,[Q((2-w,10),(w-2,10),(w+1,15),(w+1,91),(w-7,100),(7-w,100),(-w-1,91),(-w-1,15))],(206,224,238));t_=lp(96,14,lv);cv2.fillPoly(im,[Q((-w-1,t_),(w+1,t_),(w+1,91),(w-7,100),(7-w,100),(-w-1,91))],pal[0]);cv2.line(im,f(-w,t_),f(w,t_),(255,255,255),1);cv2.line(im,f(6-w,18),f(6-w,88),pal[1],3);cv2.line(im,f(0,0),f(0,9),INK,4);h=22 if len(lab)<2 else 40
    cv2.fillPoly(im,[Q((-w+1,36),(w-1,36),(w-1,36+h),(-w+1,36+h))],(250,248,240));cv2.polylines(im,[Q((-w+1,36),(w-1,36),(w-1,36+h),(-w+1,36+h))],True,(60,50,70),1)
    for i,l in enumerate(lab):txt(im,f(0,47+i*18),l,VT(32),(30,24,40),'mm')
    return f(0,101)
def run(t,xw,scanx=0.,bags=0.,glow=0.):
    """xw: canvas x of the trolley centre in the long corridor picture ; the picture scrolls under the runners"""
    bg=RUN['bg'];W2=bg.shape[1];im=np.concatenate([bg],1).copy();(ax,ay),(bx,by)=RUN['pt']['scan'],RUN['pt']['or'];sign(im,ax,ay+7,'SCANNER',(150,170,210),scanx);c=(80,240,160);sign(im,bx,by+7,'THEATRE',c)
    if glow>0:
        (x0,y0),(x1,y1)=RUN['dr']['or'];x0,y0,x1,y1=map(int,(x0,y0,x1,y1));m=(x0+x1)//2;hw=int((x1-x0)/2*glow)
        if hw>1:yy,xx=np.mgrid[y0:y1,m-hw:m+hw];im[y0:y1,m-hw:m+hw]=ramp(np.clip(.93-.35*np.abs(xx-m)/((x1-x0)/2)-.25*(yy-y0)/(y1-y0)+.02,0,.99),hx('1c6a74 3a9aa0 72c8c4 b4ecdf effff6'),.9);cv2.rectangle(im,(m-hw,y0),(m+hw,y1),INK,1)
    f=RUN['run'][int(t*13)%8];x0=int(round(xw-280));a,b=max(0,x0),min(W2,x0+560);k=f['m'][:,a-x0:b-x0];s=np.zeros((H,W2),bool);cv2_=np.zeros((H,W2),np.uint8);cv2.ellipse(cv2_,(int(xw),424),(170,9),0,0,360,1,-1);z=(cv2_>0)&(np.tile(B8+.5,(H//8+1,W2//8+1))[:H,:W2]<.55);im[z]=(im[z]*.5).astype(np.uint8);hx_,hy_=RUN['hook'];hx_+=x0
    for i in(0,1):
        q=ss(bags,i*.45,i*.45+.4)
        if q>0:sw=.09*math.sin(t*6.2+i);x=hx_+(20 if i==0 else 98);y=hy_-260*(1-q);e=(x-101*math.sin(sw),y+101*math.cos(sw));P=bez([e,(e[0]+3,e[1]+18),(hx_-24,hy_+150),(hx_-44,hy_+182)],14).round().astype(np.int32);cv2.polylines(im,[P],False,INK,4);cv2.polylines(im,[P],False,(224,238,246),2)
    im[:,a:b][k]=f['im'][:,a-x0:b-x0][k]
    if bags>0:
        for wd,cc in((5,INK),(3,(206,220,236))):cv2.line(im,(int(hx_-12),int(hy_)),(int(hx_+136),int(hy_)),cc,wd)
    for i,(lab,pal,lv) in enumerate(((('FLUID',),((120,196,240),(226,246,255)),.8),(('ANTI-','BIOTIC'),((246,196,84),(255,244,200)),.75))):
        q=ss(bags,i*.45,i*.45+.4)
        if q>0:sw=.09*math.sin(t*6.2+i);x=hx_+(20 if i==0 else 98);y=hy_-260*(1-q);e=bag(im,x,y,sw,lab,pal,lv)
    return im
# ---------------------------------------------------------------- phone
def phone(t,q):
    im=(WARD['w'][2]['n']*np.array([.34,.34,.44])).astype(np.uint8);k=TLc<.0;y=int(lp(560,96,ss(q,0,.24)));x0,x1=74,226;y1=y+270
    def rr(a,b,c,d,r,col):
        m=np.zeros((H+400,W),np.uint8);cv2.rectangle(m,(a+r,b),(c-r,d),1,-1);cv2.rectangle(m,(a,b+r),(c,d-r),1,-1);[cv2.circle(m,p,r,1,-1) for p in((a+r,b+r),(c-r,b+r),(a+r,d-r),(c-r,d-r))];m=m[:H]>0;im[m]=col if np.ndim(col)<2 else col[m]
    for i in range(3):
        z=(q*1.1+i/3)%1;R=int(60+130*z)
        if z<.9:cv2.circle(im,(150,y+92),R,(255,150,60) if z<.5 else (170,84,60),2)
    rr(x0+8,y+9,x1+8,y1+9,20,(6,6,14));rr(x0-2,y-2,x1+2,y1+2,21,INK);rr(x0,y,x1,y1,20,(196,204,224));rr(x0+3,y+3,x1-3,y1-3,17,(40,44,66));rr(x0+8,y+14,x1-8,y1-12,12,ramp(np.clip(.25+.5*np.exp(-((X_-150)**2+(Y_-y-90)**2)/2/70**2),0,.99),hx('160a34 2a1660 46289a 6a48c4 9a7ce4'),.9).astype(np.uint8))
    cy=y+88;cv2.circle(im,(150,cy),41,INK,-1);cv2.circle(im,(150,cy),39,(250,240,226),-1)       # surgeon badge: cap, mask, eyes
    cv2.ellipse(im,(150,cy+2),(23,26),0,0,360,(206,140,100),-1);cv2.ellipse(im,(150,cy-9),(26,21),0,180,360,(38,150,146),-1);cv2.rectangle(im,(124,cy-10),(176,cy-5),(24,110,112),-1);cv2.ellipse(im,(150,cy+13),(22,16),0,0,360,(150,214,226),-1);cv2.line(im,(131,cy+9),(169,cy+9),(96,160,180),1);cv2.line(im,(133,cy+15),(167,cy+15),(96,160,180),1)
    for s in(-1,1):cv2.ellipse(im,(150+9*s,cy+1),(5,3),0,0,360,(250,246,240),-1);cv2.circle(im,(150+9*s,cy+1),2,(40,20,20),-1)
    txt(im,(150,y+150),'SURGEON',VT(48),(255,255,255),'mm');n=int(q*3)%4;txt(im,(95,y+176),'CALLING'+'.'*n,VT(32),(255,196,120),'lm')
    for x,c,a in((118,(226,60,66),1),(182,(60,200,120),0)):cv2.circle(im,(x,y+220),19,INK,-1);cv2.circle(im,(x,y+220),17,c,-1);P=np.array([(-9,3),(-9,-2),(-5,-5),(5,-5),(9,-2),(9,3),(4,3),(4,-1),(-4,-1),(-4,3)] if a else [(-8,-7),(-4,-9),(-1,-3),(-4,-1),(2,5),(4,3),(9,6),(7,9),(2,9),(-7,1)])+np.array([x,y+220]);cv2.fillPoly(im,[P.astype(np.int32)],(255,255,255))
    return im
