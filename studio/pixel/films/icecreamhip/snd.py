import math
import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/icecreamhip')
import sndlib as L;L.load('icecreamhip','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F;c=F.c;DU=F.DUR
for k in F.CK:cut(c[k])
def bed(a,b,l,h,g,p=0.):n=int((b-a)*sr);z=np.arange(n)/sr;add(a,bp(rng.standard_normal(n),l,h)*np.minimum(1,np.minimum(z*6,(n/sr-z)*6)),g,p)
def sea(a,b,g=.09):n=int((b-a)*sr);z=np.arange(n)/sr;add(a,bp(rng.standard_normal(n),260,1500)*(.45+.55*np.sin(2*np.pi*.32*z+1)**2)*np.minimum(1,np.minimum(z*6,(n/sr-z)*6)),g)
def squish(d=.3,f=300):t=T(d);return bp(rng.standard_normal(len(t)),f,f*4)*np.sin(np.pi*t/d)**2*(1+.6*np.sin(2*np.pi*31*t))
def creak(d,f=38):t=T(d);return bp(np.sign(np.sin(2*np.pi*(f*t+20*t*t)))*rng.uniform(.6,1,len(t)),200,1100)*np.sin(np.pi*t/d)**1.2
def cloth(d):t=T(d);n=rng.standard_normal(len(t));return bp(n,900,5200)*(.55+.45*np.sin(2*np.pi*23*t))*np.sin(np.pi*t/d)**.7
def grind(d=.3):
    n=int(d*sr);a=np.zeros(n)
    for i in range(int(90*d)):
        s=int(rng.random()*(n-2400));g=T(.045);a[s:s+len(g)]+=bp(rng.standard_normal(len(g)),300,2400)*np.exp(-g*rng.uniform(70,170))*rng.uniform(.4,1)
    return a
def boom():t=T(.45);return np.sin(2*np.pi*(84*t-50*t*t))*np.exp(-t*10)
def step(h=1.):t=T(.10);return (bp(rng.standard_normal(len(t)),120,900)*np.exp(-t*45)+.8*np.sin(2*np.pi*(120*t-200*t*t))*np.exp(-t*38))*h
def crisp():t=T(.05);return bp(rng.standard_normal(len(t)),1800,7500)*np.exp(-t*85)
def throb(t,g=.4):x=T(.16);add(t,np.sin(2*np.pi*(78*x-70*x*x))*np.exp(-x*20),g)
def zip_():t=T(.12);return bp(rng.standard_normal(len(t)),1500,6000)*np.sin(np.pi*t/.12)**2
def metal():t=T(.25);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*(22+i*7)) for i,f in enumerate((1730,2790,4310)))/3+bp(rng.standard_normal(len(t)),2500,8000)*np.exp(-t*120)*.5
# hook
sea(0,c['film'],.10);add(.14,creak(.16,70),.55);add(.18,squish(.36,420),1.);add(.52,whoosh(.35,300,2600,0),.5,.3);add(.30,crisp(),.5);add(.86,squish(.16,200),.8,.3);add(.87,thud(),.6,.3)
for i in range(3):t_=c['limps']+.08+i*.345;add(t_,step(1. if i%2 else .5),.8 if i%2 else .5);add(t_+(.0 if i%2 else .02),cloth(.14),.22)
add(c['points']+.05,cloth(.3),.4);add(c['points']+.32,thud(),.35);[throb(c['points']+.3+i*.42,.5) for i in range(2)]
bed(c['film'],c['why'],100,260,.10);add(c['film']+.02,snap(),.5);add(c['film']+.05,whoosh(1.0,500,2600),.22);add(c['perf'],crisp(),.5);add(c['perf']+.09,crisp(),.65)
add(c['why']+.1,whoosh(.5,150,1500),.35);[throb(c['why']+.25+i*.45,.62) for i in range(4)]
# nerves
bed(c['share'],c['ball'],140,420,.07);add(c['share']+.05,whoosh(1.0,700,4200),.28)
t_=c['hurts']
while t_<c['ball']-.15:add(t_,zip_(),.26,rng.uniform(-.4,.4));t_+=.29
[throb(c['hurts']+.05+i*.5,.5) for i in range(2)];[throb(c['blame']+.2+i*.42,.62) for i in range(3)]
add(c['go'],whoosh(.95,150,2200),.6)
# hip
bed(c['ball'],c['pic'],90,300,.09);add(c['ball']+.1,squish(.2,200),.35);add(c['neck']+.02,creak(.25,46),.35);add(c['plate']+.12,squish(.26,500),.45);add(c['soft']+.05,whoosh(.5,300,1800),.2);add(c['soft']+.1,squish(.3,260),.45)
for i in range(3):x=c['heavy']+.10+i*.60;add(x,boom(),.45);add(x,creak(.3,30),.4)
for x,g in((c['give']+.35,.9),(c['give']+.75,1.)):add(x,grind(.28),g*.7);add(x,thud(),g*.7);add(x+.02,snap(),.4)
# ice cream
sea(c['pic'],c['exc'],.09);add(c['slide'],squish(1.15,360),.75);add(c['slide']+.2,creak(.5,60),.25)
for i in range(4):add(c['slide']+.5+i*.2,drop(420+40*i),.12,.2)
add(c['exc']+.04,metal(),.45,-.3);add(c['scoop']+.02,squish(.2,300),.5,-.2);add(c['scoop']+.05,metal(),.22,-.3);add(c['slips']-.04,squish(.42,420),.9,.2);add(c['slips'],creak(.4,70),.4,.2)
for i in range(6):add(c['slips']+.03+i*.06,crisp(),.45,.3)
# steps
for i,d in enumerate((.24,.62,1.0)):x=c['every']+d;add(x-.01,step(1.),.9,.3);add(x,grind(.26),.7+.1*i);add(x,thud(),.75);add(x+.02,boom(),.35)
bed(c['every'],c['norm'],90,300,.08)
for i in range(5):
    x=c['loses']+.12+i*.40
    if x<c['bl']+.3:throb(x,.5)
