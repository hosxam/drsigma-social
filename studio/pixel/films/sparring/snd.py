import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('sparring','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;import film as FM
def cloth(d):t=T(d);n=rng.standard_normal(len(t));return bp(n,900,5200)*(.55+.45*np.sin(2*np.pi*23*t+3*np.sin(2*np.pi*5*t)))*np.sin(np.pi*t/d)**.7
def clunk():t=T(.22);return np.sin(2*np.pi*(95*t-90*t*t))*np.exp(-t*20)+.5*bp(rng.standard_normal(len(t)),400,2600)*np.exp(-t*60)
def tick():t=T(.03);return bp(rng.standard_normal(len(t)),2200,5200)*np.exp(-t*260)
def plop(f=300,d=.12):t=T(d);return (np.sin(2*np.pi*(f*t+1100*t*t))*.7+bp(rng.standard_normal(len(t)),250,1500)*.4)*np.exp(-t*28)*np.minimum(1,t*300)
def glass():t=T(.12);return (bp(rng.standard_normal(len(t)),3000,7500)*np.exp(-t*120)+.35*np.sin(2*np.pi*2350*t)*np.exp(-t*55)+.2*np.sin(2*np.pi*3710*t)*np.exp(-t*75))
def bed(a,b,l,h,g,w=.37):n=int((b-a)*sr);q=np.arange(n)/sr;m=1+.35*np.sin(2*np.pi*w*q+1);add(a,bp(rng.standard_normal(n),l,h)*m*np.minimum(1,np.minimum(q*6,(n/sr-q)*6)),g)
def slam():t=T(.42);return np.sin(2*np.pi*(78*t-55*t*t))*np.exp(-t*11)*1.1+bp(rng.standard_normal(len(t)),180,1400)*np.exp(-t*34)*.9+bp(rng.standard_normal(len(t)),1800,6000)*np.exp(-t*90)*.4
def squash():t=T(.26);return bp(rng.standard_normal(len(t)),200,1300)*np.sin(np.pi*t/.26)**.6*(.6+.4*np.sin(2*np.pi*27*t))
def rack(t0,g=.4):
    for i in range(5):add(t0+.012+i*.031,glass(),g*(1-.16*i),.4*(-1)**i)
def fr(a,b,g=.16):bed(a,b,70,210,g,.8);bed(a,b,2500,7000,g*.12,.3)
for k in(.72,)+tuple(c[k] for k in('why','back','pieces','weak','sis','few','fight','now','chemo','posts','so','down','ch2','ster','hiv','low','notl','dont','still','know','end','needs'))+(FM.LOOP,):cut(k)
# hook
fr(0,.72);add(.03,glass(),.8);add(.10,whoosh(.26,250,3000),.5,.3);add(.335,slam(),1.15);rack(.35,.5);add(.36,snap(),.6)
bed(.72,c['why'],250,900,.06);add(.80,cloth(.16),.5,.3);add(c['fine']+.24,plop(420),.45);add(c['fine']+.34,snap(),.4)
for i in range(5):add(c['why']+.26+i*.19,thud(),.26,.1+.15*i);add(c['why']+.22+i*.19,cloth(.12),.16,.2)
a=c['back'];s=c['pieces']-.34;fr(a,c['pieces'],.18);add(a+.30,glass(),.9);add(a+.31,clunk(),.35);add(a+.45,whoosh(.4,250,2600),.45,.3);add(s,slam(),1.2);rack(s+.02,.5)
# vials
bed(c['pieces'],c['weak'],120,480,.10)
for i in range(7):add(c['pieces']+.2+i*.13,glass(),.16,.4*(-1)**i)
add(c['this']+.02,whoosh(.62,200,2200),.5)
for i in range(16):add(c['this']+.65+i*.115,plop(200+37*((i*5)%7),.10),.20,.5*(-1)**i)
add(c['alive'],plop(170,.2),.7);add(c['weak']+.06,whoosh(.6,120,1300,0),.6);add(c['weak']+.55,squash(),.35)
# into her
add(c['sis']+.15,whoosh(.65,160,3200),.6);bed(c['few'],c['now'],80,360,.17,1.3)
for b in FM.SB[1:]:add(b-.03,squash(),.40);add(b+.08,plop(240,.16),.6)
for i,w in enumerate(FM.WK[:10]):add(w,snap(),.7*(.9**i),.4*(-1)**i);add(w+.04,plop(150+14*i,.1),.3,.4*(-1)**i)
for g,e in zip(FM.GT,FM.EAT):add(g,whoosh(.32,300,2800),.35);add(e,squash(),.65);add(e+.05,thud(),.4)
add(c['rem'],whoosh(.4,240,2400),.4,.4);x=c['rem']+.28+.24;add(x-.2,whoosh(.2,400,3000),.4);add(x,clunk(),.8,.2);add(x+.35,tick(),.7,.2);add(x+.60,tick(),.45,.2)
def bout(a,b):
    add(a+.04,cloth(.24),.6);add(a+.24,clunk(),.6);t=T(.5);add(a+.02,(np.sin(2*np.pi*1180*t)+.6*np.sin(2*np.pi*1873*t)+.4*np.sin(2*np.pi*2710*t))*np.exp(-t*9),.13)
    k=0
    while a+(k+.5)/2.6<b-.05:x=a+(k+.5)/2.6;add(x-.10,whoosh(.13,500,3500),.3,.3*(-1)**k);add(x,thud(),.75,.25*(-1)**k);add(x,cloth(.08),.4);k+=1
bout(c['fight'],c['now'])
# into him
add(c['now']+.35,whoosh(.6,140,2600,0),.65);bed(c['chemo'],c['posts'],200,800,.06)
for a,b in((c['chemo'],c['posts']),(c['ch2'],c['ster'])):
    x=a+.08
    while x<b-.1:add(x,drop(430),.30,-.3);x+=.333
bed(c['posts'],c['so'],45,170,.30,.4);add(c['posts']+.02,clunk(),.8)
for i in range(5):add(c['posts']+.35+i*.29,drop(300),.10,.5*(-1)**i)
for i in range(6):add(c['same']+.1+i*.27,plop(210,.12),.10+.05*i,.2)
for i,b in enumerate(FM.HB_[1:]):add(b-.03,squash(),.40 if i<5 else .14,.4*(-1)**i);add(b+.05,plop(170+11*(i%9),.14),.55 if i<5 else .20,.5*(-1)**i)
add(c['nob']+.05,whoosh(.5,120,1400),.35);add(c['him'],whoosh(1.5,60,1400),.6);add(c['real'],slam(),1.1);add(c['real']+.18,thud(),.7);add(c['real']+.40,thud(),.6)
# rules
add(c['so']+.02,snap(),.8)
for d in(0,.16):add(c['wait']-.10+d,whoosh(.16,900,6000),.5);add(c['wait']-.02+d,snap(),.9)
for i in range(18):add(c['down']+.12+i*.046,tick(),.75*(1-.02*i))
add(c['down']+1.0,thud(),.9);bed(c['down'],c['ch2'],45,170,.25,.4)
a=c['ster'];d_=c['hiv']-a-.1;x=a+d_/2.2
for i in range(9):add(x+i*.028*(1+.12*i),clunk() if i<2 else tick(),.7*(.86**i),.3*(-1)**i)
add(a+.62*d_,cloth(.14),.4)
for i in range(21):add(a+(.70+.012*i)*d_,tick(),.55,.3)
add(c['hiv']+.02,glass(),.7);add(c['hiv']+.10,cloth(.2),.3)
for i in range(8):add(c['low']+.2+i*.12,plop(420-30*i,.08),.30,.4*(-1)**i)
add(c['check'],whoosh(.3,300,2600),.35);add(c['check']+.3,clunk(),.4)
for d in(0,.16):add(c['notl']+.12+d,whoosh(.16,900,6000),.5);add(c['notl']+.20+d,snap(),.9)
add(c['dont']+.10,whoosh(.62,220,2400),.5,-.2);add(c['dont']+.75,glass(),.6)
add(c['still']+.10,whoosh(.5,300,2600),.35,.4);add(c['still']+.5,cloth(.18),.4,.3);add(c['still']+.57,plop(420),.45);add(c['still']+.67,snap(),.45)
a=c['know'];add(a+.02,cloth(.22),.4);add(a+.42,whoosh(.32,250,2400),.4,.4);add(a+.76,clunk(),.8,.4);a=c['first'];add(a+.05,whoosh(.28,300,3000),.4,-.4);add(a+.34,glass(),.7,-.3);add(a+.34,clunk(),.6,-.3)
for i in range(28):add(c['least']+.08+.82*i/28,tick(),.8,-.4+.8*(i%7)/6)
for i in range(4):add(c['least']+.08+.205*(i+1),clunk(),.42)
# the door opens again
a=c['end'];add(a,snap(),.7);add(a+.02,whoosh(.4,260,3600),.6,.3);rack(a+.08,.3);fr(a,c['needs'],.17);add(a+.42,glass(),.8);add(a+.44,cloth(.2),.4)
for i in range(10):add(c['needs']+.10+.05*i,snap(),.5*(.93**i),.4*(-1)**i)
bed(c['needs'],FM.LOOP,80,360,.17,1.3);bout(c['needs'],FM.LOOP);fr(FM.LOOP,D-.02,.16);add(FM.LOOP+.05,whoosh(.4,250,2400),.35)
done('/home/claude/px/vid/sparring/mix.wav',((c['few'],c['now']),(c['posts'],c['so']),(c['needs'],FM.LOOP)))
