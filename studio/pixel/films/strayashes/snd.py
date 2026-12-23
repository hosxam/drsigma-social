import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('strayashes','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
def nzb(d,l,h):t=T(d);return bp(rng.standard_normal(len(t)),l,h)
_wh=whoosh
def whoosh(d=.4,l=300,h=3500,up=1):
    if h>1300:return _wh(d,l,h,up)
    t=T(d);return nzb(d,l,h)*np.sin(np.pi*t/d)**2
def latch():t=T(.06);return bp(rng.standard_normal(len(t)),1600,5200)*np.exp(-t*110)
def tear(d=.26):t=T(d);return nzb(d,1500,8500)*np.exp(-t*11)*(.45+.55*np.abs(np.sin(2*np.pi*43*t)))
def squelch(f=260,d=.14):t=T(d);return (np.sin(2*np.pi*(f*t+900*t*t))*.6+nzb(d,250,1500)*.7)*np.exp(-t*26)*np.minimum(1,t*300)
def stretch(d=.5):t=T(d);return nzb(d,90,520)*(.6+.4*np.sin(2*np.pi*19*t))*np.sin(np.pi*t/d)*1.6
def tickk():t=T(.03);return nzb(.03,2200,7000)*np.exp(-t*190)
def bubble(f=300):t=T(.09);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*34)*np.minimum(1,t*500)
def metal(f=2100):t=T(.18);return bp(rng.standard_normal(len(t)),f*.8,f*1.5)*np.exp(-t*34)
def cloth(d=.5):t=T(d);return nzb(d,900,5200)*np.sin(np.pi*t/d)**1.4*(.6+.4*np.abs(np.sin(2*np.pi*7*t)))
def lub(g=1.):
    t=T(.34);a=np.sin(2*np.pi*(64*t-30*t*t))*np.exp(-t*24);b=np.zeros_like(a);n=int(.15*sr);b[n:]=(np.sin(2*np.pi*78*t)*np.exp(-t*32))[:len(a)-n]*.65;return (a+b+.08*nzb(.34,80,300)*np.exp(-t*20))*g
