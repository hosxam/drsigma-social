import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('afterstorm','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C
def nzb(d,l,h):t=T(d);return bp(rng.standard_normal(len(t)),l,h)
def env(d,a=6,b=6):t=T(d);return np.minimum(1,np.minimum(t*a,(d-t)*b))
def soft(d,l,h):t=T(d);return nzb(d,l,h)*np.sin(np.pi*t/d)**2
def crack():t=T(.35);n=rng.standard_normal(len(t));return bp(n,900,8000)*np.exp(-t*22)*(.6+.4*np.sign(np.sin(2*np.pi*37*t)))+bp(n,250,1600)*np.exp(-t*12)*.8
def thunder(d=1.8):
    t=T(d);n=rng.standard_normal(len(t));g=np.convolve(rng.random(len(t)//2400+2).repeat(2400)[:len(t)],np.ones(1800)/1800,'same');return (bp(n,70,260)*1.5+bp(n,220,700)*.35)*np.minimum(1,t*14)*np.exp(-t*1.9)*(.35+g)
def rain(d):t=T(d);n=nzb(d,1500,7000);p=(rng.random(len(t))>.9992)*rng.uniform(1,4,len(t));return n*.35+bp(np.convolve(p,np.exp(-np.arange(200)/40.),'same'),900,5000)*1.3
def rattle(d):
    t=T(d);o=np.zeros(len(t))
    for x in np.arange(0,d-.05,1/14.):
        i=int((x+rng.uniform(0,.012))*sr);q=T(.09);n=rng.standard_normal(len(q));a=(bp(n,1300,4200)*np.exp(-q*60)+np.sin(2*np.pi*(170*q-300*q*q))*np.exp(-q*45)*.6)*rng.uniform(.6,1);a=a[:len(o)-i];o[i:i+len(a)]+=a
    return o
def tickk():t=T(.03);return nzb(.03,2200,7000)*np.exp(-t*190)
def squelch(f=200,d=.18):t=T(d);return (np.sin(2*np.pi*(f*t+700*t*t))*.5+nzb(d,250,1500)*.7)*np.exp(-t*22)*np.minimum(1,t*300)
def tear(d=.4):t=T(d);return nzb(d,900,5200)*(np.sin(2*np.pi*(38+30*t)*t)>.1)*np.sin(np.pi*t/d)
def cloth(d=.4):return soft(d,300,2200)
def gush(d):t=T(d);return nzb(d,180,1700)*env(d)*(.75+.25*np.sin(2*np.pi*6*t))
def lub():t=T(.3);return (np.sin(2*np.pi*(74*t-60*t*t))*np.exp(-t*24)+.6*np.where(t>.13,np.sin(2*np.pi*96*(t-.13))*np.exp(-np.clip(t-.13,0,1)*34),0)+.2*nzb(.3,90,420)*np.exp(-t*20))*np.minimum(1,t*200)
def strike(t,g=1.,far=0):add(t,crack(),.75*g);add(t+.03+far,thunder(),1.1*g)
for k in('weeks','morn','fl','then','only','find','ves','dam','kid','fluid','tis','shak','again','clear','mag','vein','makes','bring','steady','deliv','pout','lives','keep','end'):cut(c[k])
cut(D-.55)
# weather outside the window
for a,b,g in((0,c['morn'],.16),(c['then'],c['find']+.3,.18),(c['shak'],c['again'],.15),(c['eyes']+.3,D,.17)):add(a,rain(b-a)*env(b-a,20,8),g)
strike(.17,1.);add(.18,rattle(.55),.55);add(.7,thud(),.5);add(.95,breath(.75)[::-1],.36,-.2);add(.98,cloth(.4),.25)
add(c['weeks']+.1,cloth(.6),.3);add(c['weeks']+.5,breath(.9),.14)
for i in range(3):add(c['head']-.02+i*.28,lub(),.8)
for i in range(9):add(c['fl']+.08+i*.18,zap()[:int(.07*sr)]*np.linspace(1,0,int(.07*sr)),.12,(-.4,.4)[i%2]);add(c['fl']+.1+i*.18,tickk(),.35)
s=c['then'];strike(s+.11,.8);strike(s+.54,.7);add(s+.08,rattle(c['now']-s-.12),.62);add(c['now'],thud(),.55);add(c['still'],breath(.7),.2)
strike(c['light']-.02,1.15);add(c['light']+.36,crack(),.3,.5);add(c['find']+.1,soft(.9,90,700),.8);add(c['beg'],thunder(1.2),.45);add(c['plac'],squelch(120,.3),.5)
for i in range(4):add(c['ves']+.1+i*.55,lub(),.55)
add(c['ves']+.1,gush(c['short']-c['ves']-.2),.14);add(c['never'],tear(.5),.16);add(c['never']+.05,whoosh(.4,200,1600),.35);add(c['short'],soft(.8,100,800)[::-1],.6)
for i in range(10):add(c['sends']+.02+i*.11,drop(rng.uniform(260,520)),.17,rng.uniform(-.5,.5))
s=c['dam'];add(s+.1,gush(c['kid']-s-.15),.32);[add(s+.35+i*.26,tear(.3),.38,rng.uniform(-.5,.5)) for i in range(7)];[add(s+.5+i*.4,squelch(rng.uniform(140,240)),.4) for i in range(4)]
for t0 in(c['kid']+.13,c['liv']+.06,c['brn']+.42):strike(t0,.62)
s=c['fluid'];add(s+.05,gush(.85),.4);[add(s+.1+i*.1,drop(rng.uniform(420,820)),.16,rng.uniform(-.5,.5)) for i in range(8)]
s=c['tis'];t=T(1.);add(s+.1,nzb(1.,90,480)*(.6+.4*np.sin(2*np.pi*17*t))*np.sin(np.pi*t)*1.5,.7);add(c['swells'],thud(),.7);add(c['swells']+.05,squelch(110,.3),.45)
add(c['shak']+.05,thud(),.6)
for d in(0,.16):add(c['none']-.0+d,whoosh(.16,900,6000),.45);add(c['none']+.06+d,snap(),.8)
strike(c['none']+.03,.6)
for i in range(6):add(c['press']+.05+i*.25,lub(),.6+.06*i);add(c['press']+.1+i*.25,tickk(),.5,.5)
strike(c['again']+.35,.5);[add(c['again']+.1+i*.16,zap()[:int(.1*sr)]*np.linspace(1,0,int(.1*sr)),.13) for i in range(6)]
def tile(k):add(c[k],whoosh(.2,300,3000),.35,-.3);add(c[k]+.15,snap(),.8,-.3);add(c[k]+.15,thud(),.4,-.3)
def done_(k):add(c[k]+.06,key(),.9,-.3);add(c[k]+.10,key(),.7,-.3)
for k in('clear','mag','bring','deliv'):tile(k)
for k in('mag','bring','deliv','lives'):done_(k)
add(c['clear']+.05,cloth(.5),.6);add(c['clear']+.25,hiss(.85),.10);add(c['air'],breath(.45),.35)
for i in range(3):add(c['mag']+.22+i*(1/2.6),drop(460),.32)
s=c['vein'];add(s+.08,gush(.75),.22);[add(s+.1+i*.09,drop(rng.uniform(500,760)),.10) for i in range(8)]
s=c['makes'];[add(s+.05+i*.13,zap()[:int(.09*sr)]*np.linspace(1,0,int(.09*sr)),.20*max(.1,1-i/7)) for i in range(7)];add(s+.1,whoosh(1.,200,2600,0),.5);add(s+1.05,cloth(.4),.6);add(s+1.1,thud(),.4)
s=c['bring'];b=s+.1;gap=.36
while b<c['deliv']-.1:add(b,lub(),float(np.interp(b,[s,c['steady'],c['deliv']],[.85,.45,.3])));b+=gap;gap*=1.09
for i in range(12):add(c['hour']+i*.066,tickk(),.5,-.4)
add(c['down'],soft(1.6,90,900)[::-1],.6);add(c['stroke'],whoosh(.35,200,2200),.5);add(c['stroke']+.05,thud(),.6)
add(c['steady']+.15,breath(.8),.30);add(c['deliv']+.1,cloth(.6),.45);add(c['deliv']+.3,breath(.5),.16,.2)
s=c['pout'];add(s+.05,thunder(1.1),.35);add(c['out'],squelch(110,.4),.5);add(c['out'],soft(.7,120,900)[::-1],.7)
s=c['lives'];add(s+.05,crack(),.35);add(s+.45,crack(),.25,.3);add(s+.08,thunder(1.6),.7);add(s+.6,soft(.8,90,700)[::-1],.5)
s=c['keep'];add(s,whoosh(.22,300,3000),.45,-.3);add(s+.2,snap(),.7,-.3)
for i in range(30):x=s+.37+(c['end']-.3-s-.35)*(i/30);add(x,tickk(),.22+.1*(i%7==0),-.3)
add(s+1.2,thunder(1.),.18)
add(c['end']+.1,soft(1.,300,1400),.16);add(c['eyes']+.35,soft(1.2,80,700),.8);add(c['sky']+.22,crack(),.35);add(c['sky']+.26,thunder(1.),.6);add(D-.5,cloth(.35),.25)
done('/home/claude/px/vid/afterstorm/mix.wav',((c['find'],c['shak']),(c['bring'],c['steady']),(c['pout'],c['keep'])))
