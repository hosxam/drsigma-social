"""him: nineteen, black wavy hair, ice-white T-shirt. two sizes. raised arm. headphones"""
import sys;sys.path.insert(0,'/home/claude/px/vid/quietburst')
import bm,body as Bd
from body import *
from bm import finish,bb
import organ as O
from scipy.optimize import minimize
A_='/home/claude/px/vid/quietburst/a/'
SKJ=hx('26100e 482018 6c3824 925234 b26e46 cc8c5e e0ac7e f0c8a0 fadfc0 fff0de fffaf2')
SHW=hx('1c2440 2e3a5e 485a82 667ca4 86a0c2 a6bed8 c2d6e8 daeaf4 ecf6fa f8fdff ffffff')
HRP=hx('030206 07050b 0d0912 140f1a 1c1624 271f31 362c42 4a3d57 66566f 8c7a90 b8a8b8')
bm.HAIR=HRP
def slim(v):v=v.copy();x,y,z=v.T;w=np.clip((.765-y)/.05,0,1)*np.clip((y-.60)/.05,0,1);v[:,0]=x*(1-.06*w);return v
def bust(**kw):
    df=lambda v,n:slim(v) if 'skin' in n.lower() else (np.array([0,.80,-.02])+(v-np.array([0,.80,-.02]))*np.array([1.025,1.075,1.045]))
    LY=[('skinm','.',SKJ,'skin'),('hair','.','bone','smooth')];d=sprite(LY,deform=df,**kw);d['bald']=sprite(LY[:1],deform=df,**kw);P=d['bald']['P'].copy();d=finish(d,True,HRP,SHW);d['Pb']=P;return d
VA=dict(w=330,h=560,ext=560/1250.,cen=(0,.745,0.),yaw=0,pitch=0);VB=dict(w=330,h=560,ext=560/980.,cen=(0,.700,0.),yaw=0,pitch=0)
def sv(n,d):pickle.dump(d,open(A_+n+'.pkl','wb'));print(n,flush=True)
sl=lambda d:{k:d[k] for k in('im','m','view')}
w=sys.argv[1:]
if 'face' in w:
    a=sl(bust(aon=20,**VA));b=sl(bust(aon=20,**VB));sv('face',(a,b));show([a,b],HERE+'t/face.png',bg=(80,40,90),k=1)
if 'arm' in w:
    m=O._C['h_skinc'][0][1];arm=lambda m,lo:trimesh.Trimesh(m.vertices,m.faces[(isarm(m.triangles_center))&(m.triangles_center[:,0]>0)],process=False)
    O._C['q_arm']=[('q_arm',arm(m,0))];m=O._C['h_shirt'][0][1];O._C['q_slv']=[('q_slv',arm(m,0))]
    S0=dict(shL=(0,0,-14),elL=(0,0,0))
    def pt(P,q):q=np.array(q,float);return poser(P)(q,'h_skinc')
    q_=O._C['q_arm'][0][1];v=np.asarray(q_.vertices)[np.unique(q_.faces)];tip=v[v[:,1].argmin()];wr=v[np.abs(v[:,1]-.10)<.006].mean(0);print('tip',tip,'wrist',wr)
    def P_of(a):return dict(shL=(a[0],a[1],a[2]),elL=(a[3],a[4],a[5]),twL=a[6])
    out=[]
    for tgt,tw_,el_ in (((-.045,.850,.150),(.075,.800,.150),(.255,.60,.12)),):
        def f(a):
            q=pt(P_of(a),[tip,wr,J['el']]);return 900*((q[0]-tgt)**2).sum()+900*((q[1]-tw_)**2).sum()+260*((q[2]-el_)**2).sum()+.000004*(np.array(a)**2).sum()
        best=None
        for x0 in((-60,0,-30,-90,0,0,0),(-90,20,0,-60,-40,0,-60),(-50,0,20,-110,0,40,40),(-80,-40,0,-100,0,0,0)):
            r=minimize(f,x0,method='Nelder-Mead',options=dict(maxiter=4000,maxfev=4000));print(r.fun,r.x.round());best=r if best is None or r.fun<best.fun else best
        X_=best.x
    pickle.dump(X_,open(A_+'armx.pkl','wb'));fr=[]
    for k in(0,.25,.5,.75,1.):
        x=np.array(X_)*k+np.array([0,0,-14,0,0,0,0])*(1-k);d=sl(sprite([('q_arm','.',SKJ,'skin'),('q_slv','.',SHW,'bone')],aon=14,aol=.05,edge=.006,deform=poser(P_of(x)),**VB));fr.append(d)
    sv('arm',fr);show(fr,HERE+'t/arm.png',bg=(80,40,90),k=1)
if 'phones' in w:
    SHELL=hx('0a1c1e 10343a 18525a 24747a 38969a 5ab6b4 86d0ca b2e6de d8f6f0 f4fffc ffffff');PAD=hx('0a0810 14101c 201a2a 2e263a 3e344c 524660 6a5e78 887c94 aaa0b2 ccc6d2 ececf0')
    th=np.linspace(-.02,np.pi+.02,60);path=np.stack([.094*np.cos(th),.800+.118*np.sin(th),np.full(60,.004)],1)
    def tube(path,a,b):
        R=[]
        for i,p in enumerate(path):
            t=path[min(i+1,len(path)-1)]-path[max(i-1,0)];t/=np.linalg.norm(t);n=np.cross(t,[0,0,1.]);R.append(np.array([p+n*a*np.cos(q)+np.array([0,0,1.])*b*np.sin(q) for q in np.linspace(0,2*np.pi,20,endpoint=False)]))
        return loft(R)
    def cup(s,r,x0,x1):
        R=[]
        for x,k in((x0,.0),(x0,.8),(x0+(x1-x0)*.25,1.),(x0+(x1-x0)*.75,1.),(x1,.75),(x1,0.)):R.append(np.array([[s*x,.793+r*1.18*k*np.cos(q),.004+r*k*np.sin(q)] for q in np.linspace(0,2*np.pi,30,endpoint=False)]))
        return loft(R)
    O._C['ph_b']=[('ph_b',tube(path,.006,.013))];O._C['ph_p']=[('ph_p',trimesh.util.concatenate([cup(s,.036,.074,.092) for s in(1,-1)]))];O._C['ph_c']=[('ph_c',trimesh.util.concatenate([cup(s,.032,.091,.108) for s in(1,-1)]))]
    d=sl(sprite([('ph_b','.',PAD,'smooth'),('ph_p','.',PAD,'smooth'),('ph_c','.',SHELL,'cartilage')],aon=14,aol=.03,edge=.004,**VB));sv('phones',d);show([d],HERE+'t/ph.png',bg=(80,40,90),k=1)
