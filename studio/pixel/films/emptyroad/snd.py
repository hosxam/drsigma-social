import sndlib as L;L.load('emptyroad','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;LOOP=D-.42
for k in('fills','why','baby','morn','sounds','xr','air','waits','clear','low','xcant','think','work','test','isclot','thin','end'):cut(c[k])
cut(c['come']+.42);cut(LOOP)
nzz=lambda d:rng.standard_normal(int(d*sr))
def gasp(t,d=.36,g=.24,p=-.1):add(t,breath(d),g,p)
def out(t,d=.3,g=.09):add(t,bp(nzz(d),250,1300)*np.hanning(int(d*sr)),g,.1)
def bub(t,g=.05,p=0.):add(t,drop(360+rng.random()*460),g,p)
def cloth(t,d=.3,g=.3,p=0.):add(t,bp(nzz(d),600,4200)*np.hanning(int(d*sr)),g,p)
def squish(t,g=.3,p=0.):n=int(.22*sr);add(t,bp(nzz(.22),180,1100)*np.exp(-np.arange(n)/sr*16),g,p);add(t+.02,drop(230),g*.35,p)
def rush(a,b,g=.3,l=180,h=1500):
    d=b-a;x=bp(nzz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*5,(d-k)*6))*(.7+.3*np.sin(2*np.pi*1.7*k)),g)
def wood(t,g=.4,p=0.):add(t,snap(),g,p);add(t,thud(),g*.6,p)
def beat(t,g=.2):add(t,thud(),g);add(t+.17,thud(),g*.55)
def pants(a,b,f=1.9,g=.24):
    for t in np.arange(a,b-.2,1/f):gasp(t,.26,g);out(t+.26,.22,g*.4)
def alarm(t,n=3):
    for i in range(n):add(t+i*.14,beep(620-40*i,.07),.07,-.4)
