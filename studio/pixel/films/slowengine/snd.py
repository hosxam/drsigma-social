import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('slowengine','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import numpy as np
c=C;R=lambda:rng.random()
for k in('why','gl','thy','sets','eng','ppl','likely','bang','dry','hair','con','all','signs','nob','brain','when','meas','birth','even','low','same','full','who'):cut(c[k])
def nz(d,l,h,k):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*k)
def kick(t,g=.6):add(t,thud(),g);add(t,nz(.10,300,1800,45),g*.7)
def nethit(t,g=.6):
    add(t,nz(.5,900,5200,9),g*.55,.3);add(t+.01,thud(),g)
    for i in range(9):add(t+.05+i*.045,nz(.05,1600,6500,70),g*.28*np.exp(-i*.25),.3-.05*i)
def step(t,g=.2,p=0):add(t,nz(.07,160,900,55),g,p);add(t+.01,nz(.06,2200,7000,60),g*.25,p)
def puff(t,g=.3,p=0):add(t,nz(.11,60,420,26),g,p);add(t,nz(.05,500,1500,60),g*.3,p)
def tick(t,g=.06,p=0):add(t,nz(.018,1800,5200,200),g,p)
def pop(t,g=.05,p=0,f=520):add(t,drop(f),g,p)
def crowd(a,d,g):
    x=breath(d);add(a,x,g,-.3);add(a+.06,breath(d*.9),g*.8,.35)
# evening air under the pitch scenes
def air(a,b,g=.05):add(a,hiss(b-a)*.25+0,g*.5,-.2);add(a,breath(b-a),g,.2)
for a,b in((0,c['gl']),(c['ppl'],c['likely']),(c['hair'],c['con']),(c['all'],c['signs']),(c['nob'],c['brain']),(c['even'],c['low']),(c['same'],D-.05)):air(a,b)
# hook: ball already flying, net, ball drops, she runs up cheering
add(0,whoosh(.32,300,2600),.45,.2);nethit(.30,.85);add(.32,servo(.12),.02)
for t in(1.42,1.86,2.14):add(t,thud(),.22*np.exp(-(t-1.42)*1.2),.2);add(t,nz(.05,300,1200,60),.12,.2)
for i,t in enumerate(np.arange(.95,c['why']-.05,.273)):step(t,.10+.05*i,-.1)
crowd(.42,2.6,.16)
add(c['why']+.55,whoosh(.35,500,4000),.3,.5);add(c['why']+.85,rev(nz(.12,2400,7000,30),.3),.22,.5)
# gland
for i in range(3):add(c['gl']+.5+i*.55,thud(),.16)
add(c['gl']+.45,shimmer(.5),.05);add(c['front'],whoosh(.9,200,1600),.18)
import film as F
def every(a,b,per,fn):
    """fn at a pace that follows her speed"""
    t=a
    while t<b:fn(t);t+=per/max(.14,F.at(F.SPD,t))
