import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('wrapping','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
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
def beamh(d):t=T(d);return nzb(d,500,1500)*(.6+.4*np.sin(2*np.pi*22*t))*np.minimum(1,np.minimum(t,d-t)*8)
for k,_ in F.SEQ:
    if k not in('flo','plac','early'):cut(c[k])
cut(LOOP)
# the desk
add(0,whoosh(.24,500,4200),.6);add(.20,thud(),.95);add(.20,snap(),.7);add(.21,paper(),.7);add(c['high']-.02,whoosh(.16,300,2000),.4);add(c['high']+.12,rev(thud()),1.0);add(c['high']+.13,snap(),.6)
add(1.75,cloth(.7),.45,-.4);add(2.45,paper(),.2,-.2);add(2.75,cloth(.35),.3,-.4);add(c['exc']+.1,scratch(.25),.10);add(c['exc']+.2,under(1.1),.4);add(c['so']+.1,breath(.9),.17)
# up the tubing
add(c['follow'],under(1.9),.55)
for i in range(9):add(c['follow']+.1+i*.19,drop(260+22*i),.10,.4-.09*i)
add(c['arm']+.45,whoosh(.8,120,1700),.6)
# the stream
add(c['flo'],under(c['lab']-c['flo']),.6);add(c['flo']+.6,soft(.6,150,900),.5,-.4)
for i in range(3):add(c['some']+.02+i*.09,key(),.7,(-.4,0,.4)[i])
# counting
for i in range(9):
    for j in range(4):add(c['lab']+.30+i*.10+.02*j,key(),.30,-.5+.33*j)
for i in range(3):add(c['few']+.30+i*.36,snap(),.55,.2);add(c['few']+.30+i*.36,drop(420),.14,.2)
add(c['flag']-.05,whoosh(.35,300,2600),.5,.2);add(c['flag']+.25,cloth(.5),.5,.2);add(c['flag']+.2,latch(),.4,.2)
# where from
add(c['where'],whoosh(.6,150,1500,0),.45);add(c['where'],under(c['usual']-c['where']),.55);add(c['plac']+.02,whoosh(.4,200,2400),.55)
for i in range(7):add(c['plac']+.32+i*.10,squish(300+30*(i%3),.10),.16,.3-.1*i)
# match
add(c['usual']+.1,soft(.4,160,800),.5);add(c['match'],key(),.6);add(c['match']+.09,snap(),.45);add(c['extra']+.02,scratch(.22),.16,-.4);add(c['andb']+.02,soft(.55,250,1500),.55,.4);add(c['andb']+.25,rev(thud()),.45)
# reading
add(c['read']+.12,beamh(1.15),.30);add(c['nob']+.02,paper(),.45);add(c['nob']+.42,soft(.6,200,1300),.45);add(c['nob']+.55,key(),.5,-.4);add(c['nob']+.80,key(),.5,.4)
add(c['run']+.05,beamh(.72),.30);add(c['run']+.95,beamh(.8),.30);add(c['run']+.06,paper(),.4);crossx(c['twice']-.25)
add(c['talk']+.1,cloth(.5),.4,-.3);add(c['scan']+.05,under(1.1),.45);add(c['scan']+.1,scratch(.8),.07);add(c['want']+.2,breath(.9),.16)
# needle: soft, no sting
add(c['needle']-.1,whoosh(.45,200,1500),.4,.3);add(c['needle'],under(c['risk']-c['needle']),.45);add(c['samp']+.02,squish(230,.14),.25);add(c['samp']+.25,soft(.7,250,1200),.4,.2);add(c['samp']+.15,key(),.4)
add(c['wk']+.05,whoosh(.6,200,1400),.3,.4);add(c['water']-.02,squish(300,.14),.25,.4)
for i in range(6):add(c['water']+.15+i*.17,drop(330+25*(i%3)),.12,.3)
for i in range(14):add(c['risk']+.05+i*.07,key(),.16,-.5+i*.07)
add(c['real'],rev(drop(300)),.35);add(c['real']+.02,thud(),.45);add(c['choice']+.12,snap(),.4,-.4);add(c['choice']+.24,snap(),.4,.4);add(c['choice']+.3,breath(.8),.14)
add(c['nyes']+.02,paper(),.45);crossx(c['yes']-.12);add(c['its']+.05,cloth(.65),.45,-.4);add(c['its']+.68,paper(),.35,-.2);add(LOOP+.02,whoosh(.4,300,2600),.5);add(LOOP+.02,paper(),.35)
done('/home/claude/px/vid/wrapping/mix.wav',((c['flo'],c['lab']),(c['where'],c['usual']),(c['needle'],c['risk'])))
