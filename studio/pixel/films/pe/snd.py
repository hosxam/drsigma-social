import sndlib as L;L.load('pe','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;LOOP=D-.62;CTEND=c['susp']+.62
for k in('why','op','deep','slow','mon','stood','snapc','come','pipes','now','air','so1','noth','clear','xr','dont','think','risk','scan','start','last','never'):cut(c[k])
cut(CTEND);cut(LOOP)
nzz=lambda d:rng.standard_normal(int(d*sr))
def gasp(t,d=.36,g=.24,p=-.1):add(t,breath(d),g,p)
def out(t,d=.3,g=.09):add(t,bp(nzz(d),250,1300)*np.hanning(int(d*sr)),g,.1)
def beat(t,g=.2):add(t,thud(),g);add(t+.17,thud(),g*.55)
def bub(t,g=.05,p=0.):add(t,drop(360+rng.random()*460),g,p)
def cloth(t,d=.3,g=.3,p=0.):add(t,bp(nzz(d),600,4200)*np.hanning(int(d*sr)),g,p)
def squish(t,g=.3,p=0.):n=int(.22*sr);add(t,bp(nzz(.22),180,1100)*np.exp(-np.arange(n)/sr*16),g,p);add(t+.02,drop(230),g*.35,p)
def page(t,g=.35):add(t,bp(nzz(.09),1500,7000)*np.hanning(int(.09*sr)),g,.4);add(t+.08,snap(),g*.6,.4)
def rush(a,b,g=.3,l=180,h=1500):
    d=b-a;x=bp(nzz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*5,(d-k)*6))*(.7+.3*np.sin(2*np.pi*1.7*k)),g)
