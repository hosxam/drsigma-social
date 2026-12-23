import math
import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/missinglink')
import sndlib as L;L.load('missinglink','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F;c=F.c;DU=F.DUR
for k in F.CK:cut(c[k])
def creak(d,f=38):t=T(d);return bp(np.sign(np.sin(2*np.pi*(f*t+20*t*t)))*rng.uniform(.6,1,len(t)),200,1100)*np.sin(np.pi*t/d)**1.2
def cloth(d):t=T(d);n=rng.standard_normal(len(t));return bp(n,900,5200)*(.55+.45*np.sin(2*np.pi*23*t+3*np.sin(2*np.pi*5*t)))*np.sin(np.pi*t/d)**.7
def squish(d=.3,f=300):t=T(d);return bp(rng.standard_normal(len(t)),f,f*4)*np.sin(np.pi*t/d)**2*(1+.6*np.sin(2*np.pi*31*t))
def bub():t=T(.07);return np.sin(2*np.pi*(260*t+2400*t*t))*np.exp(-t*45)*np.minimum(1,t*500)
def clank():
    t=T(.16);return (np.sin(2*np.pi*1130*t)*.4+np.sin(2*np.pi*1873*t)*.3+np.sin(2*np.pi*2741*t)*.25)*np.exp(-t*42)+bp(rng.standard_normal(len(t)),1800,7000)*np.exp(-t*120)*.6
def boom():t=T(.5);return np.sin(2*np.pi*(88*t-55*t*t))*np.exp(-t*9)
def bed(a,b,l,h,g,p=0.):n=int((b-a)*sr);z=np.arange(n)/sr;add(a,bp(rng.standard_normal(n),l,h)*np.minimum(1,np.minimum(z*6,(n/sr-z)*6)),g,p)
def page():t=T(.13);return bp(rng.standard_normal(len(t)),1600,7000)*np.sin(np.pi*t/.13)**1.2
def throb(t,g=.4):x=T(.16);add(t,np.sin(2*np.pi*(78*x-70*x*x))*np.exp(-x*20),g)
def rustle(d=.10):return bp(rng.standard_normal(int(d*sr)),1500,5600)*np.hanning(int(d*sr))
def splash(d=.45):t=T(d);return bp(rng.standard_normal(len(t)),500,4200)*np.exp(-t*9)*np.minimum(1,t*200)*(1+.5*np.sin(2*np.pi*26*t))
def boot():t=T(.09);return np.sin(2*np.pi*(120*t-200*t*t))*np.exp(-t*40)+bp(rng.standard_normal(len(t)),300,1500)*np.exp(-t*70)*.6
def cross(t0):
    for d in(0,.16):add(t0+d,whoosh(.16,900,6000),.42);add(t0+d+.09,snap(),.75)
# steps, ball rolling away, knee swelling
bed(0,c['fil'],300,1500,.05);bed(0.02,1.2,160,620,.28,.2)
for i in range(4):add(.06+i*.26,boot(),.30*(1-.15*i),-.3+i*.25)
add(.08,creak(1.0,26),.55);add(.3,squish(.8,160),.35)
for i in range(3):throb(.35+i*.83,.5)
add(c['why']+.05,creak(1.,30),.6)
for i in range(3):throb(c['why']+.15+i*.42,.6)
add(c['fil']+.02,whoosh(.5,150,1600),.3);add(c['fil']+.1,squish(.9,220),.5);bed(c['fil'],c['small'],120,420,.12)
add(c['small']+.35,whoosh(.7,200,2800),.45)
h=c['leak'];add(h,snap(),.7);add(h,splash(.6),.7);add(h,thud(),.5)
for i in range(11):add(h+.15+i*.12,bub(),.30,rng.uniform(-.6,.6))
add(c['use'],whoosh(.2,800,4000),.25,.4)
for i in range(2):add(c['use']+.05+i*.6,creak(.4,40),.25,.4)
# plug
bed(c['norm'],c['plug']+.3,200,900,.16)
for i in range(6):add(c['norm']+.1+i*.17,bub(),.28,rng.uniform(-.5,.5))
for i in range(26):add(c['first']+.18+i*.062,squish(.06,520),.42,-.5+i*.02);add(c['first']+.2+i*.062,boot(),.13,-.3)
add(c['plug']+.55,thud(),.6);add(c['plug']+.55,squish(.2,200),.6);add(c['works']+.03,snap(),.35)
for i in range(6):add(c['loose']-.1+i*.17,creak(.16,55),.30,(-1)**i*.3)
add(c['net'],shimmer(.4),.06);add(c['net'],cloth(.5),.25)
# the chain
bed(c['so'],c['him'],180,700,.07);t_=c['so']+.15
while t_<c['tied']-.1:
    if t_>c['so']+.1:add(t_,clank(),.24,rng.uniform(-.6,.6));add(t_+.05,boot(),.28,rng.uniform(-.6,.6));add(t_+.12,cloth(.14),.22,rng.uniform(-.5,.5))
    t_+=1/2.45
h=c['tied'];add(h-.25,whoosh(.7,400,5000),.5,.3)
for i in range(9):add(h-.2+i*.08,snap(),.30,.6-i*.13)
add(h+.55,creak(.25,70),.6);add(h+.58,thud(),.6)
# one missing
bed(c['him'],c['haem'],90,320,.14)
add(c['him']+.1,whoosh(.4,200,1400,0),.25);add(c['one'],page(),.35)
for i in range(3):t_=c['fac']-.55+.05+i/1.55;add(t_,clank(),.26,-.5+i*.2);add(t_+.06,boot(),.28,-.5+i*.2)
add(c['fac']+.02,thud(),.7);add(c['fac'],snap(),.5)
h=c['stops']+.40;add(c['stops']+.05,whoosh(.35,300,2600,0),.3);add(h,clank(),.6);add(h,thud(),.7);add(h+.03,splash(.6),.7);add(h+.18,clank(),.25,.2);add(h+.2,hiss(.5),.05)
add(c['nonet'],whoosh(.3,150,1500,0),.3);add(c['wash'],splash(.9),.6);add(c['wash']+.05,whoosh(1.1,200,2200,0),.5)
for i in range(16):add(c['wash']+.1+i*.06,bub(),.3,rng.uniform(-.5,.5))
# joint fills
bed(c['haem'],c['now'],100,380,.16);add(c['haem']+.1,creak(1.9,22),.45)
for i in range(4):throb(c['haem']+.2+i*.5,.45)
for i in range(6):add(c['haem']+.25+i*.32,drop(330),.10)
# ibuprofen
add(c['now']+.08,cloth(.45),.45,.5)
for i in range(5):add(c['now']+.35+i*.05,snap(),.12,.4)
add(c['ibu'],page(),.45);cross(c['weak']+.02)
for i in range(8):add(c['wkn']+.15+i*.05,bub(),.2,rng.uniform(-.6,.6))
add(c['wkn']+.6,creak(1.,24),.5);add(c['left']+.1,squish(.8,180),.5);add(c['left']+.5,splash(.5),.4)
# muscle
add(c['inj']+.05,page(),.4);add(c['inj']+.35,squish(.4,600),.5);add(c['inj']+.5,snap(),.4);cross(c['new'])
add(c['new']+.25,splash(.5),.4);add(c['new']+.1,squish(1.0,150),.65);throb(c['hole']-.05,.7);throb(c['hole']+.3,.5)
# factor in, chain runs, net ties
add(c['what']+.1,shimmer(.5),.05);add(c['link'],thud(),.4)
add(c['vein']+.15,hiss(1.0),.09,.3);add(c['vein']+.15,creak(.9,60),.18,.4)
for i in range(9):add(c['vein']+.3+i*.105,bub(),.28,-.5+i*.12)
a=c['nw'];add(a-.02,whoosh(.26,300,3500,0),.45);add(a+.24,boom(),.7);add(a+.24,boot(),.7);add(a+.25,clank(),.4)
for i in range(7):add(a+.30+i*.125,clank(),.24,-.6+i*.2);add(a+.33+i*.125,boot(),.22,-.6+i*.2)
for i in range(6):add(a+.80+i*.055,snap(),.38,.6-i*.2)
add(a+1.13,creak(.22,70),.6);add(a+1.14,thud(),.7);add(c['bef'],page(),.4,.5);add(c['bef']+.05,rustle(),.4,.5)
# rest, ice, pressure
add(c['rest']+.1,cloth(.45),.5);add(c['rest']+.12,thud(),.35);add(c['ice']+.14,thud(),.6)
for i in range(6):add(c['ice']+.14+i*.025,snap(),.22,rng.uniform(-.3,.3))
add(c['ice']+.16,rustle(.2),.5)
for i in range(5):add(c['pres']+i*.095,cloth(.13),.6,-.4+i*.2)
# three bleeds, three scars
d=(c['nob']-c['bec'])/3
for i in range(3):
    x=c['bec']+i*d;add(x+.08,squish(.5,170),.6);throb(x+.1,.6);throb(x+.4,.4);add(x+.42*d+.05,creak(.3,28),.6);add(x+.45*d,rustle(.16),.5)
bed(c['bec'],c['nob'],100,360,.10)
# home again, the ball comes back
bed(c['nob'],DU,300,1500,.06);add(c['som']+.05,whoosh(.7,200,1600),.30);
for i in range(6):add(c['som']+i*.09,boot(),.18,-.6+i*.24)
bed(DU-1.6,DU-.1,160,620,.26,.3)
for i in range(4):add(DU-1.45+i*.34,boot(),.22,.5-i*.25)
done('/home/claude/px/vid/missinglink/mix.wav',[(c['norm'],c['haem'])])
