import sndlib as L;L.load('bothnames','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;LOOP=D-.42;MKC=c['made']+.42;BACK=c['names']+.36
for k in('relay','hers','egg','tube','womb','his','made','pipes','swim','drop','shes','scans','adv','hes','many','samp','show','even','place','so','year','six','ppl','call'):cut(c[k])
cut(MKC);cut(BACK)
nzz=lambda d:rng.standard_normal(int(d*sr));U=rng.uniform
def bub(t,g=.05,p=0.):add(t,drop(340+rng.random()*420),g,p)
def cloth(t,d=.3,g=.3,p=0.):add(t,bp(nzz(d),600,4200)*np.hanning(int(d*sr)),g,p)
def squish(t,g=.3,p=0.):n=int(.22*sr);add(t,bp(nzz(.22),180,1100)*np.exp(-np.arange(n)/sr*16),g,p);add(t+.02,drop(230),g*.35,p)
def rush(a,b,g=.3,l=180,h=1500):
    d=b-a;x=bp(nzz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*5,(d-k)*6))*(.7+.3*np.sin(2*np.pi*1.7*k)),g)
def clack(t,g=.8,p=0.):add(t,snap(),g,p);add(t,thud(),g*.6,p)
def paper(t,d=.12,g=.45,p=0.):add(t,bp(nzz(d),1800,7000)*np.hanning(int(d*sr)),g,p)
def flop(t,g=.8,p=0.):add(t,thud(),g,p);paper(t,.10,g*.7,p);add(t,snap(),g*.45,p)
def crossout(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+d+.06,snap(),.8)
def crowd(a,b,g=.1):
    d=b-a;n=int(d*sr);x=bp(nzz(d),350,1500);m=np.interp(np.arange(n),np.linspace(0,n,int(d*9)+2),.6+.4*rng.random(int(d*9)+2));k=np.arange(n)/sr;add(a,x*m*np.minimum(1,np.minimum(k*4,(d-k)*5)),g)
def hollow(t,g=.7,p=0.):
    x=T(.12);add(t,np.sin(2*np.pi*(620*x-900*x*x))*np.exp(-x*42),g,p);add(t,snap(),g*.6,p);add(t,thud(),g*.4,p)
def room(a,b,g=.05):add(a,bp(nzz(b-a),120,500)*np.hanning(int((b-a)*sr))**.3,g)
def tap(a,b,p=0.):
    for t in np.arange(a,b,.57):
        if (t*.5)%1<.62:add(t,thud(),.16,p)
# hook
for ts in(0,LOOP):
    add(ts,whoosh(.12,300,2500),.4);flop(ts+.06,1.2)
    for i in range(6,12):
        a=ts+.02+.105*(i-5)
        if a<D-.05:flop(a,.75+.05*i*.5,(-.25,.25)[i%2])
room(.8,3.3);paper(1.5,.2,.15);paper(2.3,.2,.12)
z=c['who']+.14;rush(z,z+.75,.35,900,6000);[paper(z+.05+i*.06,.10,.4,-.1*i/1.5) for i in range(8)];[flop(z+.42+i*.055,.5,-.6) for i in range(6)];tap(3.9,4.3)
# race
crowd(c['relay'],c['hers'],.20);hollow(c['relay']+.12,.4,-.3);hollow(c['relay']+.19,.4,.3);[add(t,thud(),.28,(-.3,.3)[i%2]) for i,t in enumerate(np.arange(c['relay']+.5,c['hers']-.05,.157))];rush(c['relay']+.4,c['hers'],.18,300,2400)
clack(c['two']+.2,.4,-.4);clack(c['two']+.32,.4,.4)
# her side
squish(c['hers']+.1,.3);[bub(c['egg']+.1+i*.13,.06) for i in range(6)];squish(c['rel'],.8);add(c['rel'],drop(420),.35);[bub(c['rel']+.05+i*.05,.09,U(-.5,.5)) for i in range(8)]
rush(c['tube'],c['womb'],.30,180,1300);[squish(c['tube']+.1+i*.22,.18,U(-.5,.5)) for i in range(6)];[bub(c['tube']+.05+i*.12,.05,U(-.6,.6)) for i in range(11)]
[squish(c['womb']+.15+i*.2,.16,.3-.12*i) for i in range(5)];add(c['womb']+.3,breath(.9),.10);squish(c['womb']+1.2,.4)
# his side
add(c['his']+.1,thud(),.4);[bub(c['his']+.2+i*.17,.05) for i in range(3)];add(c['made'],whoosh(.42,250,2000),.35)
def wrig(a,b,g=.10,p=None):
    for t in np.arange(a,b,.065):add(t,bp(nzz(.05),900,3200)*np.hanning(int(.05*sr)),g*(.6+.6*rng.random()),U(-.6,.6) if p is None else p)
