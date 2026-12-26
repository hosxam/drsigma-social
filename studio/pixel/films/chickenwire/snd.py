import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('chickenwire','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F,math
c=C;U=rng.uniform
for k in('bad','today','germ','like','body','then','nerve','now','toes','anx','anx2','xc','cw','gbs','hosp','because','meas','treat','most','never','dinner'):cut(c[k])
cut(c['dinner']+.98)
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def step():t=T(.14);return .9*np.sin(2*np.pi*(125*t-280*t*t))*np.exp(-t*34)+.45*bp(rng.standard_normal(len(t)),400,1900)*np.exp(-t*55)
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def crack():t=T(.12);return bp(rng.standard_normal(len(t)),1800,9000)*np.exp(-t*60)*(rng.random(len(t))>.55)
def buzz(d):t=T(d);return bp(rng.standard_normal(len(t))*(np.sin(2*np.pi*31*t)>.1),900,4200)*np.minimum(1,np.minimum(t*20,(d-t)*20))
def low(d,g=1):t=T(d);return bp(rng.standard_normal(len(t)),70,300)*np.minimum(1,np.minimum(t*6,(d-t)*6))*g
def hall(a,b,g=.10):add(a,low(b-a),g)
def foot(t,g=1.):add(t,rev(step(),.5,.4),g);add(t+.02,nz(.12,900,4200,34),.30*g)
# 1 hook
hall(0,c['bad'],.25);add(0,swish(.24,500,3000),.35);add(.02,nz(.25,300,1400,9),.2);foot(.42,1.15);add(.42,rev(thud(),.6,.5),.6);add(.44,snap(),.55);add(.45,nz(.10,250,1200,30),.5);add(.5,breath(.3),.28)
# 2 dinner, the calendar runs back
a=c['bad']
for i in range(14):add(a+.08+i*.045,key(),.42,.3);add(a+.08+i*.045,nz(.04,900,4000,90),.18,.3)
add(a+.1,hiss(1.0),.035);add(a+.74,snap(),.5,.3)
# 3 stairs again
a=c['today'];hall(a,c['germ'],.2);add(a+.3,swish(.35,450,2400),.26);foot(a+.10+1.3*.72,.95);add(a+1.1,nz(.2,250,1200,18),.35);add(a+1.25,breath(.7),.24)
add(c['what'],whoosh(.35,150,2000),.35);add(c['stom'],rev(thud(),.6,.5),.6);add(c['stom']+.03,low(.6),.5)
for i in range(9):add(c['stom']+.25+i*.08,drop(380+18*(i%3)),.10,-.2)
add(c['legq'],rev(thud(),.6,.5),.6);add(c['legq'],buzz(.4),.08)
# 4 the germ
def bub(a,b,g=.10,s=.11):
    for t in np.arange(a,b,s):add(t+U(0,.05),drop(U(180,420)),g*U(.5,1),U(-.5,.5))
def wet(a,b,g=.2):add(a,low(b-a),g)
wet(c['germ'],c['then'],.32);bub(c['germ'],c['like'],.12);add(c['germ'],whoosh(.5,120,1500),.4)
for t in np.arange(c['germ']+.2,c['like'],.23):add(t,swish(.16,250,1100),.20,.2)
add(c['coat'],snap(),.5)
for i in range(7):add(c['coat']+.05+i*.06,nz(.03,1800,6000,110),.26,-.3+.1*i)
add(c['own']-.36,swish(.26,400,3200),.4);add(c['own']-.12,snap(),.6);add(c['own']+.1,rev(snap(),.4,.4),.7);add(c['own']+.18,rev(snap(),.4,.4),.7)
# 5 antibodies
a=c['body']
for i in range(12):add(a+.15+i*.05,swish(.2,700,3500),.15,U(-.6,.6));add(a+.74+i*.05,snap(),.50,U(-.4,.4));add(a+.75+i*.05,nz(.05,200,900,50),.3)
z=c['clear'];add(z+.05,rev(nz(.6,500,5000,7),.4,.4),.45);bub(z+.05,z+.8,.16,.05)
for i in range(13):add(c['then']+i*.07,swish(.3,500,2600),.15,(-1)**i*.6)
wet(c['then'],c['toes'],.24)
# 6 nerve
a=c['nerve'];add(a+.1,snap(),.5);add(c['wrap'],swish(.45,300,1800),.35)
for i in range(5):add(c['wrap']+i*.07,nz(.05,300,1300,50),.3)
add(c['gaps']+.1,whoosh(.25,400,3000),.25);add(c['gaps']+.28,snap(),.55)
def zip_(t,g=.5,p=0.):add(t,buzz(.27),g*.32,p);add(t+.28,crack(),g*1.2,p);add(t+.28,nz(.07,250,1300,50),g*.8,p)
s=c['sig'];add(s,crack(),.5)
for k in range(5):
    if s+k*.42+.13<c['now']-.1:zip_(s+k*.42+.13,.55,.15)
a=c['now']
for i in range(14):add(a+.35+i*.05,snap(),.42,U(-.5,.5));add(a+.36+i*.05,nz(.06,160,700,45),.35)
b=c['short'];add(b,crack(),.55);add(b+.12,buzz(.3),.17);add(b+.36,nz(.6,1500,7000,7)*.7,.40);add(b+.40,rev(swish(.55,150,800),.4,.4),.6);bub(b+.6,b+1.15,.08,.09)
# 7 climbing : the line drags upward, a tick for every step
hall(c['toes'],c['anx'],.3)
for t in np.arange(c['toes']+.1,c['legs']+.2,.055):add(t,nz(.02,2500,8000,160),.22*U(.4,1),U(-.6,.6))
pv=F.level(c['toes'])
for t in np.arange(c['toes'],c['cw'],1/60):
    n=F.level(t)
    if int(n*16)!=int(pv*16):add(t,key(),.5);add(t,nz(.06,140,600,50),.5)
    pv=n
add(c['legs']+.02,rev(low(.7),.4,.4),.7);add(c['arms']+.02,rev(low(.6),.4,.4),.7);add(c['its'],rev(thud(),.8,.6),.7)
# 8 the knee
def tap(t,g=1.):add(t-.24,swish(.24,400,2600),.35*g,.3);add(t,rev(thud(),.4,.35),.85*g);add(t,nz(.05,500,2200,70),.7*g)
add(c['anx']+.02,snap(),.6);add(c['anx']+.2,breath(.5),.2);tap(c['tap']+.42);hall(c['anx'],c['cw'],.12)
h=c['kick']-.38;tap(h,.9);add(h+.05,swish(.35,300,1700),.55);add(h+.38,nz(.12,250,1100,30),.35)
for d in(.06,.22):add(c['xc']+d,whoosh(.16,900,6000),.42);add(c['xc']+d+.06,snap(),.75)
for i in range(10):add(c['cw']+i*.07,key(),.5);add(c['cw']+i*.07,nz(.06,140,600,50),.45)
add(c['lost']-.05,whoosh(.25,300,2600),.3);tap(c['lost']+.62,.9)
# 9 name, ward
a=c['gbs'];add(a,rev(thud(),.9,.7),.9);wet(a,c['hosp'],.24)
for t in(a+.3,a+.75,a+1.2):add(t,crack(),.28)
a=c['hosp'];hall(a,c['because'],.2);add(a+.05,nz(.4,300,1500,9),.25);add(a+.2,breath(.6),.2)
# 10 chest : breaths that shrink
t=math.ceil(c['because']*1.3)/1.3
while t<c['meas']:
    g=lp_=F.lp(1,.25,F.ss(t,c['fail0']+.2,c['fail']+.3));add(t,breath(.42),.42*g);add(t+.40,breath(.32),.26*g);add(t+.2,low(.3),.35*g);t+=1/1.3
add(c['because']+.2,rev(low(1.5),.4,.4),.6);add(c['oxy']+.1,snap(),.4,-.3);add(c['fail'],rev(thud(),.8,.6),.7)
# 11 blowing, three times, weaker
add(c['meas']+.05,swish(.18,500,3000),.3,-.3)
for i,(t,f) in enumerate(F.BLW):
    add(t-.30,breath(.24),.22);add(t,bp(rng.standard_normal(int(.55*sr)),350,2400)*np.sin(np.pi*T(.55)/.55)**.7,.62*f,.2)
    for k in range(int(9*f)+1):add(t+.03+k*.042,key(),.34,-.3)
    add(t+.42,snap(),.5,-.3)
# 12 drip, washing off, the signal again
a=c['treat']
for k in range(3):
    q=a+(k+1)/2.3-.02
    if q<c['most']:add(q,rev(drop(620),.3,.4),.55)
wet(a,c['never'],.22);m=c['most'];add(m+.05,rev(swish(.9,250,1800),.4,.4),.55);bub(m+.1,m+1.,.13,.06)
for t in(m+.62,m+1.02,m+1.42):zip_(t,.5,.15)
for i in range(5):add(m+.3+i*.33,swish(.16,900,5000),.34,-.4);add(m+.3+i*.33,snap(),.22,-.4)
# 13 end
a=c['never'];hall(a,c['dinner'],.2);add(a+.2,swish(.35,450,2400),.26);foot(a+1.25*28/22*.72,.9)
a=c['dinner'];add(a+.05,rev(thud(),.7,.6),.7);add(a,hiss(.95),.035);add(a+.35,nz(.05,1500,5000,60),.2)
a=a+.98;add(a+.1,swish(.45,400,2400),.36);add(a+.15,nz(.3,300,1400,9),.2)
done('/home/claude/px/vid/chickenwire/mix.wav',((c['germ'],c['toes']),(c['gbs'],c['hosp']),(c['most'],c['never'])))
