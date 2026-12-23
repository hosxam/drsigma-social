import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('lastwall','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
for k in('still','shop','look','gap','filt','fresh','boss','but','fan','back','swap','ifnot','change','last','dont','take'):cut(c[k])
U=rng.uniform
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def clink(f=3600):t=T(.12);return (bp(rng.standard_normal(len(t)),2600,9000)*.7+np.sin(2*np.pi*(f+U(-500,700))*t)*.35)*np.exp(-t*55)
def clang():t=T(.45);return bp(rng.standard_normal(len(t)),350,3200)*np.exp(-t*30)+sum(np.sin(2*np.pi*f*t)*np.exp(-t*a) for f,a in((413,16),(987,20),(1571,26)))*.22
def tock():t=T(.10);return bp(rng.standard_normal(len(t)),500,1900)*np.exp(-t*60)+.5*np.sin(2*np.pi*240*t)*np.exp(-t*55)
def splash(d=.9):t=T(d);n=rng.standard_normal(len(t));return bp(n,300,1800)*np.exp(-t*5)*np.minimum(1,t*60)+.7*bp(n,1800,7500)*np.exp(-t*8)*np.minimum(1,t*25)
def wind(d,l=180,h=900):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t,d-t)*4)*(.75+.25*np.sin(2*np.pi*.9*t))
def brick():return rev(nz(.16,180,1500,28)+.8*np.pad(thud(),(0,max(0,int(.16*sr)-len(thud()))))[:int(.16*sr)],.35,.35)
def fizz(a,b,g=.06,rate=16):
    for i in range(int((b-a)*rate)):add(U(a,b),drop(U(700,1500)),g*U(.3,1),U(-.6,.6))
def mbreath(a,b,g=.13,per=1.5):                       # breath through a filter
    for t in np.arange(a,b-.3,per):
        x=T(.6);add(t,bp(rng.standard_normal(len(x)),260,1500)*np.sin(np.pi*x/.6)**1.4,g,-.1);add(t+.62,tock(),.05);y=T(.55);add(t+.68,bp(rng.standard_normal(len(y)),180,900)*np.sin(np.pi*y/.55)**1.4,g*.8,-.1)
# workshop air
for a,b in((0,c['look']),(c['boss'],c['last']),(c['dont'],D)):
    add(a,wind(b-a,90,420),.10)
    for t in np.arange(a+.6,b-.2,1.35):add(t,rev(clink(2200),.5,.6),.035,.6)
