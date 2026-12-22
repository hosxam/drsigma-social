import sndlib as L;L.load('twostrips','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;RR=60/190.;SHK=round((c['shk']+.02)/RR)*RR;SHK2=round(39.40/RR)*RR
for k in('same','short','mid','fill','speed','first','warm','blow','flat','nerve','brk','ifnot','second','grey','drugs','pulse','sed','give','timed','num'):cut(c[k])
def nz(d,l,h):return bp(rng.standard_normal(int(d*sr)),l,h)
def beeps(a,b,g=.05,p=0.,f=880):
    n=int(np.ceil(a/RR))
    while n*RR<b:add(n*RR,beep(f,.045),g,p);n+=1
def hearts(a,b,g=.2,rr=RR,t0=0.,two=False):
    n=int(np.ceil((a-t0)/rr))
    while t0+n*rr<b:
        q=t0+n*rr;add(q,thud(),g)
        if two:add(q+.28,thud(),g*.55)
        n+=1
def bubs(a,b,rate,g=.045):
    t=a
    while t<b:add(t,drop(300+rng.random()*420),g*(.6+.8*rng.random()),rng.uniform(-.6,.6));t+=(.5+rng.random())/rate
def rustle(t,g=.2,d=.4,p=0.):q=T(d);add(t,nz(d,900,5200)*np.sin(np.pi*q/d)*(.5+.5*np.abs(np.sin(2*np.pi*9*q))),g,p)
def crossout(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+d+.06,snap(),.8)
def blow(t,d,g=.3,p=0.):q=T(d);add(t,nz(d,700,3600)*np.minimum(1,q*7)*np.minimum(1,(d-q)*9)*(.8+.2*np.sin(2*np.pi*17*q)),g,p)
def shock(t,g=1.,p=0.):add(t,zap(),.85*g,p);add(t,rev(thud(),.8,.7),1.25*g,p);add(t+.02,nz(.4,80,500)*np.exp(-T(.4)*9),.7*g,p)
def charge(a,b,g=.07):d=b-a;q=T(d);add(a,bp(np.sin(2*np.pi*(260*q+520*q*q/d)),300,3000)*np.minimum(1,q*4)*np.minimum(1,(d-q)*30),g)
def motor(a,b,g=.12):d=b-a;q=T(d);add(a,nz(d,260,1300)*np.minimum(1,np.minimum(q*5,(d-q)*5))*(.75+.25*np.sin(2*np.pi*5*q)),g)
# two screens slam in
add(.0,whoosh(.18,300,3800),.5);add(.16,rev(thud(),.4,.4),1.0);add(.17,snap(),.9);add(.19,nz(.12,500,3000)*np.exp(-T(.12)*34),.5)
beeps(.3,SHK-.1,.055);charge(c['gets']+.1,SHK-.02);add(c['gets']-.05,whoosh(.35,300,2600),.25,.4);shock(SHK,1.,.3);rustle(SHK+.05,.3,.5,.4);beeps(SHK+.3,c['same'],.04,-.5)
add(c['other']-.05,whoosh(.35,300,2600),.25,-.4);blow(c['blow0'],1.15,.26,-.3);add(c['why'],thud(),.5);beeps(c['same'],c['short'],.05)
add(c['same']+.28,whoosh(.45,400,3200),.35);add(c['same']+.72,snap(),.8);add(c['same']+.72,thud(),.5)
# round the ring
add(c['short']+.2,whoosh(.9,160,2200),.36);hearts(c['short'],c['fill'],.20)
n=int(np.ceil(c['mid']/RR))
while n*RR<c['fill']-.1:q=T(.28);add(n*RR,nz(.28,1200,7000)*np.exp(-((q-.10)/.06)**2),.13,.5*(-1)**n);n+=1
# filling
t0=c['fill']+.02;hearts(c['fill'],c['speed'],.42,.80,t0,True);[add(t0+.32+i*.8,nz(.46,240,1300)*np.hanning(int(.46*sr)),.26) for i in range(3)];bubs(c['fill'],c['speed'],14,.05)
hearts(c['speed'],c['first'],.34);bubs(c['speed'],c['so'],9,.035);add(c['hardly'],whoosh(.4,300,2400),.2)
n=int(np.ceil(c['so']/RR))
while n*RR<c['first']-.1:add(n*RR+.05,nz(.14,400,2400)*np.hanning(int(.14*sr)),.13);n+=1
for i in range(6):add(c['so']+.15+i*.12,key(),.35,.4)
# first man
beeps(c['first'],c['bird'],.03);rustle(c['first']+.2,.10,.4)
q=c['bird']
while q<c['time']+.35:add(q,nz(.05,300,1700)*np.hanning(int(.05*sr)),.42,rng.uniform(-.3,.3));q+=1/14
add(c['time'],snap(),.3);beeps(c['time'],c['blow'],.035)
blow(c['blow']+.22,c['flat']-c['blow']-.3,.42);motor(c['flat']+.03,c['flat']+.6,.16);add(c['flat']+.55,thud(),.5);rustle(c['flat']+.1,.18,.5);rustle(c['legs']+.05,.26,.6,.3);add(c['legs']+.62,thud(),.35);beeps(c['flat'],c['nerve'],.04)
a=c['nerve'];add(a,shimmer(.8),.05);add(a,whoosh(1.5,200,3000),.28)
for i in range(16):add(a+.05+i*.105,snap(),.16,(-1)**i*.35)
hearts(a+.4,c['brk'],.24);hearts(c['brk'],c['snap']-.05,.26);k=c['snap'];bubs(c['brk'],k,18,.05);add(k,snap(),1.);add(k,rev(thud(),.7,.7),1.);add(k+.02,nz(.35,1500,6500)*np.exp(-T(.35)*11),.24)
beeps(c['ifnot'],c['second'],.045);add(c['ifnot']+.05,whoosh(.25,400,2800),.22,.4);add(c['ifnot']+.42,nz(.36,900,4200)*np.hanning(int(.36*sr)),.3);add(c['ifnot']+.76,snap(),.6)
# second man
beeps(c['second'],c['drugs'],.04);add(c['second'],rev(thud(),.8,.7),.6)
for q in(c['second']+.35,c['grey']+.2,c['conf']+.35):add(q,breath(.55),.16,.2)
for i in range(7):add(c['press']+i*.09,beep(720-55*i,.06),.06,.4)
add(c['press']+.6,rev(thud(),.6,.6),.8);add(c['drugs']+.02,whoosh(.28,400,2800),.24,.4);add(c['drop']-.2,whoosh(.5,200,1800,0),.3);crossout(c['drop']+.22)
hearts(c['pulse'],c['sed'],.40);add(c['sed']+.02,whoosh(.28,400,2800),.2,.4);add(c['sed']+.25,nz(.7,900,3800)*np.hanning(int(.7*sr)),.2);add(c['sed']+.95,snap(),.4);add(c['sed']+.8,breath(.6),.14)
g=c['give'];add(g+.28,thud(),.5,-.4);add(g+.28,nz(.12,1500,6500)*np.exp(-T(.12)*24),.4,-.4);add(g+.45,thud(),.5,.4);add(g+.45,nz(.12,1500,6500)*np.exp(-T(.12)*24),.4,.4);charge(g+.1,SHK2-.02,.09)
beeps(c['timed'],SHK2-.05,.07,0,980);shock(SHK2,1.1)
# same line, then down to the beds
beeps(c['num']+.05,c['answer'],.055);add(c['num']+.02,thud(),.5);add(c['line'],snap(),.5);add(c['answer']+.05,whoosh(.35,220,1500,0),.3);add(c['answer']+.08,snap(),.45);crossout(c['answer']+.62)
b=c['bed'];add(b-.04,whoosh(.5,200,2600,0),.42);add(b+.42,rev(thud(),.5,.5),.7);rustle(b+.4,.10,.5);add(b+.7,breath(.6),.10,.3)
done('/home/claude/px/vid/twostrips/mix.wav',((c['fill'],c['first']),))
