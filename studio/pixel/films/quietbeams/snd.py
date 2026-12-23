import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('quietbeams','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
import math
def nzb(d,l,h):t=T(d);return bp(rng.standard_normal(len(t)),l,h)
_wh=whoosh
def whoosh(d=.4,l=300,h=3500,up=1):
    if h>1300:return _wh(d,l,h,up)
    return nzb(d,l,h)*np.sin(np.pi*T(d)/d)**2
def latch():t=T(.06);return bp(rng.standard_normal(len(t)),1600,5200)*np.exp(-t*110)
def tickk():t=T(.03);return nzb(.03,2200,7000)*np.exp(-t*190)
def cloth(d=.5):t=T(d);return nzb(d,900,5200)*np.sin(np.pi*t/d)**1.4*(.6+.4*np.abs(np.sin(2*np.pi*7*t)))
def scuff(d=.2):t=T(d);return nzb(d,350,2600)*np.exp(-t*16)*np.minimum(1,t*200)
def chip(f=1200):t=T(.09);return nzb(.09,f*.6,f*2.4)*np.exp(-t*70)+.4*np.sin(2*np.pi*f*.5*t)*np.exp(-t*90)
def grind(d=.5):t=T(d);n=rng.random(len(t));return (bp((n>.996).astype(float)*4,500,3600)+.25*nzb(d,180,900)*(.5+.5*np.sin(2*np.pi*23*t)))*np.sin(np.pi*t/d)**.5
def squelch(f=260,d=.14):t=T(d);return (np.sin(2*np.pi*(f*t+900*t*t))*.6+nzb(d,250,1500)*.7)*np.exp(-t*26)*np.minimum(1,t*300)
def trowel(d=.16):t=T(d);return nzb(d,1400,5000)*np.sin(np.pi*t/d)**2*.8
def bonecrack():
    t=T(.32);a=nzb(.32,500,5200)*np.exp(-t*60)*1.3;b=np.zeros_like(a);n=int(.045*sr);q=nzb(.32,900,6500)*np.exp(-t*85);b[n:]=q[:len(a)-n];return a+b+np.sin(2*np.pi*(170*t-150*t*t))*np.exp(-t*30)*.7
def pop():t=T(.10);return np.sin(2*np.pi*(420*t-900*t*t))*np.exp(-t*42)
def crossx(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+.06+d,snap(),.8)
import re as _re
_src=open('/home/claude/px/vid/quietbeams/film.py').read();_c=_re.search(r"CUT=\[(.*?)\]",_src).group(1)
for k in _re.findall(r"'(\w+)'",_c):
    if k not in('xr',):cut(c[k])
cut(c['solid']-.02);cut(c['end']+.34)
# slipper catches, she goes down on one hand
add(0.,scuff(.25),1.0,.2);add(.06,rev(thud()),.7);add(.10,cloth(.6),.8);add(.35,scuff(.2),.5,.2);add(c['fell']+.05,cloth(1.),.7);add(c['fell']+.35,breath(.5,1),.22);add(c['hand']+.50,rev(thud()),1.25,-.2);add(c['hand']+.53,cloth(.3),.5);add(c['hand']+.51,scuff(.18),.7,-.3)
add(c['xr'],hiss(.5),.10);add(c['xr'],whoosh(.5,200,2400),.4);add(c['snap'],rev(bonecrack(),.5,.3),1.7);add(c['snap']+.02,thud(),.8);[add(c['snap']+.08+.05*i,tickk(),.4,rng.uniform(-.6,.6)) for i in range(7)]
add(c['since']+.2,breath(.7,0),.18);add(c['since']+.9,breath(.6,1),.14);add(c['since']+.2,cloth(.7),.25)
# the bone opens
add(c['open'],hiss(.6),.10);add(c['lid'],grind(.6),.9);add(c['lid'],whoosh(.6,250,2600),.5);add(c['lid']+.5,latch(),.5);add(c['ins'],whoosh(.8,200,1800),.45);add(c['solid']+.05,whoosh(.9,200,2400),.45);add(c['scaf']+.05,whoosh(1.8,160,1500,0),.5)
[add(c['thou']+.05+.075*i,chip(900+90*(i%7)),.20,.7*math.sin(i*1.9)) for i in range(14)]
# the crews
t=c['crews']+.1
while t<c['takes']:add(t,squelch(170,.12),.18,-.3);t+=.31
t=c['takes']+.02
while t<c['then']-.1:add(t,grind(.17),.55 if t<c['builds'] else .22,.25);add(t+.05,chip(1100),.22 if t<c['builds'] else .10,.25);t+=.19
t=c['builds']+.06
while t<c['then']-.1:add(t,trowel(),.42 if t<c['years'] else .28,-.35);add(t+.11,pop(),.13,-.35);t+=.24
[add(c['then']-.1+.055*i,cloth(.14),.5,.6*(-1)**i) for i in range(11)];[add(c['then']-.06+.055*i,latch(),.22,.6*(-1)**i) for i in range(11)]
# the golden fence fades; they get through
[add(c['drop']+.04*i,hiss(.18)*np.exp(-T(.18)*12),.22,.6*(-1)**i) for i in range(10)];add(c['drop'],nzb(.7,300,1600)*np.exp(-T(.7)*4),.3)
t=c['hold']
while t<c['now']-.1:add(t,squelch(120,.18),.28,.3*math.sin(t*5));t+=.22
[add(c['now']-.25+.03*i,tickk(),.35,.6*(-1)**i) for i in range(8)]
for i in range(3):add(c['now']+.12+.07*i,rev(thud()),.75,-.4+.4*i)
t=c['now']+.2
while t<c['beams']-.05:add(t,grind(.16),.75,.5*math.sin(t*9));add(t+.04,chip(1000),.30,.5*math.sin(t*7));t+=.11
# beams thin and drop out
[add(c['beams']+.1+.13*i,chip(700+60*(i%5)),.38,.6*math.sin(i*2.1)) for i in range(12)];[add(c['gone']+.05+.2*i,bonecrack(),.22,.5*(-1)**i) for i in range(3)]
add(c['felt']+.2,breath(.8,0),.12);[add(c['ache']+.1+.21*i,chip(620),.20,.6*(-1)**i) for i in range(6)]
# old film, crossed out
add(c['bad'],nzb(c['but']-c['bad'],1500,5000)*(.5+.5*np.sign(np.sin(2*np.pi*16*T(c['but']-c['bad'])))),.045);add(c['bad']+.75,rev(thud()),.6);crossx(c['x']+.02)
add(c['but']+.05,whoosh(.32,300,2600),.45);add(c['but']+.36,latch(),.7);add(c['health']+.12,rev(thud()),1.1);add(c['health']+.14,thud(),.4);add(c['health']+.2,whoosh(.5,200,1500,0),.35)
add(c['when']+.12,rev(bonecrack(),.5,.3),1.5);add(c['when']+.13,thud(),.7);add(c['dx']-.1,whoosh(.25,300,3200),.5);add(c['dx']+.08,rev(thud()),1.);add(c['ost']+.08,rev(thud()),1.2);add(c['ost']+.1,grind(.4),.4)
# hip scan
add(c['even'],servo(.85),.05);add(c['even'],nzb(.85,2600,7000)*np.minimum(1,T(.85)*8),.05);add(c['even']+.86,latch(),.7);add(c['better']+.05,whoosh(.35,300,2400),.3);add(c['better']+.3,latch(),.6)
# plaster, hip, weights, milk, tablet
[add(c['fix']+.03+.075*i,cloth(.10),.6,.5*(-1)**i) for i in range(8)];add(c['fix']+.03,nzb(.6,500,2600)*np.sin(np.pi*T(.6)/.6),.16);add(c['hip'],whoosh(.75,180,2000),.55);add(c['hip']+.6,rev(thud()),.7);[add(c['ex']+.12+.3*i,latch(),.45,.3*(-1)**i) for i in range(2)];[add(c['ex']+.10+.3*i,cloth(.25),.45) for i in range(2)]
add(c['cal']+.24,rev(thud()),.7);add(c['cal']+.25,latch(),.7);[add(c['cal']+.3+.09*i,drop(260+30*i),.12) for i in range(4)];add(c['tab']+.05,whoosh(.25,300,2200),.35);add(c['tab']+.30,rev(chip(1500)),1.1);add(c['tab']+.30,thud(),.6);add(c['tab']+.62,chip(1700),.5);add(c['tab']+.86,chip(1800),.25)
[add(c['slow']-.15+.02*i,tickk(),.16,-.7+.05*i) for i in range(28)]
t=c['slow'];g=.13
while t<c['roll']-.2:add(t,grind(.18),max(.06,.5-.42*(t-c['slow'])),.4*math.sin(t*8));t+=g;g*=1.35
t=c['slow']+.25
while t<c['roll']-.1:add(t,trowel(),.34,.4*(-1)**int(t*4));t+=.20
# rug rolls up, rolls back out, slipper comes
add(c['roll']+.10,nzb(1.05,250,2200)*np.sin(np.pi*T(1.05)/1.05)**.7*(.7+.3*np.sin(2*np.pi*9*T(1.05))),.42);[add(c['roll']+.2+.12*i,chip(560),.16,.3) for i in range(8)];add(c['mess']+.03,rev(thud()),.8,-.3);[add(c['mess']+.2+.16*i,chip(640),.15,.5*(-1)**i) for i in range(5)]
add(c['end'],nzb(.34,300,2800)*np.sin(np.pi*T(.34)/.34),.6);add(c['end']+.30,rev(thud()),.8);add(D-.34,scuff(.2),.6,.4);add(D-.12,scuff(.12),.6,.3)
done('/home/claude/px/vid/quietbeams/mix.wav',((c['lid'],c['then']),(c['her'],c['bad']),(c['slow'],c['roll'])))
