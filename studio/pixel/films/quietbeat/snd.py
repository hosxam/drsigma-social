import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('quietbeat','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
def nzb(d,l,h):t=T(d);return bp(rng.standard_normal(len(t)),l,h)
_wh=whoosh
def whoosh(d=.4,l=300,h=3500,up=1):
    if h>1300:return _wh(d,l,h,up)
    t=T(d);return nzb(d,l,h)*np.sin(np.pi*t/d)**2
def latch():t=T(.06);return bp(rng.standard_normal(len(t)),1600,5200)*np.exp(-t*110)
def tear(d=.26):t=T(d);return nzb(d,1500,8500)*np.exp(-t*11)*(.45+.55*np.abs(np.sin(2*np.pi*43*t)))
def squelch(f=260,d=.14):t=T(d);return (np.sin(2*np.pi*(f*t+900*t*t))*.6+nzb(d,250,1500)*.7)*np.exp(-t*26)*np.minimum(1,t*300)
def stretch(d=.5):t=T(d);return nzb(d,90,520)*(.6+.4*np.sin(2*np.pi*19*t))*np.sin(np.pi*t/d)*1.6
def tickk():t=T(.03);return nzb(.03,2200,7000)*np.exp(-t*190)
def bubble(f=300):t=T(.09);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*34)*np.minimum(1,t*500)
def metal(f=2100):t=T(.18);return bp(rng.standard_normal(len(t)),f*.8,f*1.5)*np.exp(-t*34)
def cloth(d=.5):t=T(d);return nzb(d,900,5200)*np.sin(np.pi*t/d)**1.4*(.6+.4*np.abs(np.sin(2*np.pi*7*t)))
def lub(g=1.):
    t=T(.34);a=np.sin(2*np.pi*(64*t-30*t*t))*np.exp(-t*24);b=np.zeros_like(a);n=int(.15*sr);b[n:]=(np.sin(2*np.pi*78*t)*np.exp(-t*32))[:len(a)-n]*.65;return (a+b+.08*nzb(.34,80,300)*np.exp(-t*20))*g
