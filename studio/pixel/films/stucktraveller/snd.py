import sndlib as L;L.load('stucktraveller','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;LOOP=D-.40
for k in('where','starts','nar','rolls','this','old','often','settle','nine','cant','thin','ache','ifn','early','until','could','stable','again','sud','back','pale','num','op','half','addr'):cut(c[k])
cut(LOOP)
nzz=lambda d:rng.standard_normal(int(d*sr))
def beat(t,g=.2):add(t,thud(),g);add(t+.17,thud(),g*.55)
def bub(t,g=.05,p=0.):add(t,drop(340+rng.random()*420),g,p)
def cloth(t,d=.3,g=.3,p=0.):add(t,bp(nzz(d),600,4200)*np.hanning(int(d*sr)),g,p)
def squish(t,g=.3,p=0.):n=int(.22*sr);add(t,bp(nzz(.22),180,1100)*np.exp(-np.arange(n)/sr*16),g,p);add(t+.02,drop(230),g*.35,p)
def creak(t,d=.4,g=.2,p=0.):
    x=T(d);f=70+45*x/d;add(t,bp(np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))*np.exp(-((np.cumsum(f)/sr%1))*6),400,2600)*np.hanning(len(x)),g,p)
def rush(a,b,g=.3,l=180,h=1500):
    d=b-a;x=bp(nzz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*5,(d-k)*6))*(.7+.3*np.sin(2*np.pi*1.7*k)),g)
