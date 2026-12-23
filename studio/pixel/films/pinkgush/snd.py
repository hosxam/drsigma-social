import sndlib as L;L.load('pinkgush','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;LOOP=D-.50
import film as F
for k in('soak','five','morn','gush','look','rug','thin','fresh','more','hard','keep','cover','call','deep','back','close','neat','pink','tell'):cut(c[k])
cut(c['side']+.18);cut(c['now']-.35);cut(LOOP)
nzz=lambda d:rng.standard_normal(int(d*sr))
def cloth(t,d=.3,g=.3,p=0.):add(t,bp(nzz(d),600,4200)*np.hanning(int(d*sr)),g,p)
def squish(t,g=.3,p=0.):n=int(.22*sr);add(t,bp(nzz(.22),180,1100)*np.exp(-np.arange(n)/sr*16),g,p);add(t+.02,drop(230),g*.35,p)
def bub(t,g=.05,p=0.):add(t,drop(360+rng.random()*460),g,p)
def rush(a,b,g=.3,l=180,h=1500):
    d=b-a;x=bp(nzz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*5,(d-k)*6))*(.7+.3*np.sin(2*np.pi*1.7*k)),g)
def cough(t,g=.7,p=.1):
    """breath noise only: a sharp burst and a short tail"""
    for dt,a in((0,1.),(.20,.7)):
        d=.17;k=T(d);x=bp(nzz(d),380,2600)*np.minimum(1,k*300)*np.exp(-k*19)+.6*bp(nzz(d),160,520)*np.minimum(1,k*200)*np.exp(-k*24);add(t+dt,x,g*a,p)
def gasp(t,d=.36,g=.24,p=-.1):add(t,breath(d),g,p)
def scrape(t,d=.2,g=.3,p=0.):k=T(d);add(t,bp(nzz(d),1400,5200)*np.sin(np.pi*k/d)*(.6+.4*np.sin(2*np.pi*70*k)),g,p)
def tearr(t,g=.5):
    k=T(.26);add(t,bp(nzz(.26),500,4200)*np.exp(-k*9)*(rng.random(len(k))<.5),g);add(t,snap(),g*1.1);add(t+.02,thud(),g*.8);[add(t+.03+j*.022,key(),g*.6) for j in range(7)]
