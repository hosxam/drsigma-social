import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('slackhammock','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;U=rng.uniform
for k in('tab','why','und','laugh','push','hard','hers','sag','slip','fr','sq','but','train','teach','mon','cough','check','all','diff','com','treat','end'):cut(c[k])
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def amb(d,l,h):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t,d-t)*5)*(.8+.2*np.sin(2*np.pi*.4*t))
def ha(f=230,d=.13):
    """a breathy laugh syllable: air plus a falling, rough voice"""
    t=T(d);g=np.minimum(1,t*60)*np.exp(-t*16);f0=f*(1.12-1.6*t);s=np.sign(np.sin(2*np.pi*np.cumsum(f0)/sr))*.5;return (bp(s,600,1300)*1.3+bp(s,2200,3200)*.4+bp(rng.standard_normal(len(t)),900,4500)*.7)*g
def laugh(t0,t1,g=.4,st=.145):
    for i,t in enumerate(np.arange(t0,t1,st)):add(t,rev(ha(270-7*(i%7)),.3,.12),g*(1-.06*(i%7)),-.4);add(t+.06,rev(ha(215-6*(i%6),.12),.3,.12),g*.8*(1-.06*(i%6)),.4)
def creak(d=.35,a=60,b=130):
    t=T(d);p=np.cumsum(lp(a,b,t/d))/sr;return bp((np.sin(2*np.pi*p)>.96).astype(float),500,3200)*np.minimum(1,np.minimum(t,d-t)*20)*2.
lp=lambda a,b,k:a+(b-a)*k
def cup():return nz(.12,2600,8000,45)
# cafe
for a,b in((0,c['und']),(c['end'],D)):add(a,amb(b-a,180,900),.13)
laugh(0,c['leak'],.42);add(.02,cup(),.5,-.1);add(.14,cup(),.3,.1);add(.03,thud(),.5)
add(c['leak']+.02,swish(.25,300,1800),.45,-.3);add(c['leak']+.10,rev(thud(),.6,.4),.5);add(c['leak']+.45,breath(.35),.16)
add(c['tab']+.15,swish(.25,900,4500),.35,.3)
for i in range(5):add(c['tab']+.38+i*.05,nz(.03,2500,8000,120),.35,.1)
add(c['why']+.05,swish(.3,200,900),.2)
# into the pelvis
add(c['und'],whoosh(.6,150,2400,0),.5);add(c['und'],amb(c['laugh']-c['und'],50,260),.35);add(c['und']+.45,drop(300),.2)
add(c['ham']+.05,creak(.55,40,150),.5);add(c['ham']+.05,swish(.55,250,1600),.45);add(c['ham']+.60,snap(),.8);add(c['ham']+.60,thud(),.6)
for i in range(5):add(c['mus']+.1+i*.14,creak(.10,70,90),.25,U(-.3,.3))
add(c['fro']+.33,snap(),.55,-.4);add(c['fro']+.35,thud(),.35,-.4);add(c['back']+.1,swish(.4,200,1200),.3);add(c['back']+.46,snap(),.55,.4);add(c['back']+.48,thud(),.35,.4)
for i,t in enumerate(np.arange(c['pip']+.2,c['laugh'],.19)):add(t,drop(420-20*(i%4)),.16,-.1)
# the laugh from inside
laugh(c['laugh']+.03,c['push'],.40)
add(c['push'],amb(c['hers']-c['push'],50,240),.35)
for t in(c['push']+.02,c['push']+1.24):
    add(t,whoosh(.55,60,1500,0),.8);add(t+.42,rev(thud(),.6,.4),.75)
