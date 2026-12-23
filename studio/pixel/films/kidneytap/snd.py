import sndlib as L;L.load('kidneytap','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
for k in('by','what','noth','but','bec','let','wat','hold','sore','tab','kq','shut','stay','ws','ank','back','seep','only','b1','wei','cant','hosp','great','ask'):cut(c[k])
def nb(d,l,h):t=T(d);return bp(rng.standard_normal(len(t)),l,h)
def env(d,a=6,b=6):q=T(d);return np.minimum(1,np.minimum(q*a,(d-q)*b))
def bubbles(a,b,r=7,g=.05,f=260):
    t=a
    while t<b:add(t,drop(f+280*rng.random()),g,rng.uniform(-.6,.6));t+=rng.uniform(.5,1.5)/r
def water(a,b,g=.14,l=350,h=2600,bu=9):
    d=b-a;q=T(d);add(a,nb(d,l,h)*env(d)*(.65+.35*np.sin(2*np.pi*2.3*q+np.sin(5*q))),g)
    if bu:bubbles(a,b,bu,.045)
def slosh(t,g=.3,d=.7):add(t,nb(d,200,1700)*np.sin(np.pi*T(d)/d)**2,g);add(t+.15,nb(d,900,4200)*np.sin(np.pi*T(d)/d)**2,g*.35)
def splash(t,g=1.):add(t,rev(thud(),.4,.4),g*.7);add(t,nb(.5,600,6500)*np.exp(-T(.5)*9),g*.55);bubbles(t+.05,t+.55,20,.08*g,420)
def rustle(t,g=.2,d=.4,p=0.):q=T(d);add(t,nb(d,900,5200)*np.sin(np.pi*q/d)*(.5+.5*np.abs(np.sin(2*np.pi*9*q))),g,p)
def beat(t,g=.5):add(t,thud(),g);add(t+.16,thud(),g*.5)
def beats(a,b,g=.5):
    q=np.ceil(a*1.05)/1.05
    while q<b-.1:beat(q,g);q+=1/1.05
def cubes(a,b,r=7,g=.10):
    t=a
    while t<b:add(t,nb(.035,2600,7600)*np.exp(-T(.035)*150),g*rng.uniform(.5,1),rng.uniform(-.5,.5));t+=rng.uniform(.5,1.5)/r
def creak(a,d=.8,g=.3):
    n=int(d*16)
    for i in range(n):add(a+i*d/n,nb(.045,500,2600)*np.exp(-T(.045)*70),g*(.6+.5*(i%2)))
def squeak(t,g=.16):add(t,nb(.30,1500,3400)*env(.3,18,9)*(.5+.5*np.sin(2*np.pi*38*T(.3))),g)
def clunk(t,g=1.):add(t,rev(thud(),.5,.4),g);add(t,nb(.08,900,4200)*np.exp(-T(.08)*50),g*.5)
def box(t):add(t,thud(),.8);add(t,nb(.12,300,2400)*np.exp(-T(.12)*34),.6);add(t+.01,snap(),.5)
# hook
add(0,whoosh(.36,500,6500),.45);splash(.36,1.2);add(.36,snap(),.7);add(.62,snap(),.35)
q=T(1.9);add(.55,hiss(1.9)*np.linspace(1,.4,len(hiss(1.9))),.11);bubbles(.5,2.4,22,.05,500);water(.7,2.6,.16,300,2400,8);add(1.55,nb(1.1,500,5200)*env(1.1,5,4),.20);add(1.6,whoosh(1.0,300,3500),.22)
# room
water(c['by'],c['noth'],.13,200,1500,5);add(c['by']+.05,snap(),.4);rustle(c['lie']+.05,.55,.4);add(c['lie']+.12,thud(),.5);slosh(c['lie']+.15,.5);add(c['lie']+.2,breath(.45,1),.28)
t=c['what'];slosh(t+.1,.35)
while t<c['noth']-.3:add(t,breath(.42,1),.18);add(t+.46,breath(.36,0),.12);t+=.87
# inside
add(c['noth'],thud(),.5);beats(c['noth'],c['weak'],.35);add(c['went']+.05,whoosh(.5,200,4200),.45);add(c['went']+.5,rev(thud(),.6,.6),.8);add(c['went']+.52,shimmer(.3),.05)
beats(c['weak'],c['but'],1.0);add(c['weak'],whoosh(.35),.25)
for i in range(12):add(c['but']+.1+i/12,snap(),.32,-.5+i/12)
water(c['but'],c['bec'],.06,200,1000,3)
water(c['bec'],c['hold'],.13,500,3600,12);cubes(c['bec'],c['hold'],10,.14);beats(c['let'],c['hold'],.22);add(c['wat'],whoosh(.6,300,3200),.25)
water(c['hold'],c['sore'],.08,250,1500,5);beats(c['hold'],c['sore'],.25);creak(c['small']-.02,.4,.2)
for j in range(6):q=c['small']-.05+j*.13;add(q-.35,whoosh(.35,900,6000),.12,-.3+.1*j);add(q,snap(),.40,-.3+.1*j)
add(c['pro']+.05,whoosh(.25,700,5200),.3);add(c['pro']+.2,snap(),.6)
# the sore knee throbs
q=c['sore']
while q<c['tab']-.1:add(q,rev(thud(),.4,.4),.42);add(q,nb(.35,200,900)*np.exp(-T(.35)*10),.25);q+=.785
cubes(c['sore'],c['tab'],5,.07)
add(c['tab'],whoosh(.34,400,6000),.45);clunk(c['tab']+.30,.8)
def rain(a,b,r=26):
    t=a
    while t<b:add(t,nb(.03,1800,6000)*np.exp(-T(.03)*140),.16,rng.uniform(-.7,.7));t+=rng.uniform(.5,1.5)/r
rain(c['tab']+.45,c['kq']-.2)
for j in range(7):add(c['sw']+.12+j*.12,snap(),.42,rng.uniform(-.5,.5));add(c['sw']+.13+j*.12,nb(.16,150,900)*np.exp(-T(.16)*22),.35)
add(c['kq'],whoosh(1.0,150,1400,0),.30);add(c['kq']+.1,breath(.9,0),.10)
# tap shut
for i in range(3):squeak(c['shut']+.16+i*.27,.42)
creak(c['shut']+.15,.85,.28);clunk(c['shut']+1.0,1.3);water(c['shut'],c['shut']+.9,.14,400,3000,8)
cubes(c['shut']+.5,c['ws'],20,.20);creak(c['stay']+.05,1.0,.12);beats(c['stay'],c['ws'],.3)
water(c['ws'],c['ank'],.20,200,1700,10);add(c['ws'],whoosh(1.0,150,1800),.35)
add(c['ank']+.05,nb(.7,120,700)*env(.7,3,4)*(.7+.3*np.sin(2*np.pi*12*T(.7))),.55);bubbles(c['ank'],c['back'],8,.05)
beats(c['back'],c['seep'],.85);d_=c['seep']-c['back'];add(c['back']+.1,nb(d_-.1,90,520)*(T(d_-.1)/d_)*env(d_-.1,6,8),.55);add(c['back']+.1,whoosh(d_-.2,150,1500),.35)
water(c['seep'],c['only'],.14,300,2400,20);add(c['seep']+.1,breath(.7,1),.12);add(c['seep']+.9,breath(.5,0),.10)
q=c['seep']+.1
while q<c['only']:add(q,nb(.05,500,2600)*np.exp(-T(.05)*60),.2,rng.uniform(-.5,.5));q+=.06+.06*rng.random()
# only a painkiller
add(c['only']+.05,snap(),.8);water(c['only'],c['b1'],.10,200,1400,4)
def slash(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+.06+d,snap(),.8)
slash(c['only']+.77)
for k in('b1','b2','b3','b4'):add(c[k]-.04,whoosh(.18,500,5000),.3);box(c[k]+.12);slosh(c[k]+.14,.22,.4)
for j in range(4):add(c['each']+j*.11,whoosh(.14,900,6000),.32);add(c['each']+.06+j*.11,snap(),.65)
for n in range(4):t=c['swap']+.05+n*.3;add(t,nb(.24,400,3200)*env(.24,14,12),.35,(-1)**n*.4);box(t+.24)
add(c['para'],whoosh(.35,300,5000),.45);add(c['para']+.25,rev(thud(),.4,.4),.7);add(c['para']+.75,snap(),.7);add(c['para']+.9,snap(),.8)
# scale
add(c['wei']+.05,rev(thud(),.4,.4),.9);squeak(c['wei']+.08,.2);add(c['wei']+.30,thud(),.45)
for i in range(16):add(c['wei']+.12+i*.022,snap(),.18)
t=c['sca']
while t<c['cant']-.05:add(t,nb(.02,2500,8000)*np.exp(-T(.02)*220),.42);t+=.105
water(c['sca'],c['cant'],.06,200,1000,4)
# hospital
water(c['cant'],c['ask'],.13,200,1600,6);add(c['cant']+.05,breath(.4,1),.30);add(c['cant']+.5,breath(.3,0),.2);add(c['cant']+.85,breath(.35,1),.30)
rustle(c['hosp'],.5,.4);add(c['hosp']+.02,thud(),.7);slosh(c['hosp']+.1,.45)
for i in range(3):add(c['hosp']+i*2*np.pi/15,nb(.26,500,1600)*np.sin(np.pi*T(.26)/.26)**2,.40,.5)
for i in range(3):add(c['great']+.1+i*.60,whoosh(.5,300,1800),.18);slosh(c['great']+.2+i*.6,.14,.4)
add(c['ask'],whoosh(.5,300,4200),.35);bubbles(c['ask'],D-.1,3,.03);add(D-.25,whoosh(.25,900,5000),.2)
done('/home/claude/px/vid/kidneytap/mix.wav',((c['noth'],c['sore']),(c['kq'],c['only']),(c['ask'],D)))
