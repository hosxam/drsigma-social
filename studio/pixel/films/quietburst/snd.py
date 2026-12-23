import sndlib as L;L.load('quietburst','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;U=rng.uniform;nz=lambda d:rng.standard_normal(int(d*sr))
for k in F.CT[:-1]:cut(c[k] if isinstance(k,str) else k)
def cloth(t,d=.4,g=.3,p=0.):add(t,bp(nz(d),300,3200)*np.hanning(int(d*sr))*(.75+.25*np.sin(T(d)*2*np.pi*17)),g,p)
def whump(t,g=.6):add(t,thud(),g);add(t,bp(nz(.25),60,300)*np.exp(-T(.25)*14),g)
def bub(t,g=.05,p=0.):add(t,drop(340+rng.random()*420),g,p)
def squish(t,g=.3,p=0.):n=int(.22*sr);add(t,bp(nz(.22),180,1100)*np.exp(-np.arange(n)/sr*16),g,p);add(t+.02,drop(230),g*.35,p)
def rush(a,b,g=.3,l=180,h=1500):d=b-a;x=bp(nz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*6,(d-k)*8))*(.7+.3*np.sin(2*np.pi*1.7*k)),g)
def beat(t,g=.25):add(t,thud(),g);add(t+.17,thud(),g*.55)
def creak(t,d=.5,g=.3):x=T(d);add(t,bp(nz(d),260,1500)*(.5+.5*np.sign(np.sin(2*np.pi*(26+30*x/d)*x)))*np.hanning(len(x)),g)
def glass(t,g=.6,p=0.,n=9,d=.30):
    """a glass bead giving way: one crack, then splinters"""
    x=T(.12);add(t,bp(nz(.12),2200,9000)*np.exp(-x*48),g,p);add(t,snap(),g,p)
    for i in range(n):y=T(.06);add(t+.02+d*rng.random()**1.4,bp(nz(.06),U(2500,5000),U(7000,11000))*np.exp(-y*U(60,120)),g*U(.15,.5),float(np.clip(p+U(-.4,.4),-1,1)))
def soft(t,g=.2,p=0.):x=T(.5);add(t,bp(nz(.5),300,1800)*np.sin(np.pi*x/.5)**2,g,p);add(t+.05,drop(260),g*.4,p)
def room(a,b,g=.04):d=b-a;k=T(d);add(a,bp(nz(d),140,700)*np.minimum(1,np.minimum(k*6,(d-k)*6)),g)
def pan(x):return float(np.clip((x-220)/260,-.6,.6))
# hook: the bead bursts beside the brain
creak(0,.16,.4);glass(F.BT,1.1,.2,18,.5);whump(F.BT,1.);add(F.BT+.02,whoosh(.5,250,4200),.45);rush(.2,c['why'],.12,150,800);[squish(.45+i*.10,.13,U(-.5,.5)) for i in range(12)]
for t in np.arange(.55,c['why'],.77):beat(t,.3)
# white cells calmed
rush(c['why'],c['he'],.13,150,900)
for i in range(5):add(c['why']+.25+i*.13,whoosh(.5,400,2600,0),.16,U(-.4,.4));bub(c['calms']+.10+i*.13,.3,U(-.4,.4));soft(c['calms']+.12+i*.13,.16)
# him
room(c['he'],c['men'],.06);add(c['he']+.2,breath(.9),.28);add(c['fever']+.1,breath(.6),.3);creak(c['neck']+.05,.35,.55);whump(c['neck']+.26,.45);creak(c['neck']+.6,.25,.25)
add(c['light']+.04,key(),.8,-.4);add(c['light']+.04,snap(),.5,-.4);cloth(c['light']+.3,.45,.45,.3);add(c['light']+.7,breath(.6),.3)
# name, dive
whump(c['men'],.7);rush(c['men'],c['abx'],.16,140,900);[squish(c['men']+.2+i*.09,.12,U(-.5,.5)) for i in range(10)];add(c['go'],whoosh(1.1,180,2600),.45);add(c['fl']-.02,whoosh(.35,300,3600),.45);[bub(c['fl']+.3+i*.12,.08,U(-.5,.5)) for i in range(10)]
# drug keys, bursts
rush(c['abx'],c['but'],.15,180,1200)
for i in range(16):add(c['abx']+.6+i*.055,key(),.32,U(-.5,.5));bub(c['abx']+.1+i*.06,.07,U(-.5,.5))
for i,q in F.PT.items():
    if q<c['but']:glass(q,.55,pan(F.GP[i][0]),5,.2);whump(q,.22)
