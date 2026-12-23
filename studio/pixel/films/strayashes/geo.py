"""the waiting room, the isolation room and everybody in them; own renderer that keeps rest coords, so faces are painted exactly"""
from body import *
import body as BD,time,math
from trimesh.ray.ray_pyembree import RayMeshIntersector
A_='/home/claude/px/vid/strayashes/a/';os.makedirs(A_,exist_ok=True)
def flat(m):v=np.asarray(m.vertices)[np.asarray(m.faces)].reshape(-1,3);return trimesh.Trimesh(v,np.arange(len(v)).reshape(-1,3),process=False)
BX=lambda x0,x1,y0,y1,z0,z1:flat(trimesh.creation.box(bounds=[[x0,y0,z0],[x1,y1,z1]]))
def rbox(x0,x1,y0,y1,z0,z1,r,sub=3):
    m=trimesh.creation.box(bounds=[[x0,y0,z0],[x1,y1,z1]])
    for _ in range(sub):m=m.subdivide()
    c=np.array([(x0+x1)/2,(y0+y1)/2,(z0+z1)/2]);h=np.array([x1-x0,y1-y0,z1-z0])/2;v=m.vertices-c;i=np.clip(v,-(h-r),h-r);d=v-i;n=np.linalg.norm(d,axis=1,keepdims=True)+1e-9;return trimesh.Trimesh(c+i+d/n*r,m.faces,process=False)
def cyl(a,b,r,n=16):return trimesh.creation.cylinder(radius=r,segment=[a,b],sections=n)
def ball(c,r):m=trimesh.creation.icosphere(3);return trimesh.Trimesh(m.vertices*np.array(r)+np.array(c),m.faces,process=False)
cat=lambda *m:trimesh.util.concatenate(list(m))
lp=lambda a,b,k:a+(b-a)*k
def grid(f,nu,nv):
    V=[f(i/(nu-1),j/(nv-1)) for i in range(nu) for j in range(nv)];F=[]
    for i in range(nu-1):
        for j in range(nv-1):a=i*nv+j;F+=[[a,a+1,a+nv],[a+1,a+nv+1,a+nv]]
    return trimesh.Trimesh(np.array(V),np.array(F),process=False)
FL=-.915;XW=-1.10;ZB=-1.25;SEAT=-.47
WIN=(-.80,.80,.42,1.90)   # z0 z1 y0 y1
SUN=np.array([.80,-.95,-.10])
def camera(yaw,pitch,ppm,cen):return dict(R=nview(yaw,pitch),c=np.array(cen,float),ppm=ppm)
WD=camera(-20,13,125,(-.32,.52,0));MD=camera(-20,13,196,(-.52,.13,0))
def proj(cam,X,w=300,h=520):q=(np.asarray(X,float)-cam['c'])@cam['R'].T;return np.stack([q[...,0]*cam['ppm']+w/2,h/2-q[...,1]*cam['ppm'],q[...,2]],-1)
def inbeam(X,sun=SUN,soft=0):
    """is a point lit through the window panes"""
    k=(X[...,0]-XW)/sun[0];y=X[...,1]-sun[1]*k;z=X[...,2]-sun[2]*k;z0,z1,y0,y1=WIN
    u=(z-z0)/(z1-z0)*3;v=(y-y0)/(y1-y0)*3;b=.045
    return (k>0)&(u>0)&(u<3)&(v>0)&(v<3)&(np.abs(u-np.round(u))>b)&(np.abs(v-np.round(v))>b)
