import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('secondtumour','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;U=rng.uniform
for k in('why','cancer','med','four','now','notn','sits','makes','pic','nob','emp','blood','clamp','pres','over','test','left','clear','treat','neck','gene','fam','two','check'):cut(c[k])
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def room(d,l=80,h=420):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t,d-t)*5)*(.8+.2*np.sin(2*np.pi*.4*t))
def swish(d=.2,l=300,h=1300):l,h=sorted((l,h));t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def tock():return rev(nz(.08,500,2600,70)+.6*nz(.08,140,500,45),.25,.2)
def clink():return nz(.18,3200,7800,46)+.35*nz(.18,1500,2600,60)
def bub(f=300):t=T(.09);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*34)*np.minimum(1,t*300)
def under(a,b,g=.16,l=60,h=300):add(a,room(b-a,l,h),g)
def beads(a,b,n,g=.12):
    for i in range(n):add(a+(b-a)*(i+U())/n,nz(.03,1400,5200,120),g*U(.6,1.2),U(-.6,.6))
def heartbeat(a,b,g,s0=.72,s1=None):
    t=a
    while t<b:add(t,swish(.4,60,260),g);add(t+.02,thud(),g*.5);k=(t-a)/(b-a);t+=s0+((s1 or s0)-s0)*k
def switch(t,g=1.):add(t,nz(.05,900,5200,120),g,.0);add(t+.01,rev(nz(.12,160,700,40),.5,.4),g*.8)
def slam(t,g=1.):
    add(t-.20,swish(.24,400,2600),.5*g,.5);add(t,rev(thud(),.35,.3),.95*g);add(t,rev(nz(.10,250,1600,40),.3,.25),.8*g)
    for i in range(9):add(t+.01+i*.028,clink(),.55*g*(1-i/10)*U(.7,1.1),U(-.6,.3))
