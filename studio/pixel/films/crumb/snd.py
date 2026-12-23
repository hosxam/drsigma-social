import sndlib as L;L.load('crumb','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;Z=c['rode']+.86;N2=c['next']+.22
for k in('why','says','now','follow','down','rode','noblood','most','so','glass','eye','warn','spec','scan','heart','last'):cut(c[k])
cut(Z);cut(N2)
nzz=lambda d:rng.standard_normal(int(d*sr))
def cloth(t,d=.4,g=.4,p=0.,lo=300,hi=3200):add(t,bp(nzz(d),lo,hi)*np.hanning(int(d*sr))*(.75+.25*np.sin(np.arange(int(d*sr))/sr*2*np.pi*17)),g,p)
def rings(t,g=.10,n=6,s=.045):                                   # curtain rings on the rod
    for i in range(n):x=T(.05);add(t+i*s,bp(nzz(.05),2600,8000)*np.exp(-x*110),g*(.7+.5*rng.random()),-.4+.15*i)
def whump(t,g=.6):add(t,thud(),g);add(t,bp(nzz(.25),60,300)*np.exp(-T(.25)*14),g)
def beat(t,g=.25):add(t,thud(),g);add(t+.17,thud(),g*.55)
def bub(t,g=.05,p=0.):add(t,drop(340+rng.random()*420),g,p)
def squish(t,g=.3,p=0.):n=int(.22*sr);add(t,bp(nzz(.22),180,1100)*np.exp(-np.arange(n)/sr*16),g,p);add(t+.02,drop(230),g*.35,p)
def rush(a,b,g=.3,l=180,h=1500):d=b-a;x=bp(nzz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*6,(d-k)*8))*(.7+.3*np.sin(2*np.pi*1.7*k)),g)
def sea(a,b,g=.06):d=b-a;k=T(d);add(a,bp(nzz(d),400,2400)*(.55+.45*np.sin(2*np.pi*.35*k))*np.minimum(1,np.minimum(k*5,(d-k)*5)),g,.3)
def gull(t,g=.03):pass
def crack(t,g=.8):
    add(t,snap(),g);[add(t+.012*i*(1+i*.3),snap(),g*.5*(1-i/8),rng.uniform(-.5,.5)) for i in range(7)]
