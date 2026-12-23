import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('silentshield','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
sys.path.insert(0,'/home/claude/px/vid/silentshield');import film as FM
def cloth(d):t=T(d);n=rng.standard_normal(len(t));return bp(n,900,5200)*(.55+.45*np.sin(2*np.pi*23*t+3*np.sin(2*np.pi*5*t)))*np.sin(np.pi*t/d)**.7
def clunk():t=T(.22);return np.sin(2*np.pi*(95*t-90*t*t))*np.exp(-t*20)+.5*bp(rng.standard_normal(len(t)),400,2600)*np.exp(-t*60)
def tick():t=T(.03);return bp(rng.standard_normal(len(t)),2200,5200)*np.exp(-t*260)
def plop(f=300,d=.12):t=T(d);return (np.sin(2*np.pi*(f*t+1100*t*t))*.7+bp(rng.standard_normal(len(t)),250,1500)*.4)*np.exp(-t*28)*np.minimum(1,t*300)
def fizz(d=.25):t=T(d);return bp(rng.standard_normal(len(t)),2600,8500)*np.exp(-t*14)*(.6+.4*np.sign(np.sin(2*np.pi*70*t)))
def crack():
    t=T(.22);o=bp(rng.standard_normal(len(t)),1800,8000)*np.exp(-t*50)
    for i in range(5):k=int(rng.uniform(.01,.16)*sr);m=int(.03*sr);o[k:k+m]+=bp(rng.standard_normal(m),3000,9500)[:len(o[k:k+m])]*np.exp(-np.arange(m)/sr*150)[:len(o[k:k+m])]*.8
    return o
def glug():t=T(.10);return np.sin(2*np.pi*(210*t+1500*t*t))*np.sin(np.pi*t/.10)
def bed(a,b,l,h,g,w=.37):n=int((b-a)*sr);q=np.arange(n)/sr;m=1+.35*np.sin(2*np.pi*w*q+1);add(a,bp(rng.standard_normal(n),l,h)*m*np.minimum(1,np.minimum(q*6,(n/sr-q)*6)),g)
def road(a,b,g=.20):
    bed(a,b,55,240,g);bed(a,b,500,1500,g*.22,.9);x=a+.12
    while x<b-.1:add(x,thud(),.16);add(x+.09,thud(),.11);x+=.92
def lamps(a,b):
    for i in range(int(a*330/520)-1,int(b*330/520)+2):
        x=(i+.5)*520/330
        if a<x<b-.15:add(x-.15,whoosh(.32,250,2400),.16,.4*(-1)**i)
def kicks(a,b):
    x=a+.1
    while x<b-.1:add(x,cloth(.10),.10,.2);add(x+.04,plop(170,.07),.10);x+=4/8.2
for k in('got','now','why','drv','four','well','clr','small','unt','d3','yel','smile','send','vom','find','take','read','give','reb','best','still','sure','treat','end','right'):cut(c[k])
# hook
road(0,c['got'],.22);kicks(0,.3);add(.24,whoosh(.42,300,5200),.7);add(.42,plop(260),.45);add(.56,crack(),1.0,-.2);add(.57,snap(),.7,-.2)
# bottle rolls out, door moves
a=c['got'];n=int(.8*sr);q=np.arange(n)/sr;add(a+.03,bp(rng.standard_normal(n),260,1500)*(.5+.5*np.sin(2*np.pi*(9*q-3*q*q)))*np.exp(-q*2.4),.55)
for x,g in((.02,.6),(.36,.35),(.62,.2)):add(a+x,clunk(),g,.1)
add(a+.80,tick(),.6,.3);add(a+.86,tick(),.4,.3)
for a,b in((c['now'],c['trap']),(c['end'],D-.05)):road(a,b);lamps(a,b);kicks(a,b)
add(c['drv']+.05,whoosh(.8,180,1500),.3)
# trap : the car noise is sucked away
a=c['trap'];add(a,whoosh(.35,300,4500,0),.6);add(a+.10,thud(),.9);bed(a,c['clr'],45,130,.30,1.6);add(a+.36,thud(),.6);add(c['down']+.02,whoosh(1.0,140,2600),.7);add(c['clr']-.05,plop(150,.2),.6)
# liver
bed(c['clr'],c['unt'],90,420,.16,.8);bed(c['reb'],c['best'],90,420,.16,.8)
for i in range(6):add(c['clr']+.15+i*.17,plop(260+30*(i%3)),.22,.3*(-1)**i)
last=-1
for t0,a_,b_,d,cc in sorted(FM.S.tox,key=lambda z:z[0]+z[3]):
    x=t0+d;p=(b_[0]-150)/220
    if not(c['small']<x<c['unt'] or c['reb']<x<c['best']):continue
    if x-last<.045:continue
    last=x
    if cc:add(x,fizz(.2),.30,p);add(x,crack() if c['much']<x<c['hurt'] else plop(340),.30 if x<c['much'] or x>30 else .42,p)
    else:add(x,plop(120,.16),.42,p);add(x+.02,fizz(.18),.22,p)
add(c['turns']-.05,fizz(.35),.55);add(c['gone']+.12,thud(),1.0);add(c['gone']+.14,crack(),.8);add(c['much'],whoosh(.7,200,3200),.45)
for i in range(4):add(c['hurt']+.1+i*.34,thud(),.32)
# untreated preview, then rewind
bed(c['unt'],c['smile']-.3,50,170,.22,.5);add(c['d1'],snap(),.8,.5);add(c['d3']-.2,cloth(.18),.6,.5);add(c['d3']-.06,snap(),.8,.5);add(c['yel']+.03,whoosh(.6,120,1500),.4);add(c['conf'],whoosh(.7,200,1400,0),.3,-.4)
t=T(.42);add(c['smile']-.34,bp(rng.standard_normal(len(t)),900,6000)*(.5+.5*np.sign(np.sin(2*np.pi*(22+40*t)*t)))*np.sin(np.pi*t/.42),.55)
add(c['smile']+.06,whoosh(.3,300,3500),.45);add(c['smile']+.30,clunk(),.5)
for i in range(4):add(c['smile']+.5+i*.17,crack(),.30,.3*(-1)**i)
for x in(c['home'],c['vx']-.10):
    for d in(0,.16):add(x+d,whoosh(.16,900,6000),.45);add(x+.08+d,snap(),.85)
# clock back, tube, chart
for i in range(12):add(c['find']+.05+i*.072,tick(),.75,.1)
add(c['find']+.94,clunk(),.5)
for i in range(8):add(c['take']+.15+i*.13,glug(),.24,-.2)
for i in range(4):add(c['take']+.36+i*.22,tick(),1.,.4)
add(c['h4']+.17,clunk(),.55,.3)
t=T(.55);add(c['read'],bp(rng.standard_normal(len(t)),1600,4800)*(.5+.5*np.sin(2*np.pi*31*t))*np.sin(np.pi*t/.55)**.5,.30);add(c['read']+.84,clunk(),.75,-.3);add(c['read']+.55,whoosh(.32,300,3000),.3)
for i in range(2):add(c['high']+.05+i*.34,thud(),.55)
# antidote
add(c['give'],whoosh(.3,300,3500),.45);add(c['give']+.22,cloth(.2),.45);x=c['give']+.35
while x<c['reb']-.1:add(x,drop(420),.22);x+=.139
for i,(k,r_) in enumerate(sorted(FM.S.rt.items(),key=lambda z:z[1])):add(r_,snap(),.42,(k[0]-4)/7);add(r_,plop(300+8*i),.22,(k[0]-4)/7)
for i in range(8):add(c['best']+.2+i*.15,tick(),.9,.35)
add(c['h8']+.22,clunk(),.45,.3);x=c['best']+.3
while x<c['still']-.1:add(x,drop(420),.12,-.3);x+=.417
bed(c['best'],c['sure'],120,380,.08)
for i in range(3):add(c['sure']+.08+i*.45,cloth(.16),.25,.3*(-1)**i)
add(c['how']+.02,plop(200),.3,-.4);add(c['how']+.12,plop(230),.3,.4)
a=c['treat'];add(a+.02,clunk(),.9);add(a+.08,snap(),.8);add(a+.16,snap(),.8);add(a+.05,thud(),.7)
add(D-.45,whoosh(.4,300,4200),.4)
done('/home/claude/px/vid/silentshield/mix.wav',((c['clr'],c['unt']),(c['reb'],c['best'])))
