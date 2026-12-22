"""the woman: ivory scarf, plum dress, camel jacket on or off, and a folder she fans herself with"""
from geo import *
import geo,time,trimesh
from scipy.interpolate import CubicSpline
t0=time.time();geo.TUc=hx('2a100a 48200e 6a3418 8a4a24 a86234 c07c48 d49862 e4b484 f0ceaa f8e4cc fdf4ea')
IV=hx('3c2e34 5a4a4c 7c6a66 9c8a80 b8a698 cebeac e0d2c0 ece2d2 f6efe4 fcf8f2 ffffff')
PL=hx('14060f 260c1e 3c142e 54203f 6c3050 854462 9d5e78 b57e92 ccA2b0 e2c8d0 f4e8ec')
CM=hx('2c1408 4a240e 6c3816 8c4e20 aa6830 c48446 d8a062 e8bc84 f2d4aa f9e8cc fef6e8')
SKW=hx('2e140e 52261a 7a4028 a05c3a c07a4e d69868 e6b486 f2cca2 fae0c0 fef0de ffffff')
FO=hx('02201c 043830 08544a 0e7264 189080 30ac98 58c4ae 88d8c4 b4e8da dcf6ee ffffff')
PA=hx('6a6470 8a8690 aaa8b0 c6c6cc dadce0 e8eaec f2f4f4 fafaf8 ffffff ffffff ffffff')
def jacket():
    m=[x for _,x in load(D+'tunic.glb')][0];m=trimesh.Trimesh(m.vertices,m.faces,process=True)
    for _ in range(1):m=m.subdivide()
    v=drape2(np.asarray(m.vertices));m=trimesh.Trimesh(v,m.faces,process=False);trimesh.smoothing.filter_laplacian(m,lamb=.5,iterations=10);v=np.asarray(m.vertices);c=m.triangles_center;x,y,z=c.T
    op=np.interp(y,[-.2,.15,.30,.45,.60],[.030,.012,.022,.052,.088]);k=(y<.63)&((np.abs(x)>op)|(z<-.02))
    off=.016+.010*np.exp(-((np.abs(v[:,0])-np.interp(v[:,1],[.15,.30,.45,.60],[.030,.045,.075,.108]))/.022)**2)*(v[:,2]>0)*(v[:,1]>.2)
    q=trimesh.Trimesh(v+m.vertex_normals*off[:,None],m.faces[k],process=False);q.remove_unreferenced_vertices();write('jacket',q)
from scipy.ndimage import gaussian_filter1d
_i=np.interp
def drape2(v):
    ys=np.linspace(-.3,.8,441);A_=gaussian_filter1d(_i(ys,[-.2,.0,.2,.45,.58,.66],[.235,.215,.18,.172,.150,.11]),14);B_=gaussian_filter1d(_i(ys,[-.2,.0,.2,.40,.50,.60,.66],[.150,.148,.140,.150,.142,.108,.07]),18)
    v=v.copy();x,y,z=v.T;a=_i(y,ys,A_);b=_i(y,ys,B_);cz=-.06;t=(np.abs(x)<a*.985)&(z>cz)&(y<.64);zp=cz+b*np.sqrt(np.clip(1-(x/a)**2,0,1));w=np.clip((a*.985-np.abs(x))/.025,0,1)*np.clip((.64-y)/.05,0,1);v[:,2]=np.where(t,z*(1-w)+zp*w,z);return v
def dress():
    m=[x for _,x in load(D+'tunic.glb')][0];m=trimesh.Trimesh(m.vertices,m.faces,process=True);v=drape2(np.asarray(m.vertices));m=trimesh.Trimesh(v,m.faces,process=False);trimesh.smoothing.filter_laplacian(m,lamb=.5,iterations=14);v=np.asarray(m.vertices).copy();x,y,z=v.T
    v[:,2]+=(.0042*np.sin(x*78+np.sin(y*9)*1.6)+.0024*np.sin(x*150+y*20))*np.clip((.60-y)*3,.1,1)*(z>-.08);write('dress',trimesh.Trimesh(v,m.faces,process=False))
if not os.path.exists(D+'dress.glb'):dress()
if not os.path.exists(D+'jacket.glb'):jacket()
GR=({1:(16,10,14),2:(20,34,20),3:(22,36,22),4:(24,38,24),5:(26,40,24)},{1:-8,2:4,3:1,4:-2,5:-6})
MH,IH=hand(*GR)
def tube(P,r,n=26,f=None):
    P=np.array(P,float);u=np.linspace(0,1,len(P));P=CubicSpline(u,P)(np.linspace(0,1,40));T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);a=np.cross(T,[.31,.2,.93]);a/=np.linalg.norm(a,axis=1,keepdims=True);b=np.cross(T,a);th=np.linspace(0,2*np.pi,n,endpoint=False);R=np.interp(np.linspace(0,1,40),np.linspace(0,1,len(r)),r);V=[]
    for i in range(40):
        w=R[i]*(1+.07*np.sin(i*.9+1.5*np.sin(th*2))+.04*np.sin(i*1.9+th*3));V.append(P[i]+w[:,None]*(np.cos(th)[:,None]*a[i]+np.sin(th)[:,None]*b[i]))
    V=np.concatenate(V);F=[]
    for j in range(39):
        for i in range(n):p,q=j*n+i,j*n+(i+1)%n;F+=[[p,q,p+n],[q,q+n,p+n]]
    m=trimesh.Trimesh(V,np.array(F),process=False);m.fix_normals();return m
