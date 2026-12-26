import sys,math;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('luckyslice','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F;c=F.C;c={k:v for k,v in c.items()}
for k in F.CUT:cut(c[k])
nz=lambda d:rng.standard_normal(int(d*sr))
def bell(a,b,g=.20):
    """clapper on a dull bell: a rattle, no tune"""
    t=a
    while t<b:n=int(.10*sr);k=np.arange(n)/sr;x=(np.sin(2*np.pi*1730*k)+.7*np.sin(2*np.pi*2417*k)+.5*np.sin(2*np.pi*3190*k))*np.exp(-k*34)+.5*bp(nz(.10)[:n],2500,8000)*np.exp(-k*120);add(t,x,g*(.85+.3*rng.random()),-.35);t+=.046
def paper(t,g=.3,p=0.,d=.12):add(t,bp(nz(d),900,6500)*np.hanning(int(d*sr)),g,p)
def cloth(t,d=.3,g=.3,p=0.):add(t,bp(nz(d),600,4200)*np.hanning(int(d*sr)),g,p)
def click(t,g=.6,p=0.):add(t,snap(),g,p);add(t+.018,key(),g,p)
def metal(t,g=.4,p=0.):n=int(.16*sr);k=np.arange(n)/sr;add(t,(np.sin(2*np.pi*2890*k)+.6*np.sin(2*np.pi*4310*k)+.4*np.sin(2*np.pi*5270*k))*np.exp(-k*60)*.5+bp(nz(.16)[:n],1800,7000)*np.exp(-k*90),g,p)
def slam(t,g=.8,p=.3):add(t,thud(),g,p);paper(t-.03,g*.6,p);metal(t+.03,g*.5,p);click(t+.06,g*.8,p)
def scrib(a,b,g=.16):d=b-a;k=np.arange(int(d*sr))/sr;add(a,bp(nz(d),2200,7500)*(.5+.5*np.sin(2*np.pi*8*k))*np.minimum(1,np.minimum(k*20,(d-k)*20)),g,.2)
def rush(a,b,g=.3,l=120,h=1100):d=b-a;x=bp(nz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*4,(d-k)*5)),g)
def squish(t,g=.4,p=0.):add(t,bp(nz(.09),250,1500)*np.hanning(int(.09*sr)),g,p);add(t,thud(),g*.9,p)
def roll(a,b,g=.2):
    t=a
    while t<b:metal(t,g*(.7+.5*rng.random()),-.2+.4*(t-a)/(b-a));add(t,thud(),g*.4);t+=.045+.02*rng.random()
