"""beads, crystals, the stone, plates and food. ray traced"""
import sys;sys.path.insert(0,'/home/claude/px/vid/battery')
from rend import *
from trimesh.creation import icosphere,cylinder,cone
from scipy.spatial.transform import Rotation as Q
A='/home/claude/px/vid/lunchdate/a/';T='/home/claude/px/vid/lunchdate/t/'
def tr(m,R=np.eye(3),p=(0,0,0),s=1.):
    q=trimesh.Trimesh(np.asarray(m.vertices)*np.array(s)@R.T+np.array(p,float),m.faces,process=False)
    if np.linalg.det(R)*np.prod(np.broadcast_to(s,3))<0:q.invert()
    return q
cat=lambda L:trimesh.util.concatenate(L)
WH=hx('3a4684 5a6cae 8496cc aebce2 d2dcf0 e8eef8 f8faff ffffff ffffff')
GN=hx('04220e 0a3c16 126022 1e8a2c 38b23a 66d24c 9cea6e d0fa9e f4ffdc')
CRY=hx('3a1c08 6a3a10 9a601c c48a30 e0b04e f2d078 fce8a8 fff8dc ffffff')
STO=hx('1e0e08 3e2010 643a18 8e5a24 b47e38 d2a254 eac47c f8e2b0 fff8e4')
CER=hx('30406a 5468 '.strip() and '303c6a 56648e 8290b4 aab6d0 ccd4e4 e4e8f0 f4f4f4 fffefa ffffff')
def rR(r):return Q.random(random_state=int(r.integers(1<<30))).as_matrix()
def octa(a=1.,c=1.25):
    V=np.array([(a,0,0),(0,0,a),(-a,0,0),(0,0,-a),(0,c,0),(0,-c,0)],float);F=np.array([(0,4,1),(1,4,2),(2,4,3),(3,4,0),(1,5,0),(2,5,1),(3,5,2),(0,5,3)]);m=trimesh.Trimesh(V[F].reshape(-1,3),np.arange(24).reshape(-1,3),process=False);m.fix_normals();return m
def spike():
    M=[icosphere(3,.62)];g=(1+5**.5)/2;D=[(0,s*1,q*g) for s in(-1,1) for q in(-1,1)];D+=[(a,c,b) for b,a,c in [(d[0],d[1],d[2]) for d in D]]+[(d[2],d[0],d[1]) for d in D]
    D=np.array([(0,1,g),(0,-1,g),(0,1,-g),(0,-1,-g),(1,g,0),(-1,g,0),(1,-g,0),(-1,-g,0),(g,0,1),(-g,0,1),(g,0,-1),(-g,0,-1)],float);D/=np.linalg.norm(D,axis=1)[:,None]
    for d in D:c=cone(.23,.52,sections=14);R=Q.align_vectors([d],[[0,0,1]])[0].as_matrix();M.append(tr(c,R,d*.50))
    return cat(M)
SPK=spike();BALL=icosphere(4,.80)
def rnd(P,R,px,ext=2.1,aon=16,**k):d=scene(P,R,np.zeros(3),ext,px,px,aol=.35,aon=aon,**k);return d['im'],d['m']
def rots(P,px,n,ext=2.1,ax='zyx',**k):return [rnd(P,Q.from_euler('xyz',[25+12*math.sin(6.28*i/n),18*math.cos(6.28*i/n),360*i/n],degrees=True).as_matrix(),px,ext,**k) for i in range(n)]
def cluster(n,seed,R0,a0,a1,squash=1.):
    r=np.random.default_rng(seed);L=[]
    if n>4:L.append(icosphere(3,R0*.93))
    g=(5**.5-1)*math.pi
    for i in range(n):
        y=1-2*(i+.5)/n;t=i*g+r.uniform(-.3,.3);d=np.array([math.sqrt(max(0,1-y*y))*math.cos(t),y,math.sqrt(max(0,1-y*y))*math.sin(t)]);a=r.uniform(a0,a1);L.append(tr(octa(),rR(r),d*R0*r.uniform(.86,1.1)*(n>1),a))
    m=cat(L);return trimesh.Trimesh(np.asarray(m.vertices)*np.array([1,squash,1]),m.faces,process=False)
