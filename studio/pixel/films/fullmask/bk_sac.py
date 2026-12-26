"""end of the lung in 3D: left a healthy bunch, right a baggy one (walls broken into a few big spaces); one artery forks to both, its right branch can be pinched"""
import sys;ME='/home/claude/px/vid/fullmask/';sys.path[:0]=['/home/claude/px/vid/honeycrust']
from geo import *
from skimage import measure
import time;t0=time.time();T='t' in sys.argv
SAC=hx('3a0a1e 5a142c 80263e a63e50 c65c64 de7e7c ee9e96 f8beb0 fcd8ca feece2 ffffff');BAG=hx('1c1626 302838 4a3e50 665868 827482 9e909a b8acb2 cfc6c8 e2dcdc f2eeec ffffff');TUB=hx('2a1030 44204a 643a66 865a84 a67e9e c29eb4 d8bcc8 e8d4da f4e8ea fbf6f6 ffffff');RV=hx('3c0410 640a18 921624 be2830 de4640 f0705c faa084 ffd0b8');BV=hx('0c0c3a 181c5e 2a3286 4150ac 6072ca 8898de b4c0ee dee4fa')
r=np.random.default_rng(5)
def bunch(c,n,R,rs):
    P=[]
    for i in range(n):y=1-2*(i+.5)/n;a=i*2.39996+.4;q=np.array([math.cos(a)*math.sqrt(1-y*y),y,math.sin(a)*math.sqrt(1-y*y)]);P.append((np.array(c)+q*R*(.94+.12*r.random()),rs*(.90+.2*r.random())))
    return P
SP=bunch((-.24,.02,.0),20,.150,.080);BP=[((.21,.10,.02),.155),((.30,-.07,.05),.150),((.14,-.07,-.03),.125),((.25,.02,-.08),.150)]
TW=[((.0,.95,0),(.0,.56,0),.058),((.0,.56,0),(-.02,.36,0),.052),((-.02,.36,0),(-.17,.16,.0),.042),((-.02,.36,0),(.17,.20,.0),.042)]
AR=[(0,-.80,.10),(0,-.52,.12),(-.02,-.40,.13)];AL=[(-.02,-.40,.13),(-.09,-.32,.15),(-.18,-.24,.17),(-.24,-.16,.18)];AB=[(-.02,-.40,.13),(.07,-.34,.16),(.16,-.29,.19),(.24,-.20,.20)]
N=60 if T else 124
def smin(a,b,q):h=np.clip(.5+.5*(b-a)/q,0,1);return b*(1-h)+a*h-q*h*(1-h)
def cap(X,a,b):a,b=np.float32(a),np.float32(b);h=np.clip(((X-a)@(b-a))/((b-a)@(b-a)),0,1);return np.sqrt(((X-a-(b-a)*h[...,None])**2).sum(-1)),h
def vess(P,R,n=60):
    from scipy.interpolate import CubicSpline as CS;P=np.array(P);s=np.linspace(0,1,len(P));u=np.linspace(0,1,n);C=CS(s,P)(u);T_=np.gradient(C,axis=0);T_/=np.linalg.norm(T_,axis=1,keepdims=True);A=np.cross(T_,[0,0,1.]);A/=np.linalg.norm(A,axis=1,keepdims=True);B=np.cross(T_,A);th=np.linspace(0,2*np.pi,24,endpoint=False);V=np.concatenate([C[i]+R(u[i])*(np.cos(th)[:,None]*A[i]+np.sin(th)[:,None]*B[i]) for i in range(n)]);F=[]
    for i in range(n-1):
        for j in range(24):a,b=i*24+j,i*24+(j+1)%24;F+=[[a,b,a+24],[b,b+24,a+24]]
    m=trimesh.Trimesh(V,np.array(F),process=False);return m
def mesh_(k):
    x=np.linspace(-.52,.52,N);y=np.linspace(-.42,.92,int(N*1.29));z=np.linspace(-.34,.34,int(N*.66));X=np.stack(np.meshgrid(x,y,z,indexing='ij'),-1).astype(np.float32);d=np.full(X.shape[:3],9.,np.float32)
    for c,R in SP:d=smin(d,np.sqrt(((X-np.float32(c))**2).sum(-1))-R*(.88+.17*k),.016)
    e=np.full_like(d,9.)
    for c,R in BP:e=smin(e,np.sqrt(((X-np.float32(c))**2).sum(-1))-R,.045)
    d=np.minimum(d,e)
    for a,b,R in TW:d=smin(d,cap(X,a,b)[0]-R,.03)
    v,f,_,_=measure.marching_cubes(d,0.,spacing=(x[1]-x[0],y[1]-y[0],z[1]-z[0]));m=trimesh.Trimesh(v+np.array([x[0],y[0],z[0]]),f[:,::-1],process=False)
    if m.volume<0:m.invert()
    return m
