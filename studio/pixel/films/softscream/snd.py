import sndlib as L;L.load('softscream','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;LOOP=D-.50
for k in('belly','relax','should','start','years','down','turn','beyond','scr2','press','so','time','hard','lact','huge','sb','irr','dont','ct','call','whis','bel'):cut(c[k])
cut(LOOP)
import scen
BT=scen.BT
nzz=lambda d:rng.standard_normal(int(d*sr))
def gasp(t,d=.36,g=.24,p=-.1):add(t,breath(d),g,p)
def cloth(t,d=.3,g=.3,p=0.):add(t,bp(nzz(d),600,4200)*np.hanning(int(d*sr)),g,p)
def squish(t,g=.3,p=0.):n=int(.22*sr);add(t,bp(nzz(.22),180,1100)*np.exp(-np.arange(n)/sr*16),g,p);add(t+.02,drop(230),g*.35,p)
def bub(t,g=.05,p=0.):add(t,drop(360+rng.random()*460),g,p)
def rush(a,b,g=.3,l=180,h=1500):
    d=b-a;x=bp(nzz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*5,(d-k)*6))*(.7+.3*np.sin(2*np.pi*1.7*k)),g)
def cry(t,g=.30):
    """a strained gasp through the teeth, no voice"""
    x=bp(nzz(.42),700,3600)*np.sin(np.pi*np.linspace(0,1,int(.42*sr)))**.7*(1+.5*np.sign(np.sin(2*np.pi*31*T(.42))));add(t,x*.7,g,-.1)
def pulse(a,b,g=.3,bip=0.):
    """her heart: never the same gap twice"""
    for t in BT[(BT>a)&(BT<b)]:
        add(t,thud(),g);add(t+.15,thud(),g*.5)
        if bip:add(t,beep(880,.05),bip,.4)
