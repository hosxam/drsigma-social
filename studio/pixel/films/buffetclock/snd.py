import math
import sys;sys.path[:0]=['/home/claude/px/vid/buffetclock','/home/claude/px']
import film as F,os;os.chdir('/home/claude/px')
import sndlib as L;L.load('buffetclock','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
for k in('bath','cant','back','morn','leaves','sits','few','takes','ready','hits','sig','virus','heat','kills','abx','sips','fever','sick','served'):cut(c[k])
nz_=lambda d:rng.standard_normal(int(d*sr))
def env(a,k=16):return a*np.exp(-np.arange(len(a))/sr*k)
def whump(t,g=.6):add(t,thud(),g);add(t,env(bp(nz_(.25),60,300),14),g)
def squish(t,g=.3,p=0.):add(t,env(bp(nz_(.22),180,1100),16),g,p);add(t+.02,drop(230),g*.3,p)
def bub(t,g=.05,p=0.):add(t,drop(340+rng.random()*420),g,p)
def rush(a,b,g=.3,l=180,h=1500):d=b-a;x=bp(nz_(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*6,(d-k)*8))*(.7+.3*np.sin(2*np.pi*1.7*k)),g)
def clink(t,g=.3,p=0.,f=2100):x=T(.22);add(t,sum(np.sin(2*np.pi*f*q*x)*np.exp(-x*(30+9*i)) for i,q in enumerate((1,1.83,2.71,3.94)))/4,g,p)
def ticks(a,b,s=.5,g=.35,p=.45):
    for t in np.arange(a,b,s):add(t,key(),g,p)
def beat(t,g=.25):add(t,thud(),g);add(t+.17,thud(),g*.55)
def room(a,b,g=.05):          # murmur of a dining room with far cutlery
    rush(a,b,g,200,900)
    for t in np.arange(a+.15,b-.1,.55):clink(t+rng.random()*.3,.05,rng.uniform(-.7,.7),1700+rng.random()*900)
