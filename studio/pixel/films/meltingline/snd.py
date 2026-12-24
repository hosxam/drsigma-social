import sys,math;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('meltingline','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F;c=dict(F.C)
for k in F.CUT:cut(c[k])
nz=lambda d:rng.standard_normal(int(d*sr))
def paper(t,g=.3,p=0.,d=.12):add(t,bp(nz(d),900,6500)*np.hanning(int(d*sr)),g,p)
def cloth(t,d=.3,g=.3,p=0.):add(t,bp(nz(d),600,4200)*np.hanning(int(d*sr)),g,p)
def click(t,g=.6,p=0.):add(t,snap(),g,p);add(t+.018,key(),g,p)
def glass(t,g=.3,p=0.):n=int(.14*sr);k=np.arange(n)/sr;add(t,(np.sin(2*np.pi*3350*k)+.6*np.sin(2*np.pi*5170*k))*np.exp(-k*70)*.5+bp(nz(.14)[:n],2500,9000)*np.exp(-k*110),g,p)
def scrib(a,b,g=.16):d=b-a;k=np.arange(int(d*sr))/sr;add(a,bp(nz(d),2200,7500)*(.5+.5*np.sin(2*np.pi*8*k))*np.minimum(1,np.minimum(k*20,(d-k)*20)),g,.2)
def rush(a,b,g=.3,l=120,h=1100):d=b-a;x=bp(nz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*4,(d-k)*5)),g)
def pop(t,g=.25,p=0.):d=drop(rng.uniform(260,520));add(t,d,g,p)
def beats(a,b,g=.4,r=.8):
    t=a
    while t<b:add(t,thud(),g);add(t+.17,thud(),g*.6);t+=r
def ha(a,b,g=.13,p=-.1):
    """breath of a laugh, no voice"""
    t=a
    while t<b:d=.11;add(t,bp(nz(d),500,2200)*np.hanning(int(d*sr)),g,p);t+=.192
def steps(a,b,g=.4,p0=-.2,p1=.7):
    n=max(1,int((b-a)/.155))
    for i in range(n):p=p0+(p1-p0)*i/n;add(a+i*.155,thud(),g,p);add(a+i*.155+.01,snap(),g*.4,p)
