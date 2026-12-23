import math,sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/rentpaid']
import sndlib as L;L.load('rentpaid','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F;c=F.c;LOOP=F.LOOP
for k in F.CK:cut(c[k])
cut(LOOP);cut(c['kid']+.52)
def squish(d=.3,f=300):t=T(d);return bp(rng.standard_normal(len(t)),f,f*4)*np.sin(np.pi*t/d)**2*(1+.6*np.sin(2*np.pi*31*t))
def creak(d,f=38):t=T(d);return bp(np.sign(np.sin(2*np.pi*(f*t+20*t*t)))*rng.uniform(.6,1,len(t)),200,1100)*np.sin(np.pi*t/d)**1.2
def cloth(d):t=T(d);n=rng.standard_normal(len(t));return bp(n,900,5200)*(.55+.45*np.sin(2*np.pi*23*t+3*np.sin(2*np.pi*5*t)))*np.sin(np.pi*t/d)**.7
def clunk(t,g=.5):add(t,thud(),g);add(t+.01,snap(),g*.7)
def coin(f=2900):t=T(.16);return sum(np.sin(2*np.pi*f*m*t)*np.exp(-t*(38+20*i)) for i,m in enumerate((1,1.52,2.31)))/3+.35*bp(rng.standard_normal(len(t)),3000,9000)*np.exp(-t*160)
def fire():t=T(.05);return bp(rng.standard_normal(len(t)),900,5000)*np.exp(-t*110)
def bed(a,b,l,h,g,p=0.):n=int((b-a)*sr);z=np.arange(n)/sr;add(a,bp(rng.standard_normal(n),l,h)*np.minimum(1,np.minimum(z*6,(n/sr-z)*6)),g,p)
def lub(t,g):
    x=T(.13);add(t,np.sin(2*np.pi*(72*x-60*x*x))*np.exp(-x*22)+.25*bp(rng.standard_normal(len(x)),90,400)*np.exp(-x*40),g);y=T(.09);add(t+.13,np.sin(2*np.pi*(96*y-80*y*y))*np.exp(-y*34),g*.7)
def beats(a,b,hz,g,mon=0):
    n=math.ceil(a*hz)
    while n/hz<b:
        lub(n/hz,g)
        if mon:add(n/hz,beep(820,.05),mon)
        n+=1
def switch(t,g=.8):add(t,snap(),g);add(t+.035,key(),g);add(t+.02,thud(),g*.4)
def fridge(t):add(t,squish(.10,500),.6);add(t+.02,thud(),.55);add(t+.05,creak(.5,26),.35,.3);bed(t+.1,t+1.2,90,240,.16);
# hook
add(0,beep(960,.09),.30);clunk(.0,.7);add(.14,cloth(.26),.6,.4);add(.38,thud(),1.,.1);add(.39,snap(),.6);add(.42,cloth(.22),.35,-.2);add(.62,thud(),.25)
beats(.6,c['so'],1.9,.10,.09);add(c['so']+.25,breath(.7),.15);add(c['so']+.95,breath(.35,0),.09)
# ulcer
bed(c['his'],c['body'],130,520,.10)
for i in range(16):add(c['his']+.1+i*.24,drop(300+60*(i%4)),.15,rng.uniform(-.4,.4))
beats(c['his'],c['body'],1.9,.30)
# house, table
beats(c['body'],c['lost'],1.8,.25);bed(c['body'],c['lost'],900,3200,.03,.3)
add(c['lost']+.1,cloth(.25),.35)
for d in(0,.0):add(c['income']-.06,whoosh(.18,900,6000),.45)
add(c['income']+.05,snap(),.7);clunk(c['rent']+.05,.4)
for i in range(3):add(c['rent']+.35+i*.12,coin(2600+90*i),.16)
for j in range(4):
    for s in(-1,1):t0=c['other']+.10+j*.24;add(t0+(s>0)*.05,coin(2500+rng.uniform(-300,500)),.34,s*.5);add(t0+.02,whoosh(.26,600,4000),.12,s*.5)
# cuts one by one
switch(c['skin']+.42);add(c['skin']+.40,creak(.4,52),.4);switch(c['kid']+.18,.8);add(c['kid']+.18,creak(.3,52),.35)
beats(c['ves'],c['hand'],2.0,.35);add(c['ves']+.2,creak(1.0,34),.6)
for i in range(5):add(c['ves']+.25+i*.14,squish(.13,240),.42,rng.uniform(-.5,.5))
bed(c['cold']-.2,c['kid'],2600,8000,.035)
for i in range(7):add(c['cold']+.05+i*.10,snap(),.10,rng.uniform(-.8,.8))
for i in range(3):add(c['kid']+.55+i*.17,drop(520-60*i),.24)
add(c['almost']+.30,drop(620),.34);add(c['almost']+.98,drop(560),.20)
beats(c['heart'],c['mon'],2.3,.95)
for d in(.25,.72):add(c['heart']+d,key(),.8);clunk(c['heart']+d,.35)
add(c['mon']+.3,whoosh(.35,300,2600),.3);clunk(c['mon']+.6,.4);beats(c['mon']+.6,c['fridge'],2.3,.16,.08)
fridge(c['fridge']+.22);fridge(c['now']+.18)
# cells
bed(c['but'],c['burn'],200,800,.06)
for i in range(8):add(c['but']+.15+i*.17,drop(700-60*i),.16*(1-i/11),rng.uniform(-.5,.5))
add(c['wo'],whoosh(1.2,150,1500,0),.32)
q=c['burn']
while q<c['that']:add(q,fire(),rng.uniform(.10,.32),rng.uniform(-.7,.7));q+=rng.uniform(.03,.13)
bed(c['burn'],c['that'],140,700,.07);add(c['burn'],whoosh(.4,300,3000),.3)
for i in range(22):add(c['leaves']+.1+i*.085,drop(900+40*(i%6)),.09,rng.uniform(-.7,.7))
add(c['two']+.10,thud(),.9)
for i in range(5):add(c['two']+.14+i*.36,beep(560,.09),.13)
beats(c['two'],c['that'],2.4,.30)
add(c['that']+.24,thud(),1.);add(c['that']+.24,snap(),.8);beats(c['that']+.4,c['low'],2.4,.25)
add(c['low']+.02,snap(),.5)
for d in(.36,.52):add(c['low']+d,whoosh(.16,900,6000),.42);add(c['low']+d+.09,snap(),.75)
bed(c['tis'],c['check'],140,700,.08)
for i in range(9):add(c['tis']+.1+i*.15,fire(),.2,rng.uniform(-.6,.6))
# four checks
for i in range(4):add(c['check']+.16+i*.09,key(),.7);add(c['check']+.2+i*.09,thud(),.22)
for k in('q2','q3','lac'):add(c[k]+.03,snap(),.5);add(c[k]+.06,key(),.7)
add(c['conf']+.2,breath(.6),.16);add(c['q2']+.1,cloth(.25),.3);add(c['q3']+.45,drop(620),.32);add(c['lac']+.12,ting((2100,3300))[:int(.25*sr)]*np.linspace(1,0,int(.25*sr)),.16)
bed(c['sep'],c['paid'],180,700,.06);clunk(c['sep']+.45,.6);add(c['warm'],cloth(.4),.18)
# paid
add(c['was']-.18,thud(),1.);add(c['was']-.18,snap(),.8);add(c['paid']+.05,cloth(.15),.25)
add(LOOP-.34,whoosh(.4,300,5000),.32);add(LOOP-.20,beep(960,.08),.2)
done('/home/claude/px/vid/rentpaid/mix.wav',[(c['his'],c['body']),(c['ves'],c['hand'])])
