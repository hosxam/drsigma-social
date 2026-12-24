"""real left heart cut open from the front; the left atrium mesh gets a hollow appendage (the mesh only has a solid nub there)"""
import sys;sys.path.insert(0,'/home/claude/px/vid/stillpond')
import hcut
from hcut import *
from skimage.measure import marching_cubes
from scipy.interpolate import CubicSpline
OUT='/home/claude/px/vid/stillpond/'
ST=.0005;LO=np.array([-.036,.452,-.018]);HI=np.array([.082,.536,.036]);NN=np.ceil((HI-LO)/ST).astype(int)
AX_=np.array([(.0285,.5095,.0080),(.0350,.5118,.0090),(.0415,.5150,.0098),(.0485,.5165,.0100),(.0550,.5135,.0100),(.0578,.5068,.0100)])
RI_=np.array([.0052,.0044,.0060,.0076,.0070,.0044])
def pouch():
    u=np.linspace(0,1,60);k=np.linspace(0,1,len(AX_));return CubicSpline(k,AX_)(u),CubicSpline(k,RI_)(u)
def field(G,grow=0.):
    P,R=pouch();best=np.full(G.shape[:-1],9.)
    for p,r in zip(P,R):best=np.minimum(best,np.linalg.norm((G-p)*[1,1,1.0],axis=-1)-r)
    for c,r in(((.0500,.5245,.0100),.0036),((.0605,.5165,.0105),.0040),((.0440,.5095,.0095),.0034),((.0530,.5060,.0100),.0034)):best=np.minimum(best,np.linalg.norm(G-np.array(c),axis=-1)-r)
    return best
def build():
    m=[x for n,x in load('/home/claude/px/mesh/h2.glb') if n.endswith('left_cardiac_atrium')][0]
    vol=np.zeros((NN[1],NN[0],NN[2]),np.float32);U=4
    for k in range(NN[2]):
        s=m.section([0,0,1],[0,0,LO[2]+(k+.5)*ST])
        if s is None:continue
        t=np.zeros((NN[1]*U,NN[0]*U),np.uint8);cv2.fillPoly(t,[np.stack([(q[:,0]-LO[0])/ST*U,(q[:,1]-LO[1])/ST*U],1).round().astype(np.int32) for q in s.discrete],1);vol[:,:,k]=cv2.resize(t.astype(np.float32),(NN[0],NN[1]),interpolation=cv2.INTER_AREA)
    vol=vol.transpose(1,0,2);g=np.stack(np.meshgrid(*[LO[i]+(np.arange(NN[i])+.5)*ST for i in range(3)],indexing='ij'),-1)
    S=(gaussian_filter(vol,.8)-.5)*2*ST*1.2       # about signed distance near the wall, + inside the muscle
    f=field(g);nq=vn(g.reshape(-1,3),75,6).reshape(g.shape[:3]);rg=.00048*np.sin(g[...,0]*1250+g[...,1]*500*nq+2.2*nq)*np.clip((g[...,0]-.038)/.005,0,1);inn=f+rg;out=f-.0021
    keep=(g[...,0]>.0310+0*g[...,1]);W_=np.where(keep,-out,-9.)     # + inside the pouch's outer skin
    F=np.maximum(S,np.minimum(W_,.002));F=np.minimum(F,inn);F=np.minimum(F,np.linalg.norm(g-np.array([.0220,.4990,.0085]),axis=-1)-.0140)
    F=np.pad(F,1,constant_values=-.001);v,fc,_,_=marching_cubes(F.astype(np.float32),0,spacing=(ST,)*3);v=v-ST+LO+ST*.5
    q=trimesh.Trimesh(v,fc[:,::-1],process=True)
    if q.volume<0:q.invert()
    c=max(q.split(only_watertight=False),key=lambda x:len(x.faces));trimesh.smoothing.filter_taubin(c,iterations=6);print('la',len(c.faces),c.is_watertight,c.bounds.round(3).tolist());return c
if __name__=='__main__':
    A=sys.argv[1:];p=OUT+'a/la.pkl'
    if os.path.exists(p) and 'la' not in A:v,f=pickle.load(open(p,'rb'));m=trimesh.Trimesh(v,f,process=False)
    else:m=build();pickle.dump((np.asarray(m.vertices),np.asarray(m.faces)),open(p,'wb'))
    organ._C['la2']=[('left_atrium',m)]
    X='/home/claude/px/mesh/h2.glb';BVX='/home/claude/px/mesh/bv.glb'
    hcut.PARTS[:]=[(X,'left_ventricle|septum','m'),(X,'right_ventricle','m'),('la2','.','a'),(X,'right_cardiac_atrium','a'),(X,'papill','m'),(X,'pulmonary_valve|tricuspid|mitral|aortic_valve','v'),(BVX,'superior_vena_cava|inferior_vena_cava','b'),(BVX,'pulmonary_trunk|pulmonary_artery','p'),(BVX,'ascending_aorta|aortic_arch|descending_aorta_a|subclavian_artery|common_carotid|brachiocephalic_artery','r'),(BVX,'pulmonary_vein_R','r')]
    q='q' in A;V=dict(mid=dict(ext=.142,cen=(.0275,.492,.010),yaw=0,pitch=0,zc=.0019,tilt=-.24),near=dict(ext=.0800,cen=(.0430,.5065,.010),yaw=0,pitch=0,zc=-.0015,tilt=-.24))
    for n in('mid','near'):
        if n not in A and not q:continue
        d=cutview(300,520,aon=5 if q else 26,**V[n]);d['V']=V[n];pickle.dump(d,open(OUT+'a/cut_%s.pkl'%n,'wb'));a=d['im'].copy();a[~d['m']]=(13,17,25);cv2.imwrite(OUT+'t/cut_%s.png'%n,cv2.resize(a[...,::-1],None,fx=2,fy=2,interpolation=0))
