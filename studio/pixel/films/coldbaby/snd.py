import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('coldbaby','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;lp=lambda a,b,k:a+(b-a)*k;W1=lambda q=.6:float(rng.uniform(-q,q))
def slam(g=1.):t=T(.4);n=rng.standard_normal(len(t));return g*(np.sin(2*np.pi*(120*t-90*t*t))*np.exp(-t*16)+bp(n,150,1500)*np.exp(-t*26)*.8)
def paper(d=.25):t=T(d);n=rng.standard_normal(len(t));return bp(n,1800,8500)*np.exp(-t*13)*(1+.7*np.sign(np.sin(2*np.pi*43*t)))*.5
def tk():t=T(.03);return bp(rng.standard_normal(len(t)),2200,5200)*np.exp(-t*170)
def cloth(d=.3):t=T(d);return bp(rng.standard_normal(len(t)),350,2600)*np.sin(np.pi*t/d)**2
def squelch(d=.3):t=T(d);n=rng.standard_normal(len(t));return bp(n,180,900)*np.exp(-t*9)*(.6+.4*np.sin(2*np.pi*(24*t-18*t*t)))+np.sin(2*np.pi*(260*t-330*t*t))*np.exp(-t*16)*.4
def bub():t=T(.07);f=float(rng.uniform(500,1000));return np.sin(2*np.pi*(f*t+3500*t*t))*np.exp(-t*45)*np.minimum(1,t*600)
def plip():return drop(float(rng.uniform(420,760)))
def step():                             # rubber sole on a hospital floor
    t=T(.12);n=rng.standard_normal(len(t));return np.sin(2*np.pi*(130*t-200*t*t))*np.exp(-t*38)+bp(n,500,2600)*np.exp(-t*60)*.7
def water(a,b,g=.05,l=300,h=1600,wob=2.2):
    d=b-a;n=int(d*sr);q=np.arange(n)/sr;e=np.minimum(1,np.minimum(q,d-q)*6);add(a,bp(rng.standard_normal(n),l,h)*e*(.65+.35*np.sin(2*np.pi*wob*q+1.5*np.sin(q*5))),g)
def wah(d=.62,f0=470,g=1.):             # a cry: rough pulse train through a small open mouth, no tune
    t=T(d);u=t/d;f=f0*(1+.22*np.sin(np.pi*u)-.12*u)+12*np.sin(2*np.pi*27*t)+9*np.convolve(rng.standard_normal(len(t)),np.ones(900)/900,'same')*30;ph=np.cumsum(f)/sr;s=2*(ph%1)-1;s=s*(1+.45*rng.standard_normal(len(t)))+.25*rng.standard_normal(len(t));q=bp(s,850,1500)+bp(s,2400,3600)*.6+bp(s,350,650)*.5
    return g*q*np.minimum(1,t*26)*np.minimum(1,(d-t)*12)
def scream(d=.7):return wah(d,380)
def rush(a,b,n,g=.5):
    for i in range(n):t=lp(a,b,(i+.5*rng.random())/n);add(t,step(),g*rng.uniform(.6,1.1),W1(.8))
def bed(a,b,l,h,g):t=T(b-a);add(a,bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t*4,(b-a-t)*4)),g)
for k in F.CUTS:cut(c[k])
# hook
rush(0,1.05,15,.62);add(.02,whoosh(.35,300,2600),.45);add(.20,snap(),.8);add(.20,tk(),.8);add(.95,cloth(.3),.3)
for t0 in(1.5,2.7):add(t0,breath(.8),.10)
rush(c['why'],c['yes'],19,.72);add(c['why']+.3,cloth(.8),.4);add(c['why'],whoosh(.5,300,3200),.35)
# yesterday and today
add(c['yes']+.1,cloth(.4),.45);add(c['yes']+.25,wah(.22,430),.13)
for i in range(6):add(c['hung']+.06+.115*i,squelch(.09),.34);add(c['hung']+.10+.115*i,bub(),.22,.2)
add(c['tod']+.25,squelch(.12),.24);add(c['suck']+.3,plip(),.30);add(c['tod']+.7,breath(.6,0),.13)
add(c['arms']+.2,cloth(.5),.6);add(c['arms']+.72,thud(),.5);add(c['cool'],hiss(.9),.05);add(c['cool']+.1,shimmer(.8),.05)
# blood
add(c['go']-.2,whoosh(.6,200,5000),.6);water(c['go'],c['old'],.06,180,1100,1.6)
for g in range(5):
    t0=c['bact']+(g+.62)/4.1*(c['old']-c['bact']-.15)-.2
    for j in range(min(2**g,9)):add(t0+.012*j,[squelch(.12),bub()][j%2],.42/(1+.25*g),W1())
