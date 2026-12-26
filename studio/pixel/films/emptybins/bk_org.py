"""real kidneys with their vessels + ureters drawn as tubes"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *;from organ import _C
OUT='/home/claude/px/vid/emptybins/a/'
KID=hx('2a0810 541218 7c2024 a23232 c04a42 d86a56 e88c70 f4b094 fbd2ba ffece0 ffffff')
c=dict(cen=(.004,.250,-.02),ext=.440,w=300,h=520,yaw=0,pitch=2,aol=.03,aon=22)
def ur(s):
    # hilum to pelvis, narrow
    x0=.036*s if s>0 else -.034;p=np.array([(x0+.012*s,.302 if s>0 else .285,-.012),(x0,.285 if s>0 else .268,.0),(x0-.002*s,.25,.004),(x0-.004*s,.20,.006),(x0-.008*s,.15,.008),(x0-.010*s,.08,.008)],float);u=np.linspace(0,1,60);k=np.linspace(0,1,len(p));from scipy.interpolate import CubicSpline;q=np.stack([CubicSpline(k,p[:,i])(u) for i in range(3)],1)
    r=np.interp(u,[0,.08,.2,1],[.0085,.0065,.0032,.0030]);return q,r
def tubem(q,r,n=14):
    t=np.gradient(q,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True);a=np.cross(t,[0,0,1.]);a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;b=np.cross(t,a);th=np.linspace(0,2*np.pi,n,endpoint=False);V=np.concatenate([q[i]+r[i]*(np.cos(th)[:,None]*a[i]+np.sin(th)[:,None]*b[i]) for i in range(len(q))]);F=[]
    for j in range(len(q)-1):
        for i in range(n):x,y=j*n+i,j*n+(i+1)%n;F+=[[x,y,x+n],[y,y+n,x+n]]
    return trimesh.Trimesh(V,np.array(F),process=False)
UR={s:ur(s) for s in(1,-1)};_C['ure']=[('ure',tubem(*UR[1])),('ure2',tubem(*UR[-1]))]
BV='bv.glb'
d=sprite([('k1.glb','capsule',KID,'lobe'),('kr.glb','capsule',KID,'lobe'),(BV,'renal_artery|descending_aorta','artery','smooth'),(BV,'renal_vein|inferior_vena','vein','smooth'),('ure','.','cart','smooth')],**c)
nm=np.array(d['names']+['']);kd=np.char.find(nm,'capsule')>=0
o=dict(im=d['im'],m=d['m'],kid=kd[d['pid']],kl=(np.char.find(nm,'capsule_L')>=0)[d['pid']],ur=np.isin(nm[d['pid']],['ure','ure2']),pu={s:np.stack(d['pix'](UR[s][0]),-1) for s in(1,-1)},ao=np.stack(d['pix'](np.array([[.0,y,.0] for y in(.40,.35,.32,.30)])),-1),hil=np.stack(d['pix'](np.array([[.05,.30,.0],[-.045,.285,.0]])),-1))
pickle.dump(o,open(OUT+'kid.pkl','wb'));print([ (n) for n in d['names']],o['hil'],o['ao'])
a=d['im'].copy();a[~d['m']]=(14,60,48);cv2.imwrite('/home/claude/px/vid/emptybins/t/kid.png',cv2.resize(a[...,::-1],None,fx=2,fy=2,interpolation=0))
