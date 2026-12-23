import sys,math;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('turnedpage','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;LOOP=D-.50
for k in('mon','sun','warm','inj','pul','bel','most','chk','walk','turn','deep','leak','race','pain','cut','f1','thats','call','frm','c1','num','cal'):cut(c[k])
nz=lambda d:rng.standard_normal(int(d*sr))
def cloth(t,d=.3,g=.3,p=0.):add(t,bp(nz(d),600,4200)*np.hanning(int(d*sr)),g,p)
def beat(t,g=.2):add(t,thud(),g);add(t+.17,thud(),g*.55)
def bub(t,g=.05,p=0.):add(t,drop(300+rng.random()*380),g,p)
def squish(t,g=.3,p=0.):n=int(.22*sr);add(t,bp(nz(.22),180,1100)*np.exp(-np.arange(n)/sr*16),g,p);add(t+.02,drop(230),g*.35,p)
def rush(a,b,g=.3,l=180,h=1500):
    d=b-a;x=bp(nz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*5,(d-k)*6))*(.7+.3*np.sin(2*np.pi*1.7*k)),g)
def rip(t,g=.7,p=0.,d=.24):
    """paper torn along the holes, then the sheet flaps past"""
    n=int(d*sr);k=np.arange(n)/sr;x=bp(nz(d),1400,9000)*(.35+.65*(rng.random(n//300+1).repeat(300)[:n]))*np.minimum(1,k*60)*np.exp(-k*5);add(t-.02,x,g,p);add(t+.02,snap(),g*.6,p)
    for i in range(3):add(t+.14+i*.075,bp(nz(.06),350,2600)*np.hanning(int(.06*sr)),g*(.55-.12*i),p*1.5)
def flap(t,g=.3,p=0.):add(t,bp(nz(.09),900,6000)*np.hanning(int(.09*sr)),g,p);add(t+.06,snap(),g*.6,p)
def scrib(a,b,g=.12):
    d=b-a;k=np.arange(int(d*sr))/sr;add(a,bp(nz(d),2200,7000)*(.5+.5*np.sin(2*np.pi*7*k))*np.minimum(1,np.minimum(k*20,(d-k)*20)),g,.2)
def ticks(t,g=.45):add(t,snap(),g,.2);add(t+.03,key(),g,.2)
# hook
for i,t in enumerate((.10,.32,.54,.76)):rip(t,.85-.08*i,(-1)**i*.35)
add(.80,thud(),.55);add(1.13,snap(),.4);[add(1.15+i*.28,bp(nz(.04),2500,6000)*np.hanning(int(.04*sr)),.25,.4) for i in range(3)];cloth(.7,.35,.25)
beat(c['mon']+.25,.22);add(c['fri'],whoosh(.2,500,4500),.4);add(c['fri']+.12,thud(),.7);[beat(t,.42) for t in np.arange(c['fri']+.35,c['sun']-.15,.40)];[add(c['fri']+.25+i*.5,breath(.26),.20,.5) for i in range(3)]
# the operation
rush(c['sun'],c['warm'],.10,120,700);[add(c['sun']+.05+i*.5,beep(700,.05),.03,.4) for i in range(7)]
add(c['took']-.30,bp(nz(.16),3000,9000)*np.hanning(int(.16*sr)),.35);add(c['took']-.14,snap(),.45);squish(c['took']+.05,.5);squish(c['took']+.35,.3,.3);add(c['took']+.1,whoosh(.7,200,1500),.22);squish(c['sew']-.05,.35,-.3);squish(c['sew']+.25,.55)
for i in range(9):t=c['sew']+.34+i*.084;add(t,key(),.45,-.2+.05*i);add(t+.03,bp(nz(.045),1200,4500)*np.hanning(int(.045*sr)),.22)
# Monday
flap(c['warm']+.02,.3);rush(c['warm2'],c['inj'],.13,150,900);add(c['inj'],servo(.35),.07);add(c['inj']+.02,snap(),.4)
rush(c['heat'],c['pul'],.30,90,700);add(c['heat'],whoosh(.9,120,1400),.30);[add(t,thud(),.20) for t in np.arange(c['heat']+.1,c['pul']-.1,.42)]
for i in range(2):beat(c['pul']+.12+i*.87-.0,.30)
cloth(c['bel']+.12,.5,.30);cloth(c['bel']+.75,.4,.20)
scrib(c['most']+.15,c['chk']-.4,.16);flap(c['most'],.35)
for d in(.20,.42,.64):ticks(c['chk']+d)
cloth(c['chk']+.1,.5,.18)
for i,t in enumerate(np.arange(c['walk']+.08,c['turn']-.1,.267)):add(t,thud(),.22,-.4+.14*i);add(t+.02,bp(nz(.10),500,2600)*np.hanning(int(.10*sr)),.16,-.4+.14*i)
for d in(.34,.50):add(c['noab']+d,whoosh(.15,900,6000),.35);add(c['noab']+d+.05,snap(),.7)
# the pages
for i,t in enumerate((c['turn']+.42,c['d3'],c['d4'],c['d5'])):rip(t,.85,(-1)**i*.3);add(t+.05,thud(),.18+.16*i)
# inside
z=c['deep'];add(z+.1,whoosh(.6,200,2200),.40);squish(z+.55,.4);rush(z+.6,c['opens'],.13,110,600)
for i,t in enumerate(np.arange(c['clr']-.2,c['new']+.2,.095)):add(t,bp(nz(.05),500,2400)*np.hanning(int(.05*sr)),.20,rng.uniform(-.5,.5));bub(t+.03,.05,rng.uniform(-.5,.5))
for t in np.arange(c['new']+.1,c['low'],.16):add(t,bp(nz(.05),1800,5200)*np.hanning(int(.05*sr)),.12,rng.uniform(-.5,.5))
for i in range(3):add(c['weak']+.15+i*.55,thud(),.30+.08*i)
n=int(.5*sr);add(c['if_']-.05,bp(nz(.5),300,1700)*np.linspace(0,1,n)**2*(.5+.5*np.sign(np.sin(2*np.pi*23*np.arange(n)/sr))),.35)
add(c['opens'],snap(),1.);add(c['opens']+.01,thud(),.9);squish(c['opens']+.04,.6);rush(c['opens']+.1,c['race']+.05,.40,160,1100);[bub(c['opens']+.12+i*.085,.09,rng.uniform(-.6,.6)) for i in range(20)];add(c['leak']+.03,thud(),.5);squish(c['leak']+.1,.45)
# Friday
for t in np.arange(c['race']+.05,c['cut']-.1,.40):beat(t,.50)
for t in(c['race']+.1,c['race']+.6):add(t,breath(.30),.24)
rush(c['pain'],c['cut'],.30,70,420);add(c['pain']+.5,breath(.34),.22);cloth(c['pain']+.05,.4,.3)
cloth(c['cut']+.02,.3,.25);ticks(c['clean'],.5);add(c['perf'],bp(nz(.35),5000,11000)*np.hanning(int(.35*sr)),.10);add(c['fools'],whoosh(.5,250,2600),.45);squish(c['fools']+.3,.6);[bub(c['fools']+.35+i*.1,.09,rng.uniform(-.5,.5)) for i in range(8)]
for k in('f1','f2','f3'):add(c[k]-.02,whoosh(.18,500,4500),.35);add(c[k]+.10,thud(),.6)
for t in np.arange(c['f2']+.15,c['thats']-.1,.40):beat(t,.34)
add(c['thats']+.04,thud(),1.);add(c['thats']+.04,rev(thud(),.6,.4),.5);squish(c['thats']+.1,.6);rush(c['thats']+.1,c['call'],.24,150,900);[bub(c['thats']+.2+i*.12,.08,rng.uniform(-.5,.5)) for i in range(13)];[beat(t,.36) for t in np.arange(c['thats']+.35,c['call']-.1,.40)]
# the phone buzzes on steel
t=c['call']
while t<c['frm']-.1:
    p=(t*1.6)%1
    if p<.55:n=int(.06*sr);k=np.arange(n)/sr;add(t,bp(np.sign(np.sin(2*np.pi*155*k))+.5*nz(.06)[:n],140,2400)*np.hanning(n),.26);add(t,key(),.14)
    t+=.045
flap(c['frm']+.02,.35)
for k in('c1','c2','c3'):add(c[k]-.02,whoosh(.18,500,4500),.32);add(c[k]+.10,thud(),.4);ticks(c[k]+.24,.4)
add(c['c1']+.15,breath(.6),.16);bub(c['c2']+.2,.12);bub(c['c2']+.32,.10)
add(c['num']+.05,whoosh(.3,400,3000),.22);add(c['numb'],snap(),.5);add(c['numb']+.02,bp(nz(.05),2500,6000)*np.hanning(int(.05*sr)),.35)
flap(c['cal']+.03,.3);add(c['name']-.01,thud(),1.);add(c['name'],snap(),.8)
for i,t in enumerate((LOOP-.62,LOOP-.50,LOOP-.38,LOOP-.26)):add(t+.0,bp(nz(.10),700,5000)*np.hanning(int(.10*sr)),.45,(-1)**i*.3);add(t+.16,snap(),.5,(-1)**i*.3)
cloth(LOOP-.1,.3,.2)
done('/home/claude/px/vid/turnedpage/mix.wav',((c['sun'],c['warm']),(c['deep'],c['race']),(c['fools'],c['f1']),(c['thats'],c['call'])))
