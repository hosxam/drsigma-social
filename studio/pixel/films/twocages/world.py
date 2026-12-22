"""inside: TB rods, big eaters, the living cage, the air sac, the windpipe"""
import sys;sys.path.insert(0,'/home/claude/px/vid/twocages')
from kit import *
import kit,functools
X,Y=X_,Y_
noise=functools.lru_cache(128)(noise)
TIL=np.tile(B8+.5,(H//8+2,W//8+2))
RIM=TIL[:H,:W]
RED_=hx('30041c 640a32 a21648 da2a5e ff5680 ff9ab2 ffe2e8');DRK=hx('0c0a14 1a1626 2a2438 3c354c 504862 6a627c 8a849a')
def sh(v,p,b,d=.8):return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+(b-.5)*d),0,len(p)-1).astype(int)]
def tb(h,w):return np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
def sp(im,s,x,y,al=1.):
    x,y=int(round(x)),int(round(y));h,w=s.shape[:2];Hh,Ww=im.shape[:2];x0,y0=x-w//2,y-h//2;a,b=max(0,-x0),max(0,-y0);c_,d=min(w,Ww-x0),min(h,Hh-y0)
    if c_<=a or d<=b:return
    q=s[b:d,a:c_];k=q[...,3]>0;T=im[y0+b:y0+d,x0+a:x0+c_]
    if al<1:k=k&(tb(*k.shape)<al)
    T[k]=q[...,:3][k]
# ------------------------------------------------ the germ: a slim, slightly curved, beaded rod in a waxy coat
@functools.lru_cache(4000)
def rod(size,a16,var=0,mode=0):
    """size 'l','m','s'; a16 angle step of 24 over pi; var 0..3 shape; mode 0 alive,1 bright pulse,2 dark"""
    L,R={'x':(40,8.2),'l':(25,5.4),'m':(16,3.7),'s':(9.5,2.4)}[size];L*=(1,.82,1.14,.95)[var];n=int(2*(L+R)+7)|1;c=n//2;y,x=np.mgrid[0:n,0:n].astype(float);x-=c;y-=c;an=a16*math.pi/24;u=x*math.cos(an)+y*math.sin(an);w=-x*math.sin(an)+y*math.cos(an)
    bn=(.10,-.14,.05,.18)[var]*L;w=w-bn*(1-(u/L)**2)+bn*.5;uu=np.clip(u,-L+R*.0,L);d=np.hypot(u-uu,w)/R
    if var==2:d=np.maximum(d,1.04-.0-np.clip(np.abs(u)/1.6,0,1)*2) if size in'xl' else d          # one is dividing
    m=d<1;o=(d>=1)&(d<1+1.35/R);h=np.sqrt(np.clip(1-d*d,0,1));sg=np.where(u-uu!=0,0,np.sign(w));nx=(-math.sin(an))*w/R+math.cos(an)*(u-uu)/R;ny=math.cos(an)*w/R+math.sin(an)*(u-uu)/R
    v=.40+.30*(-nx*.55-ny*.80)+.20*h;p=[RED_,RED_,DRK][mode]
    bead=np.cos((u+var*3)*2*np.pi/(R*1.75))
    if size!='s':v=np.where((np.abs(w)<R*.50)&(bead>.35),v-.17,v)
    v=np.where((d>.70)&(d<.94)&(nx*.55+ny*.8<0),v+.16,v)+(.13 if mode==1 else 0)
    im=np.zeros((n,n,4),np.uint8);im[...,:3]=sh(v,p,tb(n,n));im[...,3]=(m|o)*255;im[o,:3]=(26,2,18) if mode<2 else (6,5,10)
    g=(np.abs(w+R*.42*(1 if math.cos(an)>0 else -1))<max(.55,R*.13))&(np.abs(u)<L*.72)&m;im[g&(bead<.8),:3]=(255,232,238) if mode<2 else (120,114,134);return im
def rods(im,x,y,a,size='m',var=0,mode=0,halo=0.,al=1.,col=(255,70,120)):
    if halo>0:
        r=int({'x':52,'l':32,'m':21,'s':13}[size]);xi,yi=int(x),int(y);x0,x1,y0,y1=max(0,xi-r),min(im.shape[1],xi+r),max(0,yi-r),min(im.shape[0],yi+r)
        if x1>x0 and y1>y0:
            yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-xi,yy-yi)/r;k=tb(y1-y0,x1-x0)<halo*(1-d)*1.1;T=im[y0:y1,x0:x1];T[k]=np.clip(T[k]*.62+np.array(col)*.48,0,255).astype(np.uint8)
    sp(im,rod(size,int(round(a/math.pi*24))%24,var%4,mode),x,y,al)
