import sys;sys.path.insert(0,'/home/claude/px')
import math,sndlib as L;L.load('wronglabel','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;U=rng.uniform
for k in('takes','why','saw','kilo','wrote','means','met','look','cells','noth','sug','starv','burnc','weight','vom','brea','t1','any','heavy','when','needs','ins','send','no','never','some'):cut(c[k])
cut(c['every']-.02);cut(c['look']+.72);cut(F.LOOP)
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def room(d,l=80,h=420):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t,d-t)*5)*(.8+.2*np.sin(2*np.pi*.4*t))
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def tock():return rev(nz(.08,500,2600,70)+.6*nz(.08,140,500,45),.25,.2)
def click():return nz(.06,900,4600,110)+.5*nz(.06,250,900,70)
def tick():return nz(.03,2200,6500,180)
def bub(f=300):t=T(.09);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*34)*np.minimum(1,t*300)
def page():return swish(.14,900,5200)
def slapS():return rev(nz(.16,700,5200,48)+.9*nz(.16,120,700,34),.25,.2)+0
def pop():return nz(.07,600,3800,95)+.7*nz(.07,180,700,60)
def rattle(n=5):
    o=np.zeros(int(.34*sr))
    for i in range(n):x=nz(.05,2600,8200,120);j=int(i*.055*sr);o[j:j+len(x)]+=x*U(.6,1.)
    return o
def cubes(a,b,n,g=.2):
    for i in range(n):add(a+(b-a)*(i+U())/n,nz(.04,1800,7000,130)*U(.6,1.1)+0,g,U(-.6,.6))
def crossed(x):
    for d in(0,.16):add(x+d-.02,whoosh(.14,900,6000),.42);add(x+.05+d,snap(),.8)