# older child
bed(c['old'],c['but'],120,900,.12);add(c['old']+.05,whoosh(.5,150,2200),.5)
for i in range(8):add(c['old']+.1+.06*i,thud(),.20,W1())
for i in range(12):add(c['old']+.6+.13*i,squelch(.12),.22,W1())
add(c['scr'],scream(.80),.62)
# newborn
water(c['but'],c['inst'],.05,180,1000,1.4)
for i in range(4):add(c['but']+.3+.12*i,plip(),.26,W1())
bed(c['inst'],c['warm'],900,3200,.018);add(c['inst']+.2,breath(.8),.15);add(c['fade'],whoosh(.75,120,1800,0),.45)
# gauges sink
def sink(a,b,n=7):
    for i in range(n):add(lp(a,b,i/n),tk(),.45-.03*i)
    add(b-.05,thud(),.45)
sink(c['warm']+.15,c['warm']+.95);add(c['warm']+.1,whoosh(.8,200,1800,0),.3);sink(c['sug']+.1,c['sug']+1.05);add(c['sug'],squelch(.25),.35);water(c['sug'],c['bre'],.05,200,1200,2.)
for i in range(7):add(c['sug']+.2+.13*i,plip(),.16,W1())
add(c['bre'],breath(.42),.42);add(c['bre']+.45,breath(.38,0),.34);add(c['bre']+.86,breath(.3),.2);sink(c['bre']+.5,c['paus']+.2,7)
# thermometer
add(c['some']+.02,cloth(.35),.5);add(c['some']+.35,beep(1500,.06),.16);add(c['some']+.47,beep(1500,.06),.16);add(c['relx']+.05,cloth(.45),.45);add(c['relx']+.1,paper(.16),.5);add(c['relx']+.14,thud(),.4)
def xx(t0):
    for z in(0,.16):add(t0+z-.04,whoosh(.16,900,6000),.5);add(t0+z+.05,snap(),1.);add(t0+z+.05,slam(.6),.6)
xx(c['dont']+.02)
for i in range(10):add(c['few']+.12+.035*i,thud(),.24,(-.5,.5)[i%2])
add(c['ten']+.35,whoosh(.45,200,2400),.35);add(c['ten']+.6,snap(),.4)
add(c['bel']+.1,whoosh(.5,250,2800,0),.45);add(c['bel']+.62,slam(.6),.5);add(c['abv']+.02,whoosh(.4,300,4200),.5);add(c['abv']+.42,slam(.6),.6)
for i in range(6):add(c['bel']+.12+.08*i,tk(),.3);add(c['abv']+.04+.06*i,tk(),.3)
# together
add(c['all']+.1,servo(.32),.14);add(c['all']+.42,thud(),.5);add(c['w2']-.03,snap(),.7);bed(c['w2'],c['cul'],160,700,.10)
def climb(a,b,n=7):
    for i in range(n):add(lp(a,b,i/n),tk(),.25+.04*i)
climb(c['w2']+.1,c['chk']);add(c['chk'],squelch(.25),.4);water(c['chk'],c['cul'],.05,250,1500,2.2);climb(c['fix'],c['fix']+.4)
for i in range(12):add(c['fix']-.02+.035*i,plip(),.20,W1())
add(c['cul']+.12,thud(),.45);water(c['cul']+.2,c['anti'],.12,350,2100,6.)
for i in range(6):add(c['cul']+.25+.12*i,bub(),.30,-.2)
add(c['anti']-.05,snap(),.6);add(c['anti'],cloth(.3),.4);add(c['anti']+.28,thud(),.35);add(c['anti']+.40,tk(),.8)
for i in range(3):add(c['anti']+.68+.3125*i,rev(plip(),.4,.4),.42,.3)
add(c['wait']+.02,paper(.16),.5);water(c['wait'],c['if_'],.06,250,1600,3.);xx(c['wait']+.36)
for i in range(18):add(c['wait']+.18+.05*i,bub(),.26,W1())
# home, hospital
add(c['if_']+.05,cloth(.5),.35);add(c['if_']+.8,breath(.8),.12);add(c['good'],paper(.16),.5);add(c['good']+.04,thud(),.35);xx(c['good']+.62)
add(c['take']+.05,servo(.5),.07);add(c['take'],cloth(.7),.35)
for i in range(4):add(c['take']+.08+.235*i,step(),.5,(-.2,.2)[i%2])
# the cry, then quiet
add(c['cry']+.02,wah(.72,480),.62);add(c['cry']+.78,breath(.16),.3);add(c['cry']+.94,wah(.72,500),.55);climb(c['cry'],c['cry']+.9,9);add(c['cry']+.9,rev(breath(.8,0),.3,.3),.25)
add(c['lis'],whoosh(.6,150,1600,0),.35);add(c['lis']+.5,breath(.9),.13);rush(F.LOOP+.05,D,5,.40)
M='/home/claude/px/vid/coldbaby/';done(M+'mix.wav',((c['go'],c['old']),(c['but'],c['inst']),(c['wait'],c['if_'])))
subprocess.run(['ffmpeg','-v','error','-y','-i',M+'mix.wav','-af','aresample=192000,alimiter=limit=0.72:attack=2:release=60:level=false,aresample=48000','-ar','48000',M+'m2.wav'],check=True);import os;os.replace(M+'m2.wav',M+'mix.wav')
