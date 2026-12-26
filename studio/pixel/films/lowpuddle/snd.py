import sndlib as L;L.load('lowpuddle','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
for k in('why','app','now','belly','little','skin','but','wc','fam','ward','look','abx','needs','drain','home','dont','go','surg','end'):cut(c[k])
nz=lambda d:rng.standard_normal(int(d*sr))
def cloth(t,d=.3,g=.3,p=0.):add(t,bp(nz(d),600,4200)*np.hanning(int(d*sr)),g,p)
def squish(t,g=.3,p=0.):n=int(.22*sr);add(t,bp(nz(.22),180,1100)*np.exp(-np.arange(n)/sr*16),g,p);add(t+.02,drop(230),g*.35,p)
def bub(t,g=.05,p=0.):add(t,drop(300+rng.random()*420),g,p)
def peel(t,d,g=.5):k=T(d);add(t,bp(nz(d),1400,7000)*(.35+.65*(np.sin(2*np.pi*(60+50*k/d)*k)>.2))*np.linspace(.4,1,int(d*sr)),g)
def rise(t,g=.2):[add(t+i*.05,key(),g*(.6+.06*i),.4) for i in range(9)];add(t,whoosh(.5,200,2400),g*1.2,.4)
def water(a,b,g=.3):d=b-a;x=bp(nz(d),500,3800)*(.7+.3*np.sin(2*np.pi*5.3*T(d)))*np.clip(np.minimum(T(d)*6,(d-T(d))*4),0,1);add(a,x,g*.6);[bub(q+.04*rng.random(),g*.35*rng.random()+.03,rng.uniform(-.5,.5)) for q in np.arange(a,b,.06)]
def sticks(t,g=.35):add(t,snap(),g*1.3);add(t+.02,thud(),g*.8)
def door(t,g=.4):add(t,bp(nz(.3),250,1300)*(np.sin(2*np.pi*(18+22*T(.3))*T(.3))>.4)*np.hanning(int(.3*sr)),g*.8)
# plaster, ticks, fever
peel(.10,.32,.8);cloth(.42,.35,.35,-.3);rise(.38,.34)
for q in(c['clean'],c['clean']+.60,c['clean']+1.28):add(q,key(),.45,-.2);add(q+.07,snap(),.4,-.2)
add(c['why']+.1,breath(.8),.22);[add(c['ten']-.1+i*.083,bp(nz(.05),1500,7000)*np.exp(-T(.05)*70),.35,-.4) for i in range(9)];add(c['ten']+.68,thud(),.5,-.3)
# burst and out
b=c['app']+.62;add(b,thud(),1.);add(b,snap(),.8);squish(b+.02,.7);[bub(b+.08+i*.05,.10,rng.uniform(-.6,.6)) for i in range(12)]
add(c['took']+.05,whoosh(.7,200,2200),.45);squish(c['took']+.06,.35);[bub(c['germs']+i*.21,.10,.3) for i in range(8)]
# spill
add(c['now']+.12,thud(),.8,-.4);add(c['now']+.14,bp(nz(.3),700,2600)*np.exp(-T(.3)*14),.5,-.4);water(c['now']+.30,c['belly']+.05,.42)
for i in range(14):add(c['now']+.45+i*.20,drop(260+18*(i%4)),.13,-.4+.06*i)
add(c['low']+.75,bp(nz(.6),160,900)*np.hanning(int(.6*sr)),.4)
[bub(c['belly']+.1+i*.17,.09,-.2+.03*i) for i in range(11)];add(c['belly']+.75,key(),.3)
[bub(c['little']+.1+i*.14,.10,rng.uniform(-.3,.3)) for i in range(20)];add(c['little']+.2,bp(nz(1.6),120,600)*np.hanning(int(1.6*sr)),.3)
# wall laid piece by piece, then it fills
n=20
for i in range(n):sticks(c['wall']+.18+(c['ins']-c['wall']-.40)*i/n,.20+.08*(i%2))
add(c['ins']-.15,thud(),.8);[bub(c['ins']+.05+i*.07,.10,rng.uniform(-.4,.4)) for i in range(20)];add(c['ins'],bp(nz(1.7),70,420)*np.linspace(.2,1,int(1.7*sr))**1.4*np.clip((1.7-T(1.7))*6,0,1),.5)
cloth(c['skin']+.05,.5,.16);add(c['skin']+.35,key(),.4,-.3);add(c['skin']+.43,snap(),.35,-.3)
for i in range(3):squish(c['press']+.02+i*.34,.55-.08*i,.3);add(c['press']+i*.34,thud(),.5,.3)
d=(c['fam']-c['wc'])/2
for i in range(2):door(c['wc']+i*d+.10,.6);add(c['wc']+(i+1)*d-.10,thud(),.75)
for i in range(7):add(c['wc']+.12+i*.24,thud(),.22,(-1)**i*.3)
add(c['fam']+.45,ting((2300,3700))*.6,.10,-.3);add(c['fam']+.62,snap(),.4,-.3);add(c['ate'],thud(),.4);peel(c['ward']-.62,.25,.35)
cloth(c['ward']+.1,.5,.2);add(c['ward']+.15,thud(),.4);cloth(c['ward']+.9,.4,.14,.2);peel(c['inn']+.62,.25,.35)
# scanner, picture, sweep
add(c['look']+.05,servo(1.1),.10);add(c['look']+.05,bp(nz(1.3),90,420)*np.hanning(int(1.3*sr)),.45);add(c['ct']+.45,bp(nz(.75),900,3200)*np.linspace(.3,1,int(.75*sr))*np.clip((.75-T(.75))*10,0,1),.12);add(c['bel'],beep(700,.07),.16);add(c['bel']+.1,thud(),.45)
for i in range(13):add(c['abx']+.15+i*.14,key(),.30,rng.uniform(-.5,.5));add(c['abx']+.16+i*.14,drop(420+20*(i%5)),.09)
# drain
add(c['needs']+.12,bp(nz(.95),300,1500)*np.hanning(int(.95*sr)),.25,.3);add(c['drain']-.14,snap(),.5,.2);squish(c['drain']-.12,.5);water(c['drain']+.2,c['home']-.1,.42);add(c['drain']+.3,whoosh(1.,150,1800,0),.35)
add(c['home']+.1,breath(1.),.14,.1);add(c['fev']-.1,key(),.5,.4);rise(c['fev']+.02,.3);add(c['fev']+.3,breath(.7),.22)
cloth(c['dont']+.1,.5,.16);add(c['dont']+.25,bp(nz(.6),90,500)*np.linspace(.1,1,int(.6*sr)),.35);peel(c['dont']+.98,.3,.4)
add(c['go']+.05,bp(nz(.8),200,1100)*np.hanning(int(.8*sr)),.35);[add(c['go']+.1+i*.19,thud(),.35,(-1)**i*.2) for i in range(5)]
add(c['proud'],key(),.45,.2);add(c['proud']+.07,snap(),.4,.2);add(c['floor'],whoosh(.8,120,1500,0),.6);water(c['floor']+.05,c['end'],.28);add(c['floor']+.78,thud(),.6)
cloth(c['end']+.1,.4,.35,-.2);add(c['end']+.60,thud(),.5);add(c['end']+.60,snap(),.4)
done('/home/claude/px/vid/lowpuddle/mix.wav',[(c['belly'],c['skin']),(c['but'],c['wc']),(c['abx'],c['needs']),(c['drain'],c['home'])])
