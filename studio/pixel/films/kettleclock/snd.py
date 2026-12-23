import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('kettleclock','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;U=rng.uniform
for k in('seven','first','cush','fills','moves','second','twenty','half','go','thin','swollen','creep','dont','over','even','hh','good'):cut(c[k])
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def room(d,l=80,h=420):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t,d-t)*5)*(.8+.2*np.sin(2*np.pi*.4*t))
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def tick():return nz(.04,2200,6500,170)+.5*nz(.04,600,1500,120)
def bub(f=300):t=T(.09);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*34)*np.minimum(1,t*300)
def squelch(d=.18):t=T(d);return bp(rng.standard_normal(len(t)),180,1100)*(.5+.5*np.sin(2*np.pi*38*t*(1+t*3)))*np.sin(np.pi*t/d)**1.5
def creak(d=.4,dens=.045):
    t=T(d);o=np.zeros(len(t));x=0
    while x<d-.03:
        i=int(x*sr);g=nz(.025,700,3600,170);n=min(len(g),len(o)-i);o[i:i+n]+=g[:n]*U(.5,1);x+=dens*(1-.5*x/d)
    return o
def crunch(d=.2):
    t=T(d);o=np.zeros(len(t))
    for i in range(int(d*130)):
        j=int(U(0,max(.001,d-.03))*sr);g=nz(.02,900,5200,220);n=min(len(g),len(o)-j);o[j:j+n]+=g[:n]*U(.2,1)
    return o
def bells(a,b,g,p=-.3):              # hammer rattling on metal: noise only, no note
    for i,t in enumerate(np.arange(a,b,.052)):add(t,nz(.09,2600+500*(i%2),7600,42)+.4*nz(.09,900,1800,80),g*U(.75,1),p)
def buzz(a,b,g,p=.3):                # the LED clock: dry electric rasp in threes
    for x in np.arange(a,b,.50):
        for j in range(3):
            if x+j*.11<b:t=T(.075);add(x+j*.11,bp(np.sign(np.sin(2*np.pi*140*t))*rng.random(len(t)),1200,5200)*np.minimum(1,np.minimum(t,.075-t)*300),g,p)
def under(a,b,g=.14,l=60,h=300):add(a,room(b-a,l,h),g)
def stuck(t,d,g=1.):add(t,creak(d),.62*g,U(-.3,.3));add(t,swish(d,200,900),.28*g);add(t+d,rev(thud(),.3,.25),.62*g);add(t+d,snap(),.4*g)
def tries(a,b,d,g=.8):
    for x in np.arange(a,b-.25,d):stuck(x,.26,g)
def ticks(a,b,s,g=.35):
    for i,x in enumerate(np.arange(a,b,s)):add(x,tick(),g*(1 if i%2 else .75),-.15)
