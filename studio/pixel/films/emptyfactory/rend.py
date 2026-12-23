"""small ray-traced renderer that keeps value / palette-id / material maps, so colour is chosen live in the film"""
import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/mesh')
import os,numpy as np,cv2,trimesh,pickle
from trimesh.ray.ray_pyembree import RayMeshIntersector
from scipy.ndimage import gaussian_filter as gf
OUT='/home/claude/px/vid/emptyfactory/a/'
W,H=300,520
hx=lambda s:np.array([[int(c[i:i+2],16) for i in(0,2,4)] for c in s.split()],float)
B8=np.array([[0,32,8,40,2,34,10,42],[48,16,56,24,50,18,58,26],[12,44,4,36,14,46,6,38],[60,28,52,20,62,30,54,22],[3,35,11,43,1,33,9,41],[51,19,59,27,49,17,57,25],[15,47,7,39,13,45,5,37],[63,31,55,23,61,29,53,21]])/64.-.5
def vn(p,f,seed=0):
    r=np.random.default_rng(seed);T=r.random((32,32,32));q=p*f;i=np.floor(q).astype(int);u=q-i;u=u*u*(3-2*u);o=0
    for a in(0,1):
        for b in(0,1):
            for c in(0,1):o=o+T[(i[...,0]+a)%32,(i[...,1]+b)%32,(i[...,2]+c)%32]*np.where(a,u[...,0],1-u[...,0])*np.where(b,u[...,1],1-u[...,1])*np.where(c,u[...,2],1-u[...,2])
    return o*2-1
def ss(t,a,b):k=np.clip((t-a)/(b-a),0,1);return k*k*(3-2*k)
def rot(yaw,pitch,roll=0):
    y,p,r=np.radians([yaw,pitch,roll]);return np.array([[np.cos(r),-np.sin(r),0],[np.sin(r),np.cos(r),0],[0,0,1]])@np.array([[1,0,0],[0,np.cos(p),-np.sin(p)],[0,np.sin(p),np.cos(p)]])@np.array([[np.cos(y),0,np.sin(y)],[0,1,0],[-np.sin(y),0,np.cos(y)]])
