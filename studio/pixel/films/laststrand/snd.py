import sndlib as L;L.load('laststrand','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;OUT='/home/claude/px/vid/laststrand/';LOOP=D-.70;H1=c['cant']-.02;HIT=c['off']+.20;REW=c['there']-.40
for k in(H1,LOOP):cut(k)
for k in('why','came','pel','tube','ur','ring','pull','now','fol','there','after','nob','take','full','small','strt','dont'):cut(c[k])
U=lambda a=.7:rng.uniform(-a,a)
def seq(a,b,s,f):
    for t in np.arange(a,b,s):f(t)
def crack(d=.12):t=T(d);n=rng.standard_normal(len(t));return bp(n,2500,11000)*np.exp(-t*60)+.6*bp(n,900,3000)*np.exp(-t*90)
def squelch(d=.3):t=T(d);n=rng.standard_normal(len(t));return bp(n,220,1100)*np.abs(np.sin(2*np.pi*(9+7*t/d)*t))*np.sin(np.pi*t/d)
def clank(d=.5):t=T(d);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*q) for f,q in((417,16),(733,20),(1189,26),(1977,34),(3140,44)))/3+bp(rng.standard_normal(len(t)),600,5000)*np.exp(-t*30)*.8
def scrape(d):t=T(d);n=rng.standard_normal(len(t));return bp(n,700,4200)*(.6+.4*np.sign(np.sin(2*np.pi*37*t)))*np.minimum(1,np.minimum(t*8,(d-t)*6))
def spin(d):t=T(d);n=rng.standard_normal(len(t));return bp(n,500,2600)*np.maximum(0,np.sin(2*np.pi*11*t))**4*np.minimum(1,np.minimum(t*20,(d-t)*3))
def water(d,l=700,h=7500):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t*10,(d-t)*8))
def linen(d=.4):t=T(d);n=rng.standard_normal(len(t));return (bp(n,900,7000)*.6+bp(n,250,900))*np.sin(np.pi*t/d)**1.3
def creak(d,f0=70,f1=150):t=T(d);f=f0+(f1-f0)*t/d;ph=2*np.pi*np.cumsum(f)/sr;return bp(np.maximum(0,np.sin(ph))**12*(1+.4*rng.standard_normal(len(t))),300,2600)*np.sin(np.pi*t/d)**.6
def slide(d):t=T(d);return bp(rng.standard_normal(len(t)),1400,5200)*np.sin(np.pi*t/d)*(.7+.3*np.sin(2*np.pi*17*t))
def twang(d=.35):t=T(d);return bp(np.sign(np.sin(2*np.pi*(190-120*t/d)*t)),150,2400)*np.exp(-t*16)
def slam(t,g=.7):add(t,thud(),g,.2);add(t+.01,snap(),g*.6,.2)
def throb(t,g=.3):add(t,thud(),g);add(t+.15,thud(),g*.5)
def crossed(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+d+.06,snap(),.85)
    add(t+.2,thud(),.4)
