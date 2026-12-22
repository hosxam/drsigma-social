import sndlib as L;L.load('alcohol','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
for k in('look','brake','fought','only','take','nothing','six','h24','day','bugs','hung','fire','dont','benzo','thia','quit'):cut(c[k])
nz=lambda d:rng.standard_normal(int(d*sr))
def squish(d=.35):t=T(d);return bp(nz(d)[:len(t)],180,900)*np.sin(np.pi*t/d)*(.6+.4*np.sin(2*np.pi*17*t))
def glassy(n=16,sp=.5,seed=1):
    r=np.random.default_rng(seed);o=np.zeros(int(1.3*sr))
    for i in range(n):
        t=T(.30);f=r.uniform(2300,7800);x=(np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.71*t))*np.exp(-t*r.uniform(18,45));j=int(r.uniform(0,1)**2*sp*sr);o[j:j+len(x)]+=x*r.uniform(.2,.8)
    b=bp(rng.standard_normal(len(o)),2500,11000)*np.exp(-np.arange(len(o))/sr*16);return o*.35+b*1.1
def clank(f=310,g=1):t=T(.4);return (sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(14+6*i)) for i,k in enumerate((1,2.32,3.87,5.1)))/4+.5*bp(nz(.4)[:len(t)],600,4000)*np.exp(-t*60))*g
def spring(d=.6):t=T(d);return bp(rng.standard_normal(len(t)),700,2600)*np.exp(-t*6)*(.5+.5*np.sign(np.sin(2*np.pi*(28-14*t)*t)))
def pop(f=420):t=T(.07);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*55)*np.minimum(1,t*900)
def tick(t,g=.2,p=0.):add(t,key(),g,p);add(t+.012,snap(),g*.6,p)
def zit(g=1.):t=T(.09);return bp(rng.standard_normal(len(t)),1800,9000)*np.exp(-t*45)*np.sign(np.sin(2*np.pi*110*t))*g
def fire_(a,b,r0,r1,g=.12,s=5):
    r=np.random.default_rng(s);t=a
    while t<b:add(t,zit(),g*r.uniform(.4,1),r.uniform(-.7,.7));t+=1/ (r0+(r1-r0)*(t-a)/(b-a))*r.uniform(.5,1.5)
def bub(a,n,dt,g=.13,p=-.3):
    for i in range(n):add(a+i*dt,pop(340+37*(i*5%7)),g*(1-.4*i/n),p)
# hook: sweep, fall, smash, trembling hand
add(0,whoosh(.28,300,4200),.55);add(.05,clank(1400,.5),.45,.2);add(.40,glassy(26,.7),1.05,.5);add(.40,thud(),.9,.4);add(.41,rev(bp(nz(.2),300,2400)*np.exp(-T(.2)*20),.6,.4),.5,.4);add(.45,squish(.4),.25,.4)
for i in range(7):add(.75+i*.13,glassy(2,.05,i),.10,.4)
for i in range(10):add(.95+i*.09,snap(),.07+.03*(i%2),-.2)
add(c['why'],whoosh(.45,200,2200),.24)
for i in range(4):add(c['why']+.15+i*.42,thud(),.42);add(c['why']+.31+i*.42,thud(),.24)
# into the brain
add(c['look']+.12,squish(.5),.22);add(c['look']+.15,whoosh(.6,300,2600),.22);fire_(c['look']+.4,c['brake'],8,14,.05)
# pedals
b=c['brake'];add(b+.30,clank(210),.55,-.3);add(b+.55,spring(.5),.16,-.3);add(c['acc']+.40,clank(290),.50,.35);add(c['acc']+.62,spring(.45),.14,.35)
bub(c['years']+.25,30,.05,.16)
for i in range(18):add(c['years']+.1+i/9,bp(nz(.05),1200,7000)*np.exp(-T(.05)*70),.16,.4)
add(c['push'],servo(.95),.10,-.3);add(c['push']+.95,clank(150),.4,-.3)
# membrane
for i in range(8):add(c['fought']+.1+i*.16,pop(500+60*(i%3)),.08,-.5+.14*i)
add(c['weaker']-.1,whoosh(.3,300,2500),.2);add(c['weaker']+.25,squish(.6),.28);add(c['weaker']+.62,clank(420),.4,-.2);add(c['weaker']+.65,spring(.4),.14,-.2)
for a in(.10,.50):add(c['built']+a,pop(260),.35,.1);add(c['built']+a+.12,squish(.25),.2)
for a in(.25,.60):add(c['built']+a+.02,clank(330),.38,.4)
fire_(c['built'],c['only'],6,12,.05)
# awake
add(c['only']+.1,breath(.9),.20);add(c['awake']-.2,breath(.35),.26);add(c['awake']-.05,whoosh(.25,300,2400),.18)
# take it away
bub(c['away']-.22,14,.02,.14);add(c['away']-.25,whoosh(.5,300,3600),.3);add(c['away']+.18,clank(380),.5,-.3);add(c['away']+.2,spring(.8),.3,-.3)
t=c['oneday']
while t<c['six']:tick(t,.15,-.5);t+=.16
add(c['weak'],whoosh(.35,300,2000),.16)
for i in range(3):add(c['weak']+.25+i*.42,spring(.32),.22-.05*i,-.2);add(c['weak']+.27+i*.42,clank(520),.16-.04*i,-.2)
s=c['slam'];add(s-.16,whoosh(.2,300,3000),.35,.3);add(s+.04,clank(140),.95,.3);add(s+.04,thud(),.95,.2);add(s+.05,rev(clank(230),.6,.4),.45,.3);add(s+.06,zap(),.28,.3)
eng=lambda d:(lambda t:bp(np.sign(np.sin(2*np.pi*(46*t+16*t*t))),70,700)*np.minimum(1,np.minimum(t*8,(d-t)*8)))(T(d));add(s+.1,eng(c['six']-s-.1),.10)
fire_(c['stuck'],c['nothing'],10,22,.08);fire_(c['nothing'],c['six'],24,60,.15)
# six hours
def beats(a,b_,hr,g=.3):
    t=a
    while t<b_:add(t,thud(),g);add(t+.14,thud(),g*.55);t+=60/hr
