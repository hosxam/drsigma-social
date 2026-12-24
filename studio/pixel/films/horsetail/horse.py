"""a real horse, built from anatomy: smooth union of tapered muscles and bones, marching cubes. nose +z, ground y=0, metres, withers 1.52"""
from her_geo import *
from skimage.measure import marching_cubes
from scipy.ndimage import gaussian_filter as _gf
BAY=hx('14060a 260c0c 3e160e 5a2412 783418 944820 ae602e c67c44 da9c66 ecc094 fae4c8')
BLK=hx('060408 0a070c 120c12 1c141a 281e24 362a30 463840 5a4a52 74626a 948288 beb0b4')
LEA=hx('0c0406 180a0a 28100e 3a1814 4c221a 603022 784230 925a42 b07c60 d0a48a f0d4c0')
CLO=hx('3c3040 5a4a58 7c6a72 9c8a8c b8a8a2 cebfb4 e0d3c4 ece2d4 f6efe4 fcf8f2 ffffff')
HOF=hx('1c1612 2c241e 40362e 564a40 6e6054 86786a 9e9082 b6a89a cec2b4 e4dace f6f0e8')
g_=.0125
ax=np.arange(-.36,.36+g_,g_);ay=np.arange(-.03,2.06,g_);az=np.arange(-1.02,1.42,g_)
XX,YY,ZZ=np.meshgrid(ax,ay,az,indexing='ij')
def cone(f,a,b,r0,r1,k=.05,sx=1.):
    """a tapered round limb from a to b ; sx<1 = flat from side to side"""
    a=np.array(a,float);b=np.array(b,float);lo=np.minimum(a,b)-max(r0,r1)-.16;hi=np.maximum(a,b)+max(r0,r1)+.16
    s=tuple(slice(max(0,int((lo[i]-q[0])/g_)),max(0,int((hi[i]-q[0])/g_)+2)) for i,q in enumerate((ax,ay,az)));x,y,z=XX[s],YY[s],ZZ[s]
    d=b-a;L=(d@d)+1e-9;cx=lambda p:(x-p[0])/sx;h=np.clip(((x-a[0])*d[0]+(y-a[1])*d[1]+(z-a[2])*d[2])/L,0,1);D=np.sqrt(((x-a[0]-h*d[0])/sx)**2+(y-a[1]-h*d[1])**2+(z-a[2]-h*d[2])**2)-(r0+(r1-r0)*h);D*=min(1,sx+.25)
    o=f[s];q=np.clip(.5+.5*(o-D)/k,0,1);f[s]=o*(1-q)+D*q-k*q*(1-q)
def ell(f,c,r,k=.06):
    c=np.array(c,float);r=np.array(r,float);lo=c-r-.18;hi=c+r+.18;s=tuple(slice(max(0,int((lo[i]-q[0])/g_)),max(0,int((hi[i]-q[0])/g_)+2)) for i,q in enumerate((ax,ay,az)));x,y,z=XX[s]-c[0],YY[s]-c[1],ZZ[s]-c[2]
    k0=np.sqrt((x/r[0])**2+(y/r[1])**2+(z/r[2])**2)+1e-9;k1=np.sqrt((x/r[0]**2)**2+(y/r[1]**2)**2+(z/r[2]**2)**2)+1e-9;D=k0*(k0-1)/k1;o=f[s];q=np.clip(.5+.5*(o-D)/k,0,1);f[s]=o*(1-q)+D*q-k*q*(1-q)
R2=lambda v,a:(lambda c,s:np.array([v[0]*c-v[1]*s,v[0]*s+v[1]*c]))(math.cos(math.radians(a)),math.sin(math.radians(a)))
def chain(p0,segs):
    """segs: (length, angle from straight down in degrees, + = forward) -> joints (z,y)"""
    P=[np.array(p0,float)]
    for L,a in segs:P.append(P[-1]+L*np.array([math.sin(math.radians(a)),-math.cos(math.radians(a))]))
    return P
