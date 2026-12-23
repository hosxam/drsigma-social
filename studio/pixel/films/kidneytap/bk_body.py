"""all inside views in one body frame: whole-body ghost, torso, chest veins, kidney with its artery, knee"""
import time;t0=time.time()
from geo import *
import pickle
which=sys.argv[1:]
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
BV='bv.glb';KID=hx('2a0810 541218 7c2024 a23232 c04a42 d86a56 e88c70 f4b094 fbd2ba ffece0 ffffff');ART=hx('2c0408 560a12 861420 b4242c d83e3a f0604e fc8a6c ffb494 ffd8bc fff0e2 ffffff')
SHL=trousers(-.80,.012);O._C['h_trou']=[('h_trou',SHL)];O._C['h_shirt']=[('h_shirt',RAW['h_shirt'])]
pk=lambda d,*k:{a:d[a] for a in('im','m','view')+k}|{'z':(((d['P']-d['view']['c'])@d['view']['R'].T)[...,2]).astype(np.float16)}
G=lambda f,rx:[(n,m) for n,m in O._load(f) if re.search(rx,n)]
T_RX='(?i)bronchus|posterior_basal';NO='(?i)cartil|segment'
def tree(d):return [(n,trimesh.Trimesh(np.asarray(m.vertices)+np.asarray(m.vertex_normals)*d,m.faces,process=False)) for n,m in O._load('lung') if re.search(T_RX,n) and not re.search(NO,n)]
def fat(rx,d):return [(n,trimesh.Trimesh(np.asarray(m.vertices)+np.asarray(m.vertex_normals)*d,m.faces,process=False)) for n,m in G(BV,rx)]
for k,d in(('tthin',.0002),('tfat',.0021)):O._C[k]=tree(d)+fat('pulmonary_vein',.0+d*1.2)
HC=np.array([.040,.462,.045])
def sq(k):return lambda v,n:v-(v-HC)*(k*np.exp(-(np.linalg.norm(v-HC,axis=1)/.055)**2))[:,None]
HEART=[('h1.glb','ventricle|septum|atrium','artery','wet'),(BV,'(?<!v)cardiac_v|coronary_sinus|vein_of_left|left_marg|diagonal|coronary_artery|descending_artery|marginal_artery$','pancreas','smooth'),(BV,'ascending_aorta|aortic_arch|brachioceph.*artery|subclav','artery','smooth'),(BV,'pulmonary_trunk|pulmonary_artery','vein','smooth'),(BV,'superior_vena|brachiocephalic_vein','vein','smooth')]
def heart(cam,n=8):return [pk(sprite(HEART,deform=sq(.075*np.sin(np.pi*min(1,i/n*1.6))**2),**cam)) for i in range(n)]
SK=[('h_skinc','.','skin','skin'),('h_shirt','.','skin','bone'),('h_trou','.','skin','bone')];SKB_=SK+[('h_boot','.','skin','bone')]
KA=[(BV,'renal_artery','artery','smooth'),('aor','.','artery','smooth')];KV=KA+[(BV,'ascending_aorta(?!.)','artery','smooth')][:0]+[(BV,'renal_vein|inferior_vena','vein','smooth')]
KK=[('k1.glb','capsule',KID,'lobe'),('kr.glb','capsule',KID,'lobe')]
def tube(P,r,n=14):
    P=np.array(P,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;a=np.cross(T,np.array([.31,.2,.93]));a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;b=np.cross(T,a);r=np.broadcast_to(r,(len(P),));th=np.linspace(0,2*np.pi,n,endpoint=False);return loft([P[i]+r[i]*(np.cos(th)[:,None]*a[i]+np.sin(th)[:,None]*b[i]) for i in range(len(P))])
from scipy.interpolate import CubicSpline
def spl(p,n=60):p=np.array(p,float);u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];return CubicSpline(u,p)(np.linspace(0,u[-1],n))
O._C['ur']=[('ur',cat(tube(spl([(.060,.302,-.018),(.047,.288,-.010),(.043,.25,-.006),(.038,.20,.002),(.036,.155,-.004),(.047,.105,-.028)]),.0032),tube(spl([(-.052,.290,.002),(-.044,.276,.004),(-.040,.24,.004),(-.036,.20,.006),(-.036,.155,-.002),(-.047,.105,-.026)]),.0032)))]
UR=hx('4a2414 74401e 9c602e c08444 dca660 efc484 f8daa8 fdebc8 fff6e4 ffffff ffffff')
O._C['aor']=[('aor',tube(spl([(.010,.62,-.040),(.009,.50,-.040),(.010,.40,-.034),(.012,.30,-.030),(.012,.17,-.026)],40),.0100,22))]
B={}
def full():
    c=dict(cen=(0,-.10,0),ext=2.35,w=300,h=520,yaw=0,pitch=0,aol=.1,aon=14);d=sprite(SKB_,**c);o={'skin':pk(d)};o['org']=pk(sprite([('lung','(?i)segment','lung','lung')]+KK,**c));o['heart']=pk(sprite(HEART,**c));o['bone']=pk(sprite([('knee','.','bone','bone')],**c));return o
