import sndlib as L;L.load('naloxone','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C
for k in('why','start','opi','forgets','pin','five','give','wants','gasp','angry','relax','look','eyes','slows','nobody','wakes','count','again','end'):cut(c[k])
cut(c['wait'])
def noise_(d,l,h):t=T(d);return bp(rng.standard_normal(len(t)),l,h)
def rustle(t,g=.2,d=.4,p=0.):q=T(d);add(t,bp(rng.standard_normal(len(q)),900,5200)*np.sin(np.pi*q/d)*(.5+.5*np.abs(np.sin(2*np.pi*9*q))),g,p)
def gasp(t,g=.5):q=T(.42);add(t,bp(rng.standard_normal(len(q)),700,4200)*(q/.42)**1.4*np.minimum(1,(.42-q)*30),g);add(t+.45,breath(.5),g*.35)
def step(t,g=.16,p=0.):q=T(.09);add(t,bp(rng.standard_normal(len(q)),160,900)*np.exp(-q*55),g,p);add(t+.03,bp(rng.standard_normal(len(q)),1500,5000)*np.exp(-q*70),g*.25,p)
def click(t,g=.6,p=0.):add(t,snap(),g,p);add(t+.01,thud(),g*.7,p);add(t+.012,rev(key(),.3,.4),g*.4,p)
def tick(t,g=.2,p=0.):add(t,key(),g,p);add(t+.012,snap(),g*.6,p)
def creak(t,g=.05):q=T(.3);add(t,bp(np.sign(np.sin(2*np.pi*(90+40*q)*q)),500,2200)*np.sin(np.pi*q/.3),g,-.2)
def bubble(t,g=.05,p=0.):add(t,drop(300+260*rng.random()),g,p)
def pop(t,g=.8):add(t,rev(noise_(.12,250,2600)*np.exp(-T(.12)*34),.5,.4),g);add(t,thud(),g*.9);add(t+.02,whoosh(.4,300,3600,0),g*.4)
def mumble(a,b,g=.05,p=.2):
    t=a
    while t<b:add(t,noise_(.07,300,1500)*np.hanning(int(.07*sr)),g,p);t+=.10+.05*rng.random()
# every breath on the trace is heard, softer under it
W_=[(0,c['opi'],.10),(c['forgets'],c['pin'],.20),(c['five'],c['give'],.30),(c['gasp']+.6,c['look'],.07),(c['eyes'],c['wakes'],.24),(c['wakes'],c['again'],.12),(c['end'],c['wait'],.07)]
n=int(np.floor(F.ph(0)))
for i in range(n,int(F.ph(D))+1):
    q=np.interp(i,F._PH,F._T)
    for a,b,g in W_:
        if a<=q<b and F.rate(q)>.8:d=.55 if F.rate(q)>9 else .95;add(q,breath(d),g);add(q+d*.95,noise_(d,250,1300)*np.sin(np.pi*T(d)/d)**1.4,g*.7)
# hook
gasp(.02,.6);rustle(.06,.35,.5);creak(.1,.07);add(.12,whoosh(.4,250,2600),.35);add(.58,thud(),.35);mumble(c['talk']+.05,c['why']-.05)
add(c['why']+.2,whoosh(1.,150,1500,0),.24);add(c['why']+1.15,rev(thud(),.7,.7),.6)
for q in(c['why']+1.3,c['nob']+.55):add(q,beep(700,.5)*np.exp(-T(.5)*2),.035)
# the switch: a soft electric tick each time it fires
for a,b in((c['start'],c['opi']),(c['count'],c['slow'])):
    for i in range(int(F.ph(a)),int(F.ph(b))+2):
        q=np.interp(i,F._PH,F._T)
        if a<=q<b:add(q,snap(),.35);add(q,noise_(.3,1500,6000)*np.exp(-T(.3)*14),.10);add(q+.1,whoosh(.35,300,2000),.10)
add(c['tells'],whoosh(.6,200,1800),.2)
s=c['sit1']+.05;add(c['opi'],whoosh(s-c['opi'],250,2200),.25);click(s,.9);add(s,rev(thud(),.6,.6),.7);add(s+.1,whoosh(.5,150,1700,0),.25)
add(c['forgets'],rev(thud(),.6,.6),.4)
rustle(c['pin'],.12,.25);click(c['pin']+.2,.3);add(c['pin']+.2,whoosh(.35,800,4000,0),.14)
for i in range(2):add(c['five']+.05+i*.6,beep(560,.12),.05)
def inject(a,b):
    click(a,.4,.2);add(a+.2,noise_(b-a-.2,900,4200)*np.minimum(1,np.minimum(T(b-a-.2)*8,(b-a-.2-T(b-a-.2))*12)),.10,.2)
    for i in range(int((b-a)*8)):bubble(a+.25+i*.12,.07,-.2)
inject(c['give']+.08,c['wants'])
# the fight
add(c['wants'],whoosh(.6,300,2600),.22)
for i in range(6):add(c['strong']+.05+i*.12,snap(),.35+.05*i,-.2+.08*i);add(c['strong']+.05+i*.12,thud(),.22)
o=c['kick']+.42;add(c['kick'],whoosh(.45,200,3600),.5);pop(o,1.);click(o+.08,.8);add(o+.1,shimmer(.4),.06);add(o+.1,whoosh(.7,400,4000,0),.2,-.6)
gasp(c['gasp']+.02,.8);rustle(c['sits']-.03,.4,.5);creak(c['sits'],.08);add(c['sits']+.35,thud(),.5)
mumble(c['angry'],c['relax'],.13,.2);add(c['angry']+.1,thud(),.4);rustle(c['angry']+.3,.2,.4)
for i in range(6):step(c['relax']+.1+i*.25,.22*(1-i*.12),.1+.07*i)
add(c['relax']+.1,breath(.8),.14);rustle(c['home'],.10,.15);add(c['home'],snap(),.4)
for d in(0,.16):add(c['home']+.60+d,whoosh(.16,900,6000),.45);add(c['home']+.66+d,snap(),.8)
# it lets go
add(c['look'],whoosh(.5,300,2600),.2)
t=c['stay']
while t<c['go']:add(t,key(),.10+.05*rng.random(),rng.uniform(-.3,.3));t+=.09+.05*rng.random()
add(c['opio']-.1,whoosh(1.0,150,1500),.28)
for i in range(22):bubble(c['opio']+.1+i*.15,.055,rng.uniform(-.7,.7))
click(c['go']+.05,.5);add(c['go']+.05,whoosh(.8,400,3600,0),.24,.3);add(c['back'],whoosh(c['down']-c['back'],200,1800),.3,-.2);click(c['down'],1.);add(c['down'],rev(thud(),.8,.8),.9)
add(c['eyes'],whoosh(1.1,150,1700,0),.24)
rustle(c['nobody'],.28,.6);creak(c['nobody']+.2,.06);add(c['nobody']+.68,thud(),.55);add(c['nob'],rev(tone_(90,.6)*np.exp(-T(.6)*5),.6,.6),.4)
t=c['nob']
while t<c['wakes']:tick(t,.20,.4);t+=.5
rustle(c['wakes'],.2,.35);creak(c['wakes']+.1,.05);rustle(c['job'],.12,.2,.4);k=c['keep'];add(k-.02,servo(.3),.12,.3);add(k,whoosh(.32,200,2400),.3,.3);add(k+.3,rev(thud(),.5,.5),.8,.3);add(k+.3,snap(),.5,.3)
t=c['count']
while t<c['again']:tick(t,.32,.3);t+=.25
for i in range(3):add(c['count']+.1+i*.3,key(),.3,-.4)
add(c['slow'],whoosh(.8,150,1700,0),.24);inject(c['again'],c['end'])
gasp(c['end']-.02,.28);mumble(c['thats']+.05,c['wait']-.1,.05);add(c['thats'],whoosh(.25,300,3000),.25);click(c['thats']+.2,.35,.3)
click(c['wait']+.15,.4);add(c['wait']+.15,whoosh(.8,400,3600,0),.18,.3)
for i in range(7):bubble(c['wait']+.2+i*.17,.05,rng.uniform(-.6,.6))
add(D-.42,whoosh(.42,200,3200),.35)
done('/home/claude/px/vid/naloxone/mix.wav',((c['opi'],c['forgets']),(c['wants'],c['gasp']),(c['look'],c['eyes']),(c['wait'],D)))
