import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('unsentorder','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;U=rng.uniform
for k in('follow','cut','move','her','tri','noth','watch','hand','try2','no','then','when','so','called','after','sign','scan','show','power','tell','phys','talk','told','did'):cut(c[k])
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def rm(d,l=100,h=650):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t,d-t)*5)*(.8+.2*np.sin(2*np.pi*.4*t))
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def tock():return rev(nz(.08,500,2600,70)+.6*nz(.08,140,500,45),.25,.2)
def clink():return nz(.18,3200,7800,46)+.35*nz(.18,1500,2600,60)
def pat():return rev(nz(.12,120,900,38)+.5*nz(.12,1200,4200,90),.3,.25)
def film_():t=T(.45);n=rng.standard_normal(len(t));return bp(n,900,5200)*np.exp(-t*9)*(.55+.45*np.sin(2*np.pi*(26-18*t)*t))      # stiff sheet wobbling
def crack(d):t=T(d);n=rng.standard_normal(len(t));cr=(rng.random(len(t))<.0022)*rng.uniform(.4,1.6,len(t));cr=np.convolve(cr,np.exp(-np.arange(400)/60.),'full')[:len(t)];return (bp(n,3000,9000)*.25+bp(n,1800,7000)*cr*1.6)*np.minimum(1,np.minimum(t*10,(d-t)*6))
def hum(d):t=T(d);return bp(rng.standard_normal(len(t)),60,260)*np.minimum(1,np.minimum(t*4,(d-t)*4))
def needle(t,g=1.):add(t-.05,swish(.14,1200,5200),.35*g,.4);add(t+.10,clink(),.7*g,.4);add(t+.10,tock(),1.*g,.4);add(t+.24,clink(),.3*g,.4)
def cloth(t,d=.3,g=.3,p=0.):add(t,swish(d,300,2200),g,p)
def under(a,b,g=.2):add(a,hum(b-a),g)
# hook: the sheet slaps on to the box
add(0,rm(c['follow'],120,700),.09);add(0,swish(.24,700,4200),.5);add(.22,pat(),1.2);add(.23,clink(),.6);add(.25,film_(),.6);add(.34,tock(),.5);add(.72,rev(thud(),.35,.35),.9);add(.73,tock(),.9)
for q in(0,1.2/1.6):
    t=c['leg']+q
    if t<c['which']-.2:cloth(t+.08,.35,.35,-.2);add(t+.15,breath(.4),.18)
for i in(0,1):add(c['which']+.47+i*.12,swish(.22,800,3600),.25,(.3,-.3)[i]);add(c['which']+.72+i*.12,tock(),.45,(.3,-.3)[i])
# along the wire
under(c['follow'],c['move'],.24);add(c['brn'],crack(.4),.25);add(c['spi'],whoosh(.62,150,2800),.45);add(c['ner'],whoosh(.5,200,3400),.42)
for i in range(18):add(c['spi']+.05+i*.075,key(),.55,-.3+.03*i)
add(c['mus']+.12,rev(nz(.16,120,700,24),.3,.3),1.);add(c['mus']+.16,crack(.35),.35);add(c['cut']+.27,tock(),.9,.3);add(c['cut']+.3,swish(.4,900,3800),.18);add(c['but']+.05,whoosh(.8,120,1500),.28)
# a launch that works
under(c['move'],c['tri'],.24);t_=T(c['go']-c['move']-.1);add(c['move']+.1,bp(rng.standard_normal(len(t_)),300,3600)*(t_/t_[-1])**2,.34);add(c['launch'],crack(c['go']-c['launch']),.5);add(c['go'],rev(thud(),.4,.35),1.1);add(c['go'],whoosh(.7,200,5200,0),.6);add(c['go']+.02,snap(),.7)
def sag(t,g=1.):
    """a launch that fails: rises, rattles, drops"""
    q=T(.45);add(t,bp(rng.standard_normal(len(q)),260,2400)*(q/.45)**1.6,.34*g)
    for i in range(7):add(t+.34+i*.055,nz(.04,900,4200,90),.42*g*(1-i*.08),(-.2,.2)[i%2])
    add(t+.62,whoosh(.38,120,1300,0),.40*g);add(t+.92,rev(nz(.12,110,520,34),.3,.3),.8*g)
