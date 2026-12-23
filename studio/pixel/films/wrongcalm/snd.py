import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/wrongcalm']
import sndlib as L;L.load('wrongcalm','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
for k in('sweat','shout','inj','why','last','years','leaned','cells','some','look','room','back','press','wall','like','so','gets','shake','risk','thia','keep','halo2','never','easy','safe'):cut(c[k])
cut(c['fits']+.12)
nz=lambda d:rng.standard_normal(int(d*sr))
def n_(d,l,h,k=0.):t=T(d);return bp(nz(d)[:len(t)],l,h)*np.exp(-t*k)
def clank(t,g=.5,p=0.):
    """hand on a steel rail: dull knock and a short rattle, no note"""
    add(t,thud(),g,p);add(t,snap(),g*.8,p);q=T(.16);add(t+.004,rev(bp(rng.standard_normal(len(q)),1500,4200)*np.exp(-q*34)*(.6+.4*np.sign(np.sin(2*np.pi*41*q))),.3,.4),g*.55,p)
def rattle(a,b,g=.16,r=17,p=0.):
    t=a
    while t<b:u=g*(.6+.6*rng.random());add(t,snap(),u,p);add(t,n_(.04,1800,5200,90),u*.8,p);t+=(.8+.4*rng.random())/r
def cloth(t,d=.35,g=.22,p=0.):q=T(d);add(t,bp(rng.standard_normal(len(q)),800,4800)*np.sin(np.pi*q/d)*(.5+.5*np.abs(np.sin(2*np.pi*8*q))),g,p)
def bead(t,g=.10,p=0.):add(t,n_(.05,500,2200,75),g*2,p);add(t,snap(),g*.8,p)
def yell(t,d,g=.2,p=-.2,f0=200):
    q=T(d);n=len(q);w=np.cumsum(rng.standard_normal(n))/sr**.5;w-=np.linspace(w[0],w[-1],n);f=f0*(1+.25*np.sin(np.pi*q/d)-.18*(q/d)**2)*(1+.03*np.sin(2*np.pi*29*q)+.06*w);ph=np.cumsum(f)/sr;s=2*(ph%1)-1;s=s*(.75+.25*np.sign(np.sin(np.pi*2*ph*.5)))+.6*rng.standard_normal(n)
    y=bp(s,560,980)+.7*bp(s,1050,1550)+.3*bp(s,2300,3300);y=np.tanh(y*2.)*np.minimum(1,np.minimum(q*20,(d-q)*9));add(t,rev(y,.5,.35),g,p)
def storm(a,b,g0=.2,g1=None,rate=9):
    """low electric rumble with crackles"""
    g1=g0 if g1 is None else g1;d=b-a;q=T(d);e=np.linspace(g0,g1,len(q))*np.minimum(1,np.minimum(q*9,(d-q)*9));add(a,(bp(rng.standard_normal(len(q)),70,420)*1.3+.5*bp(rng.standard_normal(len(q)),1400,6000)*(rng.random(len(q)//600+1).repeat(600)[:len(q)]>.62))*e,1.)
    t=a+.05
    while t<b-.05:
        k=np.interp(t,[a,b],[g0,g1]);add(t,n_(.10,1400,8500,38)*np.sign(np.sin(2*np.pi*97*T(.10))),k*1.5,rng.uniform(-.6,.6));t+=(.5+rng.random())/rate
def fireb(a,b,g=.3):
    q=T(b-a);add(a,bp(rng.standard_normal(len(q)),110,850)*(.7+.3*np.sin(2*np.pi*3.1*q))*np.minimum(1,np.minimum(q*6,(b-a-q)*8)),g);t=a
    while t<b:add(t,n_(.03,1500,7000,120),g*(.4+.7*rng.random()),rng.uniform(-.5,.5));t+=(.4+rng.random())/24
def tock(t,g=.4,p=0.):add(t,n_(.05,700,2600,80),g,p);add(t+.004,thud(),g*.3,p)
# hook
add(0,whoosh(.17,300,3600),.5);clank(.17,.95);rattle(.24,c['sweat']-.03,.24);cloth(.2,.4,.2)
add(c['sweat']+.02,breath(.36),.42);add(c['sweat']+.40,breath(.34,0),.36)
yell(c['shout']+.02,.34,.20);yell(c['shout']+.46,.40,.22,-.2,212);rattle(c['shout'],c['inj']-.05,.07)
add(c['inj']+.06,n_(.25,1500,5200,14),.22,.2);cloth(c['him']-.42,.42,.26,.2);bead(c['him'],.22);add(c['him']+.02,snap(),.35);cloth(c['him']+.1,.4,.18)
yell(c['why']+.1,.4,.08,-.4);yell(c['why']+.65,.36,.07,-.4,212);add(c['why'],whoosh(.4,200,2400),.35);add(c['why']+.55,thud(),.45)
# clock
for i in range(16):tock(c['last']+.15+(i/16)**.8*(c['twelve']+.2-c['last']),.30,(-1)**i*.2)
add(c['last']+.15,whoosh(1.2,200,2200),.24);tock(c['twelve']+.40,.6);tock(c['twelve']+.95,.35)
# into the brain
add(c['years']+.05,whoosh(1.0,150,3200),.5);add(c['years']+.1,rev(thud(),.6,.6),.4)
for i in range(14):bead(c['leaned']+.16+i*.045,.13,rng.uniform(-.5,.1))
add(c['leaned']+.50,rev(thud(),.6,.5),.8);add(c['leaned']+.52,snap(),.4);storm(c['leaned'],c['now'],.10,.03,4)
for i in range(9):bead(c['now']+.05+i*.04,.09,rng.uniform(-.5,.3))
add(c['now']+.16,rev(n_(.16,200,1500,20),.4,.4),.7);add(c['now']+.05,whoosh(.4,300,3000),.3)
storm(c['cells'],c['some'],.05,.24,16);t=c['cells']+.1
while t<c['some']-.05:k=(t-c['cells'])/(c['some']-c['cells']);bead(t,.10+.10*k,rng.uniform(-.6,.6));t+=.26-.20*k
# haloperidol
cloth(c['some']+.13,.42,.26,.2);bead(c['some']+.55,.24);add(c['some']+.57,snap(),.4);add(c['halo'],thud(),.45);cloth(c['some']+.8,.4,.16)
add(c['look']+.1,breath(.4),.24);add(c['relax']-.02,breath(.9,0),.42);add(c['quiet'],whoosh(.5,120,1300,0),.14);tock(c['quiet']+.15,.14,.4)
add(c['back']+.05,whoosh(1.1,150,3600),.55);storm(c['back']+.35,c['press'],.05,.22,10)
for i in range(10):q=c['press']+.26+i*.045;bead(q,.17,.4);tock(q,.10,.4)
add(c['press']+.58,rev(thud(),.6,.5),.8,.2);storm(c['press'],c['storm'],.16);storm(c['storm'],c['wall'],.30,.34,14);storm(c['wall'],c['like'],.22,.28,10)
for i in range(3):add(c['wall']+.1+i*.42,whoosh(.45,120,1300),.30,-.4)
f=c['lower'];add(f,rev(n_(.3,90,900,10),.5,.5),.9)
for i in range(15):q=f+(4-i//3)*.05+(i%3)*.035;tock(q,.34,rng.uniform(-.1,.6));add(q+.3+.1*rng.random(),thud(),.35,.4)
rattle(c['seiz']+.35,c['like']-.05,.14,14,-.5);cloth(c['seiz']+.35,.8,.2,-.5)
# smoke alarm: rough buzz pulses, cut dead at the snip
t=c['like']-.02
while t<c['cut']-.02:
    d=min(.085,c['cut']-t);q=T(d);add(t,bp(np.sign(np.sin(2*np.pi*(2350+260*np.sin(2*np.pi*70*q))*q))+.8*rng.standard_normal(len(q)),1500,4200)*np.minimum(1,np.minimum(q,d-q)*300),.20,-.1);t+=.13
s=c['cut'];add(s-.10,n_(.10,1800,6500,5),.35,.3);add(s,snap(),1.);add(s+.004,n_(.09,900,5200,45),.9);add(s+.03,n_(.14,2500,9000,24),.35);cloth(s+.6,.35,.12,.4)
fireb(c['cut']+.1,c['kit']+.05,.07);fireb(c['kit'],c['so'],.52);add(c['kit']-.02,whoosh(.4,150,1800),.4)
# card, rewind
q=T(.6);add(c['so']-.02,bp(rng.standard_normal(len(q)),900,5200)*(.5+.5*np.sign(np.sin(2*np.pi*(18+40*q)*q))),.20);add(c['so']+.04,thud(),.5)
for d in(0,.16):add(c['so']+.38+d,whoosh(.16,900,6000),.5);add(c['so']+.42+d,snap(),.9)
# the right drug
cloth(c['gets'],.42,.26,.2);bead(c['gets']+.42,.24);add(c['gets']+.44,snap(),.4)
b=c['benzo'];storm(c['fits']+.12,b+.5,.22);
for i in range(14):bead(b+.18+i*.045,.15,rng.uniform(-.5,.1))
add(b+.62,rev(thud(),.6,.5),.9);add(b+.64,snap(),.45);storm(b+.5,c['shake'],.20,.05,8)
for i in range(4):add(b+.95+i*.5,whoosh(.45,150,1500,0),.22)
rattle(c['shake'],c['settle']-.12,.13);add(c['settle']+.02,thud(),.35);add(c['settle'],breath(.6,0),.34);cloth(c['settle'],.4,.14)
storm(c['risk'],c['down']+.4,.09,.02,4);add(c['risk']+.1,whoosh(1.2,120,1400,0),.32)
for i in range(15):add(c['down']-.10+.04*i,thud(),.30,.2);tock(c['down']-.10+.04*i,.26,.2)
# thiamine then sugar
add(c['thia']+.05,whoosh(.3,300,2600),.3,-.3);tock(c['thia']+.33,.7,-.3);add(c['thia']+.35,thud(),.45,-.3);add(c['thia']+.45,snap(),.4);add(c['vit'],shimmer(.35),.05)
s=c['sugar'];tock(s+.04,.6,.4);add(s+.10,snap(),.5,.4);add(s+.1,n_(.5,600,2600,5),.16,.4)
for i in range(4):add(s+.25+i*.38/2.6*2.6,n_(.05,400,1800,60),.25,.4)
# things only he sees, then both drugs
t=c['keep']+.1
while t<c['halo2']-.05:add(t,n_(.09,250,1500,22),.30,rng.uniform(-.8,.8));t+=.10+.05*rng.random()
for i in range(10):q=c['halo2']+.34+i*.045;bead(q,.15,.4);tock(q,.08,.4)
add(c['halo2']+.62,rev(thud(),.6,.5),.7,.3);add(c['halo2']+.72,snap(),.35);storm(c['halo2'],c['never'],.04,.03,3)
add(c['never']+.02,thud(),.5)
for d in(0,.16):add(c['alone']-.06+d,whoosh(.16,900,6000),.5);add(c['alone']-.02+d,snap(),.9)
add(c['easy']+.1,breath(.8,0),.26);add(c['safe']+.2,breath(.9,0),.26);cloth(c['safe']+.05,.35,.12);tock(c['job']+.1,.2,.3)
rattle(D-.62,D-.14,.16);add(D-.14,whoosh(.14,300,3000),.3)
done('/home/claude/px/vid/wrongcalm/mix.wav',((c['leaned'],c['some']),(c['press'],c['like']),(c['fits']+.12,c['shake']),(c['halo2'],c['never'])))