# ------------------------------------------------ cells
def cell(rx,ry,pal,npal,rot=0.,seed=0,nuc=('oval',.45,.0,.0),rough=.06,line=(14,6,22),ves=6,vcol=None,gr=0.):
    """one tissue cell with membrane, grainy cytoplasm, vesicles, nucleus with chromatin"""
    R=max(rx,ry);n=int(2*R*1.25+6)|1;c=n//2;y,x=np.mgrid[0:n,0:n].astype(float);x-=c;y-=c;r=np.random.default_rng(seed);ca,sa=math.cos(rot),math.sin(rot);u=(x*ca+y*sa)/rx;w=(-x*sa+y*ca)/ry;th=np.arctan2(w,u);wob=sum(r.uniform(-1,1)*rough*np.cos(k*th+r.uniform(0,6.3)) for k in(2,3,4,5,7));d=np.hypot(u,w)/(1+wob)
    N1=noise(n,n,1.1,seed+3);N2=noise(n,n,3.2,seed+4);lx=-(x*.5+y*.8)/R;h=np.sqrt(np.clip(1-d*d,0,1));v=.40+.26*lx+.20*h+.050*N1+.06*N2-.16*np.clip((d-.80)/.2,0,1)*(lx<0);b=tb(n,n);im=np.zeros((n,n,4),np.uint8);m=d<1;im[...,:3]=sh(v,pal,b);o=(d>=1)&(d<1+1.4/min(rx,ry));im[o,:3]=line;im[...,3]=(m|o)*255
    e=(d>.90-.5/min(rx,ry))&m&(lx>.12);im[e,:3]=pal[-1]
    for i in range(ves):
        q,s=r.uniform(.45,.82),r.uniform(0,6.3);px,py=q*math.cos(s)*rx,q*math.sin(s)*ry;px,py=px*ca-py*sa,px*sa+py*ca;rr=r.uniform(.05,.085)*R+.6;k=np.hypot(x-px,y-py);im[(k<rr+.9)&m,:3]=pal[1];im[(k<rr)&m,:3]=(vcol if vcol is not None else pal)[-3];im[(np.hypot(x-px+rr*.3,y-py+rr*.4)<rr*.4)&m,:3]=(vcol if vcol is not None else pal)[-1]
    kind,ns,ox,oy=nuc
    def nucl(px,py,a,b_,rt):
        c2,s2=math.cos(rt),math.sin(rt);uu=((x-px)*c2+(y-py)*s2)/a;ww=(-(x-px)*s2+(y-py)*c2)/b_;dd=np.hypot(uu,ww)*(1+.05*np.cos(3*np.arctan2(ww,uu)+seed));k=dd<1;l=-((x-px)*.5+(y-py)*.8)/max(a,b_);q=.42+.24*l+.14*N2+.10*N1;im[(dd<1+1.2/min(a,b_))&m,:3]=npal[0];im[k&m,:3]=sh(q,npal,b)[k&m]
        if min(a,b_)>4.5:kk=np.hypot(uu+.18,ww+.12)<.24;im[kk&m,:3]=npal[1];im[(np.hypot(uu+.24,ww+.2)<.11)&m,:3]=npal[-1]
    if kind=='oval':nucl(ox*rx,oy*ry,rx*ns,ry*ns,rot)
    elif kind=='kid':
        nucl(ox*rx-.02*R,oy*ry,R*ns,R*ns*.62,rot);k=(np.hypot((x-ox*rx-.05*R)/(R*ns*.42),(y-oy*ry+R*ns*.52)/(R*ns*.36))<1)&m;im[k,:3]=sh(v+.02,pal,b)[k]
    elif kind=='shoe':
        for i in range(11):a=rot+math.pi*(.12+.76*i/10)*1.32-.4;nucl(math.cos(a)*rx*.66,math.sin(a)*ry*.66,R*.135,R*.10,a+1.57)
    elif kind=='bigr':nucl(0,0,rx*.72,ry*.72,seed)
    return im
