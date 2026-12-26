"""the picture of the film: a real kidney standing as a mill house on a river that can run full or dry (ortho diorama)"""
import sys;sys.path.insert(0,'/home/claude/px/vid/saltbrake')
from geo import *
from geo import _gh
import pickle,time
from scipy.interpolate import CubicSpline
from organ import load
OUT='/home/claude/px/vid/dryriver/a/'
r=np.random.default_rng(5)
RP=np.array([(1.6,-17),(2.6,-13),(1.2,-9.6),(-1.6,-7.2),(-3.1,-4.4),(-2.9,-1.2),(-1.5,1.1),(.5,1.75),(2.4,2.3),(3.5,4.2),(3.3,7),(2.6,11),(1.5,17)],float)
u=np.r_[0,np.cumsum(np.hypot(*np.diff(RP,axis=0).T))];RV=CubicSpline(u,RP)(np.linspace(0,u[-1],240));RU=np.linspace(0,u[-1],240)
def near(x,z):
    s=np.shape(x);x=np.ravel(x);z=np.ravel(z);d=np.empty(len(x));q=np.empty(len(x),int)
    for i in range(0,len(x),20000):e=(x[i:i+20000,None]-RV[None,:,0])**2+(z[i:i+20000,None]-RV[None,:,1])**2;q[i:i+20000]=e.argmin(1);d[i:i+20000]=np.sqrt(e.min(1))
    T=np.gradient(RV,axis=0);sg=np.sign((x-RV[q,0])*T[q,1]-(z-RV[q,1])*T[q,0]);return (d*sg).reshape(s),RU[q].reshape(s)
def gh(x,z):
    x=np.asarray(x,float);z=np.asarray(z,float);d,_=near(x,z);d=np.abs(d);p=np.stack([x,0*x,z],-1);n=vn(p,.55,3);n2=vn(p,2.2,4)
    e=np.clip((d-.55)/.55,0,1);e=e*e*(3-2*e);far=np.clip((-z-10)/7,0,1)**1.6;side=np.clip((np.abs(x)-3.6)/3,0,1)
    return -.62*(1-e)+e*(.10*n+.05*n2)+.02*n2+far*(2.4+1.7*vn(p,.42,8)+.5*n)*np.clip(d/3,.12,1)+side*.5*(1+n)*np.clip(d-1,0,1)
def terr():
    nx,nz=190,380;xs=np.linspace(-7,7,nx);zs=np.linspace(-19,16,nz);X,Z=np.meshgrid(xs,zs);Y=gh(X,Z);V=np.stack([X,Y,Z],-1).reshape(-1,3);i=np.arange(nx*nz).reshape(nz,nx);a,b,c,d=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel();return trimesh.Trimesh(V,np.r_[np.c_[a,c,b],np.c_[b,c,d]],process=False)
MUD=hx('2a1410 47261a 663a24 865030 a4693e be8450 d29e66 e2b880 f0d09e fae6c2 fff6e2');KP=hx('2a0810 541218 7c2024 a23232 c04a42 d86a56 e88c70 f4b094 fbd2ba ffece0 ffffff')
STO=hx('1c1a2a 322e42 4a455a 645e72 807a8a 9c96a0 b6b0b4 cec8c6 e2ddd6 f2eee6 ffffff');WDP=hx('1e0c08 3a1a0e 5a2c16 7a4220 9a5a2e b87642 d0945c e4b480 f4d4a8 fff0d4 ffffff');RED_=hx('2a0408 560a12 88141c b82630 d8423e ea6a58 f69880 fcc8b2 fff0e6');BLU=hx('08102e 121e52 20347c 3450a4 5474c6 7e9cde aec4ee dce8fa ffffff');GRN=hx('0a1c10 14341a 225026 366e32 548c40 7cac54 a6c872 cee09c f0f4d0')
def norm(m,h,c,ry=0.):
    v=np.asarray(m.vertices,float);v=v-(v.min(0)+v.max(0))/2;v=v*h/np.ptp(v[:,1]);a=math.radians(ry);v=v@np.array([[math.cos(a),0,-math.sin(a)],[0,1,0],[math.sin(a),0,math.cos(a)]]);return trimesh.Trimesh(v+np.array(c),m.faces,process=False)
