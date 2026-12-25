import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/farend']
import sndlib as L;L.load('farend','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=F.c;U=rng.uniform
for k in('xr','why','stick','under','strange','most','falls','crack','day','press','matters','nofx','treat','mri','said','face'):cut(c[k])
cut(F.LOOP)
nz=lambda d:rng.standard_normal(int(d*sr))
def fit(a,b):n=min(len(a),len(b));return a[:n]*b[:n]
def pop(d,l,h,a=30):t=T(d);return bp(nz(d),l,h)*np.exp(-t*a)
def cloth(d=.4,h=2600):t=T(d);return fit(bp(nz(d),350,h),np.sin(np.pi*t/d)*(.6+.4*np.sin(2*np.pi*13*t)))
def squish(d=.3):t=T(d);return bp(nz(d),120,900)*np.sin(np.pi*t/d)**1.4*(.7+.3*np.sin(2*np.pi*31*t))
def bub():t=T(.06);f=U(300,700);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*60)
def tock():t=T(.10);return pop(.10,500,1900,60)+.5*np.sin(2*np.pi*240*t)*np.exp(-t*55)
def bed_(a,b,l,h,g,w=.7):d=b-a;t=T(d);e=np.minimum(1,np.minimum(t,d-t)*6);add(a,fit(bp(nz(d),l,h),e*(.85+.15*np.sin(2*np.pi*w*t))),g)
def film_(a,g=.6):d=.34;t=T(d);add(a,fit(bp(nz(d),900,5200),np.sin(np.pi*t/d)*(.4+.6*(np.sin(2*np.pi*23*t)>0))),g)      # the wobble of an x-ray sheet
def crackle(a,n,sp,g):
    for i in range(n):add(a+i*sp+U(0,sp*.5),pop(.03,1500,6500,140),g*U(.6,1.2),U(-.3,.3))
def fall(a,hit,g=1.):
    add(max(0,a),whoosh(max(.2,hit-a),200,2600),.55*g);add(max(0,a+.04),cloth(.32,2600),.5*g);add(hit,rev(thud(),.4,.4),1.25*g);add(hit,pop(.10,900,4200,45),1.0*g);add(hit+.03,pop(.3,300,1600,14),.6*g);add(hit+.16,rev(thud(),.4,.4),.7*g,.2);add(hit+.2,pop(.2,250,1100,18),.5*g,.2)
    for i in range(7):add(hit+.12+i*.06,pop(.03,1800,5200,120),.18*g,U(-.5,.5))
