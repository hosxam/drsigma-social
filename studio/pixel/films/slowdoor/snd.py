import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('slowdoor','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;LOOP=D-.50;XM=c['exam']+.18
def nzb(d,l,h):t=T(d);return bp(rng.standard_normal(len(t)),l,h)
_wh=whoosh
def whoosh(d=.4,l=300,h=3500,up=1):
    if h>1300:return _wh(d,l,h,up)
    t=T(d);return nzb(d,l,h)*np.sin(np.pi*t/d)**2
def stretch(d=.5):t=T(d);return nzb(d,90,520)*(.6+.4*np.sin(2*np.pi*19*t))*np.sin(np.pi*t/d)*1.6
def creak(d=.3,f=90):t=T(d);s=(np.sin(2*np.pi*(f*t+f*.8*t*t))>.6).astype(float);return bp(s+.15*rng.standard_normal(len(t)),400,3800)*np.sin(np.pi*t/d)**.7
def squelch(f=260,d=.14):t=T(d);return (np.sin(2*np.pi*(f*t+900*t*t))*.6+nzb(d,250,1500)*.7)*np.exp(-t*26)*np.minimum(1,t*300)
def clank():t=T(.22);n=rng.standard_normal(len(t));return bp(n,900,3400)*np.exp(-t*55)+.5*bp(n,2600,6000)*np.exp(-t*24)+np.sin(2*np.pi*(170*t-200*t*t))*np.exp(-t*34)*.6
def tickk():t=T(.03);return nzb(.03,2200,7000)*np.exp(-t*190)
def ticks(a,b,r,g=.3):
    for i,t in enumerate(np.arange(a,b,1/r)):add(t,tickk(),g*(1 if i%2 else .75),.35)
def scratch(d):t=T(d);return nzb(d,1800,6500)*(.35+.65*np.abs(np.sin(2*np.pi*5.5*t)))*np.minimum(1,np.minimum(t,d-t)*20)
def baby(a,b,g=.10):                      # quick, steady, soft: the baby's heart, never stops
    for t in np.arange(a,b,1/2.35):add(t,thud(),g,-.15);add(t+.10,thud(),g*.55,-.15)
def squeeze(a,T0,n,g=.6):
    for i in range(n):add(a+i*T0,stretch(T0*.95),g);add(a+i*T0+.1,creak(T0*.6,55),g*.14)
def steps(a,b,n):
    for i in range(n):t=a+(b-a)*i/n;add(t,thud(),.34,.5-.5*i/n);add(t+.02,snap(),.12,.5-.5*i/n)
def crossx(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+.06+d,snap(),.8)
def gear(a,b,r=26,g=.22):
    for t in np.arange(a,b,1/r):add(t,key(),g*rng.uniform(.6,1),-.35)
for k in('why','go','lab','bef','num','then','pull','same','flat','well','look','sq','lie','room','less','sen','brk','drip','stre','cs','pas','sev','door','ready'):cut(c[k])
cut(XM);cut(c['go']+.52);cut(LOOP)
baby(c['why'],LOOP,.10)
# hook: gauge drops, needle slams, clock spins four hours
add(-.0,whoosh(.24,300,3500),.4);add(.19,rev(thud()),.95);add(.19,clank(),.7);add(.28,creak(.35,150),.35);gear(.08,.27,60,.3)
ticks(.6,c['four'],2.4,.34);ticks(c['four'],c['still'],24,.42);add(c['four'],whoosh(1.2,250,2600),.28);add(c['still'],clank(),.5);add(c['still']+.02,thud(),.5)
ticks(c['still']+.3,c['why'],2.4,.3);add(c['why']+.3,breath(1.1),.14)
add(c['go']+.05,whoosh(.6,150,2200),.5);add(c['go']+.6,whoosh(1.,120,800),.4)
# the door
add(c['lab']+.1,squelch(150,.3),.35);add(c['long'],whoosh(.15,900,5000),.3);add(c['long']+.15,snap(),.5);add(c['thick'],whoosh(.15,900,5000),.3);add(c['thick']+.15,snap(),.5);add(c['closed']+.05,rev(thud()),.7);add(c['closed']+.05,clank(),.35)
add(c['soft'],squelch(130,.35),.6);add(c['soft'],stretch(.6),.55)
for i in range(5):add(c['thin']+.02+i*.2,squelch(170+25*i,.2),.42-.04*i,(-1)**i*.3)
add(c['thin'],creak(.9,60),.13);squeeze(c['real'],.62,1,.55)
d=c['then']-.25-c['num'];add(c['num'],scratch(d),.34)
for i in range(6):add(c['num']+d*i/5.2,snap(),.28)
squeeze(c['then']+.12,.88,2,.75)
squeeze(c['pull'],.8,4,.8);gear(c['pull']+.1,c['fast'],18);gear(c['fast'],c['same'],34,.26);add(c['fast'],whoosh(.9,300,4500),.34)
for i in range(3):
    add(c['same']-.03+i*.07,snap(),.45,-.5+.5*i);t0=c['same']+.55+i*.28;add(t0-.1,clank(),.28,-.5+.5*i);gear(t0,t0+.6,30,.20)
add(c['flat']+.05,scratch(.7),.36)
for i in range(5):add(c['flat']+.08+.16*i,snap(),.28)
add(c['flat']+.85,snap(),.5);add(c['flat']+.87,thud(),.35);crossx(c['oper'])
add(c['well']+.35,key(),.7);add(c['well']+.38,drop(700),.3);add(c['well']+.02,whoosh(.2,500,3500),.25);add(c['bab']+.05,key(),.7);add(c['bab']+.08,drop(820),.3)
ticks(c['look']+.1,c['two'],2.4,.3);ticks(c['two'],c['sq']-.12,22,.42);add(c['two'],whoosh(.9,250,2600),.26);add(c['sq']-.14,clank(),.4)
squeeze(c['sq']+.1,.75,2,.8);add(c['lie']+.1,squelch(150,.3),.4);add(c['lie']+.4,whoosh(.7,120,900),.35);add(c['room']+.1,creak(.4,80),.3);add(c['room']+.45,thud(),.3)
for k in('sq','lie','room'):add(c[k]+.05,key(),.5,.6)
add(c['less'],whoosh(.25,250,3000),.35);add(c['less']+.15,thud(),.5);gear(c['less']+.2,c['less']+1.,11,.35)
for i in range(6):add(c['less']+1.05+.13*i,creak(.1,140),.14)
add(c['delay']+.1,rev(thud()),1.);add(c['delay']+.1,clank(),.55)
steps(c['sen']-.02,XM-.1,4);add(XM+.05,thud(),.25)
for i in range(2):add(XM+.1+.38*i,nzb(.34,400,2600)*np.sin(np.pi*T(.34)/.34)**2,.34)
z=c['brk']+.42;add(c['brk'],whoosh(.4,500,3000),.25);add(z,drop(260),.7);add(z,snap(),.7);t=T(.75);add(z,nzb(.75,300,3600)*np.minimum(1,t*30)*np.exp(-t*3.2),.6)
for i in range(16):add(z+.1+.03*i,drop(rng.uniform(350,1100)),.16,rng.uniform(-.6,.6))
for i in range(3):add(c['drip']+.3+i/2.2,drop(560),.42)
squeeze(c['stre'],.72,2,1.)
for i in range(4):add(c['cs']-.02+i*.06,whoosh(.12,600,4000),.22);add(c['cs']+.12+i*.06,key(),.6)
add(c['cs']+.4,whoosh(.4,150,900,0),.35);add(c['cs']+.68,thud(),.25)
ticks(c['pas'],c['sev'],24,.42);add(c['pas'],whoosh(1.,250,2600),.28)
gear(c['sev']-.04,c['sev']+.14,60,.34);add(c['sev']+.10,rev(thud()),.9);add(c['sev']+.10,clank(),.7);add(c['sev']+.4,breath(.8),.14)
add(c['door']+.1,stretch(.9),.5);add(c['ready'],whoosh(.25,300,3500,0),.35);squeeze(c['ready']+.05,.6,2,.8);gear(c['ready']+.1,LOOP-.2,24)
ticks(LOOP+.02,D,2.4,.3)
done('/home/claude/px/vid/slowdoor/mix.wav',((c['go']+.5,c['num']),(c['then'],c['same']),(c['sq'],c['less']),(c['brk'],c['drip']),(c['stre'],c['cs']),(c['door'],LOOP)))
