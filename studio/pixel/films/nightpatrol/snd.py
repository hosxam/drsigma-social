import sndlib as L;L.load('nightpatrol','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;LOOP=D-.40
for k in('germs','why','ride','patrol','second','sweep','deep','clean','man','dam','slow','same','mult','fever','wet','pain','says','often','changed','treat','fix','quit','vac','ton','well'):cut(c[k])
cut(c['chest']-.10);cut(c['cgh']-.02);cut(F.SACT);cut(c['stays']+.30)
nzz=lambda d:rng.standard_normal(int(d*sr))
def hum(a,b,l,h,g,p=0.,mod=0.,f=1.):
    d=b-a;x=bp(nzz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*5,(d-k)*6))*(1-mod+mod*np.sin(2*np.pi*f*k)),g,p)
def bub(t,g=.05,p=0.,f=360):add(t,drop(f+rng.random()*420),g,p)
def cloth(t,d=.3,g=.3,p=0.):add(t,bp(nzz(d),600,4200)*np.hanning(int(d*sr)),g,p)
def squish(t,g=.3,p=0.):n=int(.22*sr);add(t,bp(nzz(.22),180,1100)*np.exp(-np.arange(n)/sr*16),g,p);add(t+.02,drop(230),g*.35,p)
def tinny(t,g=.2,p=0.):n=int(.09*sr);add(t,bp(nzz(.09),2600,5200)*np.exp(-np.arange(n)/sr*42),g,p)     # lantern handle rattle
def lampon(t,p=0.):add(t,snap(),.5,p);tinny(t+.02,.35,p);add(t+.03,bp(nzz(.3),200,900)*np.exp(-np.arange(int(.3*sr))/sr*10),.30,p)
def sleepb(t,g=.22):add(t,breath(.9),g);add(t+1.0,bp(nzz(.9),220,1100)*np.hanning(int(.9*sr)),g*.5)
def cough(t,g=.9):
    n=int(.34*sr);k=np.arange(n)/sr;add(t,bp(nzz(.34),260,2400)*np.exp(-k*12)*np.minimum(1,k*300),g);add(t,thud(),g*.9);add(t+.05,bp(nzz(.3),120,500)*np.exp(-np.arange(int(.3*sr))/sr*14),g*.6)
def beats(a,b,f=2.1,g=.13):                       # hairs: soft brushing strokes
    for i,t in enumerate(np.arange(a,b-.1,1/f/2)):add(t,bp(nzz(.18),900,3800)*np.hanning(int(.18*sr)),g*(1 if i%2 else .55),(-.4,.4)[i%2])
