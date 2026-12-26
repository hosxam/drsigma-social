import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('onefilter','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C
def tock(f=900,k=55):t=T(.09);return (np.sin(2*np.pi*f*t)*.7+bp(rng.standard_normal(len(t)),800,4200)*.5)*np.exp(-t*k)
def air(a,d,l=400,h=2200,g=.2,p=0):t=T(d);add(a,bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**1.3,g,p)
def wet(f=230,d=.16):t=T(d);return (np.sin(2*np.pi*(f*t+900*t*t))*.6+bp(rng.standard_normal(len(t)),250,1500)*.6)*np.exp(-t*24)*np.minimum(1,t*300)
def squeak(d=.22):t=T(d);return bp(rng.standard_normal(len(t)),1500,5200)*np.exp(-t*12)*(.6+.4*np.sign(np.sin(2*np.pi*(90+260*t)*t)))
def pops_(a,b,n,g=.10,f0=500,f1=1500):
    for i in range(n):add(a+(b-a)*i/n+rng.uniform(0,.03),drop(rng.uniform(f0,f1)),g*rng.uniform(.5,1),rng.uniform(-.8,.8))
def flow(a,b,g=.2):
    x=a
    while x<b:air(x,min(.75,b-x+.05),110,620,g);x+=.62
def shiv(a,b):
    for i in range(int((b-a)/.075)):add(a+i*.075,tock(1900+rng.uniform(-200,200),120),.09,-.1)
for k in('nin','now','cant','back','filt','some','white','was','yrs','wrong','here','ten','morn','life','bed','takes','keeps','goes','no','go','btw','scar'):cut(c[k])
shiv(0,.28);add(.28,tock(1500,70),.95,-.5);add(.30,thud(),.6);air(.36,.8,120,700,.36);add(.55,rev(thud()),.3,.3)
add(c['nin']+.10,thud(),.6);add(c['nin']+.13,tock(500,35),.4)
shiv(c['ton'],c['cant']-.1);air(c['ton'],1.3,500,2600,.22)
for i in range(8):add(c['ton']+.2+i*.13,tock(620+70*i,60),.16,-.6)
add(c['cant']+.12,thud(),.5);air(c['cant']+.2,.9,300,1300,.2)
add(c['back']+.05,rev(whoosh(.9,150,1700,0)),.42);add(c['back']+1.0,wet(150,.24),.55,.4)
flow(c['filt'],c['runs'],.24);add(c['runs']-.42,whoosh(.45,200,2200),.45)
flow(c['runs'],c['some'],.28);pops_(c['runs'],c['some'],16,.09,260,700)
for i in range(len(F.KS_)):
    a=c['cat']+.1+.05+.16*i+.34
    if a<c['some']:add(a,wet(210+20*(i%3),.14),.42,(F.KS_[i][0]-150)/160.);add(a+.02,tock(360,45),.25,(F.KS_[i][0]-150)/160.)
flow(c['some'],c['white'],.16);add(c['coat'],wet(110,.4),.55);add(c['coat']+.15,wet(170,.3),.45);add(c['coat']+.5,whoosh(.4,1000,6000),.16)
add(c['white']+.1,whoosh(.35,200,1300),.4,.4);add(c['white']+.5,wet(140,.24),.6);[add(c['white']+.62+i*.1,squeak(.10),.16) for i in range(4)]
add(c['slide'],squeak(.34),.55,-.2);add(c['slide']+.05,whoosh(.30,500,4200),.42,-.4);add(c['slide']+.36,thud(),.35,.3);pops_(c['slide']+.2,c['was'],6,.09,700,1500)
flow(c['was'],c['yrs'],.2);add(c['was']+.15,wet(150,.24),.5);add(c['was']+.5,tock(330,34),.4)
for i in range(26):add(c['yrs']+.10+i*.033,tock(1200 if i%2 else 1000,95),.20,.2)
add(c['yrs']+1.0,thud(),.5);air(c['yrs']+.9,1.4,120,620,.28);flow(c['wrong'],c['here'],.2)
flow(c['here'],c['ten'],.24);add(c['here']+.1,whoosh(.4,200,1600),.5,-.6);add(c['here']+.45,thud(),.55)
for i,a in enumerate((c['two'],c['four'],c['noth']+.10,c['noth']+.62)):
    add(a,wet(150+30*i,.24),.66)
    for j in range(2**i):add(a+.10+.018*j,drop(420+60*(j%5)),.26/(1+.35*i),rng.uniform(-.7,.7))
shiv(c['ten'],c['morn']-.1);air(c['ten']+.1,1.1,400,2000,.26)
flow(c['morn'],c['morn']+.45,.36);pops_(c['morn'],c['morn']+.45,18,.17,260,800);air(c['morn']+.5,1.4,160,900,.34)
for i in range(3):add(c['morn']+.7+i*.44,thud(),.5);add(c['morn']+.80+i*.44,thud(),.28)
add(c['life']+.05,whoosh(.7,200,1500),.38);add(c['life']+.12,tock(700),.35,-.5);add(c['life']+.42,tock(700),.35)
add(c['bed']+.02,thud(),.45);add(c['bed']+.42,whoosh(.16,600,5000),.5);add(c['bed']+.58,whoosh(.16,600,5000),.5);add(c['bed']+.5,thud(),.5)
add(c['takes']+.06,whoosh(.2,500,2600),.3,.4);add(c['takes']+.22,tock(420,30),.45,.4);add(c['takes']+.54,tock(1500,70),.55);add(c['takes']+.66,tock(1700,90),.25)
add(c['keeps']+.3,wet(170,.2),.4);add(c['keeps']+.55,wet(130,.24),.45)
for i in range(4):air(c['goes']-.02+i*.30,.5,60+20*(i%2),340,.55);air(c['goes']+.1+i*.3,.24,500,2600,.16,(-.8,.8)[i%2])
add(c['no']+.25,thud(),.35);air(c['no']+.3,.6,400,1800,.14)
air(c['go'],.45,300,2600,.42);add(c['go']+.36,thud(),.45)
air(c['btw'],1.1,500,2400,.10)
for a in(c['vac'],c['daily'],c['ifd']+.72):add(a-.1,whoosh(.2,500,2800),.3,.4);add(a+.1,tock(480,34),.45);add(a+.11,thud(),.3)
add(c['vac']+.3,tock(1300,70),.3)
for i in range(7):add(c['daily']+.28+.08*i,tock(1000+40*i,90),.2,-.4)
air(c['scar']+.05,1.3,900,3600,.10);add(c['gap']+.05,whoosh(.6,160,1300),.42);add(c['gap']+.42,thud(),.6,.3);air(c['gap']+.3,1.2,110,520,.30)
shiv(F.END()+.3,F.DUR)
done('/home/claude/px/vid/onefilter/mix.wav',[(c['runs'],c['some']),(c['here'],c['ten'])])
