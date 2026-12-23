import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('tubebug','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;lp=lambda a,b,k:a+(b-a)*k
def slam(g=1.):t=T(.45);n=rng.standard_normal(len(t));return g*(np.sin(2*np.pi*(120*t-90*t*t))*np.exp(-t*15)+bp(n,150,1500)*np.exp(-t*24)*.9+bp(n,2500,9000)*np.exp(-t*70)*.6)
def paper(d=.25):t=T(d);n=rng.standard_normal(len(t));return bp(n,1800,8500)*np.exp(-t*13)*(1+.7*np.sign(np.sin(2*np.pi*43*t)))*.5
def tick():t=T(.03);return bp(rng.standard_normal(len(t)),2200,5200)*np.exp(-t*170)
def cloth(d=.3):t=T(d);return bp(rng.standard_normal(len(t)),350,2600)*np.sin(np.pi*t/d)**2
def scrape():t=T(.28);return bp(rng.standard_normal(len(t)),700,2400)*(.6+.4*np.sign(np.sin(2*np.pi*61*t)))*np.sin(np.pi*t/.28)
def squelch(d=.35):t=T(d);n=rng.standard_normal(len(t));return bp(n,180,900)*np.exp(-t*9)*(.6+.4*np.sin(2*np.pi*(24*t-18*t*t)))+np.sin(2*np.pi*(260*t-330*t*t))*np.exp(-t*16)*.4
def plip():return drop(float(rng.uniform(420,760)))
def spark_():t=T(.4);n=rng.standard_normal(len(t));return bp(n,3000,10000)*np.exp(-t*13)*(.5+.5*np.sign(np.sin(2*np.pi*70*t)))
def water(a,b,g=.05,l=300,h=1600,wob=2.2):
    d=b-a;n=int(d*sr);q=np.arange(n)/sr;e=np.minimum(1,np.minimum(q,d-q)*6);add(a,bp(rng.standard_normal(n),l,h)*e*(.65+.35*np.sin(2*np.pi*wob*q+1.5*np.sin(q*5))),g)
def roomt(a,b,g=.032):
    d=b-a;n=int(d*sr);q=np.arange(n)/sr;e=np.minimum(1,np.minimum(q,d-q)*6);add(a,bp(rng.standard_normal(n),180,800)*e,g)
    for i in range(int(d*2.4)):add(a+rng.uniform(0,d),[paper(.12),tick(),scrape()][int(rng.integers(3))],g*3.4*rng.uniform(.4,1),float(rng.uniform(-.8,.8)))
for k in F.CUTS:cut(c[k])
roomt(0,c['every']);roomt(c['end'],D);water(c['every'],c['look'],.03);water(c['look'],c['few'],.085,250,1900,3.);water(c['stick'],c['if_'],.05);water(c['if_'],c['out'],.035);water(c['until'],c['hosp'],.025)
# half the class folds over, the line lights up
for i in range(6):add(.01+.022*i,cloth(.24),.55,-.6+.24*i)
add(.02,thud(),.6);add(.05,scrape(),.30,.3);add(.12,rev(spark_(),.5,.4),.55);add(.14,whoosh(.38,350,5000),.6);add(.46,thud(),.5)
add(.9,breath(.6),.08);add(c['half']-.1,whoosh(.5,300,2600),.35)
for i in range(5):add(c['half']+.27+.05*i,snap(),.4,-.6+.3*i)
add(c['why']+.05,thud(),.4);add(c['why']+.4,breath(.8),.09);add(c['surg'],thud(),.45)
# fluid is made, cannot leave
for i in range(20):add(c['every']+.15+i*.118+rng.uniform(0,.05),plip(),.10+.05*rng.random(),float(rng.uniform(-.4,.4)))
add(c['his']+.05,rev(squelch(.6),.4,.3),.35)
for i in range(4):add(c['his']+.3+i*.2,thud(),.20+.04*i)
# last month: pages flip, the tube runs
add(c['last']+.12,paper(.2),.55);add(c['last']+.28,paper(.3),.55);add(c['got']+.1,whoosh(.9,350,3800),.35);add(c['thin'],thud(),.35);add(c['frm'],whoosh(1.2,300,4600),.55);add(c['belly']+.1,rev(squelch(.3),.4,.3),.4)
for i in range(3):add(c['belly']+.2+i*.13,plip(),.24)
# down the tube
add(c['look'],whoosh(1.3,250,5200),.75)
for i in range(12):add(c['look']+.1+i*.1,plip(),.12+.01*i,float(rng.uniform(-.8,.8)))
for j in range(6):add(c['germs']+.52+j*.14,rev(squelch(.2),.3,.25),.42,-.4+.16*j)
# theatre
def hum(a,b,g):d=b-a;n=int(d*sr);q=np.arange(n)/sr;add(a,bp(rng.standard_normal(n),90,260)*np.minimum(1,np.minimum(q,d-q)*8),g)
hum(c['few'],c['stick'],.09);add(c['few']+.1,cloth(.4),.35,-.3);add(c['few']+.7,cloth(.3),.25,.4)
for j in range(5):add(c['few']+.80+j*.16,snap(),.45,-.2+.1*j);add(c['few']+.80+j*.16,plip(),.12)
# stick, slime, antibiotics
for j in range(4):add(c['stick']+.05+.17*j,rev(squelch(.2),.3,.2),.45,-.3+.2*j)
for j in range(6):add(c['slime']+.1+j*.24,squelch(.5),.36+.02*j,float(rng.uniform(-.4,.4)))
for x,y,n,w,d in F.BEADS:
    t=c['anti']+.12+d
    if t<c['if_']-.05:add(t,snap(),.42,float(np.clip((x-150)/160,-.8,.8)));add(t,squelch(.12),.22,float(np.clip((x-150)/160,-.8,.8)))
# infected, blocked
for i in range(9):add(c['if_']+.2+i*.17,squelch(.15),.16+.015*i,float(rng.uniform(-.3,.3)))
add(c['if_']+.12,tick(),.5,.6);b=c['blocked'];add(b,rev(slam(.8),.4,.3),.7);add(b+.02,squelch(.4),.6);add(b+.25,plip(),.2);add(b+.55,plip(),.12);add(c['nowh']-.3,whoosh(.4,250,2200),.3)
# pressure
def strain(a,b,g):
    d=b-a;n=int(d*sr);q=np.arange(n)/sr;k=q/d;ph=np.cumsum(2*np.pi*(38+26*k))/sr;x=bp(np.sign(np.sin(ph))*.6+rng.standard_normal(n)*.5,90,700);add(a,x*k**1.3*np.minimum(1,(d-q)*30),g)
strain(c['press'],c['sudden'],.55)
for i in range(16):add(lp(c['but']+.1,c['sudden'],(i/16)**.8),plip(),.10+.008*i,float(rng.uniform(-.4,.4)))
for i in range(6):add(lp(c['press'],c['sudden'],i/6),thud(),.22+.05*i)
s=c['sudden'];add(s-.28,whoosh(.3,400,6500),.6);add(s,rev(slam(1.3),.8,.4),1.);add(s+.04,squelch(.5),.5);add(s+.3,thud(),.4);add(s+.55,thud(),.3)
# home
hum(c['out'],c['so'],.05);add(c['out']+.5,cloth(.4),.2);v_=c['vom'];add(v_-.05,cloth(.35),.6);add(v_+.05,breath(.3),.30)
for i in range(3):add(v_+.10+i*.17,rev(squelch(.22),.3,.25),.42);add(v_+.12+i*.17,thud(),.3)
for i in range(3):add(c['hurts']+.05+i*.40,thud(),.55);add(c['hurts']+.19+i*.40,thud(),.32)
add(c['quiet']+.4,cloth(.7),.35,.3);add(c['quiet']+.6,breath(1.1),.13);add(c['quiet']+1.1,thud(),.22)
def cardx(t0,t1):
    add(t0+.05,paper(.16),.45);add(t0+.05,thud(),.4)
    for d in(0,.16):add(t1+d-.04,whoosh(.16,900,6000),.5);add(t1+.05+d,snap(),1.);add(t1+.05+d,slam(.6),.55)
add(c['so']+.4,breath(.7),.08);cardx(c['isnt'],c['virus']+.02)
a=c['until'];add(a+.05,servo(c['tube']-a),.07);add(a+.05,whoosh(1.2,500,3000),.22)
for f in(.22,.50,.88):add(a+f*(c['tube']+.1-a),snap(),.7);add(a+f*(c['tube']+.1-a),thud(),.35)
# hospital
h=c['hosp'];add(h+.12,servo(.6),.13);add(h+.12,whoosh(.7,250,2600),.5);add(h+.75,thud(),.45)
for i in range(6):add(h+.15+i*.21,thud(),.24,-.2 if i%2 else .2)
cardx(c['nocl'],c['slot']+.1);add(c['nofev']+.08,snap(),.6);add(c['nofev']+.2,tick(),.7);add(c['nofev']+.5,cloth(.35),.4,-.4);add(c['clear'],thud(),.4)
# back in class
add(c['end']+.1,cloth(.3),.35)
for i in range(5):add(c['end']+.08+.05*i,snap(),.35,-.6+.3*i)
add(c['only'],whoosh(.5,300,4200),.55);add(c['only']+.08,rev(spark_(),.5,.4),.38);add(c['only']+.45,thud(),.5);add(c['shunt']+.3,whoosh(.85,250,2600),.38)
for i in range(5):add(D-.32+.03*i,cloth(.2),.28,-.5+.25*i)
M='/home/claude/px/vid/tubebug/';done(M+'mix.wav',((c['every'],c['look']),(c['look'],c['few']),(c['stick'],c['out'])))
subprocess.run(['ffmpeg','-v','error','-y','-i',M+'mix.wav','-af','aresample=192000,alimiter=limit=0.72:attack=2:release=60:level=false,aresample=48000','-ar','48000',M+'m2.wav'],check=True);import os;os.replace(M+'m2.wav',M+'mix.wav')
