import sndlib as L;L.load('steaksoup','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;END=c['l3']+.62;TT0=F.TT0
for k in('nobody','thinks','come','here','big','small','liq','order','both','belt','isnt','think','book','sees','bar','ask','ans'):cut(c[k])
cut(c['summer']+.12);cut(c['now']+.15);cut(END)
nz_=lambda d:rng.standard_normal(int(d*sr))
def env(a,d,k=16):return a*np.exp(-np.arange(len(a))/sr*k)
def clink(t,g=.3,p=0.,f=2100):      # fork on china: short, inharmonic
    x=T(.22);add(t,sum(np.sin(2*np.pi*f*q*x)*np.exp(-x*(26+9*i)) for i,q in enumerate((1,1.83,2.71,3.94)))/4+env(bp(nz_(.22),3000,9000),0,120)*.6,g,p)
def whump(t,g=.6):add(t,thud(),g);add(t,env(bp(nz_(.25),60,300),0,14),g)
def squish(t,g=.3,p=0.):add(t,env(bp(nz_(.22),180,1100),0,16),g,p);add(t+.02,drop(230),g*.3,p)
def bub(t,g=.05,p=0.):add(t,drop(340+rng.random()*420),g,p)
def rush(a,b,g=.3,l=180,h=1500):d=b-a;x=bp(nz_(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*6,(d-k)*8))*(.7+.3*np.sin(2*np.pi*1.7*k)),g)
def slide(t,g=.35,p=0.):add(t,bp(nz_(.24),400,2600)*np.hanning(int(.24*sr)),g,p)
def beat(t,g=.25):add(t,thud(),g);add(t+.17,thud(),g*.55)
def crunch(t,g=.25):
    for j in range(5):add(t+j*.018+rng.random()*.008,snap(),g*(1-.13*j),rng.uniform(-.2,.2))
    add(t,env(bp(nz_(.12),200,900),0,30),g)
def stretch(t,d,g=.3):x=bp(nz_(d),120,520);k=np.arange(len(x))/sr;add(t,x*(.5+.5*np.sin(2*np.pi*(9+7*k/d)*k))*np.sin(np.pi*k/d),g)
# the plate
add(0,whoosh(.24,400,4200),.5,.3);add(.20,key(),.5);whump(.40,.8);clink(.40,.75,.0);clink(.47,.35,.1,2600);clink(.56,.18,.1,2300);[bub(.44+j*.04,.08,rng.uniform(-.4,.4)) for j in range(5)]
add(.85,whoosh(.6,250,1800,0),.22,.5)
slide(c['summer']+.02,.6,-.4);slide(c['summer']+.12,.5,.4);clink(c['summer']+.24,.25);squish(c['summer']+.25,.18)
slide(c['now']+.05,.6,-.4);slide(c['now']+.15,.5,.4);clink(c['now']+.27,.22,0,1500);add(c['soup']+.18,drop(420),.3);clink(c['soup']+.24,.22,.3,2500);[bub(c['soup']+.3+j*.09,.10) for j in range(4)]
# him
for t in np.arange(c['nobody']+.1,c['thinks'],.5):add(t,key(),.35,-.5)
add(c['nobody']+.5,breath(.7,0),.06)
n=int((c['come']-c['thinks'])*1.55)+2
for i in range(int(c['thinks']*1.55),int(c['come']*1.55)+1):
    t=i/1.55+.40
    if c['thinks']<t<c['come']-.1:crunch(t,.22)
