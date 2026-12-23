import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('latebill','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import numpy as np
c=C;R=lambda:rng.random();U=lambda a,b:rng.uniform(a,b)
for k in('his','two','why','strep','body','but','germ','stuck','imm','swell','red','urine','brown','less','eyes','press','uti','nogerm','anti','look','one','used','recent','salt','ctrl','watch','most','doc','party','weeks','kid'):cut(c[k])
def nz(d,l,h,k):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*k)
def tk(t,g=.06,p=0):add(t,nz(.018,1800,5200,200),g,p)
def pop(t,g=.05,p=0,f=520):add(t,drop(f),g,p)
def glass(t,g=.3,p=0):add(t,nz(.07,2600,7000,60),g,p);add(t,nz(.05,500,1600,80),g*.8,p)
def scrib(t,g=.2):add(t,nz(.05,1500,5200,45),g);add(t+.06,nz(.09,1500,5200,30),g)
def flow(a,b,g=.07):x=T(b-a);add(a,bp(rng.standard_normal(len(x)),160,620)*(.6+.4*np.sin(2*np.pi*1.7*x))*np.minimum(1,np.minimum(x,b-a-x)*8),g)
def bub(a,b,per,g=.045,f=360):
    for t in np.arange(a,b,per):pop(t+.02*R(),g,U(-.6,.6),f+150*R())
def days(a,b):
    for i in range(14):add(a+(b-a)*i/14,nz(.05,900,4200,60),.24,-.4+.06*i)
def tickok(t):add(t,nz(.06,1400,5200,50),.3);add(t+.08,nz(.12,1600,6000,28),.34)
# hook: the cup is set down, brown rushes through it
glass(.0,.5);add(.03,thud(),.45);add(.05,whoosh(.42,250,3000),.5);bub(.08,.62,.035,.09,300)
add(c['his'],breath(.5),.12);tickok(c['healed']+.12);days(c['two']+.05,c['two']+.85)
add(c['why']+.05,thud(),.3);add(c['cola']-.22,whoosh(.3,400,3600),.35,.4);glass(c['cola']+.02,.5,.4);add(c['cola']+.06,hiss(.5),.10,.3)
for t in(c['cola']+.10,c['cola']+.18):glass(t,.14,.4)
# rewind, strep
days(c['strep']-.02,c['strep']+.40);add(c['strep'],whoosh(.42,300,5000,0),.35);bub(c['strep']+.2,c['body'],.06,.05,420)
# the fight
for i in range(5):add(c['body']+.12+i*.22,nz(.16,120,700,22),.30,(-.5,.5)[i%2])
bub(c['body']+.1,c['won'],.07,.04,300);add(c['won'],thud(),.7);add(c['won'],nz(.3,600,5200,12),.5)
for i in range(18):tk(c['won']+.03+i*.022,.14,U(-.6,.6))
tickok(c['won']+.12)
flow(c['but'],c['stuck'],.12);bub(c['but']+.1,c['stuck'],.09,.05,520)
for i in range(23):tk(c['stuck']+.42+i*.03,.16,U(-.4,.4));pop(c['stuck']+.42+i*.03,.04,U(-.4,.4),620)
# the attack on the wall
flow(c['imm'],c['swell'],.09)
for i in range(6):add(c['imm']+.2+i*.17,whoosh(.18,900,4500),.07,U(-.5,.5))
for i in range(12):t=c['att']+.42+i*.115;add(t,snap(),.22,U(-.4,.4));add(t,nz(.12,2200,7000,30),.07,U(-.4,.4))
for i in range(28):tk(c['att']+.5+i*.055,.10,U(-.5,.5))
for i in range(4):add(c['lumps']+.02+i*.16,nz(.20,110,560,16),.36,(-.4,-.1,.2,.4)[i])
add(c['swell']+.10,bp(rng.standard_normal(int(.95*sr)),90,420)*np.linspace(.2,1,int(.95*sr))**1.5,.30)
add(c['leak'],nz(.22,200,1800,18),.45);bub(c['leak']+.05,c['red'],.075,.09,300)
flow(c['red'],c['urine'],.10)
for t in np.arange(c['red']+.15,c['urine']-.1,.27):add(t,nz(.14,220,1100,20),.24,U(-.4,.4));pop(t+.10,.10,U(-.4,.4),260)
bub(c['urine'],c['brown'],.05,.07,280);add(c['urine'],whoosh(.7,180,1400),.25)
add(c['brown']+.06,nz(.35,300,1600,9),.22);bub(c['brown']+.2,c['less'],.17,.09,340)
# water stays; drips slow down
t=c['less']+.1;g_=.13
while t<c['eyes']-.05:pop(t,.14,0,460);t+=g_;g_*=1.32
add(c['less']+.2,bp(rng.standard_normal(int(1.2*sr)),130,520)*np.linspace(.1,1,int(1.2*sr)),.16)
add(c['eyes']+.05,breath(.8),.14);add(c['morn'],nz(.3,900,3500,12),.05)
# cuff pumping, needle
def pump(a,n,per,g=.3):
    for i in range(n):add(a+i*per,breath(per*.8),g,.2);add(a+i*per,nz(.05,300,900,60),g*.5,.2)