def rock(c,s,sd):m=trimesh.creation.icosphere(3);v=np.asarray(m.vertices);v=v*(1+.28*vn(v,1.6,sd)[:,None]+.08*vn(v,5,sd+1)[:,None])*np.array([s,s*.62,s*.85]);return trimesh.Trimesh(v+np.array(c),m.faces,process=False)
WC=np.array([.55,.42,1.55]);WR=1.02
def wheel(a):
    L=[];q=lambda b,rr,z:WC+np.array([rr*math.cos(b),rr*math.sin(b),z])
    for z in(-.20,.20):
        for rr,t in((WR*.93,.045),(WR*.70,.03)):L+=[cyl(q(k*math.pi/16,rr,z),q((k+1.05)*math.pi/16,rr,z),t,8) for k in range(32)]
        L+=[cyl(q(0,0,z),q(a+k*math.pi/4,WR*.93,z),.036,8) for k in range(8)]
    for k in range(8):
        b=a+k*math.pi/4;m=trimesh.creation.box((.36,.045,.44));c,s=math.cos(b),math.sin(b);v=np.asarray(m.vertices)@np.array([[c,s,0],[-s,c,0],[0,0,1]]);L.append(flat(trimesh.Trimesh(v+q(b,WR*.90,0),m.faces)))
    L.append(cyl(WC+[0,0,-1.3],WC+[0,0,.34],.085,14));L.append(cyl(WC+[0,0,.30],WC+[0,0,.36],.15,14));return cat(*L)
def parts():
    P=[(terr(),None,MUD,'x','land')];A=lambda m,p,s,n:P.append((m,None,p,s,n))
    kk=[m for n,m in load('k1.glb') if 'capsule' in n];kid=max(kk,key=lambda m:len(m.faces));A(norm(kid,3.0,(.55,2.32,-.35),0),KP,'x','kid')
    B=[]                              # round stone foot
    for j in range(5):
        y0=-.15+j*.21
        for i in range(18):
            a=(i+.5*(j%2))/18*2*math.pi;R_=1.02-.03*j;m=trimesh.creation.icosphere(2);v=np.sign(m.vertices)*np.abs(m.vertices)**.55*np.array([.185,.115,.13]);c,s=math.cos(a),math.sin(a);v=v@np.array([[-s,0,c],[0,1,0],[c,0,s]]);B.append(trimesh.Trimesh(v+np.array([.55+R_*c,y0+.1,-.35+.80*R_*s]),m.faces))
    A(cat(*B),STO,'x','foot');A(cyl((.55,-.2,-.35),(.55,.86,-.35),.80,30),STO,'x','foot2')
    f=lambda pts,rr:cat(*[cyl(p,q,rr,14) for p,q in zip(pts,pts[1:])]+[ball(p,(rr,)*3) for p in pts])
    A(cat(*[rock((x,float(gh(x,z))+s*.2,z),s,i) for i,(x,z,s) in enumerate([(-3.9,.9,.5),(-.55,3.1,.30),(-1.0,3.35,.2),(2.0,.6,.26),(3.7,.4,.5),(-1.3,-5.2,.45),(-.7,-5.0,.25),(2.9,-7.5,.6),(-3.6,-9.4,.6),(4.2,-3.6,.45),(1.5,4.4,.35),(-3.2,4.4,.42),(-2.2,-9.8,.35)])]),STO*np.array([1.05,.92,.80]),'x','rock')
    G=[]                              # dry thorn bushes
    for x,z in((-2.0,3.0),(2.9,-1.4),(-.3,-6.4),(3.6,-5.9),(-4.4,-2.6),(1.9,5.9),(-4.3,6.),(3.4,-9.8),(-1.2,-3.0)):
        y=float(gh(x,z))
        for k in range(11):a=r.uniform(0,6.28);e=r.uniform(.5,1.4);L=r.uniform(.3,.62);G.append(cyl((x,y,z),(x+L*math.cos(a)*math.cos(e),y+L*math.sin(e),z+L*math.sin(a)*math.cos(e)),.018,5))
    A(cat(*G),GRN,'x','bush');return P
