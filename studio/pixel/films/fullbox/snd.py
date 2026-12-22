import sys,math;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('fullbox','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;LOOP=D-.52
for k in('head','what','skull','bone','grow','first','push','feels','spare','night','breath','co','more','vom','up','stress','look','new','urg','no','bef','five','dont','ask'):cut(c[k])
cut(c['but']+.55);cut(LOOP)
nz=lambda d:rng.standard_normal(int(d*sr))
def env(d,a=6,b=6):k=np.arange(int(d*sr))/sr;return np.minimum(1,np.minimum(k*a,(d-k)*b))
def cloth(t,d=.3,g=.3,p=0.):add(t,bp(nz(d),600,4200)*np.hanning(int(d*sr)),g,p)
def beat(t,g=.2):add(t,thud(),g);add(t+.17,thud(),g*.55)
def flap(t,g=.5,p=0.):add(t,snap(),g,p);add(t+.03,bp(nz(.05),900,6000)*np.hanning(int(.05*sr)),g*.5,p);add(t+.05,key(),g*.6,p)
def bub(t,g=.05,p=0.):add(t,drop(340+rng.random()*420),g,p)
def rush(a,b,g=.3,l=180,h=1500):
    d=b-a;x=bp(nz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*5,(d-k)*6))*(.7+.3*np.sin(2*np.pi*1.7*k)),g)
def creak(t,d=.4,g=.3,p=0.):
    """bone and wood under load: a dry stick-slip crackle"""
    n=int(d*sr);x=np.zeros(n);q=0
    while q<n-400:
        x[q:q+400]+=rng.uniform(.4,1)*rng.standard_normal(400)*np.exp(-np.arange(400)/60.);q+=int(sr*rng.uniform(.008,.03))
    add(t,bp(x,300,2600),g,p)
def rumble(a,b,g0,g1,l=38,h=130):
    d=b-a;x=bp(nz(d),l,h);k=np.linspace(0,1,len(x));add(a,x*(g0+(g1-g0)*k**1.5)*np.minimum(1,np.minimum(np.arange(len(x))/sr*8,(d-np.arange(len(x))/sr)*14)),1.)
