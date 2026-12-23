"""the kidney's filter, opened from the front: vessel IN (left, with the brass tap), knot of capillaries, cup, tubule leaving below. All one implicit surface, ray traced."""
import time;t0=time.time()
from body import *
from geo import cat,cyl,loft
from skimage.measure import marching_cubes
from scipy.interpolate import CubicSpline
import pickle
A_=HERE+'a/'
def spl(p,n=60):p=np.array(p,float);u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];return CubicSpline(u,p)(np.linspace(0,u[-1],n))
S=.02                              # voxel; world units: 1 = 100 px ; x -1.5..1.5, y -2.6..2.6
xs=np.arange(-1.8,1.8,S,np.float32);ys=np.arange(-2.9,2.9,S,np.float32);zs=np.arange(-1.5,.62,S,np.float32)
G=np.stack(np.meshgrid(xs,ys,zs,indexing='ij'),-1)
def tubed(P,R):
    """distance to a polyline minus radius (radius varies along it)"""
    P=np.array(P,np.float32);R=np.broadcast_to(np.array(R,np.float32),(len(P),));best=np.full(G.shape[:3],9.,np.float32)
    for i in range(len(P)-1):
        a,b=P[i],P[i+1];m=max(R[i],R[i+1])+.45;lo,hi=np.minimum(a,b)-m,np.maximum(a,b)+m;ix=[slice(*np.searchsorted(q,[l,h])) for q,l,h in zip((xs,ys,zs),lo,hi)];g=G[ix[0],ix[1],ix[2]]
        if g.size==0:continue
        v=b-a;q=np.clip(((g-a)@v)/(v@v+1e-9),0,1);d=np.linalg.norm(g-a-q[...,None]*v,axis=-1)-(R[i]+(R[i+1]-R[i])*q);s=best[ix[0],ix[1],ix[2]];np.minimum(s,d,out=s)
    return best
smin=lambda a,b,k:(lambda h:b+(a-b)*h-k*h*(1-h))(np.clip(.5+.5*(b-a)/k,0,1))
smax=lambda a,b,k:-smin(-a,-b,k)
def mesh(f,lev=0.):
    v,F,n,_=marching_cubes(f,lev);v=v*S+np.array([xs[0],ys[0],zs[0]]);return trimesh.Trimesh(v,F[:,::-1],process=False)
CUP=np.array([.18,.10,-.22]);CR=1.02           # cup centre and inner radius
AFF=spl([(-1.75,1.72,-.10),(-1.25,1.55,-.10),(-.85,1.28,-.10),(-.52,.95,-.12),(-.22,.62,-.2)],60)
EFF=spl([(.20,.66,-.42),(.52,1.02,-.40),(.80,1.45,-.36),(1.05,1.95,-.30),(1.25,2.85,-.30)],50)
TUB=spl([(.22,-.75,-.22),(.18,-1.15,-.22),(-.10,-1.42,-.20),(-.50,-1.48,-.20),(-.80,-1.70,-.20),(-.72,-2.02,-.20),(-.35,-2.16,-.20),(.10,-2.22,-.20),(.35,-2.55,-.20),(.38,-2.9,-.20)],110)
TAP=.42                             # where the tap sits along AFF
RA=.265;RT=.255;WL=.095
def rad(o):
    """inner radius along the vessel in; o=1 wide open, 0 shut to a crack"""
    u=np.linspace(0,1,len(AFF));return RA*(1-(.80*(1-o))*np.exp(-((u-TAP)/.15)**2)-(.38*(1-o))*np.clip((u-TAP)/.2,0,1))
def cutaway(o):
    ra=rad(o);inn=tubed(AFF,ra);out=tubed(AFF,np.maximum(ra+WL+.05*(1-ra/RA),.16));ves=np.maximum(np.maximum(out,-inn),G[...,2]+.10)           # vessel wall, front half gone
    c=np.linalg.norm(G-CUP,axis=-1);ti=tubed(TUB,RT-.0);to=tubed(TUB,RT+.115);ci=smin(c-CR,ti,.16);co=smin(c-(CR+.115),to,.16)
    hole=np.minimum(tubed(AFF[38:],np.maximum(ra[38:],.10)+.02),tubed(EFF[:22],.20));cup=np.maximum(np.maximum(co,-ci),-hole);cup=np.maximum(cup,G[...,2]+.10)
    ei=tubed(EFF,.150);eo=tubed(EFF,.225);ef=np.maximum(np.maximum(eo,-ei),G[...,2]+.24);ef=np.maximum(ef,-(c-CR*.8));ves=np.maximum(ves,-(c-CR*.74))
    return mesh(ves),mesh(cup),mesh(ef)
