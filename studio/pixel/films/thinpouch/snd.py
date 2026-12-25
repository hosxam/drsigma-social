import os;os.chdir('/home/claude/px')
import sndlib as L;L.load('thinpouch','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;BACK=c['alarm']+.52
for k in('feel','age','hurt','up','years','weak','art','pour','canc','but','often','most','dont','go','first','steady','cam','still','ct','nop','pipe'):cut(c[k])
cut(BACK)
nz=lambda d,l,h:bp(rng.standard_normal(int(d*sr)),l,h)
han=lambda d:np.hanning(int(d*sr))
def boom(t,g=.6):add(t,rev(thud(),.6,.6),g)
def bub(t,g=.06,p=0.,f=300):add(t,drop(f+rng.random()*300),g,p)
def squish(t,g=.2,d=.35,p=0.):q=T(d);add(t,nz(d,160,1100)*np.sin(np.pi*q/d)**.7*(.4+.6*np.abs(np.sin(2*np.pi*(11-8*q)*q))),g,p)
def rustle(t,g=.2,d=.4,p=0.,f=9):q=T(d);add(t,nz(d,1100,6500)*np.sin(np.pi*q/d)*(.45+.55*np.abs(np.sin(2*np.pi*f*q))),g,p)
def creak(t,d=.4,g=.12,f0=34):k=T(d);ph=np.cumsum(f0*(1+.9*k/d))/sr;add(t,bp(((ph%1)<.10)*1.,300,1900)*np.sin(np.pi*k/d),g*3)
def pour(a,b,g=.2,l=260,h=3600,rate=14):
    d=b-a;n=int(d*sr);x=nz(d,l,h);m=np.interp(np.arange(n),np.arange(0,n+900,900),.55+.45*rng.random(len(np.arange(0,n+900,900))));k=np.arange(n)/sr;add(a,x[:n]*m*np.minimum(1,np.minimum(k*9,(d-k)*9)),g)
    for i in range(int(d*rate)):bub(a+rng.random()*d,g*.35,rng.uniform(-.5,.5),260)
def crossout(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+d+.06,snap(),.8)
def beat(t,g=.3):add(t,thud(),g);add(t+.17,thud(),g*.6)
# the bowl turns
add(.06,drop(240),.8);boom(.11,.8);pour(.10,c['feel'],.26);add(.05,whoosh(.4,200,2400),.4)
for k in np.arange(c['feel']+.1,c['age'],.86):add(k,breath(.7),.10)
rustle(c['feel']+.86,.22,.35);[add(c['feel']+.2+i*.5,key(),.3,-.3) for i in range(2)];add(c['where']+.02,whoosh(.7,180,1800),.22)
add(c['age']+.55,breath(.8),.14);boom(c['age']+.05,.35)
# the needle twitches, stays
add(c['hurt'],thud(),.5)
for i in range(3):t0=c['hurt']+i*.62;add(t0+.05,snap(),.55);add(t0+.10,key(),.4);add(t0+.18,key(),.25)
boom(c['hurt']+.45,.35)
# up
add(c['up']+.05,servo(.4),.07);add(c['up']+.25,whoosh(1.4,140,2200),.42);[add(c['up']+.3+i*.075,key(),.13+.006*i) for i in range(19)];boom(c['large']+.05,.35)
creak(c['years']+.1,.7,.12,22);squish(c['small']-.2,.26,1.4)
for i in range(12):bub(c['small']-.2+i*.115,.22,rng.uniform(-.5,.5),200)
# the wall
boom(c['weak']+.04,.4)
for i in range(3):add(c['weak']+.17+i*.70,snap(),.4);add(c['weak']+.19+i*.70,whoosh(.18,500,3000),.14)
for k in np.arange(c['weak']+.2,c['one'],.72):beat(k,.20)
add(c['thr'],whoosh(.4,200,2200),.24)
squish(c['art']+.05,.34,1.7);[creak(c['art']+.3+i*.40,.38,.14+.02*i,24+5*i) for i in range(5)]
[creak(c['one']-.35+i*.22,.24,.16+.05*i,34+9*i) for i in range(5)]
add(c['way'],nz(.12,900,7500)*np.exp(-T(.12)*42),.9);boom(c['way']+.01,1.1);add(c['way'],snap(),.8)
pour(c['way']+.03,c['pour'],.24);add(c['strai'],whoosh(.5,140,1700),.35);boom(c['strai']+.18,.45)
for k in(c['noth']+.10,c['inf']+.05):add(k+.05,thud(),.4);add(k+.13,snap(),.6);add(k+.21,snap(),.6)
pour(c['pour']-.05,c['canc'],.34,200,4200,22)
# cancer?
boom(c['canc']+.05,.6);add(c['canc']+.05,breath(.6),.14);crossout(c['look']+.30)
pour(c['but'],c['often'],.20)
for k in(c['sud'],c['hea'],c['pl']):add(k+.04,thud(),.45);add(k+.12,snap(),.5);add(k+.18,whoosh(.14,900,5200),.3)
for i in range(7):add(c['often']+.25+i*.09,snap(),.35,rng.uniform(-.4,.4));add(c['often']+.26+i*.09,drop(420),.10)
boom(c['div']+.02,1.0);add(c['div']+.02,whoosh(.2,300,3000),.4)
# it seals
pour(c['most'],c['most']+.62,.16);squish(c['most']+.25,.30,.6);add(c['most']+.85,drop(210),.4);boom(c['most']+.88,.3);bub(c['most']+1.15,.12)
boom(c['dont']+.05,.8);[add(c['dont']+.2+i*.45,key(),.3,-.3) for i in range(2)]
# hospital
add(c['go']+.03,servo(.45),.12);add(c['go']+.03,whoosh(.45,300,2600),.3);[add(c['go']+.08+i*.30,thud(),.38,-.1+.2*(i%2)) for i in range(4)];add(c['go'],nz(1.1,120,700)*han(1.1),.10)
for k,p in((c['first'],-.3),(c['bl'],.3)):add(k-.04,whoosh(.3,200,2200),.35,p);add(k+.24,snap(),.7,p);rustle(k+.24,.18,.3,p)
for i in range(4):bub(c['first']+.45+i*.38,.16,-.3,520)
for i in range(3):bub(c['bl']+.4+i*.38,.14,.3,400)
# the two roads
add(c['steady']+.06,thud(),.5);add(c['steady']+.08,snap(),.6);[add(c['steady']+.08+i*.40,beep(700,.05),.07) for i in range(2)]
add(c['cam'],servo(.85),.08);add(c['cam']+.05,whoosh(.8,160,1700),.28);[bub(c['cam']+.1+i*.13,.07) for i in range(6)];pour(c['cam'],c['still'],.07)
add(c['still']+.06,thud(),.6);add(c['still']+.08,snap(),.6)
for i,k in enumerate((.08,.45,.78,1.08,1.35,1.60,1.82)):add(c['still']+k,beep(700-30*i,.05),.08);add(c['still']+k,thud(),.24)
d=c['find']-c['ct']+.2;q=T(d);add(c['ct'],nz(d,140,900)*np.sin(np.pi*q/d)**.5*(.7+.3*np.sin(2*np.pi*7*q)),.34);add(c['ct'],servo(d),.08);add(c['ct']+.1,whoosh(.65,500,5200),.3);boom(c['find']+.02,.6);add(c['find']+.05,snap(),.6);bub(c['find']+.15,.25)
# the clip
pour(c['nop'],c['nop']+.52,.20);add(c['nop']+.12,servo(.34),.10);add(c['nop']+.50,snap(),1.0);add(c['nop']+.52,nz(.06,1800,7000)*np.exp(-T(.06)*90),.7);boom(c['nop']+.52,.7);bub(c['nop']+.85,.12)
# a bell that says nothing
add(c['pipe']+.05,thud(),.6);add(c['pipe']+.07,snap(),.6);[add(c['pipe']+.35+i*.11,key(),.30) for i in range(3)]
bub(BACK+.12,.20);bub(BACK+.55,.14);add(BACK+.1,nz(.9,300,1400)*han(.9),.05)
done('/home/claude/px/vid/thinpouch/mix.wav',((c['weak'],c['canc']),(c['but'],c['often']),(c['most'],c['dont']),(c['cam'],c['still']),(c['nop'],c['pipe'])))
