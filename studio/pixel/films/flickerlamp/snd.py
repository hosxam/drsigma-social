import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('flickerlamp','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;U=rng.uniform
for k in('wed','what','think','at82','then','stops','new','blocks','each','starts','bre','eve','or_','say','del_','so','check','help','gl','aid','calm','take','deal'):cut(c[k])
cut(c['but']+.40)
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def room(d,l=80,h=420):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t,d-t)*5)*(.8+.2*np.sin(2*np.pi*.4*t))
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def tock():return rev(nz(.08,500,2600,70)+.6*nz(.08,140,500,45),.25,.2)
def clink():return nz(.18,3200,7800,46)+.35*nz(.18,1500,2600,60)
def bub(f=300):t=T(.09);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*34)*np.minimum(1,t*300)
def card_():return swish(.12,1200,6500)
def flop():return nz(.07,700,4200,60)+.5*nz(.07,160,600,50)
def fizz(d,g=1.):
    """a tired filament: soft crackle that comes and goes"""
    t=T(d);return bp(rng.standard_normal(len(t))*(rng.random(len(t))<.02),1800,6500)*3*(.35+.65*(.5+.5*np.cos(2*np.pi*t/1.3)))*g*np.minimum(1,np.minimum(t,d-t)*6)
def switch():return nz(.03,1600,6000,150)+np.pad(.8*nz(.03,900,4200,130),(int(.03*sr),0))[:int(.03*sr)]
def under(a,b,g=.16):add(a,room(b-a,60,300),g)
def beads(a,b,n,g=.10):
    for i in range(n):add(a+(b-a)*(i+U())/n,nz(.03,1400,5200,120),g*U(.6,1.2),U(-.6,.6))
# Monday
add(0,room(c['what'],150,900),.09);add(.10,swish(.2,400,2600),.45,-.3);add(.27,rev(thud(),.45,.4),1.);add(.27,flop(),1.,-.2)
for i in range(5):add(.55+i*.035,flop(),.32,U(-.4,.5))
# Wednesday
add(c['wed']+.05,swish(.35,900,5200),.45,-.5)
for i in range(5):add(c['cant']+.04+.13*i,card_(),.42,.4-.15*i);add(c['cant']+.34+.13*i,flop(),.62,.3-.15*i)
for i in range(3):add(c['cant']+.85+.14*i,swish(.3,260,1500),.35,-.4+.4*i);add(c['cant']+1.15+.14*i,flop(),.45,-.4+.4*i)
under(c['what'],c['think'],.25);add(c['think']-.5,whoosh(.65,150,2800),.45)
# behind her eyes
under(c['think'],c['then'],.26);add(c['lamp']-.10,switch(),1.,.1);add(c['lamp']-.05,fizz(c['then']-c['lamp']),.10)
for d in(0,.5,.95,1.30):add(c['lights']+d,nz(.09,300,1600,30),.40);add(c['lights']+d+.12,switch(),.35)
add(c['less']-.02,nz(.09,300,1600,30),.4);add(c['less']+.05,switch(),.35)
for i in range(4):add(c['less']+.12+i*.12,tock(),.35)
# the drains
def gulp(a,b):
    for t in np.arange(a,b,.22):add(t,swish(.18,140,700),.30,-.3)
