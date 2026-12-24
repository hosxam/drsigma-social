import math
import sys;sys.path[:0]=['/home/claude/px/vid/thirstycells','/home/claude/px']
import sndlib as L;L.load('thirstycells','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
for k in('days','salty','pulls','even','shr','adapt','pour','thin','packed','pull','seiz','didnt','resc','sal','near','stay','after','check','skin','jit','drier','thirst'):cut(c[k])
nz_=lambda d:rng.standard_normal(int(d*sr))
def env(a,k=16):return a*np.exp(-np.arange(len(a))/sr*k)
def whump(t,g=.6):add(t,thud(),g);add(t,env(bp(nz_(.25),60,300),14),g)
def squish(t,g=.3,p=0.):add(t,env(bp(nz_(.22),180,1100),16),g,p);add(t+.02,drop(230),g*.3,p)
def bub(t,g=.05,p=0.):add(t,drop(340+rng.random()*420),g,p)
def rush(a,b,g=.3,l=180,h=1500,p=0.):d=b-a;x=bp(nz_(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*10,(d-k)*8))*(.7+.3*np.sin(2*np.pi*1.7*k)),g,p)
def dripp(t,g=.5,p=0.):add(t,drop(620),g,p);add(t+.03,drop(410),g*.5,p)
def beat(t,g=.25):add(t,thud(),g);add(t+.17,thud(),g*.55)
def grit(a,b,n,g=.2,p=0.):                                   # salt grains
    for t in np.linspace(a,b,n):add(t+rng.uniform(0,.03),env(bp(nz_(.03),2500,8500),120),g*rng.uniform(.5,1.2),p+rng.uniform(-.3,.3))
def machine(a,b,g=.22,s=.30):                                # belts: rumble, rollers, clacks
    rush(a,b,g*.7,50,260);rush(a,b,g*.22,900,2600)
    for i,t in enumerate(np.arange(a+.06,b-.05,s)):add(t,snap(),g*(1. if i%2 else .6),-.25 if i%2 else .25)
def strike(t):
    for d in(0,.16):add(t+d-.02,whoosh(.16,900,6000),.5);add(t+d+.05,snap(),.85)
def swing(t,g=.35,p=0.):add(t,whoosh(.35,250,2200),g,p)
import film as FM
def stream(a,b,g=.4):rush(a,b,g,700,5200,.25);rush(a,b,g*.7,200,900,.25);[bub(t+rng.uniform(0,.03),g*.32,.25) for t in np.arange(a,b,.055)]
def fall(ds,a,b,g=.62):
    for d in ds:
        if a<d+FM.FALL<b:dripp(d+FM.FALL,g,.25)