# hook: spoon, bite, three hours in a blink, then the floor
room(0,c['four'],.09);add(0,whoosh(.24,500,4000),.40,.3);clink(.24,.42,.1);squish(.30,.45);[squish(.52+j*.2,.20) for j in range(2)];clink(.60,.2,.4)
ticks(c['four'],c['bath'],.042,.5,0);add(c['four']-.02,whoosh(.55,250,4200),.45);whump(c['four']+.40,.6)
whump(c['bath']+.30,.95);add(c['bath']+.28,snap(),.4);rush(c['bath'],c['cant'],.05,90,420);add(c['bath']+.6,breath(.7,0),.14)
for t in np.arange(c['how']+.05,c['cant']-.1,.45):beat(t,.42)
squish(c['how']+.2,.3)
# one germ settles down
rush(c['cant'],c['back'],.09,140,900);add(c['cant'],whoosh(1.2,200,1500,0),.25,-.3);squish(c['move']+.42,.45);whump(c['move']+.44,.3);ticks(c['move'],c['back'],.13,.30)
for j in range(15):squish(c['mult']+(c['back']-.35-c['mult'])*math.log2(j+2)/4.05 if False else c['mult']+2.4*np.log2(j+2)/4.05,.24,rng.uniform(-.5,.5))
# tape backwards
x=whoosh(1.1,400,5200)[::-1];add(c['back']+.03,x,.55);[add(c['back']+.05+j*.04,key(),.40,-.6+j*.045) for j in range(26)];add(c['back']+.1,shimmer(.9),.10);whump(c['morn']-.12,.4)
# the hand
room(c['morn'],c['leaves'],.05);add(c['cook']-.2,whoosh(.6,250,2200),.30);squish(c['touch']+.05,.65);whump(c['touch']+.05,.35);squish(c['touch']+.45,.4,.2);squish(c['touch']+.85,.3,-.2);add(c['leaves']-.36,whoosh(.4,300,2600,0),.3)
rush(c['leaves'],c['sits'],.07,120,700);[bub(c['leaves']+.3+j*.21,.14,rng.uniform(-.4,.4)) for j in range(9)];whump(c['staph']+.02,.35)
# the warm hours
add(c['sits'],hiss(c['few']-c['sits']),.05,.3);ticks(c['sits'],c['few'],.10,.34);room(c['sits'],c['few'],.05)
# doubling: every pop is another pair
a=c['few']
for j in range(90):u=(j/90)**.55;t=a+u*2.3;bub(t,.07+.05*u,rng.uniform(-.8,.8));(j%3==0) and squish(t,.07+.08*u,rng.uniform(-.6,.6))
rush(a,c['takes'],.12,120,1000)
for j in range(26):t=c['grow']+(j/26)**.8*(c['takes']-c['grow']-.05);add(t,rev(drop(900+rng.random()*500),.3,.3),.09,rng.uniform(-.7,.7))
ticks(a,c['takes'],.12,.28)
# spoonful
room(c['takes'],c['ready'],.05);add(c['takes'],whoosh(.4,400,3000),.35,.4);squish(c['takes']+.40,.6);clink(c['takes']+.52,.45,.1);add(c['takes']+.65,whoosh(.6,250,2400),.35)
rush(c['ready'],c['hits'],.10,90,500);[add(c['ready']+.1+j*.1,rev(drop(800+rng.random()*700),.3,.3),.08,rng.uniform(-.6,.6)) for j in range(10)];whump(c['ready']+.1,.4)
# into the gut and up the nerve
for j in range(16):squish(c['hits']+.10+j*.028,.24,rng.uniform(-.6,.6))
whump(c['hits']+.24,.8);rush(c['hits'],c['sig'],.14,120,1000)
add(c['sig'],whoosh(1.1,250,3600),.45);[add(c['sig']+.08+j*.105,snap(),.30,-.4+.08*j) for j in range(10)];add(c['sig']+.95,zap(),.30);whump(c['sig']+1.0,.5)
for j in range(5):add(c['ans']+.15+j*.24,snap(),.24)
add(c['ans']+.15,whoosh(.35,200,1600),.35);whump(c['ans']+.45,.5)
h=c['out']+.10;add(h-.02,snap(),1.);whump(h,1.1);add(h,zap(),.35);add(h+.03,whoosh(.6,300,4200,0),.55)
# the wrong answer and the two clocks
whump(c['virus']+.10,.5);rush(c['virus'],c['heat'],.05,90,420);ticks(c['virus']+.3,c['look'],.5,.45)
add(c['look'],whoosh(.3,300,2800),.35);whump(c['look']+.25,.4);[add(c['look']+.35+j*.05,key(),.4,-.3) for j in range(5)];snapt=c['look']+.6;add(snapt,snap(),.5)
for j in range(26):add(c['usual']+j*.043,key(),.34,-.5+j*.04)
add(c['usual']+1.1,snap(),.4,.5)
for d in(0,.16):add(c['two']+.10+d,whoosh(.16,900,6000),.5);add(c['two']+.16+d,snap(),.9)
# fire
add(c['heat']+.18,clink and thud(),.7);clink(c['heat']+.2,.35,0,900);add(c['heat']+.05,hiss(c['abx']-c['heat']),.16);rush(c['heat'],c['kills'],.22,70,360);[add(c['heat']+.3+j*.07,key(),.22,rng.uniform(-.6,.6)) for j in range(14)]
for j in range(60):t=c['kills']+.12+.95*rng.random();add(t,snap(),.20,rng.uniform(-.8,.8));(j%4==0) and add(t,hiss(.12),.12,rng.uniform(-.5,.5))
rush(c['kills'],c['abx'],.10,120,800);whump(c['surv']+.05,.5);[add(c['surv']+.1+j*.12,rev(drop(880+rng.random()*500),.3,.3),.10,rng.uniform(-.6,.6)) for j in range(10)]
# nobody home
add(c['abx']-.05,whoosh(.45,300,2400,0),.35);squish(c['abx']+.40,.3);rush(c['abx'],c['sips'],.08,120,800);add(c['noinf']-.10,snap(),.8);whump(c['noinf']-.08,.35)
for j in range(20):bub(c['noinf']+j*.05,.08,rng.uniform(-.8,.8))
for j in range(3):add(c['noinf']+.35+j*.38,whoosh(.32,500,2600),.16,(-1)**j*.6)
# water, tomorrow
add(c['sips'],whoosh(.3,300,2200),.25);clink(c['sips']+.28,.35)
for j in range(3):t=c['sips']+.30+j*.42;add(t,bp(nz_(.22),900,3800)*np.sin(np.pi*np.arange(int(.22*sr))/sr/.22),.16);[bub(t+.05+k*.05,.16,.1) for k in range(4)];squish(t+.26,.16)
add(c['better']+.42,whoosh(.35,900,6000),.45,.4);add(c['better']+.80,snap(),.5,.4);add(c['better']+.9,breath(.9),.10)
# red flags
for k in('fever','blood','water'):add(c[k]-.05,whoosh(.2,400,3000),.35);whump(c[k]+.16,.65)
for d in(.3,.38):add(c['water']+d,snap(),.8,.5)
beat(c['water']+.75,.4);whump(c['checked']+.02,.6);beat(c['checked']+.35,.4)
# served
room(c['sick'],D,.06);ticks(c['sick']+.05,c['sick']+.6,.04,.45,0);whump(c['sick']+.6,.5);add(c['catch']-.03,whoosh(.4,300,2600),.3)
add(c['served'],whoosh(.35,400,3000),.35,.4);squish(c['served']+.33,.6);clink(c['served']+.46,.45);add(c['served']+.62,whoosh(.8,200,2600),.4)
done('/home/claude/px/vid/buffetclock/mix.wav',((c['cant'],c['back']),(c['hits'],c['sig']),(c['abx'],c['sips'])))
