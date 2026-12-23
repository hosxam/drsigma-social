import os;os.chdir('/home/claude/px')
import sndlib as L;L.load('strawgland','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
for k in('burst','nodrop','why','follow','plum','small','weak','wait','three','cold','took','tight','kid','stre','drink','let','cath','br','before','now','hear','end'):cut(c[k])
nz=lambda d:rng.standard_normal(int(d*sr))
han=lambda d:np.hanning(int(d*sr))
def bub(t,g=.06,p=0.,f=420):add(t,drop(f+rng.random()*480),g,p)
def water(a,b,g=.2,l=500,h=5200,bubn=9,fade=5.,p=0.):
    """running water: noise with a fast random flutter, plus bubbles"""
    d=b-a;n=int(d*sr);x=bp(nz(d),l,h);m=np.interp(np.arange(n),np.arange(0,n+900,900),.55+.45*rng.random(len(np.arange(0,n+900,900))));k=np.arange(n)/sr;add(a,x[:n]*m*np.minimum(1,np.minimum(k*fade,(d-k)*fade)),g,p)
    for i in range(int(d*bubn)):bub(a+rng.random()*d,g*.38,rng.uniform(-.5,.5),340+rng.random()*300)
def creak(t,d=.5,f0=34,g=.25,p=0.):
    k=np.arange(int(d*sr))/sr;ph=np.cumsum(f0*(1+.9*k/d))/sr;x=((ph%1)<.10)*1.;add(t,bp(x+.0*k,300,1900)*han(d),g*3,p)
def slide(t,d,g=.2,l=700,h=3000,p=0.):add(t,bp(nz(d),l,h)*han(d)*(.75+.25*np.sin(2*np.pi*26*np.arange(int(d*sr))/sr)),g,p)
def rise(t,n=9,g=.14,dt=.024):[add(t+i*dt,key(),g+.012*i) for i in range(n)]
# hook
add(.02,whoosh(.2,300,3000),.45,.3);add(.20,thud(),1.0,.35);add(.20,snap(),.9,.35);rise(.24,11,.28,.028);add(.55,thud(),.45);[add(.6+i*.13,beep(440,.08),.06) for i in range(2)]
creak(c['burst']+.05,.95,30,.34);[add(c['burst']+.1+i*.22,thud(),.34) for i in range(4)]
water(c['nodrop'],c['why'],.015,300,1400,0);bub(c['nodrop']+.75,.05)      # almost silence over the still water
add(c['why']+.02,breath(.5),.20);add(c['why']+.55,bp(nz(.5),160,700)*han(.5),.22)
# down the pipe
water(c['follow'],c['plum'],.12,300,2600,14);add(c['follow'],whoosh(.8,200,2200),.25);add(c['runs'],whoosh(1.2,160,2000),.30);add(c['pros'],thud(),.35)
add(c['plum']+.12,thud(),.5);slide(c['plum']+.04,.22,.4);water(c['plum'],c['small'],.09,500,3600,8)
for i in range(5):creak(c['grew']+.25+i*.42,.40,22+4*i,.20+.03*i,(-.3,.3)[i%2])
[bub(c['sq']+.05+i*.09,.07,rng.uniform(-.4,.4),240) for i in range(9)]
# small things
[add(c['small']+.2+i*.5,key(),.35,-.4) for i in range(3)];water(c['weak'],c['weak']+.55,.20,600,4800,12);[bub(c['weak']+.5+i*.14,.13,0,520) for i in range(4)]
[add(c['wait']+.04+i*.105,key(),.40,-.3) for i in range(8)];[add(c['wait']+.09+i*.21,snap(),.14,-.3) for i in range(4)]
d3=c['cold']-c['three']
for n in range(3):
    [add(c['three']+n*d3/3+j*.11+.03,thud(),.34,-.5+.4*j) for j in range(3)];add(c['three']+n*d3/3+.05,snap(),.4,.2)
s0=c['cold']+.62;add(s0-.40,breath(.38),.42);add(s0,bp(nz(.30),500,6000)*np.exp(-T(.30)*11),1.0);add(s0,thud(),.5)
add(c['took']+.10,whoosh(.25,300,2500),.2,.4);add(c['took']+.40,snap(),1.0);add(c['took']+.41,bp(nz(.12),1800,8000)*np.exp(-T(.12)*40),.7);slide(c['took']+.5,.4,.10,2000,7000)
# the tablet tightens the ring
[bub(c['tight']+.25+i*.055,.07,rng.uniform(-.6,.6),560) for i in range(30)];water(c['tight'],c['last'],.07,400,2400,5)
for i in range(4):creak(c['musc']+.1+i*.45,.42,24+7*i,.24+.04*i)
add(c['closed'],thud(),1.0);add(c['closed'],snap(),1.0);add(c['closed']+.03,bp(nz(.10),180,900)*np.exp(-T(.1)*30),.8)
# the kidneys go on, the wall stretches
[bub(c['kid']+.05+i*.135,.15,(-.5,.5)[i%2],480) for i in range(12)]
for i in range(4):creak(c['stre']+.05+i*.42,.42,26+5*i,.30+.05*i)
[add(c['stre']+.1+i*.36,thud(),.30+.05*i) for i in range(5)]
# the sink
water(c['drink'],c['let'],.24,500,6500,14);add(c['drink']+.05,thud(),.4)
for k in(0,.16):add(c['fill']-.06+k,whoosh(.16,900,6000),.45);add(c['fill']+k,snap(),.8)
water(c['fill']+.1,c['let']+.05,.34,250,4200,20);[bub(c['fill']+.55+i*.06,.13,rng.uniform(-.6,.6),700) for i in range(13)]
# the tube
[add(c['let']+.05+i*.30,thud(),.36) for i in range(3)];slide(c['tube'],1.35,.26,500,2600);[creak(c['past']-.1+i*.25,.28,30,.16) for i in range(3)];add(c['cath']-.12,snap(),.6)
water(c['cath'],c['before']+.1,.24,260,3000,22,3.);add(c['cath']+.06,thud(),.4)
d=.95;add(c['br']+.02,breath(.36),.24);k=T(d);add(c['br']+.36,bp(nz(d),350,2000)*np.minimum(1,k*14)*np.exp(-k*2.6),.95)
water(c['before'],c['give'],.07,300,2200,6);[add(c['before']+.25+i*.18,snap(),.45) for i in range(2)]
add(c['give'],snap(),.6);add(c['give'],beep(640,.07),.08);[bub(c['give']+.25+i*.05,.075,rng.uniform(-.6,.6),760) for i in range(34)]
for i in range(4):creak(c['relax']+.15+i*.30,.36,40-8*i,.18)
add(c['relax']+.2,bp(nz(1.),200,900)*han(1.),.18);add(c['room']+.55,snap(),.6);add(c['room']+.55,beep(640,.07),.08);slide(c['room']+.55,1.05,.28,600,3000);add(c['now']-.22,drop(300),.25)
# and now you can hear it
[add(c['now']+.2+i*.45,key(),.26,-.4) for i in range(2)];add(c['now']+.35,breath(.7),.12)
water(c['hear']+.04,D-.12,.62,420,5200,26,6.);water(c['hear']+.04,D-.3,.30,180,900,16,6.)
done('/home/claude/px/vid/strawgland/mix.wav',((c['follow'],c['plum']),(c['tight'],c['stre'])))
