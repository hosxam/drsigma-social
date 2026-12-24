import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('stillflicker','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;LOOP=F.LOOP
def nzb(d,l,h):t=T(d);return bp(rng.standard_normal(len(t)),l,h)
def soft(d,l=120,h=700):t=T(d);return nzb(d,l,h)*np.sin(np.pi*t/d)**2
_wh=whoosh
def whoosh(d=.4,l=300,h=3500,up=1):
    if h>1300:return _wh(d,l,h,up)
    t=T(d);return nzb(d,l,h)*np.sin(np.pi*t/d)**2
def cloth(d=.4):t=T(d);return nzb(d,300,2400)*np.sin(np.pi*t/d)**2*(.6+.4*np.sin(2*np.pi*7*t))
def squish(f=200,d=.18):t=T(d);return (np.sin(2*np.pi*(f*t+500*t*t))*.5+nzb(d,200,1200)*.7)*np.exp(-t*22)*np.minimum(1,t*200)
def creak(d=.8,f=55):t=T(d);s=(np.sin(2*np.pi*(f*t+f*.35*t*t+.25*np.sin(2*np.pi*3*t)))>.72).astype(float);return bp(s+.10*rng.standard_normal(len(t)),260,2600)*np.sin(np.pi*t/d)**.8
def latch():t=T(.16);return bp(rng.standard_normal(len(t)),700,3000)*np.exp(-t*60)+np.sin(2*np.pi*(150*t-160*t*t))*np.exp(-t*30)*.8
def scratch(d):t=T(d);return nzb(d,1800,6000)*(.3+.7*np.abs(np.sin(2*np.pi*5*t)))*np.minimum(1,np.minimum(t,d-t)*20)
def paper():t=T(.2);return nzb(.2,900,6000)*np.exp(-t*18)*np.minimum(1,t*80)
def under(d):t=T(d);return nzb(d,60,420)*np.minimum(1,np.minimum(t,d-t)*3)*(.7+.3*np.sin(2*np.pi*.6*t))
def crossx(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.40);add(t+.06+d,snap(),.6)
for k,_ in F.SEQ:
    if k!='this':cut(c[k])
cut(LOOP)
# her baby's heart: soft, the same beat as the line and the light
for n in range(int(c['flick']*F.BPS)-1,int(LOOP*F.BPS)+1):
    t=(n+.24)/F.BPS
    if t>c['flick'] and t<LOOP-.1:g=.62 if t<c['side'] else .34;add(t,thud(),g,-.05);add(t+.19,thud(),g*.45,-.05)
# the room
add(.05,latch(),.45,.5);add(.1,whoosh(.6,200,1600),.30,.5);add(.42,cloth(.6),.50,-.5);add(1.2,breath(1.),.12,-.4)
add(c['sure']+.05,cloth(.5),.45);add(c['sure']+.35,squish(130,.12),.22);add(c['isit']+.1,cloth(.4),.3,-.3);add(c['cant']+.5,breath(.9),.16)
add(c['so']+.1,whoosh(1.0,120,1900),.55);add(c['this'],whoosh(.75,180,2600),.5);add(c['this']+.1,under(6.2),.30)
add(c['this']+.45,scratch(.35),.12);add(c['here']+.35,squish(260,.12),.3,.4);add(c['here']+1.25,squish(210,.12),.3,-.4);add(c['dark'],soft(.6,60,320),.8);add(c['dark']+.05,scratch(.38),.14);add(c['blood']+.02,rev(thud()),.45)
for i in range(3):add(c['leak']+.05+i*.24,drop(300-40*i),.26)
add(c['now']+.02,whoosh(.6,150,1500),.35);add(c['now']+.1,under(5.8),.30);add(c['beat'],whoosh(.5,200,1800),.2);add(c['side']+.05,soft(.5,80,400),.6,-.5);add(c['other']-.05,soft(.4,160,900),.5,.5)
add(c['neck']+.05,whoosh(.5,200,2000),.35);add(c['neck']+.74,squish(180,.2),.4);add(c['door']+.02,latch(),.6);add(c['ifo']+.05,creak(.85),.42);add(c['kept'],soft(1.2,90,600),.5);add(c['kept']+.1,creak(.5,40),.18)
add(c['hers']+.02,creak(.22,80),.25);add(c['hers']+.24,rev(thud()),.75);add(c['hers']+.24,latch(),.8);add(c['closed'],key(),.6)
add(c['hb']+.45,key(),.55);add(c['andc']-.10,whoosh(.22,300,2500),.35);add(c['andc']+.12,latch(),.7);add(c['andc']+.5,key(),.55)
add(c['thr'],paper(),.45);add(c['thr']+.02,thud(),.5);add(c['lost'],soft(.4,200,1200),.35);add(c['name']+.1,under(2.8),.25)
add(c['dont']+.05,scratch(.5),.22,.3);add(c['dont']+.12,paper(),.45);crossx(c['proc']+.12);add(c['noth']+.05,under(1.1),.35);add(c['noth'],squish(200,.2),.3)
add(c['bed']+.1,paper(),.45);add(c['bed']+.1,cloth(.5),.3);crossx(c['rest']+.30)
add(c['ifs']+.05,soft(.7,120,800),.5);add(c['ifs']+.45,squish(260,.16),.3,.5);add(c['offer']-.12,whoosh(.35,250,2400,0),.4);add(c['offer']+.2,latch(),.5);add(c['offer']+.22,paper(),.25)
add(c['honest']+.1,cloth(.5),.35,.3);add(c['wrong']+.1,breath(.9),.13)
for j in range(3):add(c['many']-.1+j*.42,squish(300-50*j,.2),.4,(.4,-.4,.2)[j])
for i in range(7):add(c['heavy']+.12+i*.375,thud(),.34,(-.15,.15)[i%2]);add(c['heavy']+.14+i*.375,nzb(.07,700,3200)*np.exp(-T(.07)*50),.14)
add(c['come'],whoosh(.5,150,900,0),.25);add(c['ask']+.45,cloth(.7),.42,-.2);add(c['ask']+1.4,breath(1.),.17);add(LOOP+.02,whoosh(.4,200,1500,0),.2)
done('/home/claude/px/vid/stillflicker/mix.wav',((c['this'],c['door']),(c['kept'],c['hb']),(c['name'],c['dont']),(c['noth'],c['bed']),(c['ifs'],c['honest']),(c['many'],c['heavy'])))
