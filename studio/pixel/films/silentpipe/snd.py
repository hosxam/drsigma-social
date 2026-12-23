import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('silentpipe','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F,math
c=C;U=rng.uniform
for k in(F.T0,c['had'],c['noth'],c['back'],c['into']+.42,c['smoke'],c['part'],c['runs'],c['great'],c['mon2'],c['fine'],c['dont'],c['press2'],c['chol'],c['sug'],c['smk'],c['work'],c['sun']):cut(k)
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def lub(g=1.):t=T(.15);return (np.sin(2*np.pi*(78*t-90*t*t))*np.exp(-t*24)+.18*bp(rng.standard_normal(len(t)),90,420)*np.exp(-t*30))*np.minimum(1,t*180)*g
def dub(g=1.):t=T(.11);return (np.sin(2*np.pi*(104*t-130*t*t))*np.exp(-t*34)+.16*bp(rng.standard_normal(len(t)),120,600)*np.exp(-t*40))*np.minimum(1,t*180)*g
def slap(g=1.):t=T(.13);return g*(.7*np.sin(2*np.pi*(135*t-320*t*t))*np.exp(-t*38)+1.*bp(rng.standard_normal(len(t)),700,4200)*np.exp(-t*70)+.35*bp(rng.standard_normal(len(t)),2500,8000)*np.exp(-t*30))
def crack(d=.3,n=14):
    a=np.zeros(int(d*sr))
    for i in range(n):j=int(U(0,.8)*d*sr);b=nz(.03,1500,8000,170)*U(.4,1);a[j:j+len(b)]+=b[:len(a)-j]
    return a
def creak(d,f):t=T(d);n=rng.standard_normal(len(t));g=(np.sin(2*np.pi*(26+18*t/d)*t)>.80)*1.;return bp(g*n,f,f*4)*np.sin(np.pi*t/d)
def squish(g=1.):return g*nz(.18,160,1000,20)
def sea(a,b,g=.12):d=b-a;t=T(d);n=rng.standard_normal(len(t));add(a,(bp(n,240,1100)*(.6+.4*np.sin(2*np.pi*.45*t+a))+.30*bp(np.roll(n,777),1800,5200)*(.5+.5*np.sin(2*np.pi*.45*t+a)))*np.minimum(1,np.minimum(t*8,(d-t)*8)),g)
def flow(a,b,g=.20,f=1.24):d=b-a;t=T(d);add(a,bp(rng.standard_normal(len(t)),130,900)*(.45+.55*np.sin(np.pi*f*(t+a))**2)*np.minimum(1,np.minimum(t*8,(d-t)*8)),g)
def page(t):add(t,swish(.13,1500,7000),.45,.4);add(t+.12,snap(),.6,.4);add(t+.12,thud(),.35,.4)
def crossout(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+d+.06,snap(),.8)
def tape(a,b,g=.4):
    for t in np.arange(a,b,.042):add(t,key(),g)
    d=b-a;t=T(d);add(a,bp(rng.standard_normal(len(t)),500,3500)*(.5+.5*np.sin(2*np.pi*24*t))*np.minimum(1,np.minimum(t*10,(d-t)*10)),g*.5)
# shoes: every ground contact that is on screen
def strikes(a,b):
    q=np.arange(a,b,.002);s=np.array([F.STR(x) for x in q]);return q[1:][s[1:]<s[:-1]-.05]
sea(0,F.T0,.15);add(0,whoosh(.16,500,4000),.45)
for i,t in enumerate(strikes(0,F.T0)):add(t,slap(),1.2 if i==0 else .95,(-.2,.2)[i%2]);add(t+.02,swish(.12,300,1600),.10)
page(.10)
# stop dead
z=F.T0;page(z+.0);add(z,slap(1.2),1.1);add(z+.03,nz(.32,1400,5200,8),.45);add(z+.04,rev(thud(),.7,.6),.9);t=T(c['noth']-z);add(z,bp(rng.standard_normal(len(t)),110,420)*np.minimum(1,np.minimum(t*2,(t[-1]-t)*4)),.16)
for i in range(9):
    t=c['had']+.05+i*.40*(1+.0*i)
    if t<c['noth']-.1:add(t,lub(),.95-.05*i);add(t+.17,dub(),.5-.03*i)
add(c['had']+.1,breath(.7),.28);add(c['had']+1.0,breath(.8),.22);add(c['what'],whoosh(.35,300,2600),.25)
# the glass man
add(c['noth']-.02,whoosh(.4,900,6000),.28);
for i in range(3):
    t=c['noth']+.25+i/1.25*.75
    if t<c['back']-.05:add(t,lub(),.55);add(t+.24,dub(),.3)
add(c['back']-.2,whoosh(.3,300,3000),.3)
# rewind, dive into the artery
tape(c['back'],c['into'],.42);add(c['back']+.05,whoosh(.8,200,3400,0),.35);add(c['into'],whoosh(.6,200,3400),.42);flow(c['into']+.3,c['smoke'],.42)
add(c['smoke']-.2,whoosh(.35,300,3000),.3)
# smoke, pressure, scuffed lining
t=T(c['tiny']-c['smoke']+.2);add(c['smoke'],bp(rng.standard_normal(len(t)),1600,7000)*np.minimum(1,np.minimum(t*4,(t[-1]-t)*3)),.12)
for k in range(4):
    t=c['press']+.02+k*.30
    if t+.17<c['tiny']+.1:add(t,swish(.18,260,1500),.28);add(t+.17,thud(),1.0);add(t+.17,lub(),.8)
add(c['scr'],crack(.4,20),.9);add(c['scr']+.02,nz(.3,900,4000,12),.45)
flow(c['tiny'],c['part'],.20)
for t0,g,p,r,ph in F.PRT:add(t0+.6,drop(560+60*(r==8)+U(-60,60)),.065,-.25+.5*g);add(t0+.62,squish(.4),.35,-.25+.5*g)
for i,(t0,g,p,s) in enumerate(F.CELLS):
    add(t0+.02,swish(.42,200,1000),.30,-.3+.6*g);add(t0+.47,creak(.3,190),.45,-.3+.6*g);add(t0+.5,squish(),.7,-.3+.6*g)
for t in np.arange(c['eat'],c['stay'],.12):add(t+U(0,.04),squish(U(.5,1)),.60,U(-.4,.4));add(t+.03+U(0,.03),nz(.04,900,3200,90),.30,U(-.4,.4))
for i in range(5):add(c['stay']+.04+i*.09,thud(),.40,-.5+.25*i)
# the years
flow(c['part'],c['runs'],.32)
yr=[int(F.years(x)+1e-6) for x in np.arange(0,D,.01)]
for i in range(int(c['part']*100),int(c['mon2']*100)):
    if yr[i]!=yr[i-1]:add(i/100,key(),1.0,-.4);add(i/100,snap(),.35,-.4)
for t in np.arange(c['part']+.1,c['bulge'],.17):add(t,squish(.6),.40,.2);add(t,drop(600+U(-80,80)),.035,-.1)
add(c['bulge'],creak(1.1,170),.75,.2);add(c['bulge']+.05,swish(1.2,120,520),.55);add(c['thru']+.05,swish(.8,250,1500),.40)
a=c['runs'];sea(a,c['mon2'],.15)
for i,t in enumerate(np.arange(a+.08,c['great']-.03,F.PER/2)):add(t,slap(),.7,(-.15,.15)[i%2])
add(c['great']+.05,breath(.6),.22);add(c['great']+.1,snap(),.4)
# Monday
page(c['mon2']+.02);flow(c['mon2'],c['clot'],.32);x=c['tear'];add(c['cap'],creak(1.2,330),.55);t=T(1.0);add(x-1.0,bp(rng.standard_normal(len(t)),400,2600)*(t/1.)**2.2,.38)
add(x,rev(thud(),1.0,.8),1.15);add(x,nz(.28,700,6000,14),.95);add(x,crack(.4,26),.9);add(x,snap(),.8)
for i in range(26):add(x+.18+i*.055+.38,nz(.04,1300,4600,80),.42,U(-.4,.2));add(x+.18+i*.055+.38,drop(420+U(-60,60)),.035)
for t in np.arange(c['clot'],c['block']+.5,.10):add(t,squish(U(.6,1.1)),.55,U(-.3,.1))
flow(c['clot'],c['block']+.2,.24);add(c['build']+.05,snap(),.6)
for i in range(18):add(c['build']+.12+i*.062,key(),.55,-.4+.045*i)
add(c['block'],snap(),.7);add(c['block']+.1,rev(thud(),1.,.8),1.2);add(c['block']+.12,swish(.5,90,380),.8)
for i,g in enumerate((.6,.4,.2)):add(c['block']+.35+i*.26,lub(),g)
# the wrong thought
sea(c['fine'],c['dont'],.12);add(c['fine']+.02,swish(.12,900,5000),.35);add(c['fine']+.1,snap(),.6);add(c['how']+.05,whoosh(.2,500,3000),.25);flow(c['how']+.1,c['closes'],.20)
crossout(c['until']+.0);add(c['closes']-.02,rev(thud(),.9,.7),1.1);add(c['closes'],squish(1.2),.8)
# backwards to the clinic
tape(c['dont'],c['press2']-.05,.42);add(c['dont']+.05,whoosh(1.0,200,3600,0),.45);add(c['dont']+.45,nz(.2,700,5000,14)[::-1],.6)
for i in range(4):add(c['press2']+.06+i*.13,swish(.11,700,3600),.42,-.3);add(c['press2']+.12+i*.13,nz(.03,200,900,90),.35,-.3)
for i in range(7):add(c['press2']+.12+i*.07,key(),.5,-.3)
add(c['chol']+.02,swish(.2,500,3000),.35);t=T(.36);add(c['chol']+.13,bp(rng.standard_normal(len(t)),350,1700)*np.sin(np.pi*t/.36)*(.6+.4*np.sin(2*np.pi*13*t)),.5);[add(c['chol']+.45+i*.07,drop(480+40*i),.06) for i in range(5)]
add(c['sug']+.06,nz(.03,1500,6000,90),.7);add(c['sug']+.14,drop(620),.14);add(c['sug']+.33,snap(),.5);add(c['sug']+.36,nz(.05,900,3000,60),.35)
a=c['smk'];add(a+.06,swish(.22,400,2200),.3);add(a+.28,thud(),.6);add(a+.28,nz(.40,2200,8000,8),.45);add(a+.30,crack(.3,14),.5)
for k in F.KS[:4]:add(c[k]+.10,snap(),.45,.3)
# the dial
a=c['work']
for i in range(4):add(a+.10+i*.11,swish(.2,500,3000),.22,-.4+.26*i);add(a+.34+i*.11,thud(),.65);add(a+.34+i*.11,snap(),.45)
for i in range(16):add(a+.35+i*.05,key(),.55,.2)
add(c['next']+.25,rev(thud(),.5,.5),.7);
for i in range(12):add(c['treat']+.06+i*.055,key(),.5,-.2)
add(c['treat']+.05,swish(.7,240,1700),.40);add(c['treat']+.76,snap(),.6)
# next Sunday
a=c['sun'];sea(a,D-.02,.15);add(a+.1,creak(.35,420),.45);add(a+.3,swish(.25,900,4200),.3);add(a+.55,snap(),.4);page(c['bef']-.02)
for i in range(4):add(c['ask']+.10+i*.09,snap(),.6,-.4);add(c['ask']+.34+i*.09,key(),.7,-.4)
add(F.RB_,swish(.25,300,2000),.3)
for i,t in enumerate([x for x in strikes(F.RS-F.DUR+F.PER*4,F.PER*4)]):add(t+F.DUR-F.PER*4,slap(),.95,(.2,-.2)[i%2])
done('/home/claude/px/vid/silentpipe/mix.wav',((c['into']+.42,c['runs']),(c['mon2'],c['block']+.3)))