def worley(P,f,seed):
    q=P*f;i=np.floor(q).astype(int);R=np.random.default_rng(seed).random((16,16,16,3));D1=np.full(P.shape[:-1],9.);D2=D1.copy()
    for a in(-1,0,1):
        for b in(-1,0,1):
            for c in(-1,0,1):j=i+[a,b,c];p=j+R[j[...,0]%16,j[...,1]%16,j[...,2]%16];e=np.sqrt(((q-p)**2).sum(-1));n=np.minimum(D1,e);D2=np.where(e<D1,D1,np.minimum(D2,e));D1=n
    return D2-D1
CC=camera(-4,4,315,(.0,.03,0))
def shot(k,o):
    """k breath of the healthy bunch, o 0 pinched .. 1 open"""
    m=mesh_(k);v=np.asarray(m.vertices);pin=lambda u:.030*(1-(1-o)*.72*np.exp(-((u-.45)/.20)**2))*(1-.25*(1-o)*(u>.45))
    d=render([(m,v,SAC,'x','sac'),(cat(vess(AR,lambda u:.042),ball((-.02,-.395,.135),(.044,.044,.044))),None,BV,'gloss','art'),(vess(AL,lambda u:.034),None,BV,'gloss','art'),(vess(AB,pin),None,BV,'gloss','art')],CC,aon=6 if T else 18,aol=.16,edge=.012,line=(24,4,24));X=d['X'];M_=d['pid']==0;ac=d['ac'];N_=d['N'];im=d['im'].copy();b=np.tile(B8,(66,38))[:520,:300]
    tw=np.min([cap(X,a,c)[0]/R for a,c,R in TW],0);ns=np.min([np.sqrt(((X-c)**2).sum(-1))/R for c,R in SP],0);nb=np.min([np.sqrt(((X-np.array(c))**2).sum(-1))/R for c,R in BP],0);bad=nb<np.minimum(ns,1.35);tb=M_&(tw<1.16)&((np.minimum(ns,nb)>1.10)|(X[...,1]>.28))
    lit=.10+.52*np.clip(N_@LK,0,1)*(.3+.7*ac)+.30*ac;pq=lambda kk,p,v_:im.__setitem__(kk,p[np.clip(np.floor(np.clip(v_,0,.999)*len(p)+b*.8),0,len(p)-1).astype(int)][kk]);hl=np.clip(N_@HH,0,1)
    soot=.55*vn(X,15.,4)+.3*vn(X,40.,6);pq(M_&~bad,SAC,lit+.13+.30*hl**40);pq(M_&bad,BAG,lit*.86-.04-.16*np.clip(soot,0,1)+.20*hl**30);pq(tb,TUB,lit+.05*np.sin(X[...,1]*150)+.25*hl**30)
    w=worley(X,13.,3);w2=worley(X,7.5,9);cg=M_&~tb&~bad&(w<.165);cb=M_&~tb&bad&(w2<.050+.055*o);sh=M_&~tb&np.roll(np.roll(cg|cb,2,0),1,1)&~cg&~cb;im[sh]=(im[sh]*.66).astype(np.uint8)
    side=np.clip(.5+(X[...,1]-.0)*2.2+.25*vn(X,6.,2),0,1);red=side+.2*b>.5;vv=lit*.55+.42*np.sqrt(np.clip(1-w/.165,0,1));pq(cg&red,RV,vv);pq(cg&~red,BV,vv);wd=.050+.055*o;vv=lit*.55+(.12+.32*o)*np.sqrt(np.clip(1-w2/wd,0,1));pq(cb,BV if o<.15 else RV,vv);k_=cb&(b+.5>o);pq(k_,BV,vv*.8)
    im[d['e']]=(24,4,24);q=proj(CC,np.array([AB[1],AB[2],AB[3],AL[2],AR[0],AR[2],TW[1][0],(-.24,.02,.2),(.24,.02,.2)]))[:,:2];return dict(im=np.where(d['m'][...,None],im,0).astype(np.uint8),m=d['m'],bad=(M_&bad&~tb),pt=q)
if __name__=='__main__':
    L=[(0,0),(1,1)] if T else [(k,0) for k in np.linspace(0,1,6)]+[(.5,o) for o in(.25,.5,.75,1.)]+[(0,1.),(1.,1.)]
    o=[]
    for k,q in L:o.append(shot(k,q));print(k,q,round(time.time()-t0,1),flush=True)
    if not T:pickle.dump(o,open(ME+'a/sac.pkl','wb'))
    s=[]
    for i in(0,-1):a=o[i]['im'].copy();a[~o[i]['m']]=(20,40,60);s.append(a)
    cv2.imwrite(ME+'t/sac.png',cv2.resize(np.concatenate(s,1)[...,::-1],None,fx=2,fy=2,interpolation=0))
