"""night city at a river; the only bridge is his (real) liver, lying on its back: roads come from the gut side (near), leave towards the heart (far)"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O,time
from scipy.interpolate import CubicSpline
D_='/home/claude/px/vid/sidestreet/';T0=time.time()
W_,H_=360,620;S=13.2;EXT=H_/S;PIT=48;R=nview(0,PIT);CEN=np.array([0,0,-1.])
r=np.random.default_rng(12)
def spl(p,n=160):p=np.array(p,float);t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];return CubicSpline(t,p)(np.linspace(0,t[-1],n))
ZN,ZF=7.0,-7.0   # river banks
MER=(0,12.5)
BR=dict(a=spl([(-17,35),(-12,27),(-9.5,22),(-3.4,18),(-.4,14.4),MER]),b=spl([(-5,37),(-4.6,30),(-2,24),(-.6,18),MER]),c=spl([(7,37),(6.6,30),(3.0,24.5),(.8,18.5),MER]),d=spl([(18,30),(14,25),(9,21.5),(3.4,17),(.4,14),MER]))
MAIN=spl([MER,(0,9),(0,ZN),(.2,3),(.2,-3),(0,ZF),(0,-12),(.8,-20),(0,-30),(0,-40)],320)
SIDE=spl([(0,11.2),(3.2,10.4),(6.6,10.0),(9.0,8.8),(9.7,6.6),(9.8,0),(9.7,-6.6),(9.2,-10),(8.8,-16),(8.2,-24),(8.0,-36)],320)
box=lambda x0,x1,y0,y1,z0,z1:trimesh.creation.box(extents=(x1-x0,y1-y0,z1-z0),transform=trimesh.transformations.translation_matrix(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)))
from scipy.spatial import cKDTree
RD=np.concatenate([*BR.values(),MAIN]);TR=cKDTree(RD);TSd=cKDTree(SIDE)
B=[]
for z in np.arange(-44,40,3.05):
    for x in np.arange(-20,20.5,3.0):
        x_,z_=x+r.uniform(-.25,.25),z+r.uniform(-.2,.2)
        if ZF-2.0<z_<ZN+2.2:continue
        w,d=r.uniform(1.0,1.3,2);q=np.array([[x_+a*w,z_+b*d] for a in(-1,0,1) for b in(-1,0,1)])
        if TR.query(q)[0].min()<1.55 or TSd.query(q)[0].min()<1.0:continue
        h=r.uniform(1.0,3.2) if z_>0 else r.uniform(1.5,6.5)
        # keep low when a road lies just behind
        bh=np.array([[x_+a,z_-c] for a in(-1.2,0,1.2) for c in(1.5,2.5,3.5,4.5,5.5)]);nr=min(TR.query(bh)[0].min(),TSd.query(bh)[0].min()+.5)
        if nr<1.0:h=min(h,r.uniform(.8,1.5))
        B.append(box(x_-w,x_+w,0,h,z_-d,z_+d))
        if h>2.4 and r.random()<.7:B.append(box(x_-w*.5,x_+w*.4,h,h+r.uniform(.3,.9),z_-d*.5,z_+d*.4))
        if h>4.5:B.append(box(x_-.06,x_+.06,h,h+2.2,z_-.06,z_+.06))
CC=[np.array([(b.bounds[0]+b.bounds[1])/2])[0][[0,2]] for b in B]
for _ in range(5000):
    x_,z_=r.uniform(-21,21),r.uniform(-46,40)
    if ZF-1.5<z_<ZN+1.5 or min(np.abs(c-(x_,z_)).max() for c in CC)<2.25:continue
    w,d=r.uniform(.6,.95,2);q=np.array([[x_+a*w,z_+b*d] for a in(-1,0,1) for b in(-1,0,1)])
    if TR.query(q)[0].min()<1.6 or TSd.query(q)[0].min()<.95:continue
    bh=np.array([[x_+a,z_-c] for a in(-1,0,1) for c in(1,2,3,4)]);nr=min(TR.query(bh)[0].min()-.4,TSd.query(bh)[0].min());h=r.uniform(.6,1.2) if nr<1. else r.uniform(.9,2.6)
    B.append(box(x_-w,x_+w,0,h,z_-d,z_+d));CC.append(np.array([x_,z_]))
BL=trimesh.util.concatenate(B)
lv=trimesh.util.concatenate([trimesh.Trimesh(np.asarray(m.vertices),m.faces,process=False) for n,m in load('hra/liver.glb')])
def liver():
    v=np.asarray(lv.vertices);c=(v.max(0)+v.min(0))/2;v=(v-c);a=np.radians(-68);Rx=np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]]);v=v@Rx.T;e=v.max(0)-v.min(0);print('liver ext',e)
    v=v*np.array([15.4/e[0],4.2/e[1],15.6/e[2]]);v[:,1]+=.9;v[:,0]-=1.6;return trimesh.Trimesh(v,lv.faces,process=False)
LV=liver()
def h_on(mesh,xz):
    I=RayMeshIntersector(mesh);o=np.c_[xz[:,0],np.full(len(xz),30.),xz[:,1]];t=I.intersects_first(o,np.tile([0,-1.,0],(len(o),1)));y=np.zeros(len(o));k=t>=0
    a,b,c=[mesh.vertices[mesh.faces[t[k]][:,i]] for i in range(3)];n=np.cross(b-a,c-a);y[k]=a[:,1]-((xz[k,0]-a[:,0])*n[:,0]+(xz[k,1]-a[:,2])*n[:,2])/(n[:,1]+1e-9);return y
def strip(p,y,w):
    t=np.gradient(p,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9;nn=np.c_[-t[:,1],t[:,0]];V=[]
    for s in(-1,1):V.append(np.c_[p[:,0]+s*w*nn[:,0],y,p[:,1]+s*w*nn[:,1]])
    n=len(p);V=np.concatenate(V);F=[]
    for i in range(n-1):F+=[[i,i+1,n+i],[i+1,n+i+1,n+i],[i,n+i,i+1],[i+1,n+i,n+i+1]]
    return trimesh.Trimesh(V,F,process=False)
hy=h_on(LV,MAIN);k=(MAIN[:,1]<8.5)&(MAIN[:,1]>-9.5);hy=np.where(k,np.maximum(hy,.05),.05);hy=np.maximum(hy,np.interp(MAIN[:,1],[-9,-7,-5,5,7,9],[.05,.9,1.3,1.3,.9,.05]));hy=gaussian_filter(np.maximum.reduce([np.roll(hy,i) for i in range(-9,10)]),7)+.06
sy=np.interp(SIDE[:,1],[-9,-7,-3,3,7,9],[.05,.6,1.0,1.0,.6,.05])
road=trimesh.util.concatenate([strip(p,np.full(len(p),.04),1.12) for p in BR.values()]+[strip(MAIN,hy,1.25)])
side=strip(SIDE,sy+.02,.52)
# rails and lamp posts of the liver bridge, piers of the small one
P=[]
for s in(-1,1):
    for z in np.arange(-8.4,8.6,1.4):y=np.interp(-z,-MAIN[:,1],hy);P.append(box(s*1.42+.15-.07,s*1.42+.15+.07,y-.4,y+1.25,z-.07,z+.07));P.append(box(s*1.42+.15-.16,s*1.42+.15+.16,y+1.2,y+1.42,z-.16,z+.16))
for z in(-5,-1.7,1.7,5):P.append(box(9.5,10.05,-1,.9,z-.18,z+.18))
post=trimesh.util.concatenate(P)
gnd=trimesh.util.concatenate([box(-60,60,-1,0,ZN,60),box(-60,60,-1,0,-90,ZF)]);riv=box(-60,60,-1.4,-.7,-8,8)
PARTS=[gnd,riv,BL,road,side,LV,post];V=[];F=[];M=[];o=0
for i,m in enumerate(PARTS):
    v=np.asarray(m.vertices,float);V.append(v);F.append(np.asarray(m.faces)+o);M.append(np.full(len(m.faces),i));o+=len(v)
V=np.concatenate(V);F=np.concatenate(F);M=np.concatenate(M)
# flat normals: split vertices for boxes
I,t,N,PP=cast(trimesh.Trimesh(V,F,process=False),R,CEN,EXT,W_,H_);mt=np.where(t>=0,M[t],-1);X=PP@R+CEN
fn=trimesh.Trimesh(V,F,process=False).face_normals[t];fv=fn@R.T;fn=np.where(fv[...,2:]<0,-fn,fn);NB=N@R;NN=np.where((mt==5)[...,None],NB,fn)
A=ao(I,t,N,PP,1.6,20)
pix=lambda q:(lambda z:np.stack([z[...,0]*S+W_/2,H_/2-z[...,1]*S,z[...,2]],-1))((np.asarray(q,float)-CEN)@R.T)
bb=np.tile(B8,(H_//8+1,W_//8+1))[:H_,:W_]
dr=TR.query(X[...,[0,2]].reshape(-1,2))[0].reshape(H_,W_);ds=TSd.query(X[...,[0,2]].reshape(-1,2))[0].reshape(H_,W_)
nz=vn(X,3.1,4);nf=vn(X,9.,5);nl=vn(X,1.05,9)
L=np.array([-.55,.62,.35]);L/=np.linalg.norm(L);df=np.clip(NN@L,0,1);top=NN[...,1]>.7
glow=np.exp(-np.clip(dr-1.1,0,9)/1.5)*np.exp(-np.clip(X[...,1],0,9)/1.6);gs=.0*ds
im=np.zeros((H_,W_,3))
def pt(k,v,p):im[k]=p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+bb*.8),0,len(p)-1).astype(int)][k]
NIGHT=hx('05060f 0a0d20 101734 182249 22305f 2f4278 415a92 5b78ac');WARM=hx('0a0a1c 1c1630 3a2140 643048 984646 cc6c40 f09c48 ffcc78')
pt(mt==0,.10+.16*A+.03*nz+.03*nf,NIGHT);k=(mt==0)&(glow>.12);pt(k&(bb+.5<glow*1.1),.16+.55*glow*A+.03*nf,WARM)
# buildings
k=mt==2;hue=vn(np.floor(X/3.02),.93,3);v=.16+.40*df*A+.14*A+.10*top;pt(k,v,NIGHT);k2=k&(hue>.35);pt(k2,v,hx('0a0514 160a26 26123c 3a1c56 522a70 6e3e8c 8e5aa8 b080c4'));k3=k&(hue<-.4);pt(k3,v,hx('030c12 07181f 0e2a32 17404a 245a62 36787c 54989a 7cbab8'))
k=(mt==2)&~top;u=np.where(np.abs(NN[...,0])>.5,X[...,2],X[...,0]);cu,cy=np.floor(u/.42),np.floor(X[...,1]/.52);hh=np.sin(cu*12.9898+cy*78.233+np.floor(X[...,0]/3)*37.7+np.floor(X[...,2]/3.05)*11.1)*43758.5453;hh=hh-np.floor(hh);win=k&((u/.42)%1>.25)&((u/.42)%1<.85)&((X[...,1]/.52)%1>.3)&((X[...,1]/.52)%1<.85)
LIT=win&(hh>.52);im[win&~LIT]=(12,16,34);cc=np.array([(255,206,110),(255,168,72),(140,214,236),(255,232,176)]);im[LIT]=cc[(hh*997).astype(int)%4][LIT];q=k&glow.__gt__(.25)&~win&(bb+.5<glow);pt(q,.2+.6*glow,WARM)
k=(mt==2)&top;q=k&(np.abs(nf)<.04);im[q]=(10,12,28)
# river
k=mt==1;pt(k,.18+.05*nz+.10*A,hx('040a1a 071430 0c2248 123462 1c4c82 2c6aa4 4a90c4 86c4e4'))
# roads
k=mt==3;v=.30+.05*nf+.12*A;pt(k,v,hx('120c18 1e1626 2c2234 3c3044 504256 6a5a6c'));dm=np.abs(dr);im[k&(dr>.98)]=(206,150,86) if 0 else (150,108,84)
Kt=k&(mt==3)
k=mt==4;pt(k,.24+.05*nf+.10*A,hx('100c1c 1c1830 2c2846 403c60 58547c 7a769c'));im[k&(ds>.42)]=(70,80,118)
k=mt==6;pt(k,.45+.4*df,hx('1a1420 3a2c34 66504c 9c7c60 d8b078 ffe6a8'))
im0=im.copy()
# liver bridge in scar steps
LP=P_['liver'];SC=hx('3a2c34 5c4a50 7c6a6a 9c8a84 bcaa9e d6c8b8 ebe2d2 f8f4ea ffffff')
k=mt==5;hl=np.array([0,0,0.]);Hh=L+np.array([0,.74,.67]);Hh/=np.linalg.norm(Hh)
# nodules: worley on the surface
g=r.uniform(-9,9,(420,3))*np.array([1.,.35,1.]);d,ii=cKDTree(g).query(X.reshape(-1,3),k=2);w1=d[:,0].reshape(H_,W_);w2=d[:,1].reshape(H_,W_);gap_=w2-w1;ton=r.uniform(-.05,.05,420)[ii[:,0]].reshape(H_,W_)
gy,gx=np.gradient(gaussian_filter(np.where(k,np.clip(gap_,0,.8)**.6,0),.7));bump=-(gx*.9+gy*1.2)
lv_=[]
for a in np.linspace(0,.64,10):
    im=im0.copy();sp=np.clip(NN@Hh,0,1);lampg=np.exp(-np.clip(dr-1.1,0,9)/1.3)
    v=.16+.50*df*(.35+.65*A)+.10*A+.22*sp**22+.05*nl+.16*lampg+a*(ton+.55*bump);pt(k,v,LP)
    th=a*.30*(1+.7*nl)+.0;c=k&(gap_<th)&(a>.02);pt(c,v*.75+.34+.05*nf,SC);e=k&(np.abs(gap_-th)<.035)&(a>.1);im[e]=(60,22,30)
    blot=k&((nl*.5+.25*nz)>1.0-1.15*a)&(a>.3);pt(blot,v*.7+.42+.06*nf,SC)
    on=(mt==3)&(np.abs(X[...,2])<7.6);q=a/.64;lim=1.35-q*.86*np.clip((7.6-np.abs(X[...,2]))/2.2,0,1)+.16*nl*q
    dk=on&(np.abs(X[...,2])<6.6);pt(dk,.17+.16*A+.05*nl+.05*nf,LP);c=dk&(np.abs(dr)<.05)&((X[...,2]*1.1)%1<.5);im[c]=(255,214,120)
    ed=dk&(dr>1.12);im[ed]=(214,150,90)
    c=on&(dr>lim)&(q>.05);pt(c,.50+.22*A+.14*bump+.10*nl+.07*nf,SC);c=on&(np.abs(dr-lim)<.07)&(q>.05);im[c]=(66,24,34)
    lv_.append(im)
# edge lines
z=np.where(t>=0,PP[...,2],-99);e=np.zeros((H_,W_),bool)
for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):e|=(np.roll(z,(dy,dx),(0,1))-z>.5)&(mt!=1)
for j in range(10):
    q=lv_[j];q[e]=(6,5,16);lv_[j]=np.clip(q,0,255).astype(np.uint8)
def path(p,y):return pix(np.c_[p[:,0],y+.25,p[:,1]]).astype('f4')
sv=dict(im=lv_,mt=mt.astype('i1'),z=z.astype('f4'),lit=np.where(LIT,1+(hh*997).astype(int)%7,0).astype('u1'),paths=dict({a:path(p,np.full(len(p),.04)) for a,p in BR.items()},main=path(MAIN,hy),side=path(SIDE,sy)),wz=X.astype('f2'))
import pickle;pickle.dump(sv,open(D_+'a/city.pkl','wb'),4);print('t',time.time()-T0)
o=[]
for q in(lv_[0],lv_[5],lv_[9]):
    q=q.copy()
    if q is not None and len(o)==0:
        for p in sv['paths'].values():
            for a in p[::8]:cv2.circle(q,(int(a[0]),int(a[1])),1,(0,255,0),-1)
    o.append(q)
cv2.imwrite(D_+'t/city.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=2,fy=2,interpolation=0))
