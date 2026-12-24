import sys;sys.path.insert(0,'/home/claude/px/vid/longwire')
import sndlib as L;L.load('longwire','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;END=D-.40
for k in('box','exp','left','hook','climb','pipe','look','cord','whis','lar','means','scan','bef','his'):cut(c[k])
cut(c['but']+.17)
nz_=lambda d:rng.standard_normal(int(d*sr))
env=lambda a,k=16:a*np.exp(-np.arange(len(a))/sr*k)
def whump(t,g=.6):add(t,thud(),g);add(t,env(bp(nz_(.25),60,300),14),g)
def crumble(t,g=.3,n=26,d=.9):
    for j in range(n):q=(j/n)**1.3*d;add(t+q+rng.random()*.02,key(),g*(1-.7*j/n)*rng.uniform(.5,1.2),rng.uniform(-.6,.6))
    add(t,env(bp(nz_(d),900,5200),5),g*.5)
def call(t,g=.4,d=.42):                                   # a breathy, wordless push of air
    x=bp(nz_(d),380,1500)+.6*bp(nz_(d),1700,3200);k=np.arange(len(x))/sr;add(t,x*np.minimum(1,k*30)*np.exp(-k*6)*(.6+.4*np.sin(2*np.pi*31*k)),g)
def tickle(t,g=.12,p=0.):add(t,snap(),g,p);add(t+.012,key(),g*1.2,p)
def pulses(a,b,dt,g=.11):
    for i,t in enumerate(np.arange(a,b,dt)):tickle(t,g,.3*math.sin(i*1.7))
def rush(a,b,g=.3,l=180,h=1500):d=b-a;x=bp(nz_(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*6,(d-k)*8)),g)
def rope(t,d,g=.35):                                       # rope under strain
    x=bp(nz_(d),160,700);k=np.arange(len(x))/sr;add(t,x*(.5+.5*np.sign(np.sin(2*np.pi*(14+16*k/d)*k)))*np.sin(np.pi*k/d),g)
    for j in range(int(d*14)):add(t+rng.random()*d,snap(),g*.4*rng.random(),rng.uniform(-.3,.3))
def squish(t,g=.3,p=0.):add(t,env(bp(nz_(.22),180,1100),16),g,p)
def beat(t,g=.25):add(t,thud(),g);add(t+.17,thud(),g*.55)
def water(a,b,g=.10):
    d=b-a;x=bp(nz_(d),250,1400);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*5,(d-k)*5))*(.45+.55*np.sin(2*np.pi*.55*k)**2),g)
