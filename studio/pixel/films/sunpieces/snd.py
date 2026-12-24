import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('sunpieces','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;U=rng.uniform;END=c['fuel']+.85
for k in('days','how','some','most','so','fire','spread','joints','kid','lung','lupus','only','look','sore','mouth','stop','test','urine','sun','hcq','fewer','longer','lit','own'):cut(c[k])
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def room(d,l=80,h=420):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t,d-t)*5)*(.8+.2*np.sin(2*np.pi*.4*t))
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def sea(d,ph=0.):t=T(d);w=.35+.65*np.clip(np.sin(2*np.pi*.42*t+ph),0,1)**1.5;return (bp(rng.standard_normal(len(t)),250,1500)+.5*bp(rng.standard_normal(len(t)),1500,5200)*w)*w*np.minimum(1,np.minimum(t*6,(d-t)*6))
def tick():return nz(.04,2200,6500,170)+.5*nz(.04,600,1500,120)
def bub(f=300):t=T(.09);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*34)*np.minimum(1,t*300)
def squelch(d=.18):t=T(d);return bp(rng.standard_normal(len(t)),180,1100)*(.5+.5*np.sin(2*np.pi*38*t*(1+t*3)))*np.sin(np.pi*t/d)**1.5
def creak(d=.4,dens=.045):
    t=T(d);o=np.zeros(len(t));x=0
    while x<d-.03:
        i=int(x*sr);g=nz(.025,700,3600,170);n=min(len(g),len(o)-i);o[i:i+n]+=g[:n]*U(.5,1);x+=dens*(1-.5*x/d)
    return o
def flap(d=.5):t=T(d);return bp(rng.standard_normal(len(t)),120,1600)*(.45+.55*np.abs(np.sin(2*np.pi*7*t)))*np.sin(np.pi*t/d)**1.2
def crackle(a,b,g,n=16):       # fire: random dry pops over a breathy roar
    d=b-a;t=T(d);add(a,bp(rng.standard_normal(len(t)),90,900)*(.7+.3*np.sin(2*np.pi*3.1*t+2*np.sin(5*t)))*np.minimum(1,np.minimum(t*4,(d-t)*8)),g)
    for _ in range(int(d*n)):add(a+U(0,d-.05),nz(U(.012,.04),900,6500,150),g*U(.6,2.2),U(-.6,.6))
