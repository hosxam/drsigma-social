import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('powercut','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=F.c;LOOP=F.LOOP
def nzb(d,l,h):t=T(d);return bp(rng.standard_normal(len(t)),l,h)
_wh=whoosh
def whoosh(d=.4,l=300,h=3500,up=1):
    if h>1300:return _wh(d,l,h,up)
    t=T(d);return nzb(d,l,h)*np.sin(np.pi*t/d)**2
def tap():t=T(.05);return nzb(.05,900,4200)*np.exp(-t*110)+.5*np.sin(2*np.pi*(320*t))*np.exp(-t*90)
def paper(d):t=T(d);return (nzb(d,900,5200)*(.5+.5*np.abs(np.sin(2*np.pi*11*t))))*np.minimum(1,np.minimum(t,d-t)*8)
def clink():t=T(.12);return bp(rng.standard_normal(len(t)),3200,7500)*np.exp(-t*50)
def flow(d,l=250,h=2200):t=T(d);return nzb(d,l,h)*np.minimum(1,np.minimum(t*8,(d-t)*8))*(.7+.2*np.sin(2*np.pi*1.7*t)+.1*np.sin(2*np.pi*4.3*t))
def wind(d):t=T(d);return nzb(d,180,900)*(.6+.4*np.sin(2*np.pi*.5*t))*np.minimum(1,np.minimum(t*4,(d-t)*4))
def hum(d,g0=1.,g1=1.):                      # mains hum with a rough edge, fades as the power goes
    t=T(d);return (np.sin(2*np.pi*100*t)+.4*np.sin(2*np.pi*200*t)+.35*nzb(d,90,420))*np.linspace(g0,g1,len(t))*np.minimum(1,np.minimum(t*6,(d-t)*6))
def doppler(a,b):                            # the swish of the probe, loud when the blood is fast, as drawn in the trace
    t=T(b-a);v=np.interp(t+a,F._T,F._V);up=nzb(b-a,500,2600)*np.clip(v,0,1)**1.3;dn=nzb(b-a,160,520)*np.clip(-v,0,1)*3.2;return (up+dn)*np.minimum(1,np.minimum(t*10,(b-a-t)*10))
def crossx(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+.06+d,snap(),.8)
def snapcal(t):add(t-.16,whoosh(.2,700,5000),.35);add(t,snap(),.8,-.4);add(t+.02,snap(),.7,.4);add(t+.02,thud(),.35)
for n in F.CUTL:cut(c[n] if isinstance(n,str) else n)
# scan
add(0,flow(c['every'],120,700),.20);snapcal(.24);add(c['head']+.72,clink(),.45);add(c['belly'],whoosh(.4,250,2400),.4);snapcal(c['belly']+.40);add(c['small'],whoosh(.35,200,1800),.35);add(c['small']+.35,thud(),.45);add(c['who'],whoosh(.45,200,1800,0),.35)
# the trace, under everything
for a,b,g in((c['every'],c['so'],.22),(c['so'],c['just'],.13),(c['just'],c['listen'],.16),(c['listen'],c['fails'],.62),(c['fails'],c['weak'],.4),(c['weak'],c['bed'],.66),(c['bed'],c['check'],.16),(c['check'],c['cut'],.30),(c['cut'],c['bring'],.34)):add(a,doppler(a,b),g)
a=c['every'];add(a,flow(c['so']-a,120,700),.26);add(a,hum(c['low']-a),.045);add(c['low']-.02,hum(c['so']-c['low'],1.,.25),.045)
for i in range(18):add(a+.2+i*.19,drop(420+40*(i*5%7)),.05,rng.uniform(-.5,.5))
add(c['low'],whoosh(.7,120,900,0),.45)
# city
a=c['so'];add(a,wind(c['art']-a),.12);add(a,hum(c['off']-a),.06);add(c['off'],hum(c['art']-c['off'],1.,.08),.06);add(c['keeps'],whoosh(.45,200,1800),.3);add(c['hosp']+.1,clink(),.3)
for i in range(6):t=c['off']+.12+i*.23;add(t,thud(),.42-.03*i,(-1)**i*.35);add(t+.01,tap(),.35,(-1)**i*.35)
# arteries
a=c['art'];add(a,flow(c['why']-a,150,900),.28)
for t in np.arange(a+.1,c['why']-.1,1/(F.BEAT*1.6)):add(t,thud(),.30)
add(c['open']-.05,whoosh(.55,250,2600),.45);add(c['open']+.4,flow(c['gets']-c['open'],400,2400),.28);add(c['gets']+.1,whoosh(.6,150,1200,0),.42);add(c['less']+.3,thud(),.4)
a=c['why'];add(a,flow(c['just']-a,120,600),.2)
for i in range(10):add(a+.08+i*.15,tap(),.35,-.2+.04*i)
add(c['resc'],whoosh(.4,300,2800),.3);add(c['resc']+.1,clink(),.3)
# two babies
add(c['just'],thud(),.5);add(c['just']+.02,paper(.14),.35);add(c['some'],whoosh(.4,250,2200,0),.35,-.3);add(c['healthy']+.02,clink(),.5,-.2);add(c['healthy']+.05,snap(),.4,-.2);add(c['but'],whoosh(.35,300,2600),.4,.3);add(c['but']+.02,paper(.12),.3);crossx(c['but']+.42);add(c['thin']+.1,snap(),.5,.3);add(c['points'],whoosh(.4,250,2200),.4);add(c['points']+.35,thud(),.5)
# cord
add(c['listen'],flow(c['fails']-c['listen'],110,500),.16);add(c['fails']+.1,whoosh(1.0,100,800,0),.5);add(c['fails'],hum(c['weak']-c['fails'],1.,.1),.06);add(c['stops']+.2,thud(),.4);add(c['back']-.1,whoosh(.4,150,1200,0),.45);add(c['back']+.1,thud(),.5)
# what does not help
a=c['bed'];add(a,paper(.35),.35);add(a+.02,thud(),.4);crossx(c['wont']);a=c['tab'];add(a+.12,thud(),.55);add(a+.13,tap(),.5);crossx(c['will']-.12)
# calendar
add(c['check'],paper(.4),.5)
for i in range(4):t=c['week']-.10+i*.20;add(t,nzb(.12,1200,5200)*np.hanning(int(.12*sr)),.35,-.3);add(t+.12,snap(),.4,-.3)
add(c['let'],whoosh(.3,300,2800),.35);add(c['let']+.2,tap(),.5);add(c['good'],whoosh(.35,250,2200),.4);add(c['good']+.3,thud(),.5);add(c['good']+.32,clink(),.35);add(c['poor']+.12,snap(),.6,-.3);add(c['poor']+.2,paper(.3),.4);add(c['out']-.1,whoosh(.45,300,3000),.4);add(c['out']+.35,thud(),.55)
add(c['cut'],hum(c['bring']-c['cut'],.8,.03),.07);add(c['cut']+.05,whoosh(.95,100,800,0),.5)
a=c['bring'];add(a,wind(LOOP-a),.16);add(a+.05,whoosh(.6,250,2600),.35);add(a+.4,breath(.8),.10)
for i in range(14):add(a+.2+i*.10,drop(520+30*(i*5%7)),.07,rng.uniform(-.4,.4))
done('/home/claude/px/vid/powercut/mix.wav',[(c['every'],c['so']),(c['art'],c['why']),(c['just'],c['bed']),(c['cut'],c['bring'])])