LK=np.array([-.48,.60,.64]);LK/=np.linalg.norm(LK);HH=LK+np.array([0,0,1]);HH/=np.linalg.norm(HH)
def render(parts,cam,w=300,h=520,aon=18,aol=.25,edge=.02,shadow=None,line=(20,6,16),seed=0,pls=()):
    """parts: [(mesh posed, rest verts or None, palette, style, id)]"""
    V=[];F=[];M=[];A=[];o=0
    for i,(m,rest,pal,st,nm) in enumerate(parts):V.append(np.asarray(m.vertices));A.append(np.asarray(m.vertices) if rest is None else rest);F.append(np.asarray(m.faces)+o);M.append(np.full(len(m.faces),i));o+=len(m.vertices)
    V=np.concatenate(V);A=np.concatenate(A);F=np.concatenate(F);M=np.concatenate(M);ppm=cam['ppm'];Q=(V-cam['c'])@cam['R'].T;m=trimesh.Trimesh(Q,F,process=False);I=RayMeshIntersector(m)
    X,Y=np.meshgrid((np.arange(w)+.5-w/2)/ppm,-(np.arange(h)+.5-h/2)/ppm);O_=np.stack([X.ravel(),Y.ravel(),np.full(X.size,Q[:,2].max()+1)],1);D=np.tile([0,0,-1.],(len(O_),1));tri=I.intersects_first(O_,D);hit=np.flatnonzero(tri>=0);f=F[tri[hit]];a,b,c=Q[f[:,0]],Q[f[:,1]],Q[f[:,2]]
    n=np.cross(b-a,c-a);d=np.einsum('ij,ij->i',a-O_[hit],n)/(-n[:,2]+1e-12*(n[:,2]==0));p=O_[hit]+D[hit]*d[:,None];bc=np.clip(np.nan_to_num(trimesh.triangles.points_to_barycentric(np.stack([a,b,c],1),p),nan=.33),0,1);bc/=bc.sum(1,keepdims=True)
    N=(m.vertex_normals[f]*bc[...,None]).sum(1);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;N[N[:,2]<0]*=-1;R_=(A[f]*bc[...,None]).sum(1);r=np.random.default_rng(seed);ac=np.zeros(len(p))
    for i in range(aon):
        q=r.standard_normal((len(p),3));q/=np.linalg.norm(q,axis=1,keepdims=True);q=q+N;q/=np.linalg.norm(q,axis=1,keepdims=True)+1e-9;t=I.intersects_first(p+N*.004,q);g=t>=0;tt=np.full(len(p),1e9);fq=F[t[g]];pa=Q[fq[:,0]];na=np.cross(Q[fq[:,1]]-pa,Q[fq[:,2]]-pa);den=np.einsum('ij,ij->i',na,q[g]);tt[g]=np.abs(np.einsum('ij,ij->i',pa-p[g],na)/np.where(np.abs(den)<1e-12,1e-12,den));ac+=np.clip(tt/aol,0,1)
    ac/=aon;Xw=p@cam['R']+cam['c'];sh=np.ones(len(p))
    if shadow is not None:q=-np.array(shadow)/np.linalg.norm(shadow)@cam['R'].T;sh=(I.intersects_first(p+N*.006,np.tile(q,(len(p),1)))<0).astype(float)
    PLL=[]
    for q0,r0,sf in pls:
        q=(np.array(q0)-cam['c'])@cam['R'].T-p;dd=np.linalg.norm(q,axis=1);u=q/dd[:,None];nd=np.clip(np.einsum('ij,ij->i',u,N)*(1-sf)+sf,0,1);o1=p+N*.006;tr_=I.intersects_first(o1,u);vis=np.ones(len(p));g=np.flatnonzero(tr_>=0);fq=F[tr_[g]];pa=Q[fq[:,0]];na=np.cross(Q[fq[:,1]]-pa,Q[fq[:,2]]-pa);den=np.einsum('ij,ij->i',na,u[g]);tt=np.einsum('ij,ij->i',pa-o1[g],na)/np.where(np.abs(den)<1e-12,1e-12,den);vis[g]=np.where(tt<dd[g]-.05,.0,1.);PLL.append(nd*vis/(1+(dd/r0)**2))
    Z=lambda a,fill=0.:(lambda o:(o.__setitem__(hit,a),o.reshape((h,w)+a.shape[1:]))[1])(np.full((w*h,)+a.shape[1:],fill,dtype=float))
    pid=Z(M[tri[hit]].astype(float),-1).astype(int);H_=pid>=0;N=Z(N);X=Z(Xw);A=Z(R_);ac=Z(ac);sh=Z(sh);z=Z(p[:,2],-99.)
    ht=np.zeros((h,w));tint=np.zeros((h,w));gl=np.zeros((h,w));n3=vn(A,300,5);n1=vn(A,90,3);n0=vn(A,14,9)
    for i,q in enumerate(parts):
        k=pid==i;s=q[3]
        if not k.any():continue
        if s=='cloth':ht[k]=(.0022*vn(A*np.array([1,.35,1]),34,8)+.0006*n1)[k];tint[k]=(.03*n3)[k]
        elif s=='skin':tint[k]=(.02*n1)[k];gl[k]=.10
        elif s=='wall':tint[k]=(.045*n0+.02*n3)[k]
        elif s=='floor':
            u=np.floor(A[...,0]/.33)+np.floor(A[...,2]/.33);e=np.minimum(np.abs(A[...,0]/.33-np.round(A[...,0]/.33)),np.abs(A[...,2]/.33-np.round(A[...,2]/.33)))<.018;tint[k]=(.07*(u%2)+.03*n1-.12*e)[k];gl[k]=.1
        elif s=='tile':
            q=.19;u=A[...,0]/q;w_=A[...,1]/q+.45;e=np.minimum(np.abs(u-np.round(u)),np.abs(w_-np.round(w_)))<.030;c=np.stack([np.floor(u+.0),np.floor(w_),0*u],-1);tint[k]=(.05*vn(c,1.7,3)+.015*n1-.17*e+.06*((u-np.floor(u)<.10)|(w_-np.floor(w_)>.90))*~e)[k];gl[k]=.10
        elif s=='ftile':
            q=.24;u=(A[...,0]+A[...,2])/q*.7071;w_=(A[...,0]-A[...,2])/q*.7071;e=np.minimum(np.abs(u-np.round(u)),np.abs(w_-np.round(w_)))<.030;tint[k]=(.11*((np.floor(u)+np.floor(w_))%2)+.03*n1-.15*e)[k];gl[k]=.12
        elif s=='wood2':tint[k]=(.05*np.sin(A[...,0]*9+9*n0)+.05*vn(A*np.array([.12,1,1]),150,4)+.10*(vn(np.stack([np.floor(A[...,1]*11.),np.floor(A[...,2]*6.7),0*n0],-1),1.,7)-.1))[k]
        elif s=='wood3':tint[k]=(.07*vn(A*np.array([1,.14,.14]),120,4)+.03*n1)[k]
        elif s=='rug':tint[k]=(.16*(np.abs(np.sin(A[...,2]*18)+.4*np.sin(A[...,0]*40))<.3)+.03*n3)[k]
        elif s=='wood':tint[k]=(.06*np.sin(A[...,0]*160+6*n0+A[...,1]*8))[k]
        elif s=='gloss':gl[k]=.45
        elif s=='hair':ht[k]=(.0016*vn(A*np.array([1.,.16,1.]),260,4))[k];gl[k]=.12
        elif s=='brick':yy=np.floor(A[...,1]/.05);xx=A[...,0]/.11+.5*(yy%2);mo=((np.abs(A[...,1]/.05-np.round(A[...,1]/.05))<.10)|(np.abs(xx-np.round(xx))<.05));tint[k]=(-.16*mo+.09*(vn(np.stack([np.floor(xx+.5),yy,0*xx],-1),1.7,3)))[k]
        elif s=='flatc':tint[k]=.25
    gy,gx=np.gradient(ht);N2=N.copy();N2[...,0]-=gx*ppm;N2[...,1]+=gy*ppm;N2/=np.linalg.norm(N2,axis=-1,keepdims=True)+1e-9
    df=np.clip(N2@LK,0,1);sp=np.clip(N2@HH,0,1);rim=np.clip(1-N[...,2],0,1)**2.2*np.clip(N2@np.array([.85,-.1,-.2])+.25,0,1);nl=np.clip(N2@(-SUN/np.linalg.norm(SUN)@cam['R'].T),0,1)
    v=.07+.42*df*(.3+.7*ac)+.26*ac+.14*rim+gl*sp**40+tint;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];im=np.zeros((h,w,3));su=np.zeros((h,w,3))
    for i,q in enumerate(parts):
        k=pid==i;pl=q[2];im[k]=pl[np.clip(np.floor(np.clip(v,0,.999)*len(pl)+bb*.8),0,len(pl)-1).astype(int)][k];v2=v*.72+.10+.34*nl;su[k]=pl[np.clip(np.floor(np.clip(v2,0,.999)*len(pl)+bb*.8),0,len(pl)-1).astype(int)][k]
    e=np.zeros((h,w),bool);sl=2.2*np.hypot(N[...,0],N[...,1])/np.maximum(N[...,2],.08)/ppm;sl=np.minimum(sl,.16)
    for s_ in((0,1),(1,0),(0,-1),(-1,0)):e|=H_&(np.roll(z,s_,(0,1))-z>edge+sl)
    im[e]=line;su[e]=np.array(line)*1.6
    return dict(im=im.astype(np.uint8),su=su.clip(0,255).astype(np.uint8),m=H_,pid=pid,A=A,X=X,z=z,N=N,sh=sh,ac=ac,e=e,names=[q[4] for q in parts],ppm=ppm,v=v,PL=[Z(a) for a in PLL],pal=[q[2] for q in parts])
