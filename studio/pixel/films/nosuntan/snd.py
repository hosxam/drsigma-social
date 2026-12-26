import sndlib as L;L.load('nosuntan','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;U=rng.uniform
for k in('fifty','kn','last','go','where','horm','called','when','born','day','skin','panc','liver','dam','name','chk','treat','new','test','sun','gate'):cut(c[k])
nz=lambda d:rng.standard_normal(int(d*sr))
def cloth(t,d=.4,g=.3,p=0.):add(t,bp(nz(d),300,3200)*np.hanning(int(d*sr))*(.75+.25*np.sin(T(d)*2*np.pi*17)),g,p)
def whump(t,g=.6):add(t,thud(),g);add(t,bp(nz(.25),60,300)*np.exp(-T(.25)*14),g)
def beat(t,g=.25):add(t,thud(),g);add(t+.17,thud(),g*.55)
def rush(a,b,g=.3,l=180,h=1500):d=b-a;x=bp(nz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*6,(d-k)*8))*(.7+.3*np.sin(2*np.pi*1.7*k)),g)
def squish(t,g=.3,p=0.):n=int(.22*sr);add(t,bp(nz(.22),180,1100)*np.exp(-np.arange(n)/sr*16),g,p)
def pebble(t,g=.12,p=0.):f=U(1500,2900);x=T(.06);add(t,(np.sin(2*np.pi*f*x)*.35+bp(nz(.06),1800,6000)*.8)*np.exp(-x*110),g,p)
def rain(a,b,r,g=.12):
    for t in np.arange(a,b,1./r):pebble(t+U(0,.04),g*U(.6,1.1),U(-.6,.6))
def creak(t,d=.5,g=.25,p=0.):x=T(d);add(t,bp(nz(d)*(.5+.5*np.sign(np.sin(2*np.pi*(34+22*x/d)*x))),380,2100)*np.hanning(len(x)),g,p)
def clang(t,g=.9):x=T(.5);add(t,sum(np.sin(2*np.pi*f*x)*np.exp(-x*k) for f,k in((211,13),(397,17),(683,24),(1129,33)))*.3+bp(nz(.5),500,4000)*np.exp(-x*32),g);whump(t,g*.7)
def room(a,b,g=.05):
    d=b-a;k=T(d);add(a,bp(nz(d),180,900)*np.minimum(1,np.minimum(k*6,(d-k)*6)),g);t=a+.1
    while t<b-.1:add(t,key(),.05,.6);t+=U(.09,.3)