# hook and film
bed_(0,c['xr'],180,900,.10);fall(0,F.HIT);film_(c['xr']+.0,.7);add(c['xr']+.22,snap(),.9);add(c['xr']+.24,tock(),.7)
for i in range(3):bed_(c['xr']+.1,c['why'],95,160,.06,2.)
add(c['clean']+.03,tock(),.9);add(c['clean']+.10,snap(),.6)
a=c['why'];bed_(a,c['stick'],100,420,.10)
for i in range(14):add(a+.5+i*.12,bub(),.30*(1-i*.05),U(-.3,.3))
add(a+.9,whoosh(.9,120,1400,0),.35)
# hand, hollow, bone, cashew
a=c['stick'];add(a+.12,cloth(.45,1800),.34);add(a+.5,squish(.2),.3)
a=c['under'];add(a+.14,whoosh(.26,500,3500),.3);add(a+.4,tock(),.5)
a=c['bone'];add(a-.03,whoosh(.5,300,4200),.5);add(a+.25,rev(tock(),.4,.4),.7)
a=c['size'];add(a,whoosh(.3,300,2600,0),.42,.4);add(a+.3,tock(),1.,.2);add(a+.38,pop(.05,900,3000,80),.5,.2);add(c['name']+.05,whoosh(.25,400,2600),.3,.3);add(c['name']+.1,tock(),.6)
# blood
a=c['strange'];bed_(a,c['falls'],110,560,.13,1.3);add(a+.05,whoosh(1.,200,1800),.38);add(a+.85,squish(.4),.5)
for i in range(26):add(a+.1+i*.1+U(0,.05),bub(),.20,U(-.3,.4))
a=c['most'];add(a+.6,squish(.6),.6);add(a+.9,tock(),.4)
for i in range(30):add(a+.3+i*.12+U(0,.05),bub(),.22*(1 if i<24 else .7),U(-.3,.3))
add(c['runs'],whoosh(.9,150,1700,0),.45,-.2);add(c['armend'],squish(.5),.4,-.2)
for i in range(7):add(c['armend']+.2+i*.32,bub(),.17,-.25)
t=c['strange']+.2
while t<c['falls']:add(t,thud(),.26);add(t+.15,thud(),.14);t+=.84
# fall again, crack
fall(c['falls']+.05,c['falls']+.57/.80,.95)
bed_(c['crack'],c['day'],100,500,.11,1.1);a=c['crack'];add(a+.06,rev(pop(.12,900,5200,40),.5,.4),1.25);crackle(a+.1,26,.05,.55);crackle(c['across'],10,.05,.6);add(c['thin']+.05,whoosh(.35,500,3600),.28)
a=c['cut'];add(a+.06,snap(),1.2);add(a+.08,rev(squish(.3),.4,.4),.9);add(a+.1,thud(),.8)
for i in range(9):add(a+.3+i*.11,bub(),.26*(1-i*.06),.1)
add(c['half1']+.1,whoosh(.4,200,1500),.25,.3)
for i in range(9):add(c['half1']+.2+i*.16,bub(),.24,.3)
add(c['half2'],whoosh(.5,120,1400,0),.36,-.3)
for i in range(5):add(c['half2']+.12+i*.17,pop(.08,200,900,30),.45,-.3)
for i in range(5):add(c['die']+.05+i*.12,pop(.1,150,700,26),.55,-.3)
add(c['die']+.6,rev(thud(),.6,.6),.8)
# day one
a=c['day'];film_(a,.6);bed_(a,c['press'],95,170,.10,2.);add(c['halves']+.06,tock(),.7);add(c['halves']+.1,whoosh(.4,300,2200),.3);add(c['gap']+.04,whoosh(.3,400,3200,0),.36);add(c['gap']+.3,tock(),.6)
# press, pull
a=c['press'];add(a+.1,cloth(.4,3000),.4,.3);add(a+.5,squish(.36),.75,.1);add(a+.85,pop(.2,120,500,14),.5)
a=c['pulls'];add(a,whoosh(.28,300,4200),.75,-.2);add(a+.02,breath(.28),.55);add(a+.05,cloth(.4,2600),.55,-.2);add(a+.2,rev(thud(),.4,.4),.7,-.3);add(a+.12,snap(),.5,.4)
for i in range(4):add(a+.2+i*.2,pop(.05,700,2600,70),.3,-.2)
a=c['matters'];add(a+.15,whoosh(.55,150,1500),.42);add(a+.72,tock(),.6);add(a+.5,breath(.5,0),.35)
# card, splint, scan
a=c['nofx'];film_(a,.3);add(a+.06,pop(.12,300,1800,34),.8);bed_(a,c['treat'],95,170,.08,2.)
for q in(0,.16):add(c['no']+q,whoosh(.16,900,6000),.5);add(c['no']+.06+q,snap(),.95)
a=c['treat'];add(a+.35,cloth(1.3,3200),.6)
for i in range(5):t_=a+.6+i*.26;d=.16;q=T(d);add(t_,fit(bp(nz(d),1800,7000),np.repeat(rng.random(int(d*sr)//220+1),220)[:int(d*sr)]*np.sin(np.pi*q/d)),.55,U(-.3,.3))     # the straps
add(c['splint']+.7,pop(.1,200,900,30),.8)
a=c['mri']
for i in range(11):add(a+.03+i*.11,pop(.055,160,900,48),.75,(-.3,.3)[i%2])
add(a+.02,whoosh(.45,200,2000),.35);add(a+.36,tock(),.6)
# last beat
film_(c['said'],.4);bed_(c['said'],c['face'],95,170,.10,2.);add(c['face']+.12,breath(.4),.6);add(c['face']+.16,cloth(.3,1600),.3);add(c['face']+.75,breath(.45,0),.38)
add(F.LOOP+.02,whoosh(.42,200,2600),.6);add(F.LOOP+.06,cloth(.34,2600),.5)
done('/home/claude/px/vid/farend/mix.wav',())