def marker(x):add(x,swish(.18,1500,6500),.35,-.2)
def under(a,b,g=.2):add(a,room(b-a,60,300),g)
def wood():return rev(nz(.12,160,1300,34),.2,.2)
# hook
add(0,swish(.14,700,3600),.4);add(.13,slapS(),1.15);add(.14,thud(),.6);add(.17,whoosh(.18,300,2400),.35)
for i,x in enumerate(F.SLIP):add(x,click(),.95,.1);add(x+.02,swish(.09,900,4200),.5,.2)
add(.62,swish(.3,250,1300),.2)
# tablet, strip
add(c['takes'],room(c['every']-c['takes'],150,900),.07);add(c['takes']+.1,swish(.45,250,1500),.32,.2);add(c['takes']+.85,nz(.09,200,1100,40),.5)
b=c['every']-.02;per=(c['why']-b-.12)/9
for i in range(9):add(b+i*per,pop(),.8,-.3 if i%2 else .3)
add(c['why']+.15,breath(1.0,0),.22)
# clinic file
marker(c['saw']+.12);marker(c['saw']+.32);add(c['kilo']+.05,wood(),.6);add(c['kilo']+.2,rattle(3),.25,.4);marker(c['wrote']+.05);add(c['typ']-.28,swish(.26,500,2600),.4,.3);add(c['typ']-.02,slapS(),1.1);add(c['typ'],thud(),.5)
# door: keys, not listening; tablet; door opens
under(c['means'],c['look']);
for i in range(5):add(c['means']+.15+i*.52,rattle(4),.42,.35)
for i in range(4):add(c['but']+.1+i*.31,wood(),.42,-.1)
h=c['met']+.42;add(h-.35,swish(.35,300,2200),.4,.4);add(h,wood(),.95,.3);add(h+.02,click(),.8,.3);add(h+.08,rev(nz(.5,140,900,6),.4,.3),.42);cubes(h+.3,c['look'],12,.24)
# travel in
under(c['look'],c['cells'],.24);add(c['look']+.1,whoosh(.6,120,1600),.5);add(c['cells']-.4,whoosh(.42,200,2600),.5)
# workshop
under(c['cells'],c['noth'],.22);t=T(c['soon']-c['cells']);hum=bp(rng.standard_normal(len(t)),110,360)*(.6+.4*np.sin(2*np.pi*4*t)**2)*np.linspace(1,.2,len(t));add(c['cells'],hum,.28)
for i in range(9):add(c['cells']+.1+i*.19,nz(.05,2600,7600,120),.22,U(-.5,.5))
add(c['imm']+.05,whoosh(.9,100,1700),.42)
g,s=c['taking'],c['soon']
for i in range(11):add(g+(s-g)*(i/11)**.8,click()*1.+0,.62,U(-.6,.6));add(g+(s-g)*(i/11)**.8+.01,nz(.09,120,500,40),.4)
for i in range(6):add(s+i*.08,click(),.45,U(-.6,.6))
add(c['noth']-.12,rev(thud(),.4,.4),.6)
# knocks on a dead door, sugar
under(c['noth'],c['starv'],.22)
q=c['noth']+.28+math.pi/18 if 0 else c['noth']+.45
while q<c['sug']-.05:add(q,wood(),.85,.2);q+=.349
cubes(c['sug'],c['starv'],46,.26)
for i in range(4):add(c['cant']+.1+i*.31,wood(),.34,-.1)
add(c['starv'],room(c['burnc']-c['starv'],130,700),.08);t=T(.8);add(c['starv']+.45,bp(rng.standard_normal(len(t)),70,260)*np.sin(np.pi*t/.8)**2*(.6+.4*np.sin(2*np.pi*9*t)),.65)
# fire, acid
t=T(c['weight']-c['burnc']);fire=bp(rng.standard_normal(len(t)),180,1500)*(.6+.4*np.sin(2*np.pi*3.1*t+np.sin(9*t)))*np.minimum(1,np.minimum(t*4,(t[-1]-t)*4));add(c['burnc'],fire,.34)
for i in range(26):add(c['burnc']+U(0,2.6),nz(.03,1500,7000,200),.35*U(.5,1.2),U(-.6,.6))
for i in range(16):add(c['acid']+U(0,1.3),bub(U(200,480)),.16,U(-.5,.5))
# falling weight, sink, breath
add(c['weight']+.12,swish(.9,200,1100),.32);
for i in range(5):add(c['weight']+.2+i*.16,tick(),.4,.4)
t=T(c['brea']-c['vom']);add(c['vom'],bp(rng.standard_normal(len(t)),700,4200)*np.minimum(1,np.minimum(t*8,(t[-1]-t)*8)),.13);add(c['vom']+.12,breath(.42,0),.5);add(c['vom']+.15,nz(.3,130,600,9),.4)
w=1/.95
for i in range(2):add(c['brea']+i*w,breath(w*.5),.62);add(c['brea']+(i+.5)*w,breath(w*.5,0),.50)
# type one, ages, heavy
add(c['t1']+.17,slapS(),1.1);add(c['t1']+.18,thud(),.55)
for i in range(4):add(c['any']+i*.17+.1,nz(.12,120,800,36),.5,-.5+i*.33)
add(c['heavy']+.03,tock(),.6);crossed(c['prot'])
# signs, label lifts
marker(c['wl']);marker(c['keto']);t=T(.5);add(c['trust']+.05,bp(rng.standard_normal(len(t)),1300,6500)*np.minimum(1,t*20)*np.clip(1-t/.5,0,1)*(.5+.5*np.abs(np.sin(2*np.pi*17*t))),.55,.2)
# hospital, insulin
add(c['needs'],room(c['ins']-c['needs'],150,800),.10);add(c['needs']+.15,click(),.35,-.3);add(c['needs']+.5,click(),.35,-.3)
add(c['ins']+.05,rattle(5),.5,.3);add(c['ins']+.10,click(),.8,.3);add(c['ins']+.14,rev(nz(.5,140,900,6),.4,.3),.5);cubes(c['ins']+.3,c['send'],16,.26)
# tube, tablet bounces, strip, peel, loop
add(c['send']+.02,swish(.4,300,2000),.4);add(c['send']+.45,rev(nz(.12,1400,5200,38),.25,.3),.5);beads=[add(c['send']+.5+i*.07,bub(U(260,520)),.12,U(-.6,.6)) for i in range(9)]
for q_,g_ in((.42,.9),(.72,.55),(1.02,.4)):add(c['no']+q_,wood(),g_,.3-q_*.6);add(c['no']+q_,nz(.05,1200,4200,90),g_*.5)
add(c['never']+.1,swish(.9,1500,6500),.22);add(c['never']+.05,tock(),.5)
t=T(.75);add(c['some']+.1,bp(rng.standard_normal(len(t)),1300,6500)*np.minimum(1,t*14)*(.5+.5*np.abs(np.sin(2*np.pi*14*t))),.42,.2);add(c['some']+.88,page(),.45);add(c['some']+1.25,swish(.25,400,2200),.3,-.4)
add(F.LOOP+.02,whoosh(.32,250,2600),.42,.2)
done('/home/claude/px/vid/wronglabel/mix.wav',[(c['means'],c['starv']),(c['ins'],c['send'])])
