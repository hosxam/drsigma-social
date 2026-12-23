import sys;sys.path[:0]=['/home/claude/px/vid/stuckgate','/home/claude/px']
import sndlib as L;L.load('stuckgate','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C
for k in('why','starv','sto','ring','almost','sqz','only','look','bile','green','reflux','spill','fires','us','wait','every','blood','oper','fluids','surg','open','day','soon'):cut(c[k])
cut(c['sto']+.62)
nz_=lambda d:rng.standard_normal(int(d*sr))
def env(a,k=16):return a*np.exp(-np.arange(len(a))/sr*k)
def whump(t,g=.6):add(t,thud(),g);add(t,env(bp(nz_(.25),60,300),14),g)
def squish(t,g=.3,p=0.):add(t,env(bp(nz_(.22),180,1100),16),g,p);add(t+.02,drop(230),g*.3,p)
def bub(t,g=.05,p=0.):add(t,drop(340+rng.random()*420),g,p)
def rush(a,b,g=.3,l=180,h=1500,p=0.):d=b-a;x=bp(nz_(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*10,(d-k)*8))*(.7+.3*np.sin(2*np.pi*1.7*k)),g,p)
def spurt(a,d,g=.6,p=0.):rush(a,a+d,g,350,3800,p);rush(a,a+d,g*.7,120,700,p);[bub(a+.03+j*.05,g*.16,p) for j in range(int(d/.05))]
def splash(t,g=.6,p=-.4):add(t,env(bp(nz_(.4),500,5200),10),g,p);squish(t,g*.8,p);[bub(t+.05+j*.045,g*.25,p) for j in range(7)]
def dripp(t,g=.5,p=.0):add(t,drop(620),g,p);add(t+.03,drop(410),g*.5,p)
def beat(t,g=.25):add(t,thud(),g);add(t+.17,thud(),g*.55)
def ticks(a,b,s=.5,g=.35,p=-.45):
    for t in np.arange(a,b,s):add(t,key(),g,p)
def sob(t,d=.42,g=.2):                                     # a breathy, noise-only cry
    x=T(d);k=x/d;add(t,bp(rng.standard_normal(len(x)),700,2400)*np.sin(np.pi*k)**1.2*(.6+.4*np.sin(2*np.pi*17*x)),g)
def suck(a,b,s=.42,g=.2):
    for t in np.arange(a,b,s):add(t,env(bp(nz_(.12),700,2600),26),g);bub(t+.15,g*.9)
def strike(t):
    for d in(0,.16):add(t+d-.02,whoosh(.16,900,6000),.5);add(t+d+.05,snap(),.85)
# the room
rush(0,c['why'],.05,50,180);ticks(.3,c['why'],.5,.30)
for j in(F.J1,F.J2,F.J3):
    a=max(0,j[0]);spurt(a,j[1]+min(0,j[0]),.62,.25);splash(j[0]+.26,.85);splash(j[0]+.26+j[1]*.55,.45);add(j[0]-.18,breath(.3,1),.12) if j[0]>.2 else None
