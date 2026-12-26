import sys,math;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('openchart','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F;c=dict(F.C)
for k in F.CUT:cut(c[k])
nz=lambda d:rng.standard_normal(int(d*sr))
def paper(t,g=.3,p=0.,d=.12):add(t,bp(nz(d),900,6500)*np.hanning(int(d*sr)),g,p)
def cloth(t,d=.3,g=.3,p=0.):add(t,bp(nz(d),600,4200)*np.hanning(int(d*sr)),g,p)
def click(t,g=.6,p=0.):add(t,snap(),g,p);add(t+.018,key(),g,p)
def card_(t,g=.4,p=0.):n=int(.14*sr);k=np.arange(n)/sr;add(t,bp(nz(.14)[:n],300,2600)*np.exp(-k*48),g,p);add(t,thud(),g*.5,p)
def pen_(a,b,g=.2):
    d=b-a
    if d<=.02:return
    k=np.arange(int(d*sr))/sr;add(a,bp(nz(d),2200,7500)[:len(k)]*(.5+.5*np.sin(2*np.pi*8*k))*np.minimum(1,np.minimum(k*20,(d-k)*20)),g,.2)
def rush(a,b,g=.3,l=120,h=1100):d=b-a;x=bp(nz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*4,(d-k)*5)),g)
def murmur(a,b,g=.10,p=-.3):
    t=a
    while t<b:d=rng.uniform(.07,.15);add(t,bp(nz(d),700,2300)*np.hanning(int(d*sr)),g*rng.uniform(.6,1.2),p);t+=d+rng.uniform(.01,.06)
def slam(t,g=1.,p=.3):add(t,thud(),g,p);paper(t-.04,g*.6,p);add(t,snap(),g*.8,p);card_(t+.01,g*.7,p)
def crossout(t):
    for d in(0,.16):add(t+d,whoosh(.15,900,6000),.35);add(t+d+.05,snap(),.7)
rush(0,D,.035,120,420)
# hook
paper(.05,.25,.3);slam(.33,1.1);cloth(.46,.46,.42,.2);add(.5,whoosh(.4,300,2600),.35,.2);cloth(1.0,.2,.2,.4)
add(c['smil'],breath(.45),.14);add(c['do'],thud(),.4);add(c['do']+.1,breath(.6),.18)
cloth(c['chart']+.05,.4,.25);paper(c['chart']+.5,.2);paper(c['chart']+.9,.16);cloth(c['nob']+.1,.5,.14)
murmur(c['small']+.05,c['noh'],.16,-.8);murmur(c['noh'],c['now']-.1,.09,-.9);card_(c['noh'],.5)
# the chart opens on a small ward
a=c['now'];paper(a+.06,.5,0,.5);add(a+.05,whoosh(.6,150,1800),.45);card_(a+.62,.7);[card_(a+.42+i*.09,.3,(-.4,.1,.5)[i]) for i in range(3)]
click(c['n1']+.16,.9,-.3);add(c['n1']+.18,rev(thud(),.6,.5),.35);rush(c['n1']+.2,c['tom'],.12,70,300);[add(t,breath(.8),.10,-.3) for t in(c['n1']+.5,)]
[card_(c['n2']+.9+i*.12,.3,(-.3,.3)[i]) for i in range(2)]
rush(c['tom'],c['ano'],.2,900,5000);add(c['tom']+.1,whoosh(.55,300,3000),.25)
add(c['ano']+.15,breath(.8),.34);cloth(c['ano']+.4,.3,.14)
cloth(c['pick']+.02,.25,.3,.3);card_(c['pick']+.24,.7,.3);add(c['pick']+.36,whoosh(.5,300,2400),.3,.3);[click(c['pick']+.40+i*.13,.14,.3) for i in range(3)]
# inside him
t=c['fn']+.05
while t<c['so']-.1:add(t,thud(),.55);add(t+.17,thud(),.34);t+=.8
card_(c['isnt']-.04,.6);crossout(c['isnt']+.25)
# rewind
a=c['so'];d=.68;k=np.arange(int(d*sr))/sr;add(a+.04,shimmer(d)[:int(d*sr)],.14);add(a+.04,bp(nz(d),800,5200)*(.5+.5*np.sign(np.sin(2*np.pi*34*k)))*np.sin(np.pi*k/d),.24);add(a+.1,whoosh(.6,200,3500,0),.4);paper(a+.62,.5,.3);card_(a+.70,.5,.3)
cloth(c['exam']+.05,.3,.25);[add(c['exam']+.2+i*.42,thud(),.42,-.1) for i in range(2)];[add(c['exam']+.33+i*.42,thud(),.26,-.1) for i in range(2)]
for i in range(3):n=int(.18*sr);k=np.arange(n)/sr;add(c['call']+.02+i*.34,bp(np.sign(np.sin(2*np.pi*150*k)),120,900)*np.minimum(1,np.minimum(k*60,(.18-k)*60)),.16)
cloth(c['sit']+.05,.45,.35,.2);add(c['sit']+.42,thud(),.3,.2);paper(c['plain']-.3,.25,.2,.25)
s=c['hap'];pen_(s,s+.22,.25);pen_(s+.26,s+.52,.3);pen_(s+.56,s+.80,.3);add(c['could']+.15,breath(.6),.16);s=c['wat'];pen_(s,s+.34,.25);pen_(s+.40,s+.92,.25);cloth(c['sorry'],.3,.16)
for i in range(4):pen_(c['write']+.02+i*.26,c['write']+.26+i*.26,.3)
def post(s):paper(s+.02,.4,0,.2);add(s+.30,whoosh(.4,400,4000,0),.32);paper(s+.36,.45,0,.32);card_(s+.70,.8);click(s+.72,.5,.4)
post(c['rep']);post(c['still'])
a,f=c['trap'],c['fix'];add(a+.25,whoosh(.55,200,2200),.35);card_(f+.03,.95,.1);add(f+.03,thud(),.6);[click(f+.06+i*.05,.25,.4) for i in range(4)];[cloth(c['blame']+i*.05,.25,.22,(-.5,.5,-.4)[i]) for i in range(3)];cloth(c['blame']+.75,.4,.25)
a,r=c['wi'],c['reach'];cloth(a+.02,.3,.25,.2);add(r,snap(),.6,.2);add(r+.14,whoosh(.45,300,2400,0),.25,.2);card_(r+.62,.7,.2);cloth(r+.68,.25,.22,.2)
murmur(c['ask']+.1,c['hes']-.2,.08,.2);cloth(c['ask']+.12,.2,.2)
add(c['hes']+.15,breath(.5),.15);paper(c['only']+.05,.25,.3,.2);cloth(c['reason'],.4,.16)
done('/home/claude/px/vid/openchart/mix.wav',((c['now']+.3,c['so']),))
