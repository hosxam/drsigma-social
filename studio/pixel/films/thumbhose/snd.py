import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('thumbhose','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;END=D
for k in('why','he','stiff','beat','forced','doctors','but','years','each','didnt','push','ears','ultra','meas','stairs','dont','very','needs','loud','lean'):cut(c[k])
nz=lambda d:rng.standard_normal(int(d*sr))
def env(a,d,k=16):return a*np.exp(-np.arange(len(a))/sr*k)
def whump(t,g=.6):add(t,thud(),g);add(t,env(bp(nz(.25),60,300),0,14),g)
def slide(t,g=.35,p=0.):add(t,bp(nz(.24),400,2600)*np.hanning(int(.24*sr)),g,p)
def rush(a,b,g=.3,l=180,h=1500):d=b-a;x=bp(nz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*8,(d-k)*8)),g)
def squish(t,g=.3,p=0.):add(t,env(bp(nz(.22),180,1100),0,16),g,p);add(t+.02,drop(230),g*.3,p)
# the heart: two dull sounds, and between them rough blood, as loud as the picture says
hose=lambda t:c['but']<=t<c['years'] or c['push']<=t<c['ears']
quiet=lambda t:c['meas']<=t<c['loud']-.05
n=0
while F.T0+n*F.PER<D-.4:
    t=F.T0+n*F.PER;n+=1
    if hose(t):continue
    l=F.loud(t+.12);q=.35 if quiet(t) else 1.
    add(t,thud(),.42*q);add(t+.41*F.PER,thud()*1.,.20*q)
    d=.31*F.PER;x=nz(d);k=np.arange(len(x))/len(x);x=(bp(x,170,620)*.9+bp(x,500,1500)*.45*l)*np.sin(np.pi*k)**1.2*(1+.35*np.sin(2*np.pi*67*k*d))
    if not quiet(t):x=x[:len(x)//2*2];add(t+.05*F.PER,rev(x,.25,.3),.95*l+.02)
for b in F.LAND:slide(b-.17,.35,.4);whump(b,.75);add(b,snap(),.35)
add(c['today']+.05,whoosh(.5,200,1800,0),.4)
# him
for t in(c['why']+.5,):slide(t,.12,-.3)
add(c['why']+.35,breath(.8,0),.07)
add(c['door'],whoosh(.95,140,1500),.45);squish(c['stiff']-.03,.4)
# chalk grows: dry crackle
for j in range(26):add(c['stiff']+.18+j*.038+rng.random()*.02,snap(),.12+.012*j,rng.uniform(-.5,.5))
for j in range(5):add(c['chalky']+j*.07,env(bp(nz(.10),1500,6000),0,40),.22,rng.uniform(-.4,.4))
rush(c['forced']-.2,c['fast'],.10,150,900);squish(c['slit'],.35);add(c['fast']-.05,whoosh(.45,300,3200),.4)
for t in(c['noise'],c['thats']):whump(t,.35)
# hose: water pressed past a thumb, louder when the tap opens
def water(a,b,g0,g1,ta,tb):
    d=b-a;x=nz(d);k=np.arange(len(x))/sr+a;g=np.interp(k,[a,ta,tb,b],[g0,g0,g1,g1]);y=bp(x,1200,7500)*.7+bp(x,350,1400)*.6;add(a,y*g*np.minimum(1,np.minimum((k-a)*10,(b-k)*10)),1.)
water(c['but'],c['years'],.20,.42,c['strong'],c['strong']+.55);squish(c['narrow'],.4,.3);whump(c['narrow']+.02,.4)
for j in range(5):add(c['strong']+.02+j*.10,env(bp(nz(.09),900,3000),0,30),.32,-.4)
whump(c['strong']+.5,.5)
water(c['push'],c['ears'],.36,.03,c['push']+.12,c['push']+.5)
for j in range(4):add(c['push']+.06+j*.09,env(bp(nz(.09),900,3000),0,30),.32,-.4)
for j in range(4):add(c['weak']+.12+j*.11,drop(500+rng.random()*300),.16,-.2)
# years, then tired
for j in range(13):add(c['years']+.1+j/9.,env(bp(nz(.09),1500,7000),0,45),.26,.4)
rush(c['years'],c['now'],.14,90,420);add(c['now']+.02,whoosh(.7,120,1700,0),.55);add(c['now']+.1,breath(.9,0),.10)
squish(c['each']+.2,.25);add(c['less2'],whoosh(.5,150,1700,0),.3)
for s_ in(-.3,.3):add(c['didnt']+.32,snap(),.55,s_)
add(c['didnt']+.12,servo(.2),.10)
# ears cannot grade
whump(c['ears']+.05,.35)
for d in(0,.16):add(c['cant']+.02+d,whoosh(.16,900,6000),.5);add(c['cant']+.08+d,snap(),.85)
slide(c['ultra']+.05,.4,.4);whump(c['ultra']+.30,.5);squish(c['ultra']+.31,.3)
for j in range(3):add(c['ultra']+.42+j*.2,env(bp(nz(.08),2500,6000),0,45),.12)
# doppler swish: only while the jet is drawn
n=0
while F.T0+n*F.PER<c['small']:
    t=F.T0+n*F.PER;n+=1
    if t>c['meas']-.1:d=.36*F.PER;x=nz(d);k=np.arange(len(x))/len(x);add(t+.02,bp(x,900,4200)*np.sin(np.pi*k)**.8,.42)
add(c['speed']-.1,servo(.5),.12,.3);add(c['small']+.05,servo(.32),.10);[add(c['small']+.40,snap(),.6,s_) for s_ in(-.2,.2)];rush(c['small'],c['stairs'],.07,900,3000)
# stairs: slow steps, breath, hand on the rail
for j in range(3):whump(c['stairs']+.12+j*.42,.55)
add(c['breath']-.02,env(bp(nz(.14),300,1500),0,24),.45,.3)
for t,u in((c['breath']+.05,1),(c['breath']+.42,0)):add(t,breath(.38,u),.34)
squish(c['pain']+.10,.35);[add(c['pain']+.05+j*.36,thud(),.55) for j in range(2)];add(c['pain']+.25,breath(.35,0),.20)
add(c['faint'],whoosh(.8,90,1500,0),.75);whump(c['faint']+.45,.3)
rush(c['dont']+.02,c['very']-.05,.20,120,700);[add(c['dont']+.1+j*.17,env(bp(nz(.05),300,1200),0,50),.22) for j in range(9)]
for d in(0,.16):add(c['tread']-.07+d,whoosh(.16,900,6000),.5);add(c['tread']-.01+d,snap(),.85)
for j in range(8):add(c['very']+.1+j*.1,snap(),.12,rng.uniform(-.4,.4))
whump(c['sym'],.4);squish(c['needs']+.03,.4);add(c['needs']+.12,whoosh(.45,250,3000),.6);whump(c['needs']+.5,.6);rush(c['needs']+.4,c['loud']-.05,.16,200,1100)
whump(c['loud'],.5);add(c['this'],whoosh(.6,120,1700,0),.45)
slide(D-1.0,.3,.5);add(D-.42,whoosh(.42,300,2600),.40,.4)
done('/home/claude/px/vid/thumbhose/mix.wav',((c['beat'],c['doctors']),(c['years'],c['push'])))
