import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/windowseat']
import sndlib as L;L.load('windowseat','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=F.c;U=rng.uniform
for k in('want','never','falls','only','step','but','slows','pocket','two','muscle','score','scan','fewer','blood','there','thin','br','nxt','walk'):cut(c[k])
cut(F.LOOP)
nz=lambda d:rng.standard_normal(int(d*sr))
def fit(a,b):n=min(len(a),len(b));return a[:n]*b[:n]
def noise_(d,l,h,a=30):t=T(d);return bp(nz(d),l,h)*np.exp(-t*a)
def cloth(d=.4,h=2600):t=T(d);return fit(bp(nz(d),350,h),np.sin(np.pi*t/d)*(.6+.4*np.sin(2*np.pi*13*t)))
def tock():t=T(.10);return noise_(.10,500,1900,60)+.5*np.sin(2*np.pi*240*t)*np.exp(-t*55)
def squish(d=.3):t=T(d);return bp(nz(d),120,900)*np.sin(np.pi*t/d)**1.4*(.7+.3*np.sin(2*np.pi*31*t))
def bub():t=T(.06);f=U(300,700);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*60)
def hum(a,b,g):       # cabin air: two filtered noises, soft edges, wavering a little
    d=b-a;t=T(d);e=np.minimum(1,np.minimum(t,d-t)*7);x=fit(bp(nz(d),70,260)*1.3+.35*bp(nz(d),700,2600),e*(.93+.07*np.sin(2*np.pi*.7*t)));add(a,x,g);add(a+.0,fit(bp(nz(d),90,300),e),g*.5,.5)
