import sndlib as L;L.load('secondcoffee','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;SC=F.SC;HIT=SC.THIT;U=rng.uniform
for k in('ten','works','why','slept','go','clot','cells','then','woke','so','follow','rough','notb','called','see','risk','today','sne','chk','med','good'):cut(c[k])
nz=lambda d:rng.standard_normal(int(d*sr))
def cloth(t,d=.4,g=.3,p=0.):add(t,bp(nz(d),300,3200)*np.hanning(int(d*sr))*(.75+.25*np.sin(T(d)*2*np.pi*17)),g,p)
def whump(t,g=.6):add(t,thud(),g);add(t,bp(nz(.25),60,300)*np.exp(-T(.25)*14),g)
def beat(t,g=.25):add(t,thud(),g);add(t+.17,thud(),g*.55)
def bub(t,g=.05,p=0.):add(t,drop(340+rng.random()*420),g,p)
def squish(t,g=.3,p=0.):n=int(.22*sr);add(t,bp(nz(.22),180,1100)*np.exp(-np.arange(n)/sr*16),g,p);add(t+.02,drop(230),g*.35,p)
def rush(a,b,g=.3,l=180,h=1500):d=b-a;x=bp(nz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*6,(d-k)*8))*(.7+.3*np.sin(2*np.pi*1.7*k)),g)
def crack(t,g=.8):
    add(t,snap(),g);[add(t+.012*i*(1+i*.3),snap(),g*.5*(1-i/8),U(-.5,.5)) for i in range(7)]
def office(a,b,g=.05):                                         # air, far keyboard
    d=b-a;k=T(d);add(a,bp(nz(d),180,900)*np.minimum(1,np.minimum(k*6,(d-k)*6)),g);t=a+.1
    while t<b-.1:add(t,key(),.05,.6);t+=U(.09,.3)
def hollow(d=.12,f=420):t=T(d);return (np.sin(2*np.pi*(f*t-900*t*t))*np.exp(-t*42)+.5*bp(rng.standard_normal(len(t)),900,4200)*np.exp(-t*70))
def crick(d=.09):t=T(d);return bp(rng.standard_normal(len(t)),1500,6500)*np.exp(-t*50)*(.6+.4*np.sign(np.sin(2*np.pi*70*t)))
def tock(t,g=.4,p=0.):x=T(.05);add(t,bp(nz(.05),900,3600)*np.exp(-x*150),g,p);add(t,thud(),g*.25,p)
# the cup slips, falls, bursts
office(0,c['ten'],.05);add(.03,crick(),.45,-.2);add(.07,whoosh(.42,250,2600),.55)
add(HIT,hollow(),.95);add(HIT,thud(),.9);add(HIT+.005,bp(nz(.42),350,5200)*np.exp(-T(.42)*9),.75);squish(HIT+.02,.7);add(HIT+.13,hollow(.1,520),.40,.2);add(HIT+.26,hollow(.08,600),.22,.3)
for i in range(22):add(HIT+.08+i*.022+U(0,.02),drop(U(500,1100)),.06*(1-i/26),U(-.7,.7))
cloth(.30,.45,.35,-.3)
# ten minutes
for i,t in enumerate(np.linspace(c['ten']+.14,c['works']-.16,11)):tock(t,.55,(-.2,.2)[i%2])
add(c['ten']+.02,whoosh(.22,400,3000),.3)
# fingers
for i in range(5):add(c['works']+.16+i*.145,crick(.05),.30,-.4+.2*i);cloth(c['works']+.14+i*.145,.12,.14)
cloth(c['works']+1.0,.35,.35);office(c['works'],c['go'],.045);cloth(c['why']+.05,.42,.40)
for t in np.arange(c['why']+.6,c['slept']-.1,.45):cloth(t,.2,.16)
cloth(c['slept']+.1,.3,.12)
# up the arm
rush(c['go'],c['clot'],.24,200,2200);add(c['go']+.05,whoosh(1.2,220,3400),.42)
for i in range(16):add(c['go']+.08+i*.075,key(),.10+.012*i,-.6+.08*i)
whump(c['clot']-.30,.4)
# the clot rides in and jams
rush(c['clot'],c['land']+.1,.36,180,2000);[bub(c['clot']+.1+i*.12,.06,U(-.6,.6)) for i in range(8)];beat(c['clot']+.25,.32)
z=c['land']+.10;whump(z,1.);squish(z+.01,.8);add(z,snap(),.6);add(z+.02,rev(thud(),.7,.5),.4)
add(z+.10,bp(nz(1.2),150,1100)*np.linspace(1,0,int(1.2*sr))**1.7,.36);add(c['arm'],tone_(92,.6)*0+bp(nz(.6),90,300)*np.hanning(int(.6*sr)),.3)
# cells: crackle that dies away, then slow breath
t=c['cells']
while t<c['notd']-.2:
    k=1-(t-c['cells'])/(c['notd']-c['cells']);add(t,snap(),.24*k,U(-.6,.6));add(t+.01,key(),.2*k,U(-.6,.6));t+=.05+.16*(1-k)**1.3
