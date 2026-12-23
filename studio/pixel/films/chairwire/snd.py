import sndlib as L;L.load('chairwire','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;DUR=D;OUT='/home/claude/px/vid/chairwire/'
for k in('touch','hand','follow','last','edge','slept','wire','order','reach','sure','numb','one','notsure','off','usually','weeks','torn','woke'):cut(c[k])
def cloth(d=.4):t=T(d);n=rng.standard_normal(len(t));return (bp(n,900,6500)*.6+bp(n,250,900))*np.sin(np.pi*t/d)**1.3
def creak(d=.6,f=26):t=T(d);n=rng.standard_normal(len(t));return bp(n,260,1400)*(np.sin(2*np.pi*(f+14*t/d)*t)>.70)*np.sin(np.pi*t/d)**.7
def squelch(d=.35,up=1):t=T(d);n=rng.standard_normal(len(t));f=np.abs(np.sin(2*np.pi*(9+(7 if up else -4)*t/d)*t));return bp(n,220,1100)*f*np.sin(np.pi*t/d)
def fizz(d=.3):t=T(d);x=rng.standard_normal(len(t))*(rng.random(len(t))>.985);return bp(x,2500,12000)*4*np.sin(np.pi*t/d)
def off():t=T(.20);return np.sin(2*np.pi*(260*t-520*t*t))*np.exp(-t*20)+.4*bp(rng.standard_normal(len(t)),600,2600)*np.exp(-t*60)
def slap():t=T(.12);n=rng.standard_normal(len(t));return bp(n,300,2400)*np.exp(-t*45)+.6*np.sin(2*np.pi*120*t)*np.exp(-t*30)
def snore(d=1.):t=T(d);n=rng.standard_normal(len(t));return bp(n,180,900)*(.45+.55*np.abs(np.sin(2*np.pi*17*t)))*np.sin(np.pi*t/d)**1.4
def tk(t,g=.3,p=.4):add(t,key(),g,p);add(t+.012,snap(),g*.25,p)
def zing(d=.22):t=T(d);return bp(rng.standard_normal(len(t)),2600,9000)*np.exp(-t*16)*(.5+.5*np.sign(np.sin(2*np.pi*90*t)))
def rip(d=.3):t=T(d);n=rng.standard_normal(len(t));return bp(n,900,7000)*(.5+.5*np.sign(np.sin(2*np.pi*58*t)))*np.sin(np.pi*t/d)
def paper(d=.12):t=T(d);return bp(rng.standard_normal(len(t)),1500,8000)*np.sin(np.pi*t/d)
def seq(a,b,s,f):
    for t in np.arange(a,b,s):f(t)
def yes(t):add(t,snap(),.6,.3);add(t+.07,rev(snap(),.4,.4),.5,.3)
def dead(a,b):seq(a,b,.4,lambda t:add(t,thud(),.16,-.3))
# he wakes
add(0,cloth(.6),.6);add(.03,creak(.5),.6,.3);add(.34,whoosh(.25,400,3000),.3);add(.52,slap(),.75,.3);add(.60,rev(off(),.5,.4),.5,.3);seq(.9,c['touch'],1.,lambda t:tk(t,.28));seq(1.0,c['touch']-.2,1.1,lambda t:add(t,cloth(.35),.22,.3))
add(c['why']+.05,whoosh(.6,250,2600),.22);dead(.8,c['touch'])
add(c['touch']+.25,cloth(.9),.22);add(c['touch']+1.24,slap(),.45);yes(c['touch']+1.34);seq(c['touch']+1.7,c['hand']-.1,.39,lambda t:add(t,snap(),.35))
add(c['hand']+.1,whoosh(.25,300,2400,0),.35);add(c['hand']+.33,slap(),.9);add(c['hand']+.36,thud(),.6);seq(c['flag']+.1,c['follow']-.2,1.15,lambda t:(add(t,creak(.35,34),.35),add(t+.42,slap(),.4)))
# the wire
add(c['follow'],whoosh(.9,250,3000),.28);seq(c['follow']+.1,c['just']+.3,.10,lambda t:add(t,zing(.12),.10+.04*rng.random(),.5*np.sin(t*2)));add(c['winds']-.2,whoosh(1.9,200,1800),.34);add(c['just']+.35,rev(snap(),.5,.5),.6);seq(c['just']+.4,c['last'],.7,lambda t:add(t,zing(),.3))
# last night
add(c['last']+.1,snore(1.1),.30);add(c['last']+1.5,snore(.9),.26);seq(c['last']+.1,c['edge'],.22,lambda t:tk(t,.24));add(c['hung']+.1,creak(.6),.5,.3)
add(c['edge'],creak(.6,20),.8);add(c['press'],rev(squelch(.6)),.7);add(c['press']+.05,thud(),.8);add(c['press']+.4,creak(.7,16),.7);seq(c['hours'],c['slept'],.09,lambda t:tk(t,.28));add(c['hours']+.35,rev(off(),.6,.5),.8)
add(c['slept']+.1,snore(1.2),.36);seq(c['slept']+.3,c['wire'],.5,lambda t:tk(t,.22))
seq(c['wire']+.1,c['order'],.15,lambda t:add(t,zing(.14),.22,rng.uniform(-.5,.5)));seq(c['wire']+.2,c['order'],.3,lambda t:add(t,off(),.24));add(c['bruised'],rev(squelch(.5,0),.5,.4),.55);add(c['bruised']+.05,thud(),.6)
# the order
for j in range(4):add(c['order']+.10+.38*j,zing(.3),.42,-.2+.1*j)
add(c['order']+.2,whoosh(1.1,300,3400),.28);add(c['reach'],whoosh(1.,400,4200),.32);seq(c['reach']+.1,c['stops'],.24,lambda t:add(t,zing(),.34));add(c['stops']+.05,rev(off(),.7,.5),1.);add(c['stops']+.05,thud(),.8);dead(c['stops']+.45,c['sure'])
# stroke card
add(c['sure']+.05,paper(),.5);add(c['sure']+.08,snap(),.5)
for d in(0,.16):add(c['face']-.04+d,whoosh(.16,900,6000),.45);add(c['face']+.02+d,snap(),.85)
add(c['face']+.12,servo(.25),.05);yes(c['face']+.37);yes(c['speech']+.37);seq(c['speech']+.05,c['numb']-.2,.13,lambda t:add(t,breath(.12),.12))
add(c['numb']+.28,rev(squelch(.4),.4,.4),.3);seq(c['numb']+.35,c['one'],.14,lambda t:add(t,fizz(.18),.42,rng.uniform(-.3,.6)));add(c['back'],whoosh(.5,300,2600),.24)
add(c['one']+.05,whoosh(1.1,250,3000),.32);seq(c['one']+.1,c['notsure'],.21,lambda t:add(t,zing(.18),.24,.5*np.sin(t*4)));add(c['radial'],rev(snap(),.5,.5),.6)
# ambulance: tyres, brake, light relay
add(c['notsure'],whoosh(.7,200,1500,0),.6);add(c['notsure']+.35,hiss(.4),.16);add(c['notsure']+.62,thud(),.6);seq(c['notsure']+.05,c['off'],1/7.,lambda t:add(t,key(),.34,.5 if int(t*7)%2 else -.5))
# care
add(c['off']+.08,cloth(.4),.5);add(c['off']+.15,thud(),.4);seq(c['move'],c['check'],.43,lambda t:add(t,cloth(.38),.36));seq(c['move']+.1,c['check'],.86,lambda t:add(t,creak(.4,36),.25));add(c['check']+.1,snap(),.6);add(c['check']+.15,creak(.4,40),.35)
wk=(c['weeks']+.75-c['usually']-.1)/7
for i in range(1,8):add(c['usually']+.1+i*wk,paper(.14),.7,.4);add(c['usually']+.13+i*wk,snap(),.4,.4)
add(c['usually']+.2,squelch(1.2),.4);seq(c['usually']+.3,c['weeks'],.11,lambda t:add(t,zing(.12),.24,rng.uniform(-.5,.5)));add(c['weeks']+.12,whoosh(.45,300,3600),.32);yes(c['weeks']+.65)
add(c['torn']+.03,rip(.32),.8);add(c['torn']+.1,rev(thud(),.6,.5),.8);seq(c['torn']+.4,c['needs'],.23,lambda t:add(t,fizz(.2),.3))
add(c['needs']+.02,rev(snap(),.5,.5),.8);add(c['needs']+.22,snap(),.6,.5);add(c['needs']+.26,snap(),.6,-.5);add(c['needs']+.3,squelch(.6),.3);seq(c['needs']+.7,c['woke']-.1,.075,lambda t:add(t,snap(),.35))
# loop
seq(c['woke']+.1,DUR-.8,1.,lambda t:tk(t,.28));add(c['his'],whoosh(.5,250,2200),.2);add(c['his']+.2,snore(.8),.22,.4);add(DUR-.80,cloth(.6),.5);add(DUR-.5,creak(.4),.6,.3);add(DUR-.24,slap(),.55,.3);dead(c['woke']+.2,DUR-.8)
done(OUT+'mix.wav',((c['follow'],c['last']),(c['edge'],c['slept']),(c['wire'],c['sure']),(c['one'],c['notsure']),(c['usually'],c['weeks']),(c['torn'],c['woke'])))
