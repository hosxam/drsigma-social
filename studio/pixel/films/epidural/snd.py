import sndlib as L;L.load('epidural','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;HR=1.25;BT=.8
for k in('walked','look','tore','now','first','minutes','then','pupil','stays','pushed','dont','scan','clot','end'):cut(c[k])
cut(c['big'])
def lub(t,g=.34,p=0.):add(t,thud(),g,p);add(t+.17,thud(),g*.55,p)
def beats(a,b,g=.3):
    for n in range(int(np.ceil(a*HR)),int(b*HR)+1):
        if a<=n/HR<b:lub(n/HR,g)
def squirt(t,g=.10):q=T(.24);add(t+.02,bp(rng.standard_normal(len(q)),500,2600)*np.exp(-q*15)*np.minimum(1,q*60),g,-.3)
def squish(d=.35):t=T(d);return bp(rng.standard_normal(len(t)),180,900)*np.sin(np.pi*t/d)*(.6+.4*np.sin(2*np.pi*17*t))
def step(t,g=.16,p=0.):q=T(.09);add(t,bp(rng.standard_normal(len(q)),160,900)*np.exp(-q*55),g,p);add(t+.03,bp(rng.standard_normal(len(q)),1500,5000)*np.exp(-q*70),g*.25,p)
def tick(t,g=.2,p=0.):add(t,key(),g,p);add(t+.012,snap(),g*.6,p)
def crackle(t,n=7,g=.5):
    for i in range(n):add(t+i*.022+rng.uniform(0,.012),snap(),g*(1-.08*i),rng.uniform(-.3,.3))
# fall, impact, up again
add(0,whoosh(.22,300,3200),.5);add(.20,thud(),1.);add(.20,thud(),.8);add(.205,rev(bp(rng.standard_normal(9600),120,1400)*np.exp(-np.arange(9600)/sr*26),.6,.4),.8);crackle(.21,5,.45);add(.30,tone_(3900,.9)*np.exp(-T(.9)*4),.012)
for i in range(6):add(.32+i*.07,key(),.10,rng.uniform(-.5,.5))
add(c['got'],whoosh(.55,200,1600),.24);add(c['got']+.1,squish(.4),.07);add(c['got']+.45,breath(.5),.10)
def walk(a,b,g=.15):
    n=0;t=a
    while t<b:step(t,g,-.2 if n%2 else .2);n+=1;t+=np.pi/6.4
walk(c['walked']+.05,c['why']+.4);beats(c['why'],c['look'],.42)
# under the bone
add(c['look']+.25,squish(.7),.16);add(c['look']+.25,whoosh(.7,300,2200),.18);add(c['here'],rev(drop(520)),.14);add(c['here']+.3,whoosh(.4,300,2600),.12);add(c['artery'],shimmer(.45),.05);add(c['artery'],whoosh(.45,300,2600,0),.16);beats(c['artery']+.3,c['crack'],.26)
add(c['crack'],whoosh(.35,300,2400),.14);add(c['cracked'],thud(),.8);crackle(c['cracked'],9,.7);add(c['tore']+.06,squish(.3),.4);add(c['tore']+.06,thud(),.6)
# the pump: one beat, one spurt
def pump(a,b,g=.34,s=.10):
    beats(a,b,g)
    for n in range(int(np.ceil(a*HR)),int(b*HR)+1):
        if a<=n/HR<b:squirt(n/HR,s)
pump(c['tore'],c['first'],.36,.13);add(c['between'],whoosh(.5,250,2200),.14)
for i in range(4):add(c['skull']+.12+i*.24,rev(snap(),.3,.3),.35,-.3+.2*i)
add(c['skull']+.05,rev(thud(),.4,.5),.5);add(c['give'],squish(.6),.3);add(c['give'],servo(.5),.05)
# the calm gap
pump(c['first'],c['then'],.13,.035)
for i in range(11):
    t=c['talks']+.08+i*.115
    if t<c['fine']+.8 and not c['laughs']<t<c['fine']:add(t,bp(rng.standard_normal(2600),350,1500)*np.hanning(2600),.05,.35)
for i in range(4):add(c['laughs']+.05+i*.15,bp(rng.standard_normal(3400),420,1700)*np.hanning(3400),.09,.3)
add(c['calm'],whoosh(.6,200,1500),.14)
t=c['calm']
while t<c['minutes']:tick(t,.16,-.3);t+=.5
t=c['minutes']
while t<c['hours']:tick(t,.18,-.3);t+=.25
while t<c['then']:tick(t,.18,-.3);t+=.12
walk(c['minutes']+.1,c['then'],.12)
# going wrong
beats(c['then'],c['pupil'],.42);add(c['then']+.05,rev(thud(),.6,.6),.5)
for i in range(2):add(c['then']+.15+i*.4,tone_(3400,.3)*np.sin(np.pi*T(.3)/.3),.008)
add(c['vomits'],whoosh(.3,200,1500),.26);add(c['vomits']+.18,rev(thud(),.4,.3),.3);add(c['vomits']+.3,squish(.45),.20)
add(c['sleepy'],breath(.95),.22);add(c['sleepy']+.3,whoosh(.8,150,1900,0),.16)
add(c['pupil']+.1,snap(),.5,.4);add(c['pupil']+.12,whoosh(.55,200,1400),.16);add(c['stays'],snap(),.5);beats(c['pupil'],c['pushed'],.24)
for i in range(2):add(c['stays']+.1+i*.5,whoosh(.5,600,3000),.06,-.3+.6*i)
pump(c['pushed'],c['dont'],.36,.06);add(c['pushed']+.2,squish(1.3),.24);add(c['nerve'],squish(.7),.32);add(c['nerve']+.1,snap(),.5)
for i in range(7):add(c['nerve']+.2+i*.07*(1+i*.35),key(),.22*(1-i*.12),.2)
# not home
t=c['dont']
while t<c['scan']:tick(t,.24,.4);t+=.5
for t in(c['dont']+.1,c['dont']+1.):add(t,breath(1.),.09)
for d in(0,.16):add(c['dont']+1.12+d,whoosh(.16,900,6000),.45);add(c['dont']+1.18+d,snap(),.8)
add(c['scan'],servo(1.1),.12);add(c['scan'],rev(thud(),.3,.3),.4)
for i in range(int((c['clot']-c['scan'])*7.5/np.pi)+1):add(c['scan']+.1+i*np.pi/7.5,whoosh(.36,200,1700),.14,-.5 if i%2 else .5)
add(c['clot'],hiss(.45),.10)
for i in range(9):add(c['clot']+i*.05,key(),.2,-.4+.1*i)
add(c['clot']+.40,whoosh(.42,500,3500),.14);add(c['clot']+.85,snap(),.6)
s=c['surgeon'];add(c['big']+.18,servo(.4),.14);add(s-.06,rev(snap(),.3,.3),.7);add(s+.1,bp(rng.standard_normal(int(sr*max(.4,c['end']-.2-s-.1))),400,2400)*(.6+.4*np.sin(2*np.pi*23*T(max(.4,c['end']-.2-s-.1))))[:int(sr*max(.4,c['end']-.2-s-.1))],.13,-.4)
for i in range(7):add(s+.12+i*.12,drop(300+40*(i%3)),.05,-.4)
beats(s,c['end'],.22);add(c['end']-.4,breath(.5),.12)
# now watch the clock
walk(c['end']+.1,c['good']+.2);add(c['watch'],whoosh(.2,300,3000),.3);add(c['watch']+.17,rev(thud(),.4,.3),.5)
t=np.ceil(c['watch']*4)/4
while t<D-.05:tick(t,.42,-.2);t+=.25
beats(c['watch'],D-.35,.34);add(D-.42,whoosh(.42,200,3200),.35)
done('/home/claude/px/vid/epidural/mix.wav',((c['tore'],c['first']),(c['pushed'],c['dont'])))
