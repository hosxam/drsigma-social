import sys;sys.path.insert(0,'/home/claude/px/vid/meltingline')
from geo import *
import pickle,organ
from scipy.interpolate import CubicSpline
BV='bv.glb';KID=hx('2a0810 541218 7c2024 a23232 c04a42 d86a56 e88c70 f4b094 fbd2ba ffece0 ffffff');SICK=hx('1c1218 382630 543c46 705460 8c6e76 a68a8c bca4a0 d0beb6 e2d6cc f2ebe2 ffffff');UR=hx('4a2c08 744c10 a0741c c89a30 e4bc4c f4d468 fce488 fff0ac fff8cc fffce4 ffffff')
def spl(p,n=60):p=np.array(p,float);u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];return CubicSpline(u,p)(np.linspace(0,u[-1],n))
def tube(P,r,n=14):
    P=np.array(P,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;a=np.cross(T,np.array([.31,.2,.93]));a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;b=np.cross(T,a);th=np.linspace(0,2*np.pi,n,endpoint=False);return loft([P[i]+r*(np.cos(th)[:,None]*a[i]+np.sin(th)[:,None]*b[i]) for i in range(len(P))])
UL=spl([(.060,.302,-.018),(.047,.288,-.010),(.043,.25,-.006),(.038,.20,.002),(.040,.12,-.012),(.044,.05,-.040)]);O._C['ur']=[('ur',tube(UL,.0040))]
c0=np.concatenate([np.asarray(m.vertices) for n,m in O._load('k1.glb') if 'capsule' in n]).mean(0);o={}
def shr(v,n):
    if 'capsule' not in n:return v
    q=v-c0;r=q*.74;r=r*(1+.055*vn(v,150,4)[:,None]);return c0+r+np.array([-.008,0,0])
for k,pal,df in(('well',KID,None),('sick',SICK,shr)):
    d=sprite([('k1.glb','capsule',pal,'lobe'),('ur','.',UR,'tube'),(BV,'renal_artery','artery','smooth')],cen=(c0[0]*.80,c0[1]-.012,c0[2]),ext=.225,w=300,h=520,yaw=0,pitch=0,aol=.03,aon=16,deform=df);z={a:d[a] for a in('im','m','pid')};z['ur']=np.stack(d['pix'](UL),1);z['kc']=np.stack(d['pix'](c0[None]),1)[0]
    av=np.concatenate([np.asarray(m.vertices) for n,m in O._load(BV) if 'renal_artery' in n]);z['names']=d['names'];z['art']=np.stack(d['pix'](av[::max(1,len(av)//400)]),1);o[k]=z
print(o['well']['names'],o['well']['kc']);pickle.dump(o,open(A_+'kid.pkl','wb'));organ.show([o['well'],o['sick']],HERE+'t/kid.png',(20,20,60),1)
