import sys;sys.path.insert(0,'/home/claude/px')
import os;os.chdir('/home/claude/px')
import sndlib as L;L.load('latebubble','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;LOOP=D-.36
for k in('right','how','month','grows','this','norm','us','soap','thin','solid','simp','cutq','ndl','pill','bef','tell','pain','back','oth','best','soon'):cut(c[k])
cut(LOOP)
nzz=lambda d:rng.standard_normal(int(d*sr))
def bub(t,g=.06,p=0.,f=None):add(t,drop(f or 340+rng.random()*420),g,p)
def squish(t,g=.3,p=0.):n=int(.22*sr);add(t,bp(nzz(.22),180,1100)*np.exp(-np.arange(n)/sr*16),g,p);add(t+.02,drop(230),g*.35,p)
def creak(t,d=.4,g=.2,p=0.):
    x=T(d);f=70+45*x/d;add(t,bp(np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))*np.exp(-((np.cumsum(f)/sr%1))*6),400,2600)*np.hanning(len(x)),g,p)
def rush(a,b,g=.3,l=180,h=1500):
    d=b-a;x=bp(nzz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*5,(d-k)*6))*(.7+.3*np.sin(2*np.pi*1.7*k)),g)
def cloth(t,d=.3,g=.3,p=0.):add(t,bp(nzz(d),600,4200)*np.hanning(int(d*sr)),g,p)
def clack(t,g=.8,p=0.):add(t,snap(),g,p);add(t,thud(),g*.6,p)
def crossout(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+d+.06,snap(),.8)
def room(a,b,g=.03):d=b-a;add(a,bp(nzz(d),200,1800)*np.minimum(1,np.minimum(T(d)*4,(d-T(d))*4)),g)
def scanhum(a,b):add(a,bp(nzz(b-a),90,340)*np.minimum(1,np.minimum(T(b-a)*5,(b-a-T(b-a))*5)),.11)
def paper(t,g=.4,p=0.):add(t,bp(nzz(.26),1500,7500)*np.hanning(int(.26*sr))*(.6+.4*np.sin(2*np.pi*31*T(.26))),g,p)
def stamp(t):add(t-.16,whoosh(.18,200,2200),.45);add(t,thud(),1.3);add(t,snap(),.9);add(t+.01,bp(nzz(.12),150,900)*np.exp(-T(.12)*35),.9);add(t+.14,bp(nzz(.12),900,3500)*np.hanning(int(.12*sr)),.25)
def pop(t,g=.5,p=0.):add(t,snap(),g,p);add(t,drop(820),g*.35,p);[bub(t+.03+i*.03,g*.10,p,900+200*i) for i in range(4)]
# hook: the bubble blooms, callipers snap
scanhum(0,c['right']);add(.05,whoosh(.32,150,1800),.55);squish(.12,.5);[bub(.10+i*.055,.16,0,260+i*50) for i in range(5)];add(c['cm']+.10,whoosh(.2,700,4500),.3);clack(c['cm']+.28,.9,-.3);clack(c['cm']+.31,.7,.3);cloth(.5,.35,.15,-.3)
paper(c['right']+.05,.3);stamp(c['noth']+.02);add(c['how']+.2,breath(.5),.28)
# every month
[bub(c['month']+.1+i*.16,.06,rng.uniform(-.6,.6)) for i in range(7)];add(c['grows']-.45,whoosh(.5,120,1500),.4);rush(c['month'],c['norm'],.16,150,900)
for i in range(4):bub(c['grows']+.08+i*.07,.17,0,300+60*i)
squish(c['grows']+.12,.3);bub(c['egg']+.1,.14,0,420);bub(c['foll']+.1,.14,0,360)
z=c['swell'];[squish(z+.05+i*.17,.22+.05*i) for i in range(4)];pop(c['lets']+.10,.7);add(c['lets']+.14,bp(nzz(.6),500,4200)*np.exp(-T(.6)*6),.45);[bub(c['lets']+.2+i*.07,.10,.1*i-.3) for i in range(9)];z=c['shr'];[bub(z+.06+i*.10,.12,0,460-45*i) for i in range(6)];squish(z+.1,.25)
for i in range(3):paper(c['this']+.02+i*.13,.32,.5)
z=c['kept'];[squish(z-.05+i*.13,.22+.06*i) for i in range(7)];creak(z+.2,.7,.22);add(c['hers'],thud(),.8);add(c['hers']+.02,snap(),.4)
# departures board
room(c['norm'],c['us'],.05);[add(t,key(),.35,.1) for t in np.arange(c['norm']+.1,c['us'],.25)]
for i in range(7):
    for j in range(5):add(c['late']+.05*i+j*.085,snap(),.42*(1-.08*j),-.3+.1*i)