# the curtain
sea(0,.5);rings(.03,.16);cloth(.02,.44,.75,0);whump(.38,.75);cloth(.62,.40,.35);whump(1.0,.35)
for t in np.arange(c['four']+.02,c['back']-.05,.125):add(t,key(),.42,.5)
rings(c['back']+.06,.14,7,.05);cloth(c['back']+.08,.50,.62);sea(c['back']+.3,c['why']);add(c['back']+.55,snap(),.35)
# stethoscope: the neck
add(c['why']+.18,bp(nzz(.3),500,3000)*np.hanning(int(.3*sr)),.2,-.4);add(c['why']+.47,thud(),.5,-.4)
for t in np.arange(c['why']+.72,c['says']-.2,.72):beat(t,.34);add(t+.04,bp(nzz(.30),160,650)*np.hanning(int(.30*sr)),.32,-.2)
# one small curtain
rings(c['cur']-.05,.12,5,.03);cloth(c['cur']-.03,.55,.5,-.4);whump(c['cur']+.50,.3)
sea(c['now'],c['follow'],.08);add(c['now']+.02,snap(),.4);add(c['now']+.55,key(),.3);[bub(c['now']+.3+i*.2,.03) for i in range(4)]
# back down the stream
rush(c['follow'],c['down'],.24,160,1300);add(c['follow']+.70,whoosh(.55,250,2800),.35);add(c['comes']+.05,whoosh(.6,220,1800,0),.32,-.2);add(c['comes']+.75,whoosh(.9,160,1500,0),.38)
for t in np.arange(c['follow']+.1,c['down'],.75):beat(t,.20)
[bub(c['follow']+.2+j*.21,.045,rng.uniform(-.6,.6)) for j in range(22)]
# the wall
rush(c['down'],c['rode'],.14,150,900)
for j in range(12):squish(c['fat']-.1+j*.14,.10+.012*j,-.4)
for t in np.arange(c['down']+.1,c['morn'],.75):beat(t,.18)
for i in range(16):t=c['morn']+.3+i*.055;add(t,snap(),.06+.015*i,-.2)
crack(c['broke'],1.);whump(c['broke'],.55);squish(c['broke']+.02,.5)
[add(c['broke']+.05+j*.05,key(),.35,rng.uniform(-.6,.6)) for j in range(7)]
# the ride
rush(c['rode'],Z+.1,.42,220,2300);add(c['rode']+.05,whoosh(.8,260,3200),.38);rush(Z-.05,c['st2']+.03,.50,170,1900)
for t in np.arange(Z,c['st2'],.42):beat(t,.36)
[bub(c['rode']+.1+j*.13,.055,rng.uniform(-.7,.7)) for j in range(23)]
add(c['turn'],whoosh(.55,300,3600),.50,.5);squish(c['turn']+.55,.4,.4);add(c['turn']+.85,whoosh(.5,500,4200),.30,.2)
z=c['st2'];whump(z,1.);add(z,snap(),.7);squish(z+.01,.8);add(z+.02,rev(thud(),.7,.5),.5)
# no blood, no picture, then light
add(c['noblood']+.1,bp(nzz(.9),150,900)*np.linspace(1,0,int(.9*sr))**1.6,.4);rings(c['noblood']+.2,.07,5,.05);cloth(c['noblood']+.25,.7,.30,.4);whump(c['nopic']+.30,.45)
for t in(c['nopic']+.05,c['nopic']+.5):add(t,thud(),.16)
for i in range(6):add(c['nopic']+.4+i*.10,snap(),.05+.03*i,-.3)
crack(c['broke2']+.05,.85);squish(c['broke2']+.06,.6);rush(c['broke2']+.05,c['most'],.34,250,2200);[bub(c['broke2']+.1+j*.06,.07,-.5+j*.05) for j in range(18)]
rings(c['light']-.05,.10,6,.05);cloth(c['light']-.05,.5,.35,.4);sea(c['light']+.3,c['most'],.07)
# the wide road
rush(c['most'],c['so'],.26,160,1500);add(c['most']+.1,drop(620),.10,.5);add(c['brain']-.1,whoosh(.8,180,2400),.42);
for t in np.arange(c['brain'],c['so']-.1,.6):beat(t,.34)
for i in range(18):add(c['so']+.05+i*.038,snap(),.10+.012*i,-.3)
crack(N2-.03,.8);rush(N2,c['glass'],.40,200,2200);add(N2,whoosh(.6,250,3000),.35);whump(N2+.62,.7)
# not glasses
add(c['glass']+.14,whoosh(.22,500,3500,0),.35);add(c['glass']+.37,snap(),.55);add(c['glass']+.2,thud(),.25)
for d in(0,.16):add(c['ng']+.02+d,whoosh(.16,900,6000),.45);add(c['ng']+.08+d,snap(),.8)
add(c['ng']+.12,whoosh(.4,600,5000),.25,.6)
add(c['eye']+.02,servo(.30),.07);add(c['eye']+.36,snap(),.4);[beat(t,.13) for t in np.arange(c['eye']+.3,c['warn'],.8)]
whump(c['warn']+.02,.6)
for t in np.arange(c['warn']+.05,c['spec']-.1,.70):beat(t,.36)
add(c['tia'],snap(),.5);whump(c['tia'],.4)
for i,t in enumerate(np.linspace(c['spec']+.12,c['day']+.45,24)):add(t,key(),.5,(-.3,.3)[i%2]);add(t,snap(),.16)
whump(c['day']+.46,.5)
add(c['scan']+.05,servo(.27),.10);add(c['scan']+.10,bp(nzz(.6),900,2600)*np.hanning(int(.6*sr)),.14,-.4)
for t in(c['scan']+.36,c['scan']+.62):add(t,bp(nzz(.18),250,1100)*np.hanning(int(.18*sr)),.5)
for t in(c['heart']+.08,c['heart']+.60):beat(t,.5);add(t,beep(),.03,.3)
# up again; it twitches
rings(c['up']-.02,.15,8,.05);cloth(c['up'],.52,.65);sea(c['up']+.3,D,.09)
rings(c['dont'],.09,3,.03);cloth(c['dont'],.22,.35);rings(c['fall']+.03,.12,4,.03);cloth(c['fall']+.02,.26,.5);whump(c['fall']+.13,.35);cloth(D-.4,.35,.25)
done('/home/claude/px/vid/crumb/mix.wav',((c['down'],c['noblood']),(c['broke2'],c['most'])))
