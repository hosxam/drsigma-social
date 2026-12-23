import sndlib as L;L.load('overheard','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;LOOP=round(D-.42,3)
for k in('baby','test','why','per','horm','called','here','brain','comes','ov','nob','scan','give','stop','was'):cut(c[k])
cut(c['listen']+.12);cut(c['tsh']-.12);cut(LOOP)
nzz=lambda d:rng.standard_normal(int(d*sr))
def cloth(t,d=.3,g=.3,p=0.):add(t,bp(nzz(d),600,4200)*np.hanning(int(d*sr)),g,p)
def bub(t,g=.05,p=0.):add(t,drop(360+rng.random()*460),g,p)
def squish(t,g=.3,p=0.):n=int(.22*sr);add(t,bp(nzz(.22),180,1100)*np.exp(-np.arange(n)/sr*16),g,p);add(t+.02,drop(230),g*.35,p)
def rush(a,b,g=.3,l=180,h=1500):d=b-a;x=bp(nzz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*5,(d-k)*6))*(.7+.3*np.sin(2*np.pi*1.7*k)),g)
def clank(t,g=.4,p=0.):k=T(.22);add(t,sum(np.sin(2*np.pi*f*k)*np.exp(-k*q) for f,q in((1870,30),(2930,38),(4410,52)))*.4+bp(nzz(.22),2000,8000)*np.exp(-k*70),g,p)
def tick_(t,g=.25,p=0.):add(t,key(),g,p);add(t+.012,snap(),g*.5,p)
def splat(t,g=.6):add(t,bp(nzz(.16),900,7000)*np.exp(-T(.16)*34),g);add(t,drop(260),g*.8);add(t+.02,thud(),g*.4);[bub(t+.06+j*.035,.09,rng.uniform(-.6,.6)) for j in range(7)]
def honk(t,d=.42,g=.5,far=0):
    """rough shout through a megaphone: buzz, no tune; far = heard through a wall"""
    k=T(d);f=190+40*np.sin(np.pi*k/d)+16*np.sin(2*np.pi*24*k);x=np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))*.5+.4*nzz(d);x=bp(x,180,620) if far else bp(x,480,2800);x=x*np.minimum(1,np.minimum(k*40,(d-k)*14))*(.75+.25*np.sin(2*np.pi*9*k));add(t,rev(x,.5,.5 if far else .35),g)
def work_(a,b,g=.2,p=0.):          # busy desk: keys, stamps
    for t in np.arange(a,b,.085):tick_(t+rng.uniform(-.015,.015),g*rng.uniform(.6,1.1),p)
    for t in np.arange(a+.15,b,.42):add(t,thud(),g*1.3,p);add(t,snap(),g*1.2,p)
