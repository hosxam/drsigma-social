import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('loudfilm','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;U=rng.uniform
for k in('sev','bus','go','hair','one','irr','coughs','noth','pneu','loud','so','now','needs','stops','mac','butc','iff','dont'):cut(c[k])
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def rm(d,l=100,h=650):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t,d-t)*5)*(.8+.2*np.sin(2*np.pi*.4*t))
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def tock():return rev(nz(.08,500,2600,70)+.6*nz(.08,140,500,45),.25,.2)
def clink():return nz(.18,3200,7800,46)+.35*nz(.18,1500,2600,60)
def pat():return rev(nz(.12,120,900,38)+.5*nz(.12,1200,4200,90),.3,.25)
def sheetw(d=.45):t=T(d);return bp(rng.standard_normal(len(t)),900,5200)*np.exp(-t*9)*(.55+.45*np.sin(2*np.pi*(26-18*t)*t))
def cough():t=T(.24);n=rng.standard_normal(len(t));return rev((bp(n,300,1500)*1.0+bp(n,1500,5200)*.55)*np.minimum(1,t*300)*np.exp(-t*17)+.5*bp(n,120,420)*np.exp(-t*24),.25,.18)
def brick():return rev(nz(.20,300,2600,26)+.9*nz(.20,90,380,24)+.5*nz(.20,2600,7000,40),.4,.3)
def step():return nz(.09,120,700,48)+.35*nz(.09,1600,4800,90)
def bub():t=T(.09);f0=U(260,520);return np.sin(2*np.pi*(f0*t+2600*t*t))*np.exp(-t*42)*np.minimum(1,t*500)
def chatter(d):t=T(d);return bp(rng.standard_normal(len(t)),320,1500)*(.45+.55*np.abs(np.sin(2*np.pi*2.3*t)*np.sin(2*np.pi*3.7*t+1)))*np.minimum(1,np.minimum(t*4,(d-t)*4))
def steps(a,b,r=8./4,g=.5):
    t=a+.1;i=0
    while t<b-.05:add(t,step(),g,(-.15,.15)[i%2]);t+=1/r;i+=1
def cloth(t,d=.3,g=.3,p=0.):add(t,swish(d,300,2200),g,p)
# film on the box
add(0,rm(c['bus'],120,700),.09);add(0,chatter(c['bus']),.035);add(0,swish(.27,700,4200),.5);add(.27,pat(),1.2);add(.28,clink(),.8);add(.29,sheetw(),.7);add(.40,tock(),.4)
add(c['why'],whoosh(.55,150,2200,0),.38);cloth(c['cls'],.3,.25)
for q in(.05,.52):add(c['cough']+q,cough(),1.2);cloth(c['cough']+q-.1,.15,.3)
cloth(c['head'],.35,.4);cloth(c['sore'],.3,.38);cloth(c['tired'],.4,.36);add(c['tired']+.15,breath(.55,0),.3)
add(c['bus'],rm(c['go']-c['bus'],50,260),.5);steps(c['bus'],c['go'],2.4,.6);add(c['bus']+.55,hiss(.35),.10,.3)
# down the airway
add(c['go'],whoosh(1.35,120,3000),.55);add(c['go']+.1,breath(1.1),.25)
add(c['hair'],rm(c['one']-c['hair'],200,1200),.12)
t=c['hair']+.1
while t<c['irr']:add(t,swish(.34,500,2600),.20 if t<c['one'] else .26,U(-.4,.4));t+=.571
for i in range(8):add(c['sweep']+i*.12,bub(),.14,U(-.5,.5))
add(c['one']+.05,whoosh(.8,200,1800,0),.32);add(c['hold']+.22,rev(thud(),.35,.35),.9);add(c['hold']+.24,nz(.16,700,3200,28),.5)
for q in(0,.10,.22):add(c['tip']+q,nz(.07,900,3800,60),.4)
for i in range(3):add(c['broom']+.1+i*.42,swish(.30,500,3200),.5,-.4+.3*i);add(c['broom']+.30+i*.42,nz(.10,250,1300,40),.5)
add(c['called']+.1,bub(),.2)
add(c['irr'],swish(1.0,900,4200),.22)
for i in range(9):add(c['irr']+.15+i*.085,nz(.07,500,2600,60),.35,U(-.6,.6))
for q in(.22,.62):add(c['coughs']+q,cough(),1.2);cloth(c['coughs']+q-.1,.15,.3)
add(c['noth']+.05,whoosh(.8,250,4200),.6);add(c['noth']+.18,bub(),.3,.3);add(c['noth']+.9,rm(.5,200,1000),.1)
# corridor, loud and quiet
add(c['pneu'],chatter(c['so']-c['pneu']),.07);steps(c['pneu'],c['so'],2.,.6)
add(c['loud'],whoosh(.22,200,2600),.5);add(c['loud']+.22,rev(thud(),.4,.4),1.);add(c['loud']+.23,sheetw(),.5)
for i in range(12):add(c['loud']+.12+i*.038,key(),.5,-.3+.05*i)
add(c['quiet']+.05,key(),.4);add(c['quiet']+.15,key(),.4)
# hammer and wall
H3=(c['wreck']+.03,c['that']-.02,c['around']-.02);add(c['so'],rm(c['needs']-c['so'],60,300),.16);add(c['so']+.05,whoosh(.35,150,1500),.35);add(c['so']+.36,clink(),.35)
for h in H3:
    add(h-.20,whoosh(.2,200,3200),.6);add(h,brick(),1.35);add(h,rev(thud(),.4,.4),1.)
    for i in range(6):add(h+.10+i*.07+U(0,.04),nz(.06,500,3200,60),.32*(1-i*.1),U(-.6,.6))