def breathh(t,d=.36,g=.2):add(t,breath(d),g)
def clack(t,g=.8,p=0.):add(t,snap(),g,p);add(t,thud(),g*.6,p)
def crossout(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+d+.06,snap(),.8)
# hook: stick lands on the desk, two lines, scanner hum
add(0,whoosh(.22,500,3500),.4);clack(.20,1.0);clack(.44,.5,-.2);clack(.64,.25,.2);add(.34,snap(),.5,.2);add(.46,snap(),.7,.2);add(.47,thud(),.4)
add(.1,bp(nzz(2.3),90,320),.12);add(c['empty']+.05,whoosh(.35,250,2200),.3)
for i in range(3):add(c['empty']+.25+i*.32,key(),.35)
breathh(c['where']+.15,.45,.30);beat(c['where']+.25,.3);beat(c['where']+.95,.35)
# the healthy trip
add(c['starts']+.05,whoosh(.8,200,1800),.3);[bub(c['starts']+.2+i*.2,.06,.3) for i in range(4)]
rush(c['nar'],c['this'],.26,180,1100);[squish(c['nar']+.1+i*.24,.18,rng.uniform(-.5,.5)) for i in range(4)];[bub(c['nar']+.05+i*.13,.05,rng.uniform(-.6,.6)) for i in range(20)]
clack(c['this']-.42,.35,-.3)
# stuck
rush(c['this'],c['stuck'],.35,200,1600);[squish(c['this']+.1+i*.12,.16) for i in range(4)];z=c['stuck'];add(z,thud(),1.0);squish(z,.7);add(z+.28,thud(),.35);add(z+.5,thud(),.18);creak(z+.05,.35,.25)
[add(c['old']+.1+i*.055,bp(nzz(.04),2500,7000)*np.hanning(int(.04*sr)),.18,rng.uniform(-.7,.7)) for i in range(20)];add(c['old']+.2,hiss(1.0),.05)
for i in range(4):creak(c['scar']-.05+i*.16,.28,.24,(-.4,.4)[i%2])
cloth(c['often']+.1,.4,.12);add(c['often']+.1,bp(nzz(1.4),1500,5000)*np.hanning(int(1.4*sr)),.03)
# it settles, it grows
squish(c['settle']+.12,.5);[squish(c['settle']+.3+i*.12,.2,rng.uniform(-.4,.4)) for i in range(6)]
for i in range(5):squish(c['grows']+.03+i*.15,.25+.05*i);creak(c['grows']+.3,.5,.18)
add(c['nine']+.1,bp(nzz(1.6),120,700)*np.linspace(.2,1,int(1.6*sr))*np.hanning(int(1.6*sr))**.4,.32);[add(c['nine']+.22+i*.15,key(),.40,.4) for i in range(9)]
creak(c['cant']+.05,.45,.42);creak(c['cant']+.45,.42,.55);add(c['cant']+.45,thud(),.4)
creak(c['thin']+.05,.5,.40);creak(c['thin']+.5,.5,.55);[add(c['thin']+.1+i*.15,key(),.45,-.3) for i in range(6)]
squish(c['bleed']+.02,.5,.4);[bub(c['bleed']+.05+i*.075,.10,rng.uniform(0,.8)) for i in range(12)]
breathh(c['ache']+.08,.4,.30);beat(c['ache']+.1,.45);beat(c['ache']+.6,.45);cloth(c['ache']+.05,.3,.2)
for i,t in enumerate(np.arange(c['ifn']+.05,c['tear']-.1,.42)):beat(t,.42+.10*i)
creak(c['tube2']-.1,.5,.6)
z=c['tear'];add(z,thud(),1.2);add(z,snap(),1.0);squish(z,1.0);add(z+.01,rev(thud(),.5,.5),.6);rush(z,c['early']+.05,.5,200,1800);[bub(z+.04+i*.035,.10,rng.uniform(-.6,.6)) for i in range(14)]
# the wrong answer
add(c['early'],bp(nzz(3.3),90,320),.12);clack(c['early']+.05,.5);crossout(c['but']+.02)
for i in range(4):add(c['until']+.08+i*.15,snap(),.4,(0,.5,-.5,0)[i]);
[add(c['until']+.1+i*.42,whoosh(.4,300,1500),.12,rng.uniform(-.5,.5)) for i in range(4)];add(c['could']+.05,thud(),.7);beat(c['could']+.4,.4)
# the right one
clack(c['stable']+.02,.7,-.4);add(c['stable']+.1,bp(nzz(.55),500,2200)*np.hanning(int(.55*sr)),.25,-.4);clack(c['rep']+.18,.6,.4)
[add(t,key(),.5) for t in np.arange(c['rep']+.1,c['fe']+.35,.075)];add(c['fe']+.15,bp(nzz(.35),500,2200)*np.hanning(int(.35*sr)),.28,.4)
add(c['again'],bp(nzz(1.1),90,320),.14);[add(c['again']+.2+i*.3,key(),.4) for i in range(3)]
cloth(c['sud']+.0,.3,.45,.3);clack(c['sud']+.16,.35,.3)
for k in(c['sud']+.07,c['faint']+.02):add(k,bp(nzz(.12),1800,6500)*np.hanning(int(.12*sr)),.5,.2);add(k+.12,snap(),.4,.2)
[clack(t,.5,-.4+.2*i) for i,t in enumerate(np.arange(c['back']+.05,c['pale']-.05,.285))];cloth(c['back']+.1,.7,.2)
breathh(c['pale']+.05,.5,.35);[beat(t,.5) for t in np.arange(c['pale']+.1,c['num']-.1,.36)]
cloth(c['num'],.18,.4);crossout(c['num']+.30)
rush(c['op'],c['half'],.30,300,2400);[add(c['op']+.03+i*.085,key(),.35,-.5+.08*i) for i in range(12)];add(c['op']+.32,thud(),.8,.2);add(c['op']+.34,whoosh(.35,200,1600),.4,.2)
# half an answer, and the address
clack(c['half']+.2,.5);add(c['half']+.72,snap(),1.0);add(c['half']+.74,thud(),.5)
add(c['addr'],whoosh(.25,400,2500),.3);[add(c['addr']+.2+i*.075,key(),.45,-.3) for i in range(3)];add(c['addr']+.42,whoosh(.35,300,3000),.45,.2);clack(c['adr']+.08,1.1,.3);add(c['adr']+.09,rev(thud(),.6,.4),.5);[add(c['adr']+.34+i*.22,thud(),.22-.05*i,.3) for i in range(3)]
add(LOOP+.1,whoosh(.3,300,3000),.3)
done('/home/claude/px/vid/stucktraveller/mix.wav',[(c['nar'],c['often']),(c['settle'],c['nine']),(c['thin'],c['ache'])])
