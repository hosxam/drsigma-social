import sndlib as L;L.load('twoexits','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;LOOP=round(D-.45,3)
for k in('dep','lym','chk','pap','third','fol','goes','so','needle','brings','surg','most','p2'):cut(c[k])
nzz=lambda d:rng.standard_normal(int(d*sr))
def cloth(t,d=.3,g=.3,p=0.):add(t,bp(nzz(d),600,4200)*np.hanning(int(d*sr)),g,p)
def bub(t,g=.05,p=0.):add(t,drop(360+rng.random()*460),g,p)
def squish(t,g=.3,p=0.):n=int(.22*sr);add(t,bp(nzz(.22),180,1100)*np.exp(-np.arange(n)/sr*16),g,p);add(t+.02,drop(230),g*.35,p)
def rush(a,b,g=.3,l=180,h=1500):
    d=b-a;x=bp(nzz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*5,(d-k)*6))*(.7+.3*np.sin(2*np.pi*1.7*k)),g)
def pop(t,g=.4,p=0.):add(t,snap(),g,p);add(t+.01,drop(420),g*.5,p)
def crack(t,g=.8):
    for i,x in enumerate((0,.05,.09,.16,.22,.31)):add(t+x,snap(),g*(1-.1*i),-.1+.05*i)
    add(t+.05,thud(),g*.9);add(t+.04,bp(nzz(.3),900,6000)*np.exp(-T(.3)*14),g*.5)
def X2(t):
    for d in(0,.16):add(t+d,whoosh(.15,900,6000),.45);add(t+d+.06,snap(),.75)
# hook: two hands, two lumps, a dot next door, a dot in a bone
for p in(-.4,.4):cloth(.0,.32,.45,p)
add(.24,thud(),.6);squish(.27,.3);[pop(.36,.35,p) for p in(-.4,.4)];add(1.35,thud(),.3)
pop(c['next'],.7,-.4);add(c['next']+.02,thud(),.35,-.4);add(c['other']+.02,whoosh(.55,200,3000),.5,.4);pop(c['bone'],.8,.4);add(c['bone']+.03,thud(),.6,.4)
add(c['dep'],whoosh(.5,150,2200),.5);add(c['dep']+.06,thud(),.4);X2(c['out']);[add(c['thy']+x,thud(),.4) for x in(.05,.6)]
rush(c['drain'],c['river'],.18,300,1400);[bub(t,.08,.3) for t in np.arange(c['drain'],c['river'],.09)];add(c['river'],thud(),.6);rush(c['river'],c['lym'],.5,120,900)
rush(c['lym'],c['chk'],.13,200,900);[bub(t,.07,rng.uniform(-.5,.5)) for t in np.arange(c['lym']+.1,c['chk'],.17)]
[pop(c['chk']+.12+i*.19,.45,.2) for i in range(7)];add(c['nodes'],thud(),.35)
[squish(t,.10,rng.uniform(-.5,.5)) for t in np.arange(c['pap']+.2,c['takes'],.35)];add(c['takes'],whoosh(.4,200,2000),.4);rush(c['takes'],c['third'],.2,200,1100)
[bub(t,.09,rng.uniform(-.4,.4)) for t in np.arange(c['takes'],c['third'],.09)];[squish(c['third']-.35+i*.09,.28) for i in range(4)]
[add(c['third']+.1+i*.12,thud(),.4,-.4+.4*i) for i in range(3)];pop(c['near']+.05,.75);add(c['near']+.05,thud(),.4)
rush(c['fol'],c['brk'],.16,120,700);add(c['cap'],whoosh(.42,700,5000),.35);[squish(t,.16) for t in np.arange(c['cap']+.35,c['brk'],.13)]
crack(c['brk']+.10,.85);rush(c['brk']+.25,c['goes'],.5,140,1300);[bub(t,.10,rng.uniform(-.2,.6)) for t in np.arange(c['brk']+.45,c['goes'],.10)]
rush(c['goes'],c['so'],.42,120,900);[(add(t,thud(),.42),add(t+.14,thud(),.24)) for t in np.arange(c['goes']+.1,c['so']-.2,.72)]
[pop(c['lungs']+.06+i*.07,.5,-.4+.2*i) for i in range(5)];add(c['bones']-.12,whoosh(.35,200,2500),.45);[pop(c['bones']+.06+i*.08,.6,-.3+.2*i) for i in range(4)]
add(c['so']+.12,thud(),.35);pop(c['so']+.38,.4);X2(c['clear']+.02);add(c['clear']+.12,whoosh(.4,200,2800),.5);pop(c['clear']+.36,.8);add(c['clear']+.38,thud(),.6)
add(c['ndl']-.1,whoosh(.26,900,7000),.55,.4);squish(c['ndl']+.15,.45);add(c['ndl']+.16,snap(),.5)
squish(c['brings']+.03,.35);add(c['brings']+.05,whoosh(.2,500,4000),.35);[bub(c['brings']+.15+i*.07,.08,rng.uniform(-.5,.5)) for i in range(13)]
[add(c['cant']+i*.022,key(),.16) for i in range(18)];add(c['cant']+.5,thud(),.55);add(c['cant']+.5,snap(),.4)
[add(c['surg']+.05+i*.05,key(),.18) for i in range(8)];cloth(c['tk']-.25,.3,.3,.3);squish(c['tk'],.5);add(c['tk']+.02,whoosh(.7,150,1600),.4);add(c['gl']-.28,whoosh(.2,600,5000),.4,-.3);crack(c['gl']-.05,.28)
[(add(c['most']+.05+i*.03,thud(),.2,-.4+.4*(i%3)),add(c['most']+.40+i*.05,snap(),.35,-.4+.4*(i%3))) for i in range(10)]
add(c['get'],whoosh(.28,500,5000),.4);add(c['get']+.26,thud(),.4);add(c['chd']+.02,snap(),.6);add(c['chd']+.1,snap(),.5)
rush(c['p2'],c['f2'],.16,300,1300);[bub(t,.08,-.4) for t in np.arange(c['p2']+.05,c['f2'],.1)];rush(c['f2'],LOOP,.42,120,900);[pop(c['f2']+.5+i*.06,.4,.4) for i in range(5)];[add(t,thud(),.38,.3) for t in np.arange(c['f2']+.1,LOOP-.1,.72)]
for x in('same','two'):add(c[x],thud(),.45)
for p in(-.4,.4):cloth(LOOP-.35,.5,.3,p)
done('/home/claude/px/vid/twoexits/mix.wav',((c['lym'],c['chk']),(c['takes'],c['so'])))
