import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('quietstones','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;U=rng.uniform
for k in('why','bag','stores','eats','squ','hers','feels','bec','eight','these','risk','take','now','pain','high','build','drops','deal','again','so','stop','fever','yellow','hosp','but','sleep'):cut(c[k])
cut(c['under']-.05);cut(F.LOOP)
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def squelch(d=.12,f=240):t=T(d);return (np.sin(2*np.pi*(f*t+900*t*t))*.6+bp(rng.standard_normal(len(t)),300,1500)*.6)*np.sin(np.pi*t/d)**1.5
def clack(f):   # pebble on pebble, under water
    t=T(.06);return (np.sin(2*np.pi*f*t)*np.exp(-t*130)+.6*np.sin(2*np.pi*f*1.63*t)*np.exp(-t*180)+.5*bp(rng.standard_normal(len(t)),900,5000)*np.exp(-t*200))*np.minimum(1,t*3000)
def bubbles(a,b,g,n=14):
    for t in np.sort(U(a,b,int((b-a)*n))):
        q=T(.06);f=U(180,420);add(t,np.sin(2*np.pi*(f*q+2600*q*q))*np.exp(-q*55)*np.minimum(1,q*500),g*U(.5,1),U(-.7,.7))
def metal(d=.35):t=T(d);return (np.sin(2*np.pi*2380*t)+.7*np.sin(2*np.pi*3710*t)+.5*np.sin(2*np.pi*5230*t))*np.exp(-t*16)*.4+bp(rng.standard_normal(len(t)),2500,9000)*np.exp(-t*60)*.6
def creak(d):t=T(d);return bp(np.sign(np.sin(2*np.pi*(60+22*np.sin(2*np.pi*2.1*t))*t))*(.5+.5*rng.random(len(t))),200,1100)*np.sin(np.pi*t/d)
# hook: probe slides in, lands, stones rattle
add(.0,swish(.34,500,3200),.55,-.3);add(.29,thud(),.8);add(.29,nz(.1,900,4200,40),.35);add(.10,servo(.35),.10);add(.1,hiss(1.4),.03)
for t0,g in((.30,.55),(c['found']+.02,.6)):
    for i in range(12):add(t0+.02+.055*i*(1+.05*i),clack(U(900,1900)),g*np.exp(-i*.17)*U(.6,1),U(-.6,.6))
add(c['found']+.1,whoosh(.5,250,2200),.22)
for i in range(5):add(c['found']+.45+.09*i,snap(),.42,-.5+.25*i)
# trolley
a=c['why'];add(a-.05,creak(.62),.22,.4)
for t in np.arange(a,a+.55,.05):add(t,nz(.04,300,1800,90),.22*U(.5,1),.5-(t-a)*.8)
add(a+.57,thud(),.7);add(a+.57,metal(),.32);add(a+.68,metal(.2),.18,.2);add(a+.80,metal(.2),.10,-.2)
# into her
a=c['bag'];add(a+.35,shimmer(.7),.06);add(a+.4,whoosh(1.2,140,1500,0),.35);add(c['under'],swish(.7,160,900),.28)
a=c['stores'];add(a+.1,squelch(.45,170),.40);bubbles(a+.3,c['eats'],.22,14)
a=c['eats'];add(a+.10,nz(.18,1500,5200,18),.35);add(a+.13,thud(),.4);add(a+.34,metal(.18),.10)
a=c['squ'];add(a+.05,swish(.9,120,700),.55);add(a+.1,squelch(.6,120),.50);bubbles(a+.1,c['hers'],.32,26)
# every knock between the stones is a real contact in the movement
def hits(S,a,b,g):
    n=0;last=-1
    for t,e,x in S.hit:
        if a<=t<=b and t-last>.028:add(t,clack(1500-min(700,e*2)),g*min(1,e/260),(x-110)/90);last=t;n+=1
    print('hits',a,n)
hits(F.S1,c['hers'],c['feels'],.75);hits(F.S1,c['these'],c['risk'],.4);hits(F.S1,c['now'],c['shut'],.55);hits(F.S1,c['drops'],c['deal'],.75);hits(F.S1,c['again'],c['so'],.5);hits(F.S2,c['sleep']-.15,F.DUR,.75)
for i,q in enumerate(F.SPN):add(q+.18,snap(),.35,.3)
add(c['shuf'],swish(.6,150,800),.35);add(c['feels']+.1,breath(.8),.07)
add(c['bec']+.75,snap(),.5);add(c['bec']+.79,snap(),.35);add(c['exit'],whoosh(.45,200,1600),.28);add(c['exit']+.32,rev(thud(),.6,.5),.5);add(c['exit']+.70,rev(thud(),.6,.5),.35)
for i in range(10):add(c['eight']-.02+.03*i,clack(1000+60*i),.45,-.5 if i<5 else .5);
for i in range(10):
    if i not in(3,9):add(c['eight']+.45+.05*i,nz(.12,150,600,22),.35,-.5 if i<5 else .5)
add(c['eight']+.7,breath(1.0),.08);add(c['these']+.05,breath(.7,0),.06)
a=c['risk'];add(a,swish(.35,300,1600),.3);add(a+.30,thud(),.5);add(a+.30,metal(),.28);add(a+.75,metal(.5),.10,.3)
for d in(0,.16):add(c['dont']+d,whoosh(.16,900,6000),.42);add(c['dont']+d+.06,snap(),.75)
# the one that climbs
a=c['rolls'];add(a,swish(.95,200,1100),.40)
for i in range(9):add(a+.05+.09*i,clack(1050+70*i),.30,-.2+.05*i)
a=c['plugs']+.16;add(a,thud(),1.0);add(a,clack(700),.9);add(a+.01,rev(squelch(.14,150),.5,.5),.5)
def strain(a,b,g):
    add(a,creak(b-a),g);k=a
    while k<b-.2:add(k,rev(thud(),.4,.4),g*1.6);k+=.90/1.0
strain(c['shut']+.1,c['pain'],.24);add(c['pain'],nz(.4,120,500,7),.6);add(c['pain']+.08,breath(.6),.13)
for i in range(2):add(c['high']+.05+i*.38,rev(thud(),.5,.5),.6)
strain(c['build'],c['drops'],.28)
for t in np.arange(c['build']+.1,c['drops']-.05,.11):add(t,key(),.42,.5)
a=c['drops'];add(a+.08,squelch(.12,320),.6);add(a+.1,swish(.6,180,900),.35);bubbles(a+.1,c['deal'],.24,20);add(c['fades'],breath(.7,0),.12)
add(c['again'],swish(.6,200,1200),.35);add(c['again']+.58,thud(),.9);add(c['again']+.58,clack(700),.7);strain(c['again']+.6,c['so'],.26)
# out it comes
a=c['so'];add(a+.0,swish(.2,500,2600),.3);add(a+.17,snap(),.55);add(a+.18,metal(.15),.25);add(a+.34,snap(),.65);add(a+.34,metal(.15),.28);add(a+.60,nz(.08,2000,8000,50),.6);add(a+.62,squelch(.2,200),.35);add(a+.70,whoosh(.75,200,1800),.35)
# flags
for k in('stop','fever','yellow'):add(c[k]+.08,nz(.12,400,2200,24),.40,.4);add(c[k]+.12,snap(),.4,.4)
for t in np.arange(c['stop'],c['fever'],.12):add(t,key(),.55)
add(c['fever']+.05,swish(.55,600,3000),.28);add(c['yellow']+.0,rev(thud(),.7,.5),.4);add(c['hosp']+.15,servo(.4),.14);add(c['hosp']+.15,swish(.42,400,2400),.3);add(c['today'],whoosh(.4,300,2500),.25)
add(c['but']+.25,snap(),.45);add(c['nof']+.2,snap(),.45);add(c['nof'],breath(.6,0),.07)
add(c['sleep'],swish(.5,160,700),.25);bubbles(c['sleep'],F.LOOP,.12,8)
add(F.LOOP+.05,swish(.8,400,2400),.32,-.4);add(F.LOOP+.05,servo(.35),.08)
done('/home/claude/px/vid/quietstones/mix.wav',((c['stores'],c['eats']),(c['squ'],c['feels']),(c['bec'],c['eight']),(c['now'],c['pain']),(c['build'],c['deal']),(c['again'],c['so']),(c['sleep'],F.LOOP)))