import math
# quay
water(0,c['box'],.16);call(.0,.9);call(.24,.6);whump(.02,.5);crumble(.32,.5,30,1.0)
add(.80,whoosh(.35,300,2600),.4);whump(1.0,.5);squish(1.05,.3)
add(c['nob']+.05,whoosh(.35,400,3000),.3);add(c['nob']+.42,snap(),.7);add(c['nob']+.50,snap(),.6)
call(c['so']+.18,.4,.25);crumble(c['so']+.32,.35,20,.7);call(c['voi']+.10,.25,.2);crumble(c['voi']+.2,.22,14,.5)
# the box and its wire
pulses(c['box']+.1,c['exp'],.37,.30);rush(c['box']+.05,c['exp'],.12)
for j in range(9):add(c['down']-.28+j*.09,key(),.5,-.3+.06*j)
whump(c['doesnt']+.02,.7)
for o in(0,.16):add(c['doesnt']+o-.03,whoosh(.14,900,6000),.45);add(c['doesnt']+.06+o,snap(),.8)
crumble(c['doesnt']+.14,.35,16,.3)
# the long way round
rush(c['left'],c['hook'],.22,160,1100);pulses(c['left']+.1,c['hook'],.21,.24);add(c['past']+.2,whoosh(.7,250,2200),.35,.3);add(c['into'],whoosh(.7,120,1500,0),.55)
add(c['hook']+.1,whoosh(.55,200,1800,0),.5,.3);rope(c['hook']+.35,.5,.35);whump(c['big'],.65)
for t in np.arange(c['hook']+.21,c['climb'],.8378):beat(t,.55)
add(c['climb']+.05,whoosh(1.4,180,3600),.6);pulses(c['climb'],c['pipe'],.12,.24);tickle(c['pipe']-.3,.6)
pulses(c['pipe'],c['look'],.31,.24);squish(c['beside'],.35,.3);squish(c['beside']+.6,.25,.3)
# the growth, the glands
whump(c['look']+.10,1.);squish(c['look']+.14,.5)
for t in np.arange(c['look']+.2,c['stop']-.2,.72):beat(t,.36)
for j in range(16):squish(c['reach']+.1+j*.10,.10+.008*j,rng.uniform(-.4,.4));add(c['reach']+.12+j*.10,drop(300+rng.random()*300),.05)
pulses(c['reach'],c['sq']+.2,.40,.24)
add(c['swell'],whoosh(.6,100,1500),.5);squish(c['swell']+.05,.7);squish(c['swell']+.3,.6)
rope(c['sq'],.9,.95);whump(c['sq']+.12,.7);squish(c['sq']+.2,.6)
e=c['stop'];add(e,zap()[:int(.28*sr)]*np.linspace(1,0,int(.28*sr)),.32);whump(e+.05,1.);crumble(e+.1,.3,18,.6)
# the cords
for t in np.arange(c['cord']+.1,c['meet'],.42):add(t,whoosh(.2,300,1800),.18,-.3);squish(t+.12,.16,-.3)
whump(c['still']+.02,.4);add(c['still']+.05,snap(),.4,.3)
add(c['meet']-.05,hiss(c['whis']-c['meet']+.1),.10);rush(c['air'],c['whis'],.34,700,4200)
for j in range(4):call(c['whis']+.02+.26*j,.20,.18);crumble(c['whis']+.18+.26*j,.13,8,.25)
# not laryngitis
whump(c['lar']+.16,.7);add(c['lar']+.17,snap(),.8,-.3)
for t in np.arange(c['lar']+.3,c['but'],.25):add(t,key(),.5,.4)
for o in(0,.16):add(c['but']-.28+o,whoosh(.16,900,6000),.5);add(c['but']-.22+o,snap(),.9)
for t in(c['but']+.17,c['lose'],c['now']):add(t-.04,whoosh(.2,400,3000),.35);whump(t+.10,.7);add(t+.12,snap(),.6)
squish(c['but']+.45,.4,-.3)
for j in range(9):add(c['lose']+.14+j*.065,key(),.45,-.3)
for j in range(3):call(c['now']+.12+.3*j,.18,.18)
# spread, scan, plan
for t in np.arange(c['means']+.1,c['scan'],.72):beat(t,.4)
for j in range(4):whump(c['near']+.10+j*.16,.42);squish(c['near']+.12+j*.16,.3,rng.uniform(-.3,.3))
add(c['scan']+.05,servo(c['bef']-c['scan']-.05),.26);rush(c['scan'],c['bef'],.35,120,700);add(c['scan']+.42,whoosh(.25,400,3000),.4)
for j in range(4):tickle(c['scan']+.70+j*.08,.45)
add(c['bef'],whoosh(.3,500,4200),.4);whump(c['op']+.0,1.);add(c['op']+.0,snap(),.9)
# back on the quay
water(c['his'],D,.16);call(c['his']+.10,.28,.2);crumble(c['his']+.24,.22,14,.5);add(c['his']+.62,snap(),.6);add(c['his']+.70,snap(),.5)
add(c['line']+.05,whoosh(.4,180,1500,0),.5);whump(c['line']+.34,.7);rope(c['line']+.4,.6,.4);whump(c['dead']+.0,.7)
add(END,whoosh(.4,300,2800),.4)
done('/home/claude/px/vid/longwire/mix.wav',((c['box'],c['whis']),(c['means'],c['bef'])))
