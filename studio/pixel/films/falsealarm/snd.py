import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('falsealarm','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as Fm
c=C;lp=lambda a,b,k:a+(b-a)*k
_wh=whoosh
def whoosh(d=.4,l=300,h=3500,up=1):
    if h>1300:return _wh(d,l,h,up)
    t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def slam(g=1.):t=T(.45);n=rng.standard_normal(len(t));return g*(np.sin(2*np.pi*(120*t-90*t*t))*np.exp(-t*15)+bp(n,150,1500)*np.exp(-t*24)*.9+bp(n,2500,9000)*np.exp(-t*70)*.6)
def paper(d=.25):t=T(d);n=rng.standard_normal(len(t));return bp(n,1800,8500)*np.exp(-t*13)*(1+.7*np.sign(np.sin(2*np.pi*43*t)))*.5
def tick():t=T(.03);return bp(rng.standard_normal(len(t)),2200,5200)*np.exp(-t*170)
def buzz(d=.22):t=T(d);return bp(np.sign(np.sin(2*np.pi*118*t)),150,1600)*np.minimum(1,np.minimum(t,d-t)*60)
def step():t=T(.06);return bp(rng.standard_normal(len(t)),140,900)*np.exp(-t*70)
def pop(f=700):t=T(.09);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*40)*np.minimum(1,t*500)
def crowd(a,b,g=.05):          # shuffling feet and murmur without words
    d=b-a
    if d<.1:return
    n=int(d*sr);x=rng.standard_normal(n);e=np.minimum(1,np.minimum(np.arange(n),n-np.arange(n))/sr*8);w=bp(x,240,900)*(1+.6*np.sin(2*np.pi*3.1*np.arange(n)/sr+1)*np.sin(2*np.pi*1.3*np.arange(n)/sr));add(a,w*e,g)
    for i in range(int(d*16)):add(a+i/16+rng.uniform(0,.05),step(),g*2.6*rng.uniform(.4,1),rng.uniform(-.8,.8))
def scan(a,b,g=.09):
    n=int((b-a)*sr);q=np.arange(n)/sr;e=np.minimum(1,np.minimum(q,(b-a)-q)*8);h=bp(rng.standard_normal(n),900,3800)*(.55+.45*np.sign(np.sin(2*np.pi*27*q)))+.5*bp(np.sign(np.sin(2*np.pi*72*q)),60,420);add(a,h*e,g)
for k in('take','now','look','hlt','one','n99','room','sure','worse','just','rarer','so2','next','never','she','p108','breathe'):cut(c[k])
# hook: sheet, stamp
add(0,whoosh(.16,500,4500),.12);add(.13,slam(.8),.32);add(.15,paper(),.25);add(.17,whoosh(.2,200,2600),.4);add(.355,rev(slam(1.2),.6,.3),1.);add(.36,thud(),.7);add(.47,paper(.12),.35);add(.48,whoosh(.28,400,3000),.25);add(.62,breath(.45),.22);add(c['good']+.1,breath(.7),.06);add(c['why']+.1,thud(),.35);add(c['take']-.4,whoosh(.55,250,3500),.35)
# the crowd
crowd(c['take'],c['ten'],.075);add(c['take']+.2,whoosh(.95,200,2600),.4)
for i in range(26):add(c['take']+.15+.95*(i/26)**.6,tick(),.30,rng.uniform(-.3,.3))
for i in range(10):add(c['ten']+i*.085,pop(520+30*(i%4)),.42,rng.uniform(-.6,.6));add(c['ten']+i*.085,snap(),.25)
crowd(c['ten'],c['now'],.045);add(c['rare']+.05,whoosh(.7,250,2200),.35);add(c['rare']+.72,rev(thud(),.6,.4),.4)
# first scan
y=np.linspace(c['now']+.3,c['miss'],400);ys=np.array([Fm.scan1(t) for t in y])
scan(c['now']+.3,c['miss']-.15,.10);crowd(c['now'],c['miss'],.03);add(c['now']+.3,servo(.3),.10)
for i in np.nonzero(Fm.FOUND)[0]:t=y[min(399,np.searchsorted(ys,Fm.PY[i]+2))];add(t,snap(),.8,(Fm.PX[i]-135)/200);add(t,pop(430),.40,(Fm.PX[i]-135)/200)
add(c['miss']-.05,whoosh(.45,200,2600),.4);add(c['miss']+.35,rev(slam(.6),.7,.4),.55)
# healthy
add(c['look']+.1,rev(whoosh(.8,300,2800),.5,.3),.4);n=c['n990']+.35-c['look']
for i in range(20):add(c['look']+.15+n*i/20,tick(),.26,rng.uniform(-.3,.3))
crowd(c['look']+.2,c['one'],.055);add(c['hlt']+.05,breath(.6),.10)
# one in ten
scan(c['one']+.15,c['mist']+.1,.11);d=c['mist']-c['one']-.05
for row in(218,334):
    t=c['one']+.2+d*((row-120)/252)*.80
    for j in range(5):
        if row==334 and j==2:continue
        add(t+j*.02,tick(),.35,-.5+.25*j)
