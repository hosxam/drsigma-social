"""simulated ankle film: path integral of a voxel model (cortex, spongy bone, growth plates, soft tissue)"""
from legskin import *
import time;t0=time.time()
g=.00055;YAW=np.radians(-13);c0=np.array([.243,0,.0]);R=np.array([[np.cos(YAW),0,np.sin(YAW)],[0,1,0],[-np.sin(YAW),0,np.cos(YAW)]])
rt=lambda v:(np.asarray(v)-c0)@R.T
LO=np.array([-.066,-.905]);NX,NY=240,400
o=pickle.load(open(A_+'bones.pkl','rb'));sk=mhleg()
from trimesh.ray.ray_pyembree import RayMeshIntersector
def thick(m):
    v=rt(m.vertices);I=RayMeshIntersector(trimesh.Trimesh(v,m.faces,process=False));x=LO[0]+g*(np.arange(NX)+.5);y=LO[1]+g*(np.arange(NY)+.5);X,Y=np.meshgrid(x,y,indexing='ij');O_=np.stack([X.ravel(),Y.ravel(),np.full(X.size,-.5)],1);loc,ri,_=I.intersects_location(O_,np.tile([0,0,1.],(len(O_),1)),multiple_hits=True);r=np.zeros(NX*NY)
    od=np.lexsort((loc[:,2],ri));ri=ri[od];z=loc[od,2];i=0
    st=np.r_[0,np.flatnonzero(np.diff(ri))+1,len(ri)]
    for a,b in zip(st[:-1],st[1:]):
        q=z[a:b];n=len(q)//2*2;r[ri[a]]=(q[1:n:2]-q[0:n:2]).sum()
    return r.reshape(NX,NY)
soft=thick(sk);soft=np.array(cv2.medianBlur(soft.astype(np.float32),5));print('soft',time.time()-t0,flush=True)
def bone(m,yf=None,th=0,shaft=False,tc=.0010):
    v=rt(m.vertices);lo=np.maximum(v.min(0)-.003,[LO[0],LO[1],-9]);hi=np.minimum(v.max(0)+.003,[LO[0]+g*NX,LO[1]+g*NY,9]);i0=np.maximum(0,np.floor((lo[:2]-LO)/g).astype(int));lo=np.array([*(LO+i0*g),lo[2]])
    I,d,lo,n=vol(trimesh.Trimesh(v,m.faces,process=False),lo,hi,g);X=np.stack(np.meshgrid(*[lo[i]+g*np.arange(n[i]) for i in range(3)],indexing='ij'),-1);W=X@R+c0;y=W[...,1]
    tk=np.full(y.shape,tc)
    if shaft:tk=np.interp(y,[-.79,-.77,-.745,-.70,-.66],[.0010,.0012,.0024,.0038,.0046])
    e=-d;c=np.clip((tk-e)/g+.5,0,1)*(e>0);s=(e>0)*(1-c)
    tb=.23+.10*vn(X*np.array([1,.35,1]),420,3)+.06*vn(X*np.array([1,.5,1]),800,5)
    if shaft:tb=tb*np.interp(y,[-.79,-.755,-.72],[1.1,.8,.32])
    mu=c*1.0+s*tb
    if yf is not None:
        q=y-yf(W[...,0],W[...,2]);p=np.clip((th/2-np.abs(q))/g+.5,0,1);line=np.exp(-((q-th/2-.0005)/.0006)**2)*.42+np.exp(-((q+th/2+.0005)/.0006)**2)*.30;mu=np.where(e>0,mu+line,mu)*(1-.93*p)
    r=np.zeros((NX,NY));P=mu.sum(2)*g;a,b=i0;w,h=min(P.shape[0],NX-a),min(P.shape[1],NY-b);r[a:a+w,b:b+h]=P[:w,:h];return r
B=bone(TIB,ytib,.0021,True);print('tib',time.time()-t0,flush=True);B+=bone(FIB,yfib,.0018,True,.0010);print('fib',time.time()-t0,flush=True)
for n,m in o['foot'].items():B+=bone(m,tc=.0009)*(1. if n in('talus',) else .85)
print('foot',time.time()-t0,flush=True)
pickle.dump(dict(B=B[:,::-1].T,S=soft[:,::-1].T,g=g,LO=LO),open(A_+'xr0.pkl','wb'))
