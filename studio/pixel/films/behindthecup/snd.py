import sndlib as L;L.load('behindthecup','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;U=rng.uniform
for k in(c['real'],c['so'],c['put'],c['look']+.62,c['lot'],c['cigr']+.36,c['tend'],c['smoke'],c['cup'],c['split'],c['link'],c['big'],c['have'],c['two'],c['fin']):cut(k)
nz=lambda d:rng.standard_normal(int(d*sr))
def cloth(t,d=.4,g=.3,p=0.):add(t,bp(nz(d),300,3200)*np.hanning(int(d*sr))*(.75+.25*np.sin(T(d)*2*np.pi*17)),g,p)
def whump(t,g=.6):add(t,thud(),g);add(t,bp(nz(.25),60,300)*np.exp(-T(.25)*14),g)
def rush(a,b,g=.3,l=180,h=1500):d=b-a;x=bp(nz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*6,(d-k)*8))*(.8+.2*np.sin(2*np.pi*1.7*k)),g)
def cer(d=.10,f=1500):t=T(d);return (.35*np.sin(2*np.pi*(f*t-1800*t*t))*np.exp(-t*85)+bp(nz(d),1800,7000)*np.exp(-t*95))      # ceramic tick
def cupdown(t,g=.6,p=0.):add(t,cer(),g,p);add(t,thud(),g*.6,p);add(t+.035,cer(.06,1900),g*.3,p)
def drops(t,n=6,g=.08):[add(t+i*.05+U(0,.03),drop(U(380,900)),g,U(-.5,.5)) for i in range(n)]
def square(a,b,g=.05):                                      # open air, far murmur, feet
    d=b-a;k=T(d);e=np.minimum(1,np.minimum(k*6,(d-k)*6));add(a,bp(nz(d),220,900)*e*(.8+.2*np.sin(k*7.3)*np.sin(k*4.1)),g);add(a,bp(nz(d),1200,4200)*e,g*.35)
def feet(a,b,g=.10,r=34):
    for t in np.arange(a,b,1/r):add(t+U(0,.02),bp(nz(.03),500,2600)*np.exp(-T(.03)*130),g*U(.4,1),U(-.8,.8))
def fizz(a,b,g=.06):                                        # burning paper
    d=b-a;add(a,bp(nz(d),3000,9000)*np.minimum(1,np.minimum(T(d)*8,(d-T(d))*8))*.5,g);[add(t,key(),g*2.2*U(.3,1),U(-.4,.4)) for t in np.arange(a,b,.05) if rng.random()<.5]
def chalk_(a,b,g=.4):
    d=b-a;k=T(d);add(a,bp(nz(d),1700,6500)*(.55+.45*np.sin(2*np.pi*31*k)*np.sin(2*np.pi*7*k))*np.minimum(1,np.minimum(k*20,(d-k)*14)),g);[add(t,key(),g*.7,U(-.2,.2)) for t in np.arange(a,b,.07)]