# hook
cloth(.06,.30,.6,-.2);add(.15,thud(),.7,-.1);add(.18,snap(),.6);cry(.24,.55);cry(.66,.38)
for i in range(12):add(.12+i*.018,key(),.45,-.5+i*.08)
squish(c['belly']+.22,.40,-.2);cloth(c['belly']+.2,.35,.3,-.2);squish(c['belly']+1.0,.36,-.2);cloth(c['belly']+.98,.3,.25)
gasp(c['relax']+.35,.7,.26,.3);add(c['relax']+.42,bp(nzz(.6),250,1200)*np.hanning(int(.6*sr)),.16,.3);cloth(c['relax']+.4,.35,.35,.3);pulse(c['relax'],c['should'],.0,.05)
cry(c['should']+.05,.40);cry(c['should']+.42,.3)
# the heart
add(c['start']+.1,whoosh(1.,180,2400),.4);pulse(c['start'],c['top'],.60);pulse(c['years'],c['top'],0.,.05)
d=c['sits']-c['top'];k=T(d);add(c['top'],bp(nzz(d),90,520)*(.55+.45*np.sin(2*np.pi*13*k+3*np.sin(2*np.pi*1.7*k)))*np.minimum(1,np.minimum(k*5,(d-k)*5)),.55);pulse(c['top'],c['let'],.28)
[bub(c['sits']+.1+j*.14*(1+.05*j),.05,.4) for j in range(8)];[squish(c['sets']-.05+j*.13,.13+.02*j,.4) for j in range(7)]
z=c['let'];add(z-.02,snap(),.95,.3);squish(z,.6,.3);add(z,thud(),.7);[bub(z+.05+j*.05,.07,rng.uniform(-.5,.5)) for j in range(9)]
# the ride
rush(c['let']+.1,c['down']+.1,.36,200,1700);add(c['ride']+.25,whoosh(.5,250,3000),.35);rush(c['down'],c['turn']+.1,.46,160,1500);add(c['down']+.1,whoosh(.8,200,2400),.40);pulse(c['ride'],c['turn'],.45)
rush(c['turn'],c['jam'],.46,240,2400);[bub(c['turn']+.1+j*.2,.05,rng.uniform(-.6,.6)) for j in range(18)]
for i,x in enumerate((c['turn']+.55,c['branch']+.5,c['narrow']-.1,c['narrow']+.6)):add(x,whoosh(.36,300,1800+500*i),.26+.05*i,(-.5,.5)[i%2])
z=c['jam'];add(z,thud(),1.0);add(z,snap(),.7);squish(z+.01,.8);add(z+.02,rev(thud(),.7,.5),.5);[add(z+.10+j*.055,thud(),.10) for j in range(7)]
# bowel starves
squish(c['beyond']+.05,.3);add(c['beyond']+.15,bp(nzz(1.4),140,520)*np.linspace(1,0,int(1.4*sr))**1.6,.42)
for j in range(6):add(c['beyond']+.2+j*.24,drop(190-14*j),.13*(1-j/8),rng.uniform(-.4,.4))
cry(c['scr2']+.05,.45);cry(c['scr2']+.5,.36)
# hand on the wall
cloth(c['press']+.25,.6,.42,.2);squish(c['press']+.75,.42,.1)
for t in np.arange(c['soft2']+.35,c['so']-.3,.75):squish(t,.20,.1);cloth(t,.25,.12,.1)
[bub(c['hand']+j*.28,.035,rng.uniform(-.5,.5)) for j in range(14)];add(c['outer']+.4,whoosh(.5,200,1500),.22)
for d_ in(0,.16):add(c['mean']+d_,whoosh(.16,900,6000),.45);add(c['mean']+d_+.06,snap(),.8)
# the clock
tt=c['time']+.1;gap=.34
while tt<c['six']+.3:add(tt,key(),.60,.4);add(tt+.01,snap(),.16,.4);tt+=gap;gap=max(.085,gap*.90)
add(c['six']+.28,thud(),.8);add(c['six']+.28,snap(),.5);add(c['die'],bp(nzz(2.),110,420)*np.hanning(int(2.*sr)),.38)
# hard
z=c['turns'];squish(c['hard']+.15,.35);cloth(c['hard']+.12,.3,.3);add(z,thud(),1.);add(z+.01,snap(),1.);add(z+.05,snap(),.5);d=c['lact']-z;k=T(d);add(z,bp(nzz(d),70,300)*(.6+.4*np.sin(2*np.pi*24*k))*np.exp(-k*1.2),.5);[add(z+j*.02,key(),.45,-.4+j*.07) for j in range(11)];cry(z+.12,.32)
# blood test
add(c['lact']+.10,snap(),.6);[bub(c['lact']+.15+j*.09,.05) for j in range(6)];x=c['late']-.02
for d_ in(0,.16):add(x+d_,whoosh(.16,900,6000),.45);add(x+d_+.06,snap(),.8)
add(c['late']+.2,servo(.2),.06);a,b=c['late']+.42,c['huge']-.2
[add(a+(b-a)*j/14,key(),.22+.02*j,-.3+.05*j) for j in range(14)];add(b-.28,whoosh(.35,300,4000),.3)
# three clues
for k_ in('huge','sb','irr'):add(c[k_]+.09,snap(),.5,-.2);add(c[k_]+.11,key(),.45,-.2)
cry(c['huge']+.12,.42);squish(c['sb']+.3,.35);pulse(c['irr'],c['dont'],.45,.08);cry(c['dont']+.05,.36)
# scanner
d=c['ang']+.1-c['ct'];k=T(d);add(c['ct'],bp(nzz(d),200,800)*(.6+.4*np.sign(np.sin(2*np.pi*9*k)))*np.minimum(1,np.minimum(k,d-k)*8),.30);add(c['ct']+.1,whoosh(.8,250,3000),.25);z=c['ang']+.22;add(z,thud(),.6);add(z,snap(),.5)
for j in(.0,.16):add(z+.05+j,beep(520,.08),.07)
# phone buzz
cloth(c['call']+.02,.25,.25)
for t in np.arange(c['call']+.35,c['whis']-.2,.714):k=T(.38);add(t,bp(np.sign(np.sin(2*np.pi*148*k)),120,900)*np.minimum(1,np.minimum(k,.38-k)*40),.10)
squish(c['whis']+.45,.30,-.2);cloth(c['whis']+.40,.4,.25,-.2)
cry(c['bel']+.04,.5);cry(c['bel']+.45,.42);cry(c['bel']+.85,.42);gasp(LOOP+.04,.4,.12)
done('/home/claude/px/vid/softscream/mix.wav',((c['years'],c['beyond']),(c['press'],c['so'])))
