import math,sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/twolegs')
import sndlib as L;L.load('twolegs','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F;c=F.c;DU=F.DUR
for k in F.CK:cut(c[k])
def n_(d):return rng.standard_normal(int(d*sr))
def creak(d,f=38):t=T(d);return bp(np.sign(np.sin(2*np.pi*(f*t+20*t*t)))*rng.uniform(.6,1,len(t)),200,1100)*np.sin(np.pi*t/d)**1.2
def cloth(d):t=T(d);return bp(n_(d)[:len(t)],900,5200)*(.55+.45*np.sin(2*np.pi*23*t+3*np.sin(2*np.pi*5*t)))*np.sin(np.pi*t/d)**.7
def squish(d=.3,f=300):t=T(d);return bp(n_(d)[:len(t)],f,f*4)*np.sin(np.pi*t/d)**2*(1+.6*np.sin(2*np.pi*31*t))
def bub():t=T(.07);return np.sin(2*np.pi*(260*t+2400*t*t))*np.exp(-t*45)*np.minimum(1,t*500)
def tick_():t=T(.03);return bp(rng.standard_normal(len(t)),2200,7000)*np.exp(-t*190)
def flap():t=T(.14);return bp(rng.standard_normal(len(t)),300,1800)*np.exp(-t*34)+np.sin(2*np.pi*(130*t-160*t*t))*np.exp(-t*30)*.8
def boom():t=T(.5);return np.sin(2*np.pi*(84*t-50*t*t))*np.exp(-t*9)
def metal():t=T(.35);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*(16+4*i))/(i+1.4) for i,f in enumerate((1130,1810,2960)))*.6+bp(rng.standard_normal(len(t)),1500,7000)*np.exp(-t*90)
def page():t=T(.12);return bp(rng.standard_normal(len(t)),1600,7000)*np.sin(np.pi*t/.12)**1.2
def plastic():t=T(.09);return np.sin(2*np.pi*(420*t-700*t*t))*np.exp(-t*50)*.8+bp(rng.standard_normal(len(t)),900,4200)*np.exp(-t*85)
def throb(t,g=.4):x=T(.16);add(t,np.sin(2*np.pi*(74*x-60*x*x))*np.exp(-x*20),g)
def stepf():t=T(.12);return np.sin(2*np.pi*(120*t-160*t*t))*np.exp(-t*38)+.45*bp(rng.standard_normal(len(t)),500,2600)*np.exp(-t*70)
def snip():a=np.zeros(int(.16*sr));x=bp(rng.standard_normal(int(.05*sr)),3500,11000)*np.hanning(int(.05*sr));a[:len(x)]+=x;y=tick_();a[int(.07*sr):int(.07*sr)+len(y)]+=y*1.2;return a
def bed(a,b,l,h,g,p=0.):n=int((b-a)*sr);z=np.arange(n)/sr;add(a,bp(rng.standard_normal(n),l,h)*np.minimum(1,np.minimum(z*6,(n/sr-z)*6)),g,p)
def pump():t=T(.30);return bp(rng.standard_normal(len(t)),600,3400)*np.sin(np.pi*t/.30)**1.5
def rip(d=.3):
    n=int(d*sr);a=np.zeros(n)
    for i in range(int(80*d)):
        s=int(rng.random()*(n-1200));g=T(.02);a[s:s+len(g)]+=bp(rng.standard_normal(len(g)),900,6500)*np.exp(-g*rng.uniform(150,320))*rng.uniform(.4,1)
    return a

def wrapsnd(a,b,p=0.):
    x=a;i=0
    while x<b:add(x,cloth(.13),.85,p+.35*(-1)**i);x+=.085;i+=1
def tug(t,g=1.):add(t,creak(.22,52),.8*g);add(t,snap(),1.*g);add(t+.01,thud(),1.1*g)
def bubs(a,b,g=.3,dt=.13):
    x=a
    while x<b:add(x,bub(),g,rng.uniform(-.4,.4));x+=dt*rng.uniform(.7,1.4)
def beats(a,b,g=.45):
    x=a
    while x<b:throb(x,g);x+=.8
