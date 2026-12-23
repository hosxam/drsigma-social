"""raw ray-traced layers: shading value, part, rest position; colour is put on later"""
import sys;sys.path[:0]=['/home/claude/px/vid/tightring','/home/claude/px/mesh']
import organ as O
from organ import *
OUT='/home/claude/px/vid/tightring/'
def raw(parts,w,h,ext,cen,yaw=0,pitch=0,roll=0,aon=14,aol=.05,edge=.0045,k3=1.,R=None):
    """parts: (name,mesh,style[,rest vertices]); k3 scales the surface noise (1 = metres, body size)"""
    V=[];V0=[];F=[];M=[];o=0
    for i,p in enumerate(parts):
        m=p[1];v=np.asarray(m.vertices,float);V.append(v);V0.append(np.asarray(p[3],float) if len(p)>3 else v);F.append(np.asarray(m.faces)+o);M.append(np.full(len(m.faces),i));o+=len(v)
    V=np.concatenate(V);V0=np.concatenate(V0);F=np.concatenate(F);M=np.concatenate(M);R=nview(yaw,pitch,roll) if R is None else R;c=np.array(cen,float)
    I,t,N,P=cast(trimesh.Trimesh(V,F,process=False),R,c,ext,w,h);H=t>=0;mt=np.where(H,M[t],-1);X=P@R+c;s=h/ext;ac=ao(I,t,N,P,aol,aon,0)
    X0=np.zeros_like(X);f=F[t[H]];b=np.clip(np.nan_to_num(trimesh.triangles.points_to_barycentric(V[f],X[H]),nan=.33),0,1);X0[H]=(V0[f]*b[...,None]).sum(1)
    Q=X0*k3;nz=vn(Q,300,21);n1=vn(Q,120,3);n2=vn(Q,520,17);ht=np.zeros((h,w));tint=np.zeros((h,w));gl=np.zeros((h,w))
    for i,p in enumerate(parts):
        k=mt==i;st=p[2]
        if not k.any():continue
        q={'smooth':.00006*nz,'wet':.00012*nz+.00008*n1,'cloth':.00010*n2+.00012*nz,'skin':.00005*n2,'gut':.00016*nz+.00006*n2,'musc':.00005*nz}.get(st,0*nz)
        ht=np.where(k,q/k3,ht)
        if st in('gut','wet'):tint+=k*.03*n1
    gy,gx=np.gradient(gaussian_filter(ht,.45));N2=N.copy();N2[...,0]-=gx*s;N2[...,1]+=gy*s;N2/=np.linalg.norm(N2,axis=-1,keepdims=True)+1e-9
    Lk=np.array([-.48,.60,.64]);Lk/=np.linalg.norm(Lk);Hh=Lk+np.array([0,0,1]);Hh/=np.linalg.norm(Hh);df=np.clip(N2@Lk,0,1);sp=np.clip(N2@Hh,0,1);rim=np.clip(1-N[...,2],0,1)**2.2*np.clip(N2@np.array([.85,-.1,-.2])+.25,0,1)
    for i,p in enumerate(parts):gl=np.where(mt==i,{'cloth':.02,'skin':.08,'musc':.12,'x':.05}.get(p[2],.34)*sp**60+.05*sp**12,gl)
    v=.07+.56*df*(.30+.70*ac)+.12*ac+.20*rim+gl+tint;z=np.where(H,P[...,2],-9);e=np.zeros((h,w),bool)
    for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):e|=H&(np.roll(z,(dy,dx),(0,1))-z>edge*ext/.2367)
    e|=H&~(cv2.erode(H.astype(np.uint8),np.ones((3,3)),borderValue=1)>0)
    def pix(q):q=(np.asarray(q,float)-c)@R.T;return q[...,0]*s+w/2,h/2-q[...,1]*s
    return dict(v=np.where(H,v,0).astype(np.float32),pid=mt.astype(np.int8),m=H,e=e,X0=X0.astype(np.float32),X=X.astype(np.float32),z=z.astype(np.float32),names=[p[0] for p in parts],pix=pix,view=dict(R=R,c=c,s=s,w=w,h=h))
def bb(h,w):return np.tile(B8,(h//8+1,w//8+1))[:h,:w]
def col(d,pals,line=(20,3,10),k=.75):
    h,w=d['m'].shape;b=bb(h,w);im=np.zeros((h,w,3))
    for i,p in enumerate(pals):q=d['pid']==i;im[q]=p[np.clip(np.floor(np.clip(d['v'],0,.999)*len(p)+b*k),0,len(p)-1).astype(int)][q]
    im[d['e']]=line;return np.clip(im,0,255).astype(np.uint8)
def tube(pts,r,n=20,cap=True,sq=None):
    """swept tube; r scalar or per point; sq = per point (side,up) squash"""
    P=np.asarray(pts,float);m=len(P);r=np.broadcast_to(r,(m,)).astype(float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-12;U=np.zeros_like(P);u=np.cross(T[0],[0,0,1.]);u=u if np.linalg.norm(u)>.1 else np.cross(T[0],[0,1.,0]);u/=np.linalg.norm(u)
    for i in range(m):u=u-T[i]*(u@T[i]);u/=np.linalg.norm(u)+1e-12;U[i]=u
    W_=np.cross(T,U);a=np.linspace(0,2*np.pi,n,endpoint=False);V=(P[:,None]+r[:,None,None]*(np.cos(a)[None,:,None]*U[:,None]*(1 if sq is None else sq[0][:,None,None])+np.sin(a)[None,:,None]*W_[:,None]*(1 if sq is None else sq[1][:,None,None]))).reshape(-1,3)
    i,j=np.meshgrid(np.arange(m-1),np.arange(n),indexing='ij');q=i*n+j;q2=i*n+(j+1)%n;F=np.concatenate([np.stack([q,q2,q+n],-1).reshape(-1,3),np.stack([q2,q2+n,q+n],-1).reshape(-1,3)]);L=len(V)
    if cap:V=np.concatenate([V,P[[0,-1]]]);j=np.arange(n);F=np.concatenate([F,np.stack([np.full(n,L),(j+1)%n,j],1),np.stack([np.full(n,L+1),j+(m-1)*n,(j+1)%n+(m-1)*n],1)])
    M=trimesh.Trimesh(V,F,process=False);return M
