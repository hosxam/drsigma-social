import sndlib as L;L.load('loudwire','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;END=D-.34
for k in('who','both','watch','you','here','scream','rush','loose','stones','head','wire','cam','hear','months','ibs','first','fl','turn','meals','oats','med','right'):cut(c[k])
def nz(d,l,h):return bp(rng.standard_normal(int(d*sr)),l,h)
def squish(t,g=.2,d=.35,p=0.):q=T(d);add(t,nz(d,160,1100)*np.sin(np.pi*q/d)**.7*(.4+.6*np.abs(np.sin(2*np.pi*(11-8*q)*q))),g,p)
def boom(t,g=.6):add(t,rev(thud(),.6,.6),g)
def crossout(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+d+.06,snap(),.8)
def tickk(t,g=.8):add(t,whoosh(.16,900,5200),g*.35);add(t+.12,snap(),g);add(t+.13,key(),g*.6)
def pip(t,g=.3,f=420,p=0.):add(t,drop(f),g,p);add(t+.06,drop(f*.7),g*.5,p)
def breathe(t,d=.6,g=.10):q=T(d);add(t,nz(d,300,1700)*np.sin(np.pi*q/d)**1.4,g)
def hum(a,b,g=.07):d=b-a;q=T(d);add(a,nz(d,90,320)*np.minimum(1,np.minimum(q*5,(d-q)*5)),g)
def ruffle(t,g=.2,d=.4):q=T(d);add(t,nz(d,1100,6500)*np.sin(np.pi*q/d)*(.45+.55*np.abs(np.sin(2*np.pi*9*q))),g)
def crackle(a,b,g=.3,rate=26):
    """the wire roaring: electrical spit and fizz"""
    d=b-a;q=T(d);e=np.minimum(1,np.minimum(q*8,(d-q)*8));add(a,nz(d,900,7000)*e*(.35+.65*(np.repeat(rng.random(int(d*30)+2),sr//30)[:len(q)]>.45)),g*.55)
    for i in range(int(d*rate)):add(a+d*rng.random(),nz(.03,1500,8000)*np.exp(-T(.03)*150),g*2.2*rng.random(),rng.uniform(-.6,.6))
def bubble(t,g=.22,p=0.):
    for i in range(3):add(t+i*.07,drop(240+70*i+rng.random()*50),g*(1-.2*i),p)
def dialturn(a,b,n,g=.6):
    for i in range(n):t=a+(b-a)*(i/(n-1));add(t,key(),g,0);add(t,snap(),g*.45)
# hook
tickk(.14,1.0);boom(.27,.55);squish(.5,.10,.8)
add(c['blood']-.05,whoosh(.28,400,4000),.5);add(c['blood']+.21,ting((2100,3300)),.10);add(c['blood']+.21,snap(),.7);tickk(c['blood']+.55,.8)
add(c['bent'],whoosh(.5,200,3600),.6);boom(c['bent']+.42,.9);ruffle(c['bent']+.5,.18,.5);breathe(c['bent']+.6,.5,.16);breathe(c['who']+.05,.6,.14)
tickk(c['both']+.06,.7);tickk(c['both']+.30,1.);add(c['watch']-.4,whoosh(.5,160,2400),.5)
# the quiet bubble
bubble(c['watch']+.15,.30,-.4);squish(c['watch']+.2,.20,.7);bubble(c['gas'],.22);squish(c['str'],.34,.6);add(c['str']+.05,servo(.3),.05);pip(c['nerve']+.1,.14,700);
for i in range(6):add(c['nerve']+.1+i*.2,key(),.10)
add(c['nerve']+.1,breath(.8),.05);add(c['brain']+.4,drop(300),.12);add(c['brain']+.45,breath(.7,0),.05)
for i in range(5):bubble(c['you']+.15+i*.42,.18,-.5+.25*i)
for i in range(9):add(c['you']+.1+i*.25,key(),.25)
# you and her
add(c['same'],whoosh(.3,300,4200),.45);boom(c['same']+.24,.5);bubble(c['same']+.5,.24,-.5);bubble(c['same']+.56,.24,.5);squish(c['size'],.24,.5,-.4);squish(c['size']+.05,.24,.5,.4);add(c['size']+.2,snap(),.6)
dialturn(c['here']+.42,c['scream']-.32,24,.8);d=c['scream']-c['here']-.4;q=T(d);add(c['here']+.4,nz(d,300,3000)*(q/d)**2,.40);boom(c['scream']-.30,1.)
add(c['scream'],zap()*.8,.5,.4);crackle(c['scream'],c['shout'],.15);add(c['shout'],zap(),.8,.3);boom(c['shout'],.8);crackle(c['shout'],c['rush'],.34,40)
# rush, stall
d=c['stall']-c['rush'];q=T(d);add(c['rush'],nz(d,250,2600)*np.minimum(1,q*6)*(.4+.6*np.abs(np.sin(2*np.pi*5*q))),.42);add(c['rush'],whoosh(.8,200,3500),.5);boom(c['stall'],1.);add(c['stall'],snap(),.8);add(c['stall']+.08,servo(.3)[::-1],.09);squish(c['stall']+.1,.22,.5)
d=c['stones']-c['loose'];q=T(d);add(c['loose'],nz(d,180,1500)*np.minimum(1,np.minimum(q*8,(d-q)*8))*(.5+.5*np.abs(np.sin(2*np.pi*3.3*q))),.40);bubble(c['loose']+.3,.2);bubble(c['loose']+.7,.2)
ruffle(c['loose'],.2,.18);ruffle(c['stones'],.25,.18)
for i in range(5):add(c['stones']+.03+i*.09,thud(),.5-.06*i,-.4+.2*i);add(c['stones']+.03+i*.09,snap(),.3)
# head? no
add(c['head']+.02,whoosh(.2,500,4200),.35);boom(c['head']+.1,.4);crossout(c['no']);boom(c['no']+.1,.6)
crackle(c['wire'],c['cam'],.20,24);add(c['wire']+.55,whoosh(.75,250,4200),.5);boom(c['wire']+.05,.5);add(c['cam']-.9,servo(.25),.06)
crackle(c['cam'],c['hear'],.13,16);add(c['cam'],servo(.9),.07);squish(c['cam']+.2,.16,.7);tickk(c['cam']+.35,.4)
hum(c['hear'],c['months'],.08);ruffle(c['hear']+.2,.12,.5)
for i in range(16):add(c['hear']+.05+i*.095,key(),.16,rng.uniform(-.5,.5))
for i in range(6):add(c['months']+i*.06,snap(),.35,-.4+.16*i)
for k in('months','toilet','stools'):boom(c[k]+.05,.4);tickk(c[k]+.14,.6)
q=T(.5);add(c['toilet']+.1,nz(.5,400,2600)*np.sin(np.pi*q/.5),.16);squish(c['stools']+.1,.24,.4);add(c['stools']+.5,thud(),.5)
ruffle(c['ibs'],.25,.3)
for i in range(20):add(c['ibs']+.06+i*.034,key(),.34,-.2+.02*i)
add(c['real'],whoosh(.24,400,3000),.4);boom(c['real']+.24,1.1);add(c['real']+.24,snap(),1.)
# tests
add(c['first']+.05,whoosh(.25,400,4000),.35);add(c['first']+.24,ting((2100,3300)),.10);tickk(c['coe']+.45,.8);add(c['infl'],whoosh(.22,300,3000),.35);add(c['infl']+.2,thud(),.6);tickk(c['infl']+.40,.8)
for k in('fl','wt','fifty','night'):boom(c[k]+.02,.7);add(c[k],snap(),.8);ruffle(c[k]+.03,.12,.2)
for i in range(3):add(c['look']+i*.16,beep(1040,.07),.10)
boom(c['look'],.8);add(c['look'],whoosh(.2,500,5000),.5)
# down
dialturn(c['turn']+.2,c['turn']+.75,9,.8);d=.8;q=T(d);add(c['turn']+.15,nz(d,300,2600)*(1-q/d)**1.5,.28)
add(c['meals'],whoosh(.2,300,3000),.3);add(c['meals']+.17,ting((1500,2350)),.10);add(c['meals']+.17,thud(),.6)
for i in range(3):add(c['meals']+.15+i*.14,snap(),.5)
add(c['oats'],whoosh(.18,300,3000),.3);add(c['oats']+.14,thud(),.7);ruffle(c['oats']+.12,.2,.25);tickk(c['oats']+.22,.6)
add(c['bran'],whoosh(.16,300,3000),.3);add(c['bran']+.11,thud(),.6);ruffle(c['bran']+.1,.3,.3);crossout(c['bran']+.12)
add(c['med']+.13,thud(),.7);add(c['med']+.13,ting((1900,2900)),.07);dialturn(c['med']+.3,c['med']+1.0,8,.45);add(c['med']+.5,breath(1.,0),.10)
hum(c['right'],D,.05);tickk(c['right']+.25,1.);boom(c['right']+.38,.5);add(c['she'],whoosh(.42,200,3400),.5);tickk(c['she']+.42,1.);boom(c['she']+.55,.6);bubble(c['she']+.65,.22);breathe(c['she']+.8,.8,.12);add(END-.05,whoosh(.4,200,3600),.5)
done('/home/claude/px/vid/loudwire/mix.wav',((c['watch'],c['you']),(c['stall'],c['head']),(c['cam'],c['hear'])))
