import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('theplane','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C
def jet(a,b,g=.2,p0=-.5,p1=.5):
    """soft far-off airliner: low noise that swells and moves across"""
    d=b-a;n=int(d*sr);q=np.arange(n)/sr;e=np.sin(np.pi*np.clip(q/d,0,1))**1.4;x=bp(rng.standard_normal(n),70,420)+.45*bp(rng.standard_normal(n),420,1500);x*=e*(1+.12*np.sin(2*np.pi*.9*q));i=int(max(0,a)*sr);k=q/d;pan=p0+(p1-p0)*k;x=x[:max(0,N-i)];pan=pan[:len(x)];fx[i:i+len(x),0]+=x*g*np.minimum(1,1-pan);fx[i:i+len(x),1]+=x*g*np.minimum(1,1+pan)
def leaves(a,b,g=.03):
    d=b-a;n=int(d*sr);q=np.arange(n)/sr;e=np.minimum(1,np.minimum(q,d-q)*5);x=bp(rng.standard_normal(n),1500,6000)*(.45+.55*np.abs(np.sin(2*np.pi*.35*q+1)*np.sin(2*np.pi*.83*q)));add(a,x*e,g,.2)
def pop(g=1.):t=T(.09);return g*(np.sin(2*np.pi*(420*t+1500*t*t))*np.exp(-t*42)+.3*bp(rng.standard_normal(len(t)),900,4000)*np.exp(-t*90))
def paper(d=.25):t=T(d);n=rng.standard_normal(len(t));return bp(n,1800,8500)*np.exp(-t*13)*(1+.7*np.sign(np.sin(2*np.pi*43*t)))*.5
def wood():t=T(.09);n=rng.standard_normal(len(t));return bp(n,500,2200)*np.exp(-t*65)+np.sin(2*np.pi*310*t)*np.exp(-t*60)*.6
def roll(d=.4):t=T(d);return bp(rng.standard_normal(len(t)),300,1800)*np.sin(np.pi*t/d)*(.6+.4*np.sign(np.sin(2*np.pi*34*t)))
def slam():t=T(.4);n=rng.standard_normal(len(t));return np.sin(2*np.pi*(120*t-90*t*t))*np.exp(-t*15)+bp(n,150,1500)*np.exp(-t*24)*.9
def line(t,d=.3,p=0.,g=.4):add(t,whoosh(d,700,6500),g,p);add(t+d-.03,pop(),g*.9,p);add(t+d-.03,shimmer(.25),g*.16,p)
def hum(a,b,g=.05):d=b-a;n=int(d*sr);q=np.arange(n)/sr;add(a,bp(rng.standard_normal(n),110,240)*np.minimum(1,np.minimum(q,d-q)*4)*(.75+.25*np.sin(2*np.pi*2.5*q)),g)
def card_(t0,t1):
    add(t0+.05,paper(.16),.45);add(t0+.05,thud(),.4)
    for d in(0,.16):add(t1+d-.04,whoosh(.16,900,6000),.5);add(t1+.05+d,snap(),1.);add(t1+.05+d,slam(),.5)
for k in F.CUTS:cut(c[k] if isinstance(k,str) else k)
for a,b in((0,c['eyes']),(c['tri'],c['inside']),(c['second'],c['also']),(c['still'],c['hear']),(c['so'],D)):leaves(a,b)
jet(0,2.6,.50,.6,-.6);jet(c['other'],c['look']+.4,.20,-.3,.4);jet(c['but'],c['also'],.12,0,.4);jet(c['so'],c['pt']+.6,.42,-.6,.6)
add(.24,whoosh(.22,600,6000),.7,-.3);add(.44,snap(),.9,-.3);add(.44,pop(),.6,-.3);add(.02,breath(.9),.12)
add(c['turns'],whoosh(.3,300,2800),.35,.2);add(c['turns']+.3,pop(),.3,.3);add(c['other']+.3,breath(1.),.07);add(c['why']+.05,whoosh(.3,400,5000),.4);add(c['why']+.3,thud(),.5)
add(c['look']+.5,whoosh(.2,500,3500),.3,-.2);card_(c['want'],c['plane2']);line(c['wanted']+.12,.38,.3);line(c['see'],.38,-.3)
for i,p in((0,-.4),(1,.4)):add(c['eyes']+.1+.03*i,thud(),.3,p)
line(c['toplane'],.28,-.4);line(c['toher'],.25,.4);line(c['back']+.05,.23,-.4)
for i,p in enumerate((-.3,.2,.3)):line(c['tri']+.02+i*.21,.23,p,.5)
add(c['tri']+.66,rev(slam(),.6,.3),.45);add(c['tri']+.66,shimmer(.5),.12);hum(c['tri']+.7,c['second'],.075);add(c['learn']+.2,whoosh(1.,250,5200),.55)
last=0
for t in np.arange(c['inside'],c['second'],1/60):
    n=F.nlit(t)
    if n>last:add(t,pop(),.16,rng.uniform(-.4,.4));add(t,shimmer(.12),.03);last=n
last=0
for t in np.arange(c['inside'],c['second'],1/60):
    n=F.nmom(t)
    if n>last:add(t,snap(),.6,-.5+.08*n);add(t,wood(),.4,-.5+.08*n);last=n
add(c['hep'],whoosh(.2,600,5000),.35,-.4);add(c['pl3'],pop(1.2),.6,.4)
for T0,p in((c['hel'],-.5),(c['shel'],.5)):
    for i in range(3):add(T0+.08+i*.14,pop(),.32,p);add(T0+.08+i*.14,breath(.12),.12,p)
add(c['second']+.1,breath(.9),.07);add(c['maybe']+.12,pop(),.4,.2);add(c['maybe']+.22,pop(),.5,.3)
for i in range(3):add(c['maybe']+.5+i*.2,pop(),.18,.3)
line(c['but']+.02,.33,.3,.4);add(c['but']+.45,breath(.5),.09,-.3)
for i in range(5):add(c['also']+.08+i*.10,wood(),.45,-.6+.2*i)
add(c['cars']-.32,roll(.38),.5,.4);add(c['cars']+.03,wood(),.8,.5);add(c['change']+.05,whoosh(.2,500,4000),.35);add(c['change']+.17,paper(.2),.5);add(c['change']+.40,paper(.3),.8);add(c['upsets'],rev(thud(),.4,.3),.6);add(c['upsets'],breath(.6),.10)
card_(c['shy'],c['buts']);add(c['still']+.1,breath(.5),.10,.3);line(c['shows']-.05,.25,.2);line(c['shows']+.2,.22,-.1);line(c['shows']+.4,.2,.1,.3)
card_(c['notp'],c['isnt']);add(c['reason']-.1,whoosh(.5,400,4500),.5,.3);add(c['reason']+.4,thud(),.4);add(c['reason']+.4,ting((2100,3400))*.4,.08)
for i in range(3):add(c['hear']+.25+i*.38,drop(300),.14,-.6 if i%2 else .6);add(c['hear']+.25+i*.38,shimmer(.2),.05,-.6 if i%2 else .6)
add(c['hear']+.1,thud(),.45);add(c['ask']+.05,snap(),.6)
for i in range(3):add(c['ask']+.35+i*.36,wood(),.6,-.3+.3*i)
add(c['dont'],whoosh(.25,400,4000),.5);add(c['dont']+.22,paper(.22),.7);add(c['dont']+.22,thud(),.45)
for i in range(4):add(c['dont']+.5+i*.22,key(),.35)
add(c['support']-.28,whoosh(.3,500,5500),.55,-.4)
for i in range(4):add(c['support']+.43+i*.28,wood(),.75,-.2+.12*i)
add(c['speech']-.03,pop(1.1),.5,-.2);line(c['now']-.4,.6,.2,.3);hum(c['now']-.4,c['so'],.05)
add(c['pt']-.15,whoosh(.25,600,6000),.6,.1);add(c['pt']+.02,snap(),.8,.2);line(c['pt']+.1,.3,.3);add(c['looks'],whoosh(.25,300,2800),.3,.2);line(c['looks']+.12,.33,-.2,.42);hum(c['looks']+.3,D-.02,.06)
M='/home/claude/px/vid/theplane/';done(M+'mix.wav',())
subprocess.run(['ffmpeg','-v','error','-y','-i',M+'mix.wav','-af','aresample=192000,alimiter=limit=0.72:attack=2:release=60:level=false,aresample=48000','-ar','48000',M+'m2.wav'],check=True);import os;os.replace(M+'m2.wav',M+'mix.wav')