def strandsnap(t,g):add(t,crack(),g);add(t+.005,twang(),g*.35);add(t,rev(snap(),.3,.4),g*.5)
# hook: the slide of the tube, the grab
add(0,slide(.42),.40,.2);add(0,linen(.4),.22);add(.12,whoosh(.32,300,3500),.6,-.4);add(.40,thud(),1.);add(.40,rev(snap(),.5,.5),.9);add(.42,linen(.4),.55,-.2);add(.42,creak(.3,120,200),.25);add(.75,linen(.4),.18)
seq(H1+.05,c['why'],.45,lambda t:(throb(t,.42),add(t,squelch(.3),.14)));add(H1+.05,creak(1.3,45,80),.28);seq(H1+.1,c['why'],.4,lambda t:add(t,snap(),.12,.4))
add(c['why']+.1,linen(.5),.25);add(c['why']+.9,creak(.3,120,190),.14);add(c['why']+1.4,linen(.4),.16)
# wet road
add(c['came']-.05,water(c['pel']-c['came']+.05,1800,9000),.13);add(c['came'],scrape(HIT-c['came']),.34);add(c['came'],spin(1.4),.30,.4);add(HIT,rev(clank(),.7,.5),.55);add(HIT,thud(),.75);add(HIT+.03,water(.45,500,5000),.35);add(HIT+.16,clank(.3),.22,-.3)
for i,q in enumerate((.17,.42,.62)):add(HIT+.1+q,thud(),.32-.08*i,.4);add(HIT+.1+q,snap(),.2,.4)
# ring breaks
add(c['pel']+.05,rev(whoosh(.6,100,1600),.6,.5),.3);add(c['broke'],rev(crack(),.6,.5),1.1);add(c['broke'],thud(),1.);add(c['broke']+.05,crack(.2),.5,-.3)
for i in range(9):add(c['broke']+.12+rng.uniform(0,.4),crack(.05),.12,U())
add(c['tube']+.05,whoosh(1.3,120,1600),.35);seq(c['tube']+.7,c['ring']-.05,.21,lambda t:add(t,drop(520+160*rng.random()),.11,U(.4)));add(c['ur'],ting((2100,3300)),.07)
add(c['ring']+.05,creak(.5,40,90),.45);add(c['shift'],thud(),1.);add(c['shift'],rev(creak(.35,50,120),.5,.5),.8);add(c['shift']+.02,crack(),.5)
# pulled, torn
add(c['pull']+.05,creak(c['tore']-c['pull']-.08,60,260),.55);add(c['pull']+.3,squelch(.8),.25)
for i in range(5):strandsnap(c['tore']+.06+i*.085,.75-.05*i)
add(c['tore']+.05,rev(squelch(.4),.4,.4),.5);add(c['one']+.05,creak(1.3,180,230),.17);seq(c['not_']+.2,c['now']-.1,.62,lambda t:throb(t,.34));add(c['one']+.25,ting((2600,3900)),.08,-.3)
# tray
add(c['now']+.05,whoosh(.4,300,2500),.3,.4);add(c['now']+.5,clank(.25),.22,-.2);add(c['now']+.55,slide(.6),.30);slam(c['quick'],.7);crossed(c['fol']-.42)
# what if
add(c['fol'],rev(whoosh(.7,200,2500),.8,.6),.3);add(c['fol']+.05,slide(1.2),.33);seq(c['fol']+.3,c['push'],.31,lambda t:add(t,squelch(.16),.17,U(.3)));add(c['reach']+.45,thud(),.5);add(c['wall']+.1,squelch(.6),.3);add(c['wall']+.55,slide(.6),.24,.3)
add(c['push'],creak(c['snap']-c['push'],70,330),.62);seq(c['push']+.05,c['snap']-.1,.40,lambda t:throb(t,.5));add(c['snap'],rev(crack(),.8,.6),1.25);add(c['snap'],twang(.5),.6);add(c['snap'],thud(),1.1);add(c['snap']+.06,squelch(.4),.5);seq(c['two']+.3,REW,.7,lambda t:throb(t,.35))
t=T(.42);add(REW,bp(rng.standard_normal(len(t)),600,6000)*np.maximum(0,np.sin(2*np.pi*(20+60*t)*t))**2*np.sin(np.pi*t/.42),.6)
# one drop
add(c['there']+.05,linen(.4),.25);add(c['drop']+.16,rev(drop(300),.6,.6),.95);add(c['drop']+.165,squelch(.12),.5);add(c['drop']+.3,water(.7,400,1800),.05)
add(c['after']+.1,creak(.6,40,80),.3);add(c['after']+.7,drop(320),.3,.5);add(c['stop']-.12,whoosh(.2,500,5000),.6);add(c['stop']+.05,thud(),1.);add(c['stop']+.05,clank(.4),.45)
add(c['nob']+.05,linen(.35),.25);add(c['rule']-.1,whoosh(.4,400,4000),.35,.4);add(c['rule']+.27,ting((1800,2900)),.09);add(c['rule']+.35,squelch(.4),.2)
# x-ray
add(c['take']+.05,rev(snap(),.5,.5),.8);add(c['take']+.05,zap(),.12);add(c['take']+.1,servo(.6),.10);seq(c['take']+.8,c['full'],.9,lambda t:add(t,tone_(118,.7),.028))
add(c['dye']-.1,slide(.25),.25,-.3);add(c['dye']+.2,water(1.2,300,1700),.25);seq(c['dye']+.25,c['xr'],.11,lambda t:add(t,drop(420+200*rng.random()),.06,U(.3)));add(c['xr']+.3,rev(snap(),.5,.5),.9);add(c['xr']+.3,zap(),.10)
add(c['esc']+.05,rev(water(1.1,250,1500),.5,.4),.32);seq(c['esc']+.1,c['tear'],.1,lambda t:add(t,squelch(.12),.16,U()));slam(c['tear']+.15,.75)
# from above
seq(c['full']+.05,c['small'],.45,lambda t:throb(t,.38));add(c['full']+.05,creak(.9,45,80),.25);add(c['go'],whoosh(.35,200,2200),.4,-.4);add(c['go']+.28,thud(),.5,-.4)
add(c['small'],slide(.45),.3,.3);add(c['small']+.42,snap(),.5);add(c['small']+.45,squelch(.9),.26);add(c['small']+.5,slide(1.),.22)
add(c['strt']+.02,slide(.42),.36,-.3);add(c['strt']+.18,thud(),.45,-.2);add(c['strt']+.42,rev(snap(),.4,.4),.55);add(c['needs']-.03,water(c['dont']-c['needs'],250,2400),.34,-.3);seq(c['needs'],c['dont'],.09,lambda t:add(t,drop(380+260*rng.random()),.10,U(.4)))
add(c['dont']+.1,creak(1.4,180,225),.15);seq(c['dont']+.1,LOOP-.1,.62,lambda t:throb(t,.32));add(c['dont']+.3,ting((2600,3900)),.09,-.2);add(c['dont']+1.0,ting((2400,3700)),.06,.2)
add(LOOP+.05,slide(.64),.34,.2);add(LOOP+.1,linen(.5),.2)
done(OUT+'mix.wav',((H1,c['why']),(c['pull'],c['now']),(c['fol'],c['there']),(c['strt'],LOOP)))
