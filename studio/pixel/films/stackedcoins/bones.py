"""left lower leg skeleton in frame A (metres, MakeHuman foot): HRA tibia + fibula meshes, foot bones sculpted from distance fields.
Tibia and fibula are split into shaft / growth plate / bone end."""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
from skimage.measure import marching_cubes
D='/home/claude/px/vid/stackedcoins/';A_=D+'a/'
gf=gaussian_filter
KN=dict(load('hra/knee.glb'))
def toA(v):
    v=np.asarray(v,float).copy();k=np.clip((v[:,1]+.80)/.39,0,1.1);v[:,0]+=.034-.016*k;v[:,1]+=.004;v[:,2]+=.082-.027*k;return v
TIB=trimesh.Trimesh(toA(KN['VH_M_tibia_L'].vertices),KN['VH_M_tibia_L'].faces);FIB=trimesh.Trimesh(toA(KN['VH_M_fibula_L'].vertices),KN['VH_M_fibula_L'].faces)
G=.0009
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def cap(P,a,b,r1,r2):
    a,b=np.array(a),np.array(b);ab=b-a;q=np.clip((P-a)@ab/(ab@ab),0,1);return np.linalg.norm(P-a-q[...,None]*ab,axis=-1)-(r1+(r2-r1)*q)
def ell(P,c,r):r=np.array(r);q=(P-np.array(c))/r;l=np.linalg.norm(q,axis=-1);return (l-1)*r.min()
def box(P,c,s,r):q=np.abs(P-np.array(c))-np.array(s)+r;return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-r
def mc(f,lo,hi,g=G,rough=.00025,seed=1):
    lo,hi=np.array(lo),np.array(hi);n=np.ceil((hi-lo)/g).astype(int);X=np.stack(np.meshgrid(*[lo[i]+g*np.arange(n[i]) for i in range(3)],indexing='ij'),-1);d=f(X)+rough*vn(X,90,seed)
    V,F,_,_=marching_cubes(d,0.,spacing=(g,)*3);return trimesh.Trimesh(V+lo,F[:,::-1],process=False)
def foot():
    o={}
    def talus(P):
        x,y,z=P[...,0],P[...,1],P[...,2];w=np.abs(x-.2425);dome=np.maximum(np.hypot(y+.8325,z-.002)-.0225+18*np.clip(w-.004,0,1)**2*0+.0012*np.exp(-(w/.005)**2),w-.0150);dome=np.maximum(dome,-(y+.848))
        d=smin(dome,cap(P,(.240,-.836,.014),(.231,-.840,.038),.0125,.0115),.008);d=smin(d,ell(P,(.229,-.841,.043),(.0135,.0118,.0105)),.004);d=smin(d,cap(P,(.250,-.842,.004),(.259,-.846,.006),.008,.0045),.006);return smin(d,cap(P,(.240,-.842,-.010),(.238,-.844,-.024),.008,.004),.005)
    o['talus']=mc(talus,(.21,-.87,-.04),(.27,-.80,.065))
    def calc(P):
        d=smin(ell(P,(.244,-.8635,-.034),(.0150,.0170,.0150)),cap(P,(.244,-.861,-.030),(.248,-.861,.006),.0140,.0135),.008);d=smin(d,cap(P,(.248,-.861,.006),(.254,-.860,.034),.0125,.0125),.008);return smin(d,cap(P,(.244,-.854,.006),(.229,-.853,.010),.0065,.0050),.006)
    o['calcaneus']=mc(calc,(.215,-.895,-.062),(.275,-.835,.052))
    o['navicular']=mc(lambda P:np.maximum(ell(P,(.2245,-.843,.0565),(.0175,.0130,.0090)),-(np.linalg.norm(P-np.array([.229,-.841,.043]),axis=-1)-.0125)),(.20,-.862,.040),(.25,-.825,.072))
    o['cuboid']=mc(lambda P:box(P,(.2585,-.860,.058),(.0115,.0105,.0150),.006),(.24,-.88,.035),(.28,-.84,.08))
    for n,c,s in(('cun1',(.2095,-.852,.0745),(.0075,.0125,.0105)),('cun2',(.2255,-.846,.0725),(.0065,.0095,.0085)),('cun3',(.2400,-.849,.0745),(.0070,.0105,.0105))):o[n]=mc(lambda P:box(P,c,s,.0045),np.array(c)-.018,np.array(c)+.018)
    B=[(.2075,-.854,.0905),(.2265,-.848,.0855),(.2410,-.851,.0900),(.2545,-.856,.0790),(.2700,-.864,.0760)]
    H=[(.2045,-.866,.1420),(.2300,-.866,.1450),(.2485,-.867,.1415),(.2655,-.868,.1330),(.2815,-.869,.1275)]
    P1=[(.2110,-.868,.1940),(.2335,-.872,.2000),(.2495,-.872,.1900),(.2660,-.873,.1740),(.2800,-.873,.1610)]
    for i in range(5):
        b,h,t=[np.array(q) for q in(B[i],H[i],P1[i])];r=.0085 if i==0 else .0062;m=(b+h)/2+[0,.003,0];rs=.0062 if i==0 else .0038;q=.012
        f=lambda P:smin(smin(smin(box(P,b,(r*.95,r*1.15,.006),.0035),cap(P,b,m,r*.75,rs),.005),cap(P,m,h,rs,r*.72),.004),ell(P,h,(r*1.0,r*1.0,r*1.0)),.004)
        o[f'mt{i+1}']=mc(f,np.minimum(b,h)-.016,np.maximum(b,h)+.016,g=.0008,seed=i)
        L=t-h-[0,0,r+.0012];a0=h+[0,0,r+.0012];K=[0,.56,1.] if i==0 else [0,.50,.74,1.]
        for j in range(len(K)-1):
            p,e=a0+L*K[j],a0+L*K[j+1];u=e-p;p2,e2=p+u*.10,e-u*(.10 if j<len(K)-2 else .02);s=(.0075 if i==0 else .0050)*(1-.12*j);last=j==len(K)-2
            f=lambda P:smin(smin(ell(P,p2+u*.06,(s,s*.85,s*.8)),cap(P,p2,e2,s*.62,s*.55),.003),ell(P,e2-u*.05,(s*(.8 if not last else .7),s*.7,s*.65)),.003)
            o[f'ph{i+1}{j+1}']=mc(f,np.minimum(p,e)-.012,np.maximum(p,e)+.012,g=.0006,seed=i*4+j)
    return o
