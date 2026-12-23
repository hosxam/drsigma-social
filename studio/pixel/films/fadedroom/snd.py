import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('fadedroom','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F,math
c=C;U=rng.uniform
for k in('used','now','same','imag','food','wakes','reads','fault','lazy','brain','week','ask','sleeps','help','five','check','thy','treat','some','said','next_'):cut(c[k])
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def creak(d=.25,f=300):t=T(d);r=rng.standard_normal(len(t));g=(np.sin(2*np.pi*(38+30*t/d)*t)>.75);return bp(r*g,f,f*4)*np.sin(np.pi*t/d)**.7
def crowd(d,at=.12,rel=.6):
    """a stadium: many voices as breathy noise bands that wander, no tune"""
    t=T(d);o=0
    for l,h,g in((260,620,1.),(700,1300,.8),(1500,2900,.35)):o=o+g*bp(rng.standard_normal(len(t)),l,h)*(.75+.25*np.sin(2*np.pi*U(2.,5.)*t+U(0,6)))
    return o*np.minimum(1,t/at)*np.minimum(1,(d-t)/rel)
def muffle(a,h=420):return bp(a,90,h)
def click():t=T(.03);return bp(rng.standard_normal(len(t)),900,3800)*np.exp(-t*160)
def ratchet(t,g=.5):add(t,click(),g);add(t+.008,nz(.05,220,900,70),g*.7)
def drain(d=.9):                                            # the sound going out of the room: bright to dull noise
    t=T(d);n=rng.standard_normal(len(t));k=t/d;return (bp(n,1500,6000)*(1-k)**2+bp(n,300,1200)*(1-k)*.8+bp(n,90,260)*k*.9)*np.minimum(1,t*20)*np.minimum(1,(d-t)*5)
def sea(d):t=T(d);return bp(rng.standard_normal(len(t)),250,2600)*(.35+.65*np.sin(np.pi*((t/2.1+.25)%1))**2)*np.minimum(1,np.minimum(t*4,(d-t)*4))
def step():t=T(.14);return .9*np.sin(2*np.pi*(125*t-280*t*t))*np.exp(-t*34)+.45*bp(rng.standard_normal(len(t)),400,1900)*np.exp(-t*55)
# hook: kick, net, cheer that goes dull as the colour leaves
add(0,crowd(1.3,.05,.7),.50);add(.0,step(),.7);add(.18,nz(.28,900,5200,14),.6);add(.19,thud(),.8);add(.30,drain(1.1),.55);add(.75,muffle(crowd(c['used']-.75,.3,.3)),.26);add(.62,breath(1.1,0),.16)
# memory: loud
a=c['used'];add(a,crowd(c['now']-a,.08,.12),.72);add(a+.1,nz(.25,900,5000,14),.4)
for t in(a+.12,a+.42,a+.70,a+1.02,a+1.3):add(t,thud(),.34,U(-.3,.3))
a=c['now'];add(a,drain(.45),.4);add(a+.1,muffle(crowd(c['hol']-a-.1,.2,.2),300),.20);add(a+.2,breath(1.0,0),.17)
# postcard
a=c['hol'];add(a,swish(.24,600,3800),.42);add(a+.19,snap(),.6);add(a+.2,nz(.08,200,900,40),.4);add(a+.38,whoosh(.42,250,2400),.26);add(a+.4,sea(c['same']-a-.35),.24)
a=c['same'];add(a+.02,nz(.34,300,1500,6),.28);add(a+.32,thud(),.55);add(a+.34,creak(.14,500),.25);add(a+.40,drain(.55),.22)
# the room, the dial
a,k=c['imag'],c['turns'];add(a+.12,snap(),.35);add(a+.1,crowd(k-a,.3,.4),.15);add(k-.16,swish(.18,500,2600),.24)
for i in range(7):
    t=k+i*.28+.06
    if t<c['food']-.05:ratchet(t,.70)
for t in(.45,.80,1.10,1.35,1.6):add(k+t,drain(.30),.26,U(-.4,.4))
ds=[t for t in np.arange(a+.6,c['fault']+1,1/60)]
for p,q in zip(ds,ds[1:]):
    if F.day(q)!=F.day(p):add(q,swish(.09,1200,5200),.26,.35);add(q+.05,click(),.38,.35)
a=c['food'];add(a+.05,hiss(.5),.03);add(a+.20,drain(.75),.34);add(a+.55,nz(.10,1500,4200,34),.18)
a=c['wakes'];add(a+.05,swish(.35,300,1500),.20);add(a+.18,breath(.55),.16)
for t in(a+.02,a+.52):add(t,click(),.5,-.2)
a,g=c['reads'],c['gone'];add(a+.02,swish(.26,900,4600),.34)
for i in range(10):add(g+.02+i*.045,nz(.05,1800,5200,60),.17,U(-.5,.5))
add(g,swish(.6,500,3600),.26)
a=c['fault']
for i in range(4):add(a+.10+i*.27,swish(.08,900,3800),.22,(-1)**i*.3);add(a+.17+i*.27,snap(),.48,(-1)**i*.3);add(a+.18+i*.27,nz(.07,160,700,40),.38)
a=c['lazy'];add(a,snap(),.45)
def crossout(x):
    for d in(0,.16):add(x+d,whoosh(.16,900,6000),.40);add(x+d+.06,snap(),.72)
crossout(c['nolazy']+.05);crossout(c['reset'])
# brain: three hums of filtered noise, out of step
a,e=c['brain'],c['week'];add(a,whoosh(.4,150,2200),.36)
for tt,f,p,(l,h) in((c['mood'],2.1,-.5,(170,330)),(c['inter'],3.3,0.,(330,640)),(c['slp'],1.5,.5,(120,220))):
    d=e-tt;t=T(d);add(tt,click(),.55,p);add(tt,bp(rng.standard_normal(len(t)),l,h)*(.35+.65*np.clip(np.sin(2*np.pi*f*t),0,1))*np.minimum(1,np.minimum(t*8,(d-t)*8)),.42,p)
for i in range(5):add(c['out']+i*.15,creak(.10,420+90*(i%2)),.24,U(-.5,.5))
a=c['week'];add(a,sea(c['ask']-a),.34);add(a+.05,snap(),.4)
# someone pulls up a chair
a=c['ask'];add(a,nz(.34,260,1300,5),.55,.3);add(a+.02,creak(.3,380),.45,.3);add(a+.32,thud(),.55,.2);add(a+.52,swish(.4,350,1700),.24,.2);add(a+.92,creak(.26,240),.38,.2);add(a+.93,nz(.25,150,700,14),.35,.2)
for k in('ask','sleeps','kindly'):add(c[k]+.05,swish(.12,700,3000),.22);add(c[k]+.2,snap(),.5)
add(c['kindly']+.3,breath(.6),.12);add(c['yes']-.35,breath(.5,0),.13)
a=c['stay'];add(a+.05,swish(.38,300,1500),.24,.1);add(a+.36,nz(.14,140,700,22),.55)
a=c['help'];add(a+.05,click(),.7,.2);add(a+.07,creak(.45,300),.42);add(a+.1,whoosh(.5,150,1900),.16);add(a+.62,step(),.3)
# the rule
a=c['five']
for i in range(5):add(a+.16+i*.17,click(),.5);add(a+.20+i*.17,snap(),.42)
for i in range(14):add(c['two']+.05+i*.0443,click(),.42,-.4+(i%7)*.13)
add(c['way'],swish(.45,250,1200),.34);add(c['way']+.42,thud(),.55);add(c['dep'],nz(.4,90,420,8),.55)
a=c['check'];add(a+.02,snap(),.4)
for i in range(4):add(a+.28+i*.13,drop(520+U(-30,30)),.10)
add(a+.05,swish(.55,300,1100),.26);add(c['thy']+.02,whoosh(.25,300,2400),.26);add(c['thy']+.22,snap(),.4)
a,k=c['treat'],c['talk'];add(a+.1,swish(1.2,250,2200),.20)
def mumble(t0,n,l,h,p,g=.22):
    for i in range(n):add(t0+i*.12,nz(.10,l,h,16),g*U(.7,1.),p)
mumble(k-.2,5,240,900,-.4);mumble(k+.4,4,180,700,.4);add(k-.25,snap(),.38,-.3);add(k+.35,snap(),.38,.3)
a=c['some'];add(a+.02,swish(.2,1200,5200),.28);add(c['med'],click(),.6);add(c['med']+.01,nz(.06,600,2200,60),.35)
add(c['said']+.35,breath(.8,0),.14);add(c['next_']+.05,creak(.2,240),.2,.2);add(c['next_']+.1,muffle(crowd(c['little']-c['next_'],.2,.2),500),.14)
# the lamp, and the room opens up again
a=c['little'];add(a+.10,click(),.95,-.3);add(a+.11,snap(),.55,-.3);add(a+.2,crowd(DEND:=D-a-.2,1.5,.12),.42);add(a+.2,whoosh(1.4,150,3200),.22);add(c['back']-.05,swish(.35,350,1700),.16,-.2)
# every segment of the bar
p=round(F.lev(c['imag']))
for t in np.arange(c['imag']+.3,D-.05,1/60):
    q=round(F.lev(t))
    if q!=p and not(c['brain']<t<c['week']) and not(c['help']<t<c['treat']):add(t,click(),.36,-.1)
    p=q
for i in range(7):add(c['imag']+.27+i*.02,click(),.24)
done('/home/claude/px/vid/fadedroom/mix.wav')
