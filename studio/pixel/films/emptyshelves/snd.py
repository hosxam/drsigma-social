import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('emptyshelves','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import numpy as np
c=C;R=lambda:rng.random();U=lambda a,b:rng.uniform(a,b);LOOP=c['bempty']+1.05
for k in('two','visit','where','fac','each','now','dinner','live','cells','does','tired','multi','cut','food','give','dose','once','weeks','cheeks','dont','check','bfull'):cut(c[k])
cut(LOOP)
def nz(d,l,h,k):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*k)
def tk(t,g=.06,p=0):add(t,nz(.018,1800,5200,200),g,p)
def pop(t,g=.05,p=0,f=520):add(t,drop(f),g,p)
def clunk(t,g=.4,p=0):add(t,nz(.14,120,700,26),g,p);add(t+.01,nz(.05,900,3600,70),g*.7,p)
def brick_(t,g=.25,p=0):add(t,nz(.05,500,2400,80),g,p);add(t+.03,nz(.03,1800,4200,120),g*.5,p)
def gulp(t,g=.16):add(t,drop(150),g);add(t+.05,nz(.09,200,900,38),g*.8);add(t+.02,drop(240),g*.4)
def glass(t,g=.12,p=0):add(t,nz(.05,3200,8000,80),g,p);add(t+.02,nz(.09,2400,6000,50),g*.6,p)
def swallow(a,b,s=.46):[gulp(t) for t in np.arange(a,b,s)]
def hall(a,b,g=.06,rate=1.6):
    x=T(b-a);add(a,bp(rng.standard_normal(len(x)),60,220)*(.7+.3*np.sin(2*np.pi*rate*x))*np.minimum(1,np.minimum(x,b-a-x)*5),g*2.2)
    for t in np.arange(a+.05,b-.05,1/rate):clunk(t,.17,-.3);add(t+.16,nz(.12,2500,8000,30),.07,-.3)
    for t in np.arange(a,b,.19):tk(t,.05,U(-.5,.5))
