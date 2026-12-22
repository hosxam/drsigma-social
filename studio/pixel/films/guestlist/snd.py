import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('guestlist','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F,math
c=C;U=rng.uniform
for k in F.CUTS:cut(c[k] if isinstance(k,str) else k)
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def crowd(d,fi=.05,fo=.3):
    t=T(d);n=rng.standard_normal(len(t));w=.6+.4*np.sin(2*np.pi*.9*t)*np.sin(2*np.pi*2.3*t+1);return (bp(n,250,800)+.45*bp(np.roll(n,777),900,2300)*(.5+.5*np.sin(2*np.pi*3.7*t)))*w*np.minimum(1,np.minimum(t/fi,(d-t)/fo))
def step():t=T(.07);return .6*np.sin(2*np.pi*(120*t-300*t*t))*np.exp(-t*50)+.4*bp(rng.standard_normal(len(t)),400,1700)*np.exp(-t*70)
def clink(t,g=.2,p=0.):n=T(.05);add(t,bp(rng.standard_normal(len(n)),2600,8000)*np.exp(-n*110),g,p)
def smash(t,p=.3,g=1.):
    add(t,rev(nz(.30,1400,9000,16),.5,.4),1.0*g,p);add(t,thud(),.7*g,p);add(t,snap(),.8*g,p)
    for i in range(16):clink(t+.04+U(0,.5)**1.4,U(.12,.35)*g,p+U(-.3,.3))
def stamp_(t,p=0.):add(t,thud(),1.,p);add(t,nz(.10,250,1500,36),.6,p);add(t,snap(),.5,p)
def steps(a,b,n):
    for t in np.sort(U(a,b,n)):add(t,step(),U(.12,.24),U(-.7,.7))
def count(a,d,n):
    for i in range(n):add(a+d*(i+.5)/n,key(),.30,-.5+i/n)
# hook
add(0,crowd(.40,.01,.06),.42);add(.02,whoosh(.32,500,4200),.35,.3);smash(.36);add(.50,breath(.35),.30);add(.98,nz(.18,160,800,16),.35);add(.40,crowd(1.0,.5,.3),.10)
# the wave
for i,t in enumerate(sorted(F.TS[F.TS<1e8])[1:]):add(t,drop(300+U(0,160)),.14,U(-.6,.6));add(t,breath(.16),.10,U(-.6,.6))
add(c['mid'],whoosh(.8,200,2400,0),.35);add(c['mid']+.3,crowd(c['which']-c['mid']-.3,.4,.2),.20)
# dishes under the lamp
q=(c['blames']-c['which'])/6.4
for i in range(7):
    t=c['which']+.02+i*q
    if t<c['blames']-.1:add(t,snap(),.5,(-.4,.4,-.4,.4)[i%4]);clink(t+.03,.18,(-.4,.4,-.4,.4)[i%4])
# the card slams, the bird sweats
add(c['blames'],hiss(1.2),.05);stamp_(c['blames']+.42)
for i in range(9):add(c['blames']+.62+i*.075,drop(700+U(0,400)),.07,U(-.4,.4))
add(c['most'],crowd(c['walk']-c['most'],.1,.2),.16)
for i in range(5):clink(c['most']+.2+i*.27,.20,U(-.5,.5))
add(c['walk']+.08,whoosh(.75,250,3000),.50);add(c['walk']+.8,crowd(c['only']-c['walk']-.8,.2,.2),.15);clink(c['walk']+1.2,.3,.4);clink(c['walk']+1.6,.2,-.4)
stamp_(c['they']+.42)
for d in(0,.16):add(c['they']+.68+d,whoosh(.16,900,6000),.42);add(c['they']+.74+d,snap(),.8)
# lamps: sick side, then well side
add(c['only']+.03,snap(),.6,-.3)
for i in range(7):add(c['only']+.14+.09*i,drop(420+U(0,120)),.08,U(-.5,.5))
add(c['half']+.17,snap(),.8,.3);add(c['half']+.17,rev(thud(),.6,.5),.6,.3);add(c['half']+.2,whoosh(.4,300,2400),.25)
# paper and pen
t=T(.55);add(c['list']+.02,bp(rng.standard_normal(len(t)),900,5200)*(.5+.5*np.sin(2*np.pi*23*t))*np.sin(np.pi*t/.55),.40)
a,b=c['list']+.45,c['split']-.12;t=a
while t<b:k=cl_=min(1,(t-a)/(b-a));add(t,nz(.045,1600,5200,55),.30,.4+U(-.1,.1));t+=.105-.065*math.sin(math.pi*k)
add(c['list']+.75,swish(c['split']-c['list']-.9,500,2600),.22)
# the room splits
add(c['split']+.05,whoosh(.5,150,1500),.55);add(c['split']+.50,rev(thud(),.7,.5),.9);clink(c['split']+.52,.35);steps(c['split']+.2,c['didnt']+.35,60)
for k,p in(('ate1',-.5),('didnt',.5)):add(c[k]+.06,snap(),.9,p);add(c[k]+.07,nz(.12,300,1600,28),.4,p)
add(c['try_'],swish(.2,400,2500),.4);add(c['try_']+.14,thud(),.6);add(c['try_']+.78,whoosh(.28,500,3000),.25)
count(c['both']-.05,.5,8);add(c['both']+.45,thud(),.6,-.4);add(c['both']+.45,thud(),.6,.4)
# bars up
for i in range(6):add(c['free']+.06+i*.02,nz(.08,900,4200,40),.25)
t=T(.36);add(c['free']+.26,bp(rng.standard_normal(len(t)),300,2200)*(.6+.4*np.sign(np.sin(2*np.pi*34*t)))*np.sin(np.pi*t/.36),.55);add(c['free']+.60,rev(nz(.2,700,3600,18),.6,.6),.7);add(c['free']+.68,swish(.4,1500,6000),.16)
# potato salad
add(c['now'],swish(.2,400,2500),.4);add(c['now']+.14,thud(),.6);clink(c['now']+.15,.3);add(c['now']+.78,whoosh(.28,500,3000),.25);steps(c['now']+.2,c['n40']+.05,60)
count(c['n40'],.55,40);add(c['n40']+.56,thud(),.6,-.4);count(c['n30'],.55,30);add(c['n30']+.56,thud(),.8,-.4);add(c['n30']+.56,snap(),.5,-.4);count(c['n20'],.55,20);add(c['n20']+.56,thud(),.6,.4);count(c['n2']+.05,.35,2);add(c['n2']+.42,thud(),.6,.4)
add(c['three'],whoosh(.38,300,2600),.40,-.3);add(c['three']+.32,snap(),.8,-.3);add(c['one10'],whoosh(.38,300,2600),.40,.3);add(c['one10']+.32,snap(),.8,.3)
for i in range(15):add(c['rates']+.05+.55*(i+1)/15,nz(.05,240,1300,60),.34,-.4)
for i in range(2):add(c['rates']+.17+.28*(i+1),nz(.05,240,1300,60),.34,.4)
add(c['rates']+.60,rev(thud(),.4,.4),.8,-.4)
add(c['susp'],whoosh(.25,400,3600),.4);add(c['susp']+.20,rev(thud(),.8,.7),1.1);add(c['susp']+.2,snap(),.8)
# clock ticks, faster while the hands run
a=c['clock'];t=a+.05
while t<c['toxin']-.1:add(t,nz(.025,2200,6000,160),.55,-.15 if int(t*50)%2 else .15);add(t+.004,nz(.03,500,1500,120),.35);t+=.085 if a+.25<t<c['few']+.95 else .25
add(c['few']+.95,rev(thud(),.7,.6),.8)
# into the salad
add(c['toxin']+.05,whoosh(.45,140,1500),.55)
for i in range(16):add(c['toxin']+.5+i*.11,drop(240+U(0,260)),.10,U(-.7,.7));add(c['toxin']+.55+i*.11,nz(.05,4000,9000,70),.10,U(-.7,.7))
for i in range(28):add(c['lab']+.05+i*.048,nz(.02,3500,8000,150),.10,.5)
add(c['lab']+.1,servo(.5),.05)
# lid, jar, phone
h=c['stop']+.42;add(c['stop'],whoosh(.42,300,2800),.4);add(h,rev(nz(.35,900,5200,14),.6,.5),.8);add(h,thud(),.9);clink(h+.05,.4);clink(h+.10,.25)
z=c['sample']+.45;add(c['sample']+.02,swish(.35,300,2000),.35);add(z-.02,thud(),.7);clink(z,.45)
for i in range(3):add(z-.18+i*.05,nz(.05,1200,4200,50),.3)
for t in np.arange(c['report'],c['sixty']-.1,1/2.2):
    d=T(.24);add(t,np.sign(np.sin(2*np.pi*138*d))*np.minimum(1,np.minimum(d,.24-d)*60)*.5+bp(rng.standard_normal(len(d)),200,900)*.5,.16)
add(c['report']+.22,thud(),.5)
# end
add(c['sixty'],crowd(c['inn']-c['sixty'],.1,.1),.16);add(c['bowl'],swish(.2,400,2500),.4);add(c['bowl']+.16,rev(thud(),.6,.5),1.);clink(c['bowl']+.17,.35)
add(c['inn']+.30,swish(.34,1500,7000),.22);add(c['inn']+.62,snap(),.6);clink(c['inn']+.63,.3)
add(F.LOOP,crowd(D-F.LOOP,.05,.02),.38)
done('/home/claude/px/vid/guestlist/mix.wav',((c['toxin']+.4,c['lab']),))
