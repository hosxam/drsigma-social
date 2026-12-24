"""glass man with his arteries, and his head from the side with the real brain; the balance"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O,time
OUT='/home/claude/px/vid/meltingpatch/';BV='/home/claude/px/mesh/bv.glb';T='test' in sys.argv;t0=time.time()
ART=hx('24060c 4a0c1a 7a1628 a8243a cc3c4a e25e60 f08680 f8aea2 fdd0c4 ffe8e0 ffffff')
def tube(P,r,n=12,k=40):
    from scipy.interpolate import CubicSpline
    P=np.array(P,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];C=CubicSpline(d,P)(np.linspace(0,d[-1],k));T_=np.gradient(C,axis=0);T_/=np.linalg.norm(T_,axis=1,keepdims=True);up=np.array([.13,.2,.97]);a=np.cross(T_,up);a/=np.linalg.norm(a,axis=1,keepdims=True);b=np.cross(T_,a);th=np.linspace(0,2*np.pi,n,endpoint=False);r=np.linspace(*r,k)
    V=np.concatenate([C[i]+r[i]*(np.cos(th)[:,None]*a[i]+np.sin(th)[:,None]*b[i]) for i in range(k)]);F=[]
    for j in range(k-1):
        for i in range(n):p,q=j*n+i,j*n+(i+1)%n;F+=[[p,q,p+n],[q,q+n,p+n]]
    m=trimesh.Trimesh(V,np.array(F),process=False);m.fix_normals();return m,C
mir=lambda P:[(-x,y,z) for x,y,z in P]
CL_=[(.012,.590,.022),(.024,.63,.026),(.031,.68,.024),(.034,.73,.010),(.030,.78,.0),(.026,.825,.012)]
MC=[(.026,.825,.012),(.040,.835,.014),(.055,.845,.004),(.060,.862,-.02)];AC_=[(.026,.825,.012),(.010,.838,.030),(.008,.866,.040),(.010,.888,.010)]
AR=[(.020,.600,.006),(.06,.612,.006),(.11,.600,-.012),(.17,.555,-.03),(.225,.44,-.03),(.29,.31,-.03),(.345,.19,-.015),(.40,.07,-.0)]
IL=[(.010,.195,.012),(.030,.155,.0),(.058,.10,.005),(.078,.03,.035),(.085,-.05,.040),(.090,-.18,.030),(.10,-.36,.010)]
RN=[(.012,.305,.0),(.035,.305,-.01),(.056,.300,-.02)]
SM_=[(.012,.34,.03),(.018,.29,.055),(.010,.24,.06),(-.012,.21,.06)]
o={};W={}
def add(n,P,r,both=True):
    m,C=tube(P,r);W[n+'L']=C;L=[m]
    if both:q,C=tube(mir(P),r);W[n+'R']=C;L.append(q)
    return L
M_=[]
M_+=add('car',CL_,(.0052,.0040))+add('mca',MC,(.0036,.0018))+add('aca',AC_,(.0030,.0016))+add('arm',AR,(.0060,.0034))+add('ili',IL,(.0074,.0050))+add('ren',RN,(.0042,.0030))+add('sma',SM_,(.0046,.0028),False)
O._C['art']=[('art',trimesh.util.concatenate(M_))]
C=dict(w=300,h=520,ext=1.16,cen=(0,.375,0),yaw=0,pitch=0)
sk=sprite([('skinm','.','skin','skin')],aon=1,**C);o['sk']=dict(z=np.where(sk['m'],sk['P'][...,2],-9).astype(np.float32),m=sk['m'])
def g(L,aon=10,**k):d=sprite(L,aon=4 if T else aon,**dict(C,**k));return dict(im=d['im'],m=d['m'])
BR='^(?!.*atrium_of_lateral)';BRR=r'(?i)gyrus|lobul|pole|cuneus|opercul|plan|insul|cerebell|pons|medulla|vermis'
o['brain']=g([('brain',BR,'brain','brain')]);o['lung']=g([('lung','(?i)segment','lung','lung')]);o['kid']=None
o['art']=g([(BV,'aort|subclav|carotid|brachiocephalic_art',ART,'wet'),('art','.',ART,'wet')])
o['hr']=g([('/home/claude/px/mesh/h2.glb','ventric|atrium|septum','artery','wet')])
v=sk['view'];pix=lambda q:np.stack([(q[...,0]-C['cen'][0])*v['s']+150,260-(q[...,1]-C['cen'][1])*v['s']],-1)
AO=np.array([(-.004,.51,.030),(-.006,.545,.030),(.006,.565,.012),(.018,.555,-.015),(.018,.50,-.026),(.012,.42,-.028),(.008,.34,-.01),(.010,.25,.010),(.012,.195,.012)]);W['aoc']=tube(AO,(.01,.01))[1]
o['way']={k:pix(c) for k,c in W.items()};print('body',time.time()-t0,flush=True)
# head from his left side
H_=dict(w=300,h=520,ext=.42,cen=(0,.792,-.012),yaw=-78,pitch=4)
s2=sprite([('skinm','.','skin','skin')],aon=1,**H_);R=s2['view']['R'];z=((s2['P']-s2['view']['c'])@R.T)[...,2];o['hsk']=dict(z=np.where(s2['m'],z,-9).astype(np.float32),m=s2['m'])
o['hbr']=g([('brain',BR,'brain','brain')],aon=24,**H_);o['hart']=g([('art','.',ART,'wet')],aon=10,**H_)
o['hspot']=tuple(float(a) for a in s2['pix'](np.array([.045,.835,-.010])))
print('head',time.time()-t0,flush=True)
# small brain for the scale, brass balance
BRS=hx('1e0c06 3a1a08 5e300c 844a12 aa681c cc8a2c e4aa44 f4c868 fce29a fff4d0 ffffff')
o['sbr']=g([('brain',BR,'brain','brain')],aon=16,w=120,h=110,ext=.19,cen=(0,.832,0),yaw=-62,pitch=6)
def lathe(pr,n=44):
    th=np.linspace(0,2*np.pi,n,endpoint=False);V=np.concatenate([np.stack([r*np.cos(th),np.full(n,y),r*np.sin(th)],1) for r,y in pr]);F=[]
    for j in range(len(pr)-1):
        for i in range(n):a,b=j*n+i,j*n+(i+1)%n;F+=[[a,a+n,b],[b,a+n,b+n]]
    m=trimesh.Trimesh(V,np.array(F),process=False);m.fix_normals();return m
O._C['st']=[('st',lathe([(0,0),(.46,0),(.48,.04),(.40,.09),(.16,.14),(.07,.22),(.055,.5),(.085,.56),(.055,.62),(.05,1.9),(.09,1.96),(.05,2.02),(.045,2.3),(.10,2.38),(.06,2.48),(0,2.52)]))]
O._C['pan']=[('pan',lathe([(0,-.14),(.20,-.12),(.38,-.05),(.46,.02),(.48,.03),(.46,.045),(.40,.0),(.2,-.06),(0,-.08)]))]
B_=dict(yaw=0,pitch=14,aol=.3,edge=.004)
o['stand']=g([('st','.',BRS,'cartilage')],w=160,h=320,ext=2.9,cen=(0,1.22,0),**B_);o['pan']=g([('pan','.',BRS,'cartilage')],w=130,h=60,ext=.55,cen=(0,-.04,0),**B_)
if not T:pickle.dump(o,open(OUT+'a/org.pkl','wb'))
def cmp(ks):
    a=np.full((520,300,3),(12,20,40),np.uint8)
    for k in ks:a[o[k]['m']]=o[k]['im'][o[k]['m']]
    return a
a=cmp(['lung','hr','brain','art'])
for k,c in o['way'].items():
    for x,y in c[::3]:cv2.circle(a,(int(x),int(y)),1,(255,255,0),-1)
z=[a,cmp(['hbr','hart'])]
q=np.full((520,300,3),(12,20,40),np.uint8);
for k,x,y in(('sbr',0,0),('stand',120,150),('pan',0,200)):s=q[y:y+o[k]['im'].shape[0],x:x+o[k]['im'].shape[1]];s[o[k]['m']]=o[k]['im'][o[k]['m']]
cv2.imwrite(OUT+'t/org.png',np.concatenate(z+[q],1)[...,::-1]);print(time.time()-t0,o['hspot'])
