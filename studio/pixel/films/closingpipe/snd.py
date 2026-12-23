import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('closingpipe','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;END=D-.40
_wh=whoosh
def whoosh(d=.4,l=300,h=3500,up=1):
    if h>1300:return _wh(d,l,h,up)
    t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def squelch(f=260,d=.14):t=T(d);return (np.sin(2*np.pi*(f*t+900*t*t))*.6+bp(rng.standard_normal(len(t)),250,1500)*.7)*np.exp(-t*26)*np.minimum(1,t*300)
def pops(a,b,n,g=.10,f0=500,f1=1500):
    for i in range(n):add(a+(b-a)*i/n+rng.uniform(0,.03),drop(rng.uniform(f0,f1)),g*rng.uniform(.5,1),rng.uniform(-.8,.8))
def crackle(a,b,n,g=.16):
    for i in range(n):add(a+(b-a)*i/n+rng.uniform(0,.03),snap(),g*rng.uniform(.4,1),rng.uniform(-.7,.7))
def page():t=T(.2);return bp(rng.standard_normal(len(t)),900,6500)*np.sin(np.pi*t/.2)**1.5*(1+.6*np.sin(2*np.pi*46*t))
def flip(t):add(t,page(),.42,.5);add(t+.17,snap(),.32,.5)
def creak(d=.5):t=T(d);return bp(np.sign(np.sin(2*np.pi*(58*t+16*t*t)))*(.6+.4*rng.standard_normal(len(t))),200,1100)*np.sin(np.pi*t/d)**1.4
def heartb(a,b,g=.2,r=2.2):
    for t in np.arange(a,b,1/r):add(t,thud(),g);add(t+.12,thud(),g*.55)
def rush(a,b,g=.12,l=200,h=1000):
    d=b-a;t=T(d);n=bp(rng.standard_normal(len(t)),l,h);add(a,n*(.55+.45*np.sin(2*np.pi*2.2*t))*np.minimum(1,np.minimum(t*8,(d-t)*8)),g)
for k in('some','womb','so','short','after','but','two','now','less','inf','sig','give','opn','wait','cure','watch','pink'):cut(c[k])
cut(c['dripw']+.16);cut(END)
# cot: page, cloth, soft breaths
flip(.08);flip(c['day3']+.02);add(.25,bp(rng.standard_normal(9600),250,1600)*np.sin(np.pi*np.arange(9600)/9600)**2,.16)
for t in(.35,1.45,2.55,3.65,c['inf']+.3,c['inf']+1.4,c['inf']+2.5,c['inf']+3.6):add(t,breath(.6),.075)
add(.30,whoosh(.5,200,1200),.20);add(c['blue'],rev(thud()),.38);add(c['blue']+.05,whoosh(.7,150,900),.24);add(c['what'],rev(thud()),.40)
# into the chest, womb, heart
add(c['some']+.05,whoosh(.4,200,2400),.34);heartb(c['some']+.35,c['womb']-.1,.30);add(c['some']+1.3,whoosh(.45,200,3000),.34)
rush(c['womb'],c['so'],.16,120,520);heartb(c['womb']+.1,c['so']-.1,.20);add(c['lungs']-.08,squelch(150,.3),.30);pops(c['womb']+.1,c['so'],8,.05,300,700)
heartb(c['so']+.1,c['short']-.05,.34);add(c['so']+.35,snap(),.4);add(c['so']+.75,whoosh(.45,200,2400),.3)
rush(c['short'],c['after'],.17);heartb(c['short'],c['after'],.14);pops(c['short']+.1,c['after'],16,.05,400,1100)
add(c['between']+.3,snap(),.42,.3);add(c['between']+.7,snap(),.42,.4)
rush(c['after'],c['closes'],.15);heartb(c['after'],c['but'],.14);add(c['nobody']+.15,creak(1.1),.26);add(c['closes']+.35,thud(),.5);add(c['closes']+.35,squelch(180,.2),.35)
# shut door
heartb(c['but'],c['two'],.16);add(c['blocked'],thud(),.85);add(c['blocked'],snap(),.6);add(c['blocked']+.02,rev(thud()),.35)
for i in range(4):add(c['blocked']+.45+i*.42,squelch(150+15*i,.18),.28,-.4)
# the pipe does the job
rush(c['two'],c['now'],.20);heartb(c['two'],c['now'],.14);add(c['other']-.05,whoosh(.6,250,2600),.34);pops(c['job'],c['now'],22,.06,450,1200);add(c['into'],whoosh(.6,200,1800),.26)
# it tightens
d=c['less']-c['now'];rush(c['now'],c['less'],.15)
for i in range(4):add(c['now']+.12+i*.46,creak(.46),.34+.05*i)
for i in range(5):add(c['now']+.2+i*.40,thud(),.30)
rush(c['less'],c['less']+.9,.10);pops(c['less']+.05,c['less']+.9,14,.12,700,1700);pops(c['less']+.9,c['inf'],4,.08,700,1700)
# infection card, heart
add(c['inf']+.06,thud(),.5);add(c['inf']+.06,snap(),.5);add(c['check'],snap(),.4);add(c['check']+.22,key(),.6);add(c['check']+.30,key(),.7)
for q in(0,.16):add(c['think']-.62+q,_wh(.14,900,6000),.6);add(c['think']-.54+q,snap(),.6)
add(c['think'],rev(thud()),.9);heartb(c['think']+.2,c['sig']-.05,.42)
# signal
rush(c['sig'],c['pg'],.14);pops(c['sig']+.05,c['born'],24,.15,800,1600);pops(c['born']+.55,c['pg']+.4,14,.10,500,900);add(c['born']+.75,creak(.6),.30);add(c['pg']+.05,creak(.5),.32)
# drip
for i in range(3):add(c['give']+.05+i/2.6,drop(620),.45)
add(c['dripw']+.2,whoosh(.5,300,2200),.22);pops(c['dripw']+.2,c['opn'],8,.10,800,1500)
rush(c['opn'],c['wait'],.2);pops(c['opn'],c['opn']+.9,24,.15,800,1700);add(c['opn']+.40,creak(.65)[::-1],.26);add(c['opn']+.95,whoosh(.5,200,2600),.42);heartb(c['opn'],c['wait'],.16)
# scan
add(c['wait'],hiss(c['cure']-c['wait']),.035)
for i in range(5):add(c['wait']+.1+i*.34,key(),.42,-.3)
for i in range(4):add(c['wait']+.25+i*.42,drop(620),.26,.5)
for q in(0,.16):add(c['start']+q,_wh(.14,900,6000),.55);add(c['start']+.08+q,snap(),.55)
rush(c['cure'],c['watch'],.17);heartb(c['cure'],c['watch'],.15);add(c['cure']+.2,squelch(150,.2),.32,-.3);add(c['buys']-.1,whoosh(.45,250,2400),.34);pops(c['buys'],c['watch'],8,.06,450,1200)
# breathing, pink, holding
for t in(c['watch']+.02,):add(t,breath(.75),.26)
add(c['pink'],whoosh(.7,250,2200),.28);add(c['pink']+.1,breath(.6),.10);add(c['hold']-.02,whoosh(.35,200,2400),.30);heartb(c['hold']+.15,END-.3,.36);flip(END-.42);flip(END-.16);add(END-.35,bp(rng.standard_normal(9600),250,1600)*np.sin(np.pi*np.arange(9600)/9600)**2,.18)
done('/home/claude/px/vid/closingpipe/mix.wav',[(c['short'],c['now']),(c['now'],c['inf']),(c['sig'],c['give']),(c['opn'],c['wait']),(c['cure'],c['watch'])])
