import sndlib as L;L.load('quietpatch','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;END=D-.42
for k in('great','why','look','uc','lining','patch','flat','wrong','feel','eight','bile','rect','caught','quiet'):cut(c[k])
def nz(d,l,h):return bp(rng.standard_normal(int(d*sr)),l,h)
def rustle(t,g=.2,d=.4,p=0.,f=9):q=T(d);add(t,nz(d,1100,6500)*np.sin(np.pi*q/d)*(.45+.55*np.abs(np.sin(2*np.pi*f*q))),g,p)
def squish(t,g=.2,d=.35,p=0.):q=T(d);add(t,nz(d,160,1100)*np.sin(np.pi*q/d)**.7*(.4+.6*np.abs(np.sin(2*np.pi*(11-8*q)*q))),g,p)
def boom(t,g=.6):add(t,rev(thud(),.6,.6),g)
def crossout(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+d+.06,snap(),.8)
def bubs(a,b,rate,g=.04):
    t=a
    while t<b:add(t,drop(260+rng.random()*380),g*(.6+.8*rng.random()),rng.uniform(-.6,.6));t+=(.5+rng.random())/rate
def pip(t,g=.35,f=420):add(t,drop(f),g);add(t+.06,drop(f*.7),g*.5)
def breathe(t,d=.6,g=.10):q=T(d);add(t,nz(d,300,1700)*np.sin(np.pi*q/d)**1.4,g)
def steps(a,b,g=.4):
    """shoes on boards, twice a stride"""
    t=np.ceil(a*2.55)/2.55;i=0
    while t<b:add(t,thud(),g,(-.15,.15)[i%2]);add(t+.004,nz(.07,500,3200)*np.exp(-T(.07)*55),g*.8);i+=1;t+=1/2.55
def sea(a,b,g=.10):d=b-a;q=T(d);add(a,nz(d,250,2200)*np.minimum(1,np.minimum(q*4,(d-q)*4))*(.55+.45*np.sin(2*np.pi*.45*q)),g)
def page(t,g=.6):add(t,whoosh(.2,700,5200),g*.8);add(t+.15,snap(),g*1.4);add(t+.16,thud(),g);rustle(t+.12,g*.35,.22,0,14)
sea(0,c['look'],.10);steps(0,c['look']-.4);page(.18,.75);breathe(.7);breathe(2.0);breathe(3.2)
add(c['look']-.35,whoosh(.9,160,2600),.45);bubs(c['look'],c['uc'],6);squish(c['look']+.2,.2,.9)
# colitis climbs from the rectum up
d=c['now']-c['uc'];q=T(d);add(c['uc']+.1,nz(d,180,1500)*np.minimum(1,q*1.2)*np.exp(-np.maximum(0,q-2.2)*2)*(.6+.4*np.abs(np.sin(2*np.pi*4*q))),.24);boom(c['uc']+.2,.7);boom(c['n20'],.5)
for i in range(12):add(c['now']+.05+i*.035,key(),.4,.3)
boom(c['n32']+.05,.4);add(c['now'],whoosh(.6,200,1500,0),.3)
# calm turnover
bubs(c['lining'],c['fire'],7,.05)
for i in range(5):pip(c['old']+.05+i*.2,.16,500-30*i)
for i in range(4):squish(c['new']+.05+i*.28,.18,.2);add(c['new']+.12+i*.28,key(),.5)
# fire
d=c['mist']+.4-c['onfire'];q=T(d);add(c['onfire'],nz(d,120,900)*np.minimum(1,q*3)*np.minimum(1,(d-q)*2)*(.7+.3*np.sin(2*np.pi*3.1*q)),.30)
for i in range(110):add(c['onfire']+d*rng.random(),nz(.03,1500,7000)*np.exp(-T(.03)*150),.45*rng.random(),rng.uniform(-.7,.7))
for h in('d1','d2'):boom(c[h]+.02,1.1);add(c[h],whoosh(.3,300,5000,0),.6);add(c[h]+.02,nz(.35,300,3500)*np.exp(-T(.35)*11),.5)
for h in('r1','r2'):
    for i in range(9):add(c[h]+.03+i*.045,key(),.5,-.4+.1*i);add(c[h]+.03+i*.045,drop(300+22*i),.10)
t=c['rush'];g=.13
while t<c['slip']-.05:add(t,key(),.42,rng.uniform(-.4,.4));add(t,drop(300+rng.random()*140),.09);t+=g;g=max(.045,g*.965)
add(c['slip'],servo(.18),.12);boom(c['slip']+.04,.7);squish(c['slip']+.05,.36,.5)
# patch, hushed
add(c['patch'],whoosh(1.3,140,1500),.34);bubs(c['patch'],c['wrong'],4);pip(c['one']+.3,.3,330);squish(c['flat']+.1,.18,.9)
squish(c['wrong']+.05,.30,.8);boom(c['dys']+.05,.6)
for i in range(18):add(c['canc']+.1+i*.065,drop(200+160*rng.random()),.12+.005*i,rng.uniform(-.4,.4));add(c['canc']+.1+i*.065,key(),.14)
boom(c['canc']+.55,.8);squish(c['canc']+.4,.36,.8)
sea(c['feel'],c['eight'],.09);breathe(c['feel']+.2,.8,.12);add(c['fine'],snap(),.5);boom(c['fine']+.04,.4);crossout(c['isnt'])
# year eight, lamp on
for i in range(8):add(c['eight']+.12+i*.15,snap(),.5,-.4+.1*i);add(c['eight']+.12+i*.15,thud(),.22)
add(c['checks'],snap(),1.);boom(c['checks'],.7);add(c['checks']+.05,servo(.9),.07);bubs(c['checks'],c['bile'],6)
squish(c['bile']+.15,.30,.7);bubs(c['bile'],c['every'],7,.06)
for i in range(4):page(c['every']+i*.25-.12,.34);add(c['every']+.22+i*.25,whoosh(.12,900,5200),.2)
boom(c['rect']+.5,.4);squish(c['rect']+.2,.22,.8);add(c['skip'],whoosh(.6,200,2200),.3)
# dye, wire, out
d=.8;q=T(d);add(c['caught']-.05,nz(d,500,4200)*np.sin(np.pi*q/d)**.7,.34);bubs(c['caught'],c['out'],14,.08)
add(c['out']+.05,servo(.5),.09);squish(c['out']+.1,.28,.5);add(c['come']-.08,snap(),1.);add(c['come']-.07,key(),.8);add(c['come'],whoosh(.6,200,3000),.45);squish(c['come']+.05,.3,.5)
add(c['come']+.45,whoosh(.18,900,5200),.34);add(c['come']+.62,snap(),.7)
sea(c['quiet'],D,.10);steps(c['quiet'],D);page(c['quiet']+.03,.6);breathe(c['quiet']+.9);boom(c['clean']+.05,.8);squish(c['clean']+.1,.24,.6);page(END,.45)
done('/home/claude/px/vid/quietpatch/mix.wav',((c['look'],c['uc']),(c['lining'],c['fire']),(c['patch'],c['feel']),(c['checks'],c['bile']),(c['caught'],c['quiet'])))
