import sndlib as L;L.load('quietsmile','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;c['loop']=D-.36
for k in('so','because','older','but','imm','all','look','bact','frm','cant','lookf','under','cu','at3','full','abx','lovely','enjoy'):cut(c[k])
def nb(d,l,h):t=T(d);return bp(rng.standard_normal(len(t)),l,h)
def env(d,a=6,b=6):q=T(d);return np.minimum(1,np.minimum(q*a,(d-q)*b))
def rustle(t,g=.2,d=.4,p=0.):q=T(d);add(t,nb(d,900,5200)*np.sin(np.pi*q/d)*(.5+.5*np.abs(np.sin(2*np.pi*9*q))),g,p)
def bubbles(a,b,r=7,g=.05):
    t=a
    while t<b:add(t,drop(260+280*rng.random()),g,rng.uniform(-.6,.6));t+=rng.uniform(.5,1.5)/r
def water(a,b,g=.12,l=350,h=2600):d=b-a;q=T(d);add(a,nb(d,l,h)*env(d)*(.65+.35*np.sin(2*np.pi*2.3*q+np.sin(5*q))),g)
def swarm(a,b,g0=.03,g1=.10):
    t=a
    while t<b:add(t,nb(.05,900,3600)*np.hanning(int(.05*sr)),g0+(g1-g0)*(t-a)/(b-a),rng.uniform(-.7,.7));t+=.045+.05*rng.random()
def blip(t,g=.24):add(t,beep(1900,.09),g);add(t+.13,beep(1900,.09),g)          # the thermometer
def plop(t,g=.6):add(t,thud(),g);add(t+.01,snap(),g*.5)
def giggle(t,g=.16):
    """soft breathy baby puff"""
    for i in range(3):d=.10;q=T(d);f=430+40*i;add(t+i*.14,(bp(rng.standard_normal(len(q)),500,2400)*.6+.30*np.sin(2*np.pi*(f*q+500*q*q)))*np.sin(np.pi*q/d)**2,g*(1-.15*i),.05)
def scr(t,g=.4,d=.16):add(t,nb(d,1400,5200)*env(d,30,12),g)
# hook
blip(.17,.30);add(0,whoosh(.25,500,5000),.4);giggle(.42,.2);rustle(.30,.18,.35)
rustle(c['milk'],.25,.25);q=c['milk']+.22
while q<c['smil']-.15:add(q,nb(.09,350,1500)*np.hanning(int(.09*sr)),.26);add(q+.10,drop(300),.05);q+=.30
add(c['smil']-.1,whoosh(.25),.3);giggle(c['smil']+.25,.22)
# clinic: car seat handle, sleeve, palm
add(c['so']+.08,snap(),.5);add(c['so']+.18,thud(),.4);rustle(c['so']+.35,.35,.35,.4);add(c['so']+.62,rev(thud(),.4,.4),.5,.3)
# the number
for i in range(2):add(c['num']+.0+i*.08,snap(),.4)
blip(c['num']+.22,.34);add(c['num']+.22,rev(thud(),.6,.6),.9);q=c['num']+.62
# older child: smile goes
rustle(c['older']+.1,.2,.3);add(c['face']+.42,breath(.7,0),.16);add(c['older']+.08,snap(),.4);add(c['but']+.08,nb(.4,900,3600)*env(.4),.16);add(c['but']+.46,snap(),.45)
add(c['imm']-.32,whoosh(.45,200,3000),.45)
# guard post: pages, stamp of the barrier, the germ
t=c['imm']+.2
while t<c['all']-.2:rustle(t,.26,.30,.25);t+=1/.55
add(c['imm']+.2,thud(),.35);water(c['imm'],c['all'],.09,120,800);swarm(c['germ']-.1,c['all'],.05,.12);add(c['into'],whoosh(.4,200,1800),.35);add(c['into']+.05,drop(240),.12)
add(c['warm'],breath(.8,0),.14);giggle(c['warm']+.25,.15)
# scan
d=.75;q=T(d);add(c['look']+.1,nb(d,1800,6000)*env(d)*(.6+.4*np.sin(2*np.pi*30*q)),.14)
for k,o in(('throat',.28),('ears',.26)):add(c[k]-.05,snap(),.45);scr(c[k]+o);scr(c[k]+o+.10);add(c[k]+o+.1,thud(),.4)
add(c['urine'],rev(drop(420),.5,.5),.35);add(c['urine']+.05,thud(),.5);bubbles(c['urine'],c['bact'],8,.06);add(c['bact']-.2,whoosh(.3,200,2500),.4)
# climb
water(c['bact'],c['frm'],.10,250,1800);swarm(c['bact']+.1,c['kid'],.05,.13);bubbles(c['bact'],c['frm'],7,.05);swarm(c['kid'],c['frm'],.10,.17);add(c['kid']-.1,whoosh(.6,200,2600),.35);add(c['blad']+.05,thud(),.4);add(c['kidn']+.1,rev(thud(),.5,.5),.6)
swarm(c['frm'],c['thin'],.08,.12);water(c['frm'],c['cant'],.11,120,900)
for i in range(3):add(c['frm']+.3+i*.33,thud(),.28,-.3)
add(c['thin']+.10,nb(.24,300,2600)*np.exp(-T(.24)*14),.55);add(c['thin']+.45,whoosh(.4,150,1600),.4)
for i in range(3):add(c['thin']+.72+i*.38,drop(230),.14,.3)
# outside
rustle(c['cant']+.2,.15,.4);rustle(c['point'],.2,.3);add(c['point'],snap(),.2);blip(c['just']+.05,.22);add(c['just'],breath(.9,0),.14);giggle(c['smiles']+.05,.2)
plop(c['lookf']+.02,.7);scr(c['test']-.2,.6,.12);scr(c['test']-.04,.6,.12);add(c['test']-.06,rev(thud(),.4,.4),.6)
# cot
add(c['under']+.05,nb(.4,900,3600)*env(.4),.16);add(c['under']+.48,snap(),.4);add(c['hosp'],rev(thud(),.5,.5),.6);add(c['hosp']+.05,ting((2100,3300)),.05);rustle(c['hosp']+.2,.2,.4);add(c['how']-.1,whoosh(.35),.3);giggle(c['how']+.35,.2)
# pot, tube
plop(c['cu']+.15,.7);t=c['cu']+.2
while t<c['cu']+.72:add(t,drop(420+200*rng.random()),.22,-.15);t+=.075
add(c['cu']+.82,thud(),.5);add(c['cu']+.84,snap(),.7)
plop(c['cb']+.15,.6);water(c['cb']+.16,c['cb']+.64,.30,300,2400);bubbles(c['cb']+.16,c['cb']+.64,14,.06);add(c['cb']+.66,snap(),.4)
add(c['at3']+.05,nb(.4,900,3600)*env(.4),.16);add(c['at3']+.48,snap(),.45);add(c['at3']+.5,breath(.7,1),.10)
for i in range(2):add(c['at3']+.2+i*.62,drop(520),.16,.4)
for j in range(3):plop(c['full']+.18+j*.20,.6)
# vein
water(c['abx'],c['lovely'],.14,150,1100);add(c['abx'],whoosh(.8,300,3400),.35);t=c['abx']+.35
while t<c['lovely']-.2:add(t,nb(.07,1200,5200)*np.exp(-T(.07)*50),.34,rng.uniform(-.6,.6));add(t,drop(500),.08);t+=.11+.05*rng.random()
giggle(c['lovely']+.35,.22);rustle(c['enjoy']+.1,.2,.4);add(c['send'],whoosh(.25),.35);plop(c['send']+.2,.6);add(c['last'],thud(),.5);add(c['last']+.05,snap(),.75);blip(c['last']+.45,.24);add(c['loop'],whoosh(.34,500,4000),.3)
done('/home/claude/px/vid/quietsmile/mix.wav',((c['imm'],c['all']),(c['bact'],c['cant']),(c['abx'],c['lovely'])))
