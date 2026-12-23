import math
import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/coldfeet')
import sndlib as L;L.load('coldfeet','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F;c=F.c;LOOP=F.LOOP;DU=F.DUR
for k in F.CK:cut(c[k])
cut(LOOP);cut(c['fin']-.3);cut(c['fast']+.42)
def squish(d=.3,f=300):t=T(d);return bp(rng.standard_normal(len(t)),f,f*4)*np.sin(np.pi*t/d)**2*(1+.6*np.sin(2*np.pi*31*t))
def creak(d):t=T(d);return bp(np.sign(np.sin(2*np.pi*(38*t+20*t*t)))*rng.uniform(.6,1,len(t)),200,1100)*np.sin(np.pi*t/d)**1.2
def bub():t=T(.07);return np.sin(2*np.pi*(260*t+2400*t*t))*np.exp(-t*45)*np.minimum(1,t*500)
def cloth(d):t=T(d);n=rng.standard_normal(len(t));return bp(n,900,5200)*(.55+.45*np.sin(2*np.pi*23*t+3*np.sin(2*np.pi*5*t)))*np.sin(np.pi*t/d)**.7
def clunk(t,g=.5):add(t,thud(),g);add(t+.01,snap(),g*.7)
def bed(a,b,l,h,g,p=0.):n=int((b-a)*sr);z=np.arange(n)/sr;add(a,bp(rng.standard_normal(n),l,h)*np.minimum(1,np.minimum(z*6,(n/sr-z)*6)),g,p)
def lub(t,g):
    x=T(.13);add(t,np.sin(2*np.pi*(72*x-60*x*x))*np.exp(-x*22)+.25*bp(rng.standard_normal(len(x)),90,400)*np.exp(-x*40),g);y=T(.09);add(t+.13,np.sin(2*np.pi*(96*y-80*y*y))*np.exp(-y*34),g*.7)
def beats(a,b,hz,g,mon=0):
    n=math.ceil(a*hz)
    while n/hz<b:
        lub(n/hz,g)
        if mon:add(n/hz,beep(820,.05),mon)
        n+=1
def water(a,b,g,l=900,h=7000):bed(a,b,l,h,g);bed(a,b,300,900,g*.5)
# hook: the arm slips and hangs
add(.08,cloth(.45),.75,.3);add(F.FALL+.30,thud(),.85,.3);add(F.FALL+.34,cloth(.25),.4,.3)
for i,g in enumerate((.18,.11,.06)):add(.75+i*.42,cloth(.22),g,.3)
for i in range(3):add(c['norm']+.02+i*.24,beep(960,.07),.14,-.2)
add(c['but'],whoosh(.4,300,2600),.22);add(c['why']+.2,breath(.6),.16);add(c['why']+1.0,breath(.6,0),.12)
# two days
bed(c['two'],c['less'],150,520,.06);a,b=c['two'],c['less']
for i in range(8):add(a+.12+i*.21,cloth(.14),.30,-.4);add(a+.2+i*.21,thud(),.16,-.4)
for i in range(4):add(a+.2+i*.42,drop(330+40*i),.22,.3)
for i in range(4):add(b+.35+i*.24,drop(560-60*i),.18)
add(b+.2,whoosh(.9,200,1500,0),.24);beats(b,c['think'],2.0,.35)
# garden
water(c['think'],c['down']+.1,.17);water(c['down']+.05,c['pinch'],.05,1200,5000)
for i in range(5):add(c['turn']+.12+i*.13,creak(.12),.42,-.3)
add(c['down']+.2,whoosh(.5,300,3000,0),.22)
for i in range(6):add(c['down']+.4+i*.1,drop(480+30*(i%3)),.12)
water(c['pinch'],c['pinch']+.5,.09,600,4000);add(c['pinch']+.45,squish(.16,400),.6);n=int((c['her']-c['pinch']-.5)*sr);z=np.arange(n)/sr;add(c['pinch']+.52,bp(rng.standard_normal(n),2200,11000)*np.minimum(1,np.minimum(z*20,(n/sr-z)*8))*(.85+.15*np.sin(2*np.pi*19*z)),.24,.2)
# her body
beats(c['her'],c['it'],2.4,.42)
add(c['it']+.1,creak(1.1),.55)
for i in range(5):add(c['it']+.18+i*.19,squish(.13,260),.45,rng.uniform(-.5,.5))
for k in('hands','feet','skin'):add(c[k]+.05,creak(.35),.40);add(c[k]+.12,squish(.15,340),.35);add(c[k]+.30,snap(),.22)
beats(c['heart'],c['so'],2.6,.85)
beats(c['so'],c['touch'],2.6,.22,.07);clunk(c['so']+.12,.3)
# feet
add(c['touch']+.02,whoosh(.35,300,2400),.18);add(c['touch']+.36,cloth(.2),.42);add(c['touch']+.38,thud(),.25)
add(c['cold'],hiss(.8),.055)
for i in range(7):add(c['cold']+.05+i*.10,snap(),.10,rng.uniform(-.8,.8))
add(c['press']+.10,cloth(.22),.28);add(c['press']+.38,squish(.2,200),.6);add(c['press']+.40,thud(),.35);add(c['let'],squish(.14,420),.45);add(c['let']+.05,whoosh(.3,300,2400,0),.2)
for n_ in('n1','n2','n3','n4'):add(c[n_],thud(),.75);add(c[n_]+.01,snap(),.55);add(c[n_]+.02,key(),.5)
add(c['still'],whoosh(.5,150,1500,0),.35)
# shock
add(c['shock']+.10,thud(),1.);add(c['shock']+.10,snap(),.8);add(c['shock']+.13,squish(.12,160),.5);beats(c['shock']+.3,c['cant'],2.6,.28)
for i in range(3):add(c['nice']+.02+i*.22,beep(960,.06),.10)
add(c['nice']+.33,snap(),.5)
for d in(.85,1.01):add(c['nice']+d,whoosh(.16,900,6000),.42);add(c['nice']+d+.09,snap(),.75)
# slipping
add(c['cant']+.05,creak(1.1),.6);bed(c['cant'],c['drops'],60,240,.20)
add(c['drops']+.05,squish(.55,180),.7);add(c['drops']+.12,snap(),.7);add(c['drops']+.10,whoosh(.6,200,2200,0),.4)
x=T(.6);add(c['fin']-.02,np.sin(2*np.pi*(170*x-120*x*x))*np.sin(np.pi*x/.6)*.8,.35);clunk(c['fin']+.30,.9)
for i in range(4):add(c['fin']+.35+i*.27,beep(560,.10),.12)
add(c['late'],thud(),1.);add(c['late'],snap(),.8);beats(c['fin'],c['dont'],3.2,.38)
add(c['dont'],shimmer(.5)*1.,.16)
for i in range(10):add(c['dont']+.03+i*.05,key(),.45)
clunk(c['dont']+.56,.4);beats(c['dont']+.6,c['ster'],2.6,.22,.05)
# fluid
add(c['ster'],cloth(.3),.26)
for i in range(12):add(c['ster']+.08+i*.06,bub(),.2,rng.uniform(-.5,.5))
water(c['ster'],c['ten'],.10,700,5000);add(c['vein'],squish(.16,320),.4);add(c['fast'],whoosh(1.2,300,5000),.38);beats(c['fast']+.42,c['ten'],2.4,.45)
water(c['ten']+.02,c['ten']+.26,.22);water(c['twenty']-.02,c['twenty']+.36,.24)
for i in range(8):add(c['ten']+.04+i*.05,bub(),.24)
clunk(c['ten']+.26,.4);clunk(c['twenty']+.38,.45);clunk(c['kilo']+.04,.85)
# better
add(c['look']+.18,cloth(.2),.2);add(c['look']+.3,breath(.55),.2)
add(c['sugar']+.05,whoosh(.25,300,2400),.2);clunk(c['sugar']+.28,.4)
for i in range(4):add(c['sugar']+.55+i*.14,key(),.6)
bed(c['warm'],c['sign'],180,700,.05)
for i in range(5):add(c['warm']+.08+i*.13,cloth(.10),.26,.2*(-1)**i)
add(c['now']+.30,cloth(.22),.36);add(c['now']+.32,thud(),.2)
add(c['sign']+.10,cloth(.5),.42);add(c['sign']+.55,breath(.4),.16);beats(c['sign'],LOOP,1.8,.18,.04)
done('/home/claude/px/vid/coldfeet/mix.wav',[(c['it'],c['hands']),(c['cant'],c['fin']-.3)])
