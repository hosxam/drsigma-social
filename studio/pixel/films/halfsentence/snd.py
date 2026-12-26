import math,sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/halfsentence']
import sndlib as L;L.load('halfsentence','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F;c=F.c;E_=F.DUR
for k in F.CUT:cut(c[k])
def bed(a,b,l,h,g,p=0.):n=max(10,int((b-a)*sr));z=np.arange(n)/sr;add(a,bp(rng.standard_normal(n),l,h)*np.clip(np.minimum(z*9,(n/sr-z)*9),0,1),g,p)
def squish(d=.3,f=300):t=T(d);return bp(rng.standard_normal(len(t)),f,f*4)*np.sin(np.pi*t/d)**2*(1+.6*np.sin(2*np.pi*31*t))
def creak(d=.6,f=90):t=T(d);return bp(np.sign(np.sin(2*np.pi*np.cumsum(f*(1+.5*np.sin(np.pi*t/d)))/sr))*rng.uniform(.5,1,len(t)),250,1800)*np.sin(np.pi*t/d)**1.5
def murmur(d,g=1.):t=T(d);return bp(np.sign(np.sin(2*np.pi*118*t+2*np.sin(2*np.pi*4*t))),220,900)*(np.maximum(0,np.sin(2*np.pi*4.8*t))**.6)*np.minimum(1,np.minimum(t*20,(d-t)*60))*g
def rip(d=.22):t=T(d);return bp(rng.standard_normal(len(t)),1400,8000)*(rng.random(len(t))>.45)*np.sin(np.pi*t/d)**.6
def cough():t=T(.28);return bp(rng.standard_normal(len(t)),350,2400)*np.minimum(1,t*200)*np.exp(-t*13)+.5*thud()[:1]*0
def pip(t,g=.10):add(t,beep(880,.07),g,.1)
# steady little pulse of the clip while it is in the picture
def pips(a,b,g=.07):
    n=math.ceil(a*1.4)
    while n/1.4<b:pip(n/1.4,g);n+=1
# hook
add(0,whoosh(.25,300,3000),.5);add(.16,snap(),.8);add(.18,beep(1180,.12),.16);add(0,murmur(.5),.16,-.2);add(.52,rip(),.7,.2);add(.54,snap(),.9);add(.62,breath(.55),.28);add(1.0,thud(),.35,.4);pips(.8,c['doc'])
for i in range(3):add(c['doc']+.05+i*.38,beep(425,.20),.05,.4)
bed(0,c['nerv'],180,520,.05)
pips(c['what'],c['ask'],.05)
q=c['stop'];add(q,murmur(.92),.20);add(q,snap(),.4);add(q+.95,rip(),.7);add(q+.97,snap(),.8);add(q+1.05,breath(.6),.40);add(q+1.75,breath(.55),.30);add(q+1.4,thud(),.35)
add(c['nerv']-.55,whoosh(.6,150,2500),.5)
# the gap
for s in(c['nerv']+.45,c['musc']+.12):
    add(s-.35,zap(),.22);
    for i in range(12):add(s+.02*i,drop(520+40*(i%6)),.10,rng.uniform(-.6,.6));add(s+.40+.02*i,key(),.14,rng.uniform(-.6,.6))
add(c['nerv']+.95,squish(.5,140),.45)
for i in range(17):add(c['anti']+.30+i*.045,snap(),.24,rng.uniform(-.7,.7))
for i in range(20):add(c['wreck']+i*.036,bp(rng.standard_normal(int(.07*sr)),900,5000)*np.exp(-T(.07)*60),.42,rng.uniform(-.6,.6))
bed(c['nerv'],c['first'],120,480,.12)
# pulls
T0=[c['first']+.18]+list(np.linspace(c['pull1']+.62,c['weak']-.42,8))+[c['weak']-.12];am=[1,.88,.77,.66,.56,.46,.37,.29,.21,.13]
for s,a in zip(T0,am):add(s,creak(.32,70+40*a),.55*a+.08);add(s+.02,squish(.2,160),.5*a+.05);add(s+.30 if s>T0[0] else s+.75,thud(),.7*a+.1)
bed(c['first'],c['lids'],90,300,.08)
add(c['lids']+.15,whoosh(.9,120,1500,0),.35);add(c['lids']+1.0,snap(),.3)
# breathing: each stroke of the bellows
def strokes(a,b,rate,t0,g):
    n=math.floor((a-t0)*rate)-1
    while t0+n/rate<b:
        s=t0+n/rate
        for d,f,z in((0,1,1),(.5,0,.8)):
            u=s+d/rate
            if a-.05<=u<b-.15:m=F.amp(u);add(u,breath(.46/rate,f),g*z*(.25+.75*m));add(u,creak(.42/rate,60+20*f),.20*g*3*(.3+.7*m))
        n+=1
strokes(c['now'],c['clip'],F.RATE,c['now'],.42);add(c['inf']-.2,squish(.5,180),.35,-.4);strokes(c['bel'],c['meas'],F.RATE*1.25,c['now']/1.25,.34)
add(c['each'],creak(.4,60),.35);pips(c['brm'],c['meas'],.06)
add(c['clip']+.02,snap(),.5);bed(c['only'],c['late'],150,560,.14)
for i in range(5):add(c['only']+.1+i*.1,drop(640+30*i),.10,rng.uniform(-.6,.6))
add(c['late']+.02,servo(1.2),.05);add(c['light']+.02,whoosh(.3),.4);add(c['light']+.08,thud(),.5)
for d in(.10,.26):add(c['green']+d,whoosh(.16,900,6000),.5);add(c['green']+d+.06,snap(),.8)
# blowing
add(c['deep'],breath(1.0,1),.55)
for i,s in enumerate((c['blow']+.05,c['rep']+.12,c['fall']+.25)):add(s,hiss(.5)*np.linspace(1,.3,int(.5*sr)),.42*(1,.8,.6)[i],-.3);add(s,servo(.34),.07,-.4);add(s+.34,thud(),.45,-.4)
add(c['u20']+.1,whoosh(1.,150,1500,0),.35);add(c['u20']+.1,squish(.95,220),.35);add(c['kilo']-.1,thud(),.5)
add(c['down']+.45,whoosh(.6,200,1800,0),.5);add(c['down']+1.05,thud(),.8)
for a,b in((c['ic2'],c['chok']),(c['dont'],c['fin'])):bed(a,b,140,620,.22);[add(s,key(),.3,rng.uniform(-.4,.4)) for s in np.arange(a,b,.11)];[add(s,thud(),.22) for s in np.arange(a+.1,b,.36)]
add(c['ic2']+.1,whoosh(.5,150,1500),.5);add(c['ic2']+.12,thud(),.7)
for d in(.12,.62):add(c['chok']+d,cough(),.95);add(c['chok']+d+.05,squish(.16,500),.35)
a=c['run'];add(a,murmur(max(.2,c['mid']-a)),.20,.1);add(c['mid'],rip(),.75);add(c['mid']+.02,snap(),.9);add(c['mid']+.12,breath(.6),.4)
pips(c['dont'],E_-.3,.08)
s=c['adr2']+.18;add(c['adr2']-.6,murmur(.76),.18,.1);add(s,rip(),.75,.2);add(s+.02,snap(),.9);add(s+.12,breath(.6),.34);add(E_-.3,whoosh(.3,300,3000),.45)
done('/home/claude/px/vid/halfsentence/mix.wav',[(c['nerv'],c['first'])])
