"""geometry: aortic root axis from the real mesh; three cusps fitted into its ring; opening k, chalk c"""
import sys;sys.path.insert(0,'/home/claude/px/mesh');sys.path.insert(0,'/home/claude/px/vid/thumbhose')
import hcut
from hcut import *
ME='/home/claude/px/vid/thumbhose/'
ROOT=[m for n,m in organ._load(H2) if 'aortic_valve' in n][0]
LV=[m for n,m in organ._load(H2) if n.endswith('left_ventricle')][0]
def loops(m):
    e=m.edges_sorted;u,i,c=np.unique(e,axis=0,return_index=True,return_counts=True);b=u[c==1];import networkx as nx
    g=nx.Graph(b.tolist());return [np.array(sorted(q)) for q in nx.connected_components(g)]
def info():
    m=trimesh.Trimesh(ROOT.vertices,ROOT.faces,process=True);m.merge_vertices()
    for q in loops(m):
        P=m.vertices[q];c=P.mean(0);u,s,vt=np.linalg.svd(P-c);print(len(q),c.round(4),'r',np.linalg.norm(P-c,axis=1).mean().round(4),'n',vt[2].round(3),'flat',s.round(4))
if __name__=='__main__':info()
BT_=np.array([.01146,.4914,.0282]);TP=np.array([.0029,.5052,.0280]);AX_A=(TP-BT_)/np.linalg.norm(TP-BT_)      # valve axis, up into the aorta
ORG=BT_+AX_A*.0025                                                                            # ring level
_e1=np.cross(AX_A,[0,0,1.]);_e1/=np.linalg.norm(_e1);_e2=np.cross(AX_A,_e1)
def W3(r,th,z):return ORG+r[...,None]*(np.cos(th)[...,None]*_e1+np.sin(th)[...,None]*_e2)+z[...,None]*AX_A
def LOC(P):q=P-ORG;return q@_e1,q@_e2,q@AX_A
RA=.0101;HH=.0105;PH0=0.
def cusp(i,k,ch,g=.0,nu=61,nv=31,thin=None):
    """solid cusp i, opening k 0..1, chalk ch 0..1"""
    u=np.linspace(-1,1,nu)[:,None]*np.ones(nv);v=np.ones(nu)[:,None]*np.linspace(0,1,nv);tk=PH0+i*2*np.pi/3;s=np.abs(u)
    ta=tk+u*np.pi/3;ax,ay,az=RA*1.03*np.cos(ta),RA*1.03*np.sin(ta),HH*s**1.9
    tc=tk+np.sign(u)*np.pi/3;rc_=RA*.99*s;cx,cy=rc_*np.cos(tc),rc_*np.sin(tc);ro=RA*(.88+.11*s**4);ox,oy=ro*np.cos(ta),ro*np.sin(ta)
    cx=cx+g*np.cos(tk)*(1-s**3);cy=cy+g*np.sin(tk)*(1-s**3)
    fx,fy=lp_(cx,ox,k),lp_(cy,oy,k);fz=HH*(.78+.22*s**2)+k*.0006
    mx,my=.5*(ax+fx),.5*(ay+fy);b=(1-k);rr=np.hypot(mx,my)+1e-9;mx=mx+k*mx/rr*.0012*(1-s);my=my+k*my/rr*.0012*(1-s);mz=az+(fz-az)*lp_(.16,.5,k)
    q=lambda a,m,f:(1-v)**2*a+2*v*(1-v)*m+v*v*f
    X=np.stack([q(ax,mx,fx),q(ay,my,fy),q(az,mz,fz)],-1)
    N=np.cross(np.gradient(X,axis=0),np.gradient(X,axis=1));N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-12
    if N[nu//2,nv//2,2]*1.<0:N=-N
    if k>.6 and (N[nu//2,nv//2,:2]@np.array([np.cos(tk),np.sin(tk)]))<0:N=-N
    r=np.random.default_rng(40+i);nz=sum(np.sin(u*r.uniform(3,9)+v*r.uniform(3,9)+r.uniform(0,6)) for _ in range(5))/5
    th=(.00028+.00055*ch*(1+.6*nz)*np.clip((1-s)*4,.3,1)) if thin is None else thin+0*u
    T=X+N*th[...,None];Bm=X-N*(th*.6)[...,None];V=np.concatenate([T.reshape(-1,3),Bm.reshape(-1,3)]);n=nu*nv;F=[];id_=lambda a,b:a*nv+b
    for a in range(nu-1):
        for b_ in range(nv-1):
            p,q1,r1,s1=id_(a,b_),id_(a+1,b_),id_(a+1,b_+1),id_(a,b_+1);F+=[(p,q1,r1),(p,r1,s1),(n+p,n+r1,n+q1),(n+p,n+s1,n+r1)]
    rim=[id_(a,0) for a in range(nu)]+[id_(nu-1,b_) for b_ in range(1,nv)]+[id_(a,nv-1) for a in range(nu-2,-1,-1)]+[id_(0,b_) for b_ in range(nv-2,0,-1)]
    for a,b_ in zip(rim,rim[1:]+rim[:1]):F+=[(a,n+a,n+b_),(a,n+b_,b_)]
    w=lambda P:ORG+P[:,:1]*_e1+P[:,1:2]*_e2+P[:,2:]*AX_A
    m=trimesh.Trimesh(w(V),np.array(F),process=False);trimesh.repair.fix_normals(m)
    # chalk lumps ride on the aortic face
    C=[];r=np.random.default_rng(90+i)
    for j in range(34):
        uu=r.uniform(-.80,.80);vv=r.uniform(.12,.98) if j>6 else r.uniform(.8,.97);a=int((uu+1)/2*(nu-1));b_=int(vv*(nv-1));R=r.uniform(.0006,.00145)*np.clip(ch*1.6-r.uniform(0,.6),0,1)
        if R<.00012:continue
        sp=trimesh.creation.icosphere(subdivisions=2,radius=1.);sv=sp.vertices*(1+.22*np.sin(sp.vertices@r.normal(size=(3,3))*3.1).mean(1,keepdims=True))*R*np.array([1.25,1.1,.9]);C.append(trimesh.Trimesh(w(sv+X[a,b_]+N[a,b_]*th[a,b_]*.8),sp.faces,process=False))
    return m,(trimesh.util.concatenate(C) if C else None)
lp_=lambda a,b,k:a+(b-a)*k
def rootopen():
    """real root without the closed floor in its mouth"""
    v=ROOT.vertices;x,y,z=LOC(v);r=np.hypot(x,y);f=ROOT.faces;k=~(r[f].mean(1)<.0092);return trimesh.Trimesh(v,f[k],process=False)
def setvalve(k,ch,g=0.,name='lf'):
    L=[cusp(i,k,ch,g) for i in range(3)];organ._C[name]=[('leaf%d'%i,m) for i,(m,c) in enumerate(L)]+[('chalk%d'%i,c) for i,(m,c) in enumerate(L) if c is not None]
