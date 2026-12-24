import sndlib as L;L.load('oldscar','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;LOOP=D-.12
for k in('why','op','forgot','inside','slide','now','above','cramp','vom','lax','knot','old','hern','think','rest','tube','empty','fluids','ct','free','but','stays','band','surg','end'):cut(c[k])
nzz=lambda d:rng.standard_normal(int(d*sr))
def cloth(t,d=.3,g=.3,p=0.):add(t,bp(nzz(d),600,4200)*np.hanning(int(d*sr)),g,p)
def squish(t,g=.3,p=0.):n=int(.22*sr);add(t,bp(nzz(.22),180,1100)*np.exp(-np.arange(n)/sr*16),g,p);add(t+.02,drop(230),g*.35,p)
def bub(t,g=.05,p=0.):add(t,drop(300+rng.random()*420),g,p)
def gasp(t,d=.36,g=.24,p=-.1):add(t,breath(d),g,p)
def strain(t,g=.3):
    x=bp(nzz(.42),500,2600)*np.sin(np.pi*np.linspace(0,1,int(.42*sr)))**.7*(1+.5*np.sign(np.sin(2*np.pi*27*T(.42))));add(t,x*.7,g,-.1)
def twang(t,g=.6,f=92.):
    """a tight fibre let go: dull buzz that dies quickly, no note held"""
    k=T(.42);x=np.sin(2*np.pi*f*k*(1-.12*k))*np.exp(-k*11)+.5*np.sin(2*np.pi*f*2.76*k)*np.exp(-k*19)+.25*np.sin(2*np.pi*f*5.4*k)*np.exp(-k*34);add(t,x,g);add(t,snap(),g*1.1);add(t+.005,thud(),g*.7)
def creak(a,b,g=.2):
    d=b-a;k=T(d);x=bp(nzz(d),300,1500)*(np.sin(2*np.pi*(14+16*k/d)*k)>.55);add(a,x*np.linspace(.4,1,len(x)),g)
def gurgle(a,b,g=.2):
    for t in np.arange(a,b,.10):bub(t+.03*rng.random(),g*(.4+.6*rng.random()),rng.uniform(-.5,.5))
    d=b-a;add(a,bp(nzz(d),90,480)*(.6+.4*np.sin(2*np.pi*3.1*T(d)))*np.hanning(int(d*sr)),g*1.4)
# hook
cloth(0,.30,.6);twang(.30,.95);squish(.36,.45);cloth(.38,.4,.35,.3);gurgle(.6,c['why'],.16)
strain(c['why']+.88,.42);cloth(c['why']+.45,.3,.3);strain(c['why']+1.35,.3)
# healed, forgotten
[add(c['op']+.10+j*.09,snap(),.18,-.3+.05*j) for j in range(12)];[add(c['healed']+.05+j*.045,key(),.22,-.3+.04*j) for j in range(16)];cloth(c['forgot']+.1,.5,.18)
# down through the layers
add(c['inside']+.05,whoosh(1.3,140,1700),.5);[squish(c['inside']+.25+j*.30,.24) for j in range(4)];creak(c['some']+.05,c['taut']-.1,.26)
twang(c['taut']+.12,.75,78.);[add(c['never']+d_,snap(),.35,s) for d_,s in((.02,-.2),(.14,.2))];creak(c['never']+.2,c['slide']-.1,.12)
# years slide past
n=0
for j in range(20):add(c['slide']+.15+(c['ton']-c['slide']-.35)*j/19,key(),.42,.4)
for t in np.arange(c['slide']+.1,c['ton'],.476):squish(t,.24,.3*(-1)**n);n+=1
squish(c['loop']+.10,.4);creak(c['loop']+.25,c['under'],.3);twang(c['under'],1.);squish(c['under']+.03,.6)
gurgle(c['now']+.15,c['above'],.2);add(c['now']+.1,whoosh(.6,180,1600),.3)
# pipe
gurgle(c['above']+.1,c['below'],.30);add(c['swell'],bp(nzz(1.1),60,300)*np.hanning(int(1.1*sr)),.5);creak(c['swell']+.1,c['below'],.2)
add(c['below']+.05,whoosh(.45,200,1400),.3);add(c['below']+.45,bp(nzz(.7),140,520)*np.linspace(1,0,int(.7*sr))**1.6,.25)
for a in(c['muscle']+.02,c['door']-.02):add(a,bp(nzz(.7),80,520)*np.linspace(0,1,int(.7*sr))**1.5,.6);squish(a+.25,.35);add(a+.64,thud(),.95);squish(a+.65,.5);creak(a+.66,a+.86,.3)
# cramp
for p_ in(c['cramp']+.36,c['comes']+.30):strain(p_,.5);cloth(p_-.05,.3,.35);gurgle(p_,p_+.4,.16)
gasp(c['goes']+.10,.5,.24);add(c['vom']+.12,snap(),.3,-.3);strain(c['vom']+.32,.5);squish(c['vom']+.50,.4,-.3);cloth(c['vom']+.05,.3,.3)
# laxative
cloth(c['lax']+.02,.35,.35,.4);add(c['lax']+.42,thud(),.7);add(c['lax']+.43,snap(),.4);[add(c['lax']+.45+j*.03,key(),.18) for j in range(5)]
for d_ in(0,.16):add(c['dont']+d_,whoosh(.16,900,6000),.45);add(c['dont']+d_+.06,snap(),.8)
add(c['knot'],bp(nzz(.62),200,1100)*np.linspace(.2,1,int(.62*sr)),.5);add(c['knot']+.66,thud(),1.);creak(c['knot']+.62,c['old']-.05,.45)
cloth(c['old']+.05,.4,.25)
for i in(0,1):add(c['hern']+.12+i*.16,snap(),.4,-.3+.6*i);add(c['hern']+.24+i*.16,key(),.6,-.3+.6*i)
twang(c['think']+.06,.7)
# care
add(c['rest']+.04,snap(),.35)
for d_ in(0,.16):add(c['rest']+.16+d_,whoosh(.16,900,6000),.4);add(c['rest']+.22+d_,snap(),.7)
d=.55;add(c['tube']+.05,bp(nzz(d),900,3800)*np.hanning(int(d*sr)),.30);gurgle(c['empty']+.25,c['fluids'],.34);add(c['empty']+.1,whoosh(1.1,160,1300),.28)
for t in np.arange(c['fluids']+.1,c['ct'],.26):add(t,drop(520),.35,.1)
d=c['free']-c['ct'];k=T(d);add(c['ct'],bp(nzz(d),200,800)*(.6+.4*np.sign(np.sin(2*np.pi*9*k)))*np.minimum(1,np.minimum(k,d-k)*8),.30);[add(c['ct']+.05+j*.11,key(),.4) for j in range(5)];add(c['ct']+.62,snap(),.5)
creak(c['free']+.05,c['slips'],.25);squish(c['slips']+.05,.55);twang(c['slips']+.38,.85,84.);gurgle(c['slips']+.4,c['but'],.24)
# the pain stays
for p_ in(c['but']+.15,c['but']+.85):strain(p_,.45);cloth(p_,.3,.3)
d=c['surg']-c['stays'];k=T(d);add(c['stays'],bp(nzz(d),60,260)*np.minimum(1,np.minimum(k*4,(d-k)*8))*(.75+.25*np.sin(2*np.pi*11*k)),.62);strain(c['stays']+.08,.5);strain(c['stays']+.55,.4)
creak(c['band']+.05,c['surg']-.1,.42)
for j,t in enumerate(np.cumsum([0,.34,.40,.48])):add(c['band']+.08+t,thud(),.8*(1-.22*j))
add(c['surg']+.06,thud(),.6);add(c['surg']+.07,snap(),.6);d=c['end']-c['surg'];add(c['surg']+.1,bp(nzz(d-.1),110,420)*np.hanning(int((d-.1)*sr)),.3);add(c['ton2']+.05,snap(),.35)
cloth(c['end']+.02,.9,.32);twang(c['waited']+.05,.5,78.);cloth(LOOP-.30,.3,.2)
done('/home/claude/px/vid/oldscar/mix.wav',((c['inside'],c['cramp']),(c['think'],c['rest']),(c['free'],c['but']),(c['band'],c['surg'])))
