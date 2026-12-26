import math,sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/squeezedcord')
import sndlib as L;L.load('squeezedcord','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F;c=F.c;DU=F.DUR
for k in F.CUTS_:cut(k)
def bed(a,b,l,h,g,p=0.):n=int((b-a)*sr);z=np.arange(n)/sr;add(a,bp(rng.standard_normal(n),l,h)*np.minimum(1,np.minimum(z*6,(n/sr-z)*6)),g,p)
def squish(d=.3,f=300):t=T(d);return bp(rng.standard_normal(len(t)),f,f*4)*np.sin(np.pi*t/d)**2*(1+.6*np.sin(2*np.pi*31*t))
def creak(d,f=38):t=T(d);return bp(np.sign(np.sin(2*np.pi*(f*t+20*t*t)))*rng.uniform(.6,1,len(t)),200,1100)*np.sin(np.pi*t/d)**1.2
def cloth(d):t=T(d);n=rng.standard_normal(len(t));return bp(n,900,5200)*(.55+.45*np.sin(2*np.pi*23*t))*np.sin(np.pi*t/d)**.7
def boom():t=T(.45);return np.sin(2*np.pi*(84*t-50*t*t))*np.exp(-t*10)
def step():t=T(.12);return bp(rng.standard_normal(len(t)),120,900)*np.exp(-t*40)+.9*np.sin(2*np.pi*(120*t-200*t*t))*np.exp(-t*34)
def crisp():t=T(.05);return bp(rng.standard_normal(len(t)),1800,7500)*np.exp(-t*85)
def zip_():t=T(.12);return bp(rng.standard_normal(len(t)),1500,6000)*np.sin(np.pi*t/.12)**2
def clack():t=T(.12);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*(55+i*9)) for i,f in enumerate((1430,2310,3870)))/3+bp(rng.standard_normal(len(t)),1500,7000)*np.exp(-t*130)*.6
def throb(t,g=.4):x=T(.16);add(t,np.sin(2*np.pi*(78*x-70*x*x))*np.exp(-x*20),g)
def scratch(d=.3):t=T(d);return bp(rng.standard_normal(len(t)),1500,5200)*np.sin(np.pi*t/d)**.6*(.6+.4*np.sin(2*np.pi*17*t))
def ticks(a,b,g0=.26):
    """signal ticks: as many as get through"""
    t=a
    while t<b-.08:s=F.sig(t);add(t,zip_(),g0*(.5+.5*s),rng.uniform(-.4,.4));t+=.20+.42*(1-s)
def fire(d):
    t=T(d);a=bp(rng.standard_normal(len(t)),180,1400)*np.sin(np.pi*t/d)*.5
    for i in range(int(40*d)):
        s=int(rng.random()*(len(t)-1200));g=T(.02);a[s:s+len(g)]+=bp(rng.standard_normal(len(g)),1200,7000)*np.exp(-g*250)*rng.uniform(.4,1.2)
    return a
