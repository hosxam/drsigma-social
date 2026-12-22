import numpy as np, trimesh, cv2
from trimesh.ray.ray_pyembree import RayMeshIntersector
def load(f):
    s=trimesh.load(f,process=False);out=[]
    if isinstance(s,trimesh.Trimesh):return [('m',s)]
    for n in s.graph.nodes_geometry:
        T,g=s.graph[n];m=s.geometry[g].copy();m.apply_transform(T);out.append((n,m))
    return out
def cast(m,R,c,ext,w,h):
    """ortho render looking down -z after rotation R; returns tri,normal(smooth),pos"""
    V=(np.asarray(m.vertices)-c)@R.T;mm=trimesh.Trimesh(V,m.faces,process=False);I=RayMeshIntersector(mm)
    s=h/ext;X,Y=np.meshgrid((np.arange(w)+.5-w/2)/s,-(np.arange(h)+.5-h/2)/s);O=np.stack([X.ravel(),Y.ravel(),np.full(X.size,V[:,2].max()+1.)],1);D=np.tile([0,0,-1.],(len(O),1))
    tri=I.intersects_first(O,D);hit=tri>=0;P=np.zeros((len(O),3));N=np.zeros((len(O),3))
    a,b,cc=[mm.vertices[mm.faces[tri[hit]][:,i]] for i in range(3)];fn=np.cross(b-a,cc-a);d=np.einsum('ij,ij->i',a-O[hit],fn)/(fn[:,2]*-1-1e-12);p=O[hit]+D[hit]*d[:,None];P[hit]=p
    bc=trimesh.triangles.points_to_barycentric(np.stack([a,b,cc],1),p);bc=np.clip(np.nan_to_num(bc,nan=.33),0,1);vn=mm.vertex_normals[mm.faces[tri[hit]]];n=(vn*bc[...,None]).sum(1);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9;n[n[:,2]<0]*=-1;N[hit]=n
    return I,tri.reshape(h,w),N.reshape(h,w,3),P.reshape(h,w,3)
def ao(I,tri,N,P,L,n=48,seed=0):
    r=np.random.default_rng(seed);h,w=tri.shape;k=np.flatnonzero(tri.ravel()>=0);p=P.reshape(-1,3)[k];nn=N.reshape(-1,3)[k];acc=np.zeros(len(k))
    for i in range(n):
        d=r.standard_normal((len(k),3));d/=np.linalg.norm(d,axis=1,keepdims=True);d=d+nn;d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9;t=I.intersects_first(p+nn*L*.01,d);acc+=t<0
    o=np.zeros(h*w);o[k]=acc/n;return o.reshape(h,w)
