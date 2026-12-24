import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('twodoses','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;lp=lambda a,b,k:a+(b-a)*k
def slam(g=1.):t=T(.4);n=rng.standard_normal(len(t));return g*(np.sin(2*np.pi*(120*t-90*t*t))*np.exp(-t*16)+bp(n,150,1500)*np.exp(-t*26)*.8)
def paper(d=.25):t=T(d);n=rng.standard_normal(len(t));return bp(n,1800,8500)*np.exp(-t*13)*(1+.7*np.sign(np.sin(2*np.pi*43*t)))*.5
def tk():t=T(.03);return bp(rng.standard_normal(len(t)),2200,5200)*np.exp(-t*170)
def cloth(d=.3):t=T(d);return bp(rng.standard_normal(len(t)),350,2600)*np.sin(np.pi*t/d)**2
def squelch(d=.35):t=T(d);n=rng.standard_normal(len(t));return bp(n,180,900)*np.exp(-t*9)*(.6+.4*np.sin(2*np.pi*(24*t-18*t*t)))+np.sin(2*np.pi*(260*t-330*t*t))*np.exp(-t*16)*.4
def plip():return drop(float(rng.uniform(420,760)))
def bub():t=T(.07);f=float(rng.uniform(500,1000));return np.sin(2*np.pi*(f*t+3500*t*t))*np.exp(-t*45)*np.minimum(1,t*600)
def water(a,b,g=.05,l=300,h=1600,wob=2.2):
    d=b-a;n=int(d*sr);q=np.arange(n)/sr;e=np.minimum(1,np.minimum(q,d-q)*6);add(a,bp(rng.standard_normal(n),l,h)*e*(.65+.35*np.sin(2*np.pi*wob*q+1.5*np.sin(q*5))),g)
def strain(a,b,g):
    d=b-a;n=int(d*sr);q=np.arange(n)/sr;k=q/d;ph=np.cumsum(2*np.pi*(38+26*k))/sr;add(a,bp(np.sign(np.sin(ph))*.6+rng.standard_normal(n)*.5,90,700)*k**1.3*np.minimum(1,(d-q)*30),g)
def plunge(a,b,g=.3):d=b-a;t=T(d);add(a,bp(rng.standard_normal(len(t)),900,4200)*np.minimum(1,np.minimum(t*6,(d-t)*6))*(.7+.3*np.sin(2*np.pi*11*t)),g)
def needle(t,g=1.):add(t-.18,whoosh(.2,600,6000),.6*g);add(t,snap(),.8*g);add(t,slam(.8),.8*g);add(t+.05,squelch(.25),.5*g)
for k in F.CUTS:cut(c[k] if isinstance(k,str) else k)
def beads(a,b,n,g=.13):
    for i in range(n):add(lp(a,b,(i+rng.random())/n),[plip,bub][i%2](),g*rng.uniform(.6,1.2),float(rng.uniform(-.6,.6)))
needle(.20);plunge(.5,2.6,.10);beads(.55,3.4,20,.15);water(.4,c['who'],.03)
add(c['who'],whoosh(.75,300,4200),.45);beads(c['who']+.05,c['she'],9,.13);add(c['who']+.52,rev(snap(),.4,.4),.6)
# the ward
water(c['she'],c['baby'],.012,120,500,.4);add(c['she']+.2,cloth(.5),.22)
for i in range(4):add(c['she']+.3+i*.55,tk(),.22,.6)
strain(c['con'],c['con']+.75,.42);add(c['con']+.68,thud(),.5);add(c['con']+.75,breath(.8,0),.14)
add(c['baby'],whoosh(.45,250,2600),.4);add(c['baby']+.3,thud(),.35);add(c['baby']+.4,snap(),.4)
for i in range(3):add(c['baby']+.35+i*.45,thud(),.22);add(c['baby']+.49+i*.45,thud(),.14)
add(c['lungs']+.05,whoosh(.4,500,3500),.35);add(c['lungs']+.4,tk(),.6)
water(c['lungs'],c['brain'],.045,250,1500,2.);add(c['wet']+.02,rev(squelch(.6),.4,.3),.5);beads(c['wet'],c['tiny'],14,.12)
for i in range(3):strain(c['stiff']+.02+i*.42*.6,c['stiff']+.2+i*.25,.3)
for z in F.SHO:t0=c['shut']-.35+z*1.6+.14;add(t0,squelch(.2),.5,float(rng.uniform(-.5,.5)));add(t0+.02,snap(),.35)
for i in range(7):add(c['hasnt']+.15+i*.36,bub(),.18-.015*i);add(c['hasnt']+.3+i*.36,squelch(.15),.16)
# brain
add(c['brain'],whoosh(1.1,200,1800),.3);add(c['deep']-.2,rev(shimmer(.6),.5,.4),.12);add(c['deep'],whoosh(.5,300,3000),.35);add(c['patch']+.2,tk(),.7);add(c['patch']+.25,thud(),.35);add(c['thin']-.7,whoosh(.7,300,5000),.35)
add(c['thin']+.5,paper(.3),.5);add(c['thin']+1.05,paper(.35),.55)
q=c['thin']
while q<c['bleed']:add(q,thud(),.22+(.3 if q>c['rough'] else 0));q+=.48
strain(c['rough'],c['bleed']-.1,.6);b=c['bleed']-.1;add(b,rev(squelch(.4),.4,.3),.8);add(b,slam(.7),.6);beads(b,c['so'],5,.16)
# steroid
add(c['so'],whoosh(1.3,250,5200),.6);beads(c['so'],c['cross_'],10,.13);water(c['so'],c['tells'],.05,200,1300,1.7);beads(c['cross_']+.1,c['tells'],16,.17);add(c['tells']+.2,rev(shimmer(.7),.5,.5),.12);add(c['tells']+.35,whoosh(.8,200,2600),.4);beads(c['tells'],c['make'],10,.12)
water(c['make'],c['ves'],.07,300,1900,3.)
for n in range(7):t0=c['make']+.46+n*.15;add(t0,rev(bub(),.3,.4),.45,-.4+.13*n);add(t0,squelch(.2),.25);add(t0+.05,breath(.3),.08)
beads(c['make'],c['ves'],26,.12);add(c['drain']-.1,whoosh(.6,250,1500,0),.4)
for i in range(16):add(c['ves']+.35+i*.075,[squelch(.12),thud()][i%2],.22,float(rng.uniform(-.6,.6)))
add(c['strong']+.35,slam(.6),.6);add(c['strong']+.55,thud(),.35)
# two doses
for t0 in(c['two']+.05,c['apart']+.42):add(t0,whoosh(.24,500,5000),.4);add(t0+.22,slam(.7),.7);add(t0+.24,tk(),.6)
add(c['apart'],whoosh(.7,250,3000),.4)
for i in range(12):add(c['apart']+i*.055,tk(),.35)
strain(c['ifw']+.1,c['ifw']+.65,.32);strain(c['ifw']+1.25,c['ifw']+1.75,.28)
for t0 in(c['ifw']+.05,c['inf']):add(t0,paper(.14),.35)
for t0 in(c['ifw']+.80,c['inf']+.57):add(t0,snap(),.7);add(t0+.05,tk(),.6)
water(c['drug'],c['late'],.06,120,700,.8);beads(c['drug'],c['slow']+.3,14,.14);add(c['slow']-.45,whoosh(.4,300,3000),.45);add(c['slow'],cloth(.4),.4);add(c['slow']+.05,squelch(.5),.4);strain(c['drug'],c['slow'],.35)
add(c['buy'],thud(),.4)
for i in range(9):add(c['buy']+.08+i*.115,tk(),.42)
# too late? no
add(c['late']+.05,paper(.16),.45);add(c['late']+.05,thud(),.4)
for d in(0,.16):add(c['no']+d-.04,whoosh(.16,900,6000),.5);add(c['no']+.05+d,snap(),1.);add(c['no']+.05+d,slam(.6),.6)
for i in range(6):t0=c['late']+.62+i*.42;add(t0,rev(bub(),.3,.4),.42);add(t0,squelch(.18),.24)
beads(c['late'],c['btw'],14,.10)
add(c['btw']+.05,whoosh(.2,400,4000),.35);add(c['btw']+.2,thud(),.4)
for i in range(10):add(c['btw']+.25+i*.05,tk(),.38)
add(c['dont']+.02,whoosh(.25,500,5500),.5);add(c['dont']+.24,slam(.7),.65);beads(c['dont']+.3,c['need'],4,.2)
h=(c['he']-c['need'])/2;needle(c['need']+.05,.85);needle(c['need']+h+.05,.95)
for j in(0,1):add(c['need']+j*h+.22,snap(),.6);beads(c['need']+j*h+.2,c['need']+j*h+h,6,.14)
f=c['first'];water(c['he'],F.LOOP,.02,150,700,.5);add(c['he']+.1,cloth(.4),.25);add(f-.02,rev(breath(.55),.4,.3),.62);add(f+.62,breath(.62,0),.42);add(F.LOOP,whoosh(.34,500,6000),.4)
M='/home/claude/px/vid/twodoses/';done(M+'mix.wav',((c['wet'],c['brain']),(c['thin'],c['so']),(c['so'],c['ves'])))
subprocess.run(['ffmpeg','-v','error','-y','-i',M+'mix.wav','-af','aresample=192000,alimiter=limit=0.72:attack=2:release=60:level=false,aresample=48000','-ar','48000',M+'m2.wav'],check=True);import os;os.replace(M+'m2.wav',M+'mix.wav')