def crate_(t,p=0):clunk(t+.20,.75,p);add(t+.2,thud(),.5,p);[glass(t+.22+i*.035,.24,p+U(-.2,.2)) for i in range(6)];add(t,whoosh(.26,200,1800),.25,p)
# hook
add(.12,whoosh(.36,400,4200),.42);add(.40,nz(.16,300,1500,16),.3,-.3);swallow(.50,c['why']-.1,.40);[pop(.5+i*.17,.035,-.3,300+40*(i%4)) for i in range(9)];swallow(c['why']+.4,c['two']-.2,.5)
add(c['two']+.05,nz(.1,300,1400,30),.2,-.3)
for i,p in enumerate((.2,.4)):pop(c['every1']+.10+.42*i,.12,p,420)
add(c['healthy']+.05,thud(),.4)
# into the bone
add(c['visit']+.05,whoosh(.6,120,1600),.34);add(c['visit']+.2,shimmer(.35),.05);add(c['where']-.05,whoosh(1.3,100,1500),.34)
for i in range(9):pop(c['where']+.1+i*.13,.03,U(-.5,.5),200)
# factory
hall(c['fac'],c['each'],.07);[(add(c['fac']+.25+i*.62,whoosh(.4,500,2500),.10,.1),brick_(c['fac']+.80+i*.62,.34,-.3)) for i in range(4)]
add(c['each'],whoosh(.4,200,2000),.3)
for i in range(4):brick_(c['needs']+.10*i-.02,.42,(-.3,.3)[i%2]);pop(c['hold']+.30+.11*i,.09,(-.3,.3)[i%2],600)
# deliveries
for i in range(12):add(c['now']+.20+i*.045,nz(.05,700,3200,60),.20)
clunk(c['now']+.80,.4);crate_(c['m1']-.20,-.3);crate_(c['m2']-.20,.3);crate_(c['m3']-.16,0)
for i,t in enumerate((.17,.35,.52,.70)):brick_(c['hard']+t,.36*.72**i,.05)
# dinner
glass(c['dinner']+.05,.16,-.2);add(c['full']-.18,nz(.4,150,700,8),.24);[pop(c['full']-.1+i*.09,.06,.1,170) for i in range(4)]
add(c['back'],nz(.55,900,4200,5),.18,.2);glass(c['back']+.02,.14,.1);add(c['back']+.05,whoosh(.55,300,2400),.26,.4)
# stores go down
hall(c['live'],c['bare0'],.07,1.6);[brick_(t,.22,U(-.1,.5)) for t in np.linspace(c['lives']-.2,c['bare']-.1,14)]
hall(c['bare0'],c['cells'],.04,.9);add(c['bare0']+.05,whoosh(1.0,120,1500,0),.36);add(c['bare']+.05,thud(),.5)
x=T(c['does']-c['cells']);add(c['cells'],bp(rng.standard_normal(len(x)),80,260)*np.minimum(1,np.minimum(x,x[-1]-x)*5),.14)
for t in np.arange(c['cells']+.1,c['does'],.33):tk(t,.10);add(t,nz(.08,200,800,40),.12)
add(c['does']+.2,breath(.6),.11);add(c['tired'],breath(.6),.12);add(c['cranky']+.05,nz(.2,300,1400,12),.14);[brick_(c['cranky']+.2+i*.16,.10) for i in range(2)]
for t in np.arange(c['chew']+.05,c['multi']-.1,.14):add(t,nz(.09,2200,8000,34),.26,U(-.2,.2))
# jar
clunk(c['multi']+.05,.4);[tk(c['multi']+.08+i*.03,.16,U(-.3,.3)) for i in range(16)];brick_(c['notn']+.10,.16,-.5);[add(c['notn']+.02+i*.16,snap(),.55) for i in(0,1)]
[add(c['cut']+.10+i*.16,snap(),.5) for i in(0,1)];add(c['half'],nz(.55,250,1300,3),.26);[pop(c['half']+i*.07,.05,.2,240) for i in range(7)];clunk(c['half']+.06,.25)
glass(c['food']+.06,.20);[add(c['food']+.28+i*.12,nz(.05,400,1800,60),.16) for i in range(4)]
add(c['give']+.05,whoosh(.4,400,2800),.28,.4);[pop(t,.12,-.3,560) for t in np.arange(c['give']+.6,c['dose']-.05,.588)]
clunk(c['dose']+.04,.45);[tk(c['dose']+.08+i*.045,.16,-.4) for i in range(8)]
add(c['once'],whoosh(.6,300,2200),.20);add(c['juice']+.05,nz(.75,500,3200,1.6),.24);[pop(c['juice']+.1+i*.06,.05,0,380+20*i) for i in range(10)];add(c['juice']+.05,nz(.2,300,1500,14),.2,.4)
hall(c['weeks'],c['cheeks'],.08,1.9);[brick_(c['weeks']+.6+i*.08,.18,-.3) for i in range(3)]
add(c['cheeks']+.02,whoosh(.8,300,2600),.18);add(c['cheeks']+.2,breath(.5),.09);add(c['normal'],nz(.06,1400,5200,50),.30);add(c['normal']+.08,nz(.12,1600,6000,28),.34)
hall(c['dont'],c['check'],.06,1.5);[brick_(t,.24,U(-.1,.5)) for t in np.linspace(c['still'],c['check']-.1,16)]
for t in(c['least'],c['least']+.42,c['least']+.78):add(t,snap(),.6);add(t+.02,nz(.1,700,3000,36),.36);add(t+.03,thud(),.30)
add(c['check']+.1,whoosh(.35,300,2600),.28,.3);glass(c['check']+.40,.24,.3);clunk(c['check']+.54,.25)
swallow(c['bfull']+.2,c['bempty']-.1,.46);add(c['bempty']-.02,whoosh(.4,200,1800,0),.36);add(c['bempty']+.24,thud(),.6)
x=T(.9);add(c['bempty']+.2,bp(rng.standard_normal(len(x)),90,420)*np.linspace(1,0,len(x)),.20)
add(LOOP+.30,whoosh(.3,400,2600),.2);gulp(LOOP+.66,.14);gulp(D-.18,.12)
done('/home/claude/px/vid/emptyshelves/mix.wav',())
