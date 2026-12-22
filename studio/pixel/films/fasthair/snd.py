import sndlib as L;L.load('fasthair','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;LOOP=round(D-.30,3)
for k in('why','into','first','per','pcos','sec','some','tum','adr','makes','voice','scalp','so','meas','scan','much','ask','when'):cut(c[k])
cut(LOOP)
nzz=lambda d:rng.standard_normal(int(d*sr))
def cloth(t,d=.3,g=.3,p=0.):add(t,bp(nzz(d),600,4200)*np.hanning(int(d*sr)),g,p)
def page(t,g=.35,p=0.):add(t,bp(nzz(.09),1500,7000)*np.hanning(int(.09*sr)),g,p);add(t+.07,snap(),g*.6,p)
def bub(t,g=.05,p=0.):add(t,drop(360+rng.random()*460),g,p)
def squish(t,g=.3,p=0.):n=int(.22*sr);add(t,bp(nzz(.22),180,1100)*np.exp(-np.arange(n)/sr*16),g,p);add(t+.02,drop(230),g*.35,p)
def rush(a,b,g=.3,l=180,h=1500):
    d=b-a;x=bp(nzz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*5,(d-k)*6))*(.7+.3*np.sin(2*np.pi*1.7*k)),g)
def clank(t,g=.4,p=0.):
    k=T(.22);add(t,sum(np.sin(2*np.pi*f*k)*np.exp(-k*q) for f,q in((1870,30),(2930,38),(4410,52)))*.4+bp(nzz(.22),2000,8000)*np.exp(-k*70),g,p)
def tick_(t,g=.25,p=0.):add(t,key(),g,p);add(t+.012,snap(),g*.5,p)
def ratchet(a,b,n,g=.22,p=0.,e=1.):
    for i in range(n):tick_(a+(b-a)*(i/n)**e,g,p)
def slam(t,g=1.):add(t,thud(),g);add(t,snap(),.7*g);clank(t+.01,.5*g);add(t+.02,rev(thud(),.7,.5),.5*g)
# two mirrors snap up
add(.01,whoosh(.22,400,5000),.7);clank(.18,.55,-.4);clank(.21,.55,.4);add(.19,thud(),.5);cloth(.30,.3,.15)
add(1.0,snap(),.3,-.3);add(1.12,snap(),.3,.3)
page(c['one'],.45,-.4);S=(c['oth']-c['one']-.18)/10
for i in range(1,10):page(c['one']+i*S,.26,-.4)
page(c['oth'],.45,.4)
for i in range(3):page(c['three']+i*.14,.5,.4)
slam(c['three']+.42,.6)
cloth(c['why']+.1,.4,.18);[add(t,thud(),.24) for t in np.arange(c['why']+.3,c['down']-.2,.5)]
# into the skin, down to the root
add(c['down']+.05,whoosh(.75,180,3200),.55);squish(c['into'],.5);rush(c['into'],c['list_'],.30,160,1200);squish(c['root']+.55,.35)
for j in range(12):bub(c['list_']+.1+j*.19,.055,rng.uniform(-.5,.5));add(c['list_']+.30+j*.19,snap(),.16,rng.uniform(-.5,.5))
add(c['women'],thud(),.35);ratchet(c['women']+.1,c['little']+.2,7,.2,.4)
for t in(c['little']+.1,c['little']+.42):bub(t,.06)
ratchet(c['turn']+.12,c['turn']+.42,9,.32,.4,1.);add(c['turn']+.42,thud(),.5,.3)
for j in range(16):bub(c['turn']+.2+j*.05,.05,rng.uniform(-.6,.6))
add(c['pale']-.02,whoosh(.4,300,3000),.35);add(c['pale']+.35,snap(),.25)
d=c['first']-c['grows'];k=T(d);add(c['grows']-.05,bp(nzz(d),300,2200)*(.35+.65*(np.sin(2*np.pi*26*k)>.2))*np.minimum(1,np.minimum(k*4,(d-k)*8)),.30);squish(c['grows']+.1,.25)
# slow one
S=(c['per']-c['crept']-.25)/10
for i in range(10):page(c['crept']+i*S,.24,-.4);tick_(c['crept']+i*S+.09,.16,.45)
for i in range(5):add(c['per']+.16+i*.17,drop(420),.14,-.4+.2*i);add(c['per']+.18+i*.17,snap(),.22)
for i in range(9):squish(c['name']-.33+i*.075,.13,rng.uniform(-.5,.5));bub(c['name']-.30+i*.075,.05)
[bub(t,.04,rng.uniform(-.5,.5)) for t in np.arange(c['name']+.6,c['sec']-.1,.31)];ratchet(c['common'],c['sec']-.2,4,.14,.4)
# fast one: the slam
cloth(c['sec']+.1,.35,.15);page(c['sec']+.05,.3,-.4)
k=T(c['slam']-c['some']);add(c['some'],bp(nzz(c['slam']-c['some']),120,900)*(k/k[-1])**2,.4);ratchet(c['some'],c['slam'],8,.2)
slam(c['slam']+.03,1.15);[bub(c['slam']+.06+j*.045,.07,rng.uniform(-.8,.8)) for j in range(16)];rush(c['slam']+.05,c['tum'],.22,200,2600)
# tumour, twice
[squish(c['tum']+.12+j*.12,.16+.03*j,.1) for j in range(7)];add(c['ov'],thud(),.4);[bub(t,.05,.4) for t in np.arange(c['ov'],c['adr']-.05,.11)]
[squish(c['adr']+.2+j*.09,.18+.02*j) for j in range(6)];add(c['adr']+.76,thud(),.45);[bub(t,.05,-.4) for t in np.arange(c['adr']+.5,c['makes'],.13)];add(c['above'],whoosh(.5,200,1600),.22)
[bub(t,.07,rng.uniform(-.7,.7)) for t in np.arange(c['makes']+.05,c['ign'],.075)];add(c['makes']+.05,thud(),.4);add(c['makes']+.5,thud(),.3)
for j in range(6):
    t=c['ign']-.03+j*.21;add(t,whoosh(.28,500,2600),.14)
    if t+.34<c['voice']:clank(t+.34,.42,-.4 if j%2==0 else .4);add(t+.34,thud(),.28)
