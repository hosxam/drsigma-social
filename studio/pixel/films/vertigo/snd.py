import sndlib as L;L.load('vertigo','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
for k in('go','loops','moves','nxt','night','fall','now','withm','brain','stop','secs','hearing','tab','but','eyes','which','end'):cut(c[k])
def bub(t,g=.05,p=0.):add(t,drop(420+rng.random()*520),g,p)
def chalk(t,g=.2,p=0.):n=int(.05*sr);add(t,bp(rng.standard_normal(n),2600,9000)*np.exp(-np.arange(n)/sr*85),g,p);add(t+.004,key(),g*1.1,p)
def rattle(a,b,rate=16,g=.13,p0=-.3,p1=.3):
    for t in np.arange(a,b,1/rate):chalk(t+rng.uniform(0,.03),g*rng.uniform(.5,1.2),p0+(p1-p0)*(t-a)/(b-a))
def cloth(t,d=.5,g=.3,p=0.):n=int(d*sr);add(t,bp(rng.standard_normal(n),350,2600)*np.hanning(n)*(1+.5*np.sin(np.arange(n)/sr*70)),g,p)
def spinair(a,b,g=.3,rate=1.6):
    n=int((b-a)*sr);q=np.arange(n)/sr;x=bp(rng.standard_normal(n),160,900)+.5*bp(rng.standard_normal(n),900,2400)*(.5+.5*np.sin(2*np.pi*rate*q));e=np.minimum(1,np.minimum(q*4,(b-a-q)*5));pn=np.sin(2*np.pi*rate*q);i=int(a*sr);m=min(n,N-i);w=(x*e*(.55+.45*np.sin(2*np.pi*rate*q+1)))[:m]*g;fx[i:i+m,0]+=w*(1-.8*pn[:m])*.8;fx[i:i+m,1]+=w*(1+.8*pn[:m])*.8
def fluid(a,b,g=.16,p=0.):
    n=int((b-a)*sr);q=np.arange(n)/sr;add(a,bp(rng.standard_normal(n),200,1100)*np.minimum(1,np.minimum(q*5,(b-a-q)*5))*(.7+.3*np.sin(2*np.pi*2.3*q)),g,p)
    for t in np.arange(a+.1,b-.1,.17):bub(t,.045,rng.uniform(-.6,.6))
def cross_(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+d+.06,snap(),.8)
def zing(t,g=.10):n=int(.09*sr);add(t,bp(rng.standard_normal(n),2500,7000)*np.exp(-np.arange(n)/sr*45),g,rng.uniform(-.4,.4))
# hook
cloth(.02,.5,.55);add(.36,thud(),.55,-.2);spinair(.36,c['go'],.55)
for t in(1.0,1.9,2.75):add(t,breath(.5),.10,-.2)
# into the ear
add(c['go']+.05,whoosh(1.0,180,2600),.5);add(c['past']-.35,whoosh(.8,200,1600),.35);add(c['drum']-.18,thud(),.75);add(c['drum']-.12,rev(thud(),.8,.6),.35);fluid(c['drum'],c['loops']+.2,.12)
for i,k in enumerate(('three','little','lps')):add(c[k],rev(drop(380+40*i)),.24,-.3+.3*i);add(c[k],snap(),.2)
fluid(c['fluid'],c['moves'],.16)
for i in range(4):add(c['turn']+.05+i*.36,whoosh(.34,200,1500,i%2),.20,(-.5,.5)[i%2])
fluid(c['moves'],c['nxt'],.24);add(c['hairs']+.05,servo(.4),.03);add(c['hairs'],whoosh(.6,150,1500),.25)
for t in np.arange(c['bend']-.2,c['nxt'],.085):zing(t,.09)
# crystals
rattle(c['nxt']+.1,c['real']-.1,9,.10);add(c['real'],shimmer(.4),.12);chalk(c['real']+.05,.6);add(c['real']+.05,thud(),.25)
for t in np.arange(c['made'],c['made']+.6,.11):n=int(.09*sr);add(t,bp(rng.standard_normal(n),1800,5200)*np.hanning(n),.24)
add(c['night']+.02,whoosh(.45,150,1500),.3);add(c['night']+.4,breath(.7),.10)
for i in range(6):chalk(c['loose']+i*.07,.5,-.4+.15*i);add(c['loose']+i*.07,snap(),.12)
rattle(c['fall'],c['now'],15,.24,.4,-.3);add(c['wrong'],rev(thud(),.7,.5),.6);add(c['wrong'],beep(210,.2),.10)
# head turns, they roll
cloth(c['now']+.40,.6,.42);spinair(c['now']+.55,c['withm'],.42,1.9);rattle(c['now']+.55,c['now']+1.25,24,.30,-.5,.4);cloth(c['now']+1.5,.5,.32);rattle(c['now']+1.65,c['withm'],24,.32,.4,-.5)
fluid(c['withm'],c['brain'],.26,-.2);rattle(c['withm'],c['hb2']+.3,13,.20,0,-.7);add(c['withm']+.2,whoosh(.8,150,1500),.28,-.3)
for t in np.arange(c['hb2'],c['stop']-.1,.07):zing(t,.10)
spinair(c['brain']+.05,c['isnt']+.35,.5,1.8);cross_(c['isnt']+.25)
rattle(c['stop'],c['settle']+.35,10,.18,-.2,0);chalk(c['settle']+.45,.35);fluid(c['stop'],c['secs'],.08)
for t in np.arange(c['secs']+.1,c['hearing'],.25):add(t,key(),.5,.4)
add(c['gone'],breath(.8),.16)
# hearing, scan, tablet
for i in range(3):add(c['hearing']+.1+i*.45,bp(tone_(520,.4)+.2*rng.standard_normal(int(.4*sr)),300,1200)*np.exp(-T(.4)*7),.10)
add(c['scan'],thud(),.4);cross_(c['noscan'])
for d in(0.,.22,.44,.7,.85):
    t=c['tab']+d+.34
    if t<c['but']:add(t,snap(),.6,rng.uniform(-.5,.5));add(t,drop(700),.12);add(t+.02,thud(),.2)
add(c['tab']+.25,thud(),.3);cross_(c['cant'])
# treatment
add(c['but']+.05,whoosh(.4,250,2500),.2);t1=c['lay']+.10
cloth(t1,.75,.55);add(t1+.70,thud(),.6,.2);rattle(t1+.45,c['eyes'],20,.30,.4,-.1)
for i in range(3):
    t=c['eyes']+.10+i*.37
    if t<c['which']-.05:add(t+.1,whoosh(.12,700,4000),.30);add(t+.16,snap(),.30)
for i in range(2):add(c['which']+.12+i*.5,beep(300,.14),.09,-.3)
cloth(c['one']+.1,.62,.40);rattle(c['one']+.3,c['another']-.1,20,.28,0,-.5);cloth(c['another'],.62,.5);rattle(c['another']+.2,c['drop'],20,.28,-.5,0)
cloth(c['drop']+.1,.6,.45);rattle(c['drop']+.3,c['home'],24,.30,-.2,.1)
for i in range(7):chalk(c['home']-.02+i*.045,.5,.1)
add(c['home']+.02,rev(thud(),.5,.4),.55)
# loop end
cloth(c['end']+.12,.5,.5);add(c['end']+.62,thud(),.35,-.2);add(c['still']+.1,breath(.9),.18,-.2);add(c['still']+.5,shimmer(.3),.05,.4);chalk(c['still']+.62,.3,.4);cloth(D-.45,.4,.35)
done('/home/claude/px/vid/vertigo/mix.wav',((c['drum'],c['nxt']),(c['fall'],c['secs'])))
