import sndlib as L;L.load('eyelidwire','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
for k in('next','born','now','follow','long','down','lifts','sweat','hurt','up','tired','shr','horner','nobody','scan','new','art','lid','ends'):cut(c[k])
cut(c['art']+.42)
nzz=lambda d:rng.standard_normal(int(d*sr))
def cloth(t,d=.4,g=.4,p=0.,lo=300,hi=3200):add(t,bp(nzz(d),lo,hi)*np.hanning(int(d*sr))*(.75+.25*np.sin(np.arange(int(d*sr))/sr*2*np.pi*17)),g,p)
def whump(t,g=.6):add(t,thud(),g);add(t,bp(nzz(.25),60,300)*np.exp(-T(.25)*14),g)
def beat(t,g=.25):add(t,thud(),g);add(t+.17,thud(),g*.55)
def squish(t,g=.3,p=0.):n=int(.22*sr);add(t,bp(nzz(.22),180,1100)*np.exp(-np.arange(n)/sr*16),g,p);add(t+.02,drop(230),g*.35,p)
def rush(a,b,g=.3,l=180,h=1500):d=b-a;x=bp(nzz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*6,(d-k)*8))*(.7+.3*np.sin(2*np.pi*1.7*k)),g)
def crackle(a,b,g=.10,n=22):                                      # small electric ticks: the message on the wire
    for t in a+(b-a)*np.sort(rng.random(n)):x=T(.018);add(t,bp(nzz(.018),2200,9000)*np.exp(-x*260),g*(.5+rng.random()),rng.uniform(-.5,.5))
def tap(t,g=.05,p=.4):add(t,drop(620+rng.random()*160),g,p)        # the basin tap
def sag(t,g=.4):cloth(t,.30,g,0,160,900);add(t+.16,thud(),g*.7)
def click(t,g=.5):add(t,snap(),g);add(t+.012,key(),g)
# mirror
tap(.02,.10);sag(.24,.9);whump(.44,.6);tap(1.2,.07);cloth(.75,.3,.14)
cloth(c['next']+.25,.35,.22);sag(c['lid0'],.7);tap(c['next']+.7);tap(c['how']+.1);whump(c['how'],.4)
# the extra rib: bone, nerves, lifted out
for i in range(6):add(c['born']+.35+i*.09,snap(),.10+.02*i,-.4)
click(c['extra'],.6);whump(c['extra'],.6)
for i in range(9):squish(c['sq']+.08+i*.07,.12+.02*i,-.3)
whump(c['sq']+.72,.45);[add(c['sq']+.9+i*.09,key(),.35,-.3) for i in range(8)]
click(c['took'],.9);add(c['took']+.03,whoosh(.6,250,3400),.55,-.4);squish(c['took']+.05,.4);cloth(c['took']+.25,.4,.25)
sag(c['now']+.05,.35);click(c['pup']+.38,.4);tap(c['now']+.9)
# the wire
crackle(c['follow']+.1,c['down'],.22,60);add(c['follow']+.15,whoosh(.8,300,3600),.28)
for i in range(13):add(c['goes']+.5+i*(c['eye0']-c['goes']-.35)/13,key(),.40,-.03*i)
add(c['long']+.05,whoosh(1.05,220,3200),.50)
rush(c['down'],c['over'],.26,200,1900);crackle(c['down'],c['over'],.26,80);rush(c['over'],c['back'],.14,140,900);crackle(c['over'],c['back'],.20,50)
add(c['over']+.05,breath(1.4),.12,.2);whump(c['top']+.5,.3);click(c['beside']+.22,.4)
add(c['back']+.03,whoosh(c['lifts']-c['back']-.05,250,4800),.70);crackle(c['back'],c['lifts'],.35,50);whump(c['lifts']-.04,.6)
# three lamps on
for t in(c['lifts']+.42,c['dark']+.07,c['sweat']+.57):click(t,.8);add(t+.01,bp(nzz(.35),3000,9000)*np.exp(-T(.35)*12),.09)
cloth(c['lifts']+.10,.35,.30);add(c['opens']+.15,snap(),.5);rush(c['opens']+.2,c['sweat'],.10,80,400)
for i in range(11):add(c['sweat']+.18+i*.10,drop(700+rng.random()*500),.06,rng.uniform(-.7,0))
# hurt: bruise, lamps out
whump(c['down2']-.04,1.);squish(c['down2'],.8);add(c['down2'],rev(thud(),.7,.5),.4)
crackle(c['hurt'],c['down2'],.25,18);rush(c['three'],c['l3']+.6,.28,120,800)
for i in range(3):
    t=c['l3']+.08+i*.24;click(t,.9);add(t+.02,bp(nzz(.12),1800,7000)*np.exp(-T(.12)*40),.4,-.4+.4*i);whump(t+.02,.35)
sag(c['up']+.05,.7)
# tired?
add(c['tired']+.1,breath(1.1,0),.20);cloth(c['tired']+.08,.5,.25);add(c['tired']+.06,snap(),.35);add(c['pair']+.05,thud(),.3)
for d in(0,.16):add(c['shr']-.50+d,whoosh(.16,900,6000),.45);add(c['shr']-.44+d,snap(),.7)
click(c['shr']+.14,.9);whump(c['shr']+.16,.4);rush(c['shr']+.3,c['horner'],.12,70,380);add(c['shr']+.45,whoosh(.5,160,1700),.25)
whump(c['horner']+.03,.7);tap(c['horner']+.8);tap(c['nobody']+.5);cloth(c['nobody']+.3,.3,.2)
# scanner
add(c['scan']+.2,servo(c['new']-c['scan']-.35),.13)
for t in np.arange(c['scan']+.25,c['new']-.15,.145):add(t,bp(nzz(.06),300,1600)*np.exp(-T(.06)*50),.34,.2)
add(c['scan']+.2,whoosh(1.9,300,2400),.20)
# pain, emergency, the wall splits
for t in np.arange(c['new']+.30,c['emer']-.1,.42):beat(t,.5)
whump(c['emer'],1.);add(c['emer'],snap(),.8);add(c['emer']+.02,rev(thud(),.8,.5),.5)
for t in np.arange(c['art']+.1,c['lid'],.55):beat(t,.34)
rush(c['art']+.4,c['lid'],.26,160,1400);add(c['torn'],bp(nzz(.4),500,4200)*np.exp(-T(.4)*8),.55,-.3);squish(c['torn']+.05,.8,-.3);squish(c['torn']+.3,.5,-.3)
# up the dead wire, home
add(c['lid']+.03,whoosh(.72,200,2600),.45);click(c['ends']+.02,.3);tap(c['ends']+.45,.09);tap(c['ends']+1.2,.09);cloth(D-.16,.14,.25)
done('/home/claude/px/vid/eyelidwire/mix.wav',((c['art']+.4,c['lid']),))