def greyed(s,k=.75,dk=.62):
    o=s.copy();g=(s[...,:3]@np.array([.3,.59,.11]))[...,None]*np.array([.94,.90,1.0]);o[...,:3]=np.clip((s[...,:3]*(1-k)+g*k)*dk,0,255);return o
EPI=hx('24102e 421c4c 683070 924e94 bc78b8 deaad6 f8def2');EPIB=hx('2c1022 521a38 802c50 ae4a6c d07890 ecaeb8 fee4e2');NVI=hx('160830 2a1254 44227c 6440a4 8e6cc8 bea4e8')
GUA=hx('042034 083e58 0e6684 1a94b0 40c4d6 92ecf0 e8ffff');NIN=hx('04102c 0a2050 143880 2a5cb0 5a8edc a4c8f8');GIA=hx('2e1030 521c4c 803468 ac5684 d2829e f0b8c0 ffe8e4');MAC=hx('081a34 103256 1c5480 3280aa 5caecc 9adae6 e2fafc');CAS=hx('3c2818 6a4a2a 9c7644 cca866 ead296 fbf0c8 fffdee');CAV=hx('060208 10040e 200a18 341224 4c2034')
LYS=hx('1c3404 3c6a08 74a814 b4dc3c ecfe96 ffffe4')
def tissue(seed,pal,line=(10,4,16),sx=25,sy=21,npal=((40,16,60),(74,36,104),(122,78,154))):return cells(H,W,sx,sy,hx(pal),line,seed,nuc=(4.2,3.4,[npal[0],npal[1],npal[2]],.75),warp=5*np.sin(X/31.)+4*noise(H,W,14,seed))[0].astype(np.uint8)
TA=tissue(11,'140c26 221638 34244e 4a3666 644e80 82699c');TB=tissue(12,'1c0a18 321226 4c1e34 6a2e44 884656 a86870',(12,3,10),npal=((50,12,40),(92,30,66),(140,70,100)))
def vign(im,cx,cy,r,k=.5):
    d=np.clip(np.hypot(X-cx,Y-cy)/r-.6,0,1);m=RIM<d*k*1.6;im=im.copy();im[m]=(im[m]*.52).astype(np.uint8);return im