pump(c['press']+.12,4,.27);[tk(c['press']+.15+i*.06,.10,.3) for i in range(18)]
add(c['uti'],thud(),.35);glass(c['uti']+.04,.2)
for i in(-.45,-.29):scrib(c['kill']+i,.55)
bub(c['nogerm']+.1,c['anti'],.21,.035,240)
# capsule bounces
for t0 in(c['anti']+.12,c['anti']+1.0):add(t0,whoosh(.26,500,3600),.32);add(t0+.26,thud(),.6);add(t0+.26,nz(.08,900,3400,50),.5);add(t0+.32,whoosh(.4,500,2600,0),.16)
add(c['look']-.1,whoosh(.3,300,2800),.35);glass(c['look']+.14,.4);bub(c['look']+.3,c['one'],.12,.035,420)
flow(c['one'],c['used'],.10)
for i in range(6):t=c['low']-.38+i*.11;tk(t,.22,.5-.15*i);pop(t,.10,.5-.15*i,520-45*i)
add(c['low']+.32,thud(),.45)
for i in range(9):add(c['used']+.35+i*.10,snap(),.2,U(-.4,.4));tk(c['used']+.36+i*.10,.14,U(-.4,.4))
for k in('recent','andlow'):add(c[k],snap(),.6);add(c[k]+.02,nz(.12,300,2000,30),.3)
add(c['ans']+.10,thud(),.5);tickok(c['ans']+.12)
for i in range(16):add(c['salt']+.15+i*.045,nz(.05,3500,9500,70),.10,-.3)
add(c['salt']+.35,whoosh(.45,300,2200,0),.2,-.3);glass(c['salt']+.86,.22,-.3);add(c['fluid'],whoosh(.4,300,2200,0),.2,.3);glass(c['fluid']+.41,.3,.3)
add(c['ctrl']+.1,hiss(.8),.12,.3);[tk(c['ctrl']+.1+i*.075,.10,.3) for i in range(11)]
add(c['watch']+.05,servo(.8),.025);flow(c['watch'],c['most'],.06)
bub(c['most']+.05,c['doc']-.1,.07,.05,460);tickok(c['heal']+.05)
glass(c['doc']+.08,.4);add(c['today']-.55,thud(),.45);add(c['today']-.55,snap(),.6)
# the party: paper blower, crackle, small steps. no tune
def blower(t,g=.10,p=0):x=T(.34);add(t,bp(np.sign(np.sin(2*np.pi*230*x))*(.7+.3*rng.random(len(x))),350,1700)*np.minimum(1,np.minimum(x*30,(.34-x)*8)),g,p)
blower(c['party']+.08,.12,-.4);blower(c['party']+.52,.10,.4)
for i in range(34):add(c['party']+.05+i*.027,nz(.03,2200,8000,110),.10+.10*R(),U(-.7,.7))
for t in np.arange(c['party'],c['weeks'],.35):add(t,nz(.08,150,700,45),.2)
days(c['weeks']+.02,c['kid']-.12)
# the till roll
for i in range(15):add(c['kid']+.06+i*.044,nz(.034,1200,4800,90),.34,.1)
add(c['bill']+.10,nz(.16,1800,7000,24),.55);add(c['bill']+.02,thud(),.55)
E0=D-.44;add(E0+.02,whoosh(.2,300,2600),.25);glass(E0+.20,.4);add(E0+.20,thud(),.35)
done('/home/claude/px/vid/latebill/mix.wav',((c['strep'],c['stuck']),(c['imm'],c['urine']),(c['one'],c['recent'])))
