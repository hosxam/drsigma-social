import sys,math;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('coldkitchen','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;LOOP=D-.42
for k in('four','ster','year','above','every','down','came','saw','cold','now','stove','fever','body','none','vom','press','bug','ask','emer','dont','mus','flu','been','doc','warm','felt','that'):cut(c[k])
nz=lambda d:rng.standard_normal(int(d*sr));T_=lambda d:np.arange(int(d*sr))/sr
def cloth(t,d=.3,g=.3,p=0.):add(t,bp(nz(d),600,4200)*np.hanning(int(d*sr)),g,p)
def rush(a,b,g=.3,l=180,h=1500):d=b-a;x=bp(nz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*7,(d-k)*6)),g)
def bub(t,g=.06,p=0.):add(t,drop(320+rng.random()*420),g,p)
def bubs(a,b,n,g=.05):[bub(a+(b-a)*i/n+rng.uniform(0,.05),g*rng.uniform(.6,1.2),rng.uniform(-.5,.5)) for i in range(n)]
def tick(t,g=.4,p=0.):add(t,key(),g,p);add(t,bp(nz(.03),2200,8000)*np.exp(-T_(.03)*160),g*.8,p)
def clack(t,g=.7,p=0.):add(t,thud(),g,p);add(t+.003,bp(nz(.07),1500,6500)*np.exp(-T_(.07)*70),g*.9,p);add(t+.003,snap(),g*.5,p)
def metal(t,g=.5,p=0.):x=nz(.45);add(t,sum(bp(x,f*.985,f*1.015)*np.exp(-T_(.45)*(9+i*4)) for i,f in enumerate((410,930,1710,2650)))*2.2,g,p)
def paper(t,g=.35,p=0.):add(t,bp(nz(.16),1500,7000)*np.hanning(int(.16*sr)),g,p)
def flame(a,b,g0,g1):d=b-a;x=bp(nz(d),90,700)*(.75+.25*np.sin(2*np.pi*9*T_(d)+2*np.sin(2*np.pi*2.3*T_(d))));k=np.linspace(0,1,len(x));add(a,x*(g0+(g1-g0)*k)*np.minimum(1,np.minimum(k*d*12,(1-k)*d*12)),1.)
def wind(a,b,g=.2):d=b-a;x=bp(nz(d),300,900)*(.6+.4*np.sin(2*np.pi*.7*T_(d)));add(a,x*np.hanning(len(x))**.5,g)
def crossed(t):[add(t+j*.16,bp(nz(.12),900,5200)*np.hanning(int(.12*sr)),.6) for j in(0,1)]
def ice(a,b,n=16,g=.25):[tick(a+(b-a)*(i/n)**.8,g*rng.uniform(.4,1.1),rng.uniform(-.6,.6)) for i in range(n)]
# bin, fold, floor
cloth(.0,.25,.3);clack(.30,1.);metal(.32,.75);tick(.41,.3);cloth(.5,.4,.25)
a=c['four'];cloth(a+.36,.7,.55);clack(a+1.0,.8);cloth(a+1.05,.4,.4);add(c['why'],breath(.7),.26)
# palm, year
a=c['ster'];add(a,whoosh(.25,400,2600),.3);clack(a+.24,.5);paper(a+.15,.25);[bub(a+.8+i*.05,.14) for i in range(4)]
for i in range(12):tick(c['year']+.14+i*.072,.42,-.3+.05*i)
rush(c['above']+.3,c['adr'],.3,150,1200);[bub(c['above']+.6+i*.2,.10) for i in range(6)];add(c['adr'],whoosh(.4,200,1800),.25);rush(c['kit']-.2,c['kit']+.4,.34,200,2200);metal(c['kit']+.36,.25)
# lit kitchen
flame(c['kit']+.3,c['every'],.30,.24);bubs(c['kit']+.3,c['holds'],16,.13);[bub(c['makes']+i/9.,.16,.05*i) for i in range(12)];tick(c['makes']+.1,.4);rush(c['holds']+.1,c['every'],.18,120,700);bubs(c['holds'],c['every'],10,.10)
for i in range(4):paper(c['every']+.05+i*.30,.3,.1);paper(c['down']+.05+i*.26,.34,-.2+.15*i);tick(c['down']+.62+i*.1,.25)
rush(c['down'],c['came'],.24,200,1600)
# boxes
a=c['came']
for i in range(8):clack(a+.27+i*.19,.55+.05*(i%3),.25);add(a+.12+i*.19,whoosh(.16,300,2000),.16,.3)
flame(c['came'],c['saw'],.2,.2);bubs(c['saw'],c['noord'],14,.13);paper(c['noord']+.05,.4);crossed(c['noord']+.28);rush(c['noord']+.4,c['cold'],.12,120,600)
# out
a=c['cold'];flame(a,a+.75,.42,.05);add(a+.70,hiss(.5),.28);tick(a+.72,.5);ice(a+.5,c['now']+.1,22,.32);wind(a+.4,c['fever'],.34)
a=c['now'];[(cloth(a+.32+i*.10,.12,.22,.4),tick(a+.34+i*.10,.2,.4)) for i in range(8)]
for i in(0,1):tick(c['stove']+.22+i*.38,.8);add(c['stove']+.23+i*.38,snap(),.7);add(c['stove']+.25+i*.38,hiss(.18),.14)
# fever, alarm, nothing
a=c['fever'];add(a+.02,whoosh(.25,400,2500),.26);[tick(a+.22+i*.07,.22+.03*i,.4) for i in range(8)];add(a+.2,breath(.7),.25)
a=c['body'];n=int((c['none']-a)*17)
for i in range(n):metal(a+.03+i/17.,.36*(1-.3*(i%2)),-.05)
[paper(a+.3+i*.34,.35) for i in range(3)]
metal(c['none']+.08,.32);wind(c['none'],c['vom']+.1,.3);clack(c['none']+.1,.3)
a=c['vom'];add(a+.1,breath(.5),.4);cloth(a+.05,.35,.3);metal(a+.3,.16)
a=c['press'];add(a+.2,thud(),.6);[tick(a+.3+i*.075,.4-.015*i) for i in range(12)];rush(a+.2,c['bug'],.24,60,300);cloth(a+.5,.3,.2)
add(c['bug']+.06,thud(),.45);crossed(c['ask']-.42);cloth(c['ask'],.2,.2);metal(c['ask']+.05,.3);add(c['emer'],thud(),.8);add(c['emer']+.42,thud(),.7);add(c['emer']+.1,breath(.6),.25)
# treat
a=c['dont'];add(a,whoosh(.3,300,2400),.3);tick(a+.25,.45);a=c['hydro'];add(a-.02,whoosh(.34,300,3000),.45);clack(a+.29,.75);tick(a+.33,.4);tick(c['mg'],.4)
a=c['mus'];add(a+.02,whoosh(.25,800,4200),.3);add(a+.24,snap(),.8);rush(a+.28,c['vein'],.26,300,1600);bubs(a+.3,c['flu'],9,.11);add(c['vein']+.18,snap(),.8);rush(c['vein']+.2,c['flu'],.2,300,1500)
a=c['flu'];add(a,whoosh(.3,200,1800),.35);clack(a+.27,.55);[bub(a+.3+i/12.6,.24) for i in range(int((c['been']-a-.35)*12.6))]
# steps
clack(c['been']+.15,.4);add(c['just']+.02,whoosh(.28,300,2600,0),.4);clack(c['just']+.33,.65)
for i in range(5):clack(c['come']+.14+i*.17,.62-.10*i,-.4+.2*i)
cloth(c['doc']+.08,.35,.22);tick(c['doc']+.3,.2)
a=c['warm'];tick(a+.02,.7);add(a+.05,snap(),.5);flame(a+.06,c['felt']+.05,.10,.42);bubs(a+.5,c['felt'],7,.12);ice(a+.1,a+.8,8,.14)
cloth(c['felt']+.05,.4,.3);add(c['felt']+.15,breath(.6),.16);cloth(c['that']+.1,.4,.3);tick(c['that']+.3,.25);cloth(LOOP-.2,.3,.25);add(LOOP,rev(whoosh(.36,400,2600,0),.4,.3),.24)
done('/home/claude/px/vid/coldkitchen/mix.wav',[(c['above'],c['kit']),(c['down'],c['came']),(c['stove'],c['fever'])])
