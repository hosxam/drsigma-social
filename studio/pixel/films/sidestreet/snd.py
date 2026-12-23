import math,sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/sidestreet']
import sndlib as L;L.load('sidestreet','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F;c=F.c;LOOP=F.LOOP
for k in('so','nearly','think','finds','small','his','some','look','go','drug','like','anti','prot','within','camera','band','came','jam'):cut(c[k])
cut(LOOP)
def squish(d=.3,f=300):t=T(d);return bp(rng.standard_normal(len(t)),f,f*4)*np.sin(np.pi*t/d)**2*(1+.6*np.sin(2*np.pi*31*t))
def creak(d,f=38):t=T(d);return bp(np.sign(np.sin(2*np.pi*(f*t+20*t*t)))*rng.uniform(.6,1,len(t)),200,1100)*np.sin(np.pi*t/d)**1.2
def cloth(d):t=T(d);n=rng.standard_normal(len(t));return bp(n,900,5200)*(.55+.45*np.sin(2*np.pi*23*t+3*np.sin(2*np.pi*5*t)))*np.sin(np.pi*t/d)**.7
def clunk(t,g=.5):add(t,thud(),g);add(t+.01,snap(),g*.7)
def pop(t,g=1.):add(t,thud(),g);add(t,snap(),g*.9);add(t+.02,squish(.22,420),g*.8);add(t+.05,drop(420),g*.4)
def bed(a,b,l,h,g,p=0.):n=int((b-a)*sr);z=np.arange(n)/sr;add(a,bp(rng.standard_normal(n),l,h)*np.minimum(1,np.minimum(z*6,(n/sr-z)*6)),g,p)
def metal(f=1900,d=.35):t=T(d);return (np.sin(2*np.pi*f*t)*np.exp(-t*16)+.6*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*26))*.5+.3*bp(rng.standard_normal(len(t)),2500,9000)*np.exp(-t*140)
def carpass(t,p,g=.13):x=whoosh(.55,140,1500);add(t,x,g,p)
def lub(t,g):x=T(.13);add(t,np.sin(2*np.pi*(72*x-60*x*x))*np.exp(-x*22)+.25*bp(rng.standard_normal(len(x)),90,400)*np.exp(-x*40),g);y=T(.09);add(t+.13,np.sin(2*np.pi*(96*y-80*y*y))*np.exp(-y*34),g*.7)
def beats(a,b,hz,g):
    n=math.ceil(a*hz)
    while n/hz<b:lub(n/hz,g);n+=1
def drips(a,b,dt,g,f=430):
    t=a
    while t<b:add(t,drop(f+rng.uniform(-60,60)),g,rng.uniform(-.4,.4));t+=dt*rng.uniform(.8,1.2)
