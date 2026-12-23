import sndlib as L;L.load('woodenbelly','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as FM
c=C;LOOP=D-.42;HOLE=FM.HOLE
for k in('ago','now','what','driver','back','weeks','all','sore','mus','let','lies','some','anta','xray','noair','belly','clear','flu','surg','dont','ind','turn'):cut(c[k])
cut(LOOP)
nzz=lambda d:rng.standard_normal(int(d*sr))
def wood(t,g=1.,p=-.1):
    """knuckles on a plank: short, dry, hollow"""
    k=T(.20);a=np.sin(2*np.pi*205*k)*np.exp(-k*34)+.7*np.sin(2*np.pi*430*k+.4)*np.exp(-k*48)+.4*np.sin(2*np.pi*905*k)*np.exp(-k*75)+.6*bp(nzz(.20),900,4200)*np.exp(-k*170);add(t,rev(a*np.minimum(1,k*3000),.18,.18),g,p)
def cloth(t,d=.3,g=.3,p=0.):add(t,bp(nzz(d),600,4200)*np.hanning(int(d*sr)),g,p)
def squish(t,g=.3,p=0.):n=int(.22*sr);add(t,bp(nzz(.22),180,1100)*np.exp(-np.arange(n)/sr*16),g,p);add(t+.02,drop(230),g*.35,p)
def bub(t,g=.05,p=0.):add(t,drop(340+rng.random()*420),g,p)
def bed(a,b,l,h,g,lfo=0.,dp=0.):d=b-a;k=T(d);x=bp(nzz(d),l,h);n=min(len(x),len(k));x,k=x[:n],k[:n];add(a,x*np.minimum(1,np.minimum(k*7,(d-k)*7))*(1-dp+dp*np.sin(2*np.pi*lfo*k)),g)
def gasp(t,d=.36,g=.24,p=-.1):add(t,breath(d),g,p)
def metal(t,g=1.):
    k=T(.6);a=sum(np.sin(2*np.pi*f*k+i)*np.exp(-k*(9+3*i)) for i,f in enumerate((173,287,461,733,1190)))*.25+bp(nzz(.6),300,5200)*np.exp(-k*22);add(t,rev(a,.6,.35),g)
def acid(a,b,g=.3):
    bed(a,b,1400,7200,g*.8,11,.25);bed(a,b,180,900,g*.7,5,.3)
    for t in np.arange(a,b,.11):bub(t,.05,rng.uniform(-.5,.5))
def cab_(a,b,g=.34):bed(a,b,60,190,g*1.3,23,.2);bed(a,b,300,1100,g*.22,1.05,.7)
# hook
wood(.20,1.15);wood(.62,1.05);cloth(.10,.2,.25);[add(.22+j*.02,snap(),.13,-.4+j*.07) for j in range(10)]
for j in range(9):add(c['ago']+j*.032,key(),.5,(-.5,.5)[j%2])
add(c['ago']-.05,whoosh(.4,300,5000,0),.4);cab_(c['ago'],c['now']);gasp(c['ago']+.5,.6,.22)
wood(c['hard'],1.1);wood(c['tab'],1.05);gasp(c['what']+.1,.4,.34);gasp(c['what']+.55,.35,.26)
cab_(c['driver'],c['all'],.44);add(c['driver'],whoosh(.9,150,1500),.30);[add(c['driver']+j*.31,whoosh(.28,200,1300),.13,(-.5,.5)[j%2]) for j in range(3)]
cloth(c['back']+.15,.45,.32);gasp(c['back']+.4,.5,.26)
a,b=c['weeks']+.1,c['all']-.35
for j in range(7):t=a+(b-a)*(j+1)/7.01;add(t,snap(),.55,rng.uniform(-.3,.3));add(t+.01,key(),.6);cloth(t,.1,.22);[add(t+.05+i*.035,key(),.28) for i in range(3)]
# inside
add(c['all'],whoosh(1.1,140,2400),.55);bed(c['all'],c['sore'],90,420,.34,1.4,.4);add(c['sore']-.2,whoosh(.35,250,3000),.35)
bed(c['sore'],HOLE,90,420,.30,1.4,.4)
for t in np.arange(c['sore']+.1,HOLE-.1,.24):add(t,bp(nzz(.18),2200,7500)*np.exp(-T(.18)*20),.16+.10*(t-c['sore'])/4,rng.uniform(-.3,.3));bub(t+.05,.06)
for t in(c['dig']+.12,c['lay']+.05,c['lay']+.42,c['ton']+.1):squish(t,.5);add(t,snap(),.32);add(t,thud(),.35)
add(HOLE-.22,bp(nzz(.24),200,2600)*np.linspace(0,1,int(.24*sr))**2,.5);add(HOLE,thud(),1.);add(HOLE,snap(),.9);squish(HOLE+.01,.8);acid(HOLE,c['so']+.02,.42)
acid(c['so'],c['mus'],.36);add(c['spray'],whoosh(.6,400,5000),.5);[squish(c['spray']+.5+j*.27,.24,rng.uniform(-.4,.4)) for j in range(9)]
bed(c['feels'],c['mus'],2600,6000,.12,26,.8);gasp(c['feels']+.2,.4,.28)
# slam, shutter
acid(c['mus'],c['metal'],.26);z=c['slam'];cloth(z-.12,.14,.4);add(z,thud(),1.);add(z+.01,snap(),1.);squish(z,.5);bed(z,c['metal'],70,300,.45,24,.5)
a,b=c['metal'],c['shut'];n=15
for j in range(n):t=a+(b-a)*(j/n)**.45;add(t,snap(),.30+.03*j,-.2+.03*j);add(t,bp(nzz(.05),500,4500)*np.exp(-T(.05)*70),.4)
metal(b,1.);add(b,thud(),1.);metal(b+.17,.35)
wood(c['let']+.12,.8);cloth(c['let']+.1,.5,.4);bed(c['let'],c['lies'],70,260,.35,24,.5)
bed(c['lies'],c['bec'],200,600,.10,.4,.5);gasp(c['lies']+.45,.32,.18);cloth(c['mov']-.35,.35,.36);add(c['mov'],thud(),.7);bed(c['mov'],c['some'],1800,6500,.24,17,.5);gasp(c['mov']+.05,.45,.46);gasp(c['mov']+.55,.35,.36)
# antacid
add(c['gas']-.1,snap(),.55);acid(c['anta'],c['xray'],.27);add(c['anta']+.45,drop(300),.6);squish(c['anta']+.45,.4);bed(c['anta']+.5,c['but'],3000,9000,.13)
for d_ in(0,.16):
    for x in(c['but'],c['clear']+.36,c['hunt']-.06):add(x+d_,whoosh(.16,900,6000),.45);add(x+d_+.06,snap(),.75)
squish(c['hole'],.5);add(c['hole']-.1,whoosh(.5,300,5000),.45);add(c['hole'],drop(520),.4)
# films
cloth(c['xray']+.02,.4,.3);add(c['up']-.15,whoosh(.5,200,2600),.42);add(c['up']+.28,thud(),.6);add(c['up']+.28,snap(),.6);bed(c['xray'],c['belly'],110,240,.16)
[bub(c['up']+.2+j*.07,.10,rng.uniform(-.3,.3)) for j in range(11)];add(c['dark']+.05,whoosh(.55,300,3500),.3);[add(c['dark']+.45+j*.035,key(),.32,-.4+j*.05) for j in range(14)]
cloth(c['noair'],.25,.45);add(c['noair']+.2,snap(),.6);wood(c['belly']+.42,1.1)
# treatment
bed(c['flu'],c['surg'],200,900,.10)
for t in np.arange(c['flu']+.12,c['surg'],.417):add(t,drop(620),.30,-.2)
add(c['anti'],whoosh(.25,300,3500),.35);add(c['anti']+.2,snap(),.6,.3)
add(c['surg']+.08,snap(),.75);add(c['surg']+.08,thud(),.4);cloth(c['surg']+.25,.35,.34)
b=c['snow']-.42;squish(b+.16,.55);[(add(b+.16+j*.11,snap(),.42,-.2+.2*j),cloth(b+.14+j*.11,.1,.3)) for j in range(3)]
a=c['dont'];d=c['hunt']-a+.2;add(a,servo(d),.10);cloth(a,d,.22);acid(a,c['ind'],.10);cab_(c['ind'],c['turn'],.44);gasp(c['ind']+.2,.4,.24)
[add(c['turn']+.1+j*.055,snap(),.16+.02*j,-.3+.05*j) for j in range(10)];wood(c['wood'],1.15);cloth(LOOP,.3,.3)
done('/home/claude/px/vid/woodenbelly/mix.wav',((c['all'],c['let']),(c['anta'],c['xray'])))
