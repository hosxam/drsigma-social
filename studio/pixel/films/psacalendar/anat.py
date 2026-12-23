"""isolated pelvic cut-away: real bladder, rectum and pelvis meshes; prostate modelled to fit under the bladder neck, in front of the rectum"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O,time
D='/home/claude/px/vid/psacalendar/a/'
PC=np.array([-.0015,-.0025,-.0045])                       # centre of the gland, right under the bladder neck
def sm(x,a,b):k=np.clip((x-a)/(b-a),0,1);return k*k*(3-2*k)
def gland(big=0.,lump=0.,seed=2):
    m=trimesh.creation.icosphere(6,1.);v=m.vertices.copy();x,y,z=v.T
    rx=.0215*(1-.30*sm(-y,.05,1.));ry=.0165;rz=.0140*(1-.18*sm(-y,.1,1.))
    p=np.stack([x*rx,y*ry,z*rz],1);b=sm(-z,.15,.9);p[:,2]+=b*.0032*np.exp(-(x/.24)**2)           # median groove at the back
    p*=1+big*np.array([.42,.40,.42]);
    if big>0:                                            # smooth, evenly bulging lobes
        for c,h in(((.62,.35,.62),.22),((-.62,.35,.62),.22),((.0,.72,.60),.12)):q=np.array(c)/np.linalg.norm(c);p+=(v*.018)*(big*h*np.exp(-np.sum((v-q)**2,1)/.16))[:,None]
    if lump>0:
        r=np.random.default_rng(seed)
        for c,h,s in(((-.60,-.05,.72),.34,.13),((.35,-.30,.86),.26,.09),((-.30,-.62,.70),.24,.08),((-.10,.35,.90),.22,.08),((-.85,.45,.30),.22,.09),((.85,.05,.45),.24,.09),((.62,.05,-.75),.34,.10),((.20,-.35,-.86),.30,.09),((.95,-.2,-.1),.26,.08)):
            q=np.array(c)/np.linalg.norm(c);p+=(v*.019)*(lump*h*np.exp(-np.sum((v-q)**2,1)/s))[:,None]
        p+=v*(.00055*lump*vn(v*.02,170,5)*sm(-x,-.1,.5))[:,None]
    return trimesh.Trimesh(p+PC+np.array([0,-.0045*big,0]),m.faces,process=False)
def loft(P,ra,n=22):
    P=np.asarray(P,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);V=[];F=[]
    for p,t,r in zip(P,T,np.broadcast_to(ra,len(P))):
        a=np.cross([1.,0,0],t);a/=np.linalg.norm(a)+1e-9;b=np.cross(t,a)
        for j in range(n):q=2*np.pi*j/n;V.append(p+r*(a*np.cos(q)+b*np.sin(q)))
    for i in range(len(P)-1):
        for j in range(n):a,b=i*n+j,i*n+(j+1)%n;F+=[[a,b,a+n],[b,b+n,a+n]]
    m=trimesh.Trimesh(np.array(V),np.array(F),process=False);return m
def curve(P,n=50):
    P=np.asarray(P,float);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];u=np.linspace(0,L[-1],n);return gaussian_filter(np.stack([np.interp(u,L,P[:,i]) for i in range(3)],1),(2.,0),mode='nearest')
def ves(s):
    """seminal vesicle, lumpy, behind the bladder base"""
    P=curve([(s*.004,.010,-.017),(s*.012,.016,-.021),(s*.022,.023,-.022),(s*.031,.030,-.019)],40);u=np.linspace(0,1,40);return loft(P,(.0020+.0034*np.sin(np.pi*np.clip(u*.9+.08,0,1)))*(1+.16*np.sin(u*34)))
PR=hx('2a1006 4e2210 7c3a1a a65626 c87636 e2984e f2b66e fad096 ffe6c0 fff6e2 ffffff')
BL=hx('2a0a16 501428 7c2438 a63c48 c65a5a dc7e72 eea08e f8c2ae fee0d0 fff2ea ffffff')
RC=hx('240a1c 421432 662848 88405c a45c70 bc7c88 d09c a2 e2bcbc f0d8d4 faeeea ffffff'.replace('9c a2','9ca2'))
BO=hx('121a2a 1e2a40 2e3e58 405472 546a8a 6c84a2 8a9fb8 a9bacc c8d4de e4eaf0 ffffff')
SV=hx('30180a 5a3014 865024 ac7438 cc9850 e2b870 f2d298 fce8c2 fff6e2 ffffff ffffff')
def setg(b=0.,l=0.):
    O._C['pro']=[('pro',gland(b,l))];O._C['ur']=[('ur',loft(curve([(0,.004,-.004),(-.001,-.012,-.004),(-.001,-.026,-.003),(-.001,-.036,.002)]),.0040))];O._C['sv']=[('svL',ves(1)),('svR',ves(-1))]
fw=lambda v:v+np.array([0,.002,1.])*(.021*(1-sm(v[:,1],.030,.085)))[:,None]
LAY=[('bladder','.',BL,'lobe'),('colon','rectum',RC,'haustra',fw),('pro','.',PR,'lobe'),('ur','.',BL,'tube'),('sv','.',SV,'tube')]
BON=[('pelvis','compact|sacrum|coccyx',BO,'bone')]
SIDE=dict(yaw=-62,pitch=6,aol=.02)
if __name__=='__main__':
    t=time.time();setg()
    for f,n in(('colon','rectum'),('bladder','neck')):
        for k,m in O._load(f):
            if n in k:
                v=np.asarray(m.vertices)
                for y in np.arange(-.035,.03,.008):
                    q=v[np.abs(v[:,1]-y)<.005]
                    if len(q):print(k[-20:],round(y,3),q.min(0).round(3),q.max(0).round(3))
    o=[]
    for yaw,pit in((-62,6),(-90,0),(-30,8),(15,8),(150,10)):o.append(sprite(LAY,w=270,h=300,ext=.14,cen=(0,.012,-.008),yaw=yaw,pitch=pit,aol=.02,aon=12))
    o2=[sprite(BON+LAY,w=270,h=300,ext=.26,cen=(.004,.055,-.015),yaw=y,pitch=8,aol=.03,aon=12) for y in(-62,-20,15)]
    for b,l in((1,0),(0,1)):setg(b,l);o2.append(sprite(LAY,w=270,h=300,ext=.14,cen=(0,.012,-.008),yaw=-20,pitch=0,aol=.02,aon=12))
    show(o,'/home/claude/px/vid/psacalendar/w/an1.png',k=1);show(o2,'/home/claude/px/vid/psacalendar/w/an2.png',k=1);print(time.time()-t)
