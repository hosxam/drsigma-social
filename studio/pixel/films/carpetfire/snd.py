import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('carpetfire','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;LOOP=F.LOOP;U=rng.uniform
for k in('hard','why','peel','sheet','like','top','but','match','last','says','morn','gas','blk','call','notaf','out','warn','dia','may','small','huge','bel'):cut(c[k])
nzz=lambda d:rng.standard_normal(int(d*sr))
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def bed(a,b,l,h,g,f=.6):
    d=b-a;x=bp(nzz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*5,(d-k)*5))*(.75+.25*np.sin(2*np.pi*f*k)),g)
def cloth(t,d=.3,g=.3,p=0.):add(t,bp(nzz(d),600,4200)*np.hanning(int(d*sr)),g,p)
def metal(t,g=.5,p=0.):
    """bed rail knock: short, inharmonic, dry"""
    k=T(.16);f=U(.94,1.06);x=sum(a*np.sin(2*np.pi*q*f*k) for q,a in((610,.5),(1370,.35),(2230,.25),(3710,.15)))*np.exp(-k*42)+bp(nzz(.16),1500,6000)*np.exp(-k*80)*.6;add(t,x,g,p)
def rattle(a,b,n,g=.4):
    for i in range(n):metal(a+(b-a)*(i+U())/n,g*U(.5,1.1)*(1-.5*i/n),U(-.5,.5))
def gasp(t,d=.36,g=.24,p=0.):add(t,breath(d),g,p)
def crack(a,b,rate,g=.3):
    """embers: sparse soft ticks over a low breath"""
    for i in range(int((b-a)*rate)):add(U(a,b-.05),nz(.03,900,5200,U(110,230)),g*U(.3,1.),U(-.6,.6))
def fire(a,b,g=.3,rate=16):bed(a,b,70,330,g,.5);bed(a,b,400,1500,g*.28,.8);crack(a,b,rate,.34)
def squish(t,g=.3,p=0.):n=int(.2*sr);add(t,bp(nzz(.2),180,1100)*np.exp(-np.arange(n)/sr*16),g,p);add(t+.02,drop(230),g*.3,p)
def peel(t,d,l,h,g):k=T(d);add(t,bp(nzz(d),l,h)*np.sin(np.pi*k/d)**.6*(.55+.45*np.sign(np.sin(2*np.pi*46*k+2*np.sin(9*k)))),g)
def spark(t,g=.2,p=0.):add(t,nz(.05,2400,8000,90),g,p)
def crossed(x):
    for d in(0,.16):add(x+d-.02,whoosh(.14,900,6000),.42);add(x+.05+d,snap(),.8)
def ward(a,b):bed(a,b,120,420,.06,.3)
# hook
ward(0,c['peel']);cloth(.04,.24,.3,.3);add(.27,rev(nz(.06,300,1600,60),.2,.2),.9);add(.28,rev(thud(),.4,.4),1.25);rattle(.29,1.05,13,.8);cloth(.28,.45,.65);gasp(.33,.42,.62,.2);add(.27,whoosh(.35,400,4200),.45);rattle(1.05,1.8,9,.5);gasp(1.05,.5,.42,.3);add(1.5,thud(),.4)
cloth(c['hard']+.1,.3,.2);add(c['hard']+.35,whoosh(.5,200,1400),.14)
gasp(c['why']+.03,.6,.62);gasp(c['why']+.72,.5,.55);rattle(c['why']+.05,c['peel']-.05,16,.55);cloth(c['why']+.1,.6,.35)
# layers
peel(c['peel']+.25,c['skin']-c['peel']-.3,500,3400,.34);add(c['skin'],rev(thud(),.2,.2),.5);add(c['fat']+.02,snap(),.5);squish(c['fat']+.05,.35);k=c['thin']-c['und'];peel(c['und'],k,240,1500,.42);squish(c['und']+.4,.4);add(c['thin'],rev(nz(.08,1200,5200,60),.3,.3),.7);add(c['thin']+.05,whoosh(.6,1000,6500),.14);peel(c['wrap'],.72,1500,6200,.22);add(c['wrap']+.78,thud(),.45);squish(c['mus'],.3)
# fire on the sheet
bed(c['sheet'],c['fire'],90,360,.22);add(c['fire'],whoosh(.7,90,1500),.75);fire(c['fire'],c['like'],.42,16)
for i in range(12):add(c['bac']+.05+i*.075,drop(260+i*22),.13,U(-.4,.4))
add(c['race'],whoosh(.75,180,3200),.6)
for i in range(18):add(c['race']+.04+i*.042,nz(.04,500,2400,90),.26,-.5+i*.055)
fire(c['like'],c['top'],.60,26);add(c['like'],whoosh(1.3,80,1300),.55);cloth(c['like']+.4,.5,.12)
ward(c['top'],c['but']);add(c['fine'],nz(.08,180,900,45),.35)
fire(c['but'],c['match'],.46,14);add(c['but'],whoosh(.8,120,1300),.4)
for i in range(7):
    if c['ves']+i*.2<c['clot']+.3:add(c['ves']+i*.2,thud(),.42*(1-.09*i))
