import math
import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('silentchest','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F;c=F.c;LOOP=F.LOOP
for k in ('why','listen','whist','sounds','means','watch','isnt','noair','look','paper','fight','should','tired','quiet','oxy','inh','ster','mag','call','back','moving','sil','again'):cut(c[k])
cut(LOOP)
# ---- the wheeze itself: breathy, unsteady, no tune. Same loudness curve as the picture, so it dies on the same frame
q=np.arange(N)/sr;g=np.interp(q,[a for a,_ in F.LV],[b for _,b in F.LV]);p=(q*1.05)%1;out=np.sin(np.pi*np.clip((p-.30)/.68,0,1))**.7;inn=np.sin(np.pi*np.clip(p/.28,0,1))**1.2
n=rng.standard_normal(N);wob=np.cumsum(sosfilt(butter(2,5,'low',fs=sr,output='sos'),rng.standard_normal(N)));wob=wob/np.abs(wob).max();rough=1+.35*np.sin(2*np.pi*27*q+3*np.sin(2*np.pi*3.1*q));wz=np.zeros(N)
for f,a in((410,.40),(655,.32),(905,.20)):
    ph=2*np.pi*np.cumsum(f*(1+.05*np.sin(2*np.pi*(.9+f/2000)*q+f)+.05*wob-.09*p))/sr;wz+=a*np.sin(ph)*(.6+.4*np.abs(sosfilt(butter(2,30,'low',fs=sr,output='sos'),n))*6)
air_=bp(n,700,2600)*1.0+bp(n,380,480)*1.5+bp(n,850,980)*1.2
wh=g**1.25*(out*rough*(wz*.55+air_*.75)+inn*(bp(n,500,1800)*.9+wz*.10));add(0,wh,.68,-.05)
# after the snap: only her heart, small and quick
def heart(a,b,pd,gn):
    for t in np.arange(a,b,pd):add(t,thud(),gn);add(t+.15,thud(),gn*.5)
heart(c['stop']+.35,c['why']-.1,.46,.30);heart(c['noth']+.12,c['isnt'],.44,.34);heart(c['isnt']+.2,c['look'],.46,.20);heart(c['should'],c['quiet'],.48,.18);heart(c['sil']+.2,c['again'],.52,.28)
def clunk(t,g=.5):add(t,thud(),g);add(t+.01,snap(),g*.7)
def squish(d=.3,f=300):t=T(d);return bp(rng.standard_normal(len(t)),f,f*4)*np.sin(np.pi*t/d)**2*(1+.6*np.sin(2*np.pi*31*t))
def creak(d):t=T(d);return bp(np.sign(np.sin(2*np.pi*(38*t+20*t*t)))*rng.uniform(.6,1,len(t)),200,1100)*np.sin(np.pi*t/d)**1.2
def bub():t=T(.07);return np.sin(2*np.pi*(260*t+2400*t*t))*np.exp(-t*45)*np.minimum(1,t*500)
def strain(d=.4):t=T(d);return bp(rng.standard_normal(len(t)),180,620)*np.sin(np.pi*t/d)**2
clunk(c['stop'],.95);add(c['stop']+.01,snap(),.8)
for i in range(1,9):                                            # shoes
    t=c['why']+i*.2-.1
    if t<c['listen']-.05:add(t,thud(),.50 if t<c['bay'] else .34,.35*(-1)**i);add(t+.006,snap(),.45,.35*(-1)**i);add(t+.05,bp(rng.standard_normal(3000),2600,6000)*np.hanning(3000),.09,.3*(-1)**i)
add(c['why'],whoosh(.8,300,2600),.30);add(c['bay'],whoosh(.5,300,3000,0),.30,.4)
add(c['listen']+.02,whoosh(.25,500,4000),.2,.3);clunk(c['listen']+.22,.55)
add(c['whist'],whoosh(2.4,900,5200),.14);add(c['means']+.1,breath(.9),.28);add(c['means']+1.05,breath(.7,0),.20)
add(c['watch'],whoosh(.6,200,2200,0),.26)
add(c['mus'],creak(.8),.42);add(c['mus']+.05,squish(.7,170),.24);clunk(c['mus']+.72,.45)
add(c['lin'],squish(.95,190),.55)
for i in range(16):add(c['lin']+.05+i*.05,bub(),.09,rng.uniform(-.6,.6))
for i in range(20):add(c['muc']+i*.055+rng.uniform(0,.02),bub(),.26*rng.uniform(.6,1),rng.uniform(-.5,.5))
add(c['muc'],squish(1.1,130),.40);add(c['loud'],rev(whoosh(2.1,200,4200),.6,.2),.24);clunk(c['noth'],.85)
q0=c['isnt']-.02
for d in(0,.16):add(q0+.38+d,whoosh(.16,900,6000),.45);add(q0+.44+d,snap(),.8)
add(c['noair']+.1,strain(.45),.42);add(c['noair']+1.0,strain(.5),.42)
for i in range(9):add(c['noair']+.1+i*.2,bub(),.10,.5)
add(c['look']+.15,whoosh(.25),.2);add(c['look']+.33,snap(),.45)
for i in range(int((c['paper']-c['look'])/.62)):add(c['look']+.1+i*.62,thud(),.16);add(c['look']+.26+i*.62,thud(),.09)
for i in range(6):add(c['first']+i*.57,breath(.30),.26,-.2);add(c['first']+.29+i*.57,breath(.26,0),.18,.2)
for i in range(26):add(c['first']+.2+i*.13,bub(),.07,rng.uniform(-.7,.7))
for i in range(4):add(c['low']-.45+i*.09,key(),.5,-.4)
for i in range(5):add(c['now']+i*.1,key(),.55,-.2+.1*i)
clunk(c['now']+.55,.35)
add(c['paper']+.03,servo(.38),.10);add(c['paper']+.12,bp(rng.standard_normal(3600),1500,5000)*np.hanning(3600),.30);add(c['paper']+.24,snap(),.5)
add(c['fight']+.1,strain(.42),.55);add(c['fight']+.75,strain(.45),.55)
for i in range(5):add(c['should']+.05+i*.2,key(),.42,-.4)
add(c['tired']+.5,breath(.9,0),.14);add(c['tired']+.1,whoosh(1.2,120,1800,0),.18)
for i in range(6):add(c['high']+i*.09,key(),.6,.1+.08*i)
clunk(c['high']+.55,.6);add(c['high'],rev(whoosh(.9,120,1900),.8,.4),.24)
for k in('quiet','t2','t3'):clunk(c[k]+.06,.5);add(c[k]+.26,snap(),.45,.5)
for i in range(3):add(c['three']+.17*i,drop(620),.07,.4)
for i in range(3):add(c['bad']+i*.17,whoosh(.14,900,6000),.4,.4);clunk(c['bad']+.05+i*.17,.7)
add(c['oxy']+.02,whoosh(.25,400,3500),.26);clunk(c['oxy']+.24,.4);add(c['oxy']+.2,hiss(.5),.12)
for t in(c['inh']+.14,c['ag1']+.06,c['ag2']+.06):add(t-.03,snap(),.7,.4);add(t,hiss(.42),.26,.1);add(t+.05,breath(.35),.18,-.3)
t=c['snow']-.28;add(t,snap(),1.,-.2);add(t+.01,thud(),.55);add(t+.03,bp(rng.standard_normal(2400),2500,8000)*np.exp(-T(.05)*60),.5);add(t,whoosh(.35,500,4500),.24)
for i in range(4):add(c['mag']+.1+i*.4545,drop(560),.17,-.1)
add(c['vein'],whoosh(.6,200,1800,0),.22)
def ringer(d=.22):t=T(d);return bp(np.sign(np.sin(2*np.pi*58*t)),900,3600)*np.minimum(1,np.minimum(t,d-t)*90)   # a dry buzz on a table, not a tone
for i in range(4):add(c['call']+.05+i*.385,ringer(),.42,.1)
add(c['back']+.1,creak(1.1),.20);add(c['back']+.1,squish(1.2,240),.30)
for i in range(12):add(c['back']+.15+i*.09,bub(),.15,rng.uniform(-.5,.5))
clunk(c['good']+.05,.5);add(c['good']+.12,snap(),.5,.4);add(c['good'],breath(.9),.30)
add(c['moving']+.05,breath(.6),.34);add(c['moving']+.75,breath(.55,0),.26)
clunk(c['sil'],.8)
add(c['again']+.02,whoosh(.25,500,4000),.2,.3);clunk(c['again']+.24,.6);add(LOOP-.25,whoosh(.45,300,5000),.32)
done('/home/claude/px/vid/silentchest/mix.wav',((c['look'],c['paper']),(c['should'],c['tired'])))
