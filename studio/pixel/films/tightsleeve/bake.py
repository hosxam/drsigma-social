import sys,pickle,time,os
sys.dont_write_bytecode=True
sys.path[:0]=['/home/claude/px/vid/farend']
from rend import *            # handrig + ren/px/tocm/tomh (read only)
from scipy.spatial import cKDTree
import wrist as WR
D='/home/claude/px/vid/tightsleeve/';A=D+'a/'
def dump(n,o):pickle.dump(o,open(A+n+'.pkl','wb'))
def see(ims,f,k=1):
    h=max(a.shape[0] for a in ims);cv2.imwrite(D+'t/'+f,cv2.resize(np.concatenate([np.pad(a,((0,h-a.shape[0]),(0,4),(0,0))) for a in ims],1)[...,::-1].astype(np.uint8),None,fx=k,fy=k,interpolation=0))
def bones():
    f=A+'wrist.pkl'
    if not os.path.exists(f):
        M=WR.build(.05);pickle.dump({k:(np.asarray(m.vertices,np.float32),np.asarray(m.faces)) for k,m in M.items()},open(f,'wb'))
    return {k:trimesh.Trimesh(v,fc,process=False) for k,(v,fc) in pickle.load(open(f,'rb')).items()}
def norm(v):v=np.asarray(v,float);return v/np.linalg.norm(v)
tw=norm((1,.02,.30));up=norm(np.array((0,1,0))-tw*tw[1]);RA=np.stack([np.cross(up,tw),up,tw])   # thumb-side view
CAM=(2.6,1.0,-.6);PPM=38
def spline(P,n=240):
    P=np.array(P,float);P=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
    for i in range(1,len(P)-2):
        for t in np.linspace(0,1,n//(len(P)-3),endpoint=False):
            p0,p1,p2,p3=P[i-1:i+3];o.append(.5*(2*p1+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
    o.append(P[-2]);return np.array(o)
APL=spline([(.3,-8.5,.7),(1.4,-5,.75),(2.35,-2.6,-.15),(2.60,-1.3,-.74),(2.62,.0,-.82),(2.95,1.3,-1.05),(3.35,2.5,-1.2),(3.42,3.35,-1.2),(3.22,3.9,-1.2)])
EPB=spline([(.4,-8.5,1.35),(1.6,-5,1.3),(2.45,-2.6,.35),(2.62,-1.3,-.17),(2.66,.0,-.24),(3.05,1.3,-.52),(3.55,2.7,-.68),(3.75,3.6,-.85),(4.4,4.9,-1.4),(4.75,5.95,-1.95)])
def tube(P,R,n=20,cap=True):
    T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);ref=np.array([1.,0,0]);V=[];F=[];m=len(P)
    for i in range(m):
        a=ref-T[i]*(ref@T[i]);a/=np.linalg.norm(a);b=np.cross(T[i],a);th=np.linspace(0,2*np.pi,n,endpoint=False);V+=list(P[i]+R[i]*(np.cos(th)[:,None]*a+np.sin(th)[:,None]*b))
    for i in range(m-1):
        for j in range(n):
            p,q=i*n+j,i*n+(j+1)%n;F+=[[p,q,q+n],[p,q+n,p+n]]
    for e,i in ((0,0),(1,m-1)):
        c=len(V);V.append(P[i])
        for j in range(n):F.append([c,i*n+(j+1)%n,i*n+j] if e==0 else [c,i*n+j,i*n+(j+1)%n])
    return trimesh.Trimesh(np.array(V),np.array(F),process=False)
def radii(P,r0,bulge=0.):
    y=P[:,1];r=r0*(1+.9*np.exp(-((y+5.6)/1.7)**2))            # muscle belly in the forearm
    r*=1-.45*np.clip((y-2.6)/2.8,0,1)
    r*=1+bulge*np.exp(-((y+2.15)/.55)**2)                     # swelling just before the tight mouth
    r*=1-.28*bulge*np.exp(-((y+.75)/.8)**2)
    return r
Y0,Y1=-1.65,.35
def sleeve(k,open_=0.,n=72,m=30):
    """k 0..1 thickening: wall grows outwards and inwards"""
    ys=np.linspace(Y0,Y1,m);xa=np.interp(ys,APL[:,1],APL[:,0]);xe=np.interp(ys,EPB[:,1],EPB[:,0]);za=np.interp(ys,APL[:,1],APL[:,2]);ze=np.interp(ys,EPB[:,1],EPB[:,2])
    cx=(xa+xe)/2-.08;cz=(za+ze)/2;th=np.linspace(0,2*np.pi,n,endpoint=False);V=[];F=[];u=(ys-Y0)/(Y1-Y0);lip=np.sin(np.pi*u)**.25*.12+.88
    for off in (1,0):
        for i,y in enumerate(ys):
            a=(.42-.09*k)+off*(.11+.30*k);b=(.56-.05*k)+off*(.11+.30*k);a*=lip[i];b*=lip[i]
            V+=list(np.stack([cx[i]+a*np.cos(th),np.full(n,y),cz[i]+b*np.sin(th)],1))
    N=m*n
    for o,fl in ((0,False),(N,True)):
        for i in range(m-1):
            for j in range(n):
                p,q=o+i*n+j,o+i*n+(j+1)%n
                if open_ and np.cos(th[j])>np.cos(open_):continue
                F+=[[p,q+n,q],[p,p+n,q+n]] if not fl else [[p,q,q+n],[p,q+n,p+n]]
    for i,fl in ((0,False),(m-1,True)):
        for j in range(n):
            p,q=i*n+j,i*n+(j+1)%n
            if open_ and np.cos(th[j])>np.cos(open_):continue
            F+=[[p,q,q+N],[p,q+N,p+N]] if not fl else [[p,q+N,q],[p,p+N,q+N]]
    return trimesh.Trimesh(np.array(V),np.array(F),process=False)
BONE=BON;TEN=hx('2a1420 4e2a38 784652 a46a6a c89088 e0b0a0 f0ccb8 f8e2d2 fff2e6 fffaf4');SLV=hx('08202a 0c3440 114c58 196872 26888c 3aa8a2 62c4b4 94dcc8 c4eedc e8fcf0')
def kp(d,**x):o=dict(im=d['im'],m=d['m'],z=d['z'].astype(np.float32),v=d['v'].astype(np.float32),e=d['e']);o.update(x);return o
def anat(w=300,h=520):
    M=bones();o={}
    R2=lambda parts,**k:ren(parts,RA,CAM,PPM,w,h,**k)
    near=['radius','scaphoid','lunate','trapezium','trapezoid','mc1','ph11','ph12']
    o['bone']=kp(R2([(k,m,BONE) for k,m in M.items()],aon=18,seed=1))
    T=cKDTree(APL);T2=cKDTree(EPB)
    def tend(b):
        d=R2([('apl',tube(APL,radii(APL,.27,b)),TEN),('epb',tube(EPB,radii(EPB,.21,b)),TEN)],aon=12,bump=.25,seed=2,edge=.10)
        X=d['X'];s=np.zeros((h,w),np.float32);a=T.query(X)[1];e=T2.query(X)[1]
        al=np.r_[0,np.cumsum(np.linalg.norm(np.diff(APL,axis=0),axis=1))];el=np.r_[0,np.cumsum(np.linalg.norm(np.diff(EPB,axis=0),axis=1))]
        s=np.where(d['pid']==0,al[a],el[e]).astype(np.float32)
        P_=np.where((d['pid']==0)[...,None],APL[a],EPB[e]);q=X-P_;ang=np.arctan2(q[...,2],q[...,0])
        return kp(d,s=s,ang=ang.astype(np.float32),y=X[...,1].astype(np.float32),pid=d['pid'].astype(np.int8))
    o['ten']=[tend(b) for b in (0.,.15,.32,.5)]
    o['slv']=[]
    for k in (0,.33,.66,1.):
        d=R2([('s',sleeve(k),SLV)],aon=10,bump=.3,seed=3,edge=.10);o['slv'].append(kp(d,y=d['X'][...,1].astype(np.float32),x=d['X'][...,0].astype(np.float32),zz=d['X'][...,2].astype(np.float32)))
    d=R2([('s',sleeve(.9,open_=1.15),SLV)],aon=10,bump=.3,seed=3,edge=.10);o['open']=kp(d,y=d['X'][...,1].astype(np.float32),x=d['X'][...,0].astype(np.float32),zz=d['X'][...,2].astype(np.float32))
    # skin of the same hand, for the ghost and the dissolve
    z={f:(0,0,0) for f in range(1,6)};m,r,I=build(curl=z,spr={f:0 for f in range(1,6)});sk=trimesh.Trimesh(tocm(m.vertices),m.faces,process=False)
    if sk.volume<0:sk.invert()
    d=R2([('sk',sk,hx('2a0d12 4c1a1c 74302a 9a4a38 ba664a d48660 e6a67c f2c29a fadcb8 fff0d8'))],aon=14,bump=.6,edge=.3);o['skin']=kp(d)
    o['px']={n:px(d,P).astype(np.float32) for n,P in (('apl',APL),('epb',EPB))}
    o['pts']={k:px(d,v).astype(float) for k,v in dict(sty=(2.3,.4,-.5),mid=(2.9,-.6,-.45),lo=(2.6,-1.65,-.45),hi=(2.7,.35,-.45),mc=(3.2,3.6,-1.1),ph=(4.6,5.7,-1.9)).items()}
    dump('anat',o);return o
def comp(o,i=0,j=0):
    im=np.zeros((520,300,3),np.uint8);im[:]=(24,20,48);sk=o['skin'];im[sk['m']]=(60,40,70);b=o['bone'];im[b['m']]=b['im'][b['m']];t=o['ten'][j];k=t['m']&(t['z']>b['z']-.05);im[k]=t['im'][k];s=o['slv'][i];k=s['m']&(s['z']>np.maximum(b['z'],t['z']));im[k]=s['im'][k];return im
if __name__=='__main__':
    t=time.time();o=anat();see([o['skin']['im'],comp(o),comp(o,3,3)],'anat.png',2);print(time.time()-t)
