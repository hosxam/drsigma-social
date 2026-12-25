import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/blankline']
import sndlib as L;L.load('blankline','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;U=rng.uniform
for k in('so','pull','sixty','heart','lost','psy','joke','what','rew','hip','allg','ev','alc','bed','glass','d1','wrote','benzo','thi','watch','inf','best','ask','kind','bef'):cut(c[k])
cut(c['joke']+.72)
nz=lambda d:rng.standard_normal(int(d*sr))
def fit(a,b):n=min(len(a),len(b));return a[:n]*b[:n]
def burst(d,l,h,a=30):t=T(d);return bp(nz(d),l,h)*np.exp(-t*a)
def cloth(d=.4,h=2600):t=T(d);return fit(bp(nz(d),350,h),np.sin(np.pi*t/d)*(.6+.4*np.sin(2*np.pi*13*t)))
def tock():t=T(.10);return burst(.10,500,1900,60)+.5*np.sin(2*np.pi*240*t)*np.exp(-t*55)
def tik():t=T(.012);return bp(nz(.012),3000,9000)*np.exp(-t*300)
def scratch(d=.2):t=T(d);return fit(bp(nz(d),2200,7000),np.sin(np.pi*t/d)*(.55+.45*np.sin(2*np.pi*31*t)))
def creak(d=.35,f=150):t=T(d);return bp(np.sign(np.sin(2*np.pi*(f*t+90*t*t)))*(.5+.5*np.sin(2*np.pi*23*t)),200,1500)*np.sin(np.pi*t/d)
def heavy():t=T(.42);return np.sin(2*np.pi*(96*t-70*t*t))*np.exp(-t*9)+.5*bp(nz(.42),120,700)*np.exp(-t*22)
def glassy():t=T(.22);return sum(np.sin(2*np.pi*f*t+i)*np.exp(-t*(26+i*8)) for i,f in enumerate((2130,3470,5210)))*.3+.4*burst(.22,3000,8000,80)
def bead():t=T(.05);return burst(.05,1500,5200,120)+.4*np.sin(2*np.pi*(900-3000*t)*t)*np.exp(-t*90)
def crackle(d):t=T(d);x=nz(d)*(rng.random(len(t))>.9988);return bp(np.convolve(x,np.exp(-np.arange(300)/60),'same'),900,7000)*3
def wind(d,a=.1,b=.1):t=T(d);return bp(nz(d),160,900)*np.minimum(1,np.minimum(t/a,(d-t)/b))
def skitter(a,b,g):
    t=a
    while t<b:
        for j in range(int(U(3,7))):add(t+j*.018,tik(),g*U(.5,1),U(-.7,.7))
        t+=U(.09,.2)
def beatr(a,b,g,r=2.3):
    t=a
    while t<b:add(t,thud(),g);add(t+.15,thud(),g*.5);t+=1/r
# hook
add(.0,whoosh(.26,400,5200),.85);add(.20,thud(),.8);add(.21,cloth(.40,3800),.95);skitter(.14,1.3,.55);add(1.10,cloth(.3,3600),.7);add(1.2,thud(),.35)
for i in range(4):t=c['so']+.25+i*.95;add(t,cloth(.35,2600),.42)
skitter(c['pull']+.05,c['gone'],.34);add(c['gone'],shimmer(.45),.06);add(c['gone']+.05,whoosh(.4,300,2400,0),.3)
# room at night
a,b=c['so'],c['heart'];add(a,wind(b-a,.3,.2),.05);beatr(c['sixty']+.05,c['heart'],.40,2.1);add(c['soak'],breath(.6),.34);add(c['soak']+.6,drop(620),.16,.3)
beatr(c['heart']+.03,c['lost'],1.0);a=c['lost'];add(a+.05,rev(breath(1.2),.8,.7),.4);add(a+.5,whoosh(.5,200,1400),.3,.4);add(a+1.,whoosh(.4,200,1400),.25,-.4);beatr(a,c['joke'],.32)
add(c['word']-.08,snap(),.6)
for q in(0,.16):add(c['but']-.26+q,whoosh(.16,900,6000),.5);add(c['but']-.20+q,snap(),.9)
# Monday
a=c['joke'];add(a,wind(c['what']-a),.035)
for i in range(2):add(a+.18+i*.18,tock(),.45,.2);add(a+.18+i*.18,breath(.14),.35)
for i in range(3):add(a+.84+i*.16,tock(),.42,.2);add(a+.84+i*.16,breath(.13),.3)
add(c['what']+.02,snap(),.7);beatr(c['what']+.1,c['rew'],.35)
a,b=c['rew'],c['hip'];t=T(b-a);add(a,fit(bp(nz(b-a),900,6000),.45+.55*np.abs(np.sin(2*np.pi*(9*t+9*t*t)))),.42);add(a,servo(b-a),.10)
for i in range(4):add(a+i*(b-a)/4,key(),.7)
a=c['hip'];add(a+.1,whoosh(.35,300,3000),.35);add(a+.45,rev(tock(),.4,.4),.8);add(a+.46,thud(),.5)
# the form
for k in('t1','t2'):add(c[k]+.0,scratch(.12),.6,.3);add(c[k]+.13,scratch(.17),.75,.3)
add(c['allg']+.12,cloth(.3,4200),.25);add(c['nob']+.15,whoosh(.4,300,1800,0),.3);add(c['nob']+.42,tock(),.4)
for t in np.arange(c['nob']+.6,c['ev'],.4):add(t,tock(),.16)
# twenty evenings, into the brain
a=c['ev']
for i in range(10):add(a+.1+i*.15,key(),.45,-.4+.08*i)
add(a+.6,whoosh(1.1,180,2600),.45)
# the door
a,p=c['alc'],c['push'];add(a+.02,creak(.25,120),.35);add(a+.30,rev(heavy(),.6,.4),1.0);add(a+.31,tock(),.5);add(a,wind(c['bed']-a,.2,.1),.07);add(p+.36,heavy(),.75);add(p+.4,creak(.5,95),.38);add(p+1.0,creak(.5,110),.34);add(c['stay'],crackle(c['bed']-c['stay']),.2)
add(c['bed']+.1,cloth(.55,1800),.42);add(c['bed']+.45,thud(),.3)
a,n=c['glass'],c['now'];add(a+.12,glassy(),.7,-.4);add(a+.2,whoosh(.8,250,2600),.42,-.3);add(a+.3,drop(420),.2,-.3);add(n-.3,creak(.3,140),.4);add(n+.02,whoosh(.44,120,2600),.9);add(n+.42,rev(heavy(),.8,.6),1.05);d=c['d1']-n-.1;add(n+.15,wind(d-.05,.3,.2),.30);add(n+.1,crackle(d),.55)
for i in range(9):add(n+.2+i*(d-.3)/9,tock(),.24,.4)
# trembling hands, the note
a=c['d1']
for i in range(int((c['wrote']-a-.2)*7.5)):add(a+.15+i/7.5,cloth(.07,3000),.42,(-1)**i*.25);add(a+.15+i/7.5,tik(),.25)
a,b=c['wrote'],c['anx']+.42
for t in np.arange(a+.08,b,.105):add(t,scratch(.09),.55,U(-.2,.2))
add(c['warn']+.03,scratch(.40),.95);add(c['warn']+.44,thud(),.55)
# beads
a,e=c['benzo'],c['thi']-.28;add(a,wind(e-a,.05,.4),.24);add(a,crackle(e-a-.3),.35)
for i in range(46):add(a+.05+(e-a)*i/46,bead(),U(.25,.5),U(-.6,.1))
add(c['bz'],creak(.8,85),.36);add(e,rev(heavy(),.6,.4),1.0);add(e+.02,tock(),.6)
add(c['thi']+.19,glassy(),.65,-.3);add(c['thi']+.2,thud(),.45,-.3);add(c['sug']+.44,glassy(),.5,.3);add(c['sug']+.45,thud(),.35,.3)
a=c['watch'];add(a,wind(c['inf']-a),.05);beatr(a+.1,c['inf'],.30,1.5);add(a+.3,cloth(.5,1700),.28,-.3);add(a+.6,breath(.6,0),.25)
a=c['inf'];add(a+.02,whoosh(.7,250,2200),.35);skitter(a+.4,c['best'],.16)
a=c['best'];t=T(.4);add(a,fit(bp(nz(.4),900,6000),.5+.5*np.abs(np.sin(2*np.pi*16*t))),.36);add(a+.42,tock(),.5);add(a+.5,cloth(.45,1600),.32,.3);add(c['much']+.1,cloth(.3,1700),.2,.3);add(c['last']+.6,cloth(.4,1700),.28,-.3)
a,b=c['ask'],c['kind']
for t in np.arange(a+.02,a+.58,.09):add(t,scratch(.09),.6,U(-.2,.2))
add(b-.24,scratch(.2),.8,.3);add(b-.05,tock(),.5)
add(c['kind']+.1,breath(.4,0),.2);a=c['bef'];add(a+.1,cloth(.6,1500),.35);add(a+.4,breath(.8,0),.28);add(F.NL-.35,cloth(.45,2200),.45);beatr(F.NL-.05,D-.1,.35)
done('/home/claude/px/vid/blankline/mix.wav',())