gulp(c['then'],c['new'])
for t in np.arange(c['then']+.15,c['stops']-.4,.75):add(t,breath(.6),.26);add(t+.25,nz(.2,300,900,9),.14)
for i in range(8):add(c['then']+.3+i*.15,bub(U(180,360)),.12,U(-.4,.4))
s0=c['stops'];add(s0,bp(rng.standard_normal(int(.42*sr)),700,4200)*np.linspace(1,0,int(.42*sr)),.35)
for i in range(3):add(s0+.52+i*.27,drop(420+60*i),.45,.05);add(s0+.53+i*.27,clink(),.22)
add(c['new']+.05,swish(.35,300,2400),.35);add(c['new']+.45,rev(thud(),.4,.35),.8);add(c['new']+.46,tock(),.6);add(c['blad'],swish(.2,400,2200),.35,.3)
under(c['blocks'],c['each'],.30);beads(c['blocks'],c['each'],34,.17)
for i in range(5):add(c['blocks']+.30+i*.13,tock(),.6,-.6+.3*i);add(c['blocks']+.31+i*.13,nz(.06,200,900,50),.6,-.6+.3*i)
under(c['each'],c['bre'],.26)
for i in range(3):add(c['each']+.14+.10*i,switch(),.7,-.5+.5*i);add(c['each']+.16+.10*i,thud(),.35,-.5+.5*i)
gulp(c['each']+.4,c['starts']);add(c['each']+.4,whoosh(1.0,90,1400,0),.35);add(c['each'],fizz(c['bre']-c['each']),.32)
for i in range(3):add(c['starts']+.05+.22*i,swish(.4,260,1400),.30,.3);add(c['starts']+.62+.22*i,flop(),.45,.3)
# breakfast, evening
add(c['bre'],room(c['eve']-c['bre'],200,1400),.11);add(c['bre']+.15,clink(),.5,.2);add(c['bre']+.7,clink(),.3,-.2)
add(c['eve'],room(c['but']+.4-c['eve'],90,500),.18);add(c['eve'],fizz(c['but']+.4-c['eve']),.22)
for t in np.arange(c['bre']+.1,c['or_'],.5):add(t,nz(.03,1800,5200,140),.16,.6)
add(c['isnt']+.1,whoosh(.4,200,1500),.30,-.4)
add(c['that']-.18,swish(.3,300,1600),.35);add(c['that']+.3,breath(1.0),.12)
add(c['her']-.10,tock(),.5)
for d in(.02,.18):add(c['but']+d-.02,whoosh(.16,900,6000),.42);add(c['but']+d+.05,snap(),.85)
# slow line, jagged line
a=c['but']+.45;d=c['off']-a-.1;t_=T(d);add(a,bp(rng.standard_normal(len(t_)),1800,5200)*(.5+.5*np.sin(2*np.pi*7*t_)**2)*np.minimum(1,np.minimum(t_,d-t_)*8),.14)
for i in range(6):add(a+d*(i+.4)/6,switch(),.45*(1-.09*i),-.6+.24*i)
z=c['sud'];w=(c['del_']-z-.25)
for i,u in enumerate((.10,.34,.46,.58,.70,.84,1.)):add(z-.10+w*u-.08,swish(.14,500 if i%2 else 200,3600 if i%2 else 1500),.45,.2);add(z-.10+w*u,switch(),.6,.2)
add(c['del_']+.05,rev(thud(),.8,.5),.75);under(c['del_'],c['so'],.24);add(c['del_'],fizz(c['so']-c['del_']),.26);add(c['until'],breath(1.1),.14)
# hospital
add(c['so'],room(c['check']-c['so'],200,1300),.12);add(c['so']+.05,swish(.5,250,1600),.30)
for t in np.arange(c['so']+.3,c['check'],.31):add(t,nz(.06,200,1100,60),.28,.5)
add(c['find']+.2,nz(.3,1800,5200,8),.22,.4)
under(c['check'],c['help'],.18)
add(c['ox']-.06,switch(),.8,-.4);add(c['su']-.04,tock(),.7,.4);add(c['fl']-.04,drop(460),.6,-.4);add(c['fl']+.25,drop(500),.3,-.4);add(c['ta']-.06,nz(.12,1800,6000,24),.6,.4)
for k in('ox','su','fl','ta'):add(c[k]+.06,snap(),.7);add(c[k]+.12,key(),.8)
# helping the lamp
under(c['help'],c['gl'],.22);add(c['help'],fizz(c['gl']-c['help']),.24);add(c['help']+.4,switch(),.5)
add(c['gl']+.08,swish(.3,500,2600),.3);add(c['gl']+.40,clink(),.75);add(c['gl']+.42,tock(),.4)
add(c['aid']+.08,swish(.4,300,2200),.3,.4);add(c['aid']+.50,tock(),.7,.4)
for i in range(2):add(c['aid']+.55+i*.12,nz(.12,900,4200,18),.25,.5)
add(c['calm'],room(c['take']-c['calm'],80,360),.22);add(c['calm']+.15,switch(),.6,.4);add(c['fac']+.1,swish(.35,200,1100),.28,-.4);add(c['fac']+.45,nz(.09,160,700,34),.45,-.2);add(c['fac']+.5,breath(.8),.14)
for i in range(12):add(c['take']+.08+i*.055,key(),.7,-.4+.07*i)
under(c['take'],c['deal'],.2)
for i in range(3):add(c['take']+.3+.14*i,flop(),.4,.3)
# the cards again
add(c['deal'],room(D-c['deal'],150,900),.09)
for i in range(5):add(c['deal']+.03+.13*i,card_(),.5,-.2+.1*i);add(c['deal']+.30+.13*i,flop(),.65,.3)
add(D-.36,swish(.3,400,2400),.35,-.3)
done('/home/claude/px/vid/flickerlamp/mix.wav',((c['blocks'],c['each']),))
