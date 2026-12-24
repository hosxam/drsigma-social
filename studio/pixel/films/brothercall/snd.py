import sys,math;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('brothercall','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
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
def murmur(a,b,g=.10,p=-.3):
    """a voice too thin to understand in the earpiece"""
    t=a
    while t<b:d=rng.uniform(.07,.15);add(t,bp(nz(d),700,2300)*np.hanning(int(d*sr)),g*rng.uniform(.6,1.2),p);t+=d+rng.uniform(.01,.06)
# hook
bell(0,1.15,.24);[add(t,thud(),.22,-.3) for t in np.arange(.06,1.1,.13)];slam(.28,1.0)
cloth(1.05,.3,.25,-.2);metal(1.20,.3,-.4);click(1.22,.6,-.4);cloth(1.25,.4,.3);murmur(c['im'],c['why'],.12)
add(c['why']+.02,breath(.5),.12);murmur(c['why']+.2,c['feel']-.1,.07,-.6)
# file
add(c['feel']+.04,thud(),.35);paper(c['feel']+.06,.25);n=int(.4*sr);add(c['what']+.03,bp(nz(.4),1600,7000)*np.linspace(.2,1,n)*np.sign(np.sin(2*np.pi*31*np.arange(n)/sr)).clip(.3,1)*np.minimum(1,(n-np.arange(n))/900.),.35);add(c['what']+.35,whoosh(.35,300,2500),.3);click(c['bel'],.35);add(c['bel'],whoosh(.5,200,1500),.2)
# down the line
add(c['look'],whoosh(1.1,120,2600),.55);rush(c['look']+.7,c['bro']+.1,.42,90,900);[add(t,thud(),.16,(-1)**i*.5) for i,t in enumerate(np.arange(c['look']+.9,c['bro'],.11))]
for k in('bro','boss','one'):add(c[k]+.02,thud(),.8);add(c[k]+.02,rev(thud(),.6,.4),.4)
rush(c['bro'],c['really'],.16,80,500);murmur(c['bro']+.15,c['boss']-.1,.05);cloth(c['bro']+.3,.3,.14,.4);murmur(c['boss']+.15,c['one']-.1,.05);[add(c['one']+.3+i*.75,breath(.55),.16) for i in range(2)]
# the wrong key
a=c['really'];add(a+.15,whoosh(.35,500,4000),.3);metal(a+.66,.5)
for b in(a+.70,c['adult']+.1,c['adult']+.42,c['being']+.12,c['being']+.44):[metal(b+i*.045,.36-.05*i,.1) for i in range(4)];add(b,thud(),.3)
metal(c['dopen'],.5);add(c['dopen']+.1,whoosh(.4,300,2500),.3);metal(c['dopen']+.62,.3,.6);add(c['dopen']+.62,thud(),.25,.6);cloth(c['she'],.4,.35,.4);metal(c['she']+.40,.35,.2)
# the kind mistake
add(c['dont']-.04,thud(),.3);paper(c['dont']-.03,.25)
rush(c['then'],c['try_'],.22,80,600);[click(t,.16,-.7+i*.09) for i,t in enumerate(np.arange(c['then']+.1,c['back']+.2,.08))];add(c['here'],thud(),1.);add(c['here'],rev(thud(),.7,.5),.6);add(c['here']+.1,breath(.5),.22,.4)
add(c['back'],whoosh(.25,400,4000),.4,-.4);add(c['back']+.21,thud(),.45,-.3);cloth(c['back']+.2,.3,.3,-.3);paper(c['back']+.05,.3)
for d in(.21,.37):add(c['back']+d,whoosh(.15,900,6000),.35);add(c['back']+d+.05,snap(),.7)
# the right words
murmur(c['try_']+.1,c['disc'],.05,.5);cloth(c['but2'],.25,.22);scrib(c['but2']+.30,c['but2']+.92,.26);scrib(c['but2']+1.02,c['walk']-.08,.26)
for i,t in enumerate(np.arange(c['walk']+.04,c['bed']+.05,.22)):add(t,thud(),.34,-.4+.25*i);cloth(t,.16,.18,-.4+.25*i)
cloth(c['bed']+.1,.35,.2);add(c['ifs']+.1,breath(.4),.14);cloth(c['ifs']+.25,.2,.14);cloth(c['ifs']+.45,.2,.12)
metal(c['yes']-.12,.45);click(c['yes'],1.);metal(c['yes']+.02,.6);add(c['yes'],thud(),.6);add(c['yes']+.03,whoosh(.5,300,3500),.3)
click(c['write']+.06,.4);scrib(c['write']+.02,c['write']+.14,.3);scrib(c['write']+.16,c['cb']-.02,.28);click(c['cb']+.04,.5,-.4);[click(c['cb']+.12+i*.11,.28,-.3) for i in range(4)]
# the law
add(c['law']+.03,thud(),.6);paper(c['law']+.02,.45,0,.25);[scrib(c['law']+.25+i*.16,c['law']+.40+i*.16,.16) for i in range(4)];click(c['law']+.02,.4,.3)
murmur(c['wor'],c['isnt'],.16,-.5);rush(c['wor'],c['isnt']+.02,.25,300,1800);add(c['isnt'],thud(),.95);paper(c['isnt'],.3)
for d in(.12,.28):add(c['isnt']+d,whoosh(.15,900,6000),.35);add(c['isnt']+d+.05,snap(),.7)
# again
a=c['again'];bell(a,a+.70,.22);slam(a+.58,1.0);bell(a+1.02,c['how2']-.02,.16);add(c['thats']+.05,cloth.__call__ and thud(),.25);metal(c['thats']+.1,.15,.3)
bell(D-.75,D,.20);paper(D-.28,.3,.3,.25)
done('/home/claude/px/vid/brothercall/mix.wav',((c['look']+.6,c['really']),(c['then'],c['try_'])))