class Cage:
    """a TB granuloma: cheesy centre, live rods, big cells arm in arm, small guards round the outside"""
    def __init__(s,k,seed=0,warm=False):
        s.k=k;r=np.random.default_rng(seed);s.r=r;E=[];G=.55                         # gap direction, lower right
        def ring(n,rad,rx,ry,pal,npal,nuc,kind,ph=0.,jit=.05,ves=4):
            for i in range(n):
                a=2*math.pi*(i+ph)/n+r.uniform(-jit,jit)*2/n*3;f=r.uniform(.93,1.08);c=cell(rx*k*f,ry*k*f,pal,npal,a+math.pi/2,int(r.integers(999)),nuc,.05,ves=ves);E.append(dict(a=a,r=rad*k*r.uniform(.98,1.02),s=c,g=greyed(c),kind=kind,ph=r.uniform(0,6.3),d=r.uniform(0,.5),n=n))
        ring(15,70,18,12.5,EPIB if warm else EPI,NVI,('oval',.42,.05,0),'epi')
        ring(19,93,17.5,12,EPI,NVI,('oval',.42,-.05,0),'epi',.5)
        a=3.75;c=cell(31*k,25*k,GIA,NVI,a+1.57,77,('shoe',.2,0,0),.05,ves=5);E.append(dict(a=a,r=80*k,s=c,g=greyed(c),kind='giant',ph=1.,d=.3,n=9))
        ring(24,114,9.5,9.5,GUA,NIN,('bigr',.6,0,0),'guard',0,.08,0);s.E=E;s.G=G
        n=int(150*k)*2+1;y,x=np.mgrid[0:n,0:n].astype(float);x-=n//2;y-=n//2;th=np.arctan2(y,x);d=np.hypot(x,y)/k;s.d=d+3.5*np.cos(3*th+seed)+2.2*np.cos(5*th+1)+2.*noise(n,n,4*k,seed+7);s.n=n;v=.62-.0045*s.d+.12*noise(n,n,2.2*k+.4,seed+8)+.07*noise(n,n,.8,seed+9)-(x+y)/k*.0012;s.cas=sh(v,CAS,tb(n,n));cr=np.abs(noise(n,n,5.*k+.6,seed+10))<.07;s.cas[cr]=CAS[2]
        v=.62-.007*s.d+.10*noise(n,n,3*k,seed+12);s.cav=sh(v*.9,CAV,tb(n,n));s.b=tb(n,n);s.th=th;s.ns=noise(n,n,4*k,seed+13);s.fib=(np.abs(np.sin(d*.42+1.8*np.sin(th*5+seed)+.7*s.ns))<.22)
        s.R=[dict(a=r.uniform(0,6.3),r=(r.uniform(.1,1)**.6)*41,an=r.uniform(0,3.1),v=int(r.integers(4)),ph=r.uniform(0,6.3)) for _ in range(11)];s.O=[dict(t=.05*i+r.uniform(0,.05),da=r.uniform(-.42,.42),v=r.uniform(120,270),an=r.uniform(0,3.1),sp=r.uniform(-1.5,1.5),k=int(r.integers(4)),r0=r.uniform(0,40)) for i in range(30)]
    def draw(s,im,x,y,t,build=1.,open=0.,guard=1.,dead=0.,size=None,push=0.,spill=None,nr=11):
        """build 0..1 cells arrive; open 0..1 wall gives way; guard 1..0 guards fade; spill seconds since it opened"""
        k=s.k;size=size or ('l' if k>.8 else 'm');n=s.n;x0,y0=int(x)-n//2,int(y)-n//2;a,b=max(0,-x0),max(0,-y0);c,d=min(n,im.shape[1]-x0),min(n,im.shape[0]-y0)
        S=(slice(b,d),slice(a,c));T=im[y0+b:y0+d,x0+a:x0+c];D=s.d[S];b_=s.b[S];gd=np.abs((s.th[S]-s.G+math.pi)%(2*math.pi)-math.pi)
        q=ss(build,.55,1.);m=(D<118)&(b_<q*.55);T[m]=(T[m]*.45).astype(np.uint8)
        m=s.fib[S]&(D>84)&(D<131)&(b_<q*(.95-.75*open*(gd<.8)));T[m]=(214,170,120) if guard>.5 else (126,104,104)
        R_=64*ss(build,.45,1.);m=(D<R_);T[m]=s.cas[S][m]
        if open>0:
            m=(D<R_+30*open*(gd<.42))&(s.ns[S]*.16+.5<open*1.25);T[m]=s.cav[S][m];e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m&(D<R_+2);T[e]=CAS[5]
        e=[]
        for i,c_ in enumerate(s.E):
            bi=ss(build,c_['d']*.8,c_['d']*.8+.5) if build<1 else 1.
            if bi<=0:continue
            an=c_['a'];rr=c_['r']+(1-bi)*170*k+1.0*k*math.sin(t*2.6+c_['ph']);dg=(an-s.G+math.pi)%(2*math.pi)-math.pi;al=1.;g=c_['kind']=='guard'
            if open>0 and abs(dg)<.95:w=(1-abs(dg)/.95)*open;an+=(.55 if dg>=0 else -.55)*w;rr+=30*k*w+26*k*w*w;al=1-1.15*w
            if g:an+=.16*t*(1 if guard>.3 else .15);al*=.35+.65*guard;rr+=(1-guard)*14*k
            if c_['kind']=='epi' and push:rr+=push*3*k*max(0,math.sin(t*7+c_['ph']))
            e.append((c_,x+math.cos(an)*rr,y+math.sin(an)*rr,al,(g and guard<.5) or (open>.35 and abs(dg)<1.1 and not g)))
        if build>.8:                                      # they lock arms
            P=[q_ for q_ in e if q_[0]['kind']=='epi']
            for i in range(len(P)):
                for j in(i+1,):
                    if j<len(P) and math.hypot(P[i][1]-P[j][1],P[i][2]-P[j][2])<46*k:cv2.line(im,(int(P[i][1]),int(P[i][2])),(int(P[j][1]),int(P[j][2])),(30,10,36),max(3,int(9*k)));cv2.line(im,(int(P[i][1]),int(P[i][2])),(int(P[j][1]),int(P[j][2])),tuple(int(v) for v in EPI[5]),max(1,int(5*k)))
        for c_,px,py,al,gr in e:sp(im,c_['g'] if gr else c_['s'],px,py,al)
        for i,r_ in enumerate(s.R[:nr]):
            ph=r_['ph'];rr=r_['r']*k*(1 if build>=1 else .75+.25*build);px=x+math.cos(r_['a'])*rr+1.6*math.sin(t*3.1+ph);py=y+math.sin(r_['a'])*rr+1.6*math.cos(t*2.7+ph)
            if push:w=max(0,math.sin(t*4.4+ph))**3*push;px+=math.cos(r_['a'])*(54*k-rr)*w;py+=math.sin(r_['a'])*(54*k-rr)*w
            if spill is not None and i%3==0 and spill>.1:continue
            dk=dead*1.3>((i*.37)%1);pu=.5+.5*math.sin(t*5+ph);rods(im,px,py,r_['an']+.25*math.sin(t*2+ph),size,r_['v'],2 if dk else int(pu>.7),0 if dk else .35+.35*pu)
        if spill is not None:
            for o in s.O:
                u=spill-o['t']*1.0
                if u<=0:continue
                di=(-10+o['v']*u*(1-.10*min(4,u)))*k*1.05;an=s.G+o['da']*min(1,max(0,di)/(110*k));px=x+math.cos(an)*di-math.sin(an)*o['r0']*.35*k*math.sin(u+o['r0']);py=y+math.sin(an)*di+math.cos(an)*o['r0']*.35*k+8*u*u*k
                rods(im,px,py,o['an']+o['sp']*u,size,o['k'],int((t*3+o['r0'])%2>1.3),.3)
