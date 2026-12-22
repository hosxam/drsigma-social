import sndlib as L;L.load('tension','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
for k in('look','flap','breath','veins','neck','some','low','vent','let','hear','fills','now'):cut(c[k])
def gasp(t,d=.42,g=.20,p=-.1):add(t,breath(d),g,p)
def out(t,d=.45,g=.10):add(t,bp(rng.standard_normal(int(d*sr)),250,1300)*np.hanning(int(d*sr)),g,.1)
def beat(t,g=.2):add(t,thud(),g);add(t+.17,thud(),g*.55)
def slap(t,g=.6):add(t,snap(),g);add(t,thud(),g*.7);add(t+.01,bp(rng.standard_normal(2400),500,2600)*np.exp(-np.arange(2400)/sr*70),g*.5)
def bub(t,g=.06,p=0.):add(t,drop(420+rng.random()*520),g,p)
# hook: each gasp shoves the heart and drops the pressure
for i,t in enumerate((.10,.92,1.74,2.56)):
    if t<c['look']-.1:gasp(t,.40,.26);add(t+.16,thud(),.45);add(t+.18,whoosh(.28,200,1500,0),.16);add(t+.30,beep(700-90*i,.09),.06,.3);out(t+.42,.36)
for j in range(14):bub(.2+j*.2,.035,-.4)
# look, the hole
for t in np.arange(c['look']+.2,c['flap']-.1,1.5):gasp(t,.7,.10)
add(c['hole'],thud(),.3);add(c['hole'],rev(drop(300)),.14,-.3);add(c['flap']-.35,whoosh(.45,250,3500),.34)
for j in range(6):bub(c['hole']+.15+j*.2,.05,-.3)
# the flap
o1,s1,o2,s2=c['in1']+.15,c['out1']+.10,c['so'],c['never']+.05
for a,b in((o1,s1),(o2,s2)):
    add(a,snap(),.35);add(a-.05,breath(max(.5,b-a)),.24,.2)
    for j in range(int((b-a)/.09)):bub(a+.12+j*.09,.05,rng.uniform(-.6,.2))
    slap(b,.8);out(b+.12,.8,.10)
# climb, collapse, shove
for i,t in enumerate(np.arange(c['breath']+.1,c['veins']-.2,.86)):gasp(t,.42,.15);out(t+.43,.36,.07)
for i in range(6):add(c['breath']+.3+i*.42,beep(420+55*i,.05),.05,-.4)
for j in range(24):bub(c['breath']+.2+j*.24,.04,rng.uniform(-.7,0))
f=c['falls1'];add(f,whoosh(.8,180,1600,0),.42,-.3);add(f+.35,thud(),.5,-.3);add(f+.75,thud(),.35,-.2)
for x in(0,.34,.68):add(c['shove']+x,thud(),.75);add(c['shove']+x,whoosh(.2,250,1500,0),.30,.2);add(c['shove']+x+.04,snap(),.25)
# veins pinched, the heart runs dry
for t in np.arange(c['veins']+.1,c['neck']-.1,.476):beat(t,.30 if t<c['squeeze'] else .16 if t<c['noout'] else .08)
add(c['squeeze'],servo(.45),.05);add(c['squeeze']+.1,bp(rng.standard_normal(int(.5*sr)),150,700)*np.hanning(int(.5*sr)),.35);add(c['squeeze']+.42,thud(),.55)
for j in range(8):bub(c['veins']+.2+j*.22,.05,-.4)
add(c['noin'],snap(),.35);add(c['noout'],snap(),.35)
for i in range(4):add(c['press']+.1+i*.17,beep(620-90*i,.10),.07,.3)
add(c['neck']+.25,bp(rng.standard_normal(int(.8*sr)),120,600)*np.linspace(0,1,int(.8*sr))**2,.28,-.3);add(c['neck']+1.0,thud(),.35,-.3);gasp(c['neck']+.2,.5,.12)
# x-ray? no
add(c['some']+.05,servo(.6),.10);add(c['some']+.5,key(),.4)
def crossout(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+d+.06,snap(),.8)
crossout(c['no'])
for t in np.arange(c['no']+.5,c['low'],.42):beat(t,.24);add(t,key(),.35,.5)
# two signs
add(c['low']+.1,beep(330,.18),.09,.3);add(c['low']+.4,beep(330,.18),.09,.3);add(c['silent']+.05,thud(),.35,.4);add(c['silent'],breath(.55),.20,.5);add(c['silent']+.25,whoosh(.35,300,2200),.18);add(c['silent']+.60,thud(),.35,-.4)
add(c['know'],shimmer(.35),.10);add(c['know']+.05,whoosh(.4,300,3000),.22);gasp(c['know']+.5,.45,.14)
# bag
for t in np.arange(c['vent']+.25,c['let']-.2,.62):add(t,bp(rng.standard_normal(int(.34*sr)),200,1500)*np.hanning(int(.34*sr)),.30,.3);add(t+.30,snap(),.18,.3);[bub(t+.1+j*.06,.05,-.3) for j in range(4)]
crossout(c['vent']+1.0)
for i in range(4):add(c['pumps']+.2+i*.3,beep(560+90*i,.06),.06,-.4)
# needle
add(c['let']+.12,shimmer(.4),.09);gasp(c['let']+.4,.45,.12);add(c['needle']+.05,whoosh(.5,600,5000),.25,-.4);add(c['needle']+.6,key(),.6,-.3)
for i in range(5):add(c['needle']+.8+i*.09,key(),.25)
add(c['fourth']-.3,beep(880,.06),.05);add(c['fourth']-.16,beep(880,.06),.05);h=c['hear'];add(h-.42,snap(),.7);add(h-.40,thud(),.5)
d=c['fills']-h+.75;T_=T(d);add(h+.10,hiss(d)*np.exp(-T_*.75),.62,-.35);add(h+.10,bp(rng.standard_normal(len(T_)),700,2600)*np.exp(-T_*1.1)*np.minimum(1,T_*30),.30,-.3)
# back
f=c['fills'];add(f+.12,whoosh(.75,180,1700),.38);add(f+.8,thud(),.45)
for i,t in enumerate(np.arange(f+.35,c['drain']+1.6,.555)):beat(t,.30 if t<c['drain'] else .18)
for i in range(4):add(f+.3+i*.17,beep(480+90*i,.07),.06,.3)
add(c['drain']+.05,servo(.4),.06,-.4);add(c['drain']+.45,snap(),.5,-.4);add(c['drain']+.28,thud(),.3,.4)
for j in range(int((c['now']-c['drain']-.3)*13)):bub(c['drain']+.35+j/13+rng.uniform(0,.04),.075,.4)
for t in np.arange(c['now']+.05,D-.6,1.7):add(t,breath(.85),.22);out(t+.85,.8,.13)
for t in np.arange(c['now']+.2,D-.1,.77):beat(t,.17)
done('/home/claude/px/vid/tension/mix.wav',((c['flap'],c['breath']),(c['drain']+.4,c['now'])))
