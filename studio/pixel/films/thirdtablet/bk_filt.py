"""one filter, hung from the top like a lamp: the way IN comes down from the tank on the left, the way OUT leaves on the right, six coiled lobes in the middle, a pearl cup underneath"""
import time;t0=time.time()
from body import *
from skimage.measure import marching_cubes
from scipy.interpolate import CubicSpline
import pickle,math
A_=HERE+'a/';w_=sys.argv[1:];TEST='test' in w_
def spl(p,n=60):p=np.array(p,float);u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];return CubicSpline(u,p)(np.linspace(0,u[-1],n))
S=.022
def Gr(x0,x1,y0,y1,z0,z1):
    global xs,ys,zs,G
    xs,ys,zs=[np.arange(a,b,S,np.float32) for a,b in((x0,x1),(y0,y1),(z0,z1))];G=np.stack(np.meshgrid(xs,ys,zs,indexing='ij'),-1)
def tubed(P,R,pad=.30):
    P=np.array(P,np.float32);R=np.broadcast_to(np.array(R,np.float32),(len(P),));best=np.full(G.shape[:3],9.,np.float32)
    for i in range(len(P)-1):
        a,b=P[i],P[i+1];m=max(R[i],R[i+1])+pad;lo,hi=np.minimum(a,b)-m,np.maximum(a,b)+m;ix=[slice(*np.searchsorted(q,[l,h])) for q,l,h in zip((xs,ys,zs),lo,hi)];g=G[ix[0],ix[1],ix[2]]
        if g.size==0:continue
        v=b-a;q=np.clip(((g-a)@v)/(v@v+1e-9),0,1);d=np.linalg.norm(g-a-q[...,None]*v,axis=-1)-(R[i]+(R[i+1]-R[i])*q);s=best[ix[0],ix[1],ix[2]];np.minimum(s,d,out=s)
    return best
smin=lambda a,b,k:(lambda h:b+(a-b)*h-k*h*(1-h))(np.clip(.5+.5*(b-a)/k,0,1))
def mesh(f):
    v,F,n,_=marching_cubes(f,0.);v=v*S+np.array([xs[0],ys[0],zs[0]]);return trimesh.Trimesh(v,F[:,::-1],process=False)
AFF=spl([(-1.12,2.05,-.12),(-1.12,1.80,-.12),(-1.02,1.56,-.12),(-.74,1.40,-.12),(-.44,1.22,-.12),(-.24,.98,-.13),(-.15,.74,-.24)],70)
EFF=spl([(.15,.74,-.24),(.24,.98,-.13),(.44,1.22,-.12),(.78,1.40,-.12),(1.25,1.50,-.12),(1.75,1.52,-.12),(2.35,1.50,-.12)],70)
WL=.075
RIN={k:v for k,v in zip(range(9),(.055,.072,.095,.12,.15,.18,.205,.23,.255))}     # 5/6 = normal, 8 = held wide open, 0 = squeezed
ROUT=(.135,.160,.185,.210,.235)
U70=np.linspace(0,1,70)
def rin(r):k=np.clip((U70-.10)/.16,0,1);k=k*k*(3-2*k);e=np.clip((U70-.90)/.10,0,1);return (.205+(r-.205)*k)*(1-.28*e)
def rout(r):k=np.clip((U70-.03)/.16,0,1);return (.12+(r-.12)*k)
def pipe(P,ra,zc=.10):
    wl=WL+.055*np.clip((.20-ra)/.15,0,1);inn=tubed(P,ra);out=tubed(P,ra+wl);q=np.maximum(np.maximum(out,-inn),G[...,2]+zc);return mesh(q)
def bands(P,ra,n,lo,hi):
    """ring muscle round the outside: seen as plump beads along both cut edges"""
    f=np.full(G.shape[:3],9.,np.float32);wl=WL+.055*np.clip((.20-ra)/.15,0,1)
    for k in range(n):
        u=(lo+(hi-lo)*k/(n-1))*69;i=min(68,max(1,int(u)));p=P[i]*(1-u%1)+P[i+1]*(u%1) if i<69 else P[i];d=P[min(69,i+1)]-P[i-1];d/=np.linalg.norm(d);q=G-p.astype(np.float32);al=q@d.astype(np.float32);rr=np.linalg.norm(q-al[...,None]*d.astype(np.float32),axis=-1);tt=.050+.020*np.clip((.20-ra[i])/.15,0,1);R=ra[i]+wl[i]+tt*.62;f=np.minimum(f,np.hypot(rr-R,al*1.02)-tt)
    return mesh(np.maximum(f,G[...,2]+.05))
