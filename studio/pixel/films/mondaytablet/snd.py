import math
import sys;sys.path[:0]=['/home/claude/px/vid/mondaytablet','/home/claude/px']
import film as F,os;os.chdir('/home/claude/px')
import sndlib as L;L.load('mondaytablet','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
for k in('shaking','prick','fear','brain','adr','who','cells','wait','lunch','give','vein','drowsy','smiles','kid','some','runs','still','keep','read','clear','nerves','mon'):cut(c[k])
cut(c['panc']+.12)
nz_=lambda d:rng.standard_normal(int(d*sr))
def env(a,k=16):return a*np.exp(-np.arange(len(a))/sr*k)
def whump(t,g=.6):add(t,thud(),g);add(t,env(bp(nz_(.25),60,300),14),g)
def bub(t,g=.05,p=0.):add(t,drop(340+rng.random()*420),g,p)
def splash(t,g=.3,p=0.):add(t,env(bp(nz_(.24),500,3600),15),g,p);bub(t+.03,g*.5,p)
def rush(a,b,g=.3,l=180,h=1500):d=b-a;x=bp(nz_(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*6,(d-k)*8))*(.7+.3*np.sin(2*np.pi*1.7*k)),g)
def clink(t,g=.3,p=0.,f=2100):x=T(.22);add(t,sum(np.sin(2*np.pi*f*q*x)*np.exp(-x*(30+9*i)) for i,q in enumerate((1,1.83,2.71,3.94)))/4,g,p)
def ticks(a,b,s=.5,g=.35,p=.45):
    for t in np.arange(a,b,s):add(t,key(),g,p)
def beat(t,g=.25):add(t,thud(),g);add(t+.17,thud(),g*.55)
def rattle(a,b,g=.2):                                     # cup trembling against his ring finger and the table
    for t in np.arange(a,b,.055):add(t+.012*rng.random(),env(bp(nz_(.03),1400,5200),130),g*rng.uniform(.4,1),rng.uniform(.0,.5))
    for t in np.arange(a+.06,b,.27):clink(t,g*.55,.2,1500+rng.random()*300)
