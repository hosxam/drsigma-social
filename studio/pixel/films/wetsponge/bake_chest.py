"""lung pressed towards its root by fluid, twelve steps x 2 breaths; ribs at the side"""
from tgeo import *
import pickle,time
t0=time.time();pk=lambda d:(d['im'],d['m'],np.where(d['m'],d['P'][...,2],-9).astype(np.float16))
def crop(t):
    im,m,z=t;ys,xs=np.nonzero(m);a,b,c,d=ys.min(),ys.max()+1,xs.min(),xs.max()+1;return (a,c,im[a:b,c:d].copy(),m[a:b,c:d].copy(),z[a:b,c:d].copy())
def lungpal(k):return (P_['lung']*(1-.72*k)+hx('140a16 281428 40223a 5a324a 744258 8c5668 a46c78 bc8a8e d2aaa8 e6cac4 f6e6e0')*.72*k).astype(np.uint8)
def press(v,k,b=0.):
    """fluid is heavy: flattens from the side and from below; crumples the surface"""
    d=v-HILR;w=1-.05*k*np.sin(v[:,1]*120+v[:,2]*50)*np.cos(v[:,2]*90);d=d*w[:,None]*np.array([1-.66*k+.03*b,1-.40*k+.045*b,1-.46*k+.04*b]);d[:,1]+=k*(.020+.10*np.abs(d[:,0]));return HILR+d+np.array([.004,.012,0])*k
o=[]
for k in np.linspace(0,1,13):
    o.append([crop(pk(sprite([('lung','(?i)right.*segment',lungpal(k),'lung')],deform=lambda v,n:press(v,k,b*(1-.75*k)),**dict(CC,aon=7)))) for b in(0,1.)]);print(round(k,2),time.time()-t0,flush=True)
pickle.dump(o,open(D_+'a/rl.pkl','wb'))
T=[]
for i in(0,3,6,9,12):
    y,x,a,m,z=o[i][0];I=np.zeros((520,300,3),np.uint8);I[:]=(200,150,40);s=I[y:y+m.shape[0],x:x+m.shape[1]];s[m]=a[m];T.append(I[120:420,:170])
cv2.imwrite(D_+'t/rl.png',cv2.resize(np.concatenate(T,1)[...,::-1],None,fx=2,fy=2,interpolation=0))
