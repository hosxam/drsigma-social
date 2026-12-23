import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('greyhairs','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F,math
c=C;U=rng.uniform;nz=lambda d:rng.standard_normal(int(d*sr))
for k in('back','first','post','teach','runr','so2','worn','none1','betw','hair','hurt','found','most','ask','weak','fever','wl','canc','fall','night','yes','urine','emer','none','noscan','nobed','move','treat'):cut(c[k])
cut(c['look']+.42);cut(c['urine']+.62)
env=lambda t,d,a=.02,r=.05:np.clip(t/a,0,1)*np.clip((d-t)/r,0,1)
def slap():t=T(.22);return bp(nz(.22),500,5200)*np.exp(-t*38)+.9*np.sin(2*np.pi*(120*t-120*t*t))*np.exp(-t*30)
def step(g=1.):t=T(.10);return (bp(nz(.10),180,900)*np.exp(-t*60)+.35*bp(nz(.10),1800,5000)*np.exp(-t*120))*g
def scrape(d,l=1500,h=5200):t=T(d);return bp(nz(d),l,h)*env(t,d)*(.6+.4*np.sin(2*np.pi*19*t))
def hum(d,f=100):t=T(d);return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*3*t)+.25*np.sign(np.sin(2*np.pi*f*t)))*env(t,d,.03,.08)
def flap():t=T(.14);return bp(nz(.14),300,2600)*np.exp(-t*26)*np.minimum(1,t*200)
def creak(d=.35):t=T(d);return bp(np.sign(np.sin(2*np.pi*(62+30*t/d)*t)),500,2600)*env(t,d,.03,.1)
def birds(a,b):
    t=a+.15
    while t<b-.15:
        f=U(3100,4300);q=T(.05);add(t,np.sin(2*np.pi*(f*q+U(-9000,9000)*q*q))*np.sin(np.pi*q/.05)**2,.022,U(-.8,.8));t+=U(.09,.42)
def walk_(a,b,per,g=.20,off=0.):
    t=math.ceil((a-off)/per*2)/2*per+off
    while t<b-.05:add(t,step(),g,U(-.25,.25));t+=per/2
def pulse(a,b,per=.67,g=.16):
    for t in np.arange(a,b,per):add(t,thud(),g)
def knock(g=.3):t=T(.07);return bp(nz(.07),250,1500)*np.exp(-t*75)
# 1 the film slaps on the light box, tubes flicker, the pen squeaks round
add(-0.0,whoosh(.14,500,4000),.35);add(.11,slap(),.85);add(.13,hum(2.3),.020)
add(.13,snap(),.22)
add(.38,scrape(.44,1800,6000),.16);add(c['bulg'],thud(),.35);pulse(c['back']+.1,c['first']-.1);add(c['case']+.05,knock(),.5);add(c['case']+.20,knock(),.4)
# 2 the lane
birds(c['first'],c['look']);walk_(c['first'],c['teach'],1.0);walk_(c['teach'],c['runr'],1.0,.13);walk_(c['runr'],c['look'],.62,.30);add(c['first']+.3,servo(1.5),.05);add(c['first']+.3,hiss(1.5),.025);add(c['look'],servo(.36),.08);add(c['look'],whoosh(.36),.25)
for a in(c['look']+.42,c['so2'],c['worn']):add(a,hiss(.45),.05);add(a+.32,scrape(.20,2200,6500),.10);add(a+.50,snap(),.45)
birds(c['none1'],c['betw']);walk_(c['none1'],c['betw'],.62,.16)
for i in range(3):add(c['none1']+.10+i*.10,drop(520),.10,(-.5,0,.5)[i]);add(c['none1']+.58+i*.2,snap(),.5,(-.5,0,.5)[i])
# 3 the disc
add(c['betw'],whoosh(.45,200,1800),.35)
for i in range(2):
    t=c['soft']+.10+.62*i;q=T(.30);add(t+.08,bp(nz(.30),160,900)*np.sin(np.pi*q/.30)**2,.30);add(t+.36,whoosh(.22,200,1400,0),.14)
