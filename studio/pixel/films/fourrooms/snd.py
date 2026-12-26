import sys,math;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('fourrooms','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;LOOP=D-.62
for k in('fourth','where','she','vom','deep','made','two','pipe','out','close','big','some','but','hers','look','name','hosp','tube','four'):cut(c[k])
nz=lambda d:rng.standard_normal(int(d*sr))
def cloth(t,d=.3,g=.3,p=0.):add(t,bp(nz(d),600,4200)*np.hanning(int(d*sr)),g,p)
def bub(t,g=.05,p=0.):add(t,drop(340+rng.random()*420),g,p)
def rush(a,b,g=.3,l=180,h=1500):
    d=b-a;x=bp(nz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*7,(d-k)*6))*(.7+.3*np.sin(2*np.pi*1.7*k)),g)
def creak(t,d=.4,g=.3,p=0.):
    n=int(d*sr);x=np.zeros(n);q=0
    while q<n-400:x[q:q+400]+=rng.uniform(.4,1)*rng.standard_normal(400)*np.exp(-np.arange(400)/60.);q+=int(sr*rng.uniform(.008,.03))
    add(t,bp(x,300,2600),g,p)
def rumble(a,b,g0,g1,l=38,h=130):
    d=b-a;x=bp(nz(d),l,h);k=np.linspace(0,1,len(x));add(a,x*(g0+(g1-g0)*k**1.5)*np.minimum(1,np.minimum(np.arange(len(x))/sr*8,(d-np.arange(len(x))/sr)*14)),1.)
def bubs(a,b,n,g=.05):[bub(a+(b-a)*i/n+rng.uniform(0,.05),g*rng.uniform(.6,1.2),rng.uniform(-.5,.5)) for i in range(n)]
def drips(a,b,s=.28,g=.09):[add(t,drop(520+rng.random()*260),g,rng.uniform(-.4,.4)) for t in np.arange(a,b,s)]
def click(t,g=.4,p=0.):add(t,key(),g,p);add(t+.02,snap(),g*.6,p)
def beat(t,g=.2):add(t,thud(),g);add(t+.17,thud(),g*.55)
# hook: latch, hinge, burst
click(.02,.6,.2);creak(.03,.30,.55,.3);add(.30,thud(),.95);add(.30,snap(),.7);rush(.28,1.35,.62,200,3200);bubs(.45,2.3,16,.08);[click(.44+j*.14,.28,-.5) for j in range(3)];rush(1.2,c['fourth'],.12,150,900)
add(c['fourth']+.36,rev(ting((1180,)),.4,.25),.10);drips(c['fourth']+.6,c['where'],.42,.05)
click(c['where']+.06,.6,.4);add(c['where']+.2,whoosh(.5,200,1500),.18);add(c['where']+.75,whoosh(.45,200,1500),.16)
# the bedroom
cloth(c['she']+.1,.5,.4);[beat(t,.42) for t in np.arange(c['she']+.15,c['vom']-.2,.77)];add(6.55,breath(.7),.22)
cloth(c['vom']+.05,.4,.4);rush(c['vom']+.25,c['vom']+.65,.22,250,1800);add(c['vom']+.62,thud(),.3);rush(c['vom']+.85,c['vom']+1.2,.18,250,1800);add(c['vom']+1.3,breath(.45),.25)
# calm water
click(c['deep']+.04,.4,.2);creak(c['deep']+.06,.5,.38,.3);rush(c['deep']+.5,c['two'],.10,300,1700);drips(c['made'],c['two'],.17,.10);rush(c['two'],c['pipe'],.10,300,1700);drips(c['two']+.3,c['pipe'],.36,.06)
for t in(12.95,13.1,13.86,14.24,c['drain']+.45):click(t,.24)
rush(c['pipe'],c['out'],.17,700,2600);bubs(c['pipe']+.3,c['out'],9,.05);rush(c['out'],c['close'],.24,400,3000)
# shut
creak(c['close']+.5,.42,.45);add(c['close']+.95,thud(),.9);add(c['close']+.95,snap(),.7);click(c['close']+1.0,.5);drips(c['tap'],c['third'],.15,.13)
rumble(c['third'],c['big'],.10,.26);bubs(c['third'],c['big'],12,.06);creak(c['third']+.3,.7,.20)
rumble(c['big'],c['some'],.22,.62);bubs(c['big'],c['push'],12,.06);creak(c['push']+.05,.6,.42);creak(c['push']+.8,.6,.45)
# the wrong answer
bubs(c['some'],c['shr'],6,.03);add(c['shr']+.03,thud(),.4);cloth(c['shr'],.15,.3);add(c['but']+.05,rev(whoosh(.5,150,1700),.2,.2),.25);rush(c['but']+.2,c['hers'],.08,200,900)
rumble(c['hers'],c['look'],.30,.72);creak(c['hers']+.25,.6,.42);[add(c['hers']+.12+j*.16,bp(nz(.12),900,5200)*np.hanning(int(.12*sr)),.6) for j in(0,1)]
# torch
click(c['look']+.06,.65,.4);add(c['look']+.2,whoosh(.6,180,1700),.16);add(c['norm']+.02,rev(ting((1180,)),.4,.25),.10);drips(c['norm']+.1,c['block'],.3,.05);add(c['block']+.08,whoosh(.55,180,1700),.22);add(c['block']+.68,thud(),.6);click(c['block']+.68,.5);creak(c['inp'],.4,.25)
rumble(c['name'],c['hosp'],.22,.30);bubs(c['name'],c['hosp'],7,.04)
# hospital, scanner, tube
add(c['hosp']+.12,thud(),.5);add(c['hosp']+.2,servo(1.5),.07);[add(t,thud(),.22) for t in np.arange(c['scan']+.12,c['tube']-.05,.13)]
add(c['tube']+.1,whoosh(.6,300,2200),.22);click(c['tube']+.75,.35);rush(c['lev'],c['four'],.32,250,2400);bubs(c['lev'],c['four'],9,.07)
rush(c['four'],c['quiet'],.14,180,1200);bubs(c['four'],LOOP,8,.05);add(c['quiet']+.05,rev(ting((1180,)),.4,.25),.08);click(44.97,.4);creak(LOOP,.5,.45,.3);add(D-.08,thud(),.6)
done('/home/claude/px/vid/fourrooms/mix.wav',[(c['deep'],c['some'])])
