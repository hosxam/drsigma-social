"""weakened measles virus, white cells (awake, asleep, eating), germ pieces, tablets, blood tube, drip bag: ray-marched"""
from r3 import *
VI=hx('1c1236 3a2a64 5e4a92 8672b8 aa9ad2 ccc2e6 e8e2f6 ffffff');SP1=hx('3a1430 6c2a54 a04c7c c87aa0 e6a8c2 f8d4e0 fff4f8');SP2=hx('4a3208 7e5a18 b48a36 d8b464 f0d898 fdf2d0 ffffff')
WC=hx('2e2430 5a4a56 867480 b09ea2 d2c4c0 e8dfd6 f6f1e8 ffffff');WCS=hx('14121f 262338 3c3a54 565672 727390 8e91aa aaaec2 c6cad8')
NU=hx('180a3a 2c1868 48309c 6e54cc 9a84ea c6b8fa eee8ff');NUS=hx('0e0a22 1a1638 2c2852 423e6e 5c588a 7a78a4 9c9cbe');RC=hx('5a2a04 9c5410 dc8a24 fcb84c ffe08c fff6d0 ffffff')
fib=lambda n:(lambda i:(lambda p,t:np.stack([np.cos(t)*np.sin(p),np.sin(t)*np.sin(p),np.cos(p)],1))(np.arccos(1-2*i/n),np.pi*(1+5**.5)*i))(np.arange(n)+.5)
def virus(z,sc,R,n,k,ph=0.):
    """envelope of uneven outline, two kinds of short spike that hang limp"""
    s=S();s.at(R);s.ell((0,0,0),(.80,.74,.78),1,0);
    for i,(q,r) in enumerate((((.42,.30,.2),.44),((-.45,-.20,.25),.46),((.10,-.44,-.2),.42),((-.2,.42,-.3),.40))):s.ell(q,(r+.02*math.sin(ph+i),)*3,1,0,.16)
    g=R.T@np.array([0,-1.,0])
    for i,q in enumerate(fib(n)):
        a=q*.76;b=q*.98+g*.05;c=q*1.06+g*.17
        if i%2:s.cone(a,b,.05*k,.05*k,2,1,.03);s.cone(b,c,.05*k,.05*k,2,1,.03);s.ell(c,(.105*k,)*3,2,1,.04)
        else:s.cone(a,q*.95+g*.04,.075*k,.05*k,3,2,.03);s.ell(q*.97+g*.05,(.085*k,.085*k,.085*k),3,2,.04)
    o=s.render(z,z,0,0,sc,4,.5);n_=noise(z,z,max(1.5,sc/9),5);return rgba(*shade(o,{1:(VI,.30,1.10),2:(SP1,.4,1.15),3:(SP2,.4,1.15)},dz=.6,edge=.16 if z<60 else .10,tint=.05*n_*(o['m']==1),ol=(20,12,34)))
def guard(z,sc,ph,st):
    """st 0 asleep, 1 awake, 2 reaching/eating (arms round something in front)"""
    CO,N_=(WC,NU) if st else (WCS,NUS);s=S();s.at(rotm(6,-8,4*math.sin(ph)));am=.05 if st else .015;s.ell((0,0,0),(.90,.86 if st else .76,.80),1,0)
    for i,q in enumerate(fib(46)):r=.84+am*math.sin(ph+i*1.7);s.ell(q*r*np.array([1,.95 if st else .85,.86]),(.19,.19,.19),1,0,.13)
    if st==2:
        for sg in(-1,1):s.chain([(sg*.6,.1,.5),(sg*.95,-.1+.06*math.sin(ph),.95),(sg*.62,-.42,1.35)],[.32,.25,.15],1,0,.2)
    s.ell((.06,.10 if st!=2 else .26,.80),(.60,.50,.42),5,0,.04,1)
    for j,(x,y,r) in enumerate(((-.24,.16,.24),(.14,.28,.23),(.34,.0,.22))):s.ell((x,y+(.14 if st==2 else 0),.30),(r,r,r*.9),2,6,.12)
    for i,p in enumerate(fib(24)):
        if p[2]<-.3 or p[2]>.7:continue
        t=np.cross(p,[0,0,1.]);t/=np.linalg.norm(t)+1e-6
        if st:a1=p*1.16;s.cone(p*.92,a1,.04,.04,4,5,.02);[s.cone(a1,a1+p*.12+t*g*.12,.045,.055,4,5,.02) for g in(-1,1)]
    o=s.render(z,z,0,0,sc,4,.5);n=noise(z,z,2.2,5);return rgba(*shade(o,{1:(CO,.25,1.02),2:(N_,.25,1.05),5:(CO*.80,.05,.95),4:(RC,.3,1.1)},dz=.7,edge=.14,tint=.03*n,ol=(20,12,30)))
