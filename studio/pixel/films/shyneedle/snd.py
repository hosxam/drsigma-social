import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('shyneedle','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F,math
c=C;U=rng.uniform
for k in('coat','brain','small','adr','heart','ves','climb','hm2','so','why','tab','mask','high','easy','send','meas','night','own','out','norm','ont','wait','hosp','nei','only'):cut(c[k])
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def bed_(d,l,h,f=.15):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t,d-t)/f)
def step():t=T(.10);return .8*np.sin(2*np.pi*(120*t-300*t*t))*np.exp(-t*42)+.5*bp(rng.standard_normal(len(t)),500,2600)*np.exp(-t*60)
def heel():t=T(.07);return .7*np.sin(2*np.pi*210*t)*np.exp(-t*70)+.8*bp(rng.standard_normal(len(t)),900,3800)*np.exp(-t*95)
def lub(g=1.):t=T(.15);return (np.sin(2*np.pi*(78*t-90*t*t))*np.exp(-t*24)+.18*bp(rng.standard_normal(len(t)),90,420)*np.exp(-t*30))*np.minimum(1,t*180)*g
def dub(g=1.):t=T(.11);return (np.sin(2*np.pi*(104*t-130*t*t))*np.exp(-t*34)+.16*bp(rng.standard_normal(len(t)),120,600)*np.exp(-t*40))*np.minimum(1,t*180)*g
def tickw(a,b,n,g=.35):   # needle sweeping over the teeth of the dial
    for i in range(n):add(a+(b-a)*(i/n)**.8,nz(.025,2200,8000,190),g*(.6+.5*i/n),-.25)
    add(b,nz(.05,900,4200,90),g*1.5,-.25)
def pump(t0,n=4,g=.2,p=-.2):
    for i in range(n):add(t0+i*.17,swish(.14,250,1500),g,p);add(t0+i*.17+.12,nz(.03,700,2600,120),g*.6,p)
def room(a,b,l,h,g):add(a,bed_(b-a,l,h),g)
# hook: door, heels, needle
add(0,servo(.22),.07,.4);add(.02,whoosh(.42,200,1800),.42,.4);add(.03,nz(.12,400,2200,30),.6,.5);add(.50,rev(thud(),.4,.4),.7,.5)
for i,t in enumerate((.22,.46,.72)):add(t,heel(),.5,.45-.1*i)
tickw(.17,.42,14,.5);add(.42,thud(),.45,-.2);room(0,c['home'],120,420,.05)
add(c['home']-.02,whoosh(.28,300,2600),.35);tickw(c['home']+.14,c['home']+.6,11,.3);room(c['home'],c['which'],90,300,.05)
add(c['home']+.7,swish(.5,150,600),.18)
add(c['which'],rev(thud(),.5,.4),.75);add(c['which']+.02,snap(),.5)
# coat
for i in range(6):add(c['coat']+.02+i*.235,rev(heel(),.4,.3),.30+.09*i,-.1 if i%2 else .1);add(c['coat']+.1+i*.235,swish(.18,900,4200),.06+.012*i)
add(c['brain']+.05,breath(.5),.22);add(c['brain']+.1,whoosh(.6,120,1500),.25)
for i in range(4):add(c['small']+.05+i*.18,zap()[:int(.06*sr)],.14,U(-.3,.3))
add(c['small']+.05,rev(thud(),.6,.5),.55)
for i in range(26):add(c['adr']+.1+i*.055,drop(760+U(-160,260)),.055,U(-.5,.5))
add(c['adr'],hiss(1.3),.035);add(c['adr']+.1,swish(1.2,200,900),.20)
tt=np.arange(0,D,.004);ph=np.array([F.PHB(x) for x in tt])%1
def beats(a,b,g):
    for q,f,m in((.03,lub,1.),(.42,dub,.75)):
        for t in tt[1:][(ph[:-1]<q)&(ph[1:]>=q)&(ph[1:]-ph[:-1]<.5)]:
            if a<=t<b:add(t,f(),g(t)*m)
