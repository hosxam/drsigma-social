import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('biggerdoor','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F,math
_rv=rev
def rev(a,d=.5,m=.25):n=int(d*sr);return _rv(a if (len(a)+n)%2==0 else a[:-1],d,m)
c=C;U=rng.uniform
for k in('why','meet','sees','heart','hands','away','won','but','ran','next','lobby','every','world','ppl','what','end','slow','plan','near','nw','one','stays','ring2','bored','expo','lift'):cut(c[k])
cut(c['expo']+.72)
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def step():t=T(.14);return .8*np.sin(2*np.pi*(125*t-280*t*t))*np.exp(-t*34)+.5*bp(rng.standard_normal(len(t)),500,2600)*np.exp(-t*60)
def creak(d=.25,f=300):t=T(d);r=rng.standard_normal(len(t));g=(np.sin(2*np.pi*(38+30*t/d)*t)>.75);return bp(r*g,f,f*4)*np.sin(np.pi*t/d)**.7
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def lub():t=T(.15);return (np.sin(2*np.pi*(78*t-90*t*t))*np.exp(-t*24)+.18*bp(rng.standard_normal(len(t)),90,420)*np.exp(-t*30))*np.minimum(1,t*180)
def dub():t=T(.11);return (np.sin(2*np.pi*(104*t-130*t*t))*np.exp(-t*34)+.16*bp(rng.standard_normal(len(t)),120,600)*np.exp(-t*40))*np.minimum(1,t*180)
def clang(f=620,d=.7,dk=6.):
    """one struck brass bell: inharmonic partials and a metal click"""
    t=T(d);p=((1,1,1),(1.19,.6,1.3),(1.51,.5,1.6),(2.0,.55,2.),(2.74,.4,2.8),(3.76,.25,4),(5.1,.16,6));return (sum(a*np.sin(2*np.pi*f*r*t+i)*np.exp(-t*dk*k) for i,(r,a,k) in enumerate(p))/3.+.5*bp(rng.standard_normal(len(t)),2500,9000)*np.exp(-t*120))*np.minimum(1,t*900)
def slide(d,g=1.):t=T(d);return (bp(rng.standard_normal(len(t)),180,900)*.8+.25*bp(np.sign(np.sin(2*np.pi*(46+20*t/d)*t)),120,700))*np.minimum(1,np.minimum(t*14,(d-t)*14))*g
def boom():t=T(.55);return np.sin(2*np.pi*(74*t-38*t*t))*np.exp(-t*7)+.35*bp(rng.standard_normal(len(t)),60,300)*np.exp(-t*9)
def groan(d=.3):t=T(d);return bp(np.sign(np.sin(2*np.pi*(52-14*t/d)*t))+.6*rng.standard_normal(len(t)),90,620)*np.sin(np.pi*t/d)**.8
def bell(a,b,per,f,g):
    for i,t in enumerate(np.arange(a,b,per)):add(t,rev(clang(f*(1 if i%2 else 1.04),min(.7,b-t+.15)),.4,.25),g,-.15 if i%2 else .15)
def up(t,g=1.):add(t,boom(),.75*g);add(t,groan(.28),.42*g);add(t+.02,creak(.22,240),.25*g)
# 1 hook
add(.02,slide(.30),.55);add(.10,rev(clang(900,.5,9),.3,.3),.16);add(.14,breath(.24),.42);add(.13,thud(),.7)
for i,t in enumerate((.54,.71,.88,1.03,1.24,1.46,1.67,1.89,2.11,2.33)):add(t,step(),.62-.035*i,.1+.08*i)
for t in(.95,1.25,1.55):up(t,.62)
for t in(c['lift1'],c['scar'],c['evs'],c['evs']+.32,c['week']):up(t,.85)
# 2 into the head
add(c['meet'],swish(.8,200,1200),.25);add(c['deep']-.25,whoosh(.45,150,2400),.4);add(c['sees']-.32,whoosh(.42,250,3600),.45)
for t in np.arange(c['meet']+.1,c['sees'],.57):add(t,nz(.25,90,320,14),.4)
def room_(a,b):
    d=b-a;t=T(d);add(a,bp(rng.standard_normal(len(t)),120,420)*(.7+.3*np.sin(2*np.pi*.8*t))*np.minimum(1,np.minimum(t*6,(d-t)*6)),.12)
for a,b in((c['sees'],c['heart']),(c['but'],c['ran']),(c['next'],c['lobby']),(c['what'],c['end']),(c['ring2'],c['expo'])):room_(a,b)
add(c['sees']+.35,slide(.5),.22,-.3);add(c['sees']+.15,swish(.25,600,2600),.18);bell(c['rings'],c['heart'],1/5.2,640,.30);add(c['rings'],creak(.3,420),.25)
b0=lambda q:np.arange(math.ceil((c['heart']-.1)*2.6-q),c['hands']*2.6-q)/2.6+q/2.6
for t in b0(.0):
    if c['heart']<=t<c['away']+1.6:add(t,rev(lub(),.2,.2),1.0)
for t in np.arange(math.ceil(c['heart']*2.6),(c['sil'])*2.6)/2.6:
    if t>=c['hands']:add(t,lub(),.45)
    add(t+.15,dub(),.7 if t<c['hands'] else .3)
for i in range(9):add(c['hands']+.08+i*.075,drop(420+U(-80,140)),.10+.03*(i%3),U(-.4,.4))
add(c['away']+.05,swish(.5,350,1900),.3);add(c['away']+.10,step(),.4);add(c['away']+.42,step(),.45);add(c['away']+.5,slide(.6),.42);add(c['away']+1.1,thud(),.6);bell(c['away'],c['sil']-.02,1/5.2,640,.12);add(c['sil']-.02,snap(),.5);add(c['won'],breath(.95),.32)
# 3 he writes it down
def pen(a,d,g=.30):
    for t in np.arange(a,a+d,.055):add(t,nz(.05,1800,5200,40),g*U(.6,1.),.15)
add(c['but'],swish(.4,500,2200),.18);pen(c['but']+.5,1.1,.14)
for k,d in(('ran',.36),('lived',.36),('must',.36)):pen(c[k],d)
add(c['dang']-.02,thud(),1.2);add(c['dang'],boom(),.8);add(c['dang'],nz(.10,300,1800,40),.7)
r=c['next']+.42;bell(r,c['louder'],1/6.,560,.30);bell(c['louder'],c['lobby'],1/6.,430,.52);up(c['louder'],.7)
# 4 lobby, building, escapes, city
for t in np.arange(c['lobby'],c['build'],.42):add(t,boom(),.5)
add(c['lobby'],swish(.5,120,700),.6);add(c['build'],swish(.95,100,900),.95);add(c['build']+.1,groan(.7),.4)
for i in range(5):add(c['build']+.12+i*.13,nz(.12,200,900,25),.42,(-1)**i*.3)
for n in range(3):
    a=c['every']+n*.53;up(a,.7+.15*n);add(a,breath(.2),.2)
    for j in range(3):add(a+.06+j*.155,step(),.55,-.3+.25*j)
w=c['world']
for i in range(26):t=w+.08+.9*(i/26)**.9;add(t,nz(.05,300,1600,70),.40*(1-i/60),U(-.6,.6));add(t,key(),.2,U(-.6,.6))
add(w+.05,whoosh(.95,200,2600,0),.3);add(w+.98,thud(),.7)
# 5 kind advice
add(c['ppl']+.05,swish(.3,400,2000),.18);add(c['card'],snap(),.7);add(c['card'],swish(.18,700,3000),.25)
for d in(.02,.18):add(c['feeds']+d,whoosh(.16,900,6000),.42);add(c['feeds']+d+.06,snap(),.7)
for d in(.15,.38,.61):up(c['feeds']+d,.6)
def page(t,g=.5):add(t,nz(.30,900,5200,9)*np.linspace(.2,1,len(T(.30))),g);add(t+.18,nz(.10,400,2400,30),g*.8)
page(c['what']+.35,.35);page(c['end'],.45);add(c['never'],whoosh(.5,200,1500),.25)
for t in np.arange(c['never']+.1,c['noth'],.42):add(t,lub(),.4)
page(c['noth']-.05,.55);add(c['noth']+.4,breath(.7),.25)
# 6 slowly
for i in range(5):add(c['slow']+.08+i*.33,step(),.42,(-1)**i*.15)
add(c['plan'],swish(.22,500,2800),.3);add(c['plan']+.2,thud(),.4)
for i in range(3):add(c['plan']+.14+i*.13,snap(),.45)
add(c['near']+.35,breath(.45),.28);add(c['near']+1.0,breath(.6),.24)
for t in np.arange(c['near']+.3,c['nw'],.44):add(t,lub(),.5)
add(c['open']-.02,slide(.5),.55);add(c['open']+.12,breath(.3),.3)
for t in np.arange(c['open']+.1,c['one'],.42):add(t,lub(),.5)
t_=T(c['stays']-c['one']);add(c['one'],bp(np.sign(np.sin(2*np.pi*58*t_))+.7*rng.standard_normal(len(t_)),90,520)*np.minimum(1,np.minimum(t_*8,(t_[-1]-t_)*6)),.42)
for i in range(6):add(c['one']+.1+i*.13,nz(.05,900,2600,70),.22)
add(c['stays']-.02,thud(),.5);add(c['stays']+.15,breath(.5),.3)
for t in np.arange(c['stays']+.05,c['bored'],.46):add(t,lub(),.5)
bell(c['ring2'],c['bored'],1/4.4,640,.24);bell(c['bored'],c['bored']+.75,.36,640,.09);add(c['bored']+.12,breath(.85),.55)
pen(c['expo']+.10,.36,.45);add(c['expo']+.28,snap(),.4)
a,e=c['expo']+.72,c['lift']
for i in range(4):
    t=a+.15+i*(e-a-.55)/4;add(t,swish(.22,300,1800),.34*(1-i*.2));add(t+.1,lub(),.6*(1-i*.22))
    if i:add(t-.05,groan(.2),.2);add(t,thud(),.35)
a=c['lift'];add(a+.1,whoosh(c['same']+.35-a,200,2400,0),.3);add(c['same']+.42,snap(),.6);add(c['same']+.43,thud(),.5);add(c['same']+.7,breath(.8),.22)
done('/home/claude/px/vid/biggerdoor/mix.wav',())
