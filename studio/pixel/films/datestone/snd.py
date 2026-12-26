import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('datestone','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;U=rng.uniform
for k in('since','why','nobody','years','longest','so','stop','work','opened','art','rep','cost','say','fine','dmg','dont','press','feel','year','home','sore','seen','tip'):cut(c[k])
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def room(d,l=80,h=420):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t,d-t)*5)*(.8+.2*np.sin(2*np.pi*.4*t))
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def tock():return rev(nz(.08,500,2600,70)+.6*nz(.08,140,500,45),.25,.2)
def clink():return nz(.16,2400,6800,52)+.45*nz(.16,900,2400,60)          # the hard little stone
def bub(f=300):t=T(.09);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*34)*np.minimum(1,t*300)
def page():return swish(.16,900,5200)
def crunch():
    t=T(.20);n=rng.standard_normal(len(t));cr=(rng.random(len(t))<.006)*rng.uniform(.5,1.8,len(t));cr=np.convolve(cr,np.exp(-np.arange(400)/50.),'full')[:len(t)];return bp(n*cr,900,6000)*1.6*np.exp(-t*12)
def step(t,g=1.,p=0.):add(t,rev(nz(.12,90,600,34)+.5*nz(.12,900,3600,70),.3,.22),1.05*g,p);add(t+.03,nz(.06,1500,4200,60),.18*g,p)
def under(a,b,g=.2):add(a,room(b-a,60,300),g)
def fizz(d):t=T(d);n=rng.standard_normal(len(t));cr=(rng.random(len(t))<.0016)*rng.uniform(.4,1.6,len(t));cr=np.convolve(cr,np.exp(-np.arange(500)/70.),'full')[:len(t)];return (bp(n,3000,9000)*.35+bp(n,2000,7000)*cr*1.6)*np.minimum(1,np.minimum(t*8,(d-t)*5))
def street(a,b,g=.12):add(a,room(b-a,120,900),g)
# hook
street(0,c['why']);add(.02,swish(.24,250,1800),.35);add(.26,rev(thud(),.4,.35),1.15);add(.26,crunch(),1.3);add(.27,step and nz(.12,90,600,30),.9);add(.66,tock(),.25)
# his walk: one contact every half cycle
def walk(a,b,p0,r,off=.5):
    for j in range(20):
        t=a+((j*.5+.25)-p0)/r
        if a-.02<=t<b-.05:step(t,.8,(-.25,.25)[j%2])
walk(c['since'],c['why'],.1,.90)
under(c['why'],c['nobody'],.2)
for i in range(3):add(c['why']+.1+i*.42,tock(),.35);add(c['why']+.1+i*.42,crunch(),.35)
street(c['nobody'],c['years'],.09);add(c['nobody']+.35,breath(.7),.13)
# sugar and nerve
under(c['years'],c['longest'],.24)
for i in range(40):add(c['years']+.05+U(0,2.0),nz(.03,3200,8200,130),.24*U(.5,1.),U(-.7,.7))
add(c['years']+.3,fizz(1.7),.38);add(c['years']+.9,whoosh(1.1,120,1800,0),.3)
under(c['longest'],c['so'],.24);add(c['longest']+.35,whoosh(1.5,90,1600,0),.38)
for i in range(16):add(c['longest']+.5+i*.115,nz(.05,500,2600,70),.5*(1-i/30),(-.4,.4)[i%2])
add(c['reach']+.1,whoosh(.7,80,1500,0),.3)
# step after step on the stone
street(c['so'],c['stop'],.10)
for j in range(8):
    t=c['so']-.10+j*.70
    if c['so']+.05<t<c['stop']:step(t,1.,0);add(t,crunch(),.95);add(t-.20,swish(.18,250,1400),.24)
# you'd stop
under(c['stop'],c['work'],.2);add(c['stop']+.05,whoosh(.45,300,4200),.55);add(c['stop']+.06,fizz(.5),.35);add(c['stop']+.48,rev(tock(),.4,.4),.6)
street(c['work'],c['opened'],.11);walk(c['work'],c['eve'],.3,.90);walk(c['eve'],c['opened'],.5,.78);add(c['eve'],whoosh(.6,80,1500,0),.3)
# the skin opens, the message dies
under(c['opened'],c['say'],.24);add(c['opened']+.12,rev(swish(.45,200,1500),.3,.3),.5);add(c['opened']+.15,nz(.25,300,1800,14),.35)
for d in(.05,1.0):
    t=c['still']+d
    if t<c['art']-.1:add(t,fizz(.42),.45);add(t+.40,nz(.10,180,800,40),.5)
