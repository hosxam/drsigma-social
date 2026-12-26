import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('blindpouch','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=F.C;lp=lambda a,b,k:a+(b-a)*k
def slam(g=1.):t=T(.4);n=rng.standard_normal(len(t));return g*(np.sin(2*np.pi*(120*t-90*t*t))*np.exp(-t*16)+bp(n,150,1500)*np.exp(-t*26)*.8)
def paper(d=.25):t=T(d);n=rng.standard_normal(len(t));return bp(n,1800,8500)*np.exp(-t*13)*(1+.7*np.sign(np.sin(2*np.pi*43*t)))*.5
def tk():t=T(.03);return bp(rng.standard_normal(len(t)),2200,5200)*np.exp(-t*170)
def cloth(d=.3):t=T(d);return bp(rng.standard_normal(len(t)),350,2600)*np.sin(np.pi*t/d)**2
def squelch(d=.35):t=T(d);n=rng.standard_normal(len(t));return bp(n,180,900)*np.exp(-t*9)*(.6+.4*np.sin(2*np.pi*(24*t-18*t*t)))+np.sin(2*np.pi*(260*t-330*t*t))*np.exp(-t*16)*.4
def bub():t=T(.07);f=float(rng.uniform(500,1000));return np.sin(2*np.pi*(f*t+3500*t*t))*np.exp(-t*45)*np.minimum(1,t*600)
def plip():return drop(float(rng.uniform(420,760)))
def water(a,b,g=.05,l=300,h=1600,wob=2.2):
    d=b-a;n=int(d*sr);q=np.arange(n)/sr;e=np.minimum(1,np.minimum(q,d-q)*6);add(a,bp(rng.standard_normal(n),l,h)*e*(.65+.35*np.sin(2*np.pi*wob*q+1.5*np.sin(q*5))),g)
def beads(a,b,n,g=.13):
    for i in range(n):add(lp(a,b,(i+rng.random())/n),[plip,bub][i%2](),g*rng.uniform(.6,1.2),float(rng.uniform(-.6,.6)))
for k in F.CUTS:cut(c[k] if isinstance(k,str) else k)
def popp(t,g=.8):add(t,snap(),g);add(t+.01,plip(),g*.6);add(t+.03,squelch(.16),g*.3)
def slurp(a,b,g):
    d=b-a;n=int(d*sr);q=np.arange(n)/sr;add(a,bp(rng.standard_normal(n),500,2600)*(.6+.4*np.sin(2*np.pi*(9+5*np.sin(q*3))*q))*np.minimum(1,np.minimum(q,d-q)*8),g)
def ring_(t,g):
    for i in range(9):add(t+.05*i,tk(),g);add(t+.05*i,np.sin(2*np.pi*(1150+260*(i%2))*T(.045))*np.exp(-T(.045)*60),g*.35)
# hook
beads(0,c['every'],14,.10)
for p in F.POPS:
    if p<c['norm']or c['feed']<p<c['stop']:popp(p,.95 if p<1 else .6);add(max(0,p-.28),whoosh(.28,500,2600),.16)
add(c['every']+.05,cloth(.35),.5);add(c['every']+.34,tk(),.6);add(c['every']+.55,cloth(.25),.3);add(c['every']+.72,cloth(.25),.3)
add(c['what']+.05,cloth(.6),.45);add(c['what']+.7,breath(.5),.22)
# swallow, wall
water(c['norm'],c['cant'],.045,260,1500,2.);add(c['norm']+.2,squelch(.35),.45);beads(c['norm']+.1,c['cant']-.4,7,.16);add(c['norm']+1.25,plip(),.5)
add(c['cant']+.05,thud(),.5);water(c['food'],c['road'],.04,260,1300,1.5);beads(c['food']+.1,c['ends'],10,.15);add(c['ends']+.05,slam(.6),.6);add(c['ends']+.1,squelch(.3),.5)
add(c['road'],whoosh(1.05,120,1600),.45);add(c['road']+1.05,slam(1.),.95);add(c['road']+1.1,rev(thud(),.5,.4),.5)
# fill and spill
water(c['so'],c['some'],.08,300,1700,3.);beads(c['so'],c['spill'],18,.2);add(c['spill']+.1,squelch(.45),.55);beads(c['spill'],c['some'],8,.2)
beads(c['some'],c['slip'],16,.2);popp(c['some']+.6,.4);beads(c['slip'],c['nurse'],14,.24);add(c['wind']+.1,rev(squelch(.3),.5,.4),.4)
# tube
add(c['nurse']+.1,cloth(.5),.35);add(c['nurse']+.4,cloth(1.1),.28);beads(c['nurse'],c['stops'],5,.08)
h=c['hit']+.02;add(h-.25,whoosh(.25,400,2500),.3);add(h,slam(.8),.8);add(h+.1,cloth(.35),.35);add(c['push']+.02,paper(),.6)
for k in(0,.16):add(c['no']+k,paper(.18),.8);add(c['no']+k,thud(),.5)
add(c['isnt'],cloth(.4),.3);add(c['found']+.05,tk(),.6);add(c['found']+.07,thud(),.4);water(c['stops'],c['xray'],.03,260,1300,1.6)
# film
add(c['xray']+.03,snap(),.7);d=c['bot']-c['xray'];t=T(d);add(c['xray'],bp(rng.standard_normal(len(t)),90,260)*np.minimum(1,np.minimum(t*8,(d-t)*8)),.10);add(c['low'],whoosh(.55,250,2600),.4);add(c['air']-.1,tk(),.6);add(c['air']-.05,rev(plip(),.4,.4),.5)
add(c['bot'],breath(1.,0),.42);beads(c['bot']+.2,c['front'],8,.16);add(c['front'],breath(.8,0),.35);add(c['front']+.05,whoosh(.9,200,1500),.25);beads(c['front']+.2,c['milk'],12,.16);add(c['front']+.35,tk(),.5)
# care
add(c['milk']+.02,thud(),.5)
for k in(0,.16):add(c['milk']+.16+k,paper(.18),.7);add(c['milk']+.16+k,thud(),.45)
add(c['tube'],cloth(.45),.35);slurp(c['suck']-.1,c['head'],.20);beads(c['suck'],c['head'],16,.18);add(c['head']+.08,servo(.45),.12);add(c['head']+.55,thud(),.45)
ring_(c['call']+.02,.5);ring_(c['call']+.50,.42)
# first feed
add(c['feed']+.5,cloth(.5),.3);beads(c['feed'],c['get'],8,.10)
for k in(c['feed']+.5,c['choke'],c['blue']):add(k,tk(),.7);add(k,thud(),.35)
for k in(.02,.18):add(c['stop']+k,paper(.18),.8);add(c['stop']+k,thud(),.5)
add(c['stop']+.42,cloth(.4),.45);add(c['get']+.12,slam(.7),.8);add(c['get']+.16,snap(),.7)
for i in range(3):add(c['get']+.22+.17*i,tk(),.35)
# empty, quiet
slurp(c['empty'],c['calm'],.05);add(c['empty']+.1,plip(),.25)
for i in range(3):add(c['calm']+.15+1.1*i,breath(.55),.20);add(c['calm']+.72+1.1*i,breath(.45,0),.14)
add(F.DUR-.25,whoosh(.25,500,2600),.14)
done('/home/claude/px/vid/blindpouch/mix.wav',[(c['norm'],c['nurse'])])
