"""the end of the lung: 3D bunch of air sacs in their net of capillaries; flat cut through the same sacs. All new for this film."""
import sys;sys.path[:0]=['/home/claude/px/vid/honeycrust']
from geo import *
from skimage import measure
import time;t0=time.time();ME='/home/claude/px/vid/fullminute/';T='t' in sys.argv
SAC=hx('3a0a1e 5a142c 80263e a63e50 c65c64 de7e7c ee9e96 f8beb0 fcd8ca feece2 ffffff');TUB=hx('2a1030 44204a 643a66 865a84 a67e9e c29eb4 d8bcc8 e8d4da f4e8ea fbf6f6 ffffff');RV=hx('3c0410 640a18 921624 be2830 de4640 f0705c faa084 ffd0b8');BV=hx('0c0c3a 181c5e 2a3286 4150ac 6072ca 8898de b4c0ee dee4fa')
r=np.random.default_rng(5)
# sac centres: two bunches at the tips of a forked twig
def bunch(c,n,R,rs):
    P=[]
    for i in range(n):
        y=1-2*(i+.5)/n;a=i*2.39996+.4;q=np.array([math.cos(a)*math.sqrt(1-y*y),y,math.sin(a)*math.sqrt(1-y*y)]);P.append((np.array(c)+q*R*(.94+.12*r.random()),rs*(.90+.2*r.random())))
    return P
SP=bunch((-.17,-.12,.02),15,.150,.098)+bunch((.19,-.27,-.04),13,.140,.094)+bunch((.20,.12,-.10),9,.105,.082)
TW=[((.02,.95,0),(.01,.50,0),.060),((.01,.50,0),(-.03,.26,0),.052),((-.03,.26,0),(-.15,.02,.0),.044),((-.03,.26,0),(.10,-.02,-.03),.040),((.10,-.02,-.03),(.18,-.16,-.04),.038),((.0,.30,-.02),(.16,.18,-.09),.036)]
N=60 if T else 130
def field(k):
    x=np.linspace(-.50,.50,N);y=np.linspace(-.62,.90,int(N*1.52));z=np.linspace(-.42,.36,int(N*.78));X=np.stack(np.meshgrid(x,y,z,indexing='ij'),-1).astype(np.float32);d=np.full(X.shape[:3],9.,np.float32);kk=.018
    def sm(a,b,q):h=np.clip(.5+.5*(b-a)/q,0,1);return b*(1-h)+a*h-q*h*(1-h)
    for c,R in SP:d=sm(d,np.sqrt(((X-np.float32(c))**2).sum(-1))-R*(.90+.13*k),kk)
    ds=d.copy();dt=np.full_like(d,9.)
    for a,b,R in TW:a,b=np.float32(a),np.float32(b);h=np.clip(((X-a)@(b-a))/((b-a)@(b-a)),0,1)[...,None];dt=np.minimum(dt,np.sqrt(((X-a-(b-a)*h)**2).sum(-1))-R)
    d=sm(d,dt,.03);v,f,_,_=measure.marching_cubes(d,0.,spacing=(x[1]-x[0],y[1]-y[0],z[1]-z[0]));v+=np.array([x[0],y[0],z[0]]);return trimesh.Trimesh(v,f[:,::-1],process=False)
def worley(P,f,seed):
    q=P*f;i=np.floor(q).astype(int);R=np.random.default_rng(seed).random((16,16,16,3));D1=np.full(P.shape[:-1],9.);D2=D1.copy()
    for a in(-1,0,1):
        for b in(-1,0,1):
            for c in(-1,0,1):
                j=i+[a,b,c];p=j+R[j[...,0]%16,j[...,1]%16,j[...,2]%16];e=np.sqrt(((q-p)**2).sum(-1));n=np.minimum(D1,e);D2=np.where(e<D1,D1,np.minimum(D2,e));D1=n
    return D2-D1
