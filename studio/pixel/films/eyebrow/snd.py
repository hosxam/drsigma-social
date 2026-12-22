import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/eyebrow']
import os;os.chdir('/home/claude/px')
import sndlib as L;L.load('eyebrow','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
for k in('two','cant','can','wires','nerve','ster','prot','dam','brow','fine','stroke','look'):cut(c[k])
nz=lambda d:rng.standard_normal(int(d*sr))
def squish(d=.35):t=T(d);return bp(nz(d)[:len(t)],180,900)*np.sin(np.pi*t/d)*(.6+.4*np.sin(2*np.pi*17*t))
def clack(f=1900,d=.12):t=T(d);return (np.sin(2*np.pi*f*t)*np.exp(-t*70)+np.sin(2*np.pi*f*1.63*t)*np.exp(-t*95)*.6+.5*bp(nz(d)[:len(t)],1200,6000)*np.exp(-t*130))
def crease(d=.3):t=T(d);return bp(nz(d)[:len(t)],900,4200)*np.sin(np.pi*t/d)*(.35+.65*(np.sin(2*np.pi*31*t)>.2))
def crackle(t,n=7,g=.4):
    for i in range(n):add(t+i*.024+rng.uniform(0,.014),snap(),g*(1-.08*i),rng.uniform(-.3,.3))
def buzz(d):t=T(d);return bp(nz(d)[:len(t)],90,420)*(.5+.5*np.sign(np.sin(2*np.pi*50*t)))*np.minimum(1,np.minimum(t,d-t)*12)
def pulses(a,b,g=.05,p=0.,dt=.27):
    t=a
    while t<b:add(t,key(),g,p+rng.uniform(-.2,.2));add(t+.02,drop(380+rng.uniform(-40,60)),g*.35,p);t+=dt
def tick(t,g=.2,p=0.):add(t,key(),g,p);add(t+.012,snap(),g*.6,p)
def lub(t,g=.3):add(t,thud(),g);add(t+.17,thud(),g*.55)
# hook: brushing, the cheek slides, the brush falls
for i in range(2):add(i*.055,bp(nz(.06),1800,7000)*np.hanning(int(.06*sr)),.3,-.3)
add(.10,whoosh(.2,250,1500,0),.5);add(.13,squish(.34),.8);add(.27,rev(thud(),.4,.3),.8)
for i,(d,g) in enumerate(((.62,.55),(.74,.35),(.83,.22),(.90,.12))):add(d,clack(1900+i*130),g,-.4)
for i in range(4):add(.3+i*.06,drop(520+40*i),.05,-.4)
add(c['but'],whoosh(.3,300,2600),.25);add(c['but']+.04,crease(.26),.40,-.2);add(c['but']+.95,crease(.22),.16)
for i in range(2):lub(c['why']+.05+i*.62,.5)
# two men
for k,p in((.17,-.4),(.32,.4)):add(c['two']+k-.17,whoosh(.2,250,2500),.3,p);add(c['two']+k,rev(thud(),.3,.3),.6,p)
add(c['same'],whoosh(.25,300,2400),.22)
for i in range(2):add(c['same']+.14+i*.08,snap(),.5,-.2)
for i in range(3):add(c['ask']+.15+i*.2,key(),.18,.6)
add(c['up']+.06,crease(.28),.34)
# half a face goes off
add(c['cant']+.3,crease(.25),.2,.4);add(c['half'],whoosh(.7,150,2400,0),.34,-.4);add(c['half']+.05,buzz(.6)*np.linspace(1,0,int(.6*sr)),.14,-.4);add(c['half']+.6,rev(thud(),.6,.5),.6,-.3)
for k in('fore','eye','mouth'):add(c[k],whoosh(.2,300,2400),.2,-.3);add(c[k]+.10,rev(thud(),.3,.3),.5,-.3)
add(c['can']+.25,crease(.3),.42)
for i in range(3):add(c['wr']+i*.42,crease(.24),.26,.2-.2*i)
# the wires
add(c['wires']+.08,squish(.7),.26);add(c['wires']+.1,whoosh(.75,180,1500),.22);add(c['wires']+.85,snap(),.4)
add(c['bottom'],zap()[:int(.2*sr)],.10,-.3);add(c['bottom']+.18,shimmer(.45),.05,-.3);add(c['one']-.05,shimmer(.4),.06,.3);add(c['one']+.05,whoosh(.4,300,2500),.2,.3);add(c['one']+.36,snap(),.5,.4);pulses(c['bottom']+.3,c['nerve'],.07)
add(c['both']+.02,whoosh(.35,300,2500),.2,-.2);add(c['both']+.5,shimmer(.35),.06,.3);add(c['fromboth'],shimmer(.35),.06,-.3)
for p in(-.5,.5):add(c['fromboth']+(.14 if p>0 else .28),snap(),.5,p)
# the cut
pulses(c['nerve'],c['cut'],.08);add(c['cut']-.33,bp(nz(.32),2500,9000)*np.linspace(.1,1,int(.32*sr))**2,.22);add(c['cut']-.01,clack(2700,.2),.9);add(c['cut'],zap(),.55,-.2);add(c['cut']+.03,rev(thud(),.6,.5),.8)
t=c['cut']+.25
while t<c['ster']-.1:crackle(t,3,.16);t+=rng.uniform(.2,.42)
for i in range(3):add(c['goes']+[.02,.14,.27][i],thud(),.6,-.3);add(c['goes']+[.02,.14,.27][i],buzz(.12),.14,-.3)
add(c['too'],whoosh(.25,300,2300),.26);add(c['too']+.18,rev(thud(),.4,.3),.5);add(c['bell'],whoosh(.3,300,2300,0),.2);add(c['bell']+.05,rev(thud(),.4,.4),.55)
# treatment
for i in range(3):
    t=c['ster']+.18+i*.28;crackle(t-.01,4,.6);add(t+.38,clack(1300+i*90),.4,-.4+.4*i)
t=c['ster']+.12
while t<c['prot']-.35:tick(t,.16,-.4);t+=.075
add(c['prot']-.33,rev(snap(),.3,.3),.8,.3)
add(c['prot']+.02,whoosh(.25,300,1800),.18,-.3)
for i in range(2):add(c['prot']+.42+i*.34,rev(drop(620-60*i),.3,.4),.34,-.3)
add(c['shut']+.10,bp(nz(.24),1200,7000)*np.linspace(.3,1,int(.24*sr)),.30,-.3);add(c['shut']+.29,rev(snap(),.2,.2),.9,-.3);add(c['shut']+.30,thud(),.4,-.3)
# the brain
pulses(c['dam'],c['here'],.07);add(c['here'],whoosh(.35,300,2600),.24,.3);add(c['here']+.05,squish(.5),.4,.4);add(c['here']+.33,zap(),.45,.3);add(c['here']+.3,rev(thud(),.6,.5),.9,.2);crackle(c['here']+.55,8,.3)
add(c['drops']-.02,whoosh(.25,250,1700,0),.3);add(c['drops']+.02,squish(.3),.5,-.3);add(c['drops']+.16,rev(thud(),.4,.3),.65,-.2)
add(c['still'],whoosh(.3,300,2500),.2);add(c['still']+.12,crease(.3),.34);pulses(c['still'],c['brow'],.09,-.3,.22);add(c['other'],whoosh(.4,300,2600),.22,-.3);add(c['other']+.28,snap(),.5,-.5)
# not fine
add(c['brow'],rev(thud(),.3,.3),.4)
for i in range(2):add(c['brow']+.2+i*.45,crease(.2),.2)
for d in(0,.16):add(c['isnt']+d,whoosh(.16,900,6000),.45);add(c['isnt']+.06+d,snap(),.85)
pulses(c['fine'],c['brain'],.10,-.3,.22);add(c['brain'],whoosh(.3,250,2400),.3,.3);add(c['brain']+.14,rev(thud(),.6,.5),.9,.2);lub(c['brain']+.35,.45)
# road: engine, tyres, a two-tone horn kept short and noisy
d=c['look']-c['stroke']+.1;t=T(d);en=bp(rng.standard_normal(len(t)),60,300)*(.7+.3*np.sin(2*np.pi*38*t))+.5*bp(rng.standard_normal(len(t)),900,3200);env=np.minimum(1,t*3)*np.minimum(1,(d-t)*5);add(c['stroke']-.02,en*env,.36,-.1)
sw=700+260*np.sin(2*np.pi*2.6*t);si=np.sin(2*np.pi*np.cumsum(sw)/sr);add(c['stroke']-.02,rev(bp(si,400,2400),.4,.4)[:len(t)]*env,.085,.2)
add(c['go'],rev(thud(),.4,.4),.6)
# look up
add(c['look']+.1,crease(.28),.42);lub(c['look']+.2,.35);add(c['ifit']+.1,crease(.25),.28);add(c['you'],rev(thud(),.5,.4),.75);lub(c['you']+.45,.4)
add(D-.42,whoosh(.42,200,3200),.35);add(D-.32,shimmer(.3),.05)
done('/home/claude/px/vid/eyebrow/mix.wav',((c['wires'],c['ster']),(c['dam'],c['brow'])))
