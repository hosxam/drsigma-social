"""glass body (clothed outline) with lungs, kidneys, main arteries; close-ups of kidneys and lungs"""
import time;t0=time.time()
import math
from bk_her import *
import organ as O
from scipy.interpolate import CubicSpline
BV='bv.glb'

KID=hx('2a0810 541218 7c2024 a23232 c04a42 d86a56 e88c70 f4b094 fbd2ba ffece0 ffffff')
def arms(v):
    v=v.copy();x,y,z=v.T;w=np.clip((np.abs(x)-.17)/.05,0,1)*(y<.6)*(y>-.3);s=np.sign(x);dx=np.abs(x)-.19;dy=y-.52;a=np.radians(14);X=.19+dx*np.cos(a)+dy*np.sin(a);Y=.52-dx*np.sin(a)+dy*np.cos(a);X=np.maximum(X,.19);v[:,0]=np.where(w>0,s*(np.abs(x)*(1-w)+X*w),x);v[:,1]=y*(1-w)+Y*w;return v
def spl(p,n=60):p=np.array(p,float);u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];return CubicSpline(u,p)(np.linspace(0,u[-1],n))
def tube(P,r,n=14):
    P=np.array(P,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;a=np.cross(T,np.array([.31,.2,.93]));a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;b=np.cross(T,a);r=np.broadcast_to(r,(len(P),));th=np.linspace(0,2*np.pi,n,endpoint=False);V=np.concatenate([P[i]+r[i]*(np.cos(th)[:,None]*a[i]+np.sin(th)[:,None]*b[i]) for i in range(len(P))]);F=[]
    for i in range(len(P)-1):
        for j in range(n):p,q=i*n+j,i*n+(j+1)%n;F+=[[p,q,p+n],[q,q+n,p+n]]
    m=trimesh.Trimesh(V,np.array(F),process=False);trimesh.repair.fix_normals(m);return m
KC=[np.concatenate([np.asarray(m.vertices) for n,m in O._load(k) if 'capsule' in n]).mean(0) for k in('k1.glb','kr.glb')];print('kid',KC)
P=dict(head=[(-.040,.728,.03),(-.052,.690,.0),(-.040,.64,-.03),(-.020,.585,-.02),(-.004,.55,-.01)],
 ao=[(-.004,.55,-.01),(.012,.575,-.02),(.020,.55,-.045),(.012,.45,-.045),(.010,.36,-.036),(.012,.29,-.032),(.012,.19,-.026)])
for s,k in((1,0),(-1,1)):
    c=KC[k];P['kid%d'%k]=[(.011,c[1]+.004,-.034),((c[0]+.011)/2,c[1]+.002,-.034),(c[0]-s*.018,c[1],c[2])]
    P['arm%d'%k]=[(.004,.575,-.02),(s*.07,.60,-.03),(s*.155,.565,-.04),(s*.205,.45,-.045),(s*.235,.30,-.045),(s*.262,.16,-.03),(s*.285,.03,-.01)]
V_={k:spl(v,70) for k,v in P.items()}
for k,r in(('head',.0045),('ao',.0095),('kid0',.0045),('kid1',.0045),('arm0',.0046),('arm1',.0046)):O._C['v_'+k]=[('v_'+k,tube(V_[k],r))]
VL=[('v_'+k,'.','artery','smooth') for k in V_]
keep=lambda d,*k:{a:d[a] for a in('im','m')+k}
LG=[('lung','bronchopulmonary','lung','lung')]
KK=[('k1.glb','capsule',KID,'lobe'),('kr.glb','capsule',KID,'lobe')]
def df(v,n):return shp(hijab(v,n),n)
def full():
    c=dict(cen=(0,.36,0),ext=1.24,w=360,h=640,yaw=0,pitch=0,aol=.03,aon=8)
    z=sprite([(D+'skinp.glb','.','skin','skin',lambda v:arms(tuck(v))),('hijab','.',CB,'x'),(D+'tunic.glb','.',WT_,'skin',lambda v:arms(drape(v))),(D+'trous.glb','.',CB,'skin')],deform=lambda v,n:shp(hijab(v,n),n) if n=='hijab' else v,edge=.02,**c);o={'body':keep(z,'pid')}
    o['lung']=keep(sprite(LG,**c));o['kid']=keep(sprite(KK,**c));o['ves']=keep(sprite(VL,**c));f=z['pix'];o['path']={k:np.stack(f(v),1) for k,v in V_.items()};o['kc']=[np.stack(f(c_[None]),1)[0] for c_ in KC];return o
if __name__=='__main__':
    o=full();print(time.time()-t0)
    c0=(KC[0]+KC[1])/2;d=sprite(KK+[('v_kid0','.','artery','smooth'),('v_kid1','.','artery','smooth'),('v_ao','.','artery','smooth'),(BV,'renal_vein|inferior_vena','vein','smooth')],cen=(c0[0],c0[1],c0[2]),ext=.36,w=300,h=520,yaw=0,pitch=0,aol=.03,aon=16);o['kidc']=keep(d,'pid');o['kidc']['names']=d['names'];o['kidc']['kc']=[np.stack(d['pix'](q[None]),1)[0] for q in KC]
    d=sprite([('lung','bronchopulmonary','lung','lung'),('trachea','.','cart','cartilage')],cen=(.0,.47,.0),ext=.50,w=300,h=520,yaw=0,pitch=0,aol=.03,aon=16);o['lungc']=keep(d,'pid');o['lungc']['names']=d['names'];print(d['names'][:30],time.time()-t0)
    pickle.dump(o,open(A_+'body.pkl','wb'));b=o['body'];F_=dict(im=b['im'].copy(),m=b['m'].copy())
    for k in('ves','lung','kid'):q=o[k];F_['im'][q['m']]=q['im'][q['m']];F_['m']|=q['m']
    show([b,F_,o['kidc'],o['lungc']],'/home/claude/px/vid/sunpieces/t/body.png',(20,20,50),1)
