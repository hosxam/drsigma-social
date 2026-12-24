import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('soapbubbles','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;lp=lambda a,b,k:a+(b-a)*k
def slam(g=1.):t=T(.4);n=rng.standard_normal(len(t));return g*(np.sin(2*np.pi*(120*t-90*t*t))*np.exp(-t*16)+bp(n,150,1500)*np.exp(-t*26)*.8)
def paper(d=.25):t=T(d);n=rng.standard_normal(len(t));return bp(n,1800,8500)*np.exp(-t*13)*(1+.7*np.sign(np.sin(2*np.pi*43*t)))*.5
def tk():t=T(.03);return bp(rng.standard_normal(len(t)),2200,5200)*np.exp(-t*170)
def cloth(d=.3):t=T(d);return bp(rng.standard_normal(len(t)),350,2600)*np.sin(np.pi*t/d)**2
def squelch(d=.35):t=T(d);n=rng.standard_normal(len(t));return bp(n,180,900)*np.exp(-t*9)*(.6+.4*np.sin(2*np.pi*(24*t-18*t*t)))+np.sin(2*np.pi*(260*t-330*t*t))*np.exp(-t*16)*.4
def bub():t=T(.07);f=float(rng.uniform(500,1000));return np.sin(2*np.pi*(f*t+3500*t*t))*np.exp(-t*45)*np.minimum(1,t*600)
def plip():return drop(float(rng.uniform(420,760)))
def grunt(d=.36):
    """a small newborn grunt: rough pulse train through a half-shut throat, breath after it"""
    t=T(d);f=345-70*(t/d)+14*np.sin(2*np.pi*31*t);ph=np.cumsum(f)/sr;s=2*(ph%1)-1;s=s*(1+.5*rng.standard_normal(len(t)))+.4*rng.standard_normal(len(t));q=bp(s,650,1150)*1.+bp(s,2300,3000)*.5+bp(s,280,480)*.6;return q*np.minimum(1,t*70)*np.exp(-((t/d)**2)*2.2)*np.minimum(1,(d-t)*14)
def water(a,b,g=.05,l=300,h=1600,wob=2.2):
    d=b-a;n=int(d*sr);q=np.arange(n)/sr;e=np.minimum(1,np.minimum(q,d-q)*6);add(a,bp(rng.standard_normal(n),l,h)*e*(.65+.35*np.sin(2*np.pi*wob*q+1.5*np.sin(q*5))),g)
def strain(a,b,g):
    d=b-a;n=int(d*sr);q=np.arange(n)/sr;k=q/d;ph=np.cumsum(2*np.pi*(38+26*k))/sr;add(a,bp(np.sign(np.sin(ph))*.6+rng.standard_normal(n)*.5,90,700)*k**1.3*np.minimum(1,(d-q)*30),g)
def peel(d=.3):                       # sticky tape made of water
    t=T(d);n=rng.standard_normal(len(t));cr=(rng.random(len(t))<.004).astype(float);return bp(np.convolve(cr,np.exp(-np.arange(400)/60.))[:len(t)]*n,900,5200)*2.2*np.sin(np.pi*t/d)+squelch(d)*.35
def beads(a,b,n,g=.13):
    for i in range(n):add(lp(a,b,(i+rng.random())/n),[plip,bub][i%2](),g*rng.uniform(.6,1.2),float(rng.uniform(-.6,.6)))
for k in F.CUTS:cut(c[k] if isinstance(k,str) else k)
def G_(t,g=.62):add(t,rev(grunt(),.25,.2),g);add(t,whoosh(.35,300,2600,0),.18*g)
# hook and grunts
water(0,c['her'],.010,120,480,.4);add(0,breath(.28),.30)
for t0 in(.28,1.62):G_(t0,.66 if t0<1 else .46);add(t0+.95,breath(.3),.16)
for i in range(2):G_(c['grunts']+.28+1.02*i,.52)
add(c['what']+.25,whoosh(.4,300,3000),.4);add(c['what']+.6,tk(),.5);add(c['her']-.35,whoosh(.55,200,5200),.55)
# bubbles
water(c['her'],c['fin'],.05,260,1500,1.9);beads(c['her']+.05,c['every'],16,.14);beads(c['every'],c['tug'],12,.15)
add(c['tug'],squelch(.4),.5)
for i in range(7):add(c['tug']+.35+.04*i,thud(),.16,float(rng.uniform(-.6,.6)))
strain(c['tug']+.3,c['snap']+.02,.62);s=c['snap']+.14;add(s-.12,whoosh(.16,400,5000,0),.4);add(s,snap(),1.);add(s,rev(squelch(.35),.4,.3),.9);add(s,slam(.7),.7);beads(s+.05,s+.6,6,.12)
# finished lung, soap
add(c['fin']+.1,rev(breath(.9),.4,.3),.42);add(c['fin']+1.0,breath(.5,0),.2);water(c['makes'],c['but'],.045,300,1700,2.4);beads(c['makes']+.1,c['breaks']+.3,30,.15)
for i in range(8):add(c['breaks']+.04*i+.08,bub(),.32,float(rng.uniform(-.6,.6)))
add(c['breaks']+.1,rev(squelch(.4),.3,.3),.45);add(c['stay']+.25,rev(plip(),.5,.5),.7);add(c['stay']+.28,thud(),.4)
# weeks
for i in range(8):add(lp(c['but']+.5,c['w34']+.7,i/7),tk(),.42)
water(c['but']+.6,c['before'],.08,250,1500,5.);beads(c['w34'],c['before'],8,.12);add(c['w34']+.2,thud(),.4);add(c['before']+.02,whoosh(.42,250,3000,0),.55);add(c['before']+.42,slam(.6),.6);add(c['before']+.5,squelch(.3),.4)
# collapse and peel
water(c['out'],c['bril'],.045,250,1500,2.);add(c['out']+.1,breath(1.5,0),.34)
for j in range(7):t0=c['coll']-.15+.77*(.75*j/9+.20);add(t0,snap(),.5,float(rng.uniform(-.5,.5)));add(t0,squelch(.18),.5)
strain(c['inn']+.1,c['peel'],.6);add(c['inn']+.1,breath(1.1),.30)
for j in range(6):add(c['peel']-.05+j*.12,peel(.22),.55,float(rng.uniform(-.5,.5)))
# throat, pressure
add(c['half']-.4,whoosh(.5,250,4500),.5);add(c['half']+.1,breath(.8),.30);add(c['half']+.4,squelch(.5),.32);add(c['against'],rev(grunt(.9),.3,.25),.42)
d=c['keeps']-c['against'];t=T(d);add(c['against'],bp(rng.standard_normal(len(t)),900,3600)*np.minimum(1,np.minimum(t*8,(d-t)*8)),.10)
strain(c['keeps']+.1,c['sound']-.05,.45);water(c['keeps'],c['sound'],.05,250,1400,3.);d=c['sound']-c['keeps'];t=T(d);add(c['keeps'],bp(rng.standard_normal(len(t)),1500,5200)*np.minimum(1,np.minimum(t*6,(d-t)*6)),.06)
G_(c['sound']+.10,.72);add(c['cry'],paper(.16),.5);add(c['cry']+.05,thud(),.4)
for z in(0,.16):add(c['crying']+z-.04,whoosh(.16,900,6000),.5);add(c['crying']+z+.05,snap(),1.);add(c['crying']+z+.05,slam(.6),.6)
G_(c['hold']+.35,.5);add(c['hold']+.02,whoosh(.35,300,3000),.35);strain(c['hold']+.1,c['take']-.1,.30)
# take over
add(c['take']+.05,cloth(.5),.6);add(c['take']+.60,tk(),.7);add(c['take']+.62,thud(),.4);d=c['needs']-c['take']-.62;t=T(d);add(c['take']+.62,bp(rng.standard_normal(len(t)),500,2600)*np.minimum(1,np.minimum(t*3,(d-t)*4)),.10)
for j in range(5):t0=c['cpap']+.2+j*.19;add(t0,rev(bub(),.3,.4),.55,float(rng.uniform(-.5,.5)));add(t0-.05,peel(.15),.3)
water(c['cpap'],c['needs'],.045,300,1700,2.)
add(c['needs']+.15,cloth(.6),.3);add(c['surf2']-.05,squelch(.25),.4);beads(c['surf2'],c['into'],16,.2);water(c['surf2'],c['quest'],.06,300,1900,3.);beads(c['into'],c['quest'],18,.17);add(c['into']+.45,rev(plip(),.5,.5),.6)
# calm
water(c['quest'],F.LOOP,.010,120,480,.4);add(c['quest']+.05,rev(breath(.9),.4,.3),.34);add(c['quest']+1.0,breath(.8,0),.24);add(c['quest']+.4,bub(),.4);add(c['can']-.1,cloth(.5),.42);add(c['can']+.3,thud(),.25);add(F.LOOP,whoosh(.34,500,6000),.35);add(F.LOOP+.1,breath(.3),.28)
M='/home/claude/px/vid/soapbubbles/';done(M+'mix.wav',((c['every'],c['fin']),(c['makes'],c['but']),(c['out'],c['bril'])))
subprocess.run(['ffmpeg','-v','error','-y','-i',M+'mix.wav','-af','aresample=192000,alimiter=limit=0.72:attack=2:release=60:level=false,aresample=48000','-ar','48000',M+'m2.wav'],check=True);import os;os.replace(M+'m2.wav',M+'mix.wav')
