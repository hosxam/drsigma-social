import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('parkedcar','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;U=rng.uniform
for k in('first','there','sec','rem','think','ina','norm','inb','part','lose','score','night','ear','ask','bills','run','word','losing'):cut(c[k])
cut(F.LOOP)
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def room(d,l=80,h=420,g=1.):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t,d-t)*5)*(.8+.2*np.sin(2*np.pi*.4*t))*g
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def heel():return rev(np.pad(nz(.07,500,2400,60)+.5*nz(.07,120,400,40),(0,10)),.5,.30)
def click(t,g=.6,p=0):add(t,snap(),g,p);add(t+.06,key(),g*.8,p)
def horn():t=T(.13);return (np.sign(np.sin(2*np.pi*410*t))*.5+np.sin(2*np.pi*410*t))*np.minimum(1,np.minimum(t,.13-t)*200)
def page():return swish(.16,900,5200)
# car park: hollow air, two keys, nothing answers
for a,b in((0,c['sec']),(c['losing'],D)):add(a,room(b-a),.16)
add(0,swish(.26,400,2600),.5)
for t in F.PRESS_A:click(t,.75,-.35);add(t+.04,swish(.5,1200,5000),.07,-.3)
for t in F.PRESS_B:click(t,.7,.35);add(t+.04,swish(.5,1200,5000),.07,.3)
add(c['two']+.05,whoosh(.35,300,2400),.2)
for i in range(2):add(c['why']+.05+.16*i,drop(420),.22,-.4+.8*i)
a,b=c['first'],c['ten']
for i,t in enumerate(np.arange(a+.05,b,.25)):add(t,heel(),.42,-.3+.6*((t-a)%2)/2)
add(a+.95,swish(.3,300,1500),.25);add(a+1.55,breath(.4),.14)
for i,t in enumerate(np.arange(b,c['there'],.09)):add(t,heel(),.18,-.5+i*.09);add(t,key(),.55,.4)
add(b,whoosh(c['there']-b,300,5000),.2)
for i in range(3):
    t=c['there']+i/3.4
    if i<2:add(t,rev(horn(),.8,.35),.20)
    add(t,snap(),.5)
add(c['lvl'],thud(),.45);add(c['lvl']+.05,snap(),.4);add(c['lvl']+.4,breath(.5),.14)
# bus stop: open air, wood creak, leaves
add(c['sec'],room(c['think']-c['sec'],150,700),.16);t=T(c['think']-c['sec']);add(c['sec'],bp(rng.standard_normal(len(t)),300,1400)*(.5+.5*np.sin(2*np.pi*.35*t))*np.minimum(1,(len(t)/sr-t)*4),.07)
add(c['sec']+.30,swish(.3,300,1600),.4);add(c['sec']+.45,thud(),.5)
for i in range(5):add(c['sec']+.48+i*.04,nz(.04,300,900,60),.35)
for t in(c['bus']+.2,c['bus']+.6,c['bus']+.85):add(t,swish(.3,2200,7000),.07,.4)
add(c['rem']+.05,whoosh(.25,700,4000),.2);add(c['drove'],hiss(.85),.07);
for i in range(16):add(c['drove']+i*.05,nz(.03,1600,6000,140),.12,U(-.5,.5))
# library
add(c['think']+.1,swish(.6,200,900),.25);add(c['lib'],whoosh(.7,200,5000),.32)
for i in range(6):add(c['lib']+.1+i*.13,page(),.20,U(-.5,.5))
for i,t in enumerate(np.arange(c['ina']+.05,c['shelf'],.50)):add(t,heel(),.36,.4-.1*i);add(t+.2,swish(.24,250,900),.12,.4-.1*i)
add(c['shelf']+.35,swish(.3,400,2000),.4);add(c['shelf']+.52,thud(),.4);add(c['shelf']+.58,page(),.4);add(c['shelf']+.75,snap(),.4)
add(c['norm']+.14,snap(),.6,.3);add(c['norm']+.18,drop(560),.2,.3)
# the book that never lands
a,b=c['inb'],c['never']
for t in np.arange(a,b-.1,.07):add(t,nz(.05,260,1100,60),.24,.4)
add(b-.1,swish(.4,500,2800),.42);
for i in range(26):add(b+.2+i*.03+U(0,.02),nz(.03,1800,8000,120),.20*(1-i/30),U(-.6,.6))
add(b+.25,hiss(.7),.08);add(b+.5,whoosh(.5,150,1900,0),.28)
# brain, lights out
add(c['part']+.2,servo(.4),.05);add(c['part']+.2,shimmer(.5),.10);add(c['files'],swish(.8,120,500),.30)
for i in range(16):t=c['lose']+.10+i*.06;add(t,key(),.9*(1-i*.02),U(-.6,.6));add(t+.01,drop(300-i*8),.10,U(-.6,.6))
# paper
add(c['score']-.05,page(),.6);add(c['score']+.18,thud(),.35);
for i in range(6):add(c['low']+i*.05,key(),.45,.2)
add(c['no']-.46,snap(),.5)
for d in(0,.16):add(c['no']+d,whoosh(.16,900,6000),.42);add(c['no']+d+.06,snap(),.8)
# bad night, bad ear
t=T(c['ear']-c['night']);add(c['night'],bp(np.sign(np.sin(2*np.pi*31*t)),3200,5200)*(np.sin(2*np.pi*2.2*t)>.2),.05,.4);add(c['night']+.4,breath(.7),.16)
t=T(c['ask']-c['ear']);n=rng.standard_normal(len(t));k=np.clip(t/t[-1]*1.6,0,1);add(c['ear'],(bp(n,500,3000)*(1-k)+bp(n,120,420)*k)*(.5+.5*np.sin(2*np.pi*4.5*t))*np.minimum(1,(t[-1]-t)*8),.22)
# her day
add(c['bills'],room(c['run']-c['bills'],100,500),.10);add(c['bills']+.38,page(),.5)
for i in range(4):add(c['bills']+.45+i*.1,snap(),.5,-.4);add(c['cook']+.1+i*.075,snap(),.5)
add(c['cook']+.12,rev(nz(.2,900,3800,18),.5,.3),.35)
add(c['run'],thud(),.5)
for i in range(4):add(c['run']+.25+i*.11,snap(),.5,.4)
add(c['dem'],rev(thud(),.9,.6),.9);add(c['dem'],swish(.5,120,500),.4)
# jars
for t in np.arange(c['word']+.1,c['thy']-.2,.42):add(t,swish(.4,600,3000),.09,U(-.4,.4))
for i,k in enumerate(('thy','b12','dep','tab')):
    t=c[k];add(t+.02,rev(nz(.16,1900,5200,34),.4,.3),.5,(-.35,.35)[i%2]);add(t,whoosh(.25,400,3000),.16)
    if i in(1,3):[add(t+.12+j*.045,nz(.03,1400,5200,110),.28,U(-.3,.4)) for j in range(9)]
    if i==2:add(t+.1,hiss(.5),.07)
    if i==0:add(t+.12,swish(.3,150,600),.4)
# arm in arm
for i,t in enumerate(np.arange(c['losing']+.05,F.LOOP-.05,.32)):add(t,heel(),.36,-.2);add(t+.10,heel(),.26,.2)
add(c['can'],swish(.4,300,1600),.22)
done('/home/claude/px/vid/parkedcar/mix.wav',())
