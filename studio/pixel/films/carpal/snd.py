import sndlib as L;L.load('carpal','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;OUT='/home/claude/px/vid/carpal/'
for k in('tun','sleep','tight','quiet','its','bad','keep','still','muscle','dont','three'):cut(c[k])
def linen(d=.5):t=T(d);n=rng.standard_normal(len(t));return (bp(n,900,7000)*.6+bp(n,250,900))*np.sin(np.pi*t/d)**1.3*(.7+.3*np.abs(np.sin(2*np.pi*13*t)))
def flick(d=.13):t=T(d);n=rng.standard_normal(len(t));return bp(n,350,2600)*np.sin(np.pi*t/d)**2
def squelch(d=.35,up=1):t=T(d);n=rng.standard_normal(len(t));f=np.abs(np.sin(2*np.pi*(9+(7 if up else -4)*t/d)*t));return bp(n,220,1100)*f*np.sin(np.pi*t/d)
def creak(d=.8):t=T(d);n=rng.standard_normal(len(t));return bp(n,300,1500)*(np.sin(2*np.pi*(24+18*t/d)*t)>.72)*np.sin(np.pi*t/d)**.7
def fizz(d=.3):t=T(d);x=rng.standard_normal(len(t))*(rng.random(len(t))>.985);return bp(x,2500,12000)*4*np.sin(np.pi*t/d)
def rip(d=.28):t=T(d);n=rng.standard_normal(len(t));return bp(n,1200,8000)*(.5+.5*np.sign(np.sin(2*np.pi*70*t)))*np.sin(np.pi*t/d)
def paper(d=.25):t=T(d);return bp(rng.standard_normal(len(t)),1500,8000)*np.sin(np.pi*t/d)*(.6+.4*np.sign(np.sin(2*np.pi*31*t)))
def off():t=T(.20);return np.sin(2*np.pi*(260*t-520*t*t))*np.exp(-t*20)+.4*bp(rng.standard_normal(len(t)),600,2600)*np.exp(-t*60)
def tick(t,g=.3,p=-.4):add(t,key(),g,p);add(t+.012,snap(),g*.25,p)
def throb(t,g=.3):add(t,thud(),g);add(t+.16,thud(),g*.55)
def seq(a,b,s,f):
    for t in np.arange(a,b,s):f(t)
def shaking(a,b,g=.5):
    i=0
    for t in np.arange(a+.01,b-.1,1/9.2):add(t,flick(),g*(.9+.2*rng.random()),-.5 if i%2 else .5);i+=1
# hook : a hand flapping in a quiet room
add(0,linen(.3),.35);shaking(0,c['go']-.25,.62);add(.12,thud(),.55);add(.14,off(),.5);seq(.3,c['go'],.27,lambda t:add(t,fizz(),.35,rng.uniform(-.5,.5)));seq(.5,c['go'],1.,lambda t:tick(t,.28))
add(c['go'],whoosh(1.0,250,3200),.34);add(c['go']+.12,servo(.8),.05)
# tunnel
add(c['tun']+.05,rev(thud(),.6,.5),.5);add(c['tun']+.1,rev(squelch(.5)),.3)
for i in range(3):add(c['bone']+.05+i*.10,rev(snap(),.3,.3),.5-.1*i,-.3+.3*i)
add(c['band']+.05,creak(.5),.55);add(c['band']+.5,snap(),.6)
for i in range(9):add(c['nine']+.18+1.05*i/9,snap(),.5,-.4+.1*i);add(c['nine']+.18+1.05*i/9,drop(330),.10,-.4+.1*i)
add(c['one']+.1,rev(squelch(.4)),.4);add(c['one']+.3,fizz(.5),.3);seq(c['room']+.3,c['lining'],.571,lambda t:throb(t,.34))
add(c['lining']+.02,rev(squelch(1.1)),.62);add(c['lining']+.1,creak(1.),.35)
# asleep
add(c['sleep']+.1,breath(.7),.16);add(c['sleep']+.85,breath(.7,0),.12);seq(c['sleep']+.2,c['tight'],.5,lambda t:tick(t,.3,.5));add(c['sleep']+.55,linen(.9),.35);add(c['bends'],creak(.45),.6);add(c['bends']+.35,thud(),.5);add(c['bends']+.28,off(),.35)
add(c['tight']+.05,creak(.9),.8);add(c['tight']+.1,rev(squelch(.8)),.5);add(c['only']+.1,squelch(.8,0),.45);seq(c['only'],c['quiet']-.1,.333,lambda t:add(t,thud(),.38));add(c['only']+1.2,rev(off(),.5,.4),.5)
# quiet
seq(c['quiet']+.1,c['thumb'],.11,lambda t:add(t,key(),.12,rng.uniform(-.5,.5)))
for i,k in enumerate(('thumb','index','middle','half')):add(c[k]+.06,rev(off(),.5,.4),.85,-.5+.3*i);add(c[k]+.1,fizz(.3),.4,-.5+.3*i)
add(c['little'],whoosh(.5,300,2600),.24);add(c['little']+.15,rev(snap(),.6,.5),.45,.3);seq(c['little']+.3,c['its'],.17,lambda t:add(t,key(),.14,.4));seq(c['fine']+.1,c['its'],.449,lambda t:add(t,flick(.16),.4,.4))
add(c['its']+.1,rev(squelch(.4)),.3);seq(c['its']+.15,c['bad'],.20,lambda t:add(t,key(),.2,.4));add(c['its']+.5,snap(),.5,.4)
# blood flow card
add(c['bad']+.05,whoosh(.75,200,1600,0),.4);add(c['bad']+.32,paper(.14),.45);seq(c['bad']+.6,c['trap'],.6,lambda t:throb(t,.22))
for d in(0,.16):add(c['trap']+.25+d,whoosh(.16,900,6000),.45);add(c['trap']+.31+d,snap(),.85)
add(c['trap']+.5,thud(),.4);add(c['trap']+.05,fizz(.5),.5);seq(c['that']+.05,c['keep']-.1,.483,lambda t:add(t,flick(.16),.45,.4));add(c['told'],snap(),.7);add(c['told']+.01,rev(snap(),.5,.4),.3)
# treat
add(c['keep']+.15,linen(.6),.4);add(c['straight']+.4,rev(snap(),.3,.3),.6);add(c['splint']+.03,rip(.55),.32)
for d in(.18,.34,.48,.60):add(c['splint']+d,rip(.10),.35);add(c['splint']+d+.07,snap(),.7)
add(c['splint']+.62,thud(),.6);seq(c['still']+.1,c['ster'],.286,lambda t:add(t,thud(),.3))
add(c['ster'],whoosh(.4,500,4200),.26);add(c['ster']+.36,rev(snap(),.3,.3),.6);add(c['ster']+.38,squelch(.16),.35);t=T(.75);add(c['ster']+.42,bp(rng.standard_normal(len(t)),300,1200)*np.sin(np.pi*t/.75)*(.6+.4*np.sin(2*np.pi*14*t)),.32);add(c['ster']+.5,squelch(.6,0),.32)
add(c['muscle']+.1,squelch(.4),.35);t=T(1.5);add(c['muscle']+.45,bp(rng.standard_normal(len(t)),500,3000)*(rng.random(len(t))>.7)*np.sin(np.pi*t/1.5),.30);add(c['melt'],rev(squelch(.7,0),.5,.4),.4);seq(c['melt'],c['dont'],.12,lambda t:add(t,drop(240+160*rng.random()),.06,rng.uniform(-.5,.5)))
seq(c['dont']+.05,c['open'],.167,lambda t:add(t,thud(),.4));add(c['open']-.10,whoosh(.2,800,6000),.45);add(c['open']+.1,rip(.22),.45);add(c['open']+.16,rev(thud(),.7,.5),.8);add(c['open']+.2,rev(squelch(.4),.5,.4),.4);add(c['open']+.3,fizz(.4),.5)
# end
add(c['three']+.05,breath(.6),.14);tick(c['three']+.2,.4);tick(c['three']+.7,.4);add(c['shake']-.05,linen(.3),.35);shaking(c['shake'],c['check']+.35,.65);seq(c['shake']+.2,c['check']+.6,.2,lambda t:add(t,fizz(.25),.35,rng.uniform(-.5,.5)))
add(c['check']+.5,rev(snap(),.6,.5),.55,.3);seq(c['check']+.6,D-.3,.17,lambda t:add(t,key(),.15,.4));tick(D-.5,.3);add(D-.32,whoosh(.3,300,1800,0),.18)
done(OUT+'mix.wav',((c['tun'],c['sleep']),(c['tight'],c['quiet']),(c['its'],c['bad']),(c['still'],c['muscle'])))
