import sndlib as L;L.load('gout','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
C['fill']=round(C['adrop']+.72,3);c=C;OUT='/home/claude/px/vid/gout/'
for k in('look','those','uric','been','night','few','three','now','third','so2','needle','adrop','fill','under','fever','check','inf','dont'):cut(c[k])
def throb(t,g=.3,p=0.):add(t,thud(),g,p);add(t+.16,thud(),g*.55,p)
def slap(t,g=.5):add(t,thud(),g);add(t,bp(rng.standard_normal(7200),400,2600)*np.exp(-np.arange(7200)/sr*55),g*.55)
def linen(d=.5,g=1.):t=T(d);n=rng.standard_normal(len(t));return (bp(n,900,7000)*.6+bp(n,250,900))*np.sin(np.pi*t/d)**1.3*(.7+.3*np.abs(np.sin(2*np.pi*13*t)))
def squelch(d=.35,up=1):t=T(d);n=rng.standard_normal(len(t));f=np.abs(np.sin(2*np.pi*(9+(7 if up else -4)*t/d)*t));return bp(n,220,1100)*f*np.sin(np.pi*t/d)
def crack(g=1):t=T(.12);n=rng.standard_normal(len(t));return bp(n,2500,11000)*np.exp(-t*60)+.6*bp(n,900,3000)*np.exp(-t*90)
def glass(d=.10):t=T(d);return bp(rng.standard_normal(len(t)),5000,14000)*np.exp(-t*70)
def pop():t=T(.22);n=rng.standard_normal(len(t));return bp(n,300,2400)*np.exp(-t*30)+np.sin(2*np.pi*(120*t-160*t*t))*np.exp(-t*20)*.9
def paper(d=.25):t=T(d);return bp(rng.standard_normal(len(t)),1500,8000)*np.sin(np.pi*t/d)*(.6+.4*np.sign(np.sin(2*np.pi*31*t)))
def tick(t,g=.3,p=-.4):add(t,key(),g,p);add(t+.012,snap(),g*.25,p)
def hurt(t,g=1.):slap(t,.65*g);add(t+.01,zap(),.30*g);add(t+.02,rev(thud(),.7,.5),.35*g)
def sizzle(a,b,g=.05):add(a,hiss(b-a)*(.6+.4*np.sin(2*np.pi*8*T(b-a))),g)
def seq(a,b,s,f):
    for t in np.arange(a,b,s):f(t)
# hook
add(0,linen(.42),.55);hurt(.17);sizzle(.25,c['but'],.045);seq(.75,c['but']-.1,.55,lambda t:throb(t,.32))
add(c['but'],paper(.2),.45);add(c['but']+.14,snap(),.6);add(c['normal'],snap(),.45);seq(c['but']+.5,c['look']-.3,.72,lambda t:throb(t,.25));add(c['look']-.45,whoosh(.55,250,2600),.32)
# joint
add(c['look']+.05,rev(squelch(.6)),.28);add(c['look']+.55,snap(),.3);seq(c['look']+.5,c['those']-.1,.6,lambda t:throb(t,.24))
for i in range(6):add(c['those']+.1+i*.15,rev(glass(),.4,.5),.12,rng.uniform(-.6,.6))
g0,g1=c['uric'],c['needles']+.15
for i in range(34):add(g0+.1+(g1-g0-.1)*i/34+rng.uniform(0,.03),crack(),.05+.10*i/34,rng.uniform(-.7,.7))
add(c['needles'],rev(crack(),.6,.5),.42)
for i in range(3):add(c['needles']+.12+i*.13,glass(),.16,rng.uniform(-.6,.6))
seq(c['been']+.05,c['night']-.1,1/6,lambda t:add(t,paper(.09),.22,.45));add(c['been'],rev(whoosh(1.2,150,1500,0),.8,.5),.14)
seq(c['night']+.1,c['few']-.05,.5,tick)
# loose and fight
for i in range(4):
    t=c['brk']-.14+.14*i;add(t-.1,crack(),.18);add(t,rev(crack(),.4,.4),.5,-.3+.2*i);add(t+.05,whoosh(.5,300,1800),.12,-.3+.2*i)
for i in range(4):add(c['white']+.05+.18*i,squelch(.6),.30,(-.5,.5,-.4,.4)[i]);add(c['eat']-.02+.06*i,rev(squelch(.24,0)),.45,(0,.5,-.4,.4)[i])
add(c['eat']+.05,drop(300),.18);add(c['cant']+.02,squelch(c['burst']-c['cant']),.42);seq(c['cant']+.25,c['burst']-.1,.11,lambda t:add(t,crack(),.13,rng.uniform(-.5,.5)));add(c['ndl'],crack(),.5);add(c['burst']-.55,whoosh(.5,300,3500),.22)
for i,d in enumerate((0,.26,.44,.62)):add(c['burst']+d,rev(pop(),.5,.4),.85-.1*i,(0,.5,-.4,.4)[i]);add(c['burst']+d,thud(),.45)
for i in range(13):add(c['call']+.05+i*.05,squelch(.32),.22,rng.uniform(-.7,.7))
seq(c['call'],c['three']-.1,.07,lambda t:add(t,drop(500+300*rng.random()),.035,rng.uniform(-.7,.7)))
# 3 am
for d in(.32,.55):tick(c['three']+d,.5)
g=.24
for t in np.arange(c['three']+.1,c['sheet']-.2,.32):throb(t,g);g+=.03
fs=c['sheet']-.10;add(fs-.06,linen(.5),.6);hurt(fs+.24,1.);sizzle(fs+.3,c['now'],.05)
# blood
t=T(1.1);add(c['now']+.05,bp(rng.standard_normal(len(t)),350,1500)*(.6+.4*np.sin(2*np.pi*(11*t+4*t*t)))*np.sin(np.pi*t/1.1)**.6,.30);add(c['now']+.75,paper(.2),.45);add(c['norm2'],snap(),.8);add(c['norm2'],thud(),.35)
add(c['during']+.02,servo(.3),.09);add(c['during']+.32,snap(),.5);throb(c['during']+.76,.4);add(c['during']+.8,servo(c['drop']+.35-c['during']-.8),.07);add(c['drop']+.35,snap(),.7);seq(c['during']+1.2,c['third']-.1,.45,lambda t:throb(t,.28))
for i in range(3):add(c['third']+.05+.13*i,whoosh(.2,400,3000),.22);add(c['third']+.19+.13*i,thud(),.35)
add(c['one'],snap(),.85);add(c['one']+.01,rev(snap(),.5,.4),.3)
for a,b in(('so2','clear'),('high','prove')):
    add(c[a]+.05,paper(.14),.4)
    for d in(0,.16):add(c[b]+d,whoosh(.16,900,6000),.45);add(c[b]+d+.06,snap(),.85)
    add(c[b]+.2,thud(),.4)
add(c['high']+.05,servo(.3),.09)
# needle
add(c['needle']+.02,whoosh(.45,500,4200),.26);add(c['needle']+.48,rev(snap(),.3,.3),.7);add(c['needle']+.49,squelch(.16),.4)
add(c['adrop']+.05,rev(squelch(.7)),.45);t=T(.75);add(c['adrop']+.2,bp(rng.standard_normal(len(t)),300,1200)*np.sin(np.pi*t/.75)*(.6+.4*np.sin(2*np.pi*14*t)),.28);add(c['fill'],servo(.45),.05);add(c['under']-.2,drop(480),.22)
add(c['under']+.05,key(),.5);add(c['right'],snap(),.9);add(c['right'],rev(whoosh(.3,900,7000,0),.6,.5),.35)
seq(c['right']+.1,c['bright']+.55,.12,lambda t:add(t,rev(glass(.07),.3,.5),.09,rng.uniform(-.7,.7)));add(c['bright']+.62,snap(),.9);add(c['bright']+.62,rev(glass(),.7,.6),.4);add(c['thats'],thud(),.45)
# fever, bacteria
seq(c['fever']+.1,c['check']-.1,.36,lambda t:throb(t,.32));add(c['fever']+.1,breath(.5),.12);add(c['fever']+.62,breath(.42),.10);add(c['fever']+.05,servo(.5),.05)
seq(c['check']+.45,c['check']+1.15,.045,lambda t:add(t,drop(260+240*rng.random()),.08,rng.uniform(-.7,.7)));add(c['bact'],whoosh(.18,500,3500),.25);add(c['bact']+.18,snap(),.85);seq(c['bact']+.2,c['inf']-.1,.14,lambda t:add(t,squelch(.12),.12,rng.uniform(-.5,.5)))
add(c['inf'],whoosh(.25,400,3500),.35);add(c['inf']+.22,thud(),.55);seq(c['inf']+.45,c['dont']-.1,.55,lambda t:throb(t,.30));add(c['inf']+.95,snap(),.85);add(c['inf']+.97,snap(),.5,.4)
# end
add(c['dont']+.02,paper(.18),.4)
for d in(0,.16):add(c['number']+d,whoosh(.16,900,6000),.45);add(c['number']+d+.06,snap(),.85)
add(c['look2']-.36,linen(.42),.5);add(c['look2']-.3,whoosh(.4,500,4500),.3);add(c['look2']+.05,whoosh(.28,300,2200),.26);add(c['look2']+.28,rev(squelch(.4)),.3);add(c['look2']+.28,snap(),.45)
seq(c['look2']+.45,D-.5,.5,lambda t:throb(t,.30));add(D-.5,whoosh(.2,300,1800,0),.2);add(D-.36,linen(.36),.42)
done(OUT+'mix.wav',((c['look'],c['night']),(c['few'],c['three']),(c['adrop'],c['fill'])))
