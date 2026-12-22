import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/smokealarm']
import sndlib as L;L.load('smokealarm','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;U=rng.uniform
for k in('lips','tests','so','house','smoke','fire','alarm','loud','adr','races','sweats','shakes','fast','co2','ting','tight','not_','real','panic','first','attack','thy','like','clear','one','cbt','talk','teach','daily','end','looks','nofire'):cut(c[k])
nz=lambda d:rng.standard_normal(int(d*sr))
def fit(a,b):n=min(len(a),len(b));return a[:n]*b[:n]
def noise_(d,l,h,a=30):t=T(d);return bp(nz(d),l,h)*np.exp(-t*a)
def chirp():      # one electronic chirp of a detector: rough and noisy, one pitch, no tune
    t=T(.085);x=np.sign(np.sin(2*np.pi*3050*t))*.45+np.sin(2*np.pi*3050*t)*.4+.25*bp(nz(.085),2500,6000);return bp(x,1800,7000)*np.minimum(1,np.minimum(t,.085-t)*500)
def cloth(d=.4,h=2600):t=T(d);return fit(bp(nz(d),350,h),np.sin(np.pi*t/d)*(.6+.4*np.sin(2*np.pi*13*t)))
def tock():t=T(.10);return noise_(.10,500,1900,60)+.5*np.sin(2*np.pi*240*t)*np.exp(-t*55)
def pill():t=T(.07);return noise_(.07,1400,4200,95)+.5*np.sin(2*np.pi*(620-2400*t)*t)*np.exp(-t*70)
def zit():t=T(.06);return fit(bp(nz(.06),2200,9000),np.exp(-t*55)*np.sign(np.sin(2*np.pi*120*t)))
def fireb(d):t=T(d);return bp(nz(d),120,900)*(.7+.3*np.sin(2*np.pi*3.1*t))*np.minimum(1,t*6)
def crackle(a,b,rate=26,g=.10):
    for i in range(int((b-a)*rate)):add(U(a,b),noise_(.03,1500,8000,160),g*U(.3,1),U(-.6,.6))
# every pulse of the shared clock: chirp on the ceiling, thump in the chest
P=np.interp(np.arange(0,D,.002),F._T,F._P);b0=F.T0*2.25;ts=[np.interp(k+b0,P,np.arange(0,D,.002)) for k in range(int(P[-1]-b0)+1)]
al=lambda t:(t<c['lips'] and .15) or (c['lips']<=t<c['tests'] and .06) or (c['so']<=t<c['house'] and .10) or (c['goes']<=t<c['loud'] and .24) or (c['loud']<=t<c['brain'] and .27) or (c['brain']<=t<c['adr'] and .11) or (c['again']<=t<c['real'] and .13) or (c['real']<=t<c['panic'] and .11) or (c['one']<=t<c['cbt'] and .12) or (c['teach']<=t<c['stay'] and .13) or (c['stay']<=t<c['daily'] and .06) or (c['end']<=t<c['looks'] and .15) or (c['looks']<=t<c['nofire'] and .09) or (c['nofire']<=t<c['nofire']+.5 and .04) or 0
hb=lambda t:0 if c['house']<=t<c['brain'] or c['first']<=t<c['attack'] or c['clear']<=t<c['one'] or c['daily']<=t<c['end'] or t>c['nofire']+.9 else .95 if c['races']<=t<c['sweats'] else .30 if c['cbt']<=t<c['teach'] else .5
for t in ts:
    a=al(t)
    if a:add(t,chirp(),a,.25);add(t+.12,chirp(),a*.85,.25);add(t,rev(chirp(),.4,.5),a*.25,-.2)
    h=hb(t)
    if h:add(t+.01,thud(),h);add(t+.16,thud(),h*.5)
# hook
add(.09,snap(),.8);add(.10,whoosh(.30,500,5000),.55);add(.16,cloth(.45,3600),.75);add(.40,breath(.40),.42);add(.44,tock(),.35)
for t in np.arange(.9,c['lips'],.55):add(t,breath(.27),.22)
def sparks(a,b,r=16,g=.16):
    t=a
    while t<b:add(t,zit(),g*U(.4,1),U(-.6,.6));t+=U(.5,1.5)/r
sparks(c['lips']+.1,c['tests']-.05,18,.20)
# tests
a=c['tests'];add(a,whoosh(.2,900,6000),.35,-.4);add(a+.1,whoosh(.2,900,6000),.3,.4);add(a+.18,noise_(.5,2500,7000,4),.12)
for i,q in enumerate((.42,.62,.80)):add(a+q,snap(),.8);add(a+q+.01,tock(),.7)
for t in np.arange(c['so']+.1,c['house'],.55):add(t,breath(.27),.24)
# quiet house: night air, one far cricket, a wall clock
a,b=c['house'],c['goes'];d=b-a;t_=T(d);add(a,bp(nz(d),160,600)*np.minimum(1,np.minimum(t_,d-t_)*4),.10);add(a,bp(nz(d),4300,5200)*(np.sin(2*np.pi*17*t_)>.3)*(np.sin(2*np.pi*1.3*t_)>.2)*np.minimum(1,(d-t_)*8),.035,.5)
for i,t in enumerate(np.arange(a+.2,b-.1,.5)):add(t,key(),.35,-.3);add(t+.01,tock(),.16,-.3)
add(c['smoke']+.1,tock(),.35,.3);add(c['fire']+.15,noise_(.2,300,1400,20),.25,-.2)
g=c['goes'];add(g,snap(),.9);add(g,rev(thud(),.7,.7),.7);add(g+.02,whoosh(.4,600,5000,0),.3)
add(c['loud'],rev(thud(),.8,.7),.6)
for t in np.arange(c['loud']+.1,c['brain'],.22):add(t,noise_(.10,200,900,24),.22,U(-.6,.6))
# into the brain
add(c['brain']-.05,whoosh(.8,200,2600),.42);add(c['fear']-.05,whoosh(.6,300,3800),.48);add(c['fear']+.50,rev(thud(),.6,.6),.5);sparks(c['brain']+.4,c['adr'],9,.07);add(c['fired']+.35,shimmer(.4),.06)
# adrenaline
a=c['adr'];add(a,zap()[:int(.3*sr)],.28);add(a+.02,whoosh(.36,600,4800),.38);add(a+.33,noise_(.3,300,2400,10),.55)
for i in range(16):add(a+.34+i*.036,drop(520+U(-120,260)),.16,U(-.5,.5))
for i in range(18):add(c['races']+i*.052,drop(420+U(-80,200)),.08,U(-.6,.6))
for i in range(6):add(c['sweats']+.03+i*.08,drop(760+U(-120,260)),.22,U(-.5,.5))
for t in np.arange(c['shakes']+.03,c['fast']-.04,.045):add(t,cloth(.05,3200),.35,U(-.3,.3));add(t,key(),.12)
for t in np.arange(c['fast']+.02,c['co2'],1/2.3):add(t,breath(.21),.42);add(t+.21,breath(.19),.30)
# carbon dioxide leaves
for t in np.arange(c['co2'],c['ting'],.5):add(t,breath(.24),.30);add(t+.24,whoosh(.26,500,3600,0),.26)
for i in range(30):add(c['co2']+.15+i*.072,drop(900+U(-200,400)),.07,U(-.7,.7))
sparks(c['ting']+.03,c['tight']-.03,26,.26)
a=c['tight']
for i in range(2):add(a+.08+i*.55,bp(nz(.45),90,420)*np.sin(np.pi*T(.45)/.45)**2,.8);add(a+.15+i*.55,cloth(.35,1400),.35)
add(a+.35,breath(.4),.3)
# loop: a wheel that speeds up
a,b=c['not_'],c['real'];sp=0.
for t in np.arange(a,b,.01):
    s=F.spin_(t)
    if int(s/60)!=int(sp/60):add(t,tock(),.30+.2*(t>c['again']),U(-.3,.3));add(t,snap(),.12)
    sp=s
add(c['thinks']-.05,whoosh(.45,300,2800),.35);add(c['thinks']+.05,breath(.4),.36);add(c['again']-.05,whoosh(.5,400,4200),.45);add(c['again']+.42,rev(thud(),.6,.6),.7);add(c['again']+.75,whoosh(.65,300,5000),.40)
# the fire he imagines, blown out
a,d=c['real'],c['isnt'];add(a-.05,fireb(d-a+.12),.42);crackle(a,d+.1,46,.22);add(d,whoosh(.45,300,5200,0),.65);add(d+.02,noise_(.5,1800,8000,8),.16);add(d+.03,thud(),.5)
add(c['panic']+.1,breath(.6,0),.28)
# check him
a=c['first'];add(a+.12,cloth(.2,1500),.25);add(a+.2,tock(),.5)
for t in np.arange(a+.25,c['attack'],1/2.25):add(t,noise_(.12,70,260,26),.95);add(t+.16,noise_(.09,80,300,34),.55)
add(c['check']+.05,snap(),.5)
add(c['attack']+.06,thud(),.8);add(c['attack']+.08,noise_(.35,150,900,10),.35);add(c['thy']+.04,whoosh(.4,400,3000),.25)
for i in range(18):add(c['thy']+.1+i*.075,drop(640+U(-140,240)),.10,U(-.6,.6))
add(c['like']+.02,snap(),.6);add(c['like']+.03,thud(),.4)
for q in(0,.2,.4):add(c['cl2']-.55+q,snap(),.85);add(c['cl2']-.54+q,tock(),.75)
# strip after strip
a=c['one']
for i in range(9):add(a+.02+i*.20,noise_(.17,2200,7500,8),.20,U(-.4,.4));add(a+.20+i*.20,noise_(.07,500,3000,50),.45,U(-.4,.4))
add(a+.12,thud(),.45)
for q in(0,.16):add(c['wont']+q,whoosh(.16,900,6000),.5);add(c['wont']+.06+q,snap(),.9)
# talking room
a,b=c['cbt'],c['teach'];d=b-a;t_=T(d);add(a,bp(nz(d),200,900)*np.minimum(1,np.minimum(t_,d-t_)*4),.05);t=a+.05;dt=.12
while t<b:add(t,tock(),.24);t+=dt;dt*=1.20
for i in range(4):add(a+.4+i*.5,bp(nz(.06),3200,7000)*np.exp(-T(.06)*50),.05,.6)
add(c['talk']+.2,cloth(.4,1500),.14)
add(c['teach']+.1,breath(.42),.28);add(c['teach']+.62,breath(.5,0),.22);add(c['stay']+.05,breath(.62),.38);add(c['stay']+.66,breath(.42,0),.30);add(c['stay']+.02,snap(),.4)
for i in range(7):add(c['daily']+.05+.13*(i+1),pill(),.62,-.3+.1*i)
# end
for t in np.arange(c['end']+.1,c['looks'],.55):add(t,breath(.27),.22)
add(c['looks']+.05,cloth(.3),.26,-.4);add(c['looks']+.42,cloth(.3),.26,.4);n=c['nofire'];add(n,snap(),.55);add(n+.01,tock(),.35);add(n+.15,breath(.75,0),.40);add(n+.98,snap(),.35);add(n+1.0,cloth(.5,2200),.5);add(n+1.3,noise_(.2,200,900,20),.35)
done('/home/claude/px/vid/smokealarm/mix.wav',((c['adr'],c['sweats']),))
