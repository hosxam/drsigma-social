import sndlib as L;L.load('filter','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
for k in('why','smokes','firm','told','gland','mouth','sore','didnt','tonsil','there','noidea','cells','drift','caught','isnt','rule','look','scan','sample','without','virus','last'):cut(c[k])
nz=lambda d:rng.standard_normal(int(d*sr))
def han(d,l,h,g,t,p=0.):add(t,bp(nz(d),l,h)*np.hanning(int(d*sr)),g,p)
def whump(t,g=.6,p=0.):add(t,thud(),g,p);add(t,bp(nz(.25),60,300)*np.exp(-T(.25)*14),g,p)
def bub(t,g=.05,p=0.):add(t,drop(340+rng.random()*420),g,p)
def squish(t,g=.3,p=0.):n=int(.22*sr);add(t,bp(nz(.22),180,1100)*np.exp(-np.arange(n)/sr*16),g,p);add(t+.02,drop(230),g*.35,p)
def rush(a,b,g=.3,l=180,h=1500):d=b-a;x=bp(nz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*6,(d-k)*8))*(.7+.3*np.sin(2*np.pi*1.7*k)),g)
def scrape(t,d,g):
    k=T(d);add(t,bp(nz(d),2200,7500)*np.minimum(1,np.minimum(k*30,(d-k)*30))*(.55+.45*(rng.standard_normal(len(k))>.6)),g,.25)
    for i in range(int(d/.018)):add(t+i*.018,key(),g*.35*rng.random(),.25)
