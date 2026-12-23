import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('earlynumber','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F,math
c=C;U=rng.uniform
for k in F.CUT+[F.END]:cut(c[k] if isinstance(k,str) else k)
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def creak(d=.25,f=300):t=T(d);r=rng.standard_normal(len(t));g=(np.sin(2*np.pi*(38+30*t/d)*t)>.75);return bp(r*g,f,f*4)*np.sin(np.pi*t/d)**.7
def lub():t=T(.15);return (np.sin(2*np.pi*(78*t-90*t*t))*np.exp(-t*24)+.18*bp(rng.standard_normal(len(t)),90,420)*np.exp(-t*30))*np.minimum(1,t*180)
def dub():t=T(.11);return (np.sin(2*np.pi*(104*t-130*t*t))*np.exp(-t*34)+.16*bp(rng.standard_normal(len(t)),120,600)*np.exp(-t*40))*np.minimum(1,t*180)
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def glass():t=T(.16);return (np.sin(2*np.pi*3150*t)*.5+np.sin(2*np.pi*4720*t)*.3)*np.exp(-t*46)+.5*bp(rng.standard_normal(len(t)),2500,7000)*np.exp(-t*90)
def paperf(d=.25):t=T(d);r=rng.standard_normal(len(t));return bp(r*(.4+.6*(np.sin(2*np.pi*23*t+3*np.sin(41*t))>0)),1500,7500)*np.sin(np.pi*t/d)**.8
def tock():return nz(.035,900,3600,120)
def pop():t=T(.06);return np.sin(2*np.pi*(420*t+1800*t*t))*np.exp(-t*60)*np.minimum(1,t*600)
def flow(a,b,g=.16,l=260,h=1100):
    d=b-a;t=T(d);add(a,bp(rng.standard_normal(len(t)),l,h)*(.6+.4*np.sin(2*np.pi*1.5*t)**2)*np.minimum(1,np.minimum(t*8,(d-t)*8)),g)
def tight(d):t=T(d);return bp(rng.standard_normal(len(t)),110,420)*(.55+.45*np.sin(2*np.pi*1.45*t))*np.minimum(1,np.minimum(t*8,(d-t)*8))
def buzz(d=.22):t=T(d);return bp(np.sign(np.sin(2*np.pi*96*t))*rng.standard_normal(len(t)),300,4200)*np.sin(np.pi*t/d)
def ticks(a,b,s=.085,g=.36):
    for i,t in enumerate(np.arange(a,b,s)):add(t,tock(),g,.2*(-1)**i)
def cross_(x):
    for d in(0,.16):add(x+d,whoosh(.16,900,6000),.42);add(x+d+.06,snap(),.75)
# 1 the two results land
def land(o):
    add(o+.08,swish(.2,500,3200),.35,.3);add(o+.27,glass(),.85,.35);add(o+.27,thud(),.5,.3);add(o+.42,glass(),.3,.35);add(o+.25,paperf(.22),.6);add(o+.44,thud(),.55);add(o+.44,paperf(.12),.4)
land(0.);add(.52,pop(),.4,.3)
x=c['attack'];add(x-.1,buzz(.26),.5);add(x,rev(thud(),.8,.7),1.0);add(x+.02,paperf(.2),.35)
for t in np.arange(.75,c['forty'],.72):add(t,lub(),.42 if t<x else .7);add(t+.2,dub(),.28 if t<x else .45)
add(c['how']-.02,whoosh(.32,200,2400),.36);add(c['how']+.1,breath(.5),.22)
# 2 the weight
a=c['forty'];ticks(a+.08,c['heavy']-.05,.05,.42);add(a+.05,whoosh(.55,300,1800,0),.3)
s=c['sat'];add(s-.34,swish(.36,140,1100),.6);add(s,rev(thud(),1.0,.8),1.25);add(s,nz(.4,60,420,11),.9);add(s+.02,creak(.35,240),.5);add(s+.05,nz(.12,1800,5200,45),.25);add(s+.08,breath(.25,0),.45);add(s+.2,tight(c['go']-s-.2),.6)
for t in(s+.55,s+1.15,s+1.8):add(t,breath(.4),.17);add(t+.05,creak(.18,260),.18)
ticks(c['got']-1.1,c['go']-.15,.11,.2)
# 3 in
a=c['go'];
for t in np.arange(0,D,1/F.BPM):
    if a<=t+.10<a+.5 or c['but']<=t+.10<c['his']:add(t+.10,lub(),.8);add(t+.34,dub(),.55)
add(a+.42,whoosh(.42,150,2600),.5);flow(a+.7,c['clot']+.5,.2)
k=c['crack']+.06;add(k-.10,creak(.12,600),.45);add(k,snap(),1.15);add(k,rev(thud(),.8,.7),1.0);add(k+.01,nz(.25,900,6000,16),.45)
for i in range(6):add(k+.1+i*.05,nz(.03,1500,5000,110),.2,U(-.4,.4))
for t in np.arange(c['clot']+.05,c['beyond']-.05,.075):add(t,nz(.07,180,1000,36),.36,U(-.4,.4));add(t,drop(170+U(-30,30)),.06)
b=c['beyond'];add(b-.05,swish(.9,120,700),.5);add(b+.3,rev(swish(1.1,90,420),.6,.6),.55);flow(b,c['cell'],.06,200,700)
# 4 the cell
a=c['cell'];add(a-.02,whoosh(.45,260,2600,0),.36);flow(a,c['test'],.09,300,900)
for i in range(16):add(a+.35+i*.06,pop(),.09,U(-.5,.5))
add(c['trop']-.02,whoosh(.3,500,2600),.25)
for i in range(4):add(c['trop']+.1+i*.1,pop(),.17)
d=c['damaged'];add(d-.04,creak(.3,420),.6);add(d+.05,nz(.3,500,4200,13),.55);add(d+.1,rev(thud(),.6,.6),.6)
for i in range(15):
    t=c['leak']+i*.17
    if t<c['test']-.1:add(t,pop(),.24,-.3);add(t+.55,drop(330+U(-60,60)),.09,-.5)
ticks(c['time']+.05,c['test']-.05,.07,.26);add(c['time'],swish(.18,500,2500),.25)
# 5 the count
a=c['test'];add(a+.05,glass(),.45)
for i in range(3):
    t=a+.15+i*1.0125
    if t<c['but']-.3:add(t,servo(.7),.10)
for i in range(2):add(a+.55+.4*i,snap(),.6);add(a+.57+.4*i,pop(),.3)
add(c['isnt'],whoosh(.35,300,2000),.25)
# 6 electricity
def spark_(g):t=T(.34);return bp(rng.standard_normal(len(t))*(rng.random(len(t))>.72),1800,9000)*np.sin(np.pi*t/.34)**.7*g
for t in np.arange(0,D,1/F.BPM):
    if c['but']<=t<c['his']-.2:add(t+.02,spark_(1.),.30 if t<c['starve'] else .18)
add(c['elec'],zap(),.30);a=c['starve'];add(a+.2,paperf(.25),.4);add(a,rev(swish(.9,100,420),.5,.5),.5)
e0,r0=0,0
for t in np.arange(0,D-.1,1/60):
    e,r,_=F.score(t);e1,r1=int(e*14),int(r*14)
    if e1!=e0:add(t,key(),.5,-.3);add(t,nz(.05,500,1500,70),.24,-.3)
    if r1!=r0:add(t,key(),.42,.3);add(t,nz(.05,300,900,70),.24,.3)
    e0,r0=e1,r1
add(c['mins']+.42,snap(),.7)
# 7 paper
a=c['his'];
for i in range(12):add(a+i*.10,nz(.03,1500,6000,110),.24,-.4+.07*i)
add(a,servo(1.2),.08);add(c['stretch']+.05,whoosh(.42,300,3000),.32);l=c['lifted'];add(l-.05,swish(.35,250,2600),.6);add(l+.22,snap(),.8);add(l+.22,rev(thud(),.6,.6),.7);add(c['st']+.05,whoosh(.35,400,2600,0),.26)
# 8 nobody
a=c['home'];add(a+.02,snap(),.6);cross_(a+.62);w=c['wait'];add(w,snap(),.5);add(w+.05,glass(),.3);ticks(w+.12,w+.6,.05,.4);cross_(w+.62)
# 9 go
a=c['line'];add(a+.02,paperf(.3),.4);b=c['pain'];add(b-.03,whoosh(.25,300,3000),.34);add(b+.06,rev(lub(),.4,.4),.8);add(b+.1,tight(c['open']-b),.6)
o=c['open'];d=c['wire']-o;t=T(d);add(o,bp(rng.standard_normal(len(t)),140,900)*np.minimum(1,t*3)*np.minimum(1,(d-t)*8)*(.7+.3*np.sin(2*np.pi*(7+4*t)*t)),.55)
q=o
while q<c['wire']-.1:add(q,nz(.05,300,1600,60),.4,U(-.3,.3));q+=.20-.07*(q-o)
add(o,creak(.3,500),.3)
w=c['wire'];add(w+.04,swish(.46,1800,6500),.32);add(w+.04,creak(.45,900),.16);b=c['ball'];add(b-.30,swish(.36,500,2600),.4);add(b+.06,tock(),.6);add(b+.12,swish(.5,130,900),.9);add(b+.14,creak(.42,190),.6)
for i in range(7):add(b+.16+i*.055,nz(.04,600,3200,80),.34)
s=c['stent'];add(s,snap(),.9);add(s+.02,glass(),.4);add(s+.04,swish(.25,400,1600),.35);flow(s+.12,c['two'],.34,220,1000);add(s+.12,swish(.6,120,800),.7)
# 10 too far, the drug
a=c['two'];add(a+.04,snap(),.5);ticks(a+.18,c['drug']-.12,.055,.4);add(a+.98,thud(),.6)
d=c['drug'];add(d,swish(.5,400,2600),.3);
for i in range(26):add(d+.35+i*.055,drop(420+U(-120,160)),.10,U(-.5,.5));add(d+.45+i*.05,nz(.05,900,4200,60),.13,U(-.4,.4))
flow(d+1.0,c['night'],.24,220,1000);add(c['safe'],snap(),.6);add(c['safe']+.02,pop(),.4)
# 11 tonight
a=c['night'];add(a+.1,breath(1.1),.14)
for i in range(30):add(a+.35+i*.038,pop(),.11+.004*i,U(0,.6))
add(c['high']+.1,snap(),.7);add(c['high']+.1,rev(thud(),.6,.6),.6)
a=c['wasnt'];add(a+.05,glass(),.4);add(a+.14,snap(),.6);b=c['early'];add(b,swish(.3,500,2600),.3);ticks(b+.05,b+.78,.05,.36);add(b+.80,snap(),.4)
done('/home/claude/px/vid/earlynumber/mix.wav',((c['go']+.7,c['test']),(c['wire'],c['two']),(c['drug'],c['night'])))
