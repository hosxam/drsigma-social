import sys;sys.path[:0]=['/home/claude/px/vid/nightbiscuit','/home/claude/px']
import sndlib as L;L.load('nightbiscuit','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C
for k in('what','follow','duo','eats','soak','awake','most','but','clue','cant','germ','pain','test','kill','stop','turn','black','hosp','end'):cut(c[k])
cut(c['hole']-.10)
nz_=lambda d:rng.standard_normal(int(d*sr))
def env(a,k=16):return a*np.exp(-np.arange(len(a))/sr*k)
def whump(t,g=.6):add(t,thud(),g);add(t,env(bp(nz_(.25),60,300),14),g)
def squish(t,g=.3,p=0.):add(t,env(bp(nz_(.22),180,1100),16),g,p);add(t+.02,drop(230),g*.3,p)
def bub(t,g=.05,p=0.):add(t,drop(340+rng.random()*420),g,p)
def rush(a,b,g=.3,l=180,h=1500):d=b-a;x=bp(nz_(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*6,(d-k)*8))*(.7+.3*np.sin(2*np.pi*1.7*k)),g)
def crunch(t,g=.25,n=6):
    for j in range(n):add(t+j*.018+rng.random()*.010,snap(),g*(1-.11*j),rng.uniform(-.25,.25))
    add(t,env(bp(nz_(.14),900,5200),34),g*.9);add(t,env(bp(nz_(.12),200,900),30),g*.6)
def clink(t,g=.3,p=0.,f=2100):x=T(.22);add(t,sum(np.sin(2*np.pi*f*q*x)*np.exp(-x*(30+9*i)) for i,q in enumerate((1,1.83,2.71,3.94)))/4,g,p)
def hiss(t,g=.3,p=0.):add(t,env(bp(nz_(.45),2600,9000),9),g,p)
def dripp(t,g=.55,p=.1):add(t,drop(620),g,p);add(t+.03,drop(410),g*.5,p);hiss(t+.03,g*.42,p)
def beat(t,g=.25):add(t,thud(),g);add(t+.17,thud(),g*.55)
def ticks(a,b,s=.5,g=.35,p=-.45):
    for t in np.arange(a,b,s):add(t,key(),g,p)
def creak(t,g=.3):
    for i in range(9):add(t+i*(.05+.004*i),env(bp(nz_(.03),500,1500),90),g*(.6+.4*(i%2)),.4)
# the bite in the dark; fridge hum of a sleeping house
rush(0,c['what'],.05,50,180);add(0,whoosh(.18,500,4000),.35);crunch(.20,1.1,8);whump(.20,.35)
for i in range(5):crunch(.72+i*.53,.26 if .72+i*.53<c['what']-.1 else 0,4)
for j in range(9):add(.45+j*.06,key(),.16,rng.uniform(-.4,.4))
ticks(.5,c['what'],.5,.40)
add(c['bis']+.5,breath(.8,0),.06)
# crumbs into the wound
for j in range(16):add(c['what']+.25+j*.095,snap(),.16,rng.uniform(-.4,.4));bub(c['what']+.3+j*.1,.07)
rush(c['what'],c['follow'],.12,120,800)
# down
add(c['follow'],whoosh(1.1,180,1900,0),.45);rush(c['follow'],c['hole'],.18,140,1100);squish(c['follow']+.35,.5);[squish(c['follow']+.8+j*.33,.24) for j in range(8)];whump(c['bend'],.5);squish(c['bend']+.1,.4)
whump(c['duo']+.03,.45);whump(c['wall']+.05,.4);beat(c['wall']+.3,.3);whump(c['hole'],.6);squish(c['hole']+.05,.35)
rush(c['hole'],c['eats'],.12,120,900);[bub(c['acid']+j*.19,.08,.5) for j in range(9)]
for h in F.HIT1:dripp(h)
for t in np.arange(c['lands']+.1,c['eats']-.2,.45):beat(t,.4)
# he eats
add(c['eats']+.05,whoosh(.28,500,3800),.3,.3);crunch(c['eats']+.36,1.,8);crunch(c['eats']+.72,.25,4)
a=c['soak'];rush(a,c['awake'],.12,120,900);squish(a+.1,.6);squish(a+.35,.45);[add(a+.05+j*.05,snap(),.16,rng.uniform(-.3,.5)) for j in range(14)]
for h in F.HIT2:
    if h<c['two']:add(h,drop(300),.22,.1);squish(h+.02,.22)
