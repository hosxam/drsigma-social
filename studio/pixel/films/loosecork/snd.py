import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('loosecork','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;LOOP=D-.42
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
def crossx(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+.06+d,snap(),.8)
def pour(d):t=T(d);return nzb(d,300,4200)*np.minimum(1,np.minimum(t*14,(d-t)*3))*(.8+.2*np.sin(2*np.pi*7*t))
def drips(t,n,d,g=.2):
    for i in range(n):add(t+rng.uniform(0,d),drop(rng.uniform(300,1100)),g*rng.uniform(.5,1),rng.uniform(-.6,.6))
def rubber(d=.4,f=120):t=T(d);return bp(np.sign(np.sin(2*np.pi*(f*t+f*1.1*t*t)))*.5+rng.standard_normal(len(t))*.5,500,3400)*np.sin(np.pi*t/d)**.8
for k in('mid','glove','what','most','cork','noth','this','bot','br','terr','so','cord','now','his','heart','wait','ask','chk','soft','call','keep','knees','cs','none','beat','smile'):cut(c[k])
cut(LOOP)
# the baby's heart: runs with the strip on screen, slows with it
last=-1
for t in np.arange(c['most'],LOOP,1/240):
    if c['cork']<t<c['noth'] or c['terr']<t<c['so'] or c['cs']<t<c['none'] or t>c['smile']:last=int(F.hbt(t));continue
    n=int(F.hbt(t))
    if n!=last:
        last=n;g=.17+.20*float(F.slow(t));add(t,thud(),g,-.1);add(t+.10,thud(),g*.55,-.1)
# hook
add(0,pour(.3),.35);add(.18,rev(thud()),.9);add(.18,pour(1.15),.75);add(.2,drop(240),.6);drips(.2,16,.9,.24)
add(c['mid']+.05,whoosh(.22,400,4000),.35);add(c['mid']+.5,breath(.9),.14)
g=c['glove'];add(g+.02,rubber(.7,70),.40);add(g+.75,rubber(.5,120),.42);e=c['what']-.30;add(e,snap(),1.);add(e,clank(),.55);add(e+.01,thud(),.6);add(c['what']+.1,rubber(.18,150),.14)
# cork
add(c['most'],whoosh(.8,150,1600),.35);add(c['cork']+.05,whoosh(.2,300,3000),.3);add(c['cork']+.2,rev(thud()),.9);add(c['cork']+.2,squelch(180,.14),.6);drips(c['cork']+.4,4,.9,.12);add(c['noth']+.1,stretch(.8),.45);add(c['noth']+.35,key(),.7);add(c['noth']+.38,drop(700),.28)
add(c['this'],whoosh(.6,150,2600),.6);add(c['this']+.5,thud(),.4);add(c['bot']+.05,whoosh(.35,250,2500),.3);add(c['foot'],whoosh(.3,250,2500),.3);add(c['foot']+.3,squelch(210,.16),.35);add(c['br']+.1,thud(),.35)
add(c['terr']+.1,squelch(150,.2),.6);add(c['terr']+.15,pour(1.45),.55);drips(c['terr']+.2,18,1.3,.2)
z=c['rush'];add(z,drop(260),.7);add(z,snap(),.7);add(z,pour(2.9),.62);drips(z,26,2.6,.18);add(z+.05,whoosh(.9,200,3200),.3)
for i in range(5):add(c['slide']+i*.28,squelch(150+18*i,.2),.36,-.3)
add(c['now']+.05,stretch(.5),.5);add(c['drops'],whoosh(.3,200,1500,0),.5);add(c['drops']+.28,rev(thud()),.75);add(c['lean']+.18,squelch(120,.3),.8);add(c['lean']+.2,thud(),.7)
for i in range(9):add(c['his']+.1+i*.2,squelch(300,.08),.16)
add(c['pin'],stretch(.5),1.);add(c['pin']+.28,rev(thud()),.9);add(c['pin']+.1,rubber(.4,60),.3);add(c['bones']+.02,thud(),.6);add(c['bones']+.02,creak(.35,70),.35)
add(c['heart']+.4,whoosh(1.1,150,900,0),.3)
add(c['wait']+.05,snap(),.4);add(c['wait']+.07,thud(),.3);crossx(c['each']-.02);squeeze(c['wait']+.1,1.35,2,1.)
add(c['ask']+.05,breath(.45),.16);add(c['chk']+.1,whoosh(.8,200,1800),.35);add(c['right']+.3,squelch(230,.12),.35)
for i in range(3):add(c['soft']+.3+i*1.02,squelch(260,.12),.42)
add(c['thats'],thud(),.4)
b=c['call'];add(b+.0,whoosh(.18,500,4000),.35);add(b+.18,clank(),.9);add(b+.18,thud(),.8)
for i in range(4):add(b+.27+i*.17,creak(.12,400),.16)
add(c['keep']+.1,squelch(180,.2),.45);add(c['lift'],stretch(1.),.8);add(c['off'],squelch(240,.3),.6);add(c['off']+.05,whoosh(.5,300,3500),.3)
add(c['knees']+.05,nzb(.6,300,2200)*np.sin(np.pi*T(.6)/.6)**2,.4);add(c['knees']+.5,thud(),.35);add(c['chest'],nzb(.4,300,2200)*np.sin(np.pi*T(.4)/.4)**2,.35);add(c['chest']+.3,thud(),.3)
add(c['cs']+.02,nzb(1.2,120,700)*np.minimum(1,(1.2-T(1.2))*3),.45);add(c['cs']+.34,whoosh(.5,200,2400),.45);add(c['cs']+.34,clank(),.5);add(c['cs']+.85,thud(),.5)
add(c['none']+.45,whoosh(.5,300,2000,0),.3);add(c['good'],key(),.7);add(c['good']+.03,drop(760),.3);add(c['smile']+.25,breath(1.),.18)
add(LOOP+.02,pour(.4),.25)
done('/home/claude/px/vid/loosecork/mix.wav',((c['most'],c['cork']),(c['noth'],c['terr']),(c['so'],c['wait']),(c['chk'],c['call']),(c['keep'],c['knees']),(c['none'],c['smile'])))
