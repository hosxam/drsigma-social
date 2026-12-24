"""three tablets, plain boxes, paper bag, blood tube"""
import sys;sys.path.insert(0,'/home/claude/px/vid/thirdtablet')
src=open('/home/claude/px/vid/mondaytablet/bk_prop.py').read().split("if __name")[0]
src=src.split("\no=")[0].split("\no={}")[0];exec(src)
import math;HE='/home/claude/px/vid/thirdtablet/'
P['sky']=hx('123a5c 1e5a84 3480ac 54a4cc 7cc2e0 a2d8ec c4e8f4 def4fa f2fbfe ffffff ffffff');P['yel']=hx('5a3202 8c5606 bc7e0c e0a418 f6c42e fcd854 fee886 fff4b6 fffbe0 ffffff ffffff')
P['mg2']=hx('3a0428 6a0a46 9c1464 cc2484 ec469e fa70b6 fe9ccc ffc6e0 ffe6f2 ffffff ffffff');P['paper']=hx('5a5a78 7e8098 a2a6b8 c0c4d0 d8dbe2 e8eaee f4f5f6 fcfcfb ffffff ffffff ffffff');P['grn']=hx('04201a 063c30 0a5c48 128064 24a07e 46b896 74ceb0 a6e2cc d0f2e4 f0fcf8 ffffff')
P['bld']=hx('1c0408 380810 5c0e1a 841826 a82834 c43e46 da5e60 ea8682 f6b0a8 fcd8d0 ffffff');P['lem']=P['yel']
rz=lambda a:(lambda c,s:np.array([[c,-s,0],[s,c,0],[0,0,1]]))(math.cos(math.radians(a)),math.sin(math.radians(a)))
def caplet(a=.62,b=.32,c=.20):
    v=np.asarray(sph.vertices);x=v[:,0]*b+np.sign(v[:,0])*(a-b)*np.clip(np.abs(v[:,0])*5,0,1);z=np.sign(v[:,2])*np.abs(v[:,2])**.7*c;y=v[:,1]*b;z=np.where((v[:,2]>.3),z-.045*np.exp(-(x/.055)**2),z);return tm.Trimesh(np.stack([x,y,z],1),sph.faces,process=False)
def oval():v=np.asarray(sph.vertices);return tm.Trimesh(np.stack([v[:,0]*.50,v[:,1]*.36,np.sign(v[:,2])*np.abs(v[:,2])**.75*.19],1),sph.faces,process=False)
def crop(d):ys,xs=np.nonzero(d['m']);s=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1));return dict(im=d['im'][s],m=d['m'][s],pid=d['pid'][s])
K=dict(w=150,h=150,ext=1.5,aon=18,edge=.09)
o={}
o['t1']=[shot([(T(tablet(.42,.12),R=rz(20)@Rx(t)),'sky','cartilage')],**K) for t in(-28,)]
o['t2']=[shot([(T(oval(),R=rz(-32)@Rx(t)),'yel','cartilage')],**K) for t in(-28,)]
o['t3']=[shot([(T(caplet(),R=rz(a)@Rx(t)),'mg2','cartilage')],**K) for a,t in((24,-26),(-10,-55),(-50,-85),(-85,-120),(60,-160),(35,-60))]
# plain boxes, turned about the upright axis (label is painted in the film on the flat face)
def carton(stripe,yaw,pitch=10,w=300,h=220):
    bx=box(1.72,.92,.46,r=.03);d=shot([(bx,'white','bone'),(T(box(1.726,.16,.466,r=.02),0,-.34,0),stripe,'bone'),(T(box(1.726,.05,.466,r=.01),0,.38,0),stripe,'bone')],w=w,h=h,ext=1.76,yaw=yaw,pitch=pitch,aon=14,edge=.20);f=lambda z:[tuple(float(v) for v in d['pix'](np.array(q))) for q in((-.86,.46,z),(.86,.46,z),(-.86,-.46,z),(.86,-.46,z))];return dict(im=d['im'],m=d['m'],front=f(.23),back=f(-.23))
o['ibu']=[carton('mg2',a) for a in(-14,10,35,60,80,100,125,150,166)]
o['par']=[carton('grn',a) for a in(-14,)]
def pbag():
    """paper bag, standing, top folded over"""
    n=80;V=[];ys=np.linspace(-1,.86,60);th=np.linspace(0,2*np.pi,n,endpoint=False)
    for y in ys:
        k=np.clip((y+.2)/1.06,0,1);w=.66-.02*k;d=.30*(1-.86*k**1.4);c,s=np.cos(th),np.sin(th);q=.006*np.sin(y*17+np.sign(c)*2)+.006*np.sin(c*9+y*5);V.append(np.stack([w*np.sign(c)*np.abs(c)**.30+q,np.full(n,y),(d+q)*np.sign(s)*np.abs(s)**.42],1))
    V=np.concatenate(V);F=[t for j in range(59) for i in range(n) for t in((j*n+i,(j+1)*n+i,j*n+(i+1)%n),(j*n+(i+1)%n,(j+1)*n+i,(j+1)*n+(i+1)%n))];m=tm.Trimesh(V,np.array(F),process=False);m.fix_normals()
    fl=T(box(1.36,.20,.10,r=.03),0,.80,.03);x=join([T(box(.13,.44,.03,r=.01),0,-.16,.285),T(box(.44,.13,.03,r=.01),0,-.16,.285)]);return [(m,'paper','bone'),(fl,'paper','bone'),(x,'grn','bone')]
o['bag']=shot(pbag(),w=230,h=300,ext=2.5,cen=(0,-.05,0),yaw=-16,pitch=8,edge=.12)
def tubeb():
    return [(lathe([(.001,-1.0),(.09,-.98),(.155,-.92),(.172,-.84),(.172,.24),(.001,.24)],50,'y'),'bld','cartilage'),(T(lathe([(.202,.62),(.204,.26)],50,'y')),'clear','cartilage'),(lathe([(.001,.92),(.17,.92),(.225,.88),(.235,.60),(.215,.56),(.001,.56)],50,'y'),'grn','cartilage'),(T(lathe([(.206,-.02),(.206,-.60)],50,'y')),'white','x')]
o['tube']=shot(tubeb(),w=110,h=360,ext=2.2,cen=(0,-.05,0),pitch=6)
def L(d):return [L(q) for q in d] if isinstance(d,list) else {k:v for k,v in d.items() if k not in('pix','view','pid')}
pickle.dump({k:L(v) for k,v in o.items()},open(HE+'a/prop.pkl','wb'))
show([o['t1'][0],o['t2'][0],o['t3'][0],o['t3'][2],o['ibu'][0],o['ibu'][3],o['ibu'][8],o['par'][0],o['bag'],o['tube']],HE+'t/p.png',bg=(60,90,90),k=1)
