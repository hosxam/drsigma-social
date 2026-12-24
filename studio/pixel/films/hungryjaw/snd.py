import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('hungryjaw','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;U=rng.uniform
for k in('cost','watch','tooth','hungry','head','same','behind','goes','name','us','high','ifs','doc','comp','listen'):cut(c[k])
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def room(d,l=80,h=420):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t,d-t)*5)*(.8+.2*np.sin(2*np.pi*.4*t))
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def crunch(d=.16,n=110):
    o=np.zeros(int(d*sr))
    for i in range(int(d*n)):
        j=int(U(0,max(.001,d-.03))*sr);g=nz(.02,700,4200,220);m=min(len(g),len(o)-j);o[j:j+m]+=g[:m]*U(.2,1)
    return o
def squelch(d=.18):t=T(d);return bp(rng.standard_normal(len(t)),180,1100)*(.5+.5*np.sin(2*np.pi*38*t*(1+t*3)))*np.sin(np.pi*t/d)**1.5
def bub(f=300):t=T(.09);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*34)*np.minimum(1,t*300)
def ache():t=T(.34);return np.sin(2*np.pi*(74*t-30*t*t))*np.sin(np.pi*np.minimum(1,t/.34))**1.4+.25*bp(rng.standard_normal(len(t)),120,480)*np.exp(-t*12)
def clink():t=T(.18);return (np.sin(2*np.pi*2350*t)+.6*np.sin(2*np.pi*3710*t))*np.exp(-t*42)*.6+.8*nz(.18,1500,6000,90)
def stream(d,g=1):t=T(d);return bp(rng.standard_normal(len(t)),240,900)*(.65+.35*np.sin(2*np.pi*1.25*t)**2)*np.minimum(1,np.minimum(t,d-t)*6)*g
def cloth(d=.6):t=T(d);return bp(rng.standard_normal(len(t)),260,2100)*np.sin(np.pi*t/d)**1.3*(.7+.3*np.sin(2*np.pi*13*t))
def gasp():return breath(.32,1)
def tick():return nz(.04,2200,6500,170)
# hook: crunch, stop, hand up, bread lands on the plate
add(0,room(4.4),.05);add(.01,crunch(.22,150),.55);add(.22,crunch(.12),.35);add(.29,swish(.2,400,2200),.5,-.4);add(.40,thud(),.50,-.3);add(.42,gasp(),.22);add(.44,swish(.38,300,1500),.25,.3);add(.84,clink(),.32,.4);add(.85,thud(),.35,.4)
for x in np.arange(.6,2.6,.66):add(x,ache(),.30,-.3)
add(c['cost']+.3,whoosh(1.1,150,1600,0),.35)
# ten bites
add(c['watch'],room(5.4),.05);add(c['watch']+.12,swish(.7,250,1200),.25,.3);add(c['bite'],crunch(.24,150),.6);add(c['bite']+.02,tick(),.4)
for i in range(4):add(c['bite']+.28+i*.17,crunch(.09,90),.22)
for i in range(9):
    x=c['tenth']-.45+i*(c['aches']-c['tenth']+.35)/8.2;add(x,tick(),.45);add(x+.02,crunch(.08,120),.30)
add(c['aches'],swish(.24,400,2000),.45,-.4);add(c['aches']+.22,thud(),.4,-.3)
for x in(c['aches']+.28,c['aches']+.72):add(x,ache(),.55,-.2)
add(c['stops']+.08,breath(.8,0),.22);add(c['fades']+.2,ache(),.18,-.2)
# not a tooth
for x in np.arange(c['tooth']+.15,c['muscle']-.1,.31):add(x,clink(),.09);add(x,nz(.05,900,3000,120),.20)
for d in(0,.16):add(c['doesnt']+.05+d,swish(.14,600,3800),.65);add(c['doesnt']+.13+d,thud(),.35)
for x in np.arange(c['muscle']+.35,c['go']-.1,.5):add(x,ache(),.42)
# into the wall
add(c['go'],whoosh(.95,200,2600),.55);add(c['art'],stream(c['hungry']-c['art']),.26)
for i in range(22):add(c['own']-.1+i*.105,bub(U(190,420)),.20,U(-.7,.7))
for i in range(8):add(c['wall']+.1+i*.16,squelch(.16),.22,U(-.5,.5))
add(c['swells'],squelch(.7),.5);add(c['inward'],squelch(1.0),.6);add(c['inward']+.1,servo(.9),.0);add(c['pipe']+.05,whoosh(.6,200,1700,0),.35)
for x in np.arange(c['hungry']+.2,c['temple']-.1,.5):add(x,ache(),.5)
add(c['temple'],swish(.4,300,1800),.35)
for x in np.arange(c['temple']+.4,c['same']-.15,.48):add(x,ache(),.45)
add(c['same']+.05,whoosh(1.6,160,1500),.35);add(c['tiny'],stream(c['dark']-c['tiny'],.8),.22)
for x in np.arange(c['behind']+.1,c['noache'],.30):add(x,nz(.05,3000,8000,120),.13,-.3+.4*((x*3)%1))
add(c['dark']-.1,whoosh(.6,120,1500,0),.45);add(c['goes']+.0,cloth(.8),.55);add(c['goes']+.72,thud(),.3);add(c['mins']-.08,cloth(.5),.45);add(c['good']-.02,cloth(.55),.60);add(c['good']+.44,thud(),.75)
add(c['name']+.05,stream(1.9),.2);add(c['name']+.4,squelch(.4),.35)
# clinic
add(c['us'],room(4.1,60,260),.07);add(c['us'],swish(.36,300,1600),.4,.4);add(c['us']+.33,thud(),.4,.3);add(c['bx']+.02,swish(.34,300,1600),.4,-.4);add(c['bx']+.33,clink(),.22,-.4)
add(c['prove']+.1,tick(),.5);add(c['prove']+.2,tick(),.5);add(c['ster']+.05,swish(.5,250,1800),.6,-.3);add(c['ster']+.38,clink(),.22,.3);add(c['ster']+.52,thud(),.7,-.2)
for i in range(5):add(c['ster']+.56+i*.03,nz(.03,1500,5000,170),.25)
for i in range(16):add(c['high']+i*.06,bub(U(380,760)),.16,U(-.6,.6))
add(c['high'],stream(1.2),.32);add(c['today']+.02,swish(.1,500,3000),.4);add(c['today']+.12,thud(),.95)
add(c['ifs'],cloth(.9),.30);add(c['doc'],room(1.9,60,260),.06);add(c['doc']+.1,swish(.5,250,1500),.3,.4);add(c['doc']+.66,tick(),.6,.2)
for x in np.arange(c['comp']+.15,c['eyes']-.1,.38):add(x,ache(),.6)
add(c['eyes'],whoosh(.5,150,1600,0),.3);add(c['listen'],room(2.),.05);add(c['listen']+.35,breath(.7,0),.2);add(LP:=D-.66,swish(.55,300,1500),.35,.3)
done('/home/claude/px/vid/hungryjaw/mix.wav',[(c['art'],c['hungry']),(c['tiny'],c['dark']),(c['name'],c['us']),(c['high'],c['ifs'])])