def torso():
    c=dict(cen=(0,.36,0),ext=.80,w=300,h=520,yaw=0,pitch=0,aol=.03,aon=16);o={'skin':pk(sprite(SK,**c)),'lung':pk(sprite([('lung','(?i)segment','lung','lung')],**c)),'kid':pk(sprite(KK+KV+[('ur','.',UR,'tube')],**c)),'air':pk(sprite([('trachea','.','cart','cartilage'),('bronchus','.','cart','cartilage')],**c)),'heart':heart(c)};return o
def chest():
    c=dict(cen=(0,.505,0),ext=.46,w=300,h=520,yaw=0,pitch=0,aol=.03,aon=16);o={'lung':pk(sprite([('lung','(?i)segment','lung','lung')],**c))}
    for k in('tthin','tfat'):d=sprite([(k,'.',ART,'wet')],**c);o[k]=pk(d);o[k]['d']=np.where(d['m'],np.linalg.norm(d['P']-np.array([.006,.495,.01]),axis=-1),9).astype(np.float32)
    o['heart']=heart(c);d=sprite([('trachea','.','cart','cartilage')],**dict(c,aon=2));f=d['pix'];o['LA']=np.stack(f(np.array([[.006,.495,.01]])),1)[0];o['LV']=np.stack(f(np.array([[.055,.455,.05]])),1)[0];return o
def kidney():
    c=dict(cen=(.050,.303,-.01),ext=.225,w=300,h=520,yaw=0,pitch=2,aol=.03,aon=22);d=sprite([KK[0]]+KV+[('ur','.',UR,'tube')],**c);o={'kid':pk(d),'kidA':pk(sprite([KK[0]]+KA+[('ur','.',UR,'tube')],**c))}
    c2=dict(c);o['cut']=pk(sprite([('k1.glb','pyramid|papilla',hx('24060c 4a0e1a 721a2a 98303c b84a50 d06a68 e48e84 f2b4a4 fbd6c6 fff0e6 ffffff'),'tube')],**c2));f=d['pix'];A=np.concatenate([np.asarray(m.vertices) for n,m in G(BV,'left_renal_artery')]);o['art']=np.stack(f(A),1);return o
def knee():
    c=dict(cen=(.146,-.40,0),ext=.44,w=300,h=520,yaw=-14,pitch=3,aol=.03,aon=20);d=sprite([('knee','.','bone','bone')],**c);o={'bone':pk(d),'skin':pk(sprite([('h_trou','.','skin','bone')],**c)),'pt':np.stack(d['pix'](np.array([[.146,-.42,.02]])),1)[0]}
    men=trimesh.creation.torus(.026,.0075,40,12);v=np.asarray(men.vertices)[:,[0,2,1]]*[1.15,.75,.95];O._C['men']=[('men',cat(trimesh.Trimesh(v+[.127,-.4245,-.022],men.faces,process=False),trimesh.Trimesh(v+[.163,-.4215,-.022],men.faces,process=False)))]
    o['joint']=pk(sprite([('knee','.','bone','bone'),('men','.','cart','cartilage')],**c));return o
for k,f in dict(full=full,torso=torso,chest=chest,kidney=kidney,knee=knee).items():
    if k in which:dump('b_'+k,f())