beats(c['brain'],c['heart'],lambda t:.22);beats(c['heart'],c['ves'],lambda t:.62+.35*(t-c['heart'])/1.2);beats(c['ves'],c['climb'],lambda t:.35)
for t in np.arange(c['ves']+.25,c['climb']-.2,.08):add(t,nz(.09,160,700,28),.26,U(-.3,.3))
add(c['ves']+.2,swish(1.1,110,460),.42);add(c['ves'],bed_(c['climb']-c['ves'],700,2400),.06)
tickw(c['climb']+.12,c['climb']+.76,24,.5);add(c['climb']+.76,rev(thud(),.5,.4),.7);add(c['climb']+.1,whoosh(.7,150,2200),.22)
tickw(c['hm2']+.28,c['comes']+.35,16,.26);add(c['comes'],breath(.8),.16);add(c['hm2']+.3,nz(.05,2400,6000,90),.12,.3);room(c['hm2'],c['so'],90,300,.05)
# reading, two minutes
add(c['so']+.1,nz(.08,900,3500,40),.4);add(c['true'],key(),.5);add(c['true']+.17,snap(),.6);add(c['two']-.08,whoosh(.8,200,2600,0),.42)
for i in range(8):add(c['two']+.3+i*.2,key(),.32,.35)
add(c['why']+.12,rev(thud(),.4,.3),.6)
for i in range(5):add(c['tab']+.1+i*.09,nz(.03,1800,6000,130),.28,-.4)
x=c['that']-.1
for d in(0,.16):add(x+d,whoosh(.16,900,6000),.4);add(x+d+.06,snap(),.7)
add(c['other'],whoosh(.5,300,2600),.22);pump(c['mask']+.15,5,.17,-.3);room(c['mask'],c['high'],120,420,.05);add(c['calm']+.1,breath(.8),.12)
# traffic, kitchen
add(c['high'],bed_(c['easy']-c['high'],120,700),.26)
for i in range(3):add(c['high']+.05+i*.4,swish(.55,180,1100),.24,(-.7,.7,-.5)[i])
for i in range(7):add(c['high']+.1+i*.13+U(0,.04),key(),.28,.1)
tickw(c['high']+.06,c['high']+.46,14,.4)
add(c['easy'],bed_(c['send']-c['easy'],900,4200),.05)
for t in np.arange(c['easy']+.05,c['send']-.05,.11):add(t,drop(300+U(-60,120)),.05,.4)
for t in np.arange(c['easy']+.2,c['send']-.1,.43):add(t,nz(.09,1300,5200,38),.16,.3)
# cuff goes home
add(c['send']+.1,nz(.32,1800,7000,9),.26);add(c['send']+.38,thud(),.5);pump(c['send']+.5,3,.18)
for i,t in enumerate(np.arange(c['meas']+.05,c['night'],.5)):add(t,step(),.42,-.1);add(t+.25,step(),.38,.1)
add(c['meas'],bed_(c['night']-c['meas'],200,1200),.06);pump(c['meas']+.3,4,.16);pump(c['night']+.15,4,.14)
for i in range(18):add(c['meas']+.05+i*.075,key(),.16,-.5+i*.03)
for i in range(6):add(c['night']+.1+i*.16,key(),.14,.1+i*.06)
add(c['night']+.15,breath(.95),.16)
pump(c['own']+.05,4,.17)
for i in range(7):add(c['own']+.35+i*.15,snap(),.36,-.6+.2*i)
# results
for i in range(20):add(c['out']+.05+i*.06,key(),.24,-.5+i*.05);add(c['out']+.05+i*.06,nz(.03,1200,4200,120),.08)
add(c['isreal']+.03,rev(thud(),.5,.5),1.);add(c['isreal']+.03,nz(.12,500,2500,30),.5);add(c['treat'],snap(),.5)
for t in np.arange(c['norm']+.05,c['ont'],.5):add(t,step(),.40,-.1);add(t+.25,step(),.36,.1)
for i in range(3):add(c['norm']+i*.8,swish(1.1,250,1500),.12,(-.5,.5,-.3)[i])
pump(c['keep']+.1,4,.16)
add(c['ont']+.1,nz(.14,1800,7000,20),.3);add(c['stop']-.35,swish(.4,300,1600),.2);add(c['stop']+.1,whoosh(.3,900,5000),.34);add(c['stop']+.36,nz(.08,1500,6000,40),.4)
# red
add(c['wait'],rev(thud(),.6,.5),.7);tickw(c['n180']+.02,c['n180']+.18,14,.6);add(c['n180']+.18,rev(thud(),.7,.6),1.05);add(c['n180']+.18,nz(.2,300,1600,18),.4)
for k in('chest','conf','eye'):add(c[k],whoosh(.18,600,4200),.3);add(c[k]+.15,thud(),.7);add(c[k]+.15,snap(),.4)
beats(c['chest'],c['hosp'],lambda t:.35)
add(c['hosp'],servo(.5),.12);add(c['hosp']+.02,swish(.5,300,2400),.35);add(c['hosp']+.5,thud(),.45)
for i in range(3):add(c['hosp']+.15+i*.2,step(),.4)
add(c['nei'],snap(),.5);add(c['nei']+.02,rev(thud(),.4,.4),.6)
add(c['only'],whoosh(.6,200,1600),.2)
for i in range(16):add(c['only']+.05+i*.06,key(),.20,.6*math.sin(i*.4))
add(F.LOOP,whoosh(.3,300,2000),.2);add(D-.2,nz(.08,600,2600,50),.3,.45);add(D-.12,servo(.12),.05,.45)
done('/home/claude/px/vid/shyneedle/mix.wav',[(c['brain'],c['climb'])])
