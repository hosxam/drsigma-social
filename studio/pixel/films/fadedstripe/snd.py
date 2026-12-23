import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('fadedstripe','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;U=rng.uniform
for k in F.CUTS:cut(c[k] if isinstance(k,str) else k)
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def room(d,l=80,h=420):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t,d-t)*5)*(.8+.2*np.sin(2*np.pi*.4*t))
def swish(d=.2,l=300,h=1300):l,h=sorted((l,h));t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def tock():return rev(nz(.08,500,2600,70)+.6*nz(.08,140,500,45),.25,.2)
def clink():return nz(.18,3200,7800,46)+.35*nz(.18,1500,2600,60)
def bub(f=300):t=T(.09);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*34)*np.minimum(1,t*300)
def under(a,b,g=.16,l=60,h=300):add(a,room(b-a,l,h),g)
def rustle():return nz(.07,900,4200,48)+.7*nz(.07,250,900,40)
def shakes(a,b,g=.5,p=.15):                     # finger on thumb and sleeve on cloth, five a second
    for n in range(int(np.ceil(a*5)),int(b*5)+1):
        t=n/5
        if a<=t<b:add(t,rustle(),g*U(.8,1.1),p);add(t+.1,nz(.05,1600,6000,80),g*.45*U(.7,1),p-.1)
def pour(d=.4):t=T(d);return bp(rng.standard_normal(len(t)),700,2600)*(.6+.4*np.sin(2*np.pi*17*t))*np.sin(np.pi*t/d)
def reach(a,g=1.):
    add(a,swish(.6,300,1700),.45*g,.1);add(a+.58,clink(),.75*g,-.4);add(a+.60,tock(),.4*g,-.4);add(a+.72,swish(.5,400,1800),.32*g,-.1);add(a+.80,pour(.3),.16*g,-.1)
under(0,c['go'],.08);shakes(0,c['reach'],.75);reach(c['reach']);add(c['stops']+.05,rev(thud(),.4,.3),.5)
# down through the brain: slab after slab lifts off
under(c['go'],c['should'],.26,50,240);add(c['go']+.1,whoosh(1.6,120,1500,0),.45)
for i in range(11):
    q=(i+.5)/11;t=c['go']+.22+1.25*q;add(t,nz(.09,600,3400,34),.42,U(-.4,.4));add(t+.01,thud(),.28)
under(c['should'],c['cells'],.16);add(c['dark'],rev(thud(),.5,.4),.8);add(c['each'],tock(),.55,-.6);add(c['each']+.22,tock(),.55,.6)
under(c['cells'],c['him'],.24)
def sparks(a,b,n,g=.16):
    for i in range(n):add(a+(b-a)*(i+U())/n,bub(U(420,760)),g*U(.5,1.),U(-.6,.6))
sparks(c['cells'],c['him'],20,.22);add(c['hold'],nz(.5,300,1800,6),.34)
under(c['him'],c['dying'],.18)
for i in range(46):t=c['him']+.35+(c['pale']+.1-c['him'])*(i/46)**.9;add(t,nz(.03,1200,5200,130),.34*U(.5,1),U(-.5,.7))
add(c['him']+.3,whoosh(1.4,90,1600,0),.36);add(c['pale'],rev(thud(),.5,.4),.7)
under(c['dying'],c['wo'],.24)
for i in range(4):add(c['dying']+.1+i*.28,nz(.3,160,1000,11),.6,(-.5,.5,-.3,.4)[i]);add(c['dying']+.16+i*.28,bub(300-40*i),.25)
under(c['wo'],c['slow'],.2);sparks(c['wo'],c['slow'],4,.2);under(c['slow'],c['circ'],.07);add(c['slow'],swish(1.0,140,600),.42)
# the circuits: quiet, then a dull knock five times a second
def knocks(a,b,f):
    for n in range(int(np.ceil(a*5)),int(b*5)+1):
        t=n/5;g=f(t)
        if a<=t<b and g>.04:add(t,thud(),.62*g);add(t,nz(.05,300,1300,60),.42*g)
under(c['circ'],c['slip'],.12);add(c['circ']+.1,swish(.7,900,3000),.2);under(c['slip'],c['five'],.24);knocks(c['slip']+.1,c['five'],lambda t:min(1,(t-c['slip'])/.6))
under(c['five'],c['thumb'],.18);knocks(c['five'],c['thumb'],lambda t:.9);shakes(c['five'],c['thumb'],.45)
under(c['thumb'],c['then'],.08);shakes(c['thumb'],c['then'],1.05)
under(c['then'],c['but'],.16);knocks(c['then'],c['but'],lambda t:.9*max(0,1-(t-c['then'])/2.4));reach(c['then']+.12,.8);add(c['then']+.2,whoosh(1.1,200,3000),.38)
under(c['but'],c['cup'],.07);shakes(c['but'],c['cup'],.6);add(c['plenty'],swish(.14,900,4200),.4);add(c['plenty']+.1,tock(),.5)
def crossed(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.42);add(t+.08+d,snap(),.85)
crossed(c['arent']+.12)
# her cup rattles while she holds it
under(c['cup'],c['ask'],.08)
for n in range(int(c['cup']*12.4)+1,int(c['ask']*12.4)):
    t=n/12.4;g=1. if t<c['think'] else .6;add(t,nz(.05,2600,7000,90),.42*g*U(.6,1),-.2)
    if n%4==0:add(t+.03,drop(620),.30*g,U(-.4,.2));add(t,pour(.14),.12*g)
# tapping
under(c['ask'],c['wri'],.07);add(c['ask'],swish(.5,300,1500),.38)
def tapsnd(LL,a,b,g=1.):
    for t0,p,m in LL:
        t=t0+p
        if a<=t<b:add(t,nz(.05,500,2600,85),(.35+.75*m)*g);add(t,thud(),(.10+.32*m)*g);add(t0+.02,swish(min(.3,p*.6),500,2400),.16*m*g)
tapsnd(F.HIS,c['ask'],c['wri']);tapsnd(F.HIS,c['that'],c['no'],1.2);under(c['that'],c['no'],.10)
under(c['wri'],c['that'],.06)
t=c['wri'];k=0
while t<c['that']:q=((t-c['wri'])/.68)%1;add(t,nz(.07,1800,6500,30),(.50-.28*q)*U(.8,1),.1);t+=.085-.03*q
under(c['no'],c['some'],.07);tapsnd(F.OK,c['no'],c['some']);add(c['dont'],swish(.14,900,4200),.4);crossed(c['dont']+.62)
under(c['some'],c['lapc'],.14,60,260);add(c['some']+.4,breath(.9),.13)
under(c['lapc'],c['tapc'],.07);shakes(c['lapc'],c['tapc']-.5,.6);add(c['lapc']+.3,whoosh(1.2,90,1500,0),.3)
under(c['tapc'],D-.02,.07);tapsnd(F.LAST,c['tapc'],F.END,1.1);shakes(F.END,D,.75)
done('/home/claude/px/vid/fadedstripe/mix.wav',((c['go'],c['slow']),(c['circ'],c['five'])))
