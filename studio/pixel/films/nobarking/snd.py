import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('nobarking','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C
def nzb(d,l,h):t=T(d);return bp(rng.standard_normal(len(t)),l,h)
_wh=whoosh
def whoosh(d=.4,l=300,h=3500,up=1):
    if h>1300:return _wh(d,l,h,up)
    t=T(d);return nzb(d,l,h)*np.sin(np.pi*t/d)**2
def tap(p=0):t=T(.05);return nzb(.05,900,4200)*np.exp(-t*110)+.5*np.sin(2*np.pi*(320*t))*np.exp(-t*90)
def paper(d):t=T(d);return (nzb(d,900,5200)*(.5+.5*np.abs(np.sin(2*np.pi*11*t))))*np.minimum(1,np.minimum(t,d-t)*8)
def clink():t=T(.12);n=rng.standard_normal(len(t));return bp(n,3200,7500)*np.exp(-t*50)
def flow(d,l=250,h=2200):t=T(d);return nzb(d,l,h)*np.minimum(1,np.minimum(t*8,(d-t)*8))*(.7+.2*np.sin(2*np.pi*1.7*t)+.1*np.sin(2*np.pi*4.3*t))
def crackle(d):t=T(d);return nzb(d,2200,8000)*(np.abs(bp(rng.standard_normal(len(t)),15,70))*7).clip(0,1)**1.5*np.minimum(1,np.minimum(t*6,(d-t)*6))
def squeeze(d=.6):t=T(d);s=(np.sin(2*np.pi*(70*t-30*t*t))>.5).astype(float);return bp(s+.4*rng.standard_normal(len(t)),180,1800)*np.sin(np.pi*t/d)
def heartb():t=T(.13);return np.sin(2*np.pi*(95*t-120*t*t))*np.exp(-t*30)+.2*nzb(.13,150,700)*np.exp(-t*40)
def wind(d):t=T(d);return nzb(d,180,900)*(.6+.4*np.sin(2*np.pi*.5*t))*np.minimum(1,np.minimum(t*4,(d-t)*4))
def crossx(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+.06+d,snap(),.8)


def ticks(t0,n,dt,g=.4):
    for i in range(n):add(t0+i*dt,snap(),g*(1 if i%2 else .75))
def bark(v=1.):
    """dog: rough throat burst, falling, with a breath of noise"""
    d=.24;t=T(d);f=330*np.exp(-t*3.2)+150;ph=2*np.pi*np.cumsum(f)/sr;s=np.tanh(2.2*np.sin(ph+1.2*np.sin(ph*.5)))+.5*np.sign(np.sin(ph*1.01));n=rng.standard_normal(len(t));e=np.minimum(1,t*90)*np.exp(-t*13);return (bp(s,300,2300)*.9+bp(n,500,3600)*.7+bp(s,900,1500)*.7)*e*v
def night(d):
    """crickets far away and a light wind"""
    t=T(d);g=(np.sin(2*np.pi*13*t)>.2)*(np.sin(2*np.pi*.9*t)>-.2);return nzb(d,4200,5200)*gaussian(g)*.55*np.minimum(1,np.minimum(t*5,(d-t)*5))+wind(d)*.5
def gaussian(g):return np.convolve(g.astype(float),np.ones(300)/300,'same')
def wood():t=T(.18);return np.sin(2*np.pi*(190*t-160*t*t))*np.exp(-t*30)+.6*nzb(.18,500,2600)*np.exp(-t*45)
def chain(d=.5):
    a=np.zeros(int(d*sr))
    for i in range(9):k=clink()*.6;j=int(rng.uniform(0,d-.13)*sr);a[j:j+len(k)]+=k*rng.uniform(.3,1)
    return a
def sand(d):t=T(d);return nzb(d,3000,8500)*(.7+.3*np.sin(2*np.pi*5*t))*np.minimum(1,np.minimum(t*5,(d-t)*5))
def squish(d=.10):t=T(d);return nzb(d,300,1600)*np.sin(np.pi*t/d)**2
for t in F.CT:cut(t)
beepq=lambda t,g=.22:add(t,beep(1900,.09),g)
add(0,whoosh(.18,400,3000,0),.4);add(.17,wood(),.8);add(.33,clink(),.25)
for t in(.32,.80,1.27):beepq(t)
add(.36,whoosh(.28,300,2500,0),.45);add(.63,wood(),1.1);add(.63,thud(),.9);add(.66,clink(),.35);add(.75,sand(c['bed']-.75),.12)
a=c['most'];add(a+.33,whoosh(.18,500,3000,0),.3);add(a+.50,wood(),.55);add(a+.52,clink(),.3)
a=c['bed'];add(a,nzb(.7,300,1600)*np.hanning(int(.7*sr)),.30);add(a+.3,breath(.8),.18)
a=c['so'];add(a+.02,whoosh(.25,250,2200),.4);add(a+.24,thud(),.5);add(a+.2,sand(c['nine']-a-.2),.22);add(a+.4,breath(.7),.22)
a=c['nine']
for i in range(9):add(a+.05+i*.069,paper(.07),.55);
for i in range(5):add(a+.2+i*.417,drop(560),.16)
a=c['hits'];add(a,flow(c['but']-a,150,900),.2)
for i in range(9):add(a+.1+i*.09,squish(),.5);add(a+.12+i*.09,drop(380+30*(i%4)),.12,rng.uniform(-.5,.5))
add(a+.35,thud(),.5);add(a+.4,crackle(.5),.25)
a=c['but'];add(a+.35,whoosh(.85,160,1500),.5);add(a+.28,thud(),.35)
a=c['white'];add(a,flow(c['lining']-a,200,1500),.3)
for i in range(20):add(a+.03+i*.05+.0006*i*i,drop(420+50*(i*3%5)),.10*(1-i/24),rng.uniform(-.6,.6))
add(a+.4,crackle(.95),.35);add(a+.5,whoosh(.9,200,1700,0),.4)
a=c['lining'];add(a+.05,squeeze(.45),.35);add(a+.05,whoosh(.45,200,1600),.35);add(a+.52,flow(.75,200,1400),.25)
for i in(0,1):add(a+.80+i*.14,squish(.14),.8);add(a+.84+i*.14,thud(),.35)
a=c['farm'];add(a,night(c['bact']-a),.42)
a=c['fence']
for i in range(6):add(a+.10+i*.15,crackle(.12),.5);add(a+.28+i*.15,wood(),.85,(-1)**i*.3)
a=c['dogs'];add(a+.1,whoosh(.9,120,700),.3);add(a+.35,chain(.6),.6);add(a+.8,squeeze(.4),.08)
a=c['bact'];add(a,flow(c['walk']-a,250,2000),.28)
for i in range(30):add(a+.05+i*.094,squish(.06),.28,rng.uniform(-.7,.7))
add(c['brk']+.05,whoosh(.8,160,1200),.25)
a=c['walk'];add(a,flow(c['into']-a+.1,200,1500),.24)
for i in range(18):add(a+.05+i*.12,tap(),.38,rng.uniform(-.5,.5))
a=c['into'];add(a-.2,whoosh(.7,150,1300),.45);add(a,flow(c['nob']-a,120,800),.5)
for i in range(3):add(a+.1+i*.45,heartb(),.55)
a=c['nob'];add(a,night(c['red']-a),.45)
for i in range(9):add(a+.1+i*.135,tap(),.28,rng.uniform(-.6,.6))
add(a+.75,chain(.3),.25)
a=c['red'];add(a,nzb(.35,400,2600)*np.hanning(int(.35*sr)),.3);add(a+.1,whoosh(.8,300,2200),.2)
a=c['pus'];add(a+.02,whoosh(.18,300,2500,0),.35);add(a+.18,nzb(.12,300,2000)*np.hanning(int(.12*sr)),.7)
a=c['wc'];add(a,flow(c['fever']-a,120,900),.46)
for i in range(4):add(a+.1+i*.62,heartb(),.6);add(a+.26+i*.62,heartb(),.3)
for i in range(7):add(c['almost']+.02+i*.09,drop(760-50*i),.09)
a=c['fever'];add(a+.05,whoosh(.23,300,2400,0),.35);add(a+.27,thud(),.35);add(a+.5,breath(.8),.2)
for i in range(3):beepq(a+.3+i*.476,.2)
a=c['hus'];add(a+.05,nzb(.5,250,1400)*np.hanning(int(.5*sr)),.3);add(a+.35,breath(.7),.3);add(c['lets'],paper(.14),.4);add(c['lets']+.02,thud(),.45)
a=c['ward'];add(a,flow(c['no']-a,300,1300),.07);ticks(a+.05,4,.5,.22);add(c['wait'],paper(.14),.4);add(c['wait']+.02,thud(),.45)
add(c['no']-.05,whoosh(.2,300,2600),.35);crossx(c['no']+.06);crossx(c['no2'])
a=c['goes'];add(a+.10,servo(.45),.12);add(a+.10,flow(.5,700,3800),.25)
for i in range(6):add(a+.05+i*.22,tap(),.6,(-1)**i*.15);add(a+.05+i*.22,thud(),.25)
a=c['blood'];add(a+.02,clink(),.5);add(a+.14,clink(),.45);add(a+.05,flow(.5,300,1800),.4)
a=c['abx']
for i in range(2):add(a+.12+i*.31,drop(600),.2)
add(a+.62,flow(c['within']-a-.62,300,2200),.25);add(a+.7,whoosh(.8,250,1600),.3)
a=c['within'];add(a,flow(c['count']-a,200,1700),.42);add(a+.35,snap(),.8);add(a+.36,thud(),.45)
for i in range(9):add(a+.1+i*.08,squish(.07),.35,rng.uniform(-.6,.6))
a=c['count'];add(a,servo(c['small']-a),.13);add(a,flow(c['small']-a,200,900),.25);ticks(a+.1,6,.2,.3)
a=c['small'];add(a+.1,breath(.8),.28)
a=c['but2'];add(a,night(F.LAST-a),.45)
for i,t in enumerate(F.BARK):add(t+.01,bark(),1.25 if i!=1 else .9,-.15);add(t+.17,bark(.35),.35,.4);add(t+.02,chain(.2),.12)
add(F.LAST,whoosh(F.DUR-F.LAST,300,2600),.3)
done('/home/claude/px/vid/nobarking/mix.wav',[(c['white'],c['farm']),(c['bact'],c['nob']),(c['wc'],c['fever']),(c['within'],c['count'])])
