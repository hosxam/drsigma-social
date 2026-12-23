import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('firebreak','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;lp=lambda a,b,k:a+(b-a)*k
def slam(g=1.):t=T(.45);n=rng.standard_normal(len(t));return g*(np.sin(2*np.pi*(120*t-90*t*t))*np.exp(-t*15)+bp(n,150,1500)*np.exp(-t*24)*.9+bp(n,2500,9000)*np.exp(-t*70)*.6)
def crack(d=.12):t=T(d);n=rng.standard_normal(len(t));return bp(n,1200,9000)*np.exp(-t*55)+.5*bp(n,300,1200)*np.exp(-t*40)
def fuse(a,b,g=.12,pan=0.):
    """burning spark: fine hiss with random crackles"""
    d=b-a
    if d<.06:return
    n=int(d*sr);q=np.arange(n)/sr;e=np.minimum(1,np.minimum(q,d-q)*14);x=bp(rng.standard_normal(n),2600,9500)*(.55+.45*np.abs(np.sin(2*np.pi*11*q+np.sin(q*37))));add(a,x*e,g,pan)
    for i in range(int(d*17)):add(a+rng.uniform(0,d),crack(.05),g*rng.uniform(.8,2.6),float(np.clip(pan+rng.uniform(-.3,.3),-.9,.9)))
def ice():t=T(.5);n=rng.standard_normal(len(t));return bp(n,3000,11000)*np.exp(-t*30)*.8+bp(n,900,2600)*np.exp(-t*18)*.5+np.sin(2*np.pi*(260*t-120*t*t))*np.exp(-t*22)*.5
def sizz(d=.9):t=T(d);return bp(rng.standard_normal(len(t)),1800,8000)*np.exp(-t*5.5)*np.minimum(1,t*60)
def paper(d=.25):t=T(d);n=rng.standard_normal(len(t));return bp(n,1800,8500)*np.exp(-t*13)*(1+.7*np.sign(np.sin(2*np.pi*43*t)))*.5
def tick():t=T(.03);return bp(rng.standard_normal(len(t)),2200,5200)*np.exp(-t*170)
def off():t=T(.12);return bp(rng.standard_normal(len(t)),500,2400)*np.exp(-t*45)+np.sin(2*np.pi*(190*t-500*t*t))*np.exp(-t*35)*.6
def roomt(a,b,g=.035):
    d=b-a;n=int(d*sr);q=np.arange(n)/sr;e=np.minimum(1,np.minimum(q,d-q)*6);add(a,bp(rng.standard_normal(n),180,800)*e,g)
    for i in range(int(d*2.2)):add(a+rng.uniform(0,d),paper(.12) if rng.random()<.5 else tick(),g*4*rng.uniform(.4,1),rng.uniform(-.8,.8))
for k in F.CUTS:cut(c[k])
for a,b in((0,c['her']),(c['nos'],c['think']),(c['boy'],c['if_']),(c['take'],c['fast']),(c['with_'],D)):roomt(a,b)
# hook
fuse(0,.5,.30);add(.06,whoosh(.45,400,6000),.7);add(.06,crack(),.6);add(.50,rev(slam(1.2),.6,.3),.95);add(.50,rev(ice(),.5,.4),.9);add(.55,sizz(1.),.35)
add(c['she']+.2,breath(.8),.08);add(c['novax'],thud(),.4);add(c['why']+.05,thud(),.35);add(c['why']+.5,breath(.6),.10)
# shield that will not hold
a=c['her'];add(a+.15,rev(ice(),.4,.3),.35,-.5);add(a+.2,rev(ice(),.4,.3),.35,.5);add(a+.45,ice(),.5)
for i in range(9):add(a+.8+i*.085,crack(.05),.22+.02*i,rng.uniform(-.3,.3))
add(c['weak'],rev(crack(.2),.4,.3),.7);add(c['weak']+.02,shimmer(.4),.14);add(c['weak']+.05,off(),.6)
add(c['forh'],whoosh(.3,300,2600),.4);add(c['forh']+.2,rev(ting((1450,2300))*.5,.3,.2),.12);add(c['forh']+.2,thud(),.5);add(c['isnt'],rev(slam(1.),.4,.3),.7)
for r in range(8):add(c['nos']+.05+r*.05,ice(),.22,-.6+.17*r)
add(c['shield']-.05,off(),.6);add(c['shield']-.05,thud(),.5)
# macro spark, then the hops
add(c['think'],whoosh(.5,300,5000),.5);fuse(c['think'],c['jump'],.26)
h=(c['jump']+.40,c['p1']+.31,c['p2']+.32);fuse(c['jump'],c['out0'],.14)
for i,t in enumerate(h):add(t-.34,whoosh(.32,500,5200),.42,-.2+.2*i);add(t,thud(),.55);add(t,crack(),.55)
add(c['out0']+.1,sizz(1.),.55);add(c['out0']+.1,off(),.4)
# the boy
b=c['boy'];add(b+.12,crack(),.7);add(b+.14,thud(),.4);fuse(b+.12,c['out'],.12)
for t,p in((c['leftw']+.05,-.6),(c['rightw']+.05,.6),(c['behind']+.42,0)):add(t-.36,whoosh(.34,500,5000),.42,p);add(t,rev(ice(),.5,.4),.75,p);add(t,slam(.6),.5,p)
for k,p in(('im1',-.4),('im2',.4),('im3',0)):add(c[k],snap(),.8,p);add(c[k],thud(),.5,p)
for d,p in((.42,-.7),(.80,.7)):add(c['now']+d-.2,whoosh(.2,700,5000),.28,p);add(c['now']+d,ice(),.42,p)
add(c['out'],rev(sizz(1.1),.4,.3),.65);add(c['out'],off(),.4);add(c['rows'],whoosh(.45,250,2600),.35)
for j in range(3):add(c['rows']+.43+j*.17,snap(),.8);add(c['rows']+.43+j*.17,thud(),.5)
def cardx(t0,t1):
    add(t0+.05,paper(.16),.45);add(t0+.05,thud(),.4)
    for d in(0,.16):add(t1+d-.04,whoosh(.16,900,6000),.5);add(t1+.05+d,snap(),1.);add(t1+.05+d,slam(.6),.55)
cardx(c['genes'],c['no'])
# if it had touched her
f=c['touch'];fuse(c['if_'],c['exp'],.22,-.4);add(c['if_'],whoosh(f-c['if_'],250,5200),.6,-.3);add(f+.02,rev(slam(.9),.7,.4),.7);add(f+.5,breath(.6),.10)
add(c['doc'],thud(),.35);add(c['same'],paper(.2),.5);add(c['same']+.1,snap(),.8);add(c['exp']+.4,breath(.7),.07)
# shields go off, the spark runs
for j in range(8):add(c['take']+.25+j*.13,off(),.62,(-.4,.3,-.2,-.6,-.2,.6,-.2,0)[j])
t0=c['runs']+.02;fuse(t0-.4,c['fast'],.22)
for j in range(6):add(t0+j*.185,whoosh(.17,600,5500),.42,-.2);add(t0+(j+1)*.185,crack(),.62);add(t0+(j+1)*.185,thud(),.42+.06*j)
# the wall fills
last=0
for t in np.arange(c['fast'],c['n95']+.05,1/60):
    n=F.litn(t)
    if n>last:
        i=(F.FIRST80+F.NEXT15)[n-1];g=.40 if n<=80 else .62;add(t,tick(),g,-.6+.13*(i%10));add(t,snap(),g*.55,-.6+.13*(i%10));last=n
for k in('n80','n95'):add(c[k],rev(slam(.9),.5,.3),.6);add(c[k],ice(),.45)
for i in range(26):
    t=lp(c['fast']+.5,c['with_']-.1,(i/26)**.75);add(t,ice(),.16,rng.uniform(-.7,.7));add(t,crack(.05),.24,rng.uniform(-.7,.7))
cardx(c['dont'],c['fire'])
# vaccines
a=c['with_'];tb=c['vax']-.02;add(a,whoosh(.25,300,3000),.45);add(a+.2,thud(),.6);add(tb,rev(slam(1.),.7,.4),.8);add(tb,whoosh(.6,400,7000),.55)
for s in F.pl.IMM:
    d=np.hypot(F.C0[s][0]-F.C0[5,3][0],F.C0[s][1]-F.C0[5,3][1])/430;add(tb+d,ice(),.13,float(np.clip((F.C0[s][0]-150)/140,-.8,.8)))
add(c['doesnt']+.14,paper(.4),.75);add(c['doesnt']+.12,whoosh(.45,900,5000),.16)
add(c['near'],whoosh(.5,250,2600),.3)
for i in range(9):add(c['near']+.1+i*.15,snap(),.35,-.6+.15*i);add(c['near']+.1+i*.15,ice(),.10,-.6+.15*i)
add(c['guard']-.1,whoosh(.5,300,4000),.4);add(c['guard']+.3,rev(ice(),.7,.5),.55);add(c['guard']+.3,thud(),.5);add(c['guard']+.8,whoosh(.7,250,3000),.42);fuse(c['guard']+1.2,D-.01,.20);add(c['guard']+1.25,crack(),.5)
M='/home/claude/px/vid/firebreak/';done(M+'mix.wav',())
subprocess.run(['ffmpeg','-v','error','-y','-i',M+'mix.wav','-af','aresample=192000,alimiter=limit=0.72:attack=2:release=60:level=false,aresample=48000','-ar','48000',M+'m2.wav'],check=True);import os;os.replace(M+'m2.wav',M+'mix.wav')
