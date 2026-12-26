"""opened stomach, way out and duodenum built on the centre lines of the real meshes; real liver, pancreas, spleen, ampulla behind"""
import sys;sys.path[:0]=['/home/claude/px/vid/sleepybreath','/home/claude/px/mesh']
import organ as O
from organ import *
from skimage.measure import marching_cubes
from scipy.interpolate import CubicSpline
import time;t0=time.time();OUT='/home/claude/px/vid/sleepybreath/a/';TO='/home/claude/px/vid/sleepybreath/t/';q_='q' in sys.argv;AO=4 if q_ else 20
def spl(p,n=60):p=np.array(p,float);u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];return CubicSpline(u,p)(np.linspace(0,u[-1],n))
class Gd:
    def __init__(s,x,y,z,S):s.S=S;s.ax=[np.arange(a,b,S,np.float32) for a,b in(x,y,z)];s.G=np.stack(np.meshgrid(*s.ax,indexing='ij'),-1)
    def tube(s,P,R,m0=.03):
        P=np.array(P,np.float32);R=np.broadcast_to(np.array(R,np.float32),(len(P),));best=np.full(s.G.shape[:3],m0,np.float32)
        for i in range(len(P)-1):
            a,b=P[i],P[i+1];m=max(R[i],R[i+1])+m0;lo,hi=np.minimum(a,b)-m,np.maximum(a,b)+m;ix=tuple(slice(*np.searchsorted(q,[l,h])) for q,l,h in zip(s.ax,lo,hi));g=s.G[ix]
            if g.size==0:continue
            v=b-a;q=np.clip(((g-a)@v)/(v@v+1e-12),0,1);d=np.linalg.norm(g-a-q[...,None]*v,axis=-1)-(R[i]+(R[i+1]-R[i])*q);np.minimum(best[ix],d,out=best[ix])
        return best
    def mesh(s,f):v,F,n,_=marching_cubes(f,0.);return trimesh.Trimesh(v*s.S+np.array([a[0] for a in s.ax]),F[:,::-1],process=False)
smin=lambda a,b,k:(lambda h:b+(a-b)*h-k*h*(1-h))(np.clip(.5+.5*(b-a)/k,0,1))
WAL=hx('340a1c 5a1630 862844 b04258 d0626c e68682 f4a898 fcc8b2 fee2d0 fff4ea ffffff');LIN=hx('2c0a2c 501648 7a2866 a44080 c65e96 de80aa f0a4be fac6d2 fee0e4 fff4f4 ffffff');MUS=hx('16030a 2c0710 480e1a 681822 86242c a23436 ba4a44 cc6658 dc8672 ecaa94 f8d0bc');LVR=hx('16060c 2c0e14 46181c 602428 7a3230 924438 a65a46 b87258 c88c70 d4a288 deb69e');BIL=hx('0c2404 1c440a 306a14 489220 66b830 8ad84c b2ee7a d6fab0 f2ffe2 ffffff');BLK=hx('140a28 261446 3e2468 5a3a8c 7a56ae 9c78ca bc9ee0 d8c4f0 eee4fa ffffff')
Z=.062
def build(thick,S,box,dent=0.):
    g=Gd(*box,S)
    PY=[(.000,.351,Z),(.008,.3495,Z),(.018,.346,Z),(.029,.341,Z)];ST=[(.029,.341,Z),(.040,.335,Z),(.054,.3305,Z),(.076,.336,Z),(.093,.362,Z),(.096,.396,Z),(.090,.424,Z-.003)]
    B=spl(PY+ST[1:],110);u=np.linspace(0,1,110);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(B,axis=0),axis=1))]
    lpk=lambda a,b:a+(b-a)*thick;rp=lpk(.0072,.0021)
    R=np.interp(L,[0,.005,.010,.024,.030,.040,.058,.085,.115,.150,.180],[.0085,lpk(.0085,.0060),rp,rp,rp+.001,.0125,.0165,.0235,.031,.0345,.029]);R=gaussian_filter(R,1.6)
    E=spl([(.012,.56,Z-.002),(.017,.488,Z),(.034,.448,Z),(.066,.414,Z)],40);D=spl([(.004,.350,Z),(-.012,.3545,Z),(-.027,.352,Z),(-.0375,.339,Z),(-.0385,.318,Z),(-.034,.300,Z),(-.020,.2885,Z),(.002,.2835,Z-.001),(.026,.283,Z-.008),(.050,.283,Z-.024),(.074,.288,Z-.036)],100);DL=np.linspace(0,1,100)
    RD=np.interp(DL,[0,.08,.6,1],[.0085,.0098,.0100,.0092])
    if dent:RD=RD*(1-dent*.86*np.exp(-((DL-.60)/.035)**2))
    s1=g.tube(B,R);s2=g.tube(E,.0058);s3=g.tube(D,RD);x,y=g.G[...,0],g.G[...,1]
    inn=smin(smin(s1,s2,.010),s3,.003);fold=.0011*np.sin(x*420+4*np.sin(y*80)+y*200)*np.clip(.6-s1/.004,0,1)*(s1<s3)+.0008*np.abs(np.sin((x+y)*520))*(s3<=s1);i2=inn+fold.astype(np.float32);cut=g.G[...,2]-(Z-.0015)
    w=.0021;mw=.0052
    lin=np.maximum(np.maximum(inn-w,-i2),cut)
    # muscle coat: thin all along, a thick ring round the way out
    q=(L>.006)&(L<.031);mp=g.tube(B[q],np.interp(L[q],[.006,.011,.018,.025,.031],[lpk(.0085,.0090),lpk(.0105,.0185),lpk(.0125,.0222),lpk(.0130,.0190),lpk(.0095,.0100)]))
    out=smin(inn-mw,mp,.004);mus=np.maximum(np.maximum(out,-(inn-w)),cut+.0004);ser=np.maximum(np.maximum(out-.0014,-(out-.0001)),cut+.0006)
    P=[('z_ser',g.mesh(ser),WAL,'wet'),('z_mus',g.mesh(mus),MUS,'tube'),('z_lin',g.mesh(lin),LIN,'wet')];return P,dict(B=B,E=E,D=D,L=L)