def snore(d=.7):t=T(d);return bp(nz(d),180,900)*np.sin(np.pi*t/d)**1.5*(.45+.55*(np.sin(2*np.pi*27*t)>.1))
def wet(a,b,g):d=b-a;t=T(d);add(a,fit(bp(nz(d),120,620),np.minimum(1,np.minimum(t,d-t)*5)*(.8+.2*np.sin(2*np.pi*1.3*t))),g)
hum(0,c['falls'],.16);hum(c['but'],c['slows'],.15);hum(c['nxt'],D-.02,.16)
# hook: knee shifts, clock runs, he snores
add(.08,cloth(.34,3000),.85);add(.10,rev(thud(),.4,.4),.9);add(.10,noise_(.3,120,600,12),.7);add(.42,tock(),.5,-.1)
for i in range(22):add(.18+i*.066,key(),.55,.3)
add(1.66,tock(),.8,.3);add(.9,snore(.8),.22,.25);add(c['want']+.9,snore(.8),.30,.35)
a=c['want'];add(a+.22,cloth(.4,2600),.42,-.2);add(a+.62,cloth(.35,2600),.38);add(a+1.18,cloth(.4,2000),.36,-.2)
add(c['never']+.1,tock(),.5,.3);add(c['never']+.5,tock(),.45,.3)
a=c['what'];add(a+.06,whoosh(.6,150,1600),.42);add(a+.55,thud(),.7);add(a+.72,thud(),.4);add(a+1.4,thud(),.7);add(a+1.57,thud(),.4)
# down the vein
a=c['falls'];wet(a,c['step'],.12);add(a+.08,whoosh(1.2,300,2600,0),.42)
for i in range(13):add(a+.15+i*.12+U(0,.04),bub(),.22,U(-.4,.4))
a=c['coming']
for i in range(3):add(a+.1+i*.52,squish(.30),.42);add(a+.42+i*.52,whoosh(.25,200,1500,0),.16)
t=c['falls']+.1
while t<c['pump']:add(t,thud(),.32);add(t+.16,thud(),.18);t+=.87
add(c['pump']+.05,whoosh(.4,200,2200),.36);add(c['pump']+.38,tock(),.6)
for q in(.24,.74):add(c['only']+q,squish(.34),.85);add(c['only']+q+.05,noise_(.2,60,240,16),.8)
# step and valves
a=c['sq'];wet(c['step'],c['but'],.12);add(a-.02,rev(thud(),.4,.4),.9);add(a+.02,squish(.42),1.2);add(a+.08,whoosh(.5,250,2600),.6);add(a+.60,squish(.2),.4);add(a+.76,snap(),.9);add(a+.77,tock(),.7)
for q in(.0,.42,.9):add(c['stop']+.2+q,noise_(.12,150,700,26),.5,U(-.3,.3))
add(c['but']+.1,cloth(.3,1400),.16)
# slow, still
wet(c['slows'],c['two'],.09);add(c['slows']+.05,whoosh(1.0,120,1400,0),.40)
add(c['pocket']+.35,whoosh(.45,300,2200),.28)
for i in range(7):add(c['oxy']+.05+i*.17,bub(),.24*(1-i*.09),-.2)
a=c['sets']
for i in range(26):add(a+.02+i*.055,noise_(.03,1800,6000,130),.32,U(-.5,.1))
add(a+.45,squish(1.2),.55);add(c['jelly']+.1,squish(.45),.6);add(c['jelly']+.25,rev(thud(),.5,.5),.5)
# home
a=c['one'];add(c['two']+.1,cloth(.4,1500),.2);add(a-.05,squish(.7),.42);add(a+.1,cloth(.6,1900),.32)
for q in(0,.30):add(c['aches']+.05+q,thud(),.6-.2*(q>0))
for i in range(9):add(c['muscle']+.25+i*.37,cloth(.26,2400),.36*(1 if i%2 else .8),.1)
add(c['muscle']+.06,snap(),.6)
for q in(0,.16):add(c['didnt']+.12+q,whoosh(.16,900,6000),.5);add(c['didnt']+.18+q,snap(),.9)
for q in(0,.16):add(c['rub']+.22+q,whoosh(.16,900,6000),.5);add(c['rub']+.28+q,snap(),.9)
# score, scan, tube
a=c['score'];add(a-.02,whoosh(.25,400,3000),.4);add(a+.16,noise_(.12,300,1800,34),.8)
for i in range(11):add(a+.2+i*.143,key(),.5)
add(c['twop'],tock(),.9);add(c['twop']+.02,snap(),.7)
a=c['scan'];add(a+.04,whoosh(.24,300,2600,0),.4,.4);add(a+.2,squish(.25),.5,.2);add(a+.16,noise_(.3,800,3000,12),.18)
add(c['fewer']+.03,tock(),.85);add(c['fewer']+.05,snap(),.6)
a=c['blood'];add(a+.05,noise_(.08,2200,6000,60),.4)
for i in range(12):add(a+.1+i*.085,bub(),.30,U(-.2,.2))
a=c['neg'];add(a+.05,whoosh(.2,500,4000),.36);add(a+.2,noise_(.10,400,2400,40),.75)
# thinner
wet(c['there'],c['br'],.11);add(c['there']+.05,rev(thud(),.6,.5),.6)
for i in range(22):add(c['thin']+.22+i*.05+U(0,.03),bub(),.26,U(-.4,.4))
add(c['grow']+.05,tock(),.5)
# emergency
a=c['br']
for i in range(3):add(a+.05+i*.72,breath(.34),.42);add(a+.42+i*.72,breath(.30,0),.36)
for i in range(3):add(a+.1+i*.5,thud(),.55);add(a+.25+i*.5,thud(),.3)
add(c['emer'],rev(thud(),.6,.6),1.);add(c['emer']+.01,snap(),.8)
# wake, walk
a=c['nxt'];add(a+.05,cloth(.3,2600),.4)
for q in(.27,.40,.52):add(a+q,noise_(.09,180,1100,42),1.0,.2)
add(a+.66,breath(.35),.3,.3);add(a+.72,cloth(.35,2200),.4,.3)
t=c['walk']+.12;s=-.2
while t<F.LOOP-.05:add(t,noise_(.13,90,620,30),1.1,s);add(t+.02,squish(.2),.3);t+=.5;s=-s
done('/home/claude/px/vid/windowseat/mix.wav',())
