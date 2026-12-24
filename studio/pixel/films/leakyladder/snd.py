import math
import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/leakyladder')
import sndlib as L;L.load('leakyladder','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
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
# creams land, trouser lifts
for a,p in((.10,-.5),(.40,-.1),(.72,.5)):add(a,plastic(),1.,p);add(a,thud(),.6,p)
add(1.0,cloth(.75),.9);add(1.72,snap(),.4);bed(0,c['climb'],180,700,.04)
for i in range(3):throb(c['why']+.1+i*.4,.5)
for j in range(3):add(c['treat']+.08+j*.30,squish(.24,420),.75,-.2+.2*j)
add(c['beh'],whoosh(1.1,150,2200),.6);add(c['beh']+.05,boom(),.4)
x=c['climb']+.1
for i in range(11):add(x+i*.21,bub(),.34,-.3+.06*i)
add(x,whoosh(2.1,140,1700),.35)
for i in range(3):throb(c['heart']+.05+i*.27,.6)
for i in range(3):add(c['walk']+.15+i*.42,stepf(),1.,-.2+.4*(i%2))
bed(c['calf'],c['barb'],120,460,.12);bed(c['falls'],c['swell'],120,460,.12)
for a in F.STEP:add(a-.02,squish(.5,190),1.);add(a+.02,whoosh(.5,150,1500),.5);add(a+.56,flap(),1.1);add(a+.58,thud(),.6)
add(c['cant']+.05,creak(.7,34),.5)
add(c['his']+.05,rip(.35),.8);add(c['his']+.08,boom(),.7);add(c['his']+.3,whoosh(.8,140,1500),.5)
add(c['clot']+.02,squish(.35,160),1.);add(c['clot']+.10,thud(),.7);add(c['clot']+.55,rip(.5),.5)
x=c['barb']+.1
while x<c['falls']-.1:add(x,snip(),.55,-.4);x+=.36
x=c['stand']
while x<c['falls']:add(x,tick_(),.5,.4);x+=.125
bed(c['barb'],c['falls'],250,1100,.06)
add(c['falls'],whoosh(1.7,120,1900),.95);add(c['falls']+.1,bp(n_(1.5),200,900)*np.hanning(int(1.5*sr)),.35)
add(c['leans']+.05,boom(),1.);add(c['leans']+.1,creak(1.1,26),.7)
for i in range(3):throb(c['leans']+.3+i*.35,.55)
add(c['swell']+.05,squish(1.0,170),.7);add(c['swell']+.1,creak(.9,44),.4);add(c['brown'],whoosh(.6,200,1300),.4)
for i in range(6):add(c['starv']+.05+i*.14,bub(),.32*(1-i*.13),rng.uniform(-.6,.6))
h=c['knock']+.72;add(h-.28,whoosh(.28,300,2400),.4,-.4);add(h,metal(),.7,-.3);add(h,thud(),.9)
add(c['opens']+.02,rip(.22),.55);add(c['opens']+.05,boom(),.45)
bed(c['nocr'],c['firm'],100,380,.14)
add(c['nocr']+.1,creak(.8,30),.8);add(c['nocr']+.15,squish(.7,260),.8)
for d in(.80,.96):add(c['nocr']+d,whoosh(.16,900,6000),.42);add(c['nocr']+d+.09,snap(),.8)
x=c['band'];add(x+.02,plastic(),.5,.4);add(x+.05,whoosh(.4,250,2200),.6,-.3);add(x+.42,thud(),.8);add(x+.25,creak(.7,40),.5)
for i in range(6):add(c['firm']+.06+i*.185,rip(.17),.6,-.3+.12*i)
add(c['firm']+.05,cloth(1.05),.6)
add(c['push']+.02,squish(.6,180),.9);add(c['push']+.1,whoosh(.8,150,1700),.5);bed(c['push'],c['only'],120,460,.12)
add(c['only']+.1,whoosh(.8,160,1700),.4)
for i in range(3):throb(c['only']+.25+i*.42,.6);throb(c['only']+.37+i*.42,.35)
x=c['comp']+.1
while x<c['low']-.2:add(x,pump(),.42,-.3 if int((x-c['comp'])*2)%2 else .3);x+=.42
add(c['low']+.05,hiss(.5),.35);add(c['low']+.3,thud(),.8);throb(c['low']+.45,.6)
for d in(.08,.24):add(c['dont']+d,whoosh(.16,900,6000),.5);add(c['dont']+d+.09,snap(),.8)
bed(c['need'],c['good'],110,400,.12)
for i in range(4):throb(c['need']+.1+i*.36,.42)
for i in range(4):add(c['need']+.25+i*.33,drop(),.20,-.3+i*.2)
add(c['good']+.04,pump(),.4);add(c['good']+.28,plastic(),.7);add(c['good']+.30,tick_(),.7)
for i in range(4):add(c['wrap']+i*.12,rip(.13),.6,-.2+.13*i)
for i in range(11):add(c['twelve']+.06+i*.083,page(),.5,.3)
add(c['twelve']+1.0,thud(),.5)
x=c['biop'];add(x+.20,thud(),.9);add(x+.22,plastic(),.7);add(x+.34,drop(420),.5);add(x+.55,bub(),.3);add(x+.98,plastic(),.8)
x=c['stop'];add(x+.30,whoosh(.4,400,3600),.7)
for j,p in enumerate((-.6,-.3,.6)):add(x+.36+.05*j,plastic(),.8,p);add(x+.62+.1*j,plastic(),.35,p)
add(c['take']+.03,cloth(.5),.5);add(c['take']+.1,creak(.5,30),.3);add(c['take']+.35,whoosh(.6,150,1300),.4)
add(c['heal']+.32,cloth(.5),.9);add(DU-.16,whoosh(.16,500,3000),.35,-.4)
done('/home/claude/px/vid/leakyladder/mix.wav',[(c['calf'],c['barb']),(c['falls'],c['swell'])])
