import os;os.chdir('/home/claude/px')
import sndlib as L;L.load('psacalendar','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;LOOP=D-.36
for k in('man','come','cells','canc','inf','big','bike','four','mild','treat','weeks','two','then','uro','mri','pic','need','hard','last'):cut(c[k])
nz=lambda d:rng.standard_normal(int(d*sr))
def paper(t,d=.22,g=.5,p=0.):add(t,bp(nz(d),1200,7500)*np.hanning(int(d*sr)),g,p)
def slap(t,g=.7,p=0.):add(t,thud(),g,p);add(t,snap(),g*.7,p)
def bub(t,g=.05,p=0.):add(t,drop(420+rng.random()*520),g,p)
def rush(a,b,g=.2,l=180,h=1300):
    d=b-a;x=bp(nz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*5,(d-k)*6))*(.72+.28*np.sin(2*np.pi*1.4*k)),g)
def scrape(t,d,g=.3,p=0.):add(t,bp(nz(d),400,2600)*np.hanning(int(d*sr))*(.7+.3*np.sign(np.sin(2*np.pi*38*np.arange(int(d*sr))/sr))),g,p)
def metal(t,g=.25,p=0.):
    q=T(.16);add(t,sum(np.sin(2*np.pi*f*q)*np.exp(-q*(34+i*9)) for i,f in enumerate((2130,3370,5210)))/3+.5*bp(nz(.16),3000,9000)*np.exp(-q*60),g,p)
def rise(t,n=9,g=.14,p=0.,dt=.024):[add(t+i*dt,key(),g+.012*i,p) for i in range(n)]
# hook: paper slides in, slaps down, the bar shoots up; hand turns the page, tray is pushed away
paper(0,.20,.8,-.4);slap(.17,.9,-.2);rise(.26,9,.30,-.1);add(.44,thud(),.6);add(.45,beep(440,.10),.09)
paper(c['why']+.15,.4,.14,.4);paper(c['cal']-.02,.42,.75,.1);add(c['cal']+.44,snap(),.5,.1);add(c['cal']+.46,thud(),.25)
add(c['ndl']+.16,thud(),.35,.3);scrape(c['ndl']+.20,.42,.45,.4);[metal(c['ndl']+.24+i*.09,.16,.4) for i in range(4)];metal(c['ndl']+.60,.30,.6)
# him
add(c['man']+.15,breath(.6),.12);add(c['sure']+.05,breath(.7),.22);add(c['sure']+.75,bp(nz(.4),250,1200)*np.hanning(int(.4*sr)),.08)
# dive into the gland
add(c['come']+.05,whoosh(.9,160,2600),.45);add(c['cells']-.25,whoosh(.4,300,3200),.35)
[bub(c['cells']+.05+i*.10,.055+.01*(i%3),rng.uniform(-.5,.5)) for i in range(24)]
rush(c['most'],c['canc'],.10);add(c['leak']-.05,whoosh(.5,200,1500),.18);[bub(c['leak']+.1+i*.13,.075,rng.uniform(-.4,.4)) for i in range(9)]
rise(c['num']+.02,12,.22);add(c['num']+.34,thud(),.5);[bub(c['what']+.1+i*.11,.06,rng.uniform(-.5,.5)) for i in range(12)]
# four stories
rush(c['canc'],c['mild'],.17)
for a,b in(('canc','inf'),('inf','big'),('big','bike'),('bike','four')):
    d=c[b]-c[a];t0=c['grow']-.15 if a=='big' else c[a]+.25;rise(t0,14,.20,0,.045);add(t0+.66,thud(),.42);[bub(c[a]+.08+i*d/13,.07,rng.uniform(-.6,.6)) for i in range(12)]
