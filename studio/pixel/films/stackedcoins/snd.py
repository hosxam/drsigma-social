import math
import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/stackedcoins')
import sndlib as L;L.load('stackedcoins','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F;c=F.c;DU=F.DUR
for k in F.CK:cut(c[k])
cut(c['but']+.95)
def creak(d,f=38):t=T(d);return bp(np.sign(np.sin(2*np.pi*(f*t+20*t*t)))*rng.uniform(.6,1,len(t)),200,1100)*np.sin(np.pi*t/d)**1.2
def cloth(d):t=T(d);n=rng.standard_normal(len(t));return bp(n,900,5200)*(.55+.45*np.sin(2*np.pi*23*t+3*np.sin(2*np.pi*5*t)))*np.sin(np.pi*t/d)**.7
def squish(d=.3,f=300):t=T(d);return bp(rng.standard_normal(len(t)),f,f*4)*np.sin(np.pi*t/d)**2*(1+.6*np.sin(2*np.pi*31*t))
def bub():t=T(.07);return np.sin(2*np.pi*(260*t+2400*t*t))*np.exp(-t*45)*np.minimum(1,t*500)
def clink():
    t=T(.10);f=rng.uniform(3000,5200);return (np.sin(2*np.pi*f*t)*.5+np.sin(2*np.pi*f*1.47*t)*.35)*np.exp(-t*60)+bp(rng.standard_normal(len(t)),3000,9000)*np.exp(-t*160)*.6
def wood():t=T(.12);return np.sin(2*np.pi*(310*t-500*t*t))*np.exp(-t*45)+bp(rng.standard_normal(len(t)),700,3400)*np.exp(-t*80)*.9
def crunch(d=.5):
    n=int(d*sr);a=np.zeros(n)
    for i in range(46):
        s=int(rng.random()**1.7*(n-2400));g=T(.05);a[s:s+len(g)]+=bp(rng.standard_normal(len(g)),500,4200)*np.exp(-g*rng.uniform(60,160))*rng.uniform(.4,1)
    return a
def boom():t=T(.5);return np.sin(2*np.pi*(88*t-55*t*t))*np.exp(-t*9)
def bed(a,b,l,h,g,p=0.):n=int((b-a)*sr);z=np.arange(n)/sr;add(a,bp(rng.standard_normal(n),l,h)*np.minimum(1,np.minimum(z*6,(n/sr-z)*6)),g,p)
def page():t=T(.13);return bp(rng.standard_normal(len(t)),1600,7000)*np.sin(np.pi*t/.13)**1.2
def throb(t,g=.4):x=T(.16);add(t,np.sin(2*np.pi*(78*x-70*x*x))*np.exp(-x*20),g)
# hook: heel lifts, ruler snaps
add(.10,creak(.22,60),.8,-.3);add(.12,cloth(.2),.35,-.3);add(.22,whoosh(.16,900,5000),.35);add(.385,wood(),1.);add(.39,snap(),.8);add(.47,wood(),.3)
bed(0,c['he'],180,600,.05)
for i in range(6):add(c['leg']+.1+i*.06,key(),.25)
add(c['what']+.1,creak(.4,30),.3,-.3)
# the jump
bed(c['he'],c['hurt'],300,1400,.07)
for i in range(5):t_=c['he']+.1+i*.43;add(t_,beep(2900+200*(i%2),.03),.022,.6);add(t_+.07,beep(3300,.03),.018,.6)
add(c['jump'],cloth(.2),.6,.3);add(c['jump']+.10,thud(),.45,.3);add(c['jump']+.16,whoosh(1.2,200,2600),.42)
h=c['hard']-.02;add(h,boom(),1.);add(h,thud(),1.);add(h,snap(),.9);add(h+.02,crunch(.35),.35);add(h+.10,cloth(.25),.45)
for i in range(3):throb(c['hurt']+.05+i*.46,.55)
throb(c['sprain']+.35,.35);add(c['sprain']+.02,page(),.4)
for d in(.12,.28):add(c['said']+d,whoosh(.16,900,6000),.42);add(c['said']+d+.09,snap(),.75)
# into the bone
add(c['but']+.1,whoosh(1.0,150,1800),.4);add(c['but']+1.0,whoosh(.8,300,2500),.25);add(c['disc']+.05,creak(.3,50),.35);add(c['disc']+.4,hiss(.9),.05)
bed(c['cells'],c['bone'],160,520,.09)
for i in range(9):add(c['cells']+.1+i*.15,bub(),.26,rng.uniform(-.6,.6))
for i in range(9):add(c['coins']+.05+i*.075,clink(),.34,-.7+i*.17)
add(c['coins']+.72,clink(),.22)
t_=c['div']
while t_<c['bone']-.05:add(t_,bub(),.34,rng.uniform(-.7,.7));add(t_+.03,squish(.07,500),.18);t_+=.125
add(c['tall'],creak(.9,28),.32);add(c['bone']+.05,creak(1.0,24),.6);add(c['bone']+.1,whoosh(1.,200,1500),.15)
for i in range(4):add(c['grows']+.08+i*.16,bp(rng.standard_normal(int(.07*sr)),1500,5200)*np.hanning(int(.07*sr)),.55,.4)
add(c['grows']+.05,cloth(.4),.25)
# weakest part, the blow
for i in range(4):
    x=c['dsk']+.06+i*2*math.pi/7.2
    if x<c['when']-.2:add(x,creak(.36,34),.5);add(x+.1,squish(.2,220),.35)
add(c['when']+.1,whoosh(.42,200,3200),.5);h=c['lnd']+.02;add(h,boom(),1.);add(h,thud(),1.);add(h+.02,crunch(.3),.35);add(h+.05,whoosh(.35,300,2600),.3)
h=c['crush']+.02;add(c['stk']+.05,creak(.6,30),.7);add(h,boom(),1.);add(h,crunch(.6),.95);add(h,thud(),.8);add(h+.12,squish(.3,160),.6)
for i in range(6):add(h+.1+i*.07,clink(),.13,rng.uniform(-.7,.7))
add(h+.3,whoosh(.5,150,1400,0),.3)
# reading room
bed(c['find'],c['so'],100,260,.11)
add(c['find']+.03,snap(),.4);add(c['find']+.1,whoosh(.4,300,2400),.2)
for x in(.75,1.05):add(c['find']+x,bp(rng.standard_normal(int(.16*sr)),700,2600)*np.hanning(int(.16*sr)),.2)
add(c['cant'],thud(),.4);add(c['cart']+.1,whoosh(.5,250,2000),.25)
add(c['line']+.05,page(),.5);add(c['line']+.12,snap(),.4,-.4);add(c['line']+.24,snap(),.4,.4)
# thumb, splint
add(c['so']+.1,cloth(.4),.32,-.4)
for x in(c['thumb'],c['right']):add(x,squish(.16,200),.75,-.1);add(x+.02,thud(),.45)
for i in range(3):throb(c['right']+.1+i*.5,.45)
add(c['treat']+.02,thud(),.4)
for i in range(5):add(c['splint']+.03+i*.09,cloth(.12),.65,-.4+i*.2)
for i in range(4):add(c['check']+.02+i*.13,page(),.55,.4)
add(c['again']+.26,squish(.16,200),.7);add(c['again']+.28,thud(),.4);throb(c['again']+.7,.4)
add(c['spec']+.03,crunch(.45),.45);add(c['chil']+.1,cloth(.3),.22,-.4);bed(c['chil'],c['may'],220,800,.06)
add(c['may']+.1,creak(.9,22),.4);bed(c['wont'],c['pic'],220,800,.06);add(c['wont']+.2,breath(.7),.13,.3)
add(c['pic']+.05,snap(),.4);add(c['boy']-.02,whoosh(.42,200,2600),.35);add(c['boy']+.40,wood(),.45);add(c['boy']+.42,creak(.25,55),.5,-.3);add(DU-.16,thud(),.3,-.3)
done('/home/claude/px/vid/stackedcoins/mix0.wav',[(c['cells'],c['bone'])])
