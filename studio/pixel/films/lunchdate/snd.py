import sndlib as L;L.load('lunchdate','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;END=c['end']
for k in('why','this','spin','apart','what','has','gut','take','alone','kid','keep','cut','pull','drink','unless','same','make'):cut(c[k])
cut(c['urine']+.22);cut(c['enough']+.30)
nz_=lambda d:rng.standard_normal(int(d*sr))
def env(a,d,k=16):return a*np.exp(-np.arange(len(a))/sr*k)
def clink(t,g=.3,p=0.,f=2100):x=T(.22);add(t,sum(np.sin(2*np.pi*f*q*x)*np.exp(-x*(26+9*i)) for i,q in enumerate((1,1.83,2.71,3.94)))/4+env(bp(nz_(.22),3000,9000),0,120)*.6,g,p)
def whump(t,g=.6):add(t,thud(),g);add(t,env(bp(nz_(.25),60,300),0,14),g)
def squish(t,g=.3,p=0.):add(t,env(bp(nz_(.22),180,1100),0,16),g,p);add(t+.02,drop(230),g*.3,p)
def bub(t,g=.05,p=0.):add(t,drop(340+rng.random()*420),g,p)
def rush(a,b,g=.3,l=180,h=1500):d=b-a;x=bp(nz_(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*6,(d-k)*8))*(.7+.3*np.sin(2*np.pi*1.7*k)),g)
def slide(t,g=.35,p=0.):add(t,bp(nz_(.24),400,2600)*np.hanning(int(.24*sr)),g,p)
def lock(t,g=.4,p=0.):add(t,snap(),g,p);add(t+.018,key(),g*1.2,p);add(t,env(bp(nz_(.08),1200,5200),0,60),g*.5,p)
def grit(t,d,g=.2):
    for q in np.arange(0,d,.022):add(t+q+rng.random()*.012,key(),g*(.5+rng.random()*.7),rng.uniform(-.3,.3))
def crack(t,g=.5):
    for j in range(8):add(t+j*.022+rng.random()*.01,snap(),g*(1-.09*j),rng.uniform(-.4,.4))
    whump(t,g*.8)
