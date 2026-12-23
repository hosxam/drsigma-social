"""one heart artery cut open along its length, real 3D: g 0..1 plaque in the wall (wall bulges OUT, channel stays), then the cap tears, then a clot fills the channel"""
import sys;sys.path[:0]=['/home/claude/px/mesh']
from organ import *
import organ as O,time
from skimage.measure import marching_cubes
from scipy.spatial import cKDTree
OUT='/home/claude/px/vid/silentpipe/';T0=time.time();T='test' in sys.argv
R0=.60;MED=.20;ADV=.17
sm=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
axis=lambda y:.10*np.sin(y*.9)                       # gentle bend of the vessel
def fld(P,g):
    """L: distance outside the channel; e: thickness of the inner layer there"""
    x=P[...,0]-axis(P[...,1]);y=P[...,1];z=P[...,2];r=np.hypot(x,z)+1e-6;cs=x/r;b=np.exp(-(np.abs(y)/.98)**2.6)
    ang=sm(cs,-.15,.85);nar=.10*g*g*b*ang                                                     # the channel is hardly narrowed
    L=r-(R0-nar);e=.055+1.02*g*b*ang;return L,e,b*ang
def solid(P,g,tear=0.):
    L,e,w=fld(P,g);med=MED*(1-.35*g*w);F=np.maximum(L-e-med-ADV,-L)
    if tear>0:F=np.maximum(F,-crater(P,tear,L))
    return np.maximum(F,P[...,2])
def crater(P,k,L):
    """gap in the cap with a hollow under it; negative inside"""
    y=P[...,1]-.10-.06*np.sin(P[...,2]*7);n=.03*vn(P,9.,3);gap=np.maximum(np.abs(y+.25*(L-.05))-(.03+.13*k)+n,L-.24);h=np.sqrt(((P[...,1]-.02)/(.10+.34*k))**2+((L-.23)/(.05+.17*k))**2+(P[...,2]/(.3+.5*k))**2)-1
    return np.where(P[...,0]-axis(P[...,1])>0,np.maximum(np.minimum(gap,h*.2+n),-(L+.03)),9.)
def mesh(F,lo,hi,st):
    ax=[np.arange(a,b+st,st) for a,b in zip(lo,hi)];X=np.stack(np.meshgrid(*ax,indexing='ij'),-1);v,f,_,_=marching_cubes(F(X),0,spacing=(st,)*3);return trimesh.Trimesh(v+np.array(lo),f[:,::-1],process=False)
