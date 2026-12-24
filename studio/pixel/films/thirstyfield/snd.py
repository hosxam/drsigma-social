import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/thirstyfield')
import sndlib as L;L.load('thirstyfield','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;U=rng.uniform;_w=whoosh
def whoosh(d=.4,l=300,h=3500,up=1):return _w(d,l,max(h,1500),up)
import film as Fm
for k in Fm.CUT:cut(c[k])
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def tick(g=200):return nz(.03,2400,8000,g)
def wind(d,l=180,h=900):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**.7*(.6+.4*np.sin(2*np.pi*.9*t+1))
def bub(f=520):t=T(.10);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*34)*np.minimum(1,t*500)
def bubs(a,b,r,g,lo=420,hi=900):
    for t in np.arange(a,b,1/r):add(t+U(0,.5/r),bub(U(lo,hi)),g,U(-.6,.6))
def water(d):t=T(d);x=bp(rng.standard_normal(len(t)),500,3200);return x*np.sin(np.pi*t/d)**.6*(.55+.45*np.abs(np.sin(2*np.pi*(5*t+.6*np.sin(9*t)))))
def crack(d=.8,g0=14,g1=44):
    n=int(d*sr);o=np.zeros(n);x=0.
    while x<d-.03:i=int(x*sr);s=nz(.028,900,6200,U(110,240))*U(.4,1.);o[i:i+len(s)]+=s[:n-i];x+=U(.4,1.6)/(g0+(g1-g0)*x/d)
    return o
def pencil(d=.14):t=T(d);return bp(rng.standard_normal(len(t)),1500,6500)*np.sin(np.pi*t/d)
def grit(d=.6):t=T(d);return bp(rng.standard_normal(len(t)),2200,7500)*np.sin(np.pi*t/d)*(np.abs(np.sin(2*np.pi*19*t))**3)
def crossed(a):
    for d in(0,.16):add(a+d,whoosh(.16,900,6000),.45);add(a+d+.07,snap(),.85)
# hook: rows ticked off
for i in range(7):add(.05+i*.15,pencil(.11),.55,-.2+.08*i);add(.12+i*.15,nz(.05,900,5200,80),.45,-.2+.08*i)
add(.05,whoosh(1.1,180,1500),.32);add(c['face']+.06,pencil(.14),.6,.3);add(c['face']+.18,snap(),.6,.3);add(c['face'],breath(.8),.10)
a=c['eye'];add(a+.1,whoosh(1.3,140,2200),.55);add(a+.75,rev(thud(),.8,.6),.5);add(c['same']+.05,wind(1.2),.40);add(c['same']+.2,crack(.8),.25)
# farm
add(c['farm'],wind(3.2,160,800),.30);add(c['farm']+.3,water(2.9),.20);bubs(c['fed'],c['ret'],7,.10);add(c['fed']+.05,nz(.3,250,900,12),.3)
r=c['ret'];add(r+.05,rev(whoosh(.9,160,2600),.8,.5),.55);add(r+.2,thud(),.45);bubs(c['pipes'],c['years'],8,.09,260,520)
for t in np.arange(c['pipes']+.1,c['bulge'],.62):add(t,thud(),.20)
# sugar, weak, bulge, leak, close
for t in np.arange(c['years'],c['leak'],.055):add(t+U(0,.03),nz(.04,2600,9500,130),U(.10,.30),U(-.8,.8))
add(c['weak'],crack(.7,10,40),.45);b=c['bulge'];add(b,whoosh(.45,140,900),.55);add(b+.06,crack(.45,30,14),.35);add(b+.38,thud(),.6)
add(c['leak'],water(.75),.55);bubs(c['leak'],c['close']+.1,20,.20,380,800);q=c['close'];add(q,nz(.5,180,800,8),.6);add(q+.12,crack(.5,30,20),.40);add(q+.5,thud(),.65)
# the field dries
add(c['out'],wind(2.2),.38);add(c['dry']-.2,crack(1.3,12,60),.62,-.2);add(c['dry'],grit(1.1),.22,-.2);add(c['no'],breath(.8),.10)
for i in range(6):add(c['reads']+.03+i*.045,nz(.05,700,3600,70),.38,-.3+.12*i)
add(c['green'],water(1.3),.14);add(c['green'],wind(1.4),.2)
for t in np.arange(c['call']+.15,c['new']+.2,.392):add(t,rev(nz(.25,240,1100,14),.7,.6),.42)
d=c['burst']-c['new'];add(c['new'],crack(d,16,34),.40);
for i in range(22):add(c['new']+.1+U(0,1.4),whoosh(U(.12,.25),400,3000),U(.10,.22),U(-.6,.6))
add(c['flim'],crack(.8,20,50),.35);b=c['burst'];add(b,nz(.3,700,7000,12),.85);add(b,thud(),.85);add(b+.05,water(.95),.55);bubs(b+.1,c['scar'],14,.17,280,620);add(c['jelly'],whoosh(1.,130,900,0),.35)
# scar tightens, film lifts
add(c['scar'],crack(.8,24,40),.45);p=c['pull'];add(p,crack(1.5,18,70),.62);t=T(1.5);add(p,bp(rng.standard_normal(len(t)),150,700)*(t/1.5)**1.5*np.minimum(1,(1.5-t)*8),.7);add(p+1.42,thud(),.7)
add(c['orr'],water(1.35),.55);bubs(c['orr'],c['swell'],13,.16);add(c['swell'],whoosh(.9,120,800),.6);bubs(c['swell'],c['blur'],8,.15,220,460)
add(c['blur']+.1,rev(whoosh(1.2,150,1500,0),.9,.7),.5);add(c['late'],thud(),.5);add(c['late'],shimmer(.7),.05)
add(c['fine']+.05,snap(),.6);crossed(c['isnt']+.02)
a=c['drops'];add(a,whoosh(.25,300,2600),.35);add(a+.36,drop(560),.75);add(a+.40,water(.4),.25);add(a+.4,whoosh(.5,140,800),.3)
add(c['look'],whoosh(.5,300,3600),.35);k=c['back'];add(k,nz(.05,1500,7000,90),.8);add(k+.07,nz(.06,900,4200,70),.55);add(k+.05,servo(.35),.05);add(k+.2,pencil(.22),.45,-.4)
for i in range(4):add(c['every']+.05+i*.24,nz(.17,900,6500,18),.6);add(c['every']+.12+i*.24,snap(),.5)
for k in('t2','t1'):add(c[k]-.05,whoosh(.2,300,3000),.4);add(c[k]+.12,snap(),.7)
for i in range(8):add(c['t2']+.38+i*.09,snap(),.42,-.5+.13*i)
for i in range(3):add(c['five']+.28+i*.09,snap(),.45,.2+.13*i)
add(c['t1']+.12,pencil(1.),.22)
for i in range(17):q=c['found']+.12+i*1.05/17;add(q,nz(.03,1800,8000,130),.42,-.3+.03*i);add(q,nz(.05,200,700,70),.2)
add(c['treat']+.1,crack(.7,30,8),.22);add(c['again']+.05,pencil(.5),.4);add(c['again']+.36,pencil(.13),.55,.3);add(c['again']+.47,snap(),.6,.3)
n=c['now'];add(n,whoosh(1.2,150,1800),.5);add(n+.2,wind(1.8),.40);add(n+.5,crack(1.1,14,40),.35);add(c['where']+.1,pencil(.35),.5,-.2);add(D-.4,shimmer(.35),.05)
done('/home/claude/px/vid/thirstyfield/mix.wav',((c['pipes'],c['out']),(c['jelly'],c['orr']),(c['swell'],c['blur'])))
