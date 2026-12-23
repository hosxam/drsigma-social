import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('loststreams','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;U=rng.uniform
for k in('why','makes','thou','but','one','now','some','still','dry','cream','test','scan','small','anti','isnt','wit','tab','life','own','rash','just','ask'):cut(c[k])
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def squelch(d=.12,f=240):t=T(d);return (np.sin(2*np.pi*(f*t+900*t*t))*.6+bp(rng.standard_normal(len(t)),300,1500)*.6)*np.sin(np.pi*t/d)**1.5
def boom(t,g=.6):add(t,rev(thud(),.6,.6),g)
def creak(d):t=T(d);return bp(np.sign(np.sin(2*np.pi*(52+18*np.sin(2*np.pi*1.7*t))*t))*(.5+.5*rng.random(len(t))),160,1000)*np.sin(np.pi*t/d)
def clack(f):t=T(.08);return (np.sin(2*np.pi*f*t)*np.exp(-t*90)+.6*np.sin(2*np.pi*f*1.63*t)*np.exp(-t*130)+.5*bp(rng.standard_normal(len(t)),900,5000)*np.exp(-t*180))*np.minimum(1,t*3000)
def paper(t,g=.3,d=.2,p=.4):q=T(d);add(t,bp(rng.standard_normal(len(q)),1300,7000)*np.sin(np.pi*q/d)*(.4+.6*np.abs(np.sin(2*np.pi*19*q))),g,p);add(t+.03,snap(),g*.9,p)
def bub(a,b,g,n=12):
    for t in np.sort(U(a,b,int(max(0,b-a)*n))):q=T(.06);f=U(180,420);add(t,np.sin(2*np.pi*(f*q+2600*q*q))*np.exp(-q*55)*np.minimum(1,q*500),g*U(.5,1),U(-.7,.7))
def brook(a,b,g,l=350,h=2600):
    """running water : filtered noise that swells and dips, with bubbles"""
    d=b-a;t=T(d);n=bp(rng.standard_normal(len(t)),l,h)*(.6+.25*np.sin(2*np.pi*2.3*t+1)+.15*np.sin(2*np.pi*5.1*t));add(a,n*np.minimum(1,np.minimum(t/.12,(d-t)/.12)),g);bub(a,b,g*1.3,16)
def rake(t,g=.6,p=0.):
    q=T(.16);add(t,bp(rng.standard_normal(len(q)),1500,6500)*np.sin(np.pi*q/.16)*(.35+.65*(np.sin(2*np.pi*66*q)>0)),g,p)
# hook : nails on dry skin in the dark, 2.6 strokes a second ; then the lamp
P=1/2.6
for i in range(16):
    t=i*P/2
    if t<F.LAMP-.02:rake(t+.01,.75 if i%2==0 else .5,-.15 if i%2 else .15)
add(F.LAMP-.01,clack(900),1.);add(F.LAMP,snap(),.9);boom(F.LAMP+.02,.55);add(F.LAMP+.12,swish(.45,300,1600),.35,.4);add(F.LAMP+.5,swish(1.0,500,2400),.12)
boom(c['why']+.03,.6);add(c['why']+.45,whoosh(.4,250,2600),.35);add(c['why']+.85,thud(),.35)
add(c['go']+.05,whoosh(.85,160,3600),.6);boom(c['makes'],.6)
brook(c['makes']+.15,c['thou'],.20);brook(c['thou'],c['but'],.34)
# the immune cells roll in
for i in range(9):add(c['but']+.12+i*.11,squelch(.13,120+U(-20,40)),.38,(-1)**i*.5);add(c['but']+.18+i*.11,thud(),.18,(-1)**i*.5)
boom(c['turned'],.6);brook(c['but'],c['one'],.13)
for t in np.sort(U(c['turned']+.05,c['one'],20)):add(t,nz(.07,700,4200,60),.38,U(-.6,.6))
add(c['turned']+.05,creak(1.0),.20)
# one by one
brook(c['one'],c['quiet'],.18);brook(c['quiet'],c['now'],.08)
TT=sorted(F.TCL)
for i,t in enumerate(TT[::4]):
    if t<c['now']:add(t+.1,clack(520-14*i),.50,(-1)**i*.4);add(t+.12,squelch(.10,90),.30,(-1)**i*.4)
for t in np.arange(c['quiet'],c['now']-.1,.24):paper(t,.34)
add(c['now']+.02,swish(1.1,110,700),.6);add(c['now']+.1,squelch(.9,70),.42);bub(c['now'],c['some'],.26,20);add(c['now']+.3,creak(.9),.18);boom(c['now']+.03,.5)
# blood to the nerve endings
add(c['some']+.1,whoosh(.6,200,1800),.35);bub(c['some'],c['wakes']-.6,.13,9)
for t in np.arange(c['some']+.15,c['wakes']-.8,.82):boom(t,.38);add(t+.24,thud(),.16)
add(c['wakes']-.95,whoosh(1.0,180,3200),.45)
for i in range(18):add(c['wakes']+.03+i*.085,zap(),.13+.05*(i%3==0),U(-.7,.7));add(c['wakes']+.03+i*.085,key(),.30,U(-.6,.6))
for i in range(4):rake(c['wakes']+.35+i*.3,.22,.3)
for i in range(3):add(c['still']+.05+i*.14,thud(),.5,(-.4,.4,0)[i]);add(c['still']+.05+i*.14,snap(),.5,(-.4,.4,0)[i])
add(c['still']+.5,swish(.8,200,900),.18)
add(c['dry']+.02,thud(),.5);add(c['dry']+.02,snap(),.4)
for d in(0,.16):add(c['dry']+.72+d,whoosh(.16,900,6000),.45);add(c['dry']+.78+d,snap(),.85)
add(c['cream']+.1,squelch(.62,85),.5,.1);add(c['cream']+.12,swish(.6,300,1500),.25);add(c['cant']-.1,servo(.25),.10);boom(c['cant']+.12,.55);bub(c['cant']+.2,c['test'],.10,8)
# tests
q=T(.6);add(c['test'],bp(rng.standard_normal(len(q)),300,1800)*np.sin(np.pi*q/.6)**.7*(.5+.5*np.abs(np.sin(2*np.pi*12*q))),.38,-.2);add(c['test']+.02,clack(1500),.35,-.2);add(c['alp']+.02,swish(.4,300,2400),.25,.4);add(c['alp']+.1,thud(),.4,.4)
for i in range(16):add(c['high']-.45+i*.044,key(),.28+.02*i,.4)
boom(c['high']+.25,.75);add(c['high']+.25,snap(),.6,.4)
add(c['scan'],swish(.3,500,3200),.35);add(c['scan']+.05,hiss(1.05),.045)
for i in range(3):add(c['scan']+.2+i*.3,key(),.4)
add(c['small'],whoosh(.4,250,4200),.5);brook(c['small']+.35,c['anti'],.10,600,3600)
for i in range(14):add(c['small']+.2+i*.07,key(),.20,U(-.6,.6))
# the witness
add(c['anti']+.03,whoosh(.55,250,2000),.4,.4);add(c['anti']+.55,thud(),.45,.3);brook(c['anti'],c['tab'],.05);add(c['ama'],snap(),.5);boom(c['isnt']+.05,.55)
for i in range(3):add(c['isnt']+.05+i*.12,snap(),.4,-.3)
add(c['wit']+.02,swish(.22,500,3000),.4);add(c['wit']+.22,clack(380),.7);add(c['name']+.42,swish(.22,700,4200),.45);add(c['name']+.55,clack(460),.8);boom(c['name']+.56,.6);add(c['pbc']+.02,thud(),.45)
# tablet, life, itch medicine
add(c['tab']+.05,whoosh(c['slow']-c['tab']-.3,250,1600),.35);t=c['slow']-.24;add(t,rev(drop(260),.6,.6),.7);add(t,squelch(.2,150),.6);boom(t+.02,.6);brook(t+.1,c['life'],.22)
for i in range(14):add(c['life']+.12+i*.095,clack(1100+60*(i%3)),.30,-.5+.33*(i%4))
add(c['life'],servo(1.3),.05)
add(c['own']+.05,swish(.35,250,1300),.35,-.3);add(c['own']+.36,thud(),.85,.3);add(c['own']+.37,clack(700),.6,.3);add(c['own']+.37,nz(.2,1500,6000,20),.3,.3)
for i in range(5):add(c['own']+.6+i*.14,zap(),.09*(1-.18*i),.3)
boom(c['rash']+.03,.45);add(c['rash']+.1,swish(.6,400,1800),.14)
for i in range(3):rake(c['just']+.05+i*.24,.30)
boom(c['ask']+.03,.4);add(c['ask']+.25,whoosh(.42,250,2600),.35);add(c['liv'],thud(),.5)
add(F.LOFF-.01,clack(820),1.);add(F.LOFF,snap(),.8);add(F.LOFF+.04,swish(.2,300,1500),.35,.4)
for i in range(-2,1):
    t=F.DUR+i*P/2
    if F.LOFF+.2<t<F.DUR-.05:rake(t,.7)
done('/home/claude/px/vid/loststreams/mix.wav',((c['makes'],c['but']),(c['some'],c['still']),(c['small'],c['anti'])))
