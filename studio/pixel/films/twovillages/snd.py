import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('twovillages','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as Fm
c=C;lp=lambda a,b,k:a+(b-a)*k;_wh=whoosh
def whoosh(d=.4,l=300,h=3500,up=1):
    if h>1300:return _wh(d,l,h,up)
    t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def slam(g=1.):t=T(.45);n=rng.standard_normal(len(t));return g*(np.sin(2*np.pi*(120*t-90*t*t))*np.exp(-t*15)+bp(n,150,1500)*np.exp(-t*24)*.9+bp(n,2500,9000)*np.exp(-t*70)*.6)
def paper(d=.25):t=T(d);n=rng.standard_normal(len(t));return bp(n,1800,8500)*np.exp(-t*13)*(1+.7*np.sign(np.sin(2*np.pi*43*t)))*.5
def tick():t=T(.03);return bp(rng.standard_normal(len(t)),2200,5200)*np.exp(-t*170)
def buzz(d=.2):t=T(d);return bp(np.sign(np.sin(2*np.pi*118*t)),150,1600)*np.minimum(1,np.minimum(t,d-t)*60)
def step():t=T(.06);return bp(rng.standard_normal(len(t)),140,900)*np.exp(-t*70)
def flick():t=T(.07);return bp(rng.standard_normal(len(t)),1500,7000)*np.exp(-t*60)
def crowd(a,b,g=.05):
    d=b-a
    if d<.1:return
    n=int(d*sr);x=rng.standard_normal(n);e=np.minimum(1,np.minimum(np.arange(n),n-np.arange(n))/sr*8);q=np.arange(n)/sr;add(a,bp(x,240,900)*(1+.6*np.sin(2*np.pi*3.1*q+1)*np.sin(2*np.pi*1.3*q))*e,g)
    for i in range(int(d*14)):add(a+i/14+rng.uniform(0,.05),step(),g*2.6*rng.uniform(.4,1),rng.uniform(-.8,.8))
def wind(a,b,g=.05):n=int((b-a)*sr);q=np.arange(n)/sr;e=np.minimum(1,np.minimum(q,(b-a)-q)*5);add(a,bp(rng.standard_normal(n),300,1100)*(.7+.3*np.sin(2*np.pi*.7*q))*e,g)
def scan(a,b,g=.10,f=27):
    n=int((b-a)*sr);q=np.arange(n)/sr;e=np.minimum(1,np.minimum(q,(b-a)-q)*8);add(a,(bp(rng.standard_normal(n),900,3800)*(.55+.45*np.sign(np.sin(2*np.pi*f*q)))+.5*bp(np.sign(np.sin(2*np.pi*72*q)),60,420))*e,g)
pan=lambda x:(x-150)/220
for k in Fm.CUTS:cut(c[k])
# two sheets slam
add(0,whoosh(.18,500,4500),.14)
for t,p in((Fm.F0,-.45),(Fm.F1,.45)):add(t-.01,rev(slam(1.1),.5,.3),.75,p);add(t+.01,paper(),.35,p)
add(.45,breath(.35),.18)
add(c['vil'],whoosh(.6,250,3200),.42);wind(c['vil'],c['both'],.10);add(c['one']+.03,thud(),.35)
for j,p in((0,-.45),(1,.45)):t=c['both']+.05+.1*j;add(t,paper(.18),.45,p);add(t+.28,thud(),.45,p)
add(c['both']+.5,breath(.6),.10);add(c['why']+.05,thud(),.35);add(c['why']+.3,whoosh(.5,200,1200),.25);add(c['why']+1.1,breath(.8),.10)
# ten and ten
a,b=c['test']+.45,c['flag1'];scan(a,b,.11);scan(b,c['v1']-.1,.11);add(a,servo(.3),.08)
for r,y in enumerate((142,202)):
    for i in range(5):
        if r*5+i!=Fm.MIS1:t=a+1.45*(y+3-70)/144;add(t+i*.012,flick(),.5,-.5+.25*i);add(t+i*.012,snap(),.4,-.5+.25*i)
t=b+.02+1.35*(287-214)/148;add(t,buzz(),.30,0);add(t,flick(),.7);add(t,snap(),.8);t=b+.02+1.35*(205+87-214)/148
# villages: people, colours, scan
def pops(t0,PO):
    for i in range(100):add(t0+PO[i]*.0085+.1,step(),.30,pan(Fm.GX[i]))
def tints(t0,IL,d):
    for i in np.nonzero(IL)[0]:add(t0+.05+(Fm.GX[i]+Fm.GY[i]*.4)/460*d,tick(),.32,pan(Fm.GX[i]))
def raised(yf,a,b,POS):
    q=np.linspace(a,b,600);Y=np.array([yf(t) for t in q])
    for i in np.nonzero(POS)[0]:
        t=q[min(599,int(np.searchsorted(Y,Fm.GY[i]+3)))];add(t,flick(),.42,pan(Fm.GX[i]));add(t,snap(),.22,pan(Fm.GX[i]))
wind(c['v1'],c['half'],.05);add(c['v1']+.05,whoosh(.8,200,2400),.35);pops(c['v1']+.12,Fm.PO);tints(c['half'],Fm.ILA,.55);add(c['half']+.3,thud(),.5);crowd(c['v1']+.3,c['so50'],.05)
s0,s1=c['c45']+.02,c['c45']+.97;scan(s0,s1,.12);add(s0,servo(.3),.09);raised(lambda t:lp(140,428,min(1,max(0,(t-s0)/.95))),s0,s1,Fm.POA);add(c['n45']+.3,rev(thud(),.5,.4),.4)
for j in range(5):add(c['w5']+.05+j*.12,buzz(.09),.24,pan(Fm.GX[np.nonzero(Fm.FPA)[0][j]]));add(c['w5']+.05+j*.12,snap(),.5)
crowd(c['so50'],c['so50']+.75,.17);crowd(c['so50']+.7,c['v2'],.05);add(c['so50']+.72,rev(slam(.7),.5,.3),.5)
for i in range(45):add(c['r45']+.05+.57*(i/45)**.9,tick(),.26,-.5+i/50)
add(c['r45']+.62,rev(slam(.7),.6,.4),.5);add(c['bel']+.05,rev(slam(1.),.5,.3),.65)
add(c['v2']+.05,whoosh(.8,200,2400),.35);pops(c['v2']+.12,Fm.PO);wind(c['v2'],c['but'],.05);crowd(c['v2']+.3,c['p11'],.045);add(c['but']+.1,whoosh(.5,250,2200),.25);add(c['only'],whoosh(.45,250,2600),.38);add(c['only']+.42,rev(thud(),.6,.4),.6)
yh=float(Fm.GY[Fm.HERB]);F=lambda t:lp(140,yh+9,Fm.ss(t,c['say']+.05,c['her']+.05)) if t<c['then'] else lp(yh+9,428,min(1,max(0,(t-c['then'])/(c['and10']-c['then']-.05))))
scan(c['say']+.03,c['then']-.02,.10);scan(c['then'],c['and10']-.03,.12);add(c['then'],whoosh(.5,250,2600),.3);raised(F,c['say'],c['and10'],Fm.POB);t=c['her']-.05;add(t,rev(flick(),.4,.4),.7);add(t,thud(),.45)
for j,i in enumerate(Fm._c):add(c['and10']+.05+j*.07,buzz(.06),.20,pan(Fm.GX[i]));add(c['and10']+.05+j*.07,snap(),.45,pan(Fm.GX[i]))
crowd(c['p11'],c['p11']+.75,.16);add(c['p11']+.72,rev(slam(.7),.5,.3),.5);add(c['one1'],whoosh(.3,900,150+3000,0),.3);add(c['one1']+.12,rev(slam(.8),.8,.5),.6);add(c['one1']+.4,breath(.5),.10)
# the truck
a,b=c['worse'],c['just'];n=int((b-a)*sr);q=np.arange(n)/sr;e=np.minimum(1,np.minimum(q,(b-a)-q)*8);add(a,(bp(rng.standard_normal(n),70,420)*(1+.7*np.sign(np.sin(2*np.pi*23*q)))*1.2+.35*bp(rng.standard_normal(n),900,3000)*(1+.5*np.sin(2*np.pi*9*q)))*e,.22);scan(a,b,.05)
for t in(.3,.72,1.1):add(a+t,thud(),.22);add(a+t+.02,snap(),.25)
# fifty against ninety nine
a=c['just']
for S,I,P_ in((0,Fm.CA,Fm.FPA),(1,Fm.CB,Fm.FPB)):
    cl_=10 if S==0 else 20
    for n_,i in enumerate(I):
        r_,q_=n_//cl_,n_%cl_;x=-.6+1.2*q_/20;add(a+.12+(q_/20)*.62+.02*r_,step(),.24,x)
        if P_[i]:t=c['more']+.06+(q_/20)*.7+.02*r_;add(t,flick(),.5,x);add(t,buzz(.05),.18,x)
crowd(a,c['good'],.05)
# card, crossed
add(c['good']+.05,paper(.16),.45);add(c['good']+.05,thud(),.4)
for d in(0,.16):add(c['isnt']+d-.04,whoosh(.16,900,6000),.5);add(c['isnt']+.05+d,snap(),1.);add(c['isnt']+.05+d,slam(.6),.5)
add(c['trust']+.02,whoosh(.2,500,4500),.2);add(c['trust']+.2,rev(slam(.9),.5,.3),.6);add(c['trust']+.22,paper(),.35);add(c['trust']+.6,breath(.7),.12)
add(c['how'],whoosh(.8,200,2400),.38);crowd(c['how'],c['rare'],.06);add(c['how']+.1,thud(),.3);add(c['like'],rev(whoosh(.8,300,2800),.5,.3),.4)
for i in range(11):add(c['rare']+.12+i*.035,flick(),.45,-.5+.1*i)
crowd(c['rare'],c['end'],.04);scan(c['conf']+.05,c['end']-.05,.12,41);add(c['conf']+.05,servo(.35),.10);add(c['conf']+.05,thud(),.35)
for k,g in((c['paper'],.5),(c['word'],.7)):
    for j,p in((0,-.45),(1,.45)):add(k+.02+.06*j,paper(.16),.4,p);add(k+.30+.06*j,slam(.6),g,p)
add(c['end']+.1,breath(.6),.10);add(c['ask']+.02,whoosh(.4,250,2600),.35);wind(c['ask'],Fm.LOOP,.06)
for t in(c['live']-.05,c['live']+.03):add(t+.12,thud(),.45);add(t+.12,snap(),.5)
e=Fm.LOOP;add(e-.34,paper(.3),.5);add(e-.32,whoosh(.36,400,3500),.4)
M='/home/claude/px/vid/twovillages/';done(M+'mix.wav',())
subprocess.run(['ffmpeg','-v','error','-y','-i',M+'mix.wav','-af','aresample=192000,alimiter=limit=0.72:attack=2:release=60:level=false,aresample=48000','-ar','48000',M+'m2.wav'],check=True);import os;os.replace(M+'m2.wav',M+'mix.wav')
