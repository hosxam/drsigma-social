import sndlib as L;L.load('dammedkidney','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;c['loop']=D-.62
for k in('ton','what','kid','but','shut','river','still','pus','adds','press','noway','push','shak','heart','fall','so','start','no','way','thin','or_','stays','alone','fev','loop'):cut(c[k])
def nb(d,l,h):t=T(d);return bp(rng.standard_normal(len(t)),l,h)
def env(d,a=6,b=6):q=T(d);return np.minimum(1,np.minimum(q*a,(d-q)*b))
def rustle(t,g=.2,d=.4,p=0.):q=T(d);add(t,nb(d,900,5200)*np.sin(np.pi*q/d)*(.5+.5*np.abs(np.sin(2*np.pi*9*q))),g,p)
def chatter(a,b,g=.16):
    t=a
    while t<b:add(t,snap(),g*rng.uniform(.6,1),rng.uniform(-.15,.15));t+=.066+.02*rng.random()
def water(a,b,g=.14,l=350,h=2600):
    d=b-a;q=T(d);add(a,nb(d,l,h)*env(d)*(.65+.35*np.sin(2*np.pi*2.3*q+np.sin(5*q))),g);bubbles(a,b,9,.045)
def bubbles(a,b,r=7,g=.05):
    t=a
    while t<b:add(t,drop(260+280*rng.random()),g,rng.uniform(-.6,.6));t+=rng.uniform(.5,1.5)/r
def rock(t,g=1.):add(t,rev(thud(),.7,.6),g);add(t,nb(.3,90,700)*np.exp(-T(.3)*13),g*.9);add(t+.02,nb(.12,1200,5200)*np.exp(-T(.12)*34),g*.35)
def swarm(a,b,g0=.03,g1=.10):
    t=a
    while t<b:add(t,nb(.05,900,3600)*np.hanning(int(.05*sr)),g0+(g1-g0)*(t-a)/(b-a),rng.uniform(-.7,.7));t+=.045+.05*rng.random()
def strain(a,b,g=.12):d=b-a;q=T(d);add(a,nb(d,70,420)*(q/d)**1.6*env(d,9,9)*(.7+.3*np.sin(2*np.pi*13*q)),g*2.4)
def beat(t,g=.5):add(t,thud(),g);add(t+.13,thud(),g*.55)
def slash(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+.06+d,snap(),.8)
def shiver(a,b):
    t=a;chatter(a,b)
    while t<b-.2:add(t,breath(.42,1),.12);add(t+.36,breath(.3,0),.08);t+=.75
# hook: glass thermometer shoots up, blanket, shaking
add(0,whoosh(.42,500,6500),.5);add(.40,snap(),.8);add(.40,ting((3100,4700)),.05);rustle(.08,.5,.4);rustle(.32,.3,.35,.2);shiver(.5,c['ton']);bubbles(.6,1.0,8,.03);add(.72,thud(),.4)
shiver(c['ton'],c['what']+.5);add(c['ton'],thud(),.6);add(c['what'],rev(thud(),.7,.6),.7);add(c['what']+.25,whoosh(.55,200,4200),.5)
# the river
water(c['kid'],c['but'],.12);add(c['kid']+.3,snap(),.35);water(c['runs'],c['but'],.12,600,4200);swarm(c['wash'],c['but'],.05,.04);add(c['runs'],whoosh(.6,300,3200),.25);add(c['wash']+.3,whoosh(.7,300,2600),.22)
j=c['stuck']
for i in range(9):add(c['but']+i*(j-c['but'])/9,nb(.04,900,4200)*np.exp(-T(.04)*90),.35,rng.uniform(-.3,.3))
water(c['but'],j,.10);rock(j,1.1);bubbles(j+.05,j+.5,14,.05);add(j+.1,snap(),.3)
rock(c['shut']+.05,.7);water(c['shut'],c['river'],.08,200,1200)
b=c['river']+.34;water(c['river']-.05,b,.30,300,5200);add(b-.3,whoosh(.3,200,2500),.4);rock(b,1.5);add(b,nb(.7,400,5200)*np.exp(-T(.7)*6),.55);bubbles(b+.1,c['still'],10,.06);water(b+.3,c['still'],.09,200,1100)
# still water, germs, pus
bubbles(c['still'],c['grow'],3,.05);swarm(c['grow']-.1,c['pus'],.05,.17);bubbles(c['grow'],c['pus'],8,.05);swarm(c['pus'],c['adds'],.12,.10)
t=c['pus']
while t<c['adds']:add(t,nb(.16,90,520)*np.hanning(int(.16*sr)),.35,rng.uniform(-.4,.4));t+=.17+.12*rng.random()
bubbles(c['adds'],c['press'],15,.06);swarm(c['adds'],c['press'],.06,.08)
strain(c['press'],c['push'],.16);bubbles(c['press'],c['noway'],9,.05);add(c['noway'],rev(thud(),.7,.7),.8);swarm(c['noway'],c['push'],.10,.12)
q=c['push']
while q<c['thru']:add(q,thud(),.35,rng.uniform(-.4,.4));add(q,nb(.07,200,1200)*np.exp(-T(.07)*50),.3);q+=.17+.09*rng.random()
for i,g in enumerate((-.35,0,.3)):add(c['thru']-.40+i*.16,nb(.22,300,2600)*np.exp(-T(.22)*16),.6,g)
swarm(c['thru'],c['shak'],.12,.12);add(c['blood']-.05,whoosh(.5,120,1500),.45);add(c['blood'],rev(thud(),.8,.8),.9);water(c['blood'],c['shak'],.10,120,800)
shiver(c['shak'],c['heart']);add(c['shak'],thud(),.6)
q=c['heart']
while q<c['so']-.1:beat(q,.85 if q<c['fall'] else .55);q+=1/2.75
add(c['fall'],whoosh(1.2,200,1800,0),.30)
for i in range(9):add(c['fall']+.15+i*.13,nb(.05,300,1400)*np.exp(-T(.05)*70),.28)
shiver(c['fall'],c['so']);shiver(c['so'],c['morn'])
add(c['so'],snap(),.8);add(c['so'],whoosh(.2),.3);slash(c['morn']+.30)
# drip
add(c['start'],thud(),.4)
q=c['start']+.1
while q<c['no']-.05:add(q,drop(420),.22,.1);q+=1/6.6
add(c['now']+.05,rev(thud(),.4,.4),.5)
q=c['no']
while q<c['way']-.15:add(q,nb(.03,2200,7000)*np.exp(-T(.03)*150),.22,rng.uniform(-.5,.5));q+=.05+.03*rng.random()
add(c['drainw'],rev(thud(),.7,.7),.8);strain(c['no'],c['way'],.08)
water(c['way'],c['thin'],.09,120,800);strain(c['way'],c['thin'],.12);add(c['ton2']-.1,thud(),.5);add(c['ton2']-.06,snap(),.5)
def glide(a,b,g=.13):d=b-a;add(a,nb(d,700,3000)*env(d,8,8)*(.75+.25*np.sin(2*np.pi*11*T(d))),g)
glide(c['thin'],c['or_']-.32,.15);add(c['thin']+.72,nb(.2,900,4600)*np.hanning(int(.2*sr)),.35);add(c['or_']-.34,snap(),.5);bubbles(c['or_']-.4,c['or_'],8,.05)
add(c['or_']+.14,nb(.12,300,2400)*np.exp(-T(.12)*32),.5);glide(c['or_']+.05,c['strt']+.55,.14);add(c['strt']+.05,rev(nb(.12,250,2000)*np.exp(-T(.12)*30),.4,.4),.6);add(c['strt']+.6,snap(),.5)
water(c['drains'],c['stays'],.26,250,3200);bubbles(c['drains'],c['stays'],16,.06);add(c['drains']+.05,hiss(1.4)*np.linspace(1,0,int(1.4*sr)),.10);add(c['drop'],whoosh(.8,200,2200,0),.25)
water(c['stays'],c['alone'],.09,400,2600);add(c['stays']+.56,snap(),.6);add(c['stays']+.6,nb(.1,1500,6000)*np.exp(-T(.1)*40),.25);add(c['until']+.5,shimmer(.4),.04)
add(c['alone'],breath(.9,0),.14);add(c['alone']+.3,thud(),.3)
add(c['fev'],whoosh(.42,500,6500),.45);add(c['fev']+.42,snap(),.7);add(c['fev']+.42,rev(thud(),.6,.6),.7);shiver(c['fev']+.1,c['loop'])
rustle(c['loop']+.1,.08,.35);add(D-.2,whoosh(.2,900,5000),.2)
done('/home/claude/px/vid/dammedkidney/mix.wav',((c['kid'],c['but']),(c['shut'],c['shak']),(c['way'],c['thin']),(c['drains'],c['alone'])))
