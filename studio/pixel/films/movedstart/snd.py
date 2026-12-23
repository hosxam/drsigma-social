import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('movedstart','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;U=rng.uniform
for k in('fin','twice','first','find','begin','die1','same','but','fine','findit','start2','die2','mir','go','only','so','ask','sw'):cut(c[k])
cut(c['press']-.42)
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def click():t=T(.09);return bp(rng.standard_normal(len(t)),1800,7000)*np.exp(-t*110)+.6*np.sin(2*np.pi*(310*t-500*t*t))*np.exp(-t*60)
def tk(g=1):return nz(.03,2400,8000,210)*g
def wind(d,l=180,h=900):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t,d-t)*4)*(.7+.3*np.sin(2*np.pi*.7*t))
def step(t,g=.5,p=0):add(t,nz(.09,180,900,48),g,p);add(t+.012,nz(.07,1200,4200,70),g*.35,p)
def ticks(a,b,dt=.2,g=.22,p=0):
    for i,t in enumerate(np.arange(a,b,dt)):add(t,tk(),g*(1 if i%2 else .7),p)
def press(t):add(t,click(),1.0);add(t+.01,thud(),.55);add(t+.10,snap(),.35)
def flick(a,n,d,g=.4):
    for i in range(n):add(a+d*i/n,click()[:1800],g*(.6+.4*i/n),-.1)
def crossed(a):
    for d in(0,.16):add(a+d,whoosh(.16,900,6000),.45);add(a+d+.06,snap(),.8)
def slam(t):add(t-.24,whoosh(.28,300,3000),.34);add(t,rev(thud(),.6,.5),1.0);add(t,nz(.3,400,2600,16),.45);add(t+.05,nz(.5,1500,7000,9),.10)
for a,b in((c['fin'],c['find']),(c['begin'],c['press']-.42),(c['die1'],c['findit']),(c['start2'],c['mir']),(c['go'],c['ask'])):add(a,wind(b-a),.09)
def birds(a,b):
    for t in np.arange(a+.3,b-.3,1.7):
        for j in range(2):q=T(.07);add(t+U(0,.3)+j*.11,np.sin(2*np.pi*(3300+U(-250,250))*q+3*np.sin(2*np.pi*34*q))*np.sin(np.pi*q/.07)**2,.018,U(-.8,.8))