def light(d,X=None,sun=SUN,amb=(.52,.55,.78),key=(1.30,1.06,.74),lit=None):
    """combine shade and sun copies"""
    X=d['X'] if X is None else X;k=inbeam(X,sun)&(d['sh']>0) if lit is None else lit;im=d['im']*np.array(amb);im[k]=(d['su']*np.array(key))[k];return np.clip(im,0,255).astype(np.uint8)
# ------------------------------------------------ palettes
Q=dict(wall=hx('0a1e2a 0f2c38 153c48 1d4e5a 27626c 34787e 48908f 66a8a2 8cc0b6 b4d6ca d8ece0'),dado=hx('0a1422 101f32 182c44 203a56 2a4a68 385c7a 4c728e 6a8ca2 8ea8b8 b6c8d0 dce6e8'),
 floor=hx('1a1220 281a2c 3a263a 4e3448 644456 7c5866 946f78 ac8a8c c4a6a2 dcc6bc f0e2d6'),wood=hx('1e0c08 341610 4c2216 66301e 824228 9e5834 b87046 ce8c60 e0a980 f0c8a4 fae4cc'),
 coral=hx('2c060c 4a0c14 6c141e 901f28 b43034 d24a42 e86a54 f48e70 fab494 fcd6be fff0e4'),steel=hx('141a28 222a3c 343e52 4a566c 647086 808c9e 9ea8b6 bac2cc d4dae0 eaeef0 ffffff'),
 cream=hx('4a3a34 6a564a 8a7462 a8927c c4ae96 d8c6ae e8dac4 f2e8d8 faf4ea ffffff ffffff'),white=hx('30344a 4a5068 686e84 888ea0 a6acba c0c6d0 d6dae2 e8ebf0 f4f6f8 ffffff ffffff'),
 shirt=hx('3a1e04 5e3408 864e0e ae6c16 cf8b20 e6a930 f4c44c fbd972 fdea9e fff6cc ffffee'),jean=hx('080c20 0f1632 182246 22305c 2e4074 3c528c 5068a4 6c84b8 90a4cc b8c6de e0e6f0'),shoe=hx('26201e 40383a 5e5656 7e7674 9e9692 bab2ac d2cac4 e4dedA f2eee8 ffffff ffffff'),
 rose=hx('32061e 540e34 7a1a4c a02c62 c0447a d86492 e888aa f4aac2 fac8d8 fde2ea fff4f8'),legg=hx('101a34 1a2a4e 283e6a 3a5686 5070a0 6a8cb6 8aa8c8 aac2d8 c8d8e6 e2ecf2 f8fcff'),
 ivory=hx('4a3830 6c564a 907866 b09a84 cab69e dccab4 eaDCc8 f4eadc faf4ec ffffff ffffff'),terra=hx('24080a 3e1010 5c1c18 7c2c22 9c402e b6583e cc7452 de946e ecb490 f6d2b6 fdeedc'),
 leaf=hx('04160e 082818 0e3e24 185832 267442 3a9054 56aa68 7cc284 a4d6a4 ccead0 f0faf0'),scrub=hx('061c2c 0a3044 10465e 185e78 247892 3692aa 50aabe 76c2d0 a0d8e0 c8eaee ecf8fa'),hairp=hx('0a0506 140a0a 200f0e 2e1814 3e221c 522e26 6a4034 845646 a07260 c09a88 e0c8bc'),
 mint=hx('0c2230 123446 1a4a5c 246270 327c84 469696 62aeaa 88c4be aed8d0 d2eae4 f0faf6'),skinw=hx('3a1214 5e2220 86392c aa553c c87350 de9068 eeac82 f8c69e fddcbc ffeeda ffffff'),
 violet=hx('12061e 240e3c 3c1a60 562a86 7440aa 925ccA ae7ce2 c89ef2 dec0fa f0defe ffffff'))
