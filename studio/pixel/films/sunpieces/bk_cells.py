"""skin cells, the way one dies in the sun, cleaner cell, violet nuclear pieces, big antibodies"""
from r3 import *
KE=hx('3a0c22 6a1c36 9a3448 c25458 de7c6e f0a48c fac8b0 ffe6d6 ffffff');KD=hx('2a0a18 4e1622 7a2a2a a24632 c4683c dc9052 ecb87c f8dcb0 fff4dc')
NU=hx('16083a 2c1268 48249a 6a42cc 9270ea bea4fa e6dafe ffffff');CLN=hx('04201c 0a3c34 12604e 24886a 4cb088 86d2a8 bceccc e8fce8 ffffff')
VG=hx('1c0650 3a14880 5a2cc0'.replace('3a14880','3a1488')+' 8450f0 ae84ff d8c0ff f8f0ff')
def fib(n):
    i=np.arange(n)+.5;p=np.arccos(1-2*i/n);t=np.pi*(1+5**.5)*i;return np.stack([np.cos(t)*np.sin(p),np.sin(t)*np.sin(p),np.cos(p)],1)
def kera(z,h,sc,seed,q=0.,ph=0.):
    """q 0 healthy .. 1 broken into blebs with violet pieces on the outside"""
    r=np.random.default_rng(seed);s=S();s.at(rotm(6,-8,r.uniform(-4,4)));k=1-.44*min(1,q*1.35);e=ss_(q,.32,.95);b=fib(15);ro=r.uniform(.75,1.2,(15,))
    if q<.18:s.box((0,0,0),(1.02*k,.76*k,.55),.34,1,0)
    else:s.ell((0,0,0),(1.05*k,.86*k,.72*k),1,0)
    for i,p in enumerate(b):
        w=ss_(q,.22+.03*(i%5),.70+.04*(i%5))
        if w<=0:continue
        d=(.60+.62*w+.34*e*ro[i])*np.array([1.05,.86,.75])*(.80+.2*w);c=p*d;R_=(.17+.13*ro[i])*w*(1+.05*math.sin(ph+i));s.ell(c,(R_,R_,R_),1,0,.16*(1-e))
        for j in range(3 if q>.45 else 0):     # inside pieces, now on the surface
            u=p*.6+r.normal(0,.6,3)+np.array([0,0,.5]);u/=np.linalg.norm(u);v=ss_(q,.45,.8);s.ell(c+u*R_*.95,(.085*v+.001,)*3,2,1)
    if q<.55:
        cut=1-ss_(q,.30,.55);s.ell((.02,.0,.80-.0*q),(.66*k*cut+.02,.52*k*cut+.02,.52),3,0,.05,1)
        if q<.25:
            s.ell((.02,.0,.08),(.40,.33,.34),2,2);[s.ell(np.array([.02,0,.08])+p*[.30,.25,.27],(.12,.12,.12),2,2,.06) for p in fib(12)]
        else:
            for i,p in enumerate(fib(8)):g=ss_(q,.22,.5);s.ell(np.array([.02,0,.12])+p*[.22+.3*g,.2+.26*g,.2],(.17-.05*g,)*3,2,2)
    if q>=.25:
        for i,p in enumerate(fib(18)):
            if p[2]<-.1:continue
            v=ss_(q,.42+.01*i,.75);s.ell(p*[1.02*k,.84*k,.70*k],(.10*v+.001,)*3,2,1)
    o=s.render(z,h,0,0,sc,4,.5);M=ss_(q,.05,.6);pal=(KE*(1-M)+KD*M);n=noise(h,z,1.6,seed+3);return rgba(*shade(o,{1:(pal,.22,1.06),2:(NU,.5,1.2),3:(pal*.80,.05,1.05)},dz=.7,edge=.16,tint=.025*n,ol=(38,6,26)))
def ss_(t,a,b):x=min(1,max(0,(t-a)/(b-a)));return x*x*(3-2*x)
def cleaner(z,sc,ph,face=1):
    s=S();s.at(rotm(8,-10,4*math.sin(ph)));s.ell((0,0,0),(.88,.86,.78),1,0)
    for i,q in enumerate(fib(46)):r=.84+.07*math.sin(ph+i*1.7);s.ell(q*r*np.array([1,.97,.88]),(.19,.19,.19),1,0,.14)
    for a in(-.5,.15,.8,2.6,3.4):    # soft arms
        d=np.array([math.cos(a),math.sin(a),.25]);L=1.18+.12*math.sin(ph+a*3);s.cone(d*.7,d*L,.24,.15,1,0,.2)
    s.ell((-.05,.02,.88),(.62,.56,.48),3,0,.06,1);s.ell((-.18,.02,.22),(.36,.42,.32),2,2);s.ell((.06,-.16,.24),(.24,.22,.26),2,2,.12)
    for p in((.34,.26,.42),(.40,-.02,.46),(.20,.34,.44)):s.ell(p,(.10,.10,.10),4,3)
    o=s.render(z,z,0,0,sc,4,.5);n=noise(z,z,2,5);return rgba(*shade(o,{1:(CLN,.28,1.05),2:(NU*np.array([.7,.85,.9]),.25,1.05),3:(CLN*.74,.05,1.),4:(hx('5a3204 a86a10 e8a828 ffd85c fff2b0 ffffff'),.4,1.1)},dz=.7,edge=.16,tint=.03*n,ol=(4,18,20)))
def piece(z,sc,R):
    s=S();s.at(R)
    for i,q in enumerate(fib(9)):s.ell(q*.50,(.40,.36,.34),1,0,.10)
    o=s.render(z,z,0,0,sc,4,.5);return rgba(*shade(o,{1:(VG,.55,1.2)},dz=.55,edge=.2,ol=(20,4,52)))
if __name__=='__main__':
    T='t' in sys.argv;O={};n=8;tw=2*math.pi/n
    if T:
        show([kera(151,151,46,1,q) for q in(0,.15,.3,.45,.6,.8,1.)]+[cleaner(141,48,0),piece(31,13,rotm()),piece(61,26,rotm(10,20))],D+'t/cells.png',1.6,(60,40,90),5)
    else:
        O['h']=[kera(75,61,27.5,s,0.,0) for s in range(6)];O['d']=[kera(95,95,25,3,q) for q in np.linspace(0,1,13)];O['D']=[kera(261,241,78,3,q) for q in np.linspace(0,1,25)];O['c']={sc:[cleaner(int(2.9*sc)|1,sc,i*tw) for i in range(n)] for sc in(26,40)}
        O['p']={r:[piece(int(2.5*r)|1,r,rotm(20*math.sin(i*tw),40*math.cos(i*tw),i*45)) for i in range(n)] for r in(5,8,14,24)};mic=pickle.load(open(AD+'mic.pkl','rb'));O['y']=mic['yg'];O['bleb']=[kera(61,61,22,s,.0) for s in(1,)]
        pickle.dump(O,open(AD+'cells.pkl','wb'))