def rope(t,d=.4,g=.25,p=0.):k=T(d);add(t,bp(nz(d),350,1500)*(.5+.5*np.sign(np.sin(2*np.pi*(26+14*k)*k)))*np.hanning(int(d*sr)),g,p)
def rise(t,d=.5,g=.14):k=T(d);add(t,bp(nz(d),300,1700)*(k/d)**1.5*np.minimum(1,(d-k)*30),g);add(t+d,thud(),g*2.2)
# hook
cloth(0,.35,.3,.2);square(0,c['real'],.05);add(.16,whoosh(.26,300,3600),.7);whump(.40,1.25);add(.40,snap(),1.);add(.405,rev(thud(),.6,.45),.5)
for i in range(9):add(.43+i*.042,cer(.06,1500+80*(i%3)),.42*(1-i/10),(-.2,.2)[i%2])
drops(.46,9,.10)
# paper
for i in(0,1,2):t=c['real']+.12+i*.13;add(t-.10,whoosh(.16,700,4500),.35);add(t,thud(),.45);add(t,bp(nz(.09),900,5000)*np.exp(-T(.09)*45),.4)
rise(c['real']+.45,.45)
cloth(c['so']+.25,.6,.30);add(c['down']+.45,cer(),.35)
# the crowd runs in
square(c['put'],c['look']+.6,.09);feet(c['put'],c['put']+1.35,.16,46);cloth(c['put'],.7,.18);add(c['look']+.05,whoosh(.62,220,3800),.65)
square(c['look']+.6,c['lot'],.05);cloth(c['look']+.7,.5,.24);fizz(c['look']+.8,c['cigr']+.36,.07);add(c['lot']+.02,whoosh(.25,400,3000),.4);cloth(c['lot']+.05,.3,.3);add(c['cigr'],breath(.35,0),.12)
square(c['cigr']+.36,c['tend'],.10);fizz(c['cigr']+.4,c['tend'],.10);add(c['cigr']+.36,whoosh(.6,220,2400,0),.4)
for i,x in enumerate((c['drink']+.02,c['more']-.02,c['more']+.26,c['more']+.50)):add(x-.03,whoosh(.15,500,3000),.28);cupdown(x+.12,.85,(-.1,.3,-.2,.25)[i]);drops(x+.15,2,.05)
fizz(c['tend'],c['smoke'],.05)
# down the windpipe ; coffee goes the other way
add(c['smoke']+.02,breath(1.55,0),.34);rush(c['smoke']+.1,c['cup'],.34,240,2400);fizz(c['goes'],c['cup'],.06)
for i in range(9):add(c['smoke']+.55+i*.12,drop(U(260,420)),.13,.25)
add(c['lung'],breath(.5),.22);whump(c['lung'],.35)
cupdown(c['cup']+.14,.45,.3);fizz(c['cup'],c['split'],.06);square(c['cup'],c['split'],.04)
# chalk
square(c['split'],c['link'],.08);chalk_(c['line']-.02,c['line']+.68,.55);feet(c['line']+.25,c['line']+1.2,.17,46);add(c['this'],thud(),.45,-.4);add(c['this'],snap(),.4,-.4);add(c['that']+.02,whoosh(.45,250,2300),.35);add(c['never']-.15,thud(),.45,.4);add(c['never']-.15,snap(),.4,.4)
feet(c['comp']+.05,c['comp']+.95,.16,40);add(c['comp']+.05,whoosh(.55,250,2600),.35);add(c['among']-.05,thud(),.4);rise(c['among']+.35,.95,.16);[add(c['nodiff']+.12+i*.028,key(),.22,-.6+.05*i) for i in range(24)]
# puppets
for i in range(5):add(c['link']+.10+i*.085,bp(nz(.05),1400,5200)*np.exp(-T(.05)*80),.38,-.2+.1*i)
rope(c['link']+.1,.5,.2);add(c['reason'],whoosh(.18,500,3500,0),.3)
for d in(0,.16):add(c['wrong']+.01+d,whoosh(.16,900,6000),.45);add(c['wrong']+.07+d,snap(),.8)
for i in range(6):add(c['wrong']+.16+i*.05,bp(nz(.05),1300,5000)*np.exp(-T(.05)*80),.35*(1-i/9),U(-.3,.3))
add(c['wrong']+.62,thud(),.4)
add(c['some']-.05,whoosh(1.15,120,1300),.75);add(c['some']+.1,rev(breath(.9),.8,.5),.22)
for i,t in enumerate(np.arange(c['some']+.75,c['big']-.2,.36)):rope(t,.32,.24,(-.35,.35)[i%2]);add(t+.1,cer(.05,1500),.12,-.3)
whump(c['pull']-.05,.4);whump(c['name'],.75);add(c['name'],snap(),.5)
# bigger study
square(c['big'],c['have'],.13)
for d in(.40,.80):whump(c['big']+d,.6);feet(c['big']+d,c['big']+d+.28,.2,90);add(c['big']+d-.12,whoosh(.25,300,3000),.4)
rise(c['sure'],c['wans']-c['sure'],.16);[add(t,key(),.30) for t in np.linspace(c['sure'],c['wans'],14)];add(c['wans'],snap(),.6)
# split, then the coin
square(c['have'],c['two'],.08);chalk_(c['have']+.05,c['have']+.45,.45);feet(c['have']+.12,c['have']+.85,.17,46)
def clink(d=.22):t=T(d);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*(26+8*i)) for i,f in enumerate((3170,4730,6890)))/3+.6*bp(nz(d),3000,9000)*np.exp(-t*120)
add(c['coin']+.05,clink(),.42);[add(t,bp(nz(.05),1500,6000)*np.hanning(int(.05*sr)),.30,(-.2,.2)[i%2]) for i,t in enumerate(np.arange(c['coin']+.12,c['who'],.092))];add(c['who']+.02,clink(),.45);add(c['who']+.02,thud(),.4);feet(c['flip']+.05,c['flip']+1.0,.18,46)
# the car
d=c['fin']-c['two']+.1;k=T(d);eng=bp(np.sign(np.sin(2*np.pi*(43+3*np.sin(k*5))*k))+.7*nz(d),60,420)*(.8+.2*np.sin(2*np.pi*11*k))*np.minimum(1,np.minimum(k*8,(d-k)*8));add(c['two']-.05,eng,.17);rush(c['two'],c['fin'],.24,300,2600)
for t in np.arange(c['two']+.2,c['fin'],.55):add(t,thud(),.28);add(t+.05,cer(.05,1500),.18,-.3)
add(c['ask']+.02,whoosh(.4,300,3000),.45);add(c['drv'],thud(),.6);add(c['drv'],breath(.4,0),.14)
# last sip
square(c['fin'],D,.05);cloth(c['fin']+.1,.6,.28,.2);fizz(c['fin'],c['bad']+.5,.05);add(c['bad']+.12,whoosh(1.2,180,1700,0),.40,-.4);cloth(c['bad']+.2,.7,.22,-.4);add(D-.55,cloth(D-.55,.4,.16) or T(.01)*0,0)
done('/home/claude/px/vid/behindthecup/mix.wav',((c['smoke'],c['cup']),(c['some'],c['big'])))
