import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('elbowspleen','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;U=rng.uniform
for k in F.CUT:cut(c[k])
cut(F.LOOP+.1)
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def air(d,l=250,h=1100,f=.15):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t,d-t)/f)*(.75+.25*np.sin(2*np.pi*.6*t))
def kick():a=nz(.14,70,380,28);b=nz(.05,700,2600,80);a[:len(b)]+=.5*b;return a
def squelch(d=.18):t=T(d);return bp(rng.standard_normal(len(t)),180,1100)*np.sin(np.pi*t/d)*(.6+.4*np.sin(2*np.pi*34*t))
def beat():return rev(np.pad(nz(.12,40,130,26),(0,10)),.2,.15)
def step():a=nz(.09,90,420,42);b=nz(.06,900,3600,60);a[:len(b)]+=.35*b;return a
def clang():t=T(.6);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in((311,11),(747,15),(1319,20),(2210,28)))*.3+nz(.6,300,3000,22)
def bird():t=T(.09);return np.sin(2*np.pi*(3000*t+6000*t*t))*np.sin(np.pi*t/.09)**2
def pitchair(a,b):
    add(a,air(b-a),.13)
    for i in range(int((b-a)*1.6)):add(a+U(.1,b-a-.1),bird(),.022,U(-.7,.7))
