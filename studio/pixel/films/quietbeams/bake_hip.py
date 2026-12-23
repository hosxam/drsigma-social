"""her skeleton inside a glass body (hip and lower spine), and the bone-density picture of the left hip: real pelvis and thigh bone, thickness summed along the ray"""
import sys,pickle,time;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ,cv2
A_='/home/claude/px/vid/quietbeams/a/';t=time.time();o={}
g=pickle.load(open('/home/claude/px/vid/pe/a/long.pkl','rb'));o['long']={k:dict(im=g[k]['im'],m=g[k]['m']) for k in('skin','bone')};o['z']=np.asarray(g['skin']['z']);print({k:o['long'][k]['im'].shape for k in o['long']},g['bone']['view']['c'],g['bone']['view']['s'])
from trimesh.ray.ray_pyembree import RayMeshIntersector
def thick(ms,cx,cy,ppm,w=300,h=520):
    X,Y=np.meshgrid((np.arange(w)+.5-w/2)/ppm+cx,-(np.arange(h)+.5-h/2)/ppm+cy);T=np.zeros(w*h);S=np.zeros(w*h)
    for m in ms:
        O_=np.stack([X.ravel(),Y.ravel(),np.full(X.size,.4)],1);D=np.tile([0,0,-1.],(X.size,1));p,ir,it=RayMeshIntersector(m).intersects_location(O_,D,multiple_hits=True);od=np.lexsort((-p[:,2],ir));ir,z,n=ir[od],p[od,2],np.abs(m.face_normals[it[od],2]);st=np.r_[True,ir[1:]!=ir[:-1]];k=np.arange(len(ir))-np.maximum.accumulate(np.where(st,np.arange(len(ir)),0));a=np.flatnonzero((k[:-1]%2==0)&(ir[1:]==ir[:-1]));np.add.at(T,ir[a],z[a]-z[a+1]);np.add.at(S,ir,np.minimum(1/np.maximum(n,.12),7))
    return T.reshape(h,w),S.reshape(h,w)
fem=[m for n,m in organ._load('knee') if n=='VH_M_femur_L'];pel=[m for n,m in organ._load('pelvis') if re.search('(?i)compact|sacrum|coccyx',n)]
T1,S1=thick(fem,.098,.0,2050);T2,S2=thick(pel,.098,.0,2050);print(time.time()-t)
r=np.random.default_rng(2);h,w=T1.shape;Y,X=np.mgrid[0:h,0:w].astype(float)
nn=lambda a,b,s:(lambda q:q/q.std())(gaussian_filter(np.random.default_rng(s).standard_normal((h,w)),(a,b)))
u=X-150;arc=np.maximum(0,np.sin((np.hypot(X-250,(Y-330)*.8))*.42+.5*nn(9,9,1)))*.5+np.maximum(0,np.sin((np.hypot(X-20,(Y-380)*.9))*.40+.5*nn(9,9,2)))*.5
def dens(k):
    b1=T1/.045*(.30+.55*k*(.55+.7*arc))+S1*.0016*22*(.55+.5*k);b2=T2/.03*(.32+.25*k)+S2*.028;v=.16+.05*nn(18,18,3)+.72*(1-np.exp(-.95*(gaussian_filter(b1,.6)+gaussian_filter(b2,.6))))+.035*nn(.6,.6,4);return np.clip(v,0,1)
GR=hx('06070a 101217 1c1f26 2b2f38 3d434e 525a66 6a737f 858e98 a2aab0 c0c6c8 dcdfdd f4f4ee')
o['dxa']=dens(.55).astype(np.float32);o['fem']=T1>0
def R(v):return GR[np.clip(np.floor(np.clip(v,0,.999)*12+np.tile(B8,(h//8+1,w//8+1))[:h,:w]*.8),0,11).astype(int)].astype(np.uint8)
o['dx']=R(o['dxa']);pickle.dump(o,open(A_+'hip.pkl','wb'))
b=np.full(o['long']['skin']['im'].shape,20,np.uint8);b[o['long']['skin']['m']]=(30,50,90);k=o['long']['bone']['m'];b[k]=o['long']['bone']['im'][k];cv2.imwrite('/home/claude/px/vid/quietbeams/t/hip.png',np.concatenate([o['dx'],b[200:720]],1)[...,::-1]);print(time.time()-t)
