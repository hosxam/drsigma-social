import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('thincoat','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;U=rng.uniform
for k in('puz','coat','they','knee','pill','feels','but','here','every','look','stp','heart','turn','test','germ','one','she'):cut(c[k])
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def room(d,l=80,h=420):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t,d-t)*5)*(.8+.2*np.sin(2*np.pi*.4*t))
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def tock():return rev(nz(.08,500,2600,70)+.6*nz(.08,140,500,45),.25,.2)
def clink():return nz(.18,3200,7800,46)+.35*nz(.18,1500,2600,60)
def bub(f=300):t=T(.09);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*34)*np.minimum(1,t*300)
def fizz(d):t=T(d);return bp(rng.standard_normal(len(t))*(rng.random(len(t))<.05),2200,8000)*2.6*np.minimum(1,np.minimum(t,d-t)*6)
def paper():return swish(.16,1400,6500)
def step():return nz(.05,900,3600,130)+.5*nz(.05,160,500,70)
def birds(a,b,g=.05):
    for t0 in np.arange(a+.2,b,.7):
        for i in range(int(U(2,4))):t=T(.05);add(t0+i*.08+U(0,.05),bp(rng.standard_normal(len(t)),4200,6800)*np.sin(np.pi*t/.05),g,.6)
def under(a,b,g=.2,l=60,h=300):add(a,room(b-a,l,h),g)
def drops(a,b,n,g=.2):
    for i in range(n):x=a+(b-a)*(i+U())/n;add(x,drop(U(420,640)),g*U(.6,1.),U(-.5,.5));add(x+.02,fizz(.18),g*.7,U(-.5,.5))
def motor(a,b,g=.16):
    d=b-a;t=T(d);add(a,bp(rng.standard_normal(len(t)),150,700)*(.55+.45*np.sin(2*np.pi*7*t))*np.minimum(1,np.minimum(t,d-t)*14),g)
    for x in np.arange(a,b,.143):add(x,tock(),.20*g/.16,.2)
def march(a,b,g=.16):
    for i,x in enumerate(np.arange(a,b,.095)):add(x,step(),g*U(.6,1.1),U(-.5,.5))
