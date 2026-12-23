"""bony ring (real pelvis meshes, split for a fracture), real bladder that fills, modelled prostate, urethra and pelvic floor. Nothing is modelled below the floor."""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O,time
HERE='/home/claude/px/vid/laststrand/';T_=trimesh.Trimesh
def sm(x,a,b):k=np.clip((x-a)/(b-a),0,1);return k*k*(3-2*k)
BO=hx('1e1a2c 3a3248 5e5264 86767e ab9c94 cabfa8 e2d9ba f2ecd2 fbf8e8 ffffff ffffff')
GOLD_=hx('2c1004 5a2608 8c460c b86c12 dc961e f4bc34 ffd85c ffea90 fff6c4 fffce8 ffffff')
PRO=hx('2a1408 4a2a14 6e4422 926034 b07e4a c89c66 dcb888 ecd2ac f8e8d0 fff8ec ffffff')
URE=hx('30081a 5e1430 922a48 c04a60 e07078 f4988e ffbcaa ffd8c8 ffece0 fffaf4 ffffff')
FLO=hx('1c0614 380c20 581830 7a2a40 9a4050 b45a60 ca7874 de9a90 eebcae fadcd0 ffffff')
def curve(P,n=50,s=2.):
    P=np.asarray(P,float);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];u=np.linspace(0,L[-1],n);return gaussian_filter(np.stack([np.interp(u,L,P[:,i]) for i in range(3)],1),(s,0),mode='nearest')
def loft(P,ra,n=26):
    P=np.asarray(P,float);t=np.gradient(P,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True);V=[];F=[]
    for p,d,r in zip(P,t,np.broadcast_to(ra,len(P))):
        a=np.cross([1.,0,0],d);a/=np.linalg.norm(a)+1e-9;b=np.cross(d,a);q=np.linspace(0,2*np.pi,n,endpoint=False)[:,None];V.append(p+r*(a*np.cos(q)+b*np.sin(q)))
    for i in range(len(P)-1):
        for j in range(n):a,b=i*n+j,i*n+(j+1)%n;F+=[[a,b,a+n],[b,b+n,a+n]]
    return T_(np.concatenate(V),np.array(F),process=False)
NECK=np.array([0,.012,-.004])
def gland(up=0.):
    m=trimesh.creation.icosphere(5,1.);x,y,z=m.vertices.T;p=np.stack([x*.0205*(1-.32*sm(-y,.05,1.)),y*.0150,z*.0165*(1-.18*sm(-y,.1,1.))],1);return T_(p+np.array([-.0005,-.0035+up,-.0045]),m.faces,process=False)
def bladder(f,up=0.):
    """f 0 = the mesh as it is, 1 = very full"""
    o=[]
    for n,m in O._load('bladder'):
        v=np.asarray(m.vertices,float);c=np.array([-.001,.032,.015]);d=(v-c)/np.array([.032,.020,.036]);d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9
        C=np.array([0,.066,.008]);e=C+d*np.array([.047,.056,.043]);w=.93*sm(v[:,1],.010,.022)[:,None]*f;q=v*(1-w)+e*w;q[:,1]+=up;o.append(T_(q,m.faces,process=False))
    for k in('orifice_L','orifice_R'):
        i=[n for n,m in O._load('bladder')].index('VH_M_ureteral_'+k);b=o[i].vertices.mean(0);s=1 if k[-1]=='L' else -1;P=curve([b+[0,-.002,.004],b+[s*.004,.004,-.006],b+[s*.014,.022,-.020],[s*.036,.075,-.050],[s*.044,.108,-.070]],50,2);u=np.linspace(0,1,50);URT.append(loft(P,.0034+.0040*np.exp(-(u/.05)**2),14))
    return trimesh.util.concatenate(o)
URT=[]
def urethra(up=0.,gap=0.):
    """gap 0 whole; >0 leaves the middle open (macro view carries the strand)"""
    P=curve([(0,-.012+up,-.004),(0,-.020+up*.95,-.0035),(0,-.030+up*.45,-.0025),(0,-.037,-.0015),(0,-.0425,-.0005)],60,1.5);u=np.linspace(0,1,60);r=.0046*(1-.38*min(1,up/.012)*np.exp(-((u-.45)/.16)**2));m=loft(P,r)
    whole=m
    if gap>0:
        y=m.triangles_center[:,1];jag=.0012*np.sin(m.triangles_center[:,0]*2600)+.0008*np.sin(m.triangles_center[:,2]*3900);k=np.abs(y+.0290-up*.45+jag)>gap;st=loft(P[14:46]+np.array([-.0030,0,-.0012]),.0011,8);m=trimesh.util.concatenate([T_(m.vertices,m.faces[k],process=False),st])
    return m,P