CUP=np.array([0,.0,-.28]);CR=1.0
TUB=spl([(0,-.80,-.24),(0,-1.15,-.20),(.02,-1.55,-.20),(.22,-1.95,-.20),(.10,-2.4,-.20),(-.20,-2.8,-.20),(-.22,-3.4,-.20)],80)
def capsule_():
    c=np.linalg.norm((G-CUP.astype(np.float32))*np.array([1.,.97,1.],np.float32),axis=-1);r=np.interp(np.linspace(0,1,80),[0,.16,.32,1],[.42,.24,.20,.20]);ti=tubed(TUB,r,.45);to=tubed(TUB,r+.10,.45);ci=smin(c-CR,ti,.16);co=smin(c-(CR+.10),to,.16);hole=np.minimum(tubed(AFF[44:],.33),tubed(EFF[:30],.33));f=np.maximum(np.maximum(co,-ci),-hole);return mesh(np.maximum(f,G[...,2]+.10))
def tuft(k):
    """k 0 full .. 1 slack. six lobes, each one vessel wound like a spring round its stalk; slack = thinner, longer coils that sag together and hang"""
    top=np.array([0,.66,-.30]);T=[];r=np.random.default_rng(5);tr=.082-.034*k;L=[(-.60,-.05,.02),(.60,-.05,.02),(-.36,-.50,.10),(.36,-.50,.10),(.0,-.28,.34),(-.0,-.66,.02),(-.40,.20,.28),(.40,.20,.28),(-.24,-.30,.36),(.26,-.28,.36),(-.62,-.32,-.10),(.62,-.32,-.10),(.0,.16,.44)]
    f=None
    for j,e in enumerate(L):
        e=np.array(e)*np.array([1-.30*k,1.,1-.45*k])+np.array([0,-.14*k,-.10]);n=110;u=np.linspace(0,1,n);turn=4.6 if j not in(6,7,12) else 3.2;s=1 if j%2 else -1
        ax=(e-top);ln=np.linalg.norm(ax);ax=ax/ln;a=np.cross(ax,[.2,.1,1.]);a/=np.linalg.norm(a);b=np.cross(ax,a);R=(.205-.075*k)*np.sin(np.pi*np.clip(u*.93+.07,0,1))**.55*(1+.10*np.sin(u*9+j));ph=2*np.pi*turn*u*s+j*1.3
        ln*=1.06;mid=top+np.outer(u*ln*1.02,ax);mid[:,1]-=.10*k*np.sin(np.pi*u)+.06*k*np.sin(u*8+j);bow=.12*np.sin(np.pi*u);mid[:,0]+=bow*np.sign(e[0])*(1-k)
        P=mid+R[:,None]*(np.cos(ph)[:,None]*a+np.sin(ph)[:,None]*b);w=tr*(1+.10*np.sin(ph*.5+j)*(1-k)+.22*k*np.sin(u*31+j));t=tubed(P,w,.10);f=t if f is None else smin(f,t,.018)
    for P in(AFF,EFF[::-1]):f=smin(f,tubed(np.concatenate([P[-6:],[[P[-1][0]*.5,.60,-.30]]]),.115-.035*k,.15),.03)
    return mesh(f)
CAP=hx('28040c 4c0a14 7a1620 aa242a d03c34 e8604a f68a68 fcb48e fed6b8 fff0e0 ffffff');SLK=hx('1c1222 32223a 4a3650 644c66 80647c 9a7e92 b49aa8 ccb6be e0d0d4 f2e8ea ffffff')
PINK=hx('34061a 5e0e2a 8a1c3e b43252 d44e64 ea7078 f69892 fdbfb0 fedcd0 fff2ec ffffff');LAV=hx('160a3c 2a165e 422684 5e3caa 7c58ca 9a7ae0 b69eee cfc0f6 e4dcfb f6f2ff ffffff')
PEAR=hx('4a2a4c 6c4668 8e6686 ae88a2 caaaba dec6ce ecdcde f6eeec fdfaf6 ffffff ffffff');MUS=hx('4a1206 78240a a63c10 d05a1c ec7c30 f89e50 fcbe78 fed8a2 feebca fff8ea ffffff');MUV=hx('0c1446 18246c 283a96 3e56be 5a78dc 7c9aee a0bcf8 c2d6fc e0ebfe f6faff ffffff')
W0,H0,PPM=330,580,82.;OY=320
VP=dict(w=W0,h=H0,ext=H0/PPM,cen=(0,(OY-H0/2)/PPM,0),yaw=0,pitch=0,aon=5 if TEST else 18,aol=.5,edge=.10)
def spr(parts,**kk):
    L=[]
    for i,(m,p,s) in enumerate(parts):n='fz%d'%i;v=np.asarray(m.vertices)/40.;O._C[n]=[(n,trimesh.Trimesh(v,m.faces,process=False))];L.append((n,'.',p,s))
    V=dict(VP,**kk);d=sprite(L,**dict(V,ext=V['ext']/40.,cen=tuple(c/40. for c in V['cen']),aol=V['aol']/40*100,edge=V['edge']/40*(.2367/(V['ext']/40))));return dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int8))
