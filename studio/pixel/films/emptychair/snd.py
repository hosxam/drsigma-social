import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('emptychair','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
def cloth(d):t=T(d);n=rng.standard_normal(len(t));return bp(n,900,5200)*(.55+.45*np.sin(2*np.pi*23*t+3*np.sin(2*np.pi*5*t)))*np.sin(np.pi*t/d)**.7
def grain():t=T(.045);return bp(rng.standard_normal(len(t)),rng.uniform(3600,6000),rng.uniform(8000,13000))*np.exp(-t*rng.uniform(110,220))
def glint(a,b,n,g=.12):     # the air itself : tiny dry glassy ticks, no pitch
    for i in range(n):add(a+(b-a)*rng.random(),grain(),g*rng.uniform(.3,1.2),rng.uniform(-.9,.9))
def bed(a,b,l,h,g):n=int((b-a)*sr);q=np.arange(n)/sr;m=1+.35*np.sin(2*np.pi*.37*q+1);add(a,bp(rng.standard_normal(n),l,h)*m*np.minimum(1,np.minimum(q*5,(n/sr-q)*5)),g)
def squelch(f=260,d=.14):t=T(d);return (np.sin(2*np.pi*(f*t+900*t*t))*.6+bp(rng.standard_normal(len(t)),250,1500)*.7)*np.exp(-t*26*.14/d)*np.minimum(1,t*300)
def cough(g=1.,f=520):
    t=T(.24);n=rng.standard_normal(len(t));e=np.minimum(1,t*200)*np.exp(-t*15);return g*(bp(n,700,1700)+.8*bp(n,2000,4600)+.35*np.sin(2*np.pi*(f*t-500*t*t))*(1+.5*np.sin(2*np.pi*37*t)))*e
def creak(d=.3,f=90):t=T(d);return bp(np.sign(np.sin(2*np.pi*(f+70*t/d)*t)),500,2600)*np.sin(np.pi*t/d)**.8
def step():return np.concatenate([thud()*.7])+.0
def clunk():t=T(.22);return np.sin(2*np.pi*(95*t-90*t*t))*np.exp(-t*20)+.5*bp(rng.standard_normal(len(t)),400,2600)*np.exp(-t*60)
def tick():t=T(.03);return bp(rng.standard_normal(len(t)),2200,5200)*np.exp(-t*260)
for k in('back','girl','fever','every','tiny','home','now','breath','without','touch','closed','sus','iso','n95','nobody','chair'):cut(c[k])
def sit(a):add(a-.18,cloth(.3),.30);add(a,thud(),.85);add(a+.01,creak(.26),.16);add(a+.05,snap(),.4,-.3)
# hook
sit(.30);add(.30,rev(whoosh(.8,900,8000,0),.9,.6),.42);add(.32,shimmer(.4),.05);glint(.3,c['back'],110,.17);bed(.3,c['back'],1800,6000,.018)
add(c['touched']+.1,whoosh(.4),.18);add(c['met']+.05,cloth(.35),.18);add(c['so']+.05,whoosh(.9,300,4000),.28);add(c['so']+.35,breath(1.),.12)
# rewind
x=c['back'];d=.14
while x<c['girl']-.15:add(x,tick(),.75,.2*(-1)**int(x*20));x+=d;d=max(.035,d*.84) if x<c['back']+.7 else min(.16,d*1.16)
t_=T(c['girl']-c['back']-.1);add(c['back'],bp(rng.standard_normal(len(t_)),700,4200)*(.5+.5*np.sign(np.sin(2*np.pi*(17+9*t_)*t_)))*np.minimum(1,t_*20),.16);add(c['back']+.02,snap(),.6);add(c['girl']-.2,clunk(),.6)
# girl
add(c['girl']+.1,cloth(.5),.16)
for i in range(4):add(c['girl']+.15+i*.36,creak(.12,120),.05,-.3)
bed(c['fever'],c['cough'],120,420,.05);add(c['fever']+.1,breath(.8),.16);add(c['red']+.02,whoosh(.3,400,5000),.35);add(c['red']+.25,thud(),.45)
def coughs(a,g=.75,p=0):add(a,rev(cough(),.5,.35),g,p);add(a+.17,rev(cough(.7,470),.5,.35),g*.8,p)
coughs(c['cough']+.24,.85);add(c['cough']+.27,whoosh(.5,600,7000,0),.35)
# the drops
for s in(c['every']+.12,c['every']+.74,c['big']+.15,c['big']+.95):coughs(s,.62,-.3);add(s+.02,whoosh(.6,800,8000,0),.22,.2);glint(s+.1,s+1.2,24,.16)
for s in(c['every']+.12,c['every']+.74,c['big']+.15):
    for i in range(11):add(s+.52+rng.uniform(0,.34),drop(rng.uniform(300,700)),.22*rng.uniform(.5,1.2),rng.uniform(0,.8))
# macro
bed(c['tiny'],c['home'],90,380,.10);glint(c['tiny'],c['home'],46,.15)
for x in(.02,.30,.55,.95):add(c['tiny']+x+.1,whoosh(.5,150,1300),.55,rng.uniform(-.5,.5));add(c['tiny']+x+.62,squelch(120,.25),.3)
add(c['float']+.02,rev(whoosh(1.,200,2400,0),.9,.6),.22)
# home
for i in range(6):add(c['home']+i*.2,thud(),.22,.1+.06*i);add(c['home']+.08+i*.2,thud()*.5,.18,.1+.06*i)
add(c['home']+.02,creak(.4,70),.22,.4);add(c['home']+1.40,clunk(),1.,.4);add(c['home']+1.42,snap(),.6,.4);glint(c['stayed'],c['now'],22,.2);bed(c['stayed'],c['now'],1800,6000,.022)
sit(c['now']+.55);glint(c['now'],c['breath'],26,.18)
# breath, down the pipe
add(c['breath']-.08,breath(1.25),.95);add(c['breath'],whoosh(1.2,300,3600),.34);bed(c['breath'],c['all']+.1,400,2200,.07);glint(c['breath'],c['all'],34,.2)
a=c['all']+.10;cut(a);bed(a,c['without'],150,700,.09)
for d in(.10,.24,.30,.42,.48,.55,.58):add(a+d+.18,squelch(190+200*d,.2),.5,rng.uniform(-.6,.6));add(a+d+.18,snap(),.25)
# ten people light up
glint(c['without'],c['nine'],20,.12);w=c['nine']+.08
for i in range(9):add(w+i*.105,clunk(),.42,-.6+.15*i);add(w+i*.105,tick(),.6,-.6+.15*i);add(w+i*.105,shimmer(.18),.03)
for i in range(4):add(w+1.2+i*.137,tick(),.3)
add(c['touch']+.02,snap(),.5);add(c['touch']+.03,thud(),.35)
for d in(0,.16):add(c['touch']+.46+d,whoosh(.16,900,6000),.45);add(c['touch']+.54+d,snap(),.8)
# two hours pass
add(c['closed']+.02,clunk(),.6);x=c['closed']+.15
while x<c['two']+.7:add(x,tick(),.55,.25*(-1)**int(x*15));x+=.075
bed(c['closed'],c['sus'],1500,5200,.03);glint(c['closed'],c['sus'],40,.17);add(c['two']+.72,clunk(),.8);add(c['closed']+.2,whoosh(2.6,150,1600),.18)
# act
bed(c['sus'],c['mask'],120,420,.05);coughs(c['sus']+.87,.75);add(c['move'],snap(),.6)
for i in range(4):add(c['move']+.15+i*.3,tick(),.5,.3)
l=c['mask']+.32;add(c['mask'],whoosh(.34,300,4000),.5);add(l,cloth(.2),.65);add(l,thud(),.6);add(l+.05,snap(),.6);add(l+.25,bp(breath(.6),200,900),.4)
bed(c['iso'],c['n95'],250,1500,.09);bed(c['iso'],c['n95'],80,240,.05);s=c['shut']+.40;add(c['shut']+.08,whoosh(.34,150,1400),.5,-.3);add(s,rev(clunk(),.6,.5),1.2,-.3);add(s+.02,snap(),.8,-.3);add(s+.08,hiss(.5),.10,-.3)
l=c['n95']+.34;add(c['n95'],whoosh(.36,300,4000),.45);add(l,thud(),.7);add(l,cloth(.15),.5)
for i in(.10,.20):add(l+i,snap(),.9,-.5 if i<.15 else .5)
add(l+.45,bp(breath(.7),200,900),.45);glint(c['n95'],c['nobody'],26,.16)
# old room
add(c['nobody']+.2,clunk(),.8);add(c['nobody']+.21,snap(),.7)
for i in range(4):add(c['nobody']+.45+i*.28,creak(.1,150),.10*(1-i*.2),.3*(-1)**i)
x=c['until']
while x<c['chair']-.3:add(x,tick(),.45,.25*(-1)**int(x*15));x+=.09
add(c['until']+.1,rev(whoosh(1.1,600,5000,0),.7,.5),.26);glint(c['nobody'],c['until']+.5,26,.14)
# home again
add(c['air']-.02,rev(whoosh(.9,900,8000,0),.9,.6),.40);glint(c['chair'],c['air'],8,.12);glint(c['air'],D,46,.19);bed(c['air'],D,1800,6000,.02)
for i in range(3):add(D-.95+i*.21,thud(),.3,.4-.15*i)
add(D-.36,cloth(.34),.32);add(D-.25,creak(.2),.08)
done('/home/claude/px/vid/emptychair/mix.wav',((c['breath'],c['without']),))
