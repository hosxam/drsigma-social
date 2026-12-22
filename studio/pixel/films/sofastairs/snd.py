import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('sofastairs','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F,math
c=C;U=rng.uniform
for k in('sofa','watch','now','fast','healthy','cant','feels','sits','slows','same','five','wife','angina','test','ever','plaque','call','didnt'):cut(c[k])
cut(c['even']+.55);cut(c['but']+.36);cut(c['test']+.5)
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def step():t=T(.14);return .9*np.sin(2*np.pi*(125*t-280*t*t))*np.exp(-t*34)+.45*bp(rng.standard_normal(len(t)),400,1900)*np.exp(-t*55)
def creak(d=.25,f=300):t=T(d);r=rng.standard_normal(len(t));g=(np.sin(2*np.pi*(38+30*t/d)*t)>.75);return bp(r*g,f,f*4)*np.sin(np.pi*t/d)**.7
def lub():t=T(.15);return (np.sin(2*np.pi*(78*t-90*t*t))*np.exp(-t*24)+.18*bp(rng.standard_normal(len(t)),90,420)*np.exp(-t*30))*np.minimum(1,t*180)
def dub():t=T(.11);return (np.sin(2*np.pi*(104*t-130*t*t))*np.exp(-t*34)+.16*bp(rng.standard_normal(len(t)),120,600)*np.exp(-t*40))*np.minimum(1,t*180)
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def sofa(t,g=1.):add(t,thud(),.8*g);add(t,nz(.45,140,900,9),.62*g);add(t+.05,creak(.3,240),.35*g);add(t+.1,swish(.5,500,2600),.12*g)
def throb(t,g=.6):add(t,rev(lub(),.35,.35),g)
def tight(d):t=T(d);return bp(rng.standard_normal(len(t)),110,420)*(.55+.45*np.sin(2*np.pi*1.45*t))*np.minimum(1,np.minimum(t*8,(d-t)*8))
def flow(a,b,g=.16,l=260,h=1100):
    d=b-a;t=T(d);add(a,bp(rng.standard_normal(len(t)),l,h)*(.6+.4*np.sin(2*np.pi*1.5*t)**2)*np.minimum(1,np.minimum(t*8,(d-t)*8)),g)
def climbs(a,b,g=.55):
    for i,t in enumerate(np.arange(a+.05,b-.02,20/22/2)):add(t,step(),g,-.15 if i%2 else .15);add(t+.03,creak(.16,380),.12*g)
    for t in np.arange(a+.1,b-.25,.9):add(t,breath(.35),.12);add(t+.42,breath(.3),.08)
# hook
add(0,swish(.2,500,3000),.22);add(.235,step(),1.0);add(.24,creak(.3,340),.30);add(.24,rev(thud(),.8,.6),.95);add(.36,breath(.22,1),.32);add(.46,swish(.14,700,3200),.35);add(.55,nz(.08,250,1200,40),.5);add(.25,tight(c['sofa']-.25),.85)
for t in(.62,.95,1.28):throb(t,.6)
s=c['sofa'];add(s,swish(.4,350,1800),.3);sofa(s+.42,1.);add(s+.9,breath(1.0),.26);add(s+.45,tight(.9),.4)
throb(c['so']+.02,.7);throb(c['so']+.75,.6);add(c['watch']-.3,whoosh(.45,150,2200),.42)
# heart beats straight from the picture
seg=[(c['watch'],c['even']+.5,.75),(c['fast'],c['healthy'],.85),(c['slows'],c['same'],.85),(c['angina'],c['test'],.6),(c['hungry'],c['sits'],.4),(c['same'],c['five'],.35),(c['ever']+.5,c['call'],.5),(c['didnt'],D-.1,.45),(c['even']+.5,c['now'],.3)]
tt=np.arange(0,D,.004);ph=np.array([F.PHB(x) for x in tt])%1
def crossings(q):return tt[1:][(ph[:-1]<q)&(ph[1:]>=q)]
for a,b,g in seg:
    for t in crossings(.16):
        if a<=t<b:add(t,lub(),g)
    for t in crossings(.50):
        if a<=t<b:add(t,dub(),g*.7)
# the score: one tick for every segment that changes
pn,pg=F.score(0)
for t in np.arange(c['watch'],D-.05,1/60):
    n,g=[round(x) for x in F.score(t)]
    if n!=round(pn):add(t,key(),.42,-.3);add(t,nz(.05,500,1500,80),.20,-.3)
    if g!=round(pg):add(t,key(),.42,.3);add(t,nz(.05,300,900,70),.24,.3)
    pn,pg=n,g
for i in range(8):add(c['watch']+.27+i*.02,key(),.28)
add(c['gets'],snap(),.4)
add(c['even']+.15,whoosh(.42,150,2600),.48);flow(c['even']+.5,c['now'])
for t in np.arange(c['years']-.05,c['years']+.95,.11):add(t,nz(.10,160,800,26),.40,U(-.3,.3));add(t+.03,creak(.09,500),.14)
add(c['gap'],swish(.5,700,2600),.20);add(c['gap']+.05,thud(),.4)
climbs(c['now'],c['fast'],.7);climbs(c['asks'],c['healthy'],.45);add(c['asks'],whoosh(.25,300,2400),.25);add(c['asks']+.02,snap(),.45)
flow(c['healthy'],c['cant'],.24,220,900);add(c['wide']-.05,swish(.55,160,900),.7);add(c['wide']-.02,creak(.35,170),.22)
for i in range(4):add(c['cant']+.06+i*.2,creak(.15,260),.5);add(c['cant']+.06+i*.2,nz(.09,140,600,30),.45)
add(c['cant']+.02,thud(),.5);add(c['hungry'],rev(swish(.9,120,500),.5,.5),.6);flow(c['cant'],c['feels'],.10,500,1900)
add(c['feels'],tight(c['sits']-c['feels']),.85);add(c['feels']+.1,breath(.4),.25)
for k in('chest','jaw','arm'):add(c[k],rev(thud(),.4,.4),.65);add(c[k],nz(.18,180,900,18),.35)
s=c['sits'];add(s,swish(.35,350,1800),.28);sofa(s+.36,.9)
flow(c['same'],c['five'],.15);add(c['enough'],breath(.8),.16)
for i,t in enumerate(np.arange(c['five']+.05,c['wife'],.09)):
    if t<c['fine']-.05:add(t,key(),.40,.2*(-1)**i);add(t,nz(.03,1200,4200,130),.16)
add(c['fine'],breath(.7),.24);add(c['fine']-.03,snap(),.35)
for i in range(3):add(c['wife']+.0+i*.19,step(),.26,.4);add(c['wife']+i*.19,swish(.16,900,4000),.10,.4)
add(c['pulled'],snap(),.65);add(c['pulled']+.02,swish(.14,700,3000),.25)
x=c['but']-.02
for d in(0,.16):add(x+d,whoosh(.16,900,6000),.42);add(x+d+.06,snap(),.75)
climbs(c['but']+.36,c['fades'],.6);add(c['but']+.36,tight(c['fades']-c['but']-.36),.5);add(c['fades']-.04,whoosh(.25,300,3000),.32);sofa(c['fades']+.06,.45);add(c['fades']+.25,breath(.8),.2)
add(c['angina']+.0,whoosh(.22,600,3600),.26);add(c['angina']+.2,snap(),.7)
a=c['test'];add(a,servo(.44),.10)
for i in range(5):add(a+.05+i*.085,nz(.03,1500,6000,110),.35,-.4+.2*i)
add(a+.5,servo(.36),.09);add(a+.5,whoosh(.32,900,7000),.22);add(a+.68,snap(),.6)
# night
a=c['ever'];add(a,swish(.4,200,700),.12);w=a+.42;add(w,rev(thud(),.9,.7),1.0);add(w,breath(.22),.42);add(w+.05,tight(c['plaque']-w),.75);add(w+.06,creak(.25,260),.25)
for t in(w+.55,w+1.1,w+1.65):add(t,breath(.34),.2)
k=c['crack'];add(c['plaque'],whoosh(.5,150,2200),.34);add(k-.12,creak(.14,600),.45);add(k,snap(),1.1);add(k,rev(thud(),.8,.7),1.0);add(k+.01,nz(.25,900,6000,16),.45);flow(c['plaque'],c['call'],.14,400,1700)
for t in np.arange(c['clot'],c['call']-.05,.075):add(t,nz(.07,180,1000,36),.34,U(-.4,.4));add(t,drop(170+U(-30,30)),.06)
a=c['call'];add(a,whoosh(.28,400,3000),.3);add(a+.35,snap(),.8);add(a+.36,nz(.05,300,1200,60),.4)
for t in np.arange(a+.42,c['didnt'],.20):add(t,nz(.10,130,420,16),.50,.3);add(t+.04,nz(.05,1200,3000,50),.12,-.3)
a=c['didnt'];add(a+.10,whoosh(.28,300,2600),.28);flow(a+.2,c['only'],.13);add(a+.36,snap(),.4)
a=c['only'];e=D-.30;add(a+.12,creak(.3,240),.35);add(a+.2,swish(.5,350,1700),.26);add(a+.30,nz(.3,140,800,12),.35)
for i,q in enumerate((.42,.56,.70)):add(a+.12+(e-a+.18)*q*.9,step(),.55,-.2+.2*i)
add(D-.30,step(),.8);add(D-.29,creak(.22,340),.25);add(D-.45,tight(.42),.4)
done('/home/claude/px/vid/sofastairs/mix.wav',((c['watch'],c['now']),(c['healthy'],c['feels']),(c['slows'],c['five']),(c['plaque'],c['call'])))
