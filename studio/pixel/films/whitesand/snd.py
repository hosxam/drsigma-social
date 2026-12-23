import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('whitesand','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
def cloth(d):t=T(d);n=rng.standard_normal(len(t));return bp(n,900,5200)*(.55+.45*np.sin(2*np.pi*23*t+3*np.sin(2*np.pi*5*t)))*np.sin(np.pi*t/d)**.7
def grain():t=T(.045);return bp(rng.standard_normal(len(t)),rng.uniform(3600,6000),rng.uniform(8000,13000))*np.exp(-t*rng.uniform(110,220))
def glint(a,b,n,g=.12):
    for i in range(n):add(a+(b-a)*rng.random(),grain(),g*rng.uniform(.3,1.2),rng.uniform(-.9,.9))
def bed(a,b,l,h,g):n=int((b-a)*sr);q=np.arange(n)/sr;m=1+.35*np.sin(2*np.pi*.37*q+1);add(a,bp(rng.standard_normal(n),l,h)*m*np.minimum(1,np.minimum(q*5,(n/sr-q)*5)),g)
def surf(a,b,g):n=int((b-a)*sr);q=np.arange(n)/sr;m=.35+.65*np.sin(np.pi*q/2.6)**2;add(a,bp(rng.standard_normal(n),350,2600)*m*np.minimum(1,np.minimum(q*4,(n/sr-q)*4)),g)
def squelch(f=260,d=.14):t=T(d);return (np.sin(2*np.pi*(f*t+900*t*t))*.6+bp(rng.standard_normal(len(t)),250,1500)*.7)*np.exp(-t*26*.14/d)*np.minimum(1,t*300)
def cough(g=1.,f=520):
    t=T(.24);n=rng.standard_normal(len(t));e=np.minimum(1,t*200)*np.exp(-t*15);return g*(bp(n,700,1700)+.8*bp(n,2000,4600)+.35*np.sin(2*np.pi*(f*t-500*t*t))*(1+.5*np.sin(2*np.pi*37*t)))*e
def creak(d=.3,f=90):t=T(d);return bp(np.sign(np.sin(2*np.pi*(f+70*t/d)*t)),500,2600)*np.sin(np.pi*t/d)**.8
def clunk():t=T(.22);return np.sin(2*np.pi*(95*t-90*t*t))*np.exp(-t*20)+.5*bp(rng.standard_normal(len(t)),400,2600)*np.exp(-t*60)
def tick():t=T(.03);return bp(rng.standard_normal(len(t)),2200,5200)*np.exp(-t*260)
def pour(d):t=T(d);n=rng.standard_normal(len(t));return bp(n*(rng.random(len(t))<.05),2600,11000)*3*np.sin(np.pi*np.minimum(1,t/d))**.6+bp(n,3000,9000)*.25*np.sin(np.pi*t/d)
def click(a,p=.3):add(a,tick(),1.,p);add(a+.012,snap(),.9,p)
def coughs(a,g=.7,p=0,f=520):add(a,rev(cough(1,f),.5,.35),g,p);add(a+.17,rev(cough(.7,f-50),.5,.35),g*.8,p)
def drops(a):
    for i in range(3):add(a+i*.17,drop(rng.uniform(380,620)),.14,.2)
for k in('runny','red','wait','why','shut','shine','like','cold','skin','this','here','coughs','hang','ten','so','mask','room','call','notall','missed','nextc','runny2','red2','open'):cut(c[k])
cut(c['inside']+.30);cut(c['hair']+.30);cut(c['float'])
# hook
add(0,squelch(170,.24),.5);add(.0,breath(.5),.25);click(.27);add(.28,whoosh(.35,900,8000,0),.4);glint(.3,.7,26,.3)
add(c['runny']+.1,bp(breath(.32),900,5000),.6);drops(c['runny']+.3);add(c['red']+.05,whoosh(.3,400,5000),.3);add(c['red']+.3,thud(),.35)
a=c['wait'];surf(a,c['why'],.05);coughs(a+.28,.45,.6,600);coughs(a+.62,.65,-.3);coughs(a+.95,.42,-.7,640);coughs(a+1.35,.3,.4,430)
a=c['why'];add(a+.05,cloth(.5),.4,.3);click(a+.45,.1);add(a+.5,breath(.7),.14)
s=c['shut'];add(s+.10,creak(.36,70),.24,.4);add(s+.14,whoosh(.4,150,1600),.5,.4);add(s+.52,rev(clunk(),.6,.5),1.3,.3);add(s+.53,snap(),.9,.3);add(s+.62,creak(.12,150),.08,.3)
a=c['shine'];click(a+.22);add(a+.24,whoosh(.4,800,8000,0),.35);add(a+.5,squelch(150,.3),.4);b=c['inside']+.30;add(b-.45,whoosh(.6,200,3500),.5);bed(b,c['like'],150,700,.09)
for d in(.2,.9,1.7,2.6):add(b+d,squelch(rng.uniform(150,240),.25),.25,rng.uniform(-.5,.5))
add(c['next']+.1,whoosh(.4,300,3000),.25);add(c['lining']+.05,thud(),.35);glint(c['grains'],c['grains']+.95,64,.42);glint(c['grains']+.9,c['like'],14,.25)
a=c['like'];add(a-.12,pour(1.05),.55);bed(a,c['cold'],150,700,.06)
for i in range(30):add(a+.15+rng.uniform(0,.62),tick(),.34*rng.uniform(.4,1.2),rng.uniform(-.8,.8))
glint(a+.7,c['cold'],14,.25)
def crossed(t0):
    for d in(0,.16):add(t0+d,whoosh(.16,900,6000),.45);add(t0+.08+d,snap(),.85)
add(c['cold']+.02,thud(),.5);add(c['cold']+.02,snap(),.4);bed(c['cold'],c['skin'],150,700,.07);crossed(c['dont']-.04)
# rash
surf(c['skin'],c['rash'],.035)
for x in(c['but']+.12,c['two']-.05):add(x,cloth(.22),.6,.5);add(x+.2,snap(),.6,.5)
bed(c['rash'],c['this'],120,460,.08)
for i in range(12):add(c['rash']+.1+i*.095,squelch(140+8*i,.1),.16,rng.uniform(-.5,.5))
for i in range(6):add(c['hair']+.32+i*.17,thud(),.34,.1)
a=c['this'];add(a,whoosh(.35,150,2200),.6);add(a+.2,rev(clunk(),.7,.5),1.1);bed(a,c['here'],80,380,.10)
a=c['here'];add(a+.05,rev(clunk(),.5,.4),.5,.3);add(a+.12,rev(whoosh(.9,900,8000,0),.9,.6),.35);glint(a+.15,c['coughs'],60,.18);bed(a+.1,c['float'],1800,6000,.020)
s=c['coughs']+.12;coughs(s+.02,.95);add(s+.1,whoosh(.6,700,8000,0),.4);glint(s+.1,c['hang']+.3,60,.22);glint(c['hang'],c['float'],40,.18)
a=c['float'];bed(a,c['ten'],1500,5200,.03);glint(a,c['ten'],44,.17)
for i in range(5):add(a+.05+i*.19,thud(),.24,-.2+.2*i)
x=a+.35
while x<c['gone']-.08:add(x,tick(),.5,.25*(-1)**int(x*15));x+=.075
add(c['gone']-.05,clunk(),.8)
for i in range(3):add(a+i*.8,whoosh(.8,250,1500),.12,-.5+.5*i)
for i in range(10):add(c['ten']+.02+i*.03,snap(),.28,-.6+.13*i)
w=c['nine']+.05
for i in range(9):add(w+i*.085,clunk(),.40,-.6+.15*i);add(w+i*.085,tick(),.6,-.6+.15*i)
glint(c['ten'],c['so'],26,.14)
# act
a=c['so'];add(a+.1,bp(breath(.8),200,900),.5);add(a+1.5,bp(breath(.7),200,900),.4)
for t0 in(a+.42,c['orlab']):add(t0,snap(),.7);crossed(t0+.36)
l=c['mask']+.32;add(c['mask'],whoosh(.34,300,4000),.5);add(l,cloth(.2),.65);add(l,thud(),.6);add(l+.05,snap(),.6)
a=c['room'];bed(a,c['call'],250,1500,.08);bed(a,c['call'],80,240,.05);add(a+.08,whoosh(.36,300,2600),.5,.4);add(a+.42,rev(clunk(),.6,.5),1.2);add(a+.43,snap(),.8);add(a+.5,hiss(.45),.10)
a=c['call']
for i in range(3):add(a+.0+i*.045,bp(np.sign(rng.standard_normal(1200)),1800,4200)*np.hanning(1200),.30)
add(a+.12,creak(.12,160),.12);add(a+.16,cloth(.25),.4);add(a+.2,clunk(),.5)
for i in range(5):add(a+.55+i*.12,tick(),.6,.3)
# not every child
a=c['notall']
for i in range(10):add(a-.02+i*.03,snap(),.26,-.6+.13*i)
glint(a+.1,a+.7,50,.26);add(a+.62,thud(),.5);add(c['nog']+.02,thud(),.5);add(c['nog']+.02,snap(),.4);crossed(c['nog']+.83);bed(a,c['missed'],150,700,.05)
a=c['missed'];add(a-.02,cloth(.24),.7);add(a+.16,thud(),.5)
for j in(0,.16):add(a+.28+j,whoosh(.12,900,6000),.35);add(a+.36+j,snap(),.9)
# next
a=c['nextc'];add(a,cloth(.35),.5);add(a+.22,creak(.2,100),.12);surf(a,c['open'],.035);add(c['runny2']+.1,bp(breath(.32),900,5000),.6);drops(c['runny2']+.3);add(c['red2']+.05,whoosh(.3,400,5000),.3);add(c['red2']+.3,thud(),.35)
add(c['open']+.05,squelch(170,.3),.45);add(c['open']+.05,breath(.8),.3);add(D-.85,cloth(.5),.35,.4)
done('/home/claude/px/vid/whitesand/mix.wav',((c['inside']+.3,c['skin']),))
