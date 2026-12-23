import sys,math;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('dinnerlid','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;LOOP=F.LOOP
for k in F.CUT:cut(c[k])
cut(LOOP)
nz=lambda d:rng.standard_normal(int(d*sr))
def puff(t,d=.3,g=.3,p=0.,l=600,h=4200):add(t,bp(nz(d),l,h)*np.hanning(int(d*sr)),g,p)
def tick(t,g=.35,p=.4):add(t,key(),g,p);add(t+.006,snap(),g*.5,p)
def spin(a,b,g=.4):
    n=int((b-a)*24)
    for i in range(n):tick(a+(b-a)*i/n,g*(.6+.4*rng.random()),.3)
    add(a,whoosh(b-a+.15,300,3200),.38)
def fall(t,d=.5,g=.45):add(t,whoosh(d,180,1800,0),g);add(t+d*.8,thud(),g*.9)
def lift(t,d=.35,g=.3):add(t,whoosh(d,500,4200),g)
# breakfast, the clock runs, the lid falls
puff(0.,.16,.6);add(.05,snap(),.6);spin(0.,.34,.35);add(.33,thud(),.35);[tick(t,.18) for t in np.arange(.7,c['by']-.2,.5)]
[puff(t,.4,.05,-.3,2500,7000) for t in(.5,1.1)];spin(c['by']-.16,c['one']-.03,.45);fall(c['sunk']-.02,.44,.7);add(c['what']+.1,whoosh(1.0,150,1400),.25)
spin(c['used'],c['where']-.05,.38);[puff(c['used']+i/4.2,.07,.22,-.3,900,5000) for i in range(3)]
# along the nerve
add(c['where']+.35,whoosh(.85,250,2600),.40);[add(c['where']+.1+j*.21,bp(nz(.05),2200,8000)*np.exp(-np.arange(int(.05*sr))/sr*70),.18,.2) for j in range(6)]
add(c['touch']-.22,whoosh(.28,600,3600),.28);add(c['touch']+.06,snap(),.5)
def pop(t,p=0.,g=.3):add(t,drop(420+rng.random()*160),g*.55,p);add(t,key(),g,p)
def clap(t,p=0.,g=.4):puff(t-.01,.07,g*.8,p,500,3500);add(t+.01,snap(),g,p)
pop(c['throws'],0,.5);add(c['throws']+.05,whoosh(1.9,250,1500),.22);clap(c['catches']-.12,0,.85);add(c['catches']-.10,thud(),.5)
def volley(v):
    t0,ca,mi=v
    for i in tuple(ca)+tuple(mi):
        d=t0+.035*((i*3)%7);p=(F.HD[i][0]-150)/160;pop(d,p,.16)
        if i in ca:clap(d+.42,p,.26)
        else:puff(d+.5,.35,.07,p,300,1500)
    if len(ca)>=4:add(t0+.52,thud(),.55);puff(t0+.5,.5,.18,0,120,700)
for V in(F.ALLB,F.HERS,F.HB_,F.LATE):[volley(v) for v in V]
lift(c['rows']+.5,.3,.2)
# her own antibodies
for i,t0,s in F.YS:puff(t0,.6,.14,.4*s,400,2400);add(t0+.60,snap(),.6,.3*s);add(t0+.60,thud(),.3,.3*s)
for j in range(4):
    t=c['destr']+.02+.27*j
    for q in range(16):add(t+q*.042+rng.random()*.02,key(),.20*(1-q/20),rng.uniform(-.5,.5))
    puff(t,.7,.20,rng.uniform(-.3,.3),250,1700)
add(c['many']+.05,rev(thud(),.7,.5),.45)
lift(c['goes']+.10,.36,.38);add(c['never']+.02,snap(),.4)
for v in F.LATE[:2]:t=v[0]+.50;add(t,drop(260),.22);add(t+.42,thud(),.55)
fall(c['comes']+.30,.46,.7)
puff(c['rests']+.05,.8,.22,0,250,1200);[add(c['rests']+.1+j*.07,drop(300+20*j),.05,rng.uniform(-.5,.5)) for j in range(9)]
lift(c['lifts']+.12,.45,.42);add(c['mg']-.02,thud(),.5)
add(c['isnt']+.02,snap(),.55)
for d in(0,.16):add(c['tired']+d,whoosh(.16,900,6000),.45);add(c['tired']+.05+d,snap(),.8)
add(c['pupils']+.12,whoosh(.3,900,4500),.28);add(c['pupils']+.4,snap(),.6);add(c['pupils']+.43,key(),.5)
for j in range(9):add(c['nerve']+.08+j*.155,bp(nz(.06),2200,8000)*np.exp(-np.arange(int(.06*sr))/sr*60),.24,-.4+.1*j)
# ice
z=c['ice'];puff(z,.36,.35,-.4);
for j in range(9):add(z+.24+j*.022+rng.random()*.02,bp(nz(.03),2600,9000)*np.exp(-np.arange(int(.03*sr))/sr*140),.5,-.3)
add(z+.33,thud(),.35);[tick(t,.20,.3) for t in np.arange(z+.5,c['iflift']-.05,.16)];puff(z+.4,1.4,.05,-.3,4000,9000);puff(c['iflift']-.03,.34,.35,-.4);lift(c['iflift']+.22,.42,.45);add(c['clue'],snap(),.4)
add(c['test']+.12,whoosh(.33,500,3400),.30);[add(c['test']+.3+j*.15,drop(420+rng.random()*300),.05,-.4) for j in range(9)];puff(c['neg'],.18,.4,.1,900,6000);add(c['neg']+.16,thud(),.45);puff(c['rule'],.2,.28,.2,1500,6000)
add(c['weak']+.12,drop(180),.35);add(c['weak']+.36,thud(),.45);add(c['weak']+.45,drop(150),.2);puff(c['breath'],.30,.40,0,500,2600);puff(c['breath']+.36,.24,.28,0,300,1500);puff(c['breath']+.62,.22,.35,0,500,2600)
add(c['hosp']+.22,servo(.5),.10);puff(c['hosp']+.25,.6,.30,0,300,2400);add(c['hosp']+.78,thud(),.5)
[tick(t,.2) for t in np.arange(c['tom']+.2,c['ask']-.1,.5)];spin(c['ask'],c['ask']+.42,.45);fall(c['ask']+.40,.34,.65);spin(LOOP,D-.04,.42)
done('/home/claude/px/vid/dinnerlid/mix.wav',((c['dont'],c['lifts']),(c['nerve'],c['ice'])))
