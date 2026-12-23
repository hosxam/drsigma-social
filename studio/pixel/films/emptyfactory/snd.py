import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('emptyfactory','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;U=rng.uniform
for k in('suck','why','look','carb','over','but','hit','neut','fac','bone','soon','mouth','now','para','hide','spr','stop','fbc','gone','hosp','norest','that','other','day','fever','down','pick'):cut(c[k]+(.05 if k=='bone' else .06 if k=='that' else 0))
cut(c['shows']+.62);cut(F.END)
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def room(d,l=80,h=420):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t,d-t)*5)*(.8+.2*np.sin(2*np.pi*.4*t))
def swish(d=.2,l=300,h=1300):l,h=sorted((l,h));t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def tock():return rev(nz(.08,500,2600,70)+.6*nz(.08,140,500,45),.25,.2)
def clink():return nz(.18,3200,7800,46)+.35*nz(.18,1500,2600,60)
def bub(f=300):t=T(.09);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*34)*np.minimum(1,t*300)
def under(a,b,g=.16,l=60,h=300):add(a,room(b-a,l,h),g)
def squish(t,g=.4,p=0.):add(t,nz(.22,180,1100,16),g,p);add(t+.02,bub(230),g*.35,p)
def switch(t,g=1.,p=0.):add(t,nz(.05,900,5200,120),g,p);add(t+.01,rev(nz(.14,120,600,34),.5,.4),g*.9,p)
def thump(t,g=1.):add(t,rev(thud(),.4,.35),g);add(t,nz(.14,90,500,28),g*.6)
def skitter(a,b,n,g=.16):
    for i in range(n):add(a+(b-a)*(i+U())/n,nz(.025,1800,6000,150),g*U(.5,1.2),U(-.7,.7))
# lozenge on the tongue
add(.0,swish(F.HIT,500,2800),.7);squish(F.HIT,1.);thump(F.HIT,.9);add(F.HIT+.01,clink(),.35);squish(F.HIT+.36,.45);add(F.HIT+.05,bp(rng.standard_normal(int(.7*sr)),1500,6000)*np.exp(-T(.7)*4),.28);under(0,c['suck'],.16,120,700)
for i in range(5):t=c['suck']+.12+i*.27;add(t,clink(),.16,(-.4,.4)[i%2]);squish(t+.04,.26,(-.4,.4)[i%2])
under(c['suck'],c['over'],.07,120,900);add(c['why']+.02,swish(.3,300,2200),.5)
for k in(.34,.90,1.80):
    if c['why']+k+.4<c['look']:t=T(.40);add(c['why']+k,bp(rng.standard_normal(len(t)),110,420)*(np.sin(2*np.pi*27*t)>0)*np.minimum(1,np.minimum(t,.4-t)*30),.9)
