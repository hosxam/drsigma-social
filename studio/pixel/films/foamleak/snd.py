import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/foamleak']
import sndlib as L;L.load('foamleak','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=F.c;U=rng.uniform
for k in('morn','kid','prot','filt','alb','vess','both','but','liv','less','deep','sets','read','dont','scr','clot','coat','breath','piece','foam2','clot2','leak'):cut(c[k])
cut(F.LOOP)
nz=lambda d:rng.standard_normal(int(d*sr))
def fit(a,b):n=min(len(a),len(b));return a[:n]*b[:n]
def ns(d,l,h,a=30):t=T(d);return bp(nz(d),l,h)*np.exp(-t*a)
def cloth(d=.4,h=2600):t=T(d);return fit(bp(nz(d),350,h),np.sin(np.pi*t/d)*(.6+.4*np.sin(2*np.pi*13*t)))
def tock():t=T(.10);return ns(.10,500,1900,60)+.5*np.sin(2*np.pi*240*t)*np.exp(-t*55)
def squish(d=.3):t=T(d);return bp(nz(d),120,900)*np.sin(np.pi*t/d)**1.4*(.7+.3*np.sin(2*np.pi*31*t))
def bub():t=T(.06);f=U(300,800);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*60)
def fizz(a,b,g,n=40):          # tiny foam bubbles bursting
    d=b-a;t=T(d);add(a,fit(bp(nz(d),3000,9000),np.minimum(1,np.minimum(t,d-t)*6)*(.6+.4*np.abs(np.sin(2*np.pi*3.1*t)))),g*.25)
    for _ in range(int(n*d)):add(a+U(0,max(.01,d-.05)),ns(.018,2200,8000,260),g*U(.3,1),U(-.5,.5))
def wet(a,b,g,l=120,h=620):d=b-a;t=T(d);add(a,fit(bp(nz(d),l,h),np.minimum(1,np.minimum(t,d-t)*5)*(.8+.2*np.sin(2*np.pi*1.3*t))),g)
# the bowl
wet(0,1.3,.34,250,2200);add(.02,whoosh(.5,250,2600),.7);add(.10,rev(thud(),.4,.4),.7)
for i in range(16):add(.10+i*.03+U(0,.02),bub(),.42,U(-.4,.4))
fizz(.1,c['morn'],.55,60)
a=c['big'];add(a+.10,whoosh(.45,300,2600),.42);add(a+.60,tock(),.8,-.2);add(a+.75,squish(.3),.5,-.2);add(a+.02,rev(thud(),.4,.4),.7)
a=c['kid'];add(a+.05,cloth(.4,2200),.35);add(a+.28,rev(thud(),.5,.4),.55)
for i in range(9):add(a+.5+i*.066,tock(),.28,.2)
add(a+1.1,snap(),.7,.2)
a=c['prot'];fizz(a,c['filt'],.5,50)
for i in range(7):add(a+.38+i*.07,bub(),.45,U(-.4,.4))
# filter: they bounce, then the gaps open
a=c['filt'];add(a+.2,whoosh(.45,200,2600),.5);wet(a+.62,c['vess'],.12)
for i in range(9):add(a+.72+i*.13+U(0,.04),tock(),.42*U(.6,1),U(-.4,.4))
a=c['gaps'];add(a+.05,rev(thud(),.5,.5),1.);add(a+.05,ns(.35,200,1500,9),.7)
for i in range(4):add(a+.08+i*.07,snap(),.9,U(-.4,.4))
def falls(a,b,g,dt=.16,f=420):
    t=a
    while t<b:add(t,drop(f*U(.8,1.2)),g*U(.6,1),U(-.4,.4));t+=dt*U(.8,1.2)