def go(which):
    if 'bead' in which:
        o={}
        for px in(76,40,26,18):o['ca',px]=rots([(BALL,WH,.9)],px,1);o['ox',px]=rots([(SPK,GN,.5)],px,12 if px<76 else 16)
        pr=[(tr(icosphere(4,.62),p=(-.56,0,0)),WH,.9),(tr(SPK,p=(.52,0,0),s=.74),GN,.5)]
        for px in(100,54,36,24):o['pr',px]=rots(pr,px,12 if px<100 else 8,2.6)
        for j,(n,R0,a0,a1) in enumerate(((1,0,.95,.95),(4,.42,.5,.62),(11,.52,.34,.5),(26,.62,.26,.42))):
            for px in(90,44,26):o['cr',j,px]=rots([(cluster(n,3+j,R0,a0,a1),CRY,.7)],px,6,2.2)
        o['ca',130]=[scene([(BALL,WH,.9)],np.eye(3),np.zeros(3),2.1,130,130,aol=.35,aon=16,edge=.3)];o['ca',130]=[(d['im'],d['m']) for d in o['ca',130]];o['ox',130]=rots([(SPK,GN,.5)],130,16,edge=.05);o['cr',2,200]=rots([(cluster(11,5,.52,.34,.5),CRY,.7)],200,6,2.2)
        pickle.dump(o,open(A+'bead.pkl','wb'));show([o['ca',76][0],o['ox',76][0],o['ox',76][3],o['pr',100][1],o['cr',0,90][0],o['cr',1,90][0],o['cr',2,90][0],o['cr',3,90][0]]+[o[k][0] for k in(('ca',40),('ox',40),('ca',26),('ox',26),('ca',18),('ox',18),('pr',36),('cr',2,26))],T+'bead.png')
    if 'stone' in which:
        m=cluster(80,11,.66,.20,.40,.86);r=np.random.default_rng(4)
        def tx(i,X,N,v):n=vn(X,3.,5);return v+.07*n-.10*(vn(X,9.,7)>1.1),STO
        o=[rnd([(m,STO,.45)],Q.from_euler('xyz',[24+(8*math.sin(i)),i*8,-i*30],degrees=True).as_matrix(),px,2.35,tex=tx) for px in(74,) for i in range(12)];b=[rnd([(m,STO,.45)],Q.from_euler('xyz',[24,-6+i*3,i*1.2],degrees=True).as_matrix(),210,2.35,tex=tx,aon=20) for i in range(6)]
        pickle.dump(dict(s=o,b=b),open(A+'stone.pkl','wb'));show([b[0],o[0],o[1],o[2],o[6]],T+'stone.png')
R=nview(0,30)
def shot(P,tex,w,h,ppm,c=(0,.2,0),aon=22,R=R,edge=.09):d=scene(P,R,c,h/ppm,w,h,aol=.7,aon=aon,tex=tex,line=(22,14,24),edge=edge);return d['im'],d['m']
def plate():return tr(rev([(1e-4,.10),(1.55,.10),(1.72,.14),(2.0,.30),(2.42,.40),(2.46,.37),(2.42,.33),(2.0,.20),(1.72,.03),(1.5,0),(1e-4,0)],110),rx(-90))
CORAL=hx('5a1420 8a2430 b83c40 dc5c54 f28470 fcb09a')
def platecol(X,v,b):
    im=pal(v+.08,CER,b);r=np.hypot(X[...,0],X[...,2]);k=(np.abs(r-2.30)<.07)|(np.abs(r-2.02)<.025);z=pal(v,CORAL,b);im[k]=z[k];return im
def leaf(L=1.,W=.42,bend=.5,cur=.5,n=22,k=12):
    V=[];F=[]
    for i in range(n+1):
        u=i/n;w=W*math.sin(math.pi*min(1,u*1.02))**.62*(1.12-.55*u);x=u*L;y=bend*math.sin(u*2.6)*L*.4
        for j in range(k+1):s=2*j/k-1;V.append((x,y+cur*w*s*s+.035*math.sin(u*21+s*4)*abs(s),w*s))
    for i in range(n):
        for j in range(k):a=i*(k+1)+j;F+=[(a,a+1,a+k+1),(a+1,a+k+2,a+k+1)]
    V=np.array(V);F=np.array(F);m=len(V);V2=np.concatenate([V,V-np.array([0,.012,0])]);F2=np.concatenate([F,F[:,::-1]+m]);t=trimesh.Trimesh(V2,F2,process=False);return t,V
LEAF=hx('04180a 0a3014 124c1c 1c6c26 309034 56b248 8cd06c c8eca4 f0fcdc')
NUT=hx('241006 4a220c 743a14 9c5820 c07c34 d8a056 ecc488 fae4bc fffaea')
TEA=hx('3a0a04 6a1a06 9c300a c84e10 e87a1c f8a83c fed478 fff0bc')
CLR=hx('2a5a6a 4a8492 78acb6 a6ccd2 ccE4e6 e6f4f4 fafefe ffffff'.lower())
def almond(r):
    m=icosphere(3);v=np.asarray(m.vertices).copy();t=v[:,0];w=.62*np.clip(1-.35*t,0,2);v[:,1]*=.36*w/.62;v[:,2]*=w;v[:,0]*=1.0+.18*(t>0)*t**3;return trimesh.Trimesh(v,m.faces,process=False)
