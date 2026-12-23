"""quietmanager organs: thyroid on the real larynx/trachea, pituitary in its bony saddle, loudspeaker, syringe, probe"""
from qgeo import *
import qgeo as geo,time,trimesh
from skimage.measure import marching_cubes
from scipy.interpolate import CubicSpline
from skin import vn as VN
A_='/home/claude/px/vid/brickpedal/a/';t0=time.time()
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
KEEP=lambda d,k=('im','m','view','pid','names'):{q:(d[q].astype(np.int16) if q=='pid' else d[q]) for q in k}
def reg(n,m):O._C[n]=[(n,m)]
def spl(p,n=60):p=np.array(p,float);u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];return CubicSpline(u,p)(np.linspace(0,u[-1],n))
def loft(R):
    n=len(R[0]);V=np.concatenate(R);j=np.arange(len(R)-1)[:,None]*n;i=np.arange(n)[None];a=(j+i).ravel();b=(j+(i+1)%n).ravel();return trimesh.Trimesh(V,np.concatenate([np.stack([a,b,a+n],1),np.stack([b,b+n,a+n],1)]),process=False)
def tube(P,r,n=12):
    P=np.array(P,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;a=np.cross(T,np.array([.31,.2,.93]));a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;b=np.cross(T,a);r=np.broadcast_to(r,(len(P),));th=np.linspace(0,2*np.pi,n,endpoint=False);return loft([P[i]+r[i]*(np.cos(th)[:,None]*a[i]+np.sin(th)[:,None]*b[i]) for i in range(len(P))])
def bounds(f,rx):return np.concatenate([np.asarray(m.vertices) for n,m in O._load(f) if re.search(rx,n)])
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def cone(Q,a,b,ra,rb,sq=(1,1,1)):
    s=np.array(sq);a=np.array(a);b=np.array(b);q=(Q-a)*s;d=(b-a)*s;h=np.clip((q@d)/(d@d),0,1);return np.linalg.norm(q-h[...,None]*d,axis=-1)-(ra+(rb-ra)*h)
def ell(Q,c,r):r=np.array(r);q=(Q-np.array(c))/r;l=np.linalg.norm(q,axis=-1);return (l-1)*r.min()
def mesh(f,lo,hi,st):
    lo=np.array(lo,float);hi=np.array(hi,float);n=np.ceil((hi-lo)/st).astype(int);g=np.stack(np.meshgrid(*[lo[i]+np.arange(n[i])*st for i in range(3)],indexing='ij'),-1);v,F,_,_=marching_cubes(f(g).astype(np.float32),0,spacing=(st,)*3);m=trimesh.Trimesh(v+lo,F[:,::-1],process=True)
    if m.volume<0:m.invert()
    return m
# ---------------------------------------------------------------- neck landmarks from the real meshes
cr=bounds('larynx','cricoid');Y0=cr[:,1].min();tr=bounds('trachea','tracheal_cart');k=(tr[:,1]>Y0-.03)&(tr[:,1]<Y0);TX=tr[k][:,0].mean()
def zfr(y):k=np.abs(tr[:,1]-y)<.004;return tr[k][:,2].max() if k.any() else tr[tr[:,1]>Y0-.01][:,2].max()
Z1=zfr(Y0-.004);Z2=zfr(Y0-.018);Z3=zfr(Y0-.032)
THY=hx('24060e 460e18 6e1a22 94302c b64a3c d06a52 e48a6c f2ac8a facdb0 ffe8d8 ffffff')
def gland(Q):
    o=None
    for s in(1,-1):
        L=lambda x,y,z:(TX+s*x,Y0+y,z)
        a=cone(Q,L(.0190,-.024,Z3-.004),L(.0185,-.006,Z1-.010),.0098,.0112,(1,1,1.05));b=cone(Q,L(.0185,-.006,Z1-.010),L(.0228,.028+(.003 if s<0 else 0),Z1-.016),.0112,.0030,(1,1,1.05));q=smin(a,b,.006);o=q if o is None else np.minimum(o,q)
    i=cone(Q,(TX-.012,Y0-.0165,Z2+.0005),(TX+.012,Y0-.0160,Z2+.0005),.0052,.0052,(1,.70,1.25));p=cone(Q,(TX-.004,Y0-.012,Z2+.0015),(TX-.0055,Y0+.004,Z1+.002),.0030,.0010);o=smin(o,i,.0075);o=smin(o,p,.004)
    P=Q.reshape(-1,3);n=(VN(P,210,4)*.00055+VN(P,480,9)*.00028).reshape(o.shape);return o+n
NC=(TX+.0215,Y0-.020)
def nod(Q,g):
    r=.0112*g;c=np.array([NC[0],NC[1],Z3+.0045+.002*g]);P=Q.reshape(-1,3);return ell(Q,c,(r,r*1.06,r*.92))+(VN(P,300,12)*.0006*g+VN(P,620,3)*.00022).reshape(Q.shape[:-1])
def drape_(I,pts,r0,r1,off=.0002,n=40):
    """lay a 2-D course onto the gland surface"""
    p=spl([(x,y,0) for x,y in pts],n);O_=p.copy();O_[:,2]=.2;h=I.intersects_location(O_,np.tile([0,0,-1.],(n,1)),multiple_hits=False);z=np.full(n,np.nan);z[h[1]]=h[0][:,2];ok=~np.isnan(z)
    if ok.sum()<4:return None
    z=np.interp(np.arange(n),np.flatnonzero(ok),z[ok]);z=gaussian_filter(z,1.2);p[:,2]=z+off;return tube(p,np.linspace(r0,r1,n),9)
def thyroid():
    m=mesh(gland,(TX-.040,Y0-.042,.0),(TX+.040,Y0+.040,.075),.0009);trimesh.smoothing.filter_laplacian(m,lamb=.4,iterations=2);reg('thy',m)
    from trimesh.ray.ray_pyembree import RayMeshIntersector as RI
    neck=trimesh.util.concatenate([m]+[g for n,g in O._load('trachea')]+[g for n,g in O._load('larynx') if re.search('thyroid|cric',n)]);I=RI(neck);AR=[];VE=[];r=np.random.default_rng(5)
    for s in(1,-1):
        L=lambda x,y:(TX+s*x,Y0+y);AR+=[([L(.030,.052),L(.026,.036),L(.0222,.022),L(.0195,.008),L(.0165,-.004),L(.012,-.0125),L(.004,-.0125)],.00125,.0004),([L(.0210,.015),L(.0245,.006),L(.0262,-.004),L(.0250,-.014)],.0008,.0003),([L(.0185,.004),L(.0215,-.004),L(.0205,-.014),L(.0225,-.022)],.0007,.0003),([L(.0165,-.004),L(.0140,-.012),L(.0165,-.021),L(.0150,-.029)],.0006,.0003)]
        VE+=[([L(.0235,.022),L(.0235,.010),L(.0225,.000),L(.0235,-.010),L(.0195,-.020),L(.0165,-.030)],.0009,.0006),([L(.008,-.019),L(.0085,-.027),L(.0065,-.040),L(.0075,-.056)],.0011,.0016),([L(.0165,-.030),L(.0125,-.040),L(.0085,-.050)],.0009,.0012),([L(.0125,-.006),L(.0175,-.0085),L(.0235,-.010)],.0005,.0008),([L(.014,-.016),L(.0095,-.020),L(.002,-.018)],.0004,.0006)]
        for _ in range(0):
            x,y=r.uniform(.013,.026),r.uniform(-.028,.014);a=r.uniform(0,6.3);(AR if r.random()<.5 else VE).append(([L(x,y),L(x+.0025*np.cos(a),y+.003*np.sin(a)),L(x+.0045*np.cos(a+.5),y+.005*np.sin(a+.5))],.0004,.00022))
    mk=lambda C:trimesh.util.concatenate([q for q in(drape_(I,*c) for c in C) if q is not None]);reg('tar',mk(AR));reg('tve',mk(VE))
    zb=Z1-.024;ca=lambda s:tube(spl([(TX+s*.027,Y0-.095,zb-.004),(TX+s*.0335,Y0-.03,zb),(TX+s*.0355,Y0+.02,zb),(TX+s*.037,Y0+.10,zb)],50),.0050,20);jv=lambda s:tube(spl([(TX+s*.040,Y0-.095,zb-.004),(TX+s*.0445,Y0-.03,zb+.001),(TX+s*.0465,Y0+.02,zb),(TX+s*.048,Y0+.10,zb-.002)],50),.0066+.0006*np.sin(np.linspace(0,14,50)),20)
    reg('car',trimesh.util.concatenate([ca(1),ca(-1)]));reg('jug',trimesh.util.concatenate([jv(1),jv(-1)]))
LAY=lambda extra=():[('jug','.','vein','smooth'),('car','.','artery','smooth'),('trachea','.','cart','cartilage'),('larynx','.','cart','cartilage'),('thy','.',THY,'lobe'),('tve','.','vein','x'),('tar','.','artery','x')]+list(extra)
SC=2600.
CAM=lambda sc=SC,cy=Y0-.004,cx=TX,yaw=0,w=300,h=520,aon=18:dict(ext=h/sc,cen=(cx,cy,Z1),w=w,h=h,yaw=yaw,pitch=0,aol=.02,aon=aon,edge=.004)
NOD=hx('1c0814 3a1024 5e1c30 84303c a84a48 c86a58 e0906e f0b48e fad6b6 ffeedc ffffff')
def bneck(aon=18):
    thyroid();o=[]
    for i in range(8):
        g=i/7
        if i:
            mm=mesh(lambda Q:nod(Q,g),(NC[0]-.015,NC[1]-.016,Z3-.012),(NC[0]+.015,NC[1]+.016,Z3+.022),.0007);reg('nod',mm)
        d=sprite(LAY([('nod','.',NOD,'lobe')] if i else ()),**CAM(aon=aon));o.append(KEEP(d));px=lambda q:tuple(float(a) for a in d['pix'](np.array(q)))
        if i==0:pt=dict(nod=px((NC[0],NC[1],Z3)),isth=px((TX,Y0-.016,Z2)),topL=px((TX-.0225,Y0+.024,Z1)),topR=px((TX+.0225,Y0+.022,Z1)),lar=px((TX,Y0+.03,Z1)),car=px((TX-.0345,Y0,Z1)),car2=px((TX+.0345,Y0,Z1)),lobeL=px((TX-.019,Y0-.008,Z1)))
    dump('neck',dict(f=o,pt=pt));print(pt);show([o[0],o[4],o[7]],A_+'../p.png',k=1.6 if 0 else 2)
def bsmall():
    """six small glands with lumps in other places, for the row of ten; and the neck for the see-through woman"""
    thyroid();o=[]
    r=np.random.default_rng(3);PL=[(.021,-.018,.9),(-.021,-.012,.75),(.0195,.002,.7),(-.020,-.024,.85),(.0205,-.004,.8),(-.0195,.004,.8),(.022,-.010,.95),(-.022,-.019,.65),(.020,-.026,.7),(-.0205,-.006,.95)]
    for x,y,g in PL:
        c=np.array([TX+x,Y0+y,(Z3 if y<-.012 else Z1-.003)+.004]);R=.0100*g;mm=mesh(lambda Q:ell(Q,c,(R,R*1.05,R*.95))+(VN(Q.reshape(-1,3),300,12)*.0005).reshape(Q.shape[:-1]),c-.014,c+.014,.0008);reg('nod',mm)
        kw=CAM(1250.,Y0-.002,aon=12,w=104,h=112);kw['edge']=.006;d=sprite(LAY([('nod','.',NOD,'lobe')])[2:],**kw);o.append(KEEP(d))
    dump('ten',o);show(o,A_+'../p.png',k=2)
B=dict(neck=bneck,ten=bsmall)
if __name__=='__main__':
    print('marks',TX,Y0,Z1,Z2,Z3)
    for k in sys.argv[1:]:B[k]()
