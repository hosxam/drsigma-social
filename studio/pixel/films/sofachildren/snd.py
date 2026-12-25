import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('sofachildren','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;lp=lambda a,b,k:a+(b-a)*k
def tick():t=T(.03);return bp(rng.standard_normal(len(t)),2200,5200)*np.exp(-t*170)
def cloth(d=.3):t=T(d);return bp(rng.standard_normal(len(t)),350,2600)*np.sin(np.pi*t/d)**2
def paper(d=.2):t=T(d);n=rng.standard_normal(len(t));return bp(n,1800,8500)*np.exp(-t*13)*(1+.7*np.sign(np.sin(2*np.pi*43*t)))*.5
def slam(g=1.):t=T(.45);n=rng.standard_normal(len(t));return g*(np.sin(2*np.pi*(120*t-90*t*t))*np.exp(-t*15)+bp(n,150,1500)*np.exp(-t*24)*.9)
def dish():t=T(.22);return (bp(rng.standard_normal(len(t)),3200,7800)*np.exp(-t*60)+.35*np.sin(2*np.pi*2350*t)*np.exp(-t*42))
def air(d=.6):t=T(d);return bp(rng.standard_normal(len(t)),1500,9000)*np.sin(np.pi*t/d)**2*(.6+.4*np.sin(2*np.pi*17*t))
def scuff():t=T(.16);return bp(rng.standard_normal(len(t)),400,2600)*np.sin(np.pi*t/.16)**1.3
def squelch(d=.3):t=T(d);n=rng.standard_normal(len(t));return bp(n,180,900)*np.exp(-t*9)*(.6+.4*np.sin(2*np.pi*(24*t-18*t*t)))+np.sin(2*np.pi*(260*t-330*t*t))*np.exp(-t*16)*.4
def bed_(a,b,g,l,h,w=1.2):
    d=b-a;n=int(d*sr);q=np.arange(n)/sr;e=np.minimum(1,np.minimum(q,d-q)*5);add(a,bp(rng.standard_normal(n),l,h)*e*(.7+.3*np.sin(2*np.pi*w*q)),g)
def clock(a,b,st=.5,g=.16):
    t=a;i=0
    while t<b:add(t,tick(),g*(1 if i%2 else .7),.5);t+=st;i+=1
for k in F.CUTS:cut(c[k] if isinstance(k,str) else k)
# living room: soft air, a clock, the plate
for a,b in((0,c['why']),(c['still'],D)):bed_(a,b,.022,200,900);clock(a+.2,b)
add(.04,cloth(.4),.5,-.4);add(.30,dish(),.45,-.4)
for i in range(3):add(.06+.11*i,air(.5),.50,-.3+.35*i);add(.14+.11*i,cloth(.25),.35,-.3+.35*i);add(.24+.11*i,thud(),.28,-.3+.35*i)
for i in range(3):add(c['only']+.14+.12*i,air(.55),.45,-.3+.35*i)
add(c['why']+.05,thud(),.4);bed_(c['why'],c['week'],.026,150,700);add(c['drug'],whoosh(.36,300,3500),.45,.4)
for i,g in enumerate((.6,.4,.3)):add(c['drug']+.30+.06*i,dish(),g*.5,.3);add(c['drug']+.30+.06*i,snap(),g,.3)
# the week
for i in range(7):add(c['week']+.02+.1*i,snap(),.55,-.3+.6*(i%2));add(c['week']+.02+.1*i,thud(),.20)
add(c['sharp']-.12,whoosh(.4,300,4200),.5);add(c['sharp']+.25,paper(.25),.45);clock(c['sharp'],c['next'],.5,.20)
add(c['next']-.05,whoosh(.45,200,1800),.55,.3);bed_(c['next'],c['stiff'],.07,150,650,.7);clock(c['next']+.2,c['stiff'],.11,.20)
add(c['stiff']+.05,squelch(.25),.35);add(c['stiff']+.12,thud(),.35)
t=c['stiff']+.1;i=0
while t<c['night']:add(t,scuff(),.50,-.2+.1*(i%5));add(t+.08,thud(),.14);t+=.445/2;i+=1
bed_(c['night'],c['go'],.03,90,400);add(c['night']+.1,breath(.5,0),.10)
for i in range(9):
    z=c['fights']-.10+i*.155
    if z<c['go']-.1:add(z,cloth(.22),.75,(-.5,.5)[i%2]);add(z+.05,thud(),.42,(-.4,.4)[i%2])
# into the brain
bed_(c['go'],c['dopa'],.05,200,1200,1.6);add(c['go'],whoosh(.95,250,5200),.7);add(c['go']+.78,squelch(.4),.35)
for i in range(4):add(c['clump']+.08+.2*i,rev(squelch(.3),.4,.3),.50,-.3+.2*i)
add(c['lewy']+.02,rev(slam(.8),.6,.3),.45)
for i in range(26):add(c['think']+.05+.03*i+.02,snap(),.20,float(rng.uniform(-.7,.7)))
add(c['think']+.1,rev(squelch(.4),.4,.3),.35);add(c['move'],whoosh(.45,250,4200),.55)
for i in range(9):add(c['move']+.40+.065*i,snap(),.35,float(rng.uniform(-.3,.3)))
add(c['there']+.12,rev(slam(.7),.6,.3),.4)
# oil drops
bed_(c['dopa'],c['lock'],.045,160,900,.9)
for a,k,b in F.DR:add(a,tick(),.25);add(a+.46,rev(drop(430),.4,.35),.60,-.4+.27*k);add(a+.50,squelch(.15),.25);add(a+.6,scuff(),.22,-.5)
for a,k in F.LID:add(a-.40,whoosh(.38,500,5200),.32,-.4+.27*k);add(a,slam(.8),.62,-.4+.27*k);add(a,snap(),.8,-.4+.27*k);add(a+.12,snap(),.3,-.4+.27*k)
for a,k,b in F.BL:add(a+.46,snap(),.8,-.4+.27*k);add(a+.46,thud(),.45,-.4+.27*k);add(a+.55,drop(700),.18,-.4+.27*k)
# he locks up, then it is undone
a=c['lock'];bed_(a,c['so'],.05,80,360,.4);n=9
for i in range(n):z=lp(a+.2,c['foot']+.6,i/n);add(z,snap(),.45+.03*i,-.4);add(z,squelch(.12),.20,-.4)
add(c['foot']+.62,rev(slam(1.),.6,.3),.75,-.3);add(c['so']+.05,paper(.16),.45);add(c['so']+.05,thud(),.4)
for d in(0,.16):add(c['so']+.30+d,whoosh(.16,900,6000),.5);add(c['so']+.39+d,snap(),1.);add(c['so']+.39+d,slam(.6),.5)
add(c['pat']+.05,whoosh(.6,250,3600,0),.5,-.3);add(c['pat']+.65,breath(.6),.14,-.3);add(c['pat']+.68,dish(),.3,-.3)
for z in(c['dem']+.22,c['vis'],c['sti']):add(z-.05,whoosh(.25,400,4200),.5);add(z+.13,snap(),.8);add(z+.13,thud(),.4)
add(c['lb'],rev(slam(.7),.4,.25),.40)
bed_(c['pain'],c['med'],.024,200,900);add(c['pain']+.05,paper(.18),.4);add(c['inf']+.05,tick(),.6);add(c['pain']+.5,cloth(.4),.3,.4)
for z in(c['fix']+.05,c['fix']+.28):add(z,scuff(),.5);add(z+.1,snap(),.8)
bed_(c['med'],c['still'],.024,200,900);add(c['med']+.1,cloth(.35),.2)
for z in(c['don']-.55,c['riv']-.38):add(z-.05,whoosh(.26,350,3200),.4);add(z+.23,slam(.8),.7);add(z+.23,paper(.12),.5);add(z+.42,thud(),.18)
add(c['help']+.02,scuff(),.5);add(c['help']+.18,snap(),.6)
add(c['still']+.15,cloth(.4),.35);add(c['still']+.8,dish(),.4,-.3);add(c['dont']+.1,breath(.7),.10)
for i in range(3):add(D-.62+.10*i,air(.45),.40,-.3+.35*i)
M='/home/claude/px/vid/sofachildren/';done(M+'mix.wav',())
subprocess.run(['ffmpeg','-v','error','-y','-i',M+'mix.wav','-af','aresample=192000,alimiter=limit=0.72:attack=2:release=60:level=false,aresample=48000','-ar','48000',M+'m2.wav'],check=True);import os;os.replace(M+'m2.wav',M+'mix.wav')