SUND=np.array([.62,-.85,-.42])
def shoot(P,cam,wh=True):
    d=render(P,cam,aon=14,aol=.9,edge=.16,shadow=SUND,line=(34,12,14));o={k:d[k] for k in('pid','z','sh','ac','v','e','m')};X=d['X'];n=d['names'];N=d['N']
    sd=-SUND/np.linalg.norm(SUND)@cam['R'].T;nl=np.clip(N@sd,0,1)*d['sh'];L=np.clip(.10+.36*d['ac']+.60*nl,0,1.2);im=np.zeros(L.shape+(3,));bb=np.tile(B8,(65,38))[:520,:300]
    D,U=near(X[...,0],X[...,2]);land=(d['pid']==0);ns=vn(X,1.6,5);nf=vn(X,7,6)
    for i,p in enumerate(P):
        k=d['pid']==i;v=L*.80+.03+(.05*ns+.06*nf if i==0 else .03*nf);pl=p[2];w=pl[np.clip(np.floor(np.clip(v,0,.999)*len(pl)+bb*.85),0,len(pl)-1).astype(int)];im[k]=w[k]
    warm=np.array([1.04,.98,.90]);cool=np.array([.80,.78,1.08]);im=np.where((nl>.12)[...,None],im*warm,im*cool);im[d['e']]=(34,12,14)
    # cracked mud on the bed, only where dry
    r2=np.random.default_rng(2);nn=6200;c=np.stack([r2.uniform(-7,7,nn),r2.uniform(-19,16,nn)],1);from scipy.spatial import cKDTree;q,_=cKDTree(c).query(np.stack([X[...,0]+.05*nf,X[...,2]+.05*ns],-1),k=2);cr=land&(np.abs(D)<1.05)&(q[...,1]-q[...,0]<lp(.05,.018,np.clip((np.abs(D)-.5)/.6,0,1)))
    im=np.clip(im,0,255);dry=im.copy();dry[cr]=dry[cr]*.42;ed=land&np.roll(cr,1,0)&~cr;dry[ed]=np.minimum(255,dry[ed]*1.14+6)
    o.update(im=dry.astype(np.uint8),X=X.astype(np.float32),D=D.astype(np.float32),U=U.astype(np.float32),land=land,f=cam['R'][2],kid=d['pid']==n.index('kid'))
    if wh:
        o['wh']=[]
        for a in range(6):
            w=render([(wheel(-a*math.pi/24),None,WDP,'wood','w')],cam,aon=8,aol=.5,edge=.1,shadow=SUND,line=(24,8,8));m=w['m']&(w['z']>o['z']-.0);nl=np.clip(w['N']@sd,0,1)*w['sh'];v=np.clip(.14+.26*w['ac']+.55*nl,0,.99);x=WDP[np.clip(np.floor(v*len(WDP)+bb*.8),0,len(WDP)-1).astype(int)];x[w['e']]=(24,8,8);ys,xs=np.nonzero(m)
            if len(ys):b=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1));o['wh'].append((b,x[b].astype(np.uint8),m[b],w['X'][b][...,1].astype(np.float32)))
    return o
def WHT(o):
    a=o['im'].copy();b,i,m,y=o['wh'][2];a[b][m]=i[m];return a
if __name__=='__main__':
    t=time.time();P=parts();CA=dict(wide=camera(0,30,36,(0,.35,-1.9)),mill=camera(-14,17,66,(.35,1.35,.6)),bed=camera(12,24,60,(-2.3,-.2,-3.4)))
    o={}
    for n in CA:o[n]=shoot(P,CA[n],n!='bed');print(n,time.time()-t,flush=True)
    pickle.dump(o,open(OUT+'mill.pkl','wb'));cv2.imwrite('/home/claude/px/vid/dryriver/t/mill.png',np.concatenate([o[n]['im'] for n in CA]+[WHT(o['mill']),WHT(o['wide'])],1)[...,::-1])
