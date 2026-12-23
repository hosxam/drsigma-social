import sndlib as L;L.load('brickpedal','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;LOOP=round(D-.50,3)
for k in('come','small','speed','norm','imm','most','this','hands','sweat','weight','sees','stress','blood','one','leak','that','slow','lift'):cut(c[k])
cut(LOOP)
nzz=lambda d:rng.standard_normal(int(d*sr))
def bub(t,g=.05,p=0.):add(t,drop(360+rng.random()*460),g,p)
def squish(t,g=.3,p=0.):n=int(.22*sr);add(t,bp(nzz(.22),180,1100)*np.exp(-np.arange(n)/sr*16),g,p)
def rush(a,b,g=.3,l=180,h=1500):
    d=b-a;x=bp(nzz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*5,(d-k)*6))*(.7+.3*np.sin(2*np.pi*1.7*k)),g)
def clank(t,g=.4,p=0.):k=T(.22);add(t,sum(np.sin(2*np.pi*f*k)*np.exp(-k*q) for f,q in((1870,30),(2930,38),(4410,52)))*.4+bp(nzz(.22),2000,8000)*np.exp(-k*70),g,p)
def china(t,g=.2,p=-.2):k=T(.07);f=3100+rng.random()*900;add(t,(np.sin(2*np.pi*f*k)*.5+np.sin(2*np.pi*f*1.53*k)*.3)*np.exp(-k*85)+bp(nzz(.07),3000,9000)*np.exp(-k*160)*.7,g,p)
def tick_(t,g=.25,p=0.):add(t,key(),g,p);add(t+.012,snap(),g*.5,p)
def heavy(t,g=.9):
    k=T(.5);add(t,np.sin(2*np.pi*(88*k-60*k*k))*np.exp(-k*9)+.6*bp(nzz(.5),120,900)*np.exp(-k*17),g);clank(t+.01,g*.55);add(t+.03,bp(nzz(.6),900,5000)*np.exp(-T(.6)*8),g*.25)
def creak(t,d=.3,g=.2,p=0.):k=T(d);r=np.sign(np.sin(2*np.pi*np.cumsum(34+30*k/d)/sr));add(t,bp(r+.3*nzz(d),500,2600)*np.sin(np.pi*k/d),g,p)
def beats(a,b,g,f=lambda t:2.0):
    t=a
    while t<b:add(t,thud(),g);add(t+.13,thud(),g*.55);t+=1/f(t)
