"""olive clinic room with one door: the toilet. plus toilet and paper roll, horse, clock"""
from her_geo import *
OUT='/home/claude/px/vid/horsetail/'
FLR=-.93;Z0=-.95
PK=dict(w=hx('10180a 1c2a10 2a3e18 3c5422 506c30 688642 82a058 9eb876 bcd09a dae6c2 f6faea'),d=hx('0c1c18 142e26 1e4436 2a5c48 38765c 4c9074 68aa90 8ac4ac aedcc8 d4f0e4 ffffff'),
 cr=hx('4a3a24 6e5838 92784e b69a68 d2ba88 e6d4aa f2e6c8 faf4e2 ffffff ffffff ffffff'),fl=hx('1e1410 32201a 482e24 603e30 7a5240 946854 ae826c c69e88 dcbca8 eed8ca fff6ee'),
 do=hx('2a0e06 48190a 682812 88391c a84e2a c4683e d88658 e8a67c f4c6a4 fce4d0 ffffff'),st=hx('1a2034 2a3350 3d496c 536286 6c7c9e 8898b4 a6b4ca c4cfde dfe6ee f3f6fa ffffff'),
 ch=hx('3a1004 5c1c06 84300a ac4a10 d0681c ec8a32 fcaa54 ffc880 ffe0b0 fff2dc ffffff'),gl=hx('2a2418 40382a 5a5040 766a56 92866e b0a48a cac0a8 e0d8c4 f2ecde ffffff ffffff'),
 tl=hx('0a2424 103a38 18524e 226c66 30887e 48a498 6abeb0 92d6c8 bae8dc e0f6f0 ffffff'),wh=hx('30465a 4a6276 6a8292 8ea4b0 aec0c8 c8d6da dce6e8 ecf2f2 f8fbfa ffffff ffffff'))
SEATY=None
D0,D1,DT=-.12,.60,1.06
def P_room(seat,cx,cz,yawc):
    P=[];a=lambda m,p,s,n:P.append((m,None,PK[p],s,n))
    a(BX(-3,3,FLR-.1,FLR,-1.2,4.),'fl','floor','floor')
    a(cat(BX(-3,D0,.02,2.4,Z0-.1,Z0),BX(D1,3,.02,2.4,Z0-.1,Z0),BX(D0,D1,DT,2.4,Z0-.1,Z0)),'w','wall','wall');a(cat(BX(-3,D0,FLR,.02,Z0-.1,Z0+.015),BX(D1,3,FLR,.02,Z0-.1,Z0+.015)),'d','wall','dado')
    a(cat(BX(-3,D0-.06,-.01,.045,Z0,Z0+.04),BX(D1+.06,3,-.01,.045,Z0,Z0+.04),BX(-3,D0-.06,FLR,FLR+.1,Z0,Z0+.03),BX(D1+.06,3,FLR,FLR+.1,Z0,Z0+.03)),'cr','x','rail')
    a(cat(BX(D0-.07,D0,FLR,DT+.07,Z0-.1,Z0+.05),BX(D1,D1+.07,FLR,DT+.07,Z0-.1,Z0+.05),BX(D0-.07,D1+.07,DT,DT+.07,Z0-.1,Z0+.05)),'cr','x','dfr')
    g0,g1,h0,h1=D0+.13,D1-.13,.12,.90
    a(cat(BX(D0,g0,FLR,DT,Z0-.05,Z0-.01),BX(g1,D1,FLR,DT,Z0-.05,Z0-.01),BX(g0,g1,FLR,h0,Z0-.05,Z0-.01),BX(g0,g1,h1,DT,Z0-.05,Z0-.01),rbox(D0+.13,D1-.13,FLR+.16,-.10,Z0-.03,Z0+.008,.01,3)),'do','wood','door')
    a(BX(g0,g1,h0,h1,Z0-.04,Z0-.03),'gl','flatc','glass')
    a(cat(cyl((D0+.07,-.0,Z0+.03),(D0+.17,-.0,Z0+.03),.014),cyl((D0+.075,0,Z0-.01),(D0+.075,0,Z0+.03),.013),BX(D0+.045,D0+.105,-.08,.08,Z0-.01,Z0)),'st','gloss','handle')
    # framed coat hook rail and a plant on the left
    a(cat(rbox(-.92,-.36,.62,.68,Z0,Z0+.03,.01,3),*[cyl((-.85+i*.14,.65,Z0+.02),(-.85+i*.14,.67,Z0+.09),.010) for i in range(4)]),'do','wood','hook')
    r=np.random.default_rng(4);px,pz=-.82,-.66
    a(loft([np.stack([px+q*np.sin(np.linspace(0,2*np.pi,28,endpoint=False)),np.full(28,y),pz+q*np.cos(np.linspace(0,2*np.pi,28,endpoint=False))],1) for q,y in((.11,FLR),(.15,FLR+.28),(.165,FLR+.28),(.165,FLR+.33),(.14,FLR+.33),(.13,FLR+.29),(.001,FLR+.29))]),'ch','x','pot');lv=[]
    for i in range(22):
        A=r.uniform(0,6.28);L=r.uniform(.5,1.0);b=r.uniform(.10,.42);w_=r.uniform(.03,.05)
        def f(u,v,a=A,L=L,b=b,w_=w_):q=u*L;rr=b*u**1.6;yy=FLR+.30+q*(1-.35*u*b);s=(v-.5)*2*w_*np.sin(np.pi*min(1,u*.97+.03))**.8;return (px+rr*np.cos(a)-s*np.sin(a),yy+.25*abs(s),pz+rr*np.sin(a)+s*np.cos(a))
        lv.append(grid(f,14,5))
    P.append((cat(*lv),None,Q['leaf'],'gloss','leaf'))
    return P
