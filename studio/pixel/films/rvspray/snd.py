import sndlib as L;L.load('rvspray','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
for k in(.98,'look','hit','only','now','opens','blood','empt','didnt','exact','wrong','bottom','move','ifr','fluid','fill','open','pain','same'):cut(k if isinstance(k,float) else c[k])
cut(c['hit']+.92)
def nz(d,l,h):return bp(rng.standard_normal(int(d*sr)),l,h)
def beat(t,g=.24,both=True):
    add(t,thud(),g)
    if both:add(t+.21,thud(),g*.55)
def beats(a,b,g=.24,g2=None,both=True):
    n=int(np.ceil(a*1.55))
    while n/1.55<b:q=n/1.55;k=(q-a)/(b-a);beat(q+.05,g+((g2 if g2 is not None else g)-g)*k,both);n+=1
def bub(t,g=.05,p=0.):add(t,drop(300+rng.random()*420),g,p)
def bubs(a,b,rate,g=.045):
    t=a
    while t<b:bub(t,g*(.6+.8*rng.random()),rng.uniform(-.6,.6));t+=(.5+rng.random())/rate
def pump(t,g=1.):
    """the click of the pump, then the hiss"""
    add(t-.03,snap(),.7*g,.3);add(t-.02,key(),.7*g,.3);d=.34;q=T(d);add(t,nz(d,2600,11000)*np.minimum(1,q*70)*np.exp(-q*9),.62*g,.1);add(t+.30,key(),.35*g,.3)
def gasp(t,g=.3):q=T(.4);add(t,nz(.4,700,4200)*(q/.4)**1.3*np.minimum(1,(.4-q)*30),g)
def out(t,d=.6,g=.12):q=T(d);add(t,nz(d,250,1400)*np.sin(np.pi*q/d)**1.4,g)
def rustle(t,g=.2,d=.4,p=0.):q=T(d);add(t,nz(d,900,5200)*np.sin(np.pi*q/d)*(.5+.5*np.abs(np.sin(2*np.pi*9*q))),g,p)
def crossout(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+d+.06,snap(),.8)
def pour(a,b,g=.16):d=b-a;q=T(d);add(a,nz(d,260,1300)*np.minimum(1,np.minimum(q*5,(d-q)*5))*(.75+.25*np.sin(2*np.pi*5*q)),g)
# hook
pump(.20,1.1);[add(.34+i*.16,beep(700-80*i,.08),.06,.3) for i in range(4)]
gasp(1.05,.34);rustle(1.35,.34,.7);add(1.42,whoosh(.85,180,1500,0),.34);add(2.22,rev(thud(),.6,.5),1.1);add(2.24,nz(.3,120,700)*np.exp(-T(.3)*14),.5);out(2.5,1.0,.13)
for q in(c['why']+.3,c['why']+.95):add(q,beep(620,.16),.05,.3)
add(c['look']-.45,whoosh(.5,220,3200),.36)
# the heart working
beats(c['look'],c['hit'],.34);bubs(c['look']+.4,c['hit'],8);add(c['look']+.35,nz(.5,400,2600)*np.hanning(int(.5*sr)),.20)
s=c['hit']+.34;add(s-.3,whoosh(.32,300,2600),.3);add(s,rev(thud(),.8,.7),1.2);add(s,nz(.4,90,520)*np.exp(-T(.4)*9),.7);add(s+.02,snap(),.6);add(s+.1,nz(.8,1500,6000)*np.exp(-T(.8)*5),.07)
beats(s+.5,c['now'],.20,.18,False);bubs(c['wall'],c['only'],5,.035)
pour(c['living']-.1,c['now']+.1,.17);bubs(c['only']+.2,c['now'],11,.06)
rustle(c['now']+.1,.12,.4,.4);pump(c['spr']+.02,1.1);add(c['spr']+.1,shimmer(.3),.05)
# veins relax
add(c['opens'],nz(1.4,120,620)*np.linspace(0,1,int(1.4*sr))**1.5*np.minimum(1,(1.4-T(1.4))*6),.34);add(c['wide']-.05,whoosh(.55,160,1500,0),.40);add(c['wide']+.38,rev(thud(),.5,.5),.5)
for i in range(9):add(c['opens']+.1+i*.05,key(),.16,rng.uniform(-.5,.5))
bubs(c['opens'],c['blood'],10)
pour(c['blood']-.05,c['nothing'],.22);add(c['blood']+.1,whoosh(1.,140,1300,0),.34);bubs(c['blood'],c['nothing'],16,.05);add(c['nothing']-.05,rev(thud(),.6,.6),.45);add(c['nothing']+.05,whoosh(.8,200,2000),.24);out(c['nothing']+.8,.7,.07)
# empty
d=1.05;q=T(d);add(c['empt']+.05,nz(d,300,1700)*np.exp(-q*2.2)*(.5+.5*np.sign(np.sin(2*np.pi*(7+10*q)*q))),.20);beats(c['empt'],c['press'],.17,.10,False);add(c['thenl']+.05,nz(.8,250,1500)*np.exp(-T(.8)*3)*(.5+.5*np.sign(np.sin(2*np.pi*(8+12*T(.8))*T(.8)))),.18)
for i in range(6):add(c['cliff']+i*.11,beep(760-90*i,.08),.07,.3)
add(c['cliff'],whoosh(.7,160,1800,0),.42);add(c['cliff']+.4,rev(thud(),.8,.7),1.0)
# not the spray's fault
add(c['didnt']+.05,thud(),.4);pump(c['didnt']+.2,.9);add(c['exact']+.05,whoosh(.6,160,1500,0),.32);bubs(c['exact'],c['wrong'],10,.05);add(c['wrong'],snap(),.4);crossout(c['wrong']+.62)
beats(c['wrong'],c['bottom'],.10,.10,False)
# look underneath, move the leads
add(c['bottom']+.05,whoosh(.95,200,1700),.32);add(c['bottom']+1.0,rev(thud(),.5,.5),.55);beats(c['bottom']+.3,c['move'],.22);add(c['lookr'],whoosh(.45,300,2400),.2,-.3)
for i,t in enumerate((.12,.20,.28,.36)):
    add(c['move']+t,nz(.10,1500,7000)*np.exp(-T(.1)*26),.45,.4-.1*i);add(c['move']+t+.05,whoosh(.45,400,3000),.10,.2);add(c['move']+t+.62,snap(),.55,-.4);add(c['move']+t+.63,thud(),.32,-.4)
add(c['move']+.80,key(),.5)
for q in np.arange(c['move']+1.0,c['ifr']-.05,1/1.5):add(q,beep(880,.06),.06)
add(c['check']+.35,rev(thud(),.4,.4),.35)
# two wrong drugs
beats(c['ifr'],c['nitr'],.14,.12,False)
for k in('nitr','water'):add(c[k],snap(),.45);rustle(c[k],.08,.14);crossout(c[k]+.50)
# fluid
for i in range(3):add(c['fluid']+.05+i/3.2,drop(620),.34);add(c['fluid']+.3+i/3.2,drop(420),.22)
pour(c['fill']-.1,c['open']+.1,.30);bubs(c['fill'],c['open'],20,.06);add(c['fill'],whoosh(.6,180,1700),.28);beats(c['fill'],c['open'],.2,.34)
a=c['open'];add(a+.02,nz(.36,1800,6500)*np.hanning(int(.36*sr)),.20);add(a+.36,servo(.4),.10);add(a+.42,nz(.4,150,900)*np.linspace(.2,1,int(.4*sr)),.40);add(a+.80,rev(thud(),.5,.5),.8);add(a+.78,snap(),.5);pour(a+.80,c['pain']+.05,.30);[add(a+.45+i*.12,beep(480+80*i,.07),.05,.3) for i in range(4)]
# again
gasp(c['pain']+.12,.26);rustle(c['pain']+.1,.14,.35);out(c['pain']+.55,.4,.12);rustle(c['same']+.05,.14,.3,.4);add(c['same']+.28,key(),.4,.4)
f=c['first'];add(f-.06,whoosh(.28,300,3600),.45,-.3);add(f+.18,rev(thud(),.4,.4),.9);add(f+.19,nz(.12,500,3000)*np.exp(-T(.12)*34),.6)
for q in np.arange(f+.35,D-.45,1/1.5):add(q,beep(880,.06),.06)
add(D-.46,whoosh(.42,260,2800,0),.3);rustle(D-.40,.12,.3,.4)
done('/home/claude/px/vid/rvspray/mix.wav',((c['only'],c['now']),(c['opens'],c['nothing']),(c['fill'],c['pain'])))