def ratchet(a,b,n=7,g=.45):[add(t,snap(),g,.3) for t in np.linspace(a,b,n)];[add(t+.012,key(),g,.3) for t in np.linspace(a,b,n)]
def cubes(a,b,n,g=.2):[add(t+rng.uniform(0,.05),env(bp(nz_(.05),1800,7000),80),g*rng.uniform(.5,1.2),rng.uniform(-.5,.5)) for t in np.linspace(a,b,n)]
stream(0,.55,.5);ratchet(.12,.50);whump(.50,.3);fall(FM.D1,0,c['days']);add(1.3,breath(.6,1),.07,-.3);add(2.7,breath(.6,0),.06,-.3)
a=c['days'];rush(a,c['salty'],.34,140,1500);[bub(t,.13,rng.uniform(-.4,.4)) for t in np.arange(a+.1,c['salty'],.09)];squish(a+.5,.35);squish(a+1.6,.4);squish(a+2.5,.3);[add(c['lost']-.25+i*.10,key(),.4) for i in range(12)]
a=c['salty'];rush(a,c['pulls'],.18,70,460);cubes(a,c['pulls'],34,.24);beat(a+.3,.35);beat(a+.95,.4);whump(a+.03,.5)
a=c['pulls'];whump(a+.05,.6);add(a+.2,whoosh(.7,200,1600,0),.4,-.3);rush(a+.3,c['even'],.30,200,1900,-.2);[bub(t,.15,-.3) for t in np.arange(a+.4,c['even'],.075)];cubes(a,c['even'],16,.16);squish(c['drag']+.3,.4);squish(c['drag']+.9,.4)
a=c['even'];rush(a,c['shr'],.26,120,1000);[bub(t,.15,rng.uniform(-.4,.4)) for t in np.arange(a,c['shr'],.07)];whump(a+.05,.5);beat(a+.5,.3)
a=c['shr'];[squish(a+.1+i*.22,.45,-.2+.2*i) for i in range(4)];rush(a,c['adapt'],.22,200,1600,-.3);[add(a+.1+i*.12,env(bp(nz_(.09),900,3200),45),.20,.2) for i in range(7)]
a=c['adapt'];whump(a+.03,.45);rush(a,c['pour'],.09,60,300)
for i in range(30):t=c['make']+(c['hold']-c['make'])*1.1*(i/30);add(t,snap(),.34,rng.uniform(-.5,.5));bub(t+.02,.10,rng.uniform(-.5,.5))
[bub(c['hold']+i*.085,.17,rng.uniform(-.5,.5)) for i in range(16)];squish(c['hold']+.3,.2)
a=c['pour'];ratchet(a+.25,a+.75);stream(a+.35,c['thin'],.62);whump(a+.75,.5);whump(c['fast']-.05,.7)
a=c['thin'];add(a,whoosh(.5,200,2600),.55);rush(a,c['packed'],.42,120,1500);[bub(t,.16,rng.uniform(-.5,.5)) for t in np.arange(a,c['packed'],.06)]
a=c['packed'];whump(a+.05,.6);rush(a,c['pull'],.10,60,260);[add(a+.2+i*.16,snap(),.28,rng.uniform(-.4,.4)) for i in range(7)]
a=c['pull'];rush(a,c['rush'],.26,120,1100);add(a+.3,whoosh(.9,200,2200),.45);[bub(t,.14,-.2) for t in np.arange(a+.2,c['rush'],.08)]
a=c['rush'];rush(a,c['seiz'],.62,160,2600);[bub(t,.2,rng.uniform(-.4,.4)) for t in np.arange(a,c['seiz'],.045)];[squish(a+.3+i*.2,.5+.05*i) for i in range(5)];whump(c['swell']+.05,.8);[add(c['swell']+i*.09,env(bp(nz_(.10),120,900),30),.4) for i in range(6)]
a=c['seiz'];whump(a+.06,.8)
for i in range(10):add(a+.06+i*.066,snap(),.62*math.exp(-i*.13) if False else .62*float(np.exp(-i*.13)),-.4 if i%2 else .4);add(a+.06+i*.066,thud(),.34*float(np.exp(-i*.13)),-.4 if i%2 else .4)
a=c['didnt'];whump(a+.05,.6);cubes(a,c['resc'],12,.22);add(a+.3,shimmer(.5),.08)
a=c['resc'];stream(a,c['shock']-.12,.5);strike(a+.18);add(c['shock']-.14,whoosh(.4,300,4200,0),.5);[add(c['shock']-.1+i*.05,key(),.5) for i in range(8)]
a=c['shock'];add(a+.3,breath(.5,1),.10,-.3);beat(a+.35,.3);beat(a+.62,.3)
a=c['sal'];whump(a+.08,.5);stream(a+.1,c['near'],.60);squish(a+.3,.35);squish(a+.8,.35)
a=c['near'];rush(a,c['stay'],.32,90,700);cubes(a,c['stay'],26,.24);beat(a+.3,.4);beat(a+.85,.4)
a=c['stay'];rush(a,c['after'],.24,90,650,-.4);cubes(a,c['after'],14,.15);beat(a+.3,.36);beat(a+.9,.36);whump(a+.05,.45)
a=c['after'];stream(a,a+.6,.4);ratchet(a+.15,c['spread']-.35,9);fall(FM.D2,a,c['hours']+.12)
a=c['spread'];whump(a+.1,.4);[add(t,snap(),.36 if i%2 else .5,-.4) for i,t in enumerate(np.arange(a+.1,c['check'],.13))];rush(c['hours']+.1,c['check'],.14,80,500)
a=c['check'];
for i in range(4):t=a+.10+i*.36;add(t,whoosh(.2,500,3500),.35,-.5+i*.33);add(t+.16,ting((2300,3700))[:9000],.10,-.5+i*.33);whump(t+.16,.35)
a=c['skin'];add(a+.02,whoosh(.25,300,2000),.3);[squish(a+.28+i*.30,.42) for i in range(3)];add(a+.3,env(bp(nz_(.14),900,3000),20),.35)
a=c['jit'];[add(t,env(bp(nz_(.05),500,2600),60),.42,-.4 if i%2 else .4) for i,t in enumerate(np.arange(a+.05,c['drier']-.03,.06))];add(a+.2,breath(.4,1),.08)
a=c['drier'];[add(a+.15+i*.07,key(),.45) for i in range(13)];whump(a+.95,.5);add(a+.2,breath(.6,0),.10)
a=c['thirst'];fall(FM.D3,a,D);whump(a+.04,.3);add(c['give'],breath(.6,1),.07,-.3);whump(c['just']+.02,.45)
done('/home/claude/px/vid/thirstycells/mix.wav',((c['days'],c['pour']),(c['thin'],c['seiz']),(c['near'],c['after'])))