for t in np.concatenate([np.arange(c['thinks']+.1,c['chews'],.4),np.arange(c['chews'],c['come'],.13)]):add(t,key(),.28,-.5)
# down
add(c['come']+.05,whoosh(1.2,160,1700,0),.45);squish(c['come']+.34,.55);rush(c['come']+.4,TT0,.22);[squish(c['come']+.6+j*.27,.22) for j in range(3)];beat(c['come']+.7,.3)
rush(TT0,c['here'],.17,140,1000)
for t in np.arange(TT0+.1,c['here'],.78):beat(t,.24)
stretch(c['stretch'],.85,.8);add(c['piece'],whoosh(.5,200,2400),.6);whump(c['piece']+.12,.55);squish(c['piece']+.45,.5);stretch(c['walls'],.8,1.);squish(c['walls']+.3,.35);add(c['slides']+.25,whoosh(.9,180,2200,0),.45);squish(c['slides']+.27,.6);[bub(TT0+.2+j*.33,.06,rng.uniform(-.6,.6)) for j in range(16)]
# the wall
rush(c['here'],c['big'],.12,150,900)
for j in range(12):squish(c['grow']-.05+j*.11,.13+.015*j,.3)
for t in np.arange(c['here']+.1,c['big'],.75):beat(t,.18)
stretch(c['part'],.8,.8);whump(c['stop']+.05,.9);squish(c['stop']+.06,.7);stretch(c['stop']+.1,.6,.5)
# the hole
a=c['big'];add(a+.10,whoosh(.36,300,3000),.5);whump(a+.44,1.);squish(a+.45,.8);add(a+.46,snap(),.5)
whump(c['stick'],.45);add(c['stick'],snap(),.6)
stretch(c['small']+.05,.8,1.);[squish(c['small']+.1+j*.16,.25) for j in range(5)]
add(c['bst'],whoosh(.30,350,3200),.45);whump(c['bst']+.30,.75);squish(c['bst']+.31,.6);add(c['bst']+.33,snap(),.6)
rush(c['liq']+.1,c['order']-.05,.6,350,3000);[bub(c['liq']+.35+j*.07,.14,rng.uniform(-.5,.5)) for j in range(16)];add(c['liq']+.56,snap(),.5)
# the clue
for t in(c['sol']+.05,c['sol']+.32,c['late']+.1):whump(t,.5);add(t,snap(),.65)
stretch(c['sol'],1.4,.5);stretch(c['means'],1.2,1.);[bub(c['order']+.1+j*.29,.10) for j in range(15)]
for t in np.arange(c['means'],c['both']-.1,.5):beat(t,.42)
rush(c['both']+.05,c['both']+.6,.6,250,2200);squish(c['both']+.4,.5);[bub(c['both']+.5+j*.19,.11,rng.uniform(-.5,.5)) for j in range(13)]
for t in(c['both']+.25,c['both']+.32,c['both']+.39):add(t,snap(),.5)
stretch(c['muscle'],1.1,.35)
# the belt
slide(c['belt']+.1,.35)
for h in(c['two']-.02,c['two']+.24):add(h-.12,whoosh(.14,500,4000),.4,.4);whump(h,1.);add(h,snap(),.9);crunch(h+.01,.35)
slide(c['two']+.46,.7,-.2);clink(c['two']+.75,.3,-.4,1700)
# not that
for t,o in((c['isnt'],.42),(c['tab'],.34)):
    add(t+.05,thud(),.3)
    for d in(0,.16):add(t+o+d,whoosh(.16,900,6000),.5);add(t+o+.06+d,snap(),.85)
for t in(c['isnt']+.3,c['isnt']+1.1):clink(t,.12,.3,2500)
whump(c['tab']+.20,.55);[add(c['tab']+.2+j*.03,key(),.7,-.4) for j in range(6)]
# think cancer
whump(c['think']+.02,.9)
for t in np.arange(c['think']+.1,c['until'],.34):beat(t,.5)
add(c['until']-.05,servo(.75),.16);rush(c['until'],c['book'],.2,300,1800);squish(c['cam']+.1,.35)
slide(c['book']+.02,.5);whump(c['book']+.36,1.);add(c['book']+.36,snap(),.8)
add(c['sees']+.05,servo(.35),.12);rush(c['sees'],c['bar'],.15,200,1100);add(c['takes']-.3,servo(.45),.14,.3);add(c['takes']+.28,snap(),.9);add(c['takes']+.29,key(),.8);squish(c['takes']+.31,.4);add(c['takes']+.42,whoosh(.5,300,2200,0),.25,.4)
# barium, him, the list
rush(c['bar']+.05,c['bar']+.7,.45,300,1900);[bub(c['bar']+.1+j*.07,.09) for j in range(9)];add(c['bar']+.02,snap(),.6);whump(c['cant'],.5)
for t in np.arange(c['ask']+.1,c['ans'],.5):add(t,key(),.35,-.5)
def pen(t,d,g=.3):x=bp(nz_(d),2200,7000);k=np.arange(len(x))/sr;add(t,x*(.4+.6*np.abs(np.sin(2*np.pi*7*k)))*np.minimum(1,(d-k)*20),g,.1)
slide(c['ans']+.02,.35)
for i in range(3):add(c['ans']+.28+i*.3,snap(),.4);pen(c['ans']+.38+i*.3,.24,.16)
for t in(c['l1'],c['l2'],c['l3']):whump(t,.5);pen(t+.02,.13,.35)
for t in(c['l1']+.16,c['l2']+.16):pen(t,.15,.55)
pen(c['l3']+.22,.28,.5)
add(END,whoosh(.45,300,2600),.35,.4);clink(D-.10,.35,.0)
done('/home/claude/px/vid/steaksoup/mix.wav',((TT0,c['belt']),(c['sees'],c['bar'])))
