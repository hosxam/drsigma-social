"""real knee (right side) with the two crossing ropes as twisted fibre bundles, cushions, cut face; ray traced"""
import sys;sys.path[:0]=['/home/claude/px/vid/snappedrope','/home/claude/px/mesh']
import organ as O
from organ import *
from rt import *
HERE='/home/claude/px/vid/snappedrope/';A_=HERE+'a/';T_=HERE+'t/'
MIR=np.array([-1.,1,1])
RAWK={n[5:-2] if n.endswith('_L') else n[5:]:trimesh.Trimesh(np.asarray(m.vertices)*MIR,np.asarray(m.faces)[:,::-1],process=False) for n,m in O._load('knee')}
_f=[m for n,m in RAWK.items() if not re.search('patella$|tibia|fibula|articular|menisc',n)]
RAWK['femur']=trimesh.Trimesh(np.concatenate([m.vertices for m in _f]).round(6),np.concatenate([np.asarray(m.faces)+o for m,o in zip(_f,np.cumsum([0]+[len(m.vertices) for m in _f[:-1]]))]),process=True)
_p=RAWK['patella'];_p.vertices=np.asarray(_p.vertices)+[0,0,-.005]
_c=[m for n,m in RAWK.items() if re.search('articular|condyle|patellar_surface|fossa',n) and 'fossa' not in n];RAWK['articular_cartilage_of_knee']=trimesh.Trimesh(np.concatenate([m.vertices for m in _c]).round(6),np.concatenate([np.asarray(m.faces)+o for m,o in zip(_c,np.cumsum([0]+[len(m.vertices) for m in _c[:-1]]))]),process=True)
TIB=['tibia','fibula'];CUT=-.1375;CT_=-.1480
P2_=dict(bone=hx('3a2418 6a4830 98704a c09a6c dabb8c ecd6ae f6e8cc fcf4e2 fffcf4 ffffff ffffff'),marrow=hx('8a4430 a86848 c08c60 d2a878 e0c08e ead2a4 f2e0ba f8ecd2 fdf6e6 ffffff ffffff'),
 cart=hx('0c3a52 185a78 2a7e9e 48a2be 74c0d6 a0d8e6 c6eaf2 e2f6fa f6fdff ffffff ffffff'),men=hx('123a4c 1c5a68 2c8088 48a4a2 74c4b8 a0dccc c8eee0 e4f8f0 f8fffc ffffff ffffff'),
 acl=hx('4a1c04 7e3a08 b4600e dc8a1a f6b030 ffce56 ffe384 fff2b4 fffbe0 ffffff ffffff'),pcl=hx('240c3a 42185e 642c86 8646ac a468ca be8ee0 d6b4f0 eAd6fa f8f0ff ffffff ffffff'),
 new=hx('083a26 0e5e3a 189052 30bc6c 60dc8e 94f0b0 c0fad0 e2ffea ffffff ffffff ffffff'),ves=hx('4a0410 7a0a18 aa1420 d8242c f84a40 ff7a62 ffb090 ffd8c4 ffffff ffffff ffffff'))
J0=np.array([-.146,-.402,-.026])          # hinge axis through the condyles
AF=np.array([-.1455,-.4020,-.0375]);AT=np.array([-.1420,-.4330,-.0125]);AS=np.array([-.1462,-.4312,-.0118])
PF=np.array([-.1345,-.4050,-.0270]);PT=np.array([-.1485,-.4370,-.0490])
def rotx(a):a=np.radians(a);return np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]])
def roty(a):a=np.radians(a);return np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]])
def cap(m,x,st=.00035):
    """closed cut face at plane x, as a fine grid"""
    g=trimesh.intersections.mesh_plane(m,[1,0,0],[x,0,0])
    if len(g)==0:return None
    y0,y1=max(g[...,1].min(),-.60),min(g[...,1].max(),-.24);z0,z1=g[...,2].min(),g[...,2].max();w=int((z1-z0)/st)+3;h=int((y1-y0)/st)+3;k=np.zeros((h,w),np.uint8);zz=z0+(np.arange(w)-.5)*st
    for j in range(h):
        y=y0+(j-.5)*st+1e-7;a,b=g[:,0],g[:,1];q=(a[:,1]>y)!=(b[:,1]>y)
        if q.any():a,b=a[q],b[q];zc=a[:,2]+(b[:,2]-a[:,2])*(y-a[:,1])/(b[:,1]-a[:,1]);k[j]=(zc[:,None]<zz[None]).sum(0)%2
    ys,xs=np.nonzero(k);I=np.arange(len(ys))*4;V=np.concatenate([np.stack([np.full(len(ys),x),y0+(ys-1+b)*st,z0+(xs-1+a)*st],1) for a,b in((0,0),(1,0),(1,1),(0,1))]).reshape(4,-1,3).transpose(1,0,2).reshape(-1,3);F=np.concatenate([np.stack([I,I+1,I+2],1),np.stack([I,I+2,I+3],1)]);return trimesh.Trimesh(V,F,process=False)
