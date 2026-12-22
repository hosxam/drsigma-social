"""the air: specks living in real room coordinates, light volumes, compositing"""
from kit import *
import sys
A_='/home/claude/px/vid/emptychair/a/'
ld=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
def nview(yaw,pitch):
    y,p=np.radians([yaw,pitch]);return np.array([[1,0,0],[0,np.cos(p),-np.sin(p)],[0,np.sin(p),np.cos(p)]])@np.array([[np.cos(y),0,np.sin(y)],[0,1,0],[-np.sin(y),0,np.cos(y)]])
def camera(yaw,pitch,ppm,cen):return dict(R=nview(yaw,pitch),c=np.array(cen,float),ppm=ppm)
WD=camera(-20,13,125,(-.32,.52,0));MD=camera(-20,13,196,(-.52,.13,0));IS=camera(-20,13,125,(.10,.42,0))
FL=-.915;XW=-1.10;ZB=-1.25;SEAT=-.47;WIN=(-.80,.80,.42,1.90);SUN=np.array([.80,-.95,-.10]);CHX=-.66;HZ=.30
def proj(cam,X):q=(np.asarray(X,float)-cam['c'])@cam['R'].T;return np.stack([q[...,0]*cam['ppm']+W/2,H/2-q[...,1]*cam['ppm'],q[...,2]],-1)
def inbeam(X,sun=SUN,b=.045):
    k=(X[...,0]-XW)/sun[0];y=X[...,1]-sun[1]*k;z=X[...,2]-sun[2]*k;z0,z1,y0,y1=WIN;u=(z-z0)/(z1-z0)*3;v=(y-y0)/(y1-y0)*3
    return (k>0)&(u>0)&(u<3)&(v>0)&(v<3)&(np.abs(u-np.round(u))>b)&(np.abs(v-np.round(v))>b)
BY8=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W]
_r=np.random.default_rng(11);NP=1900
LO=np.array([-1.06,-.86,-1.2]);HI=np.array([1.25,1.98,1.10]);P0=_r.uniform(LO,HI,(NP,3));PH=_r.uniform(0,6.28,(NP,6));FR=_r.uniform(.25,.75,(NP,3));DR=np.stack([_r.uniform(-.02,.05,NP),_r.uniform(-.025,.03,NP),_r.uniform(-.02,.02,NP)],1);SZ=_r.choice(3,NP,p=[.30,.40,.30]);TW=_r.uniform(1.2,4.5,NP);CO=_r.uniform(0,1,NP)
def pos(t):
    p=P0+DR*t;s=np.stack([np.sin(FR[:,0]*t*1.3+PH[:,0])*.07+.05*np.sin(p[:,1]*3.1+t*.55),np.sin(FR[:,1]*t*1.3+PH[:,1])*.06+.05*np.sin(p[:,0]*3.4-t*.5+p[:,2]*2),np.sin(FR[:,2]*t+PH[:,2])*.06],1);p=p+s;L=HI-LO;return LO+(p-LO)%L
def push(p,c,q,a=.30,r0=.55):
    """something displaces the air: specks are shoved away from c and roll back"""
    if q<=0:return p
    d=p-np.array(c);D=np.linalg.norm(d,axis=1,keepdims=True)+1e-6;f=(1-math.exp(-q*9))*math.exp(-q*1.5);sw=np.stack([-d[:,1],d[:,0],0*d[:,0]],1)/D;return p+(d/D*a+sw*a*.6)*f*np.exp(-D/r0)
VIO=np.array([150,70,255.]);PNK=np.array([236,96,255.]);HOT=np.array([255,236,255.])
def specks(im,zb,cam,p,t,g=1.,n=NP,sun=SUN,on=None,lit=None,gain=1.):
    """g 0..1 overall glow ; on per-speck strength"""
    q=proj(cam,p[:n]);x=np.round(q[:,0]).astype(int);y=np.round(q[:,1]).astype(int);k=(x>2)&(x<W-3)&(y>2)&(y<H-3);x,y,z=x[k],y[k],q[k,2];vis=z>zb[y,x]-.01
    lt=(inbeam(p[:n],sun) if lit is None else lit[:n])[k];tw=.62+.38*np.sin(t*TW[:n][k]+PH[:n][k,3]);b=(np.where(lt,1.,.30)*tw*g*gain)
    if on is not None:b=b*on[:n][k]
    x,y,b,lt,s,c=[a[vis] for a in(x,y,b,lt,SZ[:n][k],CO[:n][k])];col=(VIO*(1-c[:,None])+PNK*c[:,None]);L=np.zeros((H,W,3))
    np.add.at(L,(y,x),(col*.45+HOT*.75*lt[:,None])*b[:,None]*1.4)
    for dx,dy,w in((1,0,.62),(-1,0,.62),(0,1,.62),(0,-1,.62)):
        k=s>=1;np.add.at(L,(y[k]+dy,x[k]+dx),col[k]*(b[k]*w)[:,None])
    k=s==2
    for dx in(-1,1):
        for dy in(-1,1):np.add.at(L,(y[k]+dy,x[k]+dx),col[k]*(b[k]*.55)[:,None])
    for dx,dy in((2,0),(-2,0),(0,2),(0,-2)):np.add.at(L,(y[k]+dy,x[k]+dx),col[k]*(b[k]*.38)[:,None])
    im[:]=scr(im,L);return im
