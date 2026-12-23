import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('brokenwheel','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;END=c['stuck']+.98
_wh=whoosh
def whoosh(d=.4,l=300,h=3500,up=1):
    if h>1300:return _wh(d,l,h,up)
    t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def squelch(f=260,d=.14):t=T(d);return (np.sin(2*np.pi*(f*t+900*t*t))*.6+bp(rng.standard_normal(len(t)),250,1500)*.7)*np.exp(-t*26)*np.minimum(1,t*300)
def pops(a,b,n,g=.10,f0=500,f1=1500):
    for i in range(n):add(a+(b-a)*i/n+rng.uniform(0,.03),drop(rng.uniform(f0,f1)),g*rng.uniform(.5,1),rng.uniform(-.8,.8))
def crackle(a,b,n,g=.16):
    for i in range(n):add(a+(b-a)*i/n+rng.uniform(0,.03),snap(),g*rng.uniform(.4,1),rng.uniform(-.7,.7))
def clink(d=.16):t=T(d);return (np.sin(2*np.pi*3170*t)+.7*np.sin(2*np.pi*4730*t)+.5*np.sin(2*np.pi*6890*t))*np.exp(-t*42)*.5+bp(rng.standard_normal(len(t)),2500,9000)*np.exp(-t*120)
def clang(d=.5):t=T(d);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in((311,13),(733,16),(1187,20),(2090,28)))*.25+bp(rng.standard_normal(len(t)),800,6000)*np.exp(-t*60)*.8
def fizz(d=.12):t=T(d);n=rng.standard_normal(len(t));return bp(n,2200,9000)*np.exp(-t*34)*(.5+.5*np.sign(np.sin(2*np.pi*120*t)))
def tk():t=T(.03);return bp(rng.standard_normal(len(t)),2200,5200)*np.exp(-t*260)
def cog():t=T(.07);return (np.sin(2*np.pi*(240*t-500*t*t))*.8+bp(rng.standard_normal(len(t)),900,4000))*np.exp(-t*70)
def wood():t=T(.12);return np.sin(2*np.pi*(320*t-300*t*t))*np.exp(-t*40)+.4*bp(rng.standard_normal(len(t)),400,2000)*np.exp(-t*70)
def grind(d=.3):t=T(d);n=rng.standard_normal(len(t));return bp(n,300,2600)*(.4+.6*(np.sin(2*np.pi*38*t)>0))*np.sin(np.pi*t/d)
def cloth(t,g=.16,p=0.):add(t,bp(rng.standard_normal(9600),250,1600)*np.sin(np.pi*np.arange(9600)/9600)**2,g,p)
def rush(a,b,g=.12,l=200,h=1000):
    d=b-a;t=T(d);n=bp(rng.standard_normal(len(t)),l,h);add(a,n*(.55+.45*np.sin(2*np.pi*1.8*t))*np.minimum(1,np.minimum(t*8,(d-t)*8)),g)
def fizzes(a,b,n,g=.2):
    for i in range(n):add(a+(b-a)*i/n+rng.uniform(0,.04),fizz(),g*rng.uniform(.5,1),rng.uniform(-.8,.8))
for k in('days','feed','milk','prot','but','poi','most','onto','leaves','his','every','vom','sleep','hosp','inf','send','high','wait','inh','run','musc','call','never','stuck'):cut(c[k])
cut(END)
# hook: his breath, fingers slip, the hand drops on the sheet
add(0,breath(.5),.16);cloth(.10,.34);add(.18,snap(),.25);add(.46,thud(),1.0,.4);cloth(.44,.4,.4);add(.48,wood(),.25,.4)
for t in(1.0,2.0,2.85,c['sleep']+.1,c['inf']+.25,c['treat']+.35,END+.1):add(t,breath(.7),.09)
# night room, bottle nudging
for i in range(3):add(c['days']+.12+i*.27,tk(),.32,-.5)
for i in range(3):t=c['feed']+.25+i*.6;add(t,squelch(420,.09),.22);add(t+.03,wood(),.20,.4)
add(c['milk'],whoosh(.5,200,1200),.35);add(c['milk']+.05,wood(),.5);fizzes(c['milk']+.1,c['fine'],7,.14);add(c['fine']+.12,key(),.6,.3);add(c['fine']+.23,key(),.8,.4);add(c['prot']-.2,whoosh(.4,200,2600),.45)
pops(c['prot'],c['but'],18,.10,260,700);rush(c['prot'],c['but'],.12,150,800)
# chains come apart
n=30
for i in range(n):
    t=c['but']+.42+(c['poi']-c['but']-.7)*i/n;add(t,snap(),.36,rng.uniform(-.6,.6));add(t+.02,fizz(),.24,rng.uniform(-.6,.6))
