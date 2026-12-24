import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('emptysignal','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;U=rng.uniform;RG=F.RING
for k in('baby','every','milk','pumps','but','so','reach','feed','chase','mass','cold','anti','abx','starts','fever','seen','same','full'):cut(c[k])
cut(RG);cut(c['anti']+.92);cut(F.LOOP)
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def room(d,l=120,h=700):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t,d-t)*5)*(.8+.2*np.sin(2*np.pi*.4*t))
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def tock():return rev(nz(.08,500,2600,70)+.6*nz(.08,140,500,45),.25,.2)
def bub(f=300):t=T(.09);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*34)*np.minimum(1,t*300)
def creak(d=.35):t=T(d);return bp(np.sign(np.sin(2*np.pi*(34*t+30*t*t))),250,1300)*np.sin(np.pi*t/d)**2
def pump(a,b,g=.22,r=1.75):
    """motor: suck and release, no tone"""
    for i,t0 in enumerate(np.arange(a,b-.1,1/r)):add(t0,swish(.30,220,900),g);add(t0+.30,nz(.08,900,3200,60),g*.8);add(t0+.05,servo(.22),g*.10)
def squish(d=.3):t=T(d);return bp(rng.standard_normal(len(t)),120,700)*np.sin(np.pi*t/d)**1.5*(.6+.4*np.sin(2*np.pi*23*t))
def under(a,b,g=.2):add(a,room(b-a,60,300),g)
def drops(a,b,n,g=.13):
    for i in range(n):add(a+(b-a)*(i+U())/n,bub(U(240,620)),g*U(.6,1.2),U(-.5,.5))
