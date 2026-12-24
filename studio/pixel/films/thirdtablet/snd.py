import sndlib as L;L.load('thirdtablet','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;END=D-.40
for k in('perf','hurt','bought','why','this','runs','first','opens','second','lowers','didnt','only','ask','withh','para','already','check','each','got'):cut(c[k])
def nb(d,l,h):t=T(d);return bp(rng.standard_normal(len(t)),l,h)
def env(d,a=6,b=6):q=T(d);return np.minimum(1,np.minimum(q*a,(d-q)*b))
def bubbles(a,b,r=7,g=.05,f=260):
    t=a
    while t<b:add(t,drop(f+280*rng.random()),g,rng.uniform(-.6,.6));t+=rng.uniform(.5,1.5)/r
def rustle(t,g=.2,d=.4,p=0.):q=T(d);add(t,nb(d,900,5200)*np.sin(np.pi*q/d)*(.5+.5*np.abs(np.sin(2*np.pi*9*q))),g,p)
def beats(a,b,g=.5):
    q=np.ceil(a*1.05)/1.05
    while q<b-.1:add(q,thud(),g);add(q+.16,thud(),g*.5);q+=1/1.05
def stream(a,b,g=.2,l=160,h=1100):d=b-a;q=T(d);add(a,nb(d,l,h)*env(d)*(.55+.45*np.abs(np.sin(np.pi*1.05*q))**2),g)
def sea(a,b,g=.16):d=b-a;q=T(d);add(a,nb(d,250,2600)*env(d,4,5)*(.45+.55*np.sin(2*np.pi*.35*q+.6)**2),g)
def click(t,g=.8):add(t,nb(.03,1800,7000)*np.exp(-T(.03)*170),g);add(t+.004,thud(),g*.45)     # a hard tablet landing
def tabl(t,g=.8):
    click(t,g)
    for i,d in enumerate((.12,.20,.26)):click(t+d,g*(.45-.12*i))
def box(t,g=1.):add(t,thud(),.8*g);add(t,nb(.12,300,2400)*np.exp(-T(.12)*34),.6*g);add(t+.01,snap(),.5*g)
def creak(a,d=.8,g=.3):
    n=int(d*16)
    for i in range(n):add(a+i*d/n,nb(.045,500,2600)*np.exp(-T(.045)*70),g*(.6+.5*(i%2)))
def slash(t):add(t,whoosh(.16,900,6000),.40);add(t+.06,snap(),.7);add(t+.20,snap(),.6)
def drops(a,b,r=6,g=.10):
    t=a
    while t<b:add(t,drop(620+240*rng.random()),g*rng.uniform(.6,1),rng.uniform(-.4,.4));t+=rng.uniform(.6,1.4)/r
# hook
add(.0,whoosh(.34,600,7000),.5);tabl(.36,1.25);add(.36,rev(thud(),.4,.4),.9);creak(.38,.35,.4);add(.40,whoosh(.45,200,2200),.35)
sea(c['perf'],c['bought'],.22);add(c['perf']+.05,whoosh(.2,500,4000),.3,.4);add(c['perf']+.44,snap(),.8)
rustle(c['hurt']+.05,.4,.5);q=c['hurt']+.2
while q<c['bought']-.1:add(q,rev(thud(),.4,.4),.5);q+=.5
add(c['hurt']+.25,breath(.4,1),.22)
rustle(c['bought'],.5,.45,.3);box(c['bought']+.16,.7);add(c['bought']+.18,whoosh(.2,400,4200),.3);box(c['bought']+.36,.6);tabl(c['third']+.16,.9)
beats(c['why'],c['this'],.55);add(c['why']+.05,whoosh(.4,200,3600),.4);add(c['kid'],whoosh(.7,150,1600,0),.35);add(c['kid']+.3,rev(thud(),.6,.6),.8)
add(c['this']+.3,whoosh(.95,150,4200),.55);beats(c['this'],c['runs'],.4)
# the filter
for a,b in((c['runs'],c['first']),(c['opens'],c['second']),(c['lowers'],c['that'])):stream(a,b,.26);beats(a,b,.45);drops(a,b,7,.10)
for k in('blood','leaves','press','less','makes','holds'):add(c[k]-.05,whoosh(.4,300,3600),.26)
stream(c['blood']+.1,c['leaves'],.18,300,2200);stream(c['leaves']+.1,c['first'],.18,300,2200)
for k in('first','second'):add(c[k],whoosh(.22,500,6000),.4);tabl(c[k]+.20,1.1);add(c[k]+.20,rev(thud(),.4,.4),.8);add(c[k]+.38,snap(),.5)
creak(c['opens']+.1,.55,.36);add(c['opens']+.1,whoosh(.6,150,1500),.4);add(c['press']+.15,whoosh(.7,120,1300,0),.32)
d=.9;q=T(d);add(c['lowers']+.12,nb(d,180,1500)*env(d,8,5)*(.6+.4*np.sin(2*np.pi*7*q)),.55);bubbles(c['lowers']+.15,c['lowers']+1.0,14,.12,170)
for i in range(12):add(c['makes']+.05+i*.075,nb(.03,3000,8000)*np.exp(-T(.03)*150),.20,rng.uniform(-.4,.4))
for i in range(5):add(c['holds']+.06+i*.09,snap(),.8);add(c['holds']+.06+i*.09,thud(),.45)
stream(c['that'],c['tight'],.28);beats(c['that'],c['tight'],.5)
add(c['ibu']-.04,whoosh(.2,500,6000),.42,.4);tabl(c['ibu']+.16,.9);add(c['ibu']+.15,whoosh(.5,600,5200),.3)
for i in range(5):t_=c['off']-.02+i*.085;add(t_,snap(),1.0);add(t_,nb(.09,900,6000)*np.exp(-T(.09)*45),.5)
stream(c['tight'],c['didnt'],.12,300,1500);creak(c['tens']-.10,.55,.55);add(c['tens']+.40,rev(thud(),.6,.5),1.1);beats(c['tight'],c['didnt'],.28)
add(c['wayout']+.05,whoosh(.5,200,2200),.32,.4);add(c['tank']-.05,whoosh(.35,300,3200),.3,-.4);bubbles(c['tank']+.1,c['slack'],5,.10,170)
add(c['slack']+.05,whoosh(.9,100,1500,0),.55);add(c['goes']+.1,breath(.8,0),.40);add(c['goes']+.45,rev(thud(),.7,.6),.9)
for i,d in enumerate((.0,.22,.52)):add(c['slack']+.15+d,drop(560),.14-.03*i)
# people
rustle(c['didnt']+.1,.30,.5,-.4);add(c['didnt']+.30,whoosh(.25,500,4200),.28,-.4);rustle(c['didnt']+.6,.35,.3,-.4)
add(c['only']+.04,snap(),.8);rustle(c['only']+.04,.35,.25);slash(c['said']+.02)
rustle(c['ask'],.45,.4,-.3);add(c['ask']+.1,whoosh(.25,400,3600),.28,.4);rustle(c['ask']+.45,.45,.6);creak(c['ask']+.5,.45,.18);box(c['nobody']+.17,.7)
add(c['keep'],whoosh(.42,500,6000),.42);add(c['keep']+.42,rev(thud(),.5,.5),1.0);click(c['keep']+.42,1.1);add(c['keep']+.46,whoosh(.5,300,4200),.35,.5)
add(c['para'],whoosh(.18,400,4500),.3);box(c['para']+.18);tabl(c['para']+.44,.7);tabl(c['para']+.52,.6)
for i in range(3):add(c['three']-.35+(i+1)*.12,snap(),.7)
slash(c['stop']+.02);add(c['pain'],whoosh(.42,400,6000),.5,.4);click(c['pain'],.5)
stream(c['check']+.1,c['each'],.24);drops(c['check']+.35,c['each'],9,.13);creak(c['check']+.1,.5,.28);add(c['check']+.12,whoosh(.25,400,4800),.3,.4);add(c['check']+.34,nb(.05,2600,9000)*np.exp(-T(.05)*120),.35);beats(c['check'],c['each'],.45)
for i in range(3):add(c['each']+.02+i*.26,whoosh(.16,500,5000),.28);click(c['each']+.17+i*.26,.6);add(c['each']+.36+i*.26,snap(),.45)
for i,d in enumerate((.24,.46,.74)):tabl(c['got']+d,.9);add(c['got']+d,rev(thud(),.4,.4),.6+.2*i)
add(c['got']+.7,whoosh(.8,100,1500,0),.45);add(c['got']+1.05,breath(.7,0),.25);add(END,whoosh(.40,500,6500),.45)
done('/home/claude/px/vid/thirdtablet/mix.wav',((c['why'],c['first']),(c['opens'],c['second']),(c['lowers'],c['didnt']),(c['check'],c['each'])))
