import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('onedrop','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
def nzb(d,l,h):t=T(d);return bp(rng.standard_normal(len(t)),l,h)
_wh=whoosh
def whoosh(d=.4,l=300,h=3500,up=1):
    if h>1300:return _wh(d,l,h,up)
    t=T(d);return nzb(d,l,h)*np.sin(np.pi*t/d)**2
def latch():t=T(.06);return bp(rng.standard_normal(len(t)),1600,5200)*np.exp(-t*110)
def paper(d=.22):t=T(d);return nzb(d,1400,8000)*np.exp(-t*16)*(.6+.4*np.abs(np.sin(2*np.pi*31*t)))
def squelch(f=260,d=.14):t=T(d);return (np.sin(2*np.pi*(f*t+900*t*t))*.6+nzb(d,250,1500)*.7)*np.exp(-t*26)*np.minimum(1,t*300)
def stretch(d=.5):t=T(d);return nzb(d,90,520)*(.6+.4*np.sin(2*np.pi*19*t))*np.sin(np.pi*t/d)*1.6
def tickk():t=T(.03);return nzb(.03,2200,7000)*np.exp(-t*190)
def bubble(f=300):t=T(.09);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*34)*np.minimum(1,t*500)
def pat():t=T(.2);return np.sin(2*np.pi*(210*t-260*t*t))*np.exp(-t*30)+.8*bp(rng.standard_normal(len(t)),500,3200)*np.exp(-t*60)
def metal(f=2100):t=T(.18);return bp(rng.standard_normal(len(t)),f*.8,f*1.5)*np.exp(-t*34)
def cloth(d=.5):t=T(d);return nzb(d,900,5200)*np.sin(np.pi*t/d)**1.4*(.6+.4*np.abs(np.sin(2*np.pi*7*t)))
def fire(d):
    t=T(d);a=nzb(d,120,900)*.5
    for i in range(int(d*34)):q=int(rng.uniform(0,len(t)-1500));a[q:q+1300]+=bp(rng.standard_normal(1300),1200,7000)*np.exp(-np.arange(1300)/140)*rng.uniform(.4,1.6)
    return a*np.minimum(1,np.minimum(t*8,(d-t)*8))
def crossx(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+.06+d,snap(),.8)
for k in('ten','why','sixty','hurt','womb','after','est','fat','layer','ves','most','wait','time','scan','samp','both','thick','only','smear','end','gift'):cut(c[k])
# the drop lands
add(0,whoosh(.24,400,2600),.4);add(.26,rev(pat()),1.);add(.27,squelch(190,.2),.6);[add(.36+.05*i,bubble(500+90*i),.10,-.4+.2*i) for i in range(5)]
a,b=c['ten']+.05,c['why']-.45
for i in range(1,11):t=a+(b-a)*(i-.15)/10;add(t,paper(.18),.55,.5*(-1)**i);add(t+.03,latch(),.25)
z=c['book'];add(z-.13,whoosh(.16,500,4000),.5);add(z,rev(thud()),1.);add(z,snap(),.8)
add(c['sixty']+.1,breath(.7),.12);add(c['stop']+.05,cloth(.7),.45);add(c['stop']+.72,thud(),.3)
# inside
add(c['womb'],whoosh(1.2,120,1100),.6);add(c['after'],nzb(2.4,90,420)*np.sin(np.pi*T(2.4)/2.4)**2,.35)
add(c['some'],stretch(.7),.5);add(c['grow'],squelch(170,.2),.8)
for i in range(16):add(c['but']+.3+i*.12,bubble(rng.uniform(420,760)),.10,rng.uniform(-.7,.7))
for i in range(20):add(c['est']+.05+i*.045+.34,metal(rng.uniform(1700,2900)),.34,-.45)
add(c['bal'],stretch(.5),.5);add(c['bal']+.1,metal(900),.5,-.3);add(c['bal']+.4,thud(),.5,-.4)
for i in range(16):add(c['fat']+.05+i*.075,bubble(rng.uniform(260,520)),.20,rng.uniform(-.7,.7))
e=c['crowd']-.30
for i in range(6):t=c['layer']+(e-c['layer'])*(i+.05)/6;add(t,stretch(.32),.8);add(t+.1,squelch(230-16*i,.16),.7,-.3+.12*i)
for i in range(12):add(c['cells']+.02+i*.10,squelch(rng.uniform(110,190),.13),.30+.02*i,rng.uniform(-.5,.5))
add(c['cells'],nzb(1.3,60,260)*np.sin(np.pi*T(1.3)/1.3),.5)
add(c['frag'],stretch(.5),.5);z=c['brk'];add(z,snap(),1.);add(z,squelch(140,.3),1.);add(z+.12,whoosh(.6,160,1200),.45);add(c['drop']+.20,drop(420),.30);add(c['drop']+.22,whoosh(.4,300,1800,0),.3)
# drops on cloth
for i in range(9):add(c['most']-.02+.03*i,pat(),.32,-.4+.1*i);add(c['harm']-.45+.05*i,latch(),.30,-.4+.1*i)
add(c['out'],whoosh(.4,300,2600),.35);add(c['out']+.42,whoosh(.53,250,2200),.45,-.3);add(c['out']+.98,whoosh(.47,250,2400),.45,.3);add(c['same'],thud(),.6);add(c['same'],latch(),.5)
d=c['time']-c['wait'];add(c['wait']-.02,fire(d+.05),.42);add(c['wait']+.03,snap(),.4);crossx(c['second']-.05)
z=c['time']
for j in(0,.42,.84):add(z+.02+j,servo(.30),.10)
add(z+.3,thud(),.3)
add(c['scan'],whoosh(.6,900,6000),.25);[add(c['scan']+.12*i,tickk(),.4,-.3+.12*i) for i in range(6)]
z=c['samp'];add(z-.05,whoosh(.62,300,2400),.45);add(z+.56,squelch(200,.2),.6);add(z+.6,nzb(.75,700,3200)*np.minimum(1,T(.75)*6),.12);[add(z+.65+.09*i,bubble(300+20*i),.16) for i in range(8)]
z=c['both'];add(z+.10,thud(),.7);add(z+.24,latch(),.8,-.4);add(z+.48,latch(),.8,.4)
z=c['thick'];add(z+.35,tickk(),.8);add(z+.66,latch(),.6);[add(z+.15*i,tickk(),.16) for i in range(10)]
z=c['only'];add(z+.05,servo(.3),.08);add(z+.36,latch(),.8);add(z+.4,squelch(130,.25),.4)
z=c['smear'];add(z,whoosh(.36,300,2600),.4);[add(z+.4+.28*i,cloth(.24),.22,-.2+.2*(i%3)) for i in range(10)];add(c['count'],thud(),.6);add(c['neck']+.1,whoosh(.4,300,2000),.25)
add(c['end']+.15,breath(.9),.14);add(c['early'],breath(.8),.12);add(c['gift']-.2,whoosh(.7,300,2400),.35);add(c['gift']+.45,stretch(.5),.2);add(D-.17,whoosh(.17,500,2800),.35)
done('/home/claude/px/vid/onedrop/mix.wav',((c['womb'],c['est']),(c['layer'],c['most']),(c['samp'],c['both'])))
