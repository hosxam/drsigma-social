import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('hcm','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F,math
c=C;U=rng.uniform
for k in('look','wall','born','grew','now','sqz','valve','hard','scar','faint','hrt','uncle','listen','scan','fam','end'):cut(c[k])
cut(c['scan']+.52)
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def crowd(d,fi=.05,fo=.3):
    t=T(d);n=rng.standard_normal(len(t));w=.7+.3*np.sin(2*np.pi*.7*t)*np.sin(2*np.pi*1.9*t+1);return (bp(n,250,900)+.6*bp(np.roll(n,777),900,2600))*w*np.minimum(1,np.minimum(t/fi,(d-t)/fo))
def step():t=T(.10);return .8*np.sin(2*np.pi*(120*t-300*t*t))*np.exp(-t*42)+.5*bp(rng.standard_normal(len(t)),500,2600)*np.exp(-t*60)
def lub(g=1.):t=T(.15);return (np.sin(2*np.pi*(78*t-90*t*t))*np.exp(-t*24)+.18*bp(rng.standard_normal(len(t)),90,420)*np.exp(-t*30))*np.minimum(1,t*180)*g
def dub(g=1.):t=T(.11);return (np.sin(2*np.pi*(104*t-130*t*t))*np.exp(-t*34)+.16*bp(rng.standard_normal(len(t)),120,600)*np.exp(-t*40))*np.minimum(1,t*180)*g
def steps(a,b,g=.4):
    for i,t in enumerate(np.arange(a,b,.25)):add(t,step(),g,-.15 if i%2 else .15)
def pant(a,b,g=.09):
    for t in np.arange(a,b,.5):add(t,breath(.24),g);add(t+.25,breath(.22),g*.7)
def flutter(d):t=T(d);return bp(rng.standard_normal(len(t)),60,260)*(.5+.5*np.sin(2*np.pi*(9+1.5*np.sin(2*np.pi*1.3*t))*t))*np.minimum(1,np.minimum(t,d-t)*6)
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def run_(a,b,g=.20):add(a,crowd(b-a,.12,.12),g);steps(a+.02,b-.05,.42);pant(a+.05,b-.3)
# hook: the noise of a full ground, cut dead
add(0,crowd(.74,.01,.05),.42);steps(.02,.5,.6);add(.0,whoosh(.45,300,2600),.18)
add(.62,snap(),.5);add(.86,thud(),.75);add(.88,nz(.25,300,1800,14),.40);add(1.17,rev(thud(),.8,.6),1.0);add(1.17,nz(.4,180,1100,10),.5);add(1.2,nz(.25,1800,6000,18),.15)
add(.7,flutter(3.7),.34)
for i,t in enumerate(np.arange(1.95,3.4,.26)):add(t,step(),.10+.03*i,.5)
add(1.25,rev(crowd(1.0,.5,.5),.8,.8),.05)
# look inside
add(c['look'],whoosh(.42,900,6000),.22);add(c['look'],servo(.4),.05);add(c['look']+.40,whoosh(.5,200,2400),.34)
# every beat we see in the section, from the picture's own clock
seg=[(c['wall'],c['born'],.55),(c['grew'],c['now'],.6),(c['now']+.1,c['sqz'],.35),(c['sqz'],c['valve'],.75),(c['hard'],c['scar'],.55),(c['scar'],c['beat'],.28),(c['hrt'],c['uncle'],.7),(c['last'],D-.3,.5)]
tt=np.arange(0,D,.004);ph=np.array([F.PHB(x) for x in tt])%1
def crossings(q):return tt[1:][(ph[:-1]<q)&(ph[1:]>=q)&(ph[1:]-ph[:-1]<.5)]
for a,b,g in seg:
    for t in crossings(.03):
        if a<=t<b:
            add(t,lub(),g)
            if a>=c['grew']-.1 and b<=c['scar']+.01:s=F.sev(t) if t<c['valve'] else (.9 if t>=c['hard'] else 0.);add(t+.04,swish(.24,320+500*s,1300+2600*s),.10+.16*s)
    for t in crossings(.48):
        if a<=t<b:add(t,dub(),g*.75)
add(c['thick'],rev(thud(),.4,.4),.5)
# gene
for i in range(int((c['grew']-c['born'])*9)):add(c['born']+.05+i/9,drop(620+U(-80,220)),.05,U(-.6,.6))
add(c['born']+.45,zap()[:int(.25*sr)],.18);add(c['born']+.45,hiss(1.0),.04)
# growing wall: stretch and creak
for t in np.arange(c['grew']+.2,c['way']+.25,.09):add(t,nz(.09,180,900,30),.24,U(-.3,.3))
add(c['grew']+.2,swish(1.2,120,500),.35)
add(c['rest']+.05,snap(),.3)
# run
run_(c['now'],c['sqz'])
for t in np.arange(c['sqz'],c['valve'],.31):add(t,nz(.12,150,600,18),.10)
add(c['walls'],swish(1.0,120,460),.42);add(c['lessb'],whoosh(.5,200,1500,0),.16)
# valve
v0=c['valve'];add(v0,lub(),.7);add(v0+.1,swish(c['suck']-v0,300,1800),.16);d=c['shut']-c['suck'];t_=T(d);add(c['suck']-.05,(bp(rng.standard_normal(len(t_)),500,4200)*(t_/d)**1.4),.36,.2)
s=c['shut'];add(s,rev(thud(),1.0,.8),1.15);add(s,snap(),1.0);add(s+.02,nz(.2,300,1500,20),.45)
# harder, smaller
add(c['hard'],crowd(c['scar']-c['hard'],.1,.1),.08);steps(c['hard']+.05,c['scar']-.05,.40);pant(c['hard']+.1,c['scar']-.3)
for i in range(5):add(c['small']+.05+i*.2,key(),.5,-.4);add(c['small']+.05+i*.2,nz(.06,300,1100,60),.2,-.4)
# muscle, bad beat, storm
for t in np.arange(c['scar']-.1,c['beat'],.85):
    for j in range(14):add(t+j*.045+U(0,.02),nz(.03,1500,7000,150),.16*U(.4,1),-.7+.1*j)
for t in np.arange(c['badly'],c['one'],.16):add(t+U(0,.05),zap()[:int(.07*sr)],.10,U(-.7,.7))
b=c['beat'];add(b,rev(thud(),.7,.6),.95);add(b,zap(),.32)
k=b+.42;add(k,flutter(c['faint']-k),1.0);add(k,zap(),.55)
for t in np.arange(k,c['faint'],.07):add(t,nz(.03,1200,7000,140),.22,U(-.7,.7))
# old film
def proj(a,b):
    for t in np.arange(a,b,1/16):add(t,key(),.13,.3);add(t+.02,nz(.02,300,1200,140),.07,.3)
proj(c['faint'],c['hrt']);steps(c['faint']+.02,c['faint']+.22,.4);add(c['faint']+.62,thud(),.6);add(c['faint']+.95,rev(thud(),.4,.4),.7);add(c['faint']+.95,nz(.3,250,1300,14),.35)
add(c['said'],snap(),.6);add(c['said']+.33,drop(330),.35,.4);add(c['said']+.33,swish(.35,250,1200),.25,.4)
x=c['but']-.02
for d in(0,.16):add(x+d,whoosh(.16,900,6000),.42);add(x+d+.06,snap(),.75)
add(c['but'],shimmer(.30),.10);steps(c['but']+.32,c['wrun']-.1,.45)
w=c['wrun'];add(w,snap(),.9);add(w+.15,thud(),.6);add(w+.55,thud(),.7);add(w+.55,nz(.3,250,1300,14),.3);add(c['nota']+.14,whoosh(.16,900,5000),.3);add(c['nota']+.24,snap(),.6)
add(c['heat'],hiss(.5),.08,-.4)
for d in(0,.16):add(c['heat']+.38+d,whoosh(.16,900,6000),.42);add(c['heat']+.44+d,snap(),.75)
add(c['hrt'],whoosh(.4,200,2400),.3)
# photos: a lamp buzzes and dies
for i in range(9):add(c['uncle']+.50+i*.033,zap()[:int(.03*sr)],.14,-.4)
add(c['uncle']+.84,snap(),.8,-.4);add(c['uncle']+.85,rev(thud(),.8,.6),.45,-.3)
add(c['ask'],snap(),.6,-.3)
for i in range(3):add(c['ask']+.06*i+.05,nz(.05,700,2600,80),.45,-.3+.3*i)
# listen: first sound, rough whoosh, second sound
a=c['listen'];add(a,whoosh(.22,500,3000),.16);add(a+.2,nz(.06,200,900,50),.5)
for q in(a-.0,):
    for j in range(2):
        t0=math.ceil(a*1.25+j)/1.25 if False else a+.10+j*.8
        if t0<c['scan']:add(t0,lub(),.8);add(t0+.09,swish(.24,180,700),.55);add(t0+.33,dub(),.7)
# scan
a=c['scan'];add(a,whoosh(.2,500,3000),.16);add(a+.18,swish(.25,500,2600),.22);b=a+.52;add(b,servo(.12),.10);add(b,hiss(c['fam']-b),.03)
for t in np.arange(b+.05,c['fam'],.8):add(t,swish(.22,200,900),.34);add(t+.32,swish(.16,300,1200),.24)
for i in range(6):add(b+.35+i*.045,key(),.4)
add(b+.60,snap(),.7)
for i in range(4):add(c['fam']+.05+.08*i,whoosh(.32,1000,7000),.13,-.4+.25*i);add(c['fam']+.37+.08*i,snap(),.35,-.4+.25*i)
# back to the pitch
run_(c['end'],D-.02,.22);add(c['last']-.05,whoosh(.45,900,6000),.22);add(c['last'],servo(.35),.05)
done('/home/claude/px/vid/hcm/mix.wav',((c['wall'],c['born']),(c['grew'],c['now']),(c['sqz'],c['hard'])))
