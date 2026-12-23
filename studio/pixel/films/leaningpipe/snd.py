import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('leaningpipe','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;U=rng.uniform
for k in('noth','why','start','sends','one','stone','but','some','leans','little','so','blood','turns','urine','because','itch','belt','isit','painless','us','ct','made','scan','stent','clear','pain','silence'):cut(c[k])
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def squelch(d=.12,f=240):t=T(d);return (np.sin(2*np.pi*(f*t+900*t*t))*.6+bp(rng.standard_normal(len(t)),300,1500)*.6)*np.sin(np.pi*t/d)**1.5
def boom(t,g=.6):add(t,rev(thud(),.6,.6),g)
def bub(a,b,g,n=12):
    if b<=a:return
    for t in np.sort(U(a,b,int((b-a)*n))):q=T(.06);f=U(180,420);add(t,np.sin(2*np.pi*(f*q+2600*q*q))*np.exp(-q*55)*np.minimum(1,q*500),g*U(.5,1),U(-.7,.7))
def creak(d):t=T(d);return bp(np.sign(np.sin(2*np.pi*(52+18*np.sin(2*np.pi*1.7*t))*t))*(.5+.5*rng.random(len(t))),160,1000)*np.sin(np.pi*t/d)
def metal(d=.35):t=T(d);return (np.sin(2*np.pi*2380*t)+.7*np.sin(2*np.pi*3710*t)+.5*np.sin(2*np.pi*5230*t))*np.exp(-t*16)*.4+bp(rng.standard_normal(len(t)),2500,9000)*np.exp(-t*60)*.6
def clack(f):t=T(.08);return (np.sin(2*np.pi*f*t)*np.exp(-t*90)+.6*np.sin(2*np.pi*f*1.63*t)*np.exp(-t*130)+.5*bp(rng.standard_normal(len(t)),900,5000)*np.exp(-t*180))*np.minimum(1,t*3000)
def paper(t,g=.3,d=.22,p=.4):q=T(d);add(t,bp(rng.standard_normal(len(q)),1300,7000)*np.sin(np.pi*q/d)*(.4+.6*np.abs(np.sin(2*np.pi*19*q))),g,p);add(t+.03,snap(),g*.9,p)
# hook : finger, lid, the yellow floods in
add(0,swish(.2,400,2600),.6,-.2);add(.13,squelch(.16,260),.7);add(.15,rev(thud(),.6,.6),.95);add(.14,whoosh(.55,200,3200),.5);bub(.2,.7,.22,20)
add(c['noth']+.05,swish(.5,250,1400),.3,.4);add(c['noth']+.5,nz(.12,300,1500,30),.22,.3);add(c['wife']+.1,breath(.8,0),.12,.4)
boom(c['why']+.03,.75);add(c['why']+.5,breath(.5),.04)
add(c['start']+.02,servo(.5),.10);add(c['start']+.02,whoosh(.55,300,4200),.42);boom(c['start']+.5,.5)
add(c['sends']+.1,shimmer(.6),.06);bub(c['sends']+.3,c['stone'],.17,13);add(c['one'],swish(.8,160,900),.35)
# the stone
a=F.TK;add(a-.25,whoosh(.3,150,1600),.55);add(a,thud(),.7);bub(a,F.JAM,.2,14)
for i in range(7):add(a+.10+.16*i,clack(620-20*i),.42*(1-.07*i),(-1)**i*.35)
add(F.JAM,clack(420),1.0);boom(F.JAM,1.);add(F.JAM,nz(.4,120,600,7),.6);add(F.JAM+.04,creak(.95),.42)
for t in np.arange(F.JAM+.55,c['but']-.1,.55):boom(t,.6)
for t in np.arange(F.JAM,c['but'],.11):add(t,key(),.4,.5)
# his own pipe : quiet
bub(c['but'],c['some'],.14,9);add(c['down'],swish(1.6,120,800),.40);boom(c['head']+.05,.35)
add(c['some']+.05,creak(1.3),.16,.3);add(c['some']+.1,squelch(.5,90),.30,.3);boom(c['grow'],.35)
add(c['leans']+.1,creak(1.35),.30,.5);add(c['leans']+.2,squelch(.9,70),.40,.5);bub(c['leans'],c['little'],.12,7)
for i in range(3):
    t=c['little']+.08+i*.55;paper(t,.45);add(t+.06,creak(.3),.24,.3);boom(t+.1,.30)
# backs up
add(c['so']+.05,swish(1.0,110,700),.55);add(c['so']+.1,squelch(.8,80),.40);bub(c['so'],c['blood'],.3,24)
add(c['blood'],swish(.75,150,1100),.55);bub(c['blood'],c['turns'],.24,20);boom(c['blood']+.02,.55)
add(c['turns']+.04,whoosh(.62,200,3000),.45);boom(c['turns']+.62,.4)
add(c['urine']+.1,swish(.4,200,1000),.2);q=T(.55);add(c['dark']-.15,bp(rng.standard_normal(len(q)),350,1700)*np.sin(np.pi*q/.55)**.7*(.5+.5*np.abs(np.sin(2*np.pi*13*q))),.42,-.3);bub(c['dark']-.1,c['stools'],.22,16)
add(c['stools']-.08,swish(.2,400,2600),.35,.4);add(c['stools']+.12,thud(),.6,.3);add(c['pale']-.1,whoosh(.45,300,4200,0),.40,.3)
add(c['because']+.05,swish(1.2,120,600),.3)
for d_ in(.35,1.05):add(c['because']+d_,rev(drop(300),.6,.6),.35)
# itch : nails on skin, in step with the hand (2.7 a second)
for i in range(3):
    for h in(0,.5):
        t=c['itch']+(i+h)/2.7
        if t<c['belt']-.1:q=T(.15);add(t,bp(rng.standard_normal(len(q)),1600,6500)*np.sin(np.pi*q/.15)*(.4+.6*(np.sin(2*np.pi*70*q)>0)),.55,.1 if h else -.1)
h=c['hole']-.05;add(c['belt']+.05,swish(.5,400,2000),.2);add(h-.16,whoosh(.16,500,4000),.45);add(h,thud(),.9);add(h,snap(),.95);add(h+.01,nz(.12,300,2200,30),.6);add(h+.12,swish(.25,500,2600),.45,-.3);add(h+.33,metal(.25),.22,-.4)
boom(c['isit']+.03,.45)
for d in(0,.16):add(c['dont']+.02+d,whoosh(.16,900,6000),.45);add(c['dont']+.08+d,snap(),.85)
boom(c['painless']+.03,.5);add(c['losing']+.05,swish(.45,200,1500),.42);add(c['losing']+.45,thud(),.3)
# tests
add(c['us'],swish(.3,500,3200),.35);add(c['us']+.02,hiss(.7),.045)
for i in range(3):add(c['us']+.12+i*.2,key(),.5)
add(c['ct'],servo(.42),.13);q=T(.45);add(c['ct'],bp(rng.standard_normal(len(q)),140,900)*np.sin(np.pi*q/.45)**.5,.34)
add(c['made'],whoosh(.3,900,6000),.3);add(c['made']+.1,whoosh(.6,200,2400),.3);add(c['made']+.52,snap(),.6);add(c['made']+.54,thud(),.4)
for t in(c['scan']+.02,c['scan']+.20,c['any']+.02):add(t,thud(),.5);add(t,snap(),.6)
add(c['any']+.15,swish(.35,500,3000),.3,.5);add(c['any']+.48,metal(),.28,.3)
add(c['stent']+.05,whoosh(.55,300,2600),.35);add(c['blur']-.04,metal(.5),.45);add(c['blur']-.02,zap(),.30);boom(c['blur'],.7);add(c['blur']+.02,hiss(.75),.06)
add(c['clear'],shimmer(.3),.10)
for i in range(13):add(c['clear']+.25+i*.0385,key(),.36,-.3+.05*i)
add(c['can'],snap(),.6,.3);add(c['can']+.02,thud(),.35);add(c['can']+.36,snap(),.3)
# the pain he never had, weeks torn back
a=c['pain'];boom(a+.12,.7);add(a+.12,creak(.8),.24)
for t in np.arange(a+.12,c['weeks']+.5,.11):add(t,key(),.30,.5)
for i in range(4):paper(c['weeks']+.13*i,.42,.14)
boom(c['silence']+.03,.75);add(F.LOOP,squelch(.12,220),.4);add(F.LOOP+.03,swish(.34,300,1800),.45)
done('/home/claude/px/vid/leaningpipe/mix.wav',((c['stone'],c['but']),(c['leans'],c['little']),(c['so'],c['turns'])))
