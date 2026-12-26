import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('fullminute','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C
def tock(f=900,k=55):t=T(.09);return (np.sin(2*np.pi*f*t)*.7+bp(rng.standard_normal(len(t)),800,4200)*.5)*np.exp(-t*k)
def cough(t,g):
    q=T(.20);n=rng.standard_normal(len(q));add(t,rev((bp(n,700,2600)*np.exp(-q*22)+.5*bp(n,2400,5600)*np.exp(-q*30)+.35*np.sin(2*np.pi*(520*q-520*q*q))*np.exp(-q*26))*np.minimum(1,q*400),.25,.2),g)
def air(a,d,l=400,h=2200,g=.2,p=0):t=T(d);add(a,bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**1.3,g,p)
def wet(f=230,d=.16):t=T(d);return (np.sin(2*np.pi*(f*t+900*t*t))*.6+bp(rng.standard_normal(len(t)),250,1500)*.6)*np.exp(-t*24)*np.minimum(1,t*300)
def pops_(a,b,n,g=.10,f0=500,f1=1500):
    for i in range(n):add(a+(b-a)*i/n+rng.uniform(0,.03),drop(rng.uniform(f0,f1)),g*rng.uniform(.5,1),rng.uniform(-.8,.8))
for k in('doc','tum','go','tiny','oxy','but','so','thats','age','clip','xr','pn','anti','cd','hosp','end','little'):cut(c[k])
cough(.20,.62);cough(1.05,.5)
# each breath: soft air in and out, and a click as the counter turns
ts=np.arange(0,D-.45,1/240);ns=np.array([F.Nt(x) for x in ts]);vis=lambda t:t<c['go'] or c['so']<t<c['fast'] or t>c['end']
for i in range(1,47):
    k=np.searchsorted(ns,i-.5)
    if k<len(ts):
        t=ts[k];add(t,tock(1150 if i<40 else 1500,70),.30 if vis(t) else .12,.35)
        if vis(t):air(t-.45,.5,500,2400,.10);air(t+.05,.55,300,1500,.08)
add(c['go']+.05,whoosh(1.7,160,2400),.42);air(c['go']+.2,1.3,300,1600,.14)
pops_(c['tiny'],c['tiny']+.8,7,.12,500,1000);air(c['air'],.85,400,2600,.26);add(c['air']+.1,wet(180,.3),.2)
pops_(c['oxy']+.2,c['but']-.1,14,.12,900,1900);air(c['oxy'],1.6,200,900,.12)
for i in range(10):add(c['germs']+.09*i,wet(rng.uniform(250,520),.11),.16,rng.uniform(-.6,.6))
for i in range(9):add(c['fill']+.13*i,wet(150+20*i,.2),.24,.3);pops_(c['fill'],c['so'],10,.09,260,600)
for i in range(4):add(c['so']+.35+i*.16,thud(),.16,-.2)
for i in range(4):add(c['she']+i*.14,tock(700+90*i),.22,.2)
add(c['fast'],thud(),.55);add(c['fast']+.03,rev(snap()),.4)
for i in range(3):add(c['fast']+.12+i*.08,snap(),.22,-.2+.2*i)
add(c['means'],thud(),.6);add(c['means'],rev(tock(420,30)),.35)
add(c['clip']+.15,snap(),.6,.3);add(c['clip']+.17,tock(600),.45,.3)
for i in range(2):add(c['clip']+.42+.42*i,beep(880,.06),.05,.3)
add(c['xr']+.05,rev(bp(rng.standard_normal(int(.3*sr)),200,2600)*np.exp(-T(.3)*12)),.4);add(c['xr']+.12,snap(),.35)
add(c['notf'],thud(),.4);add(c['notf']+.35,whoosh(.16,600,5000),.45);add(c['notf']+.51,whoosh(.16,600,5000),.45);add(c['notf']+.45,thud(),.45)
add(c['cant']+.05,wet(300,.2),.3,-.4);add(c['cant']+.14,wet(240,.2),.3,.4)
for i in range(3):add(c['drink']+.15+i*.42,wet(330+30*i,.13),.24)
add(c['anti']+.16,thud(),.5);add(c['anti']+.16,rev(tock(1900,30)),.35);add(c['anti']+.55,tock(2600,40),.15,.4)
for i,k in enumerate(('cd','sl','bl','lo')):add(c[k]+.10,thud(),.6);add(c[k]+.10,rev(tock(330,35)),.35,-.4+.8*(i%2))
air(c['hosp']+.08,.6,250,2200,.40);add(c['hosp']+.62,thud(),.5);add(c['hosp']+.05,tock(500),.4)
add(c['end']+.04,rev(thud()),.7);add(c['end']+.05,snap(),.4)
for i in range(6):add(F.RST+.05*i,tock(900-60*i,80),.16)
done('/home/claude/px/vid/fullminute/mix.wav',[(c['oxy'],c['so'])])
