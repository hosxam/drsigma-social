import math
import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('pluggedpipes','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F;c=F.c;LOOP=F.LOOP
for k in F.CK:cut(c[k])
cut(LOOP)
q=np.arange(N)/sr
def wheeze(ks,fs,g,pan,rate,seed):
    """breathy, unsteady whistle, no tune"""
    r=np.random.default_rng(seed);e=np.interp(q,[a for a,_ in ks],[b for _,b in ks]);p=(q*rate)%1;out=np.sin(np.pi*np.clip((p-.30)/.68,0,1))**.7;inn=np.sin(np.pi*np.clip(p/.28,0,1))**1.2;n=r.standard_normal(N)
    wob=np.cumsum(sosfilt(butter(2,5,'low',fs=sr,output='sos'),r.standard_normal(N)));wob/=np.abs(wob).max();rough=1+.35*np.sin(2*np.pi*27*q+3*np.sin(2*np.pi*3.1*q));w=np.zeros(N)
    for f,a in fs:w+=a*np.sin(2*np.pi*np.cumsum(f*(1+.05*np.sin(2*np.pi*(.9+f/2000)*q+f)+.05*wob-.09*p))/sr)
    add(0,e**1.25*(out*rough*(w*.5+(bp(n,700,2600)+1.3*bp(n,400,520))*.8)+inn*bp(n,500,1800)*.8),g,pan)
LP=[(LOOP,0),(LOOP+.05,1),(DU,1)] if (DU:=F.DUR) else []
wheeze([(0,1),(.3,.95),(.5,.5),(c['inh'],.5),(c['helps']+.35,.4),(c['helps']+.95,0),(c['same']-.02,0),(c['same']+.04,.8),(c['relax']-.05,.8),(c['relax'],0)]+LP,((420,.4),(660,.3)),.50,-.35,1.0,3)
wheeze([(0,.7),(.3,.65),(.5,.38),(c['why'],.38),(c['why']+.1,1),(c['go']-.05,1),(c['go'],0),(c['so']-.02,0),(c['so']+.1,1),(c['same'],.9),(c['relax']-.02,.9),(c['relax']+.1,.28),(c['needs']-.05,.25),(c['needs'],0)]+LP,((560,.35),(830,.3),(1130,.15)),.44,.35,1.55,5)
def squish(d=.3,f=300):t=T(d);return bp(rng.standard_normal(len(t)),f,f*4)*np.sin(np.pi*t/d)**2*(1+.6*np.sin(2*np.pi*31*t))
def creak(d):t=T(d);return bp(np.sign(np.sin(2*np.pi*(38*t+20*t*t)))*rng.uniform(.6,1,len(t)),200,1100)*np.sin(np.pi*t/d)**1.2
def bub():t=T(.07);return np.sin(2*np.pi*(260*t+2400*t*t))*np.exp(-t*45)*np.minimum(1,t*500)
def cloth(d):t=T(d);n=rng.standard_normal(len(t));return bp(n,900,5200)*(.55+.45*np.sin(2*np.pi*23*t+3*np.sin(2*np.pi*5*t)))*np.sin(np.pi*t/d)**.7
def clunk(t,g=.5):add(t,thud(),g);add(t+.01,snap(),g*.7)
def bed(a,b,l,h,g):n=int((b-a)*sr);z=np.arange(n)/sr;add(a,bp(rng.standard_normal(n),l,h)*np.minimum(1,np.minimum(z*5,(n/sr-z)*5)),g)
def pops(a,b,n,g=.10,f0=500,f1=1500):
    for i in range(n):add(a+(b-a)*i/n+rng.uniform(0,.03),drop(rng.uniform(f0,f1)),g*rng.uniform(.5,1),rng.uniform(-.8,.8))
def pshh(t,g=.8,p=0.):clunk(t-.02,.5);x=T(.42);add(t,bp(rng.standard_normal(len(x)),2200,9000)*np.exp(-x*8)*np.minimum(1,x*200),g,p)
pshh(F.P1,.95,-.3);pshh(F.P2,.85,-.3);pshh(F.P3,.85,.1);add(c['why'],cloth(.3),.2);add(c['helps']+.7,breath(.9),.22,-.3)
# down
add(c['go'],whoosh(2.0,200,2600),.42);add(c['go']+.2,breath(1.1),.25)
# asthma
bed(c['older'],c['sq'],600,1800,.05);pops(c['older']+.2,c['ring'],6,.08)
add(c['sq']-.05,creak(.9),.55);add(c['sq']+.05,creak(.7),.35,.3);add(c['sq']+.7,thud(),.5)
x=c['sq']+.8
while x<c['let']:add(x,thud(),.28);x+=.34
add(c['tells'],whoosh(.5,600,6000,0),.3)
for i in range(18):add(c['tells']+.62+i*.035,bub(),.26,.5*(-1)**i)
add(c['let'],squish(.7,220),.45);add(c['opens'],breath(1.),.42);bed(c['opens'],c['now'],600,2400,.08)
# baby
add(c['now']+.1,cloth(.4),.14);add(c['now']+.6,breath(.4),.14);add(c['now']+1.2,breath(.4,0),.12)
for z in(c['began']+.95,):x=T(.22);add(z,bp(rng.standard_normal(len(x)),900,4200)*np.sin(np.pi*x/.22)**1.5*(1+.5*np.sin(2*np.pi*34*x)),.42)
pops(c['began']+.4,c['crept'],10,.14,300,900)
bed(c['crept'],c['killed'],140,520,.10);add(c['crept'],whoosh(1.3,180,1700,0),.32)
for i in range(16):add(c['crept']+.1+i*.075,bub(),.2,rng.uniform(-.7,.7))
for i in range(18):z=c['killed']+.30+(c['walls']-.25-c['killed']-.30)*i/18;add(z,squish(.14,500),.45,rng.uniform(-.6,.6));add(z+.18,snap(),.30,rng.uniform(-.6,.6))
add(c['walls']+.1,squish(1.0,160),.7);add(c['walls']+.15,creak(.8),.22)
for i in range(22):add(c['dead']+i*.09,squish(rng.uniform(.10,.2),rng.uniform(180,420)),.42,rng.uniform(-.5,.5))
clunk(c['so']-.35,.45)
bed(c['so'],c['same'],1400,4200,.12)
add(c['diff'],thud(),.5);add(c['diff']+.12,snap(),.6,-.5);add(c['diff']+.16,snap(),.6,.5)
for a in(c['relax'],c['relax']+.8):
    add(a,whoosh(.4,700,6000,0),.2)
    for i in range(18):add(a+.55+i*.035,bub(),.17,.5*(-1)**i)
clunk(c['stays']+.12,.85)
for k in('ster','anti'):
    add(c[k]+.02,snap(),.5);add(c[k],thud(),.3)
    for d in(0,.16):add(c[k]+.50+d,whoosh(.16,900,6000),.42);add(c[k]+.58+d,snap(),.75)
for i in range(9):add(c['anti']+.35+i*.13,drop(900+80*(i%3)),.12,rng.uniform(-.6,.6))
# help
add(c['needs']+.05,cloth(.6),.3)
for i in range(3):add(c['needs']+.1+i*.45,breath(.35),.10,.2)
add(c['clear']+.05,squish(1.4,200),.38);pops(c['clear']+.2,c['feeds'],12,.12,500,1300);add(c['clear']+.4,breath(1.2),.32)
for i in range(3):add(c['feeds']+.12+i*.30,squish(.12,260),.45);add(c['feeds']+.20+i*.30,drop(330),.28);add(c['feeds']+.12+i*.30,snap(),.4)
add(c['oxy']+.12,cloth(.3),.3);clunk(c['oxy']+.45,.3);add(c['oxy']+.5,hiss(c['pause']-c['oxy']-.5),.07)
for x in(c['under']+.0,c['under']+.38):add(x,beep(520,.07),.15)
for i in range(3):add(c['under']+.85+i*.24,beep(960,.06),.13)
# danger : breathing, then nothing, then a gasp
add(c['pause']-.02,breath(.28),.3);add(c['tired']-.22,breath(.34),.42);add(c['tired']+.12,cloth(.35),.2);add(c['tired']+.55,breath(.5,0),.18)
for i in range(4):add(c['pause']+.45+i*.24,thud(),.22)
x=T(.75);add(c['hosp']+.1,bp(rng.standard_normal(len(x)),300,1500)*np.sin(np.pi*x/.75)**.6,.30);clunk(c['hosp']+.80,.40)
for i in range(4):add(c['hosp']+.12+i*.22,thud(),.30,.2*(-1)**i)
bed(c['this'],c['put'],250,1100,.07)
for i in range(6):add(c['this']+.12+i*.18,squish(.14,300),.28,rng.uniform(-.7,.7))
add(c['put']+.05,whoosh(.35,400,3000),.2);add(c['bag']-.35,whoosh(.35,300,2600,0),.32);clunk(c['bag']+.02,.95);add(c['bag']+.03,cloth(.3),.5);add(c['bag']+.17,snap(),.3)
add(c['baby']+.05,cloth(.4),.2)
for k in('milk','airc','time'):add(c[k],snap(),.55);add(c[k]+.01,thud(),.3)
add(c['airc'],breath(.6),.2)
for i in range(3):add(c['time']+.12+i*.2,key(),.35)
done('/home/claude/px/vid/pluggedpipes/mix.wav',[(c['killed'],c['so'])])
