import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('ductclimbers','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;U=rng.uniform
for k in F.CUT:
    if k not in('last',):cut(c[k])
cut(F.SCP)
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def squelch(d=.12,f=260):t=T(d);return (np.sin(2*np.pi*(f*t+900*t*t))*.6+bp(rng.standard_normal(len(t)),300,1500)*.6)*np.sin(np.pi*t/d)**1.5
def pop(f=300):t=T(.06);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*55)*np.minimum(1,t*500)
def crackle(a,b,g,n=40):
    for t in np.sort(U(a,b,int((b-a)*n))):add(t,nz(.02,1800,7000,180),g*U(.4,1),U(-.6,.6))
def bubbles(a,b,g,n=14):
    for t in np.sort(U(a,b,int((b-a)*n))):add(t,pop(U(180,420)),g*U(.5,1),U(-.7,.7))
# hook: metal tube crushed, spun, dropped on the heap
crackle(.02,.36,.40,70);add(.03,squelch(.3,180),.55);add(.04,swish(.3,500,2600),.40)
add(.40,whoosh(.32,400,3200),.30);add(.72,thud(),.95);add(.72,nz(.25,700,3600,16),.45);add(.80,nz(.08,900,4000,40),.22)
for t in(.32,.80):add(t,swish(.13,1200,6000),.40,.4);add(t+.10,snap(),.45,.4)
add(c['one']+.05,breath(.5),.07)
add(c['what']+.05,swish(.3,300,1500),.25);crackle(c['what']+.38,c['what']+.55,.35,70);add(c['what']+.42,squelch(.2,200),.35)
# skin: rash creeps, scales crackle
add(c['out']+.1,swish(1.8,150,600),.28);crackle(c['red'],c['so']-.1,.30,34)
for k in('red','scaly'):add(c[k],snap(),.35)
# cream laid on
a,b=c['so'],c['go'];add(a+.05,swish(b-a-.1,250,1400),.40)
for t in np.arange(a+.08,b-.12,.16):add(t,squelch(.13,U(200,300)),.24,U(-.4,.4))
# dive
add(c['go']+.35,whoosh(1.2,140,1700,0),.45);add(c['go']+.35,rev(thud(),.8,.5),.25)
add(c['behind'],swish(1.4,140,700),.22);add(c['thin']-.1,whoosh(.6,200,1500),.16);add(c['deep'],whoosh(.95,120,1400,0),.32);bubbles(c['behind'],c['inone'],.06,6)
# tidy cells tick, then some do not
for i,t in enumerate(np.arange(c['inone']+.05,c['some'],.20)):add(t,key(),.30,-.4 if i%2 else .4)
for i in range(7):
    t=c['some']+(c['fill']-c['some'])*((i+.35)/7.4)**(1/1.1);add(t,pop(240+30*i),.40,.4 if i%2 else -.4);add(t+.02,squelch(.12,220),.30,.3 if i%2 else -.3)
bubbles(c['fill']-.1,c['creep'],.34,30);add(c['fill'],swish(.95,120,700),.50)
# the ride
a,b=c['creep'],c['slip'];add(a,whoosh(b-a,120,1800),.42);bubbles(a,b,.24,16)
for t in np.arange(a+.1,b,.24):add(t,squelch(.11,U(150,230)),.20,U(-.6,.6))
bubbles(c['slip'],c['skin'],.30,20);bubbles(c['skin']-.1,c['rash']-.4,.30,18);add(c['skin'],swish(.8,200,900),.28);crackle(c['skin']+.6,c['rash'],.22,30)
# the wrong answers get crossed
def crossed(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.42);add(t+d+.06,snap(),.75)
    add(t+.05,thud(),.35)
crossed(c['isnt']+.10);crossed(c['doesnt']+.10);crossed(c['nask']+.60)
add(c['top']+.5,whoosh(1.1,120,1500,0),.40);bubbles(c['top'],c['paget'],.14,10)
add(c['paget'],rev(thud(),.9,.6),.60);bubbles(c['paget'],c['often'],.18,10)
add(c['often'],whoosh(1.1,120,1400,0),.34)
for i in range(2):add(c['cancer']-.13+i*.35,rev(thud(),.6,.5),.55-.2*i)
# the clue
add(c['ecz']+.3,snap(),.5,-.5);add(c['ecz']+.34,snap(),.5,.5);crackle(c['ecz']+.2,c['ecz']+.9,.20,30);add(c['this']+.1,snap(),.65);add(c['this']+.05,rev(thud(),.4,.4),.4);bubbles(c['this'],c['side'],.18,14)
add(c['side']-.02,whoosh(.25,400,3000),.25,-.5);add(c['side']+.2,snap(),.55,-.4);add(c['side']+.22,snap(),.55,.4)
add(c['lump']+.1,breath(.45),.06);add(c['many'],breath(.5,0),.06)
# act: cream down, image, sample
add(c['down'],swish(.5,250,1500),.25);add(c['down']+.55,thud(),.70);add(c['down']+.55,nz(.12,900,3600,30),.3);add(c['down']+.7,swish(.3,400,2200),.25)
a=c['image'];add(a+.05,servo(.74),.12);add(a+.05,hiss(.74),.05);add(a+.78,snap(),.5)
a=F.PHIT;add(c['take'],swish(.45,400,2200),.22);add(a,snap(),.9);add(a,squelch(.10,320),.35);add(a+.16,swish(.3,500,2500),.22);add(F.SCP+.0,servo(.28),.08);add(F.SCP+.30,snap(),.6)
add(c['onen']+.05,breath(.5),.06);add(c['nask']+.02,swish(.25,300,1800),.25)
a=c['ask'];add(a,swish(.36,400,2200),.22);add(a+.38,snap(),.95);add(a+.38,thud(),.4);add(a+.42,swish(.5,350,2000),.28);bubbles(a,c['last'],.12,8)
a=c['last'];add(a-.02,thud(),.55);add(a,nz(.1,900,3600,30),.25);add(a+.12,swish(.7,350,2200),.28)
done('/home/claude/px/vid/ductclimbers/mix.wav',((c['go']+.4,c['rash']),(c['top'],c['lump']),(c['ask'],c['last'])))