class Scene:
    """collect meshes: verts (canvas px: x right, y DOWN, z to viewer), faces, attrs (n,k), part id"""
    def __init__(s):s.V=[];s.F=[];s.A=[];s.M=[];s.o=0
    def add(s,V,F,A,mid):
        V=np.asarray(V,float);s.V.append(V);s.F.append(np.asarray(F)+s.o);s.A.append(np.asarray(A,float));s.M.append(np.full(len(F),mid));s.o+=len(V)
    def grid(s,P,A,mid):
        """P (n,m,3) A (n,m,k)"""
        n,m=P.shape[:2];i=np.arange(n*m).reshape(n,m);a,b,c,d=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel();s.add(P.reshape(-1,3),np.concatenate([np.stack([a,b,c],1),np.stack([b,d,c],1)]),A.reshape(n*m,-1),mid)
    def tube(s,C,r,mid,at=0.,k=10,ends=True):
        C=np.asarray(C,float);n=len(C);T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;r=np.broadcast_to(r,(n,));up=np.array([0,0,1.]);a=np.cross(T,up);a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;b=np.cross(T,a);th=np.linspace(0,2*np.pi,k+1);P=C[:,None]+(np.cos(th)[None,:,None]*a[:,None]+np.sin(th)[None,:,None]*b[:,None])*r[:,None,None]
        A=np.zeros((n,k+1,4));L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))];A[...,0]=L[:,None];A[...,1]=th[None];A[...,2]=at;s.grid(P,A,mid)
    def cast(s,R=np.eye(3),c=(150,260,0),w=W,h=H,aon=20,aol=30,seed=0,sel=None,scale=1.):
        V=np.concatenate(s.V);F=np.concatenate(s.F);A=np.concatenate(s.A);M=np.concatenate(s.M)
        if sel is not None:k=np.isin(M,sel);F=F[k];M=M[k]
        c=np.array(c,float);Q=(V-c)*np.array([1,-1,1]);Q=Q@R.T*scale;m=trimesh.Trimesh(Q,F,process=False);I=RayMeshIntersector(m);X,Y=np.meshgrid(np.arange(w)+.5-w/2,-(np.arange(h)+.5-h/2));zt=Q[:,2].max()+10
        O=np.stack([X.ravel(),Y.ravel(),np.full(X.size,zt)],1);D=np.tile([0,0,-1.],(len(O),1));tri=I.intersects_first(O,D);hit=np.flatnonzero(tri>=0);f=F[tri[hit]];a,b,cc=Q[f[:,0]],Q[f[:,1]],Q[f[:,2]];n=np.cross(b-a,cc-a);d=np.einsum('ij,ij->i',a-O[hit],n)/(-n[:,2]+1e-12*(n[:,2]==0));p=O[hit]+D[hit]*d[:,None]
        bc=np.clip(np.nan_to_num(trimesh.triangles.points_to_barycentric(np.stack([a,b,cc],1),p),nan=.33),0,1);bc/=bc.sum(1,keepdims=True)
        nn=(m.vertex_normals[f]*bc[...,None]).sum(1);nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9;nn[nn[:,2]<0]*=-1
        att=(A[f]*bc[...,None]).sum(1);r=np.random.default_rng(seed);ac=np.zeros(len(p))
        for i in range(aon):
            d=r.standard_normal((len(p),3));d/=np.linalg.norm(d,axis=1,keepdims=True);d=d+nn;d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9
            if aol is None:ac+=I.intersects_first(p+nn*.4,d)<0
            else:
                t=I.intersects_first(p+nn*.4,d);g=t>=0;tt=np.full(len(p),1e9);q=F[t[g]];pa=Q[q[:,0]];na=np.cross(Q[q[:,1]]-pa,Q[q[:,2]]-pa);den=np.einsum('ij,ij->i',na,d[g]);tt[g]=np.abs(np.einsum('ij,ij->i',pa-p[g],na)/np.where(np.abs(den)<1e-9,1e-9,den));ac+=np.clip(tt/aol,0,1)
        ac/=max(1,aon);o=dict(m=np.zeros(w*h,bool),part=np.full(w*h,-1),N=np.zeros((w*h,3)),P=np.zeros((w*h,3)),A=np.zeros((w*h,A.shape[1])),ao=np.zeros(w*h));o['m'][hit]=True;o['part'][hit]=M[tri[hit]];o['N'][hit]=nn;o['P'][hit]=p;o['A'][hit]=att;o['ao'][hit]=ac
        return {k:v.reshape(h,w,*v.shape[1:]) for k,v in o.items()}
LK=np.array([-.48,.60,.64]);LK/=np.linalg.norm(LK);HH=LK+np.array([0,0,1]);HH/=np.linalg.norm(HH)
def light(N,ao,ht=None,gloss=.3,amb=.12,dif=.56):
    N2=N.copy()
    if ht is not None:gy,gx=np.gradient(gf(ht,.45));N2[...,0]-=gx;N2[...,1]+=gy;N2/=np.linalg.norm(N2,axis=-1,keepdims=True)+1e-9
    df=np.clip(N2@LK,0,1);sp=np.clip(N2@HH,0,1);rim=np.clip(1-N[...,2],0,1)**2.2*np.clip(N2@np.array([.85,-.1,-.2])+.25,0,1);return .05+dif*df*(.30+.70*ao)+amb*ao+.16*rim+gloss*sp**55+.05*sp**12
def edges(P,m,th):
    z=np.where(m,P[...,2],-999);e=np.zeros(m.shape,bool)
    for d in((0,1),(1,0),(0,-1),(-1,0)):e|=m&(np.roll(z,d,(0,1))-z>th)
    return e
def color(pid,v,PAL,bay=.75):
    h,w=pid.shape;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];im=np.zeros((h,w,3))
    for i,p in PAL.items():
        k=pid==i
        if k.any():im[k]=p[np.clip(np.floor(np.clip(v[k],0,.999)*len(p)+b[k]*bay),0,len(p)-1).astype(int)]
    return im.astype(np.uint8)
