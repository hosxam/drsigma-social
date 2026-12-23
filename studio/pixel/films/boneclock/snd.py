import sndlib as L;L.load('boneclock','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;OUT='/home/claude/px/vid/boneclock/';LOOP=D-.62;HIT=c['hits']+.16
for k in(.98,LOOP):cut(k)
for k in('think','then','lid','dust','team','germs','vein','abx','puls','cover','hose','sti','shut','scal','clean','tiny'):cut(c[k])
U=lambda a=.7:rng.uniform(-a,a)
def seq(a,b,s,f):
    for t in np.arange(a,b,s):f(t)
def crack(d=.12):t=T(d);n=rng.standard_normal(len(t));return bp(n,2500,11000)*np.exp(-t*60)+.6*bp(n,900,3000)*np.exp(-t*90)
def sandy(d=.4,l=1200,h=6500):t=T(d);n=rng.standard_normal(len(t));return bp(n,l,h)*np.sin(np.pi*t/d)**1.2*(.7+.3*np.abs(rng.standard_normal(len(t)))/2)
def squelch(d=.3):t=T(d);n=rng.standard_normal(len(t));return bp(n,220,1100)*np.abs(np.sin(2*np.pi*(9+7*t/d)*t))*np.sin(np.pi*t/d)
def clank(d=.5):t=T(d);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*q) for f,q in((417,16),(733,20),(1189,26),(1977,34),(3140,44)))/3+bp(rng.standard_normal(len(t)),600,5000)*np.exp(-t*30)*.8
def scrape(d):t=T(d);n=rng.standard_normal(len(t));return bp(n,700,4200)*(.6+.4*np.sign(np.sin(2*np.pi*37*t)))*np.minimum(1,np.minimum(t*8,(d-t)*6))
def spin(d):t=T(d);n=rng.standard_normal(len(t));return bp(n,500,2600)*np.maximum(0,np.sin(2*np.pi*13*t))**4*np.minimum(1,np.minimum(t*20,(d-t)*8))
def water(d):t=T(d);return bp(rng.standard_normal(len(t)),700,7500)*np.minimum(1,np.minimum(t*10,(d-t)*8))
def linen(d=.4):t=T(d);n=rng.standard_normal(len(t));return (bp(n,900,7000)*.6+bp(n,250,900))*np.sin(np.pi*t/d)**1.3
def tick(t,g=.3,p=.3):add(t,key(),g,p);add(t+.012,snap(),g*.3,p)
def slam(t,g=.7):add(t,thud(),g,.2);add(t,clank(.3),g*.35,.2);add(t+.01,snap(),g*.6,.2)
def throb(t,g=.3):add(t,thud(),g);add(t+.15,thud(),g*.5)
def crossed(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+d+.06,snap(),.85)
    add(t+.2,thud(),.4)
# hook
add(0,spin(.98),.5,-.3);add(0,whoosh(.28,400,4000),.35);add(.27,crack(),1.1);add(.275,rev(crack(),.5,.5),.7);add(.27,thud(),.9);add(.3,sandy(.5),.45);slam(.62)
seq(.75,c['think']-.1,.25,lambda t:tick(t,.22));add(1.05,linen(.5),.3);add(1.5,squelch(.25),.12)
add(c['why']+.35,whoosh(.35,900,8000),.35,.4);add(c['why']+.55,ting((2210,3370)),.10,.4);add(c['why']+.96,thud(),.8);add(c['why']+.96,snap(),.7)
# lid
add(c['think']+.3,rev(linen(.7),.4,.3),.45);add(c['think']+.45,squelch(.5),.22);add(c['under']+.1,rev(snap(),.5,.4),.4)
for i in range(3):add(c['under']+.4+.33*i,ting((2600+300*i,3900)),.05,U())
# crash
add(c['then'],scrape(HIT-c['then']),.34);add(c['then'],spin(HIT-c['then']),.35,.4);add(HIT,rev(clank(),.8,.5),.9);add(HIT,thud(),1.);add(HIT+.02,rev(crack(),.6,.5),.7);add(HIT+.18,clank(.35),.4,-.3);add(HIT+.33,clank(.25),.2,.3);add(HIT+.05,sandy(.7),.5);add(HIT+.1,scrape(.35),.2)
add(c['off']-.12,rev(linen(.35),.5,.4),.9);add(c['off']-.1,thud(),.6);add(c['off']-.08,whoosh(.55,250,3500),.55)
# landing
for i in range(34):add(c['dust']+.5+rng.uniform(0,1.0),crack(.05),.09,U())
for i in range(4):add(c['dust']+.3+i*.2,linen(.35),.16,U())
for i in range(5):add(c['bac']+.6+i*.13,drop(330+40*i),.22,U());add(c['bac']+.6+i*.13,squelch(.12),.25,U())
seq(c['now']+.05,c['clock'],.17,lambda t:add(t,drop(420+200*rng.random()),.07,U()))
slam(c['clock']+.24,.9);seq(c['clock']+.42,c['team'],.25,lambda t:tick(t,.34,.4))
for i in range(5):add(c['stick']+.05+i*.03,rev(squelch(.12),.3,.3),.5,U())
for a in(c['mult']+.05,c['mult']+.36,c['germs']+.1,c['germs']+.45):
    for i in range(10):add(a+i*.028,squelch(.10),.20,U());add(a+i*.028,drop(300+260*rng.random()),.07,U())
