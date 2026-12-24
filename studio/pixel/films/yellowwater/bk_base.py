"""base of the brain seen from below, with the ring of arteries laid on the real surface"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O,time
from scipy.ndimage import minimum_filter,gaussian_filter1d
from scipy.interpolate import CubicSpline
OUT='/home/claude/px/vid/yellowwater/a/'
BB=[(n,m) for n,m in load('hra/brain.glb') if 'atrium' not in n.lower()]
O._C['brain']=BB
CORT=re.compile('gyrus|pole|lobule|operculum|cuneus|planum|chiasm|olfactory|insul|tract|cerebell|pons|medulla|olive|peduncle|white|HTH|gyri|region|limen')
# ---- height of the under-surface: y as a function of x,z (orthographic cast from below)
R=nview(0,-90);c0=np.array([0,.80,0.])
V=[];F=[];o=0
for n,m in BB:V.append(np.asarray(m.vertices));F.append(np.asarray(m.faces)+o);o+=len(V[-1])
ALL=trimesh.Trimesh(np.concatenate(V),np.concatenate(F),process=False)
if os.path.exists(OUT+'hgt.npy'):HG=np.load(OUT+'hgt.npy')
else:
    I,t,N,P=cast(ALL,R,c0,.20,400,400);X=P@R+c0;HG=np.where(t>=0,X[...,1],.86);np.save(OUT+'hgt.npy',HG)
def hy(x,z):
    i=np.clip(((.10-np.asarray(z))/.2*400).astype(int),0,399);j=np.clip(((np.asarray(x)+.10)/.2*400).astype(int),0,399);return HG[i,j]
def tube(p,r,ns=14):
    p=np.asarray(p,float);n=len(p);r=np.broadcast_to(np.asarray(r,float),(n,));T=np.gradient(p,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-12;u=np.array([0,1.,0]);a=np.cross(T,u);a/=np.linalg.norm(a,axis=1)[:,None]+1e-9
    for i in range(1,n):
        if a[i]@a[i-1]<0:a[i]=-a[i]
    b=np.cross(T,a);th=np.linspace(0,2*np.pi,ns,endpoint=False);V=(p[:,None]+r[:,None,None]*(a[:,None]*np.cos(th)[None,:,None]+b[:,None]*np.sin(th)[None,:,None])).reshape(-1,3);F=[]
    for j in range(n-1):
        for i in range(ns):A,B=j*ns+i,j*ns+(i+1)%ns;F+=[(A,B,A+ns),(B,B+ns,A+ns)]
    k=len(V);V=np.concatenate([V,p[[0,-1]]]);F+=[(k,(i+1)%ns,i) for i in range(ns)]+[(k+1,(n-1)*ns+i,(n-1)*ns+(i+1)%ns) for i in range(ns)]
    m=trimesh.Trimesh(V,np.array(F),process=False);m.fix_normals();return m
def lay(xz,r0,r1,lift=.6,sm=5,n=70,y=None):
    q=np.array(xz,float);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))];u=np.linspace(0,s[-1],n);xz_=CubicSpline(s,q)(u);r=np.linspace(r0,r1,n);h=gaussian_filter1d(np.minimum(hy(xz_[:,0],xz_[:,1]),.822),sm,mode='nearest')-r*lift
    if y is not None:h=np.minimum(h,np.interp(u/s[-1],[a for a,_ in y],[b for _,b in y]))
    return np.stack([xz_[:,0],h,xz_[:,1]],1),r
LU=[]
def arteries():
    A=[];PT={}
    def add(k,xz,r0,r1,**kw):p,r=lay(xz,r0,r1,**kw);PT[k]=p;A.append(tube(p,r));return p
    RY=.8085                                             # the ring hangs just under the hypothalamus
    for s in(-1,1):
        g=lambda L:[(s*x,z) for x,z in L]
        add('vert%d'%s,g([(.0125,-.016),(.0095,-.010),(.0055,-.0035),(0,.0030)]),.00165,.0017)
        add('pica%d'%s,g([(.0095,-.010),(.016,-.012),(.021,-.020),(.022,-.030)]),.0009,.0005)
        add('aica%d'%s,g([(.0005,.0065),(.009,.0055),(.018,.0005),(.028,-.005),(.036,-.012)]),.0009,.0005)
        add('sca%d'%s,g([(.0005,.0118),(.008,.0125),(.017,.008),(.024,.001)]),.0009,.0006,y=[(0,.8055),(1,.81)])
        add('pca%d'%s,g([(.0003,.0142),(.006,.0158),(.0125,.0128),(.0195,.0060),(.0245,-.004),(.026,-.016),(.022,-.030),(.0165,-.046),(.0125,-.060)]),.0014,.0007,y=[(0,.8055),(.12,.8065),(.25,.808)],n=110)
        add('ica%d'%s,g([(.0124,.0205),(.0126,.0222),(.0128,.0245)]),.0024,.0021,y=[(0,.8000),(.5,.8045),(1,RY-.001)],n=30)
        add('mca%d'%s,g([(.0126,.0242),(.019,.0275),(.026,.0290),(.033,.0305),(.041,.0330)]),.0019,.0013,y=[(0,RY-.001),(.4,.8065),(1,.80)])
        add('aca%d'%s,g([(.0126,.0242),(.0085,.0295),(.0035,.0355),(.0021,.0430),(.0019,.054),(.0021,.066),(.0025,.078)]),.0014,.0009,y=[(0,RY-.001),(.25,.8075),(.4,.8075),(.6,.811),(1,.825)])
        add('pcom%d'%s,g([(.0126,.0222),(.0119,.0185),(.0112,.0138)]),.0010,.0009,y=[(0,.8050),(1,.8060)],n=30)
    add('bas',[(0,.0025),(.0004,.0060),(-.0003,.0100),(0,.0148)],.0020,.0019,y=[(0,.80),(.6,.80),(1,.8040)])
    add('acom',[(-.0033,.0358),(0,.0362),(.0033,.0358)],.0010,.0010,y=[(0,.8073),(1,.8073)],n=16)
    # twigs over the under-surface of the lobes
    g_=np.random.default_rng(7)
    for s in(-1,1):
        for x,z,a,l in((.030,.036,1.2,.030),(.020,.030,1.45,.030),(.040,.012,-.6,.026),(.030,.0,-1.5,.03),(.024,-.030,-.7,.024),(.018,-.050,-.5,.024),(.012,-.022,-1.2,.022),(.034,-.012,-1.6,.03)):
            p=[(x,z)]
            for i in range(5):a+=g_.normal(0,.30);p.append((p[-1][0]+math.cos(a)*l/5,p[-1][1]+math.sin(a)*l/5))
            try:add('tw%d%.3f%.3f'%(s,x,z),[(s*q[0],q[1]) for q in p],.0006,.0003,lift=.5,sm=2,n=40)
            except Exception as e:print(e)
    for k in('vert-1','vert1','ica-1','ica1'):               # cut ends: a dark opening
        p=PT[k];r={'v':.00165,'i':.0024}[k[0]];T=p[0]-p[2];T/=np.linalg.norm(T);LU.append(tube(np.stack([p[0]-T*.0004,p[0]+T*.00012]),r*.66))
    return A,PT
import math
DOME=np.array([.0180,.8005,.0172]);NECK=np.array([.0134,.8045,.0206]);DR=.0036
def sac(k=1.,bleb=1.):
    """berry: narrow neck on the carotid just where the posterior communicating branch leaves"""
    s=trimesh.creation.icosphere(5,1.);v=s.vertices;c=NECK+(DOME-NECK)*k;ax=(DOME-NECK)/np.linalg.norm(DOME-NECK);d=v@ax;r=DR*k*(1+.06*np.sin(v[:,0]*4+v[:,1]*3)+.05*np.sin(v[:,2]*6));bd=ax*.75+np.array([.55,-.35,-.1]);bd/=np.linalg.norm(bd);r=r+DR*.34*bleb*np.exp(-((v@bd-1)/.12)**2)*k
    p=c+v*r[:,None];nk=tube(np.linspace(NECK-ax*.0012,c-ax*DR*.6*k,12),np.interp(np.linspace(0,1,12),[0,.45,1],[.0020,.0013,.0021])*(.55+.45*k));return trimesh.util.concatenate([trimesh.Trimesh(p,s.faces,process=False),nk]),c+bd*DR*1.3*k
A_,PT=arteries()
STEM=hx('2a1620 4c2c34 74484a 9a6a62 bc8c7c d6ac96 e8c8ae f4dfc8 fbf0e0 fffaf2 ffffff')
LUMP=hx('080106 12030a 1e0610 2c0a16 3a0e1c 4a1424 5a1a2c 5a1a2c 5a1a2c 5a1a2c 5a1a2c')
ART=hx('24060c 460c14 74161c a0242a c43a38 de5a4e ee806c f8a88e fdcbb2 ffe6d6 ffffff');SAC=hx('2c0410 5a0a1a 8c1424 b82434 dc4040 f0665a fa9280 ffbca8 ffdece fff2ea ffffff')
CB=hx('2a1418 4c2628 74403c 98604f b8806a d09f84 e4bea2 f2d6be fbeadA fff6ee ffffff')
def layers(k=1.,bleb=1.):
    O._C['ART']=[('ART%d'%i,m) for i,m in enumerate(A_)];s,tip=sac(k,bleb);O._C['SAC']=[('SAC',s)]
    return [('brain','cerebell|hindbrain','%s'%'x','brain')] ,tip
def shot(ext,cen,yaw=0,pitch=-90,roll=0,k=1.,bleb=1.,aon=18,sacon=True,**kw):
    O._C['ART']=[('ART%d'%i,m) for i,m in enumerate(A_)];s,tip=sac(k,bleb);O._C['SAC']=[('SAC',s)]
    L=[('brain','cerebell|hindbrain',CB,'brain'),('brain','pons|medulla|olive|peduncle|midbrain|mammill|HTH|hypothal|nigra',STEM,'brain'),('brain','chiasm|olfactory_tract|optic_tract',hx('4a3420 74563a 9c7c54 c0a274 d8c096 e8d6b2 f4e8cc fcf6e2 fffdf4 ffffff ffffff'),'smooth'),('brain','^(?!.*(cerebell|hindbrain|pons|medulla|olive|peduncle|midbrain|mammill|HTH|hypothal|nigra|chiasm|olfactory_tract|optic_tract|olfactory_bulb)).*$','brain','brain'),('ART','.',ART,'wet')]
    O._C['LU']=[('LU',m) for m in LU];L.append(('LU','.',LUMP,'x'))
    if sacon:L.append(('SAC','.',SAC,'wet'))
    d=sprite(L,w=300,h=520,ext=ext,cen=cen,yaw=yaw,pitch=pitch,roll=roll,aon=aon,**kw);nm=np.array(d['names']+['']);pid=nm[d['pid']];kind=np.zeros(pid.shape,np.uint8);kind[np.char.startswith(pid,'ART')]=1;kind[pid=='SAC']=2
    # cerebellum: fine leaves
    P=d['P'];cb=np.char.find(pid,'cerebell')>=0;cb|=np.char.find(pid,'hindbrain')>=0;x,y,z=P[...,0],P[...,1],P[...,2];rr=np.hypot(np.abs(x)-.004,(z-.030)*1.0)+.0012*np.sin(np.abs(x)*260);w=np.sin(rr*2*np.pi/.0030);im=d['im'];q=cb&(w>.62);im[q]=(im[q]*np.array([.60,.52,.56])).astype(np.uint8);q=cb&(w<-.75);im[q]=np.minimum(255,im[q].astype(int)+14).astype(np.uint8)
    e=dict(cb=cb,im=d['im'],m=d['m'],kind=kind,P=d['P'],view=d['view'],tip=d['pix'](tip),dome=d['pix'](NECK+(DOME-NECK)*k),neck=d['pix'](NECK),PT={a:np.stack(d['pix'](b),-1) for a,b in PT.items()});return e

HB=np.concatenate([np.asarray(m.vertices) for n,m in BB]);BC=(HB.min(0)+HB.max(0))/2;BT=np.array([0,.800,-.068])
def field():
    """how far blood has to creep from the tear: easy along the pools and furrows, hard over the crowns"""
    import heapq
    n=200;xs=(np.arange(n)+.5)/n*.2-.1;zs=.1-(np.arange(n)+.5)/n*.2;h=hy(xs[None],zs[:,None]);g=gaussian_filter(h,5);hi=np.clip((h-g)/.004,-1,1);inn=h<.859;cost=np.clip(1.25-1.0*hi,.22,3.)+.0;r=np.hypot(xs[None],zs[:,None]-.012);cost*=1+np.clip((r-.030)/.035,0,2);cost=np.where(inn,cost,3.)
    D=np.full((n,n),1e9);i,j=int((.1-DOME[2])/.2*n),int((DOME[0]+.1)/.2*n);D[i,j]=0;Q=[(0.,i,j)]
    while Q:
        d,i,j=heapq.heappop(Q)
        if d>D[i,j]:continue
        for a,b,w in((1,0,1),(-1,0,1),(0,1,1),(0,-1,1),(1,1,1.414),(1,-1,1.414),(-1,1,1.414),(-1,-1,1.414)):
            u,v=i+a,j+b
            if 0<=u<n and 0<=v<n:
                e=d+w*.5*(cost[i,j]+cost[u,v])
                if e<D[u,v]:D[u,v]=e;heapq.heappush(Q,(e,u,v))
    D*=.001;print('field',np.percentile(D,[10,50,90]));return gaussian_filter(D,.6)
if __name__=='__main__':
    t0=time.time();w=sys.argv[1:];sv=lambda n,o:pickle.dump(o,open(OUT+n+'.pkl','wb'))
    if 'field' in w:np.save(OUT+'field.npy',field())
    if 'still' in w:
        a=shot(.235,(0,.80,-.004),aon=22);b=shot(.075,(.008,.80,.020));sv('base',a);sv('mid',b);show([a,b],OUT+'../v/base.png',k=2)
    if 'close' in w:
        o=[shot(.034,(.0145,.80,.0200),pitch=-72,yaw=-12,k=k,aon=16) for k in(.96,1.0,1.04,1.08)];sv('close',o);print(o[0]['tip'],o[0]['dome'],o[0]['neck']);show(o,OUT+'../v/close.png',k=1)
    if 'tilt' in w:
        import geope as G
        o=[];hj=HJ=hx('06180e 0c2c1a 144428 1e5e36 2c7a48 429660 66b080 90c8a2 bcdec4 e2f2e4 ffffff')
        O._C['HS']=[('VH_F_skin',trimesh.Trimesh((G.hijab(np.asarray(load('hra/skinf.glb')[0][1].vertices),'VH_F_skin')-BT)/1.12+BC,load('hra/skinf.glb')[0][1].faces[np.asarray(load('hra/skinf.glb')[0][1].vertices)[load('hra/skinf.glb')[0][1].faces][:,:,1].min(1)>.60],process=False))];h=load('hra/hijab.glb')[0][1];O._C['HH']=[('hijab',trimesh.Trimesh((G.hijab(np.asarray(h.vertices),'hijab')-BT)/1.12+BC,h.faces,process=False))]
        for i in range(12):
            u=i/11;p=-90*u*u*(3-2*u);c=(0,.80+.012*(1-u),-.004*u);e=.27-.035*u;b=shot(e,c,pitch=p,aon=9);g=None
            if i<7:
                q=sprite([('HS','.','skin','skin'),('HH','.',hj,'x')],w=300,h=520,ext=e,cen=c,pitch=p,yaw=0,aon=6);g=dict(im=q['im'],m=q['m'])
            o.append(dict(im=b['im'],m=b['m'],kind=b['kind'],g=g));print(i,time.time()-t0,flush=True)
        sv('tilt',o);show(o[::3],OUT+'../v/tilt.png',k=1);show([x['g'] for x in o[:7:2]],OUT+'../v/tiltg.png',k=1)
    print(time.time()-t0)