STF=(4,1,30);STH=(-46,3,30)
def horse(fl=(4,2,1,34),fr=(4,2,1,34),hl=(24,-42,3,34),hr=(24,-42,3,34),neck=0.,head=0.,bob=0.):
    """fl,fr: forearm, knee-cannon, (unused), pastern ; hl,hr: thigh, gaskin, cannon, pastern (degrees, + forward)"""
    f=np.full(XX.shape,.5);b=bob
    ell(f,(0,1.165+b,.26),(.235,.345,.36));ell(f,(0,1.150+b,-.10),(.285,.315,.52));ell(f,(0,1.215+b,-.50),(.262,.275,.31))
    cone(f,(0,1.440+b,.24),(0,1.405+b,-.08),.075,.07,.10);cone(f,(0,1.405+b,-.08),(0,1.445+b,-.48),.07,.055,.10);cone(f,(0,1.445+b,-.48),(0,1.36+b,-.76),.06,.05,.09)
    ell(f,(0,1.05+b,.52),(.165,.18,.115),.08)
    J={}
    for s,F,H in((1,fl,hl),(-1,fr,hr)):
        cone(f,(s*.10,1.40+b,.22),(s*.165,1.07+b,.50),.105,.10,.09,.75);ell(f,(s*.155,1.02+b,.36),(.085,.15,.15),.08)
        P=chain((.40,.905+b*.6),[(.43,F[0]),(.30,F[1]),(.105,F[3])]);x0,x1=s*.155,s*.140;T=lambda q,x:(x,q[1],q[0])
        cone(f,(x0,.97+b,.40),T(P[0],x0),.105,.096,.07,.8);cone(f,T(P[0],x0),T(lp(P[0],P[1],.55),x1),.096,.062,.05,.82);cone(f,T(lp(P[0],P[1],.5),x1),T(P[1],x1),.062,.043,.04,.9);ell(f,T(P[1],x1),(.047,.058,.053),.03)
        u=(P[2]-P[1])/.30;n=np.array([-u[1],u[0]]);n=n*np.sign(n[0]) ;cone(f,T(P[1],x1),T(P[2],x1),.034,.030,.03,.85);cone(f,T(P[1]-n*.030+u*.03,x1),T(P[2]-n*.030-u*.02,x1),.017,.018,.02);ell(f,T(P[2]-n*.006,x1),(.040,.045,.047),.025);cone(f,T(P[2],x1),T(P[3],x1),.034,.035,.025);J['f'+('L' if s>0 else 'R')]=(P,x1)
        P=chain((-.44,1.18+b),[(.30,H[0]),(.43,H[1]),(.375,H[2]),(.105,H[3])]);x0,x1=s*.150,s*.135
        cone(f,(s*.13,1.24+b,-.52),T(P[1],x0),.185,.125,.09,.68);cone(f,(s*.125,1.20+b,-.68),T(lp(P[1],P[2],.45),x0*.95),.135,.075,.09,.68);cone(f,T(P[1],x0),T(lp(P[1],P[2],.6),x1),.115,.066,.06,.72);cone(f,T(lp(P[1],P[2],.55),x1),T(P[2],x1),.066,.046,.04,.8);ell(f,T(P[2],x1),(.046,.060,.056),.03)
        u=(P[2]-P[1]);u/=np.linalg.norm(u);ph=P[2]+np.array([-.056,.030]);ell(f,T(ph,x1),(.026,.036,.030),.03);cone(f,T(lp(P[1],P[2],.45)+np.array([-.045,0]),x1),T(ph,x1),.030,.018,.03)
        u=(P[3]-P[2])/.375;n=np.array([-u[1],u[0]]);n=n*np.sign(n[0]);cone(f,T(P[2],x1),T(P[3],x1),.038,.031,.03,.85);cone(f,T(ph-np.array([-.01,.04]),x1),T(P[3]-n*.028,x1),.018,.018,.02);ell(f,T(P[3]-n*.006,x1),(.041,.046,.048),.025);cone(f,T(P[3],x1),T(P[4],x1),.035,.036,.025);J['h'+('L' if s>0 else 'R')]=(P[1:],x1)
    # neck and head
    B0=np.array([.40,1.24+b]);v=R2((.50,.55),neck);PO=B0+v;c=lambda k,o=0.:B0+v*k+np.array([-v[1],v[0]])/np.linalg.norm(v)*o
    T=lambda q,x=0.:(x,q[1],q[0])
    cone(f,T(c(-.05,.02)),T(c(.5,.02)),.245,.150,.10,.50);cone(f,T(c(.45,.02)),T(c(.98,.0)),.155,.098,.07,.55);cone(f,T(c(0,.18)),T(c(.95,.075)),.050,.036,.09,.7);cone(f,T(c(-.1,-.16)),T(c(.75,-.075)),.060,.040,.08,.9)
    hd=R2((.335,-.435),neck+head);hu=hd/np.linalg.norm(hd);hn=np.array([-hu[1],hu[0]]);hn=hn*np.sign(hn[1]);Q=lambda k,o=0.:PO+hu*k+hn*o-hu*.02
    cone(f,T(Q(.0,-.01)),T(Q(.24,-.01)),.098,.082,.05,.78);cone(f,T(Q(.22,.0)),T(Q(.47,.004)),.080,.056,.05,.80);ell(f,T(Q(.52,-.004)),(.050,.058,.060),.04)
    for s in(1,-1):
        ell(f,T(Q(.12,-.055),s*.042),(.032,.078,.078),.03);cone(f,T(Q(.13,.045),s*.058),T(Q(.23,.012),s*.052),.026,.014,.025);cone(f,T(Q(.20,-.055),s*.028),T(Q(.46,-.050),s*.022),.028,.022,.03)
        ell(f,T(Q(.535,.018),s*.034),(.018,.024,.026),.02)
    cone(f,T(Q(.50,-.058)),T(Q(.545,-.046)),.028,.024,.02)
    for s in(1,-1):cone(f,T(Q(-.015,.060),s*.045),T(Q(-.105,.120),s*.062),.036,.024,.02,.75);cone(f,T(Q(-.10,.118),s*.062),T(Q(-.165,.150),s*.058),.024,.004,.015,.75)
    v_,F_,_,_=marching_cubes(f,0.,spacing=(g_,)*3);v_+=np.array([ax[0],ay[0],az[0]]);m=trimesh.Trimesh(v_,F_,process=False);trimesh.smoothing.filter_laplacian(m,lamb=.5,iterations=3);m.fix_normals()
    return m,dict(J=J,Q=Q,c=c,PO=PO,b=b,T=T)
