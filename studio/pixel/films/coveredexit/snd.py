import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('coveredexit','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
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
for k in('glove','why','bec','us','over','then','cant','edge','ves','bleeds','often','img','so','look','drip','tests','help','scan','spec','fing','cov','baby','cs','nop','put_','pick'):cut(c[k])
cut(c['blood']+.42);cut(LOOP)
def cloth(d=.4):t=T(d);return nzb(d,300,2200)*np.sin(np.pi*t/d)**2
def slap():t=T(.10);return nzb(.10,500,3200)*np.exp(-t*60)+np.sin(2*np.pi*(190*t-300*t*t))*np.exp(-t*40)*.6
def gushn(d):t=T(d);return nzb(d,180,1900)*np.minimum(1,np.minimum(t*5,(d-t)*5))*(.75+.25*np.sin(2*np.pi*6*t))
def crossx2(t):crossx(t)
# hook: hand rushes in, wrist caught
add(0,whoosh(.30,300,3600),.8);add(.12,cloth(.2),.4);add(.28,rev(slap()),1.);add(.28,thud(),.8);add(.32,rubber(.35,110),.34);add(.8,rubber(.25,140),.12)
add(c['blood']+.02,cloth(.35),.3);add(c['blood']+.45,clank(),.38);add(c['blood']+.62,drop(260),.5)
add(c['glove']+.05,rubber(.5,90),.36);add(c['glove']+.9,snap(),.6);add(c['why'],rubber(.4,120),.3);add(c['why']+.1,thud(),.5);add(c['why']+.75,rubber(.3,100),.2)
b=c['bec'];add(b+.28,whoosh(.7,150,2400),.6);add(b+.5,squelch(150,.25),.35)
for i in range(3):add(b+.98+i*.31,tickk(),.5);add(b+.98+i*.31,drop(420+90*(i%2)),.12)
baby(c['bec']+1.,c['then'],.10)
add(c['us']+.1,squelch(200,.18),.3);add(c['out'],whoosh(.4,200,2000,0),.4);add(c['out']+.15,key(),.7);add(c['out']+.17,drop(700),.22)
add(c['low']-.05,whoosh(.45,120,900,0),.5);add(c['low']+.25,squelch(130,.3),.7);add(c['low']+.3,thud(),.5);add(c['over']+.15,thud(),.55);add(c['over']+.15,squelch(170,.16),.3)
add(c['bot'],stretch(.9),.75);add(c['bot']+.9,stretch(.9),.7);add(c['bot']+.2,creak(1.2,45),.16);add(c['cant']+.05,creak(.7,70),.36);add(c['cant']+.5,stretch(.9),.7);ticks(c['cant']+.7,c['edge'],9,.18)
add(c['edge']+.12,squelch(160,.35),.85);add(c['edge']+.2,thud(),.5);add(c['edge']+.15,creak(.35,60),.25)
for i in range(9):add(c['ves']+.12+i*.09,snap(),.42,-.5+i*.1)
add(c['op']-.35,gushn(.85),.55);add(c['op'],squelch(140,.3),.7);add(c['op'],thud(),.6)
for i in range(5):add(c['bleeds']+.05+i*.17,drop(rng.uniform(280,520)),.24,.1)
add(c['often']+.2,breath(.9),.16)
g=c['img'];add(g+.05,shimmer(.5),.10);add(g+.05,whoosh(.6,400,4000),.25);add(c['goes'],stretch(.9),.45);add(c['goes']+.3,squelch(210,.18),.28);add(c['nohead']+.15,whoosh(.35,300,2400),.35);add(c['ispl']+.12,squelch(130,.22),.75);add(c['ispl']+.12,thud(),.5)
for i in range(8):add(g+.2+i*.68,drop(rng.uniform(300,600)),.10,.1)
add(c['push']+.08,stretch(.3),.6);add(c['push']+.22,rev(slap()),.8);add(c['push']+.22,squelch(110,.3),.8);add(c['flood']+.05,gushn(1.3),.95);add(c['flood']+.05,rev(thud()),.7);drips(c['flood']+.2,18,.9,.2)
z=c['so']-.52;add(z,whoosh(.46,300,5200)[::-1],.6);[add(z+i*.05,tickk(),.35) for i in range(9)]
s=c['so'];add(s+.02,snap(),.5);crossx(s+.12);add(s+.3,rubber(.3,110),.2)
add(c['look']+.05,cloth(.5),.4);add(c['look']+.05,key(),.6);add(c['look']+.45,breath(.5),.14)
add(c['drip']+.12,cloth(.16),.3);add(c['drip']+.13,drop(560),.3);add(c['drip']+.38,drop(560),.3);add(c['tests']+.10,tickk(),1.);add(c['tests']+.12,clank(),.22);add(c['tests']+.22,tickk(),.9);add(c['tests']+.24,clank(),.2)
h=c['help'];add(h+.14,clank(),.7);add(h+.14,thud(),.8);[add(h+.24+i*.17,creak(.12,400),.16) for i in range(4)]
s=c['scan'];add(s+.02,whoosh(.45,500,4200),.4);add(s,nzb(1.,120,420)*np.minimum(1,(1.-T(1.))*4),.18);add(s+.55,key(),.7);add(s+.62,drop(640),.2);add(c['spec']+.02,key(),.7)
add(c['spec']+.1,whoosh(.25,400,3500),.35);add(c['spec']+.2,clank(),.25);add(c['allow'],key(),.8);add(c['allow']+.04,drop(740),.28);add(c['fing']+.08,rubber(.3,130),.25);add(c['waits']-.02,thud(),.5);add(c['waits']+.05,scratch(.5),.10)
add(c['cov']+.05,nzb(1.4,120,420)*np.minimum(1,(1.4-T(1.4))*4),.16);add(c['exitt'],thud(),.7);add(c['exitt']+.02,snap(),.5)
add(c['baby']+.1,whoosh(.9,200,3000),.5);add(c['way']+.1,drop(620),.25);baby(c['baby'],c['cs'],.10)
add(c['cs'],clank(),.35);add(c['cs']+.05,cloth(.4),.4);add(c['cs']+.45,breath(.5),.2);add(c['cs']+.85,breath(.35,0),.14)
add(c['nop']+.2,breath(.7),.14);add(c['nod']+.05,thud(),.7);add(c['nod']+.33,thud(),.45)
p=c['put_'];add(p+.02,whoosh(.4,300,2200,0),.45);add(p+.42,rev(clank()),.55);add(p+.42,slap(),.8);add(p+.62,slap(),.3)
k=c['pick'];add(k+.02,cloth(.3),.4);add(k+.15,thud(),.4);[add(k+.3+i*.35,whoosh(.3,700,3600),.22) for i in range(3)]
add(LOOP,whoosh(.4,200,1800),.4)
done('/home/claude/px/vid/coveredexit/mix.wav',((c['us'],c['often']),(c['img'],c['so']),(c['baby'],c['cs'])))
