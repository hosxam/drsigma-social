import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('twodates','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;LOOP=D-.42
for k in('which','counts','eggs','wrong','now','tiny','babies','later2','lscan','does','dubai','wins','write','next','isnt','shes','was'):cut(c[k])
cut(LOOP)
def nz(d,l,h):t=T(d);return bp(rng.standard_normal(len(t)),l,h)
def flap(t,g=.5,p=0.):add(t,nz(.16,500,5200)*np.hanning(int(.16*sr)),g,p)                      # paper through the air
def slap(t,g=1.,p=0.):add(t,rev(thud(),.3,.15),g,p);add(t,snap(),g*.9,p);x=T(.07);add(t,nz(.07,900,5000)*np.exp(-x*60),g*.7,p)
def stampy(t,g=1.):add(t-.10,whoosh(.12,300,2200),.35*g);add(t,thud(),1.1*g);add(t+.01,snap(),.7*g);add(t+.05,nz(.1,300,1500)*np.exp(-T(.1)*40),.4*g)
def pages(a,b,r0,r1,g=.34):                                # sheets running past a thumb
    t=a
    while t<b:
        u=(t-a)/(b-a);r=r0+(r1-r0)*math.sin(math.pi*min(1,u*1.05)) if 1 else r1;x=T(.035);add(t,nz(.035,1200,6500)*np.exp(-x*95),g*rng.uniform(.6,1),rng.uniform(-.4,.4));t+=1/max(6,r)
import math
def tickk(t,g=.3,p=0.):x=T(.03);add(t,nz(.03,2200,7000)*np.exp(-x*190),g,p)
def bub(t,g=.06,p=0.):add(t,drop(300+rng.random()*420),g,p)
def squish(t,g=.3,p=0.):x=T(.22);add(t,nz(.22,180,1100)*np.exp(-x*16),g,p);add(t+.02,drop(220),g*.35,p)
def fluid(a,b,g=.16):x=T(b-a);add(a,nz(b-a,110,620)*np.minimum(1,np.minimum(x*5,(b-a-x)*5))*(.7+.3*np.sin(2*np.pi*.9*x)),g)
def hum(a,b,g=.05):x=T(b-a);add(a,nz(b-a,90,260)*np.minimum(1,np.minimum(x*6,(b-a-x)*6)),g)                          # scanner fan
def fast(a,b,g=.09):                                       # small quick heart, about 165 a minute
    for t in np.arange(a,b,60/165):add(t,thud(),g,-.1);add(t+.10,thud(),g*.5,-.1)
def crossout(t,g=1.):
    for d in(0,.10):add(t+d,whoosh(.14,900,6000),.4*g);add(t+d+.05,snap(),.75*g)
def zip_(a,b,g=.4,r=60):                                   # steel tape: dry ticks and a rasp
    x=T(b-a);add(a,nz(b-a,1500,6000)*(.55+.45*np.sign(np.sin(2*np.pi*r*x)))*np.minimum(1,np.minimum(x*30,(b-a-x)*30)),g)
def scratch(a,d,g=.34):x=T(d);add(a,nz(d,1800,6500)*(.35+.65*np.abs(np.sin(2*np.pi*6.5*x)))*np.minimum(1,np.minimum(x,d-x)*20),g)
def clank(t,g=.7,p=0.):x=T(.22);n=rng.standard_normal(len(x));add(t,bp(n,900,3400)*np.exp(-x*55)+.5*bp(n,2600,6000)*np.exp(-x*24)+np.sin(2*np.pi*(170*x-200*x*x))*np.exp(-x*34)*.6,g,p)
def breathh(t,d=.8,g=.16):add(t,breath(d),g)
# the table: calendar lands, stamp, print slides over it, stamp
flap(.0,.6);slap(.14,1.0);[tickk(.5+i*.24,.10,.6) for i in range(5)];stampy(c['thirty']+.12)
x=T(.3);add(c['scan'],nz(.3,700,4200)*np.hanning(len(x)),.6,.4);slap(c['scan']+.28,.6,.2);stampy(c['t26']+.12)
add(c['which']+.05,whoosh(.2,300,1800),.2,-.5);add(c['which']+.42,whoosh(.2,300,1800),.25,.5);breathh(c['which']+.4,.6,.14)
# the long calendar
pages(c['counts']+.05,c['last']-.12,14,44);add(c['last']-.10,rev(thud()),.7);scratch(c['last']-.1,.22,.45)
a=c['trusts']+.25;b=c['later']+.12
for i in range(14):tickk(a+(b-a)*(i+.5)/14,.34 if i%7 else .5,-.6+.09*i)
for i in(0,1):add(a+(b-a)*(i+1)/2,snap(),.4,.6)
add(c['later']-.05,whoosh(.28,400,3000),.3,.3);bub(c['later']+.22,.25)
# the egg that waits
fluid(c['eggs'],c['wrong']);[bub(c['eggs']+.1+i*.13,.05,rng.uniform(-.6,.6)) for i in range(15)]
for i in range(4):add(c['eggs']+.35+i*.42,snap(),.26,-.5);tickk(c['eggs']+.36+i*.42,.4,-.5)
z=c['late'];add(z-.12,whoosh(.14,200,1500),.3);squish(z,.95);add(z,rev(drop(180)),.7);add(z+.03,whoosh(.5,250,2400),.4,.3);[bub(z+.05+i*.035,.12,rng.uniform(-.2,.7)) for i in range(12)];squish(z+.52,.4,.5)
# four weeks too early
a=c['wrong'];add(a+.05,whoosh(.36,300,2600),.32);[tickk(a+.07+i*.09,.45,-.4) for i in range(4)];slap(a+.42,.5);crossout(a+.45,.8);add(a+.55,snap(),.4,.6)
# back to June
pages(c['now']+.08,c['at11']+.04,14,46);add(c['at11']+.04,rev(thud()),.75);flap(c['at11']+.10,.45,.4);slap(c['at11']+.26,.55,.3)
# the womb and the scan
fluid(c['tiny'],c['meas']+.2,.20);[bub(c['tiny']+.1+i*.12,.05,rng.uniform(-.6,.6)) for i in range(9)];fast(c['tiny']+.1,c['babies']-.05)
add(c['meas'],whoosh(.36,400,4200),.4);hum(c['meas']+.2,c['babies'],.16);add(c['head']+.05,key(),.8,-.5);add(c['head']+.06,snap(),.5,-.5)
a=c['head']+.12;b=c['bott']+.10;[tickk(a+(b-a)*i/12,.22,-.5+i/12) for i in range(13)];add(b,key(),.8,.5);add(b+.01,snap(),.6,.5);add(b+.03,drop(620),.18,.5)
# three babies, one length
fluid(c['babies'],c['lscan'],.10);a=c['babies']
for i in range(3):[squish(a+.1+j*.42+i*.05,.16,(i-1)*.4) for j in range(4)]
for i in range(3):add(c['so1']+i*.05,whoosh(.2,900,5000),.22,(i-1)*.4);add(c['so1']+.18+i*.05,snap(),.42,(i-1)*.4);slap(c['age']-.32+i*.08,.36,(i-1)*.4)
add(c['later2']+.05,whoosh(.35,150,1500),.3);x=T(.75);add(c['big'],nz(.75,90,520)*(.6+.4*np.sin(2*np.pi*17*x))*np.hanning(len(x)),1.1);squish(c['big']+.7,.5);add(c['small'],snap(),.4);add(c['small']+.05,drop(700),.2)
# late scan
hum(c['lscan'],c['does'],.18)
for i in range(3):add(c['lscan']+.2+i*.92,whoosh(.5,180,1500,i%2),.24)
for i in range(18):tickk(c['lscan']+.15+i*.145,.10,rng.uniform(-.5,.5))
add(c['lscan']+.45,whoosh(.15,600,4000),.25,-.5);add(c['lscan']+.62,key(),.7,-.5);add(c['nota']-.05,whoosh(.15,600,4000),.25,.5);crossout(c['nota']+.08,.7)
# is it always right?
breathh(c['does']+.2,.8,.16);add(c['does']+.05,nz(2.6,250,900)*np.hanning(int(2.6*sr)),.05);slap(c['every']-.15,.7);crossout(c['few']+.02,1.05)
# steel tape over the city
add(c['dubai'],nz(3.6,150,700)*np.hanning(int(3.6*sr)),.10);a=c['dubai'];zip_(a+.12,a+.42,.32);clank(a+.42,.35);add(c['change']+.02,whoosh(.2,500,3500,0),.3);clank(c['change']+.22,.5)
zip_(c['ten']-.42,c['ten']+.02,.36);clank(c['ten']+.05,.6);add(c['ten']+.06,drop(780),.22)
zip_(c['hers']+.16,c['four']+.20,.55,85);clank(c['four']+.21,.9);add(c['four']+.23,rev(thud()),1.0)
# the scan lands
flap(c['wins']+.04,.6);slap(c['wins']+.22,1.1);crossout(c['wins']+.36,.9)
scratch(c['write']+.05,.57,.46);add(c['write']+.62,snap(),.3);add(c['write']+.7,whoosh(.2,500,3000),.2)
add(c['leave']-.06,whoosh(.18,300,1800),.3);add(c['leave']+.12,thud(),.45);clank(c['alone'],1.0);add(c['alone']+.01,rev(thud()),.8)
for i in range(3):t=c['next']+.12+i*.20;add(t,whoosh(.18,400,3200),.26,.4);add(t+.18,snap(),.5,-.4+i*.4);add(c['timed']+i*.12+.04,key(),.75,-.4+i*.4);add(c['timed']+i*.12+.06,drop(640+i*60),.15,-.4+i*.4)
add(c['next']+.3,nz(.1,2000,6000)*np.exp(-T(.1)*40),.2)
breathh(c['isnt']+.15,.5,.12);crossout(c['not30'],.8);breathh(c['shes']+.25,.8,.18);add(c['shes']+.05,drop(560),.16)
x=T(.6);add(c['was']+.12,nz(.6,600,3800)*np.hanning(len(x)),.45,-.4);slap(c['was']+.72,.5)
flap(LOOP+.04,.6);add(LOOP+.05,whoosh(.4,300,3200),.35)
done('/home/claude/px/vid/twodates/mix.wav',((c['eggs'],c['wrong']),(c['tiny'],c['meas']+.2),(c['babies'],c['lscan'])))
