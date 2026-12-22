import sndlib as L;L.load('deadtenants','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;E1=c['walls']+.72;DV=D-.42
for k in('so','two','back','one','dug','felt','took','because','allergy','cream','neck','again','babies','die','fail','new','month','check','alone','wash','gone',E1,DV+.20):cut(k if isinstance(k,float) else c[k])
def nz(d,l,h):return bp(rng.standard_normal(int(d*sr)),l,h)
def rustle(t,g=.2,d=.4,p=0.):q=T(d);add(t,nz(d,900,5200)*np.sin(np.pi*q/d)*(.5+.5*np.abs(np.sin(2*np.pi*9*q))),g,p)
def out(t,d=.6,g=.12):q=T(d);add(t,nz(d,250,1400)*np.sin(np.pi*q/d)**1.4,g)
def scratch(a,b,f=4.6,g=.30,p=.15):
    """nails on dry skin, down stroke louder"""
    n=int(np.ceil(a*f))
    while n/f<b:
        for o,k in((0,1.),(.5/f,.55)):
            d=.42/f;q=T(d);add(n/f+o,nz(d,1500,7500)*np.sin(np.pi*q/d)**.7*(.55+.45*np.sign(np.sin(2*np.pi*170*q+2*np.sin(60*q)))),g*k*(.8+.4*rng.random()),p)
        n+=1
def ticks(a,b,rate=22,g=.12,p=0.):
    """tiny claws"""
    t=a
    while t<b:add(t,key(),g*(.5+.9*rng.random()),p+rng.uniform(-.25,.25));t+=(.5+rng.random())/rate
def crunch(a,b,rate=9,g=.22):
    t=a
    while t<b:d=.05+.04*rng.random();add(t,nz(d,500,3200)*np.exp(-T(d)*45),g*(.6+.7*rng.random()),rng.uniform(-.2,.5));t+=(.5+rng.random())/rate
def bell(a,b,g=.13):
    """mechanical alarm: clapper on a small gong, one dull pitch"""
    d=b-a
    if d<=0:return
    q=T(d);s=np.zeros(len(q));i=0.
    m=T(.12);h=(np.sin(2*np.pi*1730*m)+.6*np.sin(2*np.pi*2890*m)+.4*np.sin(2*np.pi*4120*m))*np.exp(-m*34)+.8*nz(.12,1500,6000)*np.exp(-m*160)
    while i<d-.13:j=int(i*sr);s[j:j+len(h)]+=h;i+=1/17.
    add(a,s*np.minimum(1,np.minimum(q*8,(d-q)*8)),g,.1)
def page(t,g=.32):add(t,nz(.16,1200,7000)*np.exp(-T(.16)*18),g,.2);add(t+.05,snap(),g*.6,.2)
def crossout(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+d+.06,snap(),.8)
def bub(t,g=.05,p=0.):add(t,drop(300+rng.random()*420),g,p)
def bubs(a,b,rate,g=.05):
    t=a
    while t<b:bub(t,g*(.6+.8*rng.random()),rng.uniform(-.6,.6));t+=(.5+rng.random())/rate
def hum(a,b,g=.05):d=b-a;q=T(d);add(a,nz(d,90,420)*np.minimum(1,np.minimum(q*4,(d-q)*4)),g)
# the mite falls over
ticks(0,.12,40,.22);add(.08,whoosh(.34,300,3000),.42);add(.46,rev(thud(),.6,.5),1.25);add(.47,nz(.22,300,2200)*np.exp(-T(.22)*20),.7);ticks(.55,1.0,26,.22);hum(0,c['so'],.16)
bell(1.0,c['so']-.02,.05);add(.75,whoosh(.9,160,1500,0),.24)
# two in the morning
for i in range(3):add(c['so']+.1+i*.5,key(),.55,-.4);add(c['so']+.12+i*.5,snap(),.16,-.4)
rustle(c['so']+.2,.14,.6);out(c['so']+.5,.6,.10);scratch(c['two'],c['back']+.12,4.6,.42)
# back in time
add(c['back'],whoosh(1.1,200,3600,0),.34)
for i in range(4):page(c['back']+.08+i*.28,.36)
# one tiny mite
add(c['one']+.10,whoosh(.2,500,4000),.24,-.4);add(c['one']+.28,snap(),.4,-.4);ticks(c['one']+.2,c['dug']-.15,20,.16,-.3);add(c['settled']+.35,key(),.5);add(c['dug']-.28,whoosh(.32,240,3000),.42)
# dig, lay, leave
crunch(c['dug'],c['felt'],11,.34);ticks(c['dug'],c['felt'],16,.10,.3)
for i in range(6):add(c['laid']+.75*(i+1)/6.99,drop(260+20*(i%3)),.34,-.2+.06*i)
for i in range(9):add(c['left']+.05+i*.068,key(),.45,rng.uniform(-.4,.4));add(c['left']+.05+i*.068,nz(.03,300,1200)*np.exp(-T(.03)*90),.3)
hum(c['felt'],c['took'],.10);out(c['felt']+.25,.6,.10)
# weeks, then the guards
for i in range(3):page(c['took']+.08+i*.53,.34)
bubs(c['took']+.2,c['because'],12,.06);add(c['took']+.3,whoosh(1.2,150,1500),.24)
n=c['notice']+.1;add(n,snap(),.7);bell(n,c['because'],.13);crunch(c['because'],c['allergy'],12,.36);ticks(c['because'],c['allergy'],18,.12,.3);crossout(c['because']+.75)
bell(c['allergy'],c['cream']-.05,.115);bubs(c['allergy'],c['cream'],14,.05)
for t in(c['mite'],c['every']):add(t+.1,snap(),.3)
# cream
rustle(c['cream']+.05,.12,.3);d=c['neck']-c['cream']-.5;q=T(d);add(c['cream']+.45,nz(d,200,1300)*np.sin(np.pi*q/d)**.5*(.7+.3*np.sin(2*np.pi*13*q)),.36);add(c['perm'],snap(),.28)
add(c['neck']+.12,whoosh(.9,260,2600,0),.44);add(c['neck']+.15,nz(.8,1200,5000)*np.sin(np.pi*T(.8)/.8),.10)
for i in range(6):page(c['again']+.04+i*.106,.26)
add(c['again']+.62,whoosh(.65,260,2600,0),.40)
rustle(c['babies']+.1,.16,.6);out(c['babies']+.35,.5,.12);out(c['babies']+.95,.5,.09)
# the mites die
a=c['die'];add(a-.05,whoosh(.55,300,2600),.42);bubs(a+.2,c['but'],16,.07);ticks(a,c['dies'],22,.18,.3);add(c['dies']+.02,whoosh(.26,300,2600),.28);add(c['dies']+.30,rev(thud(),.5,.5),1.0);add(c['dies']+.31,nz(.14,300,2000)*np.exp(-T(.14)*28),.5);add(c['dies'],key(),.5);add(c['dies']+.25,key(),.4)
add(c['but'],whoosh(.45,200,1600),.24)
for i in range(4):add(c['but']+.45+i*.09,key(),.4)
bell(c['alarm'],c['until']+.5,.16);add(c['alarm'],snap(),.6)
# shedding
q0=c['until'];dd=c['fail']-q0
crunch(q0+.1,c['fail']-.2,10,.24)
for i in range(16):add(q0+.1+i*dd/17,nz(.12,1800,7500)*np.exp(-T(.12)*24),.20*(1-.03*i),rng.uniform(-.6,.6))
add(q0+.2,whoosh(1.4,160,1500),.26)
for i in range(3):page(q0+.12+i*dd/3.1,.34)
bell(q0+.7,c['three'],.09);bell(c['three']+.02,c['three']+.6,.045)
# not a failure
add(c['fail']+.02,snap(),.5);rustle(c['fail'],.10,.14);scratch(c['fail'],c['new'],2.4,.13);crossout(c['fail']+.62)
crunch(c['new']+.1,c['month']-.1,11,.26);add(c['new']+.1,whoosh(.5,300,2600),.2);scratch(c['month'],c['check'],4.4,.36)
for i in range(4):page(c['month']+.04+i*.27,.26)
add(c['check']+.10,whoosh(.2,500,4000),.28,.4);add(c['check']+.20,snap(),.5,.4);ticks(c['check']+.2,c['alone'],20,.18,.4)
# the whole house
hum(c['alone'],c['wash'],.08);add(c['alone']+.05,thud(),.3);scratch(c['alone']+.1,c['moves'],3.2,.12,-.3)
for i in range(4):add(c['moves']+.32*i,snap(),.55,(-.4,.4,-.3,.4)[i]);add(c['moves']+.32*i+.02,key(),.5);scratch(c['moves']+.32*i+.06,c['moves']+.32*i+.55,5,.13,(-.4,.4,-.3,.4)[i])
add(c['all']+.1,whoosh(1.0,240,2600,0),.46);add(c['all']+.12,rev(thud(),.4,.4),.5)
a,b=c['wash'],c['gone'];d=b-a+.1;q=T(d);add(a,nz(d,180,1500)*(.55+.45*np.sin(2*np.pi*1.6*q))*np.minimum(1,np.minimum(q*8,(d-q)*8)),.40);bubs(a,b,20,.09);[add(a+.25+i*.42,thud(),.42) for i in range(2)]
# the lights go out
hum(c['gone'],E1,.14);add(c['gone']+.3,nz(.9,1500,6500)*np.hanning(int(.9*sr)),.10)
for i in range(11):add(c['gone']+.45+i*.115,snap(),.42-.02*i,rng.uniform(-.6,.6));add(c['gone']+.45+i*.115,key(),.5-.02*i,rng.uniform(-.6,.6))
add(E1-.15,rev(thud(),.7,.6),.5)
scratch(E1,DV,2.7,.20);out(E1+.5,.8,.12);add(DV-.12,whoosh(.36,260,3000),.46);ticks(D-.2,D,36,.2)
done('/home/claude/px/vid/deadtenants/mix.wav',((c['cream'],c['neck']),(c['wash'],c['gone'])))
