import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('heatstroke','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
for k in('why','fever','fine','been','nothing','wait','brain','musc','liver','kid','cool','cold','notub','stop','dry','forty','last','forget'):cut(c[k])
U=rng.uniform
def noise_(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def clink():t=T(.09);return (bp(rng.standard_normal(len(t)),3200,9000)*.8+np.sin(2*np.pi*U(3100,4600)*t)*.35)*np.exp(-t*75)
def pill():t=T(.07);return bp(rng.standard_normal(len(t)),1400,4200)*np.exp(-t*95)+.5*np.sin(2*np.pi*(620-2400*t)*t)*np.exp(-t*70)
def tock():t=T(.10);return bp(rng.standard_normal(len(t)),500,1900)*np.exp(-t*60)+.5*np.sin(2*np.pi*240*t)*np.exp(-t*55)
def splash(d=1.1):t=T(d);n=rng.standard_normal(len(t));return bp(n,300,1800)*np.exp(-t*4)*np.minimum(1,t*60)+.7*bp(n,1800,7500)*np.exp(-t*6)*np.minimum(1,t*25)
def wind(d,l=180,h=900):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t,d-t)*4)*(.75+.25*np.sin(2*np.pi*.9*t))
def crackle(a,b,rate=26,g=.10):
    for i in range(int((b-a)*rate)):add(U(a,b),noise_(.03,1500,8000,160),g*U(.3,1),U(-.6,.6))
def cicada(d):t=T(d);return bp(rng.standard_normal(len(t)),4200,7200)*(.5+.5*np.sign(np.sin(2*np.pi*38*t)))*np.minimum(1,np.minimum(t,d-t)*5)
# building site air: hot wind, dry insects, a far hammer
for a,b in((0,c['fever']),(c['been'],c['nothing']),(c['wait'],c['brain']),(c['last'],c['forget'])):
    add(a,wind(b-a),.10);add(a,cicada(b-a),.016,.4)
    for t in np.arange(a+.5,b-.2,.83):add(t,rev(noise_(.05,900,2600,90),.5,.6),.05,.6)
# the fall
add(.02,whoosh(.55,250,2200),.30);add(.42,noise_(.18,400,2500,20),.30,-.2)
add(.86,thud(),.85);add(.90,noise_(.30,200,1500,12),.45);add(1.02,thud(),.30,.2);add(.95,noise_(.6,1200,6000,7),.10)
for i in range(11):add(.14+i*.052,key(),.22,.5)                                  # mercury racing up
for a,b in((1.3,c['fever']),):
    for t in np.arange(a,b,.95):add(t,breath(.46),.10,-.1);add(t+.46,breath(.42),.07,-.1)
for t0 in(c['why']+.22,c['why']+1.12):add(t0,whoosh(.3,700,5000),.14);add(t0+.30,tock(),.75);add(t0+.31,pill(),.40);add(t0+.36,whoosh(.4,900,5000,0),.13,.5)
# fever: the dial
add(c['fever']+.45,snap(),.5);add(c['fever']+.5,servo(.22),.10)
for i in range(9):add(c['up']-.12+i*.068,tock(),.26+.02*i,.1)
add(c['up']-.1,whoosh(.8,200,1800),.22);crackle(c['up'],c['down'],22,.10)
add(c['para'],whoosh(.36,600,4000),.20,-.4);add(c['down']-.1,pill(),.7,-.3)
for i in range(9):add(c['down']-.12+i*.066,tock(),.36-.02*i,.1)
add(c['down'],whoosh(.6,250,1800,0),.20)
add(c['fine']+.1,snap(),.4)
for t in np.arange(c['fine']+.2,c['been']-.1,.4):add(t,key(),.35,.1)
# sun pours in
add(c['been']+.2,wind(c['nothing']-c['been']-.3,500,2600),.16,.3);crackle(c['been']+.5,c['nothing'],34,.13)
for i in range(int((c['nothing']-c['heat'])*7)):add(c['heat']+i/7,whoosh(.16,900,5200),.09,U(-.2,.6))
for i in range(7):add(c['been']+.6+i*.55,drop(900+U(-80,80)),.035,-.3)
# tablet pushes a dial that will not move
for i in range(4):
    t=c['nothing']+.35+.52*i;add(t-.02,pill(),.65,-.3);add(t,tock(),.55,-.2);add(t+.05,noise_(.12,300,1200,30),.20)