for i in range(15):add(c['art']+.08+i*.09,bub(U(140,260)),.20*U(.6,1),U(-.4,.4))
add(c['art']+.3,whoosh(1.0,100,1500,0),.28);add(c['rep']+.15,nz(.2,200,1200,18),.3)
add(c['hole']+.1,whoosh(1.0,70,1500,0),.45);add(c['hole']+.2,fizz(.8),.2)
for i in range(26):add(c['germs']+U(0,.8),nz(.035,1200,4600,100),.34*U(.5,1),U(-.6,.6))
add(c['germs']+.45,whoosh(.45,80,1500),.4)
add(c['cost']+.02,swish(.26,900,2600),.25);add(c['cost']+.28,clink(),1.0);add(c['cost']+.28,tock(),.7);add(c['cost']+.62,clink(),.4);add(c['cost']+.95,clink(),.18)
add(c['foot']+.15,shimmer(.7),.22);add(c['foot']+.2,whoosh(.8,80,1500,0),.42)
# clinic and his answer
add(c['say'],room(c['dmg']-c['say'],150,900),.09);add(c['say']+.25,swish(.2,400,1500),.22);add(c['proof'],tock(),.7)
for d in(0,.16):add(c['proof']+.40+d,whoosh(.14,900,6000),.42);add(c['proof']+.47+d,snap(),.85)
under(c['dmg'],c['dont'],.24);add(c['dmg']+.05,whoosh(.8,70,1500,0),.45)
# the test
add(c['dont'],room(c['home']-c['dont'],150,900),.08)
add(c['dont']+.1,swish(.2,400,1600),.2);add(c['test'],tock(),.55,-.3);add(c['test']+.08,tock(),.55,.3)
add(c['press']+.05,swish(.4,400,1800),.28);add(c['press']+.44,nz(.06,900,3200,80),.7);add(c['press']+.5,swish(.14,1800,5200),.3);add(c['press']+1.62,nz(.06,900,3200,80),.6);add(c['press']+1.66,swish(.14,1800,5200),.25)
add(c['feel']+.15,breath(.6),.14)
for d in(.12,.54):add(c['year']+d,page(),.6);add(c['year']+d+.2,nz(.05,300,1500,50),.4)
for i in(0,1):add(c['both']+i*.17,swish(.12,1200,5200),.35,(-.3,.3)[i]);add(c['both']+.07+i*.17,snap(),.7,(-.3,.3)[i])
# at home
add(c['home'],room(c['sore']-c['home'],120,700),.09)
for i in range(7):t=c['home']+.55+i*.13;add(t,swish(.09,1200,5200),.25,-.5+i*.16);add(t+.04,snap(),.55,-.5+i*.16)
add(c['home']+.1,swish(.9,300,1500),.14)
add(c['sore'],room(c['tip']-c['sore'],120,800),.09);add(c['sore']+.1,rev(nz(.12,200,900,30),.4,.4),.5);add(c['walk']+.02,swish(.16,900,2600),.3);add(c['walk']+.12,tock(),.6)
for d in(0,.16):add(c['walk']+.16+d,whoosh(.14,900,6000),.42);add(c['walk']+.23+d,snap(),.85)
add(c['seen']+.1,swish(.3,300,1500),.25);add(c['seen']+.4,step and nz(.1,120,700,34),.35);add(c['now'],rev(tock(),.4,.4),.9)
# tipping it out
street(c['tip'],D,.12);f=c['falls'];add(c['tip']+.15,swish(.6,250,1300),.35);add(c['tip']+.12,nz(.1,150,900,34),.5)
for i in range(4):add(f-.42+i*.09,clink(),.28);add(f-.42+i*.09,nz(.05,200,900,60),.35)
import math;t1=math.sqrt(2*(F.G0-3-308)/1250.)
add(f,swish(t1,900,2600),.25)
for i,g in enumerate((1.2,.7,.4,.22)):add(f+t1+i*.30*(1 if i<2 else .95),rev(clink(),.35,.3),g,-.15);add(f+t1+i*.30*(1 if i<2 else .95),tock(),.5*g,-.15)
add(c['hurt']+.3,breath(.7),.10);add(F.LOOP,clink(),.5);add(F.LOOP+.03,swish(.45,250,1500),.35)
done('/home/claude/px/vid/datestone/mix.wav',((c['longest'],c['so']),(c['opened'],c['say'])))
