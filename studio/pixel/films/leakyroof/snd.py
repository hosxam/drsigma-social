import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('leakyroof','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
_rv=rev
def rev(a,d=.5,m=.25):n=int(d*sr);return _rv(np.pad(a,(0,(len(a)+n)%2)),d,m)
c=C;LOOP=D-.62;HIT=.36
for k in('sun','why','nos','clear','bend','salt','up','crack','hole','men','dont','catch','look','eyes','ear','drum','ct','hour','call','his','skull'):cut(c[k])
cut(c['run']+.75);cut(LOOP)
nz=lambda d,l,h:bp(rng.standard_normal(int(d*sr)),l,h)
def plip(t,g=.4,p=0.,f=620):add(t,rev(drop(f+rng.random()*160),.35,.3),g,p);add(t,nz(.05,1500,7000)*np.exp(-T(.05)*80),g*.5,p)
def bubs(a,b,rate,g=.05):
    q=a
    while q<b:add(q,drop(300+rng.random()*420),g*(.6+.8*rng.random()),rng.uniform(-.6,.6));q+=(.5+rng.random())/rate
def rush(a,b,g=.3,l=180,h=1500):d=b-a;q=T(d);add(a,nz(d,l,h)*np.minimum(1,np.minimum(q*5,(d-q)*6))*(.75+.25*np.sin(2*np.pi*1.7*q)),g)
def squish(t,g=.3,p=0.):add(t,nz(.24,170,1100)*np.exp(-T(.24)*14),g,p);add(t+.02,drop(210),g*.3,p)
def cloth(t,d=.3,g=.25,p=0.):add(t,nz(d,600,4200)*np.hanning(int(d*sr)),g,p)
def crossout(t,g=1.):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45*g);add(t+d+.06,snap(),.8*g)
def shell(t,g=1.):add(t,rev(bp(rng.standard_normal(4800),500,2600)*np.exp(-T(.1)*60),.3,.3),.8*g);plip(t,.75*g)
def drips(a,b,per,off=0.,g=.10,p=.15):
    n=int(np.ceil(a/per))
    while n*per+off<b:
        if n*per+off>a:add(n*per+off,drop(780+rng.random()*200),g,p)
        n+=1
def birds(a,b,g=.012):
    q=a+.2
    while q<b:
        for i in range(int(rng.integers(2,5))):t_=T(.07);add(q+i*.10,np.sin(2*np.pi*(3400+rng.random()*900+2600*t_*(-1)**i)*t_)*np.hanning(len(t_)),g,rng.choice([-.6,.6]))
        q+=.9+rng.random()*.8
# courtyard
birds(0,c['sun']);birds(c['bend'],c['salt'],.010);birds(LOOP,D-.1)
add(0,whoosh(.34,600,3600),.16);shell(HIT,1.1);shell(HIT+.95,.9)
add(c['sun']+.1,breath(.6),.16);add(c['sun']+.85,nz(.32,900,5200)*np.hanning(int(.32*sr)),.16)      # a sniff
drips(c['sun'],c['why'],.8,.4);drips(c['why'],c['nos'],.7,.32);drips(c['clear'],c['bend'],.72,.2,.22)
add(c['nos']+.06,thud(),.35);crossout(c['nos']+.36);add(c['nst']+.06,thud(),.35);crossout(c['nst']+.36)
add(c['one'],rev(snap(),.3,.4),.5);bubs(c['clear'],c['bend'],3,.04)
cloth(c['bend']+.02,.45,.34);add(c['bend']+.40,thud(),.5);[add(c['bend']+.75+i*.22,cloth and nz(.09,1200,5200)*np.hanning(int(.09*sr)),.22,.2) for i in range(4)]
for n in range(20):
    q=n*.62+.62
    if c['bend']<q<c['fast']:plip(q,.32,.2)