add(c['rest']+.2,breath(.9,0),.07)
for t in np.arange(c['two']+.1,c['gone']+.4,.062):add(t,key(),.42,.5)
add(c['two']+.2,whoosh(1.2,160,1500,0),.4,-.3);[squish(c['two']+.4+j*.2,.22,-.4) for j in range(6)]
for h in F.HIT3[:-1]:dripp(h,.85)
beat(c['isnt']+.5,.35);beat(c['drip']+.12,.5);beat(c['drip2']+.12,.6)
# awake
whump(c['awake']+.12,1.);add(c['awake']+.10,breath(.5,1) if False else whoosh(.32,500,3000),.45);creak(c['awake']+.2,.35)
for t in np.arange(c['awake']+.35,c['most'],.4):beat(t,.5)
# the easy answer
whump(c['ulcer']-.55,.5)
for d in(0,.16):add(c['but']-.30+d,whoosh(.16,900,6000),.5);add(c['but']-.24+d,snap(),.85)
a=c['but'];rush(a,c['clue'],.16,130,1000);[squish(a+.45+j*.13,.26,rng.uniform(-.3,.3)) for j in range(9)];[bub(a+.4+j*.09,.12,rng.uniform(-.5,.5)) for j in range(20)];hiss(c['eating']+.45,.5,-.3);hiss(c['eating']+.9,.45,-.3);beat(c['eating']+.5,.5);beat(c['eating']+1.,.55)
# half
squish(c['clue']+.4,.3,-.5);squish(c['clue']+.55,.3,.5);whump(c['half'],.4)
for i in range(10):add(c['half']+.12+i*.05,snap(),.38,-.6+i*.13)
whump(c['half']+.6,.45);add(c['half']+.62,snap(),.6,-.5)
# the biscuit slides off, the hole stays
a=c['cant'];rush(a,c['germ'],.12,120,900);squish(a+.05,.5);[squish(a+.5+j*.14,.24,-.3) for j in range(6)];dripp(c['find']+.25,.7);dripp(c['find']+.75,.7);whump(c['find']+.05,.4)
# culprits
a=c['germ'];rush(a,c['pain'],.22,200,1600);[bub(a+.05+j*.12,.13,rng.uniform(-.6,.6)) for j in range(16)];whump(a+.95,.45)
whump(c['pain']+.03,.5)
for i in range(7):t=c['pain']+.32+i*.05;clink(t,.34,rng.uniform(-.5,.5),1500+rng.random()*500);add(t,snap(),.5,rng.uniform(-.4,.4))
add(c['test']+.05,breath(.75,0),.22);[bub(c['test']+.1+j*.09,.08) for j in range(8)]
t=c['kill']+.12;whump(t,.9);hiss(t,.8);[bub(t+.05+j*.035,.17,rng.uniform(-.6,.6)) for j in range(14)]
for d in(0,.16):add(c['stop']+.10+d,whoosh(.16,900,6000),.5);add(c['stop']+.16+d,snap(),.85)
whump(c['stop']+.14,.6)
# the tap
a=c['turn'];rush(a,c['weeks']+.3,.34,900,5000)
for i in range(13):t=a+.18+i*.095;add(t,env(bp(nz_(.06),700,2600),60),.42,.4);add(t,key(),.3,.4)
whump(c['weeks']+.35,.5);dripp(a+.25,.5);dripp(a+.62,.4)
for i in range(4):add(c['weeks']-.05+i*.26,whoosh(.12,1000,6000),.3,-.4);add(c['weeks']+.02+i*.26,snap(),.45,-.4)
add(c['heal'],whoosh(.7,180,1400,0),.25);squish(c['heal']+.15,.22)
# warning
whump(c['black']+.02,.9);rush(c['black']+.05,c['hosp'],.35,150,900);beat(c['black']+.4,.5)
for i in range(6):add(c['hosp']+.03+i*.143,key(),.6,-.5 if i%2 else .5)
whump(c['hosp']+.02,.9);rush(c['hosp'],c['end'],.12,80,400)
# asleep
rush(c['end'],D-.05,.05,50,180);ticks(c['end']+.25,D-.1,.5,.36)
add(c['sleep']-.1,breath(1.1,0),.13);add(c['nob']+.25,breath(1.2,0),.08);add(c['nob']+.05,whoosh(.7,250,1500,0),.2,-.4);clink(c['nob']+.95,.10,-.3)
done('/home/claude/px/vid/nightbiscuit/mix.wav',((c['what'],c['eats']),(c['soak'],c['awake']),(c['but'],c['clue']),(c['cant'],c['pain'])))
