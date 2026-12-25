import sndlib as L;L.load('lastone','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;END=D-.36
import film as FM
for k in('lets','hole','pack','cough','every','look','copy','mist','room','send','past','cal','well','oneg','crowd'):cut(c[k])
cut(c['swal']-.12)
def nb(d,l,h):t=T(d);return bp(rng.standard_normal(len(t)),l,h)
def env(d,a=6,b=6):q=T(d);return np.minimum(1,np.minimum(q*a,(d-q)*b))
def click(t,g=.8,p=0.):add(t,nb(.03,1800,7000)*np.exp(-T(.03)*170),g,p);add(t+.004,thud(),g*.45,p)
def tabl(t,g=.8,p=0.):
    click(t,g,p)
    for d,k in((.20,.45),(.33,.25),(.41,.12)):click(t+d,g*k,p)
def rainy(a,b,g=.16,r=16,f=760):
    d=b-a;q=T(d);add(a,nb(d,900,6500)*env(d,3,4),g*.55);t=a
    while t<b-.1:add(t,drop(f+420*rng.random()),g*rng.uniform(.4,1.),rng.uniform(-.7,.7));t+=rng.uniform(.4,1.6)/r
def topple(t,g=.5,p=0.):add(t+.26,thud(),g,p);add(t+.27,nb(.06,300,2600)*np.exp(-T(.06)*60),g*.5,p)
def pop(t,g=.5,p=0.):q=T(.09);add(t,np.sin(2*np.pi*(260*q+2600*q*q))*np.exp(-q*40)*np.minimum(1,q*500),g,p)
def slash(t):add(t,whoosh(.16,900,6000),.40);add(t+.06,snap(),.7);add(t+.20,snap(),.6)
def rustle(t,g=.2,d=.35):q=T(d);add(t,nb(d,900,5200)*np.sin(np.pi*q/d)*(.5+.5*np.abs(np.sin(2*np.pi*9*q))),g)
def room(a,b,g=.10):d=b-a;q=T(d);add(a,nb(d,90,420)*env(d,4,4)*(.6+.4*np.sin(2*np.pi*.8*q)),g*2)
def gulp(t):q=T(.22);add(t,np.sin(2*np.pi*(210*q-330*q*q))*np.sin(np.pi*q/.22)**2,.8);add(t+.05,nb(.1,300,1500)*np.exp(-T(.1)*30),.25)
def coughs(t,g):add(t,nb(.20,350,3200)*np.exp(-T(.20)*16)*np.minimum(1,T(.20)*120),g);add(t+.01,thud(),g*.6)
# the table
add(0,whoosh(.16,600,7000),.4)
for n,(x,z,d) in FM.POS.items():tabl(d+(.10 if n=='b' else .20),1.05,x*.5)
q=.42;t0=.40
for i in range(7):add(t0+i*.055,nb(.03,700,3000)*np.exp(-T(.03)*120),.28*(1-i*.07),.6-i*.08)
pop(t0+.46,.6);click(t0+.62,.4)
s=c['swal']-.12
for i in range(4):add(s+.14+i*.24,whoosh(.18,700,6000),.26);click(s+.34+i*.24,.42)
add(s+1.16,thud(),.4);gulp(s+1.20)
for d in(.12,.17,.22):add(c['lets']+d,whoosh(.28,500,7000),.36,.5 if d!=.22 else -.5)
click(c['lets']+.57,.6);add(c['one1'],ting((1100,)),.0)
add(c['hole']+.02,rev(whoosh(.35,300,4200),.3,.3),.4);add(c['hole']+.5,whoosh(.8,150,2600),.5)
# one drug
room(c['pack'],c['cough'],.12)
add(c['goes']+.0,whoosh(.2,500,6000),.35);add(c['goes']+.18,rev(thud(),.4,.4),.7);add(c['goes']+.24,shimmer(.35),.10);rainy(c['goes']+.42,c['cough'],.20,20)
zs=sorted(FM.D1)
for i in range(0,len(zs),6):topple(zs[i],.42+.1*rng.random(),rng.uniform(-.5,.5))
a=c['cough']
for i,d in enumerate((.10,.36,.66)):coughs(a+d,[.55,.30,.13][i])
add(c['every']+.02,whoosh(.2,500,5000),.3);add(c['every']+.35,breath(.7,0),.22)
rainy(c['look'],c['copy'],.13,10);room(c['look'],c['copy'],.12);add(c['look']+.05,whoosh(1.0,120,1500),.35);add(c['corner'],snap(),.7);add(c['corner']+.02,rev(thud(),.5,.5),.8);add(c['stand'],rev(thud(),.6,.6),.7)
# copying
t=c['copy']+.1
while t<c['mist']-.15:click(t,.30,rng.uniform(-.3,.3));add(t+.05,nb(.05,500,2200)*np.exp(-T(.05)*70),.22);t+=.16
add(c['small']+.18,nb(.12,200,1400)*np.exp(-T(.12)*24),.8);add(c['small']+.18,snap(),.9)
add(c['mist']+.05,whoosh(.25,400,4000),.3);click(c['mist']+.30,.9);add(c['happ']-.25,whoosh(.25,400,4000,0),.25);pop(c['happ']+.05,.7);add(c['happ']+.08,shimmer(.25),.08);add(c['block']-.35,whoosh(.4,300,5000),.35);add(c['block']+.06,rev(thud(),.4,.5),1.1);click(c['block']+.06,.9);add(c['block']+.1,whoosh(.5,300,4500,0),.35,.3)
# the army
room(c['room'],c['rew'],.14);add(c['room'],whoosh(.8,100,1500,0),.3)
B=FM.BORN;K=FM.KID
for k in K:pop(B[k],.75);add(B[k]+.03,nb(.2,250,1500)*np.sin(np.pi*T(.2)/.2),.3);click(B[k]+.28,.3)
for i,b in enumerate(sorted(B.values())[3:]):
    if i%3==0:pop(b,.20,rng.uniform(-.6,.6))
add(c['army'],whoosh(1.0,120,2200),.5);rainy(c['army']+.45,c['rew'],.17,18);slash(c['touch']+.42);add(c['touch']-.05,snap(),.6)
# rewind : chopped tape
d=c['send']-c['rew'];q=T(d);add(c['rew'],nb(d,500,5200)*env(d,20,12)*(.35+.65*(np.sin(2*np.pi*(17*q+9*q*q))>0)),.40);add(c['rew'],servo(d),.10)
for i in range(9):add(c['rew']+.05+i*d/9,snap(),.35)
# four drugs
room(c['send'],c['cal'],.12);f=c['in4']
for j in range(4):add(f+.05*j,whoosh(.18,500,6500),.25,-.6+.4*j);add(f+.20+.05*j,thud(),.6,-.6+.4*j)
add(f+.26,shimmer(.35),.12);rainy(f+.3,c['past'],.22,28)
zs=sorted(d for i,d in enumerate(FM.D2) if i!=FM.ODD)
for i in range(0,len(zs),6):topple(zs[i],.44,rng.uniform(-.5,.5))
add(c['dodges']-.3,whoosh(.4,200,2600),.35);add(c['dodges']+.05,drop(900),.3,.3);add(c['dodges']+.3,drop(1000),.3,-.3)
add(c['caught']-.24,whoosh(.36,500,6000),.45);add(c['caught']+.12,rev(thud(),.5,.5),1.1);add(c['caught']+.12,nb(.18,900,7000)*np.exp(-T(.18)*24),.5);topple(c['caught']+.16,1.0)
rainy(c['past'],c['cal'],.17,24,700);n=c['need']
t=c['past']+.6
while t<n:add(t,thud(),.30);t+=.35
for j in range(3):add(c['lucky']-.05+j*.05,snap(),.45,-.2+.25*j)
for j in range(3):add(c['unl']+.10+j*.07,snap(),.7,-.2+.25*j)
add(c['unl']+.14,rev(thud(),.5,.5),1.0);topple(c['unl']+.16,.9)
# the months
for i in range(2):add(c['cal']+.02+i*.16,whoosh(.14,500,5000),.26);click(c['cal']+.14+i*.16,.6);[click(c['cal']+.30+i*.16+j*.05,.28,-.3+.2*j) for j in range(4)]
add(c['then']-.05,whoosh(.3,300,3500),.3)
for i in range(4):x=c['then']+.10+i*.13;click(x+.13,.6);[click(x+.30+j*.05,.28) for j in range(2)]
for a,b,m in((c['cal']+.35,c['then']-.05,24),(c['then']+.55,c['well']-.05,30)):
    for i in range(m):add(a+(b-a)*i/m,key(),.22)
add(c['well']+.30,whoosh(.2,700,6000),.26);click(c['well']+.54,.42);gulp(c['well']+.62);add(c['feels']+.2,breath(.8,0),.2)
slash(c['no']+.02);add(c['oneg']+.02,snap(),.6)
room(c['crowd'],D,.14);add(c['crowd'],whoosh(.8,120,2400),.5);add(c['plan'],whoosh(.6,150,2600),.4);add(c['odd']-.02,snap(),.8);add(c['odd'],rev(thud(),.5,.5),.9);add(END,whoosh(.34,500,6500),.4)
done('/home/claude/px/vid/lastone/mix.wav',((c['pack'],c['cough']),(c['copy'],c['room']),(c['send'],c['cal'])))
