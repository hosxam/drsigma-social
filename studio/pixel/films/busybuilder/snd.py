import sys,math;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('busybuilder','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;LOOP=D-.42
for k in('she','wear','go','here','years','but','crowd','vil','if_','pgn','after','bleed','same','now'):cut(c[k])
cut(LOOP);nz=lambda d:rng.standard_normal(int(d*sr))
def cloth(t,d=.3,g=.3,p=0.):add(t,bp(nz(d),600,4200)*np.hanning(int(d*sr)),g,p)
def brick(t,g=.3,p=0.):add(t,thud(),g,p);add(t+.004,bp(nz(.05),500,2400)*np.exp(-np.arange(int(.05*sr))/sr*80),g*1.1,p)
def bub(t,g=.06,p=0.):add(t,drop(340+rng.random()*420),g,p)
def bubs(a,b,n,g=.05):[bub(a+(b-a)*i/n+rng.uniform(0,.05),g*rng.uniform(.6,1.2),rng.uniform(-.5,.5)) for i in range(n)]
def rush(a,b,g=.3,l=180,h=1500):
    d=b-a;x=bp(nz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*7,(d-k)*6)),g)
def row(a,b,g=.26,l2r=1):
    n=11
    for i in range(n):brick(a+(b-a)*(i+.6)/n,g*rng.uniform(.7,1.1),l2r*(-.5+i/n))
def steps(a,b,g=.22,p0=0.,p1=0.):
    n=max(2,int((b-a)/.31))
    for i in range(n):add(a+(b-a)*i/n,thud(),g,lp(p0,p1,i/n));cloth(a+(b-a)*i/n,.12,g*.5,lp(p0,p1,i/n))
def paper(t,g=.35):add(t,bp(nz(.16),1500,7000)*np.hanning(int(.16*sr)),g);add(t+.12,thud(),g*.6)
def rumble(a,b,g0,g1):d=b-a;x=bp(nz(d),38,130);k=np.linspace(0,1,len(x));add(a,x*(g0+(g1-g0)*k**1.5)*np.minimum(1,(1-k)*12),1.)
lp=lambda a,b,k:a+(b-a)*k
# the patch
cloth(.0,.26,.5,.2);add(.27,thud(),.85);add(.275,snap(),.9);brick(.38,.55,.5);rush(.30,1.15,.34,900,6000);cloth(.95,.45,.3);brick(1.14,.35,.5);brick(1.9,.35,.5);add(c['how']+.1,breath(.6),.16)
bubs(c['ran']+.35,c['wear']-.2,16,.10);add(c['ran']+.3,whoosh(1.1,150,1600,0),.16);bubs(c['wear']+.1,c['go'],10,.08);rush(c['go'],c['lin'],.10,200,900);bubs(c['go'],c['lin'],7,.05);add(c['lin'],whoosh(.8,120,1300),.28)
# the site
steps(c['here']+.05,c['builds']-.25,.30,-.6,-.2);row(c['builds']+.05,c['builds']+.8);row(c['l2']-.45,c['l2']+.3)
paper(c['years']+.1);row(c['years']+.1,c['years']+1.7,.2);row(c['years']+1.8,c['stop']-.15,.2);[paper(c['years']+.55*i,.16) for i in range(1,6)]
steps(c['second'],c['second']+1.2,.26,.8,.4);cloth(c['stop']-.12,.2,.5,.4);add(c['stop']+.03,thud(),1.);add(c['stop']+.03,snap(),.6)
rush(c['then']+.1,c['but']-.15,.36,300,2600);[brick(c['then']+.2+i*.075,.15,rng.uniform(-.4,.6)) for i in range(18)]
add(c['but']+.05,whoosh(.3,300,2600),.3);add(c['but']+.2,thud(),.4);bubs(c['but']+.3,c['nob'],12,.07);row(c['but']+.3,c['but']+1.3,.24);row(c['nob'],c['nob']+1.1,.24,-1)
_a=c['month'];_b=c['crowd']
for i in range(7):row(_a+(_b-_a)*i/7,_a+(_b-_a)*(i+1)/7,.15+.02*i,(-1)**i)
[paper(_a+.27*i,.14) for i in range(7)];rumble(_a,_b,.05,.35)
# under the lens
add(c['crowd']+.05,key(),.5);add(c['crowd']+.1,snap(),.4);bubs(c['crowd']+.3,c['str'],8,.05);rumble(c['str'],c['vil']-.05,.10,.55);[add(t,bp(nz(.10),300,1700)*np.hanning(int(.10*sr)),.4,rng.uniform(-.4,.4)) for t in np.arange(c['str']+.05,c['vil']-.2,.21)]
add(c['vil']+.08,thud(),.45);cloth(c['vil']+.05,.16,.3);[add(c['isnt']+.02+j*.16,bp(nz(.12),900,5200)*np.hanning(int(.12*sr)),.65) for j in(0,1)];add(c['send'],whoosh(.45,150,1400),.24)
bubs(c['if_'],c['part'],7,.06);bubs(c['part'],c['pgn'],12,.09);rush(c['part'],c['pgn'],.18,250,1800)
cloth(c['pgn']+.1,.3,.45,.4);add(c['pgn']+.4,thud(),.5);paper(c['two']);[add(c['two']+.1+.65*i/14,key(),.34) for i in range(14)];[add(c['every']+.02+.33*i/14,key(),.34) for i in range(14)]
add(c['after']+.35,rev(whoosh(.6,200,2200,0),.4,.3),.34);add(c['alone']-.1,whoosh(.4,150,1300),.26);add(c['alone']+.3,thud(),.4);cloth(c['nol'],.35,.42);add(c['noth']+.05,breath(.5),.18);bubs(c['alone']+.3,c['bleed'],8,.04)
paper(c['bleed']+.05,.5);add(c['bleed']+.55,drop(300),.34);add(c['bleed']+.56,thud(),.25);add(c['chk'],whoosh(.25,500,3000),.26);add(c['chk']+.25,snap(),.5);add(c['chk']+.25,ting((1180,)),.05)
cloth(c['same']-.02,.26,.4,.2);add(c['same']+.24,thud(),.65);add(c['same']+.245,snap(),.7);steps(c['now'],c['now']+.7,.28,.8,.4);cloth(c['boss']-.03,.2,.45,.4);add(c['boss']+.16,thud(),.7);rush(LOOP,D-.03,.2,300,1800)
done('/home/claude/px/vid/busybuilder/mix.wav',[(c['go'],c['here'])])