wrapsnd(.05,.30);tug(.31,1.1);add(c['sores'],ting((620,930)),.10);wrapsnd(c['one']+.02,c['one']+.58);tug(c['one']+.60,1.2)
add(c['heals']+.4,plastic(),.6,-.3);add(c['could'],whoosh(.6,160,1500),.5);add(c['could']+.35,boom(),.8);beats(c['could']+.1,c['diff'],.35);add(c['diff'],whoosh(.4,200,2000),.4)
bed(c['up'],c['skin'],120,460,.10);bubs(c['up']+.1,c['valv'],.32);add(c['up']+.1,whoosh(1.4,150,1800),.4)
add(c['valv']+.04,flap(),1.);add(c['valv']+.45,flap(),.7,.3);add(c['valv']+.8,flap(),.5,-.3);add(c['valv']+.1,whoosh(1.4,120,1600,0),.4)
add(c['sink'],whoosh(1.7,120,1500,0),.8);bubs(c['sink']+.5,c['skin'],.24);add(c['sink']+1.0,boom(),.6)
add(c['skin']+.05,creak(.7,30),.7);add(c['skin']+.52,squish(.3,240),.7)
add(c['sq1']+.02,creak(.5,40),.8);wrapsnd(c['sq1'],c['sq1']+.4);add(c['sq1']+.4,thud(),.8)
add(c['push'],whoosh(1.1,200,2600),.9);bubs(c['push']+.1,c['heal'],.34,.09);add(c['push']+.1,squish(.7,190),.6)
add(c['heal']+.1,shimmer(.7),.10);add(c['down']-.45,plastic(),.6)
beats(c['down'],c['sq2'],.55);bed(c['down'],c['sq2'],120,420,.08);add(c['nar']+.35,creak(.5,28),.6)
for i in range(6):add(c['tric']+.1+i*.30,drop(520+30*(i%3)),.26,-.2+.08*i)
add(c['sq2']+.02,creak(.6,36),.9);wrapsnd(c['sq2'],c['sq2']+.4);add(c['shut']+.24,thud(),1.2);add(c['shut']+.26,boom(),.9);add(c['grey'],whoosh(.4,120,1500,0),.4)
add(c['out']+.05,whoosh(.9,250,1600),.35);add(c['out']+.9,whoosh(.9,250,1600,0),.35);beats(c['both'],c['so'],.4);bubs(c['both'],c['so'],.2)
add(c['so'],whoosh(.4,200,1800),.5);add(c['so']+.35,thud(),.8);add(c['so']+.14,page(),.6);add(c['so']+.68,rip(.14),.8);add(c['so']+.84,rip(.14),.8)
add(c['feel']+.26,plastic(),.6)
beats(c['feel']+.35,c['two'],.8)
for i,x in enumerate((.26,.44)):add(c['two']+x,thud(),.7,-.4+.8*i)
for a in(c['two']+.6,c['two']+.95,c['ank']+.02,c['ank']+.36,c['arm']+.04,c['arm']+.38,c['arm']+.72):add(a,pump(),.75)
add(c['comp'],creak(.5,60),.4);add(c['comp']+.1,metal(),.5);add(c['same']+.1,metal(),.35);add(c['same']+.36,plastic(),.6)
wrapsnd(c['wrap']+.02,c['wrap']+.38,-.2);tug(c['wrap']+.40,.8)
add(c['less']+.12,metal(),.8);add(c['less']+.05,whoosh(.3,200,1700),.5);add(c['less']+.3,thud(),.6)
add(c['no']+.16,rip(.12),.9);add(c['no']+.32,rip(.12),.9);add(c['no']+.22,boom(),.6)
bed(c['call'],c['mid'],140,520,.14);x=c['call']
while x<c['call']+.9:add(x,tick_(),.35,-.4);x+=.09
add(c['call']+.55,whoosh(.5,150,1700),.7);add(c['call']+1.0,thud(),.8,.2);add(c['call']+1.15,beep(880,.07),.10,.3);add(c['call']+1.55,beep(880,.07),.10,.3)
add(c['mid']+.1,metal(),.5);add(c['mid']+.05,creak(.4,58),.4)
add(c['dia'],pump(),.8);add(c['dia']+.1,plastic(),.7);add(c['dia']+.5,pump(),.6);add(c['dia']+.6,plastic(),.5)
for i in range(2):add(c['only']+.1+i*.95,creak(.6,30),.7);add(c['only']+.3+i*.95,cloth(.4),.6)
bubs(c['know'],c['loop'],.26);beats(c['know'],c['loop'],.5);add(c['know'],whoosh(.8,180,1800),.45);add(c['loop']-.05,whoosh(.4,200,1700),.4)
done('/home/claude/px/vid/twolegs/mix.wav',[(c['up'],c['skin']),(c['sq1'],c['heal']),(c['down'],c['grey']),(c['both'],c['so'])])