def off():t=T(.22);return np.sin(2*np.pi*(190*t-330*t*t))*np.exp(-t*18)+.4*nzb(.22,300,1500)*np.exp(-t*50)
def crossx(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+.06+d,snap(),.8)
def fizz(d=.6):t=T(d);n=rng.random(len(t));return nzb(d,2600,9000)*np.exp(-t*5)*.35+bp((n>.9994).astype(float)*8,1500,7000)*np.exp(-t*2)
def crack(d=1.5,p=.9997):t=T(d);n=rng.random(len(t));return bp((n>p).astype(float)*10,900,6000)*np.sin(np.pi*t/d)**.5+nzb(d,200,900)*.10*np.sin(np.pi*t/d)
for k in('what','month','up','beh','root','listen','noway','things','why','lumps','clean','called','story','pk','horm','quiet','unless','empty','cal'):cut(c[k])
# room: pages tear, she slides down, the film lands
for i,r in enumerate((.03,.62)):add(r,rev(tear(),.3,.15),1.,.35*(-1)**i);add(r,snap(),.7);add(r+.08,whoosh(.45,400,3200),.35,.4*(-1)**i)
add(.12,cloth(1.),.55);add(1.10,rev(thud()),1.1);add(1.12,cloth(.3),.4);add(1.3,breath(.6,0),.18)
add(c['scan'],whoosh(.6,300,2600,0),.5);add(c['scan']+.1,cloth(.4),.25);add(c['ok'],rev(thud()),1.1);add(c['ok'],latch(),.8);add(c['what']+.25,breath(.9,0),.20)
# lining
add(c['month']+.25,stretch(1.6),.5);[add(c['month']+.3+.13*i,squelch(200+12*i,.12),.20,-.4+.07*i) for i in range(12)]
add(c['shed'],cloth(.7),.7);add(c['shed'],stretch(.6),.6);[add(c['shed']+.1+.13*i,squelch(150-6*i,.18),.34,-.3+.06*i) for i in range(10)];add(c['per']+.02,latch(),.5);add(c['per']+.02,thud(),.4)
# embers go up the tube and out
add(c['but'],crack(2.9,.9996),.6);add(c['back'],whoosh(.7,250,2200),.45);add(c['up'],whoosh(.8,300,2600),.45,.3);add(c['up']+.05,crack(.9),.7,.2);add(c['out'],whoosh(.6,300,3200),.45,.4);add(c['out'],crack(2.4,.9996),.55,.3)
for k,d in(('ov',(.05,.15,.25)),('bow',(.06,.16,.26))):[add(c[k]+z,fizz(.5),.75,.3-.3*i) or add(c[k]+z,thud(),.45,.3-.3*i) for i,z in enumerate(d)]
z=c['beh']+.42;add(z-.4,whoosh(.4,300,2600,0),.4);add(z,fizz(.7),1.);add(z,rev(thud()),.8)
add(c['root']+.05,stretch(.95),.75);[add(c['root']+.12+.09*i,squelch(130+9*i,.16),.42,-.5+.12*i) for i in range(8)]
for i in range(18):add(c['listen']+.06+i*.09,bubble(rng.uniform(380,620)),.16,.6*(-1)**i)
add(c['bleed']-.05,cloth(.6),.5);[add(c['bleed']+.12*i,squelch(150-7*i,.16),.30,-.2) for i in range(5)];[add(c['too']+.04+.16*i,drop(330+20*(i%4)),.36,.5*(-1)**i) for i in range(9)];add(c['too'],fizz(.8),.45)
# the closed pocket fills
for i in range(3):add(c['noway']+.12+i*.40,rev(thud()),.65,-.3+.3*i);add(c['noway']+.13+i*.40,off(),.3,-.3+.3*i)
add(c['noway'],stretch(1.9),.6);[add(c['sits']-.3+.15*i,bubble(210+8*i),.30,.3*(-1)**i) for i in range(9)]
add(c['burns'],whoosh(.5,300,4200),.6);add(c['burns']+.02,rev(thud()),.9);add(c['burns'],crack(1.6,.9988),1.0);add(c['burns']+.05,hiss(1.0),.14)
[add(c['scars']+.05+.06*i,tickk(),.55,-.6+.1*i) for i in range(12)];add(c['scars'],stretch(.75),.8)
# sliding, then stuck
for i in range(2):add(c['things']+.05+i*.87,cloth(.8),.7,.25*(-1)**i);add(c['things']+.05+i*.87,stretch(.7),.3)
[add(c['glued']+.04*i,squelch(180-6*i,.12),.42,-.4+.06*i) for i in range(12)];add(c['glued']+.35,rev(thud()),1.2);[add(c['glued']+.42+.15*i,stretch(.12),.6) for i in range(3)]
# scan
add(c['why'],nzb(1.8,1200,3200)*(.5+.5*np.sin(2*np.pi*11*T(1.8)))*np.minimum(1,T(1.8)*6)*np.minimum(1,(1.8-T(1.8))*8),.05);add(c['why']+.26,snap(),.5)
sw=lambda d:nzb(d,1800,5200)*np.sin(np.pi*T(d)/d)**.6
add(c['lumps']+.1,sw(1.35),.20);add(c['good']-.26,rev(thud()),.8);add(c['good']-.26,latch(),.9);add(c['good']+.02,latch(),.7)
add(c['flat'],whoosh(.4,250,2400,0),.5);add(c['ash'],nzb(1.1,2500,8000)*np.sin(np.pi*T(1.1)/1.1),.12);[add(c['ash']+.1+.06*i,tickk(),.16,rng.uniform(-.6,.6)) for i in range(14)];add(c['past']-.02,sw(1.0),.26)
crossx(c['dont']);add(c['clean']+.15,breath(.8,0),.16);add(c['called'],fizz(1.),.6);add(c['called']+.05,rev(thud()),.9);add(c['called']+.1,crack(1.3),.6)
for i in range(3):add(c['story']-.02+.07*i,cloth(.16),.6,.4*(-1)**i);add(c['story']+.12+.07*i,latch(),.35,.4*(-1)**i)
for i in range(3):add(c['story']+.40+.31*i,lub(),1.0,-.4+.4*i)
z=c['pk'];add(z-.08,whoosh(.3,300,2600),.45);add(z+.45,latch(),1.);add(z+.45,snap(),.8);add(z+1.12,rev(thud()),.55);add(z+1.12,latch(),.4)
z=c['horm'];add(z-.08,whoosh(.3,300,2600),.45);[add(z+.18+.035*i,latch(),.45,-.5+.09*i) for i in range(11)]
[add(c['quiet']+.1+.12*i,hiss(.22)*np.exp(-T(.22)*9),.22,.5*(-1)**i) for i in range(8)];add(c['quiet']+.1,nzb(1.1,400,2200)*np.exp(-T(1.1)*2.4),.22)
z=c['baby'];add(z-.05,whoosh(.45,300,2600,0),.5);add(z+.2,cloth(.16),.6,-.3);add(z+.22,thud(),.6,-.3);add(z+.32,cloth(.16),.6,.3);add(z+.34,thud(),.6,.3)
add(c['empty'],whoosh(.3,300,2400),.4);add(c['empty']+.12,thud(),.4);add(c['empty']+.2,sw(.8),.16)
for i in range(4):add(c['cal']+.10+.22*i,rev(tear(),.3,.15),.8,.35*(-1)**i);add(c['cal']+.10+.22*i,snap(),.5)
add(c['read']+.02,rev(thud()),.9);add(c['read']+.02,latch(),.5);add(D-.55,whoosh(.45,300,2600),.45)
done('/home/claude/px/vid/strayashes/mix.wav',((c['month'],c['why']),(c['called'],c['story']),(c['quiet'],c['unless'])))
