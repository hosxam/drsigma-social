import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('goodbyerash','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import numpy as np
c=C;U=lambda a,b:rng.uniform(a,b)
for k in('one','caught','mult','brain','play','anti','drop','skin','chest','so','seem','allergy','look','happy','fades','fit','wake','glass','wait','end'):cut(c[k])
def nz(d,l,h,k):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*k)
def pop(t,g=.08,p=0,f=520):add(t,drop(f),g,p)
def clunk(t,g=.4,p=0):add(t,nz(.14,120,700,26),g,p);add(t+.01,nz(.05,900,3600,70),g*.7,p)
def clap(t,g=.4):add(t,nz(.07,700,3600,60),g);add(t+.006,nz(.05,1500,6000,80),g*.5)
def squish(t,g=.25,p=0):x=nz(.20,180,1100,14);add(t,x,g,p);add(t+.02,drop(230),g*.4,p)
def fall(t,d=.5,g=.4):add(t,whoosh(d,250,3200,0),g);add(t+d-.05,thud(),g*1.1)
def bed(a,b,l,h,g):x=T(b-a);add(a,bp(rng.standard_normal(len(x)),l,h)*np.minimum(1,np.minimum(x*5,(b-a-x)*5)),g)
def heart(a,b,s=.5,g=.22):
    for t in np.arange(a,b,s):add(t,thud(),g);add(t+.15,thud(),g*.55)
# hook: the column falls, spots pop up
fall(.10,.52,.5)
for i in range(14):pop(.24+i*.05,.10,U(-.5,.5),380+40*(i%6))
add(c['why']+.05,nz(.3,900,4200,9),.14);[pop(c['spots']+i*.06,.10,U(-.5,.5),420+50*(i%5)) for i in range(8)]
for i in range(5):add(c['one']+.02+i*.085,nz(.06,1500,6000,50),.34,.3)       # calendar leaves turn back
[clunk(c['one']+.5,.18,-.2)]
# spoon, drop, virus
add(c['caught']+.05,whoosh(.35,500,4000),.32,.3);add(c['caught']+.40,nz(.10,2600,8000,40),.22);pop(c['caught']+.75,.30,0,300);squish(c['caught']+.85,.34);[pop(c['saliva']+.1+i*.15,.08,U(-.5,.5),260+40*(i%4)) for i in range(9)]
# it multiplies: twice as many each time
bed(c['mult'],c['brain'],80,320,.16)
for g_,n in enumerate((1,2,4,8,14)):[squish(c['mult']+.08+g_*.24+i*.015,.24/np.sqrt(n),U(-.6,.6)) for i in range(n)]
# thermostat
for i in range(12):add(c['brain']+.2+i*.11,snap(),.20+.02*i,.3)
bed(c['brain'],c['play'],60,200,.22);add(c['forty']-.05,thud(),.7);bed(c['forty'],c['play'],1400,5200,.05);heart(c['brain']+.1,c['play'],.42,.20)
for t in np.arange(c['play']+.1,c['anti']-.05,.182*2):clap(t,.38)
add(c['play']+.2,whoosh(.5,300,2200),.18,-.4);clunk(c['play']+.75,.3,-.4)
# antibodies sweep in and lock on
bed(c['anti'],c['drop'],80,320,.15);add(c['anti']+.02,whoosh(1.1,300,4200),.46)
for i in range(26):add(c['anti']+.30+i*.040,nz(.03,1800,5600,120),.22,-.6+1.2*i/26)
for i in range(16):add(c['lost']+.08+i*.055,nz(.09,500,2800,40),.17,U(-.5,.5))
add(c['lost']+.1,whoosh(.8,150,1500,0),.30)
# the line falls
bed(c['drop'],c['fast'],1000,3800,.03);add(c['fast']-.15,whoosh(.45,250,3400,0),.55);add(c['fast']+.27,thud(),.85);clunk(c['fast']+.27,.35);add(c['only']+.05,whoosh(.5,400,2600),.26);[pop(c['only']+.08+i*.07,.12,.2,300+70*i) for i in range(6)]
heart(c['skin']+.05,c['chest']-.1,.45,.30);add(c['skin']+.15,whoosh(.9,150,1300),.30);[pop(c['skin']+.3+i*.07,.09,U(-.5,.5),340+40*(i%5)) for i in range(12)]
for i in range(16):pop(c['chest']+.08+i*.042,.13,U(-.25,.25),330+30*(i%7))
for i in range(12):pop(c['neck']+.05+i*.045,.13,(-.6,.6)[i%2],480+30*(i%6))
add(c['so']+.02,snap(),.5);add(c['so']+.05,thud(),.4)
for i in(0,1):add(c['arent']+.10+i*.16,nz(.13,900,6000,18),.5);add(c['arent']+.13+i*.16,snap(),.6)
heart(c['seem']+.05,c['allergy']-.2,.55,.22);bed(c['seem'],c['allergy'],100,420,.14)
for i in range(22):add(c['seem']+.1+i*.14,nz(.05,1500,5200,70),.10,U(-.6,.6))
add(c['pas'],whoosh(1.3,300,3000),.30)
add(c['allergy']+.10,whoosh(.32,200,1800,0),.3,.3);clunk(c['allergy']+.42,.75,.3);[add(c['allergy']+.46+i*.035,nz(.03,2200,7000,110),.16,.3) for i in range(7)];add(c['ask']+.05,snap(),.4)
add(c['look']+.1,whoosh(.9,300,2400),.20)
for k in('days','fgone','rash'):add(c[k]-.02,whoosh(.18,500,3800),.36,.3);clunk(c[k]+.14,.60)
fall(c['fgone']+.15,.35,.2);[pop(c['rash']+.2+i*.05,.11,U(-.3,.3),360+40*(i%5)) for i in range(9)]
for t in np.arange(c['happy']+.1,c['name']-.05,.182*2):clap(t,.42)
add(c['name']+.28,thud(),.9);clunk(c['name']+.28,.5)
add(c['fades']+.1,whoosh(1.1,200,1600,0),.28);add(c['fades']+.72,nz(.08,1500,6000,45),.36,.3)
for t in np.arange(c['fit']+.05,c['wake']-.03,.07):add(t,nz(.05,900,5200,60),U(.16,.32),U(-.4,.4))
add(c['wake']+.1,breath(.9),.24);[add(c['wake']+.36+i*.2,nz(.12,400,2200,24),.22) for i in range(3)]
add(c['glass']+.06,whoosh(.3,600,4200),.30,.3)
for p in(-.1,.1):add(c['glass']+.40,nz(.10,2600,8600,36),.30,p);add(c['glass']+.42,thud(),.3,p)
squish(c['glass']+.5,.24);add(c['glass']+.63,snap(),.4);add(c['glass']+.68,thud(),.45)
add(c['wait']+.03,thud(),.8);add(c['wait']+.14,servo(.6),.14);add(c['wait']+.15,whoosh(.6,300,2600),.28);[clunk(c['help']+.05+i*.17,.24,-.1+.1*i) for i in range(5)]
for i in range(5):add(c['bye']-.15+i*.28,whoosh(.2,700,3200),.13,-.4)
for i in range(12):pop(c['bye']+.05+i*.075,.09,U(-.5,.5),520-22*i)
add(D-.62,whoosh(.55,250,3200,1),.42);add(D-.1,thud(),.4)
done('/home/claude/px/vid/goodbyerash/mix.wav',((c['mult'],c['brain']),(c['anti'],c['drop']),(c['skin'],c['chest']),(c['seem'],c['allergy'])))
