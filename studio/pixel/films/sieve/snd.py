import math,sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/sieve']
import sndlib as L;L.load('sieve','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F;c=F.c
for k in F.CUT:cut(c[k])
for t in(c['go']+.42,c['sends']-.12,c['lungs']-.25,DUR-.40 if 'DUR' in globals() else F.DUR-.40):cut(t)
E_=F.DUR
def squish(d=.3,f=300):t=T(d);return bp(rng.standard_normal(len(t)),f,f*4)*np.sin(np.pi*t/d)**2*(1+.6*np.sin(2*np.pi*31*t))
def creak(d,f=38):t=T(d);return bp(np.sign(np.sin(2*np.pi*(f*t+20*t*t)))*rng.uniform(.6,1,len(t)),200,1100)*np.sin(np.pi*t/d)**1.2
def bed(a,b,l,h,g,p=0.):n=max(10,int((b-a)*sr));z=np.arange(n)/sr;add(a,bp(rng.standard_normal(n),l,h)*np.clip(np.minimum(z*9,(n/sr-z)*9),0,1),g,p)
def water(a,b,g,p=0.):
    bed(a,b,500,2600,g,p);bed(a,b,2600,7000,g*.45,p);q=a+.05
    while q<b-.1:add(q,drop(rng.uniform(380,1000)),g*rng.uniform(.5,1.2),rng.uniform(-.4,.4));q+=rng.uniform(.03,.09)
def lub(t,g):
    x=T(.13);add(t,np.sin(2*np.pi*(72*x-60*x*x))*np.exp(-x*22)+.25*bp(rng.standard_normal(len(x)),90,400)*np.exp(-x*40),g);y=T(.09);add(t+.13,np.sin(2*np.pi*(96*y-80*y*y))*np.exp(-y*34),g*.7)
def beats(a,b,hz,g):
    n=math.ceil(a*hz)
    while n/hz<b:lub(n/hz,g);n+=1
def clunk(t,g=.5):add(t,thud(),g);add(t+.01,snap(),g*.7)
def ratchet(a,b,g=.45,n=9):
    for i in range(n):add(a+(b-a)*i/n,key(),g);add(a+(b-a)*i/n+.01,snap(),g*.35)
# hook
clunk(.15,.9);water(.17,c['arm'],.34);water(c['arm'],c['why'],.16,.3);add(c['arm']+.22,squish(.5,220),.35);add(c['why']+.15,breath(.7),.20);add(c['why']+1.0,breath(.5,0),.13)
# bed
for t in np.arange(c['burned']+.1,c['go'],.33):add(t,drop(780),.06,.4)
add(c['burned'],breath(.9),.10);clunk(c['chest'],.5);clunk(c['legs'],.5);bed(c['chest'],c['go'],1200,5200,.035)
# into the vessel
add(c['go'],whoosh(.6,150,1800),.5);add(c['go']+.42,whoosh(1.1,200,2400),.45);beats(c['go']+.4,c['alarm'],1.7,.34);bed(c['wall'],c['alarm'],140,520,.10)
for i in range(6):add(c['tiles']+.05+i*.12,snap(),.34,-.5+.2*i);add(c['tiles']+.06+i*.12,thud(),.12)
# alarm, tiles slide apart
for i in range(3):add(c['alarm']+.05+i*.24,beep(620,.10),.13)
for i in range(18):add(c['sends']+.0+i*.085,drop(1150+70*(i%5)),.09,rng.uniform(-.8,.2))
beats(c['alarm'],c['swell'],2.0,.30);bed(c['sends'],c['swell'],140,520,.10)
for i in range(6):add(c['pull']-.02+i*.115,squish(.14,190),.62,rng.uniform(-.5,.5));add(c['pull']-.02+i*.115,thud(),.32)
add(c['pull']-.1,creak(.8,30),.55)
for i in range(30):add(c['now']+i*.09,drop(420+60*(i%7)),.13,rng.uniform(-.8,.8))
bed(c['now'],c['swell'],500,2000,.07)
# swelling, empty
add(c['swell']+.05,creak(.7,48),.55);add(c['swell']+.05,squish(.7,160),.5);beats(c['run'],c['pour'],2.4,.42);add(c['run']+.1,whoosh(1.0,120,1700,0),.38);add(c['run']+.2,creak(.8,28),.35)
# sieve
water(c['pour']+.02,c['faster'],.40);bed(c['pour'],c['faster'],3500,9000,.05)
# wheel
ratchet(c['faster']+.25,c['care']-.25);water(c['faster']+.8,c['care']+.1,.24);clunk(c['care']+.02,.8);ratchet(c['care']+.06,c['care']+.4,.4,5)
# futures
beats(c['little'],c['much'],2.5,.40);add(c['organs']-.3,whoosh(1.0,120,1600,0),.40)
for i in range(4):add(c['organs']-.4+i*.17,zap()*np.exp(-T(.5)*20),.07)
water(c['much'],c['lungs']-.25,.22);bed(c['lungs']-.25,c['steer'],200,900,.13)
for i in range(16):add(c['lungs']-.2+i*.07,drop(260+50*(i%6)),.22,rng.uniform(-.6,.6))
# not the pressure
clunk(c['notbp']-.40,.8)
for d in(.06,.22):add(c['notbp']+d,whoosh(.16,900,6000),.45);add(c['notbp']+d+.06,snap(),.75)
for i in range(7):add(c['late']+i*.09,key(),.3,-.4+.12*i)
add(c['late']+.36,whoosh(.32,200,1500,0),.38)
# under the bed
add(c['look'],whoosh(1.1,150,1600),.42);clunk(c['bag']+.02,.4);add(c['bag']+.35,drop(520),.32);add(c['bag']+.72,drop(480),.28)
beats(c['when'],c['adult'],1.9,.5);bed(c['when'],c['adult'],140,520,.10)
for i in range(7):add(c['when']+.35+i*.14,drop(560+40*(i%3)),.26,-.3)
# the line
for i in range(5):add(c['adult']+.1+i*.19,drop(600),.30)
for k in('half','kilo','hour'):clunk(c[k]+.05,.55)
for t in np.arange(c['half']+.55,c['less'],.87):add(t,drop(560),.28)
add(c['less']+.06,squish(.2,300),.3);ratchet(c['up'],c['up']+.42);water(c['up']+.35,c['down']+.1,.20,-.4);ratchet(c['down'],c['down']+.42)
for i in range(8):add(c['up']+.3+i*.15,drop(560),.22,.5)
clunk(c['stare']-.18,.4)
for t in(.35,.82,1.25):add(c['stare']+t,drop(800),.24)
for t in(.32,1.15):add(c['watch']+t,drop(500),.40)
add(E_-.10,drop(700),.10)
done('/home/claude/px/vid/sieve/mix.wav')
