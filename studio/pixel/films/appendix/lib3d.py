"""geometry helpers and patched sprite for the appendix film"""
import sys,inspect,pickle
sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O
OUT='/home/claude/px/vid/appendix/'
XH=lambda X,mt:0
XT=lambda X,mt:0
src=inspect.getsource(O.sprite).replace("gy,gx=np.gradient(","ht=ht+XH(X,mt)*H;tint=tint+XT(X,mt)*H;gy,gx=np.gradient(")
_load=O._load
exec(src,globals())
S01=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
def lift(v,n=''):
    v=v.copy();v[:,1]+=.030*S01(-v[:,1],-.31,-.13)*S01(-v[:,0],-.03,.03);return v
def spl(P,n):
    from scipy.interpolate import CubicSpline
    P=np.array(P,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];return CubicSpline(d/d[-1],P)(np.linspace(0,1,n))
def tube(P,rf,n=90,k=28,bump=0.,seed=0):
    """swept tube along control points; rf(u)=radius (u 0..1)"""
    C=spl(P,n);T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);a=np.cross(T[0],[0,0,1.]);a/=np.linalg.norm(a);V=[];th=np.linspace(0,2*np.pi,k,endpoint=False);u=np.linspace(0,1,n)
    r=np.array([rf(x) for x in u])
    # rounded tip
    e=np.linalg.norm(C-C[-1],axis=1);rt=r[-1];r=np.where(e<rt,np.sqrt(np.clip(rt**2-(rt-e)**2,0,None)),r)
    for i in range(n):
        a=a-T[i]*(a@T[i]);a/=np.linalg.norm(a);b=np.cross(T[i],a);R=r[i]*(1+bump*np.sin(th*2+u[i]*9+seed)+bump*.8*np.sin(u[i]*46+seed+np.sin(th)))
        V.append(C[i]+np.outer(np.cos(th)*R,a)+np.outer(np.sin(th)*R,b))
    V=np.concatenate(V+[C[-1:],C[:1]]);F=[]
    for i in range(n-1):
        for j in range(k):
            p,q=i*k+j,i*k+(j+1)%k;F+=[[p,q,p+k],[q,q+k,p+k]]
    for j in range(k):F.append([(n-1)*k+j,(n-1)*k+(j+1)%k,n*k]);F.append([(j+1)%k,j,n*k+1])
    m=trimesh.Trimesh(V,F,process=False);m.fix_normals();return m
APP=[(-.052,.158,.070),(-.043,.143,.088),(-.034,.124,.100),(-.037,.106,.108),(-.053,.097,.110),(-.072,.100,.108),(-.082,.110,.104)]
def appendix(s,n=100):
    """s 0 normal .. 1 swollen"""
    def rf(u):return .0036+s*(.0062*np.exp(-((u-.68)/.34)**2)+.0012)*S01(u,.10,.34)
    return tube(APP,rf,n,30,.03+.03*s)
def meso():
    """fatty fold with its little artery, on the inside of the curl"""
    A=spl(APP,40);B=spl([(-.052,.152,.064),(-.050,.140,.076),(-.050,.128,.090),(-.054,.118,.097),(-.062,.112,.100),(-.070,.110,.101),(-.078,.112,.100)],40);V=[];K=7
    for i in range(40):
        for j in range(K):q=j/(K-1);V.append(A[i]*(1-q)+B[i]*q+np.array([.0008*np.sin(i*1.7),.0008*np.cos(i*2.1),.0026*np.sin(i*.9+q*2)*np.sin(q*3)-.004]))
    F=[]
    for i in range(39):
        for j in range(K-1):p=i*K+j;F+=[[p,p+1,p+K],[p+1,p+K+1,p+K]]
    return trimesh.Trimesh(np.array(V),F,process=False)
