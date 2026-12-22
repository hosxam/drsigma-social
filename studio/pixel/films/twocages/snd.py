import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('twocages','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import math
c=C;U=rng.uniform
for k in('why','both','tb','deep','build','first','well','second','guards','hole','cough','sweat','loose','ask1','so','ask','xr','test','wellone','clear','treat','before','two','find'):cut(c[k])
cut(c['test']+.5)
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def cough_(g=1.):
    a=nz(.07,300,2600,34);b=nz(.20,220,1700,15);n=np.zeros(int(.34*sr));n[:len(a)]+=a*1.1;i=int(.055*sr);n[i:i+len(b)]+=b;t=T(.12);n[:len(t)]+=.45*np.sin(2*np.pi*(150*t-240*t*t))*np.exp(-t*26);return n*g
def coughs(ts,g=.8,p=.35):
    for t in ts:add(t-.10,breath(.12),.12,p);add(t,cough_(U(.85,1.1)),g,p)
def slap():return np.concatenate([nz(.10,500,5200,46)*1.2+0,np.zeros(200)])
def wet(d=.3):t=T(d);return bp(rng.standard_normal(len(t)),140,700)*np.sin(np.pi*t/d)**2*(1+.5*np.sin(2*np.pi*17*t))
def pop(f=420):return drop(f)
def goo(a,b,g=.07,n=7):
    for t in np.arange(a,b,1/n):add(t+U(0,.08),pop(U(260,620)),g*U(.4,1),U(-.6,.6))
def stamp(t,p):add(t,thud(),.95,p);add(t,nz(.09,300,1600,40),.5,p);add(t,snap(),.5,p)
def clink(t,g=.2,p=0.):n=T(.05);add(t,bp(rng.standard_normal(len(n)),2400,7500)*np.exp(-n*120),g,p)
# hook
for d,p in((0.,-.4),(.17,.4)):add(max(0,d-.02),whoosh(.18,500,4000),.30,p);add(d+.13,slap(),1.0,p);add(d+.14,thud(),.8,p);stamp(d+.40+.14,p)
coughs((1.05,1.62,2.18),.85,.45)
for i in range(4):coughs((c['why']+.05+i*.5,),.75,.5)
# breathing in
add(c['both']+.05,breath(1.1),.42,-.4);add(c['both']+.12,breath(1.1),.42,.4)
for i in range(13):add(c['both']+.35+i*.11,pop(U(500,900)),.05,(-.5 if i%2 else .5))
add(c['tb'],whoosh(.9,180,1900),.55);goo(c['tb'],c['deep'],.05)
# swallowed
goo(c['deep'],c['build'],.07);add(c['deep']+.5,swish(.6,140,600),.35);add(c['swal']-.02,wet(.42),.9);add(c['swal']+.34,thud(),.6);add(c['swal']+.36,nz(.2,160,800,16),.4)
for k in range(3):
    t=c['but']+.09+k*.48
    if t<c['build']-.05:add(t,nz(.22,900,6500,18),.26);add(t,snap(),.35)
# cage built out of cells: soft clicks as they lock
for i in range(30):
    t=c['build']+.35+(c['alive']-.45-c['build']-.35)*(i/30)**.8;add(t,nz(.05,260,1300,60),.30*U(.6,1),U(-.8,.8));add(t+.01,key(),.18,U(-.8,.8))
z=c['alive']-.35;add(z,rev(thud(),.6,.5),1.0);add(z,snap(),.8);add(z+.02,nz(.18,900,4200,26),.3)
goo(c['alive'],c['first'],.07,6)
for i in range(6):add(c['out']+.12+i*.15,nz(.08,160,700,34),.5,U(-.5,.5))
# the first brother: quiet breath
add(c['first'],whoosh(.5,200,2000),.25);goo(c['first'],c['well'],.04);add(c['well']+.05,breath(.9),.18);add(c['noc']+.1,breath(.6),.14);add(c['passc']+.02,breath(1.0),.34)
# steroids
add(c['second']+.12,swish(.45,300,1500),.22,.2);add(c['second']+.60,nz(.12,250,900,30),.35)
for i in range(16):add(c['ster']+.05*i+.05,whoosh(.3,900,5000,0),.07,U(-.7,.7));clink(c['ster']+.05*i+.42,.26,U(-.7,.7))
# guards fade, cage falls open
for i in range(7):add(c['guards']+.2+i*.13,swish(.22,200,900),.24-.02*i,.4)
for t in np.arange(c['fell']-.25,c['opened'],.05):add(t,nz(.05,300,1500,60),.35,.4)
o=c['opened'];add(o,rev(thud(),.9,.7),1.1,.3);add(o,nz(.45,200,2200,9),.6,.3)
for i in range(14):add(o+.05+i*.045,pop(U(240,560)),.12,U(.1,.8));clink(o+.02+i*.04,.18,.4)
add(c['hole']+.15,whoosh(.7,160,1600),.40);add(c['hole']+.75,rev(nz(.2,150,700,14),.7,.7),.5);goo(c['hole']+.7,c['cough'],.08,10)
coughs((c['cough']+.03,c['cough']+.39,c['cough']+.75),1.0,.1)
# night
for t in np.arange(c['sweat']+.05,c['loose']-.05,.19):add(t,pop(U(700,1100)),.07,U(-.5,.5))
add(c['sweat']+.05,breath(.45),.26);add(c['sweat']+.5,breath(.4),.22)
add(c['loose']+.15,swish(.5,500,3200),.42);add(c['loose']+.55,swish(.3,400,2400),.26)
# the question
add(c['ask1'],swish(.22,700,4200),.5);add(c['ask1']+.18,slap(),.5);add(c['met'],nz(.10,700,2600,40),.35)
add(c['met']+.02,pop(300),.45);goo(c['met'],c['so'],.05);stamp(c['yes2'],-.35);add(c['yes2']+.01,rev(thud(),.6,.4),.9,.35)
# card crossed
add(c['so']+.02,snap(),.6);coughs((c['so']+.26,c['so']+.88),.55,.4)
for d in(0,.16):add(c['isnt']+d,whoosh(.16,900,6000),.42);add(c['isnt']+d+.06,snap(),.8)
# three steps
for i in range(3):add(c['ask']+.14+.16*i,swish(.12,600,3500),.35,.4);add(c['ask']+.24+.16*i,snap(),.45,.4)
add(c['xr']+.02,servo(.34),.10);add(c['xr']+.36,thud(),.45);add(c['wrong']+.05,whoosh(.35,300,2600),.3);add(c['wrong']+.36,rev(snap(),.5,.4),.7)
add(c['test']+.04,servo(.16),.09);add(c['test']+.2,thud(),.6);add(c['test']+.2,nz(.08,900,3600,50),.4)
for i in range(12):add(c['test']+.52+i*.022,pop(U(420,800)),.07,U(-.6,.6))
# the well one
add(c['clear']+.02,servo(.34),.10);add(c['clear']+.36,thud(),.4);add(c['clear']+.72,snap(),.8);add(c['clear']+.80,swish(.12,900,5000),.35)
add(c['treat']+.05,swish(.3,300,1500),.22);add(c['treat']+.36,nz(.12,250,900,30),.35)
for i in range(11):add(c['before']+.12+i*.095,nz(.06,200,900,46),.32,U(-.5,.5))
add(c['two']-.2,thud(),.5)
# two cages, home again
add(c['two']+.05,rev(thud(),.5,.5),.7,-.4);goo(c['two'],c['find'],.12,12);coughs((c['two']+.12,),.45,.5)
coughs((c['find']+.24,c['find']+.86),.75,.45)
import film as F
add(F.LOOP-.02,whoosh(.42,600,5200),.45);add(F.LOOP,swish(.3,900,6000),.4)
done('/home/claude/px/vid/twocages/mix.wav',((c['tb'],c['first']),(c['guards'],c['cough']),(c['before'],c['find'])))
