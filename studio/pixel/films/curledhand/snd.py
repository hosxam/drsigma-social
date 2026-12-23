import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('curledhand','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;U=rng.uniform
for k in('lips','hand','what','look','keep','some','drain','but','nerve','first','tips','cramp','anx','tap','heart','trace','meas','tabs','gluc','vein','mon','now'):cut(c[k])
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def room(d,l=80,h=420):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t,d-t)*5)*(.8+.2*np.sin(2*np.pi*.4*t))
def swish(d=.2,l=300,h=1300):l,h=sorted((l,h));t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def tock():return rev(nz(.08,500,2600,70)+.6*nz(.08,140,500,45),.25,.2)
def clink():return nz(.18,3200,7800,46)+.35*nz(.18,1500,2600,60)
def bub(f=300):t=T(.09);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*34)*np.minimum(1,t*300)
def creak(d=.4):                      # tight tendons and knuckles: dry little clicks, closer and closer
    t=T(d);o=np.zeros(len(t));x=0
    while x<d-.03:
        i=int(x*L.SR) if hasattr(L,'SR') else int(x*len(t)/d);g=nz(.025,700,3600,170);n=min(len(g),len(o)-i);o[i:i+n]+=g[:n]*U(.5,1);x+=.045*(1-.6*x/d)
    return o
def zap(d=.12):t=T(d);return bp(rng.standard_normal(len(t)),1800,8000)*(np.sin(2*np.pi*60*t)>.2)*np.exp(-t*16)
def under(a,b,g=.16):add(a,room(b-a,60,300),g)
def beads(a,b,n,g=.10):
    for i in range(n):add(a+(b-a)*(i+U())/n,nz(.03,1400,5200,120),g*U(.6,1.2),U(-.6,.6))
def shut(a,d,g=1.):add(a,creak(d),.75*g,.2);add(a,swish(d,200,900),.35*g);add(a+d-.02,rev(thud(),.35,.3),.75*g);add(a+d-.02,snap(),.5*g)
under(0,c['look'],.07)
shut(.06,.40);add(c['two']+.05,snap(),.5,.4);add(c['two']+.36,nz(.16,900,5200,16),.5,.4);add(c['two']+.42,snap(),.5,.4)
for i in range(16):add(c['lips']+.3+i*.05,nz(.02,3000,9000,220),.24*U(.5,1),U(-.5,.5))
shut(c['hand']+.12,c['what']-.47-c['hand'],.95);add(c['what']+.1,breath(.6),.12)
# behind the thyroid
under(c['look'],c['keep'],.22);add(c['look']+.1,whoosh(1.3,120,1800),.40);add(c['was']-.75,swish(.4,900,3600),.2)
for i in range(4):add(c['four']+.1*i,tock(),.55,(-.5,.5)[i%2])
add(c['rice'],swish(.25,900,3600),.3,.4);add(c['rice']+.26,nz(.04,2200,6000,90),.7,.2)
def heartbeat(a,b,g,step=.72):
    for t in np.arange(a,b,step):add(t,swish(.4,60,260),g);add(t+.02,thud(),g*.35)
under(c['keep'],c['some'],.2);heartbeat(c['keep']+.1,c['some'],.42);beads(c['keep'],c['some'],22,.2)
under(c['some'],c['drain'],.2)
for d in(.25,.45):add(c['some']+d,rev(thud(),.4,.35),.75,.3);add(c['some']+d,nz(.08,200,900,40),.5,.3)
add(c['came']+.1,whoosh(.85,200,2600),.42);add(c['came']+.15,nz(.12,600,2400,30),.4,-.3)
under(c['drain'],c['but'],.2);heartbeat(c['drain']+.1,c['but'],.36);add(c['drain'],whoosh(1.5,90,1400,0),.4);beads(c['drain']+.1,c['but'],30,.24)
for i in range(9):add(c['drain']+.15+i*.15,bub(520-i*36),.20,U(-.5,.5))
add(c['drain']+.75,nz(.16,900,5200,16),.45,-.5)
# the nerve
add(c['but']+.25,swish(.7,1200,6000),.22);add(c['nerve']-.3,whoosh(.45,150,2600),.42)
under(c['nerve'],c['first'],.26)
for k in('stand','keeps'):add(c[k]+.05,tock(),.5)
add(c['take']+.05,whoosh(.7,300,3400,0),.38);beads(c['take'],c['open'],14,.26)
for i in range(3):
    for j in range(6):add(c['open']+.12*i+j*.27+U(0,.03),tock(),.5*U(.6,1),-.6+.6*i)
