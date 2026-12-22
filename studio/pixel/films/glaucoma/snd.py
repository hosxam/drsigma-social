import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('glaucoma','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;_w=whoosh
def whoosh(d=.4,l=300,h=3500,up=1):return _w(d,l,max(h,1500),up)
for k in('look','made','her','lights','bunch','tap','red','rain','pound','scan','nobody','stuck','dont','deeper','bring','laser','again','this'):cut(c[k])
def switch(t):                                   # heavy light switch, then the room hum dies
    add(t-.02,snap(),1.0);add(t,thud(),.75);add(t+.03,rev(thud(),.7,.5),.30);add(t+.02,whoosh(.55,150,1400,0),.22)
def creak(d=.9,f=210):t=T(d);k=np.sin(2*np.pi*(9+7*t/d)*t);return bp(rng.standard_normal(len(t))*np.clip(k,0,1)**6,f,f*6)*np.sin(np.pi*t/d)
def bub(f=520):t=T(.10);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*34)*np.minimum(1,t*500)
def tick():t=T(.03);return bp(rng.standard_normal(len(t)),2400,7000)*np.exp(-t*180)
def bubs(a,b,r,g,lo=420,hi=900):
    for t in np.arange(a,b,1/r):add(t+rng.uniform(0,.5/r),bub(rng.uniform(lo,hi)),g,rng.uniform(-.6,.6))
def climb(a,b,n,g=.16):
    for i in range(n):add(a+(b-a)*i/n,tick(),g*(.7+.6*i/n),.4)
