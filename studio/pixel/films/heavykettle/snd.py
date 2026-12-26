import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('heavykettle','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;U=rng.uniform;BACK=c['lid2']+1.30
for k in('why','her','stair','hair','big','unfit','but','kn','raised','paint','dmg','meas','tog','stop','lung','canc','ster','end','lid2'):cut(c[k])
cut(BACK)
# the small noise makers are the ones of kettleclock/snd.py
_s=open('/home/claude/px/vid/kettleclock/snd.py').read();exec(_s[_s.index('def nz('):_s.index('def bells(')]);exec(_s[_s.index('def under('):_s.index('def stuck(')])
def gas(a,b,g=.06):add(a,room(b-a,500,2600),g)
def clank(t,g=1.):add(t,rev(thud(),.5,.4),1.0*g);add(t,nz(.16,900,5200,26),.85*g);add(t+.05,nz(.10,1800,6800,44),.4*g);add(t+.02,nz(.12,200,900,30),.7*g)
def slosh(t,g=.5):
    add(t,swish(.35,300,1800),g*.7,.2)
    for i in range(9):add(t+.08+U(0,.4),bub(U(280,620)),g*.45*U(.5,1),U(0,.5))
def rattle(a,b,g=.3):
    for x in np.arange(a,b,.055):add(x,nz(.04,1500,5200,110),g*U(.5,1),U(-.2,.2))
# hook
gas(0,c['why'],.10);rattle(.0,.34,.42);add(0,creak(.32,.04),.4);clank(.36,1.25);slosh(.38,.7);rattle(.66,1.15,.3);add(.66,creak(.4,.05),.45);clank(1.19,.5)
add(c['why']+.12,whoosh(.4,300,2400),.35);add(c['why']+.55,tick(),.6);add(c['why']+1.15,swish(.4,500,2600),.28);add(c['her']+.2,breath(.6),.16)
# stairs, brush
under(c['stair'],c['big'],.06);add(c['stair']+.05,creak(.5,.05),.42);add(c['stair']+.60,rev(thud(),.3,.25),.55);add(c['stair']+.78,creak(.35,.05),.4);add(c['stair']+1.08,rev(thud(),.3,.25),.7)
for i in range(5):add(c['hair']+.12+i*.15,swish(.13,1500,6000),.22,-.3)
f=c['arms']+.62;add(c['arms'],creak(.5,.05),.4);add(f-.12,swish(.35,250,1500),.4);add(f+.52,nz(.10,500,3200,40),.9,-.2);add(f+.52,thud(),.6);add(f+.66,nz(.07,700,3600,60),.45,-.1)
# muscles
under(c['big'],c['unfit'],.14,60,260);add(c['big'],swish(.8,200,1400),.25)
for k,p in(('shl',-.3),('hips',.3)):add(c[k],rev(thud(),.4,.3),.7,p);add(c[k],squelch(.25),.35,p)
for i in range(4):add(c['both']+.07*i,tick(),.7,(-.5,.5)[i%2])
add(c['unfit']+.05,snap(),.55);add(c['but']+.1,swish(.4,300,2000),.25);add(c['purple'],swish(.35,400,2400),.3);add(c['puffy']+.05,squelch(.35),.4);add(c['puffy'],whoosh(.4,200,1800),.3)
# knuckles
add(c['kn']+.1,swish(.3,500,2500),.3);add(c['raised'],whoosh(.3,200,2000),.35)
for i in range(4):add(c['raised']+.1+i*.13,squelch(.10),.34,U(-.4,.4))
for i in range(9):add(c['right']+.06*i,tick(),.62,U(-.5,.5))
add(c['paint']+.04,snap(),.5)
for x in(.72,.88):add(c['paint']+x,whoosh(.16,900,6000),.42);add(c['paint']+x+.08,snap(),.85)
# under the skin
add(c['go']+.35,whoosh(.6,100,2200),.6);under(c['go']+.5,c['meas'],.24,60,260)
for x in np.arange(c['go']+.7,c['leak'],.80):add(x,thud(),.36);add(x+.16,thud(),.22)
for i in range(13):x=c['immune']+.25+i*.17;add(x,squelch(.12),.30,U(-.6,.6));add(x+.05,snap(),.20,U(-.6,.6))
for x in np.arange(c['small'],c['dmg'],.22):add(x,nz(.09,2600,8000,40),.12,U(-.6,.6))
add(c['skin']+.05,whoosh(.4,120,1400),.35,0);add(c['skin']+.3,rev(thud(),.5,.35),.5);add(c['mus']+.05,whoosh(.4,120,1400),.35);add(c['mus']+.4,rev(thud(),.5,.35),.6)
for i in range(7):add(c['dmg']+.2+i*.17,crunch(.16),.42*U(.7,1.1),U(-.5,.5))
for i in range(26):add(c['leak']+i*.088,bub(U(320,760)),.24*U(.5,1),U(-.6,.6))
gt=[c['leak']+i*(c['meas']+1.1-c['leak'])/16 for i in range(16)]
for i,x in enumerate(gt):add(x,tick(),.40,.3)
add(c['meas']+.1,swish(.8,400,2400),.35)
for i in range(14):add(c['meas']+.15+i*.06,bub(260+i*20),.24*U(.6,1))
# one disease
add(c['tog']+.02,whoosh(.35,150,1900),.4);add(c['thats']+.12,rev(thud(),.5,.4),1.15);add(c['thats']+.12,nz(.10,250,1800,40),.6);under(c['tog'],c['stop'],.10)
# the checks
under(c['stop'],c['ster'],.12,70,380)
for k in('ask','lung','canc'):add(c[k],key(),.8);add(c[k]+.03,snap(),.3)
add(c['ask']+.2,swish(.6,250,900),.3);add(c['ask']+.92,squelch(.2),.6);add(c['ask']+.96,rev(thud(),.3,.25),.6)
for x in(1.1,1.32):add(c['ask']+x,nz(.12,250,1600,28),.45)
add(c['lung']+.1,breath(.8),.40);add(c['canc']+.05,swish(.9,300,1500),.28);add(c['some']+.40,rev(thud(),.6,.45),.95);add(c['some']+.45,tick(),.6)
# medicines
for k in('ster','sec'):
    add(c[k]+.20,rev(thud(),.3,.25),.8);add(c[k]+.21,nz(.10,900,4200,40),.6)
    for i in range(6):add(c[k]+.24+i*.035,nz(.03,2200,7000,150),.35*U(.5,1))
    for i in range(2):add(c[k]+.62+i*.12,nz(.05,1200,5200,90),.5)
for i in range(10):add(c['ster']+.7+i*.16,tick(),.28,.3)
# kettle again
a=c['end'];gas(a,c['lid2'],.10);rattle(a+.3,a+1.05,.32);add(a+.3,creak(.6,.05),.42);clank(a+1.1,.8);slosh(a+1.12,.45);add(c['lid2']+.1,swish(.6,300,1600),.25)
gas(BACK,D-.02,.10);rattle(BACK+.1,D-.03,.36);add(BACK+.08,creak(.6,.045),.42)
done('/home/claude/px/vid/heavykettle/mix.wav',((c['go']+.6,c['meas']),(c['stop'],c['ster'])))