def squeak(a,d):add(a,bp(rng.standard_normal(len(T(d))),500,1500)*np.abs(np.sin(2*np.pi*13*T(d)))**3*np.sin(np.pi*T(d)/d),.4)
# theatre
under(0,c['why'],.09,120,900);switch(.07);switch(.17,.9);slam(.42)
add(c['why']+.5,swish(.3,900,3400),.12);add(c['kid']-.10,swish(.25,500,2600),.45,.3);add(c['kid']+.08,tock(),.6,.3)
# neck and cells
under(c['cancer'],c['four'],.22);add(c['cancer']+.1,whoosh(.9,120,1500),.36);add(c['common']+.3,rev(thud(),.4,.35),.6)
for i in range(34):q=(i/34)**.7;add(c['med']+.12+q*(c['four']-c['med']-.3),bub(260+10*i),.26*U(.6,1),U(-.4,.4))
for i in range(4):add(c['four']+.18+i*.06,tock(),.5,(-.5,.5)[i%2])
add(c['one4'],rev(thud(),.4,.35),.8,.3);add(c['one4'],swish(.4,1800,7000),.26,.3);add(c['runs'],whoosh(.6,300,3000),.34)
# gene
under(c['now'],c['notn'],.18);
for t in np.arange(c['now'],c['notn'],.15):add(t,nz(.04,600,2400,90),.16,U(-.5,.5))
add(c['now']+.15,swish(.5,1500,7000),.3);add(c['notn']-.45,whoosh(.5,200,3400),.45)
add(c['notn']+.05,tock(),.5);add(c['down']-.1,whoosh(1.0,110,2200),.60);under(c['notn'],c['makes'],.22);add(c['gland']+.05,rev(thud(),.5,.4),.85,.2);add(c['sits']+.1,swish(.4,300,1800),.2)
under(c['makes'],c['pic'],.2);beads(c['makes'],c['pic'],22,.24)
for i in range(7):add(c['makes']+.1+i*.2,bub(420+U(-60,60)),.3,U(-.4,.4))
# what if : cold air, slow ventilator
under(c['pic'],c['emp'],.12,90,500);add(c['pic'],swish(.6,100,900),.45)
for i in range(3):add(c['pic']+.35+i*1.15,breath(.75),.26*(1 if i%2==0 else .8),-.4);add(c['pic']+.32+i*1.15,nz(.04,500,2400,90),.3,-.4)
add(c['nob']+.12,swish(.3,300,1600),.4,.3);heartbeat(c['nob']+.45,c['emp'],.6,.5)
add(c['empt'],rev(nz(.2,120,900,18),.5,.4),1.);add(c['empt'],whoosh(.7,400,4200),.5);beads(c['empt'],c['clamp'],80,.32);under(c['emp'],c['pres'],.3);heartbeat(c['blood'],c['pres'],.6,.42,.3)
for i in range(16):add(c['blood']+i*.055,bub(520-i*14),.26,U(-.6,.6))
squeak(c['cl2']-.02,.42);add(c['cl2'],swish(.35,150,900),.7);add(c['cl2']+.26,rev(thud(),.4,.35),1.);add(c['cl2']+.26,snap(),.6)
# the column
add(c['pres']+.05,whoosh(.92,90,2600),.75);t=T(.9);add(c['pres']+.05,bp(rng.standard_normal(len(t)),180,700)*(t/.9)**2,.8)
for i in range(16):add(c['pres']+.9*(i/16)**.7,nz(.03,900,3200,110),.3)
b=c['roof']+.10;add(b,rev(nz(.5,60,900,8),.7,.5),1.5);add(b,rev(thud(),.6,.5),1.3)
for i in range(30):add(b+.02+.75*(i/30)**1.6,nz(U(.05,.12),U(700,1600),U(3500,8000),U(30,60)),U(.25,.6)*(1-i/40),U(-.8,.8))
for t in np.arange(c['roof'],c['so'],.24):add(t,nz(.09,1500,3200,26),.34,-.5)
heartbeat(c['over'],c['so'],.55,.3);add(c['over']+.12,swish(.3,300,1600),.35,.2)
# rewind, card
q=T(.45);add(c['so'],bp(rng.standard_normal(len(q)),900,6000)*(np.sin(2*np.pi*(14*q+40*q*q))>0)*np.minimum(1,(.45-q)*12),.42);add(c['find']+.04,nz(.06,400,2600,70),.8);add(c['find']+.08,snap(),.7)
for d in(.17,.33):add(c['bef']+d,whoosh(.16,900,6000),.40);add(c['bef']+d+.08,snap(),.8)
slam(c['bef']+.29,.75)
# tests
under(c['test'],c['left'],.07,120,900);add(c['test'],swish(.2,900,300),.35,-.4);add(c['test']+.21,clink(),.85,-.4);add(c['test']+.21,tock(),.5,-.4);add(c['ur'],swish(.2,900,300),.35,.4);add(c['ur']+.21,rev(nz(.12,220,1500,34),.3,.25),1.,.4);add(c['ur']+.42,tock(),.35,.4)
for i in range(10):add(c['call']+.02+i*.035,key(),.6)
under(c['left'],c['clear'],.2);beads(c['left'],c['leaves'],10,.2)
for k in(.12,.22,.36,.42,.5,.62,.74,.86):add(c['left']+(c['leaves']+.42-c['left'])/.86*k,nz(.09,1800,7000,45),.5,U(-.5,.5));add(c['left']+(c['leaves']+.42-c['left'])/.86*k+.03,bub(380),.3)
beads(c['leaves']+.42,c['clear'],14,.3)
# doors
under(c['clear'],c['treat'],.08,120,900);switch(c['clear']+.08,.7);add(c['go'],rev(nz(.07,250,1500,50),.4,.3),.8,-.4);add(c['go']+.02,swish(.4,180,900),.55,-.4);switch(c['notc']+.08,.8);add(c['notc']+.12,rev(thud(),.4,.35),.7,.4);add(c['then']-.05,rev(nz(.07,250,1500,50),.4,.3),.8,.4);add(c['then'],swish(.4,180,900),.55,.4);add(c['treat']-.45,whoosh(.5,150,2400),.42)
under(c['treat'],c['neck'],.2)
for i in range(20):add(c['treat']+.06+i*.036,nz(.03,1600,5200,120),.34,-.5+i*.05)
add(c['comes']-.08,tock(),.7);add(c['comes']+.10,swish(.75,250,1900),.6);add(c['comes']+.12,nz(.08,400,1800,40),.4)
under(c['neck'],c['gene'],.18);heartbeat(c['neck']+.15,c['gene'],.34,.6);add(c['wait'],tock(),.5)
# gene test, family
under(c['gene'],c['fam'],.16);t=T(1.05);add(c['gene']+.1,bp(rng.standard_normal(len(t)),2400,6500)*(.6+.4*np.sin(2*np.pi*19*t))*np.sin(np.pi*t/1.05),.20)
for t in np.arange(c['gene'],c['fam'],.15):add(t,nz(.04,600,2400,90),.15,U(-.5,.5))
add(c['gene']+.55,rev(thud(),.4,.35),.6);add(c['fam']+.08,whoosh(.6,250,2600),.40)
for i in range(4):add(c['may']+.10+.10*i,tock(),.65,(0,-.5,.5,0)[i]);add(c['may']+.10+.10*i,bub(420),.3)
under(c['two'],c['check'],.2)
for i in range(2):add(c['two']+.12+.22*i,rev(thud(),.45,.35),.8,(-.2,.3)[i]);add(c['two']+.12+.22*i,swish(.4,900,3600),.2)
add(c['one'],swish(.6,1200,5200),.25);under(c['check'],D-.02,.09,120,900);add(c['quiet']-.05,swish(.25,400,2000),.4,.3);heartbeat(c['quiet']+.1,D-.7,.4,.45)
add(D-.62,swish(.4,400,2600),.6,.5)
for i in range(3):add(D-.60+i*.05,clink(),.22,-.2)
switch(D-.10,.7)
done('/home/claude/px/vid/secondtumour/mix.wav',((c['cancer'],c['four']),(c['makes'],c['pic']),(c['left'],c['clear'])))
