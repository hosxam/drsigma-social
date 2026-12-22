import sndlib as L;L.load('quietmanager','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;LOOP=round(D-.62,3)
for k in('think','makes','speed','base','mgr','needle','knows','iflow','see','norm','us','usl','last','pic','few','so','ask'):cut(c[k])
cut(LOOP)
nzz=lambda d:rng.standard_normal(int(d*sr))
def cloth(t,d=.3,g=.3,p=0.):add(t,bp(nzz(d),600,4200)*np.hanning(int(d*sr)),g,p)
def bub(t,g=.05,p=0.):add(t,drop(360+rng.random()*460),g,p)
def squish(t,g=.3,p=0.):n=int(.22*sr);add(t,bp(nzz(.22),180,1100)*np.exp(-np.arange(n)/sr*16),g,p);add(t+.02,drop(230),g*.35,p)
def rush(a,b,g=.3,l=180,h=1500):
    d=b-a;x=bp(nzz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*5,(d-k)*6))*(.7+.3*np.sin(2*np.pi*1.7*k)),g)
def clank(t,g=.4,p=0.):k=T(.22);add(t,sum(np.sin(2*np.pi*f*k)*np.exp(-k*q) for f,q in((1870,30),(2930,38),(4410,52)))*.4+bp(nzz(.22),2000,8000)*np.exp(-k*70),g,p)
def tick_(t,g=.25,p=0.):add(t,key(),g,p);add(t+.012,snap(),g*.5,p)
def steam(t,d=.35,g=.2,p=0.):k=T(d);add(t,bp(nzz(d),1400,7000)*np.exp(-k*7)*np.minimum(1,k*60),g,p)
def works(a,b,g=.22,s=.32):                 # the machine floor: thump and steam
    for i,t in enumerate(np.arange(a,b,s)):add(t,thud(),g,-.2+.4*(i%2));steam(t+s*.5,.18,g*.45,.5 if i%2 else -.5)
def honk(t,d=.42,g=.5):
    """a rough shout through a tin horn: buzz, not a note"""
    k=T(d);f=205+45*np.sin(np.pi*k/d)+18*np.sin(2*np.pi*27*k);x=np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))*.55+.35*nzz(d);x=bp(x,420,2600)*np.minimum(1,np.minimum(k*40,(d-k)*14));add(t,rev(x,.5,.4),g)
# hook
cloth(.0,.32,.5,.3);add(.26,thud(),.55,.2);squish(.28,.35,.2);add(.26,whoosh(.2,400,5000),.35);[add(t,thud(),.20) for t in(.5,1.35)]
add(.60,whoosh(.34,900,7000),.6,-.4);add(.92,snap(),.8,-.2);clank(.93,.35,-.2)
w=c['why'];add(w-.02,whoosh(.24,400,5000),.6,-.3);clank(w+.18,.6,-.1);add(w+.19,thud(),.5);rush(w+.25,c['blood']+.35,.28,300,1900);[bub(w+.3+j*.12,.06,-.1) for j in range(12)]
# the works
add(c['think']+.05,thud(),.3);f=c['fac'];rush(f-.1,f+.32,.45,80,700);[add(f+.28+.05*i,thud(),.55,-.5+i) for i in(0,1)];clank(f+.31,.35);works(f+.45,c['makes']-.1,.28,.26)
[tick_(f+.08+i*.055,.18,rng.uniform(-.6,.6)) for i in range(7)]
rush(c['makes'],c['speed'],.24,160,1200);[bub(t,.07,rng.uniform(-.7,.7)) for t in np.arange(c['makes']+.05,c['speed'],.07)]
q=np.arange(0,c['base']-c['speed'],.005);ph=q+1.15*q*q+.1
for i in np.flatnonzero(np.diff(np.floor(ph-.15))>0):t=c['speed']+q[i];add(t,thud(),.75);add(t+.13,thud(),.42)
rush(c['speed'],c['base'],.22,200,1700);[tick_(t,.13,.5) for t in np.linspace(c['speed']+.1,c['base']-.3,12)]
add(c['base']+.4,whoosh(1.0,180,2400),.5);squish(c['mgr']+.05,.4);add(c['mgr']+.3,thud(),.5);clank(c['mgr']+.32,.35,.3)
# low, shout, harder
add(c['low']+.02,whoosh(.4,200,1800),.35);[add(c['low']+.35+i*.22,thud(),.22-.05*i) for i in range(4)];[steam(c['low']+.4+i*.25,.25,.08) for i in range(3)]
s=c['shout'];add(s-.05,whoosh(.25,300,4000),.4)
for t,d,g in((s+.03,.40,.50),(s+.52,.42,.50),(c['work']+.02,.30,.40),(c['tsh']+.18,.34,.38),(c['tsh']+.62,.40,.36)):honk(t,d,g)
clank(c['work']+.2,.4,-.4);works(c['work']+.18,c['tsh']+.1,.42,.17);add(c['tsh']+.0,whoosh(.3,300,3000),.35)
add(c['much'],whoosh(.4,200,2600),.4);[bub(t,.075,rng.uniform(-.8,.8)) for t in np.arange(c['much']+.1,c['quiet'],.045)];works(c['much']+.2,c['quiet']-.1,.3,.17)
k=T(.6);add(c['quiet']+.05,bp(nzz(.6),200,1500)*np.exp(-k*5),.4);clank(c['quiet']+.42,.22,.3);add(c['quiet']+.43,thud(),.3)
# the lump
add(c['lump'],whoosh(.4,200,2200),.3);[squish(c['lumpw']-.42+i*.10,.2+.03*i,.3) for i in range(7)];add(c['sit'],thud(),.3,.3)
add(c['orr']+.05,thud(),.6,.3);add(c['orr']+.05,whoosh(.4,300,3500),.4,.3);[bub(t,.08,rng.uniform(-.2,.8)) for t in np.arange(c['orr']+.12,c['needle']-.1,.05)]
[add(t,thud(),.32,.3) for t in np.arange(c['orr']+.35,c['nob'],.35)];add(c['nob']-.05,whoosh(.4,200,2000),.3)
a=c['needle'];add(a+.03,whoosh(.28,900,7000),.55,.4);squish(a+.29,.45,.1);add(a+.30,snap(),.6);add(a+.42,drop(300),.35);tick_(a+.44,.4)
add(c['knows']+.05,thud(),.4);clank(c['knows']+.1,.3,.3)
# tracer
[bub(t,.06,.3) for t in np.arange(c['iflow'],c['scan']+.6,.07)];d=.42;k=T(d);add(c['scan']-.05,servo(d),.22);add(c['scan']+.34,thud(),.6);clank(c['scan']+.35,.3)
n0=c['see']
for i in range(150):
    t=n0+.02+(c['norm']-n0-.1)*rng.random()**.8;add(t,key(),.10+.10*rng.random(),rng.uniform(-.2,.7))