# hook: nothing, then the slam
add(.05,creak and whoosh(.18,300,2600),.35,.4);heavy(.27,.95);[china(t,.28) for t in np.arange(.32,3.2,.059)];beats(.42,c['come'],.55);rush(.3,1.35,.26,300,3200);tick_(1.34,.4,.4)
add(c['who']-.02,whoosh(.35,300,4000),.45);creak(c['who']+.3,.35,.2,.2);add(c['who']+.3,snap(),.5)
add(c['come']+.12,whoosh(.5,300,5000),.4);squish(c['come']+.3,.3);beats(c['come'],c['norm'],.22)
rush(c['small'],c['speed'],.18,160,1200);[bub(t,.05,rng.uniform(-.7,.7)) for t in np.arange(c['small']+.2,c['norm'],.12)];rush(c['speed'],c['norm'],.24,200,1900)
# brain and foot
add(c['brain']-.02,whoosh(.8,180,2400),.45);add(c['foot'],thud(),.35);creak(c['foot']+.02,.2,.12)
add(c['more'],thud(),.42);creak(c['more']+.02,.26,.24);[bub(c['more']+.15+i*.05,.07,rng.uniform(-.6,.6)) for i in range(10)];creak(c['less'],.28,.18);add(c['less']+.2,snap(),.25);beats(c['norm']+.4,c['this'],.18,lambda t:1.2)
# antibodies
rush(c['imm'],c['most'],.2,140,900);add(c['imm']+.1,whoosh(1.1,200,2200),.4);squish(c['strange'],.45);add(c['strange']+.05,thud(),.4)
add(c['most']+.05,whoosh(.25,300,3500),.4,.4);squish(c['most']+.30,.4,.3);clank(c['most']+.32,.3,.3);[creak(c['most']+.4+i*.22,.14,.14) for i in range(2)]
for i in range(3):add(c['dam']+.14+i*.05,thud(),.5,-.4+.4*i);squish(c['dam']+.16+i*.05,.35,-.4+.4*i)
[add(c['dam']+.2+i*.045,snap(),.4*rng.random()+.15,rng.uniform(-.6,.6)) for i in range(9)]
# the brick
k=T(.52);add(c['land']-.52,bp(nzz(.52),500,2600)*(k/.52)**2,.45);heavy(c['land'],1.);[add(c['land']+.12+i*.05,snap(),.16,rng.uniform(-.5,.5)) for i in range(5)];creak(c['land']+.2,.3,.2)
add(c['press']+.10,thud(),.7);clank(c['press']+.14,.45);creak(c['press'],.2,.3);[creak(c['never']+.05+i*.48,.2,.2) for i in range(2)]
beats(c['press']+.2,c['pour'],.3,lambda t:1.5);beats(c['pour'],c['slow']+.3,.30)
rush(c['pour']+.45,c['hands'],.20,200,1500);[bub(t,.05,rng.uniform(-.8,.8)) for t in np.arange(c['pour']+.5,c['hands'],.04)]
[china(t,.42,rng.uniform(-.3,.3)) for t in np.arange(c['hands'],c['sweat'],.047)];[add(t,drop(420),.12) for t in np.arange(c['hands']+.1,c['sweat'],.17)]
[add(c['sweat']+.05+i*.075,drop(520+rng.random()*300),.16,rng.uniform(-.5,.5)) for i in range(9)];add(c['sweat'],breath(.6),.22)
add(c['weight']+.02,thud(),.4);[tick_(t,.22) for t in np.linspace(c['weight']+.12,c['weight']+.75,11)];clank(c['weight']+.76,.15)
# foot off
add(c['sees']+.2,shimmer(.4),.10);squish(c['sees']+.25,.25);add(c['takes']-.05,whoosh(.4,180,2600),.45);creak(c['takes']+.15,.2,.2);add(c['takes']+.28,whoosh(.5,200,1800),.4,-.4);k=T(.5);add(c['takes']+.5,bp(nzz(.5),200,1400)*np.exp(-k*6),.3)
[creak(c['nod']+.1+i*.5,.2,.18) for i in range(2)];[bub(t,.06,rng.uniform(-.8,.8)) for t in np.arange(c['nod'],c['stress'],.05)];heavy(c['brk']+.02,.75)
# stress
add(c['stress']+.05,thud(),.4);add(c['stress']+.07,snap(),.45)
for dd in(0,.16):add(c['str2']+dd,whoosh(.16,900,6000),.5);add(c['str2']+dd+.06,snap(),.8)
for i in(0,1):add(c['blood']+i*.12,whoosh(.25,400,4000),.35,-.4+.8*i);clank(c['blood']+.2+i*.12,.35,-.4+.8*i)
add(c['low'],thud(),.55,-.3);tick_(c['low']+.02,.45,-.3);add(c['sig'],whoosh(.3,300,2600),.25,-.3);add(c['thy']+.02,whoosh(.3,300,2600),.25,.3);add(c['high'],thud(),.65,.3);tick_(c['high']+.02,.5,.3);add(c['high']-.1,whoosh(.25,300,4500),.35,.3)
# making or leaking
add(c['one']+.04,thud(),.4);add(c['make'],whoosh(.3,300,3500),.35,-.5);[bub(t,.08,rng.uniform(-.9,0)) for t in np.arange(c['make'],c['infl'],.04)];[add(t,thud(),.2,-.4) for t in np.arange(c['make']+.1,c['infl'],.28)]
add(c['infl'],whoosh(.3,300,3500),.35,.5);[add(t,drop(300+rng.random()*200),.13,rng.uniform(0,.9)) for t in np.arange(c['infl']+.1,c['that']-.1,.13)];add(c['infl']+.05,snap(),.35,.4);rush(c['infl'],c['that'],.14,120,700)
for i in range(3):add(c['drugs']-.02+i*.06,thud(),.35,-.4+.4*i);tick_(c['drugs']+i*.06,.4,-.4+.4*i)
for dd in(.36,.52):add(c['drugs']+dd,whoosh(.16,900,6000),.5);add(c['drugs']+dd+.06,snap(),.8)
add(c['drugs']+1.1,whoosh(.3,300,3000),.35)
add(c['that'],whoosh(.28,300,4000),.45);clank(c['that']+.21,.45);[bub(t,.05,rng.uniform(-.4,.4)) for t in np.arange(c['that']+.3,c['slow'],.09)];add(c['means'],thud(),.8);add(c['means']+.01,snap(),.6);clank(c['means']+.02,.35)
# calm the heart, lift the brick
s=c['slow'];[china(t,.25) for t in np.arange(s,s+.55,.06)];add(s+.08,whoosh(.34,500,5000),.45,.4);squish(s+.41,.4);add(s+.42,thud(),.5);add(s+.45,whoosh(.6,200,1500),.3);[(add(t,thud(),g),add(t+.15,thud(),g*.5)) for t,g in((s+.45,.45),(s+.95,.38),(s+1.65,.28),(s+2.4,.2))]
a=c['lift'];add(a+.02,whoosh(.22,300,3500),.35);clank(a+.23,.55);add(a+.24,thud(),.45);creak(a+.30,.3,.3);add(a+.32,servo(1.1),.10);add(a+.85,snap(),.5);clank(a+1.0,.35);[creak(a+1.02+i*.12,.08,.10) for i in range(3)]
add(LOOP+.1,china and key(),.1)
done('/home/claude/px/vid/brickpedal/mix.wav',((c['small'],c['norm']),(c['imm'],c['hands']),(c['nod'],c['stress'])))
