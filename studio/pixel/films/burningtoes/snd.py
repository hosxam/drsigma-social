import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('burningtoes','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;U=rng.uniform
for k in('why','preg','three','cough','night','blame','one','follow','toe','long','many','r0','they','now','doc','vit','four','small'):cut(c[k])
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def room(d,l=80,h=420):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t,d-t)*5)*(.8+.2*np.sin(2*np.pi*.4*t))
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def tock():return rev(nz(.08,500,2600,70)+.6*nz(.08,140,500,45),.25,.2)
def clink():return nz(.18,3200,7800,46)+.35*nz(.18,1500,2600,60)
def bub(f=300):t=T(.09);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*34)*np.minimum(1,t*300)
def page():return swish(.16,900,5200)
def pat():return rev(nz(.12,120,900,38)+.5*nz(.12,1200,4200,90),.3,.25)      # bare skin on tile
def sizzle(d):t=T(d);n=rng.standard_normal(len(t));cr=(rng.random(len(t))<.0016)*rng.uniform(.4,1.6,len(t));cr=np.convolve(cr,np.exp(-np.arange(500)/70.),'full')[:len(t)];return (bp(n,3000,9000)*.35+bp(n,2000,7000)*cr*1.6)*np.minimum(1,np.minimum(t*8,(d-t)*5))
def beads(a,b,n,g=.10):
    for i in range(n):add(a+(b-a)*(i+U())/n,nz(.03,1400,5200,120),g*U(.6,1.2),U(-.6,.6))
def under(a,b,g=.16):add(a,room(b-a,60,300),g)
def sand(d):t=T(d);return bp(rng.standard_normal(len(t)),1800,6500)*(.6+.4*np.sin(2*np.pi*2.2*t))*np.minimum(1,np.minimum(t,d-t)*6)
def rattle(n=4,g=.4):
    for i in range(n):yield i*.055,g*(1-i/(n+1))
# hook
add(0,room(c['preg'],120,700),.09)
add(.05,swish(.28,300,1600),.25);add(.31,pat(),1.1,-.2);add(.33,pat(),.9,.2);add(.33,sizzle(1.3),.55);add(.42,whoosh(.3,300,3500),.35);add(.62,breath(.4),.30);add(1.22,swish(.2,300,1500),.2);add(1.36,sizzle(.4),.4);add(1.42,whoosh(.22,300,3000),.22)
add(c['why']+.25,swish(.3,250,1400),.35);add(c['why']+.3,sizzle(c['preg']-c['why']-.4),.26);add(c['burn']+.3,swish(.25,250,1500),.3)
add(c['preg'],room(c['three']-c['preg'],120,700),.09);add(c['preg']+.3,breath(.6),.12)
# blister
a,b=c['three'],c['cough']
for i in range(21):t=a+.12+i*(b-a-.9)/21;add(t,snap(),.42*U(.8,1.1),-.5+i%7*.16);add(t+.015,clink(),.12)
# lungs
under(c['cough'],c['night'],.2);add(c['cough']+.05,rev(nz(.14,250,1300,22),.4,.4),.35);add(c['cough']+.42,rev(nz(.12,250,1300,26),.4,.4),.14)
for i in range(8):add(c['cough']+.35+i*.07,nz(.05,1800,5000,70),.12,U(-.5,.5))
# night
add(c['night'],room(c['blame']-c['night'],100,600),.10);add(c['night']+.5,sizzle(c['blame']-c['night']-.55),.42)
add(c['like']-.12,sand(c['blame']-c['like']+.1),.34);add(c['like'],whoosh(.5,300,4200),.35);add(c['like']+.02,pat(),.5)
# is it the TB
add(c['blame']+.05,tock(),.7);x=c['look']-.32
for d in(0,.16):add(x+d-.02,whoosh(.14,900,6000),.42);add(x+.05+d,snap(),.8)
p=c['look']+.29;add(c['look']+.04,swish(.26,900,2600),.3);add(p,rev(thud(),.45,.4),1.0);add(p,tock(),1.);add(p+.11,tock(),.4);add(p+.18,tock(),.2)
# dissolving
under(c['one'],c['follow'],.24)
t_=T(c['kill']-c['one']);add(c['one']+.1,bp(rng.standard_normal(len(t_)),2500,8500)*np.minimum(1,np.minimum(t_*3,(t_[-1]-t_)*4)),.13)
for i in range(22):add(c['one']+.2+i*.075+U(0,.04),bub(U(260,760)),.20*U(.6,1.),U(-.5,.5))
for i in range(9):
    h=c['kill']+.25+.13*i;add(h-.1,swish(.12,900,4200),.2,U(-.5,.5));add(h,snap(),.6,U(-.5,.5));add(h+.06,rev(nz(.10,300,1800,40),.3,.3),.45,U(-.5,.5))
