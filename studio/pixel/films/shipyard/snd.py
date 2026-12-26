import sndlib as L;L.load('shipyard','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;END=D-.62
for k in('why','back','dust','some','where','cell','years','drive','lungs','thin','that','stop','smoke','fluid','dont','count'):cut(c[k])
cut(c['way']+.1);cut(END)
_wh=whoosh
def whoosh(d=.4,l=300,h=3500,up=1):
    if h>1300:return _wh(d,l,h,up)
    q=T(d);return bp(rng.standard_normal(len(q)),l,h)*np.sin(np.pi*q/d)**2
def nb(d,l,h):t=T(d);return bp(rng.standard_normal(len(t)),l,h)
def env(d,a=6,b=6):q=T(d);return np.minimum(1,np.minimum(q*a,(d-q)*b))
def click(t,g=.8,p=0.):add(t,nb(.03,1800,7000)*np.exp(-T(.03)*170),g,p);add(t+.004,thud(),g*.45,p)
def clank(t,g=.4,p=0.):
    q=T(.5);add(t,(sum(np.sin(2*np.pi*f*q)*np.exp(-q*k) for f,k in((317,16),(823,22),(1391,30),(2237,40)))/4+.6*nb(.5,900,5000)*np.exp(-q*60)),g,p)
def room(a,b,g=.10,l=90,h=420):d=b-a;q=T(d);add(a,nb(d,l,h)*env(d,4,4)*(.6+.4*np.sin(2*np.pi*.8*q)),g*2)
def slash(t):add(t,whoosh(.16,900,6000),.40);add(t+.06,snap(),.7);add(t+.20,snap(),.6)
def pop(t,g=.5,p=0.):q=T(.09);add(t,np.sin(2*np.pi*(260*q+2600*q*q))*np.exp(-q*40)*np.minimum(1,q*500),g,p)
def door(t,g=1.):add(t,rev(thud(),.4,.45),1.5*g);add(t,nb(.16,120,900)*np.exp(-T(.16)*28),1.1*g);click(t+.01,.8*g);clank(t+.02,.18*g)
def rope(t,g=.3,p=0.):d=.28;q=T(d);add(t,nb(d,400,2600)*np.sin(np.pi*q/d)*(.4+.6*np.abs(np.sin(2*np.pi*19*q))),g,p)
def gasp(t,g=.4):add(t,breath(.34,1),g);add(t+.42,breath(.40,0),g*.6)
def waves(a,b,g=.10):
    d=b-a;q=T(d);add(a,nb(d,300,2200)*env(d,3,3)*(.35+.65*np.sin(np.pi*q/1.9)**2),g)
# quay
waves(0,c['back'],.12);add(0,whoosh(.17,300,2500),.5);door(.17);add(.30,whoosh(1.2,60,420),1.0);gasp(.42,.55);gasp(1.32,.5)
for k in range(3):gasp(c['why']+.05+k*.86,.55)
# below deck
a=c['back'];room(a,c['dust'],.22,60,300)
for i in range(11):click(a+.05+i*.055,.30,-.3+.05*i)
for i in range(5):rope(c['wrap']+i*.36,.34,-.3+.15*i)
for d in(.3,1.5,2.3):clank(a+d,.22,.6 if d<1 else -.5)
for j in range(9):add(c['dust']+.2+j*.21,nb(.10,3500,9000)*np.exp(-T(.10)*36),.12+.02*j,rng.uniform(-.7,.7))
add(c['dust']+.2,whoosh(1.3,500,5000),.30)
add(c['some']+.05,whoosh(1.0,200,3200),.55);add(c['way']+.1,whoosh(.5,300,5200),.7);add(c['some']+.1,breath(1.2,1),.35)
for d in(.16,.30,.44,.55,.60):add(c['where']+d,nb(.05,1500,7000)*np.exp(-T(.05)*80),.55,rng.uniform(-.5,.5));add(c['where']+d,thud(),.45)
# the cell
def squish(t,g=.4,d=.3):q=T(d);add(t,nb(d,150,1100)*np.sin(np.pi*q/d)**2*(.6+.4*np.sin(2*np.pi*13*q)),g)
room(c['where'],c['years'],.12);squish(c['cell']+.1,.8,.8);squish(c['swal'],1.1,.5);squish(c['swal']+.4,.7,.4)
for i in range(6):rope(c['cant']+.05+i*.12,.22)
click(c['long']+.1,.6)
for j in range(3):q=T(.5);add(c['calls']+.05+j*.22,nb(.5,500,2600)*np.sin(np.pi*q/.5)*np.exp(-q*4),.55-.08*j);pop(c['calls']+.05+j*.22,.35)
for i,d in enumerate((0,.35,.7)):squish(c['help']+d,.5,.3)
t=c['scar']
while t<c['drive']-.2:
    g=.36 if (c['scar']<t<c['scar']+.6 or c['lit1']<t<c['lit1']+.7 or t>c['lit2']) else .14;rope(t,g,rng.uniform(-.5,.5));t+=.17
t=c['years']
while t<c['lit2']+.5:add(t,snap(),.24,.4);t+=.125
for k in('scar','lit1','lit2'):add(c[k]+.1,rev(thud(),.4,.4),.7)
# taxi
d=c['lungs']-c['drive'];q=T(d);add(c['drive'],nb(d,70,340)*env(d,6,8)*(.8+.2*np.sin(2*np.pi*24*q)),.75);add(c['drive']+.1,whoosh(1.1,300,2600),.45);waves(c['lungs'],c['thin'],.16);add(c['lungs']+.05,rev(thud(),.6,.6),.9);clank(c['lungs']+.05,.30)
slash(c['never']+.50)
# stiff
room(c['thin'],c['that'],.12);rope(c['stiff'],.6);rope(c['stiff']+.15,.5);add(c['stiff']+.05,thud(),.7)
for i in range(7):add(c['oxy']+.1+i*.22,drop(420+20*i),.16,rng.uniform(-.5,.5))
add(c['that']+.1,rev(thud(),.6,.6),1.1);add(c['that']+.25,snap(),.6)
for j in range(6):click(c['nomed']+.36+j*.17,.6,.4 if j%2 else -.4)
add(c['stop']+.05,nb(.7,2200,8000)*np.exp(-T(.7)*4),.30);slash(c['stop']+.42)
click(c['smoke']+.12,.6,-.4);click(c['smoke']+.50,.6,.4);add(c['mult'],rev(thud(),.6,.6),1.2);slash(c['mult']-.02);add(c['mult'],whoosh(.7,90,1500),.6)
d=1.0;q=T(d);add(c['fluid']+.15,nb(d,180,900)*env(d,4,4)*(.6+.4*np.sin(2*np.pi*5*q)),.6)
for i in range(6):add(c['fluid']+.25+i*.14,drop(330+30*rng.random()),.18)
add(c['rule']-.05,whoosh(.3,400,4000),.4);add(c['rule']+.25,rev(thud(),.4,.4),.8)
# pegs
add(c['dont']+.1,whoosh(.5,200,2000),.25);slash(c['what']+.44);add(c['ask']+.1,whoosh(.6,250,3000),.45);add(c['every']+.35,nb(.3,300,1500)*np.sin(np.pi*T(.3)/.3),.2);add(c['ever'],whoosh(.4,250,3000),.4);clank(c['ever']+.25,.35)
for j in range(7):add(c['ever']+.25+j*.1,nb(.08,3500,9000)*np.exp(-T(.08)*40),.12,rng.uniform(-.5,.5))
# fingers
waves(c['count'],D,.12)
for k in(c['count']+.20,c['count']+.70,c['yard']-.02):add(k-.08,whoosh(.14,500,4000),.25);snapg=.8;add(k,snap(),snapg);add(k,thud(),.4)
add(c['there'],whoosh(1.3,60,460),1.0);add(c['yard']+.1,rev(thud(),.8,.7),1.3);clank(c['yard']+.12,.3)
done('/home/claude/px/vid/shipyard/mix.wav',[(c['where'],c['drive']),(c['thin'],c['that'])])