falls(c['gaps']+.4,c['vess'],.42)
# water
a=c['vess'];wet(a,c['both'],.16)
for i in range(6):add(a+.15+i*.2,bub(),.3,U(-.4,.4))
add(c['seep'],whoosh(.6,200,1800),.42);falls(c['seep']+.15,c['both'],.45,.09,620)
a=c['both'];add(a+.08,squish(.8),.8);add(a+.12,cloth(.6,1400),.3);add(a+.6,rev(thud(),.4,.3),.5)
# antithrombin
a=c['but'];wet(a,c['liv'],.12);falls(a+.1,c['ant'],.38,.24);b=c['ant'];add(b-.2,whoosh(.35,300,2600),.42);add(b+.05,rev(thud(),.5,.4),.8);add(b+.08,ting((520,)),.12);add(c['thin']+.35,drop(340),.8);add(c['thin']+.4,ns(.2,150,900,14),.6)
for i in range(5):add(c['thin']+.1+i*.05,key(),.5,-.4)
# liver
a=c['liv'];wet(a,c['less'],.14)
for i in range(16):add(a+.1+i*.13+U(0,.04),ns(.05,900,4200,70),.42,U(-.4,.4))
for q in(.1,1.1):add(a+q,squish(.35),.5)
a=c['less'];add(a+.1,ns(.4,300,1500,8),.35)
for i in range(4):add(a+.12+i*.16,drop(500-60*i),.6,-.4)
for i in range(12):add(a+.35+i*.06,ns(.04,700,3000,90),.42,.4)
add(c['more']+.3,rev(thud(),.5,.4),1.,.3);add(c['more']+.32,tock(),.7,.3)
# the vein, the clot
a=c['deep'];add(a+.3,whoosh(1.0,250,2600),.5);wet(a,c['read'],.14);t=a+.1
while t<c['sets']+.4:add(t,thud(),.4);add(t+.16,thud(),.22);t+=.62
a=c['sets']
for i in range(20):add(a+i*.028,ns(.03,1400,5600,130),.45,U(-.1,.5))
add(a+.22,squish(.7),1.);add(a+.62,rev(thud(),.6,.5),1.)
# read the legs
add(c['bothq']+.02,tock(),.8,-.3);add(c['bothq']+.16,tock(),.8,.3);a=c['one'];add(a,whoosh(.24,300,3000),.5);add(a+.2,tock(),.9);add(a+.22,rev(thud(),.4,.4),.7)
for q in(0,.3):add(c['sore']+q,thud(),.7)
a=c['dont'];add(a+.1,whoosh(.25,300,2400),.4);add(a+.36,tock(),1.);add(a+.24,snap(),.6)
for q in(0,.16):add(a+.62+q,whoosh(.16,900,6000),.5);add(a+.68+q,snap(),1.)
a=c['scan'];add(a+.04,whoosh(.24,300,2600,0),.42,.4);add(a+.22,squish(.25),.7,.2)
a=c['scr'];
for i in range(3):add(a+.12+i*.42,squish(.22),.42);add(a+.05+i*.30,noise_ if False else ns(.12,90,420,24),.5,.2)
# drip, thinner
a=c['clot'];add(a+.05,ns(.2,500,2500,22),.4);t=a+.12
while t<c['coat']:add(t,drop(560),.55);t+=1/2.2
wet(c['coat'],c['breath'],.13)
for i in range(18):add(c['coat']+.04+i*.045+U(0,.02),bub(),.42,U(-.4,.4))
# breathless
a=c['breath']
for i in range(3):add(a+.05+i*.62,breath(.30),.5);add(a+.37+i*.62,breath(.26,0),.42)
add(c['emer'],rev(thud(),.6,.6),1.);add(c['emer']+.01,snap(),.8)
a=c['piece'];add(a+.05,whoosh(.68,250,3200),.6)
for i in range(7):add(a+.08+i*.09,bub(),.4,.2-.05*i)
add(a+.73,rev(thud(),.6,.5),1.)
# round again
fizz(c['foam2'],c['clot2'],.55,55);add(c['foam2']+.02,squish(.3),.4)
a=c['clot2']
for q in(.08,.24,.62,.78):add(a+q,thud(),.55 if q in(.08,.62) else .3)
wet(c['leak'],F.LOOP,.12);falls(c['leak']+.05,F.LOOP,.45,.11);wet(F.LOOP,D-.02,.34,250,2200)
done('/home/claude/px/vid/foamleak/mix.wav',())