def jump(t):add(t,rev(thud(),.5,.4),.95);[add(t+i*.035,snap(),.35) for i in range(4)]
# hook
add(0,room(c['baby'],150,800),.07);add(.18,snap(),1.);add(.20,tock(),1.);add(.21,thud(),.7);pump(.32,c['baby'],.26);drops(.4,1.5,12,.16)
add(.35,whoosh(.85,200,2400,0),.22);add(1.36,whoosh(.2,400,6000),.5);jump(1.54);add(1.56,creak(.4),.25)
add(c['baby'],room(c['every']-c['baby'],150,800),.07);[add(c['baby']+.2+i*.62,breath(.45),.13,-.4) for i in range(2)]
for t in(c['every']+.12,c['out'],c['allof']):add(t,swish(.14,700,3800),.4);add(t+.06,tock(),.6)
# inside
add(c['milk']-.1,whoosh(.5,150,2600),.4);under(c['milk'],c['pumps'],.24);drops(c['milk']+.1,c['pipes'],14,.2);drops(c['pipes'],c['now'],12,.13);add(c['pipes'],swish(1.5,300,1600),.24)
for t in np.arange(c['now']+.3,c['nar']+.3,.42):add(t,squish(.36),.55,U(-.4,.4))
add(c['nar'],creak(.5),.35);add(c['nar']+.3,squish(.5),.7);drops(c['nar'],c['pumps'],4,.1)
pump(c['pumps'],c['but'],.30,2.2);drops(c['pumps'],c['but'],14,.15);add(c['but']-.35,tock(),.6)
# order book
add(c['but']+.05,swish(.3,900,5200),.4);add(c['empty']-.25,whoosh(.25,300,2600),.35);add(c['empty']+.02,rev(thud(),.5,.45),1.1);add(c['empty']+.02,tock(),1.);add(c['empty']+.16,swish(.25,500,2600),.25)
for i in range(6):add(c['wants']+.02+i*.07,nz(.05,2200,6500,70),.35,.3)
for i in range(8):add(c['wants']+.2+i*.04,bub(300+i*30),.22,.3)
# the circle
under(c['so'],c['reach'],.26);drops(c['so'],c['swell'],34,.18);add(c['so'],whoosh(.7,150,1800),.3)
for t in np.arange(c['behind'],c['swell'],.4):add(t,squish(.34),.5)
jump(c['swell']+.03);add(c['swell']+.05,squish(.5),.9);add(c['swell']+.1,creak(.5),.3)
add(c['reach'],room(.9,150,800),.08);add(c['reach']+.1,swish(.45,300,1700),.35);add(c['reach']+.58,tock(),.4)
n=int((c['brk']+.16-RG)*2.6*4)+1
for i in range(n):add(RG+i/2.6/4,tock(),.65,(0,.5,0,-.5)[i%4]);add(RG+i/2.6/4,swish(.1,600,3000),.25,(0,.5,0,-.5)[i%4])
b=c['brk']+.16;add(b,snap(),1.2);add(b,rev(nz(.2,900,6000,22),.5,.4),.9);add(b+.01,thud(),.8);[add(b+.1+i*.05+U(0,.03),nz(.04,1200,5200,90),.35*(1-i/18),U(-.6,.6)) for i in range(15)]
add(c['feed'],room(c['chase']-c['feed'],150,800),.07);add(c['feed']+.15,breath(.5),.14,-.4);add(c['feed']+.75,breath(.45),.12,-.4)
pump(c['chase'],c['last'],.16,1.5);[add(c['chase']+.25+i*.4,rev(drop(420),.3,.3),.28) for i in range(3)]
for d in(0,.16):add(c['last']+d,whoosh(.16,900,6000),.42);add(c['last']+d+.06,snap(),.85)
add(c['mass'],whoosh(.3,150,1800),.4);jump(c['mass']+.31);add(c['mass']+.33,squish(.5),.9)
for d in(0,.16):add(c['mass']+.52+d,whoosh(.16,900,6000),.4);add(c['mass']+.58+d,snap(),.8)
add(c['cold']+.02,swish(.22,400,2000),.35);add(c['cold']+.22,rev(nz(.2,120,900,20),.35,.3),1.);add(c['cold']+.24,nz(.6,3500,9500,6),.30);[add(c['cold']+.3+i*.07,nz(.02,4500,10000,200),.4*U(.4,1),U(-.6,.6)) for i in range(11)]
add(c['anti']+.02,swish(.22,700,3000),.3);add(c['anti']+.24,tock(),1.);add(c['anti']+.45,tock(),.5);add(c['anti']+.62,tock(),.25)
a=c['anti']+.92;under(a,c['abx'],.24);add(a,whoosh(1.0,120,1500,0),.4);add(a+.1,squish(.7),.4);drops(a+.3,c['abx'],16,.17)
[add(c['abx']+.08+i*.06,nz(.03,1800,5200,110),.4*(1-i*.12),-.3) for i in range(6)];add(c['abx']+.2,tock(),.8,.4);add(c['abx']+.32,swish(.16,900,5200),.3,.4)
for d in(0,.16):add(c['no']-.06+d,whoosh(.16,900,6000),.42,.3);add(c['no']+d,snap(),.85,.3)
under(c['starts'],c['fever'],.26);[add(t,squish(.4),.5,U(-.3,.3)) for t in np.arange(c['starts']+.1,c['notinf'],.6)]
add(c['notinf'],swish(.2,500,2600),.4);add(c['notinf']+.15,tock(),.6)
for d in(0,.07):add(c['notinf']+.44+d,snap(),.8)
for t in(c['fever']+.12,c['red'],c['lump']):add(t-.05,swish(.14,600,3200),.4);add(t+.03,rev(thud(),.4,.35),.8);add(t+.03,tock(),.7)
add(c['fever']+.3,hiss(.8),.05);add(c['red']+.1,squish(.7),.5);add(c['lump']+.2,squish(.5),.5);add(c['lump']+.3,bub(180),.3)
add(c['seen'],room(c['same']-c['seen'],200,1200),.08);add(c['seen']+.22,swish(.3,300,1700),.32,.3)
under(c['same'],c['full'],.22)
for i in range(5):add(c['same']+.05+.27*i,swish(.16,900,5200),.45,-.3+.15*i);add(c['same']+.17+.27*i,tock(),.5,-.3+.15*i)
# calm
add(c['full'],room(DUR-c['full'] if 0 else F.DUR-c['full'],150,800),.07);add(c['full']+.05,swish(.45,300,1700),.32);add(c['full']+.45,tock(),.3);add(c['em']+.3,swish(.45,300,1500),.25)
add(c['calm']-.25,swish(.3,250,1200),.35);add(c['calm']+.08,rev(nz(.2,120,900,20),.35,.3),.8,-.3);add(c['calm']+.1,nz(.5,3500,9500,7),.2,-.3)
[add(c['calm']+.1+i*.09,snap(),.32*(1-i*.06)) for i in range(8)];add(c['calm']+.32,tock(),.5);add(c['calm']+.3,breath(1.1),.2)
done('/home/claude/px/vid/emptysignal/mix.wav',((c['milk'],c['pumps']),(c['so'],c['reach'])))
