import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('loanedshield','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;END=D-.42
_wh=whoosh
def whoosh(d=.4,l=300,h=3500,up=1):
    if h>1300:return _wh(d,l,h,up)
    t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def squelch(f=260,d=.14):t=T(d);return (np.sin(2*np.pi*(f*t+900*t*t))*.6+bp(rng.standard_normal(len(t)),250,1500)*.7)*np.exp(-t*26)*np.minimum(1,t*300)
def pops(a,b,n,g=.10,f0=500,f1=1500):
    for i in range(n):add(a+(b-a)*i/n+rng.uniform(0,.03),drop(rng.uniform(f0,f1)),g*rng.uniform(.5,1),rng.uniform(-.8,.8))
def crackle(a,b,n,g=.16):
    for i in range(n):add(a+(b-a)*i/n+rng.uniform(0,.03),snap(),g*rng.uniform(.4,1),rng.uniform(-.7,.7))
def clink(d=.16):t=T(d);return (np.sin(2*np.pi*3170*t)+.7*np.sin(2*np.pi*4730*t)+.5*np.sin(2*np.pi*6890*t))*np.exp(-t*42)*.5+bp(rng.standard_normal(len(t)),2500,9000)*np.exp(-t*120)
def clang(d=.5):t=T(d);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in((311,13),(733,16),(1187,20),(2090,28)))*.25+bp(rng.standard_normal(len(t)),800,6000)*np.exp(-t*60)*.8
def tk():t=T(.03);return bp(rng.standard_normal(len(t)),2200,5200)*np.exp(-t*260)
def page():t=T(.2);return bp(rng.standard_normal(len(t)),900,6500)*np.sin(np.pi*t/.2)**1.5*(1+.6*np.sin(2*np.pi*46*t))
def flip(t,p=.4):add(t,page(),.42,p);add(t+.16,snap(),.32,p)
def cloth(t,g=.16):add(t,bp(rng.standard_normal(9600),250,1600)*np.sin(np.pi*np.arange(9600)/9600)**2,g)
def rush(a,b,g=.12,l=200,h=1000):
    d=b-a;t=T(d);n=bp(rng.standard_normal(len(t)),l,h);add(a,n*(.55+.45*np.sin(2*np.pi*1.8*t))*np.minimum(1,np.minimum(t*8,(d-t)*8)),g)
def ticks(a,b,g=.2,r=2.):
    for i,t in enumerate(np.arange(a,b,1/r)):add(t,tk(),g*(1 if i%2 else .7),.5)
for k in('mum','hurry','virus','hepb','birth','grown','his','know','gets','liver','nine','race','n1','shows','learn','weeks','n2','ready','anti','now','today','dont','both','places','within','doses','small'):cut(c[k])
cut(END)
# hook: clock starts, two syringes slide in and touch
add(0,tk(),.8,.5);add(.02,whoosh(.26,500,4500),.5,-.5);add(.03,whoosh(.26,500,4500),.5,.5);add(.24,clink(),.55,-.5);add(.25,clink(),.55,.5);add(.24,thud(),.35);ticks(.5,c['mum']-.1,.34)
for t in(.45,1.6,c['hurry']+.1,c['his']+.2,c['dont']+.4,c['both']+.2,c['doses']+.3,c['small']+.3,c['small']+1.5,c['small']+2.7):add(t,breath(.65),.075)
add(c['well']+.27,key(),.6,.4);add(c['well']+.36,key(),.7,.4);cloth(c['mum']+.2,.14);add(c['hurry']+.03,rev(thud()),.35);ticks(c['hurry'],c['virus'],.25)
# blood
rush(c['virus'],c['hepb'],.18);pops(c['virus']+.1,c['hepb'],12,.07,350,900);add(c['hepb'],rev(thud()),.45);add(c['hepb']+.34,squelch(170,.26),.5);add(c['hepb']+.36,whoosh(.3,300,3500),.3)
rush(c['birth'],c['grown'],.17);add(c['birth']+.2,squelch(130,.3),.4)
for i in range(4):add(c['birth']+.5+.30*i,squelch(300+30*i,.16),.34,rng.uniform(-.4,.4))
# grown body
for i in range(5):add(c['grown']+.25+i*.10,squelch(190+22*i,.18),.30,-.5+.25*i)
crackle(c['grown']+.5,c['grown']+.95,10,.3);add(c['grown']+.75,whoosh(.6,250,3500),.42);add(c['grown']+1.16,key(),.6,.5);add(c['grown']+1.26,key(),.7,.5)
# asleep, invaded
rush(c['know'],c['gets'],.10,120,500);add(c['know']+.4,whoosh(1.0,150,800),.24);add(c['gets']+.05,whoosh(.35,200,2400),.34)
for i in range(7):add(c['gets']+.4+i*.07,squelch(230+15*i,.12),.22,rng.uniform(-.5,.5))
for i in range(8):add(c['liver']+.26+i*.066,squelch(180+14*i,.16),.34,rng.uniform(-.5,.5))
add(c['stays'],rev(thud()),.7);add(c['stays'],thud(),.4)
for i in range(9):add(c['nine']+.10+.80*(i+1)/9,thud(),.30,-.5+.12*i);add(c['nine']+.10+.80*(i+1)/9,snap(),.32,-.5+.12*i)
# race, needle one
add(c['race'],whoosh(.3,300,3500),.32);add(c['race']+.16,snap(),.4);ticks(c['race']+.1,c['n1'],.45,4)
add(c['n1']+.05,whoosh(.35,400,4500),.32);add(c['n1']+.35,servo(.9)*.35,.12);pops(c['n1']+.45,c['shows'],14,.14,700,1500)
rush(c['shows'],c['learn'],.12);add(c['shows']+.1,whoosh(1.2,200,1100),.22);w=c['shows']+.62*(c['learn']-c['shows']);add(w,squelch(240,.2),.5);add(w,rev(thud()),.5);add(w+.05,whoosh(.45,250,2600),.3)
# forge
d=c['strong']-c['learn'];pops(c['learn']+.1,c['strong']-.1,16,.07,600,1300)
for i in range(9):add(c['learn']+.25+i*d/10,clink(.10),.20+.02*i,rng.uniform(-.4,.4));add(c['learn']+.25+i*d/10,snap(),.35)
add(c['strong']-.05,clang(),.6);add(c['strong']+.05,whoosh(.5,900,7000),.24)
for q in(.35,.72,1.08):flip(c['weeks']+q)
for i in range(4):add(c['weeks']+.15+i*.3,clink(.08),.14)
# needle two, ready shield
add(c['n2']+.05,whoosh(.35,400,4500),.32);pops(c['n2']+.2,c['ready'],14,.14,900,1800)
add(c['ready'],whoosh(.28,300,5000),.5);add(c['ready']+.26,clang(),.8);add(c['ready']+.26,thud(),.7);add(c['ready']+.28,rev(thud()),.3)
def bounce(a,b,t0,n=7):
    for i in range(n):
        for k in range(-2,6):
            t=t0+(k+.53-i/n)/.95
            if a+.05<t<b-.05:add(t,clink(.09),.20,rng.uniform(-.6,.6));add(t,thud(),.16)
