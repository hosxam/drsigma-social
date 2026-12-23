import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/cupboarddoor']
import sndlib as L;L.load('cupboarddoor','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;U=rng.uniform
for k in F.CK:cut(c[k] if isinstance(k,str) else k)
cut(F.LOOP)
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def room(a,b,l,h,g):t=T(b-a);add(a,bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t,(b-a)-t)*5)*(.8+.2*np.sin(2*np.pi*.4*t)),g)
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def creak(d=.3,f=60):t=T(d);return bp(np.sign(np.sin(2*np.pi*(f*t+70*t*t)))*U(.6,1,len(t)),300,1700)*np.sin(np.pi*t/d)
def wood(g=1.):return rev(np.pad(nz(.12,160,900,38)+.6*nz(.12,900,3000,90),(0,10)),.4,.3)*g
def page():return swish(.18,900,5200)
def wet(d=.3,f=260):t=T(d);return bp(rng.standard_normal(len(t)),f,f*4)*np.sin(np.pi*t/d)**2*(1+.5*np.sin(2*np.pi*27*t))
def lub(t,g):
    x=T(.13);add(t,np.sin(2*np.pi*(72*x-60*x*x))*np.exp(-x*22),g);y=T(.09);add(t+.13,np.sin(2*np.pi*(96*y-80*y*y))*np.exp(-y*34),g*.7)
def knock(t,g=1.):add(t,wood(),1.1*g);add(t,thud(),.7*g);add(t+.005,snap(),.6*g)
def china(t,g=.2):
    for i in range(3):x=T(.12);add(t+i*.06,np.sin(2*np.pi*(2300+U(-500,900))*x)*np.exp(-x*60)*.4+nz(.12,3000,8000,90)[:len(x)],g*(1-.25*i),U(-.2,.5))
# the kitchen, the door
room(0,c['so'],120,600,.10);add(0,creak(.22,90),.55,.2);add(0,swish(.22,300,2400),.35);knock(F.HIT);china(F.HIT+.05,.3);add(.55,breath(.35),.14);add(.62,swish(.3,400,2400),.25);add(1.0,creak(.5,50),.18,.4);add(2.1,swish(.3,500,2600),.25)
for i in range(3):t=c['forgot']+.05+i*.28;add(t,page(),.65,-.3+.3*i);add(t+.05,nz(.06,1500,6000,60),.4)
room(c['so'],c['age'],90,260,.20);add(c['so'],hiss(1.2),.05);add(c['so']+.1,swish(.5,300,1500),.2,.4)
def jingle(t,g=.3,n=5):
    for i in range(n):x=T(.09);add(t+i*.045+U(0,.02),np.sin(2*np.pi*U(3100,5600)*x)*np.exp(-x*70)*.5+nz(.09,3500,9000,110)[:len(x)],g*(1-i*.12),U(-.1,.5))
