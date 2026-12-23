import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('mownlawn','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;LOOP=D-.40
def nzb(d,l,h):t=T(d);return bp(rng.standard_normal(len(t)),l,h)
_wh=whoosh
def whoosh(d=.4,l=300,h=3500,up=1):
    if h>1300:return _wh(d,l,h,up)
    t=T(d);return nzb(d,l,h)*np.sin(np.pi*t/d)**2
def slam():t=T(.4);n=rng.standard_normal(len(t));return np.sin(2*np.pi*(120*t-110*t*t))*np.exp(-t*20)+bp(n,150,1200)*np.exp(-t*28)*1.2+bp(n,1500,4500)*np.exp(-t*80)*.6
def latch():t=T(.06);return bp(rng.standard_normal(len(t)),1600,5200)*np.exp(-t*110)
def creak(d=.3,f=90):t=T(d);s=(np.sin(2*np.pi*(f*t+f*.8*t*t))>.6).astype(float);return bp(s+.15*rng.standard_normal(len(t)),400,3800)*np.sin(np.pi*t/d)**.7
def paper(d=.22):t=T(d);return nzb(d,1400,8000)*np.exp(-t*16)*(.6+.4*np.abs(np.sin(2*np.pi*31*t)))
def squelch(f=260,d=.14):t=T(d);return (np.sin(2*np.pi*(f*t+900*t*t))*.6+nzb(d,250,1500)*.7)*np.exp(-t*26)*np.minimum(1,t*300)
def stretch(d=.5):t=T(d);return nzb(d,90,520)*(.6+.4*np.sin(2*np.pi*19*t))*np.sin(np.pi*t/d)*1.6
def tickk():t=T(.03);return nzb(.03,2200,7000)*np.exp(-t*190)
def scratch(d):t=T(d);return nzb(d,1800,6500)*(.35+.65*np.abs(np.sin(2*np.pi*5.5*t)))*np.minimum(1,np.minimum(t,d-t)*20)
def bubble(f=300):t=T(.09);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*34)*np.minimum(1,t*500)
def _pageat(t,g=1.):add(t,whoosh(.2,500,4500),.4*g);add(t+.12,paper(),.75*g);add(t+.12,thud(),.75*g);add(t+.30,paper(.12),.25*g);add(t+.5,creak(.25,160),.10*g)
def crossx(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+.06+d,snap(),.8)
def birds(a,b,g=.05):
    for t in np.arange(a,b,.42):
        t=t+rng.uniform(-.1,.1);q=T(.07);f=rng.uniform(2600,3900);add(t,bp(np.sin(2*np.pi*(f*q+4000*q*q)),1500,7000)*np.sin(np.pi*q/.07)**2,g,rng.uniform(-.8,.8))

