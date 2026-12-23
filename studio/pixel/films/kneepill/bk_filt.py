"""one kidney filter, opened from the front. Blood comes DOWN through a gate of ring-shaped muscle (right), knot, cup; the vessel out runs down beside the tubule."""
import time;t0=time.time()
from body import *
from geo import cat,cyl,loft
from skimage.measure import marching_cubes
from scipy.interpolate import CubicSpline
import pickle,math
A_=HERE+'a/'
def spl(p,n=60):p=np.array(p,float);u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];return CubicSpline(u,p)(np.linspace(0,u[-1],n))
S=.02
xs=np.arange(-1.85,1.95,S,np.float32);ys=np.arange(-2.95,2.95,S,np.float32);zs=np.arange(-1.4,.55,S,np.float32)
G=np.stack(np.meshgrid(xs,ys,zs,indexing='ij'),-1)
def tubed(P,R):
    P=np.array(P,np.float32);R=np.broadcast_to(np.array(R,np.float32),(len(P),));best=np.full(G.shape[:3],9.,np.float32)
    for i in range(len(P)-1):
        a,b=P[i],P[i+1];m=max(R[i],R[i+1])+.45;lo,hi=np.minimum(a,b)-m,np.maximum(a,b)+m;ix=[slice(*np.searchsorted(q,[l,h])) for q,l,h in zip((xs,ys,zs),lo,hi)];g=G[ix[0],ix[1],ix[2]]
        if g.size==0:continue
        v=b-a;q=np.clip(((g-a)@v)/(v@v+1e-9),0,1);d=np.linalg.norm(g-a-q[...,None]*v,axis=-1)-(R[i]+(R[i+1]-R[i])*q);s=best[ix[0],ix[1],ix[2]];np.minimum(s,d,out=s)
    return best
smin=lambda a,b,k:(lambda h:b+(a-b)*h-k*h*(1-h))(np.clip(.5+.5*(b-a)/k,0,1))
def mesh(f,lev=0.):
    v,F,n,_=marching_cubes(f,lev);v=v*S+np.array([xs[0],ys[0],zs[0]]);return trimesh.Trimesh(v,F[:,::-1],process=False)
CUP=np.array([-.22,.62,-.22]);CR=.98
AFF=spl([(1.00,2.95,-.12),(1.03,2.35,-.12),(1.02,1.90,-.12),(.90,1.50,-.13),(.62,1.22,-.16),(.30,1.02,-.22)],60)
EFF=spl([(.36,.66,-.40),(.78,.70,-.28),(1.18,.52,-.27),(1.40,.05,-.28),(1.34,-.60,-.28),(1.16,-1.20,-.28),(1.10,-1.85,-.28),(1.22,-2.95,-.28)],90)
TUB=spl([(-.42,-.28,-.22),(-.42,-.70,-.22),(-.10,-1.02,-.20),(.34,-1.14,-.20),(.52,-1.44,-.20),(.36,-1.76,-.20),(-.10,-1.90,-.20),(-.52,-2.12,-.20),(-.58,-2.50,-.20),(-.54,-2.95,-.20)],110)
TAP=.30;RA=.27;RT=.235;WL=.085
def rad(o):u=np.linspace(0,1,len(AFF));return RA*(1-(.80*(1-o))*np.exp(-((u-TAP)/.13)**2)-(.36*(1-o))*np.clip((u-TAP)/.2,0,1))
def rings(o):
    """five bands of ring muscle round the gate; tight ones are fat and close in"""
    ra=rad(o);f=np.full(G.shape[:3],9.,np.float32)
    for k in range(5):
        u=(TAP-.13+.065*k)*59;i=int(round(u));p=AFF[int(u)]*(1-u%1)+AFF[int(u)+1]*(u%1);d=AFF[i+1]-AFF[i-1];d=d/np.linalg.norm(d);q=G-p.astype(np.float32);al=q@d.astype(np.float32);rr=np.linalg.norm(q-al[...,None]*d.astype(np.float32),axis=-1);rt=.072+.022*(1-o);R=ra[i]+WL+rt*.70;f=np.minimum(f,np.hypot((rr-R)*.92,al*1.12)-rt)
    return np.maximum(f,G[...,2]+.06)
