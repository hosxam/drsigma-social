import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('emptyguards','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import math
import film as F
c=C;c['today_']=4.52;U=rng.uniform
for k in('honey','what','one','years','two','this','gave','follow','fac','hurts','wear','germ','noone','trap','cools','ask','count','stops','hosp','weekly','end','just'):cut(c[k])
cut(F.END)
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def room(d,l=80,h=420):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t,d-t)*5)*(.8+.2*np.sin(2*np.pi*.4*t))
def swish(d=.2,l=300,h=1300):l,h=sorted((l,h));t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def tock():return rev(nz(.08,500,2600,70)+.6*nz(.08,140,500,45),.25,.2)
def clink():return nz(.18,3200,7800,46)+.35*nz(.18,1500,2600,60)
def bub(f=300):t=T(.09);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*34)*np.minimum(1,t*300)
def under(a,b,g=.16,l=60,h=300):add(a,room(b-a,l,h),g)
def squish(t,g=.4,p=0.):add(t,nz(.22,180,1100,16),g,p);add(t+.02,bub(230),g*.35,p)
def switch(t,g=1.,p=0.):add(t,nz(.05,900,5200,120),g,p);add(t+.01,rev(nz(.14,120,600,34),.5,.4),g*.9,p)
def thump(t,g=1.):add(t,rev(thud(),.4,.35),g);add(t,nz(.14,90,500,28),g*.6)
def skitter(a,b,n,g=.16):
    for i in range(n):add(a+(b-a)*(i+U())/n,nz(.025,1800,6000,150),g*U(.5,1.2),U(-.7,.7))

def ear(t,g=1.):squish(t,g);add(t+.03,bub(190),.55*g);thump(t+.02,.7*g);add(t+.10,breath(.45),.35*g)
def pour(a,b,g):d=b-a;x=bp(rng.standard_normal(int(d*sr)),1100,5200);q=np.arange(len(x))/len(x);add(a,x*np.minimum(1,np.minimum(q*14,(1-q)*14))*g,1.,.3);[add(a+U()*d,bub(500+U(-120,160)),.16,.3+U(-.2,.2)) for _ in range(int(d*8))]
# one swallow
add(0.,swish(.28,220,900),.35);ear(F.SW,1.);under(0,c['honey'],.10,120,900)
# honey, hand, tube
h=c['honey'];add(h,nz(.42,140,900,5),.55,.4);add(h+.38,clink(),.6);thump(h+.40,.6);add(h+.44,clink(),.25)
b=c['test'];add(b-.28,swish(.3,300,1800),.45,.5);add(b+.02,tock(),.55);add(b+.04,nz(.44,160,1100,4),.7,-.3);u=c['blood'];add(u-.12,swish(.34,400,2600),.55);add(u+.2,clink(),.7);thump(u+.2,.5);thump(c['today_']+.08,1.);add(c['today_']+.08,snap(),.7)
under(h,c['what'],.05,120,900);under(c['what'],c['years'],.05,120,900);[squish(c['what']+.35+.5*i,.18) for i in range(2)]
# tablet spins and settles
a=c['one'];thump(a+.16,.8);add(a+.16,clink(),.5);[add(a+.16+q,tock(),g) for q,g in((.12,.5),(.24,.4),(.33,.3),(.40,.22),(.46,.15))]
# voices : murmur without words
x=T(c['two']-c['years']);
for j,p in enumerate((-.7,.6,0,.8,-.4)):
    n=bp(rng.standard_normal(len(x)),260+90*j,900+260*j);sy=.5+.5*np.sin(2*np.pi*(3.1+.7*j)*x+j)*np.sin(2*np.pi*(1.3+.4*j)*x);add(c['years'],n*sy**2*np.clip((x-.1-.25*j)*4,0,1),.34,p)
for i in range(5):add(c['years']+(.10+.17*i)*(c['two']-.5-c['years'])/1.1,bub(320),.35,(-.7,.7,.7,-.7,0)[i])
# two boxes, two crosses
a=c['two'];[(add(a+q,swish(.22,250,1500),.5,p),thump(a+q+.22,.8)) for q,p in((.02,-.6),(.30,.6))]
d=c['didnt']+.04;[(add(d+q,snap(),.8),add(d+q,swish(.14,900,5200),.55)) for q in(0,.16,.32)]
# clozapine lands, colour comes back
a=c['this'];add(a,swish(.24,250,1800),.5);thump(a+.24,1.3);add(a+.24,tock(),.6);add(c['cloz']+.02,nz(.2,900,4200,18),.5,.4)
g=c['gave'];add(g,whoosh(.8,160,2600),.6);pour(g+.45,c['follow'],.20);under(g,c['follow'],.08,1500,5000)
# down into the hip bone
under(c['follow'],c['fac'],.24,60,320);add(c['follow'],whoosh(1.2,110,1800),.6);[add(c['follow']+.1+i*.11,bub(260+30*i),.26,U(-.3,.3)) for i in range(9)];thump(c['bones']+.36,1.2);thump(c['bones']+.48,.6)
# the carousel : gear teeth follow the real turning angle, guards rattle down the slide
ts=np.arange(c['fac'],c['hurts'],.002);ph=np.array([F.phi(q) for q in ts]);st=2*math.pi/28
for i in range(1,len(ts)):
    if int(ph[i]/st)!=int(ph[i-1]/st):add(ts[i],nz(.05,500,2400,80),.42,-.15);add(ts[i],nz(.06,140,480,50),.40,.1)
st=2*math.pi/9
for i in range(1,len(ts)):
    if int((ph[i]-F.EXIT)/st)!=int((ph[i-1]-F.EXIT)/st):add(ts[i],bub(340),.45,.5);add(ts[i]+.02,swish(.35,300,1300),.22,.4);squish(ts[i]+.5,.2,-.3)