sag(c['her']+.05);sag(c['fail']+.02);under(c['noth'],c['watch'],.24);sag(c['noth']-.05,.9);sag(c['noth']+.62,.8)
add(c['tri']+.1,breath(.8),.30);cloth(c['tri']+.2,.5,.2)
# the couch
add(c['watch'],rm(c['when']-c['watch'],120,700),.09);cloth(c['lies']+.1,.5,.32);add(c['lies']+.5,pat(),.35);add(c['lies']+.55,breath(.6),.14)
cloth(c['hand']+.2,.6,.38,.3);add(c['hand']+1.0,pat(),.7,.2);add(c['hand']+1.2,clink(),.55,.4);add(c['hand']+1.2,tock(),.6,.4)
add(c['push']+.1,swish(.2,300,1500),.25);add(c['try2']+.02,breath(.5),.28);add(c['no']+.12,tock(),.7);add(c['no']+.12,nz(.10,140,500,45),.6)
cloth(c['then']+.2,.5,.35,.3);add(c['lift']+.15,pat(),.6,.3);cloth(c['lift']+.35,1.0,.42);add(c['ag']+.35,nz(.2,160,900,20),.4,.2)
cloth(c['weak']+.1,.5,.3);add(c['press'],rev(thud(),.35,.35),1.);add(c['press']+.02,pat(),.9);needle(c['press'])
# glass
add(c['when'],rm(c['so']-c['when'],60,300),.18);add(c['when']+.12,whoosh(.5,200,4200),.35);add(c['when']+.15,crack(.6),.4);add(c['when']+.75,nz(.16,120,700,24),.8,.2)
for q in(c['other']-.05,c['other']+.72):add(q,crack(.6),.5);add(q,whoosh(.6,200,3600),.32)
needle(c['other']+.52)
# not faking
add(c['so'],rm(c['called']-c['so'],120,700),.09);add(c['so']+.05,tock(),.7)
for d in(0,.16):add(c['no2']+d,whoosh(.14,900,6000),.42);add(c['no2']+.07+d,snap(),.85)
add(c['no2']+.27,rev(thud(),.6,.45),.6);add(c['she']+.3,breath(.8),.14)
under(c['called'],c['after'],.24)
for i,k in enumerate(('fun','neu','dis')):add(c[k]-.05,swish(.14,500,2600),.3);add(c[k]+.03,rev(thud(),.35,.3),.9);add(c[k]+.03,tock(),.9)
# work-up
add(c['after'],rm(c['show']-c['after'],120,700),.08)
for i in range(3):t=c['after']+.22+i*.24;add(t-.14,swish(.14,900,2600),.22);add(t,tock(),.9,(-.3,.4,-.1)[i]);add(t,(film_,thud,clink)[i](),.6,(-.3,.4,-.1)[i]);add(t+.27,snap(),.5,(-.3,.4,-.1)[i])
needle(c['sign']+.26);add(c['scan']+.05,film_(),.3);add(c['scan']+.3,whoosh(.5,100,1500,0),.3)
add(c['show'],rm(c['told']-c['show'],120,700),.09);add(c['show']+.05,swish(.25,500,2800),.35);add(c['show']+.27,tock(),.4);needle(c['show']+.76,.9);add(c['show']+.95,breath(.5),.2)
cloth(c['power']+.15,.6,.4);add(c['power']+.62,pat(),.7);needle(c['power']+.68,.9)
cloth(c['tell']+.2,.4,.16,.3);cloth(c['name']+.1,.4,.16,.3);add(c['name']+.3,breath(.7),.14)
# first step
cloth(c['phys']+.12,.5,.36);add(c['phys']+.10,clink(),.2,.2);add(c['phys']+.72,pat(),1.1,-.1);add(c['phys']+.72,nz(.14,90,360,26),.8)
add(c['talk']+.4,clink(),.22,.1);cloth(c['talk']+.6,.4,.16,-.3);cloth(c['tt']+.4,.4,.16,.3)
add(c['told'],rm(D-c['told'],120,700),.09);add(c['told']+.06,film_(),.35);add(c['told']+.1,tock(),.4)
add(c['did']+.05,crack(.55),.45);add(c['did']+.05,whoosh(.6,200,4000),.34);cloth(c['did']+.3,.4,.3,-.2);add(c['did']+.62,nz(.14,140,700,28),.5,-.2)
add(F.LOOP+.08,swish(.36,700,3600),.42)
done('/home/claude/px/vid/unsentorder/mix.wav',((c['follow'],c['tri']),(c['noth'],c['watch']),(c['when'],c['so'])))
