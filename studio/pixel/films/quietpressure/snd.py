import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('quietpressure','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F,math
c=C;U=rng.uniform
for k in('sleeps','plays','so','every','skin','thick','now','kid','filt','eye','stiff','heart','brain','ves','none','one','some','unless','check','urine','blood','hrt','eyes','treat','still','end'):cut(c[k])
cut(c['into']+.06)
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def lub(g=1.):t=T(.15);return (np.sin(2*np.pi*(78*t-90*t*t))*np.exp(-t*24)+.18*bp(rng.standard_normal(len(t)),90,420)*np.exp(-t*30))*np.minimum(1,t*180)*g
def dub(g=1.):t=T(.11);return (np.sin(2*np.pi*(104*t-130*t*t))*np.exp(-t*34)+.16*bp(rng.standard_normal(len(t)),120,600)*np.exp(-t*40))*np.minimum(1,t*180)*g
def step():t=T(.10);return .8*np.sin(2*np.pi*(120*t-300*t*t))*np.exp(-t*42)+.5*bp(rng.standard_normal(len(t)),500,2600)*np.exp(-t*60)
def crack(d=.3,n=14):
    a=np.zeros(int(d*sr))
    for i in range(n):j=int(U(0,.8)*d*sr);b=nz(.03,1500,8000,170)*U(.4,1);a[j:j+len(b)]+=b[:len(a)-j]
    return a
def creak(d,f):t=T(d);n=rng.standard_normal(len(t));g=(np.sin(2*np.pi*(26+18*t/d)*t)>.80)*1.;return bp(g*n,f,f*4)*np.sin(np.pi*t/d)
def park(a,b,g=.10):d=b-a;t=T(d);n=rng.standard_normal(len(t));add(a,(bp(n,240,900)*(.7+.3*np.sin(2*np.pi*.8*t))+.35*bp(np.roll(n,777),1800,5200))*np.minimum(1,np.minimum(t*8,(d-t)*8)),g)
def kick_(g=1.):a=np.pad(thud(),(0,2400));a[:int(.08*sr)]+=.8*nz(.08,400,2400,55)[:int(.08*sr)];return a*g
# hook
park(0,c['sleeps'],.10);add(0,whoosh(.32,400,3600),.30);add(F.HT_,rev(kick_(),.6,.4),1.15);add(F.HT_+.05,crack(.34,18),.75);add(F.HT_+.06,rev(snap(),.5,.5),.7);add(.36,zap()[:int(.28*sr)],.10);add(.80,swish(.2,600,3000),.16)
# sleep: slow breathing, cloth
add(c['sleeps']+.05,breath(.85),.34);add(c['sleeps']+.1,swish(.6,200,900),.12)
# football
a=c['plays'];park(a,c['so'],.13)
for i,t in enumerate(np.arange(a+.04,c['so']-.05,.316)):add(t,step(),.6,-.15 if i%2 else .15)
for i in range(4):
    t=a+i*math.pi/7.2
    if t<c['so']-.1:add(t+.02,kick_(.5),.6,.3)
add(c['fri']+.12,snap(),.7,.4);add(c['fri'],swish(.16,900,4000),.2,.4)
# look inside
a=c['so'];add(a+.08,whoosh(.5,900,6000),.26);add(a+.1,servo(.45),.05);b=c['brk']
for i in range(3):add(b+i*.42,crack(.34,16),.62,U(-.4,.4))
add(b,rev(thud(),.8,.6),.8)
add(c['follow'],whoosh(.75,200,3200),.42)
i_=c['into']+.06;tt=T(c['every']-i_);add(i_,bp(rng.standard_normal(len(tt)),120,900)*(.55+.45*np.sin(2*np.pi*1.3*tt)**2)*np.minimum(1,np.minimum(tt*6,(tt[-1]-tt)*6)),.55)
# the beat we see on the wall
q=np.arange(0,D,.002);ph=np.array([F.PHB(x) for x in q])%1
X_=q[1:][(ph[:-1]>.7)&(ph[1:]<.3)]
def beats(a,b,g,sw=.12):
    for t in X_:
        if a<=t<b:add(t,lub(),g);add(t+.02,thud(),g*.45);add(t+.05,swish(.22,260,1300),sw);add(t+.27,dub(),g*.45) if F.hz(t)<1.6 else None
beats(c['every'],c['skin'],.85);beats(c['thick'],c['now'],.95,.20);beats(c['now'],c['none'],.45,.08);beats(c['none'],c['one'],.40,.04)
for t in np.arange(c['about']+.1,c['sow']-.12,.045):add(t,key(),.30,.2)
add(c['sow']-.1,snap(),.6)
# shoe
a=c['skin']
for t in np.arange(a+.05,c['thick']-.05,.24):add(t,creak(.2,340),.55,.2);add(t+.1,swish(.12,500,2200),.12)
add(c['tight']-.22,whoosh(.26,500,3000),.28);add(c['tight']+.02,snap(),.5)
for t in np.arange(c['tight']+.08,c['thick'],.08):add(t,nz(.08,260,1200,36),.22)
# wall grows, channel closes, pressure climbs
for t in np.arange(c['thick']+.05,c['chan'],.075):add(t,nz(.10,160,800,28),.34,U(-.3,.3))
add(c['chan'],swish(.9,120,560),.55);add(c['chan']+.1,creak(.6,200),.4)
for i in range(7):add(c['and_']+.2+i*.17,key(),.7);add(c['and_']+.2+i*.17,nz(.05,300+90*i,1300+200*i,60),.3)
tt=T(1.3);add(c['and_']+.15,bp(rng.standard_normal(len(tt)),300,1600)*(tt/1.3)**1.5,.34)
# downstream
add(c['now'],whoosh(.5,200,3400,0),.45)
for i in range(4):add(c['now']+.30+.1*i,drop(420),.10,-.4+.26*i);add(c['now']+.30+.1*i,snap(),.3,-.4+.26*i)
add(c['kid']-.2,whoosh(.35,300,3000),.3)
add(c['kid']+.1,swish(.6,200,1200),.34)
for i in range(14):add(c['filt']+.02+i*.03,drop(700+U(-120,200)),.04,U(-.6,.6))
for t in np.arange(c['filt']+.2,c['eye']-.1,.05):add(t,crack(.08,3),.42,U(-.4,.4));add(t,nz(.05,1200,4000,70),.12)
add(c['eye'],servo(.2),.08);add(c['eye']+.05,snap(),.4);add(c['stiff']-.18,whoosh(.25,400,3200),.28)
add(c['stiff']+.1,creak(.55,260),.6);add(c['press'],creak(.5,170),.75);add(c['press']+.06,swish(.6,110,460),.7);add(c['press']+.4,thud(),.5)
# heart
f=1.55
for i in range(6):
    t=c['heart']+i/f
    if t<c['brain']-.1:add(t+.02,lub(),1.05);add(t+.33,dub(),.7);add(t+.04,swish(.2,200,900),.14+.03*i)
add(c['heart']+.42,whoosh(.28,900,6000),.34);add(c['heart']+.52,nz(.16,2200,8000,18),.30)
for t in np.arange(c['own'],c['grows']+.4,.09):add(t,nz(.10,140,640,26),.36)
# brain
add(c['brain'],whoosh(.4,300,2600),.2);add(c['ves']-.15,whoosh(.25,500,3500),.28);add(c['ves']+.05,creak(.55,420),.6);tt=T(.6);add(c['burst']-.6,bp(rng.standard_normal(len(tt)),400,2600)*(tt/.6)**2,.34)
b=c['burst'];add(b,rev(thud(),1.0,.8),1.15);add(b,nz(.3,200,2200,12),.8);add(b,snap(),.9);add(b+.05,swish(.45,120,700),.6)
# none of it
a=c['none'];park(a,c['one'],.07)
for i in range(4):add(a+.10+.07*i,snap(),.45,(-.4,-.4,.4,.4)[i]);add(a+.08+.07*i,drop(360),.07,(-.4,-.4,.4,.4)[i])
add(c['nos'],snap(),.7);x=c['first']-.34
for d in(0,.16):add(x+d,whoosh(.16,900,6000),.42);add(x+d+.06,snap(),.8)
add(c['dam'],rev(thud(),.8,.6),1.0);add(c['dam'],crack(.35,18),.7)
# readings
def pump(a,n=3,dt=.11):
    for i in range(n):add(a+i*dt,swish(.10,700,3600),.32);add(a+i*dt+.06,nz(.03,200,900,90),.3)
def needle(a,d,n=12):
    for i in range(n):add(a+d*i/n,key(),.55)
pump(c['one']+.02,3);needle(c['one']+.05,.38);add(c['one']+.42,thud(),.7);add(c['one']+.42,snap(),.6)
add(c['some']+.05,swish(.3,900,4000),.12)
for i in range(3):add(c['run']-.22+i*.12,step(),.5,.5)
needle(c['run']+.06,.3);add(c['run']+.34,snap(),.6);add(c['run']+.3,lub(),.7);add(c['run']+.75,lub(),.7);add(c['run']+1.2,lub(),.6)
needle(c['unless']+.1,.45,18)
for t in np.arange(c['unless']+.5,c['check']-.05,.09):add(t,nz(.05,220,1100,60),.55)
add(c['unless']+.5,rev(thud(),.5,.5),.8)
pump(c['check']+.05,3);needle(c['check']+.25,.35);add(c['check']+.6,snap(),.6)
for i in range(3):add(c['real']+.12+.1*i,thud(),.55,-.4);add(c['real']+.12+.1*i,snap(),.3,-.4)
# tests
tt=T(.5);add(c['urine']+.02,bp(rng.standard_normal(len(tt)),500,2600)*(.6+.4*np.sin(2*np.pi*13*tt))*np.exp(-tt*3),.40)
for i in range(6):add(c['urine']+.05+i*.06,drop(380+60*i),.07)
add(c['blood']+.02,swish(.4,350,1700),.42);add(c['blood']+.36,snap(),.5)
for t in np.arange(c['hrt']+.02,c['eyes'],.03):add(t,nz(.02,2600,7000,200),.24)
add(c['hrt'],servo(.36),.10);add(c['eyes'],snap(),.8);add(c['eyes']+.05,swish(.4,1200,5000),.10)
for k in('urine','blood','hrt','eyes'):add(c[k]+.04,snap(),.45,.3)
# treat
add(c['treat']+.32,snap(),1.1);add(c['treat']+.33,crack(.14,8),.7);add(c['treat']+.75,nz(.05,1200,5000,80),.3)
tt=T(1.1);add(c['still']+.05,bp(rng.standard_normal(len(tt)),240,1500)*np.exp(-tt*2.4)*np.minimum(1,tt*14),.42)
for i in range(7):add(c['still']+.1+i*.085,key(),.45)
for t in X_:
    if c['still']<=t<c['end']:add(t,lub(),.32)
# again
a=c['end'];park(a,D-.02,.12);pump(a+.25,4,.13);hb=c['meas']+.10;add(hb-.32,whoosh(.34,400,3600),.30);add(hb,rev(kick_(),.5,.4),1.1);add(hb+.4,swish(.4,800,3600),.12)
add(D-.35,whoosh(.33,400,3000),.2)
done('/home/claude/px/vid/quietpressure/mix.wav',((c['into']+.06,c['skin']),(c['thick'],c['now']),(c['filt'],c['eye']),(c['stiff'],c['heart']),(c['ves'],c['none']),(c['still'],c['end'])))