q=c['fast']+.05
while q<c['salt']-.05:plip(q,.34,.25,700);q+=.17
add(c['salt']+.1,squish and nz(.3,300,1500)*np.hanning(int(.3*sr)),.10);add(c['salt']+.45,whoosh(.25,500,4200),.28,.3)
for i in range(10):add(c['salt']+.6+i*.06,nz(.03,3500,9000)*np.exp(-T(.03)*140),.22,rng.uniform(-.2,.6))
# up the nose
rush(c['up']+.05,c['thin'],.34,150,1300);add(c['up']+.2,whoosh(1.2,150,1800),.35);bubs(c['up'],c['thin'],6,.03)
add(c['thin'],rev(snap(),.5,.5),.8);add(c['thin']+.12,rev(snap(),.5,.5),.5)
add(c['brain'],whoosh(.9,120,1500),.36);rush(c['brain']+.5,c['fell'],.13,120,700);bubs(c['floa'],c['sheet'],12,.06);add(c['floa'],whoosh(.6,200,1800),.18)
add(c['sheet'],cloth and nz(.5,300,2600)*np.hanning(int(.5*sr)),.34);add(c['sheet']+.35,thud(),.6)
# the fall
add(c['fell'],whoosh(.75,250,4200),.55);
for i in range(12):add(c['fell']+.02+i*.055,key(),.22,-.4)
q=c['crack']-.12;add(q,thud(),1.);add(q,rev(nz(.2,120,1400)*np.exp(-T(.2)*24),.6,.5),1.0);add(q+.02,snap(),.9)
for i in range(9):add(c['snap']+i*.021,snap(),.85-.07*i,rng.uniform(-.3,.3))
add(c['snap'],rev(thud(),.6,.6),1.1);add(c['tor2']-.12,nz(.34,700,5200)*np.hanning(int(.34*sr))*(.6+.4*np.sin(2*np.pi*46*T(.34))),.6);add(c['tor2'],thud(),.5)
add(c['tore']+.05,servo(.16),.10,-.5);add(c['tore']+.22,snap(),.4,-.5)
rush(c['tor2']+.12,c['run']+.75,.50,260,2800);bubs(c['tor2']+.2,c['run']+.75,18,.07);rush(c['run']+.75,c['hole'],.26,300,2400);bubs(c['run']+.75,c['hole'],10,.05);drips(c['run']+1.6,c['hole'],.55,.3,.22)
rush(c['hole'],c['men'],.36,260,2600);bubs(c['hole'],c['men'],12,.06)
for i in range(12):squish(c['germ']+.05+i*.10,.10+.01*i,rng.uniform(-.5,.5))
q=T(c['dont']-c['men']-.1);add(c['men'],rev(bp(rng.standard_normal(len(q)),60,380)*np.minimum(1,q*1.2)*np.minimum(1,(q[-1]-q)*8),.5,.4)[:N],.55)
for q in np.arange(c['men']+.1,c['dont']-.1,.55):add(q,thud(),.38);add(q+.2,thud(),.2)
# what to do
cloth(c['dont']+.05,.4,.32,.4);add(c['dont']+.12,thud(),.45);crossout(c['no']);cloth(c['no']+.05,.4,.26,.4)
add(c['catch']+.02,whoosh(.3,300,3000),.3,.4)
q=c['catch']+.36
while q<c['look']-.05:plip(q,.34,.1,520+260*(q-c['catch']));q+=1/6.3
for i in range(3):add(c['look']+.05+i*.12,whoosh(.18,700,4200),.24,.4);add(c['look']+.24+i*.12,thud(),.42)
add(c['look']+.5,whoosh(.6,250,1500),.2)
for k in('eyes','ear','drum'):add(c[k]+.04,rev(thud(),.4,.4),.75);add(c[k]+.05,snap(),.5)
rush(c['drum']+.1,c['ct']-.05,.14,80,380)
a=c['ct'];d=c['hour']-a-.02;q=T(d);add(a+.02,nz(d,200,1100)*np.minimum(1,np.minimum(q*4,(d-q)*5))*(.65+.35*np.sin(2*np.pi*8*q)),.34);add(a+.05,servo(1.0),.09)
add(c['hour'],whoosh(.35,500,4200),.35)
for i in range(10):add(c['hour']+.08+i*.09,key(),.42,.5)
add(c['hour']+.40,rev(snap(),.3,.4),.7);add(c['hour']+.97,thud(),.6,.4)
for j in range(2):
    for i in range(14):add(c['call']+.20+j*.38+i*.021,nz(.018,110,520)*np.hanning(int(.018*sr)),.75)
add(c['call']+.95,rev(snap(),.3,.3),.8);add(c['call']+.98,thud(),.5)
drips(c['his'],c['skull'],.7,.32);add(c['his']+.15,breath(.6),.14)
add(c['skull']+.05,whoosh(.5,200,2600),.42);squish(c['skull']+.1,.4);rush(c['skull']+.2,LOOP,.30,250,2200);bubs(c['skull']+.2,LOOP,12,.06);drips(c['skull']+.3,LOOP,.5,.3,.2)
q=D+HIT-.95;shell(q,.9)
done('/home/claude/px/vid/leakyroof/mix.wav',((c['brain'],c['fell']),(c['tor2'],c['men'])))