for i in range(6):squish(c['clot']-.1+i*.09,.32,U(-.3,.3))
add(c['nob'],rev(thud(),.4,.4),.85);bed(c['nob']+.05,c['die'],60,200,.3);peel(c['die'],1.1,140,800,.36);add(c['die']+.05,whoosh(1.0,80,1300),.4)
for i in range(16):spark(c['nrv']+.02+i*.105,.30*U(.6,1.2),U(-.6,.6))
fire(c['match'],c['says'],.40,12);[spark(c['match']+i*.12,.22*U(.6,1.2),U(-.5,.5)) for i in range(17)];add(c['match'],nz(.12,200,900,30),.4);add(c['last']+.2,whoosh(1.1,120,1500),.3);add(c['know']+.25,rev(thud(),.3,.3),.5)
# the card and the pen
ward(c['says'],c['morn']);k=T(1.15);add(c['says']+.35,bp(nzz(1.15),2200,7200)*(.5+.5*np.sin(2*np.pi*7*k))*np.minimum(1,np.minimum(k,1.15-k)*9),.24,.1);add(c['says']+1.5,key(),.5)
for q in('card','abx','look'):add(c[q],nz(.10,700,3600,40),.55);add(c[q]+.03,thud(),.35)
fire(c['abx']+.3,c['morn'],.34,14);crossed(c['morn']-.62)
bed(c['morn'],c['gas'],200,900,.08);add(c['morn']-.05,whoosh(.6,300,2600),.3)
for i in range(6):add(c['bl']-.2+i*.10,rev(drop(300+40*i),.2,.2),.32,U(-.3,.3))
fire(c['gas'],c['blk'],.34,10)
for i in range(18):add(c['gas']+.02+i*.055,nz(.03,1400,6000,150),.42*U(.5,1.1),U(-.5,.5))
for i in range(7):add(c['gas']+.05+i*.13,drop(420+U(0,300)),.12,U(-.5,.5))
for i in range(4):add(c['blk']+.02+i*.13,rev(nz(.1,90,500,30),.3,.3),.6,U(-.3,.3))
# phone, corridor
cloth(c['call']+.02,.22,.4);add(c['call']+.2,thud(),.35)
for t in np.arange(c['call']+.22,c['notaf']-.2,.42):k=T(.26);add(t,bp(np.sign(np.sin(2*np.pi*148*k)),120,900)*np.minimum(1,np.minimum(k,.26-k)*40),.13)
for i,t in enumerate(np.arange(c['notaf'],c['out']-.05,.154)):add(t,thud(),.55,(-.3,.2)[i%2]);add(t+.012,snap(),.36,(-.3,.2)[i%2])
bed(c['notaf'],c['out'],140,700,.26,3.1);rattle(c['notaf'],c['out'],20,.16);crossed(c['notaf']+.35)
for i in(0,1):cloth(c['fluid']+.1+i*.45,.2,.35);metal(c['fluid']+.32+i*.45,.4);add(c['fluid']+.36+i*.45,nz(.16,200,1200,18),.4)
for i in range(8):add(c['fluid']+.8+i*.12,drop(520),.10,.2)
add(c['way']+.45,rev(whoosh(.6,120,1600),.4,.4),.5);add(c['way']+.45,rev(thud(),.4,.4),.7)
# out it comes
bed(c['out'],c['warn'],150,520,.10,.3);fire(c['out'],c['come']+.1,.22,8);k=T(.6);add(c['out']+.15,bp(nzz(.6),2400,7000)*np.minimum(1,np.minimum(k,.6-k)*12),.18);peel(c['come']-.1,.6,250,2200,.5);add(c['come']+.45,rev(whoosh(.4,1000,7000),.4,.4),.24);add(c['come']+.5,rev(thud(),.3,.3),.5)
# the quiet leg
ward(c['warn'],c['small']);add(c['warn']+.03,rev(thud(),.4,.4),.7);add(c['dia']+.35,nz(.08,180,900,45),.55);add(c['numb'],nz(.05,300,1400,60),.3);add(c['numb']+.25,nz(.08,180,900,45),.55);add(c['may'],nz(.08,180,900,45),.5);fire(c['dia'],c['may'],.26,9);gasp(c['may']+.35,.8,.10)
# end
ward(c['small'],D);add(c['small']+.05,nz(.08,180,900,45),.4);gasp(c['huge']+.02,.6,.62);rattle(c['huge'],c['bel']-.05,13,.6);cloth(c['huge']+.05,.5,.35);add(c['huge'],rev(thud(),.4,.4),.9);cloth(c['bel']+.1,.3,.25,.3);add(c['bel']+.05,rev(thud(),.4,.3),.5)
done('/home/claude/px/vid/carpetfire/mix.wav',((c['sheet'],c['like']),(c['but'],c['match']),(c['last'],c['says']),(c['gas'],c['blk'])))