SKM=P_['skin'];SKG=(P_['skin']*.93+np.array([255,236,214])*.07).astype(np.uint8)
# ------------------------------------------------ meshes
RAW={n:O._C[n][0][1] for n in('h_skinc','h_hair','h_brow','h_trou','h_boot')}
tors=lambda c:~isarm(c)
RAW['h_shirt']=shell(lambda c:(isarm(c)&(c[:,1]>.33))|(tors(c)&(c[:,1]>-.01)&(c[:,1]<.625-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),.016,6)
RAW['g_tun']=shell(lambda c:(isarm(c)&(c[:,1]>.20))|(tors(c)&(c[:,1]>-.10)&(c[:,1]<.625-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),.024,10)
RAW['m_slv']=shell(lambda c:isarm(c)&(c[:,1]>.105)&(c[:,1]<.60),lambda v:.024*(1-ss_(v[:,1],.42,.56))-.012*ss_(v[:,1],.50,.58),10)
RAW['h_scrub']=shell(lambda c:(isarm(c)&(c[:,1]>.33))|(tors(c)&(c[:,1]>.02)&(c[:,1]<.625-.09*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.07))),.017,6)
def _gh():
    m=SKN;c=m.triangles_center;a=np.degrees(np.arctan2(np.abs(c[:,0]),c[:,2]));y=c[:,1];hl=np.interp(a,[0,25,42,52,62,80,110,180],[.840,.838,.832,.80,.73,.70,.69,.685]);k=(y>hl)&(np.abs(c[:,0])<.14)
    off=.012+.016*ss_(m.vertices[:,1],.86,.76);q=trimesh.Trimesh(m.vertices+m.vertex_normals*off[:,None],m.faces[k],process=False);q.remove_unreferenced_vertices();trimesh.smoothing.filter_laplacian(q,lamb=.5,iterations=10)
    pt=[]
    for s in(-1,1):pt+=[ball((s*.100,.835,-.035),(.030,.032,.032)),ball((s*.128,.800,-.045),(.036,.050,.038)),ball((s*.134,.752,-.045),(.028,.045,.030))]
    return cat(q,*pt)
RAW['g_hair']=_gh();RAW['g_tie']=cat(*[ball((s*.104,.836,-.030),(.013,.022,.022)) for s in(-1,1)])
def pose(n,P,pal,st,name=None):
    m=RAW[n];v=np.asarray(m.vertices,float);return (trimesh.Trimesh(poser(P)(v,'g_hair' if n=='g_tie' else n),m.faces,process=False),v,pal,st,name or n)
def man(P,shirt='shirt',tr='jean',skin=None,hair='hairp'):return [pose('h_skinc',P,SKM if skin is None else skin,'skin','skin'),pose('h_hair',P,Q[hair],'hair','hair'),pose('h_brow',P,Q[hair],'x','brow'),pose('h_trou',P,Q[tr],'cloth'),pose('h_boot',P,Q['shoe'],'x'),pose('h_shirt',P,Q[shirt],'cloth')]
def nurse(P):return [pose('h_skinc',P,SKM,'skin','skin'),pose('h_brow',P,Q['hairp'],'x','brow'),pose('h_trou',P,Q['scrub'],'cloth'),pose('h_boot',P,Q['shoe'],'x'),pose('h_scrub',P,Q['scrub'],'cloth')]
def girl(P):
    P=dict(dict(sc=.62,hs=1.42,sx=.80),**P);return [pose('h_skinc',P,SKG,'skin','skin'),pose('g_hair',P,Q['hairp'],'hair','hair'),pose('g_tie',P,Q['coral'],'x','tie'),pose('h_brow',P,Q['hairp'],'x','brow'),pose('h_trou',P,Q['legg'],'cloth'),pose('h_boot',P,Q['white'],'x'),pose('g_tun',P,Q['rose'],'cloth')]
# mother : female head + hijab, long loose dress
exec(open('/home/claude/px/vid/anaphylaxis/geo.py').read().split('def hijab(v,n):')[1].join(['def hijab(v,n):','']).split('def drape')[0])
def tuck(v):return v
def _f():
    m=[x for _,x in load('hra/skinf.glb')][0];c=m.triangles_center;f=np.sqrt(((c[:,0]+.004)/.066)**2+((c[:,1]-.752)/.090)**2);k=(f<1.12)&(c[:,2]>-.06)&(c[:,1]>.62);a=trimesh.Trimesh(m.vertices,m.faces[k],process=False);a.remove_unreferenced_vertices()
    h=[x for _,x in load('hra/hijab.glb')][0];v=hijab(np.asarray(h.vertices,float),'hijab');w=ss_(v[:,1],.675,.635);v[:,0]*=1-.06*w;v[:,2]=-.05+(v[:,2]+.05)*(1-.06*w);h=trimesh.Trimesh(v,h.faces,process=False);trimesh.smoothing.filter_laplacian(h,lamb=.5,iterations=4);return a,h
RAW['f_skin'],RAW['f_hijab']=_f()
def robe(P,ph=None,amp=0.):
    """dress as a loft; ph = walk phase"""
    ys=np.linspace(.605,-.86,80);th=np.linspace(0,2*np.pi,90,endpoint=False);R_=[]
    for y in ys:
        rx=np.interp(y,[-.86,-.4,0,.2,.35,.5,.56,.605],[.285,.245,.205,.182,.178,.172,.145,.075]);rz=np.interp(y,[-.86,-.4,0,.2,.4,.5,.56,.605],[.235,.195,.150,.125,.135,.120,.095,.065]);lo=ss_(np.array(y),.10,-.7);fold=(.016*np.sin(th*9+y*3)+.010*np.sin(th*17-y*5))*lo
        x=(rx+fold)*np.sin(th);z=(rz+fold)*np.cos(th)-.015
        if ph is not None:
            s=np.sin(ph*2*np.pi);z=z+lo*amp*(.13*s*np.tanh(x*14)*np.where(np.cos(th)*s*np.sign(x)>0,1,.35)-.03)
        R_.append(np.stack([x,np.full_like(x,y),z],1))
    m=loft(R_);v=np.asarray(m.vertices);R0=rot(*P.get('rroot',(0,0,0)));return (trimesh.Trimesh(P.get('sc',1.)*(v@R0.T)+np.array(P.get('root',(0,0,0)),float),m.faces,process=False),v,Q['terra'],'cloth','robe')
def skirt(P,q,amp=1.):
    ys=np.linspace(.16,-.36,34);th=np.linspace(0,2*np.pi,70,endpoint=False);R_=[]
    for y in ys:
        k=ss_(np.array(y),.16,-.36);rx=lp(.185,.300,k);rz=lp(.150,.245,k);f=.016*np.sin(th*8)*k;R_.append(np.stack([(rx+f)*np.sin(th)+.03*amp*math.sin(6.28*q)*k,np.full(70,y),(rz+f)*np.cos(th)-.012],1))
    m=loft(R_);v=np.asarray(m.vertices);P=dict(dict(sc=.62,sx=.8),**P);return (trimesh.Trimesh(P['sc']*((v*np.array([P['sx']*1.12,1,1]))@rot(*P.get('rroot',(0,0,0))).T)+np.array(P.get('root',(0,0,0)),float),m.faces,process=False),v,Q['rose'],'cloth','skirt')
def armcut(n,P,pal,st,sel):
    m=RAW[n];c=m.triangles_center;q=trimesh.Trimesh(m.vertices,m.faces[sel(c)],process=False);q.remove_unreferenced_vertices();v=np.asarray(q.vertices,float);return (trimesh.Trimesh(poser(P)(v,n),q.faces,process=False),v,pal,st,n)
def mother(P,ph=None,amp=0.):
    P=dict(dict(sc=.95,sx=.86),**P);return [pose('f_skin',P,SKM,'skin','fskin'),pose('f_hijab',P,Q['ivory'],'cloth','hijab'),armcut('h_skinc',P,SKM,'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,Q['terra'],'cloth',lambda c:c[:,1]>-9),robe(P,ph,amp)]
# ------------------------------------------------ painting faces from rest coordinates
def maskit(d,pal,who='skin',strap=(214,226,232)):
    nm=np.array(d['names']+['']);A=d['A'];x,y,z=A[...,0],A[...,1],A[...,2];sk=nm[d['pid']]==who;top=(.782,.7355) if who!='fskin' else (.742,.700);k=sk&(z>.0)&(y<top[0]-2.2*x*x*4)&(y>top[1]-.052)&(np.abs(x)<.066);l=sk&(z<=.0)&(np.abs(y-top[1]-.022)<.006);e=k&~(np.roll(k,1,0)&np.roll(k,-1,0)&np.roll(k,1,1)&np.roll(k,-1,1))
    for key,g in(('im',.75),('su',1.)):
        im=d[key];v=np.clip(.35+.5*d['N']@LK,0,.99);im[k]=pal[(v*len(pal)*g).astype(int)][k];im[l]=strap;im[e]=(40,50,70)
    return d
def faceit(d,open_=1.,mouth=0.,red=0.,gaze=0.,who='skin'):
    nm=np.array(d['names']+['']);px=1/d['ppm'];A=d['A']
    for key in('im','su'):
        im=d[key];sk=nm[d['pid']]==who;x,y,z=A[...,0],A[...,1],A[...,2]
        if who=='fskin':ex,ey,my,mx=.0365,.764,.699,-.006;x=x+.006
        else:ex,ey,my,mx=.0325,.8095,.7355,0
        fr=sk&(z>.02)
        if red>0:k=fr&(np.exp(-(((np.abs(x)-.042)/.020)**2+((y-ey+.040)/.018)**2))>.45);im[k]=np.clip(im[k]*np.array([1.05,.74,.72]),0,255)
        q=max(px*.62,.0030)
        for s in(-1,1):
            e=(x-s*ex)*s;w=fr&(np.abs(e)<.0165)
            if open_<.3:im[w&(np.abs(y-ey)<max(q*.6,.002))]=(46,18,20);continue
            hh=max(.0068,px*.9);op=w&(np.abs(y-ey)<hh);im[op]=(238,150,146) if red>0 else (238,230,222);im[op&(np.abs(x-s*ex-gaze)<max(.0062,px*.7))]=(34,16,16);im[w&(y-ey>=hh*.8)&(y-ey<hh*.8+q)]=(36,14,16)
        k=fr&(np.abs(x-0)<.022)&(np.abs(y-my)<max(px*.55,.0025+.012*mouth));im[k]=(96,26,34) if mouth<.2 else (54,10,18)
    return d
LITE=lambda d:dict(im=d['im'],su=d['su'],m=d['m'],X=d['X'].astype(np.float16),z=d['z'].astype(np.float32),sh=np.ones_like(d['z'],np.uint8))
def crop(d):
    ys,xs=np.nonzero(d['m']);a,b,c,e=max(0,ys.min()-1),ys.max()+2,max(0,xs.min()-1),xs.max()+2;o={k:(v[a:b,c:e] if isinstance(v,np.ndarray) and v.ndim>=2 else v) for k,v in d.items()};o['o']=(c,a);return o
# ------------------------------------------------ poses (body faces +z; room people face +x : rroot y 90)
SITP=dict(rroot=(0,90,0),hipL=(-88,0,-7),hipR=(-88,0,7),knL=(84,0,0),knR=(78,0,0),anL=(0,0,0),anR=(4,0,0),waist=(2,0,0),neck=(4,0,0),shL=(-20,0,-5),shR=(-20,0,5),elL=(-30,0,0),elR=(-30,0,0))
STAND=dict(rroot=(0,90,0),shL=(2,0,-14),shR=(2,0,14),elL=(-12,0,0),elR=(-12,0,0),neck=(4,0,0))
CHX=-.66;HZ=.30
def mix(a,b,k):
    ks=set(a)|set(b);z=lambda i:0. if i[:2]=='tw' else np.zeros(3);return {i:np.array(a.get(i,z(i)),float)*(1-k)+np.array(b.get(i,z(i)),float)*k for i in ks}
def seq(kf,t):
    for (a,p),(b,q) in zip(kf,kf[1:]):
        if t<=b:k=cl_((t-a)/(b-a));return mix(p,q,k*k*(3-2*k))
    return kf[-1][1]
cl_=lambda x:max(0.,min(1.,x))
MSIT=dict(SITP,root=(CHX-.05,SEAT+.085,HZ))
MST=dict(STAND,root=(CHX+.30,0.,HZ))
MDROP=dict(MSIT,root=(CHX+.10,SEAT+.36,HZ),hipL=(-62,0,-6),hipR=(-62,0,6),knL=(80,0,0),knR=(76,0,0),waist=(34,0,0),neck=(-12,0,0),shL=(-46,0,-14),shR=(-40,0,16),elL=(-24,0,0),elR=(-30,0,0),anL=(-18,0,0),anR=(-14,0,0))
MSQ=dict(MSIT,root=(CHX-.05,SEAT+.055,HZ),waist=(20,0,0),neck=(18,0,0),shL=(-34,0,-14),shR=(-34,0,14))
GSIT=dict(SITP,root=(CHX-.03,SEAT+.055,HZ),hipL=(-86,0,-5),hipR=(-86,0,5),knL=(66,0,0),knR=(58,0,0),neck=(6,-14,0),shL=(-16,0,-2),shR=(-16,0,2),elL=(-30,0,0),elR=(-30,0,0))
# ------------------------------------------------ rooms
def chair(z,x=CHX):
    c=[rbox(x-.22,x+.23,SEAT-.05,SEAT,z-.22,z+.22,.022,4)];b=rbox(x-.25,x-.205,SEAT+.10,SEAT+.50,z-.21,z+.21,.02,4);v=b.vertices.copy();v[:,0]-=(v[:,1]-SEAT)*.16;v[:,0]-=.05*(1-((v[:,2]-z)/.22)**2)*.6;b=trimesh.Trimesh(v,b.faces,process=False);c.append(b)
    l=[cyl((x-.19,SEAT-.04,z+s*.19),(x-.22,FL,z+s*.20),.014) for s in(-1,1)]+[cyl((x+.19,SEAT-.04,z+s*.19),(x+.21,FL,z+s*.20),.014) for s in(-1,1)]+[cyl((x-.21,SEAT-.03,z+s*.15),(x-.265,SEAT+.2,z+s*.15),.013) for s in(-1,1)]
    return cat(*c),cat(*l)
DX0,DX1,DY=-.40,.36,1.12
def door(a,x0=DX0,x1=DX1,z=ZB):
    """leaf hinged on the right side, opens outwards (away from us)"""
    p=[BX(x0,x1,FL+.01,FL+.95,z-.05,z-.01),BX(x0,x1,DY-.16,DY,z-.05,z-.01),BX(x0,x0+.20,FL+.95,DY-.16,z-.05,z-.01),BX(x1-.20,x1,FL+.95,DY-.16,z-.05,z-.01)];h=[cyl((x0+.07,FL+.95,z+.03),(x0+.18,FL+.95,z+.03),.014),cyl((x0+.08,FL+.95,z-.01),(x0+.08,FL+.95,z+.03),.012)];g=[BX(x0+.20,x1-.20,FL+.95,DY-.16,z-.035,z-.03)]
    R0=rot(0,a,0);j=np.array([x1,0,z-.03]);f=lambda m:trimesh.Trimesh((m.vertices-j)@R0.T+j,m.faces,process=False);return f(cat(*p)),f(cat(*h)),f(cat(*g))
def waiting(da=0,dr=True):
    z0,z1,y0,y1=WIN;TH=.09;P=[]
    P.append((BX(XW-TH,1.9,FL-.09,FL,ZB-1.2,1.18),None,Q['floor'],'floor','floor'))
    lw=[BX(XW-TH,XW,.02,y0,ZB,1.18),BX(XW-TH,XW,y1,2.12,ZB,1.18),BX(XW-TH,XW,y0,y1,ZB,z0),BX(XW-TH,XW,y0,y1,z1,1.18)];bw=[BX(XW-TH,DX0,.02,2.12,ZB-TH,ZB),BX(DX1,1.9,.02,2.12,ZB-TH,ZB),BX(DX0,DX1,DY,2.12,ZB-TH,ZB)]
    P.append((cat(*lw,*bw),None,Q['wall'],'wall','wall'));P.append((cat(BX(XW-TH,XW,FL,.02,ZB,1.18),BX(XW-TH,DX0,FL,.02,ZB-TH,ZB),BX(DX1,1.9,FL,.02,ZB-TH,ZB)),None,Q['dado'],'wall','dado'))
    P.append((cat(BX(XW,XW+.022,-.01,.045,ZB,1.18),BX(XW,DX0-.05,-.01,.045,ZB,ZB+.022),BX(DX1+.05,1.9,-.01,.045,ZB,ZB+.022),BX(XW,XW+.015,FL,FL+.09,ZB,1.18),BX(XW,DX0-.05,FL,FL+.09,ZB,ZB+.015),BX(DX1+.05,1.9,FL,FL+.09,ZB,ZB+.015)),None,Q['cream'],'x','rail'))
    fr=[BX(XW-TH-.01,XW+.035,y0-.05,y0+.004,z0-.05,z1+.05),BX(XW-TH-.01,XW+.03,y1-.004,y1+.05,z0-.05,z1+.05),BX(XW-TH-.01,XW+.03,y0,y1,z0-.05,z0+.004),BX(XW-TH-.01,XW+.03,y0,y1,z1-.004,z1+.05),BX(XW-.01,XW+.08,y0-.075,y0-.05,z0-.09,z1+.09)]
    for i in(1,2):fr+=[BX(XW-.05,XW-.02,y0,y1,z0+(z1-z0)*i/3-.02,z0+(z1-z0)*i/3+.02),BX(XW-.05,XW-.02,y0+(y1-y0)*i/3-.02,y0+(y1-y0)*i/3+.02,z0,z1)]
    P.append((cat(*fr),None,Q['cream'],'x','win'))
    P.append((cat(BX(DX0-.055,DX0,FL,DY+.055,ZB-TH,ZB+.03),BX(DX1,DX1+.055,FL,DY+.055,ZB-TH,ZB+.03),BX(DX0-.055,DX1+.055,DY,DY+.055,ZB-TH,ZB+.03)),None,Q['cream'],'x','dframe'))
    for z in(HZ,-.29,-.88):s,l=chair(z);P+=[(s,None,Q['coral'],'gloss','chair'),(l,None,Q['steel'],'gloss','legs')]
    P.append((cyl((-.70,.96,ZB),(-.70,.96,ZB+.05),.20,40),None,Q['steel'],'x','clock'));P.append((cyl((-.70,.96,ZB+.05),(-.70,.96,ZB+.053),.172,40),None,Q['white'],'flatc','cface'))
    P.append((BX(.62,1.02,.25,.86,ZB,ZB+.02),None,Q['cream'],'x','poster'))
    r=np.random.default_rng(4);px,pz=.86,-.86;P.append((loft([np.stack([px+q*np.sin(np.linspace(0,2*np.pi,28,endpoint=False)),np.full(28,y),pz+q*np.cos(np.linspace(0,2*np.pi,28,endpoint=False))],1) for q,y in((.11,FL),(.15,FL+.28),(.165,FL+.28),(.165,FL+.33),(.14,FL+.33),(.13,FL+.29),(.001,FL+.29))]),None,Q['coral'],'x','pot'))
    lv=[]
    for i in range(26):
        a=r.uniform(0,6.28);L=r.uniform(.45,.95);b=r.uniform(.12,.55);w_=r.uniform(.035,.06)
        def f(u,v,a=a,L=L,b=b,w_=w_):q=u*L;rr=b*u**1.6;yy=FL+.30+q*(1-.35*u*b);s=(v-.5)*2*w_*np.sin(np.pi*min(1,u*.97+.03))**.8;return (px+rr*np.cos(a)-s*np.sin(a),yy+.25*abs(s),pz+rr*np.sin(a)+s*np.cos(a))
        lv.append(grid(f,14,5))
    P.append((cat(*lv),None,Q['leaf'],'gloss','leaf'))
    tx,tz=.70,.42;P.append((cat(rbox(tx-.28,tx+.28,FL+.34,FL+.38,tz-.24,tz+.24,.018,4),*[cyl((tx+a*.22,FL+.35,tz+b*.18),(tx+a*.24,FL,tz+b*.2),.017) for a in(-1,1) for b in(-1,1)]),None,Q['wood'],'wood','table'))
    P.append((cat(BX(tx-.16,tx-.05,FL+.38,FL+.48,tz-.02,tz+.09)),None,Q['shirt'],'x','b1'));P.append((cat(BX(tx-.04,tx+.07,FL+.38,FL+.48,tz-.06,tz+.05)),None,Q['coral'],'x','b2'));P.append((cat(BX(tx-.11,tx,FL+.48,FL+.58,tz-.03,tz+.08)),None,Q['leaf'],'x','b3'))
    if dr:
        a,b,g=door(da);P+=[(a,None,Q['wood'],'wood','door'),(b,None,Q['steel'],'gloss','handle'),(g,None,Q['jean'],'gloss','glass')]
    return P
def show(ds,f,k=2):
    o=[]
    for im,m in ds:
        a=im.copy();
        if m is not None:a[~m]=(16,20,34)
        o.append(a)
    h=max(a.shape[0] for a in o);cv2.imwrite(f,cv2.resize(np.concatenate([np.pad(a,((0,h-a.shape[0]),(0,3),(0,0))) for a in o],1)[...,::-1],None,fx=k,fy=k,interpolation=0))
WALKM=lambda q:(lambda a:dict(hipL=(-a,0,0),hipR=(a,0,0),knL=(max(0,a)*1.2+5,0,0),knR=(max(0,-a)*1.2+5,0,0),shL=(a*.8,0,-13),shR=(-a*.8,0,13),elL=(-16,0,0),elR=(-16,0,0),neck=(4,0,0)))(24*math.sin(2*math.pi*q))
# ------------------------------------------------ isolation room : corridor on the left, wall with a door, sealed room on the right
def iso(da=0,dr=True):
    P=[(BX(-1.9,1.9,FL-.09,FL,-1.25,1.18),None,Q['mint'],'floor','floor')];wx=-.52
    P.append((cat(BX(-1.9,1.9,.02,2.0,-1.34,-1.25)),None,Q['white'],'wall','wall'));P.append((BX(-1.9,1.9,FL,.02,-1.34,-1.25),None,Q['mint'],'wall','dado'));P.append((cat(BX(-1.9,1.9,-.01,.04,-1.25,-1.23),BX(-1.9,1.9,FL,FL+.09,-1.25,-1.235)),None,Q['steel'],'x','rail'))
    P.append((cat(BX(wx-.05,wx+.05,FL,2.0,-1.25,-.62),BX(wx-.05,wx+.05,1.12,2.0,-.62,.22),BX(wx-.05,wx+.05,FL,2.0,.22,.42)),None,Q['mint'],'wall','part'))
    P.append((cat(BX(wx-.07,wx+.07,FL,1.17,-.67,-.62),BX(wx-.07,wx+.07,FL,1.17,.22,.27),BX(wx-.07,wx+.07,1.12,1.17,-.67,.27)),None,Q['steel'],'gloss','dframe'))
    z0,z1=-.60,.20;f=[BX(wx-.02,wx+.02,FL+.01,FL+.95,z0,z1),BX(wx-.02,wx+.02,.96,1.10,z0,z1),BX(wx-.02,wx+.02,FL+.95,.96,z0,z0+.17),BX(wx-.02,wx+.02,FL+.95,.96,z1-.17,z1)];g=[BX(wx-.006,wx+.006,FL+.95,.96,z0+.17,z1-.17)];hd=[cyl((wx-.05,FL+.92,z1-.14),(wx-.05,FL+.92,z1-.03),.014),cyl((wx+.05,FL+.92,z1-.14),(wx+.05,FL+.92,z1-.03),.014)]
    if dr:
        R0=rot(0,da,0);j=np.array([wx,0,z0]);F_=lambda m:trimesh.Trimesh((m.vertices-j)@R0.T+j,m.faces,process=False);P+=[(F_(cat(*f)),None,Q['wood'],'wood','door'),(F_(cat(*hd)),None,Q['steel'],'gloss','handle'),(F_(cat(*g)),None,Q['scrub'],'gloss','glass')]
    # exhaust grille high on the far wall, bed
    P.append((cat(BX(.52,1.12,1.22,1.72,-1.25,-1.21)),None,Q['steel'],'x','grille'));P.append((cat(*[BX(.56,1.08,1.27+i*.055,1.295+i*.055,-1.21,-1.185) for i in range(8)]),None,Q['jean'],'x','slats'))
    bx,bz=.62,-.42;P.append((rbox(bx-.42,bx+.95,-.50,-.36,bz-.36,bz+.36,.04,4),None,Q['ivory'],'cloth','matt'));P.append((cat(BX(bx-.44,bx+.97,-.57,-.50,bz-.34,bz+.34),*[cyl((bx+a,-.55,bz+b),(bx+a,FL+.06,bz+b),.02) for a in(-.36,.88) for b in(-.28,.28)]),None,Q['steel'],'gloss','bed'))
    P.append((cat(*[ball((bx+a,FL+.05,bz+b),(.05,.05,.02)) for a in(-.36,.88) for b in(-.28,.28)]),None,Q['jean'],'gloss','whl'))
    return P
IS=camera(-20,13,125,(-.02,.42,0))