x=T(c['shuts']-c['fac']);add(c['fac'],bp(rng.standard_normal(len(x)),70,320)*np.minimum(1,x*4),.26);[add(c['bill']+.1+i*.09,bub(300+U(-60,120)),.24,U(-.6,.6)) for i in range(12)]
for i in range(16):add(c['few']+i*(c['shuts']-c['few'])/20+.60,tock(),.42,U(-.4,.4));add(c['few']+i*(c['shuts']-c['few'])/20+.60,clink(),.14,U(-.4,.4))
s=c['shuts'];x=T(1.5);add(s-.05,bp(rng.standard_normal(len(x)),160,900)*(.4+.6*np.sign(np.sin(2*np.pi*(26*np.exp(-x*1.5))*x)))*np.exp(-x*2.1),.75);[switch(s+.46+.32*j,1.2,(.4,-.4,0)[j]) for j in range(3)];x=T(.8);add(s+1.2,bp(rng.standard_normal(len(x)),50,220)*np.exp(-x*4),.9)
# he notices nothing
under(c['hurts'],c['wear'],.08,1500,5000);pour(c['hurts']+.05,c['hurts']+.8,.16);pour(c['well'],c['wear']-.1,.16)
# vessel : slow wash, guards go one by one
under(c['wear'],c['germ'],.26,80,420)
for i in range(8):add(c['wear']+.3+i*.30,swish(.22,500,2200),.30*(1-i*.06),U(-.6,.6));add(c['wear']+.42+i*.30,bub(420-34*i),.34,U(-.6,.6))
# the germ, the empty box
under(c['germ'],c['noone'],.16,120,700);l=c['lands']+.22;add(l-.8,swish(.8,400,2200),.35,-.2);squish(l,1.);thump(l,.7)
n=c['noone'];x=T(.40);add(n+.05,bp(rng.standard_normal(len(x)),500,2200)*(.4+.6*(np.sin(2*np.pi*31*x)>0))*np.sin(np.pi*x/.4),.45,.2);add(n+.42,tock(),.6,.2);skitter(n+.1,c['trap'],34,.30);x=T(1.4);add(n+.2,bp(rng.standard_normal(len(x)),260,760)*np.sin(np.pi*x/1.4)**2,.30)
# trap
under(c['trap'],c['cools'],.08,120,900);thump(c['trap']+.05,.8);add(c['trap']+.7,breath(.8),.35);add(c['para']-.05,swish(.18,400,2400),.5);h=c['cools']-.44;[(add(h+q,snap(),.85),add(h+q,swish(.14,900,5200),.6,p)) for q,p in((0,-.2),(.16,.2))]
# fever sinks, the rack stays empty
under(c['cools'],c['ask'],.12,90,500);x=T(1.2);add(c['cools']+.15,bp(rng.standard_normal(len(x)),300,2000)*np.exp(-x*1.6)*np.minimum(1,x*8),.40,-.4);[add(c['cools']+.2+i*.13,bub(420-26*i),.30,-.4) for i in range(8)];[add(c['doesnt']+.1+i*.13,tock(),.36,.5) for i in range(10)]
# question
a=c['ask'];add(a,swish(.22,250,1600),.45);thump(a+.22,1.2);add(c['fever'],bp(rng.standard_normal(int(.6*sr)),900,4200)*np.hanning(int(.6*sr)),.34);ear(c['sore2']+.05,1.);under(a,c['count'],.09,120,900)
# machine
a=c['count'];add(a,swish(.34,400,2600),.5);add(a+.37,clink(),.8);add(a+.5,tock(),.7);thump(a+.60,.8);x=T(c['stops']-a-.6);add(a+.6,bp(rng.standard_normal(len(x)),180,900)*(.6+.4*np.sin(2*np.pi*8*x))*np.minimum(1,x*6),.30);[add(a+.75+i*.11,nz(.03,1600,4800,140),.40,U(-.3,.3)) for i in range(18)];thump(c['today']+.08,1.);add(c['today']+.08,snap(),.7);switch(c['low']+.36,1.2)
# doctor, ward
under(c['stops'],c['weekly'],.07,120,900);add(c['stops']+.1,swish(.6,250,1500),.45,.3);add(c['stop2']+.35,tock(),.5,.3);add(c['stop2']+.3,nz(.12,900,3600,30),.35,.3)
add(c['hosp']+.1,swish(.5,180,900),.35);[add(q,nz(.05,1100,2600,70),.28,.5) for q in np.arange(c['hosp']+.15,c['weekly'],.62)];[add(q,bub(520),.28,-.4) for q in np.arange(c['hosp']+.25,c['weekly'],.26)]
# a tube a week
under(c['weekly'],c['end'],.05,120,900)
for i in range(8):q=c['weekly']+.35+i*.20;add(q+.08,clink(),.55,-.4+.27*(i%4));add(q+.13,snap(),.45,-.4+.27*(i%4))
ear(c['end']+.10,1.);under(c['end'],c['just'],.10,120,900)
# somebody is back
a=c['just'];skitter(a,a+1.0,16,.26);add(a+.05,whoosh(.4,200,1800),.4,-.3);x=T(.4);add(a+.15,bp(rng.standard_normal(len(x)),500,2200)*(.4+.6*(np.sin(2*np.pi*31*x)>0))*np.sin(np.pi*x/.4),.45,.2);thump(a+.55,1.2);add(a+.55,tock(),.9,.2);squish(a+.9,.7,-.2);thump(a+.95,.8);skitter(a+1.15,F.END,14,.3)
add(F.END,swish(.28,300,1600),.35)
done('/home/claude/px/vid/emptyguards/mix.wav',((c['follow'],c['fac']),(c['wear'],c['noone'])))