add(c['bl']+.02,whoosh(.7,150,1500,0),.45);add(c['die'],creak(.7,22),.5);add(c['die']+.05,whoosh(.7,120,1350,0),.35)
# wrong idea
bed(c['norm'],c['bend'],100,260,.10);add(c['norm']+.02,snap(),.45);add(c['rest']+.02,crisp(),.5);add(c['no']+.02,whoosh(.16,900,6000),.45);add(c['no']+.12,snap(),.8);add(c['no']+.18,whoosh(.16,900,6000),.45);add(c['no']+.28,snap(),.8)
# exam
bed(c['bend'],c['xray'],220,800,.06);add(c['bend']+.10,cloth(.7),.45);add(c['bend']+.4,creak(.35,40),.25);add(c['out']-.02,whoosh(.55,250,2600),.55);add(c['out'],cloth(.5),.45,.2);add(c['out']+.52,thud(),.5,.2);throb(c['clue']+.05,.4)
add(c['xray']+.04,whoosh(.2,500,3500),.45);add(c['xray']+.22,snap(),.7);add(c['xray']+.44,zip_(),.4,-.4);add(c['xray']+.64,zip_(),.4,.4);add(c['two']+.02,whoosh(.2,500,3500),.45);add(c['two']+.22,snap(),.7);bed(c['xray'],c['until'],100,260,.10)
bed(c['until'],c['has'],220,800,.06);bed(c['until']+.02,c['foot'],200,900,.14);add(c['until']+.98,thud(),.35);add(c['foot']+.2,squish(.14,240),.35)
for i in range(6):add(c['until']+.05+i*.15,crisp(),.13,.3)
# screw
bed(c['has'],c['did'],90,300,.08);add(c['screw'],servo(c['holds']+.12-c['screw']),.40);add(c['screw']+.1,grind(.38),.45);add(c['holds']+.12,metal(),.6);add(c['holds']+.12,thud(),.8)
bed(c['did'],c['loop'],140,420,.07);t_=c['did']+.05
while t_<c['loop']-.1:add(t_,zip_(),.24,rng.uniform(-.4,.4));t_+=.29
throb(c['did']+.1,.5);throb(c['passed']+.05,.6);throb(c['passed']+.45,.6)
sea(c['loop'],DU,.10);add(c['loop']+.02,whoosh(.26,300,2600),.45);add(c['loop']+.25,squish(.22,260),.95);add(c['loop']+.26,thud(),.6);add(c['loop']+.28,crisp(),.4)
done('/home/claude/px/vid/icecreamhip/mix.wav',[(c['ball'],c['pic'])])
