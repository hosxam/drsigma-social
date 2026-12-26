import math,sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/dryriver']
import sndlib as L;L.load('dryriver','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F;c=F.c;E_=F.DUR
for k in F.CUT:cut(c[k])
def bed(a,b,l,h,g,p=0.):n=max(10,int((b-a)*sr));z=np.arange(n)/sr;add(a,bp(rng.standard_normal(n),l,h)*np.clip(np.minimum(z*9,(n/sr-z)*9),0,1),g,p)
def squish(d=.3,f=300):t=T(d);return bp(rng.standard_normal(len(t)),f,f*4)*np.sin(np.pi*t/d)**2*(1+.6*np.sin(2*np.pi*31*t))
def grain():t=T(.05);return bp(rng.standard_normal(len(t)),3000,8500)*np.exp(-t*130)
def rustle(d=.22):t=T(d);return bp(rng.standard_normal(len(t)),1500,6500)*np.exp(-t*13)*(.4+.6*rng.random(len(t)))
def lub(t,g):x=T(.13);add(t,np.sin(2*np.pi*(72*x-60*x*x))*np.exp(-x*22),g);y=T(.09);add(t+.13,np.sin(2*np.pi*(96*y-80*y*y))*np.exp(-y*34),g*.7)
def drops(a,b,r,g,f=600):
    for t in np.arange(a,b,1/r):add(t+rng.uniform(0,.04),drop(f+50*rng.integers(0,8)),g,rng.uniform(-.7,.7))
def salt(a,b,r,g):
    for t in np.arange(a,b,1/r):add(t+rng.uniform(0,.03),grain(),g*rng.uniform(.6,1.2),rng.uniform(-.7,.7))
def creak(t,g):x=T(.12);add(t,bp(rng.standard_normal(len(x)),380,1300)*(.5+.5*np.sign(np.sin(2*np.pi*(58-90*x)*x)))*np.exp(-x*16),g,rng.uniform(-.3,.3))
def river(a,b,g):bed(a,b,250,1500,g,-.2);bed(a,b,900,4200,g*.45,.25);drops(a,b,13,g*.7,420)
def wheel(a,b,r=2.4,g=.35):
    for t in np.arange(a,b,1/r):creak(t,g);add(t+.08,thud(),g*.5);add(t+.1,squish(.2,420),g*.5)
def wood(t,g=.8):add(t,thud(),g);x=T(.09);add(t,bp(rng.standard_normal(len(x)),300,1700)*np.exp(-x*50),g*.8);add(t+.015,snap(),g*.5)
def crackle(a,b,g):
    for t in np.arange(a,b,.075):add(t+rng.uniform(0,.05),snap(),g*rng.uniform(.3,1.),rng.uniform(-.6,.6))
def wind(a,b,g):bed(a,b,240,760,g)
# hook: the stream dies, one drop
bed(0,.16,900,4200,.35);add(.14,key(),.4);add(.46,drop(360),.9);add(.47,thud(),.35);wind(c['aug'],c['now'],.10);bed(c['aug'],c['now'],4200,7000,.035,.4)
add(c['now']+.57,drop(330),.8);add(c['now']+.72,drop(520),.25)
add(c['test'],whoosh(.22,300,3500),.5);add(c['test']+.2,rustle(),.7);add(c['test']+.2,thud(),.5);add(c['dbl']-.35,whoosh(.45,200,2600),.45);add(c['dbl']+.12,thud(),.8);add(c['ruin']+.3,breath(.8),.16)
# upstream
add(c['walk'],whoosh(.95,160,2600),.6);drops(c['walk'],c['filt'],10,.18);lub(c['filt']+.1,.5);bed(c['filt'],c['need'],150,700,.16);drops(c['filt'],c['need'],12,.16)
river(c['need'],c['lost']+.35,.34);wheel(c['need'],c['lost']+.3,3.);wheel(c['lost']+.35,c['what'],1.6,.28);add(c['lost'],whoosh(1.1,140,2400,0),.55);wood(c['what']-.05,.5)
wind(c['what'],c['so'],.13);drops(c['what'],c['so'],3.5,.30,480);crackle(c['what']+.1,c['so'],.12)
lub(c['so']+.25,.45);lub(c['so']+1.2,.45);add(c['good'],whoosh(.4,300,2400),.3)
salt(c['holds'],c['lets']+.2,17,.36);drops(c['holds']+.2,c['lets']+.2,11,.2,520);bed(c['holds'],c['lets'],150,620,.13);add(c['lets']+.05,squish(.3,170),.4);add(c['lets']+.62,drop(330),.7)
n=0
for t in np.arange(c['waste']+.1,c['paper']-.1,.085):add(t,thud() if n%3==0 else snap(),.30,rng.uniform(-.6,.6));n+=1
bed(c['waste'],c['paper'],90,340,.2)
add(c['paper'],whoosh(.2,300,3500),.45);add(c['paper']+.14,rustle(),.6);add(c['paper']+.16,thud(),.6)
for d in(.08,.24):add(c['but']+d-.02,whoosh(.16,900,6000),.5);add(c['but']+d+.06,snap(),.8)
add(c['but']+.52,shimmer(.3),.05);lub(c['but']+.7,.5);add(c['yet'],thud(),.6)
wind(c['ask'],c['blk'],.10)
for i in range(3):add(c['ask']+.14+i*.26,snap(),.6,-.2+.2*i);add(c['ask']+.14+i*.26,key(),.5)
for k in('q1','q2','q3'):add(c[k]+.06,whoosh(.2,300,2600),.35);wood(c[k]+.29,1.)
# blocked
drops(c['blk'],c['blk']+.3,14,.25);wood(c['blk']+.32,.6);add(c['blk']+.4,squish(.7,130),.6);add(c['pro']+.1,squish(1.1,110),.7)
for i in range(3):add(c['scan']+.03+i*.15,beep(1250,.05),.13)
add(c['open'],whoosh(.45,300,3000),.4);add(c['open']+.45,snap(),.5);bed(c['open']+.45,c['burn'],500,2800,.3)
crackle(c['burn']+.05,c['he'],.45);bed(c['burn'],c['he'],300,1500,.10);add(c['inj'],squish(.3,200),.4)
wood(c['he']+.12,.7)
river(c['give']+.3,c['stop'],.26);add(c['give'],whoosh(.25,300,2600),.4);drops(c['give']+.3,c['stop'],5,.35,640);wheel(c['give']+.5,c['stop'],2.2,.3)
add(c['stop']+.02,whoosh(.35,200,1800),.45);add(c['stop']+.38,thud(),1.);add(c['stop']+.40,squish(.35,130),.7);add(c['ibu']+.30,rustle(.15),.6);add(c['ibu']+.42,whoosh(.45,300,3600),.55);add(c['ibu']+.6,squish(.3,300),.4);lub(c['ibu']+.68,.5)
river(c['early'],c['long'],.32);wheel(c['early'],c['long'],2.8)
for i,t in enumerate(np.arange(c['long']+.05,c['morn']-.05,.16)):add(t,key(),.6,.3);add(t,snap(),.22,.3)
wind(c['long'],c['burns']-.5,.12);crackle(c['burns']-.45,c['morn'],.5);add(c['burns'],thud(),.8)
bed(c['morn'],c['jug'],300,900,.05);add(c['morn']+.1,breath(.55),.2)
bed(c['jug'],c['pale'],500,3400,.30);drops(c['jug'],c['pale'],14,.22,380);add(c['pale'],drop(520),.4)
lub(c['fine']+.1,.55);lub(c['fine']+.75,.5);drops(c['fine'],c['wait'],15,.2);bed(c['fine'],c['wait'],150,700,.14)
river(c['wait'],F.E0,.40);wheel(c['wait']+.2,F.E0,3.)
add(F.E0,whoosh(.6,250,2600,0),.5);bed(F.E0+.2,E_-.02,900,4200,.22)
done('/home/claude/px/vid/dryriver/mix.wav')