def half(m,x):
    """keep the far (lateral, x smaller) side"""
    V=np.asarray(m.vertices,float);F=np.asarray(m.faces);d=x-V[:,0];n=(d[F]>0).sum(1);T=[V[F[n==3]]]
    for f in F[(n>0)&(n<3)]:
        P=[]
        for i in range(3):
            a,b=f[i],f[(i+1)%3]
            if d[a]>0:P.append(V[a])
            if (d[a]>0)!=(d[b]>0):P.append(V[a]+(V[b]-V[a])*(d[a]/(d[a]-d[b])))
        T.append(np.array([[P[0],P[i],P[i+1]] for i in range(1,len(P)-1)]))
    T=np.concatenate(T).reshape(-1,3);return trimesh.Trimesh(T,np.arange(len(T)).reshape(-1,3),process=True)
def spline(a,b,c,n=40):
    t=np.linspace(0,1,n)[:,None];return (1-t)**2*a+2*t*(1-t)*c+t*t*b
def rope(a,b,sag=(0,0,0),r=.0052,tw=1.2,n=70,k=7,fr=.36,t0=0.,t1=1.,fray=0.,seed=1,sq=.72,wave=0.):
    """bundle of k+1 fibres along a curve, twisted tw turns; part t0..t1 only; fray spreads the free end(s)"""
    a,b=np.array(a,float),np.array(b,float);c=(a+b)/2+np.array(sag,float);P=spline(a,b,c,n);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);n1=np.cross(T,[1.,0,0]);n1/=np.linalg.norm(n1,axis=1,keepdims=True);n2=np.cross(T,n1);u=np.linspace(0,1,n);R=np.random.default_rng(seed);M=[]
    rr=r*(1+.55*np.abs(2*u-1)**3)
    fb=[(0,0.,1.15)]+[(1.,2*np.pi*i/k,1.) for i in range(k)]
    if fray and k>6:fb=[(0,0.,.62)]+[(.45,2*np.pi*i/6,.60) for i in range(6)]+[(1.,2*np.pi*i/13,.60) for i in range(13)]
    for i,(rad,p0,fs) in enumerate(fb):
        ph=p0+tw*2*np.pi*(u-.5);o=rad*rr*(1-fr*.55)
        le=1. if not fray else R.uniform(.74,1.);hi=t0+(t1-t0)*le if fray and t0==0 else t1;lo=t1-(t1-t0)*le if fray and t1==1 else t0
        q=P+n1*(o*np.cos(ph))[:,None]+n2*(o*sq*np.sin(ph))[:,None]
        if fray:
            ln=.22;e=np.clip((u-(hi-ln))/ln,0,1) if t0==0 else np.clip(((lo+ln)-u)/ln,0,1);d=R.normal(0,.55,3)+rad*(n1[n//2]*np.cos(ph[n//2])+n2[n//2]*np.sin(ph[n//2]));d[0]*=.6;q=q+np.outer(e**1.7,d)*fray*.0026+np.outer(e*np.sin(u*40+i),n1[0])*.0005*fray
        uu=np.linspace(lo,hi,46);q=np.stack([np.interp(uu,u,q[:,j]) for j in range(3)],1);rf=np.interp(uu,u,rr)*fr*fs
        if fray:ee=(uu-lo)/(hi-lo) if t0==0 else (hi-uu)/(hi-lo);rf=rf*(1-.5*ee**5)
        M.append(tube_(q,rf))
    return trimesh.util.concatenate(M)
def tube_(P,r,n=10):
    T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);a=np.cross(T,[1.,.13,0]);a/=np.linalg.norm(a,axis=1,keepdims=True);b=np.cross(T,a);th=np.linspace(0,2*np.pi,n,endpoint=False);V=(P[:,None]+(a[:,None]*np.cos(th)[None,:,None]+b[:,None]*np.sin(th)[None,:,None])*np.asarray(r)[:,None,None]).reshape(-1,3);F=[]
    for j in range(len(P)-1):
        for i in range(n):q,w=j*n+i,j*n+(i+1)%n;F+=[[q,w,q+n],[w,w+n,q+n]]
    V=np.concatenate([V,P[:1],P[-1:]]);L=len(V)
    for i in range(n):F+=[[L-2,(i+1)%n,i],[L-1,(len(P)-1)*n+i,(len(P)-1)*n+(i+1)%n]]
    return trimesh.Trimesh(V,np.array(F),process=False)
_CUTC={}
def cutparts(x=CUT):
    if x in _CUTC:return _CUTC[x]
    o={}
    for n in('femur','articular_cartilage_of_knee','tibia','meniscus','patella'):
        m=RAWK[n];z=CT_ if n in('tibia','meniscus') else x;o[n]=half(m,z)
        if n!='articular_cartilage_of_knee':o['c_'+n]=cap(m,z)
    o['fibula']=RAWK['fibula'];_CUTC[x]=o;return o
def pat(flex):
    """kneecap rides on the front of the thigh bone"""
    m=RAWK['patella'];return m
def scene(flex=0.,yaw=0.,slip=0.,cut=False,ropes=(),patella=False,men=True,drop=(0,0,0),tibf=None,x=CUT):
    """thigh bone turns about the hinge (flex, yaw); shin slides forward by slip metres. ropes=[(mesh,palette name)]"""
    R=roty(yaw)@rotx(-flex);f=lambda v:(np.asarray(v,float)-J0)@R.T+J0+np.array(drop);g=lambda v:np.asarray(v,float)+np.array([0,0,slip])
    src=cutparts(x) if cut else {k:RAWK[k] for k in('femur','articular_cartilage_of_knee','tibia','fibula','meniscus')};L=[]
    def ad(n,m,p,s):O._C['q_'+n]=[('q_'+n,m)];L.append(('q_'+n,'.',P2_[p],s))
    mk=lambda m,h:trimesh.Trimesh(h(m.vertices),m.faces,process=False)
    ad('fem',mk(src['femur'],f),'bone','bone');ad('art',trimesh.Trimesh(f(np.asarray(src['articular_cartilage_of_knee'].vertices)+.0006*np.asarray(src['articular_cartilage_of_knee'].vertex_normals)),src['articular_cartilage_of_knee'].faces,process=False),'cart','cartilage');ad('tib',mk(src['tibia'],g),'bone','bone');ad('fib',mk(src['fibula'],g),'bone','bone')
    if men:ad('men',mk(src['meniscus'],g),'men','cartilage')
    if cut:
        ad('cf',mk(src['c_femur'],f),'marrow','x');ad('ct',mk(src['c_tibia'],g),'marrow','x')
        if men and src['c_meniscus'] is not None:ad('cm',mk(src['c_meniscus'],g),'men','cartilage')
    if patella:
        Rp=rotx(-flex*.55);pc=np.array([-.150,-.440,.012]);hp=lambda v:(np.asarray(v,float)-pc)@Rp.T+pc+np.array([0,0,slip]);ad('pat',mk(src['patella'] if cut else RAWK['patella'],hp),'bone','bone')
        if cut:ad('cp',mk(src['c_patella'],hp),'marrow','x')
    for i,(m,p) in enumerate(ropes):ad('r%d'%i,m,p,'wet')
    return L,f,g
def shoot(L,cen,ext,yaw,pitch,w=300,h=520,aon=14,roll=0,**k):return marrow(sprite(L,w,h,ext=ext,cen=cen,yaw=yaw,pitch=pitch,roll=roll,aon=aon,aol=.02,edge=.0045,**k))
def marrow(d,seed=2):
    """spongy bone inside the cut faces, hard shell at their rim"""
    nm=np.array(d['names']+['']);p=nm[d['pid']];P=d['P'];im=d['im']
    for n in('q_cf','q_ct','q_cp'):
        k=p==n
        if not k.any():continue
        X=np.stack([P[...,1],P[...,2],0*P[...,1]],-1).astype(float);a=vn(X,900,seed);b=vn(X*np.array([.55,1.3,1]),1900,seed+3);e=cv2.distanceTransform(np.pad(k,1).astype(np.uint8),2,5)[1:-1,1:-1];v=.58+.08*vn(X,120,5)-.26*(b>.75)-.06*(a>.5)+.07*(a<-.6);bb=np.tile(B8,(im.shape[0]//8+1,im.shape[1]//8+1))[:im.shape[0],:im.shape[1]]
        q=P2_['marrow'][np.clip(np.floor(np.clip(v,0,.99)*8+bb*.8),0,9).astype(int)];s=P2_['bone'][np.clip(np.floor((.62+.12*b)*9+bb*.8),0,9).astype(int)];w=(3.4+1.1*a);im[k]=np.where((e<w)[...,None],s,q)[k];im[k&(e<=1.)]=(58,26,18)
    return d
def pics(L,f,k=1.4,bg=(14,44,54)):
    o=[]
    for d in L:a=d['im'].copy();a[~d['m']]=bg;o.append(a)
    cv2.imwrite(T_+f,cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=k,fy=k,interpolation=0))

def ropes(f,g,kind='ok',tw=1.2,sag=0.,r=.0047,side=True,pcl=False,k=0.):
    """the front rope in its states; f moves with the thigh, g with the shin"""
    a,b=f(AF),g(AS if side else AT);S=(0,-.9*sag,.5*sag);o=[]
    if kind=='ok':o=[(rope(a,b,S,r=r,tw=tw),'acl')]
    elif kind=='fray':o=[(rope(a,b,S,r=r,tw=tw),'acl')]+[(rope(a,b,(0,.004,.003),r=r*1.45,tw=tw*.8,t0=0.,t1=.50+.05*k,fray=.5+k,seed=5,k=4,fr=.16),'acl'),(rope(a,b,(0,.004,.003),r=r*1.45,tw=tw*.8,t0=.55-.05*k,t1=1.,fray=.5+k,seed=8,k=4,fr=.16),'acl')]
    elif kind=='torn':o=[(rope(a,b,(0,-.004*k,-.001*k),r=r*(1+.12*k),tw=tw,t0=0.,t1=.50-.10*k,fray=1.+.9*k,seed=5),'acl'),(rope(a,b,(0,-.010*k,.002*k),r=r*(1+.12*k),tw=tw,t0=.54+.09*k,t1=1.,fray=1.+.9*k,seed=9),'acl')]
    elif kind=='new':o=[(rope(a,b,S,r=.0050,tw=2.2,t0=1-k,t1=1.,k=5,fr=.42),'new')]
    if pcl:o.append((rope(f(PF),g(PT),r=.0050,seed=3),'pcl'))
    return o
def side(flex,yaw=0,slip=0,cen=(-.146,-.42,-.02),ext=.17,aon=14,w=300,h=520,pcl=False,**k):
    _,f,g=scene(flex,yaw,slip);L,f,g=scene(flex,yaw,slip,cut=True,patella=True,ropes=ropes(f,g,pcl=pcl,**k));d=shoot(L,cen,ext,-90,0,w,h,aon);px=lambda p:tuple(float(x) for x in np.stack(d['pix'](np.array([p])),1)[0]);pp=np.array(d['names']+[''])[d['pid']]
    return dict(im=d['im'],m=d['m'],a=px(f(AF)),b=px(g(AS)),tib=np.isin(pp,['q_tib','q_ct','q_fib']),rp=np.char.startswith(pp.astype(str),'q_r'),men=np.isin(pp,['q_men','q_cm']))
