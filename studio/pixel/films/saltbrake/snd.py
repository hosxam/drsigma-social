import math,sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/saltbrake']
import sndlib as L;L.load('saltbrake','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F;c=F.c;E_=F.DUR
for k in F.CUT:cut(c[k])
def bed(a,b,l,h,g,p=0.):n=max(10,int((b-a)*sr));z=np.arange(n)/sr;add(a,bp(rng.standard_normal(n),l,h)*np.clip(np.minimum(z*9,(n/sr-z)*9),0,1),g,p)
def squish(d=.3,f=300):t=T(d);return bp(rng.standard_normal(len(t)),f,f*4)*np.sin(np.pi*t/d)**2*(1+.6*np.sin(2*np.pi*31*t))
def grain():t=T(.05);return bp(rng.standard_normal(len(t)),3000,8500)*np.exp(-t*130)
def rustle(d=.22):t=T(d);return bp(rng.standard_normal(len(t)),1500,6500)*np.exp(-t*13)*(.4+.6*rng.random(len(t)))
def clang(t,g=.4,p=0.):
    x=T(.4);add(t,sum(np.sin(2*np.pi*f*x)*np.exp(-x*q) for f,q in((411,18),(1093,24),(1721,30)))/3+.6*bp(rng.standard_normal(len(x)),900,5000)*np.exp(-x*45),g,p)
def lub(t,g):x=T(.13);add(t,np.sin(2*np.pi*(72*x-60*x*x))*np.exp(-x*22),g);y=T(.09);add(t+.13,np.sin(2*np.pi*(96*y-80*y*y))*np.exp(-y*34),g*.7)
def drops(a,b,r,g,f=600):
    for t in np.arange(a,b,1/r):add(t+rng.uniform(0,.04),drop(f+50*rng.integers(0,8)),g,rng.uniform(-.7,.7))
def salt(a,b,r,g):
    for t in np.arange(a,b,1/r):add(t+rng.uniform(0,.03),grain(),g*rng.uniform(.6,1.2),rng.uniform(-.7,.7))
def rail(a,b,r,g):
    bed(a,b,90,420,g*.8)
    for t in np.arange(a,b,1/r):add(t,thud(),g*.7);add(t+.05,key(),g*.6,.2)
def squeal(t,d,g):x=T(d);n=rng.standard_normal(len(x));add(t,bp(n,1700,3600)*(.5+.5*np.sign(np.sin(2*np.pi*(70-40*x/d)*x)))*np.exp(-x*3.2/d),g)
def crackle(a,b,g):
    for t in np.arange(a,b,.085):add(t+rng.uniform(0,.05),snap(),g*rng.uniform(.4,1.),rng.uniform(-.6,.6));add(t,bp(rng.standard_normal(int(.05*sr)),2500,9000)*np.linspace(1,0,int(.05*sr)),g*.4,rng.uniform(-.6,.6))
# hook
add(.02,whoosh(.24,200,2600,0),.5);add(.24,thud(),1.);clang(.24,.45);add(.32,key(),.4)
bed(.3,c['back'],180,520,.05)
for t in np.arange(.9,c['fri'],.80):add(t,beep(780,.06),.05,.5)
add(c['tue'],rustle(),.6);add(c['tue']+.10,whoosh(.35,200,3000),.45);add(c['tue']+.42,snap(),.7);add(c['perf'],key(),.6);add(c['perf']+.16,snap(),.6)
add(c['fri'],rustle(),.6);add(c['fri']+.05,thud(),.6);add(c['cant']+.05,whoosh(.55,150,1400),.4);add(c['cant']+.62,thud(),.35);add(c['cant']+.72,whoosh(.45,150,1500),.3);add(c['cant']+1.16,thud(),.3)
add(c['what']+.2,breath(.8),.14)
# table
add(c['back']+.03,rustle(),.6);add(c['drink']+.05,drop(420),.3);drops(c['drink'],c['eat'],7,.14,480);clang(c['eat']+.25,.18,-.3);add(c['eat']+.5,key(),.3)
# water in
lub(c['blood']+.2,.4);lub(c['blood']+1.1,.4);drops(c['blood'],c['crept'],12,.15);bed(c['blood'],c['skull'],140,620,.14)
drops(c['crept'],c['skull'],18,.17,520);add(c['crept']+.2,squish(1.6,120),.55)
for i in range(3):add(c['skull']+.12+i*.36,thud(),.6);add(c['skull']+.12+i*.36,squish(.25,160),.3)
# salts out
salt(c['threw']+.1,c['clever'],20,.40);add(c['threw']+.3,whoosh(1.6,160,2000,0),.3);add(c['clever'],squish(.4,150),.4);add(c['clever']+.05,snap(),.4)
for i in range(4):add(c['undo']+i*.42,rustle(.16),.5,.3);salt(c['undo']+i*.42+.1,c['undo']+i*.42+.3,14,.22)
# drip and rush
for i in range(4):add(c['drip']+.1+i*.385,drop(700),.32) if c['drip']+.1+i*.385<c['morn'] else 0
salt(c['drip'],c['morn'],12,.2);salt(c['morn'],c['fol'],24,.34);lub(c['morn']+.3,.45);lub(c['morn']+1.1,.45);add(c['morn']+.9,thud(),.6);bed(c['morn'],c['stem'],150,640,.14)
drops(c['fol'],c['rush'],14,.2);add(c['rush'],whoosh(1.4,160,3200,0),.75);drops(c['rush'],c['shr'],26,.2,440)
add(c['shr'],squish(.6,210),.8);add(c['shr']+.2,rustle(.3),.6);add(c['shr']+.2,thud(),.7)
add(c['stem'],whoosh(.5,120,1500),.45);add(c['stem']+.38,snap(),.5)
for i in range(16):add(c['ins']+.10+i*.09,rustle(.14),.42,rng.uniform(-.6,.6));add(c['ins']+.16+i*.09,snap(),.18,rng.uniform(-.6,.6))
# the order
for j in range(4):
    t=c['order']+j*.24;add(t,whoosh(.45,700,4200),.16);t2=c['order']+(1+j*.3)/1.25
    if t2<c['never']:add(t2,thud(),.6);add(t2,key(),.4)
for i in range(4):add(c['never']+.05+i*.13,whoosh(.25,600,2500,0),.2,rng.uniform(-.5,.5))
add(c['never']+.62,thud(),.5);add(c['never']+.8,breath(.5),.12)
# drip wrong?
add(c['sowas']+.03,thud(),.6)
for d in(0,.16):add(c['no']+d-.02,whoosh(.16,900,6000),.5);add(c['no']+d+.06,snap(),.8)
crackle(c['seiz'],c['strong'],.5);bed(c['seiz'],c['strong'],60,220,.35)
add(c['strong'],whoosh(.3,300,2600,0),.4);add(c['strong']+.25,snap(),.4);add(c['now'],thud(),.7);salt(c['now'],c['small']+.1,30,.5);add(c['now'],whoosh(.4,500,5000),.4)
# push x3
for i,t in enumerate((c['small']+.10,c['small']+.85,c['up']-.05)):add(t,snap(),.6);salt(t,t+.15,30,.35);rail(t,t+.55,8,.55);add(t,breath(.35),.16,-.3);clang(t+.54,.16,.2);crackle(t,t+.3,.14*(1-i/3)) 
add(c['up']+.42,ting((1760,)),.05)
# brake
t=c['brake'];rail(t,t+.40,16,.5);clang(t+.42,.7);squeal(t+.42,.55,.55);add(t+.42,thud(),1.)
rail(c['ten'],c['ten']+.7,9,.4);squeal(c['ten']+.15,.6,.25);clang(c['ten']+.75,.3);add(c['ten']+.2,whoosh(.25,300,2400),.3)
drops(c['drk']+.05,c['drk']+.7,6,.16,480);clang(c['drk']+.92,.16,-.3)
add(c['eight']+.05,whoosh(.25,300,2400),.3);clang(c['eight']+.32,.28);rail(c['climb'],c['stop'],20,.75);add(c['climb'],whoosh(1.,200,4200),.6)
for i in range(4):add(c['climb']+.2+i*.22,beep(620,.09),.14)
for i in range(8):add(c['stop']+.10+i*.038,key(),.6)
add(c['stop']+.42,thud(),.9);clang(c['stop']+.42,.2)
for i in range(2):add(c['call']+.04+i*.16,bp(np.sign(np.sin(2*np.pi*24*T(.12)))*rng.standard_normal(len(T(.12))),900,2600),.22,.4)
bed(c['call'],c['mon'],300,900,.05)
rail(c['mon'],c['tues'],8,.55);add(c['mon']+.1,breath(.5),.2,-.3)
rail(c['tues'],c['tues']+.45,9,.45);squeal(c['tues']+.12,.6,.35);clang(c['tues']+.6,.45);add(c['tues']+.6,thud(),.7)
bed(c['loop'],E_-.05,180,520,.06);add(c['loop']+.05,rustle(),.4);add(E_-.26,whoosh(.26,200,2600,0),.35)
done('/home/claude/px/vid/saltbrake/mix.wav')
