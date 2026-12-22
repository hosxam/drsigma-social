import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('pylori','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;lp=lambda a,b,k:a+(b-a)*k
_wh=whoosh
def whoosh(d=.4,l=300,h=3500,up=1):
    if h>1300:return _wh(d,l,h,up)
    t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def squelch(f=260,d=.14):t=T(d);return (np.sin(2*np.pi*(f*t+900*t*t))*.6+bp(rng.standard_normal(len(t)),250,1500)*.7)*np.exp(-t*26)*np.minimum(1,t*300)
def pops(a,b,n,g=.10,f0=500,f1=1500):
    for i in range(max(0,n)):add(a+(b-a)*i/n+rng.uniform(0,.03),drop(rng.uniform(f0,f1)),g*rng.uniform(.5,1),rng.uniform(-.8,.8))
def plop(g=1.):t=T(.45);n=rng.standard_normal(len(t));return g*(np.sin(2*np.pi*(120*t+260*t*t))*np.exp(-t*12)*.9+bp(n,300,2600)*np.exp(-t*13)*.9+bp(n,2500,7000)*np.exp(-t*20)*.35)
def fizzle(d):   # acid fizz: dense tiny crackles over a hiss
    t=T(d);n=rng.standard_normal(len(t));e=np.minimum(1,t*14)*(1-t/d)**.8;g=(rng.random(len(t))<.012)*rng.uniform(.3,1,len(t));k=np.convolve(g,np.exp(-np.arange(300)/45.),'same')[:len(t)];return (bp(n,2200,9000)*.45+bp(n,1500,8000)*k*1.5)*e
def bed_(a,b,g=.05):   # quiet bubbling pool
    pops(a,b,int((b-a)*8),g,260,700)
def crunch():t=T(.4);n=rng.standard_normal(len(t));return bp(n,180,2400)*np.exp(-t*11)*(1+.8*np.sign(np.sin(2*np.pi*31*t)))*.8
def paper():t=T(.07);return bp(rng.standard_normal(len(t)),1500,7000)*np.exp(-t*45)
def tap():t=T(.06);return bp(rng.standard_normal(len(t)),900,4200)*np.exp(-t*95)+np.sin(2*np.pi*420*t)*np.exp(-t*80)*.4
for k in('drop','now','urea','swims','drills','feel','but','stress','usual','pain','block','he','kill','tog','test','feel2','end'):cut(c[k])
# hook
add(0,_wh(.14,500,4000),.25);add(.12,plop(),.95,.1);add(.14,thud(),.5);add(.16,fizzle(1.25),.62,.1);pops(.2,1.2,24,.15);bed_(1.2,c['drop'],.07);add(c['so'],whoosh(.6,150,900),.28);add(c['so']+.3,squelch(180,.25),.25,-.3)
# two germs
for a,g,p in((c['drop']+.02,c['gone'],-.25),(c['drop2']+.02,c['gone2'],.3)):add(a,_wh(.24,600,4500),.22,p);add(a+.23,plop(.8),.65,p);add(a+.3,fizzle(max(.6,g-a+.15)),.55,p);pops(a+.3,g+.2,14,.12);add(g+.1,rev(drop(330),.6,.5),.10,p)
# the one that lives
a=c['now'];add(a,_wh(.26,500,4000),.25);add(a+.25,plop(1.),.8);add(a+.33,thud(),.35);add(a+.32,fizzle(.8),.38);w=c['weapon'];add(w+.1,_wh(.65,250,2200),.42);add(w+.2,breath(.7),.16);pops(w+.2,c['urea'],16,.10,300,800)
# urea, ammonia, acid
for i in range(10):add(c['urea']+.1+i*.14,squelch(330+20*(i%3),.09),.15,rng.uniform(-.5,.5));add(c['urea']+.16+i*.14,key(),.22)
add(c['turns']+.15,_wh(.7,250,2600),.36);pops(c['turns']+.1,c['amm'],22,.12,700,1500)
for i in range(16):t_=c['amm']+.05+i*.07;add(t_,bp(rng.standard_normal(4800),2500,9000)*np.exp(-np.arange(4800)/sr*42),.24,rng.uniform(-.7,.7));add(t_,drop(rng.uniform(260,420)),.09,rng.uniform(-.7,.7))
add(c['kills'],thud(),.3)
# swimming: paired whip strokes of the tail
d=c['drills']-c['swims'];n=int(d*sr);t_=np.arange(n)/sr;add(c['swims'],bp(rng.standard_normal(n),180,1100)*(.35+.65*np.abs(np.sin(2*np.pi*2.6*t_)))*np.minimum(1,np.minimum(t_*8,(d-t_)*8)),.15);pops(c['swims'],c['drills'],18,.09,350,900)
# drill
D0=c['drills'];e=c['down']+.45;d=e-D0;n=int(d*sr);t_=np.arange(n)/sr;add(D0,plop(.7),.4);add(D0+.05,bp(rng.standard_normal(n),160,900)*(.45+.55*np.sign(np.sin(2*np.pi*13*t_)))*np.minimum(1,np.minimum(t_*8,(d-t_)*10)),.20)
for i in range(int(d*9)):add(D0+.1+i/9,squelch(170+12*(i%4),.10),.20,rng.uniform(-.3,.3))
add(e,thud(),.5);add(e,squelch(140,.2),.3)
for i in range(9):add(c['where']+.05+i*.13,drop(rng.uniform(420,620)),.13,rng.uniform(-.7,.7));add(c['where']+.05+i*.13,snap(),.10,rng.uniform(-.7,.7))
i=0
while c['stays']+.1+i/7<c['feel']-.05:add(c['stays']+.1+i/7,paper(),.42,.4);add(c['stays']+.16+i/7,squelch(230+15*(i%5),.09),.13,rng.uniform(-.6,.6));i+=1
# he feels nothing
add(c['feel']+.1,breath(.75),.16);add(c['feel']+.1,_wh(.25,400,2500),.2)
# slime thins, acid gets in, hole
add(c['thin']-.1,whoosh(1.1,200,1200),.34);add(c['thin']+.1,rev(squelch(120,.4),.6,.5),.3);add(c['acid'],fizzle(c['stress']-c['acid']),.50);pops(c['acid'],c['stress'],34,.10);add(c['acid']+.1,squelch(200,.2),.3);add(c['hole'],crunch(),.6);add(c['hole'],thud(),.8);add(c['hole']+.02,plop(.8),.4);add(c['ulcer']+.05,rev(whoosh(.8,120,700),.9,.6),.22)
# cards
add(c['stress']+.05,snap(),.6);add(c['spicy'],snap(),.6)
for a in(c['stress']+.6,c['spicy']+.62):
    for d in(0,.16):add(a+d,_wh(.14,900,6000),.42);add(a+d+.05,snap(),.8)
d=c['usual']-c['stress'];add(c['stress'],bp(rng.standard_normal(int(d*sr)),500,2400)*.6,.04);pops(c['stress'],c['usual'],14,.07,240,480)
# germ, tablets
add(c['usual']+.05,thud(),.4);add(c['usual']+.1,squelch(150,.3),.35);pops(c['usual'],c['pain'],14,.09,300,700)
for i in range(11):add(c['pain']+.22+i*.05,tap(),.55*(.7+.3*rng.random()),rng.uniform(-.7,.7));add(c['pain']+.33+i*.05,tap(),.2,rng.uniform(-.7,.7))
# block, find
add(c['block']+.1,whoosh(1.,200,1100,0),.3);pops(c['block']+.1,c['find'],12,.08,260,600);add(c['find']+.02,_wh(.35,400,4000),.32);add(c['find']+.30,snap(),.7);add(c['find']+.31,thud(),.35)
# breath, result
d=c['ifs']-c['he'];add(c['he']+.15,breath(max(.7,d-.15)),.62);add(c['he']+.3,bp(rng.standard_normal(int(.9*sr)),2500,8000)*(rng.random(int(.9*sr))<.05)*np.linspace(.4,1,int(.9*sr)),.35,.4)
for i in range(7):add(c['he']+.3+i*.13,paper(),.16,.4)
add(c['ifs']+.03,snap(),.7,.3);add(c['ifs']+.05,thud(),.4)
# four medicines, together
for i in range(4):add(c['kill']+.02+i*.16,_wh(.16,600,4500),.26,-.4);add(c['kill']+.18+i*.16,tap(),.8,-.3)
t0=c['tog'];add(t0,_wh(.66,250,5200),.6);add(t0+.1,plop(.9),.55);add(t0+.2,fizzle(.5),.5);pops(t0+.1,c['test'],22,.14)
# month
for i in range(16):add(c['test']+.12+i*(c['month']+.23-c['test'])/16,paper(),.38,-.4+.05*i)
add(c['month']+.36,thud(),.4);add(c['month']+.36,snap(),.5)
# better is not gone
add(c['feel2']+.15,breath(.6),.16);add(c['same']-.1,_wh(.4,300,3000),.3);add(c['same']+.2,thud(),.5);add(c['same']+.25,squelch(170,.25),.28)
for k in(.55,.85,1.1):add(c['same']+k,drop(300),.08)
# loop
h=c['end']+.42;add(h-.3,_wh(.3,500,4000),.25);add(h,plop(),.85);add(h+.02,thud(),.4);add(h+.04,fizzle(1.1),.52);pops(h+.05,h+1.1,20,.13);add(c['just']-.05,whoosh(.6,150,900),.28);add(c['just']+.25,squelch(180,.25),.25,-.3);bed_(c['just'],D-.3,.08);add(D-.30,_wh(.30,500,4000),.22)
done('/home/claude/px/vid/pylori/mix.wav',((.1,c['feel']),(c['but'],c['stress']),(c['usual'],c['pain']),(c['block'],c['he']),(c['tog'],c['test']),(c['end'],D)))
