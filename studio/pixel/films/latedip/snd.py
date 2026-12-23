import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('latedip','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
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
def scratch(d):t=T(d);return nzb(d,1800,6500)*(.35+.65*np.abs(np.sin(2*np.pi*5.5*t)))*np.minimum(1,np.minimum(t,d-t)*20)
def paper(d):t=T(d);return (nzb(d,900,5200)*(.5+.5*np.abs(np.sin(2*np.pi*11*t)))+.4*nzb(d,200,700))*np.minimum(1,np.minimum(t,d-t)*8)
def cloth(d=.4):t=T(d);return nzb(d,300,2200)*np.sin(np.pi*t/d)**2
def gushn(d):t=T(d);return nzb(d,180,1900)*np.minimum(1,np.minimum(t*5,(d-t)*5))*(.75+.25*np.sin(2*np.pi*6*t))
def step():t=T(.09);return nzb(.09,200,1800)*np.exp(-t*60)+np.sin(2*np.pi*(120*t-200*t*t))*np.exp(-t*45)*.8
def crossx(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+.06+d,snap(),.8)
def dopp(sl):                                   # the scanner sound of a small heart: two soft puffs, lower and longer when it slows
    d=.13+.05*sl;t=T(d);return nzb(d,170-50*sl,900-420*sl)*np.sin(np.pi*t/d)**1.5+.7*np.sin(2*np.pi*(96-26*sl)*t)*np.exp(-t*22)*np.minimum(1,t*300)
ts=np.arange(0,D,.002);ph=np.array([F.beat(x) for x in ts]);k=np.floor(ph)
for i in np.nonzero(np.diff(k)>0)[0]:
    x=ts[i]
    if c['stop']<x<c['line'] or c['born']<x<c['over']:continue
    r=(ph[min(len(ph)-1,i+60)]-ph[i])/.12;sl=float(np.clip((2.3-r)/1.3,0,1));g=.34+.16*sl;add(x,dopp(sl),g,-.05);add(x+.13+.06*sl,dopp(sl)[::1],g*.55,.05)
for k_ in('only','why','three','first','down','second','common','third','heres','most','time','so','when','stop','off','call','line','born','over'):cut(c[k_])
cut(c['each']+.22)
def sq(t0,t1,g=.6):d=t1-t0;add(t0,stretch(d),g);add(t0+.05,creak(d*.6,55),g*.16)
def pens(a,b,g=.10):add(a,scratch(b-a),g,.4);add(a,paper(b-a),g*.8,.2)
# hook: the wall lets go, the pen sinks
add(0,creak(.35,120)[::-1],.4);add(.05,stretch(.55)[::-1],.8);add(.22,thud(),.8);add(.25,whoosh(.5,150,1200,0),.5)
pens(c['only'],c['why'],.14);add(c['slow']-.5,whoosh(.7,120,1000,0),.55);add(c['slow'],thud(),.8);add(c['slow']+.05,snap(),.7);add(c['slow']-.35,scratch(.35),.3)
add(c['why']+.2,breath(.8),.15)
for i in range(3):add(c['three']+.05+i*.14,whoosh(.2,300,3000),.4,-.4);add(c['three']+.18+i*.14,snap(),.6)
sq(c['one'],c['first'],.5)
sq(c['press']-.3,c['nerve']+.2,.7);sq(c['nerve'],c['down'],.6);add(c['nerve']-.1,shimmer(.4),.10)
for i in range(6):add(c['nerve']+.15+i*.22,tickk(),.45,-.3+.1*i);add(c['nerve']+.17+i*.22,zap()[:int(.05*48000)]*np.linspace(1,0,int(.05*48000)),.08)
pens(c['down'],c['second'],.12);add(c['down']+.1,whoosh(.6,150,1200,0),.4);add(c['up']+.05,whoosh(.5,200,1600),.4);add(c['rest'],whoosh(.42,300,3000),.45);add(c['rest']+.42,snap(),.9);add(c['rest']+.43,thud(),.35);add(c['harm']+.02,key(),.8);add(c['harm']+.08,drop(700),.25)
p=c['pinch'];add(p-.45,stretch(.6),.7);add(p-.1,squelch(150,.25),.7);add(p-.05,creak(.3,80),.3);add(c['drop']-.05,whoosh(.3,150,2200,0),.55);add(c['drop']+.1,thud(),.5);add(c['quick']+.02,gushn(.7),.45);add(c['quick'],whoosh(.35,200,2400),.4)
pens(c['common'],c['third'],.12);[(add(c['brief']+.05*i,whoosh(.15,900,5000),.25),add(c['brief']+.14+.05*i,snap(),.45)) for i in range(3)]
s=c['third'];add(s+.05,clank(),.3);sq(c['comes']-.1,c['peaks']+.2,.8);add(c['peaks']+.05,thud(),.5);add(c['fades'],stretch(.8)[::-1],.55);add(c['then']+.1,whoosh(1.,110,900,0),.7);add(c['sinks'],thud(),.75);add(c['sinks']+.02,snap(),.5)
add(c['heres']+.05,squelch(120,.3),.5);add(c['heres']+.2,whoosh(.65,150,2600),.5)
add(c['each']+.2,gushn(.7),.45);sq(c['each']+.35,c['briefly']-.3,.85);add(c['cuts_']+.25,creak(.6,60),.3);add(c['cuts_']+.45,thud(),.5);add(c['briefly']-.15,gushn(.7),.6)
for i in range(5):add(c['briefly']+i*.09,drop(rng.uniform(280,560)),.16,-.4+.2*i)
m=c['most'];add(m+.05,whoosh(.25,300,3000),.4);[add(m+.2+i*.23,drop(rng.uniform(420,760)),.14,-.5) for i in range(7)];add(m+.85,key(),.7);add(m+.9,drop(720),.22);add(c['he'],thud(),.8);add(c['he']+.05,snap(),.6);[add(c['he']+.1+i*.13,drop(330-50*i),.2,.4) for i in range(4)]
sq(c['time'],c['low'],.6);add(c['low'],thud(),.7);add(c['low']+.02,snap(),.5);[add(c['low']+.12+i*.2,drop(300-25*i),.18,.4) for i in range(6)];add(c['leav'],stretch(.8)[::-1],.4)
add(c['so']+.05,snap(),.7);crossx(c['deep']-.30);pens(c['when'],c['stop'],.12);add(c['when']+.05,whoosh(.38,400,4200),.55);add(c['when']+.42,snap(),.9);add(c['late']+.12,thud(),.55)
q=c['stop'];[add(q+.02+i*.09,tickk(),.3) for i in range(3)];add(q+.05,whoosh(.25,300,2600),.35);add(q+.33,rev(clank()),.9);add(q+.33,thud(),.8);add(q+.36,servo(.22)[::-1],.10);add(q+.75,whoosh(.3,300,2200,0),.3)
q=c['off'];add(q+.05,nzb(.95,2500,7000)*.5,.07);add(q+.2,cloth(.6),.8);add(q+.4,creak(.35,70),.35);add(q+.48,thud(),.5);add(q+.54,key(),.7);add(q+.58,drop(700),.2)
q=c['call'];[add(q+.02+i*(1/3.25)/1.,rev(step(),.25,.2),.75,(-.2,.2)[i%2]) for i in range(3)];add(q+.05,cloth(.7),.3)
pens(c['line'],c['born'],.15);add(c['line']+.2,whoosh(.4,300,2600),.25);add(c['flat'],thud(),.6);add(c['flat']+.02,snap(),.7)
q=c['born'];[add(q+.05+i*.16,rev(clank()),.6,(-.5,0,.5)[i]) for i in range(3)];add(q+.05,whoosh(.4,200,1800),.35);add(q+.45,nzb(1.,110,420)*np.minimum(1,T(1.)*3)*np.minimum(1,(1.-T(1.))*4),.35)
q=c['over'];add(q+.05,stretch(.7)[::-1],.6);add(c['his']+.05,whoosh(.8,110,900,0),.6);add(c['now']+.05,thud(),.6);add(D-.72,paper(.7),.22);add(D-.5,stretch(.5),.8);add(D-.4,creak(.38,60),.25)
done('/home/claude/px/vid/latedip/mix.wav',((0,c['only']),(c['first'],c['down']),(c['second'],c['common']),(c['third'],c['most']),(c['time'],c['so']),(c['over'],D)))
