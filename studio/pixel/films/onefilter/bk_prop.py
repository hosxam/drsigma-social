"""three tablets, plain boxes, paper bag, blood tube"""
import sys;sys.path.insert(0,'/home/claude/px/vid/thirdtablet')
src=open('/home/claude/px/vid/mondaytablet/bk_prop.py').read().split("if __name")[0]
src=src.split("\no=")[0].split("\no={}")[0];exec(src)
import math;HE='/home/claude/px/vid/onefilter/'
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
o['t1']+=[shot([(T(tablet(.42,.12),R=rz(20)@Rx(t)),'sky','cartilage')],**K) for t in(-60,-85)]
# plain boxes, turned about the upright axis (label is painted in the film on the flat face)
def carton(stripe,yaw,pitch=10,w=300,h=220):
    bx=box(1.72,.92,.46,r=.03);d=shot([(bx,'white','bone'),(T(box(1.726,.16,.466,r=.02),0,-.34,0),stripe,'bone'),(T(box(1.726,.05,.466,r=.01),0,.38,0),stripe,'bone')],w=w,h=h,ext=1.76,yaw=yaw,pitch=pitch,aon=14,edge=.20);f=lambda z:[tuple(float(v) for v in d['pix'](np.array(q))) for q in((-.86,.46,z),(.86,.46,z),(-.86,-.46,z),(.86,-.46,z))];return dict(im=d['im'],m=d['m'],front=f(.23),back=f(-.23))
o['box']=[carton('grn',a) for a in(-14,12)]
def tubeb():
    return [(lathe([(.001,-1.0),(.09,-.98),(.155,-.92),(.172,-.84),(.172,.24),(.001,.24)],50,'y'),'bld','cartilage'),(T(lathe([(.202,.62),(.204,.26)],50,'y')),'clear','cartilage'),(lathe([(.001,.92),(.17,.92),(.225,.88),(.235,.60),(.215,.56),(.001,.56)],50,'y'),'grn','cartilage'),(T(lathe([(.206,-.02),(.206,-.60)],50,'y')),'white','x')]
o['tube']=shot(tubeb(),w=110,h=360,ext=2.2,cen=(0,-.05,0),pitch=6)
def L(d):return [L(q) for q in d] if isinstance(d,list) else {k:v for k,v in d.items() if k not in('pix','view','pid')}
pickle.dump({k:L(v) for k,v in o.items()},open(HE+'a/prop.pkl','wb'))
show([o['t1'][0],o['t1'][1],o['box'][0],o['box'][1],o['tube']],HE+'t/p.png',bg=(60,90,90),k=1)
