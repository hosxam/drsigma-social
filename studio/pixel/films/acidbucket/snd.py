import sys;sys.path[:0]=['/home/claude/px/vid/acidbucket','/home/claude/px']
import sndlib as L;L.load('acidbucket','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C
for k in F.CUTL:cut(c[k] if isinstance(k,str) else k)
nz_=lambda d:rng.standard_normal(int(d*sr))
def env(a,k=16):return a*np.exp(-np.arange(len(a))/sr*k)
def whump(t,g=.6):add(t,thud(),g);add(t,env(bp(nz_(.25),60,300),14),g)
def bub(t,g=.05,p=0.):add(t,drop(340+rng.random()*420),g,p)
def plip(t,g=.4,p=0.):add(t,drop(560+rng.random()*160),g,p);add(t+.03,drop(380),g*.5,p);add(t+.01,env(bp(nz_(.18),900,5200),26),g*.5,p)
def rush(a,b,g=.3,l=180,h=1500,p=0.):d=b-a;x=bp(nz_(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*10,(d-k)*8))*(.7+.3*np.sin(2*np.pi*1.7*k)),g,p)
def tin(t,g=.4,p=0.):                                       # enamel bucket: short dull metal knock, no pitch to follow
    x=T(.32);add(t,(np.sin(2*np.pi*437*x)*.5+np.sin(2*np.pi*1163*x)*.35+np.sin(2*np.pi*2311*x)*.25)*np.exp(-x*22)+bp(rng.standard_normal(len(x)),800,5000)*np.exp(-x*60),g,p)
def rattle(t,g=.2):[tin(t+d,g*k) for d,k in((0,1),(.07,.6),(.12,.4),(.16,.25))]
def strike(t):
    for d in(0,.16):add(t+d-.02,whoosh(.16,900,6000),.5);add(t+d+.05,snap(),.85)