# hook
add(.0,whoosh(.24,500,5000),.35);splat(.24,.85);add(.50,whoosh(.22,500,5000),.25);splat(.72,.65)
a=c['baby']
for i in range(5):k=T(.12);add(a+.08+i*.21,sum(np.sin(2*np.pi*f*k)*np.exp(-k*46) for f in(2310,3170))*.5,.10,-.4+.2*i)   # little stars knock
k=T(.8);add(a+.15,bp(nzz(.8),260,700)*np.sin(np.pi*k/.8)**2,.22)
a=c['test'];add(a-.12,whoosh(.2,700,6000),.4);add(a+.10,thud(),.6);clank(a+.11,.16);[tick_(a+.2+i*.05,.14) for i in range(5)];add(c['neg'],snap(),.6);add(c['neg']+.02,thud(),.4)
a=c['why'];add(a,whoosh(.3,400,4500),.5,.4);add(a+.29,thud(),.55);cloth(a+.29,.2,.35);[add(t,thud(),.22) for t in(a+.8,a+1.25)]
a=c['per'];[(cloth(a+q,.24,.55),add(a+q+.17,snap(),.4)) for q in(.42,.72,1.0)]
a=c['horm'];rush(a,c['called'],.32,120,900);[bub(t,.07,rng.uniform(-.8,.8)) for t in np.arange(a+.2,c['called'],.055)];add(c['high'],thud(),.5)
add(c['called']+.05,whoosh(.5,200,2400),.3);squish(c['under']+.1,.3);add(c['tum']-.1,whoosh(.4,200,2600),.4);add(c['card']-.35,whoosh(.16,500,4000),.4);add(c['card']-.22,thud(),.75);add(c['card']-.21,snap(),.5);add(c['listen']-.12,whoosh(.3,300,3500),.45)
for t in(c['listen']+.22,c['listen']+.78):honk(t,.42,.30,1)
# neck: a pulse that slows
a,s=c['here'],c['slow'];t=a+.12;gp=.36
while t<c['brain']-.1:add(t,thud(),.42*(1 if t<s else .8));squish(t+.03,.16);t+=gp;gp=gp if t<s else gp*1.28
[bub(t,.07,rng.uniform(-.6,.6)) for t in np.arange(a+.1,s+.1,.08)];[bub(t,.05) for t in np.arange(s+.3,c['brain'],.42)];k=T(.8);add(s,bp(nzz(.8),150,900)*np.exp(-k*3.2),.35)
# the shout
a=c['shout'];clank(c['brain']+.22,.35,.3);add(c['brain']+.12,whoosh(.4,300,2800),.35,.3);honk(a+.02,.44,.62);honk(c['work']+.02,.32,.66);honk(c['work']+.40,.34,.6);[add(t,thud(),.5) for t in(a+.03,c['work']+.03,c['work']+.41)]
for t in np.arange(c['that']+.1,c['start']-.2,.72):honk(t,.36,.24,1)
a=c['that'];add(a+.52,snap(),.5,.4);clank(a+.60,.35,.4);work_(a+.95,c['milkc']-.05,.17,.35);k=T(.9);add(c['milkc']+.35,bp(nzz(.9),180,620)*np.sin(np.pi*k/.9)**2,.45,-.4)   # asleep
add(c['same']+.05,whoosh(.4,200,2200),.3);[tick_(c['hear']-.05+i*.028,.13,-.3) for i in range(14)];add(c['hear']+.28,snap(),.6,-.3);clank(c['hear']+.30,.35,-.3);squish(c['hear']+.06,.35,-.3)
work_(c['start']+.05,c['comes']-.1,.22,-.25);rush(c['climb'],c['comes'],.3,130,1100);[bub(t,.085,rng.uniform(-.8,.4)) for t in np.arange(c['start']+.3,c['comes'],.05)];[honk(t,.36,.22,1) for t in(c['start']+.3,c['climb']+.5)]
a=c['comes'];rush(a,c['ov'],.4,300,2400);[bub(t,.10,rng.uniform(-.5,.5)) for t in np.arange(a,c['ov'],.045)]
a=c['ov'];k=T(1.);add(a+.25,bp(nzz(1.),140,1100)*np.exp(-k*3.4),.5);add(a+.3,thud(),.3);add(a+.7,thud(),.2);add(a+1.1,thud(),.12)
a=c['nob'];add(a,whoosh(.16,500,4000),.4);add(a+.12,thud(),.65)
for dd in(.36,.52):add(a+dd,whoosh(.15,900,6000),.5);add(a+dd+.06,snap(),.85)
work_(c['some']+.1,c['scan']-.1,.13,-.2);[tick_(c['some']+.05+i*.028,.16,.3-.04*i) for i in range(18)];honk(c['some']+.35,.40,.24,1)
a,s=c['scan'],c['send'];cloth(a,.22,.5);add(a+.17,thud(),.55);cloth(s,.24,.6);add(s+.21,thud(),.5);[add(s+.28+i*.05,bp(nzz(.05),1500,6000)*np.hanning(int(.05*sr)),.5) for i in range(3)]
a=c['tsh']-.12;add(a,whoosh(.2,400,5000),.5);clank(a+.16,.45);rush(a+.1,a+.65,.3,300,1900);[bub(a+.12+i*.05,.08) for i in range(10)]
for k_,g in(('thi',.6),('low',.5),('lows',.4),('st',.6)):add(c[k_]-.02,whoosh(.18,600,5000),.35,.4);add(c[k_]+.14,thud(),g,.3);add(c[k_]+.14,snap(),g*.8,.3)
a=c['give'];add(a-.02,whoosh(.42,400,4500),.5);[tick_(a+.1+i*.1,.15) for i in range(3)];squish(a+.42,.6);add(a+.42,thud(),.6);[bub(t,.10,rng.uniform(-.8,.8)) for t in np.arange(a+.44,c['stop'],.035)];[add(t,thud(),.36) for t in(a+.68,a+1.0)]
a=c['stop'];honk(a+.02,.26,.34);k=T(.5);add(a+.2,bp(nzz(.5),200,1500)*np.exp(-k*6),.4);clank(a+.58,.32,.3);add(a+.6,thud(),.35,.3)
a=c['prd'];work_(a+.05,a+.35,.14,-.2);add(a+.42,snap(),.5,-.3);k=T(1.);add(a+.7,bp(nzz(1.),180,620)*np.sin(np.pi*k)**2,.42,-.3);[bub(a+.4+i*.14,.07*(1-i/14),-.2) for i in range(12)];add(c['was']-.35,thud(),.3)
cloth(c['was']+.35,.5,.4,.3);cloth(c['came']+.05,.3,.45,.2);add(c['came']+.3,thud(),.28);add(LOOP+.12,whoosh(.28,500,4000),.2)
done('/home/claude/px/vid/overheard/mix.wav',((c['horm'],c['called']),(c['listen']+.12,c['brain']),(c['that'],c['ov']),(c['nob'],c['scan'])))
