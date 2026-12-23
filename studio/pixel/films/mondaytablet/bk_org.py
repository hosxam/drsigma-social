"""the man as an x-ray ghost, his real pancreas in place, then alone and large; kidneys behind the belly with vessels"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O
HERE='/home/claude/px/vid/mondaytablet/';GH=hx('0a1428 10203c 163056 1e4470 285a8a 3672a2 4a8cb6 66a6c8 8ac2d8 b4dce8 e0f4f8')
src=open('/home/claude/px/vid/stone/bakeit.py').read()
from scipy.interpolate import CubicSpline
def spl(p,n=60):p=np.array(p,float);u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];return CubicSpline(u,p)(np.linspace(0,u[-1],n))
def tube(P,r,n=16):
    P=np.array(P,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;a=np.cross(T,np.array([.31,.2,.93]));a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;b=np.cross(T,a);r=np.broadcast_to(r,(len(P),));th=np.linspace(0,2*np.pi,n,endpoint=False)
    V=np.concatenate([P[i]+r[i]*(np.cos(th)[:,None]*a[i]+np.sin(th)[:,None]*b[i]) for i in range(len(P))]);F=[(j*n+i,(j+1)*n+i,j*n+(i+1)%n) for j in range(len(P)-1) for i in range(n)]+[(j*n+(i+1)%n,(j+1)*n+i,(j+1)*n+(i+1)%n) for j in range(len(P)-1) for i in range(n)];m=trimesh.Trimesh(V,np.array(F),process=False);m.fix_normals();return m
cat=lambda *m:trimesh.util.concatenate(list(m))
URL=spl([(.056,.302,-.016),(.047,.288,-.010),(.043,.25,-.006),(.038,.20,.002),(.036,.155,-.004),(.047,.105,-.028),(.045,.062,-.034),(.021,.041,-.011)]);URR=spl([(-.052,.290,.002),(-.044,.276,.004),(-.040,.24,.004),(-.036,.20,.006),(-.036,.155,-.002),(-.047,.105,-.026),(-.046,.066,-.034),(-.027,.046,-.012)])
O._C['m_ur']=[('m_ur',cat(tube(URL,.0040),tube(URR,.0040)))];ves=lambda x:tube(spl([(x,.62,-.028),(x,.40,-.024),(x*1.02,.10,-.022)],30),.0095)
AL=spl([(.010,.315,-.024),(.03,.31,-.026),(.056,.306,-.022)],14);AR=spl([(.010,.305,-.030),(-.02,.30,-.034),(-.052,.294,-.004)],14);VL=spl([(-.014,.312,-.02),(.02,.313,-.012),(.054,.300,-.012)],14);VR=spl([(-.014,.29,-.02),(-.03,.288,-.01),(-.052,.286,.004)],14)
O._C['m_ao']=[('m_ao',cat(ves(.012),tube(AL,.0044),tube(AR,.0044)))];O._C['m_vc']=[('m_vc',cat(ves(-.016),tube(VL,.0052),tube(VR,.0052)))]
KID=hx('2a0810 541218 7c2024 a23232 c04a42 d86a56 e88c70 f4b094 fbd2ba ffece0 ffffff');UR=hx('4a2414 74401e 9c602e c08444 dca660 efc484 f8daa8 fdebc8 fff6e4 ffffff ffffff')
pk=lambda d:dict(im=d['im'],m=d['m'],pid=d['pid'],view=d['view'])
if __name__=='__main__':
    o={};K=dict(w=300,h=520,cen=(.0,.50,0),ext=.80,yaw=0,pitch=0,aon=18)
    o['liv']=pk(sprite([('liver','.','liver','lobe'),('spleen','.','spleen','lobe'),('sbowel','.','gut','tube'),('colon','.','colon','haustra')],**K));d=sprite([('pancreas','.','pancreas','lobe')],**K);o['panc']=pk(d);ys,xs=np.nonzero(d['m']);o['pc']=(float(xs.mean()),float(ys.mean()))
    v=np.concatenate([np.asarray(m.vertices) for _,m in O._load('pancreas')]);print('pancreas',v.min(0),v.max(0),names('pancreas'));c=(v.min(0)+v.max(0))/2;print(names('sbowel'))
    K2=dict(w=420,h=380,ext=.185,cen=(c[0],c[1]-.004,c[2]),yaw=0,pitch=8,aon=28,aol=.012)
    a=sprite([('sbowel','duoden','gut','tube'),('spleen','.','spleen','lobe'),('pancreas','.','pancreas','lobe')],**K2);o['big']=pk(a);o['bigp']=np.isin(a['pid'],[i for i,n in enumerate(a['names']) if 'pancrea' in n.lower()]);print(a['names'])
    MP=dict(cen=(.0,.275,0),ext=.44,w=300,h=520,yaw=0,pitch=3,aol=.03,aon=22)
    d=sprite([('m_ur','.',UR,'tube'),('m_ao','.','artery','smooth'),('m_vc','.','vein','smooth'),('k1.glb','capsule',KID,'lobe'),('kr.glb','capsule',KID,'lobe')],**MP);o['kid']=pk(d);o['kidm']=d['pid']>=3
    P=lambda q:np.stack(d['pix'](q),1);o['paths']=dict(AL=P(AL),AR=P(AR),VL=P(VL),VR=P(VR),UL=P(URL),UR=P(URR),AO=P(spl([(.012,.60,-.02),(.012,.10,-.02)],30)),VC=P(spl([(-.016,.10,-.02),(-.016,.60,-.02)],30)))
    pickle.dump(o,open(HERE+'a/org.pkl','wb'));show([o['liv'],o['panc'],o['big'],o['kid']],HERE+'t/o.png',bg=(20,24,40),k=1)
