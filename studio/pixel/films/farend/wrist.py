"""LEFT wrist skeleton as separate, named, closed meshes (sculpted as distance fields, each bone has its own fitted joint faces).
frame in cm: x = thumb side, y = towards the fingers, z = back of the hand. Wrist joint line about y=0. Same frame as the MakeHuman left hand (handrig.py, scale 9.956 from wr).
If scanned bones become available: write their {name:(V,F)} in this frame to a/wrist.pkl and re-run the bakes."""
import numpy as np,pickle,sys,time,trimesh
from skimage.measure import marching_cubes
from scipy.ndimage import gaussian_filter
OUT='/home/claude/px/vid/farend/a/'
ZC=-.45
def ell(P,c,r,ax=None):
    d=P-np.array(c,np.float32)
    if ax is not None:d=d@np.array(ax,np.float32).T
    q=d/np.array(r,np.float32);k0=np.linalg.norm(q,axis=-1);k1=np.linalg.norm(q/np.array(r,np.float32),axis=-1);return k0*(k0-1)/(k1+1e-6)
def cap(P,a,b,ra,rb,mid=None,fl=1.):
    a,b=np.array(a,np.float32),np.array(b,np.float32);d=b-a;L=np.linalg.norm(d);d/=L;q=P-a;s=np.clip(q@d/L,0,1);r=ra+(rb-ra)*s
    if mid is not None:r=r-mid*np.sin(np.pi*s)
    e=q-(s*L)[...,None]*d;e[...,2]/=fl;return np.linalg.norm(e,axis=-1)-r
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def su(*D,k=.18):
    o=D[0]
    for d in D[1:]:o=smin(o,d,k)
    return o
def Rz(a):a=np.radians(a);return [[np.cos(a),np.sin(a),0],[-np.sin(a),np.cos(a),0],[0,0,1]]
# ---- the eight carpal bones. proximal row thumb side to little finger side: scaphoid lunate triquetrum pisiform; distal row: trapezium trapezoid capitate hamate
PP,PD=np.array([.92,.74,ZC+.06]),np.array([1.86,1.86,ZC-.42])      # scaphoid: proximal pole (arm end), distal pole (thumb end)
AX=(PD-PP)/np.linalg.norm(PD-PP);WA=PP+(PD-PP)*.47
def carp(P):
    z=ZC
    return dict(
     scaphoid=su(ell(P,PP,(.56,.52,.52)),cap(P,PP,PD,.47,.43,.10),ell(P,PD,(.56,.50,.52)),ell(P,PD+[.16,-.10,-.12],(.40,.38,.38)),k=.2),
     lunate=su(ell(P,(-.18,.66,z),(.78,.62,.74)),ell(P,(-.16,.80,z-.28),(.66,.52,.50))),
     triquetrum=su(ell(P,(-1.28,.98,z),(.62,.56,.54),Rz(25)),ell(P,(-1.52,1.22,z+.04),(.42,.44,.42))),
     pisiform=ell(P,(-1.46,.86,z-.92),(.42,.48,.38)),
     trapezium=su(ell(P,(2.38,2.66,z-.46),(.66,.50,.54),Rz(-28)),ell(P,(2.12,2.42,z-.38),(.50,.46,.48)),ell(P,(2.62,2.98,z-.66),(.42,.34,.42))),
     trapezoid=su(ell(P,(1.34,2.62,z+.02),(.54,.52,.50)),ell(P,(1.36,2.84,z+.12),(.52,.36,.44))),
     capitate=su(ell(P,(.30,1.52,z),(.58,.56,.60)),cap(P,(.30,1.55,z),(.22,2.70,z+.02),.50,.62,.06),ell(P,(.20,2.90,z+.08),(.66,.38,.58))),
     hamate=su(ell(P,(-1.00,2.50,z),(.80,.56,.56),Rz(14)),ell(P,(-.72,1.92,z),(.42,.66,.46),Rz(-16)),cap(P,(-1.05,2.45,z-.4),(-.86,2.42,z-1.12),.26,.20)))
FT={2:[(1.42,3.34,-.36),(2.45,9.55,.02),(2.86,12.11,-.18),(3.09,14.26,-.83),(3.30,16.0,-1.4)],3:[(.22,3.44,-.34),(0,9.5,0),(-.36,12.75,-.13),(-.52,15.16,-.71),(-.72,17.1,-1.2)],4:[(-.72,3.26,-.38),(-1.88,8.86,.16),(-2.65,11.66,.13),(-3.14,13.9,-.42),(-3.74,15.8,-.9)],5:[(-1.42,3.02,-.46),(-3.68,8.0,.02),(-4.4,10.06,-.35),(-4.85,11.32,-.81),(-5.40,12.6,-1.35)],1:[(2.86,3.28,-1.12),(4.25,5.65,-2.25),(5.66,7.95,-3.63),(6.5,9.55,-4.45)]}
def vol(f,b,h,sig=.7):
    ax=[np.arange(a,c+h,h,dtype=np.float32) for a,c in b];P=np.stack(np.meshgrid(*ax,indexing='ij'),-1);d=f(P);return ax,P,d
def mesh(d,b,h,sig=.8):
    d=gaussian_filter(np.clip(d,-.5,.5),sig);V,F,_,_=marching_cubes(d,0,spacing=(h,)*3);V=V+np.array([a for a,_ in b]);m=trimesh.Trimesh(V,F[:,::-1],process=True)
    p=m.split(only_watertight=False);m=max(p,key=lambda q:len(q.faces));trimesh.repair.fix_normals(m);return m
