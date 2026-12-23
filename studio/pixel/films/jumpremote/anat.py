"""real aorta mesh in front of the spine: normal to very wide, always below the kidney arteries"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
import organ,time,pickle,cv2
from organ import *
from scipy.ndimage import gaussian_filter as gf
from scipy.interpolate import CubicSpline
HERE='/home/claude/px/vid/jumpremote/';A_=HERE+'a/';BV='bv.glb';t0=time.time()
ART=hx('2c0408 560a12 861420 b4242c d83e3a f0604e fc8a6c ffb494 ffd8bc fff0e2 ffffff');KID=hx('2a0810 541218 7c2024 a23232 c04a42 d86a56 e88c70 f4b094 fbd2ba ffece0 ffffff')
MUS=hx('1a060c 2c0c16 441422 5e1e2c 782c36 903e42 a85652 be7266 d49484 e8bcaa fae4d8')
BON=hx('1e1c24 3a3640 5a545a 7c7472 9c9288 b8ae9e d0c8b4 e4decc f2eee0 fbf9f0 ffffff')
def tube(P,ra,rb=None,n=18):
    P=np.asarray(P,float);rb=ra if rb is None else rb;T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;U=np.array([0,0,1.])-T*T[:,2:3];U/=np.linalg.norm(U,axis=1,keepdims=True)+1e-9;S=np.cross(T,U);a=np.linspace(0,2*np.pi,n,endpoint=False);ra=np.broadcast_to(ra,len(P));rb=np.broadcast_to(rb,len(P))
    V=(P[:,None]+S[:,None]*(np.cos(a)[None,:,None]*ra[:,None,None])+U[:,None]*(np.sin(a)[None,:,None]*rb[:,None,None])).reshape(-1,3);F=[]
    for i in range(len(P)-1):
        for j in range(n):k=(j+1)%n;F+=[(i*n+j,i*n+k,i*n+n+j),(i*n+k,i*n+n+k,i*n+n+j)]
    m=trimesh.Trimesh(V,np.array(F),process=False);m.fix_normals();return m
def spl(p,n=60):p=np.array(p,float);u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];return CubicSpline(u,p)(np.linspace(0,u[-1],n))
AV=np.concatenate([np.asarray(m.vertices) for n,m in organ._load(BV) if 'descending_aorta' in n]);YS=np.arange(.190,.545,.004)
AC=np.array([[.5*(AV[k,0].min()+AV[k,0].max()),.5*(AV[k,2].min()+AV[k,2].max()),.25*(np.ptp(AV[k,0])+np.ptp(AV[k,2]))] for k in(np.abs(AV[:,1]-y)<.004 for y in YS)]);AC=gf(AC,(2,0),mode='nearest')
cx=lambda y:np.interp(y,YS,AC[:,0]);cz=lambda y:np.interp(y,YS,AC[:,1]);cr=lambda y:np.interp(y,YS,AC[:,2])
sm=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
YB=.238
def _ao():
    o=[]
    for n,m in organ._load(BV):
        if 'descending_aorta_b' in n:m=trimesh.Trimesh(m.vertices,m.faces,process=True).subdivide();trimesh.smoothing.filter_taubin(m,iterations=30)
        o.append((n,m))
    organ._C[BV]=o
_ao()
def win(y):return np.clip(1-((np.asarray(y)-.240)/.0505)**2,0,1)**1.45
def bulge(D):
    """D = widest outer diameter in metres"""
    def f(v,n=''):
        if 'vena_cava_b' in n:
            v=v.copy();g=sm(v[:,1],.185,.215)*sm(v[:,1],.297,.262);R=max(D/2-cr(YB),0);v[:,0]-=.55*R*g;v[:,2]-=.30*R*g;return v
        if not re.search('aorta|mesenteric_art|ima|sma',n):return v
        v=v.copy();y=v[:,1];g=win(y);r0=cr(y);R=np.maximum(D/2-cr(YB),0)*g*(1+.05*np.sin(y*70+1)*g);dx,dz=v[:,0]-cx(y),v[:,2]-cz(y)
        if 'aorta' in n:k=1+R/np.maximum(np.hypot(dx,dz),.003)*(1+.07*np.sin(np.arctan2(dz,dx)*2+y*22)*g);v[:,0]=cx(y)+dx*k+.30*R;v[:,2]=cz(y)+dz*k+R*.92
        else:v[:,0]+=.30*R;v[:,2]+=1.85*R
        return v
    return f
def lumbar():
    o=[];ys=np.arange(.405,.135,-.0305);m=trimesh.creation.cylinder(radius=1,height=1,sections=36)
    for _ in range(2):m=m.subdivide()
    v=np.asarray(m.vertices);rr=np.hypot(v[:,0],v[:,1])
    for i,y in enumerate(ys):
        c=np.array([0,y,cz(max(y,.19))-cr(.25)-.0205-.10*max(0,.19-y)]);w=.0215+.0004*i;p=1-.13*np.cos(v[:,2]*np.pi);b=np.stack([v[:,0]*w*p,v[:,2]*.0235,v[:,1]*w*.80*p],1);o.append(('vert%d'%i,trimesh.Trimesh(b+c,m.faces,process=False)));o.append(('disc%d'%i,trimesh.Trimesh(np.stack([v[:,0]*w*1.01,v[:,2]*.0074,v[:,1]*w*.82],1)+c-[0,.01525,0],m.faces,process=False)))
        for s in(1,-1):o.append(('tp%d'%i,tube(spl([c+[s*.012,.002,-.010],c+[s*.030,.003,-.016],c+[s*.044,.001,-.020]],12),.0042,.0062)))
    return o
organ._C['spine']=lumbar()
ze=cz(.19);E0=np.array([cx(.192),.192,cz(.192)])
IL=[]
for s in(1,-1):
    IL.append(('iliac',tube(spl([E0+[0,.010,0],E0+[s*.0035,-.004,.0005],E0+[s*.014,-.026,-.002],E0+[s*.032,-.058,-.012],E0+[s*.046,-.090,-.012],E0+[s*.052,-.13,.0]],60),np.interp(np.linspace(0,1,60),[0,.1,.25,1],[.0062,.0064,.0062,.0052]))));q=E0+[s*.030,-.054,-.011];IL.append(('iliac',tube(spl([q,q+[s*.004,-.014,-.012],q+[s*.006,-.034,-.026]],24),.0040)))
organ._C['iliac']=IL
PS=[]
for s in(1,-1):PS.append(('psoas',tube(spl([(s*.022,.33,cz(.33)-.030),(s*.036,.27,cz(.27)-.030),(s*.048,.21,cz(.21)-.030),(s*.062,.14,.0),(s*.074,.07,.012)],50),np.interp(np.linspace(0,1,50),[0,.3,.7,1],[.006,.017,.021,.016]))))
organ._C['psoas']=PS
_yy=np.linspace(.194,.36,70);organ._C['ain']=[('aorta_in',tube(np.stack([cx(_yy),_yy,cz(_yy)],1),cr(_yy)*.95,n=30))]
organ._C['sma']=[('sma',tube(spl([(cx(.319)+.001,.319,cz(.319)+.002),(cx(.315),.3165,cz(.315)+.011),(cx(.31)-.001,.312,cz(.31)+.018),(cx(.29),.288,cz(.29)+.021),(cx(.27)-.004,.262,cz(.27)+.020)],40),np.r_[np.linspace(.0046,.0030,37),.0024,.0014,.0002]))]
BACK=[('spine','vert|tp',BON,'bone'),('spine','disc','cart','cartilage'),('pelvis','(?i)compact|sacrum|coccyx',BON,'bone'),('psoas','.',MUS,'tube')]
KIDS=[('k1.glb','capsule',KID,'lobe'),('kr.glb','capsule',KID,'lobe'),('k1.glb','hilum','pancreas','lobe'),('kr.glb','hilum','pancreas','lobe')]
VEINS=[(BV,'inferior_vena|common_iliac_vein|external_iliac_vein|internal_iliac_vein','vein','wet')]
ARTS=[(BV,'descending_aorta',ART,'wet'),('iliac','.',ART,'wet'),('ain','.',ART,'wet'),(BV,'renal_artery',ART,'wet'),('sma','.',ART,'wet')]
CA=dict(w=300,h=520,ext=.285,cen=(.010,.247,.0),yaw=-10,pitch=2,aol=.03);CT_=dict(w=300,h=520,ext=.66,cen=(.0,.26,.0),yaw=0,pitch=0,aol=.04)
pk=lambda d:dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int8),view=d['view'])
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
GUT=[('colon','(?i)caecum|ascend|transv|descend|flex|sigmoid','colon','haustra'),('sbowel','jejunum|ileum','gut','tube'),('liver','lobe|seg','liver','lobe')]
def graft(D=.055):
    R=max(D/2-cr(YB),0);c=lambda y:np.array([cx(y)+.30*R*win(y),y,cz(y)+.92*R*win(y)]);ys=np.linspace(.291,.226,30);T=np.array([c(y) for y in ys]);T=gf(T,(3,0),mode='nearest');rr=np.interp(ys,[.226,.236,.27,.291],[.0098,.0092,.0092,.0086]);out=[('fab',tube(T,rr,rr,30))];W=[]
    def zig(T,rr,step=5,n=7,wr=.00075):
        L=len(T)
        for i0 in range(0,L-step,step+1):
            a=np.linspace(0,2*np.pi,n*8+1);u=(np.abs((np.arange(n*8+1)/4)%2-1));Z=[]
            for aa,uu in zip(a,u):
                j=i0+uu*step;q=np.array([np.interp(j,range(L),T[:,k]) for k in range(3)]);r=np.interp(j,range(L),rr)+.0004;t=T[min(L-1,int(j)+1)]-T[max(0,int(j)-1)];t=t/np.linalg.norm(t);U=np.array([0,0,1.])-t*t[2];U/=np.linalg.norm(U);S=np.cross(t,U);Z.append(q+r*(np.cos(aa)*S+np.sin(aa)*U))
            W.append(('wire',tube(np.array(Z),wr,wr,6)))
    zig(T,rr)
    for s in(1,-1):
        e=E0+np.array([s*.0165,-.030,-.0025]);L_=spl([T[-1]+[s*.0045,.006,0],T[-1]+[s*.0060,-.008,-.002],E0+[s*.0050,-.002,.001],e],40);q=np.full(40,.0054);out.append(('fab',tube(L_,q,q,22)));zig(L_,q,4,5)
    organ._C['fab']=out;organ._C['wire']=W
FAB=hx('1a2c3c 2c4860 446a86 6490aa 88b2c6 aaceda c8e2e8 e0f0f2 f2fafa ffffff ffffff');WIR=hx('30200c 5c4014 8c6620 b88c34 dcb054 f4d07c fce6a8 fff6d4 ffffff')
LEV=np.arange(.018,.0671,.003)
if __name__=='__main__':
    w=sys.argv[1]
    if w=='t':
        graft();L=[sprite(BACK+KIDS+VEINS+ARTS,deform=bulge(D),**dict(CA,aon=8)) for D in(.018,.055)];L.append(sprite(BACK+KIDS+VEINS+[('fab','.',FAB,'bone'),('wire','.',WIR,'smooth')],**dict(CA,aon=6)));L.append(sprite(GUT,**dict(CT_,aon=6)));show(L,HERE+'w/an.png',k=2);print(time.time()-t0)
    if w=='bake':
        o=[pk(sprite(BACK+KIDS+VEINS+ARTS,deform=bulge(D),**dict(CA,aon=18))) for D in LEV];dump('aor',o)
        o={'back':pk(sprite(BACK+KIDS+VEINS,**dict(CA,aon=18))),'art':pk(sprite(ARTS,deform=bulge(.055),**dict(CA,aon=18)))};graft();o['graft']=pk(sprite([('fab','.',FAB,'bone'),('wire','.',WIR,'smooth')],**dict(CA,aon=18)));dump('graft',o)
        from body import *
        SK=[('h_skinc','.','skin','skin'),('h_shirt','.','skin','bone'),('h_trou','.','skin','bone')]
        o={'skin':pk(sprite(SK,**dict(CT_,aon=2))),'gut':pk(sprite(GUT,**dict(CT_,aon=16))),'in':[pk(sprite(BACK+KIDS+VEINS+ARTS,deform=bulge(D),**dict(CT_,aon=14))) for D in(.020,.0215,.023)]};dump('torso',o)