add(c['amm'],zap()*.5,.25)
# brain
fizzes(c['poi']+.05,c['most'],16,.30)
for i in range(6):add(c['poi']+.5+i*.16,servo(.06)*.5,.12);add(c['poi']+.5+i*.16,tk(),.35,rng.uniform(-.5,.5))
add(c['most']-.45,rev(thud()),.45)
rush(c['most'],c['onto'],.18);fizzes(c['most'],c['onto'],12,.12);add(c['onto']-.3,whoosh(.4,200,3000),.45)
# wheel at work: a cog click every tooth (30 degrees at 70 per second)
s=30/70
for k in range(int(c['onto']/s),int(c['leaves']/s)+1):
    t=k*s
    if c['onto']<t<c['leaves']-.03:add(t,cog(),.55,.4);add(t+.02,wood(),.30);add(t+.10,fizz(),.18,-.5);add(t+.21,cog(),.28,.5)
pops(c['comes'],c['leaves'],9,.12,900,1700);crackle(c['comes'],c['leaves'],10,.16)
rush(c['leaves'],c['his'],.24,300,2400);pops(c['leaves']+.1,c['his'],12,.14,500,1100)
# his wheel
a=c['his']+.35
for i in range(3):add(c['his']+.05+i*.20,cog(),.5,.4)
add(a+.1,grind(.38),.55,.3);add(a+.45,clang(),.75,.3);add(a+.45,thud(),.7)
def stuck(t0,t1,o,g=.5):
    k=0
    while o+.5+.62*k<t1:
        t=o+.5+.62*k;k+=1
        if t>t0:add(t,cog(),g,.3);add(t+.02,grind(.14),g*.7,.3);add(t+.12,wood(),g*.6,.3)
stuck(c['his']+.9,c['every'],a);stuck(c['every'],c['vom'],c['his'],.36)
for q in(.15,.60,1.15):add(c['every']+q,drop(420),.42,.6);add(c['every']+q+.03,wood(),.3,.6)
fizzes(c['every']+.1,c['vom'],26,.30);add(c['climb'],whoosh(.8,200,1200),.35)
# vomits, sleepier
add(c['vom']+.10,squelch(150,.3),.55);add(c['vom']+.16,squelch(210,.26),.4);add(c['vom']+.45,squelch(330,.16),.3);cloth(c['vom']+.4,.2);add(c['sleep']+.15,whoosh(.8,120,700,0),.35)
# rushed along the corridor
for i in range(9):add(c['hosp']+.05+i*.135,wood(),.30,-.4+.8*(i%2));add(c['hosp']+.08+i*.135,cog(),.16,.3)
rush(c['hosp'],c['inf'],.2,120,600)
for i in range(3):add(c['hosp']+.1+i*.4,whoosh(.3,200,1200),.3)
add(c['treat']-.02,whoosh(.25,400,4000),.4,.5);add(c['treat']+.2,clink(),.3,.6);add(c['treat']+.36,key(),.6);add(c['treat']+.46,key(),.8)
for i in range(3):add(c['treat']+.45+i*.18,drop(780),.16,.4)
# one more tube
add(c['send'],thud(),.4)
for q in(0,.16):add(c['send']+.32+q,_wh(.14,900,6000),.5);add(c['send']+.38+q,snap(),.6)
add(c['tube'],whoosh(.3,400,4500),.45,.5);add(c['tube']+.29,clink(),.8,.5);add(c['tube']+.30,thud(),.45,.5);pops(c['tube']+.45,c['amt'],10,.20,380,760)
fizzes(c['high'],c['wait'],12,.28)
for i in range(4):add(c['high']+.1+i*.22,thud(),.42)
# do not wait
for i in range(6):add(c['wait']+.05+i*.26,tk(),.45,.5)
add(c['wait']+.04,thud(),.4)
for q in(0,.16):add(c['wait']+.42+q,_wh(.14,900,6000),.6);add(c['wait']+.50+q,snap(),.7)
# treatment
pops(c['inh'],c['stop'],12,.18,500,1000);add(c['stop']+.02,whoosh(.2,300,3000),.4);add(c['stop']+.18,clang(),.6);add(c['stop']+.18,thud(),.8)
for i in range(6):add(c['run']+.1+i*.22,drop(700+30*(i%2)),.24,-.2)
crackle(c['run']+.5,c['musc'],16,.22);rush(c['vein'],c['musc'],.16)
add(c['musc']+.1,grind(.4),.25);cloth(c['musc']+.4,.3);crackle(c['musc']+.4,c['call'],18,.2);add(c['musc']+1.1,rev(thud()),.3)
add(c['call']+.03,cog(),.6,-.4);add(c['call']+.08,wood(),.6,-.4)
for i in range(5):add(c['spec']-.05+i*.11,key(),.55,.2);add(c['spec']-.05+i*.11,tk(),.4,.2)
for i in range(2):add(c['right']-.1+i*.42,servo(.26)*.4,.14,.1)
# back
add(c['never']+.02,wood(),.6);add(c['never']+.10,key(),.7,.3);add(c['never']+.21,key(),.9,.4);pops(c['never']+.3,c['stuck'],7,.08,300,700)
o=c['stuck']-1.;stuck(c['stuck'],END,o,.6);add(c['stuck']+.12,clang(),.5,.3);cloth(END+.12,.35);add(END+.42,squelch(300,.1),.18);add(END+.45,snap(),.2)
done('/home/claude/px/vid/brokenwheel/mix.wav',[(c['but'],c['most']),(c['every'],c['vom']),(c['high'],c['wait'])])
