import sndlib as L;L.load('quietman','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
for k in('one','sil','who','thigh','shout','need','hurt','grey','call','deep','soft','drown','clear','neck','exc','aw','br','rest','gm'):cut(c[k])
def noise_(d,l,h):t=T(d);return bp(rng.standard_normal(len(t)),l,h)
def rustle(t,g=.2,d=.4,p=0.):q=T(d);add(t,bp(rng.standard_normal(len(q)),900,5200)*np.sin(np.pi*q/d)*(.5+.5*np.abs(np.sin(2*np.pi*9*q))),g,p)
def step(t,g=.16,p=0.):q=T(.09);add(t,bp(rng.standard_normal(len(q)),160,900)*np.exp(-q*55),g,p);add(t+.03,bp(rng.standard_normal(len(q)),1500,5000)*np.exp(-q*70),g*.25,p)
def click(t,g=.6,p=0.):add(t,snap(),g,p);add(t+.01,thud(),g*.7,p);add(t+.012,rev(key(),.3,.4),g*.4,p)
def bang(t,g=1.):add(t,rev(noise_(.25,90,1400)*np.exp(-T(.25)*18),.7,.5),g);add(t,thud(),g);add(t+.01,snap(),g*.8);add(t+.03,rev(noise_(.2,1800,5200)*np.exp(-T(.2)*30),.5,.4),g*.35)
def gl(t,g=.06,p=0.,f=None):f=f or 150+190*rng.random();q=T(.10);add(t,np.sin(2*np.pi*(f*q+1500*q*q))*np.exp(-q*30)*np.minimum(1,q*300),g,p);add(t,noise_(.05,300,1300)*np.exp(-T(.05)*70),g*.5,p)
def gurgle(a,b,g=.07,p=.3,r=13):
    t=a
    while t<b:
        k=.35+.65*max(0,np.sin(2*np.pi*(t-a)*.85));gl(t,g*k,p+.15*rng.standard_normal());t+=(.6+.8*rng.random())/r
def yell(t,d,g=.2,p=-.35,f0=235):
    """rough open-mouthed shout: a noisy voice, no note held"""
    q=T(d);n=len(q);w=np.cumsum(rng.standard_normal(n))/sr**.5;w-=np.linspace(w[0],w[-1],n);f=f0*(1+.32*np.sin(np.pi*np.minimum(1,q/d))**1.0-.18*(q/d)**2)*(1+.03*np.sin(2*np.pi*31*q)+.06*w);ph=np.cumsum(f)/sr;s=2*(ph%1)-1;s=s*(.75+.25*np.sign(np.sin(2*np.pi*ph*.5)))+.55*rng.standard_normal(n)
    y=1.0*bp(s,620,1050)+.7*bp(s,1100,1600)+.35*bp(s,2300,3400);y=np.tanh(y*2.2)*np.minimum(1,np.minimum(q*22,(d-q)*9));add(t,rev(y,.5,.35),g,p)
# hook: wheels, doors, crash, the shout against the bubbles
add(0,noise_(.5,120,900)*np.linspace(1,.4,int(.5*sr)),.35);bang(.02,.7);bang(.40,1.);add(.05,whoosh(.45,250,3600),.45)
for i in range(7):add(.05+i*.06,key(),.4,rng.uniform(-.5,.5))
yell(.10,.85,.30);yell(1.05,.62,.26,-.35,250)
yell(c['one']+.02,.90,.34,0,255);add(c['one'],thud(),.5)
add(c['sil'],whoosh(.5,150,1500,0),.2);gurgle(c['sil']+.1,c['who']-.05,.16,.0,7)
yell(c['who']+.05,.8,.20);gurgle(c['who'],c['every'],.05)
for i in range(18):step(c['every']+.02+i*.085,.26-.004*i,.6-.07*i)
yell(c['every']+.35,.7,.13);rustle(c['every']+.6,.2,.6,-.2)
add(c['thigh'],whoosh(.4,300,2800),.25);add(c['thigh']+.1,rev(thud(),.5,.5),.5)
yell(c['shout'],.75,.20,0,250);yell(c['shout']+.85,.6,.17,0,235)
add(c['think'],whoosh(1.15,300,4200),.35);add(c['need']-.35,whoosh(.4,300,4200),.45)
add(c['need']+.05,breath(1.1),.30);add(c['ain'],breath(.55),.5);add(c['aout'],noise_(.65,250,1500)*np.sin(np.pi*T(.65)/.65)**1.4,.42);add(c['past'],breath(.95),.32)
yell(c['hurt']+.05,.55,.10);click(c['hurt']+.14,.4)
for d in(0,.16):add(c['brea']-.38+d,whoosh(.16,900,6000),.5);add(c['brea']-.33+d,snap(),.9)
add(c['go'],whoosh(.5,250,3000),.5);gurgle(c['go']+.3,c['drown'],.055,.2,9)
add(c['call'],rev(noise_(.22,500,1800)*np.hanning(int(.22*sr)),.6,.6),.35);add(c['call']+.27,rev(noise_(.28,500,1500)*np.hanning(int(.28*sr)),.7,.7),.25);add(c['noth'],whoosh(.8,120,1500,0),.18)
add(c['deep'],whoosh(.7,150,1800),.25);add(c['mus'],noise_(.5,120,500)*np.hanning(int(.5*sr)),.35)
q=T(1.0);add(c['tong']+.3,bp(rng.standard_normal(len(q)),150,900)*np.sin(np.pi*q)**1.5*(.6+.4*np.sin(2*np.pi*11*q)),.35);add(c['back']+.3,thud(),.6)
for i in range(10):gl(c['pool']+.05+i*.10,.10,0)
gurgle(c['bub'],c['soft']-.05,.17,0,16);add(c['gurg'],thud(),.4)
yell(c['soft']+.05,.65,.09,-.6);yell(c['soft']+.8,.55,.07,-.6)
add(c['drown']-.1,noise_(1.3,150,1100)*np.sin(np.pi*T(1.3)/1.3)**1.2,.42)
t=c['drown']+.5
while t<c['clear']:gl(t,.13,rng.uniform(-.3,.3),200+200*rng.random());t+=.07+.05*rng.random()
# suction, blade, tube, cuff
d=c['tube']+.05-c['clear'];q=T(d);add(c['clear'],hiss(d)*.7+bp(rng.standard_normal(len(q)),300,1600)*(.5+.5*np.sign(np.sin(2*np.pi*23*q+3*np.sin(9*q))))*np.minimum(1,np.minimum(q,d-q)*20),.30)
click(c['tube']+.1,.45);add(c['tube']+.25,noise_(.85,700,3600)*np.sin(np.pi*T(.85)/.85)**1.2,.20);click(c['into']+.42,.6);add(c['into']+.5,hiss(.22),.25)
def vent(t,g=.3):add(t,breath(.7),g);add(t+.72,noise_(.6,250,1300)*np.sin(np.pi*T(.6)/.6)**1.3,g*.8)
vent(c['into']+.7);rustle(c['neck']+.05,.25,.35);click(c['neck']+.25,.35);vent(c['neck']+.6,.25)
# the exception
add(c['exc'],rev(thud(),.7,.7),.7);d=c['press']-c['pour']+.1;q=T(d);add(c['pour'],bp(rng.standard_normal(len(q)),250,1500)*(.55+.45*np.sin(2*np.pi*2.1*q)**2)*np.minimum(1,np.minimum(q*5,(d-q)*8)),.30)
for i in range(16):gl(c['pour']+.1+i*.12,.08,rng.uniform(-.3,.3))
bang(c['press']+.08,.55);rustle(c['press']+.1,.35,.4)
for k in('press','aw','br','rest'):click(c[k]+.06,.5)
for i in(1,2):click(c['rest']+.06+.14*i,.4)
vent(c['aw'],.28);vent(c['br'],.34);rustle(c['rest'],.15,.4)
yell(c['scream'],.75,.24,-.2,245);yell(c['scream']+.95,.6,.16,-.2,235)
gurgle(c['gm'],c['nott']+.05,.10,0,8);add(c['nott']+.12,drop(260),.5);add(c['nott']+.13,snap(),.35);add(c['nott']+.2,whoosh(.7,100,1500,0),.12)
bang(D-.24,.45);add(D-.3,whoosh(.3,250,3200),.35)
done('/home/claude/px/vid/quietman/mix.wav',((c['need'],c['hurt']),(c['deep'],c['soft']),(c['drown'],c['neck']),(c['aw'],c['rest'])))