def floor(half=0):
    n,mm=70,60;u=np.linspace(0,1,n);w=np.linspace(-1,0,mm) if half else np.linspace(-1,1,mm);U,Wd=np.meshgrid(u,w,indexing='ij');z=.012-.102*U;y0=-.018+.030*U-.036*np.sin(np.pi*np.clip(U,0,1))**.35*(1-.40*U);X=Wd*(.018+.040*np.sin(np.pi*np.clip(U*.9+.05,0,1)));y=y0+.026*np.abs(Wd)**2.2+.0006*np.sin(Wd*30+U*8);V=np.stack([X,y,z],-1)
    th=.0042;A=V.reshape(-1,3);B=(V-np.array([0,th,0])).reshape(-1,3);i=np.arange(n*mm).reshape(n,mm);p,q,r,s=[t.ravel() for t in(i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:])];N=n*mm;F=[np.stack([p,q,r],1),np.stack([p,r,s],1),np.stack([p,r,q],1)+N,np.stack([p,s,r],1)+N]
    for e in(i[0],i[-1],i[:,0],i[:,-1]):a,b=e[:-1],e[1:];F+=[np.stack([a,b,b+N],1),np.stack([a,b+N,a+N],1)]
    m=T_(np.concatenate([A,B]),np.concatenate(F),process=False);return m
def ring(shift=0.,half=0,gap=0.):
    """list of bone meshes. A free fragment (his left side with the front of the ring) moves off the rest"""
    o=[];a=np.radians(7*shift);R=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]]);pv=np.array([.05,.07,-.06]);mv=lambda v:(v-pv)@R.T+pv+np.array([.010,.011,.006])*shift
    b=np.radians(6*shift);Ry=np.array([[np.cos(b),0,np.sin(b)],[0,1,0],[-np.sin(b),0,np.cos(b)]])
    mv2=lambda v:(mv(v)-pv)@Ry.T+pv
    for n,m in O._load('pelvis'):
        if 'compact' not in n and 'sacrum' not in n and 'coccyx' not in n:continue
        v=np.asarray(m.vertices,float);f=np.asarray(m.faces)
        if n.endswith('_L'):
            if half:continue
            o.append(T_(mv2(v),f,process=False));continue
        if 'pubis' in n:
            c=v[f].mean(1);cut=-.040+.0035*np.sin(c[:,1]*420)+.0022*np.sin(c[:,2]*700+1);k=c[:,0]>cut
            if shift>0 or gap>0:o.append(T_(mv2(v)+np.array([gap,0,0]),f[k],process=False));o.append(T_(v,f[~k],process=False))
            else:o.append(T_(v,f,process=False))
            continue
        o.append(T_(v,f,process=False))
    return trimesh.util.concatenate(o)
def setup(fill=1.,shift=0.,half=0,gap=0.,up=None,tear=0.):
    URT.clear()
    up=.010*shift if up is None else up;ur,P=urethra(up,tear)
    for k,m in dict(l_bone=ring(shift,half,gap),l_bl=bladder(fill,up),l_pro=gland(up),l_ur=ur,l_fl=floor(half)).items():O._C[k]=[(k,m)]
    O._C['l_ut']=[('u',m) for m in URT];return P
ORG=[('l_bl','.',GOLD_,'wet'),('l_pro','.',PRO,'lobe'),('l_ur','.',URE,'tube'),('l_ut','.',URE,'tube')];BONE=[('l_bone','.',BO,'bone')];FL=[('l_fl','.',FLO,'tube')]
FRONT=dict(w=300,h=520,ext=.40,cen=(.004,.055,-.02),yaw=0,pitch=18,aon=16,aol=.04)
SIDE=dict(w=300,h=520,ext=.30,cen=(0,.045,.006),yaw=-90,pitch=0,aon=16,aol=.03)
if __name__=='__main__':
    t=time.time();Z=[]
    setup(1.);Z.append(sprite(BONE+ORG+FL,**FRONT));Z.append(sprite(ORG+FL,**FRONT));setup(1.,1.);Z.append(sprite(BONE+ORG+FL,**FRONT));setup(1.,0,1);Z.append(sprite(BONE+ORG+FL,**SIDE));Z.append(sprite(BONE+ORG+FL,**{**SIDE,'yaw':-62,'pitch':8}));setup(.1,1.,1);Z.append(sprite(BONE+ORG+FL,**{**SIDE,'yaw':90}))
    show(Z,HERE+'w/geo.png',k=1);print(time.time()-t)
