import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('sleepvirus','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import numpy as np
c=C;R=lambda:rng.random();U=lambda a,b:rng.uniform(a,b);LOOP=D-.50
for k in('now','why','bec','every','but','gotin','marks','temper','sleep','people','arms','isnt','thats','rare','so','dont','get','prev','uae','two','cls'):cut(c[k])
cut(LOOP)
def nz(d,l,h,k):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*k)
def tk(t,g=.06,p=0):add(t,nz(.018,1800,5200,200),g,p)
def pop(t,g=.05,p=0,f=520):add(t,drop(f),g,p)
def paper(t,g=.2,p=0,d=.12):add(t,nz(d,1800,7000,22),g,p);add(t+.05,nz(d,2500,8000,30),g*.7,p)
def tickok(t,g=1.):add(t,nz(.06,1400,5200,50),.3*g);add(t+.08,nz(.12,1600,6000,28),.34*g)
def click(t,g=.25,p=0):add(t,nz(.025,900,3800,140),g,p);add(t+.018,nz(.03,300,1200,110),g*.7,p)      # a light switch
def hum(a,b,g=.05,lo=70,hi=230):x=T(b-a);add(a,bp(rng.standard_normal(len(x)),lo,hi)*(.75+.25*np.sin(2*np.pi*.6*x))*np.minimum(1,np.minimum(x,b-a-x)*4),g)
def crick(a,b,g=.02):                                              # night air
    for t in np.arange(a,b,.62):[add(t+i*.045,nz(.03,4200,5200,120),g,.5) for i in range(3)]
def scr(t,d=.10,g=.2,p=.1):x=T(d);add(t,bp(rng.standard_normal(len(x)),1800,6000)*np.sin(np.pi*x/d)**.6,g,p)
# hook: letters flutter off the page
paper(.02,.5);add(.05,whoosh(.5,500,5000),.4)
for i in range(34):add(.05+i*.055,nz(.05,2400,8000,60),.09+.07*R(),U(-.6,.6))
for i in range(5):t=c['now']+.10+i*.24;add(t,whoosh(.42,900,6000),.24,-.4+.2*i);[add(t+j*.05,nz(.03,2600,8000,100),.09,U(-.5,.5)) for j in range(8)]
add(c['why']+.05,thud(),.22);paper(c['rash'],.45,-.4);add(c['rash']+.02,snap(),.4,-.4);add(c['bec']-.28,whoosh(.36,300,4000),.36)
# baby: soft cloth, breath
for t in(c['bec']+.2,c['bec']+1.0):add(t,breath(.6),.12);add(t,nz(.3,400,1800,8),.06,.3)
add(c['got']-.02,whoosh(.4,300,1600,0),.16,.4);tickok(c['better']+.05,.7);add(c['every']+.05,whoosh(.85,200,1600),.24);[add(c['every']+.18+i*.36,nz(.09,300,1600,40),.18,-.3+.3*i) for i in range(3)]
# in we go
add(c['but']+.1,whoosh(1.1,120,1500),.24)
for i in range(5):add(c['little']+.02+i*.10,whoosh(.55,900,4500),.07,-.6+.2*i)
add(c['gotin']-.22,whoosh(.4,200,3600),.38)
hum(c['gotin'],c['marks'],.16);crick(c['gotin']+.3,c['then'],.05)
add(c['gotin']+.60,nz(.16,140,700,24),.34);add(c['gotin']+.62,nz(.2,900,3000,18),.10)
for t in np.arange(c['never']+.2,c['crept'],.55):add(t,nz(.12,90,300,20),.22)
def crawl(a,b,g=.11):
    for t in np.arange(a,b,.055):tk(t,g*(.6+.6*R()),U(-.3,.3));
    add(a,bp(rng.standard_normal(int((b-a)*sr)),500,1800)*np.sin(np.pi*np.linspace(0,1,int((b-a)*sr))),.05)