def beat(t,g=.25):add(t,thud(),g);add(t+.17,thud(),g*.55)
def bird(t):pass
# the bucket is put down hard
whump(.18,1.);tin(.18,.75);rattle(.24,.35);rush(0,c['what'],.04,60,220)
for ts,u in F.SEQ:plip(ts,.62 if ts<1.12 else .42,u*.5);[bub(ts+.05+j*.05,.12,u*.5) for j in range(4)]
add(c['what']+.1,breath(.7,0),.22);rush(c['blood1'],c['nine'],.25,90,500);[beat(c['blood1']+.05+i*.42,.5) for i in range(2)]
[add(c['nine']+.12+i*.075,key(),.45,-.3+i*.06) for i in range(9)];add(c['nine']+.8,snap(),.4)
a=c['meal'];add(a+.03,snap(),.3);tin(a+.05,.10);rush(a+.55,c['weight'],.40,300,2600,.4);tin(a+.60,.14,.4)
a=c['weight'];whump(a+.05,.35);[add(a+.12+i*.055,key(),.34,.1) for i in range(16)];whump(c['just']-.12,.3)
whump(c['just']+.06,.4);strike(c['just']+.62);whump(c['just']+.80,.5)
a=c['hyper'];whump(a+.05,.8);add(a+.2,breath(.7,1),.16);rush(a,c['sto'],.06,50,170)
# stomach, then one cell
a=c['sto'];add(a+.05,whoosh(.4,200,1800),.3);rush(a,c['every'],.30,120,900);[bub(a+.1+i*.075,.20,rng.uniform(-.4,.4)) for i in range(16)]
rush(c['every'],c['later'],.10,90,500)
for i,(ts,b) in enumerate(F.PRS):add(ts-.30,whoosh(.32,300,1500),.22);add(ts,snap(),.55);plip(ts+.72,.45 if i<2 else .26,-.25);add(ts+.12,drop(300),.35,.2);plip(ts+1.12,.42 if i<2 else .26,.25)
# they cancel out
a=c['later'];rush(a,c['but'],.22,150,1100)
for i in range(11):t=a+.15+i*.265;add(t,env(bp(nz_(.22),2600,9000),20),.20,rng.uniform(-.3,.3));bub(t+.02,.22)
whump(c['cancel']+.05,.35)
a=c['but'];tin(a+.05,.22);[plip(a+.25+i*.27,.55,(-.4,.3,-.1,.5,-.3)[i]*.6) for i in range(5)];rush(a,c['stays'],.12,200,1200)
a=c['stays'];add(a-.05,whoosh(.35,300,2600),.35);rush(a,c['after'],.26,90,560);[add(a+.25+i*.11,drop(260+i*6),.22,rng.uniform(-.5,.5)) for i in range(15)];[beat(a+.2+i*.55,.35) for i in range(3)]
for i in range(3):t=c['after']+.04+i*.17;whump(t,.75);tin(t,.5,(-.4,.4,0)[i]);plip(t+.05,.25)
a=c['turns'];rush(a+.05,a+.95,.20,250,1300,.3);[add(a+.08+i*.075,key(),.36,.3) for i in range(11)];whump(a+.95,.85);[add(a+1.0+i*.05,snap(),.18-.03*i,.35) for i in range(5)]
a=c['dry'];add(a+.05,breath(1.05,1),.24);rush(a,c['kid'],.10,2500,8000);[bub(a+.1+i*.12,.10) for i in range(8)]
# the kidney
rush(c['kid'],c['cling'],.15,90,500);whump(c['kid']+.08,.4)
a=c['cling'];rush(a,c['leaves'],.24,200,1500)
for i in range(6):t=a+.1+i*.235;add(t,snap(),.32,-.2);plip(t+.10,.24,.3)
for i in range(6):t=c['price']+.10+i*.235;whump(t,.32);add(t+.03,drop(210),.40,-.3)
a=c['leaves'];rush(a,c['weak'],.32,400,2600);[bub(a+.08+i*.07,.20,rng.uniform(-.4,.4)) for i in range(14)]
a=c['weak'];add(a+.05,breath(.9,0),.24);[add(a+.05+i*.055,key(),.12) for i in range(7)];rush(a+.25,a+.95,.16,300,1200);whump(a+.96,.6);rush(a,c['give'],.05,50,170)
# 1 2 3
a=c['give'];add(a,whoosh(.26,300,2600),.35);whump(a+.24,.45);add(a+.10,snap(),.45,-.3);[add(t,drop(620),.40,.1) for t in np.arange(a+.35,c['vein']-.05,.476)]
a=c['vein'];rush(a,c['withk'],.45,200,1900);[bub(a+.05+i*.06,.18) for i in range(12)]
a=c['withk'];[add(a+.03+i*.07,drop(230+i*8),.26,rng.uniform(-.4,.4)) for i in range(9)];rush(a,c['guided'],.16,200,900);add(a+.25,snap(),.4)
a=c['guided'];[tin(a+.04+i*.05,.10,-.3+.3*i) for i in range(3)];rush(a+.15,c['thia']-.15,.10,1800,6000);[add(a+.35+i*.4,snap(),.35,-.4+.4*i) for i in range(3)]
a=c['thia'];whump(a+.20,.75);add(a+.20,snap(),.6);[add(a+.28+i*.05,key(),.22) for i in range(6)]
add(c['hardly']+.05,breath(.8,0),.18);tin(c['hardly']+.10,.09)
a=c['without'];rush(a,c['goes'],.14,60,260);[beat(a+.15+i*.62,.55-.10*i) for i in range(3)];add(a+.3,whoosh(1.2,150,1900,0),.35);whump(c['goes']-.45,.5)
a=c['goes'];whump(a+.03,.4);s=c['sugar'];add(s-.05,whoosh(.35,300,2600),.45,.5);whump(s+.34,.85);tin(s+.36,.35,.3);add(s+.36,snap(),.7,.3)
a=c['med'];whump(a+.18,.65);[add(a+.22+i*.045,snap(),.3-.04*i,-.2+.12*i) for i in range(5)];add(a+.5,breath(.7,0),.14)
# empty, level
a=c['now'];rush(a,c['finds'],.04,60,220);tin(c['empty']-.05,.34);add(a+.1,breath(.6,1),.10)
a=c['finds'];rush(a+.05,c['bal']+.1,.16,250,1200);[add(a+.1+i*.085,key(),.32,.3-i*.05) for i in range(10)];whump(c['bal']+.14,.5);[add(c['bal']+.2+i*.05,snap(),.16-.03*i) for i in range(5)]
rattle(F.LOOP+.08,.16);add(F.LOOP+.08,whoosh(.34,300,2400),.30)
done('/home/claude/px/vid/acidbucket/mix.wav',((c['sto'],c['but']),(c['stays'],c['after']),(c['cling'],c['weak']),(c['vein'],c['withk'])))