# hook: the flap falls, she shoots up
flap(.04,.95);add(.10,thud(),.5);cloth(.14,.40,.62);add(.36,breath(.40),.42);add(.46,thud(),.55);creak(.40,.3,.25)
for i in range(int((c['what']-.55)/.645)+1):beat(.58+i*.645,.42)
# the night runs back
a,b=c['what'],c['skull']
for i in range(13):t=a+.12+(b-a-.22)*(i/13);flap(t,.42,rng.uniform(-.3,.3))
add(a+.05,rev(whoosh(1.,200,2400),.3,.3),.30)
# into the skull
add(c['skull']+.08,whoosh(.55,250,2600),.42);creak(c['skull']+.2,.35,.30);z=c['skull']+1.16;add(z,thud(),.95);add(z,snap(),.7);add(z+.03,rev(thud(),.6,.4),.35)
for k,g in(('brain',.35),('blood',.35),('water',.35)):add(c[k]-.02,snap(),g);
beat(c['blood']+.02,.35);[bub(c['water']+.04+j*.07,.07,rng.uniform(-.4,.4)) for j in range(9)]
for t in np.arange(math.ceil(c['bone']*3.1)/3.1,c['grow']-.1,1/3.1):add(t,thud(),.42);creak(t,.12,.22,rng.uniform(-.4,.4))
# the thing
rumble(c['grow'],c['first']+.3,.10,.34);creak(c['grow']+.3,.9,.22);[bub(c['grow']+.3+j*.13,.045) for j in range(8)]
[bub(c['first']+.1+j*.09,.05,rng.uniform(-.5,.5)) for j in range(14)];rush(c['push'],c['feels'],.26,300,2600);[bub(c['push']+.05+j*.085,.085,rng.uniform(-.5,.5)) for j in range(16)]
[add(c['feels']+.15+i*.23,bp(nz(.10),2600,6200)*np.hanning(int(.10*sr)),.035,.5) for i in range(4)]
rumble(c['spare'],c['night'],.20,.62);add(c['out']+.12,thud(),.95);add(c['out']+.12,snap(),.6);creak(c['out']+.14,.45,.42);[bub(c['spare']+.05+j*.1*(1+.1*j),.06) for j in range(6)]
# night
cloth(c['night']+.42,.6,.45);add(c['night']+1.0,thud(),.40);[add(t,key(),.20,.4) for t in np.arange(c['night']+.1,c['co'],.5)]
rush(c['night'],c['drains'],.24,200,1500);rush(c['drains'],c['breath'],.13,120,600);[bub(c['drains']+.2+j*.22,.05) for j in range(7)]
add(c['breath']+.05,breath(.55),.30);add(c['breath']+.72,bp(nz(.65),220,1100)*np.hanning(int(.65*sr)),.16)
[bub(c['co']+.1+j*.10,.06,rng.uniform(-.6,.6)) for j in range(15)];rush(c['co'],c['more'],.20,150,1000)
for t in np.arange(c['co']+.1,c['more']-.1,.8):beat(t,.34)
add(c['opens']+.14,whoosh(1.2,120,1700),.45);creak(c['opens']+.3,.8,.20);rumble(c['opens'],c['more'],.15,.4)
# full
rumble(c['more'],c['vom'],.40,1.15);[beat(t,.42+.10*i) for i,t in enumerate(np.arange(math.ceil(c['more']*1.25)/1.25,c['vom']-.15,.8))]
for i,t in enumerate(np.arange(c['more']+.3,c['vom']-.2,.42)):creak(t,.25,.18+.045*i,rng.uniform(-.5,.5))
add(c['peak']+.35,thud(),1.0);add(c['peak']+.35,rev(thud(),.7,.5),.4)
# morning
z=c['vom'];cloth(z+.03,.3,.35);add(z+.18,bp(nz(.42),180,900)*np.hanning(int(.42*sr)),.42);add(z+.70,bp(nz(.40),180,800)*np.hanning(int(.40*sr)),.34);add(z+.62,thud(),.25);add(z+1.08,breath(.3),.18)
cloth(c['up']+.05,.5,.40);add(c['up']+.5,thud(),.28);add(c['ease']-.02,bp(nz(.8),200,1300)*np.linspace(1,0,int(.8*sr))**1.4,.24);add(c['ease']-.10,snap(),.35)
add(c['stress']+.32,snap(),.5)
for d in(0,.16):add(c['but']-.02+d,whoosh(.16,900,6000),.45);add(c['but']+.04+d,snap(),.8)
z=c['but']+.55;add(z,whoosh(.6,300,2600),.26);creak(z+.2,.7,.18);add(z+.6,thud(),.5)
add(c['look'],snap(),.6);add(c['look']+.03,whoosh(.25,700,5000),.25);add(c['if_'],whoosh(.25,500,4000),.25);add(c['clear'],thud(),.7);add(c['clear'],snap(),.5)
for k in('new','worst','with_'):t=c[k]+(.08 if k=='new' else 0);add(t,snap(),.6,-.3);add(t+.03,key(),.5,-.3)
[beat(t,.24) for t in np.arange(c['new']+.1,c['urg']-.1,.645)]
# scanner: the knocking of the magnet
def magnet(a,b,g=.24,r=11):
    d=b-a;k=np.arange(int(d*sr))/sr;add(a,bp(nz(d),220,900)*(np.sin(2*np.pi*r*k)>.2)*env(d,14,14),g)
add(c['urg']+.03,servo(.8),.08);magnet(c['urg']+.45,c['no']-.02);magnet(c['bef']+.02,c['five']-.05,.2,8);add(c['urg']+1.0,snap(),.45);add(c['bef']+.03,snap(),.4)
z=c['no'];add(z+.34,whoosh(.22,800,5000),.3);add(z+.42,snap(),.75);add(z+.58,snap(),.75);add(z+.44,thud(),.35)
flap(c['five']+.04,.9);[beat(t,.36) for t in np.arange(c['five']+.12,c['dont']-.1,.645)]
[add(c['dont']+.1+i*.25,bp(nz(.10),2600,6200)*np.hanning(int(.10*sr)),.03,-.5) for i in range(4)];cloth(c['dont']+.05,.4,.15)
a,b=c['ask'],LOOP
for i in range(12):t=a+.12+(b-a-.27)*(i/12);flap(t,.40,rng.uniform(-.3,.3))
add(LOOP+.02,breath(.45),.14)
done('/home/claude/px/vid/fullbox/mix.wav',((c['skull'],c['night']),(c['co'],c['vom']),(c['but']+.55,c['look'])))