for a,b in((0,c['one']),(c['he17'],c['virus']),(c['trap'],c['nocon']),(c['belly'],c['canth']),(c['yes'],D)):pitchair(a,b)
# hook: leap, elbow through the air, time stops
add(0,kick(),.9,-.2);add(.03,swish(.42,300,2400),.6);add(.20,swish(.28,600,4200),.6,.3);add(.47,rev(thud(),.7,.5),.75);t=T(1.7);add(.55,bp(rng.standard_normal(len(t)),90,320)*np.exp(-t*1.1),.45)
for k in(.42,c['throat']+.30):add(k,snap(),.55,.4);add(k+.05,key(),.6,.4)
add(c['elbow'],shimmer(.45),.09);add(c['elbow'],whoosh(.45,250,3000),.28)
for t in np.arange(c['elbow']+.4,c['oper'],.45):add(t,beat(),.75,-.2)
add(c['oper'],servo(.28),.10);add(c['oper']+.28,rev(clang(),.5,.4),.34);add(c['oper']+.34,snap(),.7);t=T(c['he17']-c['oper']-.4);add(c['oper']+.4,bp(rng.standard_normal(len(t)),110,240),.16)
for t in np.arange(c['had'],c['virus'],.5):add(t,beat(),.6)
# cells
t=T(c['look']-c['virus']);add(c['virus'],bp(rng.standard_normal(len(t)),90,480)*(.6+.4*np.sin(2*np.pi*1.1*t)),.16)
add(c['virus']+.1,swish(.4,300,1600),.35,-.4);add(c['hides']+.06,squelch(.26),.7);add(c['hides']+.1,drop(380),.2)
for i in range(11):add(c['so']+.15+.05*i,swish(.3,160,900),.22,U(-.8,.8));add(c['army']+.42+.05*i,squelch(.12),.34,U(-.7,.7))
for t in np.arange(c['hunt']+.3,c['look'],.13):add(t,nz(.05,900,4200,90),.26,U(-.6,.6))
# ribs and spleen
add(c['look']+.12,shimmer(.4),.09);add(c['look']+.1,whoosh(.7,200,2400),.30);add(c['thats'],drop(420),.2);add(c['thats']+.05,beat(),.7)
for t in np.arange(c['those'],c['full'],.12):add(t,squelch(.11),.26,-.5+.5*U(0,1))
add(c['full']-.5,squelch(.35),.6);t=T(c['swell']-c['full']);add(c['full'],bp(rng.standard_normal(len(t)),120,620)*(.5+.5*np.abs(np.sin(2*np.pi*2.6*t)))*np.minimum(1,(t[-1]-t)*8),.26)
for i in range(9):add(c['swell']+.08+i*.085,squelch(.14),.30+.03*i)
add(c['swell']+.06,swish(.8,100,520),.5);t=T(1.1);add(c['thin']+.05,bp(np.sign(np.sin(2*np.pi*(46+30*t)*t)),300,1500)*np.sin(np.pi*t/1.1)**2,.12)
add(c['peek']+.05,squelch(.4),.55)
for i in range(12):add(c['peek']+.06+i*.032,key(),.30,-.4+.07*i)
# scoreboard
add(c['trap']+.04,swish(.28,200,1500),.45);add(c['trap']+.28,rev(clang(),.4,.3),.30)
for i in range(20):add(c['tfirst']-.2+i*.055,key(),.32,-.5+.05*i)
for i in range(16):add(c['trap']+.5+i*.12,nz(.03,300,900,90),.16)
add(c['tfirst']+.6,snap(),.7,.5);add(c['tear'],rev(thud(),.6,.5),.8);add(c['tear']+.42,snap(),.8,.3)
for t in np.arange(c['tfirst']+.5+.25/1.7,c['great']-.05,1/1.7):add(t,kick(),.34,.5)
for t in np.arange(c['great']+.25/1.9,c['therm'],1/1.9):add(t,kick(),.7,-.2)
# wrong answer
add(c['therm'],swish(.24,400,2600),.4,.5);add(c['therm']+.30,beep(1500,.06),.05,.2);add(c['therm']+.42,beep(1500,.06),.05,.2)
for d in(0,.16):add(c['cant']+.05+d,whoosh(.16,900,6000),.42);add(c['cant']+.11+d,snap(),.75)
# locker
a=c['nocon'];add(a+.12,swish(.4,300,1800),.4,-.4);add(a+.54,nz(.12,150,900,32),.9);add(a+.60,nz(.08,1200,5000,60),.35);add(a+.70,nz(.08,150,900,45),.4)
a=c['nohea'];add(a+.12,swish(.3,150,900),.4);add(a+.42,rev(nz(.3,45,260,14),.4,.3),1.4);add(a+.42,clang(),.36)
a=c['least'];add(a-.2,swish(.3,200,1400),.4);add(a+.12,rev(clang(),.6,.5),.75);add(a+.12,thud(),.8);add(a+.30,snap(),.9,.4);add(a+.34,nz(.12,900,3000,40),.5);add(a+.38,swish(.16,1200,6000),.4)
for i in range(8):add(c['until']+.3+i*.15,squelch(.13),.36-.02*i)
add(c['norm']+.28,snap(),.7,.5);add(c['norm']+.34,key(),.7,.5)
# danger
add(c['belly']+.05,swish(.4,250,1200),.4);add(c['belly']+.12,breath(.5),.28)
for t in np.arange(c['belly']+.05,c['canth'],.36):add(t,beat(),.8)
add(c['faint']+.05,swish(.6,180,900),.4);add(c['hosp'],air(1.0,90,420,.1),.5,.2);add(c['hosp']+.1,swish(.42,1500,5000),.22,.2)
for i in range(3):add(c['hosp']+.05+i*.33,beep(780 if i%2 else 620,.28),.045,.3)
add(c['tears'],rev(nz(.34,300,3400,11),.4,.3),.8);add(c['tears'],thud(),.4)
t=c['tears']+.45
while t<c['yes']:add(t,drop(U(240,420)),.18*U(.6,1),U(-.4,.4));t+=U(.12,.2)
# oranges
for t in np.arange(c['yes']+.1,F.LOOP,.476):add(t,step(),.55,-.2)
for t in np.arange(c['yes']+.2,F.LOOP,.95):add(t,nz(.05,1400,4200,80),.12,.1)
for q in np.arange(c['yes'],F.LOOP,1/.78):add(q+.02,kick(),.32,.5)
add(c['orng']+.15,kick(),.5,.4);add(c['orng']+.2,swish(.7,300,2200),.35,.3)
done('/home/claude/px/vid/elbowspleen/mix.wav',((c['virus'],c['look']),(c['those'],c['swell']),(c['thin'],c['peek'])))
