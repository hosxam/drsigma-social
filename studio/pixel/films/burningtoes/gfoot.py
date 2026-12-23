import sys;sys.path.insert(0,'/home/claude/px/mesh')
import organ as O
from organ import *
from organ import _C
import trimesh
D_='/home/claude/px/vid/burningtoes/'
def mh():
    L=[l.split() for l in open('/home/claude/px/mesh/mh.obj')];V=np.array([[float(x) for x in l[1:4]] for l in L if l and l[0]=='v']);F=[];g=''
    for l in L:
        if not l:continue
        if l[0]=='g':g=l[1]
        if l[0]=='f' and g=='body':i=[int(q.split('/')[0])-1 for q in l[1:]];F+=[[i[0],i[k],i[k+1]] for k in range(1,len(i)-1)]
    F=np.array(F);h=np.ptp(V[np.unique(F),1]);V*=1.8/h;c=V[F].mean(1);k=(c[:,0]>0)&(c[:,1]<V[np.unique(F),1].min()+.62);m=trimesh.Trimesh(V,F[k],process=False);m.remove_unreferenced_vertices()
    v,f=trimesh.remesh.subdivide_loop(m.vertices,m.faces,2);return trimesh.Trimesh(v,f,process=False)
FT=mh();_C['foot']=[('foot',FT)];VF=np.asarray(FT.vertices)
MTP=np.array([.207,-.862,.132])
def swell(s):
    n=np.asarray(FT.vertex_normals)
    def f(v,name):
        if name!='foot':return v
        d=np.linalg.norm((v-MTP)*np.array([1,1,.85]),axis=1);w=np.exp(-(d/.036)**2);w2=np.exp(-(d/.075)**2);return v+n*(s*(.0095*w+.0035*w2))[:,None]
    return f
Rt=None
def cam(d,up=(0,0,1)):
    d=np.array(d,float);d/=np.linalg.norm(d);r=np.cross(up,d);r/=np.linalg.norm(r);return np.stack([r,np.cross(d,r),d])
VW1=(-1,.42,.22)
def shot(layers,R,w=300,h=520,ext=.40,cen=(.20,-.83,.075),**k):
    O.nview=lambda *a:R;return O.sprite(layers,w,h,ext=ext,cen=cen,**k)
def bed_mesh():
    n=90;X,Y=np.meshgrid(np.linspace(-.25,.75,n),np.linspace(-1.35,-.2,n));r=np.random.default_rng(2);z=gaussian_filter(r.standard_normal((n,n)),3);z/=z.std();u=.6*X+Y;Z=-.060+.0022*z+.0030*np.sin(u*46+2*z)*np.exp(-((X-.2)/.25)**2)-.004*np.exp(-(((X-.23)/.07)**2+((Y+.80)/.10)**2));V=np.stack([X,Y,Z],-1).reshape(-1,3);i=np.arange(n*n).reshape(n,n);a,b,c,d=[q.ravel() for q in(i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1])]
    return trimesh.Trimesh(V,np.concatenate([np.stack([a,b,c],1),np.stack([a,c,d],1)]),process=False)
