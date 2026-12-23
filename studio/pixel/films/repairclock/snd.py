import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('repairclock','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F,math
c=C;U=rng.uniform;LO=F.LOOP
for k in('late','watch','tonight','smoke','weeks','lungs','months','stairs','one','teny','dam','but','dont','will','give','med','orr','thirty'):cut(c[k])
cut(LO)
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def lub():t=T(.15);return (np.sin(2*np.pi*(78*t-90*t*t))*np.exp(-t*24)+.18*bp(rng.standard_normal(len(t)),90,420)*np.exp(-t*30))*np.minimum(1,t*180)
def dub():t=T(.11);return (np.sin(2*np.pi*(104*t-130*t*t))*np.exp(-t*34)+.16*bp(rng.standard_normal(len(t)),120,600)*np.exp(-t*40))*np.minimum(1,t*180)
def clink(f=2600):t=T(.12);return sum(np.sin(2*np.pi*f*q*t)*np.exp(-t*(46+14*i)) for i,q in enumerate((1,1.52,2.31)))/3+.3*nz(.12,2500,8000,80)
def tick(g=1.):t=T(.03);return (bp(rng.standard_normal(len(t)),1600,5200)*np.exp(-t*190)+.35*np.sin(2*np.pi*620*t)*np.exp(-t*150))*g
def pop():t=T(.07);return np.sin(2*np.pi*(300*t+1500*t*t))*np.exp(-t*50)+.4*nz(.07,700,3500,90)
def bed(a,b,l,h,g,w=1.5):
    d=b-a;t=T(d);add(a,bp(rng.standard_normal(len(t)),l,h)*(.65+.35*np.sin(2*np.pi*w*t)**2)*np.minimum(1,np.minimum(t*7,(d-t)*7)),g)
def step():t=T(.14);return .9*np.sin(2*np.pi*(125*t-280*t*t))*np.exp(-t*34)+.45*bp(rng.standard_normal(len(t)),400,1900)*np.exp(-t*55)
def coughs():
    t=T(.30);e=np.exp(-t*17)*np.minimum(1,t*160)+.35*np.exp(-((t-.17)/.05)**2);return bp(rng.standard_normal(len(t)),260,1500)*e+.35*np.sin(2*np.pi*(170*t-160*t*t))*np.exp(-t*20)
def ticks(a,b,n,g=.5):
    for i in range(n):q=i/max(1,n-1);add(a+(b-a)*q,tick(),g,-.2 if i%2 else .2)
# hook: ember crushed in the tray
add(0,swish(.14,500,3200),.30);add(.12,rev(thud(),.5,.4),1.0);add(.13,clink(1900),.45);add(.14,hiss(.55),.60)
for i in range(16):add(.15+i*.028+U(0,.02),nz(.03,1500,6500,130),.35*U(.4,1),U(-.4,.4))
for x in(.32,.50,.68):add(x,nz(.12,600,3200,24),.32)
add(.95,swish(.6,300,1800),.22);add(.36,snap(),.4);bed(1.0,c['late'],2500,7000,.03,.6)
add(c['last']+.5,swish(.6,200,1400),.30);ticks(c['ten']-.05,c['ten']+.7,10,.6)
add(c['late']+.05,breath(.7,1),.22);add(c['watch']-.3,whoosh(.42,150,2400),.42)
# his heart, straight from the picture
tt=np.arange(0,D,.004);ph=np.array([F.PH(x) for x in tt])%1
def cr(q):return tt[1:][(ph[:-1]<q)&(ph[1:]>=q)]
for a,b,g in((c['watch'],c['tonight'],1.0),(c['one'],c['teny'],.45)):
    for x in cr(.16):
        if a<=x<b:add(x,lub(),g)
        if c['nic']<=x<c['there'] and a==c['watch']:add(x-.03,swish(.09,1800,7000),.34,U(-.4,.4));add(x+.02,snap(),.30)
    for x in cr(.48):
        if a<=x<b:add(x,dub(),g*.7)
for x in np.arange(c['nic'],c['there'],.085):add(x,pop(),.10,U(-.6,.6))
ticks(c['more']+.27,c['there'],10,.7);add(c['there'],snap(),.6);add(c['there'],rev(swish(.8,150,800),.4,.4),.35)
def reps(a,n=2):
    for i in range(n):add(a+i*.12,tick(),.55,.3);add(a+i*.12,nz(.05,400,1300,70),.22,.3)
reps(c['there']+.12,1)
# blood
bed(c['tonight'],c['smoke'],240,1000,.18);ticks(c['tonight']+.1,c['smoke']-.1,14,.35);add(c['smoke']-.7,whoosh(.72,120,2200),.5)
bed(c['smoke'],c['h12']+.6,140,520,.30,.5);add(c['smoke'],rev(swish(.9,200,900),.5,.4),.35)
for i in range(15):add(c['co']-.4+i*.075,nz(.09,180,900,28),.26,U(-.5,.5))
for x in(.10,.55):y=c['steals']+x;add(y,swish(.16,300,2200),.32);add(y+.15,thud(),.95);add(y+.16,pop(),.4)
for i in range(5):add(c['steals']+1.1+i*.40,nz(.07,250,1200,44),.42,-.3 if i%2 else .3)
ticks(c['h12'],c['h12']+.7,12,.6);add(c['h12']+.32,whoosh(.7,200,3200),.34)
for x in(.26,.48):add(c['free']+x,snap(),.7);add(c['free']+x,drop(420),.22)
reps(c['free']+.3)
# weeks, lungs, months, stairs
bed(c['weeks'],c['lungs'],240,1100,.22,1.6);add(c['weeks']+.7,rev(swish(.8,140,900),.4,.3),.6);reps(c['weeks']+.9)
add(c['lungs']+.05,breath(.95,1),.50);add(c['lungs']+.08,swish(.7,150,700),.35)
for x,g in((.20,1.),(.70,.55),(1.12,.25)):add(c['months']+x,rev(coughs(),.3,.3),g)
bed(c['months'],c['stairs'],700,2600,.06,5);reps(c['cough']+.2)
for i in range(3):add(c['stairs']+.12+i*.36,step(),.7-.12*i,-.2 if i%2 else .2)
# risk columns
for k,h in(('one',c['half']),('teny',c['so']+.15)):
    a=c[k];ticks(a,a+.55,8,.5);add(a+.18,whoosh(.3,200,1800),.32);add(a+.42,rev(thud(),.4,.4),.8);bed(a+.4,(c['teny'] if k=='one' else c['dam']),300,1500,.07,3)
    for i in range(14):add(a+.5+i*.14,nz(.03,1500,6000,130),.12,U(-.5,.5))
    add(h,swish(.6,250,1800),.55);add(h+.52,thud(),.75);add(h+.54,snap(),.5);reps(h+.1)
# damage
add(c['stays'],nz(.4,200,1200,9),.45);
for i in range(3):add(c['stays']+.05+i*.10,nz(.06,900,3600,60),.45)
add(c['but']+.05,thud(),.8);add(c['but']+.05,snap(),.5)
for x in(0,.16):add(c['stop']+x,whoosh(.16,900,6000),.45);add(c['stop']+x+.06,snap(),.8)
for i in range(6):add(c['wins']+.14+i*.085,pop(),.42,-.5+.2*i);add(c['wins']+.16+i*.085,tick(),.4,-.5+.2*i)
# support
ticks(c['dont'],c['dont']+.6,14,.5);bed(c['dont'],c['give'],160,480,.14,.4);add(c['dont']+.75,breath(.6),.16)
bed(c['will'],c['give'],110,420,.45,1.45);add(c['will']+.1,breath(.5,1),.30);add(c['will']+.75,breath(.5,1),.28)
add(c['give'],swish(.3,400,2400),.36);add(c['give']+.30,thud(),.85);add(c['give']+.32,nz(.16,300,1600,20),.4);add(c['give']+.45,breath(.45),.24)
a=c['med'];add(a+.05,swish(.3,250,1500),.4);add(a+.33,thud(),.7);add(a+.34,nz(.07,300,1400,50),.4);add(a+.47,swish(.28,700,4200),.3);add(a+.74,nz(.08,1500,6500,60),.55);add(c['var'],swish(.5,1500,6000),.10)
a=c['orr'];add(a+.05,swish(.3,500,3000),.32);add(a+.34,thud(),.75);add(a+.35,nz(.14,900,4200,26),.4)
a=c['fast'];add(a,swish(.28,700,4200),.32);add(a+.27,nz(.08,1500,6500,60),.6)
# ashtray again
bed(c['thirty'],c['rep'],2200,7000,.09,.7);add(c['thirty']+.02,hiss(.9),.22);add(c['rep']-.1,swish(.4,200,1400),.34);ticks(c['rep']+.1,c['twenty']+.35,20,.7);add(c['twenty']+.36,snap(),.8);add(c['twenty']+.36,rev(thud(),.6,.5),.6);reps(c['twenty']+.4,1)
bed(c['twenty']+.4,LO,1800,6000,.03,.5);add(LO+.02,swish(.6,300,1900),.34);add(D-.22,hiss(.2),.10)
done('/home/claude/px/vid/repairclock/mix.wav',((c['smoke'],c['weeks']),(c['lungs'],c['stairs'])))