# hook
add(0.02,thud(),.7);scrib(0,.34,.34);add(.14,whoosh(.3,400,4000),.4,.3);ha(.02,1.2,.14,-.3);steps(.34,1.26,.42);cloth(.3,.4,.3,.4)
ha(c['joke']+.8,c['so'],.16);steps(c['so'],c['calc'],.5,-.3,.3);cloth(c['so'],.9,.22);rush(c['so'],c['calc'],.18,200,1600)
add(c['calc']+.02,servo(.2),.10);click(c['calc']+.05,.7);[glass(c['calc']+.10+i*.06,.30,(-1)**i*.3) for i in range(4)]
# calendar, kidneys, blood
paper(c['miss']+.02,.4,0,.25);scrib(c['miss']+.10,c['miss']+.42,.40);add(c['miss']+.42,thud(),.6);paper(c['miss']+1.0,.16,.3)
beats(c['kid'],c['cant'],.22);[pop(t,.16,-.5+i*.07) for i,t in enumerate(np.arange(c['kid']+.15,c['cant'],.13))]
add(c['cant']+.13,thud(),1.);glass(c['cant']+.13,.5);[pop(t,.18,-.4) for t in np.arange(c['cant']+.2,c['piles'],.09)]
rush(c['piles'],c['now'],.30,90,700);beats(c['piles'],c['now'],.34);[pop(t,.10+.10*i/22,rng.uniform(-.7,.7)) for i,t in enumerate(np.linspace(c['piles']+.1,c['now']-.1,22))]
beats(c['now'],c['bat'],.7);add(c['one']+.05,whoosh(.7,200,2600),.4)
# battery
add(c['bat']+.05,thud(),.4);[click(c['bat']+.10+i*.07,.20,-.5+i*.2) for i in range(6)];[pop(t,.15,rng.uniform(-.5,.5)) for t in np.linspace(c['pack'],c['lit']-.2,14)];[pop(c['lit']+.15+i*.2,.12,.3) for i in range(3)]
[pop(t,.18,rng.uniform(-.8,.8)) for t in np.linspace(c['fill']+.05,c['hold']+.2,34)];rush(c['fill'],c['sig'],.26,90,600)
for i in range(4):add(c['hold']+.05+i*.22,thud(),.45-.05*i);click(c['hold']+.05+i*.22,.3)
d=c['feel']-c['sig'];k=np.arange(int(d*sr))/sr;add(c['sig'],bp(nz(d),1200,6000)*(np.sin(2*np.pi*(17-9*k/d)*k)>.55)*np.minimum(1,(d-k)*8),.34)
ha(c['feel']+.05,c['tra'],.17)
# the big tracing
scrib(c['tra']+.02,c['tra']+.50,.42);scrib(c['tra']+.55,c['first'],.16)
add(c['first'],whoosh(1.1,200,3000),.38);add(c['sharp']+.05,cloth.__call__ and bp(nz(.3),300,2400)*np.hanning(int(.3*sr)),.7);add(c['sharp']+.18,thud(),.7);[click(c['sharp']+.22+i*.06,.3,(-1)**i*.4) for i in range(3)]
n=int(.75*sr);k=np.arange(n)/sr;add(c['wide']+.2,bp(nz(.75),250,1500)*(.55+.45*np.sin(2*np.pi*(26-18*k)*k))*np.hanning(n),.7)
[add(t,drop(rng.uniform(150,330)),.24,rng.uniform(-.6,.6)) for t in np.sort(rng.uniform(c['melt'],c['stop']-.1,20))];rush(c['whole'],c['after'],.32,70,420)
beats(c['after'],c['stop']-.2,.5,.6);add(c['stop'],thud(),1.1);add(c['stop'],rev(thud(),.6,.5),.6)
# wait?
paper(c['nosy']+.02,.35);add(c['nosy']+.04,thud(),.3)
for q in(.02,.18):add(c['high']+q-.03,whoosh(.15,900,6000),.35);add(c['high']+q+.05,snap(),.7)
[add(t,thud(),g) for t,g in((c['until']+.05,.7),(c['until']+.22,.4),(c['until']+.62,.6),(c['until']+.9,.35),(c['goes']+.1,.6),(c['goes']+.45,.3))]
rush(c['goes']-.1,c['cal'],.30,60,380)
# calcium
glass(c['cal']+.05,.35);add(c['cal']+.25,servo(.8),.08);add(c['cal']+.25,hiss(.9),.14);click(c['cal']+.03,.4)
add(c['nt']+.05,whoosh(.6,300,3200),.42);add(c['nt']+.6,thud(),.6);glass(c['nt']+.6,.24);[pop(c['nt']+.8+i*.12,.10) for i in range(5)]
beats(c['stead'],c['ins'],.75);[click(c['half']+.12+i*.10,.18,.5) for i in range(10)]
glass(c['ins']+.08,.4,-.4);add(c['ins']+.24,whoosh(.25,300,2500),.3,.4);add(c['ins']+.42,thud(),.4,.4)
[click(c['push']+.06+i*.03,.3,(-1)**i*.5) for i in range(5)];[pop(t,.18,rng.uniform(-.5,.5)) for t in np.linspace(c['push']+.2,c['bind']-.15,24)]
n=int(.5*sr);paper(c['bind']+.02,.4,-.4);add(c['bind']+.12,bp(nz(.5),2500,9000)*np.linspace(1,0,n),.3,-.4);[click(c['bind']+.5+i*.07,.16,-.4) for i in range(6)]
rush(c['dia'],c['chk'],.34,120,900);add(c['dia'],servo(1.4),.05,.4);[pop(t,.14,.5) for t in np.arange(c['dia']+.1,c['chk'],.11)]
glass(c['chk']+.06,.35,-.3);[click(c['chk']+.1+i*.16,.22,.4) for i in range(13)];[pop(t,.18,-.4) for t in np.linspace(c['creep'],c['creep']+.7,11)];add(c['creep']+.05,thud(),.35)
# he finishes
add(c['good']+.02,thud(),.25);cloth(c['good']+.1,.4,.2,-.3);ha(c['good']+.80,D-.05,.16,-.2);scrib(D-.24,D,.30)
done('/home/claude/px/vid/meltingline/mix.wav',((c['kid'],c['now']),(c['bat'],c['sig']),(c['nt'],c['stead']),(c['push'],c['bind'])))
