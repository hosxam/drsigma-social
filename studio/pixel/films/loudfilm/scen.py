"""props and places of loudfilm: film, light box, hair carpet, Mycoplasma, walled germ, hammer, ribosome, meters"""
import sys;sys.path[:0]=['/home/claude/px/vid/loudfilm','/home/claude/px']
from kit import *
from scipy.ndimage import gaussian_filter as gf
DD='/home/claude/px/vid/loudfilm/';pk=lambda n:pickle.load(open(DD+'a/'+n+'.pkl','rb'));X,Y=X_,Y_
bt=lambda h,w:np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w];BT=bt(H,W)
def rp(v,p,d=.8,b=None):p=hx(p) if isinstance(p,str) else p;b=bt(*v.shape) if b is None else b;return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+(b-.5)*d),0,len(p)-1).astype(int)].astype(np.uint8)
_b=lambda im,x,y,r,p,l:M.blob(im,x,y,r,r,p,l)
I32=lambda P:np.round(np.array(P,float)).astype(np.int32)
def fp(im,P,c,ol=None,w=1):
    cv2.fillPoly(im,[I32(P)],c)
    if ol is not None:cv2.polylines(im,[I32(P)],True,ol,w)
def vw(im,cx,cy,z):
    h_,w_=im.shape[:2];w,h=VW/z,VH/z;cx=cl(cx,w/2,w_-w/2);cy=cl(cy,h/2,h_-h/2);A=np.array([[1/z,0,cx-w/2],[0,1/z,cy-h/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:(int((x-cx+w/2)*z),int((y-cy+h/2)*z)))
def pst(im,a,m,x,y):
    """paste sprite with its top left at x,y, clipped"""
    x,y=int(round(x)),int(round(y));h,w=m.shape;x0,x1,y0,y1=max(0,x),min(im.shape[1],x+w),max(0,y),min(im.shape[0],y+h)
    if x1<=x0 or y1<=y0:return
    k=m[y0-y:y1-y,x0-x:x1-x];im[y0:y1,x0:x1][k]=a[y0-y:y1-y,x0-x:x1-x][k]
# ------------------------------------------------ the film
XV=pk('xrayv')['v'][74:412,3:297];XP=hx('020408 060d16 0e1a28 182a3c 263e54 385670 50728c 7090a8 92aec0 b6ccd8 d6e4ea f4fafc')
def _film(w):
    h=int(w*338/294);q=cv2.resize(XV,(w,h),interpolation=cv2.INTER_AREA);q=np.clip(q+(q-gf(q,1.))*.5,0,1);a=rp(q,XP,.85);e=max(3,w//45);a[:e]=a[-e:]=(6,9,14);a[:,:e]=a[:,-e:]=(6,9,14);a[0]=a[-1]=(70,96,116);a[:,0]=a[:,-1]=(70,96,116);m=np.ones((h,w),bool)
    for i in range(4):
        for yy in(i,h-1-i):m[yy,:4-i]=False;m[yy,w-4+i:]=False
    return a,m
FS=_film(183);FB=_film(262);FF=_film(294)
def film_at(im,F,cx,cy,rot=0.):
    """film centred at cx,cy on a canvas"""
    a,m=F;h,w=m.shape
    if rot:
        n=int(math.hypot(w,h))+2;A=cv2.getRotationMatrix2D((w/2,h/2),rot,1);A[:,2]+=[n/2-w/2,n/2-h/2];a=cv2.warpAffine(a,A,(n,n),flags=0);m=cv2.warpAffine(m.astype(np.uint8),A,(n,n),flags=0)>0;h=w=n
    s=np.zeros_like(a);s[:]=(30,50,60);x,y=cx-w/2,cy-h/2;x0,y0=int(x)+5,int(y)+6
    pst(im,a,m,x,y)
BOX=np.array(pk('box'));BCX,BCY=BOX[:,0].mean(),BOX[:,1].mean();print('box',BOX.round().tolist())
def clips(im,cx,y):
    y=int(y)
    for d in(-48,48):x=int(cx+d);cv2.rectangle(im,(x-7,y-7),(x+7,y+6),(40,50,64),-1);cv2.rectangle(im,(x-6,y-6),(x+6,y+5),(150,162,176),-1);cv2.line(im,(x-5,y-5),(x+5,y-5),(226,234,240),1)
WID=[q['im'] for q in pk('wide')];MED={k:q['im'] for k,q in pk('med').items()};WLK=[(q['im'][:,::-1],q['m'][:,::-1]) for q in pk('walk')];COR=pk('cor')[0]['im'];_b0=pk('bus')[0]
# ------------------------------------------------ bus stop: morning sky, palms, houses behind
def _bus():
    h,w=_b0['m'].shape;y,x=np.mgrid[0:h,0:w].astype(float);im=rp(.10+.75*(y/360)+.10*noise(h,w,30,5),'2a6ab0 4a90d0 7cb8e6 b0d8ee f4e6c8 fcd8a0',.9);r=np.random.default_rng(3);X0=0
    while X0<w:
        bw,bh=int(r.integers(44,86)),int(r.integers(90,190));c=[(196,150,128),(150,170,190),(214,186,150),(168,140,170)][int(r.integers(4))];y0=372-bh;im[y0:400,X0:X0+bw]=c;im[y0:400,X0+bw-6:X0+bw]=[int(q*.72) for q in c];im[y0:y0+3,X0:X0+bw]=[min(255,int(q*1.2)) for q in c]
        for wy in range(y0+12,360,20):
            for wx in range(X0+8,X0+bw-14,15):im[wy:wy+10,wx:wx+7]=(70,96,130) if r.random()<.7 else (250,224,150)
        X0+=bw+int(r.integers(0,16))
    for px in(392,512,590):
        P=bez([(px,400),(px+4,330),(px-3,270),(px+2,222)],20);cv2.polylines(im,[I32(P)],False,(40,24,20),9);cv2.polylines(im,[I32(P)],False,(132,92,60),6)
        for k in range(9):
            a=-math.pi*(k+.2)/8.4;Q=[(px+2+q*46*math.cos(a),222+q*34*math.sin(a)+22*q*q) for q in np.linspace(0,1,9)];cv2.polylines(im,[I32(Q)],False,(10,40,30),7);cv2.polylines(im,[I32(Q)],False,(40,128,72),4);cv2.polylines(im,[I32(Q)-[0,1]],False,(110,184,96),1)
    m=_b0['m'];im[m]=_b0['im'][m];return im
BUS=_bus()
def bus(t,x):
    im=BUS.copy();a,m=WLK[int(t*8.5)%8];cv2.ellipse(im,(int(x-18),484),(50,6),0,0,360,(88,78,90),-1);put(im,a,m,x,294,.93);return im
def walkcor(t,x=0.,speed=74.):
    o=int(round(190+t*speed-x))%600;im=COR[:,o:o+300].copy();j=int(t*8.)%8;a,m=WLK[j];s=np.zeros((520,300),bool);cv2.ellipse(im,(142,474),(52,7),0,0,360,(74,70,84),-1);put(im,a,m,158,302,.84);return im
# ------------------------------------------------ meters
def meter(v,a,b,y=26,al=1.,who=None):
    """two bars: how loud the film is, how loud the patient is"""
    x0,x1=14,256;y=int(round(y));v[y+3:y+63,x0+3:x1+3]=(8,8,14);v[y:y+60,x0:x1]=(12,24,34);v[y:y+2,x0:x1]=(150,200,200)
    for i,(n,q) in enumerate((('FILM',a),('PATIENT',b))):
        yy=y+5+i*27;txt(v,(x0+7,yy-3),n,VT(32),(236,240,230));bx=x0+106;n_=12
        for k in range(n_):
            on=k<q*n_-.01;c=(60,214,150) if k<4 else (250,190,60) if k<8 else (240,70,78);xx=bx+k*11;v[yy+3:yy+21,xx:xx+9]=c if on else (34,48,60)
            if on:v[yy+3:yy+6,xx:xx+9]=[min(255,int(z*.55+115)) for z in c]
# ------------------------------------------------ the hair carpet
CEL=hx('3a0a18 661428 942c3c bc4c52 dc7468 f29c84 fcc4a4 ffe6d0');IRR=hx('3c0410 700818 a81024 d42434 f04848 fc7460 ffa488 ffd6bc')
NUC=hx('140a36 281a5e 42308c 6250b2 8e80d0 bcb4ea');LUM=hx('04141c 08222e 0e3444 164a5c 226478');HRF=hx('5a5a6e 84808c');CK={}
def cells_(s,ys,red,seed=3,L=420):
    k=(s,ys,red)
    if k in CK:return CK[k]
    r=np.random.default_rng(seed);y,x=np.mgrid[0:H,0:L].astype(float);n1=noise(H,L,1.2,seed);n2=noise(H,L,6*s,seed+1);cw=42*s;h=92*s
    im=rp(np.clip(.38+.16*noise(H,L,30,9)+.08*np.sin(x/31+y/50)-.10*(y/ys),0,.99),LUM)
    e=np.cumsum(cw*r.uniform(.86,1.16,int(L/cw)+4))-cw;j=np.clip(np.searchsorted(e,x[0])-1,0,len(e)-2);wo=1.5*s*np.sin(y/(9*s));a,b=e[j][None]+wo,e[j+1][None]+wo;bot=ys+h+4*s*np.sin(x/(22*s));top=ys+1.5*s*np.abs(np.sin((x-e[j][None])/cw*3.14))*-1
    d=np.minimum(np.minimum(x-a,b-x),np.minimum(y-top,bot-y));kk=(y>=top)&(y<bot);u=(x-a)/(b-a);v=.40+.26*np.clip(d/(cw*.22),0,1)-.16*(u-.4)-.10*(y-ys)/h+.05*n2+.03*n1+r.uniform(-.05,.05,len(e))[j][None];im[kk]=rp(v,IRR if red else CEL)[kk];lw=max(1.2,1.2*s);im[kk&(d<lw)]=(46,6,22);q=kk&(d>=lw)&(d<lw*1.9)&(u<.5);im[q]=(255,206,186)
    for i in range(len(e)-1):
        cx=(e[i]+e[i+1])/2
        if i%5==3:
            for _ in range(24):gx,gy=r.uniform(-.32,.32)*cw,r.uniform(.05,.60)*h;_b(im,cx+gx*(1-gy/h*.6),ys+gy,4.6*s,hx('1c4a5c 34828a 62b8ac a4e0c8 e8fff0'),(12,40,52))
        else:
            M.blob(im,cx,ys+(.56+.06*(i%3))*h,10*s,14*s,NUC,(14,6,34));_b(im,cx-3*s,ys+(.53+.06*(i%3))*h,3*s,NUC[2:],(70,50,150))
            for ox,oy in((-.24,.20),(.22,.26),(.24,.88),(-.22,.86)):M.blob(im,cx+ox*cw,ys+oy*h,2.8*s,5.4*s,hx('5a200c 96421a cc7430 f0ac5c ffe2ac'),(54,14,14),rot=.3*ox)
    k_=y>=bot;im[k_]=rp(np.clip(.46+.12*np.sin((y+6*np.sin(x/26))/(3.6*s))+.08*n2,0,.99),'2a0a26 4c1a3c 743052 9c506c c47e8c e8b6b4')[k_];k_=(y>=bot)&(y<bot+5*s);im[k_]=rp(np.clip(.6+.1*n1,0,.99),'8a5c7c b48aa0 dcb8c4 f8e6e4')[k_]
    CK[k]=(im,e,set(i for i in range(len(e)) if i%5==3));return CK[k]
def beat(ph):
    ph%=1
    if ph<.34:q=ph/.34;q=q*q*(3-2*q);return lp(-.80,.78,q),-.35*math.sin(math.pi*q)
    q=(ph-.34)/.66;q=q*q*(3-2*q);return lp(.78,-.80,q),1.6*math.sin(math.pi*q)
_J=np.random.default_rng(17).uniform(-1,1,(400,4))
def hairs(im,t,s,ys,health,lay,seedo=0,bald=()):
    """lay 0 far (dim) .. 1 near"""
    cim,e,gob=cells_(s,ys,False);dx=(8.6 if lay else 7.4)*s;n=int((W+120)/dx)+2;ln0=58*s;wd=max(2,int(round(2.6*s)));Q=[]
    for i in range(n):
        j=_J[(i+seedo+lay*150)%400];x=-50+i*dx+j[0]*1.6*s+(4*s if lay else 0);c=int(np.searchsorted(e,x)-1)
        if c in gob or c<0:continue
        if any(a<x<b for a,b in bald):continue
        dead=(j[1]*.5+.5)>lp(.30,1.05,health);a,b=beat(t*1.75-x/(105*s)+lay*.06);ln=ln0*(1+.07*j[2])*(.94 if not lay else 1)
        if health<1:a=lp(.9*j[2]+.08*math.sin(t*2+i),a,health);b=lp(1.2*j[0],b,health);ln*=lp(.62+.18*j[2],1,health)
        if dead:ln=ln0*.16
        N=8;P=[(x,ys+(0 if lay else -2*s))];an=a*.55
        for q in range(N):an+=b/N+a*.45/N;P.append((P[-1][0]+math.sin(an)*ln/N,P[-1][1]-math.cos(an)*ln/N))
        Q.append(I32(P))
    c0,c1,c2=((60,30,52),(150,120,140),(190,164,176)) if not lay else ((58,20,34),(246,218,184),(255,248,228))
    for q in Q:cv2.polylines(im,[q],False,c0,wd+2)
    for q in Q:cv2.polylines(im,[q],False,c1,wd)
    if wd>=4:
        for q in Q:cv2.polylines(im,[q-[wd//4+1,0]],False,c2,max(1,wd//3))
_MN=noise(120,900,7,41)+.6*noise(120,900,2,43)
def mucus(im,t,s,ys,flow,th=22,al=.62,lift=60):
    """clear slime riding on the tips"""
    x=np.arange(W);yb=ys-lift*s+3*s*np.sin(x/(26*s)-t*6);yt=yb-th*s-3*s*np.sin((x-flow)/(30*s));z0,z1=max(0,int(yt.min())-2),max(1,int(yb.max())+2);yy=np.mgrid[z0:z1,0:W][0].astype(float);p=im[z0:z1];b=BT[z0:z1];k=(yy>yt)&(yy<yb);u=np.clip((yy-yt)/np.maximum(yb-yt,1),0,1)
    tx=_MN[np.clip((u*90).astype(int),0,119),((x-int(flow))%900)[None].repeat(len(yy),0)];a=rp(np.clip(.52+.13*tx+.25*(1-u),0,.99),'1c6a80 3c9ca4 74ccc0 b0ecd8 e8fff2',.8,b);q=k&(b<al);p[q]=a[q];p[np.abs(yy-yt)<1]=(236,255,246);p[np.abs(yy-yt+1.3)<.7]=(12,50,66);p[k&(yb-yy<1.2)]=(34,110,120);return yt,yb
COC=[hx('0c1c4a 1c3c86 3a68c0 6c9cea b0d0ff eef8ff'),hx('4a1c04 8a3e08 cc7018 f4a83c ffd88c fff8e0')]
def cocc(im,x,y,r,k=0,rot=0.):
    dx,dy=math.cos(rot)*r*.85,math.sin(rot)*r*.85;_b(im,x-dx,y-dy,r,COC[k],(10,10,34) if not k else (50,16,4));_b(im,x+dx,y+dy,r*.96,COC[k],(10,10,34) if not k else (50,16,4))
# ------------------------------------------------ Mycoplasma: a small flask with a sticky tip
MYB=hx('1a2e06 32560c 548418 80b02c acd650 d4f088 f4ffc8');MYG=hx('22242a 3c4048 5a6068 7c848a a2aaae c6ccce ecf0f0');TIP=hx('5a0a34 96144e d43074 f8649c ffa8c4 ffe4ee')
UU=np.array([0,.10,.28,.45,.62,.95,1.35,1.9,2.4,2.9,3.35,3.8,4.3,4.7]);WWD=np.array([.0,.22,.31,.30,.20,.19,.42,.84,.98,.86,.52,.24,.13,.0])
def myco(im,x,y,R,ang=0.,t=0.,sway=0.,grey=0.,cut=False,stick=1.,rib=None):
    """sticky tip at x,y; body stands along ang (0 = straight up). returns f(u,v)->canvas"""
    ca,sa=math.sin(ang),-math.cos(ang);n=int(R*5.2);x0,x1,y0,y1=max(0,int(x-n)),min(im.shape[1],int(x+n)),max(0,int(y-n)),min(im.shape[0],int(y+n));f=lambda u,v:(x+(u*ca-(v+sway*u*u*.10)*sa)*R,y+(u*sa+(v+sway*u*u*.10)*ca)*R)
    if x1<=x0 or y1<=y0:return f
    yy,xx=np.mgrid[y0:y1,x0:x1].astype(float);dx,dy=(xx-x)/R,(yy-y)/R;u=dx*ca+dy*sa;v=-dx*sa+dy*ca-sway*u*u*.10;w=np.interp(u,UU,WWD)*(1+.035*np.sin(u*5+t*3.5)*(u>1));ins=(u>0)&(u<4.7)&(np.abs(v)<w);p=im[y0:y1,x0:x1];b=BT[:1,:1] if 0 else bt(y1-y0,x1-x0);q=np.clip(v/np.maximum(w,.02),-1,1);px=1./R
    lx=(-.62*(-sa)+-.55*ca*0);nz=np.sqrt(np.clip(1-q*q,0,1));nx=q*(-sa);ny=q*ca;V=.34+.40*nz+.34*(-.6*nx-.7*ny)
    ol=(u>-1.6*px)&(u<4.7+1.6*px)&(np.abs(v)<w+1.7*px);p[ol&~ins]=(16,20,8) if grey<.5 else (18,18,24);a=rp(V+.05*np.sin(u*9+q*4),MYB,.8,b)
    if grey>0:g=rp(V,MYG,.8,b);k=b<grey;a[k]=g[k]
    if cut:
        ic=ins&(np.abs(v)<w-.10)&(u>.75)&(u<4.0);cy=rp(.42+.16*nz+.06*np.sin(u*7+v*5),'16341c 22502a 367440 549a5c 80be82',.8,b);a[ic]=cy[ic];ed=ins&(np.abs(np.abs(v)-(w-.10))<.6*px+.012)&(u>.75)&(u<4.0);a[ed]=(30,60,20)
    p[ins]=a[ins];rm=ins&(np.abs(v)>w-1.3*px);p[rm]=(226,250,150) if grey<.5 else (190,196,200);tp=ins&(u<.60);T=rp(V+.06,TIP if grey<.8 else MYG,.8,b);p[tp]=T[tp];bn=ins&(np.abs(u-.60)<.8*px+.012);p[bn]=(70,8,40)
    if not cut:hl=ins&(((u-2.35)/.62)**2+((v+.42*(1 if -sa>0 else -1)*1.)/.16)**2<1);p[hl&(b<.7)]=(250,255,226)
    if cut:
        r=np.random.default_rng(5);P=[]
        for i in range(130):
            a_=i*.37+.08*math.sin(t*2+i*.2);uu=2.30+.62*math.sin(a_*1.7)+.10*math.sin(i*1.9);vv=.36*math.cos(a_*1.13)+.06*math.cos(i*2.3);P.append(f(uu,vv))
        cv2.polylines(im,[I32(P)],False,(24,34,60),4);cv2.polylines(im,[I32(P)],False,(120,170,240),2)
        for i in range(26):
            uu=r.uniform(1.35,3.35);wm=np.interp(uu,UU,WWD)-.22;vv=r.uniform(-1,1)*max(.05,wm);X1,Y1=f(uu+.03*math.sin(t*3+i),vv+.03*math.cos(t*2.6+i*2));ribo(im,X1,Y1,R*.062,i*.9)
    if stick>0:
        for i in range(-3,4):
            a_=i*.33;x2,y2=x+(ca*-.0-math.sin(a_)*sa*-1)*R*.34+i*R*.03,y+R*(.08+.04*math.cos(i*2.));cv2.line(im,(int(x+i*R*.05),int(y-R*.06)),(int(x+i*R*.105),int(y2+R*.05)),(120,16,70),max(2,int(R*.06)));cv2.line(im,(int(x+i*R*.05),int(y-R*.06)),(int(x+i*R*.105),int(y2+R*.05)),(255,150,196),max(1,int(R*.03)))
    return f
def ribo(im,x,y,r,a=0.):
    r=max(1.6,r);_b(im,x+math.cos(a)*r*.9,y+math.sin(a)*r*.9,r*.8,hx('5a2a08 a05814 e09a30 ffd070'),(40,18,6));_b(im,x,y,r,hx('6a3408 b46a18 eeae40 ffe08c'),(40,18,6))
# ------------------------------------------------ ordinary round germ inside its brick wall
WC=(126.,272.);BRK=[]
for c_,(ra,rb_,n_) in enumerate(((66,83,17),(85,103,21))):
    for i_ in range(n_):BRK.append((ra,rb_,(i_+.5*c_)/n_*2*math.pi,2*math.pi/n_-.03,c_))
_br=np.random.default_rng(8);BRV=_br.uniform(-1,1,(len(BRK),4));HANG=-.72
def bdel(a):return abs((a-HANG+math.pi)%(2*math.pi)-math.pi)
BHIT=[0 if bdel(a)<.85 else 1 if bdel(a)<1.75 else 2 for _,_,a,_,_ in BRK]
GBG=bgd('0a1024 121c3e 1c2c5c 2a4280 3e5ea6',12,(130,250,120))
def walled(im,t,hits,pop=9e9):
    """hits: 3 times; bricks of group k fly when hit k lands"""
    cx,cy=WC;q=t-pop
    jig=sum(5*math.exp(-9*(t-h))*math.sin(55*(t-h)) for h in hits if t>=h);cx+=jig
    if q<.0:
        sw=1+.10*ss(t,hits[2]+.02,pop)+.012*math.sin(t*4);R=61*sw;d=np.hypot(X-cx,Y-cy);k=d<R;v=.62-.30*(d/R)**2-.0024*(X-cx)-.0030*(Y-cy)+.05*noise(H,W,7,3);im[k]=rp(v,'2a0c40 4c1a68 7a3494 a85cbc d490dc f6c8f4')[k];im[(d>=R-3)&(d<R)]=(250,196,240);im[(d>=R)&(d<R+1.8)]=(26,6,40)
        P=[(cx+(27+7*math.sin(i*.9))*math.cos(i*.31+.2*math.sin(t)),cy+(22+6*math.cos(i*.7))*math.sin(i*.47)) for i in range(100)];cv2.polylines(im,[I32(P)],False,(30,20,70),4);cv2.polylines(im,[I32(P)],False,(140,180,250),2);r=np.random.default_rng(4)
        for i in range(24):a,rr=r.uniform(0,6.28),r.uniform(30,54);ribo(im,cx+rr*math.cos(a),cy+rr*math.sin(a),3.6,a)
    elif q<1.4:
        r=np.random.default_rng(6)
        for i in range(46):
            a=r.uniform(0,6.28);sp=r.uniform(50,190);rr=r.uniform(8,52);k=1-math.exp(-2.6*q);x=cx+math.cos(a)*(rr+sp*k*.8);y=cy+math.sin(a)*(rr+sp*k*.8)+60*q*q;s=r.uniform(3,9)*(1-ss(q,.7,1.4))
            if s>1:
                if i%3==0:cv2.ellipse(im,(int(x),int(y)),(int(s*1.7),max(1,int(s*.6))),math.degrees(a)+90,0,250,(240,176,230),2)
                elif i%3==1:ribo(im,x,y,s*.5,a)
                else:_b(im,x,y,s,hx('4c1a68 7a3494 a85cbc d490dc f6c8f4'),(26,6,40))
    for i,((ra,rb_,a,da,c),hk) in enumerate(zip(BRK,BHIT)):
        th=hits[hk];z=t-th;j=BRV[i]
        A=np.linspace(a-da/2,a+da/2,4);P=np.array([(cx+rb_*math.cos(q_),cy+rb_*math.sin(q_)) for q_ in A]+[(cx+ra*math.cos(q_),cy+ra*math.sin(q_)) for q_ in A[::-1]])
        if z>0:
            if z>1.25:continue
            m_=P.mean(0);an=j[0]*7*z;ro=np.array([[math.cos(an),-math.sin(an)],[math.sin(an),math.cos(an)]]);sp=150+70*j[1];P=(P-m_)@ro.T*(1-.25*z)+m_+[math.cos(a)*sp*z*1.1-40*z,math.sin(a)*sp*z+330*z*z]
        c0=[(206,92,62),(222,114,74),(188,76,58)][i%3];fp(im,P,c0,(52,14,16),2);n=len(P)//2;out=P[:n];inn=P[n:][::-1];cv2.polylines(im,[I32(out*.86+inn*.14)],False,(252,176,130),2);cv2.polylines(im,[I32(out*.22+inn*.78)],False,(140,44,40),2)
def tag(im,x,y,s,sw=0.):
    d=ImageDraw.Draw(Image.new('1',(1,1)));w=int(d.textlength(s,font=VT(32)))+16;x0=int(x-w/2+sw*6);y=int(y);im[y+3:y+35,x0+3:x0+w+3]=(12,10,20);cv2.rectangle(im,(x0-2,y-2),(x0+w+1,y+32),(24,16,26),-1);im[y:y+31,x0:x0+w]=(246,238,216);im[y:y+3,x0:x0+w]=(224,60,70);txt(im,(x0+w//2,y+17),s,VT(32),(24,18,32),'mm')
def hammer(im,th,piv=(318.,392.),L=212.,lab=True):
    """mallet on a pivot off to the right; th = angle of the handle (0 up, negative leans left)"""
    d=np.array([math.sin(th),-math.cos(th)]);n=np.array([d[1],-d[0]]);n=-n if n[0]>0 else n;p=np.array(piv);h=p+d*L;q=lambda a,b:h+d*a+n*b
    fp(im,[p+n*9,h+n*9,h-n*9,p-n*9],(150,92,48),(36,16,14),2);fp(im,[p+n*7,h+n*7,h+n*2,p+n*2],(206,142,82));fp(im,[p-n*4,h-n*4,h-n*7,p-n*7],(104,58,34))
    fp(im,[q(-27,-46),q(27,-46),q(27,46),q(-27,46)],(96,112,134),(16,18,30),3);fp(im,[q(6,-43),q(24,-43),q(24,43),q(6,43)],(168,184,204));fp(im,[q(17,-43),q(22,-43),q(22,43),q(17,43)],(238,246,252));fp(im,[q(-25,-43),q(-14,-43),q(-14,43),q(-25,43)],(56,66,88))
    for s_ in(1,-1):fp(im,[q(-31,s_*46),q(31,s_*46),q(31,s_*60),q(-31,s_*60)],(120,136,158),(16,18,30),2);fp(im,[q(8,s_*48),q(27,s_*48),q(27,s_*58),q(8,s_*58)],(206,218,232))
    return h
# ------------------------------------------------ the protein machine
RBG=bgd('0c2414 14361e 1e4e2c 2e6c40 46905a',21,(140,220,130))
AA=[(240,96,110),(250,190,70),(110,200,240),(190,130,240),(250,140,190),(140,220,140)]
def _blob(cx,cy,rx,ry,seed,am=.10):
    th=np.arctan2(Y-cy,X-cx);r=np.random.default_rng(seed);w=1+sum(am/(k**.7)*math.sin(1)*r.uniform(-1,1)*np.sin(k*th+r.uniform(0,6.28)) for k in range(2,9));return np.hypot((X-cx)/rx,(Y-cy)/ry)/w
def _rib():
    im=RBG.copy();rr=np.random.default_rng(3)
    for i in range(16):ribo(im,rr.uniform(0,300),rr.uniform(0,520),rr.uniform(4,8),i)
    n=noise(H,W,5,7);n1=noise(H,W,1.3,8)
    for cx,cy,rx,ry,s,p in((150,352,92,40,5,'0c2a4a 164a78 2a72a8 52a0ce 8accea c8f0fc'),(150,226,100,86,9,'4a1c06 7c340c b05a1c d88a38 f4b868 ffe2a8')):
        d=_blob(cx,cy,rx,ry,s);k=d<1;v=.70-.34*d**2.2+.16*n+.05*n1-.0016*(X-cx)-.0018*(Y-cy);im[k]=rp(v,p)[k];im[(d>=1)&(d<1.03)]=(20,8,14);im[(d>.955)&(d<1)&((X-cx)+(Y-cy)<0)]=(255,240,206)
    # way out for the new protein, cut open
    P=bez([(150,316),(146,270),(158,220),(136,170),(128,120)],60);d,_=polyd(X,Y,P);dm=_blob(150,226,100,86,9)<1;k=(d<14)&dm;im[k]=rp(.55-.5*(1-d/14)+.08*n,'1a0808 30100c 4e1c10 742e16')[k];im[(d>=14)&(d<16.5)&dm]=(255,214,140);im[(d>=16.5)&(d<18)&dm]=(70,24,8);return im,P
RIB,RP_=_rib();_rl=np.r_[0,np.cumsum(np.hypot(*np.diff(RP_,axis=0).T))]
def rpos(s):
    if s<=_rl[-1]:return np.interp(s,_rl,RP_[:,0]),np.interp(s,_rl,RP_[:,1])
    e=s-_rl[-1];return 128-e*.55+16*math.sin(e*.06),120-e*.72+8*math.sin(e*.09)
def macro(im,x,y,r,rot=0.):
    """macrolide: a big ring with two sugars"""
    P=[(x+r*(1+.05*math.cos(5*a))*math.cos(a+rot),y+r*(1+.05*math.cos(5*a))*math.sin(a+rot)) for a in np.linspace(0,2*math.pi,15)[:-1]];w=max(3,int(r*.42));cv2.polylines(im,[I32(P)],True,(10,30,56),w+4);cv2.polylines(im,[I32(P)],True,(60,200,240),w);cv2.polylines(im,[I32(P)-[1,1]],True,(214,250,255),max(1,w//3))
    for a in(.6,2.3):cx,cy=x+math.cos(a+rot)*r*1.75,y+math.sin(a+rot)*r*1.75;_b(im,cx,cy,r*.46,hx('0a2a5a 1a56a0 3a90dc 86ccfa e0f8ff'),(8,20,44))
def protein(t,run,jam,bx=None):
    """run = beads made so far (float), jam 0..1 bead of drug stuck in the way out"""
    im=RIB.copy();sh=(math.sin(t*46)*1.2 if 0<jam<1 else 0);o=(run*22)%44 if True else 0
    for i in range(-2,18):x=i*22-(run*22)%22;k=(i+int(run))%4;c=[(236,92,104),(98,196,236),(250,206,92),(140,214,130)][k];cv2.rectangle(im,(int(x),313),(int(x+18),321),(18,14,30),-1);cv2.rectangle(im,(int(x+1),314),(int(x+17),320),c,-1);cv2.rectangle(im,(int(x+7),303),(int(x+11),313),c,-1)
    cv2.line(im,(0,324),(299,324),(18,14,30),5);cv2.line(im,(0,324),(299,324),(220,226,240),2);S0=run*13
    top=1e9 if jam<=0 else 100.
    for i in range(int(run)+1):
        s=S0-i*13
        if s<0:break
        if jam>0 and s>top-10 and s<_rl[-1]+0:pass
        x,y=rpos(s);_b(im,x+sh,y,6.4,hx('%02x%02x%02x '%tuple(int(q*.35) for q in AA[i%6])+'%02x%02x%02x '%tuple(int(q*.7) for q in AA[i%6])+'%02x%02x%02x fff4ec'%AA[i%6]),(20,8,18))
    return im
