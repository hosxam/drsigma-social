"""kitchen sieve over a steel sink"""
import sys;sys.path.insert(0,'/home/claude/px/vid/sieve')
from w_geo import *
reg=lambda n,m:O._C.__setitem__(n,[(n,m)])
def tubeP(p,r,n=5):
    p=np.array(p,float);t=np.gradient(p,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9;a=np.cross(t,[.3,.9,.2]);a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;b=np.cross(t,a);th=np.linspace(0,2*np.pi,n,endpoint=False)
    return loft([p[i]+r*(np.cos(th)[:,None]*a[i]+np.sin(th)[:,None]*b[i]) for i in range(len(p))])
R=1.;DP=.78
def bowl(x,z):return -DP*np.sqrt(np.clip(1-(x*x+z*z)/R**2,0,1))
W_=[]
for q in np.linspace(-.94,.94,25):
    m=math.sqrt(1-q*q)*.995 if 0 else np.sqrt(1-q*q)*.995;s=np.sin(np.linspace(-np.pi/2,np.pi/2,34))*m
    W_.append(tubeP([(q,bowl(q,z),z) for z in s],.0125,4));W_.append(tubeP([(x,bowl(x,q)-.012,q) for x in s],.0125,4))
an=np.linspace(0,2*np.pi,90);reg('s_wire',cat(*W_));reg('s_rim',tubeP([(1.01*np.cos(a),.01,1.01*np.sin(a)) for a in an],.05,10))
reg('s_hand',cat(tubeP([(1.0+u*1.7,.02+.03*np.sin(u*2),-.09) for u in np.linspace(0,1,14)],.032,8),tubeP([(1.0+u*1.7,.02+.03*np.sin(u*2),.09) for u in np.linspace(0,1,14)],.032,8)));reg('s_grip',tubeP([(2.0+u*1.6,.05,0) for u in np.linspace(0,1,12)],.13,14));reg('s_hook',tubeP([(-1.02-.16*np.sin(a),.0,.16*np.cos(a)) for a in np.linspace(0,np.pi,12)],.03,8))
reg('k_tap',cat(tubeP([(0,y,0) for y in np.linspace(1.62,3,8)],.17,20),tubeP([(0,y,0) for y in np.linspace(1.56,1.70,4)],.21,20)))
reg('k_wall',BX(-5,5,-1.0,5,-3.1,-3.0));reg('k_cnt',BX(-5,5,-1.10,-1.0,-3.1,-1.7))
reg('k_sink',grid(lambda u,v:(lp_(-5,5,u),(lambda s:-1.0 if s<.06 else -1.0-min(1.,(s-.06)*9)*1.5)(v),lp_(-1.7,5.5,v)),40,120))
CM=dict(w=300,h=520,ext=5.3,cen=(.12,-.10,0),yaw=-12,pitch=30,aon=20,aol=.3,edge=.004)
STL=P_l['steel'];COP=hx('3a1406 5c2208 84340e ae4c18 ce6c2c e48c48 f2ae70 facca0 fee6cc fff6ec ffffff');TLE=hx('2a120c 48201a 6a3222 8c4630 ac6044 c67c5c dc9c7c ecbea2 f6dcc8 fcf0e4 ffffff');SNK=hx('0c1c22 142c34 1e4048 2c5860 40727a 5a8e94 7aaaae 9cc6c8 c0dede e0f2f0 ffffff')
bk=sprite([('k_wall','.',TLE,'x'),('k_cnt','.',P_l['plast'],'x'),('k_sink','.',SNK,'cartilage'),('k_tap','.',STL,'cartilage')],**CM)
X=bk['P'].astype(float);nm=list(bk['names']);im=bk['im'].astype(float);k=bk['pid']==nm.index('k_wall');tx=X[...,0]/.62+.5*(np.floor(X[...,1]/.42)%2);ty=X[...,1]/.42;g=k&((np.abs(tx%1-.5)>.475)|(np.abs(ty%1-.5)>.465));im[k]*=(.9+.05*((np.floor(tx)*7+np.floor(ty)*3)%4))[k][:,None];im[g]*=.55;hl=k&(~g)&((tx%1)<.13)&((ty%1)>.62);im[hl]=np.clip(im[hl]*1.25,0,255)
im*=np.array([.92,.88,.92])*(.72+.5*np.exp(-((X[...,0]+1)**2+(X[...,1]-1.4)**2)/6))[...,None]
f=sprite([('s_wire','.',STL,'x'),('s_rim','.',STL,'cartilage'),('s_hand','.',STL,'cartilage'),('s_grip','.',COP,'cartilage'),('s_hook','.',STL,'cartilage')],**CM)
v=f['view'];z=((f['P']-v['c'])@v['R'].T)[...,2]            # front half of the bowl drawn over the water
back=f['m']&(f['P'][...,2]<0)
o=dict(bg=np.clip(im,0,255).astype(np.uint8),im=f['im'],m=f['m'],back=back,pt={k:tuple(float(a) for a in f['pix'](np.array(q,float))) for k,q in dict(c=(0,-.05,0),tap=(0,1.55,0),bot=(0,-DP,0),l=(-1,0,0),r=(1,0,0),fr=(0,0,1),bk=(0,0,-1)).items()})
pickle.dump(o,open(HERE+'a/sieve.pkl','wb'));a=o['bg'].copy();a[o['m']]=o['im'][o['m']];print(o['pt'])
cv2.imwrite(HERE+'t/sv.png',cv2.resize(a[...,::-1],None,fx=2,fy=2,interpolation=0))