add(n0+.7,snap(),.6,.3);add(n0+1.05,thud(),.35,.3);add(c['harm']+.02,thud(),.35)
# normal or high, skip
add(c['high'],whoosh(.25,300,4000),.4);honk(c['high']+.08,.42,.42);s=c['skip'];add(s-.05,whoosh(.2,300,3000),.4);add(s+.12,thud(),.5)
for dd in(.16,.32):add(s+dd,whoosh(.15,900,6000),.45);add(s+dd+.06,snap(),.8)
add(s+.42,whoosh(.3,300,3500),.4)
# ultrasound
a=c['us'];add(a+.02,whoosh(.34,300,3500),.45,.4);squish(a+.36,.45,.2);[tick_(a+.42+i*.09,.12,.2) for i in range(4)];rush(c['usl'],c['last'],.2,120,700);add(c['usl']+.4,snap(),.4);[(add(c['node']+.05+i*.13,snap(),.45,.2*i),add(c['node']+.35+i*.13,thud(),.25)) for i in range(3)]
for i,x in enumerate((.02,.16,.34)):add(c['last']+x,thud(),.45+.1*i);add(c['last']+x,snap(),.5)
rush(c['pic'],c['few'],.18,120,700);[tick_(c['size']-.02+i*.035,.24) for i in range(9)];add(c['call'],whoosh(.3,900,6500),.4,.4);squish(c['call']+.29,.35);add(c['call']+.29,snap(),.4)
# ten
for i in range(10):tick_(c['few']+.02+i*.05,.42,-.4+.4*(i%3));add(c['few']+.06+i*.05,thud(),.16)
add(c['canc'],thud(),.5);add(c['canc']+.02,snap(),.5)
# do not stab
a=c['so'];add(a-.02,whoosh(.24,900,7000),.55,-.4);add(a+.21,snap(),.5,-.3);x=a+.58
for dd in(0,.16):add(x+dd,whoosh(.16,900,6000),.45);add(x+dd+.06,snap(),.8)
add(a+.8,whoosh(.25,500,5000),.35,-.4)
k=c['ask']
for i in range(2):
    if k+.05+i*.8<LOOP-.2:honk(k+.05+i*.8,.40,.34)
add(k+.1,thud(),.4);cloth(LOOP+.15,.35,.25)
done('/home/claude/px/vid/quietmanager/mix.wav',((c['makes'],c['base']),(c['mgr'],c['iflow']),(c['norm'],c['us'])))
