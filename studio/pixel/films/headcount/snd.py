import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('headcount','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;LOOP=D-.42;U=rng.uniform
for k in('why','never','nobaby','wild','two','now','after','stay','may','see','each','so','left','reach','test','look','gtn','low','kids','keep','empty','num'):cut(c[k])
cut(LOOP);cut(c['bunch']+.1);cut(c['mole']-.02);cut(c['reach']+.62)
nzz=lambda d:rng.standard_normal(int(d*sr))
def bub(t,g=.06,p=0.):add(t,drop(320+rng.random()*460),g,p)
def squish(t,g=.3,p=0.):n=int(.22*sr);add(t,bp(nzz(.22),180,1100)*np.exp(-np.arange(n)/sr*16),g,p);add(t+.02,drop(230),g*.35,p)
def cloth(t,d=.3,g=.3,p=0.):add(t,bp(nzz(d),600,4200)*np.hanning(int(d*sr)),g,p)
def rush(a,b,g=.3,l=180,h=1500):
    d=b-a;x=bp(nzz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*5,(d-k)*6))*(.7+.3*np.sin(2*np.pi*1.7*k)),g)
def scratch(a,b,g=.10,p=.3):
    """pen on paper: dry, uneven hiss"""
    d=b-a;x=bp(nzz(d),1800,5200);k=np.arange(len(x))/sr;w=np.interp(k,np.arange(0,d+.1,.03),rng.uniform(.25,1,len(np.arange(0,d+.1,.03))));add(a,x*w*np.minimum(1,np.minimum(k*12,(d-k)*12)),g,p)
def paperfeed(a,b,g=.16,st=.09):
    for t in np.arange(a,b,st):add(t,key(),g,U(-.3,.3))