def horn(t,p,f=300,g=.05):x=T(.16);add(t,bp(np.sign(np.sin(2*np.pi*f*x))+np.sign(np.sin(2*np.pi*f*1.26*x)),250,1600)*np.minimum(1,np.minimum(x,.16-x)*80),g,p)
# hook
add(0,creak(.28,60),.6);pop(.28,1.1);drips(.45,c['so'],.13,.30)
bed(0,c['so'],200,800,.06)
add(c['so']+.02,metal(1500,.3),.22,.2);add(c['so']+.05,cloth(.35),.35)
for i in range(3):add(c['so']+.32+i*.51,breath(.36,0),.16);
drips(c['so']+.55,c['nearly'],.5,.22,330)
# gut to liver
beats(c['nearly'],c['think'],1.5,.35);bed(c['nearly'],c['think'],140,600,.07)
# city
bed(c['think'],c['finds'],90,420,.10);bed(c['think'],c['finds'],1800,5000,.012)
for i in range(10):carpass(c['think']+.1+i*.42,(-1)**i*.6)
for i in range(9):add(c['after']+.25+i*.16,creak(.17,30+4*i),.16+.03*i,rng.uniform(-.5,.5));add(c['after']+.3+i*.16,key(),.35)
clunk(c['full']+.15,.4)
for i in range(6):add(c['traffic']+.12+i*.15,snap(),.25,rng.uniform(-.6,.6))
for t,p,f in((.35,-.5,290),(.62,.5,330),(1.5,-.3,270),(1.75,.4,310)):horn(c['traffic']+t,p,f)
for i in range(7):add(c['press']+.10+i*.12,key(),.6)
add(c['press'],creak(1.0,26),.35);add(c['looks']+.05,whoosh(.9,300,2600),.28,.4)
beats(c['finds'],c['small'],1.8,.35);add(c['finds']+.1,whoosh(1.3,200,1800),.22);bed(c['finds'],c['small'],140,600,.06)
# the vein
beats(c['small'],c['burst'],2.0,.4);bed(c['small'],c['his'],160,700,.07)
add(c['stretch'],creak(.6,34),.6);add(c['bulge'],creak(.6,44),.7);add(c['tonight'],creak(1.0,56),.8)
pop(c['burst'],1.2);drips(c['burst']+.15,c['his'],.12,.30)
# his pressure
q=c['his'];h=.34
while q<c['some']-.1:add(q,beep(760-60*(q-c['his']),.06),.12);q+=h;h*=1.12
add(c['his']+.3,breath(.8,0),.14)
bed(c['some'],c['look'],300,1200,.02)
for t0 in(c['lit']-.10,c['of']+.02,c['water']):add(t0-.25,cloth(.22),.4);add(t0,metal(2100,.25),.3);clunk(t0+.01,.45);add(t0+.08,squish(.2,500),.3)
bed(c['look'],c['opens'],250,1500,.10);beats(c['look'],c['opens'],2.2,.4)
drips(c['look']+.2,c['more'],.16,.12,700);add(c['more'],whoosh(1.0,200,2400),.4);add(c['morep'],creak(.95,46),.8);pop(c['opens'],1.2)
add(c['opens']-.20,snap(),.5)
for d in(.0,.16):add(c['opens']+d,whoosh(.16,900,6000),.4);add(c['opens']+d+.08,snap(),.7)
drips(c['opens']+.2,c['go'],.12,.25)
# gently
add(c['go']+.05,whoosh(.4,300,3000),.3,.5);t0=c['just'];add(t0-.25,cloth(.22),.35);add(t0,metal(2100,.25),.26);clunk(t0+.01,.35);drips(t0+.3,c['drug'],.66,.34,520)
bed(c['drug'],c['like'],90,420,.10)
for i in range(4):clunk(c['lowers']+.02+i*.06,.4)
add(c['lowers']+.2,whoosh(1.2,150,1500,0),.3)
for i in range(6):add(c['lowers']+.35+i*.2,key(),.5)
add(c['like']+.05,cloth(.2),.3);add(c['like']+.2,squish(.7,900),.22);beats(c['like'],c['anti'],1.4,.35)
t0=c['anti']+.42;add(t0-.25,cloth(.22),.4);add(t0,metal(2300,.25),.3);clunk(t0+.01,.4);drips(t0+.25,c['prot'],.5,.25,600)
add(c['prot']+.05,whoosh(.55,600,4200),.35);add(c['prot']+.62,squish(.2,600),.45);add(c['prot']+.72,breath(.42,1),.40)
for i in range(6):add(c['within']+.12+i*.15,snap(),.35,(-1)**i*.3);add(c['within']+.12+i*.15,key(),.5)
bed(c['camera'],c['band'],180,900,.10);add(c['camera'],whoosh(1.0,150,1400),.3);add(c['camera']+.1,beep(1180,.05),.10)
add(c['band']+.10,servo(.35)[:int(.35*sr)],.10);add(c['band']+.25,squish(.7,260),.6);b=c['closes']+.02;add(b,snap(),1.);add(b,key(),.9);add(b+.01,thud(),.9);add(b+.05,ting((1500,2300))[:int(.3*sr)]*np.linspace(1,0,int(.3*sr)),.10);add(b+.25,whoosh(.3,300,2000),.25,-.4)
beats(c['came'],LOOP,1.8,.35);add(c['but'],whoosh(.45,300,2400),.28);bed(c['jam'],LOOP,90,420,.11)
for t,p,f in((.15,-.4,290),(.55,.5,320),(1.0,-.2,275)):horn(c['jam']+t,p,f)
add(LOOP-.2,whoosh(.35,300,4000),.3);add(LOOP+.02,creak(.48,52),.6)
done('/home/claude/px/vid/sidestreet/mix.wav',[(0,c['so']),(c['small'],c['his']),(c['look'],c['go']),(c['like'],c['anti']),(c['camera'],c['came'])])
