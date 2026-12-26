import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('sleepybreath','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;lp=lambda a,b,k:a+(b-a)*k;W1=lambda q=.6:float(rng.uniform(-q,q))
def slam(g=1.):t=T(.4);n=rng.standard_normal(len(t));return g*(np.sin(2*np.pi*(120*t-90*t*t))*np.exp(-t*16)+bp(n,150,1500)*np.exp(-t*26)*.8)
def clunk():t=T(.22);n=rng.standard_normal(len(t));return bp(n,900,3800)*np.exp(-t*70)+np.sin(2*np.pi*(210*t-160*t*t))*np.exp(-t*24)*.7
def paper(d=.25):t=T(d);n=rng.standard_normal(len(t));return bp(n,1800,8500)*np.exp(-t*13)*(1+.7*np.sign(np.sin(2*np.pi*43*t)))*.5
def tk():t=T(.03);return bp(rng.standard_normal(len(t)),2200,5200)*np.exp(-t*170)
def cloth(d=.3):t=T(d);return bp(rng.standard_normal(len(t)),350,2600)*np.sin(np.pi*t/d)**2
def squelch(d=.3):t=T(d);n=rng.standard_normal(len(t));return bp(n,180,900)*np.exp(-t*9)*(.6+.4*np.sin(2*np.pi*(24*t-18*t*t)))+np.sin(2*np.pi*(260*t-330*t*t))*np.exp(-t*16)*.4
def creak(d=.7):t=T(d);n=rng.standard_normal(len(t));return bp(np.sign(np.sin(2*np.pi*np.cumsum(38+34*t/d+6*np.sin(9*t))/sr))*(.6+.4*n),250,1500)*np.sin(np.pi*t/d)
def bub():t=T(.07);f=float(rng.uniform(500,1000));return np.sin(2*np.pi*(f*t+3500*t*t))*np.exp(-t*45)*np.minimum(1,t*600)
def plip():return drop(float(rng.uniform(420,760)))
def water(a,b,g=.05,l=300,h=1600,wob=2.2):
    d=b-a;n=int(d*sr);q=np.arange(n)/sr;e=np.minimum(1,np.minimum(q,d-q)*8+(.6 if a<=0 else 0));add(a,bp(rng.standard_normal(n),l,h)*e*(.65+.35*np.sin(2*np.pi*wob*q+1.5*np.sin(q*5))),g)
def xx(t0):
    for z in(0,.16):add(t0+z-.04,whoosh(.16,900,6000),.5);add(t0+z+.05,snap(),1.);add(t0+z+.05,slam(.6),.6)
def pulses(a,b,t0,per=1.25,g=.4,br=.3):
    """the order runs down, then the lungs answer"""
    k=int(np.floor((a-t0)/per));
    while t0+k*per<b:
        q=t0+k*per
        for j in range(6):
            if a<=q+.09*j<b:add(q+.09*j,tk(),g*(1-.08*j),lp(-.1,.2,j/5))
        if a<=q+.42 and q+.42<b:add(q+.42,breath(.42),br)
        if a<=q+.88<b:add(q+.88,breath(.38,0),br*.7)
        k+=1
for k in F.CUTS:cut(c[k])
def tapon(a,b,g=1.):water(a,b,.17*g,700,5200,7.);water(a,b,.10*g,220,900,3.)
def rub(a,b):
    t=a
    while t<b:add(t,squelch(.14),.34,W1(.3));add(t+.05,bub(),.18,W1());t+=.143
# hook: tap, foam, lamp
tapon(0,c['baby']);rub(0,.55);add(0,whoosh(.3,300,3800),.45)
for i in range(7):add(.03+.06*i,plip(),.30,W1())
add(.33,clunk(),1.1);add(.36,slam(.7),.7);water(.36,c['baby'],.035,90,150,1.);add(.62,cloth(.35),.45);add(1.1,breath(.5),.14)
add(c['baby']+.1,cloth(.3),.3);add(c['baby']+.25,breath(.65),.20)
add(c['why']+.08,cloth(.4),.35);add(c['why']+.45,breath(.6),.15);tapon(c['not_']-.42,c['five'],.55);add(c['not_'],whoosh(.4,200,2400),.4);add(c['not_']+.30,clunk(),.8)
add(c['five']+.1,cloth(.4),.4);add(c['five']+.76,tk(),.25);add(c['five']+.95,whoosh(.35,200,3000),.45)
# stomach
water(c['musc'],c['fix'],.07,160,1000,1.6)
for i in range(7):add(c['musc']+.2+.22*i,bub(),.24,W1())
add(c['thick']-.15,whoosh(.35,200,2600),.4);add(c['thick']+.0,creak(.8),.5);add(c['thick']+.72,thud(),.6)
for z in(.12,.80):add(c['milk']+z,squelch(.45),.75);add(c['milk']+z+.1,whoosh(.5,180,2200),.45)
for i in range(16):add(c['milk']+.25+.08*i,plip(),.24,W1())
for i in range(9):add(c['fix']+.12+.042*i,tk(),.45,lp(-.3,.3,i/8))
add(c['fix']+.46,snap(),.8);add(c['fix']+.47,plip(),.5)
water(c['look'],c['when'],.07,180,1200,2.)
add(c['look']+.05,snap(),.5)
for i in range(26):add(c['look']+.4+.095*i,plip(),.22,W1())
add(c['every'],whoosh(.6,160,2400),.45)
# blood
def dial(a,b,n=8,up=1):
    for i in range(n):add(lp(a,b,i/n),tk(),.55 if up else .4)
    add(b,thud(),.45)
water(c['when'],c['brain'],.075,150,900,1.4);add(c['when'],whoosh(.6,200,4200),.5)
for i in range(12):add(c['when']+.2+.16*i,whoosh(.22,500,4200),.20,W1(.8))
dial(c['when']+.5,c['alk']+.35,14);add(c['swing'],whoosh(1.2,150,1800),.4);add(c['alk'],shimmer(1.),.06);add(c['alk'],slam(.6),.4)
# up to the brain
add(c['brain']-.1,whoosh(1.0,180,4200),.7);water(c['brain'],c['sens'],.08,180,1300,3.4);add(c['sens']-.15,thud(),.4)
pulses(c['sens'],c['list'],c['sens']-.02);add(c['sens']+.1,snap(),.4);add(c['tells']-.05,whoosh(.5,200,2400,0),.35)
water(c['list'],c['bless'],.05,200,1000,1.5)
for i in range(16):add(c['list']+.06+.09*i,plip(),.36,W1());add(c['list']+.10+.09*i,tk(),.24,.2)
add(c['less'],whoosh(.6,120,1800,0),.45);add(c['less']+.45,plip(),.25)
pulses(c['bless'],c['then'],c['bless']-.02,1.25,.22,.17)
add(c['then']+.02,cloth(.35),.4);add(c['then']+.33,thud(),.45);add(c['then']+.3,hiss(1.25),.075);pulses(c['then'],c['op'],c['bless']-.02,1.25,.10,.08)
# theatre
add(c['op'],clunk(),.4)
for i in range(4):add(c['op']+.25+.36*i,cloth(.22),.32,(-.3,.3)[i%2])
add(c['perf']+.62,tk(),.4);add(c['perf']+.10,snap(),.8);add(c['perf']+.11,plip(),.5)
add(c['aft']+.05,cloth(.4),.25);add(c['aft']+.15,breath(.5),.15);add(c['aft']+.62,breath(.35,0),.07)
# drip
add(c['drip']+.02,paper(.18),.6);add(c['drip']+.05,thud(),.4);xx(c['drip']+.44)
for t0,g in((c['drip']+.35,.35),(c['drip']+.95,.6),(c['fluid']-.22,.8),(c['salt']-.16,.8),(c['pot']-.16,.8),(c['pot']+.40,.6)):add(t0+.40,rev(plip(),.4,.4),g,-.2)
for k in('fluid','salt','pot'):add(c[k],snap(),.7,.3);add(c[k]+.06,thud(),.35,.3)
for i in range(6):add(c['salt']+.28+.03*i,tk(),.25,-.2)
water(c['bic'],c['time'],.075,180,1200,1.8);add(c['bic'],whoosh(.5,200,3000),.4);dial(c['bic']+.1,c['norm']+.45,12)
for i in range(12):add(c['bic']+.15+.13*i,plip(),.22,W1())
pulses(c['time'],c['green'],c['time']-.02,1.25,.45,.42);add(c['time']+.18,snap(),.7)
# green
water(c['green'],c['back'],.07,130,800,1.2);add(c['green'],squelch(.5),.5)
for i in range(14):add(c['green']+.2+.2*i,bub(),.30,W1())
add(c['diff'],creak(.5),.4);add(c['diff']+.3,thud(),.6);add(c['emer'],slam(.8),.8);add(c['emer']+.5,slam(.6),.45)
# result, wash, ready
add(c['back']-.02,paper(.3),.8);add(c['back']+.24,thud(),.4)
for i in range(3):add(c['back']+.30+.17*i,snap(),.7,.3)
tapon(c['wash'],D,.9);rub(c['wash']+.05,c['this']);add(c['this']+.02,clunk(),1.);add(c['this']+.06,slam(.5),.4);add(c['this']+.1,cloth(.35),.35);add(c['nob']+.3,breath(.7,0),.18);add(D-.40,clunk(),.4);rub(D-.40,D-.05)
M='/home/claude/px/vid/sleepybreath/';done(M+'mix.wav',((c['musc'],c['five']+.95+6.4),(c['when'],c['brain']),(c['list'],c['bless']),(c['bic'],c['time']),(c['green'],c['back'])))
subprocess.run(['ffmpeg','-v','error','-y','-i',M+'mix.wav','-af','aresample=192000,alimiter=limit=0.72:attack=2:release=60:level=false,aresample=48000','-ar','48000',M+'m2.wav'],check=True);import os;os.replace(M+'m2.wav',M+'mix.wav')