def under(a,b,g=.14,l=60,h=300):add(a,room(b-a,l,h),g)
# beach, umbrella tips, the bar of sun
add(0,sea(c['days'],.8),.34);add(.02,creak(.24,.03),.8,-.4);add(.26,flap(.55),1.0,-.3);add(.28,whoosh(.45,200,3200),.55);add(.66,rev(thud(),.5,.35),.95,-.4);add(.70,nz(.25,900,4200,16),.4,-.4);add(.45,nz(.5,3500,9000,7),.16)
# cheeks, fingers
add(c['days']+.15,swish(.9,1400,5200),.13);under(c['days'],c['start'],.07);add(c['fing']-.05,swish(.35,300,2000),.45)
for i in range(4):add(c['fing']+.42+.13*i,creak(.13,.03),.42,(-.4,.4)[i%2])
for i in range(6):add(c['how']+.25+.2*i,nz(.12,150,900,26),.6-.05*i,U(-.4,.4))
# into the skin
add(c['start']+.30,whoosh(.7,120,2600),.6);under(c['start']+.5,c['most'],.22,60,260)
for i in range(9):add(c['light']-.02+i*.17,nz(.16,2400,8800,22),.34*U(.7,1.1),U(-.6,.6));add(c['light']+.08+i*.17,nz(.07,300,1500,60),.42,U(-.5,.5))
for i in range(3):add(c['light']+.65+i*.28,squelch(.24),.6,U(-.4,.4))
# one cell breaks
add(c['some'],creak(.5,.05),.5);add(c['die'],squelch(.5),.95)
for i in range(18):x=c['die']+.15+i*.062;add(x,bub(U(180,420)),.36,U(-.6,.6))
for i in range(12):x=c['pieces']+.15+i*.115;add(x,tick(),.40,U(-.6,.6));add(x,bub(U(380,640)),.16,U(-.6,.6))
# the clean-up crew
under(c['most'],c['so'],.20,60,280)
for i in range(15):x=c['most']+.25+i*.155;add(x,squelch(U(.10,.18)),.42*U(.7,1.1),U(-.6,.6));add(x+.05,bub(U(150,300)),.24,U(-.6,.6))
add(c['but']-.05,whoosh(.35,90,1500),.6);add(c['but']+.2,rev(thud(),.5,.35),.8)
for i in range(16):add(c['anti']+.02+i*.085,tick(),.34*U(.6,1.1),U(-.7,.7))
add(c['anti']+.8,snap(),.6)
# grab, clump
for i in range(13):x=c['so']+.05+i*.085;add(x,snap(),.62*U(.6,1.),U(-.6,.6));add(x+.015,nz(.05,250,900,70),.5,U(-.6,.6))
for i in range(8):add(c['clump']+i*.075,squelch(.13),.6,U(-.5,.5));add(c['clump']+.03+i*.075,snap(),.45,U(-.5,.5))
add(c['clump']+.05,rev(thud(),.4,.3),.9)
# fire in the skin
add(c['fire'],whoosh(.7,80,2400),.85);crackle(c['fire'],c['spread'],.55,24)
# it spreads
under(c['spread'],c['only'],.24,50,240);add(c['spread']+.12,whoosh(1.5,120,2600),.5)
for i in range(12):add(c['spread']+.2+i*.15,nz(.09,400,2600,45),.32,U(-.5,.5))
for k in('joints','kid','lung'):add(c[k],rev(thud(),.4,.35),1.15);add(c[k]+.03,nz(.3,500,3800,12),.36)
for i in range(3):add(c['joints']+.08+i*.15,creak(.14,.03),.5)
for i in range(5):add(c['kid']+.05+i*.09,snap(),.42,U(-.6,.6))
add(c['lung']+.1,breath(.95),.34);add(c['lung']+.1,nz(.9,600,2400,2.2),.18)
add(c['lupus'],rev(thud(),.7,.45),1.3);crackle(c['lupus'],c['only'],.24,12)
# is it only sunburn
under(c['only'],c['test'],.07);add(c['only']+.38,snap(),.7);add(c['look']+.05,whoosh(.5,200,2600),.40);add(c['look']+.62,tick(),.8,.4)
add(c['red'],whoosh(.35,200,1800,0),.32);add(c['red']+.35,swish(.8,900,3600),.22)
for i in range(7):add(c['fly']+.02+i*.095,tick(),.42,-.6+.2*i)
add(c['creases'],whoosh(.4,200,2400),.36);add(c['creases']+.18,swish(.42,1800,6200),.42);add(c['creases']+.62,snap(),.6)
add(c['sore'],swish(.3,300,2000),.42)
for i in range(4):add(c['sore']+.3+i*.16,creak(.13,.03),.5,(-.4,.4)[i%2])
add(c['mouth']+.02,squelch(.3),.5);add(c['mouth']+.3,tick(),.7);add(c['mouth']+.45,tick(),.6,.3)
add(c['stop']-.2,snap(),.5)
for x in(.42,.58):add(c['stop']+x,whoosh(.16,900,6000),.45);add(c['stop']+x+.08,snap(),.95)
# tests
under(c['test'],c['sun'],.08,200,700)
for i in range(8):add(c['test']+.1+i*.115,drop(420+i*24),.24*U(.8,1.1),-.3)
add(c['neg']-.02,nz(.28,1200,5200,10),.42,.3);add(c['neg']+.16,thud(),.6,.3);add(c['pos']-.02,nz(.28,1200,5200,10),.42,.3);add(c['pos']+.16,thud(),.6,.3);add(c['pos']+.75,rev(thud(),.35,.3),.5)
for i in range(8):add(c['urine']+.04+i*.095,drop(330+i*20),.30,.2)
add(c['urine']+.80,creak(.2,.02),.6,.2);add(c['urine']+1.02,snap(),.8,.2);add(c['urine']+.78,whoosh(.3,200,1800),.35,-.3)
# treatment
add(c['sun'],sea(c['hcq']-c['sun'],1.),.26);add(c['sun']+.02,whoosh(.28,200,1800),.45);add(c['sun']+.28,rev(thud(),.3,.3),1.2);add(c['sun']+.28,nz(.25,900,5200,18),.6)
add(c['hcq']+.05,whoosh(.3,200,1800),.45);add(c['hcq']+.31,rev(thud(),.4,.3),1.);add(c['hcq']+.31,nz(.06,1500,5000,70),.7)
for i in range(18):add(c['almost']-.05+i*.092,nz(.05,1500,5600,80),.42*U(.5,1.),U(-.7,.7))
add(c['fewer'],nz(.95,2200,8200,2.6),.24);crackle(c['fewer'],c['fewer']+.5,.18,10)
for i in range(10):add(c['fewer']+.05+i*.09,bub(U(420,700)),.20,U(-.6,.6))
add(c['longer'],sea(c['lit']-c['longer'],.6),.36);add(c['longer']+.2,flap(.6),.22,.4)
# the match, the fuel
add(c['lit']+.05,nz(.6,3000,8800,5),.20);add(c['match']-.02,nz(.55,1100,8200,8),.95);add(c['match'],whoosh(.45,100,2200),.6);crackle(c['match']+.2,c['own'],.3,14)
add(c['own']+.02,whoosh(.6,70,1900),.85);crackle(c['own'],END,.62,30);add(c['fuel'],whoosh(.7,60,2200),.8);add(c['fuel'],rev(thud(),.6,.4),.9)
# umbrella up again, wobble
add(END-.05,sea(D-END+.03,.8),.34);add(END+.05,flap(.5),.8,-.3);add(END+.55,thud(),.8,-.4);add(END+.6,creak(D-END-.65,.04),.7,-.4)
done('/home/claude/px/vid/sunpieces/mix.wav',((c['start']+.5,c['only']),(c['fewer'],c['longer'])))
