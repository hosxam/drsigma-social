import sndlib as L
L.HEAD=L.HEAD.replace("/home/claude/tts/vo_{NM}.wav","/home/claude/px/vid/toofastdown/vo.wav")       # my own cut of the narration
L.load('toofastdown','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def lub():t=T(.15);return (np.sin(2*np.pi*(78*t-90*t*t))*np.exp(-t*24)+.18*bp(rng.standard_normal(len(t)),90,420)*np.exp(-t*30))*np.minimum(1,t*300)
def creak(d,f):t=T(d);n=rng.standard_normal(len(t));g=(np.sin(2*np.pi*(26+18*t/d)*t)>.80)*1.;return bp(g*n,f,f*4)*np.sin(np.pi*t/d)
def air(a,b,g=.05,l=120,h=600):
    d=b-a;t=T(d);n=rng.standard_normal(len(t));add(a,(bp(n,l,h)*(.8+.2*np.sin(2*np.pi*.6*t))+.25*bp(np.roll(n,777),1500,4200))*np.minimum(1,np.minimum(t*4,(d-t)*4)),g)
def jets(a,b,g=.07,f0=1.,f1=1.):
    d=b-a;t=T(d);n=rng.standard_normal(len(t));k=t/d;add(a,(bp(n,70,380)+.35*bp(np.roll(n,500),1800,3600)*(f0+(f1-f0)*k))*np.minimum(1,np.minimum(t*4,(d-t)*5)),g)
def click():t=T(.03);return bp(rng.standard_normal(len(t)),1500,5200)*np.exp(-t*170)
def pulse(a,b,g=.10,dt=.83):
    for x in np.arange(a,b,dt):add(x,lub(),g);add(x+.28,lub(),g*.55)
for k in('dam','why','look','years','kept','now','drops','but','so','far','number','who','steps','icu','drip','take','torn','stroke','nott','land'):cut(c[k])
def mon(a,b,g=.045):
    for x in np.arange(a,b,.87):add(x,beep(900,.07),g,.2)
# hook: the number runs down, the picture closes, then winds back
mon(.05,c['dam']-.1);add(.16,whoosh(.55,150,1600,0),.34)
for i in range(9):add(.20+i*.052,click(),.26-.01*i,.3)
add(.60,thud(),.40);add(.82,swish(.34,500,3800),.26)
for i in range(6):add(.86+i*.045,click(),.20,.3)
add(1.18,thud(),.20)
# eye
add(c['dam'],whoosh(.45,300,2800),.24);pulse(c['dam']+.5,c['why'],.20);add(c['dam']+.62,swish(.6,140,700),.26)
air(c['why'],c['look'],.030);pulse(c['why']+.1,c['look'],.13);add(c['blind'],swish(.9,110,520),.26)
add(c['look']+.15,whoosh(.85,200,1700),.22);pulse(c['look']+.5,c['years'],.12)
# years: pages tear, the wall thickens
for i in range(9):
    x=c['years']+.35+i/3.1
    if x<c['tight']-.35:add(x,nz(.16,1400,6500,22),.18,.5)
add(c['grew']+.1,creak(.7,220),.34);add(c['learn']+.05,creak(.45,300),.26);add(c['tight']-.05,thud(),.36);pulse(c['years']+.3,c['kept'],.10)
air(c['kept'],c['now'],.05,180,800);add(c['right'],rev(click(),.3,.3),.40);add(c['right']+.05,rev(drop(620)),.10)
# the knob goes round, the drops race
for i in range(12):add(c['now']+.42+i*(c['hour']-c['now']-.4)/12,click(),.30,-.2)
q=c['now']+.3
while q<c['drops']-.05:k=(q-c['now'])/(c['drops']-c['now']);add(q,drop(520+30*rng.random()),.09,.2);q+=.42-.28*k
add(c['normal']+.02,snap(),.7)
for d in(0,.16):add(c['hour']+.02+d,whoosh(.16,900,6000),.42);add(c['hour']+.08+d,snap(),.7)
# down like a stone
for i in range(12):add(c['drops']+.32+i*.06,click(),.22,.3)
add(c['stone']-.18,whoosh(.55,120,1700,0),.36,.4);add(c['stone']+.38,thud(),.75,.3);add(c['stone']+.40,nz(.3,120,900,12),.40,.3);mon(c['drops'],c['but']-.1,.035)
# the wall strains and springs back
for i in range(3):add(c['cant']+i*.66,creak(.34,260),.42,-.1);add(c['cant']+.34+i*.66,nz(.07,200,900,50),.20)
f_=c['so'];x=f_
for i in range(7):add(x,lub(),.17*(1-i*.12));x+=.30+.045*i
add(c['so']+.1,swish(1.1,120,700),.20)
air(c['far'],c['number'],.028,90,300);add(c['far']+.5,swish(1.2,140,600),.24);add(c['dry'],rev(nz(.25,300,1800,14),.7,.5),.20);add(c['one']+.05,whoosh(.65,160,1400),.24);add(c['where']+.1,rev(drop(430),.6,.4),.18)
mon(c['number'],c['who']-.1,.04)
for i in range(3):add(c['number']+.12+i*.21,rev(click(),.4,.5),.17,-.3+.3*i)
add(c['says'],swish(.4,300,1500),.24);add(c['says']+.3,swish(.35,300,1300),.18)
add(c['who'],swish(1.25,90,480),.36);add(c['lights'],rev(snap(),.8,.6),.42);air(c['who'],c['steps'],.030,90,320)
# the slow way down
jets(c['steps'],c['icu'],.085,1.,.9)
for i,d in enumerate((.18,.62,1.05)):add(c['steps']+d,rev(thud(),.3,.2),.24)
mon(c['icu'],c['drip'],.045);add(c['icu']+.2,swish(.3,500,2400),.14,-.6);air(c['icu'],c['take'],.022,150,500)
for i in range(4):add(c['turn']-.05+i*.07,click(),.32)
for i in range(6):add(c['turn']+.42+i*.075,click(),.30)
for i in range(6):add(c['drip']+.15+i*.29,drop(560),.08,.2)
jets(c['take'],c['torn'],.075,.9,.6)
for d in(.62,1.05,1.6):add(c['take']+d,rev(thud(),.3,.2),.22)
add(c['fifth'],servo(.3),.06);add(c['fifth']+.30,snap(),.40);add(c['first']+.2,snap(),.40);add(c['then']+.05,swish(.8,200,900),.18)
pulse(c['torn']+.05,c['stroke'],.26,.60);add(c['torn']+.12,whoosh(.3,300,2400),.20);add(c['torn']+.48,nz(.42,500,3200,7),.30,.3)
add(c['stroke']+.10,thud(),.42);add(c['stroke']+.15,swish(.7,120,600),.24);add(c['stroke']+.55,lub(),.14)
jets(c['nott'],c['land'],.070,.7,.6);add(c['norm2'],snap(),.7)
for i in range(6):add(c['nott']+.15+i*.23,swish(.12,400,1600),.09,-.5 if i%2 else .5)
for d in(0,.16):add(c['ton']+d,whoosh(.16,900,6000),.42);add(c['ton']+.06+d,snap(),.7)
jets(c['land'],D-.38,.095,.8,.35);td=c['plane']-.12
for x,g in((0,1.),(.10,.6)):add(td+x,nz(.30,900,5200,13),.42*g,.2-.4*x);add(td+x,thud(),.62*g)
add(td+.34,thud(),.40,.4);add(td+.36,nz(.2,900,4200,18),.18,.4);air(td+.1,D-.38,.06,60,240)
add(D-.40,whoosh(.36,300,2600),.24);mon(D-.32,D-.05,.045)
done('/home/claude/px/vid/toofastdown/mix.wav',((c['kept'],c['now']),(c['so'],c['far'])))