def heart(t,g=.4):add(t,thud(),g);add(t+.16,thud(),g*.55)
# 1 hook
switch(.22);add(.34,whoosh(.7,180,1100),.20);climb(.6,c['look']-.15,18,.26);add(.75,creak(1.1,240),.30)
for t in np.arange(.9,c['look']-.1,.42):heart(t,.36)
# 2 globe turns
add(c['look']+.3,whoosh(1.2,200,1500),.24);add(c['side']+.1,whoosh(.6,300,2600),.26);add(c['side']+.7,snap(),.3)
# 3 fluid route
add(c['made']+.4,whoosh(.6,250,2000),.16);bubs(c['made']+.3,c['flows'],7,.13);bubs(c['flows'],c['corner'],8,.11,500,1000);bubs(c['corner'],c['her'],9,.10,700,1300);add(c['corner'],drop(620),.16)
# 4 corners
for j,t in enumerate((c['her']+.35,c['her']+.70)):add(t,whoosh(.3,600,4000),.16,-.2+.4*j);add(t+.33,snap(),.42)
add(c['never'],whoosh(.8,160,900,0),.20);bubs(c['her'],c['lights'],4,.06)
# 5 dark again
switch(c['lights']+.62);add(c['opens']-.2,whoosh(.9,180,1300),.20)
# 6 plug
add(c['bunch']+.15,creak(1.3,180),.55);add(c['bunch']+.5,creak(1.2,320),.30,.2);hit=c['plugs']+.35;add(hit-.25,whoosh(.25,200,900),.3);add(hit,thud(),.9);add(hit+.01,rev(snap(),.5,.4),.5);bubs(c['bunch'],hit-.3,5,.09);climb(hit,c['tap'],7)
# 7 pile up
n=int((c['hers']+.4-c['tap'])*14)
for i in range(n):k=i/n;add(c['tap']+(c['hers']+.4-c['tap'])*k**.8,bub(rng.uniform(420,760)+500*k),.08+.05*k,rng.uniform(-.7,.7))
climb(c['climbs'],c['hers']+.4,34,.20);add(c['climbs']+1.,creak(1.6,150),.40);add(c['normal'],snap(),.4);add(c['hers']+.35,thud(),.7);add(c['hers']+.38,rev(thud(),.8,.5),.3)
for t in np.arange(c['hers']+.5,c['red']-.1,.34):add(t,beep(1080,.08),.05,.3)
# 8 red, hard as stone: knock on stone
add(c['red']+.1,whoosh(.8,160,900,0),.25)
def knock():t=T(.09);return bp(rng.standard_normal(len(t)),900,2600)*np.exp(-t*85)+.8*np.sin(2*np.pi*410*t)*np.exp(-t*70)
for d,g in((0,.8),(.24,.6)):add(c['hard']+.55+d,knock(),g);add(c['hard']+.56+d,rev(knock(),.4,.4),g*.3)
# 9 street
add(c['rain'],whoosh(c['pound']-c['rain'],150,900),.22,.2);add(c['rain']+.1,shimmer(1.2),.05);add(c['rain']+.6,hiss(1.4),.03)
# 10 headache
t=c['pound']+.02
while t<c['scan']-.05:heart(t,.62);t+=1/1.75
add(c['vom']+.32,rev(knock(),.6,.5),.35);add(c['vom']+.25,whoosh(.5,180,800,0),.30)
# 11 scanner, nobody
for i in range(int((c['nobody']-c['scan'])*9)):add(c['scan']+i/9,thud(),.17);add(c['scan']+i/9+.05,tick(),.2)
add(c['scan'],servo(max(.4,c['nobody']-c['scan']-.05)),.07)
for d in(0,.16):add(c['nobody']+.25+d,whoosh(.16,900,6000),.45);add(c['nobody']+.31+d,snap(),.8)
for t in np.arange(c['nobody']+.55,c['stuck']-.1,1/1.7):heart(t,.42)
# 12 torch
add(c['stuck']+.05,snap(),.6)
for i in range(3):add(c['stuck']+.3+i*.6,whoosh(.5,400,2200,i%2),.14,(-.5,.5)[i%2])
# 13 never dilate
add(c['dont'],whoosh(.35,400,3000),.3);add(c['dont']+.35,snap(),.3);add(c['dont']+1.3,drop(480),.30)
x=max(c['dont']+.75,c['dil']-.55)
for d in(0,.16):add(x+d,whoosh(.16,900,6000),.5);add(x+.06+d,snap(),.9)
# 14 deeper
add(c['deeper']+.2,creak(1.0,150),.6);add(c['deeper']+.9,thud(),.9);climb(c['deeper']+.2,c['bring']-.1,12,.2)
for t in np.arange(c['deeper']+.3,c['bring']-.1,.34):add(t,beep(1080,.08),.045,.3)
# 15 down
add(c['drops']-.35,whoosh(.35,400,3000),.25)
for i in range(4):
    t=c['drops']+.5+i/1.5
    if t<c['laser']:add(t,drop(540),.34,-.3)
for i in range(2):add(c['acet']+.25+.18*i,knock(),.45,-.3)
climb(c['drops']+.3,c['laser']-.1,20,.18);add(c['drops']+.2,hiss(max(.4,c['laser']-c['drops']-.3)),.035)
# 16 laser
z=c['tiny']+.25;add(c['laser']+.3,servo(max(.3,z-c['laser']-.4)),.07);add(z-.15,zap(),.55);add(z+.1,zap(),.40);add(z+.35,zap(),.30);add(z,hiss(.9),.10);add(z+.7,rev(snap(),.5,.4),.4)
bubs(z+.75,c['again'],13,.12,520,1200);add(z+.75,whoosh(1.1,250,2200,0),.34);add(c['way']+.05,breath(1.0),.14)
# 17-18
switch(c['again']+.36);add(c['again']+.48,whoosh(.8,180,1100),.16);bubs(c['this'],D-.4,11,.13,520,1200);add(c['this']+.1,creak(.8,200),.22);add(c['this']+.9,breath(1.1),.13);add(D-.42,shimmer(.35),.05)
done('/home/claude/px/vid/glaucoma/mix.wav',((c['made'],c['her']),(c['tap'],c['red']),(c['laser'],c['again']),(c['this'],D)))