def reg(name,m):O._C[name]=[(name,m)]
def blendp(a,b,k):return P_[a]*(1-k)+P_[b]*k
P_['fat']=hx('3a1c06 643a0c 8e5e18 b48430 d0a44c e4c06e f0d692 f8e6b4 fcf2d4 fffaec ffffff')
P_['muscle']=hx('22040a 400a12 62141c 862228 a63634 c25046 d8705e e8947e f4b8a2 fcdccc ffffff')
def dump(n,d):
    d={k:v for k,v in d.items() if k!='pix'};pickle.dump(d,open(OUT+n+'.pkl','wb'));print(n,flush=True)
# ---- vertebra by signed distance + marching cubes. local frame metres: x left+, y up, z front, centre of the body at origin
def vertebra(cut=False,sc=1.,thor=True):
    from skimage.measure import marching_cubes
    n=np.array([116,84,136]);lo=np.array([-.040,-.034,-.068]);hi=np.array([.040,.024,.024]);g=[np.linspace(lo[i],hi[i],n[i]) for i in range(3)];x,y,z=np.meshgrid(*g,indexing='ij')
    def smin(a,b,k=.004):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
    def cap(a,b,r1,r2):
        a=np.array(a);b=np.array(b);ab=b-a;q=np.clip(((x-a[0])*ab[0]+(y-a[1])*ab[1]+(z-a[2])*ab[2])/(ab@ab),0,1);return np.sqrt((x-a[0]-q*ab[0])**2+(y-a[1]-q*ab[1])**2+(z-a[2]-q*ab[2])**2)-(r1+(r2-r1)*q)
    w=.0135*(1+.10*(np.abs(y)/.0095)**2);rr=np.sqrt((x/1.15)**2+z**2)-w;d=np.maximum(rr,np.abs(y)-.0098);d=np.where((rr>0)&(np.abs(y)>.0098),np.hypot(rr,np.abs(y)-.0098),d)-.0012
    for s in(1,-1):
        d=smin(d,cap((s*.0088,.004,-.010),(s*.0105,.004,-.021),.0036,.0040))          # pedicle
        d=smin(d,cap((s*.0105,.003,-.022),(0,-.002,-.031),.0042,.0036))                 # lamina
        d=smin(d,cap((s*.0105,.004,-.022),(s*.031,.007,-.031),.0040,.0044))             # transverse
        d=smin(d,cap((s*.0095,.004,-.023),(s*.0095,.0145,-.0215),.0036,.0026))          # sup facet
        d=smin(d,cap((s*.0088,-.002,-.026),(s*.0088,-.0125,-.0245),.0036,.0026))        # inf facet
    d=smin(d,cap((0,-.002,-.031),(0,-.022,-.060),.0040,.0032),.005)                    # spinous
    if cut:d=np.maximum(d,x*1.0)
    V,F,_,_=marching_cubes(d,0.,spacing=tuple((hi-lo)/(n-1)));V=(V+lo)*sc;m=trimesh.Trimesh(V,F[:,::-1],process=False);trimesh.smoothing.filter_taubin(m,iterations=4) if not cut else None
    if m.volume<0:m.invert()
    return m
def disc(cut=False,sc=1.):
    from skimage.measure import marching_cubes
    n=np.array([90,44,90]);lo=np.array([-.021,-.006,-.021]);hi=-lo;g=[np.linspace(lo[i],hi[i],n[i]) for i in range(3)];x,y,z=np.meshgrid(*g,indexing='ij')
    q=np.sqrt((x/1.15)**2+z**2)-.0132-.0009*np.cos(y/.0030*1.5);p=np.abs(y)-.0021;d=np.where((q>0)&(p>0),np.hypot(np.maximum(q,0),np.maximum(p,0)),np.maximum(q,p))-.0009
    if cut:d=np.maximum(d,x)
    V,F,_,_=marching_cubes(d,0.,spacing=tuple((hi-lo)/(n-1)));V=(V+lo)*sc;m=trimesh.Trimesh(V,F[:,::-1],process=False)
    if m.volume<0:m.invert()
    return m