jingle(c['so']+.45,.22);jingle(c['keys']+.08,.5,7);add(c['keys']+.12,thud(),.35);add(c['keys']+.5,swish(.3,400,1800),.2,.4)
# into the head
add(c['age']+.15,whoosh(.6,200,2200),.30);add(c['shr'],wet(.9,160),.30);add(c['gap'],swish(.6,200,1100),.25);add(c['gap']+.1,snap(),.4)
for i in range(4):add(c['thin']+.15+i*.14,rev(creak(.16,120),.3,.3),.30,-.4+.25*i)
for t in np.arange(c['rub']+.1,c['one']-.15,.30):add(t,creak(.22,44),.42,.2)
add(c['rub']+.2,snap(),.5,.3)
add(c['one'],creak(.25,90),.5);knock(c['one']+.34,1.);china(c['one']+.4,.2)
add(c['leak']+.26,nz(.10,500,3000,40),.7);add(c['leak']+.26,wet(.2),.4)
t=c['leak']+.5
while t<c['feel']-.1:add(t,rev(drop(300+U(-40,40)),.5,.4),.34,U(-.3,.3));t+=.54
room(c['feel'],c['old'],120,600,.10);add(c['feel']+.42,swish(.2,1200,5000),.15);add(c['feel']+.55,breath(.3),.12);china(c['feel']+.95,.12)
# old blood, skin, vessels
add(c['old'],wet(.8,90),.45);add(c['old']+.7,wet(.7,110),.35);add(c['wrap']+.1,wet(1.2,300),.30);add(c['wrap']+.1,creak(1.2,30),.18)
for i in range(11):add(c['grow']+.18+i*.10,wet(.09,700),.42,U(-.5,.5));add(c['grow']+.2+i*.1,key(),.25,U(-.5,.5))
t=c['leaky']
while t<c['week']:add(t,drop(260+U(-50,60)),.22,U(-.6,.6));t+=U(.12,.26)
for i in range(2):add(c['week']+.05+i*.46,page(),.6,.4);add(c['week']+.35+i*.46,swish(.3,300,1500),.2,.4)
add(c['full']+.25,rev(thud(),.7,.5),.9);add(c['full']+.25,snap(),.5);add(c['lean']+.05,wet(1.1,80),.6);add(c['lean']+.05,creak(1.1,26),.35)
for i in range(3):lub(c['full']+.3+i*.72,.6)
for i in range(3):lub(c['head']+.05+i*.42,.8+.1*i)
add(c['head'],whoosh(1.2,150,1300),.35)
# three times of day
for i in range(4):x=T(.09);add(c['clr']+.08+i*.12,np.sin(2*np.pi*(3300+900*np.sin(2*np.pi*22*x))*x)*np.sin(np.pi*x/.09),.05,.4)
add(c['slp']+.1,breath(.75),.26);add(c['lost'],swish(.6,120,600),.35);x=T(.7);add(c['lost']+.05,bp(np.sign(np.sin(2*np.pi*31*x)),3200,5200)*(np.sin(2*np.pi*2.4*x)>.1),.05,.4)
# family
room(c['fam'],c['ask'],100,500,.10)
for i in range(6):add(c['fam']+.08+i*.13,bp(rng.standard_normal(3400),420,1700)*np.hanning(3400),.07,-.4)
add(c['just']+.02,snap(),.5)
for d in(0,.16):add(c['arr']+d,whoosh(.16,900,6000),.42);add(c['arr']+d+.06,snap(),.8)
for i in range(7):add(c['arr']+.27+i*.07,snap(),.45,-.5+.16*i)
# old film, tablets
x=T(c['thn']-c['ask'])
for t in np.arange(c['ask'],c['thn']-.05,1/12.):add(t,key(),.20,.2)
knock(c['ask']+.30+.40,.8);add(c['ask']+1.2,breath(.3),.10)
for i in range(12):add(c['thn']+.06+i*.045+U(0,.02),nz(.03,1400,5200,110),.45*(1-i/16),U(-.4,.4))
add(c['thn']+.75,nz(.05,900,3000,80),.4);jj=c['scan'];b=c['today']-.34
add(jj,servo(b-jj),.12)
for i in range(3):add(jj+.05+i*.26,whoosh(.3,200,1700),.18,-.5 if i%2 else .5)
add(b,hiss(.4),.12)
for i in range(8):add(b+i*.04,key(),.3,-.4+.1*i)
add(b+.4,swish(.35,500,3500),.2);add(c['press'],snap(),.5);add(c['press']+.05,wet(.4,90),.35)
# washed out
s=c['wash'];add(s,servo(.22),.16);add(s+.2,snap(),.7);x=T(max(.3,c['like']-s-.35));add(s+.22,bp(rng.standard_normal(len(x)),400,2600)*(.6+.4*np.sin(2*np.pi*21*x))*np.minimum(1,(x[-1]-x)*8),.24,-.3)
for i in range(8):add(s+.26+i*.10,key(),.4,-.4+.1*i);add(s+.28+i*.10,drop(360+22*i),.08,-.3)
add(c['like']-.16,breath(.3),.2)
room(c['like'],D,120,600,.10);jingle(c['like']+.15,.35);jingle(c['cup']-.75,.2,3);add(c['cup']+.1,creak(.5,62),.5,.3);add(c['cup']+.15,swish(.35,300,1800),.25);add(F.LOOP-.05,creak(.35,85),.4,.2)
done('/home/claude/px/vid/cupboarddoor/mix.wav',[(c['shr'],c['one']),(c['leak'],c['feel']),(c['old'],c['head']),(s,c['like'])])