beats(c['six'],c['h24'],125,.32)
t=c['six']+.1
while t<c['sweat']:add(t,bp(nz(.03),300,1800)*np.hanning(int(.03*sr)),.20,-.3 if int(t*18)%2 else .3);t+=.055
add(c['sweat']-.02,whoosh(.35,300,2400),.2)
for i in range(5):add(c['sweat']+.15+i*.17,drop(420+60*(i%3)),.08,-.3+.15*i)
add(c['sweat']+.2,breath(.7),.16)
# seizure
a=c['h24'];add(a+.12,zap(),.5);add(a+.45,zap(),.55,-.4);add(a+.75,zap(),.6,.4);fire_(a+.1,a+1.0,20,70,.18)
t=a+1.04;i=0
while t<c['day']-.05:add(t,bp(nz(.05),120,900)*np.exp(-T(.05)*50),.42,-.3 if i%2 else .3);add(t,thud(),.16);t+=.085;i+=1
# day three
beats(c['day'],c['hung'],138,.28);add(c['day']+.1,whoosh(1.1,180,1500),.16,-.4);add(c['day']+1.0,whoosh(.9,180,1500,0),.16,.4);add(c['day']+.3,breath(.6),.2);add(c['day']+1.1,breath(.6),.2)
d=c['bugs']-c['burn'];add(c['burn'],bp(nz(d+.3),250,1500)*np.linspace(0,1,int((d+.3)*sr)),.16);fire_(c['burn'],c['bugs'],10,20,.06)
r=np.random.default_rng(8);t=c['bugs']
while t<c['gone']+.1:add(t,bp(nz(.012),3000,9000)*np.exp(-T(.012)*200),r.uniform(.12,.34),r.uniform(-.9,.9));t+=r.uniform(.008,.03)
for i in range(4):
    if c['bugs']+.12+i*.4<c['gone']:add(c['bugs']+.12+i*.4,whoosh(.24,300,2600),.30,-.4+.8*(i%2))
add(c['gone']+.05,whoosh(.35,200,2000,0),.24)
# hangover card, fire, sleep card
def card_(t0,x):
    add(t0,thud(),.45);add(t0,snap(),.4)
    for d in(0,.16):add(x+d,whoosh(.16,900,6000),.45);add(x+.06+d,snap(),.8)
card_(c['hung']+.08,c['hung']+.62);card_(c['dont']+.1,c['off'])
f=c['fire'];d=c['dont']-f;q=bp(nz(d),160,1200)*(.7+.3*np.sin(2*np.pi*7*T(d)))[:int(d*sr)];add(f,q*np.minimum(1,T(d)[:len(q)]*6),.40);fire_(f,c['dont'],30,55,.20);add(f+.05,zap(),.35);add(f,thud(),.8)
for i in range(2):add(c['dont']+.1+i*.7,breath(.6),.14)
# benzodiazepine on the same brake
a=c['benzo'];fire_(a,c['press']+.3,36,30,.12);bub(c['press']-.22,16,.05,.18,-.2);add(c['press'],servo(.85),.12,-.2);add(c['press']+.85,clank(170),.45,-.2);fire_(c['press']+.3,c['let'],26,4,.10);add(c['press']+.3,eng(1.0)[::-1],.09);add(c['same']+.5,breath(.9),.12)
for i in range(4):x=c['let']+i*(c['thia']-c['let'])/4;add(x+.02,clank(480),.16,-.2);add(x+.02,spring(.18),.12,-.2);add(x+.03,pop(620),.12)
# thiamine first, then sugar
a=c['thia'];add(a+.2,snap(),.7,-.4);add(a+.22,clank(900),.18,-.4);add(a+.3,squish(.8),.12)
for i in range(7):add(a+.32+i*.25,drop(480),.12,-.4)
s=c['sugar'];add(s+.08,snap(),.7,.4);add(s+.1,clank(780),.18,.4)
for i in range(3):add(s+.2+i*.22,drop(620),.10,.4)
# home
beats(c['quit'],c['now'],72,.12);add(c['good']-.05,breath(.7),.14);h=c['alone']-.25;add(h,whoosh(.3,300,1800),.16,.5);add(h+.24,bp(nz(.14),150,1300)*np.exp(-T(.14)*34),.7,.4)
add(D-.40,whoosh(.40,200,3200),.35)
done('/home/claude/px/vid/alcohol/mix.wav',((c['fought'],c['only']),))