add(c['notd']-.35,rev(thud(),.8,.5),.35)
for i,t in enumerate((c['notd']+.05,c['just']+.05)):add(t,breath(.75),.16)
for t in np.arange(c['notd'],c['then']-.1,.92):beat(t,.16)
# it breaks
for i in range(12):add(c['then']+.12+i*.045,snap(),.08+.02*i,U(-.3,.3))
crack(c['broke'],1.);whump(c['broke'],.6);squish(c['broke']+.03,.6);rush(c['broke']+.05,c['woke'],.44,220,2500);[bub(c['broke']+.1+j*.06,.07,U(-.6,.6)) for j in range(20)];beat(c['blood'],.4);beat(c['blood']+.55,.35)
add(c['woke']+.05,whoosh(.35,400,4200),.4)
for i in range(5):add(c['woke']+.24+i*.085,crick(.05),.30,-.3+.15*i)
[add(c['woke']+.2+i*.05,snap(),.10,U(-.5,.5)) for i in range(12)]
cloth(c['so']+.1,.25,.14);whump(c['so']+.40,.3)
# rewind
r_=whoosh(.9,250,3600);add(c['follow'],r_[::-1],.45);rush(c['follow'],c['rough'],.22,160,1500)
for i in range(30):add(c['follow']+.05+i*.075,key(),.13,(-.3,.3)[i%2])
add(c['down']-.05,whoosh(.9,180,1900,0),.5);[beat(t,.26) for t in np.arange(c['follow']+.2,c['rough']-.1,.72)]
add(c['two']-.02,whoosh(.32,400,3200),.32,-.4);add(c['two']+.02,whoosh(.32,400,3200),.32,.4)
# the patch
rush(c['rough'],c['notb'],.13,150,900)
for j in range(6):squish(c['rough']+.12+j*.17,.13,.3)
for i,t in enumerate(np.arange(c['another'],c['next']+.4,.095)):squish(t,.09+.011*i,U(0,.4));add(t+.03,key(),.14,.2)
[beat(t,.24+.03*i) for i,t in enumerate(np.arange(c['another'],c['notb']-.1,.60))]
b=c['notb']+.24;crack(c['notb']-.02,.7);rush(c['notb'],b+.02,.55,200,2300);whump(b,1.1);squish(b+.01,.8);add(b+.02,rev(thud(),.8,.6),.6);add(b+.05,bp(nz(.5),120,800)*np.linspace(1,0,int(.5*sr))**1.4,.45)
add(c['tia'],thud(),.95);add(c['tia'],snap(),.8);add(c['tia']+.01,rev(snap(),.5,.4),.4)
# not next month
add(c['see']+.02,whoosh(.2,500,3500,0),.3);office(c['see'],c['risk'],.04)
for d in(0,.16):add(c['no']+.01+d,whoosh(.16,900,6000),.45);add(c['no']+.07+d,snap(),.8)
whump(c['no']+.2,.5)
# the hill
add(c['risk'],bp(nz(.95),500,3000)*(.5+.5*np.sign(np.sin(2*np.pi*46*T(.95))))*np.hanning(int(.95*sr)),.20);add(c['risk'],whoosh(.4,200,2600),.4);add(c['risk']+.4,whoosh(.6,200,1800,0),.3)
whump(c['first'],.7);add(c['first']+.02,snap(),.5);[beat(t,.32) for t in np.arange(c['first']+.1,c['today']-.1,.5)]
# scans
add(c['today']+.02,thud(),.7);add(c['today']+.02,snap(),.5)
for t in np.arange(c['today']+.10,c['sne']-.05,.105):add(t,bp(nz(.05),160,760)*np.hanning(int(.05*sr)),.55);add(t,key(),.10)
for k in(c['sbr']+.45,c['sne']+.42,c['chk']+.62):add(k,snap(),.5,.3);add(k+.06,key(),.4,.3)
add(c['sne']+.02,servo(.55),.07);add(c['sne']+.05,bp(nz(.6),700,2400)*np.hanning(int(.6*sr)),.2)
for a in SC.BTS:
    if c['chk']<=a<c['med']-.05:beat(a+.08,.42);add(a+.10,key(),.4,.3)
add(c['chk'],bp(nz(c['med']-c['chk']),120,420)*(.6+.4*np.sign(np.sin(2*np.pi*15*T(c['med']-c['chk'])[:int((c['med']-c['chk'])*sr)]))),.13)
add(c['start'],snap(),.5);squish(c['start'],.5);rush(c['start'],c['med'],.36,250,2300)
for i in(0,1):q=c['med']+.04+.42*i;add(q,whoosh(.18,500,3500),.35,-.3);add(q+.15,thud(),.45);add(q+.28,key(),.6,.3);add(q+.30,hollow(.06,900),.22,.3)
# second cup
office(c['good'],D,.05)
for t in np.arange(c['good']+.15,c['now']-.2,.5):cloth(t,.22,.2)
cloth(c['now']+.02,.7,.4);add(c['now']+.85,crick(.06),.25)
add(c['fri'],whoosh(.16,500,3000,0),.3);add(c['fri']+.13,thud(),.5);add(c['fri']+.13,snap(),.4)
for i in range(5):add(c['fri']+.43+i*.06,crick(.04),.34,(-.2,.2)[i%2])
add(c['fri']+.42,bp(nz(.3),700,2600)*np.hanning(int(.3*sr)),.2)
done('/home/claude/px/vid/secondcoffee/mix.wav',((c['clot'],c['cells']),(c['then'],c['woke']),(c['follow'],c['called']),(c['chk'],c['med'])))
