import sndlib as L;L.load('pinkwater','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as FM
c=C;LOOP=D-.40;U=rng.uniform
for k in('two','press','why','soft','paper','sal','look','bag','cool','acid','more','num','pat','stop','hard','still','tq','oper','give','txa','warm','until','head','isnt','fill'):cut(c[k])
cut(c['torn']+.42);cut(c['red']-.1);cut(LOOP)
nzz=lambda d:rng.standard_normal(int(d*sr))
def cloth(t,d=.3,g=.3,p=0.):add(t,bp(nzz(d),600,4200)*np.hanning(int(d*sr)),g,p)
def squish(t,g=.3,p=0.):n=int(.22*sr);add(t,bp(nzz(.22),180,1100)*np.exp(-np.arange(n)/sr*16),g,p);add(t+.02,drop(230),g*.35,p)
def bub(t,g=.05,p=0.):add(t,drop(340+rng.random()*420),g,p)
def bed(a,b,l,h,g,lfo=0.,dp=0.):d=b-a;k=T(d);x=bp(nzz(d),l,h);n=min(len(x),len(k));x,k=x[:n],k[:n];add(a,x*np.minimum(1,np.minimum(k*7,(d-k)*7))*(1-dp+dp*np.sin(2*np.pi*lfo*k)),g)
def gasp(t,d=.36,g=.24,p=-.1):add(t,breath(d),g,p)
def water(a,b,g=.3):
    bed(a,b,500,3800,g*.7,7,.3);bed(a,b,150,700,g*.7,3.3,.3)
    for t in np.arange(a,b,.085):bub(t,.07,U(-.5,.5))
def pulse(a,b,g=.4,r=1.9):
    for t in np.arange(a,b-.1,1/r):add(t,thud(),g);add(t+.02,bp(nzz(.2),120,900)*np.exp(-T(.2)*14),g*.5)
def ice(t,g=.3,p=0.):add(t,bp(nzz(.09),2600,9000)*np.exp(-T(.09)*60),g,p);add(t+.03,snap(),g*.5,p)
def click(t,g=.6):add(t,snap(),g);add(t+.012,key(),g)
# hook : plastic crushed, water forced through
squish(.12,.9);cloth(.10,.3,.7);add(.32,thud(),.9);water(.25,c['two'],.55);add(.28,whoosh(.35,400,5200),.5);squish(.95,.4)
for j in range(8):add(.26+j*.03,key(),.45,-.4+j*.1)
water(c['two'],c['press'],.22);[squish(c['two']+x,.45,-.2) for x in(.3,.92,1.55)];pulse(c['press'],c['why'],.30);bed(c['press'],c['why'],100,240,.14)
gasp(c['why']+.1,.5,.34);gasp(c['why']+.75,.4,.26);bed(c['why'],c['torn'],70,200,.3,2,.4)
# vessel
add(c['torn'],whoosh(.55,140,2600),.65);b=c['torn']+.42;pulse(b,c['soft'],.5);water(b,c['clot']+.9,.30)
for t in np.arange(c['clot']+.05,c['clot']+1.15,.12):squish(t,.22,U(.1,.4));add(t+.04,snap(),.2,.3)
pulse(c['soft'],c['paper'],.4);squish(c['soft']+.2,.4);squish(c['soft']+.5,.35)
h=c['paper']+.5;add(h-.3,whoosh(.3,300,3000),.3);add(h,drop(300),.9);add(h,bp(nzz(.42),900,6500)*np.exp(-T(.42)*7),.85);squish(h+.02,.7);[bub(h+.12+j*.07,.2) for j in range(5)]
water(c['sal']+.15,c['push'],.42);add(c['sal']+.2,whoosh(1.1,180,3600),.6);pulse(c['jump'],c['push'],.8,3.2);bed(c['jump'],c['push'],60,240,.5,31,.4)
for t in np.arange(c['jump']+.1,c['push'],.13):add(t,snap(),.35,.3)
o=c['push'];add(o,thud(),1.);add(o,snap(),1.);squish(o,1.);add(o+.02,whoosh(.7,300,5200,0),.8);water(o,c['bag'],.42);pulse(c['again'],c['bag'],.42)
for j,t in enumerate(np.arange(c['cant'],c['bag'],.16)):ice(t,.12,U(-.4,.4))
water(c['bag'],c['cool'],.55);[bub(c['bag']+j*.11,.22,U(-.3,.3)) for j in range(16)]
bed(c['cool'],c['acid'],1800,5200,.14,.9,.5);add(c['cool']+.1,whoosh(1.0,200,3000,0),.4);[click(c['cool']+.15+j*.2,.28) for j in range(5)];gasp(c['cool']+.3,.5,.24)
bed(c['acid'],c['more'],3000,9000,.13,13,.4);pulse(c['acid'],c['more'],.34,1.5)
for t in np.arange(c['acid']+.1,c['cold'],.10):bub(t,.13,U(-.4,.4))
for t in np.arange(c['cold']+.02,c['cold']+.6,.06):ice(t,.32,U(-.5,.5))
for z in(0,1.):t=c['cold']+.55+z;[add(t+j*.07,snap(),.34,.2) for j in range(6)];(squish(t+.56,.6),add(t+.56,thud(),.5),add(t+.58,whoosh(.35,300,3000,0),.35)) if t+.6<c['more'] else None
# loop : the wheel turns, faster
t=c['more'];a=0
while t<c['num']-.05:
    r=1.5+.9*(t-c['more'])/(c['num']-c['more']);k=a%3;(add(t,thud(),.7),squish(t,.4)) if k==0 else (add(t,snap(),.6),squish(t+.02,.6)) if k==1 else [ice(t+j*.03,.4) for j in range(3)];add(t+.1,whoosh(.4,250,2600),.28,(-.4,.4)[a%2]);t+=1/r;a+=1
[add(c['num']+.05+j*.05,key(),.55,-.4+j*.06) for j in range(12)];pulse(c['num'],c['pat'],.35,2.4);add(c['pat']+.02,whoosh(.6,120,1400,0),.5);add(c['pat']+.35,thud(),.8);gasp(c['pat']+.3,.7,.40)
for d_ in(0,.16):
    for x in(c['stop']+.42,c['dont']+.40):add(x+d_,whoosh(.16,900,6000),.45);add(x+d_+.06,snap(),.75)
add(c['stop'],snap(),.5);add(c['dont'],snap(),.5)
h=c['hard']+.16;cloth(h-.14,.2,.4);add(h,thud(),1.);squish(h,.35);cloth(h+.03,.4,.5);gasp(h+.15,.4,.24);cloth(c['still']+.1,.5,.35);pulse(c['still'],c['tq'],.3)
a,b=c['tq'],c['oper'];[click(a+(b-a)*j/5.,.75) for j in range(5)];bed(a,b,300,1500,.16,18,.5)
click(b+.05,.8);add(b+.05,thud(),.5);bed(b,c['give'],110,260,.24);[add(b+.35+j*.42,snap(),.4,(-.3,.3)[j%2]) for j in range(2)];cloth(b+.5,.4,.25)
[bub(c['give']+.1+j*.17,.16) for j in range(8)]
for x,p in((c['red'],-.35),(c['pls'],.35)):add(x-.12,whoosh(.3,300,3500),.45,p);click(x+.16,.7);squish(x+.18,.6,p);cloth(x+.18,.25,.3,p)
for t in np.arange(c['pls']+.5,c['txa'],.22):add(t,drop(520),.24)
click(c['txa']+.18,.8);bed(c['txa']+.25,c['early']+.35,1600,5600,.24);[add(c['txa']+.5+j*.1,snap(),.26,.1) for j in range(8)];click(c['early']+.36,.5)
cloth(c['warm']+.02,.6,.7);cloth(c['warm']+.4,.4,.4);add(c['warm']+.3,thud(),.4);gasp(c['warm']+.5,.6,.20)
pulse(c['until'],c['head'],.40,1.3);[add(c['until']+.06+j*.09,snap(),.36,.25) for j in range(9)];squish(c['until']+.85,.5)
bed(c['head'],c['isnt'],70,220,.28,.8,.4);add(c['head'],whoosh(.6,140,1800),.4);[add(c['needs']+j*.05,key(),.5,-.3+j*.06) for j in range(9)];add(c['needs']+.05,thud(),.5)
water(c['isnt'],c['fill'],.40);pulse(c['isnt'],c['fill'],.5);squish(c['fill']+.1,.4);[bub(c['fill']+.2+j*.19,.2,U(-.3,.3)) for j in range(9)];cloth(LOOP-.1,.3,.35)
done('/home/claude/px/vid/pinkwater/mix.wav',[(c['torn']+.42,c['paper']),(c['sal'],c['bag']),(c['acid'],c['more']),(c['until'],c['head']),(c['isnt'],c['fill'])])