# grab and lock
add(c['also']+.05,whoosh(.45,200,2200),.32)
for i in range(4):add(c['grab']+i*.085,nz(.05,900,3600,70),.65)
add(c['grab']+.34,rev(thud(),.35,.35),.85);add(c['grab']+.34,snap(),.8)
for i in range(18):add(c['also']+.15+U(0,1.9),snap(),.18,U(-.8,.8))
add(c['lock']-.12,swish(.12,1200,5200),.3);add(c['lock'],clink(),1.1);add(c['lock']+.01,rev(tock(),.4,.4),1.1);add(c['lock']+.07,clink(),.6);add(c['lock']+.02,thud(),.6)
# riding down the nerve
under(c['follow'],c['toe'],.25);d=c['toe']-c['back'];add(c['follow']+.1,whoosh(c['back']-c['follow'],150,1400),.25);add(c['back'],whoosh(d*1.02,150,3600),.55)
for i in range(26):k=(i/26)**.8;add(c['back']+k*(d-.2),key(),.55,-.4+.8*k)
add(c['toe']-.32,tock(),.6)
# lamps close
under(c['toe'],c['long'],.24);beads(c['toe']+.05,c['short'],22,.26)
for i in range(4):add(c['toe']+.1+i*.25,bub(U(280,480)),.16,U(-.5,.5))
def die(t,g=1.,p=0.):
    for d in(0,.05,.09,.17):add(t+d,nz(.03,1800,6500,120),.5*g,p)
    add(t+.22,rev(nz(.09,180,900,45),.3,.3),.6*g,p)
die(c['short']+.15,.9,.3);die(c['short']+.45,.9,.1);die(c['short']+.80,.9,-.1)
under(c['long'],c['many'],.24)
for i in range(17):add(c['long']+.3+i*.1,nz(.05,500,2600,70),.55*(1-i/40),(-.4,.4)[i%2])
add(c['long']+.2,whoosh(1.4,90,1800,0),.32);add(c['feet'],whoosh(.45,200,2600),.35);add(c['feet']+.1,sizzle(.8),.40)
# jars
add(c['many'],room(c['r0']-c['many'],120,700),.09)
for i in range(3):add(c['many']+.08+i*.10,clink(),.55,-.5+.5*i);add(c['many']+.08+i*.10,tock(),.45,-.5+.5*i)
beads(c['many']+.3,c['some'],10,.10);beads(c['some'],c['some']+.45,26,.36);add(c['some'],whoosh(.4,200,2400,0),.3)
# seven groups
for i in range(7):t=c[f'r{i}'];add(t,page(),.45,(-.35,.35)[i%2]);add(t+.05,tock(),.75,(-.35,.35)[i%2]);add(t+.05,snap(),.45,(-.35,.35)[i%2])
add(c['r1']+.12,drop(420),.22);add(c['r4']+.12,clink(),.5);add(c['r5']+.12,clink(),.35);add(c['r6']+.14,tock(),.5)
# day one
for d,p in((.34,-.3),(.56,.3)):add(c['they']+d-.2,swish(.2,900,2600),.22,p);add(c['they']+d,rev(thud(),.4,.35),.9,p);add(c['they']+d,tock(),.9,p)
add(c['they']+.45,whoosh(.5,300,3000),.2);beads(c['they']+.35,c['they']+.9,16,.24);add(c['day'],page(),.5,.5);add(c['day']+.1,tock(),.7,.5)
# and now
add(c['now']+.15,breath(.45),.14);add(c['quit']+.02,tock(),.7)
for d in(0,.16):add(c['x']-.02+d,whoosh(.14,900,6000),.42);add(c['x']+.05+d,snap(),.85)
add(c['x']+.25,rev(thud(),.6,.45),.6)
add(c['doc'],room(c['vit']-c['doc'],150,900),.09);add(c['doc']+.18,swish(.16,500,2600),.35);add(c['doc']+.3,tock(),.45);add(c['doc']+.4,sizzle(.5),.18)
# back in
under(c['vit'],c['four'],.24);add(c['vit'],whoosh(1.05,150,3600),.45)
for i in range(22):add(c['vit']+.1+i*.041,nz(.045,1200,5200,80),.5*U(.8,1.1),(-.4,.4)[i%2])
beads(c['vit']+.05,c['four'],30,.28)
# four and one
for i in range(4):t=c['four']+.25+i*.13;add(t-.12,swish(.12,900,2600),.2);add(t,tock(),.95,(-.4,.4)[i%2]);add(t,thud(),.45)
under(c['four'],c['small'],.2)
add(c['small']+.05,swish(.3,500,2000),.26);add(c['small']+.33,tock(),.6);beads(c['toes'],c['toes']+.8,30,.36)
for i in range(8):add(c['toes']+.1+i*.07,bub(U(280,560)),.16,U(-.4,.4))
add(c['toes']+.3,breath(.8),.14);add(F.LOOP+.05,swish(.4,250,1300),.28)
add(c['small'],room(D-c['small'],120,700),.09)
done('/home/claude/px/vid/burningtoes/mix.wav',((c['one'],c['follow']),))
