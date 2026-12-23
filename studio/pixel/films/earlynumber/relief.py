"""height-map sculpture lit like the ray-traced sprites: z in pixels, one palette per material"""
import sys;sys.path.insert(0,'/home/claude/px')
import numpy as np,cv2,math
from scipy.ndimage import gaussian_filter as G
from art import hx,B8,noise,bez,polyd
SS=lambda t,a,b:(lambda k:k*k*(3-2*k))(np.clip((t-a)/(b-a),0,1))
Lk=np.array([-.52,.58,.63]);Lk/=np.linalg.norm(Lk);Hh=Lk+np.array([0,0,1]);Hh/=np.linalg.norm(Hh)
def shade(z,gl=None,tint=0.,sh=1.,sm=.55):
    """returns light value 0..1. gl = gloss map"""
    h,w=z.shape;zz=G(z,sm);gy,gx=np.gradient(zz);N=np.stack([-gx,gy,np.ones_like(z)],-1);N/=np.linalg.norm(N,axis=-1,keepdims=True)
    occ=np.zeros_like(z)
    for s,k in((3,.5),(9,.9),(22,1.)):b=G(z,s);occ+=k*np.clip((b-z)/(s*1.5),0,1)
    ac=np.clip(1-.62*occ,0.12,1);S=np.ones_like(z)
    for i in range(1,26,1):                                   # march towards the light (up and left)
        d=i*1.6;M_=np.float32([[1,0,d*.66],[0,1,d*.75]]);q=cv2.warpAffine(z.astype(np.float32),M_,(w,h),borderMode=cv2.BORDER_REPLICATE);S=np.minimum(S,1-.62*sh*np.clip((q-z-d*.62)/3.,0,1))
    df=np.clip(N@Lk,0,1);sp=np.clip(N@Hh,0,1);rim=np.clip(1-N[...,2],0,1)**2.2*np.clip(N@np.array([.85,-.1,-.2])+.25,0,1)
    v=.06+.64*df*(.30+.70*ac)*S+.13*ac+.18*rim+tint
    if gl is not None:v=v+gl*(sp**46)*S+.10*gl*sp**9
    return v
def paint(v,mat,pals,dith=.75):
    h,w=v.shape;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];im=np.zeros((h,w,3),np.uint8)
    for i,p in enumerate(pals):
        k=mat==i
        if k.any():im[k]=p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+bb*dith),0,len(p)-1).astype(int)][k]
    return im
def lines(im,z,mat,th=7.,col=(18,4,12)):
    e=np.zeros(z.shape,bool)
    for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):e|=(np.roll(z,(dy,dx),(0,1))-z>th)
    im[e]=col;return im
def vor(h,w,sx,sy,seed,jit=.42,rot=0.):
    """returns (index, gap px, du, dv)"""
    from scipy.spatial import cKDTree
    r=np.random.default_rng(seed);Y,X=np.mgrid[0:h,0:w].astype(float);c,s=math.cos(rot),math.sin(rot);U=(X*c+Y*s)/sx;V=(-X*s+Y*c)/sy;u0,u1,v0,v1=int(U.min())-2,int(U.max())+3,int(V.min())-2,int(V.max())+3
    gu,gv=np.meshgrid(np.arange(u0,u1),np.arange(v0,v1));P=np.stack([gu+.5*(gv%2)+r.uniform(-jit,jit,gu.shape),gv+r.uniform(-jit*.7,jit*.7,gu.shape)],-1).reshape(-1,2);d,i=cKDTree(P).query(np.stack([U,V],-1).reshape(-1,2),k=2);i0=i[:,0].reshape(h,w);return i0,((d[:,1]-d[:,0])*min(sx,sy)).reshape(h,w),(d[:,0]*min(sx,sy)).reshape(h,w)
