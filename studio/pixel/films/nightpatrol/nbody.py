"""the patient in any pose: real skin mesh, head turned on the neck, whole body rolled; keeps canonical body coordinates for face/shirt/hair paint"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation as Q
src=open('/home/claude/px/vid/eyebrow/bake.py').read().split('MEN=dict')[0].split("sys.path.insert(0,'/home/claude/px/mesh')")[1]
exec(src)
HAIR=hx('0e0806 1a0f0b 2a1912 3c251a 523425 6a4632 845a42 a07558 bc9474 d6b496 ecd4bc')
PJ=hx('1c0a1a 34122a 521c38 742a44 963c50 b4525c cc706c de9484 ecb8a0 f6d8c0 fff0e0')
Rx=lambda a:Q.from_euler('x',a,degrees=True).as_matrix();Ry=lambda a:Q.from_euler('y',a,degrees=True).as_matrix();Rz=lambda a:Q.from_euler('z',a,degrees=True).as_matrix()
NK=np.array([0,.715,-.012])
SKV=O._load('skinm')[0][1];HV=O._load('hair')[0][1]
def arms(v):
    v=v.copy()
    for sd in(-1,1):
        k=np.clip((v[:,0]*sd-.135)/.075,0,1)*(v[:,1]<.66);k=k*k*(3-2*k);a=np.radians(-34*sd)*k;p=np.array([.165*sd,.575]);x,y=v[:,0]-p[0],v[:,1]-p[1];v[:,0],v[:,1]=p[0]+np.cos(a)*x-np.sin(a)*y,p[1]+np.sin(a)*x+np.cos(a)*y
    return v
def posef(Rb,Rh):
    rv=Q.from_matrix(Rb.T@Rh).as_rotvec()
    def f(v,n=None):
        y=v[:,1];w=np.clip((y-.635)/.125,0,1);w=w*w*(3-2*w);u=arms(v)-NK;u=Q.from_rotvec(rv[None]*w[:,None]).apply(u);return NK+u@Rb.T
    return f
ZN=[v for v in(SKV.vertices,)]
def person(Rb,Rh,V,w,h,ext,cen,aon=14,pal=PJ,hair=HAIR,ysel=.0,outl=.0045,light=None):
    """Rb,Rh body/head rotations (canonical -> world), V world -> camera (as matrix). returns dict im,m,P(canonical)"""
    f=posef(V@Rb,V@Rh);L=[('skinm','.','skin','skin'),('hair','.','bone','smooth')];kw=dict(w=w,h=h,ext=ext,cen=cen,yaw=0,pitch=0,aon=aon,aol=.04,edge=outl)
    d=sprite(L,deform=f,**kw);b=sprite(L[:1],deform=f,**kw)
    def canon(P,m,V0):
        U=f(V0);k=np.flatnonzero(m.ravel());p=P.reshape(-1,3)[k];dd,i=cKDTree(U).query(p,k=4,workers=2);W=1/(dd+1e-6)**2;o=np.full((m.size,3),9.);o[k]=(V0[i]*W[...,None]).sum(1)/W.sum(1)[:,None];return o.reshape(P.shape)
    b['P']=canon(b['P'],b['m'],np.asarray(SKV.vertices));hr=d['pid']==1;P=b['P'].copy();P[hr]=canon(d['P'],hr,np.asarray(HV.vertices))[hr];d['P']=P;d['bald']=b
    ph=b['P'];d=finish(d,True,hair,pal);d.pop('bald');P=np.where(hr[...,None],P,ph)
    # pyjama stripes
    y=P[...,1];x=P[...,0];col=.655+1.15*np.abs(x)**1.35-.03*np.exp(-(x/.03)**2);c=d['m']&~hr&(y<col-.014)&(np.sin(x*2*np.pi/.030)>.62);d['im'][c]=np.clip(d['im'][c]*.62+np.array([240,214,190])*.36,0,255).astype(np.uint8)
    d['P']=P.astype(np.float32);d.pop('pid');d.pop('pix',None);d['hr']=hr;return d
# views -------------------------------------------------------------
CAMT=Rx(30)@Ry(90)          # treatment camera: his right side, 30 deg up (same as lab.py)
BK=Rx(-110)
def sl(A,B,k):return A@Q.from_rotvec(Q.from_matrix(A.T@B).as_rotvec()*k).as_matrix()
E3=np.eye(3)
TR=dict(sit0=(E3,Ry(-45)),dh=(Rx(-92),BK@Ry(-45)),left=(Rx(-92),BK@Ry(45)),roll=(Rx(-92)@Ry(80),BK@Ry(135)),sit1=(Ry(90),Ry(90)@Rx(18)))
# bed camera: crown to viewer's left, supine -> lying on his right side facing us
BED0=np.array([[0,-1,0],[0,0,1],[-1,0,0]],float)
def bedR(a):return Rx(14)@BED0@Ry(-a)     # a = 0 on his back, 90 on his right side
