"""posable worker: skin + clothes shells + helmet, ray traced"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
import organ as O
from organ import *
HERE='/home/claude/px/vid/lastwall/'
_m=[x for _,x in load('hra/skinm.glb')][0];SKN=trimesh.Trimesh(_m.vertices,_m.faces,process=True)
def shell(sel,off,smooth=0,taper=None):
    m=SKN;k=sel(m.triangles_center);q=trimesh.Trimesh(m.vertices+m.vertex_normals*(off if np.isscalar(off) else off(m.vertices)[:,None]),m.faces[k],process=False);q.remove_unreferenced_vertices()
    if smooth:trimesh.smoothing.filter_laplacian(q,lamb=.5,iterations=smooth)
    return q
def helmet():
    c=np.array([0,.838,-.008]);n,mm=60,26;V=[];F=[]
    for j in range(mm+1):
        ph=np.pi/2*j/mm
        for i in range(n):
            a=2*np.pi*i/n;r=max(0,np.cos(ph))**.8;ridge=.004*np.exp(-(np.sin(a)*r/.16)**2)*(ph>.25)+.0018*np.exp(-((abs(np.sin(a)*r)-.42)/.07)**2)*(ph>.35)
            V.append(c+[ .103*r*np.sin(a),.104*np.sin(ph)**.95+ridge,.128*r*np.cos(a)])
    o=len(V)
    for i in range(n):
        a=2*np.pi*i/n;f=max(0,np.cos(a));e=.010+.044*f**1.5;V.append(c+[(.103+e*.7)*np.sin(a),-.004-.012*f,(.128+e)*np.cos(a)])
    o2=len(V)
    for i in range(n):
        a=2*np.pi*i/n;f=max(0,np.cos(a));e=.010+.044*f**1.5;V.append(c+[(.103+e*.7)*np.sin(a),-.011-.012*f,(.128+e)*np.cos(a)])
    for j in range(mm):
        for i in range(n):
            a,b=j*n+i,j*n+(i+1)%n;F+=[[a,b,a+n],[b,b+n,a+n]]
    for i in range(n):
        b=(i+1)%n;F+=[[i,o+i,b],[b,o+i,o+b],[o+i,o2+i,o+b],[o+b,o2+i,o2+b]]
    return trimesh.Trimesh(np.array(V),np.array(F),process=False)

ss_=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
def armb(y):return np.interp(y,[-.1,0,.1,.3,.45,.5],[.36,.32,.28,.205,.178,.17])
def isarm(c):return (np.abs(c[:,0])>armb(c[:,1]))&(c[:,1]>-.12)&(c[:,1]<.66)
TAN=(P_['skin'].astype(float)*.52+P_['skindark']*.48).astype(np.uint8)
VEST=hx('3a0c04 661804 962a04 c44008 ea5a0c fa7a1a ff9a34 ffb85c ffd48c ffecc4 ffffff')
SILV=hx('3a4048 565e68 767e88 969ea6 b2b8be cacfd2 dee2e4 eef0f0 fafafa ffffff ffffff')
NAVY=hx('070a16 0c1226 141d38 1e2a4c 2a3a62 384b7a 4a6092 6078aa 7c94c0 a0b4d6 c8d6ea')
BOOT=hx('140a06 24120a 381e10 4e2c18 663c22 7e4e2e 98643e b27e54 caa074 e0c4a0 f4e6d0')
YELW=hx('4a2604 784408 a8660a d0880c eca818 fac22c ffd64a ffe678 fff2aa fffad8 ffffff')
SHRT=hx('0a2430 103644 184a5a 226072 30788a 4292a2 5eacb8 80c4cc a6dade cceef0 ecfcfc')
HAIR=hx('060407 09070a 0d0a0e 120e12 181318 20191e 2a2126 362b30 453840 584a52 6e5e66')
def loft(rings):
    n=len(rings[0]);V=np.concatenate(rings);F=[]
    for j in range(len(rings)-1):
        for i in range(n):a,b=j*n+i,j*n+(i+1)%n;F+=[[a,b,a+n],[b,b+n,a+n]]
    return trimesh.Trimesh(V,np.array(F),process=False)
def trousers(yend,off,flare=0.):
    v=SKN.vertices;v=v[~((np.abs(v[:,0])>armb(v[:,1])-.01)&(v[:,1]>-.12))];th=np.linspace(0,2*np.pi,56,endpoint=False);sg=lambda q,p:np.sign(q)*np.abs(q)**p
    def zz(y,x0,x1):k=(np.abs(v[:,1]-y)<.012)&(np.abs(v[:,0])>x0)&(np.abs(v[:,0])<x1);return v[k,2].min(),v[k,2].max()
    ys=np.linspace(.135,-.13,22);W_=gaussian_filter(np.array([np.abs(v[np.abs(v[:,1]-y)<.012,0]).max() for y in ys]),1.5);Z=np.array([zz(y,.06,.11) for y in ys]);Z=np.stack([gaussian_filter(Z[:,i],1.5) for i in(0,1)],1)
    R=[]
    for y,w,(z0,z1) in zip(ys,W_,Z):
        k=1-.35*ss_(y,-.03,-.13);R.append(np.stack([(w+off)*sg(np.sin(th),.92)*(1-.12*ss_(y,-.03,-.13)),np.full(56,y),(z0+z1)/2+((z1-z0)/2+off)*k*sg(np.cos(th),.80)],1))
    M=[loft(R)]
    ys=np.linspace(.07,yend,66);E=[]
    for y in ys:
        k=(np.abs(v[:,1]-y)<.012)&(v[:,0]>0);x=v[k,0];x0=x.min() if y<-.21 else np.nan;z0,z1=zz(y,.05,.16) if y>-.2 else (v[k,2].min(),v[k,2].max());E.append([x0,x.max(),z0,z1])
    E=np.array(E);g=np.isnan(E[:,0]);E[g,0]=np.interp(ys[g][::-1],[ys[~g][0],0.],[E[~g,0][0],.012])[::-1];E=np.stack([gaussian_filter(E[:,i],1.5) for i in range(4)],1)
    for s in(1,-1):
        R=[]
        for y,(x0,x1,z0,z1) in zip(ys,E):
            f=off*(1-1.9*ss_(y,-.10,.06))+flare*ss_(y,-.05,-.27)+.010*ss_(y,-.5,-.78);wr=(.0010+.0035*ss_(y,-.62,-.78)+.0022*np.exp(-((y+.42)/.05)**2))*np.sin(y*95+2.6*np.sin(th+s))*ss_(y,-.05,-.3);R.append(np.stack([s*((x0+x1)/2+((x1-x0)/2+f+wr)*np.sin(th)),np.full(56,y),(z0+z1)/2+((z1-z0)/2+f+wr)*np.cos(th)],1))
        M.append(loft(R))
    return trimesh.util.concatenate(M)
def parts():
    tors=lambda c:~isarm(c)
    P={}
    P['h_skinc']=shell(lambda c:(c[:,1]>.50)|(isarm(c)),0.)                 # clothed: head, neck, arms
    P['h_skinb']=shell(lambda c:(c[:,1]>.07)|isarm(c)|(c[:,1]<-.22),0.)      # shorts only
    P['h_trou']=trousers(-.80,.012);P['h_shorts']=trousers(-.29,.016,.020)
    P['h_boot']=shell(lambda c:(c[:,1]<-.765),.013,10)
    P['h_shirt']=shell(lambda c:(isarm(c)&(c[:,1]>.36))|(tors(c)&(c[:,1]>.08)&(c[:,1]<.625-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),.010,4)
    v=lambda c:tors(c)&(np.abs(c[:,0])<.185)&(c[:,1]>.07)&(c[:,1]<.618)&~((c[:,2]>.0)&(np.abs(c[:,0])<(c[:,1]-.40)*.42))
    P['h_vest']=shell(v,.021,8)
    P['h_strip']=shell(lambda c:v(c)&(((c[:,1]>.165)&(c[:,1]<.205))|((c[:,1]>.285)&(c[:,1]<.325))|((np.abs(np.abs(c[:,0])-.115)<.018)&(c[:,1]>.325))),.0245,2)
    P['h_helm']=helmet()
    m=load('hra/hair.glb')[0][1];P['h_hair']=m;m=load('hra/brow.glb')[0][1];P['h_brow']=m
    for k,m in P.items():O._C[k]=[(k,m)]
parts()
SK=TAN
CLOTH=[('h_skinc','.',SK,'skin'),('h_hair','.',HAIR,'skin'),('h_brow','.',HAIR,'x'),('h_trou','.',NAVY,'bone'),('h_boot','.',BOOT,'bone'),('h_shirt','.',SHRT,'bone'),('h_vest','.',VEST,'bone'),('h_strip','.',SILV,'x'),('h_helm','.',YELW,'cartilage')]
BARE=[('h_skinb','.',SK,'skin'),('h_hair','.',HAIR,'skin'),('h_brow','.',HAIR,'x'),('h_shorts','.',NAVY,'bone')]
def rot(ax,ay=0,az=0):
    x,y,z=np.radians([ax,ay,az]);cx,sx,cy,sy,cz,sz=np.cos(x),np.sin(x),np.cos(y),np.sin(y),np.cos(z),np.sin(z)
    return np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])
J=dict(waist=(0,.13,-.01),neck=(0,.655,-.02),sh=(.185,.555,-.03),el=(.295,.31,-.03),hip=(.10,.0,0),kn=(.14,-.415,0),an=(.17,-.83,-.03))
def poser(P):
    """P: root=(tx,ty,tz), rroot,waist,neck,shL,shR,elL,elR,hipL,hipR,knL,knR,anL,anR = euler degrees. x bend: positive tips forward (z+)."""
    g=lambda k:np.array(P.get(k,(0,0,0)),float);R=lambda k:rot(*g(k));mir=np.array([-1,1,1])
    def go(v,name):
        x,y,z=v.T;out=np.zeros_like(v);R0=R('rroot');T0=g('root');A=lambda M,j,q:(q-j)@M.T+j
        head=name in('h_helm','h_hair','h_brow');arm=(np.abs(x)>armb(y)-.015)&(y>-.12)&(y<.66)&(not head)
        ww=ss_(y,.03,.26);ww=np.where(arm,1,ww);wn=ss_(y,.62,.70)
        # lower chain
        q=v.copy();L=np.zeros_like(v);side=ss_(x,-.02,.02)
        for s,sd,wt in((1,'L',side),(-1,'R',1-side)):
            hj,kj,aj=[np.array(J[k])*(mir if s<0 else 1) for k in('hip','kn','an')];p=v
            pa=A(R('an'+sd),aj,p);wa=ss_(y,-.79,-.86)[:,None];p1=p*(1-wa)+pa*wa;pk=A(R('kn'+sd),kj,p1);wk=ss_(y,-.35,-.48)[:,None];p2=p*(1-wk)+pk*wk
            ph=A(R('hip'+sd),hj,p2);wh=ss_(y+.35*np.abs(x)*0,.09,-.09)[:,None];p3=v*(1-wh)+ph*wh;L+=p3*wt[:,None]
        L=np.where((y<.10)[:,None]&~arm[:,None],L,v)
        U=v.copy()
        pn=A(R('neck'),np.array(J['neck']),v);wn_=(np.ones_like(y) if head else wn)[:,None];U=v*(1-wn_)+pn*wn_
        for s,sd in((1,'L'),(-1,'R')):
            sj,ej=[np.array(J[k])*(mir if s<0 else 1) for k in('sh','el')];k=arm&(x*s>0);k2=(~arm)&(x*s>.10)&(y>.40)&(y<.66)&(not head)
            for kk in(k,k2):
                p=v[kk];ax=np.array([.11*s,-.24,0]);ax/=np.linalg.norm(ax);u=(p-ej)@ax;we=ss_(u,-.05,.05)[:,None];p1=p*(1-we)+A(R('el'+sd),ej,p)*we
                w=ss_(np.abs(p[:,0])+.10*(.56-p[:,1]),.135,.205)[:,None];w=np.where((p[:,1]<.42)[:,None],1,w) if kk is k else w*ss_(p[:,1],.40,.54)[:,None];U[kk]=U[kk]*(1-w)+A(R('sh'+sd),sj,p1)*w
        q=L*(1-ww[:,None])+A(R('waist'),np.array(J['waist']),np.where(ww[:,None]>0,U,v))*ww[:,None]
        return q@R0.T+T0
    return go
def face(d,P,sweat=0):
    """paint eyes and mouth from rest-pose head coordinates"""
    g=lambda k:np.array(P.get(k,(0,0,0)),float);inv=lambda X,M,j:(X-j)@M+j
    X=d['P'].astype(float);X=(X-g('root'))@rot(*g('rroot'));X=inv(X,rot(*g('waist')),np.array(J['waist']));X=inv(X,rot(*g('neck')),np.array(J['neck']))
    nm=np.array(d['names']+['']);sk=np.isin(nm[d['pid']],['h_skinc','h_skinb'])&(X[...,2]>.045)&(X[...,1]>.70)&(X[...,1]<.86);x,y=X[...,0],X[...,1];im=d['im'];px=1/d['view']['s'] if 'view' in d else .004
    hr=nm[d['pid']]=='h_hair';r=np.random.default_rng(5);n=gaussian_filter(r.standard_normal(hr.shape),(1.1,.55));n/=n.std();k=hr&(n>.75);im[k]=np.clip(im[k]*1.45+10,0,255).astype(np.uint8);k=hr&(n<-.8);im[k]=(im[k]*.55).astype(np.uint8)
    sk0=np.isin(nm[d['pid']],['h_skinc','h_skinb']);fr=cv2.dilate(hr.astype(np.uint8),np.ones((5,5)) if px<.0025 else np.ones((3,3)))>0;k=sk0&fr&(r.random(hr.shape)<.45);im[k]=(im[k]*.42).astype(np.uint8);fr=cv2.dilate(sk0.astype(np.uint8),np.ones((3,3)))>0;k=hr&fr&(r.random(hr.shape)<.5);im[k]=(92,58,44)
    if px>.0025:
        for s in(-1,1):k=sk&(np.abs(x-s*.032)<.011)&(np.abs(y-.8105)<.0030);im[k]=(34,16,16)
        k=sk&(np.abs(x)<.020)&(np.abs(y-.737)<.0030);im[k]=(88,34,30);return d
    for s in(-1,1):
        e=(x-s*.0325)*s;h=.0058*np.clip(1-(e/.0142)**2,0,1)**.7;q=y-.8095+e*-.05;op=sk&(np.abs(e)<.0142)&(q<h*.30)&(q>-h*.75);im[op]=(214,196,184);im[op&(q>h*.0)]=(160,132,124)
        ir=op&(np.abs(e+.001)<.0058);im[ir]=(52,28,18);im[ir&(np.abs(e+.001)<.0026)]=(12,8,10);im[ir&(np.abs(e+.0025)<.0009)&(np.abs(q+.0012)<.0010)]=(255,250,240)
        k=sk&(np.abs(e)<.0150)&(q>=h*.30)&(q<h*.30+.0021);im[k]=(36,14,14);k=sk&(np.abs(e)<.0125)&(q<=-h*.75)&(q>-h*.75-.0011);im[k]=(120,58,46);k=sk&(np.abs(e)<.0135)&(np.abs(q-h*.95-.0035)<.0008);im[k]=(im[k]*.68).astype(np.uint8)
        k=sk&(np.abs(e)<.0125)&(np.abs(q+h+.0050)<.0008);im[k]=(im[k]*.82).astype(np.uint8)
    w=.0245;u=np.clip(1-(x/w)**2,0,1);up=.0068*u*(1-.35*np.exp(-(x/.004)**2));lo=.0086*u;q=y-.7375;op_=.0024*u
    k=sk&(q<up)&(q>-lo);im[k]=np.clip(im[k]*np.array([.88,.76,.74])+np.array([6,0,2]),0,255).astype(np.uint8);k=sk&(np.abs(q)<op_+.0004)&(np.abs(x)<w*1.04);im[k]=(44,14,18);k=sk&(np.abs(q+lo*.55)<.0007)&(np.abs(x)<.010);im[k]=(196,128,104)
    k=sk&(np.abs(q+lo+.0022)<.0010)&(np.abs(x)<.011);im[k]=(im[k]*.72).astype(np.uint8)
    for s in(-1,1):k=sk&(((x-s*.0085)/.0042)**2+((y-.7585)/.0022)**2<1);im[k]=(58,24,22)
    return d
# ================= lastwall additions: coverall, gauntlets, beard, half-face respirator
from scipy.spatial import cKDTree
GREN=hx('06120c 0c2016 143224 1e4632 2a5c42 3a7454 508c68 6ca680 90c09c b8dabc e2f2e0')
BLUE=hx('080c1e 0e1832 162648 203660 2e4a7c 40629a 587cb4 789aca 9cb8dc c4d6ec eaf2fa')
WHIT=hx('3a3434 5a5250 7c7470 9c948e b8b0a8 d0c8be e2dcd2 f0ece4 faf8f2 ffffff ffffff')
GREY=hx('0c0a10 18161e 28242e 3a3640 4e4854 645e6a 7e7884 9c969e bab4ba d8d4d8 f4f2f4')
GLOV=hx('2e0a08 54140c 7e2210 a83616 cc4e1c e66a28 f68a3c ffaa5c ffc888 ffe4bc fffaee')
MASK=hx('0a1018 121c28 1c2c3c 2a4054 3a566e 4e7088 688ca2 88a8ba aac4d0 cee0e6 f4fafc')
CART=hx('3a1c10 5c3018 804a20 a4682c c48a3e dcaa56 ecc678 f6dc9c fceec4 fffae8 ffffff')
VALV=hx('140c10 281820 3c2630 543842 6e4c56 8a646c a88288 c4a4a6 dcc6c6 f0e4e2 ffffff')
SK=TAN
tors=lambda c:~isarm(c)
def _sm(m,it):trimesh.smoothing.filter_laplacian(m,lamb=.5,iterations=it);return m
O._C['h_shirt']=[('h_shirt',shell(lambda c:(isarm(c)&(c[:,1]>.045))|(tors(c)&(c[:,1]>.08)&(c[:,1]<.640-.03*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),.012,5))]
O._C['h_glov']=[('h_glov',shell(lambda c:isarm(c)&(c[:,1]<.135),lambda v:.004+.016*ss_(v[:,1],.02,.12),1))]
O._C['h_belt']=[('h_belt',shell(lambda c:tors(c)&(c[:,1]>.115)&(c[:,1]<.142),.021,2))]
_hv=SKN.vertices[(SKN.vertices[:,1]>.6)&(SKN.vertices[:,2]>0)];_T=cKDTree(_hv[:,:2])
def fz(x,y):
    d,i=_T.query([x,y],k=6);return _hv[i,2].max()
_r=np.random.default_rng(2)
def _bd(c):
    x,y,z=c.T;top=.7375+.030*ss_(np.abs(x),.022,.055)+.03*ss_(np.abs(x),.052,.066);mouth=(np.abs(x)<.024)&(np.abs(y-.7375)<.010)
    must=(np.abs(x)<.031)&(y>.744)&(y<.7565)
    return ((y>.672+.10*np.clip(.05-z,0,.1))&(y<top)&(z>-.005)&~mouth)|(must&(z>.04))
def _boff(v):return .0045+.0028*np.sin(v[:,0]*900)*np.sin(v[:,1]*760+v[:,2]*500)+.0035*ss_(v[:,1],.71,.68)
O._C['h_beard']=[('h_beard',shell(_bd,_boff,0))]
def rim(a):
    x=.043*np.sin(a)*(1-.10*np.cos(a));y=.7435+.041*np.cos(a)-.004;x=x*(1-.45*max(0,np.cos(a))**2.2);return x,y
def mask_(lift=0.):
    n=72;th=np.linspace(0,2*np.pi,n,endpoint=False);base=np.array([[*rim(a),0] for a in th]);base[:,2]=[fz(x,y) for x,y,_ in base];base[:,2]=np.minimum(gaussian_filter(base[:,2],2.,mode='wrap'),base[:,2]+.004)
    lf=lift*np.exp(-((((th-1.95)+np.pi)%(2*np.pi)-np.pi)/.42)**2);base[:,2]+=lf;base[:,0]+=lf*.7
    ap=np.array([0,.738,fz(0,.752)+.022]);R=[]
    q=base+0.;q[:,2]-=.004;R.append(q);out=base+0.;d=(base[:,:2]-ap[:2]);out[:,:2]+=d*.13;out[:,2]+=.001;R.append(out);o2=out+0;o2[:,2]+=.006;R.append(o2);i2=base+0;i2[:,:2]+=d*.02;i2[:,2]+=.0075;R.append(i2)
    for k in np.linspace(.08,1,14):
        s=(1-k**2.4)**.55 if k<1 else .001;z=base[:,2]+.008+(ap[2]-base[:,2]-.008)*(k**.62);R.append(np.stack([ap[0]+(base[:,0]-ap[0])*s,ap[1]+(base[:,1]-ap[1])*s,z],1))
    return loft(R)
def cyl(c,ax,r,h,n=40,bev=.12,dish=0.):
    ax=np.array(ax,float);ax/=np.linalg.norm(ax);u=np.cross(ax,[0,1,0]);u/=np.linalg.norm(u);w=np.cross(u,ax);th=np.linspace(0,2*np.pi,n,endpoint=False);ring=np.outer(np.cos(th),u)+np.outer(np.sin(th),w);c=np.array(c,float)
    return loft([c+ring*r*a+ax*b for a,b in((.001,0),(1,0),(1,h*(1-bev)),(1-bev*h/r,h),(.72,h),(.70,h-dish),(.001,h-dish))])
CA=[(np.array([s*.036,.728,.092]),np.array([s*.80,-.22,.58])) for s in(1,-1)]
def gear(lift=0.):
    p='g' if lift else 'm'
    O._C[p+'_mask']=[('h_mask',mask_(lift))]
    O._C[p+'_cart']=[('h_cart',trimesh.util.concatenate([cyl(c,a,.0325,.024) for c,a in CA]))]
    O._C[p+'_grl']=[('h_grl',trimesh.util.concatenate([cyl(c+a/np.linalg.norm(a)*.0235,a,.0245,.0022,dish=.001) for c,a in CA]+[cyl(c+a/np.linalg.norm(a)*.004,a,.0338,.006,bev=.05) for c,a in CA]))]
    z=fz(0,.752)+.018;O._C[p+'_valv']=[('h_valv',trimesh.util.concatenate([cyl((0,.734,z),(0,-.25,1),.0165,.013,dish=.002),cyl((0,.734,z+.010),(0,-.25,1),.009,.005)]))]
    def st(c):
        x,y,z=c.T;l1=.752+(.075-z)*.36;l2=.722-(.07-z)*.16;return (y>.66)&(np.abs(x)>.034)&(z<.075)&((np.abs(y-l1)<.0065)|((np.abs(y-l2)<.0065)&(z<.055)))
    O._C[p+'_strap']=[('h_strap',shell(st,.0095,1))]
gear();gear(.011)
HEADP=('h_helm','h_hair','h_brow','h_beard','h_mask','h_cart','h_grl','h_valv','h_strap')
_op=poser
def poser(P,mk=None):
    g=_op(P)
    def f(v,n):
        if mk is not None and n in('h_mask','h_cart','h_grl','h_valv','h_strap'):v=mk(v,n)
        return g(v,'h_hair' if n in HEADP else n)
    return f
def gearL(p='m'):return [(p+'_mask','.',MASK,'cartilage'),(p+'_strap','.',GREY,'bone'),(p+'_cart','.',CART,'bone'),(p+'_grl','.',MASK,'bone'),(p+'_valv','.',VALV,'cartilage')]
def man(sk=SK,cov=GREN,tr=None,beard=HAIR,gear_='m',glove=GLOV,hair=HAIR):
    L=[('h_skinc','.',sk,'skin'),('h_hair','.',hair,'skin'),('h_brow','.',hair,'x'),('h_trou','.',cov if tr is None else tr,'bone'),('h_boot','.',BOOT,'bone'),('h_shirt','.',cov,'bone'),('h_belt','.',BOOT,'bone')]
    if beard is not None:L.append(('h_beard','.',beard,'bone'))
    if glove is not None:L.append(('h_glov','.',glove,'cartilage'))
    return L+(gearL(gear_) if gear_ else [])
# ---- refinements
LEATH=hx('1a0c08 30180e 4a2816 643a20 7e4e2c 98643c b07c50 c69668 dab488 ecd2b0 faeedc')
BEARD=hx('060405 0c0809 130d0e 1c1314 261a1a 322322 40302c 503e38 625048 786660 90807a')
O._C['h_shirt']=[('h_shirt',shell(lambda c:(isarm(c)&(c[:,1]>.10))|(tors(c)&(c[:,1]>.08)&(c[:,1]<.640-.03*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),.012,5))]
def _bd(c):
    x,y,z=c.T;ax=np.abs(x);top=.7375+.026*ss_(ax,.022,.055)+.075*ss_(ax,.062,.073);mouth=(ax<.024)&(np.abs(y-.7375)<.010);must=(ax<.031)&(y>.744)&(y<.7565)
    return ((y>.672+.10*np.clip(.05-z,0,.1))&(y<top)&(z>.002)&~mouth)|(must&(z>.04))
O._C['h_beard']=[('h_beard',shell(_bd,_boff,0))]
for p in 'mg':
    m=O._C[p+'_strap'][0][1];_sm(m,4);v=m.vertices.copy();v[:,0]=np.clip(v[:,0],-.079,.079);m.vertices=v
_man=man
def man(*a,vest=LEATH,strap=True,**k):
    if len(a)<4 and 'beard' not in k:k['beard']=BEARD
    L=_man(*a,**k);L=[q for q in L if strap or 'strap' not in q[0]];return L+([('h_vest','.',vest,'bone')] if vest is not None else [])
def fin(d,P):
    """face + beard strokes"""
    d=face(d,P);nm=np.array(d['names']+['']);b=nm[d['pid']]=='h_beard';r=np.random.default_rng(8);n=gaussian_filter(r.standard_normal(b.shape),(1.5,.5));n/=n.std();im=d['im']
    k=b&(n>.7);im[k]=np.clip(im[k]*1.5+18,0,255).astype(np.uint8);k=b&(n<-.8);im[k]=(im[k]*.5).astype(np.uint8)
    sk=np.isin(nm[d['pid']],['h_skinc']);fr=cv2.dilate(b.astype(np.uint8),np.ones((5,5)))>0;k=sk&fr&(r.random(b.shape)<.38);im[k]=(im[k]*.5).astype(np.uint8);return d
