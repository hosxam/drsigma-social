import sndlib as L;L.load('paperpouch','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;SLAM=.40;SHUT=c['close']+.36;AGAIN=c['early']+.62
for k in('gut','own','this','wall','weak','tyre','one','see','press','look','ct','noth','settle','because','belly','call','other'):cut(c[k])
def nz(d,l,h):return bp(rng.standard_normal(int(d*sr)),l,h)
def boom(t,g=.6):add(t,rev(thud(),.6,.6),g)
def squish(t,g=.2,d=.35,p=0.):q=T(d);add(t,nz(d,160,1100)*np.sin(np.pi*q/d)**.7*(.4+.6*np.abs(np.sin(2*np.pi*(11-8*q)*q))),g,p)
def rustle(t,g=.2,d=.4,p=0.,f=9):q=T(d);add(t,nz(d,1100,6500)*np.sin(np.pi*q/d)*(.45+.55*np.abs(np.sin(2*np.pi*f*q))),g,p)
def creak(t,d=.35,g=.12,p=-.3):q=T(d);f=np.cumsum(38+30*q/d+9*np.sin(q*37))/sr;add(t,bp(((f%1)<.12).astype(float)-.12,500,2600)*np.sin(np.pi*q/d)**.6,g,p)
def slam(t,g=1.):
    boom(t,g);q=T(.22);add(t,nz(.22,180,1500)*np.exp(-q*26),.7*g);add(t+.008,snap(),.9*g,.2)
    for i in range(4):add(t+.05+i*.043,nz(.03,1500,5200)*np.exp(-T(.03)*150),.26*g*(.75**i),.3)
def rattle(t,n=5,g=.16):
    for i in range(n):add(t+i*.06+.02*rng.random(),nz(.035,1400,5600)*np.exp(-T(.035)*120),g*(.6+.5*rng.random()),rng.uniform(-.3,.3))
def bubs(a,b,rate,g=.04):
    t=a
    while t<b:add(t,drop(260+rng.random()*380),g*(.6+.8*rng.random()),rng.uniform(-.6,.6));t+=(.5+rng.random())/rate
def crossout(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+d+.06,snap(),.8)
def gas(a,b,g0,g1):d=b-a;q=T(d);add(a,nz(d,1500,7500)*(g0+(g1-g0)*q/d)*np.minimum(1,np.minimum(q*8,(d-q)*8)),1.)
def click(t,g=.5):add(t,key(),g);add(t+.012,snap(),g*.7)
# grab, slam
rattle(.0,5,.24);add(.08,whoosh(.32,200,2600),.55,-.3);slam(SLAM,1.05);rattle(SLAM+.12,5,.14);rustle(c['gut']+.02,.20,.3,.4)
boom(c['infl']+.02,.75);squish(c['infl']+.05,.30,.6)
creak(c['own']+.02,.32,.22);add(c['own']+.05,whoosh(.3,200,1900),.28);click(c['own']+.33,.4);rattle(c['why']+.65,4,.12);rustle(c['why']+.55,.12,.4,.4)
# x-ray, down to the bend
add(c['this']+.05,servo(.4),.08);add(c['this']+.1,whoosh(.5,300,4200),.32);boom(c['low']+.05,.55);add(c['low'],whoosh(.75,140,1700),.34)
# pouches pop out one after another
squish(c['pou'],.24,.9)
for i in range(14):add(c['pou']+.02+i*.064,drop(210+26*i%180+rng.random()*60),.22,rng.uniform(-.5,.5));add(c['pou']+.03+i*.064,key(),.12)
click(c['weak']+.08,.6);click(c['weak']+.55,.45);bubs(c['weak'],c['tyre'],5)
# tyre: ticks of the wheel, then the tube squeaks out
for i,k in enumerate(np.cumsum(np.linspace(.045,.12,9))):add(c['tyre']+k*.9,snap(),.40-.02*i,-.2);add(c['tyre']+k*.9,key(),.2)
q=T(.5);add(c['tyre']+.42,bp(np.sign(np.sin(2*np.pi*np.cumsum(70+60*q)/sr)),500,2200)*np.sin(np.pi*q/.5)**.8*(.5+.5*rng.random(len(q))),.10);boom(c['tyre']+.86,.7);rustle(c['tyre']+.45,.14,.4,0,16)
# inflamed, paper, pinhole, plug
squish(c['one']+.1,.36,.9);boom(c['one']+.75,.5);bubs(c['one'],c['see'],4)
rustle(c['thin']+.02,.40,.34,.1,17);rustle(c['thin']+.45,.26,.3,-.1,21);add(c['there']+.52,nz(.05,2500,8000)*np.exp(-T(.05)*70),.45,.3);add(c['there']+.55,hiss(.5),.05,.3)
squish(c['plug'],.42,.30,.3);add(c['plug']+.28,drop(240),.45,.3);boom(c['plug']+.30,.35);boom(c['dive']+.05,.65)
# what if: dull inside, then air
bubs(c['see'],c['blow'],3);add(c['see']+.1,servo(.5),.07);click(c['blow']-.03,.6);gas(c['blow'],c['press'],.10,.20);squish(c['blow']+.15,.34,1.1);add(c['blow']+.05,whoosh(1.2,150,2200),.40)
gas(c['press'],c['finds'],.17,.21);gas(c['finds'],c['pin'],.20,.25);gas(c['pin'],c['tear'],.24,.31);bubs(c['press'],c['tear'],9)
for i,u in enumerate(np.linspace(0,1,30)):add(c['press']+(c['tear']-c['press'])*u**.72,key(),.16+.24*u,.5)
for i in range(10):creak(c['finds']+.5+i*.23,.16,.06+.012*i,.1)
q=T(.30);add(c['tear']+.0,nz(.30,900,7500)*(.3+.7*(np.sin(2*np.pi*38*q)>0))*np.exp(-q*6),.75,.2);boom(c['tear']+.02,1.0);add(c['tear']+.05,hiss(.62),.36,.3)
# rewind
q=T(.42);add(c['today']+.0,nz(.42,700,5200)*(.4+.6*(np.sin(2*np.pi*(46-40*q)*q)>0))*np.sin(np.pi*q/.42)**.5,.42);add(c['today']+.42,snap(),.8);add(c['today']+.08,snap(),.5);crossout(c['today']+.52)
# scanner
d=c['ct']-c['look']+.1;add(c['look'],servo(d),.12);q=T(d);add(c['look'],nz(d,140,900)*np.sin(np.pi*q/d)**.5*(.7+.3*np.sin(2*np.pi*7*q)),.30);click(c['look']+.03,.5)
add(c['ct'],whoosh(.42,900,6000),.28);click(c['ct']+.42,.5);add(c['thick']-.32,whoosh(.42,200,2600),.38);click(c['thick']+.14,.7);click(c['thick']+.34,.7);squish(c['fat']+.02,.24,.5);rustle(c['fat']+.05,.12,.4,.3);boom(c['fat']+.04,.35);add(c['pus'],whoosh(.38,200,2000),.28,-.2);add(c['pus']+.38,drop(220),.45,-.2);boom(c['pus']+.4,.35)
bubs(c['noth'],c['turn'],3,.03);click(c['noth']+.12,.5)
# calendar, calm
rustle(c['turn']-.02,.24,.2)
for i in range(3):rustle(c['turn']+.06+i*.24,.42,.22,.2-.2*i,20);add(c['turn']+.08+i*.24,snap(),.4)
squish(c['turn']+.3,.14,.6);add(c['settle'],whoosh(1.1,140,1300),.26);bubs(c['settle'],c['because'],4,.035)
for k in(c['behind'],c['scan']):add(k+.05,thud(),.45);add(k+.06,snap(),.5);add(k+.18,whoosh(.16,900,5200),.32);add(k+.32,snap(),.5)
for i in range(5):click(c['because']+.03+i*.38,.55)
boom(c['like']+.05,.6)
# belly: soft presses, then a knock on wood
for i in range(3):rustle(c['belly']+.35+i*.48*.99,.13,.22,-.3)
q=T(.20)
for d_,g in((0,1.),(.19,.8),(.36,.62)):add(c['hard']+.03+d_,(np.sin(2*np.pi*(310*q-240*q*q))*np.exp(-q*46)+.6*np.sin(2*np.pi*760*q)*np.exp(-q*80)+.7*nz(.20,400,2600)*np.exp(-q*90)),.62*g)
boom(c['hard']+.03,.8)
for i in range(7):t=c['call']-.05+(i+.2)*.42/8*1.05;add(t,snap(),.75,-.3+.1*i);add(t,thud(),.35)
boom(c['call']+.02,.7)
# close it, and the hand comes back
creak(c['other']+.2,.55,.20);add(c['close']-.02,whoosh(.36,180,2300),.45,-.2);slam(SHUT,.95);rattle(SHUT+.12,4,.10);boom(c['camera']+.05,.35)
for k in np.arange(c['early'],AGAIN,.31):click(k,.55)
creak(AGAIN+.02,.40,.24);add(AGAIN+.05,whoosh(.38,200,2200),.32);rustle(AGAIN+.35,.18,.35,.4);rattle(DUR if 'DUR' in globals() else AGAIN+.62,3,.1)
done('/home/claude/px/vid/paperpouch/mix.wav',((c['wall'],c['tyre']),(c['one'],c['today']),(c['noth'],c['turn']),(c['settle'],c['because'])))