# desk
add(c['look']+.05,clink(),.35,-.3);add(c['else_']-.03,swish(.45,180,1500),.6,.4);thump(c['else_']+.40,.55);add(c['carb']+.12,nz(.16,900,4200,22),.6,.3)
for i in range(5):add(c['carb']+.48+i*.06,clink(),.28,.4);add(c['carb']+.5+i*.06,tock(),.25,.4)
# thyroid and its tap
def water(a,b,g0,g1):d=b-a;x=bp(rng.standard_normal(int(d*sr)),700,3600);k=np.arange(len(x))/len(x);add(a,x*(g0*(1-k)+g1*k)*np.minimum(1,np.minimum(k*20,(1-k)*20)),1.,.25)
under(c['over'],c['but'],.16);water(c['over'],c['tells']+.45,.26,.26);water(c['tells']+.45,c['but'],.26,.05)
for i in range(18):add(c['over']+i*.17,bub(420+U(-80,80)),.16*(1-.6*i/18),U(-.4,.4))
add(c['tells'],swish(.45,300,2400),.45,-.2);thump(c['tells']+.45,.6);d=c['less']-c['tells'];x=T(d);add(c['tells']+.48,bp(rng.standard_normal(len(x)),380,1500)*(.5+.5*np.sign(np.sin(2*np.pi*(9+3*x)*x)))*np.sin(np.pi*x/d)**.6,.32,.2);thump(c['less']+.42,.5)
# crowd : murmur without words
x=T(c['hit']-c['but']);add(c['but'],bp(rng.standard_normal(len(x)),220,900)*(.6+.4*np.sin(2*np.pi*3.1*x)*np.sin(2*np.pi*4.7*x))*np.minimum(1,x*3),.22);add(c['but']+.1,whoosh(.9,200,2600),.45);add(c['one']+.45,rev(tock(),.4,.35),.9)
# down to the hip
under(c['hit'],c['neut'],.2);add(c['hit'],whoosh(.95,110,2000),.6);thump(c['smth']+.22,1.1);thump(c['smth']+.36,.6)
# guards eat
under(c['neut'],c['fac'],.26,80,420);squish(c['neut']+.12,.5)
for i in range(3):t0=c['eat']-.15+(.05+.26*i)*(c['fac']-c['eat']+.1);skitter(t0,t0+.25,7,.2);squish(t0+.27,.75,(.4,-.4,.3)[i]);add(t0+.33,bub(260),.5)
# factory : belts, pistons, then each floor cut off
b0=c['bone']+.05;add(c['fac'],whoosh(.55,140,2600),.55)
for j in range(4):
    e=F.off(j)+.05;d=e-b0;x=T(d);add(b0,bp(rng.standard_normal(len(x)),[90,140,210,300][j],[420,600,800,1100][j])*(.45+.55*np.maximum(0,np.sin(2*np.pi*(5.5+j*.7)*x))**4)*np.minimum(1,x*12),.34,(-.3,.3,-.1,.1)[j])
    for k in np.arange(b0+.03*j,e,.19):add(k,nz(.05,700,3000,80),.20,(-.3,.3,-.1,.1)[j])
    switch(F.off(j),1.1,(-.3,.3,-.2,.2)[j])
