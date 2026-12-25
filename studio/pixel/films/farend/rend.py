import sys,os,pickle,time
sys.path.insert(0,'/home/claude/px/vid/farend')
from handrig import *          # chdirs to mesh/, gives cast, ao, vn, B8, hx, gaussian_filter, trimesh, cv2, np + the posable hand
from organ import nview,P_
D_='/home/claude/px/vid/farend/';A_=D_+'a/';KS=9.956050195939953
def tocm(p):p=np.asarray(p)-wr;return np.stack([p@lat,p@u,-(p@n)],-1)*KS
def tomh(p):p=np.asarray(p)/KS;return wr+p[...,:1]*lat+p[...,1:2]*u-p[...,2:]*n
def bones():return {k:trimesh.Trimesh(v,f,process=False) for k,(v,f) in pickle.load(open(A_+'wrist.pkl','rb')).items()}
CARP=('scaphoid','lunate','triquetrum','pisiform','trapezium','trapezoid','capitate','hamate')
BON=hx('1e1014 3a2424 5c4038 80604c a48262 c4a47e dcc49c eedcb8 f8ecd2 fffaec ffffff')
SCA=hx('2a0c08 581a0c 8c3410 b85618 d87a28 eea044 f8c26a fcdc98 feeec4 fffae6 ffffff')
Lk=np.array([-.50,.60,.62]);Lk/=np.linalg.norm(Lk);Hh=Lk+np.array([0,0,1]);Hh/=np.linalg.norm(Hh)
def ren(parts,R,c,ppm,w=300,h=520,aon=20,aol=1.2,edge=.12,line=(24,8,16),bump=1.,seed=0):
    """parts [(name,mesh,pal)] ; frame cm"""
    V=[];F=[];M=[];o=0
    for i,(k,m,p) in enumerate(parts):V.append(np.asarray(m.vertices,float));F.append(np.asarray(m.faces)+o);M.append(np.full(len(m.faces),i));o+=len(m.vertices)
    V=np.concatenate(V);F=np.concatenate(F);M=np.concatenate(M);c=np.asarray(c,float);I,t,N,P=cast(trimesh.Trimesh(V,F,process=False),R,c,h/ppm,w,h);H_=t>=0;pid=np.where(H_,M[t],-1);X=P@R+c;ac=ao(I,t,N,P,aol,aon,seed)
    q=(.010*vn(X,9,3)+.006*vn(X,22,7))*bump;gy,gx=np.gradient(gaussian_filter(q,.4));N2=N.copy();N2[...,0]-=gx*ppm;N2[...,1]+=gy*ppm;N2/=np.linalg.norm(N2,axis=-1,keepdims=True)+1e-9
    df=np.clip(N2@Lk,0,1);sp=np.clip(N2@Hh,0,1);rim=np.clip(1-N[...,2],0,1)**2.2*np.clip(N2@np.array([.85,-.1,-.2])+.25,0,1)
    v=np.where(H_,.07+.56*df*(.30+.70*ac)+.13*ac+.20*rim+.12*sp**30+.025*vn(X,3,5)-.05*(vn(X,14,8)>.55),0);bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];im=np.zeros((h,w,3),np.uint8)
    for i,(k,m,p) in enumerate(parts):kk=pid==i;im[kk]=p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+bb*.75),0,len(p)-1).astype(int)][kk]
    z=np.where(H_,P[...,2],-99);e=np.zeros((h,w),bool)
    for s in((0,1),(1,0),(0,-1),(-1,0)):e|=H_&((np.roll(z,s,(0,1))-z>edge)|((np.roll(pid,s,(0,1))!=pid)&(np.roll(z,s,(0,1))>z)))
    im[e]=line;return dict(im=im,m=H_,pid=pid,z=z,N=N,X=X,v=v,e=e,ac=ac,names=[p[0] for p in parts],R=R,c=c,ppm=ppm,w=w,h=h)
def px(d,q):q=(np.asarray(q,float)-d['c'])@d['R'].T;return np.stack([q[...,0]*d['ppm']+d['w']/2,d['h']/2-q[...,1]*d['ppm']],-1)
def save(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'))
def png(ims,f,k=2,bg=(16,40,46)):
    o=[]
    for a in ims:
        if isinstance(a,dict):b=a['im'].copy();b[~a['m']]=bg;a=b
        o.append(a)
    h=max(a.shape[0] for a in o);cv2.imwrite(D_+'t/'+f,cv2.resize(np.concatenate([np.pad(a,((0,h-a.shape[0]),(0,4),(0,0))) for a in o],1)[...,::-1],None,fx=k,fy=k,interpolation=0))
