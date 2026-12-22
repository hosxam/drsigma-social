import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O, trimesh, time
L='/home/claude/px/vid/epidural/assets_local/'
def sv(n,d):pickle.dump({k:v for k,v in d.items() if k!='pix'},open(L+n+'.pkl','wb'))
HAIR=hx('0c0a10 161218 221a20 32262a 443438 5a484a 74605e 8e7a76 a89690 c0b0a8 d8ccc4')
t0=time.time()
def tk(s):print(s,round(time.time()-t0,1),flush=True)
# ---- skull vault, dura and middle meningeal artery built from the real brain
bp=[(n,m) for n,m in O._load('brain')];V=np.concatenate([np.asarray(m.vertices) for n,m in bp])
h=trimesh.convex.convex_hull(V[::3]);
import scipy.spatial as ss_
c0=np.array([0,.832,0.]);u=np.asarray(trimesh.creation.icosphere(subdivisions=6).vertices);tri=trimesh.creation.icosphere(subdivisions=6)
def radial(H_,off):
    # radius of convex hull along each direction
    n=H_.face_normals;d=np.einsum('ij,ij->i',n,H_.triangles_center-c0);r=np.concatenate([(lambda k:np.where(k>1e-6,d[None]/np.maximum(k,1e-6),9).min(1))(q@n.T) for q in np.array_split(u,60)]);return r+off
r=radial(h,0)
adj=trimesh.graph.vertex_adjacency_graph(tri);nb=tri.vertex_neighbors
import scipy.sparse as sp
I_=np.concatenate([[i]*len(q) for i,q in enumerate(nb)]);J_=np.concatenate(nb);S_=sp.csr_matrix((np.ones(len(I_)),(I_,J_)),(len(u),len(u)));S_=sp.diags(1/np.asarray(S_.sum(1)).ravel())@S_
for _ in range(14):r=np.maximum(r,S_@r*.5+r*.5)
for _ in range(20):r=S_@r
def surf(off,tmp=0.):
    p=c0+u*r[:,None];g=np.exp(-(((p[:,1]-.835)/.022)**2+((p[:,2]-.028)/.026)**2))*(np.abs(u[:,0])>.3)
    return trimesh.Trimesh(c0+u*(r+off-tmp*g)[:,None],tri.faces,process=False)
inner=surf(.0015);outer=surf(.0085,.004);O._C['vin']=[('dura',inner)];O._C['vout']=[('vault',outer)]
pickle.dump((np.asarray(inner.vertices),np.asarray(outer.vertices),np.asarray(tri.faces)),open(L+'vault.pkl','wb'));tk('vault')
R_=lambda y,z,o:_on(y,z,o)
def _on(y,z,o,side=-1):
    # point on inner surface at given y,z on his right side
    q=np.asarray(inner.vertices);k=np.flatnonzero(q[:,0]*side>.01);d=(q[k,1]-y)**2+(q[k,2]-z)**2;i=k[np.argsort(d)[:6]];w=1/(d[np.argsort(d)[:6]]+1e-8);p=(q[i]*w[:,None]).sum(0)/w.sum();n=p-c0;return p+n/np.linalg.norm(n)*o
def tube(P,ra,rb,n=10):
    P=np.array(P);k=len(P);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;v=[];f=[]
    for i in range(k):
        a=np.cross(T[i],[.3,.2,1]);a/=np.linalg.norm(a)+1e-9;b=np.cross(T[i],a);R=ra+(rb-ra)*i/(k-1)
        for j in range(n):t=2*np.pi*j/n;v.append(P[i]+R*(np.cos(t)*a+np.sin(t)*b))
    for i in range(k-1):
        for j in range(n):a,b=i*n+j,i*n+(j+1)%n;f+=[(a,b,a+n),(b,b+n,a+n)]
    return trimesh.Trimesh(np.array(v),np.array(f),process=False)
from scipy.interpolate import splprep,splev
def path(p,n=60,o=.0007):
    tc,_=splprep(np.array(p).T,s=0,k=min(3,len(p)-1));y,z=splev(np.linspace(0,1,n),tc);return [_on(a,b,o) for a,b in zip(y,z)]
A=dict(stem=([(.792,.006),(.802,.014),(.812,.020),(.820,.022)],.0021,.0019),front=([(.820,.022),(.830,.028),(.842,.031),(.856,.029),(.870,.022),(.884,.014)],.0018,.0009),f2=([(.842,.031),(.854,.042),(.866,.050),(.877,.054)],.0011,.0006),f3=([(.856,.029),(.868,.034),(.880,.036)],.0009,.0005),f4=([(.870,.022),(.880,.010),(.889,-.002)],.0009,.0005),post=([(.820,.022),(.826,.008),(.834,-.008),(.844,-.024),(.856,-.038),(.866,-.050)],.0016,.0008),p2=([(.834,-.008),(.848,-.010),(.862,-.016),(.876,-.024)],.0010,.0005),p3=([(.844,-.024),(.842,-.040),(.846,-.055)],.0009,.0005))
arts={k:path(p) for k,(p,a,b) in A.items()};O._C['mma']=[(k,tube(arts[k],A[k][1],A[k][2])) for k in A];pickle.dump(arts,open(L+'mma.pkl','wb'));tk('mma')
DURA=hx('2a1420 4a2834 6c4450 8c626a a88088 c09c9e d4b6b2 e4ccc6 f0dfd8 f8eee8 ffffff')
SD=dict(w=300,h=470,ext=470/1200,cen=(0,.815-55/1200,0.),yaw=76,pitch=3)
P_['hair']=HAIR
if 'side' in sys.argv or len(sys.argv)<2:
    sv('side_skin',sprite([('skinm','.','skin','skin'),('hair','.',HAIR,'smooth'),('brow','.',HAIR,'smooth')],**SD));tk('ss')
    sv('side_bone',sprite([('vout','.','bone','bone')],**SD));tk('sb')
    sv('side_dura',sprite([('vin','.',DURA,'wet'),('mma','.','artery','tube')],**SD));tk('sd')
    sv('side_brain',sprite([('brain','.','brain','brain')],**SD));tk('sbr')
if "front" in sys.argv:
    sv('bust',sprite([('skinm','.','skin','skin'),('hair','.',HAIR,'smooth'),('brow','.',HAIR,'smooth')],w=360,h=560,ext=.509,cen=(0,.70,0.),yaw=0,pitch=2));tk('bust')
    sv('face',sprite([('skinm','.','skin','skin'),('hair','.',HAIR,'smooth')],w=300,h=520,ext=.2737,cen=(0,.80,0.),yaw=0,pitch=2));tk('face')
