import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('heavywomb','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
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
def hearts(a,b,g=.5):
    tt=np.arange(a,b,.004);ph=np.array([F.PH(x) for x in tt])
    for k in range(int(np.ceil(F.PH(a))),int(F.PH(b))+1):
        i=np.searchsorted(ph,k+.02)
        if i<len(tt):add(tt[i],heartb(),g);add(tt[i]+.13,heartb(),g*.45)
def cloth(d=.3):return nzb(d,300,2000)*np.hanning(int(d*sr))[:len(T(d))]
def cryb(d=.55):
    """a newborn's cry made of filtered noise and a rough voice"""
    t=T(d);f=430+90*np.sin(np.pi*t/d)+9*np.sin(2*np.pi*27*t);ph=np.cumsum(f)/sr;s=sum(np.sin(2*np.pi*ph*k)/k**.7 for k in(1,2,3,4,5,6));return (.8*bp(s,500,4200)+.25*nzb(d,900,3800))*np.minimum(1,np.minimum(t*18,(d-t)*9))*.35
for k in F.CT[:-1]:cut(c[k])
cut(F.LOOP)
add(0,wind(c['im']),.10);add(.20,cloth(.3),.6);add(.40,thud(),.4);add(.42,breath(.5),.45);add(.3,whoosh(.9,150,1100,0),.45);hearts(.1,c['im'],.30);ticks(.5,5,.17,.18)
a=c['im'];add(a,cloth(.3),.4);add(a+.15,breath(.6),.4)
a=c['what'];add(a,whoosh(.8,150,1100,0),.5);ticks(a+.05,7,.1,.4);add(a+.85,thud(),.5)
a=c['two'];add(a+.10,clink(),.5);add(a+.40,thud(),.8);add(a+.42,flow(.3,140,800),.4);add(a+.66,clink(),.5);add(a+.96,thud(),.9);add(a+.98,flow(.35,140,800),.4)
a=c['first'];add(a+.02,whoosh(.4,500,3200),.35);add(a+.42,snap(),.45);add(a+.45,flow(.85,200,1400),.32)
for i in range(8):add(a+.5+i*.1,drop(560+40*(i%3)),.09)
add(c['numbs'],crackle(.3),.35);add(c['numbs']+.28,snap(),1.);add(c['numbs']+.29,thud(),.7);add(c['sil']-.45,crackle(.5),.3);add(c['sil']+.11,snap(),1.);add(c['sil']+.12,thud(),.8);add(c['sil']+.2,whoosh(.45,200,1500,0),.35)
a=c['keep'];add(a,squeeze(1.0),.5);add(a,crackle(1.),.18);add(a,flow(c['blood']-a,150,1100),.34);add(c['so']+.02,whoosh(.7,150,1100,0),.45);add(c['so']+.05,squeeze(.7),.35)
a=c['blood'];add(a,flow(c['sec']-a,120,800),.5);add(a+.1,whoosh(1.1,140,900,0),.4)
for i in range(10):add(a+.15+i*.15,drop(290+20*(i%4)),.09,rng.uniform(-.4,.4))
a=c['sec'];add(a,flow(c['brings']-a,120,650),.32);hearts(a,c['full'],.35);add(c['flat'],cloth(.35),.35);add(c['full']+.25,squeeze(.8),.6);add(c['ly']+.30,thud(),.85)
a=c['brings'];add(a,flow(.36,900,6000),.35);add(a,whoosh(.28,300,2400,0),.4);add(a+.28,thud(),1.);add(a+.30,squeeze(.3),.5)
for i in range(6):add(a+.55+i*.15,drop(700-40*(i%2)),.16)
a=c['less'];add(a,flow(c['sick']-a,150,900),.24)
for i in range(4):
    x=a+.05+i*.588
    if x<c['sick']-.2:add(x,heartb(),.75-.1*i);add(x+.16,heartb(),.35)
a=c['sick'];add(a+.05,breath(.7),.45);add(a,wind(c['lives']-a),.14)
a=c['lives'];hearts(a,c['fail'],.85);add(a,flow(c['fail']-a,120,600),.32);add(a+.2,whoosh(.8,150,1100,0),.4)
a=c['fail'];add(a+.05,cloth(.25),.3);add(a,wind(c['dose']-a),.16);ticks(a+.2,6,.2,.2)
a=c['dose'];add(a,whoosh(.35,500,3600),.4);add(a+.33,clink(),.5);add(a+.14,paper(.14),.4);crossx(c['no'])
a=c['open'];add(a,squeeze(.7),.4);add(a+.1,whoosh(1.,130,900,0),.5);add(a,flow(c['shift']-a,130,900),.4)
a=c['shift'];add(a+.08,cloth(.35),.5);add(a+.2,whoosh(.3,300,1800),.25);add(a+.35,squeeze(1.),.55);add(a+.4,cloth(.8),.35);add(c['off']+.25,whoosh(.5,250,2600),.5);add(c['off']+.25,flow(c['run']-c['off']-.2,250,1900),.5);add(c['off']+.42,thud(),.5)
a=c['run'];add(a+.05,cloth(.2),.4);add(a+.2,clink(),.35);add(a,flow(c['above']-a,300,2200),.24)
for i in range(4):add(a+.12+i*.17,drop(700+60*(i%2)),.22)
a=c['above'];add(a,whoosh(.28,500,3600),.4);add(a+.27,clink(),.5);add(a+.45,flow(.65,900,4200),.36);ticks(a+.5,5,.12,.3)
a=c['tight'];add(a+.1,squeeze(.9),.7);add(a,flow(c['check']-a,280,2000),.36);add(a+.95,thud(),.5)
a=c['check'];ticks(a+.05,4,.2,.45);add(a+.05,hiss(.6),.16);add(a+.32,snap(),.7);hearts(a,c['soon'],.5)
a=c['soon'];add(a+.2,breath(.9),.4);add(a+.1,whoosh(.8,250,2200),.25);hearts(a,c['then'],.3)
a=c['then'];add(a,cloth(.4),.35);add(c['cry']+.02,cryb(.36),.42);add(c['cry']+.42,cryb(.24),.3)
a=c['that'];add(a,cloth(.45),.3);add(a+.25,breath(.9),.3);hearts(a,F.LOOP,.25);add(F.LOOP,whoosh(.28,150,1100,0),.3)
done('/home/claude/px/vid/heavywomb/mix.wav',[(c['first'],c['numbs']),(c['keep'],c['brings']),(c['less'],c['sick']),(c['lives'],c['fail']),(c['open'],c['run']),(c['tight'],c['check'])])