for t in np.arange(c['years'],c['spread']+.6,.35):add(t,whoosh(.16,900,4200),.07,U(-.6,.6))
r=c['dry']
while r<c['spread']+.05:add(r,bp(nz(.03),1500,7000)*np.exp(-T(.03)*180),U(.10,.26),U(-.4,.4));r+=U(.03,.11)
add(c['flat'],creak(.42),.10);add(c['flat']+.1,thud(),.34);add(c['spread']+.05,creak(.35),.07);add(c['spread']+.15,scrape(.4,250,1400),.14)
for t in np.arange(c['hair']+.05,c['hair']+.9,.055):add(t,bp(nz(.02),2500,8000)*np.exp(-T(.02)*240),.12,U(-.5,.5))
add(c['hurt']+.25,snap(),.5)
# 4 the scan and the pain
add(c['found'],hum(c['most']-c['found']),.018);pulse(c['didnt']-.4,c['most']-.1);add(c['didnt']-.55,flap(),.4)
for d in(0,.16):add(c['didnt']+.12+d,whoosh(.16,900,6000),.45);add(c['didnt']+.18+d,snap(),.8)
t=c['most']+.25
while t<c['settle']:add(t,knock(),.16,U(-.5,.5));add(t+.13,whoosh(.08,700,5000),.10);t+=.21
pulse(c['most']+.1,c['settle'],.67,.12);add(c['settle']+.05,breath(.9,0),.10)
# 5 the flags
for i,k in enumerate(F.FT):add(k,flap(),.5,-.6+i*.24);add(k+.12,flap(),.25,-.6+i*.24)
add(c['weak']+.12,scrape(.3,200,1200),.20);add(c['weak']+.42,thud(),.45);add(c['numb'],hiss(.6),.04)
q=T(.36);add(c['fever']+.02,bp(nz(.36),400,2400)*(q/.36)**1.5,.12)
for i in range(9):add(c['wl']+.08+.057*i,key(),.35)
add(c['canc']+.02,scrape(.2,500,3000),.35);add(c['canc']+.20,slap(),.40);add(c['fall']+.02,whoosh(.46,200,2600),.40);add(c['fall']+.46,thud(),.9);add(c['fall']+.48,slap(),.35);add(c['fall']+.2,creak(.3),.12);pulse(c['night']+.1,c['yes']-.1,.45,.24)
add(c['yes']+.15,servo(1.1),.10);add(c['yes'],hum(c['urine']-c['yes'],70),.022)
for t in np.arange(c['yes']+.3,c['urine'],.21):add(t,knock(),.20)
add(c['quick'],whoosh(.3),.4)
# 6 the emergency
q=T(.42);add(c['urine']+.05,bp(nz(.42),150,900)*(q/.42)**2,.5);add(c['urine']+.45,thud(),.7);add(c['urine']+.57,slap(),.45)
for i in range(7):add(c['urine']+.75+i*.17,drop(300-14*i),.10,U(-.3,.3))
add(c['nleg'],whoosh(.5,200,1500,0),.2);add(c['emer'],thud(),.9);add(c['emer']+.02,slap(),.6)
for t in np.arange(c['emer']+.08,c['none']-.12,1/3.):add(t,beep(880,.12),.05)
# 7 up and walking
for i in range(6):add(c['none']+.12+i*.04,flap(),.22,-.6+i*.24)
for a in(c['noscan']+.42,c['nobed']+.36):
    for d in(0,.16):add(a+d,whoosh(.16,900,6000),.42);add(a+.06+d,snap(),.75)
birds(c['move'],c['treat']);walk_(c['move'],c['treat'],1.0,.28);walk_(c['treat'],F.LAST,1.02,.30);add(c['treat'],hum(F.LAST-c['treat']),.014)
b=c['notpic']+.50;add(b,snap(),.6);add(b,snap(),.4,.3);add(b+.05,whoosh(.5,300,2600,0),.30);add(b+.60,slap(),.45);add(F.LAST+.02,whoosh(.2,500,4000),.25)
done('/home/claude/px/vid/greyhairs/mix.wav')
