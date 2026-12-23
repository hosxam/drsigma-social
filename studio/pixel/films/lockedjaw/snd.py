import sndlib as L;L.load('lockedjaw','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;U=rng.uniform;nz=lambda d:rng.standard_normal(int(d*sr))
for k in('why','nine','start','voice','spoon','behind','slide','door','tabs','travel','send','needle','abx','drool','brea','air','both','side','out'):cut(c[k])
def cloth(t,d=.4,g=.3,p=0.):add(t,bp(nz(d),300,3200)*np.hanning(int(d*sr))*(.75+.25*np.sin(T(d)*2*np.pi*17)),g,p)
def whump(t,g=.6):add(t,thud(),g);add(t,bp(nz(.25),60,300)*np.exp(-T(.25)*14),g)
def bub(t,g=.05,p=0.):add(t,drop(340+rng.random()*420),g,p)
def squish(t,g=.3,p=0.):n=int(.22*sr);add(t,bp(nz(.22),180,1100)*np.exp(-np.arange(n)/sr*16),g,p);add(t+.02,drop(230),g*.35,p)
def rush(a,b,g=.3,l=180,h=1500):d=b-a;x=bp(nz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*6,(d-k)*8))*(.7+.3*np.sin(2*np.pi*1.7*k)),g)
def beat(t,g=.25):add(t,thud(),g);add(t+.17,thud(),g*.55)
def creak(t,d=.5,g=.3):x=T(d);add(t,bp(nz(d),260,1500)*(.5+.5*np.sign(np.sin(2*np.pi*(26+30*x/d)*x)))*np.hanning(len(x)),g)
def clink(t,g=.5,p=0.):x=T(.16);add(t,bp(nz(.16),2600,7800)*np.exp(-x*46),g,p);add(t,snap(),g*.6,p)
def crunch(t,g=.6):[add(t+.022*i,snap(),g*(1-i/9)*U(.5,1.),U(-.4,.4)) for i in range(8)]
def room(a,b,g=.04):d=b-a;k=T(d);add(a,bp(nz(d),140,700)*np.minimum(1,np.minimum(k*6,(d-k)*6)),g)
# the roll comes up and stops
room(0,c['nine']+1,.05);add(.0,whoosh(.32,250,2600),.6);whump(F.BMP,1.);crunch(F.BMP,.8);cloth(F.BMP+.02,.3,.4);add(F.BMP+.03,rev(snap(),.4,.4),.3);creak(.36,.6,.35)
add(F.BMP2-.26,whoosh(.26,250,2200),.35);whump(F.BMP2,.7);crunch(F.BMP2,.6);creak(1.35,.45,.3);cloth(c['why']+.2,.5,.3);creak(c['why']+.6,.5,.22);add(c['nine']+.05,breath(.8),.22)
# started as a sore throat: breath, then a swallow
rush(c['start'],c['voice'],.12,150,800);add(c['start']+.3,breath(.9),.2);squish(c['start']+1.35,.35);add(c['start']+1.4,drop(210),.2)
for t in np.arange(c['voice']+.15,c['spoon']-.1,.17):add(t,bp(nz(.13),160,520)*np.hanning(int(.13*sr)),.30)
tb=c['spoon']+1.04;add(tb-.4,whoosh(.4,300,2600),.35);clink(tb,.75);clink(tb+.34,.4);clink(tb+.68,.25);cloth(tb+.1,.3,.2)
# torch
add(c['shine']+.24,key(),.8,.3);add(c['shine']+.24,snap(),.5,.3);add(c['shine']+.45,whoosh(.55,200,3400),.5);rush(c['one'],c['behind'],.16,150,850);add(c['one']+.25,whoosh(.5,250,1800),.3);squish(c['one']+.75,.3,.3);whump(c['moved']+.02,.6);squish(c['moved']+.05,.4,.3)
# pocket fills
rush(c['behind'],c['slide'],.15,120,650);[bub(c['pocket']+i*.10,.05+.003*i,U(-.4,.4)) for i in range(15)];add(c['pocket'],bp(nz(1.5),130,520)*np.linspace(.2,1,int(1.5*sr)),.28)
for i in range(3):whump(c['noway']+.08+i*.34,.55);squish(c['noway']+.1+i*.34,.3)
creak(c['push']-.02,.8,.45);whump(c['push']+.1,.5);squish(c['push']+.3,.4)
rush(c['slide'],c['door'],.13,150,850);creak(c['slide']+.25,1.2,.30);[squish(c['slide']+.3+i*.25,.25,.3) for i in range(5)];add(c['shove']-.05,whoosh(.5,250,2200),.45,-.2);squish(c['shove']+.3,.5,-.3);whump(c['shove']+.32,.45)
# the muscle
rush(c['door'],c['tabs'],.13,120,650);add(c['door']+.05,whoosh(.6,200,1800),.35)
for i in range(26):add(c['inf']+.05+i*.055,snap(),.06+.004*i,U(-.2,.6))
creak(c['tight'],.75,.75);whump(c['tight']+.72,1.);add(c['tight']+.72,snap(),.7);add(c['tight']+.74,rev(thud(),.6,.5),.4);[creak(c['hold']+.2+i*.4,.3,.25) for i in range(2)]
# tablets
room(c['tabs'],c['travel'],.05);add(c['tabs']+.05,whoosh(.2,500,3200,0),.3)
for j in range(9):q=c['tabs']+.35+j*.07+.62;add(q,key(),.6,U(-.6,.6));add(q,snap(),.35,U(-.5,.5));add(q+.09,key(),.2)
rush(c['travel'],c['send'],.30,200,1900);[beat(t,.3) for t in np.arange(c['travel']+.1,c['send']-.2,.75)];[bub(c['travel']+.3+i*.13,.05,U(-.5,.5)) for i in range(20)]
for i in range(8):add(c['noblood']+.05+i*.1,key(),.32,.3)
k=c['pool'];add(k+.02,whoosh(.16,500,3000,0),.3)
for d in(0,.16):add(k+.28+d,whoosh(.16,900,6000),.45);add(k+.34+d,snap(),.8)
# hospital
room(c['send'],c['needle'],.06);cloth(c['send']+.25,.4,.35,.2);add(c['send']+.6,thud(),.25)
n=c['needle'];add(n,whoosh(.36,300,3600),.4);add(n+.34,snap(),.6);squish(n+.36,.35);add(c['cut']+.08,whoosh(.25,900,5000),.35,.3);add(c['cut']+.3,bp(nz(.10),2500,7000)*np.exp(-T(.1)*30),.4,.3)
def drain(a,b,g):rush(a,b,g,200,1500);[bub(a+i*(b-a)/16,.07,U(-.4,.4)) for i in range(16)];add(a,bp(nz(b-a),700,2600)*np.linspace(1,.1,int((b-a)*sr))**1.3,g*.7)
drain(c['empt']+.02,c['empt']+.95,.5);whump(c['empt']+.9,.35);add(c['empt']+.95,breath(.7,0) if 0 else breath(.7),.25)
rush(c['abx'],c['drool'],.18,180,1300);[bub(c['abx']+.2+i*.075,.06,U(-.6,.6)) for i in range(18)];[add(c['abx']+.35+i*.08,snap(),.14,U(-.5,.5)) for i in range(11)]
# red flags
add(c['drool']+.2,drop(620),.3,.2);whump(c['drool'],.5)
for i in range(3):add(c['brea']+.02+i*.44,breath(.4),.55);whump(c['brea']+.05+i*.44,.35)
add(c['air']+.02,whoosh(.7,250,4200),.5);add(c['air']+.1,breath(.7),.4)
# tell them apart
squish(c['both']+.1,.2);add(c['wide']+.02,whoosh(.4,200,1700),.35);squish(c['wide']+.35,.25);add(c['plain']+.1,breath(.9),.25);creak(c['side']+.1,.4,.25);creak(c['lock'],.6,.55);whump(c['lock']+.25,.8);add(c['lock']+.25,snap(),.5)
drain(c['out']+.08,c['out']+.92,.5);whump(c['out']+.9,.3);room(c['out']+1.,D,.05);add(c['out']+1.1,breath(.5),.2);add(D-.42,whoosh(.42,250,2400),.5)
done('/home/claude/px/vid/lockedjaw/mix.wav',((c['start'],c['voice']),(c['one'],c['tabs']),(c['travel'],c['send']),(c['needle'],c['drool'])))
