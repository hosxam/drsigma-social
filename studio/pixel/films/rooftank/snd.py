import sys,math;sys.path[:0]=['/home/claude/px/vid/rooftank','/home/claude/px']
import film as F,os;os.chdir('/home/claude/px')
import sndlib as L;L.load('rooftank','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;LOOP=F.LOOP
for k in('din','fail','think','his','that','weeks','so','dbl','need','dont','stand','block','asth','say','time','warn','fev','stop','cnt','bed','isnt'):cut(c[k])
cut(LOOP)
_w=whoosh
def whoosh(d=.4,l=300,h=3500,up=1):return _w(d,min(l,h,1100),max(l,h,1400),up)
nz=lambda d:rng.standard_normal(int(d*sr))
def env(a,k=16):return a*np.exp(-np.arange(len(a))/sr*k)
def whump(t,g=.6):add(t,thud(),g);add(t,env(bp(nz(.25),60,300),14),g)
def clink(t,g=.3,p=0.,f=2300):x=T(.2);add(t,sum(np.sin(2*np.pi*f*q*x)*np.exp(-x*(34+9*i)) for i,q in enumerate((1,1.83,2.71,3.94)))/4,g,p)
def water(a,b,g=.2,l=500,h=4200,p=0.):
    d=b-a;x=bp(nz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*7,(d-k)*7))*(.75+.25*np.sin(2*np.pi*5.3*k)*np.sin(2*np.pi*1.9*k)),g,p)
    for t in np.arange(a+.05,b-.1,.13):add(t+.05*rng.random(),drop(380+rng.random()*500),g*.35,p+rng.uniform(-.3,.3))
def rattle(a,b,g=.2):
    for t in np.arange(a,b,.058):add(t+.012*rng.random(),env(bp(nz(.03),1400,5600),130),g*rng.uniform(.4,1),rng.uniform(-.1,.4))
    for t in np.arange(a+.03,b,.175):clink(t,g*.8,.2,2000+rng.random()*600)
def beat(t,g=.25):add(t,thud(),g);add(t+.15,thud(),g*.55)
def beats(a,b,g):                                                      # locked to the picture
    n=int(F.ph(a))+1;t=a
    while t<b:
        if F.ph(t)>=n:beat(t+.02,g);n+=1
        t+=.01
def squeak(a,d,g=.12):x=T(d);add(a,bp(nz(d),900,1700)*(.5+.5*np.sign(np.sin(2*np.pi*9*x)))*np.sin(np.pi*x/d),g,-.4);add(a,servo(d),g*.6,-.4)
def tabdrop(t,g=.5,p=0.):add(t-.18,whoosh(.2,500,3500),g*.5,p);add(t,snap(),g,p);add(t+.01,thud(),g*.6,p)
rattle(0,c['din'],.30);whump(0,.4);[add(.2+j*.3,drop(600+rng.random()*300),.10,.3) for j in range(7)];rattle(c['din'],c['fail'],.17);whump(c['fail']+.03,.4)
add(c['think']+.05,whoosh(.7,200,2400),.4);water(c['think']+.1,c['close']+.75,.20,400,3600,-.2);squeak(c['close']+.1,.65);whump(c['close']+.76,.5);add(c['taps'],whoosh(.6,1800,300,0),.30);water(c['taps']+.3,c['full'],.20,900,6000,.1);add(c['full']-.2,whoosh(.5,250,2600),.35);water(c['full']+.25,c['his'],.05,200,700)
add(c['his']+.2,whoosh(.45,200,2400),.3)
for t in np.arange(c['that']+.1,c['weeks'],.14):add(t,drop(420+rng.random()*200),.08,rng.uniform(-.6,.6))
for t in np.arange(c['weeks']+.1,c['shut']+.3,.11):add(t,drop(520+rng.random()*220),.10,rng.uniform(-.4,.1))
tabdrop(c['tab']+.5,.7,-.3);squeak(c['shut']+.05,.5);whump(c['shut']+.56,.5)
for t in np.arange(c['old']+.15,c['so'],.24):add(t,drop(330+rng.random()*120),.18,.35)
beats(c['weeks']+.5,c['so'],.14);beats(c['so'],c['dbl'],.60);beats(c['dbl'],c['stand'],.16);beats(c['stand'],c['asth'],.42)
tabdrop(c['dbl']+.42,.6,-.4);tabdrop(c['dbl']+.64,.7,-.2);clink(c['dbl']+.84,.12,-.2,1500)
for d in(0,.16):add(c['no']+d-.02,whoosh(.16,900,6000),.5);add(c['no']+d+.05,snap(),.9)
for t in np.arange(c['empty']+.2,c['need'],.24):add(t,drop(330+rng.random()*120),.16,.35)
tabdrop(c['beta']+.05,.6,.3);add(c['beta']+.1,snap(),.3);add(c['dont']+.05,whoosh(1.1,250,1800),.30,.4);add(c['stand']+.2,whoosh(.28,400,3000),.4);whump(c['stand']+.43,.9);clink(c['stand']+.44,.3,0,1100)
for i in range(4):t=c['block']+.05+.7*(.18+.23*i);add(t,snap(),.5,-.6+.4*i);add(t,thud(),.45,-.6+.4*i)
for t in np.arange(c['block']+.7,c['asth'],.16):add(t,key(),.35,rng.uniform(-.6,.6));add(t+.02,drop(700),.06,rng.uniform(-.6,.6))
add(c['asth']+.05,hiss(1.0),.07);add(c['asth']+.1,breath(.9,1),.30);add(c['say']+.05,breath(.4),.10)
n=-1
for t in np.arange(c['time'],c['warn'],.008):
    w=F.keys(t,[(c['time'],(.15,)),(c['one'],(1.,)),(c['two']-.25,(3.,)),(c['two']+.1,(3.,)),(c['two']+1.35,(7.999,)),(c['warn'],(7.999,))])[0]
    if int(w*7)>n:n=int(w*7);add(t,key(),.38,-.3+.1*(n%7))
for t in np.arange(c['time']+.2,c['warn'],.42):add(t,drop(320),.12,.6)
tabdrop(c['warn']+.1,.5);add(c['fev'],whoosh(.5,300,2600),.30);[add(c['fev']+.05+j*.06,key(),.3,-.3) for j in range(8)];add(c['sore'],whoosh(.22,500,4000),.4,.3);whump(c['sore']+.18,.4);whump(c['stop']+.15,.9);add(c['stop']+.05,whoosh(.17,900,6000),.5)
add(c['cnt'],whoosh(.3,400,3000),.35);clink(c['cnt']+.3,.4,0,1700);add(c['cnt']+.5,drop(260),.2);clink(c['cnt']+.75,.12,0,1900)
add(c['bed']+.2,breath(1.0,0),.10);add(c['bed']+.55,whoosh(.6,200,900),.10)
add(c['quiet']-.05,whoosh(.65,1500,250,0),.22)
for t in(c['isnt']+.35,c['quiet']+.45,c['quiet']+.98):add(t,drop(420),.28)
add(LOOP+.1,whoosh(.35,300,1500,0),.15);clink(LOOP+.52,.30,.2)
done('/home/claude/px/vid/rooftank/mix.wav',((c['his'],c['need']),(c['dont'],c['say'])))
