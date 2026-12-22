import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('chalknappy','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
def squelch(f=260,d=.14):t=T(d);return (np.sin(2*np.pi*(f*t+900*t*t))*.6+bp(rng.standard_normal(len(t)),250,1500)*.7)*np.exp(-t*26*.14/d)*np.minimum(1,t*300)
def cloth(d):t=T(d);n=rng.standard_normal(len(t));return bp(n,900,5200)*(.55+.45*np.sin(2*np.pi*23*t+3*np.sin(2*np.pi*5*t)))*np.sin(np.pi*t/d)**.7
def grain():t=T(.045);return bp(rng.standard_normal(len(t)),rng.uniform(2600,4200),rng.uniform(6500,11000))*np.exp(-t*rng.uniform(110,220))
def grains(a,b,n,g=.2):
    for i in range(n):add(a+(b-a)*rng.random(),grain(),g*rng.uniform(.4,1.2),rng.uniform(-.7,.7))
def kiss():
    t=T(.10);n=rng.standard_normal(len(t));a=bp(n,900,3800)*np.sin(np.pi*t/.10)**2*.45;t=T(.07);b=(bp(rng.standard_normal(len(t)),1300,5200)*1.2+np.sin(2*np.pi*(700*t+6000*t*t))*.5)*np.exp(-t*70);return np.concatenate([a,b])
def bed(a,b,l,h,g):n=int((b-a)*sr);q=np.arange(n)/sr;add(a,bp(rng.standard_normal(n),l,h)*np.minimum(1,np.minimum(q*5,(n/sr-q)*5)),g)
def pops(a,b,n,g=.10,f0=500,f1=1500):
    for i in range(n):add(a+(b-a)*i/n+rng.uniform(0,.03),drop(rng.uniform(f0,f1)),g*rng.uniform(.5,1),rng.uniform(-.8,.8))
def gurgle(a,b,g=.12,rate=9):
    for i in range(int((b-a)*rate)):add(a+i/rate+rng.uniform(0,.06),squelch(rng.uniform(110,330),rng.uniform(.10,.22)),g*rng.uniform(.4,1.2),rng.uniform(-.7,.7))
def crack():t=T(.35);n=rng.standard_normal(len(t));return bp(n,500,7000)*(np.exp(-t*60)+.6*np.exp(-np.abs(t-.07)*120)+.4*np.exp(-np.abs(t-.15)*140))+.8*np.sin(2*np.pi*(110*t-90*t*t))*np.exp(-t*20)

def rip(d=.30):
    """a sticky tab: many tiny hooks letting go"""
    t=T(d);n=rng.standard_normal(len(t));r=np.zeros(len(t))
    for i in range(int(d*150)):
        k=int(rng.uniform(0,d)*sr);m=min(len(t)-k,int(.008*sr));r[k:k+m]+=np.exp(-np.arange(m)/sr*600)*rng.uniform(.4,1)
    return bp(n*(r*1.3+.25),1400,9500)*np.minimum(1,t*60)*np.minimum(1,(d-t)*25)*1.5
def stick():return bp(rng.standard_normal(int(.12*sr)),900,5000)*np.exp(-T(.12)*32)
for k in('feed','yel','why','blood','liver','bile','gut','baby','ba','keep','now','spill','ur','noth','pale','some','guess','blue','split','call','surg','well','only'):cut(c[k])
bed(0,c['blood'],200,900,.010)
# hook: two tabs rip, the front lifts
add(.05,rip(.32),1.0,.35);add(.05,thud(),.4,.3);add(.60,rip(.30),.95,-.35);add(.62,thud(),.35,-.3);add(.92,cloth(.4),.4)
x=c['feed']+.05
for i in range(3):add(x,squelch(230+30*(i%2),.13),.38);add(x+.1,drop(330),.15);x+=.33
add(c['yel']+.1,cloth(.4),.2);add(c['yel']+.45,ting((1320,1980)),.10);add(c['yel']+.9,cloth(.35),.14)
add(c['why']+.1,cloth(.8),.42);add(c['opening']+.10,breath(.34),.45);add(c['opening']+.14,whoosh(.3,300,3500),.3)
# old red cell cracks into grains
o=c['old']+.10;cr=o+.62;gurgle(c['blood'],c['liver'],.06,7);add(o+.1,squelch(150,.3),.4)
for i in range(6):add(o+.2+i*.07,snap(),.25,rng.uniform(-.4,.4))
add(cr,crack(),.9);add(cr,thud(),.6);grains(cr+.02,c['liver'],50,.32);pops(cr+.05,c['liver'],10,.12,800,1600)
# liver, bile, pipe, gut
grains(c['liver'],c['bile'],40,.26);pops(c['liver'],c['bile'],10,.10,700,1500);bed(c['liver'],c['bile'],90,320,.05)
gurgle(c['bile'],c['gut'],.17,11);bed(c['bile'],c['gut'],250,1500,.06);add(c['down'],whoosh(.7,200,2200,0),.3)
bed(c['gut'],c['baby'],200,1200,.06);gurgle(c['gut'],c['baby'],.18,11);add(c['col']+.15,squelch(140,.4),.4)
for i in range(4):add(c['col']+.15+i*.17,key(),.4)
# scar
gurgle(c['baby'],c['scar'],.14,10);bed(c['baby'],c['scar'],250,1500,.06)
def creak(d,f=90):t=T(d);r=np.sign(np.sin(2*np.pi*(f*t+25*np.sin(2*np.pi*1.3*t))));return bp(r*(.5+.5*rng.standard_normal(len(t))),250,1900)*np.sin(np.pi*t/d)**.6
add(c['scar'],creak(.9),.36);add(c['scar']+.1,creak(.7,60),.25,.3)
for i in range(8):add(c['scar']+.1+i*.09,squelch(170-10*i,.2),.35,.4*(-1)**i)
add(c['ba']-.12,thud(),.9);add(c['ba']-.12,snap(),.6);bed(c['ba'],c['keep'],80,240,.10);add(c['ba']+.15,creak(.5,70),.25)
gurgle(c['keep'],c['now'],.16,12);pops(c['keep'],c['now'],14,.12,350,900);bed(c['keep'],c['now'],80,300,.09)
x=c['now']+.05
while x<c['spill']-.15:add(x,thud(),.6);add(x,squelch(120,.3),.5);x+=.45
gurgle(c['now'],c['spill'],.14,10)
bed(c['spill'],c['ur'],150,900,.12);grains(c['spill'],c['ur'],44,.26);add(c['spill']+.02,rev(whoosh(.7,200,2400),.5,.4),.4);gurgle(c['spill'],c['ur'],.12,9)
# urine : drops into a cup, close and wet
for j in range(3):
    x=(int((c['ur'])*1.5-j*.37)//1)
    for n in range(0,60):
        tt=(n*1.3+.8-j*.37)/1.5
        if c['ur']+.05<tt<c['noth']-.1:add(tt,rev(drop(560-60*j),.4,.35),.36,.2*(j-1))
bed(c['dark']-.2,c['noth'],90,380,.10);add(c['dark']-.3,whoosh(.8,200,1500),.3)
add(c['noth'],rev(whoosh(.6,200,1500,0),.8,.6),.35);bed(c['noth'],c['pale'],90,400,.07);add(c['noth']+.5,squelch(110,.4),.25)
# reveal, chalk
add(c['pale']+.02,cloth(.3),.4);add(c['pale']+.25,shimmer(.7),.10);add(c['pale']+.3,whoosh(.7,200,1800,0),.3)
for i in range(5):add(c['pale']+.28+i*.13,key(),.4)
b=c['like']+.10;add(b-.2,whoosh(.25,500,5000),.35);add(b,snap(),.9);add(b,thud(),.55);add(b+.05,snap(),.5);grains(b,b+.4,30,.4)
# wrong answer
add(c['some']+.1,cloth(.4),.14);add(c['just'],snap(),.5);add(c['just']+.02,thud(),.3)
for d in(0,.16):add(c['past']+.0+d,whoosh(.16,900,6000),.45);add(c['past']+.08+d,snap(),.8)
for i in range(12):add(c['past']-.42+i*.075,snap(),.3,.4)
# blood tube
pops(c['guess']+.12,c['blue']-.3,18,.18,380,700);add(c['guess']+.05,ting((2100,3300)),.05);bed(c['guess']+.1,c['blue'],400,1800,.025);gurgle(c['guess']+.3,c['blue']-.2,.08,8)
# blue lamp
def hum(d):t=T(d);return (np.sign(np.sin(2*np.pi*100*t))*.3+rng.standard_normal(len(t))*.3)*np.minimum(1,np.minimum(t,d-t)*12)
add(c['blue']+.02,snap(),.7);add(c['blue']+.05,bp(hum(c['split']-c['blue']-.1),180,2400),.10)
for i in range(18):add(c['blue']+.2+i*.135,key(),.45,rng.uniform(-.6,.6));add(c['blue']+.2+i*.135,drop(1100),.05,rng.uniform(-.6,.6))
add(c['light']+.1,thud(),.5);add(c['light']+.6,thud(),.5)
# split
a=c['split']+.28;add(a,crack(),.5);add(a,whoosh(.4,400,4500),.45);add(a+.44,thud(),.5,-.5);add(a+.44,thud(),.5,.5);add(a+.45,ting((1800,2700)),.06)
gurgle(c['direct'],c['direct']+.75,.22,16);add(c['direct']+.05,whoosh(.7,200,2600),.3);add(c['direct']+.42,snap(),.6,.3)
for i in range(3):add(c['direct']+.8+i*.2,thud(),.4)
# phone buzz : a table rattle, no ring tone
for k in range(8):
    tt=k/1.6
    if c['call']-.3<tt+20*0<0:pass
n0=int(c['call']*1.6)
for n in range(n0,n0+4):
    x=n/1.6;d=.34
    if x+d>c['surg'] or x<c['call']-.05:continue
    t_=T(d);add(x,bp(np.sign(np.sin(2*np.pi*150*t_)),120,1500)*np.minimum(1,np.minimum(t_,d-t_)*60),.22);add(x,cloth(.2),.10)
add(c['call']+.03,snap(),.4)
# surgeon
add(c['surg']+.15,cloth(.3),.25);add(c['surg']+.42,squelch(120,.5),.6);add(c['surg']+.4,whoosh(.7,200,1500),.35);b=c['bowel']+.22;add(b,squelch(180,.3),.8);add(b,thud(),.6)
for j in range(7):add(b+j*.05,snap(),.5,-.3+.1*j)
gurgle(c['flow'],c['well'],.24,14);bed(c['flow'],c['well'],250,1800,.09);pops(c['flow'],c['well'],12,.10,500,1000)
for i in range(15):add(c['first']+.16+i*.033,key(),.4,-.3+.04*i)
add(c['well']+.1,breath(.7),.12);add(c['well']+.3,cloth(.4),.16)
add(c['only']+.05,cloth(.3),.3);add(c['tell'],thud(),.5)
e=c['end'];add(e+.02,cloth(.7),.5);add(e+.55,thud(),.4);add(e+.72,stick(),.8,-.3);add(e+.76,thud(),.4,-.3);add(e+.98,stick(),.8,.3);add(e+1.02,thud(),.4,.3)
done('/home/claude/px/vid/chalknappy/mix.wav',((c['blood'],c['liver']),(c['bile'],c['baby']),(c['keep'],c['ur'])))