wrig(MKC,c['pipes'],.16);[bub(MKC+.05+i*.09,.06,U(-.5,.5)) for i in range(6)]
rush(c['pipes']+.05,c['swim']-.05,.30,300,2200);wrig(c['pipes']+.1,c['swim'],.08);rush(c['swim'],c['drop'],.34,200,1500);wrig(c['swim'],c['drop'],.2);[bub(c['swim']+.05+i*.08,.08,U(-.7,.7)) for i in range(11)]
# the drop
crowd(c['drop'],c['nob']+.3,.16);add(c['drop']+.1,whoosh(.5,300,2600),.45);z=c['baton'];hollow(z,1.3);add(z,thud(),.9);[hollow(z+k,g) for k,g in((.37,.6),(.74,.32),(1.11,.16))]
[add(c['nob']+.12+i*.078,snap(),.5,-.5+.14*i) for i in range(8)];[add(c['nob']+.12+i*.078,thud(),.22) for i in range(8)];add(c['nob']+.6,bp(nzz(.5),80,300)*np.exp(-T(.5)*6),.5)
# her tests
for i in range(3):add(c['shes']+.02+i*.17+.06,snap(),.7,-.4+.4*i);add(c['shes']+.03+i*.17+.06,hiss(.10),.10);bub(c['shes']+.2+i*.17,.14,-.4+.4*i);bub(c['shes']+.32+i*.17,.10,-.4+.4*i)
clack(c['shes']+.45,.5);clack(c['scans']+.25,.5);add(c['scans'],bp(nzz(.62),90,320),.2);[add(c['scans']+.12+i*.2,key(),.4) for i in range(3)]
[cloth(c['adv']+t,.25,.35,p) for t,p in((.02,-.6),(.16,.6))]
for j,(t0,p) in enumerate(((.22,-.6),(.40,.6),(.60,0))):
    add(c['adv']+t0,drop(500+j*90),.3,p)
    for i in range(int((c['hes']-c['adv']-t0)/.13)):x=T(.09);add(c['adv']+t0+.08+i*.13+U(0,.04),bp(np.sign(np.sin(2*np.pi*(190+30*j+U(-25,25))*x)),500+120*j,2100)*np.hanning(len(x)),.10,p)
# him
room(c['hes'],c['many'],.06);clack(c['hes']+.05,.35);tap(c['hes']+.1,c['many']-.05);[add(t,key(),.22,-.5) for t in np.arange(c['hes']+.2,c['many'],.5)];paper(c['fine'],.12,.4);crossout(c['proves']-.0)
crowd(c['many'],c['samp'],.10);[add(c['many']+.03*j+.08,thud(),.4,p) for j,p in enumerate((-.7,-.35,.35,.7,0))];clack(c['many']+.1,.5);clack(c['nosym']+.05,.6)
add(c['samp']+.16,thud(),.9);hollow(c['samp']+.16,.4);hollow(c['samp']+.30,.18);wrig(c['show'],c['few'],.16);bub(c['few'],.2);[add(c['few']+i*.03,key(),.5) for i in range(7)];add(c['none'],bp(nzz(.4),80,320)*np.exp(-T(.4)*8),.7);clack(c['none']+.08,.5)
# specialist
cloth(c['even']+.3,.8,.12,.3);squish(c['coll']-.05,.5);rush(c['coll'],c['place'],.16,900,4500);wrig(c['coll']+.1,c['place'],.10,.3);[bub(c['coll']+.1+i*.12,.08,.3) for i in range(9)]
add(c['place']+.05,whoosh(.4,500,2800),.25,.4);squish(c['one']+.05,.35);z=c['inside'];squish(z,.8);bub(z+.12,.3);bub(z+.28,.25);cloth(z+.34,.25,.2,.4);add(z+.42,shimmer(.5),.10);add(z+.42,breath(.6),.25);[add(z+.44+i*.05,key(),.3,U(-.6,.6)) for i in range(8)]
# her or him
add(c['so'],thud(),.6);crossout(c['so']+.28);add(c['him'],thud(),.6);crossout(c['him']+.32);add(c['know'],bp(nzz(.5),70,280)*np.exp(-T(.5)*6),.8);add(c['until']+.05,whoosh(.35,300,3500),.45);clack(c['both']+.04,1.0,.2)
# calendar
[paper(c['year']+.08+i*.035,.07,.5,U(-.2,.2)) for i in range(12)];clack(c['year']+.52,.6);cloth(c['test'],.18,.4,-.4);flop(c['test']+.17,.7,-.3);flop(c['test']+.28,.7,.3);[add(c['test']+.44+i*.09,bp(nzz(.08),1500,5000)*np.hanning(int(.08*sr)),.5) for i in range(2)]
[paper(c['six']+.06+i*.052,.06,.55) for i in range(7)];clack(c['six']+.42,.7);cloth(c['older']+.02,.3,.35,.5);flop(c['soon']+.20,.8);add(c['known']-.06,whoosh(.08,400,3000),.4);add(c['known'],thud(),1.2);add(c['known'],snap(),.9)
# the call
room(c['ppl'],LOOP,.06);tap(c['ppl']+.1,c['call']);[add(t,key(),.22,-.4) for t in np.arange(c['ppl']+.2,c['call'],.5)];cloth(c['call']+.02,.3,.4);paper(c['call']+.1,.15,.4);clack(c['call']+.18,.6,-.3);clack(c['call']+.36,.6,-.3);cloth(BACK+.05,.3,.3);clack(BACK+.05,.6)
done('/home/claude/px/vid/bothnames/mix.wav',[(c['egg'],c['his']),(MKC,c['drop'])])
