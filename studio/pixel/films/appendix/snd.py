import sndlib as L;L.load('appendix','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;OUT='/home/claude/px/vid/appendix/'
for k in('look','way','stretch','plug','same','brain','here','hours','now','so','nerve','wait','day','vague'):cut(c[k])
def slap(t,g=.5):add(t,thud(),g);add(t,bp(rng.standard_normal(7200),400,2600)*np.exp(-np.arange(7200)/sr*55),g*.55)
def throb(t,g=.3,p=0.):add(t,thud(),g,p);add(t+.16,thud(),g*.55,p)
def squelch(d=.35,up=1):t=T(d);n=rng.standard_normal(len(t));f=np.abs(np.sin(2*np.pi*(9+(7 if up else -4)*t/d)*t));return bp(n,220,1100)*f*np.sin(np.pi*t/d)
def zip_(d=.16):t=T(d);return bp(rng.standard_normal(len(t)),2200,9000)*np.exp(-t*30)*(1+np.sign(np.sin(2*np.pi*90*t)))
def tick(t,g=.35,p=.3):add(t,key(),g,p);add(t+.012,snap(),g*.25,p)
def creak(d=.6):t=T(d);return bp(np.sign(np.sin(2*np.pi*np.cumsum(38+60*(t/d)**2)/sr)),300,1500)*np.sin(np.pi*t/d)**1.2
# hook
add(0,whoosh(.24,500,3500),.35);slap(.19,.75);add(.22,rev(thud(),.8,.5),.35)
for t in np.arange(.9,c['but']-.2,.72):throb(t,.34)
add(c['but']-.05,whoosh(.5,300,4200),.30);add(c['but']+.05,shimmer(.55),.10);add(c['but']+.1,rev(squelch(.6)),.30)
add(c['down']-.45,whoosh(.6,250,2200,0),.26);add(c['down']+.1,thud(),.45,-.3)
for t in np.arange(c['down']+.4,c['why']-.1,.45):throb(t,.24,-.3)
add(c['why'],whoosh(.4),.22)
for i in range(16):add(c['why']+.12+i*.038,key(),.24,-.3+.02*i)
for t in np.arange(c['why']+.8,c['look']-.2,.72):throb(t,.30)
# tube
add(c['look']+.05,rev(squelch(.7)),.28);add(c['tube']-.05,whoosh(.4,300,1800),.12)
for i in range(9):add(c['look']+.4+i*.33,drop(420+60*(i*5%7)),.05,rng.uniform(-.6,.6))
for i in range(11):add(c['way']+.1+i*.14,drop(700+70*(i*3%5)),.09,-.4+.06*i)
b=c['block'];add(b-.05,whoosh(.42,300,2600,0),.32);slap(b+.35,.75);add(b+.36,rev(squelch(.3)),.5);add(b+.40,snap(),.6)
add(c['swell']-.05,creak(c['stretch']-c['swell']+.35),.13);add(c['swell'],rev(squelch(.9)),.42)
for i in range(12):add(c['swell']+.05+i*.085,drop(300+22*i),.10,rng.uniform(-.5,.5))
# nerves
add(c['stretch']+.02,creak(1.05),.15);
for t in np.arange(c['stretch']+.1,c['plug']-.1,.5):throb(t,.30)
for i in range(int((c['plug']-c['shout']-.2)*7)):add(c['shout']+.1+i/7+rng.uniform(0,.04),zip_(),.10+.05*rng.random(),rng.uniform(-.6,.6))
add(c['shout'],zap(),.16);add(c['dont'],rev(whoosh(.8,200,1400,0),.8,.6),.24)
# spine
for i in range(int((c['same']-c['plug']-.1)*6)):add(c['plug']+.08+i/6,zip_(.1),.12,.5-.09*i)
add(c['ten'],snap(),.8);add(c['ten']+.02,thud(),.5);add(c['ten']+.03,rev(zap(),.6,.4),.17)
add(c['same']+.02,whoosh(.5,300,3000),.22);add(c['same']+.22,whoosh(.6,600,5200),.24);add(c['same']+.75,thud(),.45);add(c['same']+.75,rev(snap(),.5,.4),.3)
for t in np.arange(c['same']+1.1,c['brain']-.1,.5):throb(t,.25)
for i in range(9):add(c['brain']+.05+i*.09,zip_(.09),.16,-.4+.09*i)
for i in range(int((c['here']-c['brain']-.4)*11)):add(c['brain']+.45+i/11,key(),.20,rng.uniform(-.6,.6))
add(c['brain']+.4,rev(whoosh(.8,300,2200),.8,.5),.22)
add(c['here'],whoosh(.22,500,3500),.3);slap(c['here']+.21,.7);throb(c['here']+.8,.32)
# wall
for i in range(int((c['touch']+.3-c['hours'])*8)):tick(c['hours']+.1+i/8)
add(c['hours']+.2,rev(squelch(1.2)),.32);add(c['touch']-.2,whoosh(.4,250,1500),.22);slap(c['touch']+.2,.7);add(c['touch']+.21,zap(),.42)
for i in range(int((c['now']-c['touch']-.5)*8)):t=c['touch']+.4+i/8+rng.uniform(0,.05);add(t,zip_(),.13+.07*rng.random(),rng.uniform(-.5,.5))
add(c['wall'],whoosh(.4),.22);add(c['sharp'],zap(),.34);add(c['sharp'],snap(),.8);add(c['sharp']+.12,snap(),.5)
add(c['know']-.02,servo(.36),.10);add(c['know']+.36,snap(),.9);add(c['know']+.37,thud(),.5)
# belly
add(c['now']+.05,whoosh(.5,300,2400),.26);slap(c['right']+.05,.6);add(c['right']+.06,zip_(),.35)
for i in range(int((c['coughs']-c['right']-.3)*2.6)):add(c['right']+.4+i/2.6,zip_(.12),.18,-.3)
def cough(t,g):
    q=T(.30);n=rng.standard_normal(len(q));add(t,(bp(n,350,1500)*np.exp(-q*15)+.55*bp(n,1500,4500)*np.exp(-q*24)+.5*np.sin(2*np.pi*(170*q-150*q*q))*np.exp(-q*20))*np.minimum(1,q*400),g)
cough(c['coughs'],.62);cough(c['coughs']+.34,.5);add(c['coughs']+.02,zap(),.20)
# no
add(c['so']+.12,snap(),.6);add(c['so']+.12,thud(),.35)
for d in(0,.16):add(c['no']+d,whoosh(.16,900,6000),.45);add(c['no']+d+.06,snap(),.85)
add(c['never'],whoosh(.4,300,2200,0),.25);add(c['never']+.30,thud(),.55,-.2);add(c['never']+.30,snap(),.6,-.2)
# nerves swap
for i in range(int((c['took']-c['nerve'])*3)):add(c['nerve']+.15+i/3,rev(whoosh(.3,180,1400),.4,.4),.22,-.5)
add(c['took'],snap(),.9);add(c['took']+.01,zap(),.42,.3)
for i in range(int((c['wait']-c['took']-.2)*9)):add(c['took']+.15+i/9,zip_(.1),.20,.45)
# clock and risk
for i in range(int((c['burst']-c['wait'])*7)):tick(c['wait']+.2+i/7,.34,.4 if c['wait']+i/7<c['day'] else -.4)
for t in np.arange(c['wait']+.2,c['day']-.1,.5):throb(t,.30)
g=.26;t=c['day']+.2
while t<c['vague']-.15:throb(t,g);k=(t-c['day'])/(c['vague']-c['day']);t+=lp_(.52,.24,k) if False else .52-.28*k;g+=.02
add(c['day']+.3,creak(c['burst']-c['day']),.10);add(c['burst']-.3,creak(c['vague']-c['burst']+.2),.20);add(c['burst'],rev(squelch(.9)),.3)
for i in range(10):add(c['burst']+.1+i*.11,key(),.35,.1+.03*i)
# close
add(c['vague']+.1,rev(whoosh(.9,180,1400,0),.8,.6),.26);throb(c['vague']+.25,.34);throb(c['vague']+.95,.3)
slap(c['then']+.08,.5);add(c['then']+.06,zap(),.26)
for i in range(4):add(c['then']+.45+i*.38,zip_(.12),.18,-.3)
add(c['samea'],whoosh(.4),.26);add(c['samea'],shimmer(.45),.09);throb(c['samea']+.5,.28,-.3);add(D-.62,shimmer(.4),.08);add(D-.55,whoosh(.5,300,2600),.24)
done(OUT+'mix.wav',((c['look'],c['plug']),(c['hours'],c['now']),(c['day'],c['vague'])))