add(c['hard']+.02,thud(),1.);add(c['hard']+.02,rev(nz(.3,60,420,12),.7,.5),.9);add(c['hard']+.3,creak(.5,35,60),.35)
add(c['mom']+.1,swish(.35,300,1500),.25);add(c['tight'],creak(.28,60,220),.7);add(c['tight']+.10,snap(),1.);add(c['tight']+.10,thud(),.9)
for i in range(4):add(c['tight']+.2+i*.05,key(),.4)
add(c['shut']+.35,snap(),.45);add(c['shut']+.37,nz(.08,200,900,50),.4)
# garden hammock
add(c['hers'],amb(c['sag']-c['hers'],1200,5000),.05);add(c['hers']+.22,thud(),.9);add(c['hers']+.25,creak(.9,30,75),.75);add(c['hers']+.7,creak(.4,50,40),.4,.3);add(c['hers']+1.25,swish(.35,250,1500),.35)
add(c['sag']+.02,creak(.45,120,35),.6);add(c['sag']+.05,whoosh(.45,80,1500,0),.45)
for i in range(4):add(c['sag']+.1+i*.1,key(),.35)
add(c['slip'],amb(c['fr']-c['slip'],50,240),.35)
for j in(0,1.45):
    t=c['slip']+j
    if t<c['fr']-.3:add(t,whoosh(.4,60,1500,0),.6);add(t+.12,thud(),.8);add(t+.14,swish(.4,900,3200),.22);add(t+.72,rev(drop(520),.6,.4),.45)
# the friend
add(c['fr']+.1,breath(.4),.20,.2);add(c['fr']+.3,breath(.3),.14,.2)
for i in range(3):add(c['sq']+.10+i*.72,creak(.35,50,120),.45);add(c['sq']+.10+i*.72,nz(.25,80,500,12),.6);add(c['sq']+.22+i*.72,swish(.3,900,3000),.14)
for i in range(14):add(c['calm']-.22+i*.05,nz(.03,1800,6000,120),.25,U(-.6,.6))
add(c['calm']+.1,swish(.8,120,600),.45);add(c['calm']+.5,breath(.6),.12)
for i in range(12):add(c['but']+.05+i*.05,nz(.03,1800,6000,120),.22,U(-.6,.6))
add(c['isnt']-.22,snap(),.5)
for d in(-.10,.06):add(c['isnt']+d,whoosh(.16,900,6000),.42);add(c['isnt']+d+.06,snap(),.8)
# training
for i in range(3):add(c['train']+.25+i*.22,creak(.16,60,150),.5)
add(c['teach'],amb(c['mon']-c['teach'],160,800),.10);add(c['teach']+.2,swish(.25,500,2600),.2,.3);add(c['teach']+.48,swish(.25,500,2600),.2,.3)
d=(c['cough']-c['mon'])/3.4
for i in range(3):t=c['mon']+i*d;add(t,swish(.18,900,5200),.6,.3);add(t+.04,snap(),.5,.3);add(t+.12,creak(.18,60,160+30*i),.45)
add(c['cough']+.12,creak(.25,60,240),.7);add(c['cough']+.2,snap(),.9);add(c['cough']+.2,thud(),.7)
def coughs():t=T(.24);return bp(rng.standard_normal(len(t)),350,2600)*(np.exp(-t*26)+.5*np.exp(-((t-.12)/.03)**2))*np.minimum(1,t*300)
add(c['cgh']+.02,rev(coughs(),.4,.2),1.1);add(c['cgh']+.02,thud(),.8);add(c['cgh']+.18,snap(),.5)
# sample, tap, search
add(c['check']+.02,swish(.18,600,3000),.35);add(c['check']+.32,rev(nz(.10,500,2600,40),.3,.3),.6);add(c['check']+.40,drop(380),.25);add(c['check']+1.1,drop(460),.2);add(c['blood']+.2,snap(),.7);add(c['blood']+.22,rev(thud(),.7,.5),.6)
for i in range(1,5):
    t=c['all']+i*.30-.02
    if t<c['diff']:add(t,rev(drop(560),.7,.5),.55)
t=T(c['diff']-c['all']);add(c['all'],bp(rng.standard_normal(len(t)),150,600)*np.minimum(1,(t[-1]-t)*6),.12)
add(c['diff']+.05,whoosh(.5,300,3000),.3);add(c['diff']+.6,whoosh(.45,300,3000,0),.25)
for i in range(4):add(c['com']+i*.09+.03,snap(),.55,(-.4,.4)[i%2])
add(c['treat']+.08,creak(.25,60,240),.65);add(c['treat']+.25,snap(),.9);add(c['treat']+.25,thud(),.7)
# laugh again, and it holds
laugh(c['last']-.40,D-.12,.42);t=c['last']-.60;add(t,creak(.2,60,240),.6);add(t+.12,snap(),.8);add(t+.3,thud(),.7);add(F.LOOP,whoosh(.35,300,2400),.2)
done('/home/claude/px/vid/slackhammock/mix.wav',())