# hook: clock leaf, tilt, dropped part, splash
add(.22,key(),.6,.2);add(.30,tock(),.5,.2);add(.44,snap(),.9,.2);add(.46,tock(),.8,.2)
for i in range(6):add(.02+i*.06,clink(),.14,.3)
add(.34,whoosh(.55,160,1600),.42);add(.40,rev(thud(),.6,.6),.7);add(.50,splash(),.75,.4);add(.56,clang(),.30,.4)
for i in range(12):add(.75+U(0,.5),drop(U(420,900)),.10,U(0,.6))
x=T(2.3);add(.5,bp(rng.standard_normal(len(x)),120,520)*(.5+.5*np.sin(2*np.pi*.5*x))*np.minimum(1,(2.3-x)*2),.22)
mbreath(1.1,c['shop'],.17)
# bath
for i in range(12):add(c['shop']+.1+i*.16,clink(),.09,.3)
add(c['shop']+.75,splash(.6),.28,.3);add(c['clean']+.1,splash(.6),.24,.3)
for i in range(9):add(c['clean']+.35+i*.09,drop(U(500,900)),.10,.3)
add(c['allday'],wind(c['look']-c['allday'],700,2600),.16);fizz(c['allday'],c['look'],.07,20)
for i in range(14):add(c['cloud']+.05+i*.06,key(),.24,-.4)
# edge, seal
mbreath(c['look'],c['filt'],.16,1.2)
add(c['look']+.4,whoosh(.8,300,2400),.16)
add(c['gap']+.08,nz(.25,400,2200,14),.30);add(c['lifts']-.05,nz(.35,300,1600,9),.42);add(c['lifts']+.05,snap(),.5)
for i in range(26):add(c['beard']+U(0,.9),key(),.16*U(.4,1),U(-.6,.2))
add(c['lifts']+.1,hiss(c['filt']-c['lifts']),.13,.2)
# filter: grains clicking over, then breakthrough
for i in range(70):add(c['filt']+.1+(c['fullc']+.35-c['filt'])*i/70,snap(),.13*U(.5,1.2),U(-.6,.6))
add(c['fullc']+.4,tock(),.8);add(c['fullc']+.41,thud(),.4)
add(c['walks'],whoosh(.8,250,2600),.40);add(c['walks']+.1,hiss(c['fresh']-c['walks']),.10)
add(c['thru']-.1,wind(.9,200,900),.28);fizz(c['thru'],c['fresh'],.10,26)
for t in(c['thru']+.36,c['thru']+.70):add(t,thud(),.32)
# fresh air
add(c['fresh'],wind(c['boss']-c['fresh'],300,1700),.32,.3);add(c['fresh']+.30,breath(.6),.32);add(c['fresh']+.95,breath(.5),.22);add(c['fresh']+.02,clang(),.10,-.6)
# boss, card, cross
add(c['boss']+.1,tock(),.4,.4);add(c['boss']+.32,tock(),.4,.4);add(c['buy']+.02,snap(),.7);add(c['buy']+.1,clink(),.15,-.3)
for d in(0,.16):add(c['but']-.36+d,whoosh(.16,900,6000),.45);add(c['but']-.30+d,snap(),.9)
# count
for i in range(13):add(c['count']+i*.1,key(),.42,.4-.06*i)
add(c['one']+.02,brick(),.9);mbreath(c['face']-.1,c['fan'],.2,1.2)
# fan
d=c['back']-c['fan'];t_=T(d);add(c['fan'],bp(rng.standard_normal(len(t_)),160,1500)*(.6+.4*np.sin(2*np.pi*13*t_))*np.minimum(1,np.minimum(t_*3,(d-t_)*6)),.34,-.4);add(c['fan']-.05,servo(.25),.10,-.5);add(c['moves'],whoosh(.9,200,1800),.28,.3);add(c['nextm']+.15,breath(.45),.2,.5);add(c['nextm']+.3,rev(thud(),.4,.4),.3,.5)
# at the source
fizz(c['back'],c['rid'],.07,18);add(c['rid']+.2,whoosh(.55,200,3200),.5);add(c['rid']+.28,clang(),.30)
add(c['swap']-.02,clang(),.25);add(c['swap']+.22,splash(.7),.40);fizz(c['swap']+.4,c['ifnot'],.09,14)
fizz(c['ifnot'],c['lid'],.07,18);add(c['lid']+.02,whoosh(.3,300,2500),.3);add(c['lid']+.31,rev(clang(),.4,.35),.85);add(c['lid']+.31,thud(),.8)
add(c['suck']-.16,whoosh(.32,200,1800),.35);add(c['suck']+.14,clang(),.45);d=c['change']-c['suck']-.1;t_=T(d);add(c['suck']+.1,bp(rng.standard_normal(len(t_)),240,1300)*(.8+.2*np.sin(2*np.pi*31*t_))*np.minimum(1,np.minimum(t_*3,(d-t_)*6)),.32)
for i in range(7):add(c['src']-.3+i*.09,key(),.3,-.4)
# swap over
for i in range(4):add(c['change']+.3+i*.17,rev(tock(),.2,.2),.55,-.4+.27*i)
for i in range(4):add(c['change']+.55+i*.03,snap(),.35,-.4)
# the walls land
for i in range(4):add(c['last']+.04+.1*i-.12,whoosh(.14,300,2500),.25);add(c['last']+.04+.1*i,brick(),1.0-.12*i,(-.4,.4)[i%2])
add(c['comes']+.12,clink(),.4);add(c['comes']+.12,tock(),.6);mbreath(c['comes']+.4,c['wall'],.18,1.3)
add(c['wall']+.05,snap(),.5)
for i in range(3):add(c['wall']+.15+i*.33,key(),.35)
# masks rain down
for i in range(7):t=c['dont']+.27+.12*i;add(t-.16,whoosh(.18,400,2600),.16,U(-.5,.5));add(t,tock(),.75,U(-.5,.5));add(t+.01,nz(.08,500,2600,50),.3,U(-.5,.5))
# bath rolls away, quiet
t_=T(.8);add(c['take']+.1,bp(rng.standard_normal(len(t_)),120,900)*(.6+.4*np.sign(np.sin(2*np.pi*17*t_)))*np.sin(np.pi*t_/.8),.42,.5);add(c['take']+.2,whoosh(.7,300,2400,0),.25,.5)
for i in range(13):add(c['take']+.14+i*.052,key(),.26,-.3)
add(c['away']+.25,breath(.6),.24,-.2);add(D-.1,key(),.4)
done('/home/claude/px/vid/lastwall/mix.wav',((c['thru'],c['fresh']),))