add(c['around']+.20,nz(.25,200,1600,18),.7);[add(c['around']+.24+i*.06,bub(),.25,U(-.6,.6)) for i in range(7)]
add(c['now']+.05,swish(.4,200,1200),.25);add(c['nowall'],nz(.3,300,1600,12),.2)
for h in(c['miss1']+.12,c['miss2']+.10):add(h-.22,whoosh(.42,160,3600),1.0,.2)
add(c['nohit']+.02,tock(),.6)
for d in(0,.16):add(c['miss2']-.02+d,whoosh(.14,900,6000),.42);add(c['miss2']+.05+d,snap(),.8)
# macrolide
add(c['needs'],rm(c['mac']-c['needs'],80,420),.18);[add(c['needs']+.35+i*.13,bub(),.35,.5-.15*i) for i in range(6)];add(c['inside']+.1,nz(.18,300,1500,22),.35)
i=0;J=c['stops']+.62;t=c['stops']
while t<J:add(t,tock(),.42,(-.2,.2)[i%2]);t+=.133;i+=1
add(J,rev(thud(),.4,.35),1.1);add(J,clink(),.5);add(J+.04,nz(.3,120,500,12),.5)
add(c['mac'],rm(c['butc']-c['mac'],200,1200),.12);cloth(c['mac']+.2,.7,.25);add(c['azi']+.10,nz(.14,700,3200,30),.7);add(c['azi']+.14,whoosh(.9,200,3000,0),.5,.3)
add(c['butc'],swish(.7,500,2600),.25);add(c['proof'],tock(),.6)
# not walking any more
add(c['iff'],rm(c['dont']-c['iff'],60,300),.22)
t=c['iff']+.02
while t<c['dont']-.3:add(t,breath(.30),.5);add(t+.32,breath(.26,0),.35);t+=.62
for i in range(10):add(c['iff']+.1+i*.15,key(),.4,-.3+.05*i)
add(c['nota']+.45,whoosh(.18,300,2400),.4);add(c['nota']+.61,rev(thud(),.35,.35),1.1)
# look up
add(c['dont'],sheetw(),.4);add(c['dont'],rm(D-c['dont'],120,700),.09);add(c['dont'],chatter(D-c['dont']),.05)
for d in(-.05,.11):add(c['read']+d+.12,whoosh(.14,900,6000),.42);add(c['read']+.19+d,snap(),.8)
add(c['look'],whoosh(.4,300,4200,0),.6);add(c['look']+.02,sheetw(),.5)
add(c['pack']+.1,swish(.3,400,2600),.4);add(c['bagc'],pat(),.7);add(c['bagc']+.12,nz(.25,1800,6500,12),.35)
# school bell: a mechanical rattle, no note
t_=T(.75);r_=bp(rng.standard_normal(len(t_)),2600,6800)*(.5+.5*np.sign(np.sin(2*np.pi*19*t_)))*np.minimum(1,np.minimum(t_*30,(.75-t_)*5));add(c['pack']-.05,rev(r_,.4,.3),.16,.4)
add(F.UP,whoosh(.6,150,2400),.42);add(DUR_-.16 if 'DUR_' in globals() else D-.18,swish(.17,700,4200),.4)
done('/home/claude/px/vid/loudfilm/mix.wav',((c['go'],c['coughs']),(c['noth'],c['pneu']),(c['so'],c['butc'])))
