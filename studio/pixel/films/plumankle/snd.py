import math
import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/plumankle')
import sndlib as L;L.load('plumankle','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F;c=F.c;DU=F.DUR
for k in F.CK:cut(c[k])
def creak(d,f=38):t=T(d);return bp(np.sign(np.sin(2*np.pi*(f*t+20*t*t)))*rng.uniform(.6,1,len(t)),200,1100)*np.sin(np.pi*t/d)**1.2
def cloth(d):t=T(d);n=rng.standard_normal(len(t));return bp(n,900,5200)*(.55+.45*np.sin(2*np.pi*23*t+3*np.sin(2*np.pi*5*t)))*np.sin(np.pi*t/d)**.7
def squish(d=.3,f=300):t=T(d);return bp(rng.standard_normal(len(t)),f,f*4)*np.sin(np.pi*t/d)**2*(1+.6*np.sin(2*np.pi*31*t))
def bub():t=T(.07);return np.sin(2*np.pi*(260*t+2400*t*t))*np.exp(-t*45)*np.minimum(1,t*500)
def clink():
    t=T(.10);f=rng.uniform(3000,5200);return (np.sin(2*np.pi*f*t)*.5+np.sin(2*np.pi*f*1.47*t)*.35)*np.exp(-t*60)+bp(rng.standard_normal(len(t)),3000,9000)*np.exp(-t*160)*.6
def wood():t=T(.12);return np.sin(2*np.pi*(310*t-500*t*t))*np.exp(-t*45)+bp(rng.standard_normal(len(t)),700,3400)*np.exp(-t*80)*.9
def crunch(d=.5):
    n=int(d*sr);a=np.zeros(n)
    for i in range(46):
        s=int(rng.random()**1.7*(n-2400));g=T(.05);a[s:s+len(g)]+=bp(rng.standard_normal(len(g)),500,4200)*np.exp(-g*rng.uniform(60,160))*rng.uniform(.4,1)
    return a
def boom():t=T(.5);return np.sin(2*np.pi*(88*t-55*t*t))*np.exp(-t*9)
def bed(a,b,l,h,g,p=0.):n=int((b-a)*sr);z=np.arange(n)/sr;add(a,bp(rng.standard_normal(n),l,h)*np.minimum(1,np.minimum(z*6,(n/sr-z)*6)),g,p)
def page():t=T(.13);return bp(rng.standard_normal(len(t)),1600,7000)*np.sin(np.pi*t/.13)**1.2
def throb(t,g=.4):x=T(.16);add(t,np.sin(2*np.pi*(78*x-70*x*x))*np.exp(-x*20),g)
def pop():t=T(.08);return np.sin(2*np.pi*(420*t-1500*t*t))*np.exp(-t*50)+bp(rng.standard_normal(len(t)),900,5000)*np.exp(-t*120)*.8
def rip(d=.3):
    n=int(d*sr);a=np.zeros(n)
    for i in range(26):
        s=int(rng.random()*(n-1200));g=T(.02);a[s:s+len(g)]+=bp(rng.standard_normal(len(g)),900,6500)*np.exp(-g*rng.uniform(150,320))*rng.uniform(.4,1)
    return a
def stepf():t=T(.12);return np.sin(2*np.pi*(120*t-160*t*t))*np.exp(-t*38)+.45*bp(rng.standard_normal(len(t)),500,2600)*np.exp(-t*70)
def tk():t=T(.03);return bp(rng.standard_normal(len(t)),2200,7000)*np.exp(-t*190)
def press(t,p):add(t,squish(.16,240),.75,p);add(t+.03,thud(),.45,p)
# hook: the sock comes off
add(.03,cloth(.34),1.,-.1);add(.05,whoosh(.32,500,4200),.5);add(.36,thud(),.8);add(.37,snap(),.55)
for i in range(4):throb(.62+i*.62,.55)
bed(0,c['go'],180,600,.045)
q=[c['doc']+.42,c['four']-.02,c['m1']+.02,c['m1']+.34]
for t_,p in zip(q,(.5,.2,-.5,-.2)):press(t_+.12,p);add(t_+.13,tk(),.4)
x=c['cancel'];add(x-.05,page(),.8);add(x+.02,whoosh(.18,900,5000),.3);add(x+.42,thud(),1.);add(x+.42,snap(),.7);add(x+.62,page(),.7);add(x+.80,creak(.18,70),.5);add(x+.98,boom(),.6);add(x+.98,wood(),1.)
throb(c['care']+.1,.6);throb(c['care']+.6,.6)
# rewind
x=c['go'];n=int((c['lands']-x)*sr);z=np.arange(n)/sr;add(x,bp(rng.standard_normal(n),700,5200)*(.5+.5*np.sign(np.sin(2*np.pi*(18*z+14*z*z))))*np.sin(np.pi*z/z[-1])**.5,.42)
for i in range(14):add(x+.05+i*.075,tk(),.42,.5)
add(x+.6,cloth(.4),.5,-.2)
# the pitch
bed(c['lands'],c['out'],300,1500,.10);bed(c['lands'],c['rolls'],700,2400,.05)
add(c['lands'],thud(),.6,-.3);add(c['lands']+.05,whoosh(.7,200,2600),.45);h=c['side']+.02;add(h,boom(),.9);add(h,thud(),1.);add(h+.02,crunch(.28),.45);add(h+.1,cloth(.3),.4)
x=c['rolls'];add(x+.12,creak(.5,44),.8);add(x+.15,cloth(.45),.5);add(x+.3,crunch(.35),.35);add(x+.62,thud(),.6)
for i in range(5):add(x+.1+i*.2,bp(rng.standard_normal(int(.09*sr)),2500,8000)*np.hanning(int(.09*sr)),.22,rng.uniform(-.6,.6))
# inside: strap
add(c['out']+.05,whoosh(1.0,150,1800),.42);bed(c['out'],c['small'],120,420,.12)
add(c['pull']-.1,creak(.75,30),1.);add(c['pull']+.1,creak(.55,52),.6)
for k in range(7):add(c['tear']+.05+.72*k/7/1.25+.02,pop(),.62,rng.uniform(-.5,.5))
add(c['tear']+.05,rip(.6),.8);add(c['tear']+.62,boom(),.45)
for i in range(6):add(c['tear']+.4+i*.17,bub(),.2,rng.uniform(-.6,.6))
# vessels and flood
bed(c['small'],c['plum'],130,480,.12);tb=c['small']+.86
for i in range(3):add(tb+i*.03,pop(),.75,-.5+i*.5)
add(tb,squish(.35,200),.8);x=tb+.1
while x<c['plum']-.05:add(x,bub(),.32,rng.uniform(-.8,.8));x+=.075
add(c['so'],whoosh(1.9,150,1500),.55);add(c['so']+.3,creak(1.5,20),.4)
# plum
for d,g in((.15,.8),(.40,.45),(.62,.25)):add(c['plum']+d,thud(),g,-.5)
add(c['plum']+.02,squish(.4,260),.5)
bed(c['tells'],c['press'],120,420,.11)
for i in range(6):add(c['tells']+.1+i*.2,bub(),.22,rng.uniform(-.6,.6))
add(c['dont']+.02,page(),.5)
for d in(.86,1.02):add(c['dont']+d,whoosh(.16,900,6000),.42);add(c['dont']+d+.09,snap(),.8)
for i in range(3):add(c['bone']+.1+i*.5,clink(),.25)
# four places
for k,d,p in(('press',.22,.5),('tip',.03,.5),('each',.05,-.5),('each',.57,-.5),('two',.22,.2),('one',.05,-.2)):press(c[k]+d+.10,p);add(c[k]+d+.12,clink(),.30,p)
for i in range(3):throb(c['does']+.15+i*.42,.45)
# four steps, then on
bed(c['steps'],c['hurts'],200,800,.05);bed(c['both'],c['brk'],200,800,.05)
for i in range(4):add(c['steps']+.10+i*.32,stepf(),.95,-.2+.4*(i%2));add(c['steps']+.12+i*.32,tk(),.5,.4)
for i in range(6):add(c['both']+.12+i*.34,stepf(),.65,-.2+.4*(i%2))
add(c['hurts']+.04,thud(),.8);add(c['cant'],thud(),.8);throb(c['hurts']+.3,.5);throb(c['cant']+.3,.5);x=c['xr']-.12;add(x,whoosh(.2,700,4200),.5);add(x+.17,thud(),.9);add(x+.18,snap(),.7)
for x in(c['both']+.05,c['both']+.42,c['feel']):add(x,page(),.35);add(x+.2,tk(),.7);add(x+.29,snap(),.45)
add(c['brk']+.1,whoosh(1.1,200,2200),.35);add(c['brk']+.65,snap(),.6);bed(c['brk'],c['nopic'],120,420,.10)
x=c['nopic'];add(x,snap(),.5)
for d in(.10,.26):add(x+d,whoosh(.14,900,6000),.35);add(x+d+.06,snap(),.6)
add(x+.42,page(),.9);add(x+.55,page(),.6)
x=c['nocast'];add(x,thud(),.6);add(x+.18,crunch(.3),.22);add(x+.34,boom(),.25);add(x+.50,crunch(.4),.8);add(x+.72,thud(),.6)
for i in range(4):add(c['brace']+.08+i*.10,rip(.12),.55,-.3+i*.2)
add(c['brace']+.08,cloth(.45),.7);add(c['brace']+.56,snap(),.6)
x=c['move']
while x<c['purple']-.2:add(x,cloth(.34),.38,-.2);x+=.45
throb(c['purple']+.1,.35);throb(c['purple']+.7,.35)
bed(c['let'],DU-.6,200,800,.05)
x=c['let']+.12
while x<c['loop']-.05:add(x,stepf(),.95,rng.uniform(-.2,.2));x+=.43
add(c['loop']+.08,cloth(.46),1.);add(c['loop']+.08,whoosh(.4,400,3200),.3);add(DU-.1,snap(),.5)
done('/home/claude/px/vid/plumankle/mix.wav',[(c['small'],c['plum'])])