x=T(.7);add(F.off(3)+.02,bp(rng.standard_normal(len(x)),60,260)*np.exp(-x*4),.8)
# streets : steps fade, only wind is left
under(c['soon'],c['mouth'],.22,90,380)
for i in range(16):add(c['soon']+.05+i*.085,tock(),.34*(1-i/16)**1.3,U(-.6,.6))
x=T(1.5);add(c['empt']-.4,bp(rng.standard_normal(len(x)),260,760)*np.sin(np.pi*x/1.5)**2,.38);switch(c['empt']+.42,.5)
under(c['mouth'],c['now'],.2,120,700);skitter(c['mouth'],c['now'],60,.24);[squish(c['mouth']+.3+i*.42,.22,U(-.5,.5)) for i in range(4)]
# gate
under(c['now'],c['shows']+.6,.16,80,360);add(c['now']+.10,swish(.6,500,2600),.35);thump(c['guards']+.12,.7);skitter(c['guards']+.05,c['shows']+.7,46,.30);add(c['shows']+.15,whoosh(.5,200,2800),.5);squish(c['shows']+.68,.8);under(c['shows']+.6,c['para'],.2,150,800);skitter(c['shows']+.7,c['para'],18,.2)
# paracetamol
for j in range(9):t=c['para']+.10+j*.07+.58;add(t,clink(),.30,-.6+j*.15);add(t,tock(),.35,-.6+j*.15)
h=c['hide']-.34;add(h,snap(),.8);add(h,swish(.14,900,5200),.6,-.2);add(h+.16,snap(),.8);add(h+.16,swish(.14,900,5200),.6,.2)
# warning light : rattling alarm relay, then muffled
w=c['warn']+.10
for k in np.arange(c['hide']+.02,w,.09):add(k,nz(.05,1400,3600,60),.42,(-.2,.2)[int(k*11)%2])
add(w-.3,swish(.32,150,1200),.7);thump(w,1.3)
for k in np.arange(w+.1,c['stop'],.09):add(k,nz(.05,120,420,60),.18)
skitter(c['spr'],c['stop'],70,.30);under(c['spr'],c['stop'],.26,70,340)
for i in range(9):add(c['spr']+.15+i*.17,bub(210+12*i),.35,U(-.5,.5))
# stop, tube
under(c['stop'],c['fbc'],.06,120,900);add(c['stop']+.05,swish(.14,800,4000),.5);add(c['stop']+.17,tock(),.7);thump(c['stop']+.28,1.3)
add(c['fbc']-.05,swish(.3,400,2600),.6);add(c['fbc']+.26,clink(),1.);thump(c['fbc']+.26,.7);add(c['fbc']+.38,clink(),.5);thump(c['tod2']+.08,1.);add(c['tod2']+.08,snap(),.7)
under(c['gone'],c['hosp'],.1,120,900);add(c['gone']+.03,nz(.1,300,1500,40),.6);add(c['gone']+.3,swish(.4,900,3600),.4);[add(c['gone']+.62+i*.17,tock(),.4) for i in range(3)]
# ward : monitor ticks (dry), drip
under(c['hosp'],c['norest'],.09,120,900)
for k in np.arange(c['hosp']+.1,c['norest'],.62):add(k,nz(.05,1100,2600,70),.30,.4)
for k in np.arange(c['abx'],c['norest'],.24):add(k,bub(520),.30,-.4)
add(c['abx']-.1,swish(.4,300,1800),.3,-.3)
h=c['norest']+.12;add(h,snap(),.9);add(h,swish(.14,900,5200),.6,-.2);add(h+.16,snap(),.9);thump(h+.16,.7)
b=c['that']+.06
for j in range(4):switch(b+.10+.13*j,1.,(.2,-.2,.3,-.3)[j])
x=T(c['other']-b);add(b,bp(rng.standard_normal(len(x)),100,800)*(.45+.55*np.maximum(0,np.sin(2*np.pi*6*x))**4)*np.minimum(1,x*2),.5)
for k in np.arange(b+.3,c['other'],.12):add(k,nz(.05,700,3000,80),.24,U(-.4,.4))
under(c['other'],c['day'],.16);[(add(c['other']+q,swish(.2,400,2600),.45,p),thump(c['other']+q+.16,.5)) for q,p in((.5,-.5),(.82,.5))]
# day one
under(c['day'],c['fever'],.07,120,900);add(c['day']+.1,swish(.6,250,1500),.4,.3);add(c['day']+.8,tock(),.5);add(c['bef'],swish(.3,300,1500),.2)
add(c['fever'],bp(rng.standard_normal(int(.6*sr)),900,4200)*np.hanning(int(.6*sr)),.34);add(c['fever']+.2,breath(.7),.35);thump(c['sore'],.8);squish(c['sore']+.05,.7);under(c['sore'],c['down'],.22,150,800)
# lozenge down, phone up
under(c['down'],F.END,.07,120,900);t=c['down']+.06;add(t,swish(.34,500,2400),.45);add(t+.34,clink(),.9);thump(t+.34,.8);[add(t+.34+q,clink(),g) for q,g in((.28,.5),(.50,.28),(.64,.16))]
add(c['pick']+.05,swish(.55,250,2200),.55);add(c['pick']+.62,tock(),.7)
for k in(.75,1.05):x=T(.2);add(c['pick']+k,bp(rng.standard_normal(len(x)),400,1300)*(np.sin(2*np.pi*22*x)>0)*np.sin(np.pi*x/.2),.32,-.2)
add(F.END,swish(.34,400,2800),.5)
done('/home/claude/px/vid/emptyfactory/mix.wav',((c['neut'],c['fac']),(c['mouth'],c['now']),(c['spr'],c['stop'])))
