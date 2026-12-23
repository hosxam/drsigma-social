import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('innocentcat','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C
def nzb(d,l,h):t=T(d);return bp(rng.standard_normal(len(t)),l,h)
_wh=whoosh
def whoosh(d=.4,l=300,h=3500,up=1):
    if h>1300:return _wh(d,l,h,up)
    t=T(d);return nzb(d,l,h)*np.sin(np.pi*t/d)**2
def clank():t=T(.22);n=rng.standard_normal(len(t));return bp(n,900,3400)*np.exp(-t*55)+.5*bp(n,2600,6000)*np.exp(-t*24)+np.sin(2*np.pi*(170*t-200*t*t))*np.exp(-t*34)*.6
def tickk():t=T(.03);return nzb(.03,2200,7000)*np.exp(-t*190)
def creak(d=.3,f=90):t=T(d);s=(np.sin(2*np.pi*(f*t+f*.8*t*t))>.6).astype(float);return bp(s+.15*rng.standard_normal(len(t)),400,3800)*np.sin(np.pi*t/d)**.7
def flow(d,l=250,h=2200):t=T(d);return nzb(d,l,h)*np.minimum(1,np.minimum(t*8,(d-t)*8))*(.7+.2*np.sin(2*np.pi*1.7*t)+.1*np.sin(2*np.pi*4.3*t))
def splash(d=.55):t=T(d);return nzb(d,400,5200)*np.exp(-t*8)*np.minimum(1,t*200)+.6*nzb(d,150,700)*np.exp(-t*12)
def paper(d):t=T(d);return (nzb(d,900,5200)*(.5+.5*np.abs(np.sin(2*np.pi*11*t))))*np.minimum(1,np.minimum(t,d-t)*8)
def clink():t=T(.12);n=rng.standard_normal(len(t));return bp(n,3200,7500)*np.exp(-t*50)
def grit(d=.35):t=T(d);return nzb(d,1500,6500)*(np.abs(bp(rng.standard_normal(len(t)),20,90))*6).clip(0,1)*np.sin(np.pi*t/d)
def purr(d):t=T(d);return nzb(d,70,420)*(.25+.75*np.clip(np.sin(2*np.pi*24*t),0,1))*(.65+.35*np.sin(2*np.pi*.8*t))*np.minimum(1,np.minimum(t,d-t)*5)
def meow(d=.34):
    """a short annoyed grumble, noise through a moving throat, no held note"""
    t=T(d);f=330+150*np.sin(np.pi*t/d)+20*np.sin(2*np.pi*31*t);ph=2*np.pi*np.cumsum(f)/sr;s=np.sign(np.sin(ph))*.6+.5*rng.standard_normal(len(t));return bp(s,600,2600)*np.sin(np.pi*t/d)**1.2
def sizzle(d):t=T(d);return nzb(d,2600,9000)*(.5+.5*(rng.random(len(t))>.5))*np.minimum(1,np.minimum(t*10,(d-t)*6))
def plops(a,b,n,g=.16):
    for i in range(n):add(a+(b-a)*(i+rng.random()*.6)/n,drop(rng.uniform(300,640)),g,rng.uniform(-.5,.5))
def wig(a,b,n,g=.2):
    for i in range(n):add(a+(b-a)*(i+rng.random()*.6)/n,nzb(.09,500,2400)*np.hanning(int(.09*sr)),g,rng.uniform(-.6,.6))
def crossx(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+.06+d,snap(),.8)
for n,_ in F.SC[1:]:
    if n not in('no','early'):cut(c[n])
cut(c['brain']-.35);cut(c['test']-.13);cut(F.LOOP)
# hallway
add(0,whoosh(.36,300,3600,0),.7)
for s,g in((.36,1.1),(.60,1.)):add(s,thud(),1.1*g);add(s,rev(clank(),.3,.15),.5*g);add(s+.13,thud(),.35);add(s+.02,snap(),.5)
add(.63,rev(clank(),.25,.2),.35,.4);add(1.0,creak(.2,60),.10);add(c['what']+.1,meow(),.42);add(c['what']+.72,nzb(.1,200,900),.15)
# parasite
add(c['para'],whoosh(.6,150,1600),.6);add(c['para']+.05,flow(c['soil']-c['para']-.1,150,900),.32);wig(c['para']+.4,c['soil'],12,.22);add(c['tox'],thud(),.6)
for k in('soil','meat','yes'):add(c[k],thud(),.55);add(c[k]+.10,whoosh(.25,600,4000),.35);add(c[k]+.28,clink(),.5)
add(c['soil']+.05,grit(.5),.5);add(c['meat']+.1,nzb(.16,200,1200)*np.exp(-T(.16)*22),.8);add(c['yes']+.1,grit(.6),.5);add(c['cat']+.6,whoosh(.5,200,2000),.35)
# old film
a,b=c['ago'],c['body']
for i in range(int((b-a)*14)):add(a+i/14,tickk(),.22,.1*(-1)**i)
add(a+.1,flow(.9,200,1200),.25);wig(a,b,6,.2)
# the wall
add(b,flow(c['other']-b,140,800),.34)
for s,x,ang,i in F.visitors(0,b-.3,16):
    h=s+.62
    if b<h<c['no']:add(h,snap(),.7,x/150-1);add(h+.01,thud(),.45,x/150-1);add(h+.08,whoosh(.3,300,2200),.22)
add(c['guards'],rev(clank(),.3,.2),.35);add(c['but']+.02,snap(),.7);add(c['but']+.03,thud(),.6);add(c['but']+.45,snap(),.5)
add(c['no']-.2,whoosh(.35,300,3000),.5);add(c['no'],nzb(.6,120,500)*np.linspace(1,0,int(.6*sr)),.35);wig(c['no'],c['other'],16,.24)
x=c['cross']
for i in range(7):add(x-.5+i*.07,rev(clank(),.12,.1),.24)
add(x,thud(),.8);add(x+.1,whoosh(.8,120,1200),.6)
for i in range(3):add(c['other']+.25+i*.42,thud(),.30)
add(c['other'],flow(c['brain']-.35-c['other'],140,700),.3)
# building site
a=c['brain']-.35
for i in range(12):
    s=a+.12+i*.17
    if s<c['worse']-.2:add(s,rev(clank(),.14,.08),.20+.05*(i%3),-.4+.07*i);
add(a+.1,servo(1.6),.05);add(c['eyes'],whoosh(.35,300,2600),.3)
add(c['early']+.02,snap(),.5)
for i in range(9):add(c['early']+.16+i*.05,tickk(),.45,.5-.1*i)
s=c['worse'];add(s,thud(),1.);add(s,nzb(.5,120,700)*np.linspace(1,0,int(.5*sr)),.5)
for i in range(6):add(s+.05+i*.11,rev(clank(),.2,.1),.35,-.5+.2*i)
add(c['feel'],breath(1.2),.10);add(c['feel']+.12,whoosh(.25,600,4000),.3);wig(c['feel']+.3,c['stay'],5,.12)
add(c['stay']+.02,thud(),.4);add(c['stay']+.05,paper(.12),.3);add(c['stay']+.3,thud(),.3);crossx(c['can']-.12);add(c['can']+.15,purr(.4),.5)
# tray
a,b=c['some'],c['fresh']
for i in range(3):
    s=a+.10+i*.74
    if s<b-.3:add(s,grit(.42),.75,.3);add(s+.45,snap(),.25,.3)
for j in range(7):
    if c['every']-.1+.075*j<b:add(c['every']-.1+.075*j,snap(),.38,-.4+.13*j);add(c['every']-.1+.075*j,tickk(),.4,-.4+.13*j)
for i in range(int((c['glove']-b)*7)):add(b+i/7,tickk(),.42 if i%2 else .28,-.3)
add(b+.05,whoosh(.25,600,4000),.3);add(c['least']+.55,grit(.45),.75);add(c['least']+.95,whoosh(.3,300,2600),.3)
a=c['glove'];[add(a+.06+i*.29,grit(.24),.6,(-1)**i*.3) for i in range(3)];add(a+.1,thud(),.35);add(a,creak(.14,150),.10)
a=c['salad'];add(a,creak(.14,120),.12);add(a+.02,flow(c['cook']-a-.02,900,6500),.55);plops(a,c['cook'],7,.16)
a=c['cook'];add(a+.02,nzb(.2,200,1500)*np.exp(-T(.2)*12),.6);add(a+.02,sizzle(c['worry']-a-.04),.36);add(c['right'],snap(),.8);add(c['right']+.02,clink(),.4);add(c['right']+.46,snap(),.5)
add(c['worry']+.05,breath(.5),.14)
for k in('test','then'):add(c[k]-.10,whoosh(.22,400,3500,0),.35);add(c[k]+.12,clink(),.8);add(c[k]+.13,thud(),.45);add(c[k]+.24,clink(),.3)
add(c['then']+.28,whoosh(.3,500,3500),.3);add(c['found']+.05,whoosh(.28,600,4200),.35);add(c['found']+.3,clink(),.5)
add(c['treat']-.1,whoosh(.3,300,2800),.4);add(c['treat']+.15,paper(.16),.4);add(c['treat']+.16,thud(),.4);add(c['treat']+.38,snap(),.55)
a=c['never'];add(a+.05,purr(F.LOOP-a-.1),.62,-.3);add(a+.1,breath(1.1),.07);add(c['when'],whoosh(.6,150,1500),.35);add(c['when'],thud(),.4);add(F.LOOP+.05,whoosh(.32,400,3200),.35)
done('/home/claude/px/vid/innocentcat/mix.wav',[(c['para'],c['soil']),(c['body'],c['other'])])
