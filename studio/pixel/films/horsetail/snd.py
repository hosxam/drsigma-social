import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('horsetail','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import math
c=C;U=rng.uniform;nz=lambda d:rng.standard_normal(int(d*sr))
for k in('cord','horse','legs','skin','disc','pain','this','whole','quiet','start','wipe','both','call','pk','wait','lose','hosp','scan','crush','shy','ask'):cut(c[k])
env=lambda t,d,a=.02,r=.05:np.clip(t/a,0,1)*np.clip((d-t)/r,0,1)
def slap():t=T(.22);return bp(nz(.22),500,5200)*np.exp(-t*38)+.9*np.sin(2*np.pi*(120*t-120*t*t))*np.exp(-t*30)
def hum(d,f=100):t=T(d);return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*3*t)+.25*np.sign(np.sin(2*np.pi*f*t)))*env(t,d,.03,.08)
def creak(d=.35):t=T(d);return bp(np.sign(np.sin(2*np.pi*(62+30*t/d)*t)),500,2600)*env(t,d,.03,.1)
def knock(g=.3):t=T(.07);return bp(nz(.07),250,1500)*np.exp(-t*75)
def squish(d=.4):t=T(d);return bp(nz(d),160,900)*np.sin(np.pi*t/d)**2+.5*bp(nz(d),900,3200)*np.sin(np.pi*t/d)**4*(.6+.4*np.sin(2*np.pi*23*t))
def lampoff():t=T(.18);return bp(nz(.18),1500,7000)*np.exp(-t*70)*.8+np.sin(2*np.pi*(190*t-380*t*t))*np.exp(-t*22)
def rustle(d=.35):t=T(d);return bp(nz(d),1800,8500)*env(t,d,.03,.12)*(.5+.5*np.abs(np.sin(2*np.pi*(9+4*t)*t)))
def hair(d=.8):t=T(d);return bp(nz(d),700,4200)*np.sin(np.pi*t/d)**2*(.7+.3*np.sin(2*np.pi*31*t))
def pulse(a,b,per=.70,g=.14):
    for t in np.arange(a,b,per):add(t,thud(),g)
# 1 the chair, the door
add(0,rustle(.34),.22);add(.32,creak(.30),.14);add(.34,thud(),.75);add(.40,snap(),.45,.4);add(.40,hum(c['cord']-.45),.018,.3);pulse(.75,c['but']-.1,.62,.2);add(c['but'],whoosh(.45,250,2200),.25);add(c['toi']+.02,whoosh(.45,300,3000),.32);add(c['toi']+.4,thud(),.35)
# 2 down the spine
for i in range(7):add(c['cord']+.12+i*.17,knock(),.20,-.3+.1*i)
add(c['short']+.02,whoosh(.5,200,1800),.22);add(c['short']+.36,snap(),.55,.3)
for t in np.arange(c['below'],c['horse']-.1,.26):add(t,knock(),.13,U(-.4,.4))
add(c['below']+.1,hair(1.3),.12);add(c['loose'],hair(.9),.15);add(c['horse']+.05,hair(.55),.34,.2);add(c['horse']+.60,hair(.5),.26,-.2);add(c['horse']+.2,breath(.5,0),.10,-.3)
# 3 the threads
add(c['legs']+.05,whoosh(.8,400,4200),.22)
for t in np.arange(c['legs']+.3,c['skin'],.30):add(t,drop(620),.05,U(-.5,.5))
for k,p in(('blad',-.4),('bow',.4)):add(c[k]+.12,drop(420),.20,p);add(c[k]+.20,snap(),.35,p)
add(c['skin']+.08,creak(.40),.12);add(c['skin']+.12,hiss(.6),.03);add(c['disc']-.5,drop(520),.14)
# 4 the slip
add(c['disc']+.05,whoosh(.35,200,1500),.22);add(c['slip'],squish(.35),.35);add(c['one']+.05,squish(.95),.45,.3);add(c['pin']+.20,slap(),.40,.4);pulse(c['pin']+.45,c['pain']-.1,.45,.2)
add(c['pain']+.05,zap(),.20,.3);pulse(c['pain']+.4,c['this']-.1,.55,.2);add(c['sci'],snap(),.35,-.4)
for i in range(4):add(c['sci']+.05+i*.05,key(),.35,-.5)
# 5 the burst
add(c['burst']-.05,squish(.35),.7);add(c['burst']+.14,slap(),.75);add(c['burst']+.14,thud(),.9);add(c['whole'],squish(.45),.55);add(c['whole']+.30,thud(),.8);add(c['whole']+.45,whoosh(.6,200,1600,0),.25)
for t in np.arange(c['quiet']+.05,c['goes'],.16):add(t,drop(480),.09,U(-.3,.3))
for a in(c['goes']+.05,c['numb']+.62,c['weak']+.02):add(a,lampoff(),.60,-.4)
for i in range(3):add(c['start']+.24*(i+1),knock(),.24,.4)
add(c['start']+.1,hiss(.6),.018)
add(c['wipe']+.02,rustle(.38),.42);add(c['wipe']+.42,snap(),.25)
t=c['numb']+.1
while t<c['both']-.1:add(t,bp(nz(.03),1500,6000)*np.exp(-T(.03)*170),U(.06,.16),U(-.5,.5));t+=U(.03,.09)
add(c['both']+.1,rustle(.4),.16);add(c['weak']+.12,rustle(.25),.2);add(c['weak']+.25,thud(),.6);add(c['weak']+.27,creak(.3),.10)
add(c['call'],whoosh(.5,150,1500,0),.28);add(c['name'],thud(),.7);add(c['name']+.02,slap(),.35)
# 6 pills, clock, loss
for i in range(9):add(c['pk']+.35+i*.13,knock(),.30,U(-.5,.5));add(c['pk']+.36+i*.13,key(),.45,U(-.5,.5))
for d in(0,.16):add(c['free']+.12+d,whoosh(.16,900,6000),.42);add(c['free']+.18+d,snap(),.75)
for i in range(9):add(c['wait']+.06+i*.11,snap(),.30+.03*i,(-.2,.2)[i%2])
add(c['wait']+.05,whoosh(.85,250,2400),.16);add(c['lose']+.40,lampoff(),.55,.4);add(c['use']+.2,creak(.4),.14)
for i in range(4):add(c['use']+.22+i*.10,slap(),.22,(-.4,.4)[i%2])
# 7 hospital
add(c['hosp']+.25,servo(1.6),.09)
for t in np.arange(c['mri'],c['scan']-.05,.18):add(t,knock(),.34);add(t,hum(.09,92),.05)
add(c['scan'],hum(c['crush']-c['scan'],70),.016);add(c['fine'],snap(),.5)
for d in(0,.16):add(c['clear']+.07+d,whoosh(.16,900,6000),.42);add(c['clear']+.13+d,snap(),.75)
pulse(c['crush']+.2,c['surg']-.1,.50,.26);add(c['surg']+.10,squish(.8),.38);add(c['surg']+.15,whoosh(.8,250,2600,0),.24);add(c['surg']+.92,breath(.5,0),.10)
# 8 back in the chair
add(c['shy']+.2,breath(.8,0),.12);add(c['say']+.45,rustle(.2),.08);add(c['ask']+.08,snap(),.6,.4);add(c['ask']+.08,hum(1.1),.022,.3);add(c['ask']+.1,thud(),.4);add(D-.26,rustle(.24),.2);add(D-.25,creak(.22),.10)
done('/home/claude/px/vid/horsetail/mix.wav')
