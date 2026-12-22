import sndlib as L;L.load('falsefire','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;OUTD='/home/claude/px/vid/falsefire/'
for k in('why','deep','thermo','fifty','drop','ves','body','fever','fv','flush','ruin','back','ask','womb','office'):cut(c[k])
nz=lambda d:rng.standard_normal(int(d*sr))
def cloth(t,d=.3,g=.3,p=0.):add(t,bp(nz(d),500,4200)*np.hanning(int(d*sr)),g,p)
def tick(t,g=.25,p=0.):add(t,key(),g,p);add(t+.012,snap(),g*.5,p)
def bub(t,g=.06,p=0.):add(t,drop(360+rng.random()*460),g,p)
def squish(t,g=.3,p=0.):n=int(.22*sr);add(t,bp(nz(.22),180,1100)*np.exp(-np.arange(n)/sr*16),g,p);add(t+.02,drop(230),g*.35,p)
def clank(t,g=.4,p=0.):k=T(.24);add(t,sum(np.sin(2*np.pi*f*k)*np.exp(-k*q) for f,q in((1470,28),(2630,36),(4110,52)))*.35+bp(nz(.24),1800,8000)*np.exp(-k*70),g,p);add(t,thud(),g*.8,p)
def steam(t,d=.35,g=.2,p=0.):k=T(d);add(t,bp(nz(d),1400,7000)*np.exp(-k*6)*np.minimum(1,k*60),g,p)
def bed(a,b,g=.3,l=180,h=1500,r=1.7):
    d=b-a;x=bp(nz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*6,np.maximum(0,(d-k)*7)))*(.75+.25*np.sin(2*np.pi*r*k)),g)
def flaps(a,b,g=.4):                       # card folder beating the air, 2.5 a second, both ways
    for i,t in enumerate(np.arange(a,b,.2)):add(t,bp(nz(.17),160,1500)*np.hanning(int(.17*sr)),g*(1 if i%2 else .75),.35);add(t+.08,bp(nz(.03),900,4000)*np.exp(-np.arange(int(.03*sr))/sr*120),g*.35,.4)
def shout(t,d=.36,g=.45):                  # raw nerve crackle, not a note
    k=T(d);x=np.sign(np.sin(2*np.pi*np.cumsum(120+60*np.sin(np.pi*k/d)+22*np.sin(2*np.pi*31*k))/sr))*.4+.6*nz(d);add(t,rev(bp(x,300,2800)*np.minimum(1,np.minimum(k*50,(d-k)*12)),.4,.35),g);add(t,thud(),g*.8)