def clack(t,g=.8,p=0.):add(t,snap(),g,p);add(t,thud(),g*.6,p)
def scanhum(a,b,g=.12):add(a,bp(nzz(b-a),90,320),g)
# hook: the pen snaps up
paperfeed(.02,.28);clack(.30,1.0,.3);add(.29,whoosh(.16,900,6000),.5,.3);scratch(.30,c['why'],.15);paperfeed(.4,c['why'],.12);scanhum(0,c['why'])
add(c['womb']+.05,whoosh(.4,250,2200),.35)
paperfeed(c['why'],c['never'],.10);scratch(c['why'],c['never'],.09);cloth(c['why']+.5,.3,.18,.3)
# rewind
for i,t in enumerate(np.arange(c['never']+.02,c['never']+.60,.032)):add(t,key(),.42,-.3+.02*i)
add(c['never'],whoosh(.6,400,5000),.45);squish(c['never']+.66,.3)
[bub(c['never']+.7+i*.12,.06,U(-.6,.6)) for i in range(8)];add(c['nobaby']+.05,thud(),.4)
[bub(t,.10,U(-.7,.7)) for t in np.arange(c['just']-.05,c['wild'],.05)]
[(bub(t,.14,U(-.7,.7)),squish(t,.10,U(-.5,.5))) for t in np.arange(c['wild'],c['bunch']+.1,.065)]
cloth(c['bunch']+.1,.35,.30);[add(c['bunch']+.15+i*.09,snap(),.16,U(-.5,.5)) for i in range(4)];add(c['mole'],thud(),.6)
# suction
a,b=c['two'],c['now'];add(a,whoosh(.35,300,2600),.4);x=bp(nzz(b-a-.2),500,2600);add(a+.2,x*np.hanning(len(x))**.5,.24);[bub(t,.13,U(-.3,.3)) for t in np.arange(a+.35,b-.15,.045)]
# digging
rush(c['now'],c['after'],.18,160,900)
for i in range(5):squish(c['now']+.12+i*.13,.26,-.6+.3*i)
[squish(t,.22,U(-.6,.6)) for t in np.arange(c['dig'],c['find']+.7,.10)];[cloth(t,.12,.16,U(-.5,.5)) for t in np.arange(c['dig'],c['find']+.6,.13)]
add(c['find']+.35,thud(),.5);rush(c['find']+.2,c['after'],.30,120,700);[add(c['norm']+.12+i*.055,snap(),.26,-.6+.11*i) for i in range(12)];add(c['norm']+.1,thud(),.5)
add(c['after'],whoosh(.7,200,1500),.25);[bub(c['after']+.25+i*.13,.12,-.3) for i in range(3)];squish(c['stay']+.1,.3)
[squish(t,.30,U(-.4,.4)) for t in np.arange(c['may'],c['see']-.1,.09)];add(c['may']+.62,snap(),1.);add(c['may']+.62,thud(),.9);rush(c['may']+.6,c['see'],.32,120,800)
# scan, lens, hormone
scanhum(c['see'],c['each'],.14);add(c['see']+.25,whoosh(.6,300,2400),.28,-.2);[bub(c['see']+.85+i*.1,.13,-.2) for i in range(3)]
squish(c['each']+.05,.4);[bub(t,.09,U(.0,.8)) for t in np.arange(c['each']+.05,c['so']-.1,.07)]
# head count: one click a head, then the pen follows
t0,t1=c['so']+.20,c['fall']-.30
for i in range(10):t=t0+(t1-t0)*(i+1)/10;clack(t,.55,-.6+.12*i)
scratch(c['so']+.2,c['left'],.11,.4);paperfeed(c['so'],c['left'],.08,.11)
[add(c['fall']+.15+i*.18,drop(260-i*20),.28,.4-.15*i) for i in range(6)];[add(c['stuck']+.1+i*.40,thud(),.45) for i in range(3)]
[squish(t,.36,U(-.6,.6)) for t in np.arange(c['climb']+.05,c['left']-.1,.17)];add(c['climb'],whoosh(1.4,200,3000),.25)
# wrong idea
cloth(c['left']+.03,.2,.4)
for d in(0,.16):add(c['no']+d,whoosh(.16,900,6000),.45);add(c['no']+d+.06,snap(),.8)
squish(c['reach']+.1,.5);rush(c['reach'],c['test'],.38,140,900)
for k,p in(('lungs',0),('liver',-.2),('brain',.1)):add(c[k],thud(),.8,p);bub(c[k]+.08,.16,p);bub(c[k]+.17,.12,p)
# test, look, name, treat
scanhum(c['test'],c['look'],.14);clack(c['test']+1.05,.9);tt=c['look'];add(tt,servo(c['gtn']-tt),.10);[add(tt+.12+i*.27,key(),.4) for i in range(3)]
clack(c['gtn']+.06,.9);add(c['gtn']+.06,rev(thud(),.5,.4),.5)
add(c['low'],whoosh(.3,300,2500),.4);clack(c['low']+.26,.5);[add(t,drop(520),.24) for t in np.arange(c['low']+.4,c['kids'],1/2.4)]
[add(c['one']+.35+(c['kids']-c['one']-.62)*i/10,drop(300-i*10),.18,.4) for i in range(10)]
cloth(c['kids']+.1,.5,.20);add(c['kids'],bp(nzz(1.4),1500,5000)*np.hanning(int(1.4*sr)),.03);breath_=breath(.6);add(c['kids']+.7,breath_,.10)
[clack(c['keep']+.45+.2*i,.45,-.5+.15*i) for i in range(5)];paperfeed(c['keep'],c['empty'],.08,.12)
cloth(c['empty']+.1,.4,.35);add(c['isnt']+.05,snap(),1.);cloth(c['isnt']+.06,.4,.6);add(c['isnt']+.05,thud(),.6)
[clack(c['num']+.05+.17*(i+1),.5,-.5+.16*i) for i in range(6)];scratch(c['num'],D-.05,.07);paperfeed(c['num'],D-.05,.08,.11);clack(c['num']+1.1,.7,.3);cloth(c['num']+1.15,.7,.25,.3)
done('/home/claude/px/vid/headcount/mix.wav',[(c['dig'],c['after']),(c['may'],c['see']),(c['reach'],c['test'])])