CG=Cage(1.,3);CA=Cage(.56,5);CB=Cage(.56,8,True)
def bigcage(t,**k):im=vign(TA,150,235,330);CG.draw(im,150,235,t,**k);return im
def halfcage(t,side,y=214,**k):
    """draw on a full canvas, centred at x=150; the split takes the middle"""
    im=vign(TA if side=='A' else TB,150,y,250,.4);(CA if side=='A' else CB).draw(im,150,y,t,**k);return im
RBCS=[kit.RB[0][i] for i in range(8)]
# ------------------------------------------------ the air sac
def _alv():
    n=noise(H,W,2,31);n3=noise(H,W,9,32);im=tissue(33,'180a1c 2c1230 461f46 64305e 86487a aa6c98',sx=30,sy=24)
    d=np.minimum(np.hypot((X-150)/1.0,(Y-236)/1.22)-128+4*np.sin(np.arctan2(Y-236,X-150)*7)+2*n3,np.where(Y<120,np.abs(X-150-5*np.sin(Y/21))-46,99.));k=8.
    cap=(d>6)&(d<27);v=.60-.030*np.abs(d-13)+.05*n;im[cap]=sh(v,hx('3a0818 6a1428 9c2c3c c85456 e88a7c fcc4ac'),RIM)[cap];lum=(d>9.5)&(d<23.5);im[lum]=sh(.45+.08*n3+.04*n,hx('1a0410 2e0818 480e22 641a2e'),RIM)[lum];im[np.abs(d-27)<.9]=(16,4,14);im[np.abs(d-9.5)<.7]=(255,206,186)
    k=(d>0)&(d<=6.4);v=.62-.05*d+.08*n;im[k]=sh(v,hx('8a3450 bc5c70 e08e92 f8c0b6 ffe6da'),RIM)[k];nu=k&(np.sin(X*.16)*np.sin(Y*.15)>.55)&(d>1.);im[nu]=(112,48,116);im[np.abs(d)<.9]=(255,236,226)
    k=d<-.8;v=.24+.010*np.clip(-d,0,50)+.05*n3+.24*np.exp(-((X-150)**2/1100+(Y-40)**2/14000));im[k]=sh(v,hx('081428 0e2440 163a5c 22567e 3a7ea6 6cb0cc'),RIM)[k];k=(d<-.8)&(d>-4.5)&((X+Y)%2<1);im[k]=(92,150,180);return im,d
ALV,AD=_alv();_cp=[(a,int(a*7)%8) for a in np.linspace(0,6.28,40,endpoint=False)]
_mn=noise(H,W,2.2,51);_mn2=noise(H,W,6,52);_mn1=noise(H,W,1.0,53)
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def seg(ax,ay,bx,by,r0,r1):
    vx,vy=bx-ax,by-ay;q=np.clip(((X-ax)*vx+(Y-ay)*vy)/(vx*vx+vy*vy+1e-6),0,1);return np.hypot(X-ax-vx*q,Y-ay-vy*q)-(r0+(r1-r0)*q)
