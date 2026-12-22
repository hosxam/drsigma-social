import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('floorhole','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;LOOP=D-.50
for k in('why','she','stiff','ache','inf','few','name','safe','wake','eye','skull','hole','tap','low','slide','wait','d1','d2','d3','d4','d5','scan','treat','blood','abx','no','never'):cut(c[k])
cut(LOOP)
nz=lambda d,l,h:bp(rng.standard_normal(int(d*sr)),l,h)
def squish(t,g=.3,p=0.):add(t,nz(.24,170,1100)*np.exp(-T(.24)*14),g,p);add(t+.02,drop(210),g*.3,p)
def drips(a,b,rate=1.55*5,g=.10,p=-.4):
    q=a
    while q<b:add(q,drop(620+rng.random()*380),g*(.7+.6*rng.random()),p);q+=1/rate*(.8+.4*rng.random())
def bubs(a,b,rate,g=.05):
    q=a
    while q<b:add(q,drop(300+rng.random()*420),g*(.6+.8*rng.random()),rng.uniform(-.6,.6));q+=(.5+rng.random())/rate
def rush(a,b,g=.3,l=180,h=1500):d=b-a;q=T(d);add(a,nz(d,l,h)*np.minimum(1,np.minimum(q*5,(d-q)*6))*(.75+.25*np.sin(2*np.pi*1.7*q)),g)
def groan(a,d,g=.4):q=T(d);x=nz(d,60,420)*np.minimum(1,q*4)*np.minimum(1,(d-q)*8);add(a,rev(x*(.6+.4*np.sin(2*np.pi*(11+6*q)*q)),.5,.4),g)
def crossout(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+d+.06,snap(),.8)
def cloth(t,d=.3,g=.25,p=0.):add(t,nz(d,600,4200)*np.hanning(int(d*sr)),g,p)
def tapturn(t,p=-.4):
    for i in range(4):add(t+i*.05,snap(),.30+.06*i,p)
    add(t+.2,thud(),.35,p)
def hearts(a,b,g=.2,rr=.62):
    for q in np.arange(a,b,rr):add(q,thud(),g);add(q+.2,thud(),g*.5)
# hook
add(.0,whoosh(.32,500,5200),.42,-.4);add(.30,snap(),1.0,-.3);add(.31,squish and nz(.10,900,4200)*np.exp(-T(.1)*40),.4,-.3);add(.40,rev(thud(),.6,.6),1.2);groan(.38,.6,.7);squish(.42,.6);drips(.5,c['why'],7,.12);hearts(.95,c['why']-.1,.20)
add(c['why'],whoosh(.6,200,2600),.42);add(c['why']+.7,rev(thud(),.7,.7),.8)
# her
hearts(c['she']+.1,c['stiff']-.2,.24,.52);add(c['she']+.25,breath(.8),.16)
cloth(c['stiff'],.3,.35);add(c['stiff']+.30,snap(),.6);add(c['stiff']+.30,thud(),.6);add(c['stiff']+.36,nz(.18,200,900)*np.exp(-T(.18)*20),.4)
for q in np.arange(c['ache']+.12,c['inf']-.1,.375):add(q,thud(),.42);add(q,nz(.2,120,500)*np.hanning(int(.2*sr)),.2)
# fluid
bubs(c['inf']+.05,c['runs'],16,.06);rush(c['inf']+.1,c['runs'],.14,200,900);add(c['inf']+.9,whoosh(.5,250,2200),.25)
rush(c['runs'],c['few']-.02,.42,220,1900);bubs(c['runs'],c['few'],14,.05)
add(c['few']+.05,whoosh(.4,500,4600),.32,-.4);add(c['few']+.42,snap(),.8,-.2);tapturn(c['few']+.52);drips(c['few']+.75,c['name'],7,.14)
drips(c['name'],c['safe'],3.2,.30,-.2);add(c['name']+.12,whoosh(.35,400,3000),.25,.4);add(c['name']+.42,snap(),.5,.4);bubs(c['name']+.3,c['safe'],9,.04)
add(c['safe'],whoosh(.45,220,2400),.3);drips(c['safe']+.3,c['wake'],5,.08);add(c['safe']+.92,snap(),.6);add(c['safe']+1.0,snap(),.7)
add(c['wake']+.15,breath(.75),.26);[add(c['wake']+.3+i*.31,nz(.06,900,4500)*np.exp(-T(.06)*60),.35,(-1)**i*.5) for i in range(2)]
cloth(c['eye']+.15,.4,.30,-.4);add(c['eye']+.55,thud(),.55);add(c['eye']+.55,snap(),.4)
# the box
q=c['box']-.33
for i in range(8):add(q+i*.06,snap(),.16+.03*i,-.5+.13*i)
add(c['box']+.17,rev(thud(),.6,.5),.9);add(c['box']+.17,nz(.12,1200,5200)*np.exp(-T(.12)*30),.35)
groan(c['swell'],1.55,.65);[squish(c['swell']+.1+i*.22,.12+.04*i,rng.uniform(-.4,.4)) for i in range(7)]
for i in range(7):add(c['swell']+.15+i*.17,key(),.35,.5)
add(c['hole']+.02,whoosh(.5,150,1500),.35);rush(c['hole'],c['tap'],.14,90,420);add(c['floor'],rev(thud(),.8,.8),.6);add(c['tap']-.3,whoosh(.4,200,2600),.4)
tapturn(c['tap']+.32);drips(c['tap']+.55,c['low'],8,.22);rush(c['tap']+.6,c['low'],.16,900,4200)
for i in range(9):add(c['low']+.27+i*.085,snap(),.40-.02*i,.4)
rush(c['low']+.2,c['high'],.26,200,1500);drips(c['low'],c['high'],6,.06)
for i in range(4):add(c['high']+.05+i*.25,rev(thud(),.3,.3),.6)
# the slide
groan(c['slide']+.05,1.5,1.0);rush(c['slide']+.1,c['into']+.1,.28,90,700);[squish(c['slide']+.2+i*.19,.2+.04*i,rng.uniform(-.4,.4)) for i in range(7)]
add(c['into']+.08,rev(thud(),.8,.8),1.3);squish(c['into']+.10,.8);add(c['into']+.12,snap(),.5)
add(c['brth']+.02,breath(.55),.30);add(c['brth']+.62,breath(.45),.16);add(c['brth']+1.1,breath(.35),.06)
# rule
add(c['wait']+.02,thud(),.5);crossout(c['nw']-.02);add(c['nw']+.02,whoosh(.35,400,4200,0),.30,-.4)
for k in('d1','d2','d3','d4','d5'):add(c[k]+.02,rev(thud(),.3,.3),.75);add(c[k]+.02,nz(.07,900,4200)*np.exp(-T(.07)*50),.4)
add(c['d1']+.2,breath(.6),.2);cloth(c['d2']+.05,.3,.25,-.4)
for i in range(16):add(c['d3']+.06+i*.055,nz(.03,1800,8500)*np.exp(-T(.03)*130),.55*rng.uniform(.5,1.1),rng.uniform(-.6,.6))
add(c['d3']+.08,zap()*.6,.3);cloth(c['d4']+.15,.5,.36,-.4);add(c['d4']+.62,thud(),.45,-.4);bubs(c['d5'],c['scan'],24,.07);add(c['d5']+.25,shimmer(.4),.05)
a=c['scan'];d=c['treat']-a-.05;q=T(d);add(a+.02,nz(d,240,1200)*np.minimum(1,np.minimum(q*5,(d-q)*5))*(.7+.3*np.sin(2*np.pi*9*q)),.22);[add(a+.1+i*.14,key(),.3,(-1)**i*.5) for i in range(7)]
a=c['treat'];[add(a+.03+i*.05,snap(),.35) for i in range(4)];add(a+.32,whoosh(.4,300,2600),.4);add(a+.72,rev(thud(),.4,.4),.8);[add(q,key(),.32,.6) for q in np.arange(a+.1,c['no'],.25)]
add(c['blood'],nz(.05,900,5000)*np.exp(-T(.05)*60),.6);rush(c['blood']+.03,c['abx']+.05,.34,400,2600);bubs(c['blood'],c['abx'],16,.09)
drips(c['abx']+.1,c['no'],3.1,.24,0);add(c['hour']+.02,rev(snap(),.3,.4),.9);add(c['hour']+.05,thud(),.5)
add(c['no']+.05,thud(),.4);crossout(c['skip']);add(c['skip']+.2,whoosh(.3,300,3000),.4,.4);add(c['skip']+.47,thud(),.6);add(c['skip']+.5,snap(),.5)
add(c['never']+.05,shimmer(.5),.03,-.4);add(c['was']-.05,whoosh(.6,180,2400),.42);groan(c['was']+.3,1.1,.6);hearts(c['was']+.5,LOOP-.3,.32,.5)
add(LOOP-.42,whoosh(.5,400,3800,0),.42);add(LOOP+.08,whoosh(.4,500,5200),.25,-.4)
done('/home/claude/px/vid/floorhole/mix.wav',((c['inf'],c['few']),(c['skull'],c['hole']),(c['slide'],c['wait'])))