def hoof(P,x):
    a,b_=P[-2],P[-1];d=(b_-a)/np.linalg.norm(b_-a);R_=[];th=np.linspace(0,2*np.pi,26,endpoint=False);pa=math.degrees(math.atan2(d[0],-d[1]));ti=math.radians(pa-34)
    for dy,sh,r in((.014,-.012,.030),(.004,-.004,.044),(-.012,.004,.049),(-.068,.021,.059),(-.074,.022,.052),(-.075,.022,.002)):
        zz=sh+r*1.12*np.cos(th);yy=dy+(.018*(-np.cos(th)) if dy>-.05 else 0*th)*(dy>-.02);z2=zz*np.cos(ti)-yy*np.sin(ti);y2=zz*np.sin(ti)+yy*np.cos(ti);R_.append(np.stack([x+r*.92*np.sin(th),b_[1]+y2,b_[0]+z2],1))
    m=loft(R_);m.fix_normals();return m
def tb(P,r,n=10):
    P=np.array(P,float);u=np.linspace(0,len(P)-1,max(18,len(P)*7));C=np.stack([np.interp(u,range(len(P)),P[:,i]) for i in range(3)],1);C=_gf(C,(2.2,0),mode='nearest');r=np.interp(np.linspace(0,1,len(C)),np.linspace(0,1,np.size(r)),np.atleast_1d(r)) if np.size(r)>1 else np.full(len(C),float(r));return cat(*[trimesh.creation.cylinder(radius=(a+b)/2,segment=[p,q],sections=n) for p,q,a,b in zip(C,C[1:],r,r[1:])])
