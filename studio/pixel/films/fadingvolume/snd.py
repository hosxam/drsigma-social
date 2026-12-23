import sys;sys.path[:0]=['/home/claude/px/vid/fadingvolume','/home/claude/px']
import re,subprocess,sndlib as L;L.load('fadingvolume','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;F=__import__('film')
def bed(a,b,l,h,g):
    n=int((b-a)*sr);q=np.arange(n)/sr;m=1+.35*np.sin(2*np.pi*.37*q+1);add(a,bp(rng.standard_normal(n),l,h)*m*np.minimum(1,np.minimum(q*5,(n/sr-q)*5)),g)
def tick():t=T(.03);return bp(rng.standard_normal(len(t)),2200,5200)*np.exp(-t*260)
def squelch(f=260,d=.14):t=T(d);return (np.sin(2*np.pi*(f*t+900*t*t))*.6+bp(rng.standard_normal(len(t)),250,1500)*.7)*np.exp(-t*26*.14/d)*np.minimum(1,t*300)
def clunk():t=T(.22);return np.sin(2*np.pi*(95*t-90*t*t))*np.exp(-t*20)+.5*bp(rng.standard_normal(len(t)),400,2600)*np.exp(-t*60)
def cloth(d):t=T(d);n=rng.standard_normal(len(t));return bp(n,900,5200)*(.55+.45*np.sin(2*np.pi*23*t+3*np.sin(2*np.pi*5*t)))*np.sin(np.pi*t/d)**.7
def slam():t=T(.6);n=rng.standard_normal(len(t));return np.sin(2*np.pi*(78*t-34*t*t))*np.exp(-t*9)*1.2+bp(n,90,700)*np.exp(-t*13)*1.6+bp(n,900,4200)*np.exp(-t*45)*1.3
def ruler():t=T(.10);n=rng.standard_normal(len(t));return bp(n,500,1700)*np.exp(-t*55)
def swell(d=.5):          # a word going past : breathy, no pitch
    t=T(d);n=rng.standard_normal(len(t));return bp(n,350,1500)*(.6+.4*np.sin(2*np.pi*17*t))*np.sin(np.pi*t/d)**1.6
def crossed(t0):
    for d in(0,.16):add(t0+d,whoosh(.16,900,6000),.45);add(t0+.08+d,snap(),.85)
for k in F.CUT:cut(k)
def home(a,b):          # quiet evening room : air, a wooden block, a clock
    bed(a,b,300,1400,.022);x=a+.15
    while x<b-.05:add(x,tick(),.10,.5);x+=.5
def desk():pass
# the stamp
add(0,whoosh(.18,300,3500),.6);add(.19,rev(slam(),.4,.3),.62);add(.19,thud(),1.2);add(.40,squelch(200,.12),.5);add(.44,whoosh(.4,300,2200),.4)
add(c['week']+.42,bp(cloth(.7),1500,6000),.16)
a=c['two'];home(a,c['ten']);add(a+.1,swell(.6),.5,-.6);add(a+.42,rev(clunk(),.3,.25),.35,-.4);add(a+.72,clunk(),.22,-.4)
a=c['ten']
for i in range(10):add(a+.05+i*.085,snap(),.36,-.5+.1*i)
bed(a,c['could'],120,500,.05)
a=c['could'];bed(a,c['child'],250,1200,.03);add(a+.05,swell(.5),.45,-.6);add(c['ears'],swell(.4),.4,-.5);add(c['child']-.42,whoosh(.42,120,2400),.75)
# learning
a=c['child'];add(a+.05,swell(.55),.6,-.5);bed(a,c['catch'],500,1800,.02)
bed(c['catch'],c['again'],90,420,.13)
for i,k in enumerate(('cup1','cup2','cup3')):
    q=c[k];add(q-.45,swell(.45),.55,-.5);add(q,rev(thud(),.4,.4),1.1);
    for j in range(3):add(q+.03+j*.045,ruler(),.55-.1*j,.1*j)
    add(q+.12,bp(shimmer(.4),900,5000),.09,.3)
    for j in range(6):add(q+.2+j*.045,tick(),.30-.03*j,.4)
for i,d in enumerate((.10,.36,.60)):add(c['again']+d,rev(clunk(),.3,.3),.4+.2*i);add(c['again']+d,snap(),.5)
add(c['until'],breath(.5),.14);add(c['throw'],swell(.5),.75,.4);add(c['throw']+.05,whoosh(.35,400,3600),.4,.4);add(c['throw']+.3,snap(),.5,.5)
# photo of one day
a=c['photo'];add(a-.12,tick(),.8);add(a,clunk(),.6);add(a,bp(hiss(.35),2500,8000)*np.exp(-T(.35)*8),.7)
for i in range(12):add(a+.20+i*.022,tick(),.30)
add(c['first']+.05,cloth(.25),.5);add(c['day1']+.02,swell(.5),.7,-.5);add(c['day1']+.25,swell(.5),.6,-.4);add(c['day1']+.06,snap(),.5)
# the volume slides : everything gets smaller, a click at each notch
a=c['then'];n=int((c['some']-a)*sr);q=a+np.arange(n)/sr;g=np.array([F.vol(x) for x in q[::480]]);g=np.interp(np.arange(n),np.arange(len(g))*480,g)
z=bp(rng.standard_normal(n),250,2600)*(.6+.4*np.sin(2*np.pi*6.3*(q-a)));add(a,z*g**2.2*np.minimum(1,(q-a)*8),.34)
last=1.
for x in np.arange(a,c['some'],.01):
    k=F.vol(x)
    if last-k>.07:add(x,ruler(),.7*k+.12,.3-.6*(1-k));add(x,tick(),.5*k+.1);last=k
add(a+.12,cloth(.2),.3,-.4);add(c['vol']+.16,cloth(.2),.2,.4)
# inside, quieter
bed(c['some'],c['tiny'],90,380,.07);add(c['tiny']-.35,whoosh(.35,120,1800),.4)
a=c['tiny'];bed(a,c['fluid'],150,900,.07)
for i in range(26):
    x=a+.1+i*.085;k=1-.85*np.clip((x-c['fading']+.6)/1.2,0,1);add(x,bp(cloth(.09),1500,5200),.5*k,rng.uniform(-.7,.7))
a=c['fluid'];bed(a,c['tell'],70,300,.12)
for i in range(13):add(a+.12+i*.14,squelch(rng.uniform(110,240),.18),.50,rng.uniform(-.4,.4))
for i in range(6):add(a+.5+i*.27,bp(ruler(),100,500),.35)
home(c['tell'],c['door']);add(c['tell']+.1,breath(.7),.12)
# the slam
s=c['slam'];home(c['door'],s);add(s-.24,whoosh(.24,200,1900),.25,.6);add(s,rev(slam(),.7,.35),.80,.45);add(s+.02,rev(clunk(),.4,.4),.35,.5)
for i in range(3):add(s+.32+i*.06,ruler(),.22,.5)
add(c['turns']-.08,cloth(.25),.25);home(c['turns'],c['relax'])
a=c['relax'];bed(a,c['but'],250,1100,.02);add(a+.12,breath(1.),.30);add(a+.5,snap(),.6);add(a+.56,snap(),.4)
# cup, blurred
a=c['but'];bed(a,c['say'],80,300,.10);add(a,bp(swell(.8),200,620),1.0,-.4);add(a+.8,bp(thud(),60,300),.6);
for i in range(3):add(a+.95+i*.13,bp(ruler(),100,420),.35)
a=c['say'];add(a+.05,bp(swell(.4),200,700),.6,-.4);add(a+.48,bp(thud(),60,400),.7);add(a+.7,bp(cloth(.5),400,1800),.45)
a=c['so'];bed(a,c['langs'],250,1100,.02)
for d,p in((.42,-.4),(.86,.4)):add(a+d,cloth(.14),.6,p);add(a+d+.08,snap(),.5,p)
a=c['langs'];home(a,c['old'])
for d,p in((.05,-.5),(.28,.5)):add(a+d,drop(rng.uniform(280,360)),.32,p);add(a+d,snap(),.4,p)
for d,p in((0,-.4),(.12,.4)):add(c['doesnt']+.22+d,bp(cloth(.14),1800,6500),.5,p);add(c['doesnt']+.34+d,snap(),.6,p)
a=c['old'];add(a+.05,cloth(.35),.5);crossed(c['rule']-.42)
for k,n_ in(('n16',1),('n2',2)):
    a=c[k];bed(a,a+1.6,250,1100,.02)
    for i in range(n_):add(a+.12+.14*i,drop(230+40*i),.28,-.4);
    add(a+.55,cloth(.16),.6,.5);add(a+.67,snap(),.7,.5);add(a+.68,thud(),.3,.5)
a=c['wait'];add(a+.02,cloth(.12),.6);add(a+.10,thud(),.5);crossed(a+.26)
# both together
a=c['book'];bed(a,c['passed'],90,300,.05);add(a-.12,rev(clunk(),.1,.1),.25)
for i in range(4):add(a+.18+i*.66,bp(rng.standard_normal(int(.22*sr)),900,1300)*np.sin(np.pi*T(.22)/.22),.16,(-.7,.7)[i%2])   # narrow noise bursts in the headphones
s=c['speech'];add(s,whoosh(.2,300,2800),.5);add(s+.17,thud(),.6);add(s+.35,rev(clunk(),.2,.2),.35,-.4);add(s+.9,rev(clunk(),.2,.2),.3,-.4)
a=c['passed'];add(a+.03,cloth(.3),.4);add(c['ago']+.02,bp(cloth(.8),1500,6000),.16)
a=c['ask'];home(a,F.END);add(a-.05,swell(.5),.7,-.5);add(a+.36,cloth(.2),.45);add(a+.42,rev(clunk(),.2,.25),.5)
add(F.END+.05,cloth(.12),.4);add(F.END+.12,whoosh(.5,250,3000),.55)
# own mixdown : as sndlib.done, plus the world itself turning quiet for a second while the voice stays untouched
wet=((c['catch'],c['again']),(c['some']+.5,c['tell']));q=np.arange(N)/sr;fl=np.zeros(N)
for a,b in wet:fl+=np.clip((q-a)*6,0,1)*np.clip((b-q)*6,0,1)
nz=rng.standard_normal(N)
for ch,k in((0,0),(1,900)):A[:,ch]+=bp(np.roll(nz,k),220,700)*.010*(1-fl)+bp(np.roll(nz,int(k*1.4)),250,800)*.026*fl*(.7+.3*np.sin(2*np.pi*1.5*q+.4*ch))
env=np.interp(q,[0,c['vol']+.2,c['down']+.35,c['some']+.05,c['tiny']+.25,D],[1,1,.10,.10,1,1])
e=np.convolve(np.abs(v),np.ones(3600)/3600,'same');dk=1-.45*np.clip(e/.07,0,1);w=v/np.abs(v).max()*.8;m=w[:,None]+(fx*dk[:,None]*.9+A)*env[:,None];m/=max(1,np.abs(m).max()/.95);O='/home/claude/px/vid/fadingvolume/'
sf.write(O+'mx.wav',m,sr)
g=0.
for _ in range(4):          # one fixed gain into a soft limiter, no riding
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',O+'mx.wav','-af',f'volume={g:.2f}dB,alimiter=limit=0.76:level=false:attack=2:release=40','-ar','48000',O+'mix.wav'],check=True)
    r=subprocess.run(['ffmpeg','-hide_banner','-i',O+'mix.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;I=float(re.findall(r'I:\s+(-[\d.]+) LUFS',r)[-1]);print(round(g,2),I);g+=-14.-I