def off():t=T(.22);return np.sin(2*np.pi*(190*t-330*t*t))*np.exp(-t*18)+.4*nzb(.22,300,1500)*np.exp(-t*50)
def crossx(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+.06+d,snap(),.8)
for k in('thy','look','ov','hold','nop','why','order','some','tells','out','slow','age','dates','ask','cheap','neg','clues','beat'):cut(c[k])
for i,r in enumerate((.03,.33,.66)):add(r,rev(tear(),.3,.15),1.,.35*(-1)**i);add(r,snap(),.7);add(r+.08,whoosh(.4,400,3200),.35,.4*(-1)**i)
add(c['tired'],whoosh(.34,300,2600),.4);add(c['tired']+.35,breath(.7,0),.18)
for i in range(3):add(c['cold']+.02+i*.36,breath(.32),.22)
for i in range(14):add(c['cold']+.1+i*.055,tickk(),.10,-.1)
add(0,nzb(4.1,2500,7000)*np.minimum(1,T(4.1)*2)*.6,.045);add(c['hair'],whoosh(.3,300,3000),.5);add(c['hair']+.25,nzb(.7,2600,8000)*np.exp(-T(.7)*4)*(.5+.5*np.abs(np.sin(2*np.pi*9*T(.7)))),.22)
add(c['thy']+.02,whoosh(.36,250,3200),.7);add(c['thy']+.32,rev(thud()),1.);add(c['thy']+.34,latch(),.7)
for i in range(4):add(c['before']+.05+i*.24,stretch(.2),.35,.3*(-1)**i)
add(c['test']+.12,whoosh(.55,250,2600,0),.65);add(c['look']+.26,rev(thud()),1.);add(c['look']+.28,squelch(170,.2),.4)
# inside
add(c['build']-.1,stretch(1.2),.55);[add(c['build']+.09*i,squelch(210+14*i,.12),.22,-.4+.08*i) for i in range(11)]
for i in range(14):add(c['ov']+.05+i*.10,bubble(rng.uniform(380,640)),.18,.6-.08*i)
for i in range(6):add(c['hold']+.06+i*.10,metal(1500+60*(i%3)),.40,-.5+.2*i);add(c['hold']+.06+i*.10,thud(),.22,-.5+.2*i)
for i in range(6):add(c['fall']+.08+i*.13,off(),.42,.5-.2*i)
z=c['so'];add(z,cloth(.8),.9);add(z,stretch(.7),.7);[add(z+.05+.1*i,squelch(150-9*i,.2),.5,-.4+.16*i) for i in range(6)];add(z+.55,nzb(1.4,120,700)*np.sin(np.pi*T(1.4)/1.4),.45);[add(z+.75+.12*i,squelch(130,.14),.25) for i in range(8)];add(c['per']+.02,latch(),.6);add(c['per']+.02,thud(),.4)
add(c['why']+.05,snap(),.5)
add(c['order'],nzb(1.3,70,180)*np.minimum(1,T(1.3)*8),.35)
for k,d in(('brain',.12),('thy2',.15),('ova',.18)):add(c[k]+d,rev(off()),.9);add(c[k]+d+.02,snap(),.6)
# the lodger
add(c['some'],nzb(.8,90,420)*np.sin(np.pi*T(.8)/.8)**.7,.7,.3);add(c['some']+.78,squelch(150,.24),.9);add(c['some']+.82,thud(),.5)
for i in range(18):add(c['sends']+i*.062,bubble(520+rng.uniform(0,260)),.20,rng.uniform(-.7,.7))
for i in range(10):add(c['tells']+i*.10,bubble(560+20*i),.18,-.5+.11*i)
add(c['tells']+.66,latch(),.5,.5)
for i in range(14):add(c['keep']+i*.14,bubble(rng.uniform(330,480)),.17,.5-.07*i)
add(c['stays'],cloth(.5),.3);add(c['stays']+.1,thud(),.35)
add(c['out']+.12,squelch(220,.14),.5,-.4);add(c['out']+.12,squelch(260,.14),.5,.4);add(c['either']+.15,breath(.8,0),.2)
add(c['slow'],stretch(1.4),.45);add(c['slow']+.3,off(),.4)
z=c['com'];add(z-.05,whoosh(.4,250,2600),.6);add(z+.28,rev(thud()),1.);[add(z+.05+.05*i,off(),.22,-.4+.4*i) for i in range(3)]
for i in range(4):add(c['dates']-.05+.06*i,cloth(.16),.6,.4*(-1)**i);add(c['dates']+.1+.06*i,latch(),.3,.4*(-1)**i)
crossx(c['rule']);add(c['ask']+.1,breath(.6),.12)
z=c['first']+.36;add(z-.18,whoosh(.28,300,2600),.5);add(z+.14,rev(thud()),1.2);add(z+.14,snap(),.8);[add(z+.2+.09*i,whoosh(.2,500,3500),.3,.5) for i in range(2)]
z=c['cheap'];add(z+.03,metal(3200),.6,-.3);add(z+.12,metal(2700),.4,-.3);add(z+.34,drop(420),.55,.4)
z=c['mins'];add(z,latch(),.8,-.3);[add(z+.1*i,tickk(),.6,-.3) for i in range(1,8)]
add(c['neg']+.1,nzb(.3,900,4000)*np.sin(np.pi*T(.3)/.3),.12);add(c['neg']+.4,latch(),.6);add(c['then']+.22,latch(),.9);add(c['then']+.22,thud(),.5);[add(c['other']+.05+.16*i,latch(),.9,.2*i) or add(c['other']+.05+.16*i,thud(),.5,.2*i) for i in range(2)]
for i in range(3):add(c['clues']+.10+.14*i,whoosh(.2,400,4000),.4,[-.5,.5,-.3][i]);add(c['clues']+.32+.14*i,thud(),.75,[-.4,.4,-.2][i])
add(c['low'],whoosh(.6,200,2200,0),.7)
b0=c['beat'];n0=math.ceil((b0)*2.35) if 'math' in globals() else int(b0*2.35)+1
for i in range(n0,n0+6):
    q=i/2.35
    if q<D-.45:add(q,lub(),1.5)
add(D-.62,whoosh(.45,300,2600),.45);add(D-.2,cloth(.18),.25)
done('/home/claude/px/vid/quietbeat/mix.wav',((c['look'],c['why']),(c['some'],c['out']),(c['beat'],D-.6)))
