import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('quietnut','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;END=D-.40
def cough(t,g,hi=1.25):
    q=T(.24);n=rng.standard_normal(len(q));add(t,rev((bp(n,450*hi,1700*hi)*np.exp(-q*16)+.55*bp(n,1900,4900)*np.exp(-q*24)+.45*np.sin(2*np.pi*(330*q-330*q*q))*np.exp(-q*20))*np.minimum(1,q*400),.3,.2),g)
def squelch(f=260,d=.14):t=T(d);return (np.sin(2*np.pi*(f*t+900*t*t))*.6+bp(rng.standard_normal(len(t)),250,1500)*.7)*np.exp(-t*26)*np.minimum(1,t*300)
def pops(a,b,n,g=.10,f0=500,f1=1500):
    for i in range(n):add(a+(b-a)*i/n+rng.uniform(0,.03),drop(rng.uniform(f0,f1)),g*rng.uniform(.5,1),rng.uniform(-.8,.8))
def tock(f=900,k=55):t=T(.09);return (np.sin(2*np.pi*f*t)*.7+bp(rng.standard_normal(len(t)),800,4200)*.5)*np.exp(-t*k)
def air(a,d,l=300,h=1800,g=.2,p=0):t=T(d);add(a,bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**1.3,g,p)
def creak(d=.4,f=70):t=T(d);return bp(np.sign(np.sin(2*np.pi*(f+40*t/d)*t)),250,1500)*np.sin(np.pi*t/d)**.8
def engine(d):t=T(d);return bp(np.sign(np.sin(2*np.pi*62*t))+rng.standard_normal(len(t))*.8,60,520)*np.minimum(1,np.minimum(t*2.5,(d-t)*3))
for k in('play','two','down','nut','fights','inn','so','listen','xr','kids','bel','ifh','end'):cut(c[k])
cut(c['team']+.75);cut(END)
# room
add(.10,creak(.14,120),.30,.4);add(.30,rev(tock(1500,30)),.55,.5);add(.42,thud(),.45,.4)
for i in range(30):add(.52+.05*i*rng.uniform(.5,1.05),tock(rng.uniform(500,1200)),rng.uniform(.12,.34),rng.uniform(-.2,.8))
for a,g in((.42,.62),(.95,.66),(1.55,.62),(2.0,.60),(2.5,.45)):cough(a,g)
air(c['stop']+.15,.6,500,2400,.10)
for t in(c['play']+.66,c['play']+1.0):add(t,tock(620),.42,.4)
add(c['but']+.05,whoosh(.6,200,1800),.25);air(c['two']+.1,.6,500,2400,.08)
# down the pipe
add(c['down']+.02,whoosh(1.4,180,2600),.42)
for i in range(6):add(c['down']+.35+i*.2,tock(400+30*i,70),.26,(-1)**i*.4)
air(c['nut'],c['fits']-c['nut'],250,1200,.12);add(c['branch']-.35,squelch(200,.2),.40);add(c['branch']+.25,squelch(170,.2),.36,-.2);add(c['there'],whoosh(.75,200,1500),.24)
add(c['fits']+.06,thud(),.85);add(c['fits']+.06,squelch(130,.3),.55);add(c['fits']+.08,rev(tock(300,40)),.35)
for a in(.15,.60,1.05,1.75,2.15,2.55):cough(c['fights']+a,.50,1.);add(c['fights']+a,thud(),.40);add(c['fights']+a+.02,whoosh(.28,300,3000),.22)
for i in range(6):g=.30*(1-max(0,i-3)*.32);add(c['fights']+.2+i/1.3,bp(np.sign(np.sin(2*np.pi*300*T(.16))),250,1200)*np.sin(np.pi*T(.16)/.16),max(.03,g*.6),.5)
add(c['quiet']+.5,snap(),.30,.5);add(c['hasnt']+.05,rev(thud()),.45)
# one breath, slowly
air(c['inn']+.4,1.4,400,2400,.32);add(c['inn']+.55,creak(.8,50),.24);pops(c['little'],c['out'],12,.10,600,1500)
air(c['out']+.1,1.1,250,1500,.30,.3);add(c['closes']-.05,creak(.42,60)[::-1],.34);add(c['closes']+.32,thud(),.55);add(c['closes']+.32,squelch(150,.2),.35);pops(c['closes']+.4,c['so'],6,.07,350,700)
for i,a in enumerate(np.arange(c['so']+.1,c['listen']-.4,.75)):air(a,.62,400+200*(i%2),2200,.16,.5)
add(c['str']+.1,creak(.9,46),.26,-.5)
# listening
add(c['listen']+.24,tock(260,45),.45,-.3)
for a in np.arange(c['whis'],c['less']-.3,.62):t=T(.5);add(a,(np.sin(2*np.pi*(690*t+16*np.sin(2*np.pi*5*t)/5))*.4+bp(rng.standard_normal(len(t)),600,1500)*.5)*np.sin(np.pi*t/.5)**1.4,.17,-.4)
add(c['less']+.18,tock(260,45),.40,.4);air(c['less']+.2,.55,400,2400,.32,.6);add(c['less']+1.0,tock(260,45),.4,-.4);air(c['less']+.95,.35,400,1400,.07,-.6)
# film, children
add(c['xr']+.02,whoosh(.26,500,5000),.36);add(c['xr']+.27,tock(700),.5);add(c['relax']+.08,thud(),.5);add(c['relax']+.08,snap(),.4)
for q in(0,.16):add(c['kids']-.42+q,whoosh(.14,900,6000),.6);add(c['kids']-.34+q,snap(),.6)
for i in range(10):add(c['kids']+.05+.05*i,tock(700+40*i,80),.24,(i%5-2)*.3)
for i in range(4):add(c['four']+.12+.13*i,tock(1100),.46,(i%4-1.5)*.4);add(c['four']+.12+.13*i,thud(),.25)
# mother, scope
add(c['bel']+.3,whoosh(.3,300,2500),.25,-.3)
for a in(.7,1.3,1.9):cough(c['bel']+a,.10)
a=c['team']+.75;add(a+.05,whoosh(1.2,300,2000),.24)
for i in range(5):add(a+.1+i*.22,tock(1700,60),.13,(-1)**i*.3)
add(c['scope']+.08,tock(1900,40),.40);add(c['scope']+.30,snap(),.50);add(c['scope']+.45,squelch(180,.25),.55);add(c['scope']+.5,whoosh(.55,250,3000),.42);air(c['scope']+.95,.45,300,2200,.26)
# ambulance: engine, tyres, door
add(c['ifh'],engine(1.9),.30);air(c['ifh']+.9,.8,900,4200,.12);add(c['ifh']+1.65,creak(.2,160),.14);add(c['call']+.12,thud(),.5);add(c['call']+.14,tock(420),.40)
for i in range(4):add(c['call']+.35+i*.14,key(),.45)
# back in the room
add(c['end']+.5,tock(620),.3,.4);add(c['end']+.45,rev(thud()),.35)
for i in range(3):add(c['end']+1.35+i*.17,rev(tock(1400,40)),.16+.05*i,.5)
done('/home/claude/px/vid/quietnut/mix.wav',[(c['down'],c['nut']),(c['nut'],c['so']),(c['team']+.75,c['ifh'])])
