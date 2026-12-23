"""slowengine: painted places and moving pieces. Evening pitch, cells with little wheels, gland, engine, calendar"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import kit
R_='/home/claude/px/vid/slowengine/';A_=R_+'a/'
def ld(n):return pickle.load(open(A_+n+'.pkl','rb'))
def cache(f,fn):
    p=A_+'c_'+f+'.pkl'
    if not os.path.exists(p):pickle.dump(fn(),open(p,'wb'))
    return pickle.load(open(p,'rb'))
BT=np.maximum(np.tile(B8+.5,(150,160)),.045);TL=BT[:H,:W]
n1=noise(H,W,1.1,2);n2=noise(H,W,4,5);n3=noise(H,W,14,6);n5=noise(H,W,30,8)
_DC={}
def blit(im,a,m,x,y):
    h,w=m.shape;x0,y0=int(round(x-w/2)),int(round(y-h/2));xa,xb,ya,yb=max(0,x0),min(im.shape[1],x0+w),max(0,y0),min(im.shape[0],y0+h)
    if xa<xb and ya<yb:s=(slice(ya-y0,yb-y0),slice(xa-x0,xb-x0));q=m[s];im[ya:yb,xa:xb][q]=a[s][q]
def ball(im,x,y,r,p,l):
    r=round(r*2)/2
    if r<1:return
    k=(id(p),r)
    if k not in _DC:n=int(2*r+8);a=np.zeros((n,n,3),np.uint8);b=a+255;kit._b(a,n/2,n/2,r,p,l);kit._b(b,n/2,n/2,r,p,l);_DC[k]=(a,(a==b).all(-1),n)
    a,m,n=_DC[k];blit(im,a,m,x,y)
def pst(im,q,x,y,sc=1.,rot=0.,anchor=None,flip=False,al=None,shade=0):
    """sprite dict pasted with its anchor (sprite px, default bottom centre) on x,y; smooth when made smaller"""
    a,m=q['im'],q['m']
    if flip:a=a[:,::-1];m=m[:,::-1]
    h,w=m.shape;ax,ay=anchor if anchor else (w/2,h)
    if flip and anchor:ax=w-ax
    H_,W_=im.shape[:2];A=cv2.getRotationMatrix2D((float(ax),float(ay)),rot,sc);A[0,2]+=x-ax;A[1,2]+=y-ay;fl=cv2.INTER_AREA if sc<.7 else 0
    if sc<.7:
        s=(max(1,int(round(w*sc))),max(1,int(round(h*sc))));b=np.where(m[...,None],a,0).astype(np.float32);mm=cv2.resize(m.astype(np.float32),s,interpolation=cv2.INTER_AREA);b=cv2.resize(b,s,interpolation=cv2.INTER_AREA)/np.maximum(mm,1e-3)[...,None];a=b.clip(0,255).astype(np.uint8);m=mm>.45;h2,w2=m.shape;A=cv2.getRotationMatrix2D((ax*sc,ay*sc),rot,1.);A[0,2]+=x-ax*sc;A[1,2]+=y-ay*sc
    aa=cv2.warpAffine(a,A,(W_,H_),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(W_,H_),flags=0)>0
    if al is not None:mm&=BT[:H_,:W_]<al
    if shade:s=np.roll(np.roll(mm,shade,0),shade-1,1)&~mm&(BT[:H_,:W_]<.75);im[s]=(im[s]*.5).astype(np.uint8)
    im[mm]=aa[mm];return mm
def onim(im,q,dx=0,dy=0):
    """paste a cropped render back at its own canvas place"""
    x,y=q['o'];h,w=q['m'].shape;blit(im,q['im'],q['m'],x+w/2+dx,y+h/2+dy)
def shd(im,x,y,rx,ry,k=.5):
    q=(((X_-x)/rx)**2+((Y_-y)/ry)**2<1)&(TL<.85);im[q]=(im[q]*k).astype(np.uint8)
# ------------------------------------------------------------ the evening pitch
HZN=214;SKY=hx('2a1a58 4a2472 7a2f80 b03f7c dc5a68 f47c4e fca244 ffc85c ffe898');GRS=hx('04241c 083428 0c4a34 14643e 248046 3e9a4c 66b452 98cc5c c8e078')
def sky(w,h,sx,hz):
    x,y=np.meshgrid(np.arange(w),np.arange(h));v=.05+.72*(y/hz)**1.25+.26*np.exp(-((x-sx)**2/9000+(y-hz+10)**2/2600));c1=noise(h,w,3.5,11,7.);c2=noise(h,w,9,12,4.);cl_=(c1*.5+c2)>.75-.2*(y/hz);im=ramp(np.clip(v,0,.99),SKY,1.).astype(np.uint8);k=cl_&(y<hz*.86);im[k]=ramp(np.clip(v-.17+.10*(np.roll(c2,3,0)-c2),0,.99),SKY,1.).astype(np.uint8)[k];ed=k&~np.roll(cl_,1,0);im[ed]=(255,206,128);r=np.hypot(x-sx,y-hz+20);im[r<15]=(255,244,190);k=(r>=15)&(r<19)&(BT[:h,:w]<.6);im[k]=(255,232,150);return im
def trees(im,hz,seed=5,sch=None):
    h,w=im.shape[:2];x,y=np.meshgrid(np.arange(w),np.arange(h));I=Image.fromarray(im);d=ImageDraw.Draw(I)
    if sch is not None:   # school building with lit windows
        a,b=sch,sch+104;d.rectangle((a,hz-52,b,hz),fill=(92,44,84),outline=(30,12,44));d.rectangle((a-3,hz-57,b+3,hz-51),fill=(150,70,92),outline=(30,12,44));d.rectangle((a+40,hz-70,a+66,hz-52),fill=(112,52,90),outline=(30,12,44));d.ellipse((a+48,hz-67,a+58,hz-57),fill=(255,226,150),outline=(30,12,44))
        for j in range(3):
            for i in range(9):
                X,Y=a+6+i*11,hz-46+j*15;on=(i*5+j*3)%7<4;d.rectangle((X,Y,X+6,Y+8),fill=(255,208,110) if on else (52,30,76),outline=(38,16,52))
    im[:]=np.array(I)
    for amp,l,s in((15,.44,seed),(11,.24,seed+7)):
        e=hz-13-amp*noise(1,w,7,s)[0]*.6-3*noise(1,w,1.6,s+1)[0]+(5 if l<.3 else 0);e=e[None];k=(y>e)&(y<=hz+1);v=l+.09*noise(h,w,1.8,s+3)-.010*(y-e)+.22*((y-e)<2.2);q=ramp(np.clip(v,0,.99),hx('0a1226 142238 1c3a40 2c5444 507048 a07c48 ec9a4c'),.9);im[k]=q.astype(np.uint8)[k]
def _front():
    """from inside the goal, looking out"""
    im=sky(W,H,214,HZN);trees(im,HZN,5,34);d_=np.maximum(Y_-HZN,.6);z=90/d_;v=.44+.12*(np.floor(z*1.35+.3)%2)+.05*n1+.05*n3+.10*np.exp(-((X_-214)/46)**2-((Y_-HZN)/90)**2)-.10*(Y_-HZN)/300;k=Y_>=HZN;im[k]=ramp(np.clip(v,0,.99),GRS,.8).astype(np.uint8)[k]
    def ln(z0,x0,x1,th=1.):y=HZN+90/z0;q=(np.abs(Y_-y)<max(.8,th*3.2/z0))&(X_>150+(x0-150)/z0)&(X_<150+(x1-150)/z0)&(TL<.93);im[q]=(246,240,214)
    ln(.62,-900,1200);ln(1.35,-120,420);ln(4.2,-900,1200)
    for s in(-1,1):   # sides of the box run away from us
        xw=150+s*270/1.;q=k&(np.abs(X_-(150+s*270/z))<1.6/z+.5)&(z>.62)&(z<1.35)&(TL<.93);im[q]=(246,240,214)
    I=Image.fromarray(im);d=ImageDraw.Draw(I)
    for x,h in((16,150),(282,164)):   # floodlights
        d.line((x,HZN,x,HZN-h),fill=(20,14,40),width=3);d.rectangle((x-13,HZN-h-10,x+13,HZN-h+2),fill=(20,14,40))
        for i in range(3):d.ellipse((x-11+i*8,HZN-h-8,x-5+i*8,HZN-h-1),fill=(255,246,200))
    y0=HZN+90/6.;d.rectangle((126,y0-22,174,y0),outline=(250,244,226));d.rectangle((127,y0-21,173,y0-1),outline=(200,170,170))       # far goal
    im=np.array(I)
    for x in(16,282):
        g=TL<.7*np.exp(-np.hypot(X_-x,Y_-(60 if x<100 else 46))/24.);im[g]=np.clip(im[g]*.4+np.array([255,236,180])*.6,0,255)
    return im
FRONT=cache('front',_front)
def _side():
    """touchline view, 900 wide loop: trees, fence, small stand"""
    L=900;hz=250;im=sky(L,H,520,hz);im[:]=np.where((np.arange(L)>L-60)[None,:,None],im,im)
    b=60
    for i in range(b):im[:hz,L-b+i]=np.where(BT[:hz,i%8][:,None]<(i/b),im[:hz,i],im[:hz,L-b+i])
    trees(im,hz,21,300);x,y=np.meshgrid(np.arange(L),np.arange(H));k=y>=hz;v=.46+.11*(np.floor((x+(y-hz)*.5)/75)%2)+.05*noise(H,L,1.1,3)+.05*noise(H,L,12,4)-.0006*(y-hz)+.10*np.exp(-((y-hz)/16)**2);im[k]=ramp(np.clip(v,0,.99),GRS,.8).astype(np.uint8)[k]
    I=Image.fromarray(im);d=ImageDraw.Draw(I);d.line((0,hz-24,L,hz-24),fill=(244,214,190),width=2);d.line((0,hz-8,L,hz-8),fill=(180,120,130))
    for q in range(0,L,18):d.line((q,hz-24,q,hz+3),fill=(236,196,176) if q%36==0 else (170,112,128),width=2 if q%36==0 else 1)
    for q in(110,680):
        d.line((q,hz,q,70),fill=(20,14,40),width=4);d.rectangle((q-16,60,q+16,76),fill=(20,14,40))
        for i in range(3):d.ellipse((q-14+i*10,63,q-6+i*10,72),fill=(255,246,200))
    im=np.array(I);im[352:356]=np.where((BT[352:356,:8].repeat(113,1)[:,:L]<.93)[...,None],np.uint8([246,240,214]),im[352:356]);return im
SIDE=cache('side',_side)
def side(s):return np.take(SIDE,(np.arange(W)+int(s))%900,1).copy()
def motes(im,t,n=24,col=(255,226,150),seed=5):
    r=np.random.default_rng(seed)
    for i in range(n):
        x=int((r.uniform(0,W)+t*r.uniform(-9,12))%W);y=int((r.uniform(0,H)-t*r.uniform(4,14))%H)
        if math.sin(t*r.uniform(1,3)+i)>0:im[y,x]=col
# ------------------------------------------------------------ football
_g=(1+5**.5)/2;ICO=np.array([(0,a,b*_g) for a in(-1,1) for b in(-1,1)]+[(a,b*_g,0) for a in(-1,1) for b in(-1,1)]+[(b*_g,0,a) for a in(-1,1) for b in(-1,1)],float);ICO/=np.linalg.norm(ICO[0])
_q=1/_g;DOD=np.array([(a,b,c) for a in(-1,1) for b in(-1,1) for c in(-1,1)]+[(0,a*_q,b*_g) for a in(-1,1) for b in(-1,1)]+[(a*_q,b*_g,0) for a in(-1,1) for b in(-1,1)]+[(b*_g,0,a*_q) for a in(-1,1) for b in(-1,1)],float);DOD/=np.linalg.norm(DOD[0])
WHB=hx('5a3a6a 8a6a90 b89aa8 dcc4bc f4e8d6 fffaf0');NVB=hx('0a0a24 141a40 24306a 40509a')
def fball(im,x,y,r,a,b=0.):
    r=max(2,round(r));k=('fb',r,int(a*4)%25,int(b*4)%25)
    if k not in _DC:
        n=2*r+3;Y,X=np.mgrid[0:n,0:n].astype(float);u=(X-r-1)/r;v=(Y-r-1)/r;d=u*u+v*v;m=d<1;N=np.stack([u,-v,np.sqrt(np.clip(1-d,0,1))],-1);aa,bb=(int(a*4)%25)/4.,(int(b*4)%25)/4.;Rx=np.array([[1,0,0],[0,math.cos(aa),-math.sin(aa)],[0,math.sin(aa),math.cos(aa)]]);Ry=np.array([[math.cos(bb),0,math.sin(bb)],[0,1,0],[-math.sin(bb),0,math.cos(bb)]]);M_=N@(Rx@Ry)
        p=(M_@ICO.T).max(-1);h=np.sort(M_@DOD.T,-1);sh=.30+.62*np.clip(N@np.array([-.48,.60,.64]),0,1)+.10*np.clip(-u,0,1);b_=BT[:n,:n];o=WHB[np.clip((np.clip(sh,0,.99)*6+(b_-.5)*.8).astype(int),0,5)].copy();s=(h[...,-1]-h[...,-2]<1.1/r)&(r>8);o[s]=o[s]*.6;q=p>.935;o[q]=NVB[np.clip((np.clip(sh,0,.99)*4+(b_-.5)*.8).astype(int),0,3)][q];o[m&(d>(1-1.4/r)**2)]=(24,12,40);_DC[k]=(o.astype(np.uint8),m)
    blit(im,*_DC[k],x,y)
# ------------------------------------------------------------ net close to the camera
def net(im,t,hits,cx=150,cy=230):
    """hits: [(time,x,y,strength)] ; soft square mesh that takes the ball and rings afterwards"""
    U=np.arange(-22,W+40,25.);V=np.arange(40,H+30,25.);uu,vv=np.meshgrid(U,V);px=uu+2.0*np.sin(vv/37+t*1.3);py=vv+5*np.sin((uu-20)/85)+1.5*np.sin(uu/29+t*1.7)
    for th,hx_,hy,s in hits:
        q=t-th
        if q<0:continue
        a=s*(ss(q,0,.07)*math.exp(-q*2.4)*(1+.55*math.cos(q*15)*math.exp(-q*1.2)));dx,dy=uu-hx_,vv-hy;d=np.hypot(dx,dy)+1e-3;f=np.exp(-(d/78)**2)*a;px+=dx/d*f*np.minimum(1,d/22);py+=dy/d*f*np.minimum(1,d/22)+.10*f;w=6*s/30*math.exp(-q*2.2)*np.sin(d/16-q*17)*(d<q*560);px+=w*dx/d;py+=w*dy/d
    Pp=np.stack([px,py],-1).astype(np.int32)
    for o,c in((1,(70,30,74)),(0,(255,246,228))):
        L=[p+o for p in Pp]+[p+o for p in Pp.transpose(1,0,2)];cv2.polylines(im,[np.ascontiguousarray(p) for p in L],False,c,1)
def posts(im):
    for x0,x1,y0,y1 in((2,16,26,H),(284,298,26,H),(2,298,26,40)):
        v=np.linspace(0,1,x1-x0)[None]+0*np.zeros((y1-y0,1)) if x1-x0<20 else np.linspace(0,1,y1-y0)[:,None]+np.zeros((1,x1-x0));c=ramp(np.clip(.98-.75*np.abs(v-.32),0,.99),hx('5a3a6a 9a7a9a d4bcc0 f6ece2 fffdf6'),.7);im[y0:y1,x0:x1]=c;im[y0:y1,[x0,x1-1]]=(26,14,44);im[y1-1 if y1<H else y0,x0:x1]=(26,14,44)
# ------------------------------------------------------------ cells, each with a little wheel
TW=hx('2a0a20 5a1a34 8c3040 bc5448 e0805a f6b07c ffdcac');TCO=hx('14121e 24223a 3a3a56 545674 727694 9498b0 babed0')
def _cells():
    a,i,g=cells(H,W,72,66,TW,(44,6,26),17,nuc=(8,7,hx('3a1450 6a2c80 a060b0'),0.),lw=2.,jit=.20);b,_,_=cells(H,W,72,66,TCO,(12,10,22),17,nuc=(8,7,hx('22203a 34345a 565680'),0.),lw=2.,jit=.20);C_=[]
    for k in np.unique(i[132:]):
        q=(i==k);ys,xs=np.nonzero(q)
        if len(ys)>1500 and ys.mean()>140:C_.append((xs.mean(),ys.mean(),float(np.random.default_rng(int(k)).uniform(0,6))))
    return a.astype(np.uint8),b.astype(np.uint8),C_
CW,CC,CP=cache('cells',_cells);FN=cache('fn',lambda:np.argsort(np.argsort((noise(H,W,16,31)+.35*noise(H,W,3,32)).ravel())).reshape(H,W)/(H*W))
def cog(R,pal,line,teeth=10,holes=5):
    n=int(2*R+9);o=[];Y,X=np.mgrid[0:n,0:n].astype(float);x,y=X-n/2+.5,Y-n/2+.5;d=np.hypot(x,y);th=np.arctan2(y,x);F=20
    for f in range(F):
        a=f/F*2*np.pi/holes;t=th-a;e=R*(.86+.13*np.tanh(4*np.cos(teeth*t)));m=d<e;sp=np.abs(((t*holes/(2*np.pi))%1)-.5);hole=(d>R*.30)&(d<R*.62)&(sp>.18);dd=e-d;v=.56-.020*(x+y*1.2)*(17/R)+.24*(dd<2.6)-.10*((d>R*.62)&(d<R*.70))+.16*(d<R*.18);im=ramp(np.clip(v,0,.99),pal,.7);im[m&(dd<1.3)]=line;im[hole&(m)]=(im[hole&m]*.0+np.array(line)*1.2);r2=(np.abs(d-R*.30)<.7)&m;im[r2]=line;o.append((im.clip(0,255).astype(np.uint8),m))
    return o
COGW=cog(21,hx('6a3206 a85e10 dc9020 fac04a ffe48e fff8d8'),(58,20,8));COGC=cog(21,hx('2a3044 465068 687490 909cb6 b8c2d4 e0e6ee'),(18,20,34))
GLD=hx('7a3e04 c07810 f2b428 ffe070 fffad0');BLM=hx('0a1a5a 1c3cae 3c74f0 84b4ff dcecff');RBK=hx('4a0610 8a1220 c82a30 ec5a4c ffa088')
def rbcs():
    o=[]
    for r,sq in((11,1.),(11,.6),(10,.8),(10,.42)):
        n=30;Y,X=np.mgrid[0:n,0:n].astype(float);x,y=X-14.5,(Y-14.5)/sq;d=np.hypot(x,y)/r;m=d<1;v=.66-.35*(x+y*1.2)/r*.5-.42*np.exp(-(d/.42)**2)*(sq>.5)+.2*np.exp(-((d-.75)/.12)**2);im=ramp(np.clip(v,0,.99),RBK,.7);im[m&(d>.86)]=(60,4,14);o.append((im.astype(np.uint8),m))
    return o
RBC=rbcs()
def _ves():
    im=np.zeros((130,W,3),np.uint8);y=Y_[:130];x=X_[:130];lo=12+3*np.sin(x/31);hi=112+4*np.sin(x/27+1);v=.36+.10*n3[:130]+.05*n1[:130]+.22*np.exp(-((y-60)/30)**2);im[:]=ramp(np.clip(v,0,.99),hx('220414 42081e 6a1028 94203a bc3c4a'),.9)
    for e,s in((lo,-1),(hi,1)):
        w=(y-e)*s;k=(w>=0)&(w<15);im[k]=ramp(np.clip(.70-.03*w+.10*np.sin(x/3.3+n2[:130])+.05*n1[:130],0,.99),hx('5a1430 903050 c45a68 ec9484 ffd0ae'),.8)[k];k=(np.abs(w)<1)|(np.abs(w-15)<1);im[k]=(40,6,22);
        for q in range(20,W,64):k=(np.hypot((x-q)/9,(w-7.5)/4)<1);im[k]=ramp(np.clip(.6-.05*w,0,.99),hx('3a1450 6a2c80 a878c0'),.6)[k]
    return im,(y<hi+15)
VSI,VSM=cache('ves',_ves)
def wheels(t,ph,sp,dens,blue=0.):
    """blood on top, cells below; ph wheel phase, sp speed 0..1 (1 warm), dens gold beads 0..1"""
    c=FN>(sp*1.12-.06);im=np.where(c[...,None],CC,CW);
    for x,y,o in CP:
        cold=FN[int(y),int(cl(x,0,W-1))]>(sp*1.12-.06);f=int((ph*1.0+o)*20)%20;q=(COGC if cold else COGW)[f];s=np.zeros_like(q[1]);blit(im,(im[0:1,0:1]*0).repeat(q[1].shape[0],0).repeat(q[1].shape[1],1),q[1]&(BT[:q[1].shape[0],:q[1].shape[1]]<.6),x+3,y+5);blit(im,q[0],q[1],x,y)
    im[:130][VSM]=VSI[VSM];r=np.random.default_rng(4);v=.35+.65*sp
    for i in range(11):blit(im,*RBC[i%4],(r.uniform(0,340)+ph*52*r.uniform(.8,1.2)+t*14)%340-20,r.uniform(30,96))
    for i in range(26):
        a,b,c_=r.uniform(size=3)
        if i/26>=dens:continue
        ball(im,(a*330+ph*70*(.8+.4*b)+t*12)%330-15,30+c_*66,4.5,GLD,(70,28,4))
    for i in range(16):              # some leave the blood and reach a cell
        a,b=r.uniform(size=2)
        if i/16>=dens:continue
        x,y,o=CP[i%len(CP)];u=(ph*.33+a)%1;x0=x+40*(b-.5);X=lp(x0,x,u**1.5);Y=lp(104,y,u);
        if u<.93:ball(im,X,Y,4.5*(1-.35*u),GLD,(70,28,4))
    return im
# ------------------------------------------------------------ the gland in the neck
NK=ld('neck2')['big'];SM=ld('neck2')['sm'];PT=NK['pt'];NKM=NK['w']['m'];THM=NK['w']['pid']==[i for i,n in enumerate(NK['w']['names']) if n=='thy'][0]
def _nbg():
    v=.30+.10*n5+.07*np.sin((X_+18*n5)/7)*(np.abs(X_-150)>70)+.05*n1+.30*np.exp(-((X_-150)/80)**2-((Y_-280)/150)**2);return ramp(np.clip(v,0,.99),hx('10081e 200c2e 38123a 5a1c42 7e2c48 a4484e'),.95).astype(np.uint8)
NBG=cache('nbg',_nbg)
_jl=[bez([(210,262),(236,268),(262,300),(270,340)],14),bez([(92,262),(66,268),(46,300),(52,340)],14)]
def gland(t,ph,sp,dens,hum=1.):
    im=NBG.copy();motes(im,t,18,(180,90,110));g=np.exp(-((X_-150)/70)**2-((Y_-280)/60)**2)*sp*(.75+.25*math.sin(ph*6.28));k=TL<g*.8;im[k]=np.clip(im[k]*.6+np.array([255,150,60])*.42,0,255)
    dx=.8*hum*sp*math.sin(ph*31);a=np.where((THM&(FN>(sp*1.12-.06)))[...,None],NK['c']['im'],NK['w']['im']);s=np.roll(np.roll(NKM,8,0),7,1)&~NKM&(TL<.8);im[s]=(im[s]*.45).astype(np.uint8);im[NKM]=a[NKM]
    if abs(dx)>.4:m=np.roll(THM,int(np.sign(dx)),1)&THM;im[m]=np.roll(im,int(np.sign(dx)),1)[m]
    r=np.random.default_rng(9)
    for i in range(44):
        a_,b,c_=r.uniform(size=3)
        if i/44>=dens:continue
        u=(ph*.42+a_)%1;P=_jl[i%2]
        if u<.45:x,y=P[int(u/.45*13)];x+=(b-.5)*30*(1-u/.45)+3*(b-.5);y+=(c_-.5)*66*(1-u/.45)
        else:q=(u-.45)/.55;x=lp(P[-1][0],(278 if i%2==0 else 58),q)+(b-.5)*12;y=lp(340,530,q)
        ball(im,x,y,5.5,GLD,(70,28,4))
    return im
# ------------------------------------------------------------ engine
EN=ld('eng')
def _gar():
    v=.26+.08*n5+.34*np.exp(-((X_-120)/120)**2-((Y_-210)/130)**2);im=ramp(np.clip(v,0,.99),hx('06121c 0a2030 123448 1c4c5e 2e6a74 50908c'),.95).astype(np.uint8);k=Y_>372;im[k]=ramp(np.clip(.42+.07*n1+.06*np.sin(X_/3.+n2)-.0012*(Y_-372)+.25*np.exp(-((Y_-374)/5)**2),0,.99),hx('200e10 3e1c18 643022 8e4c30 b87444 dca468'),.9)[k]
    for x in(40,96,206,262):   # tools on the wall
        k=(np.abs(X_-x)<4)&(Y_>40)&(Y_<104);im[k]=(14,40,54);k=(np.hypot(X_-x,Y_-40)<11)&(np.hypot(X_-x,Y_-34)>5);im[k]=(14,40,54)
    return im
GAR=cache('gar',_gar)
def engine(t,ph,sp,smoke=1.):
    im=GAR.copy();q=EN[int(ph*22)%10];j=1.2*(sp>.3)*math.sin(ph*44)+(2.2*math.sin(t*23)*(.5+.5*math.sin(t*5)) if sp<.6 else 0);k=((X_-150)/118)**2+((Y_-384)/15)**2<1;im[k&(TL<.9)]=(20,10,16);r=np.random.default_rng(3)
    for i in range(10):
        u=(ph*.55+i/10)%1;x=58-34*u+7*math.sin(i*2+t*2);y=330-150*u;R=4+13*u
        if i/10<max(.2,sp)*smoke:m=(np.hypot(X_-x,Y_-y)<R)&(TL<.60*(1-u));im[m]=(im[m]*.35+np.array([190,206,210])*.65).astype(np.uint8)
    a=q['im'].copy();mm=q['m'];
    if sp<.99:g=(a@np.array([.3,.59,.11]))[...,None];w=(1-sp)*.65;a=(a*(1-w)+g*np.array([.8,.88,1.05])*w).clip(0,255).astype(np.uint8)
    s=np.roll(np.roll(mm,9,0),8,1);pst(im,dict(im=a,m=mm),150+j,404+abs(j)*.6,.98,shade=8);return im
# ------------------------------------------------------------ tube of blood
def tube(h=300,w=78,fill=.72,blue=0,t=0.,lab='TSH',seed=2):
    """sprite dict: glass tube, coral cap, blood level, blue messengers inside"""
    y,x=np.mgrid[0:h,0:w].astype(float);u=(x-w/2+.5)/(w/2-4);R=w/2-4;bot=h-R-2;m=(np.abs(u)<1)&(y>30)&((y<bot)|(np.hypot(x-w/2+.5,y-bot)<R));im=np.zeros((h,w,3),np.uint8);im[m]=ramp(np.clip(.60-.34*u-.25*u*u+.0*y,0,.99),hx('28506a 4a7e98 7cb0c4 b0dae4 e6f8fc'),.8)[m]
    ytop=30+(h-34)*(1-fill)+2.5*np.sin(x/9+t*4);b=m&(y>ytop)&(np.abs(u)<.90);im[b]=ramp(np.clip(.62-.40*u-.0008*(y-100)+.05*noise(h,w,1.5,4),0,.99),hx('3a0410 6a0c1a 9c1c28 c8383a ec6450'),.8)[b];k=b&(y<ytop+3);im[k]=(244,120,100);r=np.random.default_rng(seed)
    for i in range(int(blue)):
        X=w/2+r.uniform(-.66,.66)*R;a,c=r.uniform(size=2);Y=lp(ytop.mean()+12,h-18,(a+.05*math.sin(t*1.7+i))%1);ball(im,X+2*math.sin(t*2+i),Y,5.5,BLM,(6,14,60))
    if lab:
        a,c=int(h*.46),int(h*.46)+44;k=(y>a)&(y<c)&(np.abs(u)<.96);im[k]=ramp(np.clip(.95-.35*np.abs(u+.2),0,.99),hx('a89a8c d4c6b2 f0e6d2 fffaee'),.6)[k];im[k&((y<a+2)|(y>c-2))]=(120,96,90);txt(im,(w//2+1,(a+c)//2+1),lab,VT(32),(24,18,34),'mm')
    k=(np.abs(u+.62)<.07)&(y>38)&(y<h-34)&m;im[k]=(236,250,252);cp=(y<36)&(np.abs(x-w/2+.5)<w/2-1);im[cp]=ramp(np.clip(.66-.34*(x-w/2)/(w/2)-.12*((x/4)%1<.4)*(y>10)+.25*(y<5),0,.99),hx('5a0c2a 961a40 cc3658 f06c78 ffb0a8'),.7)[cp];m=m|cp;e=m&(cv2.erode(np.pad(m,1).astype(np.uint8),np.ones((3,3)))[1:-1,1:-1]==0);im[e]=(24,8,26);return dict(im=im,m=m)
# ------------------------------------------------------------ dry skin, close
def _skin():
    a,i,g=cells(H,W,26,20,hx('8a4630 b4684a d68c66 eeaa80 fac89e ffe0be'),(168,98,72),5,lw=1.0,jit=.45,rot=.35);b,_,g2=cells(H,W,40,27,hx('8a4a38 b06c54 cc9076 e0b096 f0ccb4 fbe6d6'),(158,88,68),8,lw=1.2,jit=.48,rot=-.2);sm=ramp(np.clip(.60+.05*n1+.05*n3-.0004*(Y_-200)-.0008*(X_-100),0,.99),hx('8a4630 b4684a d68c66 eeaa80 fac89e ffe0be'),.8);k=(np.abs(n2)<.05);sm=sm.astype(np.uint8);sm[k]=(214,142,106);e=(g2>1.2)&(g2<3.0)&(n2>-.3);b=b.astype(np.uint8);b[e]=(255,246,236);return sm,a.astype(np.uint8),b
SKN_=cache('skin',_skin)
def skin(t,k):
    a,b,c=SKN_;im=a.copy();q=FN<k*1.6;im[q]=b[q];q=FN<k*1.5-.45;im[q]=c[q];r=np.random.default_rng(6)
    for i in range(34):
        if i/34>k*1.1:continue
        x,y=r.uniform(20,280),r.uniform(150,480);p=(t*r.uniform(.25,.6)+r.uniform())%1;d=p*p*70;X,Y=x+18*p*math.sin(i),y+d;s=r.uniform(3,7)*(1-.4*p);A_=p*3+i;P=np.array([(X+s*math.cos(A_+j*1.57)*(1 if j%2 else .6),Y+s*math.sin(A_+j*1.57)) for j in range(4)]).astype(np.int32);cv2.fillPoly(im,[P+2],(150,96,80));cv2.fillPoly(im,[P],(255,244,232));cv2.polylines(im,[P],True,(190,130,112),1)
    # sleeve hem of her shirt
    e=112+10*np.sin(X_/60)+3*n3;f=Y_<e;im[f]=ramp(np.clip(.62+.10*np.sin((X_+8*n3)/21)+.05*n1-.15*(Y_>e-7),0,.99),hx('6a3604 9c5406 c87408 e8940e fab01e ffc83e ffdc6a'),.8)[f];f=(Y_<e-14)&(Y_>e-46);im[f]=ramp(np.clip(.5+.12*np.sin((X_+8*n3)/21)+.05*n1,0,.99),hx('0c1238 141e52 1e2c6c 2c3e88 3e54a4 566ebc'),.8)[f];im[np.abs(Y_-e)<1.4]=(50,20,10);k=(Y_>=e+1)&(Y_<e+13)&(TL<.7);im[k]=(im[k]*.62).astype(np.uint8);return im
# ------------------------------------------------------------ score: speed dial and shout bar
def hud(v,t,t0,t1,sp,sh=None,name='TSH'):
    if t<t0 or t>t1:return
    y=int(lp(-56,22,ss(t,t0,t0+.16)*(1-ss(t,t1-.12,t1))))
    if y<-46:return
    x,w,h=12,(246 if sh is not None else 122),46;a=max(0,y);v[max(0,y+3):y+h+3,x+3:x+w+3]=(10,6,18);v[a:y+h,x-1:x+w+1]=(14,8,24);v[max(0,y+1):y+h-1,x:x+w]=(28,20,52);v[max(0,y+1):max(0,y+3),x:x+w]=(255,190,80)
    if y<4:return
    cx,cy,r=x+27,y+31,20;Yy,Xx=np.mgrid[y+4:y+h-3,x+2:x+54];d=np.hypot(Xx-cx,Yy-cy);th=np.degrees(np.arctan2(cy-Yy,Xx-cx));k=(d<r)&(d>r-6)&(th>=-8);c=np.where((th>125)[...,None],np.uint8([80,130,220]),np.where((th>55)[...,None],np.uint8([90,220,160]),np.uint8([250,150,60])));q=v[y+4:y+h-3,x+2:x+54];q[k]=c[k];ang=math.radians(lp(172,88,sp)+3*math.sin(t*19)*sp);cv2.line(v,(cx,cy),(int(cx+18*math.cos(ang)),int(cy-18*math.sin(ang))),(255,250,236),2);cv2.circle(v,(cx,cy),3,(255,250,236),-1);txt(v,(x+54,y+h//2+2),'SPEED',VT(32),(255,240,210),'lm')
    if sh is not None:
        hi=sh>.6;txt(v,(x+132,y+h//2+2),name,VT(32),(170,206,255),'lm');x0=x+132+(40 if name=='TSH' else 64);n=7 if name=='TSH' else 5
        for i in range(n):on=i<sh*n-.01;hh=10+i*(3 if n==7 else 4);c=((250,90,80) if hi and i>=n*.55 else (70,140,250)) if on else (52,42,84);v[y+h-8-hh:y+h-8,x0+i*10:x0+i*10+7]=c
if __name__=='__main__':
    a=FRONT.copy();posts(a);net(a,.5,[(.3,170,220,30)]);b=side(100);fball(b,150,340,26,.4,.3)
    o=[a,b,wheels(1,1.3,1.,1.),wheels(1,1.3,.4,.3),gland(1,1.1,1.,1.),gland(1,1.1,.3,.2),engine(1,1.1,1.),skin(1,.9)];T=tube(blue=20);pst(o[6],T,250,420)
    for q in o[2:5]:q[:]=q
    v=o[1][:480,:270].copy();hud(v,1,0,9,.9,.3);o[1][:480,:270]=v;v=o[0][:480,:270].copy();hud(v,1,0,9,.2,.95);o[0][:480,:270]=v
    cv2.imwrite(R_+'ref/sc.png',np.concatenate([np.concatenate(o[:4],1),np.concatenate(o[4:],1)])[...,::-1])