def frag(z,sc,R,k):
    """a dead scrap of the envelope: a curved patch with a few spikes"""
    s=S();s.at(R);r=np.random.default_rng(k);s.ell((0,-.1,0),(.62,.24,.46),1,0,.02);s.ell((.3,-.02,.1),(.3,.2,.3),1,0,.12);s.ell((-.3,-.12,-.1),(.32,.2,.3),1,0,.12)
    for i in range(5):x,y=r.uniform(-.45,.45),r.uniform(-.3,.3);s.cone((x,.0,y),(x*1.15,.34,y),.05,.05,2 if i%2 else 3,1,.03);s.ell((x*1.15,.40,y),(.10,.10,.10),2 if i%2 else 3,1,.04)
    o=s.render(z,z,0,0,sc,4,.5);g=lambda p:np.clip(p*.55+(p@np.array([.3,.59,.11]))[:,None]*np.array([.42,.45,.52]),0,255);return rgba(*shade(o,{1:(g(VI),.2,1.),2:(g(SP1),.2,1.05),3:(g(SP2),.2,1.05)},dz=.6,edge=.14,ol=(18,18,30)))
def tablets(z=200,sc=40):
    s=S();W_=hx('4a4038 7a6c5e a89a88 ccc0ae e6dcca f6f0e2 ffffff');L=((-1.35,-1.25,0,10),(.15,-1.5,.5,-14),(1.5,-1.2,.1,20),(-.75,-.55,.6,-20),(.85,-.6,.8,8),(.05,.15,1.2,-6))
    for i,(x,y,zz,a) in enumerate(L):R=rotm(38+4*(i%3),8*(i%2)-4,a);s.at(R,(x,y,zz));s.ell((0,0,0),(.74,.74,.40),1,2*i,0.);s.box((0,0,.62),(1,1,.36),.02,1,2*i,.03,1);s.box((0,0,.30),(.70,.05,.10),.01,2,2*i,0.,1)
    s.at(np.eye(3));o=s.render(z,z,0,-.2,sc,6,.6);return rgba(*shade(o,{1:(W_,.25,1.1),2:(W_*.7,.1,.9)},dz=.6,edge=.10,ol=(40,28,34)))
if __name__=='__main__':
    if sys.argv[1]=='tab':show([tablets()],D+'ref/mic.png',2)
    elif sys.argv[1]=='t':
        show([virus(151,56,rotm(14,20,0),46,1.),virus(61,23,rotm(14,20,0),30,1.4),virus(31,11,rotm(14,20,0),20,2.),guard(151,54,0,1),guard(151,54,0,0),guard(171,54,0,2),guard(61,22,0,1),guard(41,14,0,0),frag(101,60,rotm(24,10,20),1),frag(61,34,rotm(24,10,-20),2),tablets()],D+'ref/mic.png',2,cols=6)
    else:
        O={};n=8;T=2*math.pi/n
        O['v']={r:[virus(int(2.75*r)|1,r,rotm(16+12*math.sin(i*T),24*math.cos(i*T),i*45 if r<30 else 9*math.sin(i*T)),k,q,i*T) for i in range(n)] for r,k,q in((5,10,2.6),(7,14,2.3),(10,18,2.),(14,22,1.7),(20,28,1.45),(28,34,1.25),(40,42,1.1),(62,54,1.))}
        O['g']={(a,sc):[guard(int((3.1 if a==2 else 2.75)*sc)|1,sc,i*T,a) for i in range(n)] for a in(0,1,2) for sc in(9,13,18,25,35,50)}
        O['f']={sc:[frag(int(2.1*sc)|1,sc,rotm(20+9*i,30*i,-50+i*31),i) for i in range(6)] for sc in(16,30,46)};O['tab']=tablets();pickle.dump(O,open(AD+'mic.pkl','wb'));print('done')
