import sys,time,pickle;sys.dont_write_bytecode=True;t0=time.time()
ME='/home/claude/px/vid/sealedsoil/'
sys.path.insert(0,'/home/claude/px/vid/rvspray')
import hnd
from hnd import hand,norm,lathe
from organ import *
import organ as O
T_=trimesh.Trimesh;cat=lambda *a:trimesh.util.concatenate(list(a))
SKN=hx('2a120c 482014 6c3420 8e4a2c ac623c c47c50 d89868 e8b488 f4ceaa fce4ca fff4e6')
GLV=hx('0c1e16 163226 22483a 316250 447e68 5e9a82 80b69e a4ceb8 c8e2d2 e4f2ea ffffff')
STL=hx('12161e 262e3a 3e4a58 5a6878 7a8a9a 9cacba bccad4 d8e2e8 eef4f6 ffffff ffffff')
KEEP=lambda d,**k:dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int16),names=d['names'],view=d['view'],**k)
def dump(n,o):pickle.dump(o,open(ME+'a/'+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
def tube(P,r,n=14):
    P=np.array(P,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;a=np.cross(T,[.31,.2,.93]);a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;b=np.cross(T,a);r=np.broadcast_to(r,(len(P),));th=np.linspace(0,2*np.pi,n,endpoint=False)
    V=np.concatenate([P[i]+r[i]*(np.cos(th)[:,None]*a[i]+np.sin(th)[:,None]*b[i]) for i in range(len(P))]);F=[]
    for j in range(len(P)-1):
        for i in range(n):p,q=j*n+i,j*n+(i+1)%n;F+=[(p,q,p+n),(q,q+n,p+n)]
    V=np.vstack([V,P[0],P[-1]]);k=len(V)
    for i in range(n):F+=[(k-2,(i+1)%n,i),(k-1,(len(P)-1)*n+i,(len(P)-1)*n+(i+1)%n)]
    return T_(V,np.array(F),process=False)
def rot(ax,d):
    a=np.radians(d);c,s=np.cos(a),np.sin(a);return np.array({'x':[[1,0,0],[0,c,-s],[0,s,c]],'y':[[c,0,s],[0,1,0],[-s,0,c]],'z':[[c,-s,0],[s,c,0],[0,0,1]]}[ax])
def mv(m,R=np.eye(3),t=(0,0,0)):return T_(np.asarray(m.vertices)@R.T+np.array(t,float),m.faces,process=False)
def holder(L=2.5,needle=True):
    """needle holder: jaws up at +y (tip 0,0,0), rings at the bottom ; lies in the xy plane"""
    o=[]
    for s in(-1,1):
        P=[(s*.012,-.02,0),(s*.03,-.18,0),(s*.045,-.36,0),(s*.02,-.50,0),(-s*.05,-.62,0),(-s*.09,-1.2,0),(-s*.10,-1.75,0),(-s*.13,-L+.42,0)];P=np.array(P);u=np.linspace(0,1,len(P));q=np.linspace(0,1,50);P=np.stack([np.interp(q,u,P[:,i]) for i in range(3)],1);P=gaussian_filter(P,(1.3,0),mode='nearest');r=np.interp(q,[0,.12,.38,.5,.62,1],[.026,.045,.062,.075,.050,.042]);m=tube(P,r);o.append(m)
        th=np.linspace(0,2*np.pi,40);R=np.stack([-s*.27+.17*np.cos(th),-L+.22+.21*np.sin(th),0*th],1);o.append(tube(R,.040,12))
    c=mv(lathe([(0,-.02),(.07,-.02),(.07,.02),(0,.02)]),rot('x',90),(0,-.56,.07));o.append(c)
    o.append(mv(trimesh.creation.box((.22,.05,.03)),t=(0,-1.72,0)))
    n=None
    if needle:
        th=np.radians(np.linspace(-150,20,40));n=tube(np.stack([-.02+.30*np.cos(th)+.02,.0+.30*np.sin(th)+.19,0*th+.02],1),np.interp(np.linspace(0,1,40),[0,.85,1],[.017,.016,.003]),8)
    return cat(*o),n
def scal(L=2.3):
    h=tube([(0,-.55-i*(L-.55)/20,0) for i in range(21)],np.interp(np.linspace(0,1,21),[0,.1,.4,1],[.045,.06,.075,.055]),12);h=mv(h,np.diag([1,1,.55]))
    P=[(-.055,-.62),(-.055,-.34),(-.045,-.18),(0,0),(.05,-.16),(.065,-.34),(.055,-.62)];V=[(x,y,z) for z in(-.012,.012) for x,y in P]+[(0,-.35,-.012),(0,-.35,.012)];n=len(P);F=[]
    for i in range(n):j=(i+1)%n;F+=[(14,j,i),(15,n+i,n+j),(i,j,n+i),(j,n+j,n+i)]
    b=T_(np.array(V,float),np.array(F),process=False);b.fix_normals();return h,b
RELAX=({2:(8,16,9),3:(12,20,10),4:(16,24,12),5:(20,26,14),1:(6,8,12)},{2:4,3:1,4:-3,5:-8,1:-6})
GRIP=({2:(26,34,14),3:(48,52,26),4:(64,66,36),5:(70,70,38),1:(34,30,12)},{2:0,3:0,4:-2,5:-5,1:-14})
def reg(n,m):O._C[n]=[(n,m)]
def test_hand():
    o=[]
    m,J=norm(*hand(*RELAX));print(m.bounds,{k:np.round(v[3],2).tolist() for k,v in J.items()});reg('h',m)
    for y in(180,0):o.append(sprite([('h','.',SKN,'skin')],w=300,h=520,ext=6.,cen=(0,-.8,0),yaw=y,pitch=0,aon=12,aol=.3,edge=.004))
    m,J=norm(*hand(*GRIP));print({k:np.round(v,2).tolist() for k,v in J.items()});reg('h',m)
    for y in(180,120,0,-60):o.append(sprite([('h','.',GLV,'skin')],w=300,h=520,ext=4.,cen=(0,.2,0),yaw=y,pitch=0,aon=12,aol=.3,edge=.004))
    show(o,ME+'t.png',k=1)
if __name__=='__main__':
    for k in sys.argv[1:]:globals()[k]()