x=c['forit']+.05
add(c['wait']+.02,snap(),.6)
for d in(0,.16):add(x+d,whoosh(.16,900,6000),.45);add(x+d+.06,snap(),.8)
for t in np.arange(c['wait']+.2,c['brain']-.1,.5):add(t,key(),.5,.3);add(t+.02,tock(),.12,.3)
# organs fail
E_=[c['brain'],c['musc'],c['liver'],c['kid'],c['cool']]
for i in range(4):
    a,b=E_[i],E_[i+1];add(a+.1,wind(b-a-.15,150,800),.20);crackle(a+.1,b-.1,60,.20);add(a+.55,rev(thud(),.8,.7),.50);add(a+.57,noise_(.2,300,1600,22),.25)
for t in np.arange(c['musc']+.35,c['liver']-.2,.21):add(t,noise_(.06,700,3800,70),.30,U(-.6,.6));add(t+.03,noise_(.09,200,900,40),.22)
# cool him here
add(c['cool'],rev(whoosh(.7,160,1500),.6,.4),.28,.4);add(c['cool']+.45,noise_(.3,300,1200,14),.22,.5);add(c['cool']+.5,wind(c['clothes']-c['cool']-.5,90,260),.10,.5)
for i in range(5):add(c['right']+.15+i*.13,clink(),.20,.5)
add(c['clothes']+.08,noise_(.32,900,6500,9),.60,-.2);add(c['clothes']+.12,whoosh(.5,400,4200),.32);add(c['clothes']+.35,tock(),.25,.6)
# tub
s=c['cold']+.12;add(s,whoosh(.32,300,2500),.22);add(s+.26,rev(splash(1.3),.7,.4),1.0);add(s+.30,thud(),.45)
for i in range(11):t=s+.36+.05*i+.28;add(t,clink(),.30,U(-.6,.6));add(t+.01,drop(420+U(-60,120)),.20,U(-.6,.6))
add(s+1.0,breath(.5),.22)
def lap(a,b):
    for t in np.arange(a,b,.42):add(t,noise_(.34,250,1100,9)*np.minimum(1,T(.34)*14),.15,U(-.5,.5));add(t+.2,drop(560+U(-90,160)),.06,U(-.6,.6))
    for t in np.arange(a+.2,b,.75):add(t,clink(),.09,U(-.6,.6))
lap(s+1.3,c['notub'])
# spray and fan
add(c['spray']-.1,hiss(c['stop']-c['spray']+.1),.20,-.4)
for t in np.arange(c['spray'],c['stop'],.09):add(t,drop(1000+U(-200,300)),.03,U(-.4,.4))
d=c['stop']-c['fan'];t_=T(d);add(c['fan'],bp(rng.standard_normal(len(t_)),160,1500)*(.6+.4*np.sin(2*np.pi*14*t_))*np.minimum(1,np.minimum(t_*3,(d-t_)*6)),.34,.5);add(c['fan']-.12,servo(.25),.10,.5)
# stop at 39
lap(c['stop'],c['dry'])
for i in range(10):add(c['stop']+.08+i*.075,key(),.40-.02*i,.3)
add(c['stop']+.83,snap(),.9);add(c['stop']+.84,tock(),.8);add(c['stop']+.86,thud(),.45)
# sweat
add(c['dry']+.02,snap(),.5)
for d in(0,.16):add(c['dry']+.80+d,whoosh(.16,900,6000),.45);add(c['dry']+.86+d,snap(),.8)
for i in range(int((c['forty']-c['dry'])*4)):add(c['dry']+.2+i/4,drop(760+U(-160,260)),.09,U(-.5,.5))
for t in np.arange(c['dry']+.3,c['forty']-.3,1.0):add(t,breath(.48),.10);add(t+.48,breath(.44),.07)
# rule
add(c['forty'],snap(),.8);add(c['forty']+.02,thud(),.35);add(c['conf2'],snap(),.8);add(c['conf2']+.02,thud(),.35);add(c['thats']+.02,snap(),1.);add(c['thats']+.03,rev(thud(),.7,.6),.85)
for i in range(8):add(c['forty']+.12+i*.06,key(),.25)
for t in np.arange(c['last']+.1,c['forget']-.2,.8):add(t,breath(.4),.10);add(t+.4,breath(.36),.07)
# ice
h=c['ice']+.30;add(c['forget']+.1,pill(),.35);add(h-.26,whoosh(.27,300,3500),.40);add(h,rev(thud(),.6,.5),1.0);add(h,noise_(.35,1800,9000,13),.75);add(h+.02,noise_(.2,400,1800,18),.6);add(h+.05,whoosh(.5,700,5000,0),.24,-.6)
for i in range(22):add(h+.04+U(0,.6),clink(),.32*U(.4,1),U(-.8,.8))
for i in range(4):add(h+.30+.05*i,clink(),.45,U(-.6,.6));add(h+.30+.05*i,tock(),.25)
done('/home/claude/px/vid/heatstroke/mix.wav',((c['cold']+.4,c['notub']),(c['stop'],c['dry'])))
