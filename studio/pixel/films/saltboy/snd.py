import sys;sys.path[:0]=['/home/claude/px/vid/saltboy','/home/claude/px']
import sndlib as L;L.load('saltboy','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
for k in('ten','limp','vom','cold','what','go','fac','but','kid','nob','water','pot','pres','pile','girl','bug','check','think','wait','sal','sug','drop','perf'):cut(c[k])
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
# the tag on its string, the scale
swing(.0,.5,.3);swing(.62,.3,.3);swing(1.2,.2,.2);add(.33,snap(),.45);[add(.05+i*.09,key(),.35*(1-i/9)) for i in range(8)];add(.5,breath(.5,1),.08)
a=c['ten'];add(a+.02,whoosh(.25,900,6000),.5,.4);add(a+.24,snap(),.7,.4);whump(a+.5,.4)
a=c['limp'];add(a+.18,whoosh(.45,200,2000),.35);squish(a+.2,.2);whump(a+.62,.55)
a=c['vom'];squish(a+.10,.55);rush(a+.12,a+.7,.35,250,2200);[bub(a+.15+i*.06,.13) for i in range(8)];squish(a+.6,.3)
a=c['cold'];add(a,hiss(.8),.10);[add(a+.05+i*.045,key(),.22,rng.uniform(-.4,.4)) for i in range(16)];add(a+.2,breath(.6,0),.10)
whump(c['what']+.05,.7);add(c['what']+.4,breath(.5,1),.10);beat(c['what']+.5,.3);beat(c['what']+1.0,.3)
a=c['go'];add(a+.05,whoosh(.55,200,3200),.55);whump(a+.68,.6);rush(a+.7,c['fac'],.10,60,300);[beat(t,.2) for t in np.arange(a+1.0,c['adr'],.5)];add(c['adr']-.05,whoosh(.4,300,2800),.4);add(c['adr']+.3,shimmer(.4),.10);add(c['fac']-.35,whoosh(.4,400,4000),.4)
# factory
machine(c['fac'],c['but'],.30);[dripp(t,.18,-.4) for t in np.arange(c['raw']+.1,c['makes'],.45)]
for t in np.arange(c['raw'],c['but'],.571):add(t,env(bp(nz_(.09),400,2600),40),.28,-.15)
whump(c['cor']+.05,.35);grit(c['hold'],c['but']-.1,12,.18,.3)
a=c['but'];machine(a,c['both']+.3,.20,.34);add(a+.10,whoosh(.3,300,1600),.25);[add(a+.40+d,snap(),g) for d,g in((0,.8),(.24,.5),(.42,.3),(.55,.2))];add(a+.40,thud(),.5)
whump(c['enz']+.02,.45)
a=c['both'];rush(a+.3,a+1.0,.20,50,200);whump(a+.30,.8);add(a+.34,snap(),.6,.4);add(a+.52,snap(),.6,.4);whump(a+.52,.5)
# kidney
a=c['kid'];rush(a,c['nob'],.14,100,700);grit(a+.1,c['nob'],14,.14);[bub(a+.2+i*.2,.10) for i in range(5)]
a=c['nob'];rush(a,c['pour'],.09,90,500);grit(a,c['pour'],10,.12);[add(a+.35+i*.5,snap(),.4) for i in range(3)]
a=c['pour'];whump(a+.03,.7);rush(a+.05,c['water'],.42,900,5200);grit(a+.05,c['pot'],80,.26)
a=c['water'];rush(a,c['pot'],.60,160,2400);[bub(a+i*.07,.18,rng.uniform(-.4,.4)) for i in range(16)]
a=c['pot'];rush(a,c['pile'],.18,80,480)
for i in range(11):bub(a+.1+i*.115,.12+.012*i,-.4+i*.08)
t=a+.1;s=.36
while t<c['pres']:beat(t,.38);t+=s
g=.40
while t<c['pile']-.2:beat(t,g);g*=.66;t+=.40
add(c['pres']+.1,whoosh(.7,200,1600,0),.40);whump(c['pres']+.78,.7)
# spill
a=c['pile'];rush(a,c['spill'],.12,50,220)
for i in range(16):add(a+.05+i*.085,env(bp(nz_(.07),300,2200),45),.24+.012*i,rng.uniform(-.4,.2))
a=c['spill'];whump(a+.02,.85);rush(a+.05,c['girl'],.38,250,1900,.15);[add(a+.1+i*.055,env(bp(nz_(.06),300,2600),50),.24,.3) for i in range(34)];machine(c['male'],c['girl'],.36,.13)
# cots
a=c['girl'];rush(a,c['bug'],.05,50,180);add(a+.2,breath(.7,1),.08,-.3);add(a+1.0,breath(.6,0),.06,-.3);add(c['see']-.05,whoosh(.25,300,2600),.4,-.3);add(c['see']+.2,snap(),.6,-.3);[add(c['see']+.3+i*.12,env(bp(nz_(.08),300,1500),40),.22,-.3) for i in range(4)]
add(c['boy'],whoosh(.3,300,2200),.35,.3);add(c['boy']+.4,breath(.7,1),.10,.3);add(c['boy']+1.1,breath(.5,0),.07,.3)
a=c['bug'];whump(a+.05,.45);strike(a+.48)
a=c['check'];add(a+.02,whoosh(.25,300,2000),.2);rush(a+.05,a+.65,.35,200,1500);[bub(a+.1+i*.07,.16) for i in range(8)];whump(c['low']+.03,.5);grit(c['low'],c['low']+.4,6,.2);whump(c['high']+.03,.65);[bub(c['high']+.05+i*.06,.18) for i in range(8)]
a=c['think'];add(a,whoosh(.4,300,3000),.35);add(a+.15,shimmer(.4),.10);beat(a+.35,.4);beat(a+.75,.4)
a=c['wait'];[add(a+.08+i*.13,key(),.45,.3) for i in range(11)];whump(a+.05,.3);strike(a+.55)
a=c['sal'];add(a-.02,whoosh(.25,300,2600),.45,-.3);whump(a+.16,.5);rush(a+.2,c['sug'],.24,200,1300,-.2);[dripp(a+.25+i*.28,.26,-.3) for i in range(5)];add(c['hyd']-.04,whoosh(.25,700,5000),.45,.4);add(c['hyd']+.17,snap(),.7,.2);rush(c['hyd']+.25,c['hyd']+1.1,.22,1500,6000,.2);whump(c['now']+.03,.6)
a=c['sug'];dripp(a+.30,.6);[add(a+.42+i*.17,snap(),.35) for i in range(3)];add(a+.45,key(),.5)
# heel
a=c['drop'];add(a+.06,snap(),.7);rush(a,c['perf'],.05,60,240)
for i in range(3):
    t=a+.05+i*1.15
    if t<c['find']-.4:squish(t+.05,.14);dripp(t+.60,.65,-.3)
add(c['find'],whoosh(.35,300,2600),.3);add(c['time']+.02,snap(),.7,.2);add(c['time']+.10,snap(),.5,.2);whump(c['time']+.04,.4)
a=c['perf'];swing(a,.35);swing(a+.55,.22);add(a+.2,breath(.5,1),.08);whump(c['test']+.02,.6);swing(D-.6,.55,.3);[add(a+.1+i*.1,key(),.22) for i in range(5)]
done('/home/claude/px/vid/saltboy/mix.wav',((c['go']+.7,c['fac']),(c['kid'],c['pile'])))