hum(0,c['ride'],90,320,.10);[tinny(t,.05,.5) for t in(0.,)]
# hook: the window snaps open, the drop slides
add(.02,whoosh(.26,400,4200),.5,.3);add(.24,snap(),.6,.4);tinny(.26,.4,.4);sleepb(.1,.2);bub(.48,.30,.3,300);squish(.75,.22,.3);bub(1.15,.2,.4)
hum(c['germs'],c['chest'],200,900,.16);squish(c['germs']+.15,.28);bub(c['germs']+.4,.26,0,260);add(c['chest']-.1,whoosh(.9,200,2400),.34)
[bub(c['chest']+.10+i*.05,.12,rng.uniform(-.5,.5)) for i in range(12)];sleepb(c['why']+.1,.30)
# ride
d=c['patrol']-c['ride'];k=T(d);add(c['ride'],bp(nzz(d),160,1500)*(.35+.65*k/d)*np.minimum(1,np.minimum(k*5,(d-k)*10)),.48);[add(c['ride']+.2+i*.27,whoosh(.2,300,2600),.18,(-.5,.5)[i%2]) for i in range(10)];[bub(c['ride']+.1+i*.31,.14,.2*(-1)**i,280) for i in range(9)]
for i in range(3):lampon(c['patrol']+.10+.24*i,(-.2,.1,-.4)[i])
hum(c['patrol'],c['cgh'],90,300,.12)
# cough
a=c['cgh'];squish(a+.05,.3);squish(a+.32,.22);tinny(a+.2,.14,-.4);z=c['throws']+.06;add(z-.30,breath(.28),.45);cough(z-.06,.80);add(z+.05,whoosh(.6,400,2600),.30);[tinny(z+.1+i*.13,.22-.04*i,-.4) for i in range(4)]
add(c['big']-.05,whoosh(.5,400,5000),.45);cough(c['big']+.02,.6);squish(c['big']+.42,.4);[add(c['out']-.02+i*.05,key(),.4,-.5) for i in range(5)]
# carpet
for x,dp,ts in F.G2:squish(ts,.26,(x-150)/300)
beats(c['second'],c['sweep'],2.1,.15);beats(c['hairs'],c['sweep'],4.2,.12);hum(c['second'],c['sweep'],180,520,.12)
beats(c['sweep'],c['deep'],4.2,.13);hum(c['sweep'],c['deep'],200,1100,.20,0,.3,2.1);[bub(c['sweep']+.45+i*.28,.24,rng.uniform(-.4,.4),380) for i in range(5)];[tinny(c['sweep']+i*.4,.10) for i in range(5)]
# the cell that eats
add(c['deep'],whoosh(.8,200,2400),.42);add(F.SACT,thud(),.3);hum(F.SACT,c['clean'],80,260,.12)
for i,t in enumerate(np.arange(c['last'],c['morn'],.24)):squish(t,.13,-.4+.04*i);tinny(t+.08,.13,-.3+.04*i)
for ts in(F.T1,F.T2):add(ts-.1,whoosh(.2,200,1700),.3);squish(ts+.16,.6);add(ts+.24,thud(),.55);bub(ts+.34,.3,.1,200);bub(ts+.6,.15,.1,260)
add(c['morn'],bp(nzz(.8),700,3600)*np.hanning(int(.8*sr)),.18);cloth(c['clean']+.05,.4,.3);add(c['clean']+.15,breath(.6),.25)
for i in range(5):add(c['clean']+.25+i*.09,bp(nzz(.035),3000,5200)*np.hanning(int(.035*sr)),.12,.5)      # sparrows as dry chirr, no notes
# the smoker
def rasp(t,d=.9,g=.3):n=int(d*sr);k=np.arange(n)/sr;add(t,bp(nzz(d),180,900)*np.hanning(n)*(.6+.4*np.sign(np.sin(2*np.pi*31*k))),g)
rasp(c['man']+.1);rasp(c['man']+1.2,.8,.24);hum(c['man'],c['dam'],2500,7000,.05);[add(c['smoked']+.4+i*.11+rng.random()*.05,key(),.16,.4) for i in range(9)];add(c['smoked'],whoosh(.6,200,1500),.24)
hum(c['dam'],c['same'],110,380,.16);[add(c['dam']+.15+i*.21,key(),.22,rng.uniform(-.4,.4)) for i in range(5)]
t=c['slow'];[squish(t+.1+i*.42,.15*(1-.2*i)) for i in range(3)];add(t+.27,snap(),.4);add(t+.36,snap(),.4);add(t+.55,snap(),.7);add(t+.56,rev(thud(),.7,.5),.7);tinny(t+.6,.2)
hum(c['same'],c['stays']+.35,160,1200,.40);[bub(c['same']+.22+i*.03,.1,rng.uniform(-.4,.4)) for i in range(12)]
t=c['stays']+.60;squish(t,.75);add(t,thud(),.6);[squish(t+.1+i*.09,.15,rng.uniform(-.5,.5)) for i in range(8)]
for j,ts in enumerate((.30,.52,.74,.96)):[bub(c['mult']+ts+i*.02,.13+.02*j,rng.uniform(-.7,.7),240+60*j) for i in range(5+3*j)];squish(c['mult']+ts,.2+.07*j)
hum(c['fill'],c['fever'],140,700,.36,0,.4,3.);[bub(c['fill']+.05+i*.055,.13,rng.uniform(-.6,.6),180) for i in range(20)]
rasp(c['fever']+.05,.5,.35);add(c['fever']+.05,servo(.4),.07);[bub(c['fever']+.15+i*.13,.12,.3,500) for i in range(3)]
for ts in(.14,.44):cough(c['wet']+ts-.02,1.);squish(c['wet']+ts+.05,.45)
add(c['pain'],breath(.6),.2);add(c['pain']+.12,thud(),.5);add(c['brin'],breath(.6),.22);[add(c['brin']+.05+i*.13,bp(nzz(.09),500,1800)*np.hanning(int(.09*sr)),.17,-.3) for i in range(6)];[add(x,thud(),.4) for x in(c['brin']+.05,c['brin']+.45)]   # pleural rub: creaking leather
cloth(c['caught'],.12,.3);add(c['caught']+.08,thud(),.4);add(c['maybe'],whoosh(.14,600,4000),.4);add(c['maybe']+.10,thud(),.7);add(c['maybe']+.10,snap(),.6)
hum(c['often'],c['changed'],120,420,.16);[squish(c['often']+.15+i*.15,.12,rng.uniform(-.4,.4)) for i in range(11)]
beats(c['changed'],c['changed']+.6,4.2,.14);squish(c['changed']+.7,.2);add(c['changed']+.02,thud(),.4)
add(c['treat'],servo(.28),.10);add(c['treat']+.26,snap(),.5);add(c['treat']+.30,whoosh(.25,400,3000),.35);add(c['treat']+.55,thud(),.55);[tinny(c['treat']+.6+i*.06,.10) for i in range(4)];[add(c['treat']+.6+i*.1,key(),.25,-.4) for i in range(6)]
hum(c['fix'],c['quit'],180,900,.18);beats(c['fix']+.35,c['quit'],4.2,.17);lampon(c['fix']+.5);[tinny(c['fix']+.15+i*.2,.15,-.4+.15*i) for i in range(5)]
add(c['quit']+.12,whoosh(.16,300,2000),.3);n=int(.4*sr);add(c['quit']+.22,bp(nzz(.4),2200,8000)*np.exp(-np.arange(n)/sr*8),.42);add(c['quit']+.22,thud(),.45);[add(c['quit']+.3+i*.05,key(),.3) for i in range(6)]
cloth(c['vac'],.18,.4);add(c['vac']+.14,thud(),.4);[(add(c['vac']+.30+i*.30,bp(nzz(.1),1500,5000)*np.hanning(int(.1*sr)),.4),add(c['vac']+.40+i*.30,snap(),.3)) for i in range(2)]
rasp(c['ton']+.05,.6,.2);add(c['ton']+.42,snap(),.8);add(c['ton']+.43,thud(),.4);add(c['ton']+.52,whoosh(.24,400,4200),.4,.3);tinny(c['ton']+.72,.35,.4);squish(c['ton']+1.0,.25,.3);bub(c['ton']+1.25,.25,.3,300)
hum(c['well'],LOOP,90,320,.12);sleepb(c['well']+.15,.32)
done('/home/claude/px/vid/nightpatrol/mix.wav',((c['ride'],c['patrol']),(c['cgh'],c['second']),(c['sweep'],c['clean']),(c['slow'],c['fever'])))