def tuft(seed=3):
    """knot of capillary loops"""
    r=np.random.default_rng(seed);T=[];N=30;c=CUP*[1,1,0]+[0,-.02,-.22]
    T.append(tubed(spl([AFF[-3]+[0,0,-.10],AFF[-1]+[.04,-.05,-.08],c+[-.12,.22,0]],20),np.linspace(.17,.10,20)));T.append(tubed(spl([EFF[12],EFF[0]+[0,.03,0],c+[.10,.25,0]],20),np.linspace(.15,.09,20)))
    for k in range(N):
        z=1-1.45*(k+.5)/N;a=k*2.39996+.3;q=math.sqrt(max(0,1-z*z));d=np.array([q*math.cos(a),q*math.sin(a),z]);u=np.cross(d,r.standard_normal(3));u/=np.linalg.norm(u);L=.60+.08*r.random();w=.105+.035*r.random();b=np.cross(d,u);tw=.09*r.choice([-1,1])
        p=[c+u*.03]+[c+d*L*q_+u*w*math.sin(min(1,q_*1.15)*2.4)+b*tw*math.sin(q_*5) for q_ in(.4,.65,.88)]+[c+d*L*1.02]+[c+d*L*q_-u*w*math.sin(min(1,q_*1.15)*2.4)+b*tw*math.sin(q_*5+1) for q_ in(.88,.65,.4)]+[c-u*.03]
        T.append(tubed(spl(p,40),.058+.010*r.random()))
    f=T[0]
    for q in T[1:]:f=smin(f,q,.018)
    return f
import math
CAP=hx('28040c 4c0a14 761420 a0222a c43a38 de5c4c ee8068 f8a88c fdcbb0 ffe8d8 ffffff');WALL=hx('2a0610 52101c 7c202a a4383a c4544c dc7862 ec9c80 f6bea0 fcdcc4 fff0e2 ffffff');CUPP=hx('1c0c24 361a3c 522a54 72406a 925a7e b07a92 caa0aa dfc2c2 efdeda faf2ec ffffff');EFP=hx('240818 44142c 662644 883e5c a85c74 c48090 d8a4ac e8c4c4 f4dedA fdf2ee ffffff'.replace('dedA','deda'))
VP=dict(w=360,h=600,ext=6.0,cen=(0,0,0),yaw=0,pitch=0,aon=20,aol=.6,edge=.10)
O.NZ=1
def spr(parts):
    L=[]
    for i,(m,p,s) in enumerate(parts):n='fz%d'%i;v=np.asarray(m.vertices)/40.;O._C[n]=[(n,trimesh.Trimesh(v,m.faces,process=False))];L.append((n,'.',p,s))
    k=dict(VP,ext=VP['ext']/40.,aol=VP['aol']/40*100,edge=VP['edge']/40*(.2367/(VP['ext']/40)));return sprite(L,**k)
if __name__=='__main__':
    w=sys.argv[1:]
    f=tuft();TU=mesh(np.maximum(f,-9.));print('tuft',len(TU.faces),time.time()-t0,flush=True)
    os_=(1.,.0) if 'test' in w else (1.,.82,.64,.46,.28,.12,0.);R=[]
    for o in os_:
        v,c,e=cutaway(o);d=spr([(v,WALL,'wet'),(c,CUPP,'wet'),(e,EFP,'wet'),(TU,CAP,'wet')]);n=np.array(d['names']+['']);X=d['P']*40
        R.append(dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int8),z=np.where(d['m'],X[...,2],-9).astype(np.float16)));print(o,time.time()-t0,flush=True)
    if 'test' in w:show(R,HERE+'t/f.png',(10,40,50),2)
    else:pickle.dump(dict(fr=R,o=os_,aff=AFF,eff=EFF,tub=TUB,cup=CUP,CR=CR,tap=AFF[int(TAP*59)],rads=[rad(o) for o in os_]),open(A_+'filt.pkl','wb'))