# growth plates : height of the middle of the plate, with the gentle wave a child's plate has
def ytib(x,z):u=(x-.236)/.022;w=(z-.0)/.022;return -.7890+.0016*np.sin(u*2.2+.6)+.0020*np.exp(-((u+.45)/.28)**2)+.0009*w
def yfib(x,z):return -.8065+.0008*np.sin((x-.267)*300)
TH_T,TH_F=.0042,.0026
def inside_grid(m,lo,n,g):
    """signed mask of a watertight mesh by column parity (rays along z)"""
    from trimesh.ray.ray_pyembree import RayMeshIntersector
    I=RayMeshIntersector(m);x=lo[0]+g*np.arange(n[0])+1e-6;y=lo[1]+g*np.arange(n[1])+1.3e-6;X,Y=np.meshgrid(x,y,indexing='ij');O=np.stack([X.ravel(),Y.ravel(),np.full(X.size,lo[2]-.05)],1);loc,ri,_=I.intersects_location(O,np.tile([0,0,1.],(len(O),1)),multiple_hits=True);M=np.zeros((n[0]*n[1],n[2]+1),np.int32);k=np.clip(np.ceil((loc[:,2]-lo[2])/g),0,n[2]).astype(int);np.add.at(M,(ri,k),1);return (np.cumsum(M,1)[:,:n[2]]%2==1).reshape(n[0],n[1],n[2])
def vol(m,lo,hi,g):
    from scipy.ndimage import distance_transform_edt as edt
    lo=np.array(lo);n=np.ceil((np.array(hi)-lo)/g).astype(int);I=inside_grid(m,lo,n,g);return I,(edt(~I)-edt(I)+np.where(I,.5,-.5))*g,lo,n
def split(m,yf,th,lo,hi,g=.0008,cut=None):
    I,d,lo,n=vol(m,lo,hi,g);d=gf(d,.8);X=np.stack(np.meshgrid(*[lo[i]+g*np.arange(n[i]) for i in range(3)],indexing='ij'),-1);y=X[...,1];ym=yf(X[...,0],X[...,2]);o={}
    ex=[] if cut is None else [X[...,2]-cut]
    for k,f in(('shaft',np.maximum(d,ym+th/2-y)),('disc',np.maximum(d+.0004,np.abs(y-ym)-th/2)),('epi',np.maximum(d,y-ym+th/2))):
        for e in ex:f=np.maximum(f,e)
        f=np.pad(f,1,constant_values=.01);V,F,_,_=marching_cubes(f,0.,spacing=(g,)*3);o[k]=trimesh.Trimesh(V+lo-g,F[:,::-1],process=False)
    return o
if __name__=='__main__':
    import time;t=time.time();o=dict(foot=foot());print(time.time()-t,flush=True)
    b=TIB.bounds;o['tib']=split(TIB,ytib,TH_T,b[0]-.004,b[1]+.004,.001);print(time.time()-t,flush=True)
    b=FIB.bounds;o['fib']=split(FIB,yfib,TH_F,b[0]-.004,b[1]+.004,.0009);print(time.time()-t,flush=True)
    lo,hi=(.195,-.835,-.045),(.270,-.700,.04);o['tibc']=split(TIB,ytib,TH_T,lo,hi,.0006,cut=.004);print(time.time()-t,flush=True)
    pickle.dump(o,open(A_+'bones.pkl','wb'))