bounce(c['ready']+.3,c['anti'],c['ready']-1);bounce(c['now'],c['today'],c['now']);bounce(c['today'],c['dont'],c['today'])
pops(c['anti'],c['now'],26,.11,900,1900);crackle(c['anti']+.1,c['now'],9,.16);cloth(c['other']+.2)
add(c['fade'],whoosh(.8,900,7000,0),.30);crackle(c['fade']+.1,c['today'],12,.14)
for i in range(5):add(c['today']+.3+i*.2,clink(.08),.15);add(c['today']+.3+i*.2,snap(),.25)
add(c['later']+.28,clang(),.6)
# not next month
add(c['dont']+.12,thud(),.55);add(c['dont']+.12,snap(),.5)
for i in range(6):add(c['dont']+.5+i*.09,squelch(200+15*i,.13),.2,rng.uniform(-.5,.5))
for q in(0,.16):add(c['dont']+1.0+q,_wh(.14,900,6000),.6);add(c['dont']+1.08+q,snap(),.7)
add(c['both']-.06,whoosh(.24,500,4500),.5);add(c['both']+.16,clink(),.55,-.5);add(c['both']+.17,clink(),.55,.5)
add(c['places']+.05,whoosh(.3,200,1100),.3);add(c['places']+.42,squelch(420,.1),.24,-.5);add(c['places']+.46,squelch(440,.1),.24,.5);add(c['places']+.58,snap(),.35,-.4);add(c['places']+.62,snap(),.35,.4)
add(c['within']+.05,thud(),.45)
for i in range(18):add(c['within']+.05+i*.05,tk(),.42,-.4+.045*i)
add(c['within']+.92,clink(.2),.4);add(c['within']+.92,thud(),.4)
for i in range(5):t=c['doses']+.08+i*.26;add(t,page(),.28,-.3+.15*i);add(t+.13,thud(),.28);add(t+.24,key(),.55)
add(c['doses']+1.2,clang(),.42)
# borrowed, kept
cloth(c['small']+.2,.18);add(c['borrow'],whoosh(.2,400,3500),.35,-.4);add(c['borrow']+.15,clang(),.42);add(c['keep']-.12,whoosh(.5,900,7000,0),.2);add(c['keep']+.12,clang(),.55);add(END-.15,whoosh(.35,250,4000),.3);add(END+.1,tk(),.6,.5)
done('/home/claude/px/vid/loanedshield/mix.wav',[(c['virus'],c['his']),(c['know'],c['gets']),(c['shows'],c['n2'])])
