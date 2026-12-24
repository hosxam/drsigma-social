"""the glass man at lunch: shirt outline, gut, kidneys with their pipes"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
import organ as O
from organ import *
from scipy.interpolate import CubicSpline
A='/home/claude/px/vid/lunchdate/a/';T='/home/claude/px/vid/lunchdate/t/'
def spl(p,n=60):p=np.array(p,float);u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];return CubicSpline(u,p)(np.linspace(0,u[-1],n))
def tube(P,r,n=14):
    P=np.array(P,float);T_=np.gradient(P,axis=0);T_/=np.linalg.norm(T_,axis=1,keepdims=True)+1e-9;a=np.cross(T_,np.array([.31,.2,.93]));a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;b=np.cross(T_,a);r=np.broadcast_to(r,(len(P),));th=np.linspace(0,2*np.pi,n,endpoint=False)
    V=np.concatenate([P[i]+r[i]*(np.cos(th)[:,None]*a[i]+np.sin(th)[:,None]*b[i]) for i in range(len(P))]);F=[]
    for i in range(len(P)-1):
        for j in range(n):p,q=i*n+j,i*n+(j+1)%n;F+=[(p,q,p+n),(q,q+n,p+n)]
    m=trimesh.Trimesh(V,np.array(F),process=False);m.fix_normals();return m
UL=spl([(.056,.302,-.016),(.047,.288,-.010),(.043,.25,-.006),(.038,.20,.002),(.036,.155,-.004),(.047,.105,-.028),(.045,.062,-.034),(.021,.041,-.011)]);UR=spl([(-.052,.290,.002),(-.044,.276,.004),(-.040,.24,.004),(-.036,.20,.006),(-.036,.155,-.002),(-.047,.105,-.026),(-.046,.066,-.034),(-.027,.046,-.012)])
O._C['u']=[('u',trimesh.util.concatenate([tube(UL,.0040),tube(UR,.0040)]))]
ves=lambda x:tube(spl([(x,.62,-.028),(x,.40,-.024),(x*1.02,.215,-.022)],30),.0085)
O._C['ao']=[('ao',trimesh.util.concatenate([ves(.010),tube(spl([(.010,.315,-.024),(.03,.31,-.026),(.056,.306,-.022)],14),.0036),tube(spl([(.010,.305,-.030),(-.02,.30,-.034),(-.052,.294,-.004)],14),.0036)]))]
O._C['vc']=[('vc',trimesh.util.concatenate([ves(-.014),tube(spl([(-.014,.312,-.02),(.02,.313,-.012),(.054,.300,-.012)],14),.0042),tube(spl([(-.014,.29,-.02),(-.03,.288,-.01),(-.052,.286,.004)],14),.0042)]))]
KID=hx('2a0810 541218 7c2024 a23232 c04a42 d86a56 e88c70 f4b094 fbd2ba ffece0 ffffff');UP=hx('4a2414 74401e 9c602e c08444 dca660 efc484 f8daa8 fdebc8 fff6e4 ffffff ffffff')
K=dict(w=300,h=520,ext=.80,cen=(0,.30,0),yaw=0,pitch=3,aon=20)
o={};k=lambda d:{a:b for a,b in d.items() if a in('im','m','view')}
m0=sprite([('skinm','.','skin','skin')],**K)['m'].astype(np.uint8);yy=np.arange(520)[:,None];c_=m0.copy();c_[330:]=np.maximum(c_[330:],(np.abs(np.arange(300)[None]-150)<np.interp(yy[330:],[330,520],[108,124])).astype(np.uint8));o['skin']=dict(m=cv2.dilate(c_,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))>0);o['gut']=k(sprite([('sbowel','.','gut','tube'),('colon','.','colon','haustra')],**K));o['kid']=k(sprite([('k1.glb','capsule',KID,'lobe'),('kr.glb','capsule',KID,'lobe'),('u','.',UP,'tube'),('ao','.','artery','smooth'),('vc','.','vein','smooth'),('bladder','.','uterus','lobe')],**K))
pickle.dump(o,open(A+'body.pkl','wb'));show([o['gut'],o['kid']],T+'body.png',k=1)