def ratch(a,b,n,g=.3):[tick(t,g) for t in np.linspace(a,b,n)]
# hook
cloth(.06,.34,.75,.2);add(.10,whoosh(.36,300,5000),.7,.3);add(.40,thud(),.45,.5);add(.24,whoosh(.2,500,6000),.4,.3);tick(.30,.5,.3);flaps(.42,c['deep']-.08,.5);bed(0,c['deep'],.12,1500,6000,.6);[steam(t,.4,.07,p) for t,p in((.7,-.5),(1.6,.5),(2.2,-.5))]
[bub(t,.05,rng.uniform(-.3,.3)) for t in np.arange(.8,c['deep'],.21)]
# in
add(c['deep']+.2,whoosh(.55,160,2200),.55);clank(c['thermo']+.06,.35);ratch(c['thermo']+.25,c['next']-.1,7,.13);add(c['next']+.05,whoosh(.4,200,1800),.3);squish(c['next']+.75,.25,-.4);squish(c['next']+.95,.25,.4)
add(c['shout']-.05,whoosh(.25,300,3000),.35);shout(c['too'],.42,.5);ratch(c['too']+.12,c['too']+.34,6,.3);clank(c['too']+.36,.3)
[add(c['one']-.02+i*.055,drop(300+rng.random()*220),.17,rng.uniform(-.5,.5)) for i in range(15)];bed(c['years'],c['drop'],.12,120,700,.5)
cloth(c['fifty']+.1,.4,.12);[add(t,drop(620-26*i),.13,rng.uniform(-.5,.5)) for i,t in enumerate(np.linspace(c['drop']+.15,c['jumpy']+.3,15))]
for t in np.arange(c['jumpy'],c['fire'],.075):add(t,bp(nz(.05),700,5000)*np.exp(-np.arange(int(.05*sr))/sr*90),.12+.22*(t-c['jumpy']),rng.uniform(-.5,.5))
shout(c['fire']+.02,.46,.6);b=c['bel'];ratch(b-.22,b,8,.42);clank(b+.02,.65);add(b,thud(),.7)
for i,t in enumerate(np.arange(b+.2,c['ves']-.1,.17)):add(t,thud(),.35,-.3 if i%2 else .3)
# skin
bed(c['ves'],c['open'],.14,120,600);o=c['open'];add(o-.03,whoosh(.3,150,3500),.75);[clank(o+.04+i*.05,.3,-.5+i*.5) for i in range(3)];add(o+.02,thud(),.8);bed(o,c['body'],.42,140,1500,2.1)
[add(t,drop(380+rng.random()*500),.12,rng.uniform(-.7,.7)) for t in np.arange(c['sweat'],c['body'],.055)]
# boiler room
n=c['never'];bed(c['body'],n+.25,.55,900,7500,5.);bed(n+.2,c['fever'],.12,900,6000,5.);k=T(.42);add(n-.08,bp((np.sin(2*np.pi*(120*k+110*k*k))>.55).astype(float)+.2*nz(.42),350,3200)*np.minimum(1,(.42-k)*12),.35,-.2);clank(n+.34,.55,-.4);[add(t,drop(700),.12,.2) for t in(n+.6,n+.83)]
# fever
add(c['fever']+.05,snap(),.5);[(add(c['no']+x,whoosh(.16,900,6000),.5),add(c['no']+x+.06,snap(),.85)) for x in(0,.16)]
bed(c['fv'],c['hers'],.32,70,380,1.1);[add(t,thud(),.24,rng.uniform(-.4,.4)) for t in np.arange(c['fv']+.2,c['hers'],.24)];h=c['hers'];add(h,whoosh(.3,300,5000),.6,.3);bed(h+.05,c['flush'],.4,700,5000,2.);[bub(t,.09,.4) for t in np.arange(h+.1,c['flush'],.07)]
flaps(c['flush']+.02,c['ruin']-.06,.45)
# night
bed(c['ruin'],c['back'],.12,140,700,.35);cloth(c['ruin']+.25,.5,.35,-.3);cloth(c['ruin']+1.05,.45,.3,.3);[add(t,key(),.22,.6) for t in np.arange(c['ruin']+.1,c['back'],.5)]
[add(c['back']-.05+.4+i*.055,drop(280+rng.random()*200),.2,rng.uniform(-.5,.5)) for i in range(15)];ratch(c['back']+.45,c['works']+.1,9,.2);add(c['works'],thud(),.45)
# gate
a=c['ask'];add(a+.02,whoosh(.2,400,5000),.5);clank(a+.2,.85);[tick(a+.27+i*.045,.24,rng.uniform(-.2,.2)) for i in range(25)];add(a+.6,snap(),.4);[(add(c[q],snap(),.4),tick(c[q]+.3,.45)) for q in('breast','clot')];clank(c['suit']+.05,.35)
o=c['other'];add(o,whoosh(.36,250,3500),.5,.3);clank(o+.36,.5,.4);add(o+.3,whoosh(.25,400,4000),.4,.4);[bub(t,.10,rng.uniform(-.3,.5)) for t in np.arange(o+.4,c['womb'],.07)]
# womb
bed(c['womb'],c['without'],.13,110,520,.9);squish(c['womb']+.1,.3);[bub(t,.09,rng.uniform(-.6,.6)) for t in np.arange(c['alone'],c['without'],.1)];[squish(t,.2+.03*i) for i,t in enumerate(np.linspace(c['grow']+.05,c['so']-.3,6))]
add(c['second'],whoosh(.3,300,3500),.45);[add(c['second']+.05+i*.06,drop(520),.15,(-1)**i*.5) for i in range(8)];add(c['prot'],thud(),.4)
w=c['without'];add(w,whoosh(.24,400,5000),.5,.3);tick(w+.22,.5);[add(w+.1+i*.1,drop(340+120*i),.35,-.4) for i in(0,1)];add(c['usual']+.1,drop(340),.45,.4)
# office again
bed(c['office'],D,.12,1500,6000,.6);[steam(t,.4,.07,p) for t,p in((c['office']+.4,-.5),(c['office']+1.3,.5))];j=c['jack'];cloth(j,.42,.7,.3);add(j,whoosh(.4,300,4000),.5,.4);add(j+.40,thud(),.5);cloth(j+.42,.25,.35)
done(OUTD+'mix.wav',((c['deep'],c['fifty']),(c['drop'],c['body']),(c['fv'],c['flush']),(c['back'],c['office'])))
