"""seen from behind: ghost of the clothed man, spine, kidneys, their vessels and tubes down to the bladder; kidney cut open; the knee from the side, bending"""
import time;t0=time.time()
from geo import *
import pickle
which=sys.argv[1:]
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
BV='bv.glb';KID=hx('2a0810 541218 7c2024 a23232 c04a42 d86a56 e88c70 f4b094 fbd2ba ffece0 ffffff')
O._C['h_trou']=[('h_trou',trousers(-.80,.012))];O._C['h_shirt']=[('h_shirt',RAW['h_shirt'])]
pk=lambda d,*k:{a:d[a] for a in('im','m','view')+k}
from scipy.interpolate import CubicSpline
def spl(p,n=60):p=np.array(p,float);u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];return CubicSpline(u,p)(np.linspace(0,u[-1],n))
def tube(P,r,n=14):
    P=np.array(P,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;a=np.cross(T,np.array([.31,.2,.93]));a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;b=np.cross(T,a);r=np.broadcast_to(r,(len(P),));th=np.linspace(0,2*np.pi,n,endpoint=False);return loft([P[i]+r[i]*(np.cos(th)[:,None]*a[i]+np.sin(th)[:,None]*b[i]) for i in range(len(P))])
UL=spl([(.060,.302,-.018),(.047,.288,-.010),(.043,.25,-.006),(.038,.20,.002),(.040,.12,-.012),(.044,.05,-.040),(.024,.0,-.020)]);URR=spl([(-.052,.290,.002),(-.044,.276,.004),(-.040,.24,.004),(-.036,.20,.006),(-.040,.12,-.010),(-.044,.05,-.038),(-.024,.0,-.020)])
AO=spl([(.010,.62,-.040),(.009,.50,-.040),(.010,.40,-.034),(.012,.30,-.030),(.012,.17,-.026)],40)
O._C['ur']=[('ur',cat(tube(UL,.0036),tube(URR,.0036)))];O._C['aor']=[('aor',tube(AO,.0100,22))]
UR=hx('4a2c08 744c10 a0741c c89a30 e4bc4c f4d468 fce488 fff0ac fff8cc fffce4 ffffff')
SK=[('h_skinc','.','skin','skin'),('h_shirt','.',hx('04140e 08261a 0e3c28 165438 226e4a 34885c 509f74 78b892 a8d2b4 d8ecda f2faf2'),'bone'),('h_trou','.',hx('080c20 0f1632 182246 22305c 2e4074 3c528c 5068a4 6c84b8 90a4cc b8c6de e0e6f0'),'bone')]
KK=[('k1.glb','capsule',KID,'lobe'),('kr.glb','capsule',KID,'lobe')]
def back():
    c=dict(cen=(0,.24,0),ext=.98,w=300,h=520,yaw=180,pitch=0,aol=.03,aon=14);z=sprite(SK,**c);o={'skin':pk(z)};o['trou']=np.isin(z['pid'],[i for i,n in enumerate(z['names']) if n=='h_trou']);d=sprite(KK+[('ur','.',UR,'tube'),(BV,'renal_artery','artery','smooth'),('aor','.','artery','smooth'),(BV,'renal_vein|inferior_vena','vein','smooth')],**c);o['kid']=pk(d);o['kidpid']=d['pid']
    try:o['bl']=pk(sprite([('bladder','fundus|dome|neck',UR,'wet')],**c))
    except AssertionError:pass
    f=d['pix'];o['ul'],o['ur'],o['ao']=[np.stack(f(q),1) for q in(UL,URR,AO)];o['kc']=[np.stack(f(np.concatenate([np.asarray(m.vertices) for n,m in O._load(k) if 'capsule' in n]).mean(0)[None]),1)[0] for k in('k1.glb','kr.glb')];return o
def knee():
    """side view, his left leg from the outside; the shin turns about the joint"""
    J0=np.array([.146,-.418,-.012]);fr=[]
    for a in(78,62,46,30,14):
        R=rot(a,0,0);Rp=rot(a*.62,0,0)
        def df(v,n):
            if re.search('tibia|fibula|menisc',n):return (v-J0)@R.T+J0
            if 'patella_L' in n:return (v+np.array([0,0,-.021])-J0)@Rp.T+J0
            return v
        c=dict(cen=(.146,-.43,-.0),ext=.46,w=300,h=520,yaw=-90,pitch=0,roll=-62,aol=.03,aon=16);d=sprite([('knee','menisc|articular','cart','cartilage'),('knee','^(?!.*(menisc|articular)).*$','bone','bone')],deform=df,**c)
        P=dict(knL=(a,0,0));f=poser(P);v,F_=np.asarray(O._C['h_trou'][0][1].vertices),O._C['h_trou'][0][1].faces;s=sprite([('h_trou','.','skin','bone')],deform=lambda q,n:np.where((q[:,0]>0.012)[:,None],f(q,'h_trou'),np.array([.1,9.,0.])),**dict(c,aon=4))
        fl=lambda q:dict(im=q['im'][:,::-1].copy(),m=q['m'][:,::-1].copy());pt=np.stack(d['pix'](J0[None]),1)[0];fr.append(dict(b=fl(d),s=fl(s),pt=(299-float(pt[0]),float(pt[1]))));print(a,time.time()-t0,flush=True)
    return fr
if 'back' in which:o=back();dump('back',o);b=[o['skin'],o['kid']]+([o['bl']] if 'bl' in o else [])
if 'kidney' in which:
    c0=np.concatenate([np.asarray(m.vertices) for n,m in O._load('k1.glb') if 'capsule' in n]).mean(0);d=sprite([('k1.glb','capsule',KID,'lobe'),('ur','.',UR,'tube'),(BV,'renal_artery','artery','smooth'),(BV,'renal_vein','vein','smooth')],cen=(c0[0]*.80,c0[1]-.005,c0[2]),ext=.215,w=300,h=520,yaw=0,pitch=0,aol=.03,aon=16);z=pk(d);z['kc']=np.stack(d['pix'](c0[None]),1)[0];z['pid']=d['pid'];dump('kidney',z);b=[d]
if 'knee' in which:o2=knee();dump('knee',o2);b=[o2[0]['s'],o2[0]['b'],o2[2]['s'],o2[2]['b'],o2[4]['b']]
import organ;organ.show(b,HERE+'t/b.png',(20,20,60),1)
