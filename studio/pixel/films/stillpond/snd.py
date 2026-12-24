import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('stillpond','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C
def nzb(d,l,h):t=T(d);return bp(rng.standard_normal(len(t)),l,h)
_wh=whoosh
def whoosh(d=.4,l=300,h=3500,up=1):
    if h>1300:return _wh(d,l,h,up)
    t=T(d);return nzb(d,l,h)*np.sin(np.pi*t/d)**2
def clank():t=T(.22);n=rng.standard_normal(len(t));return bp(n,900,3400)*np.exp(-t*55)+.5*bp(n,2600,6000)*np.exp(-t*24)+np.sin(2*np.pi*(170*t-200*t*t))*np.exp(-t*34)*.6
def flow(d,l=250,h=2200):t=T(d);return nzb(d,l,h)*np.minimum(1,np.minimum(t*8,(d-t)*8))*(.7+.2*np.sin(2*np.pi*1.7*t)+.1*np.sin(2*np.pi*4.3*t))
def splash(d=.55):t=T(d);return nzb(d,400,5200)*np.exp(-t*8)*np.minimum(1,t*200)+.6*nzb(d,150,700)*np.exp(-t*12)
def clink():t=T(.12);n=rng.standard_normal(len(t));return bp(n,3200,7500)*np.exp(-t*50)
def tickk():t=T(.03);return nzb(.03,2200,7000)*np.exp(-t*190)
def squish(d=.34):t=T(d);return nzb(d,120,900)*np.sin(np.pi*t/d)**1.4+.3*nzb(d,700,2400)*np.sin(np.pi*t/d)**3
def shiver(d):t=T(d);return nzb(d,140,900)*(.35+.65*np.abs(np.sin(2*np.pi*5.3*t+1.4*np.sin(2*np.pi*1.7*t))))*np.minimum(1,np.minimum(t*8,(d-t)*8))
def plops(a,b,n,g=.16):
    for i in range(n):add(a+(b-a)*(i+rng.random()*.6)/n,drop(rng.uniform(300,640)),g,rng.uniform(-.5,.5))
def crossx(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+.06+d,snap(),.8)
def pulse(a,b,g):
    for x in F.BT:
        if a<=x<b:add(x,thud(),g);add(x+.02,snap(),g*.12)
for k in('put','now','cham','pond','setb','neck','count','needs','never','fing','how','slow','butp','asp'):cut(c[k])
cut(F.LOOP)
# courtyard: pour, slip, fall, splash
add(0,flow(.22,500,4200),.5);h=F.SLIP+F.THIT;add(F.SLIP,whoosh(.36,300,3400,0),.6)
add(h,rev(clank(),.3,.2),1.1);add(h,thud(),.9);add(h+.01,splash(),.9);add(h+.22,rev(clank(),.25,.15),.55,.2);add(h+.44,clink(),.5,.2);plops(h+.15,h+.8,6,.14);add(h+.5,flow(1.2,300,2400),.12)
add(1.5,whoosh(.4,200,1200),.35);add(c['how']+.2,breath(1.1),.10)
a=F.REW;add(a,whoosh(.42,300,5000,1),.6)
for i in range(9):add(a+i*.045,tickk(),.35,.4-.1*i)
# pulse
add(c['put']+.1,whoosh(.45,300,2200),.35);add(c['put']+.62,thud(),.4)
pulse(c['put']+.66,c['now'],.62);pulse(c['now'],c['cham'],.55);pulse(c['hers'],c['pond'],.26);pulse(c['setb'],c['river'],.22);pulse(c['river'],c['neck'],.4);pulse(c['slow'],c['butp'],.55);pulse(c['butp'],c['count'],.2);pulse(c['needs'],c['asp'],.18);pulse(c['fing']+.34,F.LOOP,.65)
add(c['now']+.3,whoosh(1.6,150,1200),.55)
# chamber
add(c['cham'],flow(c['hers']-c['cham'],140,800),.30)
for i in range(3):
    t=c['cham']+.42+i*.62
    if t<c['hers']-.1:add(t,squish(),.85);add(t+.1,thud(),.35)
add(c['cham']+.32,snap(),.5);add(c['hers'],shiver(c['corner']+.6-c['hers']),.75);add(c['corner']+.05,whoosh(.6,200,1800),.4);add(c['corner']+.62,clink(),.35);add(c['pocket']+.1,snap(),.4)
a=c['good']-.05
for i in range(3):
    t=a+.30+i*.70
    if t<c['but']-.05:add(t,squish(.38),.9);add(t+.12,splash(.4),.28)
add(c['good'],flow(c['but']-c['good'],200,1300),.35);add(c['but'],shiver(c['pond']-c['but']-.05),.55);add(c['sits'],thud(),.6);add(c['sits']+.02,snap(),.5)
# channel
add(c['pond'],flow(c['setb']-c['pond'],420,4600),.55,-.2);plops(c['pond']+.1,c['setb'],7,.10);add(c['pond']+.05,flow(c['setb']-c['pond']-.05,200,900),.25)
# setting, clot
for i in range(10):add(c['setb']+.15+i*.17,tickk(),.30,rng.uniform(-.5,.5));add(c['setb']+.15+i*.17,nzb(.07,500,2200)*np.hanning(int(.07*sr)),.18)
add(c['clot'],shiver(c['slips']-c['clot']),.32)
for i in range(6):add(c['clot']+.15+i*.28,squish(.22),.30+.06*i)
add(c['slips']+.2,squish(.5),.9);add(c['slips']+.45,whoosh(.5,200,2200),.55);add(c['river'],flow(c['until']-c['river'],180,1500),.55);add(c['neck'],whoosh(1.3,180,2000),.45);add(c['brain'],whoosh(.6,250,2600),.3)
s=c['until']+.07;add(s,thud(),1.0);add(s,rev(snap(),.3,.2),.6);add(s+.3,nzb(1.0,100,520)*np.linspace(1,0,int(1.0*sr)),.55)
add(c['often']+.12,snap(),.5);add(c['butp']+.10,snap(),.5);crossx(c['butp']+.72);add(c['butp'],shiver(c['count']-c['butp']),.32)
# scale
add(c['count']+.45,whoosh(.25,600,4000),.3)
for k in('age','bp','dm','hh','st'):add(c[k],tickk(),.6,-.3);add(c[k]+.03,snap(),.4 if k in('age','bp') else .18,-.3)
for k in('age','bp'):t=c[k]+.46;add(t,rev(clank(),.2,.12),.6,-.3);add(t,thud(),.45);add(t+.1,servo(.22),.03)
add(c['bp']+.8,clink(),.35);add(c['two'],thud(),.4);add(c['two']+.03,clink(),.4)
# thinner, tablet
add(c['needs'],flow(c['asp']-c['needs'],220,1500),.30)
for i in range(16):add(c['needs']+.10+i*.075,drop(rng.uniform(420,760)),.085,rng.uniform(-.6,.6))
add(c['needs']+.5,nzb(.5,900,3800)*np.hanning(int(.5*sr)),.12)
add(c['asp']+.26,thud(),.6);add(c['asp']+.26,clink(),.5);crossx(c['cant']+.02)
# end
add(c['never'],flow(c['fing']-c['never'],500,4200),.34);plops(c['never']+.1,c['fing'],6,.08);add(c['fing']+.05,whoosh(.3,300,2200),.3);add(c['fing']+.32,thud(),.4)
add(F.LOOP,flow(D-F.LOOP,500,4200),.45);plops(F.LOOP,D-.1,5,.08)
done('/home/claude/px/vid/stillpond/mix.wav',[(c['cham'],c['pond']),(c['setb'],c['slow']),(c['needs'],c['never'])])