# hook: she straightens up and gasps, the number drops
cloth(.02,.34,.6,.1);wood(.05,.5,.2);gasp(.24,.5,.5)
for i in range(5):add(.10+i*.075,beep(900-70*i,.05),.06,-.5)
add(c['fills'],breath(1.7),.42);rush(c['fills'],c['why']-.5,.16,300,2200)
for j in range(22):bub(c['fills']+.1+j*.10,.045,rng.uniform(-.6,.6))
pants(c['why']+.02,c['baby'],1.9,.30);alarm(c['why']+.3,2)
for t in(c['baby']+.1,c['baby']+1.0):add(t,bp(nzz(.55),700,2200)*np.hanning(int(.55*sr)),.10,.2)
cloth(c['baby']+.05,.5,.16)
pants(c['morn']+.05,c['sounds'],1.6,.26);wood(c['morn']+.4,.18,.4);alarm(c['cant']+.3,2)
add(c['sounds']+.16,thud(),.4,-.3);add(c['sounds']+.74,thud(),.32,.3)
for t in(c['sounds']+.05,c['sounds']+.95):add(t,breath(.5),.24,0);out(t+.45,.35,.14)
add(c['xr'],servo(.35),.10);add(c['xr']+.10,snap(),.5);wood(c['xr']+.02,.3);add(c['xr']+.55,snap(),.4,.4)
add(c['fine'],thud(),.35);alarm(c['fine']+.15,3)
add(c['air']+.05,breath(.9),.26);[bub(c['air']+.1+j*.12,.045,rng.uniform(-.5,.5)) for j in range(8)]
# down into the sac
add(c['come'],whoosh(.9,200,2600),.5);rush(c['come']+.3,c['open']+.1,.34,220,2200);add(c['open']-.05,thud(),.4)
[bub(c['come']+.4+j*.11,.05,rng.uniform(-.6,.6)) for j in range(9)]
add(c['open']+.05,breath(.5),.18);add(c['dry'],drop(300),.18);x=c['dry']+.20;add(x-.04,whoosh(.14,900,6000),.4);add(x+.03,snap(),.6)
[bub(c['full']+j*.055,.055,rng.uniform(-.6,.6)) for j in range(18)]
# the shop
[wood(c['shop']+.02+i*.06,.42,(-.3,.3)[i%2]) for i in range(4)];[add(c['shop']+.2+j*.032,key(),.45,rng.uniform(-.6,.6)) for j in range(28)];add(c['shop']+.34,snap(),.5,.2)
t=c['door'];add(t,bp(nzz(.35),300,1100)*np.hanning(int(.35*sr))*(1+.6*np.sign(np.sin(2*np.pi*38*T(.35)))),.30);wood(c['wide']+.20,.6);wood(c['wide']+.40,.22);wood(c['wide']+.58,.10)
add(c['look'],whoosh(.45,200,1500),.25);add(c['cust']+.1,bp(nzz(.8),180,600)*np.hanning(int(.8*sr)),.22)
# busy road next door, then nothing
add(c['blood']-.05,whoosh(.4,300,3500),.45);rush(c['blood'],c['road']+.12,.52,180,1700)
[squish(c['blood']+.15+j*.09,.13,rng.uniform(-.6,.6)) for j in range(12)];[bub(c['blood']+.2+j*.08,.06,rng.uniform(-.5,.5)) for j in range(13)];beat(c['blood']+.1,.35);beat(c['blood']+.75,.35)
add(c['road']-.03,whoosh(.4,300,3500,0),.45);add(c['road']+.30,thud(),.35);add(c['road']+.35,bp(nzz(1.),250,700)*np.hanning(int(1.*sr)),.20)
rush(c['back'],c['clot']+.05,.30,200,2000);[add(c['back']+.05+i*.15,key(),.4) for i in range(5)]
def slam(z,g=1.):add(z,thud(),g);add(z,snap(),g*.6);squish(z+.01,g*.7);add(z+.02,rev(thud(),.7,.5),g*.45)
slam(c['clot']+.03);[beat(t,.30) for t in(c['clot']+.45,c['clot']+1.05)];[squish(c['clot']+.3+j*.17,.12,rng.uniform(-.3,.3)) for j in range(6)]
[add(c['waits']+.1+j*.07,key(),.22,rng.uniform(-.6,.6)) for j in range(13)];add(c['waits']+.1,thud(),.2)
add(c['outb'],bp(nzz(1.),250,1500)*np.hanning(int(1.*sr)),.42);[bub(c['outb']+j*.05,.05,rng.uniform(-.5,.5)) for j in range(18)]
# the wrong answer, the clue
cloth(c['clear']+.02,.12,.3);wood(c['clear']+.10,.4);x=c['isnt']+.12
for d in(0,.16):add(x+d,whoosh(.16,900,6000),.45);add(x+d+.06,snap(),.8)
add(c['clue'],snap(),.7);add(c['clue'],thud(),.5);add(c['clue']+.08,servo(.5),.05)
pants(c['low'],c['xcant'],1.9,.26);alarm(c['low']+.2,4)
add(c['xcant'],snap(),.45);[add(c['xcant']+.25+.2*i,drop(260+60*i),.28,(-.4,.3,0)[i]) for i in range(3)]
slam(c['think']+.04,.75);rush(c['pe'],c['work'],.22);[beat(t,.26) for t in(c['pe']+.35,c['pe']+.85)]
[(add(c['work']+.16+.30*i,whoosh(.14,700,4000),.25),add(c['work']+.27+.30*i,snap(),.55,-.2),add(c['work']+.27+.30*i,servo(.2),.07)) for i in range(3)]
for t in(c['test']+.08,c['scan']+.05):add(t,servo(.28),.10);add(t,bp(nzz(.3),400,2500)*np.hanning(int(.3*sr)),.35);wood(t+.28,.35)
d=c['isclot']-c['scan']-.2;k=T(d);add(c['scan']+.2,bp(nzz(d),200,800)*(.6+.4*np.sign(np.sin(2*np.pi*9*k)))*np.minimum(1,np.minimum(k,d-k)*8),.24)
add(c['isclot'],servo(.22),.09);add(c['isclot']+.24,snap(),.6);add(c['isclot']+.26,thud(),.55)
rush(c['thin'],c['end'],.24);add(c['thin']+.02,hiss(.35),.10,-.3);[bub(c['thin']+.05+j*.032,.06,rng.uniform(-.5,.5)) for j in range(20)]
[add(c['end']+.05+j*.05,key(),.30,rng.uniform(-.6,.6)) for j in range(14)];wood(c['end']+.04,.3)
add(c['eroad']-.02,whoosh(.4,200,1800),.32);add(c['eroad']+.15,bp(nzz(.8),250,700)*np.hanning(int(.8*sr)),.24)
rush(c['go'],c['what']+.12,.36,200,2200);add(c['go']-.05,whoosh(.6,250,2600),.35);slam(c['what']+.13,.9);beat(c['what']+.5,.25)
cloth(LOOP+.05,.25,.2);out(LOOP+.1,.25,.06)
done('/home/claude/px/vid/emptyroad/mix.wav',((c['come']+.3,c['waits']),(c['thin'],c['end']),(c['go'],LOOP)))