room=lambda a,b:bed(a,b,140,520,.05)
# hook: lift, hang, thud
room(0,c['ago']);add(.0,cloth(.42),.7);add(.40,creak(.42,44),.4,.3);add(.93,step(),1.15);add(.94,boom(),.5);throb(.3,.4)
add(c['morn']+.05,cloth(.6),.6);add(c['morn']+.62,creak(1.2,36),.38,.3);D0=c['stairs']+.18;add(D0,cloth(.18),.5);add(D0+.13,step(),1.25);add(D0+.14,boom(),.65)
add(c['what']+.1,creak(.6,30),.35,.4);[throb(c['what']+.2+i*.5,.45) for i in range(2)];add(c['he']+.15,breath(.8),.10)
# road
bed(c['ago'],c['up'],90,320,.10);add(c['ago']+.05,whoosh(.7,200,1800),.3)
for i in range(5):add(c['prost']+.08*i,drop(300+30*i),.16,.1)
add(c['prost']+.1,squish(.4,260),.35);bed(c['veins'],c['settle'],260,900,.10)
for i in range(6):throb(c['veins']+.15+i*.85,.35)
add(c['up'],whoosh(1.3,220,2600),.55)
for i in range(5):add(c['few']+.05+i*.19,squish(.16,320),.42,.1*i-.2)
bed(c['settle'],c['pain'],90,300,.09)
for i in range(6):add(c['settle']+.18+i*.09,squish(.13,240),.45,.3-.1*i)
add(c['bone']-.02,scratch(.75),.38);add(c['bone']+.35,creak(.4,52),.35)
room(c['pain'],c['but']);[throb(c['pain']+.05+i*.5,.6) for i in range(2)]
# tunnel and cord
bed(c['but'],c['wire'],80,280,.10);add(c['tun']-.1,whoosh(.65,150,1700),.5);ticks(c['cord'],c['wire']);bed(c['wire'],c['now'],140,420,.07);add(c['wire'],whoosh(.85,500,4200),.35);ticks(c['wire']+.1,c['now'])
bed(c['now'],c['heavy'],80,260,.12);add(c['now']+.15,squish(1.2,170),.85);add(c['now']+.3,creak(1.1,24),.55);add(c['push'],boom(),.6);add(c['swell']+.05,squish(.7,240),.6);add(c['swell']+.1,creak(.6,34),.3);ticks(c['now'],c['heavy'],.30)
room(c['heavy'],c['blad']);add(c['heavy']+.02,cloth(.35),.6);add(c['heavy']+.69,step(),1.2);add(c['heavy']+.70,boom(),.55);add(c['numb']+.05,hiss(.55),.20);bed(c['blad'],c['old'],90,300,.10);add(c['blad']+.1,squish(.35,200),.45);throb(c['blad']+.15,.5)
room(c['old'],c['book']);add(c['old']+.3,breath(1.),.10)
# calendar
add(c['book']+.02,snap(),.45);add(c['book']+.08,scratch(.34),.6);add(c['book']+.60,whoosh(.16,900,6000),.45);add(c['book']+.70,snap(),.8);add(c['book']+.76,whoosh(.16,900,6000),.45);add(c['book']+.86,snap(),.8);add(c['book']+.62,fire(.72),.9)
bed(c['by'],c['today'],90,320,.09);add(c['by']+.1,creak(.7,60),.22,-.4);add(c['may'],whoosh(1.0,120,1500,0),.4)
room(c['today'],c['ster']);add(c['today']+.06,scratch(.28),.6)
# steroid, scan
bed(c['ster'],c['bring'],300,1200,.05);add(c['ster']+.02,whoosh(.26,400,3500),.35);add(c['ster']+.30,clack(),.9);add(c['ster']+.54,clack(),.5);add(c['ster']+.68,clack(),.28)
bed(c['bring'],c['mri'],80,260,.10);add(c['bring']+.1,squish(.8,260),.5);add(c['bring']+.1,whoosh(.9,150,1500,0),.35);ticks(c['bring'],c['mri'],.3)
bed(c['mri'],c['surg'],110,380,.13);add(c['mri'],servo(c['spine']+.25-c['mri']),.28);t_=c['spine']+.30
while t_<c['within']+.1:add(t_,thud(),.42);t_+=.125
add(c['spine']+.2,whoosh(.95,500,3800),.35);add(c['within']-.02,whoosh(.18,500,3500),.4);add(c['within']+.14,snap(),.6)
for i in range(7):add(c['within']+.22+i*.10,crisp(),.38,.4)
# free the cord
bed(c['surg'],c['past'],80,260,.10);add(c['surg']+.08,clack(),.4,.3);add(c['surg']+.12,whoosh(.5,250,2200),.45,.4);add(c['surg']+.35,squish(.5,240),.55);add(c['radi']+.36,hiss(1.2),.22);add(c['radi']+.36,servo(1.0),.12);add(c['radi']+.65,squish(.7,220),.5);add(c['free']+.1,whoosh(.8,300,3600),.45);ticks(c['free'],c['past'],.36)
bed(c['past'],c['weak'],90,300,.09);add(c['past']+.05,squish(.3,240),.35);add(c['weak']-.08,snap(),.6);add(c['weak'],cloth(.35),.5);add(c['weak']+.69,step(),1.);room(c['weak'],DU)
throb(c['emer']+.02,.75);throb(c['emer']+.5,.6);add(c['nota']+.02,snap(),.45);add(c['nota']+.28,whoosh(.16,900,6000),.45);add(c['nota']+.38,snap(),.8);add(c['nota']+.44,whoosh(.16,900,6000),.45);add(c['nota']+.54,snap(),.8)
add(c['still']+.1,creak(.5,30),.3,.4);add(c['still']+.05,cloth(.4),.25);add(c['keep']-.05,whoosh(.6,400,3600),.4);ticks(c['keep'],DU-.35,.34)
done('/home/claude/px/vid/squeezedcord/mix.wav',[(c['veins'],c['settle'])])