def chairm(seat,cx,cz,yawd):
    """orange moulded chair, front along +z then turned by yawd"""
    s=[rbox(-.23,.23,seat-.045,seat,-.24,.22,.022,4)];b=rbox(-.215,.215,seat+.14,seat+.46,-.27,-.235,.017,4);v=b.vertices.copy();v[:,2]-=(v[:,1]-seat)*.14;b=trimesh.Trimesh(v,b.faces,process=False);s.append(b)
    l=[cyl((q*.19,seat-.04,.17),(q*.21,FLR,.21),.014) for q in(-1,1)]+[cyl((q*.19,seat-.04,-.20),(q*.21,FLR,-.27),.014) for q in(-1,1)]+[cyl((q*.16,seat-.03,-.23),(q*.16,seat+.22,-.29),.013) for q in(-1,1)]
    R=rot(0,yawd,0);f=lambda m:trimesh.Trimesh(m.vertices@R.T+[cx,0,cz],m.faces,process=False);return f(cat(*s)),f(cat(*l))
def shade(d,w,h,pw,key='glass'):
    A,B_=d['PL'][:2];b=np.tile(B8,(h//8+1,w//8+1))[:h,:w,None]*.12;q=lambda v:np.floor((v[...,None]+b)*9)/9
    base=d['im']*np.array([.66,.68,.74])+d['su']*q(A)*np.array([.62,.55,.40]);amb=d['su']*q(B_)*np.array([1.9,1.02,.26]);return np.clip(base,0,255).astype(np.uint8),np.clip(amb,0,255).astype(np.uint8)
def dump(n,o):pickle.dump(o,open(OUT+f'a/{n}.pkl','wb'));print(n,flush=True)
CAMR=dict(yaw=-14,pitch=9)
def room():
    cam=dict(R=nview(CAMR['yaw'],CAMR['pitch']),c=np.array([.02,.06,0]),ppm=225);d=render(P_room(0,0,0,0),cam,w=420,h=520,aon=12,aol=.3,edge=.025,line=(14,10,8),pls=[((-1.2,1.9,1.6),2.0,.3),(((D0+D1)/2,.55,Z0+.30),.55,.30)])
    a,b=shade(d,420,520,225);nm=np.array(d['names']+[''])[d['pid']];pr=lambda q_:tuple(float(e) for e in proj(cam,np.array(q_),420,520)[:2])
    o=dict(im=a,amb=b,glass=nm=='glass',g=[pr((D0+.13,.90,Z0-.03)),pr((D1-.13,.12,Z0-.03))],Y=d['X'][...,1].astype(np.float32),X=d['X'][...,0].astype(np.float32));dump('room',o);show([(a,None),(np.clip(a.astype(int)+b,0,255).astype(np.uint8),None)],OUT+'t/room.png',2)
def horse_():
    import horse as HO
    GR=hx('2a3038 444c56 626c76 828c94 a2aab0 bec4c8 d4d8da e6e8e8 f4f4f2 ffffff ffffff');BL=hx('5a3c14 80581e a87a2c c89c44 e0bc64 f0d488 fae6b0 fff4d4 ffffff ffffff ffffff')
    o={'t':[],'s':[]}
    from scipy.interpolate import CubicSpline as CS
    def tube_(P,r0,m=46):
        P=np.array(P,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];C=CS(d,P)(np.linspace(0,d[-1],m));T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);a=np.linspace(0,2*np.pi,6,endpoint=False);u=np.cross(T,[1.,0,.1]);u/=np.linalg.norm(u,axis=1,keepdims=True);w=np.cross(T,u);k=np.linspace(0,1,m);r=r0*np.minimum(1,.6+k*3)*np.clip((1.02-k)*4,0.05,1);V=(C[:,None]+r[:,None,None]*(np.cos(a)[None,:,None]*u[:,None]+np.sin(a)[None,:,None]*w[:,None]));m_=loft([x for x in V]);m_.fix_normals();return m_
    def tail_(sw):
        r=np.random.default_rng(3);h=[]
        for i in range(150):
            a,q=r.uniform(0,6.28),r.random()**.5;x=.050*q*math.cos(a);z=.050*q*math.sin(a);L=r.uniform(.66,1.0);w=sw*.10;j=r.uniform(-.020,.020);p=r.uniform(-.02,.02)
            h.append(tube_([(x*.35,1.385,-.765+z*.3),(x*.8,1.345,-.835+z*.7),(x*1.35+w*.12+j*.3,1.16,-.895+z*1.2),(x*1.9+w*.6+j,1.385-L*.55,-.905+z*1.7+p*.4),(x*2.0+w*1.2-j,1.385-L*.80,-.900+z*1.9+p),(x*1.3+w*1.7+j,1.385-L,-.885+z*1.4)],r.uniform(.0045,.0085)))
        return cat(*h)
    def ren(tail,cam,**k):
        L,I=HO.build(tail=tail,**k);R=[]
        for m,rest,p,st,n in L:
            if n=='tail':m,st=tail_(tail),'x'
            if n=='seat':m=trimesh.Trimesh(m.vertices+[0,.035,0],m.faces,process=False)
            p={'coat':GR,'points':hx('14161c 22262e 343a44 4a525c 626c76 7c868e 98a0a6 b4babe d0d4d6 e8eaea ffffff'),'mane':BL,'tail':BL}.get(n,p);R.append((m,rest,p,st,n))
        return render(R,cam,w=300,h=520,aon=8,aol=.3,edge=.02)
    TL=['tail','coat','points','hoof','mane']
    c1=dict(R=nview(212,8),c=np.array([.0,.98,-.75]),ppm=330);c2=dict(R=nview(128,26),c=np.array([.0,1.32,-.06]),ppm=330)
    for i in range(8):
        q=math.sin(2*math.pi*i/8);import horse
        d=ren(1.15*q,c1);nm=np.array(d['names']+[''])[d['pid']];o['t'].append(dict(im=d['im'],m=d['m'],tail=nm=='tail'))
    d=ren(.2,c2);nm=np.array(d['names']+[''])[d['pid']];o['s']=dict(im=d['im'],m=d['m'],sad=np.isin(nm,('seat','flap')),seat=nm=='seat')
    dump('horse',o);show([(o['t'][0]['im'],o['t'][0]['m']),(o['t'][2]['im'],o['t'][2]['m']),(o['s']['im'],o['s']['m'])],OUT+'t/horse.png',1.5)
def loo():
    s=open('/home/claude/px/vid/buffetclock/bk_man.py').read();s=s[s.index('def toilet'):s.index('def room')]
    ps=open('/home/claude/px/vid/buffetclock/props.py').read();g=globals();import re as R_
    for n in('lathe','mv'):
        if n not in g:
            i=ps.find('def '+n+'(')
            if i<0:i=R_.search(r'^'+n+r'\s*=',ps,R_.M).start()
            j=R_.search(r'\n(?=\S)',ps[i:]).start()+i;exec(ps[i:j],g)
    g['FQ']=dict(wh=PK['wh'],china=PK['ch'],sil=PK['st']);g['FL_']=FLR;exec(s,g)
    # turned so that the bowl faces us
    T=g['toilet'](.0,0.);Rm=rot(0,90,0);T=[(trimesh.Trimesh(m.vertices*0+(np.asarray(m.vertices)@Rm.T)+[.0,0,-.42],m.faces,process=False),r,p,s_,n) for m,r,p,s_,n in T]
    P=[(BX(-3,3,FLR-.05,FLR,-1.,3.),None,PK['fl'],'floor','floor'),(BX(-3,3,FLR,2.6,-.90,-.83),None,PK['tl'],'x','tile'),(BX(-3,3,.36,.42,-.84,-.80),None,PK['cr'],'gloss','rail')]+T
    P+=[(cat(cyl((.42,-.16,-.74),(.62,-.16,-.74),.012),cyl((.42,-.16,-.74),(.42,-.16,-.83),.012)),None,PK['st'],'gloss','hold'),(cyl((.45,-.16,-.74),(.58,-.16,-.74),.06,30),None,PK['wh'],'cloth','rl')]
    cam=dict(R=nview(10,30),c=np.array([.06,-.42,-.35]),ppm=370);cl_ock=None
    d=render(P,cam,w=300,h=520,aon=14,aol=.3,edge=.02,line=(8,20,22),pls=[((-.9,1.1,.9),1.5,.3)]);nm=np.array(d['names']+[''])[d['pid']];im=d['im'].astype(float);X=d['X'];k=nm=='tile';a=X[...,0]/.15+.5;b=X[...,1]/.15;e=np.minimum(np.abs(a-np.round(a)),np.abs(b-np.round(b)));im[k&(e<.045)]*=.55;im[k&((a%1)<.13)&((a%1)>.05)&(e>.045)]*=1.18
    A=d['PL'][0];bb=np.tile(B8,(66,38))[:520,:300,None]*.12;im=np.clip(im*np.array([.52,.60,.72])+d['su']*np.floor((A[...,None]+bb)*9)/9*np.array([.95,.85,.62]),0,255).astype(np.uint8)
    pr=lambda q_:tuple(float(e) for e in proj(cam,np.array(q_),300,520)[:2]);o=dict(im=im,roll=pr((.52,-.16,-.74)),water=pr((0,-.60,-.38)),X=X.astype(np.float32),pan=np.isin(nm,('pan',)))
    dump('loo',o)
    # paper roll, close; the loose sheet hangs and swings
    S=[]
    for i in range(10):
        L=.10+.30*min(1,i/3);sw=.05*math.sin(2*math.pi*i/6) if i>3 else .02*i
        ro=cyl((-.14,.30,0),(.14,.30,0),.145,64);co=cyl((-.145,.30,0),(.145,.30,0),.05,32)
        sh=grid(lambda u,v:(-.14+.28*v+.004*math.sin(u*9),.30-(.02+L*1.45)*u,.147+sw*u*u+.012*math.sin(v*6+u*7+i)*u),46,24)
        PP=[(ro,None,PK['wh'],'cloth','roll'),(co,None,PK['ch'],'x','core'),(cyl((-.23,.30,0),(.23,.30,0),.018),None,PK['st'],'gloss','bar'),(cat(rbox(-.25,-.21,.24,.36,-.26,.03,.01,3),rbox(.21,.25,.24,.36,-.26,.03,.01,3)),None,PK['st'],'gloss','arm'),(sh,None,PK['wh'],'cloth','sheet'),(BX(-3,3,-3,3,-.30,-.26),None,PK['tl'],'x','tile')]
        cam=dict(R=nview(-24,10),c=np.array([.02,.02,0]),ppm=470);d=render(PP,cam,w=300,h=520,aon=10,aol=.2,edge=.012,line=(8,20,22));nm=np.array(d['names']+[''])[d['pid']];im=d['im'].astype(float);X=d['X'];k=nm=='tile';a=X[...,0]/.20+.3;b=X[...,1]/.20+.4;e=np.minimum(np.abs(a-np.round(a)),np.abs(b-np.round(b)));im[k]*=.72;im[k&(e<.035)]*=.55;im[k&((a%1)<.10)&((a%1)>.045)&(e>.04)]*=1.2
        sheet=nm=='sheet';y=X[...,1];per=((.30-y)/.13)%1;im[sheet&(per<.05)&((X[...,0]*60%1)<.55)]*=.62
        em=sheet&(np.hypot((X[...,0]*22+np.floor((.3-y)*16)%2*.5)%1-.5,((.30-y)*16)%1-.5)<.18);im[em]*=.88
        pr=lambda q_:tuple(float(e) for e in proj(cam,np.array(q_),300,520)[:2]);S.append(dict(im=np.clip(im,0,255).astype(np.uint8),sheet=sheet,pt=pr((0,.0,.15))))
    dump('paper',S);show([(o['im'],None),(S[0]['im'],None),(S[4]['im'],None),(S[7]['im'],None)],OUT+'t/loo.png',1.5)
if __name__=='__main__':
    for k in sys.argv[1:]:t=time.time();globals()[k]();print(k,round(time.time()-t))
