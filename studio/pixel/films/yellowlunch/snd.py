import os;os.chdir('/home/claude/px')
import sndlib as L;L.load('yellowlunch','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;U=rng.uniform
for k in('today','why','back','drank','slip','hepa','copied','immune','week','fever','ache','but','backs','first','then','so','smoke','virus','andso','scare','bleed','fail','hosp','other','protect','test','his','believe'):cut(c[k])
cut(F.LOOP)
nz=lambda d,l,h,a=30:bp(rng.standard_normal(int(d*sr)),l,h)*np.exp(-T(d)*a)[:int(d*sr)]
def swish(d=.3,l=300,h=1500):return bp(rng.standard_normal(int(d*sr)),l,h)*np.sin(np.pi*np.arange(int(d*sr))/int(d*sr))**2
def clack(f,d=.07):t=T(d);return (np.sin(2*np.pi*f*t)*np.exp(-t*110)+.6*np.sin(2*np.pi*f*1.63*t)*np.exp(-t*160)+.6*bp(rng.standard_normal(len(t)),900,5000)*np.exp(-t*180))*np.minimum(1,t*3000)
def bub(t,g=.12,p=0.):q=T(.06);f=U(190,430);add(t,np.sin(2*np.pi*(f*q+2600*q*q))*np.exp(-q*55)*np.minimum(1,q*500),g,p)
def bubs(a,b,g,n=12):[bub(t,g*U(.5,1),U(-.6,.6)) for t in np.sort(U(a,b,max(1,int((b-a)*n))))]
def pop():t=T(.10);return np.sin(2*np.pi*(260*t+2400*t*t))*np.exp(-t*34)+bp(rng.standard_normal(len(t)),1500,6000)*np.exp(-t*90)*.7
def glass(t,g=.35,p=0.):[add(t+d,ting((2300,3420))[:int(.3*sr)]*np.exp(-T(.3)*16),k*g,p) for d,k in((0,1),(.05,.4))]
def paper(d=.12):return bp(rng.standard_normal(int(d*sr)),1400,8500)*np.exp(-T(d)*26)[:int(d*sr)]
def creak(d,f0=36):k=T(d);ph=np.cumsum(f0*(1+.9*k/d))/sr;return bp(((ph%1)<.10)*1.,300,1900)*np.sin(np.pi*k/d)
def pour(d):k=T(d);return bp(rng.standard_normal(len(k)),500,3600)*(.6+.4*np.sin(2*np.pi*13*k))*np.minimum(1,np.minimum(k*12,(d-k)*8))
# hook : the head drops into the pillow, colour snaps away
add(.02,whoosh(.35,200,2600),.5);add(.12,snap(),.8);add(.26,thud(),.95);add(.27,nz(.25,200,1400,16),.5);add(.45,swish(.2,900,4000),.25,.3);add(.55,clack(2100),.25,.3);add(.7,breath(.6,0),.22);add(c['looked'],swish(.4,300,1800),.3);add(c['looked']+.15,breath(.5),.14)
a=c['today'];add(a+.04,snap(),.6);add(a+.30,swish(.7,250,3200),.55);add(a+.92,shimmer(.35),.07)
a=c['why'];add(a+.10,swish(.28,400,2400),.3,-.3);add(a+.55,clack(1500),.4,-.3);glass(a+.62,.16,-.2);add(a+.8,creak(.3,30),.12)
a=c['back'];[(add(a+.06+i*.105,paper(),.5,U(-.5,.5)),add(a+.10+i*.105,snap(),.3)) for i in range(8)];add(a,rev(whoosh(.8,200,3000,0),.4,.3),.3)
a=c['drank'];glass(a+.05,.30);[add(a+.35+i*.27,drop(300+30*i),.45) for i in range(4)];add(a+.1,pour(.9),.10);bubs(a,c['slip'],.16,12)
a=c['slip'];bubs(a,c['hepa'],.24,16);add(a,swish(1.3,90,600),.45);add(c['moved'],whoosh(1.2,140,1500),.38);add(c['moved']+.75,thud(),.45)
a=c['hepa'];add(a+.12,thud(),.85);add(a+.1,whoosh(.5,120,1800),.4);add(a+.15,rev(nz(.2,300,2400,14),.5,.4),.35)
a=c['copied'];n=0
for k in(.05,.25,.42,.57,.70,.80,.88,.95):add(a+k,pop(),.34+.03*n,U(-.5,.5));n+=1
bubs(c['felt'],c['immune'],.22,20);add(c['felt']+.03,snap(),.35);add(c['felt']+.2,breath(.6,0),.12)
a=c['immune'];add(a+.05,swish(1.1,160,1300),.55);[add(a+.15+i*.1,thud(),.16+.02*i,U(-.6,.6)) for i in range(9)]
a=c['attack'];[(add(a+.24+j*.05,pop(),.55,U(-.6,.6)),add(a+.25+j*.05,nz(.16,1500,8000,24),.42,U(-.6,.6))) for j in range(10)];add(a+.24,thud(),1.);add(a+.7,rev(nz(.5,100,700,6),.5,.4),.5)
a=c['week'];add(a+.1,bp(rng.standard_normal(int(1.2*sr)),90,420),.18);[add(a+.1+i*.075,clack(1900+60*(i%3),.03),.10) for i in range(14)];add(a+.35,breath(.8,0),.24)
add(c['fever']+.02,swish(.5,500,5000),.25);add(c['fever']+.1,creak(.4,60),.2);add(c['nausea'],swish(.45,120,700),.6);bubs(c['nausea'],c['ache'],.4,14);a=c['ache'];add(a,servo(.36),.08);add(a+.42,thud(),.9);add(a+.86,thud(),.7);add(a+.2,breath(.6),.2)
# the working liver
a=c['but'];add(a,bp(rng.standard_normal(int((c['many']-a)*sr)),300,1300),.09);[add(t,drop(620),.16,U(-.4,.4)) for t in np.arange(a+.2,c['many'],.31)];add(c['yellow'],pop(),.45,.3);add(c['bili']+.1,drop(480),.4)
a=c['many'];[add(a+.08+i*.11,creak(.2,70-6*i),.38,U(-.5,.5)) for i in range(7)];add(a+.2,rev(nz(.6,80,500,5),.5,.4),.5)
a=c['backs'];add(a,swish(1.5,120,1500),.6);bubs(a,c['first'],.32,24);add(a+1.0,thud(),.5)
a=c['first'];glass(a+.05,.22);add(c['dark']-.2,pour(.7),.22);add(c['dark']-.2,swish(.7,150,900),.4)
a=c['then'];add(a+.14,swish(.6,250,3400),.55);add(a+.6,shimmer(.3),.06)
a=c['so'];k=T(1.0);add(a+.05,bp(rng.standard_normal(len(k)),1800,5200)*(.5+.5*np.sign(np.sin(2*np.pi*17*k))),.10);add(a+.55,snap(),.3);add(a+1.1,pop(),.5,.4)
# fire
a,b=c['smoke'],c['virus'];k=T(b-a);add(a,bp(rng.standard_normal(len(k)),90,620)*np.linspace(1,.25,len(k)),.42);[add(t,clack(U(700,2400),.05),U(.15,.5)*(1-.6*(t-a)/(b-a)),U(-.5,.5)) for t in np.sort(U(a,b,32))];add(a+.9,hiss(1.4),.06)
a=c['virus'];[add(a+.15+i*.2,pop(),.38-.04*i,U(-.5,.5)) for i in range(6)];bubs(a,c['andso'],.18,12);add(a+.1,swish(1.,300,1800),.22)
a=c['andso'];add(a+.05,thud(),.4);[(add(a+.62+d,whoosh(.16,900,6000),.42),add(a+.68+d,snap(),.8)) for d in(0,.16)];add(a+.45,clack(1500),.25,-.2);add(a+1.1,breath(.5,0),.14)
# warning
a=c['scare'];add(a+.02,thud(),1.);add(a+.05,rev(nz(.5,60,400,6),.6,.5),.7);[add(c['scare']+.25+i*.55,thud(),.55) for i in range(8)]
a=c['conf'];add(a,swish(.45,200,1200),.4,-.5);add(a+.15,rev(breath(.35),.6,.6),.25,.5);a=c['bleed'];[add(a+.08+i*.14,drop(240-20*i),.6) for i in range(4)]
a=c['fail'];add(a+.1,creak(.9,30),.55);add(a+.4,rev(nz(.7,70,460,4),.6,.5),.6);add(c['rare']+.05,pop(),.5,.4)
a=c['hosp'];add(a+.10,servo(.55),.14);add(a+.10,swish(.6,500,3800),.45);add(a+.66,thud(),.45);[add(c['now']+.2+i*.24,clack(700),.25) for i in range(4)]
a=c['alc']-.12;add(a-.05,snap(),.35);add(a,bp(rng.standard_normal(int(.5*sr)),260,1500)*np.sin(np.pi*T(.5)/.5)[:int(.5*sr)],.6,.2);glass(a+.03,.4,.1);[glass(a+.12+i*.11,.14,.4) for i in range(3)]
a=c['protect'];[(add(a+.08+i*.13,thud(),.7,-.4+.8*i),add(a+.09+i*.13,ting((900,1510))[:int(.3*sr)]*np.exp(-T(.3)*12),.22,-.4+.8*i)) for i in(0,1)];[add(a+.45+i*.12,clack(1700,.04),.25,U(-.6,.6)) for i in range(6)]
a=c['test'];add(a+.08,pop(),.45);add(a+.12,pour(.85),.20);bubs(a+.1,a+1.,.22,14)
a=c['his'];add(a,swish(.25,900,6000),.45);add(a+.22,thud(),.4);add(a+.70,swish(.16,1500,6000),.4,.3);add(a+.86,snap(),.5,.3)
a=c['believe'];add(a+.15,swish(.25,400,2200),.3,-.3);add(a+.4,clack(1500),.4,-.3);[add(a+.62+i*.2,nz(.09,700,4200,40),.35,-.1) for i in range(3)];add(F.LOOP+.05,swish(.35,250,1500),.3)
done('/home/claude/px/vid/yellowlunch/mix.wav',((c['slip'],c['felt']),(c['immune'],c['week']),(c['but'],c['first']),(c['virus'],c['andso'])))
