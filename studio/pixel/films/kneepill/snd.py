import sndlib as L;L.load('kneepill','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
for k in('hurt','why','mood','only','look','blood','treats','now','calms','but','less','same','climb','hands','stom','vis','sleepy','fine','hosp','stop','check','ask0','fever','knee','cup'):cut(c[k])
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

def chink(t,g=.3):   # china on china: short, noisy, no note
    add(t,nb(.05,2600,9000)*np.exp(-T(.05)*120),g,rng.uniform(-.3,.3));add(t,nb(.03,900,2400)*np.exp(-T(.03)*140),g*.7)
def rattle(a,b,g=.25,r=24):
    t=a
    while t<b:chink(t,g*rng.uniform(.5,1));t+=rng.uniform(.6,1.4)/r
def balls(a,b,r=12,g=.12):
    t=a
    while t<b:add(t,nb(.03,1500,5200)*np.exp(-T(.03)*170),g*rng.uniform(.5,1),rng.uniform(-.6,.6));t+=rng.uniform(.5,1.5)/r
def slash(t):
    add(t,whoosh(.16,900,6000),.40);add(t+.06,snap(),.7);add(t+.20,snap(),.6)
# hook: rattle, slip, long fall, china on tile, tea
rattle(.0,.34,.32,30);slosh(.05,.25,.3);add(.32,whoosh(.5,400,6500),.55)
def crash(t,g=1.):
    add(t,rev(thud(),.4,.4),1.0*g);add(t+.004,nb(.12,1500,6500)*np.exp(-T(.12)*34),.50*g);chink(t+.03,.5*g);splash(t+.05,.55*g)
    for i,d in enumerate((.17,.31,.42,.51,.58)):chink(t+d,(.5-.08*i)*g);add(t+d,thud(),.22*g)
crash(.80,.8);bubbles(1.0,1.45,9,.05,420)
for i in range(6):add(c['lvl']+.57+i*.075,snap(),.5,-.4+.8*(i%2));add(c['lvl']+.97+i*.05,nb(.03,2500,7000)*np.exp(-T(.03)*160),.3)
rustle(c['hurt']+.05,.4,.5);q=c['hurt']+.2
while q<c['why']-.1:add(q,rev(thud(),.4,.4),.45);q+=.55
add(c['hurt']+.25,breath(.4,1),.22);rattle(c['why'],c['mood']-.05,.26,22);slosh(c['why']+.2,.2,.6);slosh(c['why']+.9,.2,.6)
for i in range(7):add(c['mood']+.1+i*.16,whoosh(.22,300,2600+300*i),.20*(1-i*.12),(-1)**i*.4)
add(c['steady']+.25,breath(.7,0),.18)
# body, kidneys
beats(c['only'],c['look'],.45);balls(c['only'],c['look'],10,.10);add(c['out'],whoosh(.7,200,3600),.35);add(c['kid']+.05,rev(thud(),.6,.6),.9);water(c['kid'],c['look'],.10,300,1800,6)
beats(c['look'],c['blood'],.4);add(c['look']+.4,whoosh(1.1,150,3800),.5);balls(c['look'],c['blood'],8,.08)
def stream(a,b,g=.2,l=160,h=1100):
    d=b-a;q=T(d);add(a,nb(d,l,h)*env(d)*(.55+.45*np.abs(np.sin(np.pi*1.05*q))**2),g)
stream(c['blood'],c['treats'],.42);beats(c['blood'],c['treats'],.7);add(c['gate']-.15,whoosh(.55,200,5000),.45)
stream(c['treats'],c['now'],.18,300,1900);water(c['treats'],c['now'],.09,500,3400,10);balls(c['treats'],c['now'],9,.11);cubes(c['treats'],c['now'],8,.10);beats(c['treats'],c['now'],.2)
add(c['keeps']+.1,whoosh(.4,400,4200),.28,.4);add(c['rest']+.1,whoosh(.5,250,3000),.28,-.3);bubbles(c['rest'],c['every'],14,.07);add(c['bal']+.02,snap(),.8);add(c['bal']+.1,snap(),.6)
# the tablet
add(c['now']+.02,whoosh(.36,500,6000),.4);add(c['now']+.38,rev(thud(),.3,.35),.9);add(c['now']+.38,snap(),.7)
for i,d in enumerate((.28,.50,.66)):add(c['now']+.38+d,snap(),.42-.1*i);add(c['now']+.38+d,thud(),.25-.06*i)
add(c['ibu']-.10,whoosh(.24,400,4500),.35);box(c['ibu']+.12);rustle(c['ibu']+.14,.3,.35)
add(c['calms'],whoosh(1.0,150,1500,0),.32);balls(c['calms'],c['calms']+.6,16,.12);add(c['calms']+.3,breath(.7,0),.14)
# the gate closes
stream(c['but'],c['narrow']+.5,.42);beats(c['but'],c['less'],.6);creak(c['narrow']-.02,.7,.45)
for i in range(3):squeak(c['narrow']+.02+i*.2,.24)
clunk(c['narrow']+.60,1.1);balls(c['narrow']+.3,c['less'],26,.20)
stream(c['less'],c['same'],.12,300,1500);balls(c['less'],c['same'],15,.16);beats(c['less'],c['same'],.28);add(c['filt'],whoosh(.7,150,1700,0),.30);bubbles(c['filt'],c['stays'],3,.06);add(c['stays']+.05,whoosh(.4,300,3600),.28);balls(c['stays'],c['same'],24,.18)
# nights
n4=(c['climb']-c['same'])/4
for i in range(4):q=c['same']+i*n4;add(q+.01,snap(),.75,-.6+.2*i);add(q+.04,nb(.05,700,3000)*np.exp(-T(.05)*70),.5,-.6+.2*i);add(q+.10,whoosh(.25,300,2600),.16);add(q+n4*.7,nb(.05,300,1300)*np.exp(-T(.05)*60),.35)
k=c['climb']
while k<c['hands']-.05:add(k,nb(.035,1200,4200)*np.exp(-T(.035)*130),.42*(.6+.4*rng.random()),rng.uniform(-.5,.5));k+=.035
add(c['climb'],whoosh(.95,150,3600),.42);add(c['hands']-.12,rev(thud(),.5,.5),.9)
# signs
def flutter(a,b,f=17,g=.35):d=b-a;q=T(d);add(a,nb(d,250,2200)*env(d,14,14)*np.clip(np.sin(2*np.pi*f*q),0,1)**2,g)
flutter(c['hands']+.05,c['stom'],17,.55);rustle(c['hands']+.1,.2,.5)
d=c['vis']-c['stom'];q=T(d);add(c['stom'],nb(d,80,420)*env(d,8,6)*(.5+.5*np.sin(2*np.pi*6*q+3*np.sin(9*q))),1.0);bubbles(c['stom'],c['vis'],18,.12,170);slosh(c['stom']+.1,.35,.6)
for i in range(4):add(c['vis']+.05+i*.25,nb(.03,1800,5200)*np.exp(-T(.03)*150),.45/(1+i*.6),.4)
add(c['vis']+.1,whoosh(.8,120,1500),.45);add(c['sleepy']+.05,breath(.8,0),.34);add(c['sleepy'],whoosh(.8,100,1400,0),.30)
# the trap
add(c['fine']+.02,snap(),.8);rustle(c['fine']+.02,.35,.25);add(c['fine']+.2,snap(),.6);slash(c['before']-.28);add(c['before'],whoosh(.35,300,3800),.28);add(c['pill2']-.12,whoosh(.22,700,5500),.3);add(c['pill2']+.09,thud(),.7);add(c['pill2']+.09,snap(),.6)
# hospital
add(c['hosp']+.02,rev(thud(),.5,.5),.8);rustle(c['hosp']+.05,.3,.5)
for i in range(3):add(c['hosp']+.15+i*.40,nb(.05,900,1700)*np.exp(-T(.05)*50),.40,-.4)
add(c['stop']-.02,whoosh(.2,500,5000),.3,-.4);add(c['stop']+.10,whoosh(.2,500,5000),.3,.4);add(c['stop']+.14,thud(),.6);add(c['stop']+.24,thud(),.6);slash(c['both']);slash(c['both']+.20)
add(c['check'],whoosh(.25,400,4800),.32);chink(c['check']+.2,.35);add(c['check']+.32,nb(.75,1200,5200)*env(.75,5,5),.10);add(c['kid2'],whoosh(.3,250,3000),.32,.4);add(c['kid2']+.22,rev(thud(),.4,.4),.7);add(c['kid2']+.3,nb(.4,1200,5200)*env(.4,6,6),.10)
# counter
for i in range(3):add(c['ask0']+.1+i*.42,nb(.09,150,900)*np.exp(-T(.09)*45),.30,-.4)
rustle(c['ask0']+.25,.3,.5);box(c['ask0']+.45);rustle(c['ask'],.5,.3,.4);add(c['ask']+.05,whoosh(.25,400,4200),.32,.4)
# heat, and an empty bottle
add(c['fever'],whoosh(.3,300,4200),.35);d=c['knee']-c['fever'];add(c['fever'],nb(d,120,900)*env(d,4,5)*(.7+.3*np.sin(2*np.pi*5*T(d))),.35);add(c['fever'],hiss(d),.05)
add(c['water']-.03,whoosh(.2,500,5000),.3);creak(c['water']+.12,.5,.35);bubbles(c['water']+.1,c['same2']+.3,9,.13,300);add(c['same2']+.3,drop(520),.22)
# the knee, the cup, and back
for i in range(2):rustle(c['knee']+.12+i*.5,.28,.4);add(c['knee']+.2+i*.5,whoosh(.4,250,1500),.14)
add(c['knee']+.46,snap(),.6);add(c['cup']+.02,rev(thud(),.3,.4),.5)
for i,d in enumerate((.12,.34,.56,.78,.98)):chink(c['cup']+d,.42-.06*i);add(c['cup']+d,nb(.10,300,1400)*np.exp(-T(.1)*36),.35-.05*i)
for i in range(3):add(c['cup']+.3+i*.42,drop(420+60*i),.12)
add(D-.48,whoosh(.44,400,6500),.55);slosh(D-.15,.3,.15);rattle(D-.05,D,.28,30)
done('/home/claude/px/vid/kneepill/mix.wav',((c['only'],c['now']),(c['calms'],c['same']),(c['stom'],c['vis'])))