INP=hx('16020a 300812 520e1e 761a28 9a2a34 bc4442 d8645a ec8c78 f8b69e fedcc8 ffffff');CLP=hx('16020a 2c040e 480816 660c1c 861420 a41e28 c03034 d85048 ea7c68 f6b09a ffe4d4')
CAM=dict(w=460,h=620,ext=5.3,cen=(.22,.0,-.3),yaw=-10,pitch=0,roll=38)
_r=np.random.default_rng(5);_gx,_gy=np.meshgrid(np.arange(.3,2.4,.135),np.arange(-1.7,1.8,.135));SEED=np.stack([_gx.ravel(),_gy.ravel()],1);SEED=SEED+_r.uniform(-.05,.05,SEED.shape);TR=cKDTree(SEED)
CR=[(_r.uniform(.75,1.35),_r.uniform(-.75,.75),_r.uniform(-1.2,1.2),_r.uniform(.07,.17)) for _ in range(26)]
def pal(p,v,bb):p=hx(p) if isinstance(p,str) else p;return p[np.clip((np.clip(v,0,.99)*len(p)+bb*.85).astype(int),0,len(p)-1)]
def render(g,tear=0.,clot=None):
    st=.055 if T else .028;lo,hi=(-1.35,-3.6,-1.95),(2.3,3.6,.03);O._C['wl']=[('wl',mesh(lambda X:solid(X,g,tear),lo,hi,st))];lay=[('wl','.',INP,'wet')]
    if clot is not None:O._C['cl']=[('cl',clot)];lay.append(('cl','.',CLP,'wet'))
    d=sprite(lay,aon=6 if T else 14,aol=.55,edge=.014,**CAM);P=d['P'].astype(float);im=d['im'].astype(float);nm=np.array(d['names']+[''])[d['pid']];h,w=nm.shape;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];q,e,wt=fld(P,g);wl=nm=='wl'
    face=wl&(P[...,2]>-.014);n3=vn(P,7.,4);n5=vn(P,24.,6);y=P[...,1];u=y*1.;med=MED*(1-.35*g*wt);cu=crater(P,tear,q) if tear>0 else np.full(q.shape,9.)
    # inner layer: pale loose tissue, or the soft lump
    A=face&(q>=0)&(q<e);im[A]=pal('8a4a74 b87898 dca6b8 f2ccd0 ffece6',.62+.14*np.sin(q*70+2*n3)+.10*n5,bb)[A]
    core=(q>.115+.02*n3)&(q<e-.05)&(e>.22)&face
    if core.any():
        u2=P[core][:,:2]+.018*np.stack([n3[core],n5[core]],1);dd,ii=TR.query(u2,k=2);br=dd[:,1]-dd[:,0];of=u2-SEED[ii[:,0]];ln=-.8*of[:,0]+.6*of[:,1];deep=np.clip((q[core]-.115)/(e[core]-.16+1e-6),0,1)
        v=.62+1.5*ln-.34*np.clip(1-br/.03,0,1)+.07*np.sin(ii[:,0]*5.1)+.05*n5[core];c=pal('5a3a2a 8e6438 c0924a e2be6c f4de9c fcf2ca fffdf0',v,bb[core]).astype(float)
        bu=vn(np.concatenate([u2,u2[:,:1]*0],1)*1.,34.,9)                             # fat bubbles inside each swollen cell
        c[(bu>.75)&(br>.03)]=(255,252,232);c[br<.012]=(112,72,46);nu=np.hypot(of[:,0]-.022,of[:,1]+.020)<.020;c[nu]=(112,60,120);im[core]=c
        for cx,cy,a,L in CR:                                                           # cholesterol needles in the middle
            dx,dy=P[...,0]-cx,P[...,1]-cy;s=dx*np.cos(a)+dy*np.sin(a);t=-dx*np.sin(a)+dy*np.cos(a);k=core&(np.abs(s)<L)&(np.abs(t)<.016*(1-(s/L)**2)+.002);im[k]=(255,255,250);k2=core&(np.abs(s)<L)&(np.abs(t+.020)<.008);im[k2]=(120,82,60)
    cap=face&(q>=.028)&(q<=.115+.02*n3)&(e>.22);im[cap]=pal('9a4668 c87890 eaa8ae fcd2c8 fff0e8',.60+.24*np.sin(q*210+1.5*n3)+.08*n5,bb)[cap]
    a=face&(q>=0)&(q<.028);im[a]=pal('c25a72 ee9aa0 ffd2c4 fff2ea',.55+.35*np.sin(y*44),bb)[a]
    # elastic line, muscle, outer coat with vessels of its own
    M=face&(q>=e)&(q<e+med);fr=(q-e)/med;im[M]=pal('260a34 42185a 642a84 8a44a6 ae66be d08cd2 ecbce4',.46+.26*np.sin(fr*24+1.4*n3+.6*np.sin(y*9))+.09*n5,bb)[M];nu=M&(np.sin(y*21+np.floor(fr*3.8)*2.1)>.86)&(np.abs((fr*3.8)%1-.5)<.24);im[nu]=(46,18,84)
    el=face&(np.abs(q-e-.012*np.sin(y*46))<.017);im[el]=(255,226,150)
    D=face&(q>=e+med);im[D]=pal('06282e 0c4448 166468 2c8a88 58b0a6 98d6c6 dcf6ea',.48+.24*np.sin((q-e-med)*88+2.4*n3+y*3.)+.10*n5,bb)[D]
    for k in(face&(np.abs(q-e-med)<.011),face&(np.abs(q-.028)<.007)):im[k]=(34,8,30)
    ins=wl&~face&(q<.02);s=ins&(np.abs(np.sin(np.arctan2(P[...,2],P[...,0]-axis(y))*11+n3))<.10);im[s]*=.88
    # the torn edge and the open core
    if tear>0:
        k=wl&~face&(cu<.03)&(q>.004);lum=(im@np.array([.3,.59,.11]))/235.;v=np.clip(lum*1.5+.12*n5+.18,0,.99);soft=k&(q>.10);im[soft]=pal('6a3418 a86a2c dca650 f6d88a fff4c8',v,bb)[soft];ed=k&(q<=.10);im[ed]=pal('8a1c2c c84048 f08078 ffc8b4',v,bb)[ed];b=face&(np.abs(cu)<.022)&(q<.32);im[b]=(196,32,44)
    k=nm=='cl'
    if k.any():
        lu=im[k]@np.array([.3,.59,.11])/255.;im[k]=pal(CLP,np.clip(lu*1.7-.02+.08*vn(P,14.,8)[k],0,.99),bb[k]);s=k&(np.abs(vn(P,8.5,31)+.35*n5)<.05);im[s]=im[s]*.62+np.array([250,200,170])*.34;s=k&(vn(P,16.,12)>.95);im[s]=np.clip(im[s]*1.35+[30,10,8],0,255)
    return dict(im=np.clip(im,0,255).astype(np.uint8),m=d['m'],lum=(wl&~face&(q<.03))|(wl&(q<0)),clot=k,pix=d['pix'])