def clus(k,cam):
    m=field(k)
    if m.volume<0:m.invert()
    v=np.asarray(m.vertices);d=render([(m,v,SAC,'x','sac')],cam,aon=6 if T else 20,aol=.16,edge=.012,line=(30,4,20));X=d['X'];M_=d['m'];ac=d['ac'];N_=d['N'];im=d['im'].copy();b=np.tile(B8,(66,38))[:520,:300]
    st=np.stack([X[...,0]*(1-.13*(k-.5)),X[...,1],X[...,2]],-1);tw=np.full(M_.shape,9.)
    for a,c,R in TW:a,c=np.array(a),np.array(c);h=np.clip(((X-a)@(c-a))/((c-a)@(c-a)),0,1)[...,None];tw=np.minimum(tw,np.sqrt(((X-a-(c-a)*h)**2).sum(-1))/R)
    near=np.min([np.sqrt(((X-c)**2).sum(-1))/R for c,R in SP],0);tube=M_&(tw<1.16)&(near>1.10)
    lit=.10+.52*np.clip(N_@LK,0,1)*(.3+.7*ac)+.30*ac;pq=lambda kk,p,v_:im.__setitem__(kk,p[np.clip(np.floor(np.clip(v_,0,.999)*len(p)+b*.8),0,len(p)-1).astype(int)][kk])
    pq(M_,SAC,lit+.10*(1-N_[...,2])+.03+.30*np.clip(N_@HH,0,1)**40);pq(tube,TUB,lit+.05*np.sin(X[...,1]*150)+.25*np.clip(N_@HH,0,1)**30)
    w=worley(st,13.,3);cp=M_&~tube&(w<.165);u=1-w/.165;g3=np.argmin([np.sqrt(((X-np.array(c))**2).sum(-1))/R for c,R in(((-.17,-.12,.02),.25),((.19,-.27,-.04),.24),((.20,.12,-.10),.19))],0);side=np.clip(.5+(X[...,0]-np.array([-.17,.19,.20])[g3])*2.6+.25*vn(X,6.,2),0,1);red=side+.20*b>.5;vv=lit*.55+.42*np.sqrt(np.clip(u,0,1));sh=M_&~tube&(np.roll(np.roll(cp,2,0),1,1))&~cp;im[sh]=(im[sh]*.62).astype(np.uint8);pq(cp&red,RV,vv);pq(cp&~red,BV,vv);e=cp&(w>.135);im[e]=(im[e]*.6).astype(np.uint8)
    im[d['e']]=(30,4,20);return dict(im=np.where(M_[...,None],im,0).astype(np.uint8),m=M_,cp=cp,w=w.astype(np.float32),red=red)