# seven o'clock
bells(.08,c['so']+.5,.30);buzz(.10,c['so']+.5,.30);add(.06,snap(),.7);stuck(.12,.40,1.1);tries(1.2,c['seven'],.62,.55);under(0,c['first'],.07)
bells(c['seven'],c['neither'],.34);buzz(c['seven'],c['neither'],.34);tries(c['neither'],c['first'],.62,.8)
add(c['first']+.15,swish(.5,300,1500),.22);add(c['first']+.5,breath(.6),.12)
# worn end joint
for i in range(4):add(c['cush']+.08+.08*i,tick(),.7,.5-.3*i)
add(c['cush']+.58,whoosh(.5,150,2600),.42);under(c['cush']+.6,c['fills'],.22)
for i in range(4):add(c['worn']-.1+i*.17,crunch(.15),.50,U(-.3,.3))
# kettle
a=c['fills'];d=c['moves']-a;t=T(d);add(a+.05,bp(rng.standard_normal(len(t)),500,4200)*(.7+.3*np.sin(2*np.pi*9*t+2*np.sin(23*t)))*np.minimum(1,np.minimum(t*8,(d-t)*8)),.30);add(a,nz(.2,900,4200,24),.5,-.4)
for i in range(16):add(a+.12+i*.055,bub(300+i*22),.26*U(.6,1),U(-.3,.2))
a=c['moves'];t=T(c['second']-a);add(a,bp(rng.standard_normal(len(t)),2400,7000)*np.minimum(1,np.minimum(t*2,(t[-1]-t)*6))*(.7+.3*np.sin(2*np.pi*1.7*t)),.10);under(a,c['second'],.2,90,480)
for i in range(22):add(a+U(0,c['second']-a),bub(U(180,320)),.14,U(-.4,.4))
for i in range(5):add(a+.05+i*.42,swish(.3,350,1800),.26,(-.3,.3)[i%2]);add(a+.15+i*.42,creak(.16,.05),.30*(1-.18*i))
ticks(a,c['work'],.075,.30);add(c['work']+.06,rev(thud(),.4,.3),.8);add(c['work']+.06,nz(.10,250,1600,40),.6);add(c['work']+.12,swish(.45,900,4200),.22)
for d in(.8,1.):add(c['work']+d if c['work']+d<c['second'] else c['work']+.55,swish(.2,400,2000),.2)
# the second
add(c['second']+.15,swish(.5,300,1500),.22);add(c['second']+.6,breath(.6),.14)
under(c['twenty'],c['half'],.08);tries(c['twenty']+.12,c['half'],.70,1.);add(c['nothing'],rev(thud(),.5,.35),.6)
ticks(c['half'],c['half']+.75,.045,.42);under(c['half'],c['go'],.08)
s=c['button']-.34
for i in range(5):add(c['half']+.4+i*.24,swish(.18,900,4200),.24,U(0,.4))
add(s,snap(),.8,.2);add(s+.02,nz(.09,700,3400,45),.7,.2);add(s+.42,nz(.07,500,2200,60),.55);add(s+.47,tick(),.5)
# into the knuckle
add(c['go']+.2,whoosh(.6,120,2400),.48);under(c['go']+.5,c['dont'],.24,60,260);add(c['lining'],swish(.5,500,2400),.2);add(c['thin']+.05,nz(.35,2600,8000,9),.26);add(c['thin']+.45,nz(.3,2600,8000,10),.2,.3)
for i in range(22):x=c['but']+.05+i*.075;add(x,squelch(U(.10,.2)),.34*U(.6,1.1),U(-.6,.6));add(x+.03,bub(U(200,420)),.16,U(-.6,.6))
for x in np.arange(c['but'],c['creep'],.72):add(x,thud(),.35);add(x+.15,thud(),.22)
add(c['swollen']+.05,squelch(.5),.75);add(c['swollen']+.05,whoosh(.55,90,1500),.4)
add(c['night'],room(c['creep']-c['night'],700,2200),.05);add(c['hard']-.4,creak(.55,.035),.8);add(c['hard']+.15,rev(thud(),.5,.4),1.);add(c['hard']+.15,nz(.12,250,1400,40),.6)
for i in range(6):add(c['creep']+.05+i*.18,squelch(.2),.5,-.4)
for i in range(9):x=c['eat']+i*.105;add(x,crunch(.12),.62*U(.7,1.1),-.3+U(-.2,.2))
add(c['grow'],rev(thud(),.6,.45),.9);add(c['grow']+.5,whoosh(.4,100,1500),.3)
# wrong answers, right answer
under(c['dont'],c['over'],.07);add(c['just']-.30,snap(),.5)
for x in(c['just']+.28,c['just']+.44):add(x,whoosh(.16,900,6000),.42);add(x+.08,snap(),.85)
add(c['ra'],rev(thud(),.4,.3),.55)
ticks(c['over'],c['over']+.5,.045,.42);under(c['over'],c['even'],.08)
for i in range(4):
    add(c['small']+.06*i,tick(),.7,-.4)
    add(c['both']+.06*i,tick(),.7,.4)
add(c['both']-.02,swish(.3,300,2200),.3)
add(c['even'],nz(.35,1200,5000,8),.34)
for x in(.35,.55,.75):add(c['even']+x,key(),.8,.3)
add(c['even']+1.02,snap(),.5)
for x in(-.05,.11):add(c['refer']+x,whoosh(.16,900,6000),.42);add(c['refer']+x+.08,snap(),.85)
add(c['refer']+.42,nz(.3,1200,5000,9),.3);add(c['urg']+.14,rev(thud(),.35,.35),1.25);add(c['urg']+.14,nz(.09,300,2400,45),.9)
# the rule, and morning again
under(c['hh'],D-.02,.07);ticks(c['hh'],c['hh']+.7,.06,.4);add(c['hh']+.85,thud(),.6);add(c['hh']+.85,swish(.4,900,4000),.2)
ticks(c['over2']+.05,c['over2']+.8,.04,.45);tries(c['over2']+.1,c['good'],.62,.9);add(c['think'],rev(thud(),.4,.3),.6)
bells(c['good'],c['what'],.32);buzz(c['good'],c['what'],.32);add(c['what']+.4,swish(.7,300,1700),.26);add(c['what']+.5,creak(.6,.09),.32)
done('/home/claude/px/vid/kettleclock/mix.wav',((c['cush']+.7,c['fills']),(c['go']+.6,c['dont'])))