# hook
roll(0,.38,.26);cloth(.12,.26,.3);add(.40,thud(),1.);metal(.41,.55);add(.42,snap(),.7);click(.64,.35);cloth(1.0,.45,.2)
add(c['nurse']+.10,breath(.3),.16);add(c['nurse']+.62,breath(.55,0),.32)
add(c['throw']+.05,whoosh(.32,400,4000),.35);click(c['throw']+.40,.9);add(c['throw']+.42,thud(),.9);metal(c['throw']+.5,.25)
[add(c['nobody']+.3+i*1.15,breath(.9),.14) for i in range(2)];add(c['so']+.02,thud(),.35);paper(c['so'],.3)
n=int(.85*sr);k=np.arange(n)/sr;add(c['rew'],bp(nz(.85)[:n],700,6500)*np.sign(np.sin(2*np.pi*(17*k+13*k*k))).clip(.15,1)*np.minimum(1,(.85-k)*12),.5);[click(c['rew']+i*.085,.22,(-1)**i*.4) for i in range(10)]
# layers
rush(c['btw']+.2,c['layers']-.15,.22,200,2200);add(c['layers']-.15,thud(),.5);add(c['layers']+.05,whoosh(.45,300,3000),.25)
for a in('pha','lab','dbl','nz'):add(c[a]-.28,whoosh(.28,200,2500),.3);add(c[a],thud(),1.);click(c[a]+.02,.35)
for i in range(9):add(c['swiss']+.1+i*.07,drop(260+30*(i%3)) if 0 else snap(),.22,(-1)**i*.4)
add(c['swiss'],whoosh(.5,200,1800),.3)
for d in(.32,.78,1.22):squish(c['stops']+d,.7);add(c['stops']+d+.04,whoosh(.35,500,3500),.2,.3)
[click(c['holes']+.27+i*.17,.4,-.3+.2*i) for i in range(4)];rush(c['holes']+.1,c['most'],.10,120,700)
add(c['thru']-.70,whoosh(.6,300,2500),.25);add(c['thru']+.02,rev(snap(),.3,.3),.4);squish(c['hits'],.8);add(c['hits']+.05,whoosh(.4,500,3500),.25,.5)
rush(c['ton'],c['ton']+.5,.2,100,800)
for i in range(3):add(F.HITS[i][0]-.12,whoosh(.26,600,5000),.42);add(F.HITS[i][0],snap(),.8);click(F.HITS[i][0]+.03,.3+.1*i)
squish(c['ton']+1.5,1.1);add(c['ton']+1.5,rev(thud(),.5,.4),.5)
# three holes
add(c['two']+.05,thud(),.4);[click(c['same']+i*.16,.4,-.3+.6*i) for i in(0,1)];cloth(c['side'],.3,.15)
for d in(.0,.35,.75):add(c['read']+d,whoosh(.3,900,7000),.36)
click(c['hurry']+.32,.5,.3)
scrib(c['chk']+.02,c['chk']+.18,.34);cloth(c['chk']+.25,.35,.25,.3);paper(c['chk']+.65,.3,.4,.25);click(c['skip']+.02,.6,.2)
rush(c['last'],c['one'],.18,80,500);squish(c['last']+.25,.35)
add(c['one']+.1,breath(.4),.2);cloth(c['one']+.18,.2,.2,-.4);cloth(c['twice']-.18,.2,.24,.4);click(c['twice']+.02,.35)
rush(c['isnt'],c['say'],.16,70,420);[squish(c['isnt']+.35+i*.6,.28,-.2) for i in range(4)];add(c['luck'],thud(),.7)
# silence, then the same again
add(c['say']+.02,thud(),.4);paper(c['say'],.3)
for d in(.05,.21):add(c['tom']+d,whoosh(.15,900,6000),.35);add(c['tom']+d+.05,snap(),.7)
add(c['tom']+.4,whoosh(.9,200,1500),.2);add(c['some']+.1,breath(.65,0),.3);cloth(c['reach']-.02,.35,.35,.3);add(c['reach']+.33,thud(),.4,.3);paper(c['reach']+.34,.2,.3)
rush(c['near'],c['rep'],.14,80,500);add(c['miss'],thud(),.6);squish(c['near']+.2,.3)
paper(c['rep'],.45,0,.25);scrib(c['rep']+.05,c['rep']+.75,.24);scrib(c['not_']+.25,c['not_']+.55,.42);scrib(c['not_']+.7,c['how']-.03,.2)
[(click(c['how']+.45+i*.3,.45),add(c['how']+.40+i*.3,whoosh(.2,500,4000),.2)) for i in range(3)]
cloth(c['move']-.02,.25,.3);paper(c['move']+.16,.25);add(c['move']+.25,whoosh(.4,300,2500),.3);add(c['move']+.76,thud(),.9);click(c['move']+.78,.4)
squish(c['close']+.12,.5);squish(c['close']+.40,.7);squish(c['close']+.66,.7);add(c['close']+.70,whoosh(.35,500,3500),.25,.4) if c['close']+1<c['noth'] else None
add(c['noth']+.2,breath(.9),.15);paper(c['write'],.35,0,.2);scrib(c['write']+.05,c['write']+.46,.24);scrib(c['write']+.52,c['end']-.02,.24)
metal(c['end']+.12,.2);add(c['end']+.1,thud(),.25);metal(D-.45,.10);roll(D-.12,D,.16)
done('/home/claude/px/vid/luckyslice/mix.wav',((c['ton'],c['two']),(c['isnt'],c['say'])))