add(c['once']+.1,rev(whoosh(1.2,150,1500),.8,.5),.35);seq(c['once']+.2,c['team']-.1,.09,lambda t:add(t,squelch(.12),.16,U(.4)));add(c['hard'],rev(thud(),.8,.6),.5);seq(c['hard']+.2,c['team']-.1,.42,lambda t:throb(t,.35))
# theatre
seq(c['team']+.1,c['germs']-.1,.36,lambda t:(add(t,thud(),.14,U(.5)),add(t+.02,linen(.12),.08,U(.5))));seq(c['team']+.12,c['abx'],.25,lambda t:tick(t,.24,.4));add(c['team']+.5,clank(.25),.10,.5);add(c['team']+1.1,clank(.2),.08,-.5)
# vein
seq(c['vein']+.05,c['into'],.31,lambda t:add(t,drop(620),.22));add(c['vein'],linen(.3),.2);add(c['into']-.1,squelch(.2),.35);add(c['into'],snap(),.6);t=T(1.0);add(c['into'],bp(rng.standard_normal(len(t)),300,1200)*np.sin(np.pi*t)*(.6+.4*np.sin(2*np.pi*9*t)),.22)
seq(c['abx']+.1,c['puls'],.075,lambda t:add(t,drop(700+500*rng.random()),.055,U()));add(c['abx']+.1,rev(whoosh(1.6,250,1600),.8,.5),.25);seq(c['abx']+.9,c['abx']+2.3,.11,lambda t:add(t,crack(.08),.13,U()));add(c['within']+.1,snap(),.6,.4);add(c['within']+.75,snap(),.8,.4);add(c['within']+.76,rev(snap(),.5,.4),.4,.4)
# pulse, feeling
add(c['puls']+.1,linen(.4),.25,.4);k0=np.ceil(c['puls']*1.5)/1.5
seq(k0,c['feel'],1/1.5,lambda t:throb(t,.62));add(c['feel']+.05,linen(.25),.25);seq(c['feel']+.3,c['cover'],.24,lambda t:add(t,sandy(.16,900,4000),.22,U(.3)))
# cover, film, straighten, splint
for i in range(3):add(c['cover']+.08+i*.1,drop(500+60*i),.28)
add(c['cover']+.35,whoosh(.32,300,2500),.35);add(c['cover']+.67,rev(squelch(.3),.3,.3),.7);add(c['cover']+.67,thud(),.45);add(c['film'],sandy(.35,2500,9000),.35);add(c['film']+.36,snap(),.4)
add(c['strt']+.12,linen(.6),.4);add(c['strt']+.72,rev(thud(),.4,.4),.6);add(c['spl']+.02,whoosh(.2,300,2500),.35);add(c['spl']+.2,thud(),.7);add(c['spl']+.2,snap(),.6)
for i in range(3):add(c['spl']+.3+i*.08,scrape(.10),.35,U())
# don'ts
add(c['hose'],water(c['sti']-c['hose']),.30);add(c['hose']+.12,linen(.14),.4);crossed(c['hose']+.62)
for i in range(3):add(c['sti']+.05+i*.16,sandy(.14,2000,8000),.35,U());add(c['sti']+.2+i*.16,snap(),.3)
add(c['sti']+.08,linen(.14),.3);crossed(c['sti']+.50)
add(c['shut']+.02,squelch(.5),.5);add(c['shut']+.53,rev(thud(),.9,.6),.95);seq(c['shut']+.75,c['scal']-.05,.10,lambda t:add(t,squelch(.12),.17,U()));seq(c['shut']+.8,c['scal'],.4,lambda t:throb(t,.32))
# theatre opens
add(c['scal'],whoosh(.45,200,1800),.45);add(c['scal']+.40,thud(),.5);add(c['scal']+.45,rev(snap(),.6,.5),.9);add(c['scal']+.45,tone_(120,.5),.05);add(c['knife']-.1,whoosh(.3,900,9000),.35,.3);add(c['knife']+.35,ting((2210,3370,4480)),.13)
add(c['clean']+.18,sandy(1.2,1500,8000),.34)
for i in range(16):add(c['clean']+.25+i*.07,squelch(.10),.20,-.6+i*.08);add(c['clean']+.25+i*.07,crack(.05),.12,-.6+i*.08)
for i in range(6):add(c['clean']+.62+i*.13,ting((2400+130*i,3700)),.04,-.5+.2*i)
# tiny
add(c['tiny']+.25,drop(420),.3);add(c['near']-.05,whoosh(.4,300,3000),.35);add(c['near']+.35,snap(),.6);add(c['near']+.36,tone_(100,.8),.05);add(c['near']+.5,crack(),.3)
slam(c['same']+.20,.95);seq(c['same']+.45,D-.1,.25,lambda t:tick(t,.32));add(LOOP,spin(D-LOOP),.5,-.3);add(LOOP+.1,sandy(.4),.2)
done(OUT+'mix.wav',((c['dust'],c['team']),(c['germs'],c['vein']),(c['abx'],c['puls']),(c['shut'],c['scal']),(c['clean'],c['tiny'])))
