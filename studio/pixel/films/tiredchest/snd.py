import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('tiredchest','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
_w=whoosh
def whoosh(d=.4,l=300,h=3500,up=1):return _w(d,l,max(h,1500),up)
c=F.c;LOOP=F.LOOP;HS=F.HS
for k in('now','why','six','pipes','help','belly','hill','then','whis','eyes','sett','now2','blow','win','tired','dont','oxy','salb','ster','call','whil','home','better','talks','this','quiet'):cut(c[k])
cut(HS);cut(c['pipes']+.62);cut(c['skin']+.18);cut(LOOP)
lpn=lambda f:sosfilt(butter(2,f,'low',fs=sr,output='sos'),rng.standard_normal(N))
q=np.arange(N)/sr;hv=np.array([F.heave(t) for t in np.arange(0,D,.01)]);HV=np.interp(q,np.arange(0,D,.01),hv);dH=np.gradient(HV);inn=np.clip(dH/np.abs(dH).max(),0,1);out=np.clip(-dH/np.abs(dH).max(),0,1);out/=out.max()
# how hard we hear him breathing, and how much it whistles: same curves as the picture
G=[(0,1.),(c['now']-.02,1.),(c['now'],0),(c['inn']-.1,0),(c['inn'],.45),(c['help'],.5),(c['neck'],.7),(c['belly'],.85),(c['hill'],.9),(c['then'],.85),(c['pull'],.6),(c['whis'],.45),(c['eyes']-.05,.04),(c['eyes'],0),(LOOP,0),(LOOP+.05,1.),(D+1,1.)]
g=np.interp(q,[a for a,_ in G],[b for _,b in G]);n=rng.standard_normal(N);wob=np.cumsum(lpn(5));wob/=np.abs(wob).max();rough=1+.35*np.sin(2*np.pi*31*q+3*np.sin(2*np.pi*3.3*q));wz=np.zeros(N);p=(q*.84+.02)%1
for f,a in((520,.36),(810,.30),(1130,.18)):ph=2*np.pi*np.cumsum(f*(1+.05*np.sin(2*np.pi*(.9+f/2000)*q+f)+.06*wob-.10*p))/sr;wz+=a*np.sin(ph)*(.6+.4*np.abs(lpn(30))*6)
air_=bp(n,800,3000)+bp(n,480,600)*1.3+bp(n,980,1150)*1.1
add(0,g**1.2*(out**.8*rough*(wz*.42+air_*.80)+inn**.7*(bp(n,600,2200)*1.1+wz*.08)),.62,-.05)
# later: tiny slow breaths, almost nothing
S=np.interp(q,[0,c['now'],c['now']+.1,c['pipes'],c['pipes']+.1,c['eyes'],c['eyes']+.1,c['now2'],c['now2']+.1,c['win'],c['win']+.1,c['oxy'],c['oxy']+.1,c['this'],c['this']+.1,LOOP],[0,0,1,1,0,0,1,1,0,0,1,1,0,0,1,1]);add(0,S*np.clip(np.sin(q*1.7),0,1)**2*bp(n,500,1500),.10,.05)
def heart(a,b,pd,gn):
    for t in np.arange(a,b,pd):add(t,thud(),gn);add(t+.15,thud(),gn*.5)
heart(c['now']+.75,c['why']-.1,.52,.22);heart(c['sett']+.1,c['look']-.1,.52,.16);heart(c['win']+.2,c['dont'],.60,.22);heart(c['this']+.1,LOOP-.1,.56,.26)
def clunk(t,g=.5):add(t,thud(),g);add(t+.01,snap(),g*.7)
def tick():t=T(.03);return bp(rng.standard_normal(len(t)),2200,5200)*np.exp(-t*260)
def cloth(d):t=T(d);n=rng.standard_normal(len(t));return bp(n,900,5200)*(.55+.45*np.sin(2*np.pi*23*t+3*np.sin(2*np.pi*5*t)))*np.sin(np.pi*t/d)**.7
def squish(d=.3,f=300):t=T(d);return bp(rng.standard_normal(len(t)),f,f*4)*np.sin(np.pi*t/d)**2*(1+.6*np.sin(2*np.pi*31*t))
def creak(d,f=40):t=T(d);return bp(np.sign(np.sin(2*np.pi*(f*t+20*t*t)))*rng.uniform(.6,1,len(t)),200,1300)*np.sin(np.pi*t/d)**1.2
def bub():t=T(.07);return np.sin(2*np.pi*(260*t+2400*t*t))*np.exp(-t*45)*np.minimum(1,t*500)
def strain(d=.4):t=T(d);return bp(rng.standard_normal(len(t)),180,620)*np.sin(np.pi*t/d)**2
def crossed(t0):
    for d in(0,.16):add(t0+d,whoosh(.16,900,6000),.45);add(t0+.08+d,snap(),.85)
add(0,cloth(.4),.30);add(.02,strain(.4),.4);add(1.25,cloth(.35),.18)
# one hour goes by on the clock
for i in range(9):add(c['now']+.05+i*.055,tick(),.55,-.3+.05*i)
clunk(c['now']+.55,.6)
for i in range(3):add(c['now']+.95+i*.42,tick(),.20,-.3)
s=c['why']+.30;add(s,whoosh(.26,500,5200),.5,-.2);add(s+.02,cloth(.25),.35,-.2);clunk(s+.21,.7);add(s+.24,breath(.3),.22,-.2)
add(c['six']+.1,cloth(.5),.12)
z=c['pipes'];add(z+.1,whoosh(.55,150,3600),.42);add(z+.62,rev(whoosh(.5,200,1500,0),.6,.35),.3)
for i in range(8):add(z+.66+i*.05,bub(),.07,rng.uniform(-.5,.5))
add(c['swol'],squish(.7,190),.55);add(c['sqz'],creak(.6),.50);add(c['sqz']+.02,squish(.5,150),.3);clunk(c['sqz']+.5,.45)
for i in range(16):add(c['full']+i*.055+rng.uniform(0,.02),bub(),.26*rng.uniform(.6,1),rng.uniform(-.5,.5))
add(c['full'],squish(.9,130),.45)
for i in range(3):add(c['inn']+.05+i*.42,strain(.35),.34,-.1);add(c['inn']+.25+i*.42,snap(),.18)
for i in range(3):add(c['out']+.08+i*.40,strain(.36),.42);add(c['out']+.28+i*.40,thud(),.26)
add(c['out'],whoosh(.4,200,1800,0),.24)
def rope(d=.35,f=70):return creak(d,f)
add(c['help']+.05,servo(.16),.06);add(c['help']+.05,whoosh(.4,200,2400),.24)
for i,k in enumerate(('neck','skin','belly')):add(c[k]+.02,rope(.45,60+18*i),.40,(-.3,0,.3)[i]);clunk(c[k]+.2,.5)
add(c['skin']+.25,squish(.3,260),.4);add(c['skin']+1.35,squish(.3,260),.34);add(c['belly']+.4,strain(.4),.4)
t=c['hill']+.04;i=0
while t<c['then']-.05:add(t,thud(),.40,.2*(-1)**i);add(t+.006,bp(rng.standard_normal(2600),1200,5200)*np.hanning(2600),.26,.2*(-1)**i);t+=.192;i+=1
add(c['top']-.1,whoosh(.95,140,2600),.34)
add(c['then']+.1,creak(1.0,52),.30);add(c['then']+.3,rev(whoosh(1.6,120,1700,0),.8,.35),.34)
for i in range(4):add(c['pull']+.05+i*.27,thud(),.30-.06*i)
add(c['whis'],whoosh(.25),.14)
add(c['eyes']+.15,rev(whoosh(.9,110,900,0),.9,.4),.26);add(c['eyes']+.3,cloth(.4),.10)
add(c['sett'],servo(.13),.06);add(c['sett']+.12,snap(),.45);crossed(c['look']-.02);clunk(c['look']+.05,.75);add(c['look'],whoosh(.28,400,4200),.4)
add(c['now2']+.3,strain(.3),.2);add(c['hard']+.2,strain(.4),.24);add(c['hard']+.95,strain(.35),.2)
for i in range(12):add(c['co2']+.02+i*.07,bub(),.17,rng.uniform(-.6,.6))
for i in range(24):add(c['blow']+.05+i*.10,bub(),.12,rng.uniform(-.6,.6))
add(c['sleepy']-.1,rev(whoosh(1.4,90,900,0),1.,.5),.46)
clunk(c['win']+.05,.6);add(c['tired']+.05,rev(whoosh(1.2,100,1000,0),.9,.4),.28)
add(c['dont'],servo(.13),.06);add(c['dont']+.12,snap(),.45);crossed(c['sleep'])
add(c['oxy']+.02,whoosh(.2,500,4200),.3);clunk(c['oxy']+.1,.45);add(c['oxy']+.1,hiss(.72),.17)
for t in(c['salb']+.18,c['again']+.10,c['whil']+.10,c['whil']+.75):add(t-.02,snap(),.75,.3);add(t,hiss(.40),.27,.1)
a=c['ster'];add(a,whoosh(.22,400,3000,0),.24);clunk(a+.22,.75)
for i in range(7):add(a+.24+i*.03,tick(),.30*(1-i/8),.1)
def ringer(d=.22):t=T(d);return bp(np.sign(np.sin(2*np.pi*58*t)),900,3600)*np.minimum(1,np.minimum(t,d-t)*90)
for i in range(6):
    t=c['call']+.02+i*.4167
    if t<c['home']-.2:add(t,ringer(),.42 if t<c['whil'] else .22,.1)
for i in range(4):clunk(c['whil']+.12+i*.05,.42)
add(c['whil']+.15,hiss(1.0),.09)
k=c['amb']-.25;d=c['better']-k;t=T(d);add(k-.35,bp(rng.standard_normal(int(1.5*sr)),90,700)*np.hanning(int(1.5*sr)),.6,-.2)
add(k,bp(np.sign(np.sin(2*np.pi*np.cumsum(640+190*np.sign(np.sin(2*np.pi*1.6*t)))/sr)),500,1700)*np.minimum(1,np.minimum(t*3,(d-t)*8)),.085,-.1);add(k+.72,squish(.2,900),.2)
for i in range(3):add(c['home']+.02+i*.21,bp(rng.standard_normal(1400),3000,5200)*np.hanning(1400),.10,.5)
add(c['better']+.05,breath(.6),.30);add(c['better']+.35,cloth(.6),.32);add(c['sits'],cloth(.25),.28);clunk(c['sits']+.03,.35)
def babble(d=.16,f=300):
    t=T(d);s=np.sign(np.sin(2*np.pi*(f*t+60*np.sin(2*np.pi*4*t)/8)));return (bp(s,500,1100)+.6*bp(s,1800,2900))*np.sin(np.pi*t/d)**.8
for i,(o,f) in enumerate(((.10,310),(.30,350),(.47,290),(.68,330),(.84,300))):add(c['talks']+o,babble(.15,f),.055,.05)
add(c['talks']+.12,drop(560),.22,.4)
clunk(c['this'],.75);add(c['quiet']+.05,rev(whoosh(1.0,90,900,0),.9,.4),.24);add(LOOP-.25,whoosh(.42,300,5000),.32)
done('/home/claude/px/vid/tiredchest/mix.wav',((c['pipes']+.62,c['help']),(c['now2'],c['win'])))
