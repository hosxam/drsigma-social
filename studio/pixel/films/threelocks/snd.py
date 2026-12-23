import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('threelocks','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
def nzb(d,l,h):t=T(d);return bp(rng.standard_normal(len(t)),l,h)
_wh=whoosh
def whoosh(d=.4,l=300,h=3500,up=1):
    if h>1300:return _wh(d,l,h,up)
    t=T(d);return nzb(d,l,h)*np.sin(np.pi*t/d)**2
def stretch(d=.5):t=T(d);return nzb(d,90,520)*(.6+.4*np.sin(2*np.pi*19*t))*np.sin(np.pi*t/d)*1.6
def creak(d=.3,f=90):t=T(d);s=(np.sin(2*np.pi*(f*t+f*.8*t*t))>.6).astype(float);return bp(s+.15*rng.standard_normal(len(t)),400,3800)*np.sin(np.pi*t/d)**.7
def squelch(f=260,d=.14):t=T(d);return (np.sin(2*np.pi*(f*t+900*t*t))*.6+nzb(d,250,1500)*.7)*np.exp(-t*26)*np.minimum(1,t*300)
def clank():t=T(.22);n=rng.standard_normal(len(t));return bp(n,900,3400)*np.exp(-t*55)+.5*bp(n,2600,6000)*np.exp(-t*24)+np.sin(2*np.pi*(170*t-200*t*t))*np.exp(-t*34)*.6
def tickk():t=T(.03);return nzb(.03,2200,7000)*np.exp(-t*190)
def ticks(a,b,r,g=.3):
    for i,t in enumerate(np.arange(a,b,1/r)):add(t,tickk(),g*(1 if i%2 else .75),.35)
def scratch(d):t=T(d);return nzb(d,1800,6500)*(.35+.65*np.abs(np.sin(2*np.pi*5.5*t)))*np.minimum(1,np.minimum(t,d-t)*20)
def baby(a,b,g=.10):                      # quick, steady, soft: the baby's heart, never stops
    for t in np.arange(a,b,1/2.35):add(t,thud(),g,-.15);add(t+.10,thud(),g*.55,-.15)
def squeeze(a,T0,n,g=.6):
    for i in range(n):add(a+i*T0,stretch(T0*.95),g);add(a+i*T0+.1,creak(T0*.6,55),g*.14)
def steps(a,b,n):
    for i in range(n):t=a+(b-a)*i/n;add(t,thud(),.34,.5-.5*i/n);add(t+.02,snap(),.12,.5-.5*i/n)
def crossx(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+.06+d,snap(),.8)
def gear(a,b,r=26,g=.22):
    for t in np.arange(a,b,1/r):add(t,key(),g*rng.uniform(.6,1),-.35)
SL=D-.42;HS=.50
def bang(t,g=1.):add(t,rev(thud(),.6,.4),1.1*g);add(t,thud(),.6*g);add(t+.02,creak(.34,58),.34*g);add(t+.05,nzb(.5,1800,6000)*np.exp(-T(.5)*7),.10*g)
def lockdrop(t,p=.3):add(t,clank(),.8,p);add(t+.02,thud(),.55,p);add(t+.12,tickk(),.4,p)
def ring_(t):
    for k in range(2):q=T(.34);add(t+k*.42,np.sign(np.sin(2*np.pi*23*q))*bp(rng.standard_normal(len(q)),1900,3600)*np.minimum(1,(.34-q)*20),.22,.2)
for k in('push','head','what','first','womb','second','fits','this','chin','third','bones','shout','key','count','exam','face','low','scalp','weak','sen','strong2','more','wall','tear','call','help','cs','never','nobody'):cut(c[k])
cut(HS);cut(c['oxy']+.10)
# the door is hit from inside
bang(.0,1.);bang(c['what']+.1,.9);bang(c['what']+.72,.8)
add(HS+.1,breath(.7),.2);add(HS+.2,creak(.3,120),.12)
add(c['push'],stretch(1.4),.55);add(c['push']+.05,creak(1.,46),.2);add(c['push']+.1,clank(),.35,.4);add(c['push']+.3,breath(1.1),.16)
squeeze(c['head']+.05,.62,2,.75);[add(c['head']+.36+.62*i,thud(),.6) for i in(0,1)]
for i in range(3):lockdrop(c['three']+.25+.30*i)
for k,f in(('first',.0),('second',.1),('third',-.1)):add(c[k]-.05,whoosh(.25,300,3000),.4);add(c[k]+.14,clank(),.85,f);add(c[k]+.15,rev(thud()),.7);add(c[k]+.4,creak(.3,150),.12)
squeeze(c['womb']+.1,.92,3,.85);add(c['womb']+.05,scratch(c['second']-c['womb']-.2),.10)
# the passenger
add(c['fits']+.1,whoosh(.4,500,4000),.3);add(c['fits']+.5,snap(),.6);add(c['tuck'],squelch(150,.3),.4);add(c['tuck']+.2,whoosh(.9,150,1100),.34);add(c['tuck']+.52,key(),.7);add(c['tuck']+.55,drop(760),.28)
add(c['this']+.05,shimmer(.5),.06);add(c['this']+.05,whoosh(.4,900,6000),.2)
add(c['chin']+.05,squelch(120,.4),.55);add(c['chin']+.1,creak(.5,80),.2);add(c['wider']+.1,whoosh(.25,400,3500),.4);add(c['wider']+.34,thud(),.8);squeeze(c['wider']+.45,.66,2,.7);[add(c['wider']+.78+.66*i,thud(),.6) for i in(0,1)]
# the passage
add(c['bones'],servo(1.1),.05);add(c['bones']+.1,creak(.9,70),.2);add(c['bones']+.05,whoosh(1.1,150,1200),.35);add(c['room']-.1,shimmer(.7),.08);add(c['room']-.1,whoosh(.8,900,5000),.3)
# shouting, card, key
add(c['shout']+.12,snap(),.7,-.4);add(c['shout']+.12,breath(.35),.35,-.4);add(c['shout']+.42,snap(),.7,.4);add(c['shout']+.42,breath(.35),.35,.4);add(c['harder'],snap(),.6);add(c['harder']+.02,thud(),.4);crossx(c['but'])
add(c['key']+.02,whoosh(.32,700,5000),.35);gear(c['key']+.22,c['key']+.36,40,.5);add(c['key']+.36,clank(),.6);add(c['key']+.42,clank(),.9);add(c['key']+.44,snap(),.7)
for i in range(6):add(c['one']+.12+.1*i,clank(),.34,(-1)**i*.3)
# examine
for i in range(2):add(c['count']+.05+.62*i,stretch(.5),.5);add(c['count']+.12+.62*i,nzb(.34,400,2600)*np.sin(np.pi*T(.34)/.34)**2,.3);add(c['count']+.42+.62*i,scratch(.12),.4);add(c['count']+.45+.62*i,snap(),.35)
add(c['exam']+.02,whoosh(.3,300,2500),.35);add(c['exam']+.22,snap(),1.);add(c['exam']+.23,nzb(.12,900,5000)*np.exp(-T(.12)*40),.7)
gear(c['face']+.05,c['face']+.9,16,.35);add(c['face']+.95,clank(),.4)
for i in range(5):add(c['low']+.05+.07*i,tickk(),.6,-.3+.15*i)
add(c['low']+.4,creak(.3,130),.12);add(c['scalp']+.15,stretch(.8),.5);add(c['scalp']+.2,squelch(110,.5),.4);add(c['scalp']+.1,whoosh(.5,300,2400),.25)
# weak: drip. strong: no
add(c['weak']+.1,stretch(.7),.18);add(c['weak']+.05,scratch(.7),.10)
for i in range(3):add(c['sen']+.25+i/2.4,drop(560),.42)
b=c['oxy']+.1;squeeze(b,.55,2,.9);add(b+.05,whoosh(.9,120,1200),.45);add(b+.5,squelch(130,.35),.4)
squeeze(c['strong2'],.62,3,1.);[add(c['strong2']+.31+.62*i,thud(),.75) for i in range(3)]
add(c['more']+.12,snap(),.6);add(c['more']+.14,thud(),.4);[add(c['more']+.2+i/2.4,drop(520),.35) for i in range(2)];crossx(c['dang'])
for i in range(3):t=c['wall']+.24+.46*i;add(t,rev(thud()),1.05);add(t,clank(),.18);add(t-.2,stretch(.4),.7)
add(c['tear'],stretch(1.2),1.);add(c['tear']+.05,creak(1.1,44),.45)
for i in range(3):add(c['tear']+.1+.38*i,thud(),.55);add(c['tear']+.22+.38*i,thud(),.35)
# help comes
ring_(c['call']-.02);add(c['call']+.2,clank(),.7);add(c['call']+.36,snap(),.6)
steps(c['help']-.05,c['help']+.75,4)
add(c['cs']+.02,clank(),.5);add(c['cs']+.05,hiss(1.1),.05);add(c['cs']+.1,whoosh(.5,300,2600),.35);add(c['cs']+.55,breath(.6),.2);add(c['never']+.25,breath(.9),.2)
# the locks
add(c['nobody']+.02,key(),.7);add(c['nobody']+.02,whoosh(.35,900,4000),.2)
for i in range(3):add(c['locks']+.08+.13*i,clank(),.85,.3);add(c['locks']+.1+.13*i,snap(),.5,.3)
e=c['locks']+.52;add(e,creak(.45,64),.5);add(e,whoosh(.5,200,3000),.45)
for i in range(3):add(e+.42+.1*i,clank(),.45,-.4+.4*i)
add(SL-.2,whoosh(.2,200,2500),.5);bang(SL-.01,1.1)
done('/home/claude/px/vid/threelocks/mix.wav',((c['head'],c['what']),(c['womb'],c['second']),(c['fits'],c['third']),(c['face'],c['sen']),(b,c['more']),(c['wall'],c['call'])))