for a,b in((c['crept']+.12,c['next']+.10),(c['next']+.62,c['next']+1.70),(c['yrs']-.1,c['yrs']+.75),(c['then']+.05,c['then']+.55)):crawl(a,b);add(b,nz(.12,140,600,26),.26)
for t in(c['nof'],c['nor']):add(t,snap(),.4);tickok(t+.18,.8)
for i,t in enumerate(np.linspace(c['gotin']+.6,c['sev'],8)):click(t,.12,-.5)
click(c['ten'],.4,-.4);add(c['ten']+.02,thud(),.3,-.3)
for i in range(13):click(c['then']-.75+i*.215+.14,.40-.012*i,(-.4,.3,-.2,.4)[i%4])
x=T(1.0);add(c['dmg']-.05,bp(rng.standard_normal(len(x)),60,260)*np.linspace(1,0,len(x)),.30)
# marks slide, page thrown, night, voices
paper(c['marks'],.3);[scr(c['marks']+.12+i*.08,.38,.16,-.2+.2*i) for i in range(3)];add(c['fall']+.14,thud(),.4)
paper(c['temper']+.08,.55,.2,.2);add(c['temper']+.12,whoosh(.4,500,4000),.32,.4);add(c['temper']+.86,nz(.08,300,1600,50),.25,.6)
crick(c['sleep']+.1,c['people'],.07);[add(c['sleep']+.15+i*.42,nz(.02,1500,4000,180),.16,.3) for i in range(3)];add(c['sleep']+.3,breath(.7),.10);add(c['sleep']+.55,nz(.25,300,1500,10),.07)
add(c['diff']-.05,snap(),.6);add(c['diff']-.03,thud(),.35)
J0=c['jerk']-.42;n=int((J0-c['arms'])/.052)
for i in range(n):scr(c['arms']+i*.052,.04,.10+.05*R())
for m in(4,8):t=c['arms']+(J0-c['arms'])*(m-1)/11.5;scr(t,.13,.34,.2)
for t in(J0+.10,c['jerk']+.24):add(t,nz(.12,300,1800,28),.26);add(t+.1,nz(.06,200,900,60),.24)
for i in(-.12,.04):scr(c['bad']+i,.12,.5);add(c['bad']+i,nz(.05,400,1800,60),.3)
hum(c['thats'],c['rare'],.12);add(c['called']+.40,thud(),.55);add(c['called']+.42,snap(),.4)
# shelf: glass, an empty place
for i in range(3):add(c['rare']+.08+i*.13,nz(.06,2600,7000,70),.16,(-.5,.4,0)[i])
[tk(c['cure']+.1+i*.09,.09) for i in range(12)]
for i in range(4):t=c['losing']+.0+i*.36;click(t,.34,(-.4,.4)[i%2]);add(t,nz(.10,200,900,34),.22,(-.4,.4)[i%2])
add(c['dont'],nz(.4,300,1600,9),.24,.3);add(c['dont']+.36,nz(.14,120,600,28),.30,.3);add(c['dont']+.4,breath(.4),.07)
for i in range(18):tk(c['get']+.08+i*.048,.07,U(-.4,.4))
add(c['get']+.05,hiss(.8),.03);tickok(c['chk']+.02)
# the shield
hum(c['prev'],c['uae'],.10);add(c['prev']+.12,whoosh(.5,400,3400),.30);add(c['prv']+.2,shimmer(.4),.03)
for t,p in((c['prv']+.05,-.3),(c['nom']-.12,.4),(c['nom']+.30,-.3),(c['noss']-.05,.3),(c['noss']+.35,-.4)):add(t,whoosh(.34,900,4500),.14,p);add(t+.36,nz(.10,220,1100,34),.42,p);add(t+.36,nz(.06,1600,5000,60),.24,p)
paper(c['vac'],.3,-.4);paper(c['vac']+.12,.3,.4)
for t,p in((c['m12'],-.4),(c['m18'],.4)):add(t,thud(),.5,p);add(t,snap(),.5,p);tickok(t+.10,.8)
for i,p in enumerate((-.35,.35)):t=c['two']+.02+i*.24;add(t,whoosh(.2,500,3200),.26,p);add(t+.24,nz(.06,900,4200,60),.26,p);add(t+.32,nz(.08,300,1500,44),.24,p)
# hands go up, words come home
for i in range(12):t=c['cls']+.06+i*.055;add(t,whoosh(.22,500,2600),.10,U(-.6,.6));add(t+.1,nz(.07,300,1500,50),.08,U(-.6,.6))
for t in np.arange(c['cls']+.3,LOOP,.29):add(t,nz(.10,400,1800,30),.06,U(-.5,.5))
add(LOOP,whoosh(.46,400,5000,0),.38)
for i in range(16):add(LOOP+.02+i*.027,nz(.04,2400,8000,80),.12,U(-.5,.5))
paper(D-.09,.25)
done('/home/claude/px/vid/sleepvirus/mix.wav',())
