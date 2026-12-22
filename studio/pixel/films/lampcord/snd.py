import sndlib as L;L.load('lampcord','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;LOOP=D-.40
for k in('pain','threw','what','ov','like','vess','cyst','morn','veins','drain','soon','app','but','preg','us','flow','only','call','key','cord','fin'):cut(c[k])
cut(LOOP)
nzz=lambda d:rng.standard_normal(int(d*sr))
def beat(t,g=.2):add(t,thud(),g);add(t+.17,thud(),g*.55)
def bub(t,g=.05,p=0.):add(t,drop(340+rng.random()*420),g,p)
def cloth(t,d=.3,g=.3,p=0.):add(t,bp(nzz(d),600,4200)*np.hanning(int(d*sr)),g,p)
def squish(t,g=.3,p=0.):n=int(.22*sr);add(t,bp(nzz(.22),180,1100)*np.exp(-np.arange(n)/sr*16),g,p);add(t+.02,drop(230),g*.35,p)
def creak(t,d=.4,g=.2,p=0.):
    x=T(d);f=70+45*x/d;add(t,bp(np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))*np.exp(-((np.cumsum(f)/sr%1))*6),400,2600)*np.hanning(len(x)),g,p)
def rush(a,b,g=.3,l=180,h=1500):
    d=b-a;x=bp(nzz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*5,(d-k)*6))*(.7+.3*np.sin(2*np.pi*1.7*k)),g)
def clink(t,g=.6,p=0.):                                    # metal on china: noisy, short, no pitch to hum
    x=T(.12);add(t,bp(nzz(.12),3200,9000)*np.exp(-x*60),g,p);add(t,(np.sin(2*np.pi*3170*x)+.7*np.sin(2*np.pi*4730*x)+.5*np.sin(2*np.pi*6890*x))*np.exp(-x*48),g*.22,p)
