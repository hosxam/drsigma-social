import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('fullmask','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;U=rng.uniform
for k in('n99','why','smoke','air','so','flood','pv','pours','breath','mon','so2','aim','check','tight','dont','just','n90'):cut(c[k])
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def room(d,l=80,h=420):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t,d-t)*5)*(.8+.2*np.sin(2*np.pi*.4*t))
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def squelch(d=.18):t=T(d);return bp(rng.standard_normal(len(t)),180,1100)*(.5+.5*np.sin(2*np.pi*38*t*(1+t*3)))*np.sin(np.pi*t/d)**1.5
def bub(f=300):t=T(.09);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*34)*np.minimum(1,t*300)
def stream(d,g=1):t=T(d);return bp(rng.standard_normal(len(t)),240,900)*(.65+.35*np.sin(2*np.pi*1.25*t)**2)*np.minimum(1,np.minimum(t,d-t)*6)*g
def ratchet(t,n,d,g=.4,p=.4):
    for i in range(n):add(t+i*d/n,nz(.03,1500,5200,190),g,p)
def bead():return nz(.05,900,3400,110)+.6*thud()[:int(.05*sr)]
def pip():t=T(.05);return bp(np.sign(np.sin(2*np.pi*880*t)),600,2600)*np.exp(-t*60)
def masked(a,b,step=1.25,g=.26):
    for x in np.arange(a,b-.5,step):add(x,breath(.55,1),g);add(x+.6,breath(.55,0),g*.7)
def crossed(x):
    for d in(0,.16):add(x+d,swish(.14,600,3800),.65);add(x+.08+d,thud(),.35)
# hook: ratchet of the valve, hiss, she sinks
add(0,room(6.),.05);ratchet(.05,9,.38,.55);add(.10,hiss(2.8),.16,.3);add(.40,thud(),.55,.4);masked(1.0,c['n99'],1.1)
for x in(1.1,1.7,2.3):add(x,pip(),.12,-.4)
add(c['n99'],thud(),.5);add(c['n99']+.02,pip(),.25);add(c['n99']+.62,pip(),.16);masked(c['why'],c['smoke'],1.5,.30);add(c['eyes']+.2,swish(.5,150,700),.35)
# lungs, corners
add(c['smoke'],swish(1.7,140,900),.40);add(c['ruin'],nz(.7,500,2600,5),.30);add(c['those']+.2,whoosh(.8,180,2000),.4)
for x in np.arange(c['air']+.1,c['so'],.7):add(x,swish(.6,500,2600),.22,-.6)
add(c['so'],stream(c['flood']-c['so']),.26);add(c['pinch']+.05,squelch(.7),.6,.3);add(c['pinch']+.6,thud(),.45,.3);add(c['sends'],whoosh(.6,200,1800),.35,-.4)
for i in range(11):add(c['where']+i*.22,bub(U(260,520)),.28,U(-.7,-.1))
# flood
add(c['flood'],hiss(c['pv']-c['flood']+.4),.24);add(c['flood']+.05,whoosh(1.2,250,3000),.45);masked(c['flood']+.5,c['pv'],1.2)
add(c['open']-.25,squelch(.55),.6);add(c['open']-.05,whoosh(.6,120,1400),.5);add(c['pours'],stream(c['breath']-c['pours'],1.),.42);add(c['pours'],whoosh(.7,150,1600),.4,.3)
for i in range(12):add(c['leaves']+i*.19,bead(),.20,.1+.05*i)
# breath by breath
for k in('builds','too','sleepy'):add(c[k],swish(.4,150,800),.35);add(c[k]+.15,thud(),.30)
masked(c['breath']+.05,c['mon'],1.2,.34)
for i in range(16):add(c['breath']+i*.26,bead(),.10+.01*i,U(-.8,.8))
add(c['drops']+.1,thud(),.65);add(c['drops']+.05,swish(.4,200,900),.4)
for i in range(9):add(c['mon']+.1+i*.31,pip(),.11)
for i in range(40):add(c['mon']+.1+i*(c['so2']-c['mon']-.2)/40,bead(),U(.12,.30),U(-.8,.8))
crossed(c['isnt'])
# turned down, sampled
add(c['aim'],room(1.7),.05);ratchet(c['r88']-.15,10,c['check']-c['r88']-.3,.45);
for i in range(9):add(c['r88']+.1+i*.11,pip(),.14,-.3)
add(c['check']+.05,swish(.42,250,1500),.45);add(c['check']+.46,thud(),.5);add(c['check']+.50,nz(.05,1500,5000,120),.5);add(c['check']+.6,servo(c['shows']-c['check']+.5),.10)
for i in range(10):add(c['shows']+i*(c['high']-c['shows']-.1)/10,pip(),.13)
add(c['high'],thud(),.4);add(c['acid'],nz(.9,2500,8000,4),.28);add(c['acid'],thud(),.4)
# tight mask
add(c['tight']+.05,nz(.10,700,3000,60),.6);add(c['tight']+.16,snap(),.4)
for x in np.arange(c['tight']+.2,c['dont']-.4,.62):add(x,whoosh(.45,300,2600),.42,-.2);add(x+.35,hiss(.3),.12,-.4)
# do not take it
add(c['dont'],swish(.45,300,1700),.45,.4);add(c['off']-.28,thud(),.3);crossed(c['off']-.28);add(c['needs']-.03,swish(.4,250,1500),.4,.4);masked(c['needs']+.1,c['just'],1.)
ratchet(c['just']+.05,7,.5,.5,0);add(c['just']+.62,thud(),.35)
# awake
add(c['n90'],room(D-c['n90']),.05);add(c['n90']+.05,pip(),.2,-.4);add(c['awake']+.1,swish(.6,250,1400),.35,.3);add(c['tea']+.12,nz(.12,2400,7000,40),.22,.2);add(c['tea']+.6,breath(.6,0),.16);add(D-.62,swish(.5,300,1600),.35,.4)
done('/home/claude/px/vid/fullmask/mix.wav',[(c['so'],c['flood']),(c['pours'],c['breath'])])