def slab(o,u,s,n,w,h,t):
    m=trimesh.creation.box(extents=(w,h,t))
    for _ in range(3):m=m.subdivide()
    v=m.vertices.copy();v[:,2]+=.010*(v[:,0]/w)**2*2;return trimesh.Trimesh(o+v[:,:1]*s+v[:,1:2]*u+v[:,2:]*n,m.faces,process=False)
def arm(k,wr=(.148,.528,.150)):
    """k 0..1 : folder flat to us .. turned to her face"""
    ph=np.radians(12+58*k);tl=np.radians(-4+16*k);wr=np.array(wr)+np.array([-.012*k,.006*k,.012*k])
    u=np.array([-np.sin(tl+.10),np.cos(tl+.10),.05]);u/=np.linalg.norm(u);d=np.array([np.sin(-ph),0.,np.cos(ph)]);d-=u*(d@u);d/=np.linalg.norm(d);s=np.cross(u,d)
    m,f=place(MH,IH,wr,u,d,sc=.092);tip=f(IH['jp'][3][3]);base=f(IH['jp'][3][0]);h=write('h_t',m)
    o=base+u*.115-d*.024+s*.006
    fo=write('f_t',slab(o,u,s,d,.185,.235,.004));pa=write('p_t',slab(o+u*.008+d*.0035,u,s,d,.168,.225,.0012));fr=write('f2_t',slab(o-u*.014+d*.0062,u,s,d,.186,.206,.0022))
    el=np.array([.225,.330,.080]);sl=write('s_t',tube([el+[.004,-.055,-.03],el,(el+wr)/2+[.006,0,.004],wr+u*.004],[.054,.052,.046,.040]))
    return [(fo,'.',FO,'x'),(pa,'.',PA,'x'),(fr,'.',FO,'x'),(h,'.',SKW,'skin'),(sl,'.',PL,'skin')],['fold','page','fold2','hand','sleeve'],dict(o=o)
CW=dict(w=300,h=520,ext=.60,cen=(.028,.655,0),yaw=6,pitch=0,aon=14)
_sk=[x for _,x in load('hra/skinf.glb')][0];_c=_sk.triangles_center;_q=trimesh.Trimesh(_sk.vertices,_sk.faces[(_c[:,1]>.605)&(np.abs(_c[:,0])<.12)],process=False);_q.remove_unreferenced_vertices();O._C['skh']=[('VH_F_skin',_q)]
def scene(k=None,jk=False,cam=CW,girl=True):
    L=[('skh','.',SKW,'skin'),('hijab','.',IV,'x'),(D+'dress.glb','.',PL,'skin')];nm=['tunic']
    if jk:L.append((D+'jacket.glb','.',CM,'bone'));nm.append('jacket')
    pt={}
    if k is not None:a,b,pt=arm(k);L+=a;nm+=b
    d=sprite(L,deform=hijab,**cam);d['names'][2:]=nm;fix(d);d['pt']={q:tuple(float(z) for z in d['pix'](p)) for q,p in pt.items()};return d
def pk(d):
    n=np.array(d['names']+['']);return dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32),id=n[d['pid']],view=d['view'],pt=d['pt'])
def dump(n,o):pickle.dump(o,open(D+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
CB=dict(w=300,h=520,ext=.40,cen=(0.0,.690,0),yaw=8,pitch=0,aon=16)
if __name__=='__main__':
    for k in sys.argv[1:]:
        if k=='test':o=[scene(.0,cam=dict(CW,aon=6)),scene(1.,cam=dict(CW,aon=6)),scene(None,True,cam=dict(CW,aon=6)),scene(None,cam=dict(CB,aon=6))]
        if k=='fan':o=[scene(q) for q in np.linspace(0,1,8)];dump('fan',[pk(d) for d in o])
        if k=='jkt':o=[scene(None,True),scene(None,False)];dump('jkt',[pk(d) for d in o])
        if k=='big':o=[scene(None,False,CB)];dump('big',[pk(d) for d in o])
        if k=='wide':cw=dict(w=300,h=520,ext=.90,cen=(.020,.600,0),yaw=6,pitch=0,aon=12);o=[scene(None,True,cw),scene(None,False,cw)]+[scene(q,False,cw) for q in np.linspace(0,1,8)];dump('wide',[pk(d) for d in o])
        show(o,D+'../tmp/%s.png'%k,k=1)