# voice: a noise buzz that gets lower, not a note line
d=c['scalp']-c['voice']-.25;k=T(d);f=150-75*np.clip(k/.9,0,1);ph=2*np.pi*np.cumsum(f)/sr;add(c['voice']+.1,bp(np.sign(np.sin(ph))*.5+.2*nzz(d),110,1500)*(.5+.5*np.abs(np.sin(2*np.pi*3.1*k)))*np.minimum(1,np.minimum(k*8,(d-k)*8)),.10)
for j in range(13):add(c['scalp']+.12+j*.10,snap(),.20,rng.uniform(-.7,.7));add(c['scalp']+.16+j*.10,bp(nzz(.16),900,5000)*np.hanning(int(.16*sr)),.10,rng.uniform(-.7,.7))
# wrong card
x=c['pill']-.12
for dd in(0,.16):add(x+dd,whoosh(.16,900,6000),.45);add(x+dd+.06,snap(),.8)
# blood and scan
rush(c['meas']+.05,c['meas']+.85,.32,300,1900);[bub(c['meas']+.1+j*.09,.07,.1) for j in range(9)];add(c['meas']+.86,thud(),.3)
d=c['much']-c['scan'];k=T(d);add(c['scan'],bp(nzz(d),200,800)*(.6+.4*np.sign(np.sin(2*np.pi*9*k)))*np.minimum(1,np.minimum(k,d-k)*8),.26)
for t in(c['sov']+.04,c['sad']):add(t,snap(),.5);add(t,beep(900,.05),.05)
add(c['sad']+.14,thud(),.6);add(c['sad']+.15,beep(900,.05),.06);add(c['sad']+.33,beep(900,.05),.06)
# same hair, different speed
add(c['much'],whoosh(.2,400,5000),.4);clank(c['much']+.14,.4,-.4);clank(c['much']+.16,.4,.4);add(c['much']+.36,thud(),.45);add(c['much']+.37,snap(),.5)
ratchet(c['fast']+.12,c['fast']+1.1,9,.2,-.5);[page(c['fast']+.12+i*.15,.3,.45) for i in range(3)];slam(c['fast']+.46,.85)
cloth(c['ask']+.05,.3,.14)
add(c['when'],thud(),.4);[page(c['when']+.20+i*.30,.55) for i in range(2)];add(c['when']+.72,thud(),.25)
k=T(.26);add(c['when']+.85,bp(nzz(.26),1800,7000)*np.sin(np.pi*k/.26)*(.6+.4*np.sin(2*np.pi*31*k)),.35)
done('/home/claude/px/vid/fasthair/mix.wav',((c['into'],c['pale']),(c['pcos'],c['sec']),(c['tum'],c['voice'])))
