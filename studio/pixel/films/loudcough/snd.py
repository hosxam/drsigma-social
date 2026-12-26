import sndlib as L;L.load('loudcough','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;END=D-.62
_wh=whoosh
def whoosh(d=.4,l=300,h=3500,up=1):
    if h>1300:return _wh(d,l,h,up)
    q=T(d);return bp(rng.standard_normal(len(q)),l,h)*np.sin(np.pi*q/d)**2
def nb(d,l,h):t=T(d);return bp(rng.standard_normal(len(t)),l,h)
def env(d,a=6,b=6):q=T(d);return np.minimum(1,np.minimum(q*a,(d-q)*b))
def click(t,g=.8,p=0.):add(t,nb(.03,1800,7000)*np.exp(-T(.03)*170),g,p);add(t+.004,thud(),g*.45,p)
def clank(t,g=.4,p=0.):
    q=T(.5);add(t,(sum(np.sin(2*np.pi*f*q)*np.exp(-q*k) for f,k in((317,16),(823,22),(1391,30),(2237,40)))/4+.6*nb(.5,900,5000)*np.exp(-q*60)),g,p)
def room(a,b,g=.10,l=90,h=420):d=b-a;q=T(d);add(a,nb(d,l,h)*env(d,4,4)*(.6+.4*np.sin(2*np.pi*.8*q)),g*2)
def slash(t):add(t,whoosh(.16,900,6000),.40);add(t+.06,snap(),.7);add(t+.20,snap(),.6)
def pop(t,g=.5,p=0.):q=T(.09);add(t,np.sin(2*np.pi*(260*q+2600*q*q))*np.exp(-q*40)*np.minimum(1,q*500),g,p)
def door(t,g=1.):add(t,rev(thud(),.4,.45),1.5*g);add(t,nb(.16,120,900)*np.exp(-T(.16)*28),1.1*g);click(t+.01,.8*g);clank(t+.02,.18*g)
def rope(t,g=.3,p=0.):d=.28;q=T(d);add(t,nb(d,400,2600)*np.sin(np.pi*q/d)*(.4+.6*np.abs(np.sin(2*np.pi*19*q))),g,p)
def gasp(t,g=.4):add(t,breath(.34,1),g);add(t+.42,breath(.40,0),g*.6)
def waves(a,b,g=.10):
    d=b-a;q=T(d);add(a,nb(d,300,2200)*env(d,3,3)*(.35+.65*np.sin(np.pi*q/1.9)**2),g)
for k in('ward','he','two','out','eyes','right','joke','but','cl','thr','cough','some','sacs','wall','hours','xr','anti','prot','some1','br','home','noisy','wait'):cut(c[k])
cut(END)
def cough(t,g=1.,p=0.):
    """glottis snap, burst, rattle: a real cough shape, twice as short the second time"""
    d=.30;q=T(d);b=nb(d,260,2400)*np.minimum(1,q*300)*np.exp(-q*13);b=b+.7*nb(d,90,420)*np.exp(-q*17)*np.minimum(1,q*300);b*=1+.45*np.sin(2*np.pi*46*q);add(t-.10,breath(.12,1),.16*g,p);add(t,rev(b,.35,.35),1.5*g,p);add(t,thud(),.5*g,p)
def hissy(a,d,g):q=T(d);add(a,nb(d,1800,7000)*env(d,5,3)*(.7+.3*np.sin(2*np.pi*7*q)),g)
def plip(t,g=.5,p=0.):add(t,rev(drop(360),.5,.5),g,p);add(t+.05,drop(560),g*.4,p)
def birds(a,b):
    t=a
    while t<b-.2:
        f=rng.uniform(2600,3900);d=.07;q=T(d);add(t,np.sin(2*np.pi*(f*q+rng.uniform(-9000,9000)*q*q))*np.sin(np.pi*q/d)**2,.05,rng.uniform(-.7,.7));t+=rng.choice([.09,.13,.5,.8])
def slosh(a,b,g):d=b-a;q=T(d);add(a,nb(d,350,2600)*env(d,4,4)*(.4+.6*np.sin(np.pi*q/.7)**2),g)
# door bursts open, he coughs
door(.06,1.1);clank(.09,.5);add(.05,whoosh(.9,120,1500),1.1);hissy(.05,1.25,.22);cough(.62,.9,-.2);cough(1.02,.8,-.25)
for k in(.35,.60,.85,1.1):add(k,nb(.07,120,1400)*np.exp(-T(.07)*50),.5)
room(c['ward'],c['he'],.09);rope(c['ward']+.25,.30,.2);add(c['ward']+.5,nb(.35,1500,6500)*np.sin(np.pi*T(.35)/.35)*(.5+.5*np.sign(np.sin(2*np.pi*70*T(.35)))),.16,.25);add(c['why']+.85,whoosh(.25,400,3000),.25,.4)
birds(c['he'],c['two']);slosh(c['he'],c['two'],.34)
room(c['two'],c['out'],.26,50,240)
for d in(.4,1.1,1.9):add(c['two']+d,rev(drop(300),.8,.7),.16,.5)
add(c['cloud'],rev(thud(),.5,.5),1.0);add(c['cloud'],whoosh(1.2,90,1300),.9);hissy(c['cloud'],1.3,.30)
cough(c['out']+.05,.8);door(c['out']+.42,1.2);clank(c['out']+.44,.6);cough(c['eyes']+.12,.6);gasp(c['eyes']+.4,.3)
birds(c['right'],c['joke']);add(c['right'],whoosh(1.7,150,1500),.35);add(c['fresh']-.1,breath(.8,1),.5);click(c['oxy']+.02,.5);hissy(c['oxy']+.05,c['joke']-c['oxy']-.1,.10);slosh(c['wat']+.15,c['joke'],.75)
for i in range(9):add(c['wat']+.2+i*.13,drop(420+rng.uniform(0,300)),.13,rng.uniform(-.4,.4))
room(c['joke'],c['but'],.09);click(c['joke']+.3,.3)
for i in range(5):add(c['joke']+.38+i*.14,breath(.10,0),.30-.03*i)
slash(c['fine']+.42)
add(c['but'],whoosh(1.35,200,2600),.7);add(c['but']+.1,breath(1.1,1),.45)
for i in range(18):
    t=c['cl']-.05+i*.13
    if t<c['thr']:pop(t,.16,rng.uniform(-.6,.6));add(t+.02,nb(.22,2600,9000)*np.exp(-T(.22)*13),.16+.02*i,rng.uniform(-.6,.6))
hissy(c['acid'],c['thr']-c['acid'],.35);add(c['thr'],whoosh(1.6,120,1800),.55);hissy(c['burn'],c['cough']-c['burn'],.45)
for a in(.12,.62,1.12):cough(c['cough']+a,1.15)
add(c['some'],whoosh(1.2,90,900,0),.6);room(c['sacs'],c['xr'],.14,60,260);add(c['sacs'],breath(1.0,1),.28)
hissy(c['wall'],.8,.09)
for a,g,p in((c['d1']+.62,.75,-.2),(c['d2']+.62,.8,.2),(c['now']+1.1,.45,-.2),(c['cross']+1.15,.4,.2)):plip(a,g,p)
slosh(c['now']+.3,c['hours'],.16)
for i in range(16):plip(c['hours']+.05+i*.115,.12+.012*i,rng.uniform(-.7,.7))
slosh(c['hours'],c['xr'],.34);t=c['hours']
while t<c['xr']:add(t,snap(),.20,.5);t+=.09
add(c['xr']+.0,nb(.22,400,3800)*np.sin(np.pi*T(.22)/.22),.6);click(c['xr']+.22,.8);plip(c['clean']+.45,.22,.4);slash(c['clean']+.38)
click(c['anti']+.08,.7);add(c['anti']+.08,thud(),.6);room(c['anti'],c['prot'],.08);room(c['prot'],c['home'],.12,60,300)
for a in(c['prot']+.1,c['br']+.0):add(a,breath(.75,1),.32,-.3)
add(c['br']+.0,breath(.45,1),.45,-.2);click(c['ox2']+.2,.35);t=c['prot']
while t<c['home']:add(t,snap(),.17,.4);t+=.5 if t<c['night'] else .11
birds(c['home'],c['noisy'])
for i in range(4):add(c['home']+.12+i*.40,nb(.07,120,1300)*np.exp(-T(.07)*48),.5);rope(c['home']+.1+i*.40,.10,.2)
cough(c['noisy']+.10,1.15);cough(c['noisy']+.50,1.0)
room(c['wait'],END,.10,60,240);add(END,whoosh(.5,120,1200),.35);hissy(END,.6,.16)
done('/home/claude/px/vid/loudcough/mix.wav',[(c['sacs'],c['xr']),(c['wait'],END)])