# what spills
b=c['but']+.10;glass(b,1.,0,18,.6);whump(b,.8);rush(b,c['body'],.16,150,900);[bub(b+.1+i*.11,.12,U(-.6,.6)) for i in range(24)]
for i in range(4):q=c['but']+.7+i*.42;glass(q,.35,U(-.5,.5),4,.2)
add(c['wall']+.1,key(),.5);add(c['pois']+.1,drop(300),.3)
# anger
rush(c['body'],c['ves'],.17,130,800);[squish(c['body']+.1+i*.13,.2,U(-.6,.6)) for i in range(9)];add(c['over']-.1,bp(nz(1.4),120,900)*np.linspace(.1,1,int(1.4*sr))**1.5,.5);[creak(c['over']+.05*i,.3,.18) for i in range(6)];whump(c['over'],.7)
def drain(a,b,g):rush(a,b,g,200,1700);[bub(a+i*(b-a)/14,.09,U(-.4,.4)) for i in range(14)]
creak(c['ves']+.05,.4,.45);drain(c['ves']+.2,c['brain'],.5)
rush(c['brain'],c['mid'],.2,90,500);creak(c['brain']+.1,1.0,.5);[beat(t,.45) for t in np.arange(c['brain'],c['mid'],.62)];whump(c['skull']+.3,.9);creak(c['skull']+.4,1.,.55)
# nerve: crackle that thins out
rush(c['mid'],c['surv'],.24,150,1200)
for i in range(46):q=rng.random()**1.5;add(c['mid']+.1+q*2.5,snap(),.30*(1-q*.8),U(-.5,.5))
# sound arrives, then nothing
for i in range(5):add(c['surv']+.05+i*.24,bp(nz(.18),300,1400)*np.hanning(int(.18*sr)),.6,-.6 if i%2 else .6)
add(c['wake']+.05,whoosh(.6,120,1500,0),.4);add(c['wake']+.6,bp(nz(.7),90,260),.06)
# rewind
x=np.concatenate([bp(nz(.09),900,5200)*np.linspace(.1,1,int(.09*sr))**2 for _ in range(12)]);add(c['so']+.02,x,.45);add(c['send']-.25,whoosh(.3,300,3800),.45);rush(c['send'],c['dex'],.14,150,900);[(bub(c['send']+i*.06,.12,U(-.5,.5))) for i in range(18)];soft(c['send']+.1,.4)
# two syringes
add(c['dex'],whoosh(.28,400,3600,0),.4,.4);add(c['dex']+.24,key(),.7);add(c['dex']+.24,thud(),.4);add(c['dex']+.08,whoosh(.28,400,3600,0),.35,.4);add(c['dex']+.33,key(),.6);add(c['dex']+.33,thud(),.35)
q=c['first'];add(q+.05,bp(nz(1.4),500,2400)*np.hanning(int(1.4*sr)),.35);[bub(q+.1+i*.09,.10,U(-.4,0)) for i in range(15)];add(q+.35,snap(),.7);add(q+.35,thud(),.5)
# the thought, crossed out
rush(c['wont'],c['never'],.13,150,900);add(c['wont']+.02,whoosh(.16,500,3000,0),.3)
for d in(0,.16):add(c['here']+.02+d,whoosh(.16,900,6000),.45);add(c['here']+.10+d,snap(),.8)
for i,q in F.PT2.items():
    if q<c['never']:soft(q,.28,pan(F.GP[i][0]));glass(q,.10,pan(F.GP[i][0]),2,.2)
# no delay
q=c['never'];add(q+.12,whoosh(.16,500,3000,0),.3);add(q+.55,bp(nz(1.6),500,2400)*np.hanning(int(1.6*sr)),.4);[bub(q+.6+i*.1,.1,-.3) for i in range(14)]
for d in(0,.16):add(q+1.0+d,whoosh(.16,900,6000),.45);add(q+1.08+d,snap(),.8)
for i in range(7):add(c['hour']+.02+i*.11,key(),.75);add(c['hour']+.02+i*.11,snap(),.25)
# hearing test: three plain test beeps
room(c['test'],c['die'],.03);cloth(c['test']+.05,.35,.3)
for q,p in((c['test']+.55,-.8),(c['hear']+.12,.8),(c['hear']+.55,-.8)):add(q,beep(1000,.24),.22,p)
# quiet
rush(c['die'],D-.1,.12,150,800);[soft(c['die']+.25+i*.10,.22,U(-.5,.5)) for i in range(9)];soft(c['let']+.1,.6);soft(c['let']+.35,.4);[bub(c['let']+.2+i*.14,.08,U(-.5,.5)) for i in range(9)];add(D-.45,whoosh(.45,250,2400),.45)
done('/home/claude/px/vid/quietburst/mix.wav',((0,c['he']),(c['men'],c['surv']),(c['so'],c['dex']),(c['wont'],c['never']),(c['die'],D)))