def hum(a,b,g):t=T(b-a);add(a,bp(rng.standard_normal(len(t)),70,190)*(.6+.4*np.sin(2*np.pi*9*t))*np.minimum(1,np.minimum(t,b-a-t)*8),g)
hum(c['thy'],c['sets'],.22);every(c['thy']+.1,c['sets'],.13,lambda t:pop(t,.035,rng.uniform(-.6,.6),430+90*R()))
every(c['sets']+.1,c['eng'],.085,lambda t:tick(t,.10,rng.uniform(-.5,.5)));every(c['sets']+.2,c['eng'],.21,lambda t:pop(t,.03,rng.uniform(-.6,.6)))
hum(c['sets'],c['eng'],.12)
# engine
every(c['eng'],c['ppl'],.105,lambda t:puff(t,.36,-.2));every(c['eng']+.05,c['ppl'],.052,lambda t:tick(t,.05,.3));hum(c['eng'],c['ppl'],.25)
hum(c['likely'],c['bang'],.20);every(c['likely'],c['bang'],.15,lambda t:pop(t,.03,rng.uniform(-.6,.6),400));add(c['slow'],servo(.6)[::-1],.05)
every(c['bang'],c['dry'],.15,lambda t:puff(t,.36+.1*R(),-.2));every(c['bang'],c['dry'],.09,lambda t:tick(t,.06,.3))
for t in np.arange(c['bang']+.35,c['dry']-.1,.47):add(t,nz(.10,200,900,30),.22,.2)
# signs
for t in np.arange(c['dry']+.1,c['hair'],.085):add(t,nz(.045,2500,8000,80),.10+.08*R(),rng.uniform(-.5,.5))
for t in np.arange(c['hair']+.1,c['con'],.17):add(t,nz(.12,3000,9000,26),.10,rng.uniform(-.1,.6))
for t in(c['con']+.15,c['con']+.5,c['con']+.78):add(t,nz(.30,90,380,10),.34,rng.uniform(-.2,.2));add(t+.05,drop(170),.10)
# everyone
for i,t in enumerate((c['all']+.15,c['all']+.55,c['all']+1.3)):add(t,breath(.35),.10,(-.5,.5,0)[i])
add(c['ans'],snap(),.6);add(c['ans'],nz(.12,300,2000,30),.35)
for d in(.05,.21):add(c['trap']+d,whoosh(.16,900,6000),.5);add(c['trap']+d+.06,snap(),.85)
add(c['trap']+.1,thud(),.5)
add(c['signs']+.02,whoosh(.3,400,3500),.3,-.5);add(c['signs']+.08,whoosh(.3,400,3500),.3,.5);add(c['like'],whoosh(1.0,300,2500),.28)
for i in range(3):add(c['like']+1.0+i*.2,snap(),.4)
for t in np.arange(c['nob']+.25,c['brain']-.1,.33):tick(t,.05,.6)
# brain and the shout
add(c['brain']+.05,shimmer(.4),.06)
for t in np.arange(c['brain']+.45,c['when'],.55):add(t,thud(),.2);add(t,nz(.2,700,2400,16),.07)
every(c['when']+.1,c['shout'],.12,lambda t:pop(t,.05,rng.uniform(-.5,.5),300))
s=c['shout']
for i in range(6):add(s+i*.22,thud(),.55-.05*i);add(s+i*.22,nz(.20,260,1500,14),.42-.04*i,(-.3,.3)[i%2])
add(s+.05,whoosh(1.1,200,2400,0),.35)
for i in range(30):pop(s+.35+i*.03+.02*R(),.05,rng.uniform(-.7,.7),500+30*(i%7))
for i in range(24):pop(c['meas']+.1+i*.10+.02*R(),.06,rng.uniform(-.4,.4),360+40*(i%5))
add(c['meas']+.05,rev(nz(.12,2400,7000,30),.3),.2);add(c['tsh'],snap(),.9);add(c['tsh'],thud(),.45)
# calendar
for k in('birth','m6','y1','ev'):
    t=c[k];add(t-.12,whoosh(.28,500,4200),.28);add(t+.28,snap(),.5);add(t+.30,rev(nz(.08,2600,7000,40),.3),.18,.4);add(t+.38,key(),.5);add(t+.46,key(),.5)
for i in range(3):add(c['ev']+.12+i*.385*.8,nz(.12,1200,6000,24),.2,.1)
def run(a,b,p):
    for i,t in enumerate(np.arange(a+.05,b,p)):step(t,.24,(-.12,.12)[i%2]);(add(t+.09,thud(),.16,.4) if i%3==0 else None)
run(c['even'],c['low'],.20)
# tablet
every(c['low'],c['tab'],.10,lambda t:tick(t,.10,rng.uniform(-.5,.5)));add(c['tab']-.05,whoosh(.28,300,2600),.35);add(c['tab']+.20,drop(260),.35);add(c['tab']+.20,thud(),.4)
add(c['tab']+.45,hiss(1.2),.07)
for i in range(26):pop(c['tab']+.5+i*.045,.05,rng.uniform(-.6,.6),480+50*(i%6))
every(c['rep'],c['same'],.085,lambda t:tick(t,.11,rng.uniform(-.5,.5)));hum(c['rep']+.2,c['same'],.16)
crowd(c['smile'],1.0,.10);run(c['full'],c['who'],.15);add(c['full'],whoosh(.6,300,3000),.25)
# back to the goal
for i,t in enumerate(np.arange(c['who']+.1,D-.5,.24)):step(t,.09+.02*i,.1)
for t in(c['who']+.35,c['who']+.85):add(t,nz(.09,300,1300,45),.22,-.5)       # gloves
kick(D-.26,.75);add(D-.24,whoosh(.24,300,2400),.35,.1)
done('/home/claude/px/vid/slowengine/mix.wav',[])