def food(which):
    g=np.random.default_rng(5);LV=[]
    def addleaf(P,K,p,yaw,pit,L,W,rl=0,bend=.5):
        m,_=leaf(L,W,bend);RR=Q.from_euler('yzx',[yaw,pit,rl],degrees=True).as_matrix();P.append((tr(m,RR,p),LEAF,.35));K.append(('leaf',RR,np.array(p,float),L,W))
    def tex(K):
        def f(i,X,N,v):
            k=K[i];b=bb(*v.shape)
            if k=='plate':return v,platecol(X,v,b)
            if isinstance(k,tuple) and k[0]=='leaf':
                q=(X-k[2])@k[1];x,z=q[...,0]/k[3],q[...,2]/k[4];vv=v*1.05+.03+.04*vn(X,7,3);mid=np.abs(z)<.05*(1.4-x);sv=(np.abs(((x*7-np.abs(z)*1.8)%1)-.5)<.085)&(np.abs(z)>.05);vv=np.where(sv,vv+.15,vv);vv=np.where(mid,vv+.30,vv);return vv,LEAF
            if isinstance(k,tuple) and k[0]=='nut':
                q=(X-k[2])@k[1];return v+.05*vn(X,8,3)+.10*np.sin(np.arctan2(q[...,1],q[...,2])*11+q[...,0]*3)*.8-.04,NUT
            if k=='stem':return v+.12,LEAF
            if k=='tea':return v*.75+.22+.05*vn(X,3,2),TEA
            if k=='top':return .74-.10*(X[...,0]>0)+.04*vn(X,4,2)+.0*v,TEA
            if k=='bread':
                n=vn(X,5,3);n2=vn(X,2.4,8);im=pal(v+.05*n+.06,hx('6a3a14 9a6424 c8924a e4bc78 f4dca8 fcf0d0 fffaea'),b);s=(n2>.75)&(N[...,1]>.3);z=pal(v*.75+.05*n,hx('3a1a0a 6a3412 94541e bc7c34 dca860'),b);im[s]=z[s];return v,im
            if k=='chick':
                n=vn(X,4,3);im=pal(v+.05*n,hx('4a1e08 7a3c10 aa641e d08e3a ecb866 fadc9c fff4d4'),b);s=(np.abs(((X[...,0]*.8+X[...,2]*.7)*2.6)%1-.5)<.13)&(N[...,1]>.35);z=pal(v*.55,hx('1a0806 3a160a 62280e 8a4418'),b);im[s]=z[s];return v,im
            if k=='salt':return v+.06,hx('8a94b0 b4bcd0 d4dae6 eceff4 fafafa ffffff')
            return None
        return f
    o={}
    P,K=[(plate(),CER,.35)],['plate'];o['plate']=shot(P,tex(K),190,130,37)                                     # empty side plate
    P,K=[(plate(),CER,.35)],['plate']                                                                             # lunch
    for i in range(17):
        a=g.uniform(0,6.28);r=g.uniform(0,.8);addleaf(P,K,(-.75+r*math.cos(a)*.8,.18+.022*i,-.15+r*math.sin(a)),g.uniform(0,360),g.uniform(4,34),g.uniform(.8,1.15),g.uniform(.30,.42),g.uniform(-25,25))
    m=icosphere(4);v=np.asarray(m.vertices);p=np.sign(v)*np.abs(v)**.8
    for x,z,yw in((.95,-.35,20),(1.0,.45,-12)):RR=Q.from_euler('y',yw,degrees=True).as_matrix();P.append((trimesh.Trimesh(p*np.array([.78,.24,.34])@RR.T+[x,.36,z],m.faces,process=False),CER,.3));K.append('chick')
    for i in range(9):
        RR=rR(g);RR=Q.from_euler('yxz',[g.uniform(0,360),g.uniform(-30,30),g.uniform(-20,20)],degrees=True).as_matrix();c=(-.75+g.uniform(-.75,.75),.62+g.uniform(-.05,.12),-.05+g.uniform(-.5,.7));P.append((tr(almond(g),RR,c,.21),NUT,.35));K.append(('nut',RR,np.array(c)))
    o['lunch']=shot(P,tex(K),240,160,45,(0,.3,0))
    P,K=[],[]
    for i,(yw,L,W) in enumerate(((58,1.25,.46),(122,1.25,.46),(90,1.45,.54),(28,1.15,.44),(152,1.15,.44),(74,1.0,.44),(108,1.05,.46),(42,.85,.40),(138,.85,.40),(90,.80,.40))):
        t=math.radians(yw);d0=.42;addleaf(P,K,(d0*math.cos(t),.05+.075*i,-d0*math.sin(t)),yw,6,L,W,(i%3-1)*7,.30);P.append((cylinder(.045,segment=[(0,.04+.05*i,.75),(d0*1.1*math.cos(t),.06+.075*i,-d0*1.1*math.sin(t))],sections=10),LEAF,.4));K.append('stem')
    P.append((tr(cylinder(.17,.16,sections=24),rx(0),(0,.28,.42)),CORAL,.4));K.append('band')
    o['spinach']=shot(P,tex(K),210,170,62,(0,.42,-.45),R=nview(0,58),edge=.03)
    P,K=[],[]
    for i in range(30):
        l=0 if i<16 else 1 if i<26 else 2;a=g.uniform(0,6.28);r=(1.25,.8,.35)[l]*g.uniform(.1,1)**.5;RR=Q.from_euler('yxz',[g.uniform(0,360),g.uniform(-22,22),g.uniform(-18,18)],degrees=True).as_matrix();c=(r*math.cos(a),.14+.25*l,r*.75*math.sin(a));P.append((tr(almond(g),RR,c,.40),NUT,.4));K.append(('nut',RR,np.array(c)))
    o['nuts']=shot(P,tex(K),200,130,62,(0,.25,0),edge=.03)
    y=lambda pr:tr(rev(pr,100),rx(-90))
    P,K=[(tr(plate(),s=.44),CER,.3)],['plate0'];cu=[(1e-4,.10),(.40,.10),(.46,.16),(.44,.42),(.50,.80),(.56,1.0)]
    P+=[(y(cu),TEA,1.),(y([(1e-4,.985),(.55,.985)]),TEA,.2),(y([(.56,1.0),(.62,1.22),(.60,1.23),(.55,1.0)]),CLR,.9)];K+=['tea','top','gl'];o['tea']=shot(P,tex(K),130,130,62,(0,.55,0))
    # salt shaker: clear body with salt, steel cap (upright, own frames tipped in 2-D)
    P=[(y([(1e-4,0),(.42,0),(.46,.05),(.40,.72)]),CER,.6),(y([(.40,.72),(.385,1.02),(.38,1.02)]),CLR,1.),(y([(.42,1.0),(.43,1.12),(.36,1.34),(.20,1.46),(1e-4,1.49)]),hx('1a2034 3a4460 6a7694 9aa6c0 c8d0e0 eef2f8 ffffff'),1.)];K=['salt','gl','cap'];sm=[]
    for k in range(7):
        a=2*math.pi*k/6;p=(.17*math.cos(a)*(k<6),1.45-.04*(k<6),.17*math.sin(a)*(k<6));P.append((icosphere(2,.032).apply_translation(p),hx('0a0c18 14182a'),0.));K.append('h')
    d=scene(P,nview(0,24),(0,.74,0),170/92.,130,170,aol=.4,aon=22,tex=tex(K),line=(20,22,44),edge=.02);o['salt']=(d['im'],d['m'])
    # big measuring jug, empty ; water painted live: we also store its inner region
    P=[(y([(1e-4,0),(.78,0),(.84,.05),(.92,2.0),(.95,2.05),(.89,2.05),(.86,2.0)]),CLR,.8)];t=np.linspace(-1.35,1.35,20);hp=np.stack([.86+.62*np.cos(t),1.05+.62*np.sin(t),0*t],1);M=[]
    for a_,b_ in zip(hp[:-1],hp[1:]):c=cylinder(.085,segment=[a_,b_+(b_-a_)*.2],sections=14);M.append(c)
    P.append((cat(M),CLR,.8));d=scene(P,nview(0,16),(.25,1.02,0),230/78.,230,230,aol=.4,aon=20,tex=None,line=(20,40,60),edge=.02);X=d['X'];o['jug']=(d['im'],d['m']);o['jugy']=np.where(d['pid']==0,X[...,1],-9).astype('f4');o['jugx']=X[...,0].astype('f4')
    pickle.dump(o,open(A+'food.pkl','wb'));show([o[k] for k in('plate','lunch','spinach','nuts','tea','salt','jug')],T+'food.png',k=1,bg=(150,200,180))
if __name__=='__main__':
    go(sys.argv[1:])
    if 'food' in sys.argv:food(0)