def clack(t,g=.8,p=0.):add(t,snap(),g,p);add(t,thud(),g*.6,p)
def crossout(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+d+.06,snap(),.8)
def room(a,b,g=.03):d=b-a;add(a,bp(nzz(d),200,1800)*np.minimum(1,np.minimum(T(d)*4,(d-T(d))*4)),g)
# breakfast
room(0,2.6,.035);add(0,whoosh(.22,700,4500),.45,.3)
for d,g in((.0,1.),(.285,.6),(.57,.32),(.80,.18)):clink(.22+d,g,.15)
add(.22,thud(),.7);cloth(.78,.55,.35)
z=c['pain'];cloth(z+.05,.4,.45);add(z+.30,thud(),1.0);add(z+.31,breath(.35),.35);creak(z+.1,.6,.10,.4);beat(z+.5,.5);beat(z+.95,.5)
z=c['threw'];rush(z,c['what']+.1,.30,900,6500);squish(z+.18,.55);squish(z+.42,.40);cloth(z+.05,.3,.3)
add(c['what']+.12,breath(.45),.32);beat(c['what']+.15,.4);add(c['inn'],whoosh(.75,120,1500),.55);beat(c['inn']+.25,.5)
# on a stalk, on a cord
[bub(c['ov']+.1+i*.17,.06,rng.uniform(-.6,.6)) for i in range(8)];creak(c['ov']+.35,.5,.16)
for i in range(3):creak(c['like']+.10+i*.42,.32,.24,(-.3,.3)[i%2])
rush(c['vess'],c['cyst'],.24,150,900);[beat(t,.32) for t in np.arange(c['vess']+.1,c['cyst']-.2,.84)]
[squish(c['cyst']+.08+i*.14,.18+.05*i) for i in range(5)];z=c['heavy'];add(z+.10,thud(),1.0);creak(z+.05,.45,.45)
# it swings round
creak(c['morn']+.15,.45,.22,-.3);creak(c['morn']+.6,.4,.22,.3);add(c['sw']-.05,whoosh(.55,150,2200),.6,-.2)
for k in(c['once'],c['twice']):add(k-.14,whoosh(.46,250,3600),.75);creak(k,.45,.60);add(k+.33,thud(),.8);add(k+.27,key(),.7,.6);squish(k+.3,.35)
for i in range(4):creak(c['veins']-.02+i*.13,.22,.30,(-.4,.4)[i%2])
z=c['close'];[squish(z+.02+i*.13,.5-.08*i,(-.5,.4)[i%2]) for i in range(3)];add(z+.32,thud(),.7);creak(z+.1,.4,.35)
for t in np.arange(c['art'],c['dark'],.42):beat(t,.55);squish(t+.04,.16)
rush(c['art'],c['drain'],.22,200,1300);clack(c['drain']+.1,.55,-.4);clack(c['drain']+.22,.55,.4)
creak(c['swell']+.05,.5,.35);creak(c['swell']+.6,.6,.48);[bub(c['swell']+.1+i*.14,.07,rng.uniform(-.5,.5)) for i in range(8)]
add(c['dark']+.02,rev(thud(),.6,.5),.8);add(c['dark'],bp(nzz(.9),60,420)*np.hanning(int(.9*sr)),.6)
for i,(d,g) in enumerate(((.08,.5),(.55,.36),(1.08,.2))):beat(c['soon']+d,g)
creak(c['soon']+.1,.6,.45);add(c['either']+.06,thud(),1.0);add(c['either']+.06,snap(),.5)
# appendix, and how the pain came
squish(c['app']+.08,.45);[bub(c['app']+.3+i*.2,.06,.4) for i in range(6)]
clack(c['but']+.03,.35);n=1.8;add(c['but']+.12,bp(nzz(n),1400,5200)*np.linspace(.25,1,int(n*sr))*(.6+.4*np.sin(2*np.pi*9*T(n))),.16);[add(t,key(),.30) for t in np.arange(c['but']+.2,c['this1']-.1,.16)]
clack(c['this1']+.14,.5);add(c['this1']+.3,whoosh(.62,300,5000),.35);z=c['slap'];add(z,snap(),1.6);add(z,bp(nzz(.09),1200,8000)*np.exp(-T(.09)*45),1.3);add(z,thud(),1.0);crossout(z+.08)
# tests
z=c['preg'];add(z,whoosh(.25,500,3500),.35);clack(z+.25,.8);clack(z+.47,.35,.2);add(z+.35,bp(nzz(.9),1500,5000)*np.hanning(int(.9*sr)),.08)
add(c['us'],bp(nzz(c['flow']-c['us']),90,340),.13);clack(c['us']+.05,.45);[add(t,bp(nzz(.13),260,1500)*np.hanning(int(.13*sr)),.55) for t in np.arange(c['still']-.25,c['flow']-.15,.36)]
clack(c['fine']+.03,.5);crossout(c['clear'])
rush(c['flow'],c['only'],.20,150,900);[beat(t,.34) for t in np.arange(c['flow']+.1,c['only']-.2,.7)];creak(c['flow']+.3,.5,.25)
# look inside, call, turn it back
add(c['only']+.02,whoosh(.6,200,2600),.4);clack(c['only']+.62,.4);room(c['only'],c['call'],.03)
z=c['call'];[add(z+i*.028,snap(),.30) for i in range(5)];clack(z+.13,1.0);add(z+.15,whoosh(.25,400,3000),.35);[add(z+.42+i*.09,key(),.55,.3) for i in range(7)]
room(c['key'],c['cord'],.035);z=c['key'];add(z+.05,bp(nzz(.55),2500,7500)*np.hanning(int(.55*sr)),.16);clink(z+.62,.35,-.5);clink(z+.70,.35,.5)
z=c['turn'];add(z-.05,whoosh(.7,200,2400),.50);creak(z,.35,.42);creak(z+.32,.32,.28);squish(z+.62,.45);clink(c['leave']+.3,.25,.4)
for i,t in enumerate(np.arange(c['leave']+.15,c['cord']-.15,.62)):beat(t,.16+.08*i)
rush(c['leave']+.05,c['cord'],.20,160,1100);[bub(c['rec']+.05+i*.11,.07,rng.uniform(-.5,.5)) for i in range(8)]
room(c['cord'],D,.035);creak(c['cord']+.1,.45,.26,-.2);creak(c['cord']+.65,.4,.14,.2)
clink(c['fin']+.15,.4,.2);clink(c['fin']+.55,.22,.2);cloth(c['fin']+.3,.4,.2);add(LOOP+.12,whoosh(.27,700,4500),.35)
done('/home/claude/px/vid/lampcord/mix.wav',[(c['ov'],c['like']),(c['vess'],c['app']),(c['flow'],c['only'])])
