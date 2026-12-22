import numpy as np, ctypes, math
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter, map_coordinates
lib=ctypes.CDLL('./sdf.so');F=np.ctypeslib.ndpointer(np.float32,flags='C');lib.render.argtypes=[F,ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_float,ctypes.c_float,ctypes.c_float,F]
hx=lambda s:np.array([[int(c[i:i+2],16) for i in(0,2,4)] for c in s.split()],np.uint8)
B8=np.array([[0,32,8,40,2,34,10,42],[48,16,56,24,50,18,58,26],[12,44,4,36,14,46,6,38],[60,28,52,20,62,30,54,22],[3,35,11,43,1,33,9,41],[51,19,59,27,49,17,57,25],[15,47,7,39,13,45,5,37],[63,31,55,23,61,29,53,21]])/64.-.5
def ramp(v,pal,dith=.6):  # v 0..1 -> palette with ordered dither
    h,w=v.shape;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];n=len(pal)
    return pal[np.clip(np.floor(v*n+b*dith),0,n-1).astype(int)]
def noise(h,w,s,seed=0,ax=1.):
    r=np.random.default_rng(seed).standard_normal((h,w));g=gaussian_filter(r,(s,s*ax),mode='wrap');return g/g.std()
def scene(pr,w,h,cx,cy,s):
    a=np.array(pr,np.float32);o=np.zeros((h,w,7),np.float32);lib.render(a,len(a),w,h,cx,cy,s,o);return o
def rcs(pts,rs,mat,grp,k=0.):
    return [[0,*pts[i],*pts[i+1],rs[i],rs[i+1],mat,grp,k] for i in range(len(pts)-1)]
def ell(c,r,mat,grp,k=0.): return [1,*c,*r,0,0,mat,grp,k]
def lit(o,l=(-.5,.65,.6)):
    l=np.array(l)/np.linalg.norm(l);d=o[...,1]*l[0]+o[...,2]*l[1]+o[...,3]*l[2];return np.clip(d*.5+.5,0,1)
def edges(o,th=.22):
    m=o[...,0];z=o[...,6];out=np.zeros(m.shape,bool);
    for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):
        m2=np.roll(m,(dy,dx),(0,1));z2=np.roll(z,(dy,dx),(0,1));out|=(m>0)&((m2==0)|(z2-z>th))
    return out
def polyd(X,Y,pts):  # distance to polyline and param
    best=np.full(X.shape,1e9);T=np.zeros(X.shape);n=len(pts)-1
    for i in range(n):
        ax,ay=pts[i];bx,by=pts[i+1];vx,vy=bx-ax,by-ay;q=np.clip(((X-ax)*vx+(Y-ay)*vy)/(vx*vx+vy*vy+1e-9),0,1);d=np.hypot(X-ax-vx*q,Y-ay-vy*q);u=d<best;best[u]=d[u];T[u]=(i+q[u])/n
    return best,T
def bez(p,n=16):
    p=np.array(p,float);t=np.linspace(0,1,n)[:,None]
    while len(p)>1 and p.ndim==2: 
        q=[np.repeat(x[None],n,0) for x in p]
        while len(q)>1:q=[a*(1-t)+b*t for a,b in zip(q,q[1:])]
        return q[0]
def cells(h,w,sx,sy,pal,line,seed=0,warp=None,rot=0,nuc=None,jit=.42,lw=.9,tone=None):
    """tissue: jittered-grid voronoi, bevel-lit, dark seams, optional nuclei"""
    r=np.random.default_rng(seed);Y,X=np.mgrid[0:h,0:w].astype(float)
    if warp is not None:Y=Y+warp
    c,s=math.cos(rot),math.sin(rot);U=(X*c+Y*s)/sx;V=(-X*s+Y*c)/sy
    u0,u1,v0,v1=int(U.min())-2,int(U.max())+3,int(V.min())-2,int(V.max())+3
    gu,gv=np.meshgrid(np.arange(u0,u1),np.arange(v0,v1));P=np.stack([gu+.5*(gv%2)+r.uniform(-jit,jit,gu.shape),gv+r.uniform(-jit*.7,jit*.7,gu.shape)],-1).reshape(-1,2)
    d,i=cKDTree(P).query(np.stack([U,V],-1).reshape(-1,2),k=2);d1=d[:,0].reshape(h,w);d2=d[:,1].reshape(h,w);i=i[:,0].reshape(h,w)
    q=P[i];du,dv=U-q[...,0],V-q[...,1];gap=(d2-d1)*min(sx,sy)
    ton=r.uniform(-.09,.09,len(P))[i];v=.5+ton-.42*(dv*1.1+du*.45)+.08*noise(h,w,1.2,seed+1,2.5)*.5
    v-=np.clip(1-gap/3.2,0,1)*.22
    if tone is not None:v+=tone
    im=ramp(np.clip(v,0,.999),pal,.55);im[gap<lw]=line
    hl=(gap>1.3)&(gap<2.6)&(dv<-.12)&(du<.25);im[hl&(r.random((h,w))<.75)]=pal[-1]
    if nuc is not None:
        k=(du*sx/nuc[0])**2+(dv*sy/nuc[1])**2;has=(r.random(len(P))<nuc[3])[i]
        im[(k<1)&has]=nuc[2][0];im[(k<.62)&has]=nuc[2][1];im[(k<.62)&has&(dv<0)&(du<0)]=nuc[2][2]
    return im,i,gap