def clot(g):
    c=np.array([.34-.36*g+axis(.1),.10,-.26+.08*g])
    def F(X):
        q=X-c;r=.085*vn(X,4.6,21)+.05*vn(X,11.,5);s=np.array([.14+.80*g,.20+.86*g,.20+.46*g]);b=(np.sqrt((q[...,0]/s[0])**2+(q[...,1]/s[1])**2+(q[...,2]/s[2])**2)-1)*s.min()+r*(.35+.65*g);L,_,_=fld(X,1.);return np.maximum(np.maximum(b,L+.0),X[...,2]-.10)
    return mesh(F,(-1.1,-1.6,-1.),(1.1,1.8,.2),.05 if T else .026)
if __name__=='__main__':
    D={};S=(0,.5,1.) if T else np.linspace(0,1,13)
    lg=lambda s:print(s,round(time.time()-T0,1),flush=True)
    D['g']=[];[(D['g'].append(render(g)),lg(g)) for g in S]
    D['tear']=[];[(D['tear'].append(render(1.,k)),lg(('t',k))) for k in((1.,) if T else (.25,.6,1.))]
    D['clot']=[];[(D['clot'].append(render(1.,1.,clot(g))),lg(('c',g))) for g in((.5,1.) if T else np.linspace(.12,1,9))]
    o=D['g'][0];ys=np.linspace(-3.4,3.4,160);D['ax']=np.stack([np.ravel(a) for a in o['pix'](np.stack([axis(ys),ys,0*ys-.2],1))],1);D['px']=620/5.3;D['pts']={n:tuple(float(np.ravel(a)[0]) for a in o['pix'](np.array([q],float))) for n,q in dict(cap=(.60,.1,0),core=(1.1,.0,0),out=(1.85,.0,0),mid=(0,.1,0),top=(-.55,.1,0)).items()}
    A=[x for k in('g','tear','clot') for x in D[k]]
    for x in A:x.pop('pix')
    if not T:pickle.dump(D,open(OUT+'a/art.pkl','wb'),4)
    B=[np.where(x['m'][...,None],x['im'],np.uint8([26,20,50])) for x in(A if T else [A[i] for i in(0,6,12,13,15,18,24)])];cv2.imwrite(OUT+'t/art.png',np.concatenate(B,1)[...,::-1]);print(D['pts'])
