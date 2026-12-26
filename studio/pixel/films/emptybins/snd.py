import math,sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/emptybins']
import sndlib as L;L.load('emptybins','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F;c=F.c;E_=F.DUR
for k in F.CUT:cut(c[k])
def bed(a,b,l,h,g,p=0.):n=max(10,int((b-a)*sr));z=np.arange(n)/sr;add(a,bp(rng.standard_normal(n),l,h)*np.clip(np.minimum(z*9,(n/sr-z)*9),0,1),g,p)
def squish(d=.3,f=300):t=T(d);return bp(rng.standard_normal(len(t)),f,f*4)*np.sin(np.pi*t/d)**2*(1+.6*np.sin(2*np.pi*31*t))
def pill():t=T(.06);return bp(rng.standard_normal(len(t)),2600,7000)*np.exp(-t*110)+.4*np.sin(2*np.pi*1900*t)*np.exp(-t*130)
def rustle(d=.22):t=T(d);return bp(rng.standard_normal(len(t)),1500,6500)*np.exp(-t*13)*(.4+.6*rng.random(len(t)))
def plop(g,t,p=0.):add(t,drop(300),g,p);add(t,squish(.16,240),g*.9,p)
def bagfall(t,g,p=0.):add(t,rustle(),g,p);add(t+.10,bp(rng.standard_normal(int(.3*sr)),500,1800)*np.linspace(.3,1,int(.3*sr)),g*.35,p);add(t+.58,thud(),g,p);add(t+.58,rustle(.18),g*.8,p)
def clang(t,g=.4,p=0.):
    x=T(.5);add(t,sum(np.sin(2*np.pi*f*x)*np.exp(-x*q) for f,q in((417,13),(1093,19),(1721,26)))/3+.5*bp(rng.standard_normal(len(x)),900,5000)*np.exp(-x*45),g,p)
def lub(t,g):x=T(.13);add(t,np.sin(2*np.pi*(72*x-60*x*x))*np.exp(-x*22),g);y=T(.09);add(t+.13,np.sin(2*np.pi*(96*y-80*y*y))*np.exp(-y*34),g*.7)
def beats(a,b,hz,g):
    n=math.ceil(a*hz)
    while n/hz<b:lub(n/hz,g);n+=1
def snore(t,g):x=T(.8);add(t,bp(np.sign(np.sin(2*np.pi*34*x))*rng.uniform(.6,1,len(x)),120,700)*np.sin(np.pi*x/.8)**1.5,g,.35)
# hook: paper slap, tick, tablets into the blood
add(0,whoosh(.16,400,4000),.4);add(.13,thud(),1.);add(.13,rustle(.12),.8);add(.18,key(),.6);add(.27,snap(),.8)
for i in range(44):
    t=.30+i/15+.14
    if t<c['he']-.05:plop(.16,t,rng.uniform(-.4,.4))
    if t+.38<c['he']-.05:add(t+.38,pill(),.40,rng.uniform(-.5,.5))
bed(.3,c['he'],160,600,.10)
# ward
for t in np.arange(c['he']+.1,c['look'],.72):add(t,beep(780,.06),.05,.5)
bed(c['he'],c['how'],180,500,.05);add(c['he']+.4,breath(.9),.10);add(c['weeks'],thud(),.4)
for i in range(27):add(c['weeks']+.18+i*.04,key(),.20,.3)
add(c['melt']-.30,snap(),.4);add(c['melt']-.05,squish(1.1,130),.55);add(c['melt'],whoosh(1.1,120,1500,0),.35)
# kidneys, bins
beats(c['how'],c['rub'],1.6,.35)
for i in range(14):add(c['how']+.1+i*.09,drop(700+50*(i%5)),.10,rng.uniform(-.5,.5))
clang(c['rub']+.28,.5,-.3);add(c['rub']+.05,rustle(.2),.3)
for t in(c['rub']+.35,c['rub']+.75):add(t,bp(rng.standard_normal(int(.25*sr)),2000,7000)*np.sin(np.linspace(0,np.pi,int(.25*sr)))**2,.18,.4)
# waste
for t in np.arange(c['mus'],c['carry']-.1,1/9):add(t,drop(560+40*rng.integers(0,8)),.13,rng.uniform(-.7,.3))
beats(c['mus'],c['carry'],1.6,.28);bed(c['mus'],c['carry'],140,520,.10)
bagfall(c['carry']+.05,.55,-.4);bagfall(c['carry']+.55,.5,-.3)
for t in np.arange(c['carry']+.1,c['lot'],.25):add(t,thud(),.20,.0);add(t+.06,key(),.12,.2)
bed(c['carry'],c['lot'],250,900,.08)
for i in range(18):bagfall(c['lot']-.45+i*.088,.34,rng.uniform(-.7,.1))
for t in(c['lot'],):add(t,snap(),.3)
for i in range(3):add(c['clean']+.02+i*.24,beep(560,.10),.12)
snore(c['clean']+.1,.35);snore(c['what']+.15,.35);bagfall(c['any']-.25,.65,-.3);snore(c['any']+.45,.3)
# his muscle, his kidneys
add(c['almost']+.05,squish(.95,130),.6);add(c['almost']+.1,whoosh(.9,120,1500,0),.35);beats(c['almost'],c['fail'],1.6,.24)
for t in(c['nowaste']+.05,c['nowaste']+.95):add(t,drop(620),.22)
add(c['fail']+.05,whoosh(.8,100,1500,0),.5);add(c['fail'],thud(),.6)
add(c['still']+.42,snap(),.7);add(c['still']+.55,ting((1320,)),.10);add(c['still']+.9,drop(480),.25)
# the sum
for i in range(14):add(c['comp']+.05+i/34,key(),.35,-.2)
for i in range(6):add(c['comp']+.42+i/34,key(),.35)
for i in range(8):add(c['comp']+.66+i/34,key(),.35,.2)
bed(c['comp'],c['never'],90,260,.14);add(c['num'],thud(),1.);add(c['num'],snap(),.6)
for d in(.10,.26):add(c['never']+d,whoosh(.16,900,6000),.5);add(c['never']+d+.06,snap(),.8)
for d in(0,.08):add(c['arms']-.25+d,whoosh(.35,500,3000),.25,-.4+d*9)
# dose on dose
for t in(c['full']+.30,c['next']+.22,c['top']+.42):plop(.75,t+.17);add(t+.55,thud(),.95);add(t+.55,pill(),.7)
for t in(c['cant']+.45,c['cant']+.95):add(t,drop(520),.38)
add(c['cant']+.05,whoosh(.4,150,1600),.3);bed(c['full'],c['add'],150,560,.10)
# cystatin C
for i in range(34):add(c['add']+.3+i*.055,drop(880+60*(i%6)),.09,rng.uniform(-.8,.8))
for i in range(16):add(c['dep']+.05+i*.06,pill(),.22,rng.uniform(.1,.7))
add(c['dep']+.05,squish(.6,130),.35,-.5)
for i in(0,1):add(c['both']+.12+i*.10,snap(),.6,-.4+.8*i);add(c['both']+.12+i*.10,ting((2100,)),.05,-.4+.8*i);add(c['both']+.28+i*.12,key(),.6)
add(c['both']-.02,whoosh(.4,200,2000,0),.35)
add(c['then']+.12,whoosh(.2,900,6000),.4);add(c['then']+.34,snap(),1.2);add(c['then']+.34,thud(),.8);add(c['then']+.42,pill(),.6)
# end
clang(c['empty']+.05,.28,-.2);bed(c['empty'],E_-.3,300,900,.05);add(c['spot'],rustle(.2),.6);add(c['spot']+.25,snap(),.6);add(c['spot']+.45,ting((1760,)),.05)
snore(c['before']+.2,.4);snore(c['ask']+.6,.26);add(c['ask'],whoosh(.8,150,1400),.28);add(E_-.30,whoosh(.34,300,3500),.5)
done('/home/claude/px/vid/emptybins/mix.wav')