def slam(t,g=1.):whump(t,g);clink(t,.40*g,.2,1500);[bub(t+.04+j*.05,.12,.2) for j in range(5)];add(t+.02,env(bp(nz_(.3),500,3000),0,12),.25*g,.2)
F_=__import__('film')
# hook
add(0,whoosh(.2,500,4500),.35,-.3);clink(.17,.75,-.3);whump(.17,.35);clink(.41,.30,-.3,2600);clink(.55,.16,-.3,2300);add(.22,whoosh(.24,300,3000),.5,.3);slam(.44,1.);slide(1.38,.2,.4)
rush(0,c['this'],.05,200,900)
add(c['why']+.5,breath(.7,0),.06);clink(c['milk0']-.1,.10,.3,1500)
# partners
whump(c['this']+.05,.7);slide(c['this']+.75,.3);[add(c['ca']-.5+j*.05,key(),.25+.05*j) for j in range(9)];crack(c['ca']-.02,.8);add(c['ca']+.05,drop(300),.45,-.3);add(c['ox']-.28,whoosh(.28,400,3500),.45,.4);whump(c['ox'],.5);crack(c['ox'],.25)
for t0,p in((c['spin'],-.3),(c['nuts'],.3),(c['tea'],-.1)):add(t0-.12,whoosh(.16,400,3000),.3,p);whump(t0+.02,.5);[bub(t0+.1+j*.1,.22,p) for j in range(4)]
[add(c['spin']+.03+j*.03,key(),.3,-.3) for j in range(5)];[add(c['nuts']+.02+j*.028,snap(),.35-.03*j,.3) for j in range(8)];clink(c['tea']+.02,.5,-.1,1800)
[bub(c['apart']+.1+j*.12,.10,rng.uniform(-.7,.7)) for j in range(14)];rush(c['apart'],c['tog']+.1,.12);add(c['tog']+.05,whoosh(.7,250,3600),.5)
for j in range(9):lock(c['lock1']+.05*(j%5)+.012*j,.38,rng.uniform(-.5,.5))
whump(c['lock1']+.42,.7);crack(c['lock1']+.42,.5)
# where
add(c['what']+.05,drop(260),.3);whump(c['what']+.8,.4);add(c['what']+.8,drop(260),.3)
add(c['has'],whoosh(.4,250,1800),.3,.3);[squish(c['has']+.55+j*.26,.32) for j in range(3)]
# run one
rush(c['gut'],c['take'],.16,140,1000)
for j,m in enumerate(F_.MT):lock(m,.6,rng.uniform(-.3,.3));bub(m+.05,.16)
for j in(1,3,5):t=c['cant']-.02+.13*j;whump(t,.4);add(t,drop(260),.3,.3)
squish(c['most']+.75,.35,.4);add(c['leave']+.1,whoosh(1.0,180,2000,0),.6);[bub(c['gut']+.1+j*.31,.08,rng.uniform(-.6,.6)) for j in range(16)]
# milk away
for d in(.36,.48):add(c['take']+d,whoosh(.16,900,6000),.5);add(c['take']+d+.05,snap(),.8)
clink(c['take']+.78,.25,.2,1500);slide(c['take']+.9,.6,.4)
# run two
rush(c['alone'],c['kid'],.17,140,1000);[bub(c['alone']+.15+j*.2,.10,rng.uniform(-.6,.6)) for j in range(7)]
for j in range(7):squish(c['slip']+.30+.09*j,.38,.2);add(c['slip']+.92+.09*j,drop(300),.25,.5)
for t in np.arange(c['blood'],c['urine'],.42):add(t,thud(),.45);add(t+.15,thud(),.25)
rush(c['blood'],c['urine']+.2,.35,160,1300)
rush(c['urine']+.22,c['stop'],.12,250,1500);[bub(c['urine']+.35+j*.17,.13,rng.uniform(-.6,.6)) for j in range(9)]
for j in range(10):t=c['now']+.34+.07*j;lock(t,.65,rng.uniform(-.4,.4));add(t,env(bp(nz_(.12),300,1200),0,30),.3)
whump(c['there'],.6);[crack(c['stop']+.12*j,.16) for j in range(8)]
whump(c['stop']+.05,.4)
for d in(0,.16):add(c['back']+d,whoosh(.16,900,6000),.5);add(c['back']+.06+d,snap(),.9)
# rules
slide(c['keep'],.35,.4);slam(c['keep']+.24,.75);add(c['keep']+.34,snap(),.5)
for j in range(5):lock(c['meals']+.10+.09*j,.6,-.4+.2*j)
add(c['cut'],whoosh(.22,400,3000),.4);grit(c['cut']+.18,.5,.55)
for d in(.5,.62):add(c['cut']+d,whoosh(.16,900,6000),.5);add(c['cut']+d+.05,snap(),.85)
rush(c['pull'],c['drink'],.22,250,1700);[bub(c['pull']+.4+j*.055,.16,rng.uniform(-.6,.6)) for j in range(32)];grit(c['pull'],1.6,.10)
rush(c['drink'],c['enough']+.35,.85,220,3400);[bub(c['drink']+.1+j*.05,.14,rng.uniform(-.6,.6)) for j in range(14)]
rush(c['enough']+.25,c['two5']+.5,.5,500,3600);[bub(c['enough']+.4+j*.07,.2) for j in range(13)];add(c['two5']+.47,snap(),.8);add(c['two5']+.49,key(),.8)
for d in(0,.12,.26):slide(c['unless']+d,.4,-.3);whump(c['unless']+.2+d,.35);add(c['unless']+.3+d,snap(),.4)
add(c['unless']+.55,drop(200),.3)
# same two
add(c['same'],whoosh(.3,300,2600),.35);[bub(c['same']+.3+j*.2,.12) for j in range(7)];add(c['they']+.2,whoosh(.62,250,3200),.4);lock(c['going'],.9);whump(c['going'],.6);crack(c['going']+.02,.35)
slide(c['make'],.35,.4);slam(c['make']+.26,.8)
for j in range(5):lock(c['make']+.34+.10*j,.6,-.4+.2*j)
add(END-.05,whoosh(.55,300,2800),.4,.3)
rush(c['make'],D-.02,.05,200,900)
done('/home/claude/px/vid/lunchdate/mix.wav',((c['apart'],c['what']),(c['gut'],c['take']),(c['alone'],c['stop']),(c['pull'],c['enough'])))