def sm(x,a,b):k=np.clip((x-a)/(b-a),0,1);return k*k*(3-2*k)
def radius(P):
    x,y,z=P[...,0],P[...,1],P[...,2];z=z-ZC-.10*np.clip(y,-30,0);f=sm(y,-4.6,-.5);c=.80+.10*sm(-y,2,8)-.05*f;w=.60+.86*f**1.3;h=.52+.46*f**1.2;p=2.3+.7*f
    d=(((np.abs(x-c)/w)**p+(np.abs(z)/h)**p+1e-6)**(1/p)-1)*np.minimum(w,h);q=np.clip(x-.45,-1.2,2.2);top=.02+.10*q+.17*np.clip(q,0,3)**2-.08*np.cos(np.clip(z/.9,-1.5,1.5)*1.57)+.05*np.exp(-((x-.42)/.12)**2)
    d=smax(d,(y-top)*.85,.16);return su(d,ell(P,(.95,-.75,ZC+.84),(.17,.50,.16)),ell(P,(1.72,-1.0,ZC+.62),(.16,.55,.16)),k=.16)
def ulna(P):
    x,y,z=P[...,0],P[...,1],P[...,2];z=z-ZC-.10*np.clip(y,-30,0)-.12;f=sm(y,-2.4,-.7);w=.44+.26*f;d=np.hypot(x+1.22,z)-w;d=smax(d,(y+.22+.10*np.hypot(x+1.22,z)),.18);return smin(d,cap(P,(-1.62,-.7,ZC),(-1.74,.16,ZC+.05),.20,.11),.16)
def longb(P,a,b,r,ra,rb):
    a,b=np.array(a),np.array(b);d=b-a;L=np.linalg.norm(d);u=d/L;q=P-a;s=np.clip(q@u/L,0,1);R=r*(1-.10*np.sin(np.pi*s))+(ra-r)*np.exp(-(s/.13)**2)+(rb-r)*np.exp(-((1-s)/.13)**2);t=np.clip(q@u,ra*.55,L-rb*.75);e=q-t[...,None]*u;return np.linalg.norm(e,axis=-1)-R
GAP=.17
INF=dict(scaphoid=.03,lunate=.08,triquetrum=.14,pisiform=.0,trapezium=.10,trapezoid=.10,capitate=.08,hamate=.10)
def smax(a,b,k):return -smin(-a,-b,k)
def build(h=.045):
    t=time.time();M={};b=((-2.6,3.6),(-.6,4.2),(-2.1,.75));ax,P,_=vol(lambda P:0,b,h);C=carp(P);C={k:v-INF[k] for k,v in C.items()};C['radius']=radius(P);C['ulna']=ulna(P)
    for f in range(1,6):C[f'mc{f}']=longb(P,FT[f][0],FT[f][1],.36 if f>1 else .44,(.62,.62,.58,.52,.50)[f-1],.55)
    K=list(C);S=np.stack([C[k] for k in K])
    for i,k in enumerate(K[:8]):
        d=S[i];o=np.min(np.delete(S,i,0),0);d=smax(d,(d-o)/2+GAP/2,.10);M[k]=mesh(d,b,h)
    print('carpals',time.time()-t,flush=True);h2=.07
    for k in('radius','ulna')+tuple(f'mc{f}' for f in range(1,6))+tuple(f'ph{f}{j}' for f in range(1,6) for j in range(1,len(FT[f])-1)):
        if k=='radius':b2=((-1.,2.9),(-9,1.4),(-2.6,.9));g=radius
        elif k=='ulna':b2=((-2.4,-.2),(-9,.6),(-2.6,.9));g=ulna
        else:
            f=int(k[2]);j=0 if k[:2]=='mc' else int(k[3]);p,q=np.array(FT[f][j]),np.array(FT[f][j+1]);e=(q-p)*(.05 if j else 0);p=p+e;q=q-(q-p)*.03;r=(.36 if f>1 else .44) if j==0 else (.33-.05*(j-1));ra,rb=((.62,.62,.58,.52,.50)[f-1],.55) if j==0 else (r*1.55,r*1.25);g=lambda P,p=p,q=q,r=r,ra=ra,rb=rb:longb(P,p,q,r,ra,rb);b2=[(min(p[i],q[i])-.8,max(p[i],q[i])+.8) for i in range(3)]
        ax,P2,d=vol(g,b2,h2)
        if k[:2]=='mc' or k in('radius','ulna'):
            C2=carp(P2);C2={k_:v_-INF[k_] for k_,v_ in C2.items()};o=np.min(np.stack(list(C2.values())+([ulna(P2)] if k=='radius' else [])),0) 
            if k=='radius':o=np.minimum(o,d+9)
            nb=[longb(P2,FT[g_][0],FT[g_][1],.36,(.62,.62,.58,.52,.50)[g_-1],.55) for g_ in range(2,6) if k[:2]=='mc' and f'mc{g_}'!=k]
            if nb:o=np.minimum(o,np.min(nb,0))
            d=smax(d,(d-o)/2+GAP/2,.10)
        M[k]=mesh(d,b2,h2)
    print('all',time.time()-t);return M
if __name__=='__main__':
    M=build();pickle.dump({k:(np.asarray(m.vertices,np.float32),np.asarray(m.faces)) for k,m in M.items()},open(OUT+'wrist.pkl','wb'))
    for k,m in M.items():print(k,len(m.faces),m.bounds.round(2).tolist(),'vol %.2f'%m.volume)
