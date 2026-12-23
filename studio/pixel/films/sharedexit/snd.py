import os;os.chdir('/home/claude/px')
import sndlib as L;L.load('sharedexit','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;J=F.JAM;U=rng.uniform
for k in('began','pea','how','two','bile','juice','share','strong','ship','wake','then','early','inside','know','pain','some','but','every','even','give','relief','passs','mild','take','home','nxt'):cut(c[k])
cut(c['us']+.12);cut(F.LOOP)
nz=lambda d,l,h,a=30:bp(rng.standard_normal(int(d*sr)),l,h)*np.exp(-T(d)*a)[:int(d*sr)]
def swish(d=.3,l=300,h=1500):return bp(rng.standard_normal(int(d*sr)),l,h)*np.sin(np.pi*np.arange(int(d*sr))/int(d*sr))**2
def clack(f,d=.07):t=T(d);return (np.sin(2*np.pi*f*t)*np.exp(-t*110)+.6*np.sin(2*np.pi*f*1.63*t)*np.exp(-t*160)+.6*bp(rng.standard_normal(len(t)),900,5000)*np.exp(-t*180))*np.minimum(1,t*3000)
def snip(g=1.):   # two blades meeting: a rising scrape, then a click
    d=.075;t=T(d);a=bp(rng.standard_normal(len(t)),3200,9500)*(t/d)**1.5*.55;k=T(.05);b=bp(rng.standard_normal(len(k)),2200,8000)*np.exp(-k*150)+.35*np.sin(2*np.pi*3350*k)*np.exp(-k*110);return np.r_[a,b]*g
def bub(t,g=.12,p=0.):q=T(.06);f=U(190,430);add(t,np.sin(2*np.pi*(f*q+2600*q*q))*np.exp(-q*55)*np.minimum(1,q*500),g,p)
def bubs(a,b,g,n=12):[bub(t,g*U(.5,1),U(-.6,.6)) for t in np.sort(U(a,b,max(1,int((b-a)*n))))]
def creak(d,f0=36):k=T(d);ph=np.cumsum(f0*(1+.9*k/d))/sr;return bp(((ph%1)<.10)*1.,300,1900)*np.sin(np.pi*k/d)
def pop():t=T(.10);return np.sin(2*np.pi*(260*t+2400*t*t))*np.exp(-t*34)+bp(rng.standard_normal(len(t)),1500,6000)*np.exp(-t*90)*.7
def plug(t,g=1.):add(t,thud(),g);add(t,clack(640),g*.95);add(t+.01,rev(nz(.12,120,600,18),.5,.5),g*.6);add(t+.05,creak(.5),g*.8)
def snips(a,b,n,g,sp=.6):[add(t,snip(U(.7,1)),g,U(-sp,sp)) for t in np.sort(U(a,b,n))]
# hook: down the pipe, two knocks, shut
add(.0,swish(.5,250,1600),.45);add(.10,clack(1250),.7,.2);add(.29,clack(1050),.75,-.2);plug(.49,1.0)
snips(.80,c['began']-.05,13,.42);add(.9,bp(rng.standard_normal(int(1.3*sr)),120,500)*np.minimum(1,T(1.3)*1.5),.22)
# table
add(c['began']+.1,breath(.7,0),.16);add(c['began']+.25,creak(.35,28),.16)
for q,g in((.207,.9),(.413,.55),(.62,.35)):add(c['pea']+q,clack(900),g,-.2);add(c['pea']+q,thud(),g*.6,-.2)
add(c['pea']+.45,bp(rng.standard_normal(int(.5*sr)),200,900)*np.linspace(1,0,int(.5*sr)),.25,.3);add(c['pea']+1.0,snap(),.35);add(c['how']+.05,breath(.45),.16)
# the two pipes
bubs(c['two']+.2,c['share'],.20,9);add(c['two']+.45,shimmer(.5),.05);add(c['bile'],swish(.9,200,1200),.25);add(c['juice'],swish(1.1,300,1800),.25,.3)
add(c['share'],whoosh(1.0,160,1500),.25);bubs(c['share'],c['strong'],.24,16);add(c['door'],snap(),.5)
# dinner taken apart
a=c['strong']
for i in range(8):add(a+.12+i*.393/2,snip(.8),.34,(-.2,.2)[i%2])
b=c['apart']
for i in range(4):add(b+.05+i*.393,snip(),.62,-.3 if i<2 else .3)
add(b+.45,nz(.25,180,900,14),.6,-.3);add(b+.98,nz(.25,180,900,14),.6,.3)
# asleep
[add(c['ship']+.15+i*.78,breath(.7,1-i%2),.13) for i in range(2)];bubs(c['ship'],c['wake'],.10,6)
bubs(c['wake'],c['then'],.18,8)
for i in range(4):add(c['wake']+.20+i*.42,pop(),.42,-.4);add(c['wake']+.34+i*.42,snip(),.36,-.5)
# the stone comes
a=c['then'];add(a,swish(J-a,140,900),.40)
for i in range(9):add(a+.12+i*.18,clack(1250-50*i),.30+.035*i,(-.2,.2)[i%2])
plug(J,1.05)
for i in range(5):add(c['press']+.05+i*.38,creak(.42,24+9*i),.42+.10*i,U(-.3,.3));add(c['press']+.1+i*.38,thud(),.30+.07*i)
add(c['press'],bp(rng.standard_normal(int(1.95*sr)),90,420)*(T(1.95)/1.95)[:int(1.95*sr)]**1.5,.5)
# waking early
a=c['early']
for q0,p in((.42,-.5),(.62,.2),(.82,-.4),(.9,.6),(1.0,.4)):add(a+q0-.10,creak(.12,60),.3,p);add(a+q0,pop(),.75,p);add(a+q0+.01,nz(.16,3000,9500,26),.45,p);add(a+q0+.12,snip(),.5,p)
snips(c['inside']+.05,c['know']-.05,12,.50)
for i in range(5):add(c['know']+.12+i*.6,key(),.45,(-.4,.4)[i%2])
for i in range(4):add(c['him']-.04+i*.13,snip(),.8,.35)
# pain
a=c['pain'];k=T(1.6);add(a+.2,bp(np.sign(np.sin(2*np.pi*(46*k+9*k*k)))*(.6+.4*rng.random(len(k))),160,1300)*np.minimum(1,k*5)*np.minimum(1,(1.6-k)*5),.50);add(a+1.05,thud(),.8);[add(a+1.05+i*.4,thud(),.45) for i in(1,2)];add(a+.35,breath(.55),.22)
# the glass
a=c['some'];add(a+.28,thud(),.7);[add(a+.30+d,ting((2100,3260))[:int(.35*sr)]*np.exp(-T(.35)*14),g) for d,g in((0,.35),(.09,.22),(.2,.12))];add(c['stops']-.23,swish(.2,400,2500),.3);add(c['stops']-.12,snap(),.5)
for d in(0,.16):add(c['but']+.02+d,whoosh(.16,900,6000),.42);add(c['but']+.08+d,snap(),.8)
add(c['but']+.35,creak(.6,30),.35);add(c['but']+.92,thud(),.9,-.4);[add(c['but']+.92+.05*i,clack(800+90*i),.5-.08*i,-.4) for i in range(5)]
# scans
a=c['every'];[add(a+.07*i+.02,swish(.22,500,2600),.35,-.5+.5*i) for i in range(3)];[add(a+.30+.12*i,snap(),.45,-.5+.5*i) for i in range(3)];add(a,hiss(.6),.03);add(c['us']+.12,servo(.35),.08);add(c['us']+.15,hiss(.65),.05);add(c['us']+.4,snap(),.45)
add(c['even'],swish(.7,600,3000),.18);add(c['even']+.45,snap(),.5)
# treatment
a=c['give'];add(a+.1,swish(.3,200,1200),.35);[add(a+.25+i*.175,drop(520),.42,.3) for i in range(4)];a=c['relief'];add(a+.05,swish(.25,500,2800),.3);add(a+.28,bp(rng.standard_normal(int(.45*sr)),700,2600)*np.sin(np.pi*np.arange(int(.45*sr))/int(.45*sr)),.22);add(a+.62,breath(.45,0),.20)
a=c['passs'];add(a+.05,creak(.6,40),.45);o=c['own'];add(o+.05,swish(.4,200,1600),.5);add(o+.30,pop(),1.0);add(o+.30,thud(),.8);add(o+.32,bp(rng.standard_normal(int(.7*sr)),250,2600)*np.exp(-T(.7)*4.5)[:int(.7*sr)],.55);bubs(o+.3,c['mild'],.30,22)
add(c['mild']+.1,breath(.8,0),.18);add(c['mild']+.55,snap(),.55)
a=c['take'];add(a+.05,swish(.18,500,2600),.3);add(a+.2,snap(),.6);add(a+.26,snip(),.4);add(a+.34,snip(),.6);add(a+.42,whoosh(.55,200,1800),.4);[add(a+.5+i*.09,clack(1300+60*i),.25) for i in range(4)]
[add(c['home']+.08+i*.26,thud(),.42,-.2+.1*i) for i in range(4)];add(c['home']+.5,hiss(.5),.03)
a=c['nxt'];d=(F.LOOP-a)/12;[add(a+.10+i*d,clack(950+40*i),.28+.02*i,-.3+.04*i) for i in range(11)];add(a,swish(1.6,150,800),.25)
add(F.LOOP+.1,swish(.36,250,1400),.4);add(D-.10,clack(1300),.35)
done('/home/claude/px/vid/sharedexit/mix.wav',((c['two'],c['strong']),(c['ship'],c['know']),(c['passs'],c['mild']),(c['nxt'],D)))
