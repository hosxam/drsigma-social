import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('fiveheads','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F,math
c=C;U=rng.uniform
for k in('coin','put','she','some','one','all','beg','cant','you','nob','pat','look','end'):cut(c[k])
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def clink(g=1.,f=1.):
    """small metal disc: inharmonic partials, very short, never a tune"""
    t=T(.35);p=(3170,4630,6240,8110,10350);return g*(sum(np.sin(2*np.pi*q*f*U(.985,1.015)*t+U(0,6))*np.exp(-t*(16+7*i))/(1+.5*i) for i,q in enumerate(p))*.32+.5*nz(.35,2500,9000,120))
def slap(g=1.):return g*(np.pad(nz(.12,500,3200,48),(0,int(.05*sr)))[:int(.16*sr)]*.9+thud()[:int(.16*sr)]*.7)
def flick():return np.pad(clink(.5,1.1),(0,0))+.4*np.pad(snap(),(0,int(.35*sr)-int(.05*sr)))[:int(.35*sr)]
def whirl(d,r=17,g=1.):
    """a coin turning in the air: fluttering breath of metal"""
    t=T(d);n=bp(rng.standard_normal(len(t)),2200,7500);return g*n*(.5+.5*np.sin(2*np.pi*r*t))**3*np.minimum(1,np.minimum(t,d-t)*14)
def room(d):t=T(d);n=rng.standard_normal(len(t));return (bp(n,180,700)+.4*bp(np.roll(n,555),700,1800))*(.75+.25*np.sin(2*np.pi*.6*t))*np.minimum(1,np.minimum(t/.15,(d-t)/.15))
def step(g=1.):return g*(nz(.09,140,700,45)+.4*nz(.09,900,3000,80))
def creak():t=T(.10);return bp(np.sign(np.sin(2*np.pi*(150-300*t)*t)),300,1500)*np.exp(-t*30)
# hook
add(0,whirl(.30,19),.45);h=F.HIT0;add(h,slap(),1.1);add(h+.01,clink(.7),.55);add(h,rev(thud(),.8,.5),.75);add(h+.45,snap(),.3);add(h+.03,key(),.7)
add(c['ch'],whoosh(.25,300,2400),.2);add(c['ch']+.12,thud(),.45)
x=c['no1'];
for d in(0,.16):add(x+d,whoosh(.16,900,6000),.42);add(x+d+.06,snap(),.75)
add(c['no1']+.22,flick(),.8);add(c['no1']+.25,whirl(c['put']-c['no1']-.3,13),.34);add(c['coin']+.1,whoosh(.6,200,2600),.22)
# people arrive, one footstep each
for i in range(32):add(c['ppl']-.10+(i+1)*.90/32,step(),.30*U(.7,1),-.7+.2*(i%8))
add(c['ppl'],room(c['eve']-c['ppl']),.09)
for i in range(32):add(c['give']+.38+.02*i,clink(1,U(.92,1.1)),.09,-.7+.2*(i%8))
# five rounds
add(c['eve'],room(c['she']-c['eve']),.08)
for k,a in enumerate(F.TK):
    for j in range(8):add(a+U(0,.05),flick(),.10,-.7+.2*j)
    add(a,whirl(.32,16),.22)
    for j in range(8):add(a+.29+U(0,.05),clink(1,U(.92,1.1)),.11,-.7+.2*j)
    n=int((F.OUT==k).sum())
    for j in range(max(1,n)):add(a+.42+U(0,.07),step(),.34,U(-.7,.7))
    for j in range(max(1,n//3)):add(a+.46+U(0,.06),creak(),.10,U(-.7,.7))
    add(a+.42,snap(),.5);add(a+.44,key(),.7)
add(F.TK[4]+.45,whoosh(.55,300,3000),.28)
# magic, then not
m0,m1=c['she']+.1,c['no2'];t_=T(m1-m0);add(m0,bp(rng.standard_normal(len(t_)),5000,11000)*(.5+.5*np.sin(2*np.pi*7*t_))*np.minimum(1,np.minimum(t_*3,(m1-m0-t_)*30)),.16)
for t in np.arange(m0,m1,.11):add(t,clink(1,U(1.2,1.7)),.05,U(-.7,.7))
add(m1,whoosh(.25,300,5000,0),.35);add(m1+.27,clink(1,.8),.55);add(m1+.27,nz(.1,300,1500,50),.5);add(m1+.43,clink(1,.85),.25);add(m1+.52,clink(1,.85),.12)
# four other rooms
add(c['some'],room(c['one']-c['some']),.08)
for k in range(4):a=c['some']+k*.39;add(a,whoosh(.18,700,4000),.18);add(a+.02,snap(),.5);[add(a+.05+.02*j,clink(),.12,U(-.5,.5)) for j in range(5*F.SEED_ROOMS[k][0])]
# one person, five coins
add(c['one'],nz(.3,200,900,12),.3)
for j in range(5):
    a=c['one']+.12+.30*j;add(a,clink(1,1.0),.42,-.5+.25*j);add(a,snap(),.35)
    if j<4:add(a+.02,flick(),.25,-.1);add(a+.02,whirl(.26,16),.2)
# coin turns into a tablet
d=(c['beg']-c['all'])*.62;add(c['all'],whirl(d*.55,9),.3);add(c['all']+d*.55,whoosh(.35,300,3000),.3);add(c['all']+d*.58,nz(.12,700,2600,40),.5);add(c['all']+d,thud(),.3)
# trial
for i in range(32):add(c['beg']+.25+.02*i,nz(.04,900,3500,90),.16,-.7+.2*(i%8))
add(c['beg'],room(c['then']-c['beg']),.07);a=c['noth'];add(a,rev(thud(),.4,.4),.7);add(a,snap(),.8)
for i in range(16):add(a+.45*i/32*2,nz(.03,2500,7000,120),.12,-.6+.04*i)
add(c['how']-.33,whoosh(.5,2600,300,0) if False else whoosh(.45,300,3200,0),.32);add(c['then']+.05,servo(.3),.08);add(c['big'],snap(),.4)
for i in range(0,100,2):add(c['how']-.15+2.35*i/112,key(),.26,-.7+.15*(i%10))
for j in range(4):a=c['four']-.10+.24*j;add(a,clink(1,.9),.36,U(-.5,.5));add(a,snap(),.55);add(a,thud(),.3)
# the pile
for i in range(100):add(c['tells']+.42+.30*F.RN[i][0],nz(.03,900,4000,100),.13,(F.PILE[i][0]-135)/140)
add(c['tells']+.04,whoosh(.6,250,2200),.22)
for s in(0,.06,.12,.18):add(c['tells']+.55+s,key(),.4)
# wrong card
add(c['cant'],thud(),.45);x=c['can2']
for d in(0,.16):add(x+d,whoosh(.16,900,6000),.42);add(x+d+.06,snap(),.75)
# old film, backwards
for t in np.arange(c['you'],c['nob'],1/16):add(t,key(),.13,.3);add(t+.02,nz(.02,300,1200,140),.07,.3)
add(c['you'],servo(.40),.10);add(c['you']+.42,rev(thud(),.4,.4),.7);add(c['you']+.42,snap(),.6)
# the same p, two sizes
for j in range(2):a=c['nob']+.05+.30*j;add(a-.05,whoosh(.2,300,2500),.2,-.4+.8*j);add(a+.05,nz(.3,160,900,9),.35,-.4+.8*j);add(a+.32,thud(),.3+.3*j,-.4+.8*j)
add(c['pat']+.45,drop(380),.22,.4);add(c['pat']+.2,breath(.8),.05)
# size and range
add(c['look'],whirl(.42,12),.3);add(c['look']+.42,clink(1,.95),.5);add(c['size'],whoosh(.28,500,3500),.25);add(c['size']+.28,snap(),.4);t_=T(.42);add(c['rng'],bp(rng.standard_normal(len(t_)),300,1600)*np.sin(np.pi*t_/.42),.35);add(c['rng']+.40,snap(),.6,-.5);add(c['rng']+.42,snap(),.6,.5)
# five heads again, and up it goes
e=F.ES;add(e-.32,whirl(.32,19),.4);add(e,slap(),1.0);add(e+.01,clink(.7),.5);add(e,rev(thud(),.6,.4),.5);u=c['toss'];add(u,flick(),.9);add(u+.03,whirl(D-u-.03,16),.38)
done('/home/claude/px/vid/fiveheads/mix.wav')