beads(c['open']+.1,c['first'],44,.26)
for t in np.arange(c['open']+.45,c['first'],.13):add(t,zap(),.30*U(.6,1.1),U(-.6,.6))
add(c['fires'],rev(thud(),.5,.4),.8)
# lips, fingertips, hand
for a,b in((c['first']+.55,c['tips']),(c['tips']+.05,c['cramp'])):
    for t in np.arange(a,b,.055):add(t,nz(.02,3000,9000,220),.24*U(.5,1),U(-.5,.5))
shut(c['cramp']+.05,.45,1.05);add(c['cramp']+.1,room(.85,60,200),.5)
# anxiety, crossed out
under(c['anx'],c['heart'],.07);add(c['anx']+.05,snap(),.5);add(c['anx']+.3,breath(.6),.12)
for d in(-.42,-.26):add(c['tap']+d,whoosh(.16,900,6000),.42);add(c['tap']+d+.08,snap(),.85)
for i,t in enumerate((c['tap']+.36,c['tap']+1.0,c['twitch']-.08,c['twitch']+.42)):add(t,nz(.07,250,1400,50),1.0,.3);add(t,thud(),.35,.3);add(t+.03,zap(.10),.36);add(t+.07,swish(.12,700,3000),.4,-.1)
# heart
under(c['heart'],c['trace'],.2)
for t in np.arange(c['heart']+.05,c['trace'],1/1.7):add(t,rev(thud(),.3,.25),.9);add(t+.17,thud(),.5)
add(c['trace'],nz(.45,1200,4000,5),.34);add(c['trace'],room(c['meas']-c['trace'],900,3600),.10)
for i in range(4):add(c['trace']+.5+i*.11,key(),.5)
add(c['meas'],swish(.2,900,300),.3);add(c['meas']+.2,clink(),.7);add(c['meas']+.2,tock(),.4);beads(c['meas']+.25,c['tabs'],10,.2)
add(c['tabs']+.05,swish(.25,900,300),.3);add(c['tabs']+.3,rev(nz(.14,500,2600,26),.3,.25),.9);add(c['tabs']+.52,tock(),.35)
for d in(0,.16):add(c['slow']+.02+d,whoosh(.16,900,6000),.42);add(c['slow']+.10+d,snap(),.85)
# the drip: slow single drops at the drop's own times
under(c['gluc'],c['vein'],.08);add(c['gluc'],swish(.4,300,1700),.28);add(c['gluc']+.3,clink(),.3)
for n in range(int(c['gluc']*.85),int(c['now']*.85)+2):
    t=n/.85+.0
    if c['gluc']<t<c['vein']:add(t,drop(420),.75);add(t+.02,bub(380),.4)
under(c['vein'],c['mon'],.22);heartbeat(c['vein'],c['mon'],.34);beads(c['vein'],c['mon'],26,.28);add(c['vein'],swish(.8,500,2600),.22)
under(c['mon'],D-.02,.07)
for n in range(int(c['mon']*1.15)-1,int(c['now']*1.15)+1):
    t=(n+.19)/1.15
    if c['mon']<t<c['now']:add(t,nz(.05,1500,3200,60),.55,-.3)
# the hand lets go
add(c['now']+.08,swish(.22,500,2400),.28,-.4)
for i in range(3):add(c['now']+.3+.12*i,tock(),.5,-.4)
S_=[(c['one']+.02,.40),(c['then']+.02,.34),(c['then']+.42,.28),(c['then']+.66,.26),(c['then']+.90,.30)]
for i,(t,d) in enumerate(S_):add(t,swish(d,400,2200),.38,.2);add(t+d*.4,nz(.03,700,3000,120),.55,.2);add(t+d*.8,nz(.03,600,2600,130),.35,.2)
add(c['then']+.5,breath(.8),.20,-.3)
done('/home/claude/px/vid/curledhand/mix.wav',((c['look'],c['keep']),(c['nerve'],c['first'])))