def reel(d):t=T(d);return nzb(d,900,5200)*(.25+.75*(np.sin(2*np.pi*17*t)>.2))*np.minimum(1,np.minimum(t,d-t)*8)
def leaves(d):t=T(d);return nzb(d,700,3800)*(.5+.5*np.sin(2*np.pi*.9*t+1))*np.minimum(1,np.minimum(t,d-t)*3)
def clink():t=T(.12);return (bp(rng.standard_normal(len(t)),2500,7000)+.4*np.sin(2*np.pi*3100*t))*np.exp(-t*60)
for k in('tab','but','anti','so','lawn','plenty','then','ynot','now','she','own','gone','check','azol','preg','only','thro','let'):cut(c[k])
# bin
add(0,paper(.2),.8);add(.02,whoosh(.28,400,3000),.4);add(.27,paper(.2),.8);add(.29,clink(),.6);add(.43,rev(slam()),.8);add(.45,latch(),.6)
birds(.8,5.0,.045)
add(c['tab']+.25,scratch(.12),.45);add(c['tab']+.36,scratch(.16),.5)
for t in(c['but']+.18,c['but']+.95,c['some']-.05,c['some']+.45,c['some']+.95):add(t,creak(.28,120+30*rng.random()),.5);add(t+.03,paper(.25),.35)
# tablet, body
z=c['anti'];add(z,whoosh(.42,300,2400),.4);add(z+.42,bubble(260),.7);add(z+.43,hiss(1.4),.10)
for i in range(34):add(z+.5+i*.085+rng.uniform(0,.05),bubble(rng.uniform(240,620)),.15,rng.uniform(-.7,.7))
add(c['every'],whoosh(.9,200,2600),.45);add(c['so'],whoosh(1.2,120,1200),.5)
for i in range(16):add(c['so']+.3+i*.1,squelch(rng.uniform(220,420),.08),.13,rng.uniform(-.6,.6))
add(c['lawn']-.5,whoosh(.55,200,2600),.4)
# lawn
add(c['lawn'],leaves(c['plenty']-c['lawn']),.24);add(c['btw']+.1,whoosh(.45,200,1800),.3);add(c['seeds'],bubble(420),.4)
for i in range(4):add(c['plenty']+.03+.1*i,snap(),.45,-.3+.2*i);add(c['plenty']+.42+.12*i,bubble(360+50*i),.28,-.3+.2*i)
z=c['then'];d_=c['ynot']-z+.1;add(z,reel(d_),.42);add(z+.1,nzb(d_,120,500)*.8,.35);add(z,leaves(d_),.3)
for i in range(30):add(z+.35+i*.078,snap(),.20+.10*rng.random(),-.6+i*.04)
# the drug and the two cells
z=c['ynot'];add(z+.42,rev(squelch(140,.3)),.9);add(z+.42,thud(),.7)
for i in range(16):add(z+.45+i*.03,snap(),.12,-.5)
for i in range(22):add(z+.3+i*.115+rng.uniform(0,.04),bubble(rng.uniform(500,900)),.17,.3)
add(c['drug']+.35,thud(),.5)
# yeast
add(c['now'],nzb(1.2,150,600)*np.sin(np.pi*T(1.2)/1.2)**2,.3)
for i in range(6):add(c['buds']-.1+i*.11,squelch(300+30*i,.1),.42,-.5+.2*i)
for i in range(26):add(c['thr']+i*.085,creak(.10,190+rng.random()*120),.18+.004*i,rng.uniform(-.6,.6))
add(c['down'],stretch(1.5),.8);add(c['down']+.55,squelch(150,.3),.6);add(c['red'],thud(),.8);add(c['red'],hiss(1.5),.10)
for i in range(22):add(c['thick']-.15+i*.07,squelch(rng.uniform(150,280),.12),.24,rng.uniform(-.7,.7))
# fear and answer
add(c['she']+.1,breath(1.1),.14);add(c['she']+.14,snap(),.5);add(c['she']+.16,thud(),.4);crossx(c['no']+.04)
add(c['own']+.02,servo(.35),.06);add(c['own']+.35,latch(),.5)
for i in range(8):add(c['own']+.3+i*.1,bubble(330+20*i),.13)
add(c['gone'],leaves(1.0),.12)
z=c['check'];add(z,paper(.3),.5);add(z+.33,thud(),.35);add(z+.46,drop(420),.35);add(c['stays']-.35,scratch(.3),.45);add(c['stays'],scratch(.12),.5);add(c['stays']+.12,scratch(.16),.55)
z=c['azol'];add(z,whoosh(.28,300,2600),.4);add(z+.22,thud(),.45);add(c['cream']-.1,squelch(130,.5),.6);add(c['cream']-.05,stretch(.6),.6);add(c['one']+.08,thud(),.8);add(c['one']+.08,clink(),.5);add(c['one']+.30,clink(),.2)
add(c['preg']+.2,breath(1.),.12);add(c['notab']-.08,snap(),.45);crossx(c['notab']+.14)
add(c['only'],thud(),.4);add(c['only']+.05,stretch(.7),.5)
for i in range(7):add(c['seven']-.25+i*.10,latch(),.55,-.4+.13*i)
add(c['thro']+.06,scratch(.1),.45);add(c['thro']+.17,scratch(.14),.5);birds(c['thro'],D-.3,.05)
z=c['let'];add(z,leaves(D-z-.4),.34);add(z+.1,stretch(1.),.5)
for i in range(22):add(z+.2+i*.05,squelch(300+16*i,.07),.14,rng.uniform(-.7,.7))
add(LOOP+.05,paper(.2),.5)
done('/home/claude/px/vid/mownlawn/mix.wav',((c['every'],c['plenty']),(c['ynot'],c['she']),(c['own'],c['check'])))
