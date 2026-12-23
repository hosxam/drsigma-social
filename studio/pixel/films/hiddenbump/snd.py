import sndlib as L;L.load('hiddenbump','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;FALL=c['just']+1.42
for k in('he','start','most','keep','cells','stool','two','leave','but','his','feel','expl','tube','exam','send','allw','sample','clean','now','they'):cut(c[k])
cut(FALL)
def nz(d,l,h):return bp(rng.standard_normal(int(d*sr)),l,h)
def rustle(t,g=.2,d=.4,p=0.,f=9):q=T(d);add(t,nz(d,1100,6500)*np.sin(np.pi*q/d)*(.45+.55*np.abs(np.sin(2*np.pi*f*q))),g,p)
def roll(t,g=.4):
    d=.34;q=T(d);add(t,nz(d,300,2600)*(.35+.65*(np.sin(2*np.pi*(18+40*q)*q)>0))*np.minimum(1,q*40)*np.exp(-q*4),g);rustle(t,.38*g/.4,.32);add(t+.25,snap(),.7*g/.4);add(t+.26,thud(),.45*g/.4)
def squish(t,g=.2,d=.35,p=0.):q=T(d);add(t,nz(d,160,1100)*np.sin(np.pi*q/d)**.7*(.4+.6*np.abs(np.sin(2*np.pi*(11-8*q)*q))),g,p)
def boom(t,g=.6):add(t,rev(thud(),.6,.6),g)
def crossout(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+d+.06,snap(),.8)
def bubs(a,b,rate,g=.04):
    t=a
    while t<b:add(t,drop(260+rng.random()*380),g*(.6+.8*rng.random()),rng.uniform(-.6,.6));t+=(.5+rng.random())/rate
def pip(t,g=.35,f=420):add(t,drop(f),g);add(t+.06,drop(f*.7),g*.5)
def breathe(t,d=.7,g=.12):q=T(d);add(t,nz(d,300,1700)*np.sin(np.pi*q/d)**1.4,g)
# paper, hand, fold
roll(.0,.55);rustle(.45,.18,.3,.5);rustle(.80,.42,.36,.1,14);add(1.12,snap(),.35)
breathe(c['he']+.15,.6,.14);boom(c['piles']+.08,.8);add(c['piles']+.05,snap(),.6)
q=T(.42);add(c['half']+.62,nz(.42,900,7000)*(.3+.7*(np.sin(2*np.pi*34*q)>0))*np.exp(-q*4.5),.55,.3);rustle(c['half']+.95,.14,.4,.3);boom(c['half']+.66,.35)
# in at the exit
add(c['start'],whoosh(1.1,140,1500),.36);bubs(c['start'],c['most'],5);boom(c['there']+.05,.55);squish(c['swol'],.26,.6);squish(c['bleeds']+.1,.36,.9)
for i in range(2):pip(c['strain']+.05+i*.36,.34,440-40*i)
boom(c['most']+.28,1.0);add(c['most']+.27,snap(),.8);add(c['most']+.30,nz(.2,300,2400)*np.exp(-T(.2)*20),.3)
# round the bend
add(c['keep'],whoosh(.9,180,2200),.36);add(c['bend'],whoosh(.8,240,3000),.44,.4);bubs(c['keep'],c['cells'],7)
for k in(c['bump']+.35,c['polyp']-.1,c['polyp']+.3,c['bigger'],c['bigger']+.3,c['bigger']+.55):rustle(k,.26,.12,.5,20);add(k+.09,key(),.35,.5)
squish(c['bump']+.05,.34,.7);boom(c['polyp']+.05,.45);squish(c['bigger']+.05,.42,.6)
# cells pile up, faster and faster
bubs(c['cells'],c['cells']+.6,6,.03)
for u in np.linspace(0,1,24):t=c['cells']+.6+2.1*u;add(t,drop(230+300*rng.random()),.10+.06*u,rng.uniform(-.5,.5));add(t+.01,key(),.12,rng.uniform(-.5,.5))
boom(c['stopped']+.05,.55)
# scrape
d=c['andit']-c['stool']+.2;q=T(d);add(c['stool']+.15,nz(d,220,1500)*np.sin(np.pi*q/d)**.6*(.5+.5*np.abs(np.sin(2*np.pi*6.2*q))),.46)
for i in range(6):add(c['stool']+.5+i*.16,nz(.09,900,4200)*np.exp(-T(.09)*36),.30,rng.uniform(-.3,.3))
for i in range(5):pip(c['stool']+.72+i*.22,.26,470-25*i)
boom(c['bl2'],.6)
add(c['two']+.4,whoosh(1.2,160,1700,0),.36);bubs(c['two'],c['leave'],8);pip(c['two']+.1,.3);pip(c['leave']-.9,.3,380)
for t0 in(c['leave']+.44,c['leave']+.80):pip(t0,.55,520);add(t0+.01,thud(),.42)
add(c['so']+.02,snap(),.5,-.4);add(c['so']+.10,snap(),.5,.4);boom(c['so']+.1,.35)
boom(c['age'],.6);breathe(c['but']+.1,.5,.10);squish(c['his']+.05,.32,1.0);add(c['thin']-.25,whoosh(.28,500,3800,0),.35,.4);add(c['thin']+.0,thud(),.5,.4);add(c['thin']+.01,snap(),.5,.4)
breathe(c['feel']+.1,.8,.16);rustle(c['feel']+.3,.10,.7,0,5);add(c['feel']+.45,drop(330),.16,.5);squish(c['feel']+.9,.16,.6)
for k in(.10,.28,.46):add(c['expl']+k,snap(),.6);add(c['expl']+k,thud(),.35)
# cream, no
add(c['tube'],whoosh(.24,300,2400,0),.35);boom(c['tube']+.22,.7);add(c['tube']+.24,nz(.12,900,5000)*np.exp(-T(.12)*40),.4);add(c['tube']+.3,snap(),.4);crossout(c['no'])
# glove
add(c['exam'],whoosh(.25,300,3400),.4);q=T(.16);add(c['exam']+.18,nz(.16,500,5200)*np.exp(-q*30),.7);boom(c['exam']+.19,.6)
# camera, all the way
add(c['send']+.05,servo(.5),.10);add(c['send']+.15,beep(900,.05),.06);d=c['sample']-c['allw'];add(c['allw'],servo(d),.07);q=T(d);add(c['allw'],nz(d,260,1500)*np.minimum(1,np.minimum(q*5,(d-q)*5))*(.6+.4*np.sin(2*np.pi*3.4*q)),.18)
for i,u in enumerate(np.linspace(.05,.98,16)):add(c['allw']+d*u,key(),.34,-.5+i/15)
boom(c['sample']-.18,.5);add(c['sample']+.05,servo(.3),.08,.3);add(c['sample']+.40,snap(),.9);add(c['sample']+.41,key(),.8);squish(c['sample']+.5,.24,.2)
add(c['clean'],whoosh(.9,200,1900),.28);bubs(c['clean'],c['now'],6);add(c['fine'],whoosh(.18,900,5200),.36);add(c['fine']+.17,snap(),.7);boom(c['fine']+.17,.35)
boom(c['now']+.58,.6);add(c['now']+.55,snap(),.5);add(c['now']+.80,whoosh(.16,900,5200),.3);add(c['now']+.98,snap(),.6);squish(c['now']+.1,.18,.7)
# standing in front
bubs(c['they'],FALL,6);squish(c['they']+.1,.18,.7);add(c['just'],whoosh(1.0,110,1500),.46);boom(c['just']+.85,1.0)
roll(FALL,.55)
done('/home/claude/px/vid/hiddenbump/mix.wav',((c['start'],c['most']),(c['keep'],c['cells']),(c['stool'],c['leave']),(c['clean'],FALL)))
