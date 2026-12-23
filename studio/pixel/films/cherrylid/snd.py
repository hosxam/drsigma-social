import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('cherrylid','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
def cloth(d):t=T(d);n=rng.standard_normal(len(t));return bp(n,900,5200)*(.55+.45*np.sin(2*np.pi*23*t+3*np.sin(2*np.pi*5*t)))*np.sin(np.pi*t/d)**.7
def squelch(f=260,d=.14):t=T(d);return (np.sin(2*np.pi*(f*t+900*t*t))*.6+bp(rng.standard_normal(len(t)),250,1500)*.7)*np.exp(-t*26*.14/d)*np.minimum(1,t*300)
def clunk():t=T(.22);return np.sin(2*np.pi*(95*t-90*t*t))*np.exp(-t*20)+.5*bp(rng.standard_normal(len(t)),400,2600)*np.exp(-t*60)
def tick():t=T(.03);return bp(rng.standard_normal(len(t)),2200,5200)*np.exp(-t*260)
def wood():t=T(.07);return bp(rng.standard_normal(len(t)),600,2400)*np.exp(-t*75)+.6*np.sin(2*np.pi*420*t)*np.exp(-t*90)
def creak(d=.3,f=90):t=T(d);return bp(np.sign(np.sin(2*np.pi*(f+70*t/d)*t)),500,2600)*np.sin(np.pi*t/d)**.8
def bed(a,b,l,h,g):n=int((b-a)*sr);q=np.arange(n)/sr;m=1+.35*np.sin(2*np.pi*.37*q+1);add(a,bp(rng.standard_normal(n),l,h)*m*np.minimum(1,np.minimum(q*5,(n/sr-q)*5)),g)
def tight(d=.55):   # air squeezed through a slit : harsh, breathing in
    t=T(d);n=rng.standard_normal(len(t));return (bp(n,1100,2100)*(1+.5*np.sin(2*np.pi*64*t))+.4*bp(n,2600,4200))*np.sin(np.pi*t/d)**1.3
def bark(f=430):
    t=T(.26);n=rng.standard_normal(len(t));e=np.minimum(1,t*220)*np.exp(-t*14);return (bp(n,350,1100)*1.2+.4*bp(n,1800,3600)+.55*np.sign(np.sin(2*np.pi*(f*t-420*t*t)))*(1+.5*np.sin(2*np.pi*41*t)))*e
def breathe(a,b,g=.16,per=1.5,p=-.1):
    x=a
    while x<b-.3:add(x,tight(min(.55,b-x)),g,p);add(x+.72,breath(.5),g*.45,p);x+=per
def drip(a,p=0.):add(a,drop(rng.uniform(420,640)),.26,p)
def crossed(t0):
    for d in(0,.16):add(t0+d,whoosh(.16,900,6000),.45);add(t0+.08+d,snap(),.85)
for k in('lean','drool','still','why','back','lid','when','norm','hers','fat','top','so','hurts','spit','push','cry','close','d2','d3','this','sus','leave','bring','anti','bark','drink','home','call','keep','end'):cut(c[k])
cut(c['back']+.40);cut(c['end']+.72)
# hook : stick comes in, the wrist is caught
add(0,whoosh(.40,500,6000),.75,.3);add(.36,thud(),1.0,.3);add(.37,cloth(.20),.9,.35);add(.38,snap(),.9,.3);add(.44,wood(),.5,.2);drip(.62)
breathe(c['lean'],c['back'],.13);drip(c['drool']+.42,-.1);add(c['lean']+.1,cloth(.3),.22);add(c['still']+.4,creak(.25,70),.06,-.4)
a=c['why']
for x in(.2,.75,1.3):add(a+x,cloth(.14),.30,.3);add(a+x+.05,wood(),.14,.2)
# down over the tongue
add(c['back']+.05,whoosh(.6,200,3000),.45);add(c['back']+.42,squelch(160,.3),.35);bed(c['back']+.4,c['norm'],140,620,.09);add(c['lid']+.02,whoosh(.7,250,2400),.35);add(c['lid']+.55,squelch(190,.22),.3)
bed(c['when'],c['cov']-.05,700,2600,.05);add(c['cov']-.30,squelch(210,.26),.55);add(c['cov']+.03,clunk(),.75);add(c['cov']+.10,thud(),.4);add(c['cov']+.18,squelch(130,.4),.5);add(c['cov']+.95,squelch(260,.2),.4);add(c['cov']+1.0,breath(.45),.4)
add(c['norm']+.05,whoosh(.9,300,1800),.22);add(c['leaf']-.30,cloth(.38),.55);add(c['leaf']-.05,cloth(.2),.4,.4)
# infected
bed(c['hers'],c['fat'],120,520,.10)
for i in range(4):add(c['hers']+.15+i*.28,thud(),.28)
for i in range(9):add(c['now']+i*.13,squelch(120+9*i,.18),.20+.02*i,rng.uniform(-.4,.4))
for i in range(6):add(c['fat']+i*.10,squelch(150+22*i,.14),.30)
add(c['cherry'],drop(300),.55);add(c['cherry'],thud(),.6);add(c['cherry']+.06,cloth(.12),.35)
add(c['top']+.02,squelch(100,.35),.6);add(c['top']+.05,thud(),.7);bed(c['top'],c['so'],110,480,.09);breathe(c['top']+.5,c['so'],.24,1.25);add(c['all']+.05,whoosh(.5,300,4200),.35);add(c['slit'],tick(),.7);add(c['slit']+.08,tick(),.5)
# the position
breathe(c['so']+.15,c['hurts'],.20,1.35)
for k,g in(('fwd',.8),('chin',.55),('open',.35)):add(c[k]+.02,cloth(.34),g);add(c[k]+.30,thud(),g*.5)
add(c['open']+.14,squelch(330,.09),.35)
add(c['hurts']+.05,thud(),.7);add(c['hurts']+.06,squelch(110,.4),.5);bed(c['hurts'],c['spit'],130,560,.09)
for i in range(3):add(c['hurts']+.2+i*.3,squelch(rng.uniform(280,380),.10),.2)
for i in range(3):drip(c['spit']+.12+i*.42,-.1+.1*i)
# what if
a=c['push'];add(a,shimmer(.5),.05);bed(a,c['shut']+.36,60,260,.14);add(a+.02,whoosh(.2,700,5000),.4,.4);add(c['down']+.05,wood(),.6,.2);add(c['down']+.12,squelch(120,.45),.6);add(c['down']+.5,creak(.2,60),.10);add(c['down']+.6,tight(.35),.3)
add(c['cry']+.05,bp(breath(.35),700,3800),.35);add(c['cry']+.42,bp(breath(.5),700,3800),.30)
add(c['close']+.05,tight(.6),.42);add(c['shut'],clunk(),1.1);add(c['shut']+.01,thud(),.9)
r=c['shut']+.36
for i in range(10):add(r+i*.030,tick(),.5,-.5+.1*i)
add(r-.02,whoosh(.36,500,5000)[::-1],.6);add(r+.28,breath(.4),.35)
# never
a=c['d1'];add(a+.05,whoosh(.35,500,5000),.4,.3);add(a+.10,thud(),.4);crossed(c['wide']);add(c['d2']+.04,thud(),.45);add(c['d2']+.1,cloth(.5),.4);add(c['flat']-.2,squelch(120,.35),.45);crossed(c['flat']);add(c['d3']+.04,thud(),.45);add(c['d3']+.1,hiss(1.2),.05);add(c['d3']+.12,clunk(),.5,.3);crossed(c['ray'])
add(c['this']+.02,whoosh(.32,200,2600),.55);add(c['this']+.2,rev(clunk(),.7,.5),1.1);breathe(c['this']+.5,c['sus'],.2,1.3)
# quiet room, the team walks in
add(c['sus']+.05,creak(.4,65),.12,-.5);breathe(c['sus']+.3,c['anti'],.09,1.5,.25);add(c['leave']+.1,cloth(.4),.28)
for i in range(5):add(c['bring']+.04+i*.21,thud(),.30-.02*i,-.6+.08*i);add(c['bring']+.06+i*.21,cloth(.13),.16,-.6+.08*i)
add(c['bring']+1.05,cloth(.3),.35,-.2)
a=c['anti'];add(a+.1,creak(.2,110),.08);add(a+.08,clunk(),.35);add(c['safe'],tick(),1.);add(c['safe']+.07,snap(),.8);add(c['safe']+.10,breath(.5),.3)
for i in range(1,3):drip(c['safe']+.1+i*.2,.1)
# croup
for d,g in((.18,1.),(.60,.85)):add(c['bark']+d,rev(bark(),.4,.3),g*.75)
for i in range(4):add(c['drink']+.42+i*.40,squelch(240+30*(i%2),.12),.38);add(c['drink']+.5+i*.40,drop(260),.14)
add(c['drink']+.05,clunk(),.22)
# home
bed(c['home'],c['call'],150,500,.06);a=c['call'];add(a+.02,clunk(),.55);add(a+.10,cloth(.15),.4)
for i in range(3):add(a+.26+i*.12,tick(),.8,.3)
for i in range(3):add(c['keep']+.02+i*.38,bp(whoosh(.36,300,2200),250,1500),.35,.5*(-1)**i)
bed(c['call']+.3,c['end'],70,220,.14);breathe(c['keep']+.2,D-.5,.12,1.4)
add(D-.62,whoosh(.6,400,4500),.5,.4);drip(c['end']+1.0)
done('/home/claude/px/vid/cherrylid/mix.wav',((c['back']+.4,c['norm']),(c['hers'],c['fat']),(c['top'],c['so'])))
