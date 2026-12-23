import sys;sys.dont_write_bytecode=True
import sndlib as L;L.load('emptystore','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;END=D-.42
for k in('still','think','room','your','iron','when','looks','then','stairs','now','flour','fills','great','open','bare','stop','keep','about','fill','ask','where','leak','cam','full'):cut(c[k])
cut(END)
def nz(d,l,h):return bp(rng.standard_normal(int(d*sr)),l,h)
def boom(t,g=.6):add(t,rev(thud(),.6,.6),g)
def rustle(t,g=.2,d=.4,p=0.,f=9):q=T(d);add(t,nz(d,1100,6500)*np.sin(np.pi*q/d)*(.45+.55*np.abs(np.sin(2*np.pi*f*q))),g,p)
def crust(t,g=.4,p=0.):          # a loaf set down on wood: soft knock and crackle
    q=T(.12);add(t,nz(.12,140,700)*np.exp(-q*38),g,p)
    for i in range(4):add(t+.01+.018*i*rng.random(),key(),g*.35,p)
def sackd(t,g=.5,p=0.):q=T(.28);add(t,nz(.28,80,520)*np.exp(-q*16),g,p);add(t+.03,nz(.35,1500,5200)*np.sin(np.pi*T(.35)/.35)**2,g*.16,p)
def pour(a,b,g=.2,p=0.):d=b-a;q=T(d);add(a,nz(d,1800,7000)*np.minimum(1,np.minimum(q*12,(d-q)*12))*(.8+.2*np.sin(2*np.pi*7*q)),g,p)
def fire(a,b,g=.12):
    d=b-a;q=T(d);add(a,nz(d,90,480)*np.minimum(1,np.minimum(q*5,(d-q)*5))*(.7+.3*np.sin(2*np.pi*5*q)),g*1.6)
    t=a
    while t<b:add(t,snap(),g*rng.uniform(.4,1.6),rng.uniform(-.6,.6));t+=rng.uniform(.03,.16)
def pip(t,g=.35,f=420):add(t,drop(f),g);add(t+.06,drop(f*.7),g*.5)
def step(t,g=.4,p=0.):q=T(.14);add(t,nz(.14,90,900)*np.exp(-q*34),g,p);add(t+.01,snap(),g*.4,p)
def breathe(t,d=.6,g=.14):q=T(d);add(t,nz(d,300,1700)*np.sin(np.pi*q/d)**1.4,g)
def creak(t,d=.5,g=.16):
    n=22
    for i in range(n):add(t+d*(i/n)**1.2,nz(.02,500+18*i,1700+40*i)*np.exp(-T(.02)*120),g*(.5+.5*rng.random()),.4)
def clank(t,g=.25,p=.3):q=T(.18);add(t,nz(.18,2600,6200)*np.exp(-q*28),g,p)
def cross_(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+d+.06,snap(),.8)
# desk
add(.02,whoosh(.2,300,2600),.4);boom(.20,1.1);add(.20,snap(),.8);rustle(.30,.12,.3,.3);b=c['so']+.05;add(b,whoosh(.42,250,2400,0),.42);q=T(.36);add(b+.04,nz(.36,500,3200)*np.sin(np.pi*q/.36),.22);add(b+.40,thud(),.6);add(b+.41,snap(),.4)
breathe(c['still']+.15,.5,.12)
# bakery
clank(c['think']+.12,.22,.5);clank(c['think']+.30,.12,.5);fire(c['think'],c['room'],.04);crust(c['shop']+.1,.3,-.3);crust(c['shop']+.5,.25,.2)
add(c['room']+.06,snap(),.6);add(c['room']+.07,key(),.7);sackd(c['room']+.3,.35,-.3);sackd(c['room']+.9,.25,.4)
add(c['your'],whoosh(.7,120,1500),.34);add(c['bread']-.12,whoosh(.42,600,5200),.4);crust(c['bread']+.25,.6)
pour(c['iron']+.05,c['when']-.05,.26)
# stores empty
for i in range(9):t=c['when']+.45+i*.17;add(t,whoosh(.2,500,3000,0),.26,-.4+.1*i);sackd(t+.12,.16,-.4+.1*i)
boom(c['empt']+.55,.7);clank(c['looks']+.1,.10,.5);crust(c['looks']+.35,.22)
# oven
fire(c['then'],c['stairs'],.14);q=T(.7);add(c['then']+.1,nz(.7,260,1500)*np.sin(np.pi*q/.7),.26);crust(c['small']-.05,.55,.3);add(c['small']+.05,whoosh(.25,900,5000),.2);boom(c['pale'],.35)
# stairs
for i in range(3):step(c['stairs']+.12+i*.27,.42,-.2+.2*i)
breathe(c['tired']+.25,.42,.26);breathe(c['tired']+.75,.45,.24)
# tablets
for i in range(4):t=c['now']+.42+i*.46;add(t,snap(),.75,-.2+.1*i);add(t+.01,nz(.05,2600,8000)*np.exp(-T(.05)*70),.5,-.2+.1*i);add(t+.05,whoosh(.26,900,5200),.22);rustle(t+.02,.14,.12,.5,20)
# straight into bread
pour(c['flour'],c['fills'],.24,-.6);fire(c['flour'],c['fills'],.10)
for i in range(3):crust(c['flour']+.25+i*.62,.42,.1)
for i in range(16):crust(c['fills']+.12+i*.040,.36,-.5+(i%4)*.25)
for i in range(4):step(c['great']+.06+i*.2,.42,-.2+.15*i)
# back door
clank(c['open']+.12,.18);creak(c['open']+.18,.6,.34);boom(c['bare']-.25,.4)
for d in(.05,.16,.55):add(c['bare']+d,snap(),.5,.1);add(c['bare']+d,nz(.05,2000,6000)*np.exp(-T(.05)*60),.2)
add(c['bare']+.2,whoosh(1.0,90,1400),.35)
# stop now
boom(c['stop']+.10,.55);pip(c['loss']+.18,.6,520)
for i in range(16):t=c['loss']+.28+i*.082;crust(t,.24,-.5+(i%5)*.25);crust(t+.38,.55,-.4+(i%4)*.25)
boom(c['emp2']+.5,.7);cross_(c['emp2']+.45)
for i in range(4):t=c['keep']+.12+i*.22;add(t,snap(),.7,-.2+.1*i);add(t+.01,nz(.05,2600,8000)*np.exp(-T(.05)*70),.45);
# three pages
st=(c['fill']-c['about'])/3
for m in range(3):
    for i in range(10):add(c['about']+m*st+i*st*.074,key(),.30,-.3+.06*i)
    if m<2:rustle(c['about']+m*st+st*.72,.55,.18,.1,16);add(c['about']+(m+1)*st,snap(),.4)
for i in range(9):sackd(c['fill']+.17+i*.075,.62,-.4+.1*(i%3)*4)
breathe(c['ask']+.2,.6,.12);boom(c['hes']+.15,.55)
pour(c['where'],c['leak'],.20,.2);q=T(.3);add(c['where'],nz(.3,300,2000)*np.exp(-q*10),.2)
# the leak
add(c['leak'],whoosh(.9,110,1500),.42)
for i in range(6):pip(c['leak']+.3+i*.40,.52,470-20*(i%3))
boom(c['first']+.05,.6)
# cameras
add(c['cam']+.1,beep(900,.05),.05);add(c['cam']+.4,servo(.95),.07,-.3);add(c['below']-.2,servo(.8),.07,.3)
for i in range(9):add(c['cam']+.5+i*.11,key(),.32,-.4)
for i in range(8):add(c['below']-.2+i*.09,key(),.32,.4)
# shop again
clank(c['full']+.1,.2,.5);crust(c['full']+.4,.3);clank(c['check']+.02,.15);creak(c['check']+.05,.4,.34);boom(c['check']+.42,.45);add(D-.2,whoosh(.2,300,2600),.36)
done('/home/claude/px/vid/emptystore/mix.wav',((c['your'],c['bread']),(c['leak'],c['full'])))