# hook
cloth(.05,.32,.55,-.2);add(.10,thud(),.45,-.2);gasp(.26,.40,.42);gasp(.80,.34,.30)
for i in range(5):add(.40+i*.17,beep(820-70*i,.08),.06,-.4)
for t in np.arange(c['why']+.05,c['op']-.25,.62):gasp(t,.34,.26);out(t+.34)
for i in range(3):page(c['thu']-.55+i*.19)
# operation, bed
add(c['op'],thud(),.4);add(c['op']+.03,servo(.5),.05);cloth(c['op']+.1,.4,.2)
for i in range(4):add(c['op']+.25+i*.28,beep(700,.05),.03,.4)
add(c['bed']+.02,snap(),.5);cloth(c['bed']+.1,.35,.2)
for i in range(3):page(c['bed']+.12+i*.30)
add(c['deep']+.15,whoosh(.6,200,1800),.30)
for t in(c['slow']+.05,c['slow']+.55,c['slow']+1.2):beat(t,.30-.09*(t-c['slow']))
for j in range(9):bub(c['slow']+.05+.13*j*(1+.10*j),.05,rng.uniform(-.4,.4))
for j in range(7):squish(c['setc']-.1+j*.13,.14+.02*j,-.3)
add(c['setc']+.65,thud(),.45,-.3)
# Monday, then she stands
page(c['mon']);[add(t,thud(),.22) for t in np.arange(c['mon']+.25,c['stood']-.1,.48)]
cloth(c['stood']+.03,.5,.45);add(c['stood']+.45,thud(),.35);[page(c['stood']+i*.13,.25) for i in range(3)]
# it tears off
rush(c['snapc'],c['come'],.20);add(c['snap']-.02,snap(),.9,-.2);squish(c['snap'],.6,-.2);add(c['snap'],thud(),.6);[bub(c['snap']+.06+j*.05,.07,rng.uniform(-.5,.5)) for j in range(9)]
# the ride
rush(c['come'],c['heart']+.1,.42,200,1900);add(c['leg']-.05,whoosh(.7,250,2600),.35);add(c['belly']-.1,whoosh(.7,200,1900),.32)
[bub(c['come']+.1+j*.17,.05,rng.uniform(-.6,.6)) for j in range(14)]
rush(c['heart'],c['pipes'],.22,150,900)
for t in np.arange(c['heart']+.05,c['pipes'],.588):beat(t,.62)
squish(c['heart']+.85,.35);squish(c['outc']+.25,.35);add(c['pipes']-.35,whoosh(.5,250,3000),.35)
rush(c['pipes'],c['stops'],.45,240,2400)
for i,x in enumerate(np.linspace(.35,.93,4)):add(c['pipes']+x*(c['stops']-c['pipes'])-.15,whoosh(.32,300,1800+500*i),.24+.05*i,(-.5,.5)[i%2])
z=c['stops'];add(z,thud(),1.0);add(z,snap(),.7);squish(z+.01,.75);add(z+.02,rev(thud(),.7,.5),.5);[add(z+.12+j*.06,thud(),.10) for j in range(6)]
# lung
gasp(c['now']+.15,.7,.12);add(c['now']+.1,bp(nzz(.8),150,600)*np.linspace(1,0,int(.8*sr))**1.5,.3,-.3)
for t in(c['air']-.05,c['air']+1.35):add(t,breath(.75),.26);out(t+.75,.6,.10)
[bub(c['air']+.1+j*.12,.04,rng.uniform(-.6,.6)) for j in range(13)]
add(c['nob']+.35,thud(),.45);[add(t,thud(),.22) for t in np.arange(c['nob']+.6,c['so1']-.1,.42)]
for t in np.arange(c['so1']-.02,c['noth']-.2,.52):gasp(t,.30,.32);out(t+.28,.24,.11)
[add(c['noth']+.08+j*.07,key(),.30,rng.uniform(-.6,.6)) for j in range(11)];[bub(c['noth']+.1+j*.11,.04) for j in range(7)]
# stethoscope, film
add(c['clear']+.38,thud(),.35);add(c['clear']+1.3,thud(),.28)
for t in np.arange(c['clear']+.35,c['xr']-.4,.9):add(t,breath(.5),.20,.2);out(t+.5,.35,.12)
add(c['xr']+.02,servo(.42),.10);add(c['xr']+.44,snap(),.5)
for t in(c['isnt']+.05,c['isnt']+.35):add(t,beep(420,.14),.09,-.3)
add(c['clue'],snap(),.6);add(c['clue']+.02,thud(),.4)
gasp(c['dont']+.05,.3,.14);x=c['chest']+.42
for d in(0,.16):add(x+d,whoosh(.16,900,6000),.45);add(x+d+.06,snap(),.8)
add(c['think']+.03,thud(),.8);squish(c['think']+.05,.4)
add(c['risk']+.05,servo(.12),.05);[(add(c['risk']+.18+i*.10,snap(),.45,-.2),add(c['risk']+.20+i*.10,key(),.4,-.2)) for i in range(4)]
# scanner
d=CTEND-c['scan'];k=T(d);add(c['scan'],bp(nzz(d),200,800)*(.6+.4*np.sign(np.sin(2*np.pi*9*k)))*np.minimum(1,np.minimum(k,d-k)*8),.28);add(c['scan']+.36,snap(),.5);add(c['scan']+.7,beep(520,.09),.08);add(c['scan']+.85,beep(520,.09),.08)
for t in np.arange(CTEND+.05,c['start']-.3,.6):gasp(t,.32,.16);out(t+.32,.24,.06)
for t in(CTEND+.25,c['bleed']+.35):add(t,snap(),.5,-.4)
for t in np.arange(CTEND+.1,c['last']-.1,.5):add(t,key(),.22,.4)
# blood thinner
cloth(c['start']+.02,.3,.12);add(c['start']+.05,hiss(.35),.10,-.4);rush(c['start']+.1,c['last'],.16)
[bub(c['start']+.2+j*.055,.055,-.5+j*.03) for j in range(24)];[add(c['start']+.75+j*.05,key(),.4) for j in range(12)]
# Monday again, the whole road
page(c['last']);[add(t,thud(),.22) for t in np.arange(c['last']+.2,c['never']-.1,.48)]
add(c['never']+.02,whoosh(1.1,180,2600),.45);rush(c['never'],c['never']+1.1,.22);add(c['never']+1.08,thud(),.7)
for t in np.arange(c['never']+1.5,LOOP,.6):beat(t,.2)
add(LOOP+.05,breath(.5),.10)
done('/home/claude/px/vid/pe/mix.wav',((c['slow'],c['mon']),(c['snapc'],c['now']),(c['start'],c['last'])))
