import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('sockbowel','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;lp=lambda a,b,k:a+(b-a)*k
_wh=whoosh;_rv=rev
def rev(a,d=.5,m=.25):return _rv(a[:len(a)//2*2],d,m)
def whoosh(d=.4,l=300,h=3500,up=1):
    if h>1300:return _wh(d,l,h,up)
    t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def squelch(f=260,d=.14):t=T(d);return (np.sin(2*np.pi*(f*t+900*t*t))*.6+bp(rng.standard_normal(len(t)),250,1500)*.7)*np.exp(-t*26*.14/d)*np.minimum(1,t*300)
def pops(a,b,n,g=.10,f0=500,f1=1500):
    for i in range(n):add(a+(b-a)*i/n+rng.uniform(0,.03),drop(rng.uniform(f0,f1)),g*rng.uniform(.5,1),rng.uniform(-.8,.8))
def cloth(d,g_=1.):
    t=T(d);n=rng.standard_normal(len(t));am=.55+.45*np.sin(2*np.pi*23*t+3*np.sin(2*np.pi*5*t));return bp(n,900,5200)*am*np.sin(np.pi*t/d)**.7*g_
def wail(d=.8,f=430,seed=0):
    """far-off baby cry : rasping voice through two mouth resonances, falling at the end. no tune"""
    t=T(d);r=np.random.default_rng(seed);p=f*(1+.16*np.sin(np.pi*np.minimum(1,t/d*1.3))-.20*(t/d)**2)*(1+.012*np.sin(2*np.pi*7*t)+.01*np.interp(t,np.linspace(0,d,40),r.standard_normal(40)));ph=2*np.pi*np.cumsum(p)/sr;s=sum(np.sin(k*ph)/k for k in range(1,12));s=s*(1+.35*np.sign(np.sin(ph/2)))+.5*r.standard_normal(len(t));return (bp(s,850,1500)+.75*bp(s,2600,3900)+.12*s)*np.minimum(1,t*14)*np.minimum(1,(d-t)*9)
def bed(a,b,l,h,g):
    n=int((b-a)*sr);q=np.arange(n)/sr;add(a,bp(rng.standard_normal(n),l,h)*np.minimum(1,np.minimum(q*5,(n/sr-q)*5)),g)
def gurgle(a,b,g=.12,rate=9):
    for i in range(int((b-a)*rate)):add(a+i/rate+rng.uniform(0,.06),squelch(rng.uniform(110,330),rng.uniform(.10,.22)),g*rng.uniform(.4,1.2),rng.uniform(-.7,.7))
for k in('eight','scream','knees','quiet','like','again','look','cold','sock','every','thats','ves','xray','us','stable','air','pushes','perit','surg','waves','sock2'):cut(c[k])
# hook : cloth dragged down in two pulls, then the same move, wet
add(.06,cloth(.36),.55);add(.12,thud(),.35);add(.38,cloth(.30),.5);add(.42,thud(),.3)
b=c['bow'];add(b-.08,whoosh(.3,300,4000),.4);add(b+.02,squelch(150,.34),.8);add(b+.05,thud(),.5);add(b+.46,squelch(120,.4),.8);add(b+.5,thud(),.4);gurgle(b,c['eight'],.14,12)
# cot
def cryrun(a,b,g,seed):
    t=a;i=0
    while t<b-.25:
        d=min(rng.uniform(.62,.85),b-t);add(t,rev(wail(d,420+20*(i%3),seed+i),.5,.3),g,.1*(-1)**i);t+=d+.10;add(t-.12,breath(.16),.10);i+=1
bed(c['eight'],c['scream'],300,1500,.02);add(c['eight']+.3,cloth(.4),.08)
cryrun(c['scream']+.02,c['quiet']-.05,.13,1);add(c['knees']+.02,cloth(.3),.34);add(c['knees']+.22,thud(),.30)
for i in range(6):add(c['knees']+.4+i*.15,cloth(.13),.14,.3*(-1)**i)
add(c['quiet']+.1,breath(.9),.12);add(c['like']+.2,breath(.8),.08)
for i in range(int((c['again']-c['like'])*6)):add(c['like']+.05+i/6,key(),.26,.35)
add(c['fift']+.6,snap(),.5,.35);cryrun(c['again']+.02,c['look']-.08,.13,9)
# inside
add(c['look']+.05,whoosh(.45,250,3000),.35);add(c['look']+.22,squelch(180,.3),.45);add(c['cold']-.45,whoosh(.45,300,3500),.35);gurgle(c['look']+.4,c['pull'],.07,6)
pops(c['cold']+.1,c['glands'],10,.08,700,1500);add(c['glands'],squelch(210,.3),.4);add(c['swollen'],squelch(170,.35),.35)
add(c['grab']-.05,squelch(130,.4),.55);add(c['grab']+.32,thud(),.45);add(c['grab']+.05,whoosh(.5,120,700),.25)
for i in range(3):add(c['push']+.1+i*.42,squelch(150-10*i,.3),.42);add(c['push']+.14+i*.42,cloth(.2),.06)
gurgle(c['food'],c['pull']-.1,.20,12)
P=c['pull'];LL=c['inside']+.15-P;add(P,squelch(105,.6),.8);add(P+.05,thud(),.5);bed(P,P+LL,150,900,.16)
for i in range(7):add(P+.15+i*LL/7.5,squelch(170-9*i,.24),.42,rng.uniform(-.4,.4))
add(c['bowel']+.03,thud(),.35);add(c['inside']+.03,thud(),.45)
a=c['sock'];l=c['every']-a
for k0,k1 in((.04,.26),(.36,.56),(.64,.84)):add(a+k0*l,cloth((k1-k0)*l+.08),.55);add(a+k1*l-.06,thud(),.28)
Le=c['thats']-c['every']
for i in range(3):x=c['every']+.12+i*(Le-.30)/2;add(x,squelch(115-8*i,.42),.85);add(x+.05,thud(),.7);add(x,whoosh(.4,120,900),.35)
cryrun(c['thats']+.02,c['ves']-.05,.14,20)
# vessels, choke : pulse slows and dulls
bed(c['ves'],c['choke'],150,800,.06);add(c['drag'],squelch(140,.4),.5)
x=c['ves']+.1;dt=.42
while x<c['xray']-.1:
    k=float(np.clip((x-c['choke'])/1.6,0,1));add(x,thud(),.42*(1-.75*k));add(x+.13,thud(),.25*(1-.8*k));dt=.42+.35*k;x+=dt
add(c['choke']+.1,rev(whoosh(1.1,120,700,0),.9,.6),.28)
# x-ray
add(c['xray']+.02,snap(),.7);bed(c['xray'],c['us'],100,240,.10);add(c['xray']+.06,servo(.5),.05)
add(c['clear']-.62,snap(),.5);add(c['clear']-.6,thud(),.3)
for d in(0,.16):
    add(c['clear']+.16+d,whoosh(.16,900,6000),.45);add(c['clear']+.24+d,snap(),.8);add(c['knife']+.0+d,whoosh(.16,900,6000),.45);add(c['knife']+.08+d,snap(),.8);add(c['colic']+.32+d,whoosh(.16,900,6000),.45);add(c['colic']+.4+d,snap(),.8)
# scan
bed(c['us'],c['stable'],700,2600,.035);add(c['us']+.05,squelch(300,.3),.35);add(c['us']+.05,whoosh(.4,400,3000),.25)
for k in(c['rings'],c['rings']+.22,c['ins2'],c['ins2']+.2):add(k,drop(520),.26);add(k,snap(),.35)
add(c['target']+.05,thud(),.5);add(c['target']+.14,snap(),.8);add(c['target']-.05,whoosh(.25,500,4000),.3)
# knife, air
def steel():t=T(.35);return bp(rng.standard_normal(len(t)),4200,9500)*np.exp(-t*13)
add(c['stable']+.02,whoosh(.3,600,5000),.35);add(c['stable']+.26,steel(),.7);add(c['stable']+.27,thud(),.35)
add(c['air']+.1,breath(.9),.35);bed(c['air']+.2,c['pushes'],500,2600,.10);bed(c['pushes'],c['out'],350,2200,.16);gurgle(c['gently'],c['pushes'],.08,8)
a,b=c['pushes']+.12,c['out']
for i in range(3):x=a+i*(b-a)/3;add(x,whoosh(.42,250,2600),.42);add(x+.05,squelch(150+30*i,.34),.55);add(x+.3,thud(),.28)
add(b,squelch(260,.3),.9);add(b+.01,drop(300),.5);add(b+.02,thud(),.7);add(b+.04,rev(whoosh(.5,300,4500,0),.6,.5),.4);pops(b+.05,b+.45,12,.12)
# danger, theatre
add(c['perit']+.02,thud(),.7);add(c['shock']+.02,thud(),.7);bed(c['perit'],c['surg'],90,320,.16)
for i in range(6):add(c['perit']+.1+i*.22,breath(.17),.16)
for i in range(7):add(c['surg']+.05+i*.05,snap(),.55,-.4+.13*i)
add(c['surg']+.05,thud(),.6);bed(c['surg']+.1,c['waves'],110,260,.10);add(c['surg']+.12,cloth(.35),.25)
# waves
x=c['waves'];i=0
while x<c['sock2']-.15:add(x+.03,rev(wail(min(.40,c['sock2']-x),430+15*(i%2),40+i),.5,.3),.13);add(x+.4,breath(.25),.08);x+=.78;i+=1
add(c['colic']-.1,snap(),.5);add(c['colic']-.08,thud(),.3)
a=c['sock2'];add(a+.05,cloth(.38),.55);add(a+.32,thud(),.3);add(D-.64,cloth(.5),.5);add(D-.16,snap(),.4)
done('/home/claude/px/vid/sockbowel/mix.wav',((c['bow'],c['eight']),(c['cold'],c['sock']),(c['every'],c['thats']),(c['ves'],c['xray']),(c['pushes'],c['perit'])))
