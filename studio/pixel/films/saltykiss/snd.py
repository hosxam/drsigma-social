import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('saltykiss','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
def squelch(f=260,d=.14):t=T(d);return (np.sin(2*np.pi*(f*t+900*t*t))*.6+bp(rng.standard_normal(len(t)),250,1500)*.7)*np.exp(-t*26*.14/d)*np.minimum(1,t*300)
def cloth(d):t=T(d);n=rng.standard_normal(len(t));return bp(n,900,5200)*(.55+.45*np.sin(2*np.pi*23*t+3*np.sin(2*np.pi*5*t)))*np.sin(np.pi*t/d)**.7
def grain():t=T(.045);return bp(rng.standard_normal(len(t)),rng.uniform(2600,4200),rng.uniform(6500,11000))*np.exp(-t*rng.uniform(110,220))
def grains(a,b,n,g=.2):
    for i in range(n):add(a+(b-a)*rng.random(),grain(),g*rng.uniform(.4,1.2),rng.uniform(-.7,.7))
def kiss():
    t=T(.10);n=rng.standard_normal(len(t));a=bp(n,900,3800)*np.sin(np.pi*t/.10)**2*.45;t=T(.07);b=(bp(rng.standard_normal(len(t)),1300,5200)*1.2+np.sin(2*np.pi*(700*t+6000*t*t))*.5)*np.exp(-t*70);return np.concatenate([a,b])
def bed(a,b,l,h,g):n=int((b-a)*sr);q=np.arange(n)/sr;add(a,bp(rng.standard_normal(n),l,h)*np.minimum(1,np.minimum(q*5,(n/sr-q)*5)),g)
def pops(a,b,n,g=.10,f0=500,f1=1500):
    for i in range(n):add(a+(b-a)*i/n+rng.uniform(0,.03),drop(rng.uniform(f0,f1)),g*rng.uniform(.5,1),rng.uniform(-.8,.8))
def gurgle(a,b,g=.12,rate=9):
    for i in range(int((b-a)*rate)):add(a+i/rate+rng.uniform(0,.06),squelch(rng.uniform(110,330),rng.uniform(.10,.22)),g*rng.uniform(.4,1.2),rng.uniform(-.7,.7))
def crack():t=T(.35);n=rng.standard_normal(len(t));return bp(n,500,7000)*(np.exp(-t*60)+.6*np.exp(-np.abs(t-.07)*120)+.4*np.exp(-np.abs(t-.15)*140))+.8*np.sin(2*np.pi*(110*t-90*t*t))*np.exp(-t*20)
def cough(g=1.):
    t=T(.20);n=rng.standard_normal(len(t));e=np.minimum(1,t*180)*np.exp(-t*17);return g*(bp(n,450,1100)+.7*bp(n,1500,3200)+.35*np.sin(2*np.pi*(330*t-300*t*t))*(1+.5*np.sin(2*np.pi*31*t)))*e
for k in('look','takes','uses','him','so','same','keeps','panc','fat','eats','grow','wet','one','collect','sixty','today','kiss'):cut(c[k])
bed(0,c['look'],200,900,.012)
def smack(a):add(a-.10,kiss(),.95);add(a-.25,cloth(.3),.16);grains(a+.02,a+.55,26,.42)
smack(.27);add(c['he']+.1,cloth(.4),.14);add(c['he']+.35,breath(.5),.10);grains(c['why']-.6,c['look'],14,.16);add(c['why']-.1,whoosh(.9,250,2600),.22)
# gland, duct
gurgle(c['look']+.2,c['takes'],.09,8);pops(c['sweat'],c['takes'],16,.10);add(c['look']+.7,whoosh(.8,200,1800,0),.22)
bed(c['takes'],c['uses'],250,1300,.05);pops(c['takes'],c['uses'],15,.15,700,1600);grains(c['takes'],c['uses'],14,.15)
# gate
add(c['uses']+.05,squelch(200,.25),.3);i=0;x=c['uses']+.12
while x<c['him']-.05:add(x,drop(620+60*(i%4)),.18,.3*(-1)**i);x+=.21;i+=1
add(c['him']+.12,squelch(130,.25),.5);add(c['him']+.28,thud(),.6);add(c['broken'],crack(),1.0);add(c['broken']+.01,thud(),.7)
for i in range(6):add(c['him']+.35+i*.17,snap(),.28,rng.uniform(-.5,.5));add(c['broken']+.08*i,grain(),.3)
grains(c['so'],c['same'],70,.32);gurgle(c['so'],c['now'],.08,6)
add(c['now']-.05,snap(),.5);add(c['now']-.03,thud(),.3)
for d in(0,.16):add(c['now']+.34+d,whoosh(.16,900,6000),.45);add(c['now']+.42+d,snap(),.8)
# everywhere
add(c['same']+.05,rev(whoosh(.36,300,3000),.5,.3),.3)
for j in range(7):add(c['every']-.75+j*.10,squelch(300-20*j,.10),.4,-.5+.17*j);add(c['every']-.75+j*.10,snap(),.35,-.5+.17*j)
add(c['lung']+.1,whoosh(.6,200,3000),.4);add(c['lung'],breath(.6),.25)
# airway
bed(c['keeps'],c['without'],400,1600,.05);pops(c['keeps']+.1,c['without'],14,.14,600,1500)
add(c['without']+.05,crack(),.55);add(c['without']+.1,thud(),.5)
for i in range(6):add(c['without']+.2+i*.24,squelch(150-12*i,.34),.55,rng.uniform(-.4,.4))
bed(c['glue'],c['panc'],90,420,.09)
for i in range(15):add(c['germ']+.08+i*.085,squelch(rng.uniform(240,460),.12),.32,rng.uniform(-.7,.7))
add(c['stay'],breath(.8),.14);gurgle(c['stay'],c['panc'],.10,8)
# pancreas
pops(c['panc']+.1,c['blocks'],12,.13,600,1300)
for i in range(8):add(c['blocks']+.05+i*.115,squelch(170-10*i,.24),.5,-.4+.1*i)
add(c['blocks']+.95,thud(),.55)
# bowel : pours through
bed(c['fat'],c['eats'],250,1700,.13);gurgle(c['fat'],c['eats'],.20,12);pops(c['thru'],c['eats'],8,.12,300,700)
# bottle : gulps
x=c['eats']+.12;i=0
while x<c['grow']-.05:add(x,squelch(230+30*(i%2),.13),.42);add(x+.1,drop(330),.18);x+=.285;i+=1
add(c['grow']+.0,cloth(.2),.35);add(c['grow']+.12,snap(),.5)
t_=T(.42);add(c['grow']+.12,bp(rng.standard_normal(len(t_)),2600,6000)*(.5+.5*np.sin(2*np.pi*26*t_))*np.sin(np.pi*t_/.42)**.4,.22)
# name tags
add(c['wet']+.38,cough(),.30);add(c['wet']+.70,cough(.8),.28);gurgle(c['wet']+.45,c['wet']+.9,.10,12)
for k in(c['wet']+.30,c['greasy'],c['small']):add(k,cloth(.13),.4);add(k+.05,snap(),.7);add(k+.05,thud(),.35)
add(c['greasy']+.2,squelch(120,.4),.35)
for i in range(3):add(c['three']+.12+i*.18,cloth(.3),.35,[.5,-.5,.5][i]);add(c['three']+.42+i*.18,snap(),.6,[.5,-.5,.5][i])
add(c['three']+.7,cloth(.9),.22)
q=c['one'];add(q+.02,whoosh(.36,400,5000),.6)
for i in range(3):add(q+.34+i*.05,snap(),.9,-.4+.4*i);add(q+.34+i*.05,thud(),.6)
add(q+.36,crack(),.35)
# sweat test
add(c['collect']+.05,cloth(.25),.3);add(c['collect']+.22,snap(),.6);pops(c['collect']+.3,c['sixty']-.2,22,.13,400,1000);bed(c['collect']+.3,c['sixty'],900,2600,.03)
for i in range(14):add(c['sixty']+.02+i*.03,key(),.5,.2)
bed(c['sixty'],c['sixty']+.5,400,2400,.12);add(c['sixty']+.42,thud(),1.0);add(c['sixty']+.42,snap(),.8);add(c['sixty']+.44,rev(whoosh(.5,150,1500,0),.7,.5),.4);gurgle(c['sixty']+.5,c['today'],.12,9)
# drug
l=c['drugs']+.35;add(c['today']+.15,whoosh(l-c['today']-.15,250,2600),.35)
for i in(0,.1):add(l+i,squelch(300,.18),.6);add(l+i,snap(),.8);add(l+i,thud(),.4)
add(l+.18,rev(squelch(190,.4),.5,.3),.6);bed(l+.4,c['kiss'],500,2600,.06);pops(l+.5,c['kiss'],7,.18,650,1000)
smack(c['kiss']+.30);bed(c['kiss'],D,200,900,.012);add(c['kiss']+.8,breath(1.2),.10);grains(c['had'],D-.5,14,.14);add(D-.55,cloth(.45),.14)
done('/home/claude/px/vid/saltykiss/mix.wav',((c['look'],c['uses']),(c['keeps'],c['panc']),(c['fat'],c['eats'])))
