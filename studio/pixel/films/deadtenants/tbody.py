"""posable worker: skin + clothes shells + helmet, ray traced"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
import organ as O
from organ import *
HERE='/home/claude/px/vid/deadtenants/'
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
PJ=hx('0a1a2a 122c42 1c425c 2a5c78 3c7894 5494ac 74aec0 9ac8d4 bfdfe4 e0f1f2 ffffff')
PJS=hx('2a1c1c 4a3430 6e5044 94705a b89474 d2b490 e6d0ac f2e4c8 faf2e0 fffaf0 ffffff')
HAIR=hx('060305 0c0709 140c0f 1e1216 2a1a1e 382428 483034 5c4044 745456 8e6c6a a88884')
PJN=hx('080c1c 10182e 1a2644 28375e 384a78 4c6092 667aaa 8696c0 a8b4d4 ccd4e8 f0f4fc')
BOY=(P_['skin'].astype(float)*.66+P_['skindark']*.34).astype(np.uint8)
def parts():
    tors=lambda c:~isarm(c);P={}
    P['h_skinc']=shell(lambda c:(c[:,1]>.50)|(isarm(c)),0.)
    P['h_foot']=shell(lambda c:(c[:,1]<-.70)&~isarm(c),0.)
    P['h_trou']=trousers(-.80,.015,.012)
    sh=lambda c:(isarm(c)&(c[:,1]>.105))|(tors(c)&(c[:,1]>-.045)&(c[:,1]<.625-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08)))
    def off(v):
        x,y,z=v.T;f=np.sin(y*85+2.2*np.sin(x*23)+z*20);g=np.sin(x*70+y*22+z*18);return .015+.0022*f+.0016*g+.022*ss_(y,.30,.02)*(np.abs(x)<armb(y))
    P['h_shirt']=shell(sh,off,38)
    q=P['h_shirt'];v=q.vertices.copy();x,y,z=v.T;ce=q.triangles_center
    k=(np.abs(x)<armb(y)-.01)&(y<.22);fz=ss_(y,.22,.02);v[:,2]=np.where(k&(z>0),np.maximum(z,.122*fz*np.sqrt(np.clip(1-(x/.185)**2,0,1))),z);q.vertices=v
    k=(~isarm(ce))&(np.abs(ce[:,0])<.20)&(((ce[:,1]>.415)&(ce[:,1]<.462))|((ce[:,1]>.385)&(ce[:,1]<.400)));P['h_trim']=trimesh.Trimesh(v,q.faces[k],process=False);P['h_shirt']=trimesh.Trimesh(v,q.faces[~k],process=False)
    m=load('hra/hair.glb')[0][1];P['h_hair']=m;m=load('hra/brow.glb')[0][1];P['h_brow']=m
    for k,m in P.items():O._C[k]=[(k,m)]
parts()
SK=BOY
CLOTH=[('h_skinc','.',SK,'skin'),('h_foot','.',SK,'skin'),('h_hair','.',HAIR,'skin'),('h_brow','.',HAIR,'x'),('h_trou','.',PJN,'bone'),('h_shirt','.',PJ,'bone'),('h_trim','.',PJS,'bone')]
def rot(ax,ay=0,az=0):
    x,y,z=np.radians([ax,ay,az]);cx,sx,cy,sy,cz,sz=np.cos(x),np.sin(x),np.cos(y),np.sin(y),np.cos(z),np.sin(z)
    return np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])
J=dict(waist=(0,.13,-.01),neck=(0,.655,-.02),sh=(.157,.555,-.03),el=(.267,.31,-.03),hip=(.10,.0,0),kn=(.14,-.415,0),an=(.17,-.83,-.03))
SHR=.028;HSC=1.2
def young(v,name):
    v=np.array(v,float);x,y,z=v.T;s=np.sign(x);a=np.abs(x);w=ss_(a,.04,.17)*ss_(y,-.25,-.02)*(1-ss_(y,.62,.68));v[:,0]=s*(a-SHR*w);v[:,2]=z*(1-.10*ss_(y,-.05,.05)*(1-ss_(y,.60,.66)));return v
J_=None
def poser(P):
    """P: root=(tx,ty,tz), rroot,waist,neck,shL,shR,elL,elR,hipL,hipR,knL,knR,anL,anR = euler degrees. x bend: positive tips forward (z+)."""
    g=lambda k:np.array(P.get(k,(0,0,0)),float);R=lambda k:rot(*g(k));mir=np.array([-1,1,1])
    def go(v,name):
        v=young(v,name);x,y,z=v.T;out=np.zeros_like(v);R0=R('rroot');T0=g('root');A=lambda M,j,q:(q-j)@M.T+j
        head=name in('h_helm','h_hair','h_brow');arm=(np.abs(x)>armb(y)-.015-SHR)&(y>-.12)&(y<.66)&(not head)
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
        hw=(np.ones_like(y) if head else ss_(y,.64,.70)*(~arm))[:,None];c0=A(R('waist'),np.array(J['waist']),np.array([[0,.655,-.02]]));q=q+(q-c0)*(HSC-1)*hw
        return q@R0.T+T0
    return go
def face(d,P,sweat=0):
    """paint eyes and mouth from rest-pose head coordinates"""
    g=lambda k:np.array(P.get(k,(0,0,0)),float);inv=lambda X,M,j:(X-j)@M+j
    X=d['P'].astype(float);X=(X-g('root'))@rot(*g('rroot'));X=inv(X,rot(*g('waist')),np.array(J['waist']));X=np.where(X[...,1:2]>.60,np.array([0,.655,-.02])+(X-np.array([0,.655,-.02]))/HSC,X);X=inv(X,rot(*g('neck')),np.array(J['neck']))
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
