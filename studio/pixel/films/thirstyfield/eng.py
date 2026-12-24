"""small 3D engine: heightfield + map colours, camera = (target x,y,z, distance, heading deg, pitch deg)"""
import ctypes,math
from kit import *
HERE='/home/claude/px/vid/thirstyfield/';AD=HERE+'a/'
_L=ctypes.CDLL(HERE+'march.so');_f=lambda a:a.ctypes.data_as(ctypes.POINTER(ctypes.c_float))
_L.land.argtypes=[ctypes.POINTER(ctypes.c_float)]*2+[ctypes.c_float,ctypes.c_int,ctypes.c_float]+[ctypes.POINTER(ctypes.c_float)]*4+[ctypes.c_float,ctypes.c_int,ctypes.c_int,ctypes.c_float,ctypes.POINTER(ctypes.c_int),ctypes.POINTER(ctypes.c_float)]
BV=BM[:VH,:VW]
class Cam:
    def __init__(s,x,y,z,d,hd,pt,F=330.,dx=0,dy=0):
        h,p=math.radians(hd),math.radians(pt);H_=np.array([math.sin(h),-math.cos(h),0]);s.f=np.array([H_[0]*math.cos(p),H_[1]*math.cos(p),-math.sin(p)]);s.r=np.array([-H_[1],H_[0],0]);s.u=np.array([H_[0]*math.sin(p),H_[1]*math.sin(p),math.cos(p)])
        s.c=np.array([x,y,z])-s.f*d+s.r*dx+s.u*dy;s.F=F
    def p(s,q):
        """world -> screen x,y,depth"""
        v=np.asarray(q,float)-s.c;z=v@s.f;z_=np.where(z>1,z,1e9 if np.ndim(z)==0 else np.nan);return v@s.r/z_*s.F+VW/2,VH/2-v@s.u/z_*s.F,z
    def rays(s):
        i,j=np.meshgrid(np.arange(VW)+.5-VW/2,VH/2-np.arange(VH)-.5);d=s.f+s.r*(i[...,None]/s.F)+s.u*(j[...,None]/s.F);return d/np.linalg.norm(d,axis=-1,keepdims=True)
def ck(t,ks):
    """smooth camera path: [(time,(x,y,z,d,head,pitch)),...]"""
    for (a,p),(b,q) in zip(ks,ks[1:]):
        if t<=b or b==ks[-1][0]:k=ss(t,a,b);return Cam(*[lp(u,v,k) for u,v in zip(p,q)])
def march(h0,h1,k,zmax,cam,tmax=2600.):
    N=h0.shape[0];ix=np.empty((VH,VW),np.int32);ds=np.empty((VH,VW),np.float32);g=lambda a:np.ascontiguousarray(a,np.float32);c,f,r,u=g(cam.c),g(cam.f),g(cam.r),g(cam.u)
    _L.land(_f(h0),_f(h1) if h1 is not None else _f(h0),k if h1 is not None else 0.,N,zmax,_f(c),_f(f),_f(r),_f(u),cam.F,VW,VH,tmax,ix.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),_f(ds));return ix,ds
def shade(h,L=(-.50,-.58,.64),k=1.):
    gy,gx=np.gradient(h);gx,gy=gx*k,gy*k;n=np.sqrt(gx*gx+gy*gy+1);return (-gx*L[0]-gy*L[1]+L[2])/n
def qr(v,p,b):
    """value map -> palette with ordered dither"""
    return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+b*.85-.05),0,len(p)-1).astype(int)]
def tileb(h,w):return np.tile(B8,(h//8+1,w//8+1))[:h,:w]