VAC=(150,305)
def macro(im,t,grab,x=150,y=322,fight=0.):
    """big eater on the wall of the sac. grab 0 waiting, .5 arms up, 1 swallowed"""
    a=math.sin(math.pi*min(1,grab*1.0)) if grab<1 else 0;up=ss(grab,0,.5);cl_=ss(grab,.45,1);d=np.hypot((X-x)/1.18,(Y-y)/.92)-62+3.0*np.sin(np.arctan2(Y-y,X-x)*6+t*2.2)+1.5*np.sin(np.arctan2(Y-y,X-x)*11-t*3)
    hh=lp(8,92,up)*(1-.80*cl_)
    if grab<1:
        for s in(-1,1):
            tx=x+s*lp(52,12 if cl_>0 else 52,cl_);d=smin(d,seg(x+s*44,y-34,x+s*58,y-34-hh*.6,17,13),16.);d=smin(d,seg(x+s*58,y-34-hh*.6,tx,y-38-hh,13,9),10.)
    m=d<0;lx=-((X-x)*.5+(Y-y)*.8)/75;v=.44+.24*lx+.05*_mn1+.07*_mn2+.05*_mn-.14*np.clip((d+7)/7,0,1)+.004*np.clip(-d,0,40);im[(d>=0)&(d<2.2)]=(6,12,30);im[m]=sh(v,MAC,RIM)[m];e=m&(d>-2.6)&(lx>.05);im[e]=MAC[-1]
    r=np.random.default_rng(5)
    for i in range(20):
        an,q=r.uniform(0,6.3),r.uniform(.45,.86);px,py=x+math.cos(an)*q*66,y+math.sin(an)*q*50+1.2*math.sin(t*3+i);
        if fight>0:w=fight*ss(math.sin(t*3.2+i*.9),-.6,.9);tx,ty=VAC[0]+math.cos(an)*43,VAC[1]+math.sin(an)*36;px,py=lp(px,tx,w),lp(py,ty,w)
        if i%2 or fight>0:kit._b(im,px,py,3.6 if i%3 else 4.6,LYS,(14,30,8))
        else:kit._b(im,px,py,2.6,MAC,(8,24,50))
    return d
NUCM=cell(27,15,NVI,NVI,.12,9,('none',0,0,0),.05,(10,4,30),ves=0)
def sacscene(t,grab,fight=0.,flash=0.):
    im=ALV.copy()
    for i,(a,k) in enumerate(_cp):
        aa=a+t*.10;rr=144+2*math.sin(t+i);px,py=150+math.cos(aa)*rr,236+math.sin(aa)*rr*1.20
        if not(py<112 and abs(px-150)<62):M.spr(im,RBCS[int(k+t*1.2)%8],px,py)
    macro(im,t,grab,fight=fight);sp(im,NUCM,152,357)
    R=[(-15,-4,.55,1),(14,-8,2.4,1),(2,13,.05,1),(3,-19,.1,1)]
    if grab>=.93 or fight>0:
        q=1. if fight>0 else ss(grab,.93,1.);d=np.hypot((X-VAC[0])/45,(Y-VAC[1])/37)*(1+.03*np.sin(np.arctan2(Y-VAC[1],X-VAC[0])*5+t*4));k=d<1;im[k]=sh(.55-.25*d+.05*_mn1,hx('2a0c30 4a1848 742c66 a4508c d48ab4'),RIM)[k];im[np.abs(d-1)<.045]=(255,226,240);im[(d>1.045)&(d<1.09)]=(10,10,30)
        if flash>0:k=(d<1.0)&(RIM<flash);im[k]=(236,255,170)
    for i,(dx,dy,a,v) in enumerate(R):
        u=ss(grab,.0,.55);w=ss(grab,.5,1.);x0,y0=150+dx*1.9+6*math.sin(t*2+i),lp(118-i*22,206+dy*.8,ss(grab,-.6,.5));px,py=lp(x0,VAC[0]+dx,w),lp(y0,VAC[1]+dy+4,w);pu=.5+.5*math.sin(t*6+i);rods(im,px+1.3*math.sin(t*7+i)*fight,py+1.2*math.cos(t*6+i)*fight,a+.25*math.sin(t*1.8+i),'l',v,int(pu>.6),.35+.4*pu)
    return im