def lum(P,ra):
    X_,Y_=np.meshgrid((np.arange(W0)+.5-W0/2)/PPM,(OY-np.arange(H0)-.5)/PPM);b=np.full(X_.shape,9.)
    for i in range(len(P)-1):
        a,c=P[i][:2],P[i+1][:2];v=c-a;q=np.clip(((X_-a[0])*v[0]+(Y_-a[1])*v[1])/(v@v+1e-9),0,1);b=np.minimum(b,np.hypot(X_-a[0]-q*v[0],Y_-a[1]-q*v[1])-(ra[i]+(ra[i+1]-ra[i])*q))
    return b<0
if __name__=='__main__':
    o={};Gr(-1.75,2.45,.45,2.10,-.75,.02);KI=(0,6,8) if TEST else range(9);KO=(0,4) if TEST else range(5)
    o['in']={k:spr([(pipe(AFF,rin(RIN[k])),PINK,'wet'),(bands(AFF,rin(RIN[k]),9,.40,.84),MUS,'tube')]) for k in KI};print('in',time.time()-t0,flush=True)
    o['out']={k:spr([(pipe(EFF,rout(ROUT[k])),LAV,'wet'),(bands(EFF,rout(ROUT[k]),7,.20,.46),MUV,'tube')]) for k in KO};print('out',time.time()-t0,flush=True)
    Gr(-1.3,1.3,-3.3,1.25,-1.5,.0);o['cup']=spr([(capsule_(),PEAR,'wet')]);print('cup',time.time()-t0,flush=True)
    Gr(-1.05,1.05,-1.15,.95,-.95,.55);o['tuft']=[]
    for k in((0,1.) if TEST else np.linspace(0,1,9)):o['tuft'].append(spr([(tuft(k),CAP,'wet')]));print('tuft',k,time.time()-t0,flush=True)
    o['lin']=[lum(AFF[:66],rin(RIN[k])[:66]) for k in range(9)];o['lout']=[lum(EFF[4:],rout(r)[4:]) for r in ROUT];X_,Y_=np.meshgrid((np.arange(W0)+.5-W0/2)/PPM,(OY-np.arange(H0)-.5)/PPM);rt=np.interp(np.linspace(0,1,80),[0,.16,.32,1],[.42,.24,.20,.20]);o['lcup']=lum(TUB,rt)|(np.hypot(X_-CUP[0],(Y_-CUP[1])*.97)<CR-.0);o.update(aff=AFF,eff=EFF,tub=TUB,rin=[rin(RIN[k]) for k in range(9)],rout=[rout(r) for r in ROUT],ppm=PPM,oy=OY)
    if TEST:
        R=[]
        for a,b,c in((6,0,0),(0,4,1)):
            im=np.zeros((H0,W0,3),np.uint8)+np.array([110,190,165],np.uint8)
            for s,l in((o['cup'],o['lcup']),(o['tuft'][c],None),(o['in'][a],o['lin'][a]),(o['out'][b],o['lout'][b])):
                q=s['im'].copy()
                if l is not None:q[l]=(q[l]*np.array([.34,.16,.36])).astype(np.uint8)
                im[s['m']]=q[s['m']]
            R.append(im)
        cv2.imwrite(HERE+'t/f.png',cv2.resize(np.concatenate(R,1)[...,::-1],None,fx=2,fy=2,interpolation=0))
    else:pickle.dump(o,open(A_+'filt.pkl','wb'))
    print(time.time()-t0)
