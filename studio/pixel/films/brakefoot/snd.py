import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/brakefoot']
import sndlib as L;L.load('brakefoot','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;U=rng.uniform
for k in('so','brain','alarm','fast','adapt','then','nofoot','heart','sleep','thinks','keep','long','ssri','already','dont','tonight'):cut(c[k])
cut(.98);cut(F.LOOP)
nz=lambda d:rng.standard_normal(int(d*sr))
def fit(a,b):n=min(len(a),len(b));return a[:n]*b[:n]
def noise_(d,l,h,a=30):t=T(d);return bp(nz(d),l,h)*np.exp(-t*a)
def cloth(d=.4,h=2600):t=T(d);return fit(bp(nz(d),350,h),np.sin(np.pi*t/d)*(.6+.4*np.sin(2*np.pi*13*t)))
def tock():t=T(.10);return noise_(.10,500,1900,60)+.5*np.sin(2*np.pi*240*t)*np.exp(-t*55)
def pillt():t=T(.07);return noise_(.07,1400,4200,95)+.5*np.sin(2*np.pi*(620-2400*t)*t)*np.exp(-t*70)
def clang(q=1.):       # one strike on a big gong: rough, inharmonic, short
    t=T(.34);x=sum(g*np.sin(2*np.pi*f*t+i)*np.exp(-t*(9+i*3)) for i,(f,g) in enumerate(((1130,.5),(1717,.5),(2391,.4),(3277,.35),(4489,.25))));return (x*.6+.8*noise_(.34,1800,7000,60))*q
def creak(d=.35,f=150):t=T(d);return bp(np.sign(np.sin(2*np.pi*(f*t+90*t*t)))*(.5+.5*np.sin(2*np.pi*23*t)),200,1500)*np.sin(np.pi*t/d)
def boing():t=T(.30);return (np.sin(2*np.pi*(210*t+30*np.sin(2*np.pi*17*t)*t))*.5+noise_(.30,300,1500,18))*np.exp(-t*13)
def heavy():t=T(.42);return np.sin(2*np.pi*(96*t-70*t*t))*np.exp(-t*9)+.5*bp(nz(.42),120,700)*np.exp(-t*22)
def bell(a,b,g0,g1=None):
    g1=g0 if g1 is None else g1;t=a
    while t<b:k=(t-a)/max(.01,b-a);g=g0+(g1-g0)*k;add(t,clang(),g*U(.85,1.1),-.15);t+=.109
def heart_(a,b,r=1.15,g=.5):
    t=a
    while t<b:add(t,thud(),g);add(t+.17,thud(),g*.5);t+=1/r
# hook: heartbeat, the hand closes, the light lets go
add(.0,thud(),.9);add(.17,thud(),.45);add(.08,cloth(.38,3600),.85);add(.14,whoosh(.32,400,4600),.45);add(.42,pillt(),.6);add(.44,tock(),.55);add(.40,whoosh(.55,300,2600,0),.40)
a=c['lets'];add(a-.2,breath(.35),.30);add(a+.12,breath(.85,0),.50);add(a+.05,creak(.3,120),.14);add(a+.35,cloth(.6,1800),.30)
for i in range(7):add(c['give']-.05+i*.09,pillt() if i==0 else key(),.45,-.5+.16*i)
# into the brain
a=c['brain'];add(a+.05,shimmer(.35),.05);add(a+.10,whoosh(.75,200,2800),.48)
bell(c['alarm'],c['brake'],.22);bell(c['brake'],c['pill'],.10);bell(c['pill'],c['leans']+.15,.09);bell(c['leans']+.15,c['goes'],.08,.015);add(c['brake']+.08,creak(.3),.20)
a=c['pill'];add(a,whoosh(.7,150,1600),.4);l=c['leans']+.10;add(l-.22,whoosh(.22,300,2000),.4);add(l,rev(heavy(),.6,.4),.95);add(l+.04,creak(.35,120),.32);add(l+.24,noise_(.2,200,900,22),.6,-.1);add(c['goes']+.12,tock(),.35)
add(c['fast']+.1,breath(.7,0),.36);add(c['relief'],cloth(.5,1500),.22)
# nights: a clock, a moon passing each time
a,b=c['night'],c['then']
for i,t in enumerate(np.arange(c['adapt']+.1,b,.5)):add(t,key(),.35,.3);add(t+.01,tock(),.20,.3)
for t in(c['night']+.05,c['night']+.75):add(t,whoosh(.6,200,1600),.22,.3)
add(c['some']+.2,creak(.3,110),.16);add(c['stops']+.12,cloth(.8,1600),.42);add(c['stops']+.3,whoosh(.8,150,1600,0),.22);add(c['stops']+.2,creak(.4,170),.14)
# empty strip
a=c['then'];add(a+.25,noise_(.16,2500,8000,20),.45);add(a+.42,noise_(.12,2500,8000,26),.35);add(c['runs']+.12,noise_(.10,1800,7000,40),.55);add(c['runs']+.30,tock(),.5)
# no foot
a=c['nofoot'];add(a,whoosh(.24,500,5000,0),.5);add(a+.16,rev(boing(),.5,.4),.85);add(a+.18,rev(thud(),.6,.5),.6);bell(a+.24,c['heart'],.26);bell(c['heart'],c['sleep'],.07);bell(c['sleep'],c['thinks'],.05)
t=c['heart']+.04
while t<c['sleep']:add(t,thud(),1.0);add(t+.15,noise_(.12,70,300,28),.55);t+=1/2.3
heart_(c['sleep']+.05,c['keep'],1.9,.42);add(c['sleep']+.34,cloth(.35,2400),.40);add(c['sleep']+.62,cloth(.3,2400),.30);add(c['thinks']+.1,breath(.4),.30);add(c['see']+.35,snap(),.6)
for q in(0,.16):add(c['but']+q,whoosh(.16,900,6000),.5);add(c['but']+.06+q,snap(),.9)
add(c['wd'],rev(thud(),.7,.6),.55)
# crisis box
a=c['keep'];add(a+.12,tock(),.45);s=c['short'];add(s+.02,creak(.28,210),.16);add(s+.32,snap(),.8);add(s+.33,noise_(.2,900,4200,24),.45)
p=c['panic']
for i in range(9):add(p+.05+i*.042,noise_(.05,500,3600,60),.50)
add(p+.43,thud(),.9)
for q in(0,.16):add(c['start']+q,whoosh(.16,900,6000),.5);add(c['start']+.06+q,snap(),.9)
# talking room
a,b=c['long'],c['ssri'];t_=T(b-a);add(a,bp(nz(b-a),200,900)[:len(t_)]*np.minimum(1,np.minimum(t_,b-a-t_)*4),.05)
for t in np.arange(a+.3,b,.5):add(t,tock(),.13,.4)
for t in(a+.5,a+1.7,a+2.9):add(t,cloth(.35,1500),.14)
r=c['re'];bell(r,r+.45,.09);bell(r+.45,r+.95,.08,.01);add(r+.95,tock(),.3)
# daily tablet, weeks
a=c['ssri'];add(a+.12,pillt(),.7);add(a+.15,noise_(.2,2200,5200,24),.18)
for i in range(22):add(c['slow']+.05+i*(c['already']-c['slow']-.1)/22,key(),.42,-.4+.036*i)
for i in range(7):add(c['already']+.12+i*.09,pillt(),.32,-.5+.16*i)
# stairs
a=c['dont']
for q in(0,.16):add(a+.36+q,whoosh(.16,900,6000),.5);add(a+.42+q,snap(),.9)
for k in range(3):t=c['down']+(k+.85)/1.35;add(t,tock(),.6,-.2);add(t+.02,noise_(.12,120,500,26),.5,-.2);add(t-.35,cloth(.3,1500),.2)
for k in range(2):add(c['doc']-.1+k*.62,tock(),.42,.4)
# her own foot again
a,b,g=c['tonight'],c['plan'],c['back'];add(a+.1,creak(.3,100),.12);add(b+.05,cloth(.35,1700),.35);add(b+.44,thud(),.6);add(g+.05,whoosh(.75,150,1600),.45);add(g+.28,creak(.35,130),.24);add(g+.55,tock(),.45);add(g+.8,breath(.8,0),.40)
done('/home/claude/px/vid/brakefoot/mix.wav',())
