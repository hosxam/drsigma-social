import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('doorframe','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;U=rng.uniform
for k in('chart','what','cover','world','go','half','wires','under','him','above','edges','newg','sit','bothg','scan','prol','one','fade','now'):cut(c[k])
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def bed(a,b,l,h,g):
    d=b-a;t=T(d);add(a,bp(rng.standard_normal(len(t)),l,h)*(.8+.2*np.sin(2*np.pi*.4*t))*np.minimum(1,np.minimum(t,d-t)*6),g)
def swish(d=.3,l=300,h=1500):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def step():a=nz(.10,90,500,38);b=nz(.04,900,2600,90);a[:len(b)]+=.3*b;return a
def squelch(d=.18):t=T(d);return bp(rng.standard_normal(len(t)),180,1100)*np.sin(np.pi*t/d)*(.6+.4*np.sin(2*np.pi*34*t))
def crackle(at,d,n,g,p=.5):
    for i in range(n):add(at+U(0,d),nz(.02,1500,7000,190),g*U(.5,1),U(-p,p))
def rumble(a,b,g):d=b-a;t=T(d);add(a,bp(rng.standard_normal(len(t)),90,420)*np.minimum(1,np.minimum(t*2,(d-t)*8)),g)
# the thump
bed(0,c['chart'],200,800,.06);add(.02,step(),.6);add(.10,swish(.22,300,1800),.35,-.2)
add(.30,rev(nz(.30,60,420,14),.35,.25),1.35,-.3);add(.30,thud(),1.0,-.3);add(.31,nz(.12,500,3000,35),.45,-.3);crackle(.34,.35,10,.28,.3);add(.55,step(),.4);add(.95,step(),.3);add(1.05,breath(.5),.16)
# eye chart ticks
for i in range(5):add(c['chart']+.02+i*.27,swish(.10,1500,5200),.22,-.2+.1*i);add(c['chart']+.10+i*.27,snap(),.35)
# his view closes in
for a,b in((c['what'],c['cover']),(c['world'],c['go']),(c['fade'],c['now'])):
    bed(a,b,200,700,.07)
    for t in np.arange(a+.15,b-.1,.42):add(t,step(),.38,U(-.2,.2))
add(c['what']+.05,whoosh(.8,150,1500,0),.42)
add(c['cover']+.25,swish(.55,300,2400),.45);add(c['cover']+.84,thud(),.45);add(c['cover']+.84,snap(),.5)
# in behind the eyes
add(c['go']+.05,rev(whoosh(1.1,200,2600),.6,.4),.45);add(c['go']+.1,squelch(.4),.16)
crackle(c['two']+.1,2.0,40,.20);add(c['meet'],drop(380),.24);add(c['meet']+.25,thud(),.2)
for i in range(4):add(c['half']+.05+i*.17,swish(.18,900,4200),.28,-.5+.33*i)
crackle(c['half'],1.6,40,.22);crackle(c['wires'],c['under']-c['wires'],70,.18)
add(c['carry']-.2,whoosh(.55,300,3000),.28);add(c['carry']+.3,shimmer(.6),.08);add(c['both'],swish(.22,800,3600),.3,-.6);add(c['both']+.14,swish(.22,800,3600),.3,.6)
# the gland
add(c['under']+.15,whoosh(1.4,200,1600),.22);add(c['size'],swish(.3,300,1500),.3,.5);add(c['size']+.32,drop(300),.28,.3);add(c['pit'],snap(),.4)
for t in np.arange(c['him']+.1,c['push'],.26):add(t,squelch(.22),.36,U(-.2,.2))
rumble(c['push'],c['edges'],.32);add(c['push']+.02,squelch(.4),.6);add(c['push']+.35,thud(),.5);add(c['above']+.5,squelch(.35),.45)
crackle(c['above']+.7,c['edges']-c['above']-.7,34,.36)
# the dark halves
add(c['edges']+.25,whoosh(.85,150,1500,0),.5);add(c['edges']+1.1,thud(),.6);add(c['left'],snap(),.8,-.7);add(c['left']+.02,thud(),.5,-.6);add(c['right']+.02,snap(),.8,.7);add(c['right']+.04,thud(),.5,.6)
# glasses
add(c['newg']+.1,swish(.4,400,3200),.4);add(c['newg']+.5,nz(.05,2200,7000,80),.4);add(c['newg']+.15,snap(),.5)
for d in(0,.16):add(c['they']+.30+d,whoosh(.16,900,6000),.45);add(c['they']+.36+d,snap(),.85)
add(c['mid']+.25,snap(),.6);add(c['mid']+.33,swish(.12,1500,5000),.3)
# finger test
bed(c['sit'],c['bothg'],180,600,.06);add(c['wig']-.1,swish(.35,300,1600),.35,.6);add(c['does']-.05,swish(.3,300,1600),.35,-.6)
for i,t in enumerate(np.arange(c['wig']+.35,c['bothg']-.1,.24)):add(t,swish(.12,900,3400),.20,.7 if t<c['does'] or i%2 else -.7)
for t in(c['bothg']+.05,c['bothg']+.45):add(t,thud(),.4)
# scanner, tube, tablet, call
a,b=c['scan'],c['prol']
for t in np.arange(a+.05,b-.05,.105):add(t,nz(.05,240,900,55),.42)
add(a+.05,servo(.5),.06);add(a+.6,snap(),.5)
add(c['prol']+.02,swish(.3,400,2200),.35)
for i in range(4):add(c['prol']+.28+i*.05,nz(.05,2400,7500,85),.26)
for i in range(6):add(c['prol']+.35+i*.12,drop(U(500,900)),.07,U(-.4,.4))
add(c['one']+.25,swish(.5,400,2600),.28,.5);add(c['shr']-.15,hiss(1.1),.07,.3)
for i in range(7):add(c['shr']-.1+i*.13,drop(U(600,1000)),.08,U(-.2,.5))
add(c['shr']+.1,squelch(.5),.34);add(c['shr']+.55,squelch(.35),.22)
add(c['fade']+.2,whoosh(1.0,120,1400,0),.45)
def ringer(d=.30):t=T(d);return bp((np.sin(2*np.pi*24*t)>0)*rng.standard_normal(len(t)),1700,3600)*np.minimum(1,np.minimum(t,d-t)*60)
add(c['call']-.05,swish(.28,300,2000),.4)
for d in(.12,.52):add(c['call']+d,rev(ringer(),.3,.2),.30)
# through the middle this time
bed(c['now'],D,200,800,.06);add(c['now']+.08,swish(.24,250,1000),.22,-.4);add(c['now']+.62,swish(.28,250,1000),.22,.4)
for t in(c['now']+.35,c['now']+1.0,c['now']+1.45,c['now']+1.85,c['now']+2.22):add(t,step(),.42,U(-.2,.2))
done('/home/claude/px/vid/doorframe/mix.wav',((c['two'],c['edges']),(c['one'],c['fade'])))
