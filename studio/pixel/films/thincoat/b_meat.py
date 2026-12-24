import sys;sys.path.insert(0,'/home/claude/px/vid/battery')
from rend import *
from scipy.spatial.transform import Rotation as Q
m=trimesh.creation.icosphere(5);v=np.asarray(m.vertices);p=np.sign(v)*np.abs(v)**.55;p/=np.abs(p).max();p=p*np.array([1.,.72,.42]);p*=1+.10*vn(v,2.2,3)[:,None]+.05*vn(v,6,5)[:,None];p[:,0]+=.22*p[:,1]
m=trimesh.Trimesh(p,m.faces,process=False)
MT=hx('2a0608 4c0c10 761a1a a02c28 c44638 de6a50 f29878 ffc8a8');FT=hx('7a5238 a87c58 d0aa80 ecd2a8 fbeed0 ffffff');CK=hx('1c0c08 361a0e 562c16 7a4522 a06436 c48a54')
def tex(i,X,N,v):
    b=bb(*v.shape);n=vn(X,2.6,9);g=vn(X,14,4)*.05;fib=.07*np.sin(X[...,0]*38+4*vn(X,3,2));im=pal(v+g+fib,MT,b);f=(np.abs(n)<.05)|(np.abs(vn(X,4.2,21))<.045)|(X[...,1]>.50+.09*vn(X,4,8));z=pal(v*.8-.02+g,FT,b);im[f]=z[f]
    c=np.abs(X[...,2])>.33-.03*vn(X,5,6);z=pal(v+g*1.5+.05,CK,b);im[c&~f]=np.where((b[...,None]>-.12),z,im)[c&~f];return v,im
o=[];S0=92
for i in range(12):
    R=Q.from_euler('xyz',[28+18*math.sin(i/12*2*math.pi),30*math.cos(i/12*2*math.pi),i*30],degrees=True).as_matrix();d=scene([(m,MT,.35)],R,np.zeros(3),2.6,S0,S0,aol=.3,aon=16,tex=tex,edge=.05);z=np.dstack([d['im'],d['m'].astype(np.uint8)*255]);o.append(z)
pickle.dump(o,open('/home/claude/px/vid/thincoat/a/meat.pkl','wb'));a=np.concatenate(o[:6],1);cv2.imwrite('/home/claude/px/vid/thincoat/t/meat.png',cv2.resize(np.where(a[...,3:]>0,a[...,:3],60).astype(np.uint8)[...,::-1],None,fx=2,fy=2,interpolation=0))