def scr(im,L):return (255-(255-im.astype(float))*(255-np.clip(L,0,255))/255).astype(np.uint8)
NZ=[np.clip(.5+.30*noise(H,W,s,40+i,1.6),0,1).astype(np.float32) for i,s in enumerate((20,13,8))]
RG=[np.exp(-(noise(H,W,s,60+i,1.5)/.30)**2).astype(np.float32) for i,s in enumerate((24,15,10))]
AMB=np.array([255,190,104.],np.float32);VC=np.array([136,40,255.],np.float32)
def haze(im,R_,zs,t,a=.40,v=.6):
    """dust in the shafts ; a amber light, v violet cloud riding in it"""
    tot=np.zeros((H,W,3),np.float32)
    for i,(b,zm) in enumerate(zip(R_['b'],(-1.0,.2,1.3))):
        o=np.where(zs>zm,.25,1.) if zs is not None else 1.
        n1=np.roll(NZ[i],(int(-t*(3+2*i)),int(t*(5+3*i))),(0,1));n2=np.roll(NZ[(i+1)%3],(int(t*4),int(-t*(4+i))),(0,1));c=b*o
        A=c*(.55+.55*n1)*a;r1=np.roll(RG[i],(int(-t*(4+2*i)),int(t*(6+2*i))),(0,1));r2=np.roll(RG[(i+1)%3],(int(t*5),int(-t*5)),(0,1));V=c*np.clip(r1*.9+r2*.7-.25,0,1.3)*n2*v*1.5;tot+=A[...,None]*AMB+V[...,None]*VC
    lv=9.;q=np.floor(tot/255*lv+BY8[...,None]*.95)/lv*255;im[:]=scr(im,q);return im
def bokeh(im,t,g,seed=5,n=9,cx=0,cy=0):
    """out of focus drops close to the lens, slow and dithered"""
    r=np.random.default_rng(seed)
    for i in range(n):
        x=(r.uniform(0,W)+t*r.uniform(-9,9)+7*math.sin(t*.7+i))%W;y=(r.uniform(20,H-20)-t*r.uniform(-7,9))%H;R=r.uniform(4,10);k=np.hypot(X_-x,Y_-y);d=(k<R)&(BY8<.22*g);e=(np.abs(k-R+.6)<.8)&(BY8<.55*g);im[d]=(im[d]*.45+np.array([190,120,255])*.55).astype(np.uint8);im[e]=(im[e]*.3+np.array([232,186,255])*.7).astype(np.uint8)
def stick(im,zb,d,cam,T=None,sun=SUN,amb=(.52,.55,.78),key=(1.30,1.06,.74),raw=False,al=None):
    """composite a baked person ; T world offset"""
    x0,y0=d['o'];X=d['X'].astype(np.float32);z=d['z']
    if T is not None:
        T=np.array(T,float);a=proj(cam,np.zeros(3));b=proj(cam,T);x0+=int(round(b[0]-a[0]));y0+=int(round(b[1]-a[1]));z=z+(b[2]-a[2]);X=X+T.astype(np.float32)
    h,w=d['m'].shape;ya,yb,xa,xb=max(0,y0),min(H,y0+h),max(0,x0),min(W,x0+w)
    if ya>=yb or xa>=xb:return
    s=(slice(ya-y0,yb-y0),slice(xa-x0,xb-x0));D=(slice(ya,yb),slice(xa,xb));k=d['m'][s]&(z[s]>zb[D])
    if al is not None:k&=BY8[D]<al
    if raw:c=d['im'][s]
    else:
        li=inbeam(X[s],sun,-1.);c=np.where(li[...,None],d['su'][s]*np.array(key),d['im'][s]*np.array(amb)).clip(0,255).astype(np.uint8)
    im[D][k]=c[k];zb[D][k]=z[s][k]
def clock(im,cam,mins,c=(-.70,.96,-1.19),R=.165):
    """hands on the wall clock ; mins = minutes past ten o'clock"""
    q=proj(cam,np.array(c));f=lambda a,l:tuple(int(round(v)) for v in proj(cam,np.array(c)+np.array([math.sin(a)*l,math.cos(a)*l,.01]))[:2])
    for i in range(12):a=i*math.pi/6;cv2.line(im,f(a,R*.84),f(a,R*.95),(44,40,66),2 if i%3==0 else 1)
    m=mins/60*2*math.pi;h=(10+mins/60)/12*2*math.pi;th=2 if cam is MD else 1
    cv2.line(im,f(0,0),f(h,R*.52),(30,26,48),th+1);cv2.line(im,f(0,0),f(m,R*.80),(30,26,48),th);cv2.line(im,f(m+3.14,R*.12),f(m,R*.80),(214,60,70),1);cv2.circle(im,f(0,0),2,(214,60,70),-1)
