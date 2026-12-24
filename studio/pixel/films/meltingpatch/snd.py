import sndlib as L;L.load('meltingpatch','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
for k in('lung','why','watch','wakes','but','small','tell','letgo','brain','trial','strain','without','this','thin','crash','right','now','open','same','drug','key'):cut(c[k])
def nz(d,l,h):return bp(rng.standard_normal(int(d*sr)),l,h)
def bub(t,g=.05,p=0.):add(t,drop(300+rng.random()*420),g,p)
def bubs(a,b,rate,g=.045):
    t=a
    while t<b:bub(t,g*(.6+.8*rng.random()),rng.uniform(-.6,.6));t+=(.5+rng.random())/rate
def beat(t,g=.24):add(t,thud(),g);add(t+.21,thud(),g*.55)
def rustle(t,g=.2,d=.4,p=0.):q=T(d);add(t,nz(d,900,5200)*np.sin(np.pi*q/d)*(.5+.5*np.abs(np.sin(2*np.pi*9*q))),g,p)
def snip(t,g=.3,p=0.):q=T(.05);add(t-.045,nz(.05,3500,11000)*np.sin(np.pi*q/.05),g*.8,p);q=T(.04);add(t,nz(.04,2200,9000)*np.exp(-q*120),g*1.5,p);add(t,snap(),g*.6,p)
def twang(t,g=.2,p=0.):q=T(.10);add(t,np.sin(2*np.pi*(210-700*q)*q)*np.exp(-q*42),g,p)
def crossout(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+d+.06,snap(),.8)
def pour(a,b,g=.16):d=b-a;q=T(d);add(a,nz(d,260,1300)*np.minimum(1,np.minimum(q*5,(d-q)*5))*(.75+.25*np.sin(2*np.pi*5*q)),g)
def mon(a,b,f=880,r=1.4,g=.055):
    t=np.ceil(a*r)/r
    while t<b:add(t,beep(f,.06),g,.35);t+=1/r
# steady monitor behind everything until the crash
mon(.2,c['but'],g=.05);mon(c['trial'],c['crash']+.3,g=.05);mon(c['key'],D-.1,g=.06)
for i,t in enumerate(np.linspace(c['crash']+.35,c['crash']+1.0,6)):add(t,beep(840-60*i,.07),.07,.35)
mon(c['stay']+.1,c['open']+.9,520,2.1,.06)
# hook: hand shoots in, stops dead
add(.0,whoosh(.36,300,4200),.62,.4);add(.33,rev(thud(),.4,.4),.95,.2);add(.34,snap(),.5,.3);rustle(.36,.16,.4,.4)
add(c['lung']+.06,whoosh(.32,260,2400),.30);add(c['lung']+.30,ting((1500,2300)),.05)
rustle(c['why']+.4,.18,.9,.4);add(c['why']+.05,thud(),.3)
add(c['watch']+.15,whoosh(1.0,140,1900),.36)
# scissors wake
bubs(c['wakes']-.1,c['cut'],15,.05)
from film import WK,BIG,SLO,PB,BC,PC_,TL
for i,w in enumerate(WK[:7]):add(w,ting((1900+130*i,2900)),.045,rng.uniform(-.5,.5));snip(w+.05,.22,rng.uniform(-.5,.5))
for i,t in enumerate(sorted(q for q in BIG.tc if q<1e8)):
    p=rng.uniform(-.6,.6);snip(t,.24,p)
    if i%2==0:twang(t+.02,.16,p)
bubs(c['cut']+.3,c['but'],14,.05);add(c['shr'],whoosh(.7,160,1500,0),.34);add(c['shr']+.75,rev(thud(),.5,.5),.45)
pour(c['but']-.05,c['tear'],.24);bubs(c['but'],c['small'],18,.045);add(c['but'],whoosh(.7,200,2400),.26)
for i in range(7):add(c['tear']+.06*i,snap(),.35,rng.uniform(-.5,.5));add(c['tear']+.06*i,drop(700+40*i),.10)
bubs(c['small'],c['tell'],8,.045);add(c['small']+.1,thud(),.35);add(c['use']+.03,snap(),.35)
for t in sorted([q for q in list(BC.tc)+list(PC_.tc) if q<c['letgo']+.3])[::2]:snip(t,.20,rng.uniform(-.6,.6))
add(c['tell']+.12,whoosh(.25,500,3000),.3)
for t in sorted(q for q in PB.tc if q<1e8)[::2]:snip(t,.26,rng.uniform(-.3,.3))
q=T(.4);add(TL,rev(thud(),.7,.6),1.0);add(TL-.02,nz(.4,400,3600)*np.exp(-q*11),.5);pour(TL+.05,c['brain']+.05,.40)
add(c['brain']+.1,whoosh(.8,160,1500),.28);add(c['bleed']-.02,rev(thud(),.9,.7),.95);pour(c['bleed'],c['trial'],.20)
# trial
add(c['trial']+.02,whoosh(.34,300,3000),.30,-.4);add(c['trial']+.22,whoosh(.34,300,3000),.30,.4)
for i in range(16):add(c['trial']+.15+i*.03,key(),.14,rng.uniform(-.6,.6))
t=c['strain']+.05
while t<c['without']:beat(t,.36);t+=.645
add(c['steady']+.05,snap(),.3)
for i in range(2):add(c['two']+.16+.11*i,drop(520),.42);add(c['two']+.16+.11*i,snap(),.4)
for i in range(20):add(c['witha']+.154+.034*i,drop(430+16*i),.26,rng.uniform(-.5,.5));add(c['witha']+.154+.034*i,key(),.30)
add(c['witha']+.86,rev(thud(),.5,.5),.7)
rustle(c['this']+.05,.10,.4);add(c['card'],snap(),.5);crossout(c['card']+.40)
# thinner
bubs(c['thin'],c['melt'],10,.05)
for i in range(34):add(c['thin']-.05+.018*i+.5,drop(900+rng.random()*500),.09,rng.uniform(-.6,.6))
add(c['melt']+.05,rev(thud(),.4,.4),.4);bubs(c['melt'],c['stops'],7,.04)
for i in range(9):add(c['stops']+.10*i+.22,snap(),.36,rng.uniform(-.5,.5));add(c['stops']+.10*i+.22,drop(300),.18)
for t in sorted(q for q in SLO.tc if q<c['crash']):snip(t,.17,rng.uniform(-.4,.4))
add(c['body'],whoosh(1.4,150,1600,0),.18);bubs(c['body'],c['crash'],6,.04)
# crash
add(c['crash']+.28,whoosh(.8,150,1700,0),.42);rustle(c['crash']+.4,.22,.7);add(c['crash']+1.05,rev(thud(),.7,.6),.8)
t=c['right']+.05
while t<c['now']:beat(t,.46);t+=.476
q=T(1.2);add(c['right']+.1,nz(1.2,90,480)*np.linspace(0,1,len(q))**1.4*np.minimum(1,(1.2-q)*6),.40);pour(c['right'],c['now'],.12)
add(c['now']+.35,whoosh(.4,220,1800),.36);add(c['now']+.70,rev(thud(),.6,.5),1.0);add(c['now']+.72,ting((620,930)),.10);[add(c['now']+x,servo(.18),.05) for x in(.45,.95,1.3)]
# open the box
o=c['open'];add(o+.06,servo(.16),.10,.3);add(o+.20,snap(),1.0,.3);add(o+.21,rev(thud(),.4,.4),.7,.2);add(o+.24,whoosh(.4,300,2600),.4,-.3);add(o+.62,thud(),.6,-.4);rustle(o+.5,.24,.4)
add(c['same']+.05,thud(),.5);bubs(c['same'],c['drug'],9,.045);add(c['drug']+.05,thud(),.5);add(c['drug']+.06,snap(),.4)
add(c['key']+.08,rev(thud(),.5,.5),.8);add(c['key']+.10,snap(),.9,.3);add(c['key']+.12,servo(.12),.07)
add(D-.32,whoosh(.32,260,2600),.34,.4)
done('/home/claude/px/vid/meltingpatch/mix.wav',((c['wakes'],c['tear']),(c['small'],c['brain']),(c['thin'],c['crash'])))