CC=camera(-10,6,330,(.0,-.02,0))
# ---- the flat cut (canvas pixels 300x520)
SC=[(150,176,48),(62,214,45),(238,212,46),(104,300,50),(202,308,51),(34,318,40),(150,402,47),(246,402,44),(58,408,42),(282,308,34),(-2,240,28),(300,150,30),(6,150,38),(-6,400,26),(104,492,40),(202,494,40)]
Y,X=np.mgrid[0:520,0:300].astype(float)
DU=[((150,-10),(150,150),20),((150,150),(150,235),15),((150,205),(74,216),13),((150,205),(228,214),13),((150,235),(110,290),13),((150,235),(196,298),13),((110,300),(150,392),10),((104,300),(44,318),9),((202,308),(250,395),10),((104,300),(62,400),9)]
SB=[(150,245,96),(-28,112,88),(330,112,88),(-22,360,84),(322,360,84),(150,462,82)]
DB=[((150,-20),(150,170),30)]
QF,QA=.84,.05
def sec(k,SC=SC,DU=DU,nz=1.):
    d=np.full(X.shape,99.)
    for x,y,R in SC:d=np.minimum(d,np.hypot(X-x,Y-y)-R*(QF+QA*k))
    for a,b,R in DU:a,b=np.array(a,float),np.array(b,float);P=np.stack([X,Y],-1);h=np.clip(((P-a)@(b-a))/((b-a)@(b-a)),0,1);d=np.minimum(d,np.hypot(X-a[0]-(b-a)[0]*h,Y-a[1]-(b-a)[1]*h)-R)
    d=d+.9*vn(np.stack([X/9,Y/9,0*X],-1),1.,3);gy,gx=np.gradient(gaussian_filter(d,1.2));nl=np.hypot(gx,gy)+1e-6;L=(gx*.6+gy*.7)/nl          # wall seen from inside: upper-left rim dark, lower-right lit
    b=np.tile(B8,(66,38))[:520,:300];im=np.zeros((520,300,3),np.uint8);pq=lambda kk,p,v:im.__setitem__(kk,p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+b*.8),0,len(p)-1).astype(int)][kk])
    air=d<0;AIR=hx('14082e 201044 2e1a5c 402a78 563e94 7258ac 927cc4');n=vn(np.stack([X/26,Y/26,0*X],-1),1.,8);pq(air,AIR,.34+.20*n+.30*np.clip(1+d/40,0,1)*(.5+.5*L)+.10*np.clip(-d/40,0,1))
    WL=hx('5a1230 8c2848 ba4a62 dc7680 f4a6a4 fccfc6 fff0ea');wall=(d>=0)&(d<4.2);pq(wall,WL,.62-.30*L+.12*n);im[(d>=-1.1)&(d<0)]=(255,226,214);im[(d>=4.2)&(d<5.3)]=(60,8,30)
    ti=d>=5.3;PL=hx('2a0412 40081c 580e28 741836 922646 b03a58');pq(ti,PL,.40+.16*n+.12*vn(np.stack([X/5,Y/5,0*X],-1),1.,9)+.10*np.clip((d-5)/14,0,1))
    # nuclei lying in the wall
    st=26 if nz==1 else 44;e=(6,3) if nz==1 else (10,5)
    for i,(x0,y0,R) in enumerate(SC):
        for a in np.arange(i*.7,i*.7+6.283-.3,st/(R*.9)):
            f=lambda z:(x0+math.cos(a)*z,y0+math.sin(a)*z);far=min([99]+[math.hypot(f(R*(QF+QA)+2)[0]-x,f(R*(QF+QA)+2)[1]-y)-r_*(QF+QA) for j,(x,y,r_) in enumerate(SC) if j!=i]);P_=np.array(f(R*QF+2));dc=min([99]+[np.linalg.norm(P_-np.array(p)-(np.array(q)-p)*np.clip(((P_-p)@(np.array(q)-p))/((np.array(q)-p)@(np.array(q)-p)),0,1))-r_ for p,q,r_ in [(np.array(p,float),q,r_) for p,q,r_ in DU]])
            if far<3 or dc<7:continue
            x,y=f(R*(QF+QA*k)+2.2);g=math.degrees(a)+90;c=(int(round(x)),int(round(y)));cv2.ellipse(im,c,e,g,0,360,(70,14,60),-1);cv2.ellipse(im,c,(e[0]-1,e[1]-1),g,0,360,(150,56,130),-1)
            if 1<c[1]<518 and 2<c[0]<298:im[c[1]-1,c[0]-1:c[0]+1]=(214,130,196)
    return im,d.astype(np.float32)
if __name__=='__main__':
    n=2 if T else 8;o=dict(cl=[clus(k,CC) for k in np.linspace(0,1,n)]);print('cl',time.time()-t0,flush=True)
    s=[sec(k) for k in np.linspace(0,1,3 if T else 7)];o['sec']=[a for a,_ in s];o['d']=[b for _,b in s];s=[sec(k,SB,DB,2.) for k in np.linspace(0,1,3 if T else 7)];o['big']=[a for a,_ in s];o['bd']=[b for _,b in s];pickle.dump(o,open(ME+'a/sac.pkl','wb'));cv2.imwrite(ME+'t/s.png',cv2.resize(np.concatenate([o['cl'][0]['im'],o['cl'][-1]['im'],o['sec'][-1],o['big'][-1]],1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0));print(time.time()-t0)