add(c['late']+.72,thud(),.5)
scanhum(c['us'],c['soap']);bub(c['us']+.3,.1)
# soap bubble, magnifier, scan
add(c['soap']+.02,breath(.7),.22);[bub(c['soap']+.1+i*.13,.07,rng.uniform(-.7,.7),700+rng.random()*500) for i in range(8)]
add(c['thin']+.05,bp(nzz(1.2),1800,6000)*np.hanning(int(1.2*sr)),.12);add(c['thin']+.42,key(),.9);add(c['thin']+.47,snap(),.6)
scanhum(c['solid'],c['simp']);[add(c['solid']+.08+i*.21,bp(nzz(.16),400,1900)*np.hanning(int(.16*sr)),.25,(-.4,.4)[i%2]) for i in range(4)];add(c['solid']+.36,snap(),.6);add(c['flow']+.36,snap(),.6)
for t in np.arange(c['flow']+.05,c['simp']-.2,.42):add(t,bp(nzz(.13),260,1500)*np.hanning(int(.13*sr)),.55)
rush(c['simp'],c['bef'],.14,150,900);[bub(c['simp']+.2+i*.3,.07,rng.uniform(-.5,.5)) for i in range(7)]
# three wrong answers pushed away
z=c['cutq'];add(z,whoosh(.35,900,7000),.5,.4);add(z+.30,bp(nzz(.25),4200,9500)*np.exp(-T(.25)*14),.4,.3);clack(z+.05,.4);crossout(c['surg']+.12);add(c['surg']+.25,whoosh(.35,500,5000),.4,.5)
[bub(c['leaves']+.15+i*.14,.13,rng.uniform(-.3,.3),560-32*i) for i in range(10)]
z=c['ndl'];clack(z+.05,.4);add(z,whoosh(.2,700,5000),.3,.4);pop(z+.16,.4);add(z+.2,bp(nzz(.42),900,4200)*np.linspace(.4,1,int(.42*sr))*(.7+.3*np.sin(2*np.pi*22*T(.42))),.3);crossout(c['fills']+.05);[bub(c['fills']+.04+i*.06,.15,0,280+34*i) for i in range(10)];squish(c['fills']+.1,.35);squish(c['fills']+.4,.3)
z=c['pill'];clack(z+.05,.4);cloth(z,.3,.25,-.5);[(add(z+.22+i*.16,snap(),.7,-.4),add(z+.22+i*.16+.34,thud(),.55,0.),bub(z+.22+i*.16+.35,.12)) for i in range(3)];crossout(c['wont']+.04);clack(c['wont']+.20,.6)
# doors
room(c['bef'],c['tell'],.05);[add(t,thud(),.30,(-.3,.3)[i%2]) for i,t in enumerate(list(np.arange(c['bef']+.1,c['d1']-.1,.27))+[c['d2']+x for x in(.0,.22,.42)]+[c['d3']+x for x in(.0,.22,.42)])]
for k in('leave','scan','refer'):clack(c[k]-.12,.7);creak(c[k]-.06,.42,.42);add(c[k]-.05,whoosh(.4,200,2000),.25)
for i in range(4):add(c['leave']+.2+i*.09,bp(nzz(.06),3000,7000)*np.hanning(int(.06*sr)),.22,.3)
paper(c['scan']+.1,.3,.2)
# the one warning
cloth(c['tell']+.1,.3,.2);z=c['pain'];add(z+.16,thud(),1.2);add(z+.17,breath(.4),.4);cloth(z+.05,.4,.4);[(add(t,thud(),.6),add(t+.15,thud(),.35)) for t in(z+.45,z+.80)]
z=c['back'];add(z+.02,bp(nzz(.5),700,5200)*np.hanning(int(.5*sr)),.42);add(z+.46,thud(),.6);[add(z+.2+i*.36,thud(),.35) for i in range(3)];room(z,c['oth'],.06)
# months go by
for i in range(4):paper(c['oth']+.10+i*.24,.5,-.1);clack(c['oth']+.26+i*.24,.25)
[bub(c['oth']+.15+i*.10,.13,.3,600-34*i) for i in range(10)]
paper(c['best']+.05,.25);stamp(c['was']);scanhum(c['soon'],D);[bub(c['soon']+.06+i*.05,.12,0,420+90*i) for i in range(3)];cloth(c['soon']+.3,.4,.15,-.3);add(LOOP+.08,breath(.25),.15)
done('/home/claude/px/vid/latebubble/mix.wav',[(c['month'],c['norm']),(c['simp'],c['bef']),(c['oth'],c['best'])])