_C['bed']=[('bed',bed_mesh())]
SKN=(P_['skin'].astype(float)*.62+P_['skindark']*.38).astype(np.uint8)
LIN=hx('0a1028 121c40 1c2c5a 2a4076 3c5892 5474ae 7492c6 96b0da b8cdea d8e6f6 ffffff')
SHT=hx('26304e 3a4a70 546892 7288b0 90a4c6 acbdd8 c4d2e6 d8e2f0 e8eef8 f6f8fc ffffff')
def flare(d,s,r0=.052):
    """repaint the skin round the joint: hot, tense, shiny"""
    P=d['P'].astype(float);k=np.array([n=='foot' for n in d['names']]+[False])[d['pid']];q=np.linalg.norm((P-MTP)*np.array([1,1,.8]),axis=-1);w=np.exp(-(q/r0)**2.6)*s*k;l=(d['im'].astype(float)@np.array([.3,.59,.11]))/255;bb=np.tile(B8+.5,(P.shape[0]//8+1,P.shape[1]//8+1))[:P.shape[0],:P.shape[1]]
    hot=hx('3a0410 6a0a18 981420 c02428 dc3a34 ee5a48 f88468 ffb294 ffe0cc');m=hot[np.clip((l**1.0*1.0*len(hot)+(bb-.5)*.8).astype(int),0,len(hot)-1)];o=d['im'].copy();e=(o.max(-1)<30);a=np.clip(w*1.25,0,1);z=(a>.02)&~e;lv=np.round((a+(bb-.5)*.22)*5)/5;lv=np.clip(lv,0,1)[...,None];o[z]=(o*(1-lv)+m*lv)[z].astype(np.uint8);d['im']=o;return d
def cloth(frames=16,n=64,steps=9,seed=0,z0=.30):
    xs=np.linspace(.158,.62,n);ys=np.linspace(-1.28,-.36,n);X,Y=np.meshgrid(xs,ys,indexing='ij');r=np.random.default_rng(seed);nz=gaussian_filter(r.standard_normal((n,n)),4);nz/=nz.std();Z=z0+.012*nz+.05*((Y+.82)/.4)**2+.10*(X-.16);P=np.stack([X,Y,Z],-1);Q=P.copy()
    dx=xs[1]-xs[0];dy=ys[1]-ys[0]
    G=.004;gx0,gy0=.10,-1.3;Hm=np.full((150,270),-.056);vi=VF;ii=np.clip(((vi[:,0]-gx0)/G).astype(int),0,149);jj=np.clip(((vi[:,1]-gy0)/G).astype(int),0,269);np.maximum.at(Hm,(ii,jj),vi[:,2]);
    from scipy.ndimage import grey_closing;Hm=grey_closing(Hm,(5,5))
    def hf(p):i=np.clip((p[...,0]-gx0)/G-.5,0,148.99);j=np.clip((p[...,1]-gy0)/G-.5,0,268.99);a,b=i.astype(int),j.astype(int);u,v=i-a,j-b;return Hm[a,b]*(1-u)*(1-v)+Hm[a+1,b]*u*(1-v)+Hm[a,b+1]*(1-u)*v+Hm[a+1,b+1]*u*v
    out=[P.copy()];dt=1/30/steps
    C=[((slice(0,-1),slice(None)),(slice(1,None),slice(None)),dx,1.),((slice(None),slice(0,-1)),(slice(None),slice(1,None)),dy,1.),((slice(0,-1),slice(0,-1)),(slice(1,None),slice(1,None)),np.hypot(dx,dy),.6),((slice(1,None),slice(0,-1)),(slice(0,-1),slice(1,None)),np.hypot(dx,dy),.6),((slice(0,-2),slice(None)),(slice(2,None),slice(None)),2*dx,.25),((slice(None),slice(0,-2)),(slice(None),slice(2,None)),2*dy,.25)]
    for f in range(frames):
        for s in range(steps):
            vel=(P-Q)*.985;B0=P.copy();Q=P.copy();P=P+vel;P[...,2]-=9.8*dt*dt*.9
            for it in range(14):
                acc=np.zeros_like(P);cnt=np.full((n,n,1),1e-9)
                for a,b,L,k in C:
                    d=P[b]-P[a];q=np.linalg.norm(d,axis=-1,keepdims=True)+1e-9;c=d*(1-L/q)*.5*k;acc[a]+=c;acc[b]-=c;cnt[a]+=1;cnt[b]+=1
                P=P+acc/cnt*1.7
                h=hf(P)+.010;u=P[...,2]<h;P[...,2]=np.where(u,h,P[...,2]);
            h=hf(P)+.0105;u=(P[...,2]<h+.001);Q[u]=P[u];w=u&(h>.06);P[w,:2]=B0[w,:2];Q[w]=P[w]
        out.append(P.copy())
    return out
def cm(P):
    n=P.shape[0];i=np.arange(n*n).reshape(n,n);a,b,c,d=[q.ravel() for q in(i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:])];m=trimesh.Trimesh(P.reshape(-1,3),np.concatenate([np.stack([a,b,c],1),np.stack([a,c,d],1)]),process=False);v,f=trimesh.remesh.subdivide_loop(m.vertices,m.faces,1);return trimesh.Trimesh(v,f,process=False)
BASE=[('foot','.',SKN,'skin'),('bed','.',LIN,'x')]
