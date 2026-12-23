import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('brokentoys','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
def cloth(d):t=T(d);n=rng.standard_normal(len(t));return bp(n,900,5200)*(.55+.45*np.sin(2*np.pi*23*t+3*np.sin(2*np.pi*5*t)))*np.sin(np.pi*t/d)**.7
def bed(a,b,l,h,g):n=int((b-a)*sr);q=np.arange(n)/sr;m=1+.35*np.sin(2*np.pi*.37*q+1);add(a,bp(rng.standard_normal(n),l,h)*m*np.minimum(1,np.minimum(q*5,(n/sr-q)*5)),g)
def squelch(f=260,d=.14):t=T(d);return (np.sin(2*np.pi*(f*t+900*t*t))*.6+bp(rng.standard_normal(len(t)),250,1500)*.7)*np.exp(-t*26*.14/d)*np.minimum(1,t*300)
def clunk():t=T(.22);return np.sin(2*np.pi*(95*t-90*t*t))*np.exp(-t*20)+.5*bp(rng.standard_normal(len(t)),400,2600)*np.exp(-t*60)
def tick():t=T(.03);return bp(rng.standard_normal(len(t)),2200,5200)*np.exp(-t*260)
def clatter():t=T(.09);n=rng.standard_normal(len(t));return (bp(n,1400,3400)+.6*bp(n,3400,7000))*np.exp(-t*70)+.5*np.sin(2*np.pi*620*t)*np.exp(-t*90)
def tin():t=T(.16);n=rng.standard_normal(len(t));return (bp(n,2300,2900)+bp(n,3900,4700)*.7+.5*bp(n,900,1300))*np.exp(-t*42)
def ratchet(a,n,dt,g,p=0):
    for i in range(n):add(a+i*dt,tick(),g*rng.uniform(.6,1.1),p)
def drips(a,b):
    x=a
    while x<b:add(x,rev(drop(rng.uniform(420,560)),.5,.4),.16,.1);x+=1/1.3
def factory(a,b,g=1.):
    """belts : rumble, slats passing, the presses"""
    bed(a,b,60,260,.10*g);bed(a,b,500,1400,.025*g);x=a+.05;i=0
    while x<b-.05:
        add(x,tick(),.20*g,(-.5,0,.5)[i%3]);i+=1
        if i%4==0:add(x,clunk(),.20*g,(-.5,.0,.5)[(i//4)%3])
        x+=.107
def crossed(t0):
    for d in(0,.16):add(t0+d,whoosh(.16,900,6000),.45);add(t0+.08+d,snap(),.85)
for k in __import__('film').CUT:cut(c[k])
cut(c['teeth']-.55)
def bath(a,b):bed(a,b,700,3000,.018);drips(a+.2,b-.1)
# hook : the brush
bath(0,c['why']);add(0,whoosh(.2,500,4500),.4)
for d,g in((.19,1.3),(.23,.7),(.35,.8),(.41,.5),(.46,.45)):add(d,rev(clatter(),.4,.35),g,.1);
add(.19,thud(),.8);add(.21,squelch(330,.14),.4);add(.5,squelch(180,.35),.22)
bath(c['why'],c['five']);add(c['why']+.1,breath(.6),.10);add(c['teeth']-.45,squelch(200,.4),.3)
a=c['five'];bed(a,c['fev'],200,900,.02);add(a+.05,cloth(.4),.4)
a=c['pale']+.15
for i in range(30):add(a+.95*i/30,tick(),.26,.4)
add(a,whoosh(1.1,250,1500),.18)
for i in range(6):add(c['bru']+.12+i*.17,squelch(120+9*i,.16),.30,rng.uniform(-.4,.4));add(c['bru']+.12+i*.17,thud(),.22)
a=c['fev'];add(a+.12,cloth(.25),.4,.4);add(a+.4,snap(),.5,.3);add(a+.5,breath(.8),.16);bed(a,c['go'],90,300,.07)
# in
a=c['go'];add(a,whoosh(.55,200,3800),.6);add(a+.05,shimmer(.5),.05);bed(a,c['bones'],1500,3800,.03);add(c['bones']-.25,whoosh(.45,150,2600),.6);add(c['bones'],rev(thud(),.5,.5),.8);bed(c['bones'],c['fac'],120,600,.12)
for i in range(4):add(c['bones']+.12+i*.18,squelch(rng.uniform(150,260),.2),.25,rng.uniform(-.5,.5))
a=c['fac'];factory(a,c['plat']);add(a+.02,rev(clunk(),.7,.6),1.);
for i in range(3):add(c['three']+.05+i*.09,snap(),.45,-.5+.5*i)
for i in range(8):add(c['red']+.1+i*.18,drop(rng.uniform(420,700)),.10,rng.uniform(-.5,.5))
a=c['plat'];bed(a,c['white'],200,1100,.10)
for i in range(10):add(a+.36+i*.07,squelch(230+12*i,.09),.34,rng.uniform(-.3,.3));add(a+.38+i*.07,tick(),.3)
add(a+1.02,thud(),.6)
a=c['white'];bed(a,c['then'],150,700,.09);add(a+.1,whoosh(.35,200,1800),.4);add(a+.76,squelch(130,.34),.9);add(a+.78,thud(),.7)
# the one
a=c['then'];factory(a,c['grow'],.8);w=c['wrong'];add(w,rev(clunk(),.7,.6),1.2);add(w,squelch(110,.3),.6)
for i in range(3):add(w+.15+i*.22,thud(),.3)
a=c['grow'];bed(a,c['copies'],70,300,.09);add(a+.12,snap(),.5,.4);crossed(a+.42);d=c['die']
for i in range(4):add(d+.12+i*.06,bp(breath(.4),1500,6000),.18,(-.6,.6)[i%2])
o=c['only']
for i,q in enumerate((.30,.58,.86)):
    add(o+q-.12,squelch(170,.22),.6);
    for j in range(2**(i+1)):add(o+q+j*.012,squelch(300+20*j,.10),.42/(i+1)**.5,rng.uniform(-.6,.6))
    add(o+q,thud(),.6)
a=c['copies'];b=c['one'];e=c['quiet'];factory(a,b,.8);bed(a,c['few'],90,420,.10)
for i in range(70):x=a+(rng.random()**.75)*(b+1.2-a);add(x,squelch(rng.uniform(170,420),rng.uniform(.06,.12)),rng.uniform(.12,.34),rng.uniform(-.8,.8))
def winddown(a,p):
    x=a;dt=.07
    for i in range(9):add(x,tick(),.4*(1-i/12),p);x+=dt;dt*=1.28
    t=T(.8);add(a,bp(np.sign(np.sin(2*np.pi*(120*t-62*t*t))),120,700)*(1-t/.8),.14,p);add(a+.62,rev(clunk(),.7,.6),1.,p)
winddown(b+.05,-.5);winddown(b+.8,0.)
# results
bed(c['few'],c['sop'],60,220,.08);add(c['few']+.35,clunk(),.4,-.4);add(c['sop'],whoosh(.4,250,1500),.2)
a=c['fewp'];bed(a,c['bleeds'],200,1100,.13)
for i in range(9):add(a+.1+i*.14,squelch(rng.uniform(180,300),.12),.22,rng.uniform(-.3,.3))
bath(c['bleeds'],c['all']);add(c['bleeds']+.05,squelch(190,.4),.35)
a=c['all'];bed(a,c['that'],120,520,.10)
for i in range(12):add(a+.3+i*.19,bp(cloth(.16),1200,4200),.22,-.7+.12*i)
a=c['that'];add(a+.1,breath(.9),.16);bed(a,c['called'],90,300,.07)
a=c['called'];bed(a,c['easy'],60,260,.12);add(c['leuk'],rev(thud(),1.,.9),1.3);add(c['leuk'],rev(clunk(),.9,.8),.8)
for i in range(16):add(a+.05+i*.075,squelch(rng.uniform(140,320),.1),.16,rng.uniform(-.8,.8))
a=c['easy'];add(a,cloth(.2),.6);add(a+.15,thud(),.4);add(c['up'],thud(),.5);add(c['up'],snap(),.5);crossed(c['bruq']+.06);bed(c['bruq'],c['p1'],90,300,.05)
for k,p in(('p1',-.4),('p2',.4),('p3',-.4)):add(c[k],whoosh(.18,500,4000),.45,p);add(c[k]+.12,rev(thud(),.4,.4),.8)
a=c['count'];add(a+.08,snap(),.6);add(a+.1,clunk(),.5)
for i in range(7):add(a+.18+i*.08,drop(rng.uniform(330,520)),.15)
for j in range(3):add(a+.35+j*.1,snap(),.4,(-.5,.5,.5)[j])
a=c['look'];ratchet(a+.12,7,.055,.5);add(a+.45,whoosh(.4,300,3000),.35);add(c['under'],snap(),.6);bed(c['under'],c['sold'],400,1400,.025)
add(c['even'],cloth(.18),.6);add(c['even']+.13,thud(),.4);add(c['norm'],snap(),.8)
# toys
a=c['sold'];x=a+.02;i=0
while x<c['had']-.1:add(x,clunk(),.42,-.4+.2*(i%5));add(x,tin(),.16,.4-.2*(i%5));x+=.2;i+=1
a=c['had'];bed(a,c['toys'],60,260,.10);y=c['toys']+.5
for i in range(34):x=a+.4+rng.random()*(c['full']+.35-a-.4);add(x,tin(),rng.uniform(.2,.5),rng.uniform(-.8,.8));i%3 or add(x,clatter(),.3,rng.uniform(-.8,.8))
ratchet(c['full']+.2,20,.052,.4,.3)
t=T(.5);add(c['full']+.35,bp(rng.standard_normal(len(t)),700,2600)*np.sin(2*np.pi*26*t)*np.exp(-t*7),.5,-.3)
add(y-.55,whoosh(.5,200,1500),.3);add(y-.02,snap(),.8);cut(y+.18);bath(y+.2,D);add(y+.28,whoosh(.45,250,2200),.3)
done('/home/claude/px/vid/brokentoys/mix.wav',((c['bones'],c['fac']),(c['plat'],c['then'])))