# ------------------------------------------------ down the windpipe
_ns=noise(256,256,2.0,71);_ns2=noise(256,256,7,72)
DROP=hx('0c3a5c 1a6c9c 3ca4d0 84d8f0 d4f8ff ffffff')
def tunnel(t,z,k=1.):
    """z distance travelled; rings of cartilage, wet pink lining"""
    cx,cy=150+22*math.sin(z*.55),236+18*math.cos(z*.43);dx,dy=X-cx,(Y-cy)*.86;r=np.hypot(dx,dy)+1e-3;th=np.arctan2(dy,dx);dep=95/r;zz=dep+z;bx=16*math.sin(z*.55+.9);r2=np.hypot(X-cx-bx,(Y-cy)*.86-6)+1e-3
    ring=np.cos(zz*2*np.pi*1.9);n=_ns[(th*40.7).astype(int)%256,(zz*60).astype(int)%256];n2=_ns2[(th*40.7).astype(int)%256,(zz*60).astype(int)%256]
    v=(.52+.17*ring+.05*n+.05*n2+.13*np.cos(th+2.2)-.22*np.clip((r-120)/170,0,1))*np.clip(1.32-.30*dep,0,1);im=sh(v,hx('0c0210 220618 460e28 78203c aa3e50 d46a68 f09c88 ffd0b4 fff0e0'),RIM);k_=(ring>.93)&(dep<2.6)&(n>-.6)&(np.cos(th+2.2)>.1);im[k_]=(255,240,226);k_=np.abs(ring+.55)<.05;im[k_]=(im[k_]*.62).astype(np.uint8);return im,(cx,cy)
def drop_(im,x,y,r,t,seed=0,nr=2):
    y0,y1,x0,x1=int(max(0,y-r-3)),int(min(H,y+r+3)),int(max(0,x-r-3)),int(min(W,x+r+3))
    if y1-y0<3 or x1-x0<3:return
    S=(slice(y0,y1),slice(x0,x1));d=np.hypot(X[S]-x,Y[S]-y)/r;T=im[S];b=RIM[S];l=-((X[S]-x)*.5+(Y[S]-y)*.8)/r;c=sh(.40+.35*l+.22*d**3,DROP,b);k=(d<1)&(b<.30+.65*d**4);T[k]=c[k];T[(d>=.94)&(d<1.0)]=(196,242,255);T[(d>=1)&(d<1+1.6/r)]=(8,24,44)
    z='x' if r>58 else 'l' if r>30 else 'm' if r>18 else 's'
    for i in range(nr):a=seed*1.7+i*2.6+t*.9;rods(im,x+math.cos(a)*r*.33,y+math.sin(a)*r*.33,seed+i*1.1+t*.7,z,(seed+i)%4,0,.3 if r>18 else 0)
    T=im[S];k=np.hypot(X[S]-x+r*.42,Y[S]-y+r*.48)<max(1,r*.15);T[k]=(255,255,255);k=np.abs(np.hypot(X[S]-x,Y[S]-y)-r*.80)<max(.5,r*.03);k&=(l>.55);T[k]=(230,252,255)
if __name__=='__main__':
    import time;o=[];f=[lambda:bigcage(1,build=.35),lambda:bigcage(1,build=1,push=1),lambda:bigcage(1,open=1,guard=0,spill=.8),lambda:halfcage(1,'A'),lambda:halfcage(1,'B',open=1,guard=0,spill=.8),lambda:sacscene(1,.0),lambda:sacscene(1,.5),lambda:sacscene(1,1.,1.),lambda:tunnel(1,1)[0]]
    for q in f:t=time.time();o.append(q());print(round(time.time()-t,3))
    drop_(o[-1],150,220,62,1.,1,3);drop_(o[-1],70,330,22,1.,2);drop_(o[-1],230,120,12,1.,3)
    cv2.imwrite('/tmp/tc_w.png',np.concatenate(o[:5],1)[...,::-1]);cv2.imwrite('/tmp/tc_w2.png',np.concatenate(o[5:],1)[...,::-1])
