import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('rhesus','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;lp=lambda a,b,k:a+(b-a)*k
_wh=whoosh
def whoosh(d=.4,l=300,h=3500,up=1):
    if h>1300:return _wh(d,l,h,up)
    t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def squelch(f=260,d=.14):t=T(d);return (np.sin(2*np.pi*(f*t+900*t*t))*.6+bp(rng.standard_normal(len(t)),250,1500)*.7)*np.exp(-t*26)*np.minimum(1,t*300)
def pops(a,b,n,g=.10,f0=500,f1=1500):
    for i in range(n):add(a+(b-a)*i/n+rng.uniform(0,.03),drop(rng.uniform(f0,f1)),g*rng.uniform(.5,1),rng.uniform(-.8,.8))
def crackle(a,b,n,g=.16):
    for i in range(n):add(a+(b-a)*i/n+rng.uniform(0,.03),snap(),g*rng.uniform(.4,1),rng.uniform(-.7,.7))
def crunch(g=.6):t=T(.4);n=rng.standard_normal(len(t));return bp(n,180,2400)*np.exp(-t*11)*(1+.8*np.sign(np.sin(2*np.pi*31*t)))*.8
def burst():t=T(.8);n=rng.standard_normal(len(t));return bp(n,90,900)*np.exp(-t*6)*1.1+bp(n,2000,8000)*np.exp(-t*14)*.6+np.sin(2*np.pi*(95*t-45*t*t))*np.exp(-t*8)*.8
def scan(d):t=T(d);return bp(rng.standard_normal(len(t)),1800,5200)*(.35+.65*np.sin(2*np.pi*1.45*t)**2)*np.minimum(1,np.minimum(t*6,(d-t)*6))
def rew(t0,d=.5):
    for i in range(int(d*26)):add(t0+i/26,key(),.32,.3)
    add(t0,whoosh(d,400,6000,0),.32)
for k in('why','back','her','born','never','learn','bythen','but','second','army','cross_','how','hide','inj','clears','once','again2','after','same','this'):cut(c[k])
# hook
add(0,whoosh(.2,600,5000),.3)
for d,p in((.18,0),(.28,-.5),(.34,.5),(.24,.2),(.38,-.3)):add(d,snap(),.6,p);add(d,thud(),.2,p)
add(.42,burst(),.8);add(.42,crunch(),.4);pops(.5,1.1,18,.15);add(.92,burst(),.2,-.6);add(1.12,burst(),.22,.6);crackle(.75,1.05,7,.4);add(1.24,burst(),.55);add(1.24,crunch(),.25);pops(1.28,1.6,9,.12)
def heartb(a,b,g=.2,r=2.4):       # quick, soft baby heart
    for t in np.arange(a,b,1/r):add(t,thud(),g);add(t+.13,thud(),g*.55)
heartb(c['why']+.1,c['back']-.1,.22);pops(c['why']+.1,c['back']-.1,22,.06,900,1900)
rew(c['back'],.55)
for t in(c['back']+.75,c['bythen']+.15,c['bythen']+1.45,c['again2']+.5):add(t,breath(.75),.085);
# two bloods
add(c['her']+.05,squelch(160,.3),.22);add(c['his']-.1,whoosh(.45,250,4500),.45);add(c['his']+.3,squelch(180,.25),.3)
for i in range(7):add(c['pos']+i*.03,snap(),.22,-.6+.2*i)
# the tear and the leak
crackle(c['born']+.22,c['born']+.75,12,.45);add(c['born']+.25,crunch(),.5);add(c['born']+.3,rev(thud()),.4)
for i in range(6):add(c['few']-.2+i*.30,squelch(300+30*i,.16),.32,rng.uniform(-.4,.4));add(c['few']+.05+i*.30,whoosh(.3,200,1100),.18)
# scan
add(c['never']+.1,whoosh(1.0,150,900),.16);add(c['so'],squelch(140,.3),.3);add(c['so']+.35,scan(c['learn']-c['so']-.4),.14)
for i in range(4):add(c['stranger']+i*.03,key(),.5)
add(c['stranger']+.18,thud(),.35)
# the portrait
add(c['learn']+.10,whoosh(.32,300,3500),.4);add(c['learn']+.42,thud(),.8);add(c['learn']+.42,snap(),.8);add(c['learn']+.47,crunch(),.18);add(c['learn']+.62,key(),.4)
add(c['out']-.3,whoosh(.45,200,1800),.2);add(c['out']+.15,bp(rng.standard_normal(9600),250,1600)*np.sin(np.pi*np.arange(9600)/9600)**2,.25)
for t in(c['but']+.1,c['but']+.75):add(t,rev(thud()),.32)
heartb(c['second']+.1,c['army']-.1,.2)
# army
pops(c['army']+.1,c['cross_'],34,.10,500,1500)
for i in range(5):add(c['army']+i*.07,squelch(180+25*i,.2),.32,-.5+.25*i)
for i in range(6):add(c['army']+.1+i*.25,thud(),.22,(-1)**i*.3)
# crossing
for i in range(16):add(c['cross_']+.15+i*.095,squelch(240+17*(i*7%11),.13),.17,rng.uniform(-.7,.7))
crackle(c['find']+.1,c['burst']-.1,20,.32)
for i in range(7):add(c['burst']+.02+i*.085,burst(),.13 if i<4 else .34,rng.uniform(-.6,.6))
pops(c['burst']+.1,c['how'],14,.14)
for t in(c['how']+.1,c['how']+.55):add(t,thud(),.3)
# hide the face
rew(c['hide'],.36)
for i in range(7):add(c['face2']-.12+i*.055,snap(),.5,-.6+.2*i);add(c['face2']-.12+i*.055,squelch(330,.08),.22,-.6+.2*i)
# needle
add(c['inj']+.05,whoosh(.4,500,5000),.35);add(c['inj']+.30,squelch(420,.12),.45);add(c['inj']+.42,thud(),.3);d=c['clears']-c['anti'];add(c['anti']-.12,hiss(d+.1),.06);pops(c['anti'],c['clears'],20,.08,900,1900)
# cleared
crackle(c['clears']+.05,c['clears']+.45,20,.28)
for i in range(6):add(c['away']-.75+i*.16,bp(rng.standard_normal(14400),900,6000)*np.exp(-np.arange(14400)/sr*13),.26,rng.uniform(-.6,.6));add(c['away']-.72+i*.16,squelch(260,.12),.22)
add(c['before']+.1,scan(c['once']-c['before']-.2),.11)
# calendar
add(c['once']+.02,whoosh(.18,300,3000),.3);add(c['once']+.17,thud(),.45)
for i in range(4):add(c['w28']+.05-.34+i*.085,bp(rng.standard_normal(3400),1200,6500)*np.exp(-np.arange(3400)/sr*45),.26)
add(c['w28']+.05,thud(),.5)
for i in range(3):add(c['days']+i*.13,thud(),.5,-.4+.4*i);add(c['days']+i*.13,snap(),.35,-.4+.4*i)
# too late
for d in(0,.16):add(c['late']+d,whoosh(.16,900,6000),.45);add(c['late']+.06+d,snap(),.8)
add(c['after']+.15,snap(),.4)
for i in range(9):add(c['after']+.25+i*.27,thud(),.13,rng.uniform(-.7,.7));add(c['after']+.25+i*.27,key(),.25)
add(c['cant']+.05,thud(),.4)
for i in range(5):add(c['same']+.05+i*.22,squelch(300+20*i,.14),.25,rng.uniform(-.5,.5))
crackle(c['same']+.1,c['this']-.1,9,.2)
add(c['this']+.1,scan(D-.5-c['this']-.1),.09);add(c['nobody']+.1,breath(1.0),.12)
e=D-.42;add(e-.15,whoosh(.35,250,4000),.35);add(D-.3,whoosh(.29,500,5000),.3)
done('/home/claude/px/vid/rhesus/mix.wav',((c['her'],c['learn']),(c['army'],c['how']),(c['hide'],c['inj']),(c['clears'],c['once']),(c['same'],c['this'])))
