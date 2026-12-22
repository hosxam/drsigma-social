import sys;sys.path.insert(0,'/home/claude/px/vid/battery')
from rend import *
import organ as O
from organ import load
from scipy.interpolate import CubicSpline
def G(f,rx='.'):
    import re;return [trimesh.Trimesh(np.asarray(m.vertices),m.faces,process=False) for n,m in load(f) if re.search(rx,n)]
cat=lambda ms:trimesh.util.concatenate(ms)
EP=np.array([(-.003,.715,.018),(-.003,.69,.014),(-.002,.655,.010),(.001,.61,-.010),(.003,.572,-.024),(.001,.54,-.030),(-.002,.50,-.024),(.002,.455,-.014),(.012,.415,.004),(.026,.392,.018)])
_s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(EP,axis=0),axis=1))];ES=CubicSpline(_s/_s[-1],EP);BY=.566;_u=np.linspace(0,1,400);UB=_u[np.argmin(np.abs(ES(_u)[:,1]-BY))];BC=ES(UB)
def sweep(S,rad,n=120,k=28):
    """rad(u)->(rx,rz)"""
    V=[];
    for u in np.linspace(0,1,n):
        p=S(u);t=S(u,1);t/=np.linalg.norm(t);e1=np.array([1,0,0])-t*t[0];e1/=np.linalg.norm(e1);e2=np.cross(t,e1);a,b=rad(u)
        for j in range(k):q=2*np.pi*j/k;V.append(p+e1*a*math.cos(q)+e2*b*math.sin(q))
    F=[]
    for i in range(n-1):
        for j in range(k):a,b,c,d=i*k+j,i*k+(j+1)%k,(i+1)*k+j,(i+1)*k+(j+1)%k;F+=[[a,b,d],[a,d,c]]
    V=np.array(V);m=trimesh.Trimesh(V,F,process=False);m.fix_normals();return m
RB=.0165
def rad(u,bulge=1.):
    d=(ES(u)[1]-BY)/.024;w=math.exp(-abs(d)**3)*bulge;return .0072+.0110*w,.0062+.0012*w
ESO=sweep(ES,rad);ESO0=sweep(ES,lambda u:rad(u,0.))
SP=CubicSpline(np.linspace(0,1,6),[(.022,.398,.014),(.040,.392,.026),(.058,.365,.040),(.050,.325,.052),(.018,.305,.058),(-.008,.312,.054)])
STO=sweep(SP,lambda u:((.012+.028*math.sin(math.pi*min(1,u*1.05+.10))**.7,)*2))
AO=G('bv.glb','ascending_aorta|aortic_arch|descending_aorta|left_subclavian_artery|left_common_carotid|brachiocephalic_artery')
HT=[m for m in G('h1.glb','ventricle|atrium')]
TRC=G('hra/trachea.glb')+G('hra/bronchus.glb');LAR=G('hra/larynx.glb','thyroid|cricoid')
LUN=[m for m in G('hra/lung.glb','(?i)lobe|segment|lingul')] or G('hra/lung.glb')
SK=G('hra/skinm.glb')[0]
P_=O.P_
if __name__=='__main__':
    # --- mediastinum close views
    def med(yaw,pitch=4,ext=.150,w=300,h=520,cy=.560,eso=True):
        L=[(cat(TRC),P_['cart'],.25),(cat(AO),P_['artery'],.35)]
        if eso:L.append((ESO,P_['gut'],.35))
        R=nview(yaw,pitch);c=np.array([.003,cy,-.004]);return scene(L,R,c,ext,w,h,aol=.02,aon=16,shadow=True,edge=.02,line=(20,3,10)),R,c
    if len(sys.argv)>1:
        o=[]
        for y in map(float,sys.argv[1:]):
            d,_,_=med(y,ext=.19,w=200,h=300);a=d['im'];a[~d['m']]=(24,26,44);o.append(a)
        cv2.imwrite('/tmp/bt/med.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0));sys.exit()
