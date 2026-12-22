import sndlib as L;L.load('battery','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
for k in('why','two','swal','walls','leak','cook','aorta','xray','look','wait','out','hrs','over','way','dead'):cut(c[k])
def clink(g=1.,d=.22):t=T(d);return g*(sum(np.sin(2*np.pi*f*t+f)*np.exp(-t*k) for f,k in((3170,26),(4730,34),(6890,46),(2210,30)))*.22+bp(rng.standard_normal(len(t)),2500,9000)*np.exp(-t*150)*.9)
def squelch(d=.35):t=T(d);n=rng.standard_normal(len(t));return bp(n,220,1100)*np.abs(np.sin(2*np.pi*(9+7*t/d)*t))*np.sin(np.pi*t/d)
def fizz(d,r=70):
    n=int(d*sr);o=np.zeros(n)
    for i in range(int(d*r)):
        j=rng.integers(0,max(1,n-900));o[j:j+800]+=bp(rng.standard_normal(800),1500+rng.integers(0,2500),7500)*np.exp(-np.arange(800)/sr*300)*rng.uniform(.3,1)
    return o*np.minimum(1,np.minimum(np.arange(n),n-np.arange(n))/sr*8)
def buzz(d):t=T(d);return (bp(np.sign(np.sin(2*np.pi*100*t)),200,1800)*.35+bp(rng.standard_normal(len(t)),2500,8000)*.25*(rng.random(len(t)//480+1)>.55).repeat(480)[:len(t)])*np.minimum(1,np.minimum(t,d-t)*8)
def zip_(d=.12):t=T(d);return bp(rng.standard_normal(len(t)),2200,9000)*np.exp(-t*34)*(1+np.sign(np.sin(2*np.pi*90*t)))
def tick(t,g=.34,p=.3):add(t,key(),g,p);add(t+.012,snap(),g*.25,p)
def throb(t,g=.3,p=0.):add(t,thud(),g,p);add(t+.16,thud(),g*.55,p)
def splash(t,g=.4):add(t,bp(rng.standard_normal(9600),300,3000)*np.exp(-np.arange(9600)/sr*30),g)
# hook : drop, bounce, spin down, grab
add(0,whoosh(.18,600,4000,0),.25);add(.16,clink(),.8);add(.16,thud(),.35);add(.40,clink(),.5);add(.55,clink(),.36)
t=.62;g=.13
while t<1.28:add(t,clink(1,.07),.20*(1.35-t)+.03,-.1);t+=g;g=max(.028,g*.88)
add(.80,whoosh(.4,300,1800),.30,.4);add(1.18,thud(),.55);add(1.20,squelch(.12),.25);add(1.30,whoosh(.35,300,2400,0),.28,.4)
# burning
add(c['why']+.1,rev(whoosh(1.0,200,1500),.8,.5),.28);add(c['why']+.1,fizz(c['two']-c['why']-.1,90),.30)
for t in np.arange(c['why']+.3,c['two']-.2,.62):throb(t,.36)
for i in range(7):add(c['why']+.35+i*.29,zip_(),.12,rng.uniform(-.4,.4))
add(c['two']+.05,whoosh(.35,300,1600),.2);add(c['two']+.2,thud(),.3)
for d in(.35,1.6):add(c['two']+d,shimmer(.4),.10)
# swallow
add(c['swal']+.12,squelch(.35),.55);add(c['swal']+.18,drop(260),.22);add(c['swal']+.35,rev(squelch(.5)),.35);add(c['stop']+.12,thud(),.85);add(c['stop']+.13,rev(clink(),.5,.4),.32)
for t in np.arange(c['stop']+.7,c['walls']-.1,.62):throb(t,.28)
# section
add(c['walls']+.1,rev(squelch(.9)),.5);add(c['walls']+.95,thud(),.7);add(c['walls']+.95,squelch(.2),.4)
for i in range(9):add(c['wet']-.1+i*.13,drop(520+70*(i*5%7)),.09,rng.uniform(-.5,.5))
add(c['circ']+.1,zip_(.5),.18);add(c['circ']+.6,zap(),.50);add(c['circ']+.6,snap(),.8);add(c['circ']+.62,whoosh(.2),.2)
d=c['leak']-c['circ']-.75;add(c['circ']+.7,buzz(d),.10)
for i in range(int(d*5)):add(c['circ']+.75+i/5+rng.uniform(0,.08),zip_(.08),.08,rng.uniform(-.6,.6))
add(c['turns']-.1,rev(fizz(c['leak']-c['turns'],110),.4,.3),.46)
for i in range(14):add(c['turns']+i*.16,drop(300+40*(i*3%8)),.08,-.3)
# macro
add(c['leak']+.05,whoosh(.9,250,1400),.24);add(c['leak']+.02,snap(),.5);add(c['sharp']+.02,snap(),.5)
for k in('leak','sharp'):
    for e in(.42,.58):add(c[k]+e,whoosh(.16,900,6000),.42);add(c[k]+e+.06,snap(),.8)
add(c['leak']+.9,whoosh(.8,250,1400,0),.2)
# cooking
d=c['aorta']-c['cook'];add(c['cook'],rev(fizz(d,170),.4,.3),.52);add(c['cook'],buzz(d),.09)
for i in range(12):add(c['cook']+.1+i*.42,zip_(.1),.09,rng.uniform(-.6,.6))
for t in np.arange(c['cook']+.4,c['wind']-.2,.62):throb(t,.24)
for i in range(int((c['aorta']-c['circ']-.8)*2)):tick(c['circ']+.8+i/2,.18,.5) if not c['leak']<c['circ']+.8+i/2<c['cook'] else None
add(c['wind']-.2,whoosh(.45,300,1800,0),.28,-.4);add(c['wind']+.05,breath(.6),.34,-.4)
for t in np.arange(c['aorta']+.05,c['xray']-.15,.42):throb(t,.55);add(t,whoosh(.32,120,1500),.35)
# x-ray
add(c['xray'],snap(),.8);add(c['xray']+.02,bp(np.sign(np.sin(2*np.pi*100*T(1.5))),250,1200)*np.exp(-T(1.5)*1.4),.10);add(c['xray']+.5,whoosh(1.0,300,1500),.16)
add(c['look']+.05,snap(),.6);add(c['rings']+.0,whoosh(.28,700,4500),.28,.4);add(c['rings']+.28,snap(),.7,.4);add(c['rings']+.32,whoosh(.28,900,5500),.28,.4);add(c['rings']+.6,snap(),.8,.4)
# cards
add(c['wait']+.05,thud(),.4);add(c['vomit']+.02,thud(),.4)
for k,e in(('wait',.62),('vomit',.40)):
    for d in(0,.16):add(c[k]+e+d,whoosh(.16,900,6000),.45);add(c[k]+e+d+.06,snap(),.85)
for t in np.arange(c['wait']+.2,c['out']-.1,.55):throb(t,.24)
# scope, dish
add(c['out']+.02,whoosh(.35,300,2200),.26);add(c['out']+.12,servo(.2),.12);add(c['out']+.36,snap(),.8);add(c['out']+.37,clink(),.35);add(c['out']+.45,squelch(.4),.6)
h=c['hrs'];add(h+.22,rev(clink(1,.5),.7,.6),.9);add(h+.22,thud(),.5);add(h+.40,clink(),.5);add(h+.50,clink(),.25);add(h+.24,snap(),.8);tick(h+.05);tick(h+.13)
# ambulance and honey
d=c['way']-c['over'];t=T(d);add(c['over'],bp(rng.standard_normal(len(t)),60,320)*(1+.3*np.sin(2*np.pi*3*t))*np.minimum(1,np.minimum(t,d-t)*5),.45)
for i in range(6):add(c['over']+.2+i*.55,thud(),.14,rng.uniform(-.5,.5))
add(c['ready']+.35,clink(),.22);add(c['ready']+.5,squelch(.4),.40);add(c['ready']+1.0,whoosh(.4,200,1500),.14);add(c['honey']+.35,squelch(.6),.30);add(c['way'],rev(squelch(1.0)),.42);add(c['way'],fizz(c['dead']-c['way'],45),.30)
add(c['never']+.05,servo(.7),.10);add(c['never']+.1,whoosh(.7,200,1600),.24);add(c['never']+.75,snap(),.6);add(c['never']+.76,thud(),.3)
# close
add(c['dead']+.05,clink(1,.12),.18);add(c['only'],zap(),.34);add(c['only'],buzz(D-c['only']-.2),.12)
for i in range(9):add(c['only']+.12+i*.17,zip_(.1),.18,rng.uniform(-.4,.4))
add(D-.24,clink(),.3);add(D-.24,whoosh(.24,600,4000),.3)
done('/home/claude/px/vid/battery/mix.wav',((c['swal'],c['leak']),(c['cook'],c['xray']),(c['way'],c['dead'])))