for i in range(4):add(c['canc']+.05+i*.2,bp(nz(.14),150,700)*np.hanning(int(.14*sr)),.28,-.3)
for i in range(11):add(c['inf']+.05+i*.13,bp(nz(.05),1500,5200)*np.hanning(int(.05*sr)),.20,rng.uniform(-.7,.7))
add(c['grow']-.7,bp(nz(1.2),90,420)*np.linspace(.2,1,int(1.2*sr))*np.minimum(1,(1.2-T(1.2))*8),.55)
d=c['four']-c['bike'];add(c['bike'],bp(nz(d),500,3800)*np.minimum(1,np.minimum(T(d)*8,(d-T(d))*8)),.11);[add(t,key(),.20,.2) for t in np.arange(c['bike']+.03,c['four']-.05,.062)]
for i in range(4):slap(c['four']+.05+i*.06,.32,(-.4,.4)[i%2])
add(c['one'],thud(),.55);[add(c['cant']+i/9,beep(520,.05),.05,(-.4,.4)[i%2]) for i in range(12)]
# mildly raised, smooth, no needle
[add(c['mild']+.1+i*.26,key(),.35) for i in range(5)];add(c['smooth']+.22,hiss(.7),.10);add(c['smooth']+.58,snap(),.6)
metal(c['dont']+.02,.18,.6);scrape(c['dont'],.32,.16,.6);add(c['dont']+.12,snap(),.55)
for k in(0,.16):add(c['dont']+.74+k,whoosh(.16,900,6000),.45);add(c['dont']+.80+k,snap(),.8)
add(c['dont']+.98,whoosh(.35,500,4000,0),.22,.6)
# waiting
[add(c['treat']+.08+i*.055,key(),.22,rng.uniform(-.6,.6)) for i in range(18)];[bub(c['treat']+.35+i*.07,.06,rng.uniform(-.6,.6)) for i in range(16)];rush(c['treat'],c['weeks'],.14)
for i in range(5):paper(c['weeks']+.11+i*.185,.17,.55,(-.2,.2)[i%2]);add(c['weeks']+.24+i*.185,snap(),.32)
for a in(.14,.34):add(c['two']+a,snap(),.8,-.1);add(c['two']+a+.01,bp(nz(.09),1500,6500)*np.hanning(int(.09*sr)),.4,-.1)
add(c['two']+.05,key(),.3,.3);[add(c['two']+.45+i*.075,key(),.16-.02*i,.3) for i in range(6)]
metal(c['then']+.05,.14,-.3);metal(c['then']+.10,.14,.3);[bub(c['then']+.30+i*.045,.08,-.4) for i in range(9)];add(c['then']+.72,snap(),.45,-.3)
add(c['still']+.12,thud(),.7);[add(c['still']+.1+i*.28,beep(400,.11),.08) for i in range(2)]
# door, scanner, picture, needle
[add(c['uro']+.06+i*.24,thud(),.26,-.3+.12*i) for i in range(5)];add(c['uro']+.28,snap(),.4,.4);add(c['uro']+.36,bp(nz(.4),300,1100)*np.hanning(int(.4*sr)),.16,.4)
d=c['pic']-c['mri'];k=T(d);add(c['mri'],bp(nz(d),200,900)*(.55+.45*np.sign(np.sin(2*np.pi*11*k)))*np.minimum(1,np.minimum(k,d-k)*8),.30);add(c['mri'],servo(d*.8),.05)
add(c['pic'],hiss(.36),.12);[add(c['pic']+.42+i*.12,beep(620,.05),.07) for i in range(2)];add(c['pic']+.60,thud(),.5)
add(c['need']+.02,beep(620,.07),.08);scrape(c['need']+.16,.40,.20,.1);metal(c['need']+.18,.14,.1);add(c['need']+.58,snap(),.6)
# hard gland, referral
for i in range(5):add(c['hard']+.08+i*.07,thud(),.18+.03*i);add(c['hard']+.09+i*.07,snap(),.18)
[add(c['hard']+.7+i*.38,thud(),.28) for i in range(2)];slap(c['refer']+.02,.95);[add(c['refer']+.05+i*.25,beep(440,.10),.07) for i in range(2)]
# the question, twice
slap(c['last']+.05,.35);paper(c['ask'],.24,.75,.4);slap(c['ask']+.22,.85,.1);[add(c['ask']+.3+i*.07,key(),.24) for i in range(8)]
paper(LOOP,.34,.55,-.2);paper(LOOP+.02,.32,.45,.4)
done('/home/claude/px/vid/psacalendar/mix.wav',((c['come'],c['mild']),(c['treat'],c['weeks'])))