def build(tail=0.,rein=1.,stir=0.,**k):
    m,I=horse(**k);b=I['b'];Q,c,T=I['Q'],I['c'],I['T'];v=np.asarray(m.vertices);cen=m.triangles_center;o=[]
    # black points: legs below knee / hock, muzzle
    leg=cen[:,1]<np.where(cen[:,2]>0,.50,.56)+.025*np.sin(cen[:,0]*90+cen[:,2]*70);mz=Q(.52);mu=(np.hypot(cen[:,2]-mz[0],cen[:,1]-mz[1])<.085)&(cen[:,1]>.8);ear=(cen[:,1]>Q(-.075,.11)[1])&(cen[:,2]>.6);dk=leg|mu
    A=trimesh.Trimesh(v,m.faces[~dk],process=False);B=trimesh.Trimesh(v,m.faces[dk],process=False);o+=[(A,None,BAY,'hide','coat'),(B,None,BLK,'hide','points')]
    o.append((cat(*[hoof(*I['J'][q]) for q in I['J']]),None,HOF,'x','hoof'))
    r=np.random.default_rng(3);h=[]
    n=np.array([-1.,0]);cr=lambda k:c(k,lp(.205,.100,k))
    for i in range(64):                       # mane falls to her left side, forelock forward
        k=.03+.97*i/63;p=cr(k)-np.array([0,.012]);L=.20+.05*math.sin(i*1.3)+.03*r.random();sw=.03*math.sin(i*.7);h.append(tb([T(p,.0),T(p+np.array([-.004,.004]),.030),T(p+np.array([-.02+sw,-.10]),.098-.03*k),T(p+np.array([-.02+sw*2,-L]),.120-.045*k)],[.012,.017,.014,.003],6))
    for i in range(9):p=Q(-.03+.004*i,.095);h.append(tb([T(p,(i-4)*.006),T(Q(.05,.112),(i-4)*.010),T(Q(.17+.02*(i%3),.088),(i-4)*.012)],[.012,.013,.003],6))
    o.append((cat(*h),None,BLK,'hair','mane'));h=[]
    for i in range(44):
        a,q=r.uniform(0,6.28),r.random()**.5;x=.045*q*math.cos(a);z=.045*q*math.sin(a);L=r.uniform(.62,.86);w=tail*.10
        h.append(tb([(x*.4,1.36+b,-.775+z*.3),(x*.9,1.30+b,-.86+z),(x*1.6+w*.3,1.05+b,-.905+z*1.5),(x*1.9+w,1.34-L*.75+b,-.90+z*1.9-.03*abs(tail)),(x*1.2+w*1.5,1.34-L+b,-.885+z*1.5)],[.016,.018,.017,.015,.003],6))
    o.append((cat(*h),None,BLK,'hair','tail'))
    eye=[ball(T(Q(.145,.036),s*.080),(.0125,.017,.017)) for s in(1,-1)];o.append((cat(*eye),None,hx('08040a 08040a 0c060c 140a10 1c0e12 281418 3c2020 644038 a08070 e8dcd0 ffffff'),'gloss','heye'));no=[ball(T(Q(.548,.020),s*.047),(.010,.013,.016)) for s in(1,-1)];o.append((cat(*no),None,BLK,'x','nost'))
    # saddle pad, saddle, girth, stirrups (they sit on the real surface of the back)
    from scipy.spatial import cKDTree
    k_=(np.abs(v[:,2])<.60)&(v[:,1]>.7);V=v[k_];N=np.asarray(m.vertex_normals)[k_];
    def surf(z,th,off):
        """point on the barrel at angle th from the top"""
        th=np.atleast_1d(th);P=[];S=V[np.abs(V[:,2]-z)<.02];c0=np.array([0,1.16+b]);an=np.arctan2(S[:,0],S[:,1]-c0[1]);rr=np.hypot(S[:,0],S[:,1]-c0[1]);i=np.argsort(an);R=np.interp(th,an[i],_gf(rr[i],6,mode='nearest'));return np.stack([(R+off)*np.sin(th),c0[1]+(R+off)*np.cos(th),np.full(len(th),z)],1)
    def sheet(z0,z1,t0,t1,off,nz=34,nt=60,edge=0.):
        G=[];
        for i in range(nz):
            u=i/(nz-1);z=lp(z0,z1,u);e=(1-abs(2*u-1)**8);th=np.linspace(t0,t1,nt);G.append(surf(z,th*(1-edge*(1-e)),off))
        a=np.array(G);F=[]
        for i in range(nz-1):
            for j in range(nt-1):q=i*nt+j;F+=[[q,q+1,q+nt],[q+1,q+nt+1,q+nt]]
        a2=a.copy();w=trimesh.Trimesh(a.reshape(-1,3),np.array(F),process=False);return w
    o.append((sheet(-.40,.24,-1.62,1.62,.014,edge=.12),None,CLO,'cloth','pad'))
    fl_=[sheet(-.16,.14,s*.25,s*1.86,.034,edge=.25) for s in(1,-1)];sea=grid(lambda u,q:((lp(-1,1,q))*(.055+.105*math.sin(math.pi*min(1,.12+(1-u)*.80))**1.0),1.505+b+.085*(2*u-1.0)**2*(1.15 if u<.5 else .9)-.075*abs(lp(-1,1,q))**2.2+.0*u,lp(-.33,.19,u)),40,24)
    un=trimesh.Trimesh(sea.vertices-np.array([0,.045,0]),sea.faces,process=False);o.append((cat(*fl_),None,LEA,'gloss','flap'));o.append((cat(sea,un),None,LEA,'gloss','seat'))
    gi=surf(.07,np.linspace(1.5,2*np.pi-1.5,40)-0*np.pi,.0) if 0 else None
    S=V[np.abs(V[:,2]-.10)<.02] if 0 else v[(np.abs(v[:,2]-.10)<.02)&(v[:,1]>.7)];c0=np.array([0,1.16+b]);an=np.arctan2(S[:,0],-(S[:,1]-c0[1]));rr=np.hypot(S[:,0],S[:,1]-c0[1]);i=np.argsort(an);a_=np.linspace(-1.35,1.35,44);R=np.interp(a_,an[i],_gf(rr[i],5,mode='nearest'))+.010
    o.append((grid(lambda u,q:(float(np.interp(u,np.linspace(0,1,44),R*np.sin(a_))),float(np.interp(u,np.linspace(0,1,44),c0[1]-R*np.cos(a_))),lp(.06,.14,q)),44,5),None,LEA,'x','girth'))
    st=[]
    for s in(1,-1):
        p=surf(.03,[s*.55],.042)[0];e=surf(.03,[s*1.60],.050)[0]+np.array([s*(.02+.10*stir*(s>0)),-.10,.03*stir]);st.append(tb([p,lp(p,e,.5)+np.array([s*.012,0,0]),e],.010,6));w=np.linspace(0,2*np.pi,22);st.append(tb([e+np.array([0,-.075+.075*math.cos(q),.062*math.sin(q)*(1 if math.cos(q)>-.7 else 1.)]) for q in w],.0085,6));st.append(rbox(e[0]-.022,e[0]+.022,e[1]-.158,e[1]-.146,e[2]-.055,e[2]+.055,.005,2))
    o.append((cat(st[0],st[3]),None,LEA,'x','leath'));o.append((cat(st[1],st[2],st[4],st[5]),None,Q_ST,'gloss','iron'))
    br=[]
    for s in(1,-1):
        br+=[tb([T(Q(.0,.092),0),T(Q(.01,.05),s*.082),T(Q(.10,-.02),s*.090),T(Q(.36,-.03),s*.070),T(Q(.475,-.022),s*.056)],.0085,6),tb([T(Q(.055,.095),0),T(Q(.05,.05),s*.082),T(Q(.03,.0),s*.088)],.0085,6),tb([T(Q(.31,.082),0),T(Q(.32,.045),s*.066),T(Q(.34,-.035),s*.072),T(Q(.34,-.09),s*.02)],.0095,6)]
        a=T(Q(.475,-.022),s*.060);w=np.array([s*.075,1.50+b,.27]);br.append(tb([a,lp(np.array(a),w,.5)+np.array([s*.05,-.10*rein,0]),w],.0075,6))
    o.append((cat(*br),None,LEA,'x','bridle'));o.append((cat(*[ball(T(Q(.475,-.022),s*.062),(.008,.020,.020)) for s in(1,-1)]),None,Q_ST,'gloss','bit'))
    return o,I
Q_ST=Q['steel']
_r0=render