def bump(t,g=1.):add(t,snap(),g,.3);whump(t,g*.8,.2)
def tick2(t,g=.4):add(t,key(),g,-.4);add(t+.05,snap(),g,-.4)
def cloth(t,d=.4,g=.4,p=0.):add(t,bp(nz(d),300,3200)*np.hanning(int(d*sr)),g,p)
# the stroke that stops
scrape(0,.36,.62);bump(.36,1.);add(.40,bp(nz(.3),900,4000)*np.exp(-T(.3)*12),.22,.2);cloth(.72,.42,.35,.4)
for i in range(7):bub(.45+i*.13,.05,.3)
whump(.95,.45,.4)
# torch
a=c['why'];add(a+.10,snap(),.6,.3);add(a+.13,key(),.6,.3);add(a+.22,whoosh(.55,250,2600),.34,.2);squish(a+.32,.30);add(a+.40,rev(bp(nz(.5),300,1500)*np.hanning(int(.5*sr)),.6,.5),.30);add(c['smokes']-.75,whoosh(.7,200,1800),.24)
# tray: ceramic set down, cold ash
a=c['smokes'];whump(a+.03,.7);add(a+.04,rev(snap(),.4,.5),.6);han(.5,2500,8000,.08,a+.25,.2)
# fingers: it does not give
a=c['firm'];cloth(a,.35,.25,.3);whump(a+.40,.85,.2);add(a+.41,snap(),.35,.2)
for i in range(3):whump(a+.75+i*.68,.42,.2)
whump(c['away']+.05,.5)
a=c['told'];add(a+.05,whoosh(.2,500,3500,0),.3);add(a+.20,snap(),.55);whump(a+.2,.35);tick2(c['true']+.02,.75);cloth(c['told']+.9,.5,.10)
add(c['what']+.05,whoosh(.6,220,2200),.30);add(c['gland']-.55,servo(.25),.07);add(c['gland']-.40,whoosh(.5,180,2600),.55,.3)
# the filter in the stream
def stream(a,b,g=.20):rush(a,b,g,200,1500);[bub(a+.08+j*.105,.055,rng.uniform(-.7,.7)) for j in range(int((b-a)/.105))]
stream(c['gland'],c['sore'],.24);[add(c['gland']+.3+i*.11,key(),.20,rng.uniform(-.5,.5)) for i in range(9)]
stream(c['sore'],c['didnt'],.12);han(.5,300,1800,.34,c['sore']+.10);k=T(.6);add(c['swell'],bp(nz(.6),120,700)*np.linspace(.2,1,len(k))**1.5*np.minimum(1,(.6-k)*14),.75);squish(c['swell']+.4,.35,.3);add(c['settle']+.02,bp(nz(.6),160,1200)*np.linspace(1,0,len(k))**1.6,.42);whump(c['settle']+.45,.2)
a=c['didnt'];add(a+.05,bp(nz(.5),110,600)*np.linspace(.2,1,int(.5*sr))**1.4,.8);whump(a+.52,.95,.3);add(a+.53,snap(),.5,.3)
# upstream
s=c['swim']+.28;add(s-.28,whoosh(.45,250,3600),.55);rush(s,c['tonsil']+.04,.62,220,2600)
for i in range(3):t=s+.12+i*.40;add(t,whoosh(.26,500,4200),.42,(-.4,.4)[i%2]);squish(t+.10,.32)
for j in range(16):bub(s+j*.07,.08,rng.uniform(-.8,.8))
stream(c['tonsil'],c['there'],.20);add(c['tonsil'],whoosh(.6,200,1900,0),.28,.4);add(c['tongue'],whoosh(.9,160,1700,0),.38,-.2);add(c['there']-.42,whoosh(.42,250,3400),.45)
a=c['there'];whump(a+.02,1.);add(a+.03,rev(thud(),.9,.6),.55);han(.7,200,900,.18,a+.2);whump(c['small']+.03,.8);add(c['small']+.04,rev(snap(),.6,.5),.30)
scrape(c['noidea']+.35,.22,.18);squish(c['noidea']+.10,.2);scrape(c['noidea']+.72,.20,.16)
# letting go
a=c['cells'];rush(a,c['drift'],.14,150,900)
for i in range(7):squish(a+.18+.17*i,.42,.3-.1*i);add(a+.19+.17*i,snap(),.30,.3-.1*i);bub(a+.55+.17*i,.10,.3)
rush(c['drift'],c['caught'],.30,180,1600);[bub(c['drift']+.05+j*.075,.09,-.5+j*.08) for j in range(13)];add(c['drift']+.1,whoosh(.9,200,1700,0),.36,.3)
for i in range(6):t=c['caught']+.36+.10*i;add(t,snap(),.55,rng.uniform(-.5,.5));whump(t,.30);add(t+.03,key(),.4)
for i in range(18):t=c['grow']+.08+(i/18)**.7*.85;squish(t,.12+.014*i,rng.uniform(-.6,.6))
whump(c['isnt']-.08,.6)
# the wrong card, then the letter
a=c['isnt'];add(a+.02,whoosh(.2,500,3500,0),.3);add(a+.16,snap(),.55)
for d in(0,.16):add(c['began']+.10+d,whoosh(.16,900,6000),.5);add(c['began']+.18+d,snap(),.8)
add(c['began']+.1,whoosh(.45,200,2000),.28,-.3);whump(c['began']+.45,.55,-.2)
a=c['msg'];add(a+.02,bp(nz(.42),1200,7000)*np.hanning(int(.42*sr)),.42,.1);add(a+.44,snap(),.75,.3);whump(a+.44,.7,.3);add(a+.52,bp(nz(.12),1800,7000)*np.exp(-T(.12)*40),.3,.3)
# the rule
a=c['rule'];cloth(a,.3,.25,.3);whump(a+.1,.5)
for i in range(2):whump(a+.55+i*.5,.35)
whump(c['cancer']-.08,1.);add(c['cancer']-.06,rev(thud(),.9,.6),.5);whump(c['until']+.03,.5)
for t in np.arange(c['cancer']+.3,c['look']-.3,.72):add(t,thud(),.28);add(t+.17,thud(),.15)
tick2(c['look']+.18,.6);add(c['look']+.02,servo(.45),.09);han(.5,300,1500,.20,c['look']+.1)
add(c['scan']+.02,servo(.55),.08);add(c['scan']+.02,bp(nz(.6),700,3800)*np.linspace(.3,1,int(.6*sr)),.10);tick2(c['scan']+.18,.6)
for i in range(6):add(c['scan']+.05+i*.10,thud(),.20)
a=c['sample'];tick2(a+.18,.5);add(a+.33,drop(300),.5);squish(a+.34,.5);[bub(a+.45+i*.07,.09) for i in range(5)];add(a+.34,rev(drop(520),.4,.5),.2)
a=c['without'];add(a+.12,bp(nz(.75),1500,8000)*np.linspace(1,0,int(.75*sr)),.16);whump(a+.03,.35)
a=c['virus'];add(a,whoosh(.45,220,2600),.42,.4);whump(a+.25,.5)
for i in range(9):add(a+.95+i*.13,snap(),.24,-.4+.1*i);bub(a+.97+i*.13,.08,-.4+.1*i)
for i in range(9):squish(c['start']+.10+i*.06,.16+.01*i)
a=c['last'];add(a+.05,servo(.25),.06);whump(a+.28,.5,.3);squish(a+.3,.2,.3);s=c['sender'];add(s+.02,whoosh(.45,250,3200),.42,-.2);add(s+.12,bp(nz(.45),1200,7000)*np.hanning(int(.45*sr)),.36);add(s+.60,snap(),.65,-.2);whump(s+.60,.75,-.2)
e=D-.42;add(e-.10,servo(.2),.06);add(e+.02,whoosh(.36,300,3000),.35);cloth(D-.32,.30,.25,.3)
done('/home/claude/px/vid/filter/mix.wav',((c['gland'],c['told']+30 if 0 else c['noidea']),(c['cells'],c['isnt'])))