birds(c['twice'],c['find']);birds(c['go'],c['so'])
# hook
add(.12,whoosh(.24,400,3600),.30);press(.34);flick(.36,7,.36);add(.74,rev(thud(),.7,.6),.5);ticks(1.1,c['fin']-.1,.2,.28)
for i in range(4):step(c['fin']+.04+i*.16,.5,U(-.3,.3))
add(c['fin']+.75,whoosh(.4,200,1600,0),.16);add(c['fin']+1.15,nz(.16,250,1300,26),.45);add(c['fin']+1.17,thud(),.35);add(c['how']+.1,whoosh(.4,200,1500),.18)
add(c['twice']+.2,whoosh(.45,500,4000),.35);add(c['twice']+.6,snap(),.4)
# run 1
for t in np.arange(c['first']+.1,c['sixty']+.40,.40):step(t,.55,U(-.15,.15))
x=c['sixty']+.42
def cough(t,g=.7):add(t,rev(nz(.20,350,2600,17)*np.minimum(1,T(.20)*160),.3,.2),g);add(t+.02,nz(.16,120,500,20),g*.7)
for i in range(3):cough(x+.52+i*.46,.42 if i==1 else .55)
add(c['find']+.1,wind(c['begin']-c['find']-.1,120,420),.25);add(c['find']+.35,rev(thud(),.7,.6),.6);add(c['find']+.85,thud(),.25)
slam(c['begin']+.26);p=c['press']+.10;add(p-.2,whoosh(.2,500,3000),.2);press(p);ticks(p+.2,c['die1'],.2,.32)
for i in range(7):step(c['die1']+.1+i*.125,.38,.2)
flick(c['die1']+.1,3,.9,.45);b=c['die1']+.95;add(b+.3,nz(.16,250,1300,26),.42,.3);add(b+.32,thud(),.3,.3)
# rewind
d=c['same']-c['rew'];t_=T(d);add(c['rew'],bp(rng.standard_normal(len(t_)),700,5200)*(.5+.5*np.sign(np.sin(2*np.pi*(16+22*t_)*t_)))*np.minimum(1,np.minimum(t_*8,(d-t_)*10))*(.30+.70*np.clip((t_-.62)*8,0,1)),.22);ticks(c['rew']+.66,c['same']-.05,.05,.24);add(c['same']-.12,snap(),.8)
add(c['same']+.18,whoosh(.46,900,6000),.34);add(c['samec']-.05,whoosh(.35,300,1800),.22);add(c['samec']+.2,drop(420),.22)
# scanner: table servo, turning ring
s=c['but'];add(s+.15,servo(c['screened']+.4-s),.12,-.2);d=c['fine']-s;t_=T(d);add(s,bp(rng.standard_normal(len(t_)),160,1400)*(.6+.4*np.sin(2*np.pi*7*t_))*np.minimum(1,np.minimum(t_*3,(d-t_)*5)),.30,.3);add(c['screened']+.60,snap(),.4)
add(c['fine']+.2,breath(.6),.14);ticks(c['findit']-.0,c['findit']+.5,.06,.16);add(c['findit'],whoosh(.5,800,5000),.24);add(c['findit']+.55,drop(520),.26);add(c['findit']+.56,rev(thud(),.6,.5),.35)
slam(c['start2']+.24);press(c['start2']+.50);ticks(c['start2']+.7,c['die2'],.2,.3)
for i in range(9):step(c['die2']+.08+i*.105,.38,-.4+i*.08)
flick(c['die2']+.05,10,.95,.42);b=c['die2']+1.;add(b+.26,nz(.16,250,1300,26),.42,.3);add(b+.28,thud(),.32,.3)
add(c['mir']+.05,shimmer(.9),.05);add(c['mir'],whoosh(.9,500,3500),.22);ticks(c['mir']+.3,c['go'],.2,.26)
add(c['go']+.1,whoosh(1.2,150,1600),.20);add(c['hasnt'],rev(thud(),.7,.6),.55);add(c['hasnt']+.02,snap(),.3)
# the start line is dragged back
a=c['only']+.25;t_=T(.7);add(a,bp(rng.standard_normal(len(t_)),260,1500)*(.6+.4*np.sin(2*np.pi*24*t_))*np.sin(np.pi*t_/.7)**.5,.40,-.2);flick(a,7,.7,.38);add(a+.70,thud(),.6,-.4)
add(c['didnt']-.1,whoosh(.45,300,2500),.26)
for i in range(4):add(c['didnt']+.14+.14*i,whoosh(.18,600,2600),.12,.1*i)
crossed(c['didnt']+1.02);add(c['got']-.1,whoosh(.45,300,2500,0),.26);flick(c['got'],7,.5,.38)
for i in range(3):add(c['got']+.17+i*.15,drop(480+40*i),.16,-.4+.2*i)
add(c['gap']+.02,servo(.32),.10);add(c['gap']+.38,snap(),.7);add(c['gap']+.39,thud(),.5);add(c['lead'],rev(thud(),.8,.6),.8);add(c['lead']-.1,whoosh(.4,200,2000),.24)
add(c['so']+.12,nz(.12,900,4000,45),.4);crossed(c['so']+1.12)
# two groups
add(c['ask']+.02,whoosh(.35,300,2500),.28);add(c['ask']+.30,thud(),.55);t_=T(c['sw']-c['ask']);add(c['ask'],bp(rng.standard_normal(len(t_)),260,900)*(.7+.3*np.sin(2*np.pi*2.7*t_))*np.minimum(1,np.minimum(t_*2,(t_[-1]-t_)*4)),.09)
add(c['comp'],snap(),.5,-.2);add(c['werent'],snap(),.5,.2)
for i in range(6):add(c['passes']+.18+i*.09,nz(.10,220,1100,34),.40,U(-.5,.5))
for i in range(3):add(c['dont']+.10+i*.17,nz(.10,220,1100,34),.42,U(-.5,.5))
add(c['passes']+.78,click(),.55);add(c['dont']+.45,whoosh(.16,900,6000),.35);add(c['dont']+.50,snap(),.6)
ticks(c['sw']+.1,c['pressed'],.2,.32);h=c['pressed']+.05;add(h-.2,whoosh(.2,500,3000),.22);press(h);flick(h+.02,7,.30,.4);ticks(h+.5,D-.05,.2,.24)
done('/home/claude/px/vid/movedstart/mix.wav')
