import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('cdiff','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;lp=lambda a,b,k:a+(b-a)*k
_wh=whoosh
def whoosh(d=.4,l=300,h=3500,up=1):
    if h>1300:return _wh(d,l,h,up)
    t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def squelch(f=260,d=.14):t=T(d);return (np.sin(2*np.pi*(f*t+900*t*t))*.6+bp(rng.standard_normal(len(t)),250,1500)*.7)*np.exp(-t*26)*np.minimum(1,t*300)
def pops(a,b,n,g=.10,f0=500,f1=1500):
    for i in range(n):add(a+(b-a)*i/n+rng.uniform(0,.03),drop(rng.uniform(f0,f1)),g*rng.uniform(.5,1),rng.uniform(-.8,.8))
def crackle(a,b,n,g=.16):
    for i in range(n):add(a+(b-a)*i/n+rng.uniform(0,.03),snap(),g*rng.uniform(.4,1),rng.uniform(-.7,.7))
def crunch(g=.6):
    t=T(.4);n=rng.standard_normal(len(t));return bp(n,180,2400)*np.exp(-t*11)*(1+.8*np.sign(np.sin(2*np.pi*31*t)))*.8
def burst():t=T(.8);n=rng.standard_normal(len(t));return bp(n,90,900)*np.exp(-t*6)*1.1+bp(n,2000,8000)*np.exp(-t*14)*.6+np.sin(2*np.pi*(95*t-45*t*t))*np.exp(-t*8)*.8
def crowdbed(a,b,g=.05,rate=17):
    for i in range(int((b-a)*rate)):add(a+i/rate+rng.uniform(0,.04),squelch(rng.uniform(170,420),.10),g*rng.uniform(.4,1.2),rng.uniform(-.8,.8))
for k in('go','crowd','one','then','spore','empty','wake','multi','spray','weep','yellow','one2','stop','give','wash','alco','job','wrong'):cut(c[k])
cut(c['gut']+.42);z=lp(c['works'],c['wash'],.30);cut(z)
# hook
add(0,whoosh(.24,500,4000),.35);add(.20,burst(),.75);add(.20,thud(),.6);add(.22,crunch(),.35);pops(.28,1.0,26,.16);crackle(.25,.9,14,.15);add(.9,breath(1.6),.05);add(c['how']-.1,whoosh(.5,150,900),.25);add(c['how']+.15,thud(),.35)
for t in(1.4,2.2,3.0):add(t,thud(),.14)
# into the man
add(c['go']+.1,whoosh(.7,250,2600),.28);add(c['go']+.2,squelch(200,.2),.3);add(c['crowd']-.5,whoosh(.5,300,3500),.35)
# crowd
crowdbed(c['crowd']+.1,c['one']-.1,.085);q=c['seat'];add(q+.35,squelch(300,.2),.35);add(q+.7,thud(),.3);add(q+.75,drop(300),.18);add(c['corner']+.2,whoosh(.6,150,900),.2)
# spore asleep
for i in range(4):
    t=c['one']+.15+i*.62
    if t<c['then']-.4:add(t,breath(.55),.085)
add(c['one']+.1,thud(),.3);add(c['asleep']-.05,crunch(),.10)
# the drug
b=c['then']+.55;add(c['then']+.05,whoosh(.5,300,3000),.3);add(b,burst(),.35);pops(b,b+.7,16,.10)
pops(c['chest'],c['gut']-.2,26,.075,700,1600);add(c['chest']+.35,hiss(1.0),.045);add(c['gut']-.02,whoosh(.45,200,2000),.28)
t0=c['gut']+.54;add(t0-.05,whoosh(c['spore']-t0+.15,250,5000),.5);pops(t0,c['spore']-.05,46,.15,350,1400);add(t0,rev(thud()),.5);add(t0,hiss(max(.4,c['spore']-t0)),.05)
# armour: beads ping off a hard coat
for i in range(int((c['empty']-c['spore'])*9)):t=c['spore']+.1+i/9+rng.uniform(0,.05);add(t,snap(),.17*rng.uniform(.5,1),rng.uniform(-.7,.7));add(t+.01,key(),.22,rng.uniform(-.7,.7))
add(c['armour'],thud(),.4);add(c['notice']+.1,breath(.8),.10)
# empty, wake, multiply
add(c['empty']+.05,rev(whoosh(1.3,120,700,0),.9,.7),.30);add(c['empty']+.5,rev(drop(420),.9,.7),.12);add(c['empty']+1.0,rev(drop(360),.9,.7),.09)
Lk=c['multi']-c['wake'];k0=c['wake']+min(.55,Lk*.5);crackle(c['wake']+.1,k0,9,.5);add(k0,crunch(),.75);add(k0,thud(),.6);add(k0+.1,squelch(150,.3),.45)
Lm=c['spray']-c['multi'];st=min(.30,Lm/6.2)
for g in range(6):
    for j in range(min(2**max(0,g-1),7)):add(c['multi']+.02+g*st+j*.022,squelch(240+30*g+20*j,.12),.30/(1+.22*j),rng.uniform(-.6,.6))
# poison
for t in np.arange(c['spray']+.1,c['weep']-.1,.21):add(t,bp(rng.standard_normal(5200),1400,7000)*np.exp(-np.arange(5200)/sr*26),.10,rng.uniform(-.5,.5));add(t+.05,squelch(210,.1),.10,rng.uniform(-.5,.5))
add(c['spray']+.5,hiss(c['weep']-c['spray']-.6),.05);add(c['ta'],thud(),.35,-.2);add(c['tb'],thud(),.35,.2)
# weeping
pops(c['weep'],c['yellow'],30,.13,380,900);add(c['weep'],bp(rng.standard_normal(int((c['yellow']-c['weep'])*sr)),250,1100)*np.linspace(.2,1,int((c['yellow']-c['weep'])*sr)),.10)
for i in range(13):add(c['yellow']+.05+i*max(.06,(c['side']-c['yellow'])*.85/13),squelch(330-9*i,.11),.22,rng.uniform(-.6,.6))
add(c['side'],snap(),.6);add(c['side'],thud(),.3)
# pots
for i,t in enumerate((c['one2']+.05,c['one2']+.45,c['three']+.02)):add(t,whoosh(.22,300,2500),.2);add(t+.22,thud(),.55 if i<2 else .8,-.4+.4*i);add(t+.24,squelch(180,.25),.28,-.4+.4*i)
for i in range(int((c['test']-c['one2'])*5)):add(c['one2']+.1+i*.2,key(),.32,.1)
for d in(0,.16):
    add(c['three']+.22+d,whoosh(.16,900,6000),.45);add(c['three']+.28+d,snap(),.8);add(c['stop']+.38+d,whoosh(.16,900,6000),.45);add(c['stop']+.44+d,snap(),.8);add(c['wont']+.05+d,whoosh(.16,900,6000),.45);add(c['wont']+.11+d,snap(),.8)
add(c['test'],thud(),.4);add(c['stop']+.05,crunch(),.10)
# second drug
add(c['give']+.05,whoosh(.45,300,3000),.3);add(c['give']+.5,squelch(200,.2),.35);pops(c['give']+.5,z,12,.10,600,1100);add(z,whoosh(max(.4,c['wash']-z),250,4500),.42);pops(z+.05,c['wash']-.1,20,.15,300,900)
# tap, foam, gel
d=c['alco']-c['wash'];n=int(d*sr);w=bp(rng.standard_normal(n),500,5200);tt=np.arange(n)/sr;add(c['wash'],w*np.minimum(1,np.minimum(tt*8,(d-tt)*8)),.13)
for i in range(int(d*3)):add(c['wash']+.1+i*.35,bp(rng.standard_normal(9600),900,4000)*np.sin(np.pi*np.arange(9600)/9600)**2,.18,-.3 if i%2 else .3)
pops(c['wash']+.3,c['alco'],14,.09,500,1300)
add(c['alco']+.15,snap(),.7);add(c['alco']+.2,squelch(420,.25),.45);add(c['alco']+.45,squelch(200,.3),.25);add(c['wont']+.5,breath(.6),.09)
# end
add(c['job']+.1,breath(.8),.16);add(c['wrong']+.1,squelch(250),.2);crowdbed(c['wrong'],c['emptied'],.07);e=c['emptied']-.05;add(e,burst(),.45);add(e,whoosh(.5,250,4500),.45);pops(e,e+.5,28,.15)
add(e+.7,rev(whoosh(.9,120,700,0),.9,.7),.2);crowdbed(DUR-.42 if 'DUR' in globals() else D-.42,D-.03,.12,40);add(D-.16,whoosh(.16,500,4000),.25)
done('/home/claude/px/vid/cdiff/mix.wav',((c['crowd'],c['one']),(c['gut']+.45,c['spore']),(c['multi'],c['yellow']),(z,c['alco'])))
