import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('pph','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;_wh=whoosh
def whoosh(d=.4,l=300,h=3500,up=1):
    if h>1300:return _wh(d,l,h,up)
    t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def squelch(f=260,d=.14):t=T(d);return (np.sin(2*np.pi*(f*t+900*t*t))*.6+bp(rng.standard_normal(len(t)),250,1500)*.7)*np.exp(-t*26)*np.minimum(1,t*300)
def crackle(a,b,n,g=.16):
    for i in range(n):add(a+(b-a)*i/n+rng.uniform(0,.03),snap(),g*rng.uniform(.4,1),rng.uniform(-.7,.7))
def pops(a,b,n,g=.10,f0=500,f1=1500):
    for i in range(n):add(a+(b-a)*i/n+rng.uniform(0,.03),drop(rng.uniform(f0,f1)),g*rng.uniform(.5,1),rng.uniform(-.8,.8))
def peelnoise(d):t=T(d);n=rng.standard_normal(len(t));return bp(n,300,4200)*(.4+.6*(np.sin(2*np.pi*37*t+3*np.sin(2*np.pi*6*t))>0))*np.minimum(1,np.minimum(t*20,(d-t)*8))
def water(a,b,g=.13,g1=None):         # running stream, optional fade to g1
    d=b-a;t=T(d);n=rng.standard_normal(len(t));w=bp(n,320,1500)*.8+bp(n,1500,5200)*.35;w*=(.75+.25*np.sin(2*np.pi*5.3*t+2*np.sin(2*np.pi*1.7*t)))*np.minimum(1,np.minimum(t*14,(d-t)*14));e=np.linspace(1,1 if g1 is None else g1/g,len(t));add(a,w*e,g);pops(a+.05,b-.05,int(d*6),g*.5,300,900)
def creak(d=.3,f=90):t=T(d);n=rng.standard_normal(len(t));s=(np.sin(2*np.pi*(f*t+f*.8*t*t))>.6).astype(float);return bp(s+.15*n,400,3800)*np.sin(np.pi*t/d)**.7
def clank():t=T(.22);n=rng.standard_normal(len(t));return bp(n,900,3400)*np.exp(-t*55)+.5*bp(n,2600,6000)*np.exp(-t*24)+np.sin(2*np.pi*(170*t-200*t*t))*np.exp(-t*34)*.6
def stretch(d=.5):t=T(d);n=rng.standard_normal(len(t));return bp(n,90,520)*(.6+.4*np.sin(2*np.pi*23*t))*np.sin(np.pi*t/d)*1.6
def hb(a,b,r,g=.35):
    for t in np.arange(a,b,1/r):add(t,thud(),g);add(t+.11,thud(),g*.5)
for k in('why','look','nine','every','noti','so','fib','sq','sq2','pinch','but','isnt','soft','open2','dont','meas','onet','all_','rub','oxy','txa','flu','tears','help_','feel','ball','taps','most','mus'):cut(c[k])
# hook
add(.06,peelnoise(.42),.75);add(.10,rev(thud()),.55);crackle(.1,.45,14,.4)
for i in range(4):add(.14+.08*i,squelch(200+30*i,.2),.4,-.6+.4*i)
water(.2,c['why'],.26);add(.75,whoosh(.45,150,900),.4)
water(c['why'],c['look'],.20);hb(c['why']+.1,c['look'],1.5,.26);water(c['look'],c['nine'],.15);add(c['look']+.3,whoosh(1.0,250,3000),.22)
# nine months: soft flow
hb(c['nine']+.1,c['now'],1.25,.24);water(c['nine'],c['now'],.05)
add(c['away']-.42,peelnoise(.85),.55);crackle(c['away']-.4,c['away']+.4,20,.3);add(c['away']+.35,rev(thud()),.4);water(c['away'],c['every'],.2)
for i in range(4):add(c['every']+.12+.16*i,clank(),.7,-.6+.4*i)
water(c['every'],c['noti'],.24)
# clots washed off
crackle(c['noti']+.05,c['noti']+.35,14,.3);water(c['noti'],c['so'],.24);add(c['noti']+.42,squelch(150,.3),.45);add(c['noti']+.4,whoosh(.5,300,3000),.4)
water(c['so'],c['fib'],.12);add(c['clev']-.1,whoosh(.8,300,4000),.35)
hb(c['fib']+.1,c['crs'],1.3,.2)
for i in range(6):add(c['fib']+.2+i*.32,creak(.22,60+8*i),.10,(-1)**i*.5)
add(c['crs'],whoosh(.25,250,2500),.35);add(c['crs']+.24,snap(),.6);add(c['crs']+.25,thud(),.3)
# squeeze
add(c['sq']+.1,stretch(.6),.6);add(c['sq2'],stretch(.7),.8);add(c['sq2'],creak(.6,70),.22)
for i in range(4):add(c['pinch']+.08+.22*i,creak(.30,120+10*i),.42,-.6+.4*i);add(c['pinch']+.38+.22*i,clank(),.6,-.6+.4*i)
water(c['pinch'],c['pinch']+1.1,.24,.02);
for i in range(3):add(c['shut']+.12+.15*i,drop(620-90*i),.2-.05*i)
# tired
add(c['but']+.1,breath(1.2),.16);hb(c['but']+.1,c['soft'],1.4,.2);water(c['isnt'],c['soft'],.10)
add(c['soft']+.2,squelch(120,.35),.5);add(c['soft']+.25,stretch(.4),.4)
water(c['open2'],c['dont'],.28);hb(c['open2'],c['dont'],1.9,.3)
# the pad
for i in range(3):add(c['dont']+.2+.35*i,drop(420),.22)
for d in(0,.16):add(c['loss']+d,whoosh(.16,900,6000),.45);add(c['loss']+.06+d,snap(),.8)
add(c['dont']+.05,snap(),.4);d=c['meas']-c['eyes']-.1;t=T(d);add(c['eyes'],bp(rng.standard_normal(len(t)),200,1100)*np.sin(np.pi*t/d)*(.5+.5*rng.random(len(t))),.32);add(c['lie']+.1,squelch(130,.3),.3)
# measuring
water(c['meas'],c['v3'],.17);pops(c['meas'],c['v5']+.25,14,.2,250,700);add(c['v5']+.22,key(),.6);add(c['v5']+.22,thud(),.35)
add(c['act'],rev(thud()),.75);add(c['act'],clank(),.4)
add(c['v3']-.05,whoosh(.32,300,4000,0),.4);add(c['v3']+.25,key(),.5);water(c['v3']+.25,c['onet'],.15);hb(c['v3']+.35,c['onet'],112/60,.3)
add(c['pul'],snap(),.4);add(c['pul']+.55,rev(thud()),.75);add(c['pul']+.55,clank(),.4)
# one thing, then wait
water(c['onet'],c['all_'],.13);add(c['onet']+.05,snap(),.4)
for i in range(3):add(c['onet']+.45+.38*i,key(),.45)
for d in(0,.16):add(c['wait']+.05+d,whoosh(.16,900,6000),.45);add(c['wait']+.11+d,snap(),.8)
for i in range(6):add(c['all_']+.1+.03*i,snap(),.3,-.5+.2*i)
add(c['tog'],rev(thud()),.7);add(c['tog'],clank(),.5);add(c['tog'],whoosh(.4,400,6000,0),.3)
# the six
for i in range(4):add(c['rub']+.02+.21*i,bp(rng.standard_normal(9600),400,3000)*np.sin(np.pi*np.arange(9600)/9600)**2,.32,(-1)**i*.3)
pops(c['oxy']+.05,c['oxy']+.7,14,.14,700,1500);add(c['oxy']+.45,stretch(.7),.6);add(c['oxy']+.5,creak(.6,80),.16);water(c['oxy'],c['txa'],.12,.02)
crackle(c['txa']+.02,c['txa']+.35,16,.3);water(c['txa'],c['txa']+.8,.22,.04);water(c['txa']+.7,c['flu'],.05)
for i in range(15):add(c['txa']+.42+.03*i,snap(),.26,rng.uniform(-.5,.5))
for i in range(3):add(c['flu']+.12+i/2.6,drop(560),.36)
water(c['flu'],c['tears'],.06);add(c['tears']+.05,whoosh(.5,500,3500),.3);add(c['tears']+.45,key(),.6);add(c['tears']+.47,snap(),.4)
add(c['help_']+.22,clank(),.8);add(c['help_']+.24,thud(),.7)
for i in range(3):t=T(.16);add(c['help_']+.34+.24*i,bp(np.sign(np.sin(2*np.pi*150*t))+.4*rng.standard_normal(len(t)),300,2400)*np.minimum(1,np.minimum(t,.16-t)*80),.22)
# hard
add(c['feel']+.1,bp(rng.standard_normal(9600),400,2600)*np.sin(np.pi*np.arange(9600)/9600)**2,.28);add(c['hard']-.15,stretch(.3),.8);add(c['hard']+.05,rev(thud()),.9);add(c['hard']+.05,snap(),.6)
for i,g in enumerate((.8,.45,.2)):add(c['ball']+.224+.449*i,thud(),g);add(c['ball']+.224+.449*i,snap(),g*.7)
for i in range(4):add(c['taps']+.02+.05*i,clank(),.42,-.6+.4*i)
for i in range(3):add(c['taps']+.3+.22*i,drop(600-70*i),.16-.04*i)
hb(c['most']+.15,c['mus'],1.1,.24);add(c['most']+.5,breath(1.),.10)
add(c['mus']+.02,whoosh(.3,250,2500),.3);add(c['fist'],stretch(.45),.9);add(c['fist'],creak(.4,75),.22);add(c['fist']+.38,rev(thud()),.85);add(c['fist']+.38,snap(),.5)
add(D-.36,whoosh(.3,400,4500),.35)
done('/home/claude/px/vid/pph/mix.wav',((c['nine'],c['every']),(c['fib'],c['crs']),(c['sq2'],c['pinch']),(c['isnt'],c['soft']),(c['oxy'],c['txa'])))