def cutaway(o):
    ra=rad(o);inn=tubed(AFF,ra);out=tubed(AFF,np.maximum(ra+WL+.05*(1-ra/RA),.15));ves=np.maximum(np.maximum(out,-inn),G[...,2]+.10)
    c=np.linalg.norm(G-CUP.astype(np.float32),axis=-1);ti=tubed(TUB,RT);to=tubed(TUB,RT+.125);ci=smin(c-CR,ti,.16);co=smin(c-(CR+.11),to,.16)
    hole=np.minimum(tubed(AFF[40:],np.maximum(ra[40:],.10)+.02),tubed(EFF[:26],.19));cup=np.maximum(np.maximum(co,-ci),-hole);cup=np.maximum(cup,G[...,2]+.10)
    ei=tubed(EFF,.155);eo=tubed(EFF,.225);ef=np.maximum(np.maximum(eo,-ei),G[...,2]+.20);ef=np.maximum(ef,-(c-CR*.8));ves=np.maximum(ves,-(c-CR*.74))
    return mesh(ves),mesh(cup),mesh(ef),mesh(rings(o))
def tuft(seed=11):
    r=np.random.default_rng(seed);T=[];N=28;c=CUP*[1,1,0]+[.02,-.02,-.22]
    T.append(tubed(spl([AFF[-3]+[0,0,-.06],AFF[-1]+[-.05,-.05,-.04],c+[.15,.12,0]],20),np.linspace(.17,.10,20)));T.append(tubed(spl([EFF[14],EFF[0]+[-.02,0,0],c+[.20,.0,0]],20),np.linspace(.15,.09,20)))
    for k in range(N):
        z=1-1.45*(k+.5)/N;a=k*2.39996+.3;q=math.sqrt(max(0,1-z*z));d=np.array([q*math.cos(a),q*math.sin(a),z]);u=np.cross(d,r.standard_normal(3));u/=np.linalg.norm(u);L=.58+.08*r.random();w=.105+.035*r.random();b=np.cross(d,u);tw=.09*r.choice([-1,1])
        p=[c+u*.03]+[c+d*L*q_+u*w*math.sin(min(1,q_*1.15)*2.4)+b*tw*math.sin(q_*5) for q_ in(.4,.65,.88)]+[c+d*L*1.02]+[c+d*L*q_-u*w*math.sin(min(1,q_*1.15)*2.4)+b*tw*math.sin(q_*5+1) for q_ in(.88,.65,.4)]+[c-u*.03]
        T.append(tubed(spl(p,40),.062+.010*r.random()))
    f=T[0]
    for q in T[1:]:f=smin(f,q,.018)
    return f
CAP=hx('28040c 4c0a14 761420 a0222a c43a38 de5c4c ee8068 f8a88c fdcbb0 ffe8d8 ffffff');WALL=hx('2a0610 52101c 7c202a a4383a c4544c dc7862 ec9c80 f6bea0 fcdcc4 fff0e2 ffffff')
CUPP=hx('2a1206 4e260a 7a4212 a6621c c8842c e2a648 f0c46e f8dc9a fdedc6 fff8e8 ffffff');EFP=hx('120a30 20164e 342470 4c3894 6852b4 8872cc a894de c6b8ec e0d6f6 f4f0fc ffffff');MUS=hx('30061c 560e32 80194a a82c60 cc4676 e2688e f08ea8 f8b4c2 fcd4da ffecee ffffff')
VP=dict(w=370,h=600,ext=6.0,cen=(0,0,0),yaw=0,pitch=0,aon=18,aol=.6,edge=.10)
def spr(parts,**kk):
    L=[]
    for i,(m,p,s) in enumerate(parts):n='fz%d'%i;v=np.asarray(m.vertices)/40.;O._C[n]=[(n,trimesh.Trimesh(v,m.faces,process=False))];L.append((n,'.',p,s))
    V=dict(VP,**kk);return sprite(L,**dict(V,ext=V['ext']/40.,aol=V['aol']/40*100,edge=V['edge']/40*(.2367/(V['ext']/40))))
if __name__=='__main__':
    w=sys.argv[1:];TU=mesh(np.maximum(tuft(),-9.));print('tuft',time.time()-t0,flush=True)
    os_=(1.,0.) if 'test' in w else (1.,.84,.68,.52,.36,.18,0.);R=[]
    for o in os_:
        v,c,e,mu=cutaway(o);d=spr([(v,WALL,'wet'),(c,CUPP,'tube'),(e,EFP,'wet'),(TU,CAP,'wet'),(mu,MUS,'tube')],**({'aon':5} if 'test' in w else {}))
        R.append(dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int8)));print(o,time.time()-t0,flush=True)
    if 'test' in w:show(R,HERE+'t/f.png',(24,14,60),2)
    else:pickle.dump(dict(fr=R,o=os_,aff=AFF,eff=EFF,tub=TUB,cup=CUP,CR=CR,tap=AFF[int(TAP*59)],rads=[rad(o) for o in os_]),open(A_+'filt.pkl','wb'))
