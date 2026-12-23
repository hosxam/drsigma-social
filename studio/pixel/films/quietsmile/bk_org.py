"""real meshes: kidneys (HRA), bladder, pipes between; a cut kidney; a white cell"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O,pickle,time;t0=time.time()
from scipy.interpolate import CubicSpline
A='/home/claude/px/vid/quietsmile/a/';T='/home/claude/px/vid/quietsmile/t/'
def loft(R):
    n=len(R[0]);V=np.concatenate(R);F=[]
    for j in range(len(R)-1):
        for i in range(n):a,b=j*n+i,j*n+(i+1)%n;F+=[[a,b,a+n],[b,b+n,a+n]]
    return trimesh.Trimesh(V,np.array(F),process=False)
def tube(P,r,n=16):
    P=np.array(P,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;a=np.cross(T,np.array([.31,.2,.93]));a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;b=np.cross(T,a);r=np.broadcast_to(r,(len(P),));th=np.linspace(0,2*np.pi,n,endpoint=False);return loft([P[i]+r[i]*(np.cos(th)[:,None]*a[i]+np.sin(th)[:,None]*b[i]) for i in range(len(P))])
def spl(p,n=90):p=np.array(p,float);u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];return CubicSpline(u,p)(np.linspace(0,u[-1],n))
cat=lambda *m:trimesh.util.concatenate(list(m))
URL=spl([(.056,.302,-.016),(.047,.288,-.010),(.043,.25,-.006),(.038,.20,.002),(.036,.155,-.004),(.047,.105,-.028),(.045,.062,-.034),(.021,.041,-.011)]);URR=spl([(-.052,.290,.002),(-.044,.276,.004),(-.040,.24,.004),(-.036,.20,.006),(-.036,.155,-.002),(-.047,.105,-.026),(-.046,.066,-.034),(-.027,.046,-.012)])
rw=np.interp(np.linspace(0,1,90),[0,.05,.12,1],[.0085,.0072,.0046,.0044])
O._C['uL']=[('uL',tube(URL,rw))];O._C['uR']=[('uR',tube(URR,rw))]
v=lambda x,r:tube(spl([(x,.46,-.036),(x,.32,-.034),(x*1.02,.215,-.030)],40),r)
O._C['ao']=[('ao',cat(v(.010,.0085),tube(spl([(.010,.218,-.030),(.030,.18,-.022),(.052,.13,-.03),(.066,.05,.0)],40),.0055),tube(spl([(.010,.218,-.030),(-.012,.18,-.022),(-.045,.13,-.03),(-.062,.05,.0)],40),.0055),tube(spl([(.010,.315,-.034),(.03,.31,-.032),(.056,.306,-.024)],14),.0036),tube(spl([(.010,.305,-.036),(-.02,.30,-.038),(-.052,.294,-.008)],14),.0036)))]
O._C['vc']=[('vc',cat(v(-.012,.0105),tube(spl([(-.012,.312,-.028),(.02,.313,-.018),(.054,.300,-.014)],14),.0046),tube(spl([(-.012,.29,-.028),(-.03,.288,-.016),(-.052,.286,.002)],14),.0046),tube(spl([(-.012,.222,-.032),(.012,.18,-.034),(.044,.12,-.044),(.060,.04,-.02)],40),.0066),tube(spl([(-.012,.222,-.032),(-.020,.18,-.034),(-.040,.12,-.044),(-.056,.04,-.02)],40),.0066)))]
KID=hx('240612 460e1e 701a2c 98283a ba3e46 d45c56 e87e6e f6a48c fcc8b0 ffe6d6 ffffff');UR=hx('3a1a22 642c30 904838 b86c44 d8945a eeb87c f8d4a0 fee8c4 fff6e4 ffffff ffffff');BLD=hx('2a0a22 501638 7e284e a83e60 c85c72 e08088 f0a4a0 fac6ba ffe2d6 fff4ee ffffff')
K=[('k1.glb','capsule',KID,'lobe'),('kr.glb','capsule',KID,'lobe')];VS=[('ao','.','artery','smooth'),('vc','.','vein','smooth')]
c=np.array([-.005,.018,.018]);big=lambda v,n:(v-c)*[1.35,1.55,1.3]+c+[0,.008,0] if 'bladder' in n or n[:2]=='VH' and False else v
def pk(d):return dict(im=d['im'],m=d['m'],view=d['view'])
def tract(w,h,ppm,cen,aon=20):
    CM=dict(cen=cen,ext=h/ppm,w=w,h=h,yaw=0,pitch=0,aol=.025,aon=aon);bl=[('bladder','fundus|trigone|neck',BLD,'lobe')]
    a=sprite(K+VS+[('uL','.',UR,'tube'),('uR','.',UR,'tube')],**CM);b=sprite(bl,deform=lambda v,n:(v-c)*[1.35,1.55,1.3]+c+[0,.010,0],**CM);p=a['pix'];q=lambda P:np.stack(p(P),1).astype(np.float32)
    return dict(vs=pk(sprite(VS,**CM)),org=pk(a),bl=pk(b),UL=q(URL),UR=q(URR),bc=q(c[None]+[0,.010,0])[0],kL=q(np.array([[.085,.303,-.02]]))[0],kR=q(np.array([[-.085,.290,.0]]))[0])
if __name__=='__main__':
    o=dict(big=tract(300,520,1180,(0,.178,0)),small=tract(110,124,242,(0,.178,0)));print(time.time()-t0,o['big']['bc'],o['big']['kL'],flush=True)
    import importlib.util as iu;sp=iu.spec_from_file_location('kidcut','/home/claude/px/mesh/kid.py');hrt=iu.module_from_spec(sp);sp.loader.exec_module(hrt)
    o['cut']=hrt.kidney('k1.glb',300,520,False,ext=.158,tilt=0,aon=20);print(time.time()-t0,{k:v if k in('hil',) else 0 for k,v in o['cut'][2].items()},flush=True)
    m=trimesh.creation.icosphere(subdivisions=5);vv=np.asarray(m.vertices);R=1+.07*vn(vv,2.2,3)+.055*vn(vv,5.5,4)+.03*vn(vv,12,6);O._C['wbc']=[('wbc',trimesh.Trimesh(vv*R[:,None],m.faces,process=False))]
    WB=hx('1c1a3c 2e3060 465088 6074ac 7e98c8 9cb8dc b8d2ea d2e6f4 e8f4fa fafeff ffffff');o['wbc']=[(lambda d:(d['im'],d['m']))(sprite([('wbc','.',WB,'wet')],150,150,ext=2.45,cen=(0,0,0),yaw=8*np.sin(i/4*2*np.pi),pitch=4*np.cos(i/4*2*np.pi),aon=24,aol=.5,edge=.05)) for i in range(4)]
    pickle.dump(o,open(A+'org.pkl','wb'));z=[]
    b=o['big'];a=np.full((520,300,3),(16,18,44),np.uint8);
    for k in('org','bl'):a[b[k]['m']]=b[k]['im'][b[k]['m']]
    z.append(a);s=o['small'];a=np.full((520,150,3),(90,120,200),np.uint8)
    for k in('org','bl'):a[:124,:110][s[k]['m']]=s[k]['im'][s[k]['m']]
    a[200:350][o['wbc'][0][1]]=o['wbc'][0][0][o['wbc'][0][1]];z.append(a);a=o['cut'][0].copy();a[~o['cut'][1]]=(16,18,44);z.append(a);import cv2;cv2.imwrite(T+'org.png',np.concatenate(z,1)[...,::-1]);print(time.time()-t0)