# hook
cough(.05,.95);cloth(.08,.3,.5);squish(.20,.6);rush(.2,.9,.5,250,2400);[bub(.3+j*.09,.07,rng.uniform(-.4,.4)) for j in range(8)];add(.12,whoosh(.2,400,4000),.3,.4);add(.66,snap(),.6,.4);add(.68,key(),.5,.4);squish(1.05,.3)
gasp(c['soak']+.12,.5,.32);gasp(c['soak']+.68,.35,.22)
for i in range(5):scrape(c['five']+.06+i*.19,.13 if i<4 else .22,.32 if i<4 else .45,-.2)
add(c['belly']+.05,whoosh(.5,200,2200),.28);cloth(c['belly']+.4,.4,.2)
add(c['morn']+.1,bp(nzz(.6),300,1600)*np.hanning(int(.6*sr)),.10);gasp(c['cough']-.28,.24,.32,.2);cough(c['cough']+.0,1.,.2);cloth(c['cough']+.02,.5,.4,.2);cough(c['cough']+.36,.8,.2);squish(c['then']+.05,.35)
squish(c['gush'],.8);rush(c['gush']-.05,c['look']+.05,.6,220,2600);[bub(c['gush']+.05+j*.06,.08,rng.uniform(-.4,.4)) for j in range(9)]
scrape(c['look']+.15,.55,.22);add(c['side'],whoosh(.4,300,4000),.35)
add(c['top']-.02,whoosh(.4,250,2200),.25)
for i in range(5):add(c['clos']+.1+i*.09,key(),.4,-.2+.1*i)
add(c['clos']+.62,snap(),.35);add(c['only'],whoosh(.45,120,1400),.40);add(c['below'],whoosh(.8,150,1600),.38);squish(c['below']+.5,.2)
for k in np.arange(c['below']+.8,c['down']-.3,.85):add(k,thud(),.16);cloth(k+.1,.3,.06)
add(c['layer'],snap(),.4);[add(c['layer']+.04+j*.016,key(),.3,-.3+.06*j) for j in range(10)]
for i,k in enumerate((F.K1,F.K2,F.K3)):cough(k-.06,.6+.08*i,-.1);tearr(k+.04,.62+.12*i)
cloth(c['rug']+.05,.5,.45);add(c['rug']+.4,thud(),.35);add(c['over']+.05,whoosh(.4,200,1500),.22)
z=c['hole']+.03;cloth(z,.35,.5);add(z+.04,thud(),.85);add(z+.12,rev(thud(),.7,.5),.55)
for j in range(5):add(z+.10+j*.07,snap(),.28*(1-.12*j),rng.uniform(-.4,.4));k=T(.16);add(z+.1+j*.09,bp(nzz(.16),180,700)*np.sin(np.pi*k/.16)*(.5+.5*np.sign(np.sin(2*np.pi*(38+6*j)*k))),.25)
rush(c['thin']+.05,c['fresh'],.38,220,1900);[bub(c['thin']+.15+j*.11,.06+.002*j,rng.uniform(-.5,.5)) for j in range(21)];squish(c['finds']+.05,.4);squish(c['finds']+.5,.3)
cloth(c['fresh']+.08,.3,.5);add(c['fresh']+.22,thud(),.3);cloth(c['fresh']+.55,.3,.25);squish(c['fresh']+.9,.3)
for d_ in(0,.16):add(c['hides']-.05+d_,whoosh(.16,900,6000),.45);add(c['hides']+.01+d_,snap(),.8)
gasp(c['more']+.02,.22,.4,.2);cough(c['more']+.22,1.,.2);cloth(c['more']+.2,.4,.4);cough(c['hard']+.24,.8)
d=c['keep']-c['hard']-.3;k=T(d);add(c['hard']+.28,bp(nzz(d),90,420)*(.6+.4*np.sin(2*np.pi*17*k))*np.minimum(1,k*6),.5);add(c['hard']+.28,thud(),.9);[add(c['hard']+.5+j*.17,snap(),.22+.03*j,rng.uniform(-.3,.3)) for j in range(9)]
cloth(c['keep']+.15,.6,.42,-.1);add(c['keep']+.5,thud(),.22);gasp(c['keep']+.45,.5,.18,.3)
cloth(c['cover']+.08,.45,.5);squish(c['cover']+.35,.25)
for j in range(11):bub(c['ster']+.05+j*.095,.09,rng.uniform(-.5,.5))
cloth(c['call']+.0,.2,.25)
for t in np.arange(c['call']+.22,c['now']-.4,.42):k=T(.26);add(t,bp(np.sign(np.sin(2*np.pi*148*k)),120,900)*np.minimum(1,np.minimum(k,.26-k)*40),.12)
for i,t in enumerate(np.arange(c['now']-.30,c['deep']-.05,.174)):add(t,thud(),.60,(-.25,.25)[i%2]);add(t+.015,snap(),.42,(-.25,.25)[i%2]);cloth(t+.05,.12,.2)
squish(c['deep']+.1,.35);[bub(c['deep']+.2+j*.16,.05) for j in range(7)];add(c['deep']+.4,whoosh(.7,140,1300),.3)
add(c['back']+.08,thud(),.55);add(c['back']+.10,snap(),.6);k=T(.95);add(c['back']+.12,bp(nzz(.95),90,300)*np.minimum(1,k*4)*np.minimum(1,(.95-k)*5),.16);cloth(c['back']+.5,.4,.25)
a=c['close'];b=c['prop']+.22;squish(a+.05,.45);cloth(a+.05,.25,.4)
for i in range(3):t=a+.26+(b-a-.26)*(i+1)/3;scrape(t-.20,.18,.30,(0,-.3,.3)[i]);add(t-.02,snap(),.7,(0,-.3,.3)[i]);add(t-.01,thud(),.25)
[add(a+.3+j*.055,key(),.3,-.3+.06*j) for j in range(10)]
add(c['neat']+.1,whoosh(.5,300,2600),.2);[add(c['neat']+.2+j*.1,key(),.32,-.2+.05*j) for j in range(9)]
squish(c['pink']+.05,.45);rush(c['pink']+.05,LOOP,.30,220,1800);[bub(c['tell']+.05+j*.12,.06,rng.uniform(-.4,.4)) for j in range(13)];add(c['tell'],whoosh(.7,150,1500),.36)
gasp(LOOP+.06,.42,.30)
done('/home/claude/px/vid/pinkgush/mix.wav',((c['side']+.2,c['rug']),(c['thin'],c['fresh']),(c['hard'],c['keep'])))