def click(t,g=.8):add(t,snap(),g);add(t+.012,thud(),g*.6)
# hook
rattle(0,c['shaking'],.30);whump(0,.45)
for j in range(12):t=.18+j*.20;(t<c['shaking']) and splash(t,.16+.05*rng.random(),rng.uniform(0,.6))
splash(.2,.45,.3);[bub(.75+j*.33,.16,.3) for j in range(6)]
for j in range(4):add(c['fri']+.06+j*.075,whoosh(.09,900,6500),.30,-.4);add(c['fri']+.09+j*.075,snap(),.45,-.4)
# his face: fast breath, faster heart
for j,t in enumerate(np.arange(c['shaking']+.05,c['prick']-.3,.62)):add(t,breath(.30,j%2),.13,.1)
for t in np.arange(c['shaking']+.1,c['prick']-.1,.44):beat(t,.30+.22*(t>c['sure']))
[bub(c['soak']+.1+j*.17,.12,rng.uniform(-.6,.6)) for j in range(5)];rush(c['sure'],c['prick'],.10,60,260);whump(c['panic'],.5)
# finger, drop, meter
add(c['prick']-.02,whoosh(.18,500,4000),.35);click(c['prick']+.17,1.);add(c['prick']+.32,drop(280),.35);add(c['prick']+.32,whoosh(.34,250,2400),.30);clink(c['prick']+.66,.22,0,1300)
[add(c['prick']+.70+j*.09,key(),.35) for j in range(3)];whump(c['num'],.9);add(c['num'],snap(),.5)
for t in np.arange(c['num']+.05,c['fear']-.1,.30):add(t,key(),.55);add(t+.02,thud(),.25)
# the card goes down
whump(c['fear']+.02,.5)
for d in(0,.16):add(c['notf']+d-.02,whoosh(.16,900,6000),.5);add(c['notf']+d+.05,snap(),.9)
# brain lights go out one by one
rush(c['brain'],c['adr'],.12,60,320)
for j in range(12):t=c['out']-.15+(j/12)*1.1;add(t,snap(),.22+.02*j,rng.uniform(-.6,.6));(j%3==0) and whump(t,.25)
# adrenaline, handle, alarm (dry clapper, no tune)
for j in range(20):add(c['adr']+.05+j*.066,rev(drop(700+rng.random()*600),.2,.25),.10,rng.uniform(-.8,.8))
add(c['pull'],servo(.45),.12);add(c['pull']+.05,whoosh(.45,200,2200),.35);click(c['alarm'],1.2);whump(c['alarm'],1.)
for t in np.arange(c['alarm']+.03,c['who']-.03,.048):add(t,env(bp(nz_(.045),1900,3600),70),.42,rng.uniform(-.25,.25))
# who took the sugar
for j in range(14):add(c['who']+.05+j*.066,drop(900-28*j),.10,rng.uniform(-.7,.7))
add(c['go']-.02,whoosh(.5,180,2600),.5);whump(c['go']+.28,.45);rush(c['go'],c['cells'],.10,90,600);whump(c['panc']+.14,.35);add(c['cells'],whoosh(.55,250,2600),.25)
# the button, used properly
rush(c['cells'],c['lunch'],.09,120,900)
add(c['meal']-.14,whoosh(.25,400,2600),.25,-.5);clink(c['meal']+.10,.32,-.5);[add(c['meal']+.33+j*.055,key(),.45,-.1) for j in range(9)];click(c['meal']+.34,.9)
for j in range(12):bub(c['let']+.05+j*.06,.15,rng.uniform(-.3,.5))
click(c['but']-.26,.7);add(c['but']-.40,whoosh(.25,400,2600,0),.2,-.5)
# the tablet
add(c['but']+.02,whoosh(.68,300,1800,0),.45);whump(c['holds'],1.15);click(c['holds']+.04,1.);add(c['down'],servo(.5),.10);whump(c['down']+.02,.4)
for t in np.arange(c['holds']+.2,c['lunch']-.05,.115):bub(t,.13,rng.uniform(-.4,.6))
for t in np.arange(c['holds']+.4,c['lunch'],.62):add(t,thud(),.20)
whump(c['called']+.02,.3);clink(c['food']+.12,.35,-.5);add(c['food']+.40,whoosh(.14,900,5000),.3,-.5);clink(c['food']+.52,.45,-.5,1700)
ticks(c['keeps'],c['lunch'],.13,.35)
clink(c['lunch']+.05,.5,0,1500);whump(c['lunch']+.35,.45);beat(c['lunch']+.45,.4)
# sugar into the vein
for t in np.arange(c['give']+.1,c['vein'],.385):add(t,drop(520),.32)
rush(c['give'],c['drowsy'],.09,300,1800);rush(c['vein'],c['drowsy'],.12,200,1000);[add(c['vein']+.1+j*.09,key(),.25,.4-.08*j) for j in range(7)];beat(c['drowsy']+.05,.4);beat(c['drowsy']+.5,.35);add(c['drowsy']+.05,breath(.7,0),.12)
add(c['smiles']+.03,breath(.45),.14);add(c['coat']-.03,whoosh(.28,300,2000),.40,.5);clink(c['coat']+.22,.28,.5,1900);add(c['coat']+.24,env(bp(nz_(.3),200,1400),12),.4,.5)
whump(c['notyet']-.60,.4)
for d in(0,.16):add(c['notyet']+d-.02,whoosh(.16,900,6000),.5);add(c['notyet']+d+.05,snap(),.95)
# kidneys
rush(c['kid'],c['runs'],.13,110,800)
for t in np.arange(c['kid']+.1,c['weak'],.13):add(t,key(),.30,rng.uniform(-.7,.7))
add(c['weak']+.05,whoosh(.5,150,1300,0),.45);whump(c['weak']+.40,.45)
for t in np.arange(c['some']+.05,c['runs']-.1,.095):add(t,key(),.32,rng.uniform(-.2,.8));(rng.random()<.3) and bub(t,.08)
for t in np.arange(c['stay'],c['runs'],.5):add(t,thud(),.28)
# the sugar runs out
for j,t in enumerate(c['runs']+np.cumsum([.12,.2,.24,.30,.40])):add(t,drop(520-30*j),.32)
add(c['runs'],whoosh(1.3,200,1500,0),.28);whump(c['still'],.8);click(c['still']+.05,.8)
for t in np.arange(c['still']+.15,c['keep'],.115):bub(t,.14,rng.uniform(-.4,.6))
beat(c['still']+.5,.4);beat(c['still']+1.0,.4)
# checks
m=(c['read']-c['keep'])/len(F.GR);ticks(c['keep'],c['read'],.10,.30,-.6)
for i in range(len(F.GR)):t=c['keep']+(i+.5)*m;click(t,.55);add(t+.05,key(),.5)
# list
add(c['read'],env(bp(nz_(.4),1500,7000),9),.28);clink(c['read']+.08,.25,0,1200)
for j in range(4):add(c['read']+.12+j*.30,key(),.45)
add(c['newr']-.03,env(bp(nz_(.30),1200,5000),6),.50);whump(c['newr']+.24,.55)
rush(c['clear'],c['nerves'],.13,110,800);[add(t,key(),.30,rng.uniform(-.7,.7)) for t in np.arange(c['clear']+.05,c['nerves'],.14)];add(c['nerves']+.1,breath(.9,0),.16)
# monday
add(c['mon']+.40,whoosh(.55,250,2400,0),.35);whump(c['mon']+.05,.4);clink(c['work']+.05,.22,.3,1500);rattle(D-.60,D-.02,.26);splash(D-.20,.4,.3)
done('/home/claude/px/vid/mondaytablet/mix.wav',((c['cells'],c['lunch']),(c['kid'],c['runs']),(c['still'],c['keep'])))
