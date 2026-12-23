import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('quietcell','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;LOOP=D-.36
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
def pageat(t,g=1.):add(t,whoosh(.2,500,4500),.4*g);add(t+.12,paper(),.75*g);add(t+.12,thud(),.75*g);add(t+.30,paper(.12),.25*g);add(t+.5,creak(.25,160),.10*g)
def crossx(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+.06+d,snap(),.8)
def birds(a,b,g=.05):
    for t in np.arange(a,b,.42):
        t=t+rng.uniform(-.1,.1);q=T(.07);f=rng.uniform(2600,3900);add(t,bp(np.sin(2*np.pi*(f*q+4000*q*q)),1500,7000)*np.sin(np.pi*q/.07)**2,g,rng.uniform(-.8,.8))
for k in('four','why','virus','common','neck','into','most','never','but','rew','div','slow','pain','fift','sil','allt','wait','abu','brush','end'):cut(c[k])
# her door
add(0,creak(.18,120),.4);add(.17,rev(slam()),1.);add(.19,latch(),.7);pageat(.42);birds(.5,5.8,.05);birds(c['end'],D-.3,.05)
add(c['feels'],breath(1.),.12);pageat(c['why']-.03,1.)
# the virus
z=c['virus'];add(z,whoosh(.5,150,1800),.5);add(z+.2,squelch(150,.2),.5)
for i in range(10):add(z+.25+i*.21,paper(.1),.10,rng.uniform(-.7,.7))
for i in range(16):add(c['common']+.03+i*.055,bubble(rng.uniform(200,520)),.22,rng.uniform(-.7,.7))
add(c['neck']+.05,whoosh(1.2,150,1600),.35);add(c['neck']+.72,squelch(200,.15),.35)
add(c['into'],whoosh(1.1,120,1100),.55);add(c['most']-.32,squelch(170,.2),.8);add(c['most']-.31,thud(),.6)
for i in range(7):add(c['clears']+.15+i*.07,squelch(260+30*i,.1),.26,-.4+.12*i)
for i in range(8):add(c['clears']+.4+.07*i,snap(),.18,-.3+.08*i)
add(c['yr'],tickk(),.6);add(c['yr']+.22,tickk(),.6);add(c['never']+.1,breath(.8),.12)
add(c['stays'],thud(),.8);add(c['stays'],nzb(.6,60,300)*np.exp(-T(.6)*5),.6)
s=c['rew']+.42;add(c['rew']+.08,whoosh(.36,200,2600),.5);add(s,latch(),.9);add(s,thud(),.8);add(s+.06,shimmer(.9),.05);add(s+.1,stretch(.9),.35)
add(c['div1']-.12,stretch(.42),1.);add(c['div1']+.2,squelch(150,.2),.9);add(c['div2']-.14,stretch(.40),1.);add(c['div2']+.18,squelch(180,.2),.9);add(c['div2']+.22,squelch(210,.16),.6)
n=34
for i in range(n):q=(i/n)**.9;add(c['slow']+.1+q*(c['pain']-c['slow']-.25),squelch(rng.uniform(170,340),.1),.13+.12*q,rng.uniform(-.6,.6))
add(c['slow'],stretch(2.7),.25);add(c['pain'],drop(420),.12)
# years pass, nothing is felt
for i in range(16):add(c['fift']+i*(c['canc']-c['fift']-.4)/15,tickk(),.42 if i%2 else .55,.25);add(c['fift']+.05+i*(c['canc']-c['fift']-.4)/15,squelch(200+6*i,.09),.12,-.3)
z=c['canc'];add(z,creak(.4,60),.6);add(z,rev(slam()),.85);add(z+.05,squelch(110,.35),.8)
for i in range(20):add(c['sil']-.05+i/26,tickk(),.45,-.6+.06*i);add(c['sil']-.05+i/26,thud(),.10+.012*i)
add(c['also'],whoosh(.6,400,4200),.45);[add(c['also']+.05*i,latch(),.12,-.5+.05*i) for i in range(18)]
add(c['allt'],whoosh(.85,250,2200),.35);add(c['found'],latch(),.5);add(c['watch'],tickk(),.4)
z=c['rem'];add(z,snap(),.7);add(z,squelch(230,.25),.7);add(z+.03,whoosh(.42,300,3600),.5);add(z+.22,stretch(.35),.45)
add(c['wait']+.05,snap(),.4);add(c['wait']+.07,thud(),.35);add(c['wait']+.4,nzb(1.6,150,700)*np.sin(np.pi*T(1.6)/1.6)**2,.3);crossx(c['late']+.08)
# the gulf
w=c['brush']-c['abu'];add(c['abu'],nzb(w,250,1500)*(.55+.45*np.sin(2*np.pi*.45*T(w)))*np.minimum(1,np.minimum(T(w)*3,(w-T(w))*4)),.20)
add(c['test'],whoosh(.18,400,3000),.35);add(c['test']+.16,thud(),.5);add(c['t25'],latch(),.6);add(c['runs']-.2,whoosh(.6,400,3000),.3);add(c['t65'],latch(),.6)
for i in range(9):add(c['least']+.05+i*.095,snap(),.5,-.5+.12*i)
# the brush
z=c['brush'];add(z,whoosh(.35,300,2500),.35);add(z+.3,scratch(.65),.42);[add(z+.42+.05*i,bubble(380+20*i),.14,-.2+.05*i) for i in range(9)];add(z+.85,whoosh(.45,300,2400,0),.3)
add(c['end']+.1,breath(1.),.12);z=c['day'];pageat(z-.04,.8);add(z+.36,scratch(.12),.6);add(z+.48,scratch(.18),.7);add(z+.62,snap(),.4)
add(LOOP+.08,latch(),.6);add(LOOP+.1,creak(.26,110),.4)
done('/home/claude/px/vid/quietcell/mix.wav',((c['virus'],c['never']),(c['but'],c['pain']),(c['fift'],c['sil']),(c['allt'],c['wait']),(c['brush'],c['end'])))