add(c['mist']-.22,buzz(),.32);add(c['mist']-.2,snap(),.9);add(c['mist']-.2,thud(),.6);add(c['mist']+.1,breath(.5),.09)
# ninety nine
y=np.linspace(c['n99'],c['noth'],400);ys=np.array([Fm.scan2(t) for t in y]);scan(c['n99']+.05,c['noth']-.05,.10)
for i in np.nonzero(Fm.FALSE)[0]:t=y[min(399,np.searchsorted(ys,Fm.PY[i]+2))];add(t,snap(),.24,(Fm.PX[i]-135)/200);add(t,pop(rng.uniform(560,900)),.09,(Fm.PX[i]-135)/200)
add(c['noth']-.05,whoosh(.5,250,2600),.38);add(c['noth']+.4,breath(.55),.13);add(c['pos'],whoosh(.4,250,2200),.3);add(c['pos']+.35,snap(),.6);add(c['pos']+.35,thud(),.35);crowd(c['noth'],c['room'],.045)
# one room
for k in range(108):t=c['room']+.06+Fm.ORD[k]*.0178;add(t+.12,tick(),.17,rng.uniform(-.2,.2));add(t+.42,step(),.30,(Fm.RX[k]-135)/180)
crowd(c['room'],c['n108'],.11);add(c['n108'],rev(slam(.8),.6,.35),.6);crowd(c['n108'],c['sure'],.05)
for i,k in enumerate(np.nonzero(Fm.RILL)[0]):t=c['only']+.12+(k%12)*.018+(k//12)*.03;add(t,pop(480),.45,(Fm.RX[k]-135)/180);add(t,snap(),.4)
add(c['only'],whoosh(.5,300,2800),.3)
# her chance
add(c['sure']+.1,paper(.15),.4);add(c['sure']+.1,thud(),.4)
for d in(0,.16):add(c['isnt']+d-.04,whoosh(.16,900,6000),.45);add(c['isnt']+.05+d,snap(),.9);add(c['isnt']+.05+d,thud(),.35)
a,b=c['isnt']+.35,c['eight']+.15
for i in range(22):add(a+(b-a)*i/22,tick(),.42,.4-.8*i/22)
add(a,whoosh(b-a,300,2600,0),.35);add(b,rev(slam(.8),.6,.4),.7)
for i in range(int((c['worse']-c['sure'])*7)):add(c['sure']+i/7,tick(),.16)
# same test, rare, rarer
scan(c['worse'],c['just']-.05,.13);crowd(c['worse'],c['just'],.05);add(c['worse']+.05,servo(.4),.10)
add(c['just']+.35,whoosh(.8,200,2400),.42);add(c['just']+.02,pop(480),.35);add(c['just']+1.15,rev(thud(),.7,.5),.35)
a,b=c['rarer']+.25,c['so2']-.45;ks=np.linspace(a,b,200);th=np.array([lp(.56,.035,Fm.ss(t,a,b)) for t in ks])
for j in range(108):
    if .035<Fm.SLO[j]<.56:t=ks[min(199,int((th>Fm.SLO[j]).sum()))];add(t,snap(),.26,(Fm.RX[j]-135)/180)
n=int((b-a)*sr);add(a,bp(rng.standard_normal(n),500,2400)*np.sin(np.pi*np.arange(n)/n),.10);add(b,thud(),.55);add(b,snap(),.5);crowd(c['rarer'],c['so2'],.04)
# the question mark
add(c['so2']+.02,paper(.2),.5);a=c['ans']-.45;add(a-.12,tick(),.5)
for x,d in((0,.32),(.33,.22)):n=int(d*sr);q=np.arange(n)/n;add(a+x,bp(rng.standard_normal(n),1600,6500)*np.sin(np.pi*q)**.6*(1+.5*np.sin(2*np.pi*46*q*d)),.20,.1)
add(a+.68,snap(),.7);add(a+.68,thud(),.3)
# second door
scan(c['next'],c['never']-.05,.07);crowd(c['next'],c['never'],.12);add(c['next']+.05,servo(.35),.10)
for n in range(16,45):
    t=c['next']+(n-16)/17
    if t<c['never']-.05:(add(t,snap(),.8),add(t,pop(430),.45)) if n in Fm.GRED|Fm.GAMB else add(t,tick(),.32,rng.uniform(-.5,.5))
# pills, crossed out
a=c['never']+.05
for i in range(3):add(a+i*.09+.14,snap(),.65,-.3+.3*i);add(a+i*.09+.15,thud(),.4,-.3+.3*i);add(a+i*.09+.26,tick(),.4)
for d in(0,.16):add(a+.44+d,whoosh(.16,900,6000),.5);add(a+.56+d,snap(),1.);add(a+.56+d,slam(.6),.6)
# in the room again
crowd(c['she'],c['breathe'],.075);add(c['she']+.2,breath(.8),.13);add(c['p108']+.05,whoosh(.8,200,2400),.4)
for i,k in enumerate(np.nonzero(Fm.RILL)[0]):t=c['ill9']+(k%12)*.018+(k//12)*.02;add(t,pop(480),.42,(Fm.RX[k]-135)/180);add(t,snap(),.35)
# breathe
b=c['breathe'];add(b+.0,breath(.45),.35);add(b+.42,rev(breath(.85),.5,.3),.45);e=Fm.LOOP;add(e-.32,paper(.28),.5);add(e-.32,whoosh(.32,400,3500),.35);add(e-.06,whoosh(.15,500,4500),.3)
done('/home/claude/px/vid/falsealarm/mix.wav',())
# true-peak safety: the AAC encode overshot to +2 dBFS without it
subprocess.run(['ffmpeg','-v','error','-y','-i','/home/claude/px/vid/falsealarm/mix.wav','-af','aresample=192000,alimiter=limit=0.70:attack=2:release=60:level=false,aresample=48000','-ar','48000','/tmp/fa_m2.wav'],check=True);import shutil;shutil.move('/tmp/fa_m2.wav','/home/claude/px/vid/falsealarm/mix.wav')
