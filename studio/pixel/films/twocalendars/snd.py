import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('twocalendars','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;U=rng.uniform
for k in('words','why','real','part','nobody','watch','work','look','three','eight','diff','u1','so','also','ask','loud','dont','name','treat','same','two','both'):cut(c[k])
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def paper(d=.16):t=T(d);return bp(rng.standard_normal(len(t)),900,6500)*np.sin(np.pi*t/d)**1.2*(.6+.4*np.sin(2*np.pi*43*t))
def pulse(a,b,step,g,l=260,h=1500):
    """the ripple: soft breaths of air, equal left and right"""
    for t in np.arange(a,b,step):add(t,swish(.34,l,h),g,-.55);add(t,swish(.34,l,h),g,.55)
def murmur(a,b,g):
    """something like talk behind a wall, no words, never close"""
    t=T(b-a);x=bp(rng.standard_normal(len(t)),300,900)+.6*bp(rng.standard_normal(len(t)),1000,1900);e=np.interp(t,np.arange(0,b-a+.13,.13),rng.uniform(.1,1,len(np.arange(0,b-a+.13,.13))));add(a,x*e*np.minimum(1,np.minimum(t,b-a-t)*5),g)
def cross_(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.42);add(t+d+.06,snap(),.8)
def tickk(t,p=0.):add(t,snap(),.42,p);add(t+.01,nz(.05,1500,5200,70),.2,p)
def dooro(t,p=0.):add(t,nz(.05,400,1600,60),.55,p);add(t+.03,swish(.34,160,800),.42,p);add(t+.36,thud(),.45,p)
# hook
add(0,thud(),.45);pulse(0,c['words']-.1,.20,.30);murmur(0,c['words'],.09);add(.18,swish(.34,200,900),.35)
pulse(c['words'],c['why']-.1,.26,.24);murmur(c['words'],c['why'],.11)
for d,p in((0,-.5),(.14,.5)):add(c['leave']+d,paper(.2),.55,p);add(c['leave']+d+.17,nz(.08,500,4000,46),.5,p)
pulse(c['real'],c['part']-.2,.24,.24);murmur(c['real'],c['part'],.10)
# brain
add(c['part'],whoosh(.8,180,1900),.45);add(c['on']-.04,rev(snap(),.5,.5),.8);add(c['on'],rev(thud(),.6,.5),.6);add(c['on'],shimmer(.5),.10)
add(c['silent'],nz(.3,120,500,14),.35);add(c['silent']+.02,snap(),.35,-.4);add(c['silent']+.12,snap(),.35,.4)
# street, curtains, the hook by the door
for p in(-.5,.5):
    for i in range(7):add(c['watch']+.27+i*.09,nz(.05,1800,6000,60),.16,p)
    add(c['watch']+.25,swish(.75,400,2600),.30,p)
add(c['work']+.08,swish(1.3,200,1100),.18);add(c['work']+.15,nz(.10,250,900,30),.35,-.4);add(c['work']+.3,nz(.10,300,1100,30),.3,.4)
for i in range(12):add(c['look']+.25+i*.05,key(),.24,(-.5 if i%2 else .5))
# calendars
for i in range(21):add(c['three']+.10+(i+1)/21*.85,nz(.035,1400,5200,90),.36*U(.7,1),-.2+.02*i)
for i in range(7):add(c['eight']+.12+i/7*.85,paper(.17),.62,(-1)**i*.35);add(c['eight']+.14+i/7*.85,snap(),.4,(-1)**i*.35)
for d,p in((.10,-.4),(.22,.4)):add(c['diff']+d,rev(thud(),.4,.3),.9,p);add(c['diff']+d,snap(),.5,p)
# the tower: a click for every month
add(c['u1'],whoosh(.5,160,1700),.3);last=0
for t in np.arange(c['u1'],c['so'],.01):
    m=F.mark(t)
    if int(m)>last:last=int(m);z=last in(1,6);add(t,thud(),.95 if z else .5);add(t,snap(),.8 if z else .45);(add(t,rev(thud(),.6,.5),.7) if z else None)
add(c['brief']+.22,snap(),.6,.4);add(c['scz']+.55,rev(thud(),.6,.5),.8,.4);add(c['f1']+.45,whoosh(2.0,180,1500),.18)
# not only voices
add(c['so']+.05,snap(),.6);pulse(c['so'],c['mean']-.1,.28,.16);cross_(c['mean'])
for k,p in(('drugs',-.2),('ill',0.),('mood',.2)):dooro(c[k]-.06,p)
for i in range(3):add(c['drugs']+.22+i*.05,nz(.04,2200,6000,80),.25)
add(c['ill']+.25,nz(.04,2500,7000,90),.3)
for i in range(5):tickk(c['mood']+.3+i*.2,.2) if c['mood']+.3+i*.2<c['check'] else None
for i in range(3):tickk(c['check']+.16+.16*i,.3)
# the family
add(c['ask']+.02,breath(.35),.16);pulse(c['loud'],c['quiet']-.15,.32,.30,200,1100);add(c['loud']+.12,swish(.2,400,2400),.3,.4)
for i in range(6):t=c['quiet']+.02+(i+1)/7.;add(t,paper(.11),.34,(.3 if i%2 else -.3));add(t+.03,drop(420),.10,(.3 if i%2 else -.3))
# do not wait
add(c['dont']+.05,snap(),.6)
for i in range(18):add(c['dont']+.1+i*.105,nz(.03,1400,5000,95),.22,(-.4 if i%2 else .4))
cross_(c['fill'])
add(c['name']+.05,swish(.4,300,1500),.3,-.3);add(c['name']+.5,swish(.4,300,1500),.22,.3)
add(c['treat']+.02,nz(.07,400,1600,40),.7);add(c['treat']+.05,swish(.55,160,1100),.5);
for i in range(4):add(c['treat']+.22+i*.21,nz(.09,140,700,34),.55,(-.2 if i%2 else .2))
pulse(c['same'],c['two']-.1,.24,.22);murmur(c['same'],c['two'],.09)
for d,p in((.05,-.4),(.14,.4)):add(c['two']+d,thud(),.6,p);add(c['two']+d,paper(.12),.4,p)
add(c['both']+.1,breath(.8),.20);add(c['both']+.55,nz(.10,300,1200,28),.22,.3);add(F.LOOP-.03,whoosh(.4,300,2600),.35)
done('/home/claude/px/vid/twocalendars/mix.wav',((c['part'],c['nobody']),(c['treat'],c['same'])))