CBD=spl([(.004,.405,.040),(-.004,.380,.040),(-.012,.352,.036),(-.017,.333,.046),(-.024,.319,.052),(-.031,.313,.056)],50)
def tubem(P,r,k=12):
    T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);W=[]
    for p,q in zip(P,T):n=np.cross(q,[.1,.05,1]);n/=np.linalg.norm(n);b=np.cross(q,n);th=np.linspace(0,2*np.pi,k,endpoint=False);W.append(p+r*(np.outer(np.cos(th),n)+np.outer(np.sin(th),b)))
    F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+j) for i in range(len(P)-1) for j in range(k)]+[(i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(len(P)-1) for j in range(k)];return trimesh.Trimesh(np.concatenate(W),np.array(F),process=False)
def go(thick,S,box,cen,ext,w=300,h=520,dent=0.):
    P,C=build(thick,S,box,dent);Ls=[('liver','.',LVR,'smooth',lambda v:v+np.array([-.010,.018,-.055])),('pancreas','.','pancreas','lobe',lambda v:v+np.array([0,0,-.012])),('sbowel','jejunum|ileum','gut','tube',lambda v:v+np.array([0,-.012,-.10]))]
    O._C['z_cbd']=[('z_cbd',tubem(CBD,.0033))];Ls.append(('z_cbd','.',BIL,'wet'))
    for n,m,p,st in P:O._C[n]=[(n,m)];Ls.append((n,'.',p,st))
    d=sprite(Ls,w,h,ext=ext,cen=cen,yaw=0,pitch=0,aon=AO,aol=.02,edge=.004);nm=np.array(d['names']+['']);p=nm[d['pid']];pr=lambda q:np.stack(d['pix'](np.asarray(q,float)),1).astype(np.float32)
    im=d['im'].copy();cutf=(d['P'][...,2]>Z-.0032)
    k=(p=='z_mus')&cutf;y_,x_=np.mgrid[0:h,0:w];X=d['P'];cen_=C['B'];from scipy.spatial import cKDTree
    dd,ii=cKDTree(cen_[:,:2]).query(X[...,:2].reshape(-1,2));dd=dd.reshape(h,w);s=np.sin(dd*(2600 if ext>.2 else 4200)+2*np.sin(X[...,0]*500));q=k&(s<-.45);im[q]=(im[q]*.72).astype(np.uint8);q=k&(s>.72);im[q]=np.clip(im[q]*1.15+8,0,255).astype(np.uint8)
    return dict(im=im,m=d['m'],lum=(p=='z_lin')&~cutf,mus=p=='z_mus',B=pr(C['B']),E=pr(C['E']),D=pr(C['D']),L=C['L'],C=pr(CBD))
if __name__=='__main__':
    bx=((-.062,.146),(.262,.56),(.018,.108));o={}
    o['wide']=go(1.,.0015 if q_ else .001,bx,(.041,.378,0),.335);print(time.time()-t0,flush=True)
    o['norm']=go(0.,.0015 if q_ else .001,bx,(.041,.378,0),.335,dent=1.);print(time.time()-t0,flush=True)
    o['pyl']=[go(k,.0012 if q_ else .0006,((-.032,.070),(.262,.412),(.034,.090)),(.020,.340,0),.135) for k in((1.,) if q_ else (0.,.2,.4,.6,.8,1.))];print(time.time()-t0,flush=True)
    if not q_:pickle.dump(o,open(OUT+'sto.pkl','wb'))
    I=[]
    for k in [o['wide'],o['norm']]+o['pyl'][::2]+o['pyl'][-1:]:a=k['im'].copy();a[~k['m']]=(24,16,50);I.append(a)
    cv2.imwrite(TO+'sto.png',np.concatenate(I,1)[...,::-1])