# courtyard: tablet to the mouth, two tags fly out
add(0,room(c['puz'],300,1500),.06);birds(0,c['puz']);add(0,swish(.34,400,2600),.45,-.4);add(.30,nz(.05,900,3600,90),.5)
for d,p in((.28,-.4),(.40,.4)):add(d-.02,whoosh(.22,700,5200),.5,p);add(d+.18,tock(),.8,p);add(d+.20,paper(),.4,p)
a=c['how']-.18;add(a-.2,whoosh(.4),.3);add(a+.02,tock(),.6,-.4);add(a+.12,tock(),.6,.3)
for i in range(2):add(a+.35+i*1.0,thud(),.45)
# stomach
under(c['puz'],c['coat'],.34,60,420);x=c['acid']-.25
for i in range(26):add(c['puz']+.1+i*.22+U(0,.1),bub(U(170,360)),.15,U(-.5,.5))
add(x,whoosh(.36,300,1800,0),.35);add(x+.33,rev(nz(.3,300,2600,14),.4,.4),.9);add(x+.35,thud(),.6);add(x+.55,fizz(1.5),.50);add(x+.6,hiss(1.4),.05)
add(c['why'],whoosh(.9,200,2400),.22);add(c['coat']-.4,whoosh(.55,150,2600),.4)
# the coat
under(c['coat'],c['they'],.30,60,380);drops(c['coat'],c['they'],15,.34)
for i in range(16):add(c['coat']+.2+i*.33,bub(U(240,420)),.10,U(-.5,.5))
add(c['slime'],swish(.6,140,700),.4)
for i in range(7):add(c['ant']+.1+i*.16,clink(),.12,U(-.5,.5))
# the machine and its messengers
motor(c['they'],c['knee'],.22);march(c['they']+.1,c['knee'],.22);under(c['pg'],c['knee'],.22);drops(c['pg'],c['knee'],4,.2)
motor(c['knee'],c['pill'],.12);march(c['knee']+.3,c['pill'],.18);add(c['same'],bp(rng.standard_normal(int(1.7*sr)),90,420)*np.linspace(0,1,int(1.7*sr))**1.5*np.minimum(1,np.linspace(12,0,int(1.7*sr))),.5)
for i in range(3):add(c['same']+.3+i*.72,thud(),.55)
ts=c['shuts']+.10;motor(c['pill'],ts,.24);march(c['pill'],ts,.22);add(c['pill']+.05,whoosh(ts-c['pill']-.05,300,2600),.45);add(ts-.01,rev(thud(),.5,.45),1.2);add(ts,clink(),.7);add(ts+.03,nz(.45,300,2200,9),.35);add(ts+.25,tock(),.5);add(ts+.5,tock(),.25);march(ts+.1,ts+.8,.08)
add(c['feels']+.02,swish(.55,150,900),.4);add(c['feels']+.3,breath(.7),.2);add(c['feels']+.55,snap(),.8);add(c['feels']+.55,nz(.12,900,4200,24),.3)
# same machine twice
b=c['but'];motor(b,b+.65,.2);march(b,b+.65,.15);add(b+.10,whoosh(.55,300,2600),.4);add(b+.64,rev(thud(),.5,.45),1.1);add(b+.65,clink(),.6);add(b+.9,tock(),.3)
# the coat wears thin
under(c['here'],c['every'],.34,50,300);add(c['here']+.1,swish(.7,300,1500),.2);add(c['stop'],bp(rng.standard_normal(int(2.4*sr)),200,1300)*np.sin(np.linspace(0,np.pi,int(2.4*sr)))**1.2,.22);drops(c['here'],c['touch'],13,.34)
for i in range(6):add(c['stop']+.3+i*.33,tock(),.4*(1-.06*i))
q=c['touch'];add(q,rev(nz(.5,900,6000,8),.4,.4),.55);add(q,thud(),.8);add(q+.1,fizz(1.05),.6)
for i in range(4):add(q+.25+i*.26,nz(.25,1600,7000,14),.34,U(-.3,.3))
# stress card, handbag
add(c['every']+.12,tock(),.7);x=c['stress']+.10
for d in(0,.16):add(x+d-.03,whoosh(.16,900,6000),.42);add(x+d+.05,snap(),.85)
add(c['look'],room(c['heart']-c['look'],300,1500),.06);birds(c['look'],c['heart'],.04);add(c['look']+.15,nz(.3,300,1800,10),.35);add(c['look']+.5,clink(),.5)
for k,p in(('ibu',-.2),('nap',.2),('even',0)):add(c[k]-.12,paper(),.6,p);add(c[k]+.05,nz(.12,700,3200,30),.5,p);add(c[k]+.14,tock(),.7,p)
for d,p in((.02,-.2),(.06,.2)):add(c['stp']+d,tock(),.6,p)
for d in(.28,.40,.44,.56):add(c['stp']+d-.03,whoosh(.14,900,6000),.35);add(c['stp']+d+.05,snap(),.7)
# heart aspirin
for t0 in np.arange(c['heart']+.05,c['turn'],1/1.7):add(t0,rev(thud(),.3,.3),.8);add(t0+.17,thud(),.45)
add(c['heart']+.02,swish(.28,400,2400),.35);add(c['heart']+.27,tock(),.7);add(c['ask'],tock(),.7)
# acid down, wall heals
under(c['turn'],c['test'],.28,50,320);t_=T(.8);add(c['turn']+.1,bp(rng.standard_normal(len(t_)),500,3600)*np.linspace(1,0,len(t_))**1.4,.45)
for i in range(5):add(c['turn']+.18+i*.15,snap(),.5*(1-.1*i))
drops(c['turn'],c['so'],4,.3);add(c['so'],swish(1.0,140,900),.45)
for i in range(9):add(c['so']+i*.12,bub(260+30*i),.18,U(-.4,.4))
# breath test, germs, pill, tags
add(c['test']+.02,breath(1.25),.75);add(c['test']+.2,nz(.9,1800,6500,3),.16);under(c['germ'],c['one'],.32,50,300)
for i in range(16):add(c['germ']+.05+i*.11,swish(.09,300,1900),.30,U(-.6,.6))
for i in range(6):add(c['ruins']+i*.18,nz(.10,700,3200,30),.36,U(-.4,.4))
add(c['one'],room(D-c['one'],300,1500),.06);birds(c['one'],D);add(c['one']+.02,swish(.3,400,2400),.35);add(c['one']+.3,clink(),.4)
for d,p in((-.05,-.4),(.10,.4)):add(c['two']+d,whoosh(.2,700,5200),.45,p);add(c['two']+d+.17,tock(),.8,p)
add(c['she']+.25,swish(.35,200,1200),.35,.3);add(c['she']+.5,tock(),.45,.3);add(c['kn2'],thud(),.7);add(c['kn2'],tock(),.5,-.3);add(D-.50,whoosh(.42),.3);add(D-.30,swish(.3,400,2600),.35,-.4)
done('/home/claude/px/vid/thincoat/mix.wav',((c['puz'],c['coat']),))