[dripp(3.0+i*.3,.16,-.5) for i in range(4)]
# screaming
add(c['why']+.1,whoosh(.4,400,2600),.2,.4)
for t in np.arange(c['scream']+.02,c['starv']-.2,.46):sob(t)
strike(c['bug']+.30);whump(c['bug'],.35);suck(c['starv']+.05,c['sto'],.30,.24)
# stomach
a=c['sto'];add(a+.02,whoosh(.35,300,2500),.35);whump(a+.62,.5);rush(a+.62,c['gate'],.36,180,1700);[bub(a+.7+j*.07,.13,rng.uniform(-.3,.3)) for j in range(12)];squish(c['gate']+.3,.45);whump(c['gate']+.5,.4);rush(c['gate'],c['ring'],.1,120,800)
for t in np.arange(c['ring']+.1,c['him']+.2,.63):squish(t,.35);squish(t+.3,.22)
for i in range(11):t=c['him']+.4+i*.14;add(t,env(bp(nz_(.12),140,900),22),.34+.02*i)
whump(c['almost']-.12,.75)
a=c['almost'];whump(a+.05,.5);[dripp(a+.35+i*.45,.35,-.3) for i in range(3)];rush(a,c['sqz'],.08,120,700)
# squeeze against a shut gate
for i in range(2):t=c['sqz']+.1+i*.8;rush(t,t+.72,.42,90,700);whump(t+.69,.75);squish(t+.70,.5,-.3)
whump(c['wont']+.4,.55);add(c['wont']+.55,snap(),.5,-.3)
s=c['so'];rush(s+.05,c['only'],.55,200,2600);whump(s+.08,.6);[bub(s+.1+j*.05,.16) for j in range(14)]
add(c['only']-.02,breath(.2,1),.15);spurt(c['only']+.10,.92,.72,-.2);whump(c['only']+.1,.5)
# colour
a=c['look'];splash(a+.22,.6,0.);splash(c['milk']+.25,.55,0.);add(c['never']-.12,whoosh(.3,300,2400),.35,.4);squish(c['never']+.12,.4,.4);strike(c['never']+.24)
a=c['bile'];rush(a,c['green'],.18,130,900);[bub(a+.1+j*.14,.13,-.3) for j in range(15)];whump(c['past']+.1,.5);squish(c['past']+.4,.35)
splash(c['green']+.30,.6,0.);strike(c['green']+.72)
# reflux or not
whump(c['reflux']+.08,.5);[bub(c['spill']+.5+j*.09,.14) for j in range(7)];squish(c['spill']+1.05,.3)
a=c['fires'];spurt(a+.14,.8,.75,-.25);whump(a+.14,.7);strike(a+.18)
# ultrasound
a=c['us'];rush(a,c['wait'],.07,60,240)
for t in np.arange(a+.1,c['wait'],.24):add(t,key(),.24,.3)
add(a+.05,whoosh(.35,300,2000),.2);add(c['meas']+.05,snap(),.7);[add(c['meas']+.2+i*.035,key(),.32) for i in range(9)];add(c['meas']+.52,snap(),.7)
add(c['wait'],whoosh(.2,900,6000),.35,.4);strike(c['wait']+.32);whump(c['wait']+.34,.6)
a=c['every']
for i in range(3):
    t=a+.05+i*1.1
    if t<c['blood']-.3:spurt(t,min(.85,c['blood']-t-.05),.45)
a=c['blood'];rush(a,c['oper'],.22,90,500);[beat(a+.1+i*.43,.4) for i in range(4)];[add(c['drift']+i*.09,key(),.35,-.4+i*.08) for i in range(12)]
# breathing stops
a=c['oper'];add(a+.05,breath(.75,1),.20);add(a+.82,breath(.6,0),.15);whump(c['forget']+.25,.8);rush(c['forget']+.3,c['fluids'],.05,50,160);[add(c['forget']+.35+i*.4,snap(),.30) for i in range(3)]
a=c['fluids'];add(a+.02,whoosh(.35,300,2600),.35,.4);add(a+.27,snap(),.5,.4);[dripp(a+.3+i*.385,.42,.4) for i in range(5)];rush(a,c['surg'],.18,150,900);[add(c['right']-.1+i*.07,key(),.35,-.3) for i in range(8)];whump(c['right']+.40,.55);add(c['right']+.40,snap(),.6)
# the cut
a=c['surg'];add(a,whoosh(.2,900,6000),.3,.4);rush(a+.12,c['split']+.12,.35,1500,6000,.1);add(c['split']+.12,snap(),.6);squish(c['split']+.2,.6);squish(c['split']+.42,.45)
f=c['falls'];whump(f,1.);squish(f+.04,.7);rush(f+.05,c['day'],.62,180,2200);[bub(f+.1+j*.05,.2,rng.uniform(-.4,.2)) for j in range(14)]
suck(c['day']+.08,c['soon'],.38,.26)
rush(c['soon'],D-.05,.05,50,180);ticks(c['soon']+.2,D-.1,.5,.30);add(c['stays']+.3,breath(.9,0),.10);add(c['soon']+.35,breath(.35,1),.08)
done('/home/claude/px/vid/stuckgate/mix.wav',((c['sto']+.6,c['only']),(c['bile'],c['green']),(c['every'],c['oper']),(c['open'],c['day'])))