# January office: wind at the window, the wipe
room(0,c['fifty'],.045);add(0,bp(nz(3.4),250,900)*(.6+.4*np.sin(T(3.4)*2.1))*np.minimum(1,(3.4-T(3.4))*4),.13)
add(F.WIPE-.04,whoosh(.55,500,6000),.75);add(F.WIPE+.30,shimmer(.35),.10);whump(F.WIPE+.50,.35)
cloth(c['so']+.05,.5,.40,.5);add(c['tan']-.08,snap(),.45,.4);add(c['tan']-.03,key(),.4,.4)
add(c['tired']+.02,breath(.7),.24);cloth(c['tired']+.1,.3,.12)
for t in np.arange(c['kn']+.12,c['last']-.05,.30):add(t,snap(),.30,.1);creak(t,.16,.16)
add(c['last']+.02,whoosh(.2,500,3500,0),.35);whump(c['last']+.18,.55);add(c['dia']-.45,bp(nz(.38),1400,5200)*np.hanning(int(.38*sr)),.28)
for i in range(8):add(c['dia']+i*.038,key(),.30)
whump(c['dia'],.35)
# down to the gut
add(c['go'],whoosh(.95,220,2600,0),.55);beat(c['go']+.1,.35);[squish(c['go']+.45+i*.13,.22,U(-.4,.4)) for i in range(4)]
rush(c['where'],c['horm'],.17,150,1100);rain(c['where'],c['guard'],7,.17);[squish(c['where']+.1+i*.42,.14,U(-.5,.5)) for i in range(9)]
whump(c['noway']+.42,.75);add(c['noway']+.44,snap(),.45);creak(c['way']+.05,.4,.12)
cloth(c['guard']+.1,.35,.2);add(c['guard']+.42,thud(),.4,.4)
# liver sends the guard
rush(c['horm'],c['when'],.16,120,800);[add(c['horm']+.08+i*.085,drop(U(380,760)),.14,U(-.5,.5)) for i in range(10)]
whump(c['called']+.24,.6);cloth(c['called']+.05,.25,.3)
rush(c['when'],c['born'],.15,150,1100);rain(c['when'],c['shuts']+.35,7,.15);sh=c['shuts']+.42;add(c['when']+.1,whoosh(.6,300,2200),.3,.5);creak(sh-.34,.34,.35);clang(sh,.95);[pebble(sh+.08+i*.09,.22,U(-.3,.3)) for i in range(5)]
# his gate
rush(c['born'],c['day'],.15,150,1000);[creak(t,.7,.20,.1) for t in np.arange(c['born']+.1,c['day']-.4,1.05)];add(c['hardly'],bp(nz(.7),300,1200)*np.hanning(int(.7*sr)),.18)
rain(c['born'],c['stays'],7,.09);rain(c['stays'],c['day'],11,.17);whump(c['stays']+.1,.4)
# decades: pages and a rising heap
for i,t in enumerate(np.arange(c['day']+.02,c['land']+.05,.115)):add(t,whoosh(.10,900,5200),.24,(-.3,.3)[i%2]);add(t+.05,key(),.2)
rain(c['day'],c['land']+.05,34,.10);rush(c['day'],c['land']+.05,.22,900,4200)
rain(c['land']+.10,c['skin'],24,.16);add(c['land'],whoosh(.9,240,3000,0),.45)
rain(c['skin']+.1,c['panc']-.3,20,.15);[beat(t,.18) for t in np.arange(c['skin']+.1,c['panc']-.1,.7)];add(c['bron'],shimmer(.5),.09)
rain(c['panc']+.15,c['sug']+.2,20,.16);add(c['sug']-.05,bp(nz(.8),300,2600)*np.linspace(0,1,int(.8*sr))**1.5,.28);[add(c['sug']-.05+i*.07,key(),.16+.02*i) for i in range(11)];whump(c['sug']+.75,.4)
rain(c['liver'],c['dam']-.05,26,.17);[beat(t,.42) for t in np.arange(c['liver']+.1,c['dam'],.62)]
for i in range(14):t=c['dam']+.16+i*.068;add(t,snap(),.26,U(-.6,.6));add(t+.01,bp(nz(.09),1500,7000)*np.exp(-T(.09)*40),.24,U(-.6,.6))
# wrong card, name
add(c['name']+.02,whoosh(.16,500,3000,0),.3)
for d in(0,.16):add(c['name']+.32+d,whoosh(.14,900,6000),.45);add(c['name']+.38+d,snap(),.8)
whump(c['haem']+.35,.55)
# sample
rush(c['chk'],c['treat'],.18,150,1000);add(c['chk']+.02,whoosh(.35,250,2000),.35);rain(c['chk']+.2,c['tra'],9,.12);d=c['treat']-c['tra'];add(c['tra'],bp(nz(d),70,340)*np.minimum(1,np.minimum(T(d)*5,(d-T(d))*5))*(.7+.3*np.sign(np.sin(2*np.pi*21*T(d)))),.40);rain(c['tra']+.1,c['treat']-.1,6,.12)
# blood bags: three fills
W=(c['new']-c['treat'])/3
for i in range(3):
    a=c['treat']+W*i;add(a+.02,whoosh(.18,400,2600),.35,.4);add(a+.10,snap(),.45,.4);rush(a+.1,a+W*.72,.32,300,2000);[add(a+.12+j*.05,drop(U(300,560)),.09,.3) for j in range(9)];whump(a+W*.72,.35)
rush(c['new'],c['test'],.15,150,1000);[(pebble(c['new']+.12+j*.055,.16,U(-.5,.5)),add(c['new']+.12+j*.055+.46,drop(U(420,820)),.13,U(-.5,.5))) for j in range(15)]
for i in(0,1):add(c['test']+.02+i*.10,whoosh(.18,500,3200,0),.32,(-.3,.3)[i]);add(c['test']+.20+i*.09,thud(),.5,(-.3,.3)[i]);add(c['test']+.56+i*.14,snap(),.4,(-.3,.3)[i]);add(c['test']+.58+i*.14,key(),.4)
room(c['sun'],c['gate'],.04);add(c['sun']+.02,whoosh(.25,700,5200),.35)
for d in(0,.16):add(c['sun']+.42+d,whoosh(.14,900,6000),.45,-.3);add(c['sun']+.48+d,snap(),.8,-.3)
rush(c['gate'],D-.3,.2,150,1100);creak(c['gate']+.05,.8,.34);creak(c['gate']+.85,.5,.24);rain(c['gate'],F.LOOP,12,.19);add(c['gate']+.1,thud(),.5);cut(F.LOOP);room(F.LOOP,D,.045)
done('/home/claude/px/vid/nosuntan/mix.wav',((c['where'],c['day']),(c['skin'],c['name']),(c['chk'],c['treat']),(c['new'],c['test'])))
