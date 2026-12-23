import math,sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/bathtub']
import sndlib as L;L.load('bathtub','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F;c=F.C;E_=F.DUR
for k in('pic','drop','water','year','look','med','but2','so','slow','some','those','inc','prev','ispre','clin','num'):cut(c[k])
def squish(d=.3,f=300):t=T(d);return bp(rng.standard_normal(len(t)),f,f*4)*np.sin(np.pi*t/d)**2*(1+.6*np.sin(2*np.pi*31*t))
def creak(d,f=38):t=T(d);return bp(np.sign(np.sin(2*np.pi*(f*t+20*t*t)))*rng.uniform(.6,1,len(t)),200,1100)*np.sin(np.pi*t/d)**1.2
def bed(a,b,l,h,g,p=0.,env=None):
    n=max(10,int((b-a)*sr));z=np.arange(n)/sr;e=np.clip(np.minimum(z*9,(n/sr-z)*9),0,1)
    if env is not None:e=e*np.interp(z,np.linspace(0,n/sr,60),[env(a+q) for q in np.linspace(0,n/sr,60)])
    add(a,bp(rng.standard_normal(n),l,h)*e,g,p)
def clunk(t,g=.5):add(t,thud(),g);add(t+.01,snap(),g*.7)
def ratchet(a,b,g=.45,n=9):
    for i in range(n):add(a+(b-a)*i/n,key(),g);add(a+(b-a)*i/n+.01,snap(),g*.35)
# the tap: one continuous stream whose loudness is the real flow on screen; quieter when we are away from it
AWAY=((c['drop'],c['water'],.12),(c['leave'],c['med'],.45),(c['med'],c['but2'],.35),(c['but2'],c['so'],.10),(c['so'],c['slow'],.30),(c['some'],c['those'],.22),(c['those'],c['inc'],.10))
def near(t):
    for a,b,g in AWAY:
        if a<=t<b:return g
    return 1.
tap_=lambda t:near(t)*(.25+.75*F.qin(t))
for l,h,g in((420,1500,.13),(1500,4200,.11),(4200,9000,.045)):bed(0,E_,l,h,g,.15,tap_)
q=.1
while q<E_-.15:
    if not c['drop']<q<c['water']:add(q,drop(rng.uniform(340,820)),.075*tap_(q)*rng.uniform(.5,1.4),rng.uniform(-.2,.4))
    q+=rng.uniform(.05,.13)
# hook: the wheel is wrenched shut
clunk(.06,.7);add(.08,creak(.7,46),.55);ratchet(.10,.76,.35,8);clunk(.80,.75)
add(c['more']+.05,whoosh(1.0,140,1500),.26);add(c['fail']+.05,squish(.5,150),.22)
# the whole place, the pipes gurgle
gur=lambda a,b,g,p=0.:bed(a,b,150,620,g,p,lambda t:.55+.45*math.sin(t*21)*math.sin(t*7.7))
gur(c['pic'],c['drop'],.16);clunk(c['pic']+.02,.35)
# one drop, one case: each splash lands with the picture
import inspect
yy=(F.MOUTH[1]-.02)
for i in range(9):
    t0=c['drop']+i*.40;d=-.10+math.sqrt(.01+(F.sy(yy,-.2)-F.sy(F.level(c['drop']+1),-.2))*1.);tt=t0+d
    if c['drop']<tt<c['water']-.05:add(tt,drop(430+40*(i%3)),.62,.05);add(tt+.01,squish(.12,500),.22);add(tt+.09,drop(760),.16,.2)
# people step up around the bath
for i in range(13):add(c['every']-.10+.06*((i*5)%13),thud(),.20,-.6+.1*i)
# year: the hand turns it down
add(c['year']+.40,squish(.12,300),.25);add(c['down']-.12,creak(.85,42),.55);ratchet(c['down']-.10,c['down']+.80,.34,9);clunk(c['down']+.86,.6)
# down to the drain
add(c['look']+.05,whoosh(.8,130,1500,0),.5);gur(c['look']+.3,c['but2'],.24);bed(c['leave'],c['but2'],500,2300,.055,0,lambda t:1.)
clunk(c['cured']+.02,.45);clunk(c['die']+.02,.45)
add(c['med'],whoosh(.24,300,2400,0),.35);clunk(c['med']+.22,.75);clunk(c['med']+.44,.28)
add(c['nocure']-.08,whoosh(.45,200,1800),.36)
# portraits: greyed, then years come back
add(c['die2']-.12,breath(.45,0),.28);add(c['old']-.02,whoosh(.75,400,5200),.36);add(c['old']+.05,shimmer(.6),.05)
for i in range(8):add(c['old']+.05+i*.075,key(),.22,-.5+.14*i)
# the slide valve
gur(c['so'],c['slow'],.22);add(c['so']+.12,creak(.8,30),.65);bed(c['so']+.1,c['nar']+.28,900,3600,.13);clunk(c['nar']+.29,.95);bed(c['nar']+.3,c['slow'],3000,8000,.05)
# it rises
gur(c['slow'],c['some'],.14);bed(c['runs'],c['some'],180,900,.20,0,lambda t:min(1,max(0,(t-c['runs'])/2.4)))
for i in range(22):add(c['runs']+i*.11,drop(300+26*i),.12,rng.uniform(-.5,.5))
add(c['rises']+.0,whoosh(.5,150,1300),.35)
# paper and the wrong headline
add(c['some']+.0,whoosh(.18,900,6000),.55);clunk(c['some']+.17,.6);bed(c['some']+.18,c['some']+.5,2500,8000,.06)
for i in range(18):add(c['some']+.15+i*.047,key(),.22,-.4+.04*i)
clunk(c['says']+.03,.6)
for d in(.0,.16):add(c['no']+d,whoosh(.16,900,6000),.5);add(c['no']+d+.07,snap(),.8)
add(c['those']+.1,breath(1.0),.18)
# plates screwed on
for k in('incw','prevw'):
    clunk(c[k]+.0,.9)
    for i in range(4):ratchet(c[k]+.14+i*.13,c[k]+.24+i*.13,.22,3)
gur(c['prev'],c['ispre'],.12)
# lens, clinics, ruler
add(c['ispre']+.40,whoosh(.6,300,2600),.38);clunk(c['watch']-.02,.30);add(c['watch']+.02,squish(.25,700),.16)
for i in range(3):add(c['clin']+.05+i*.30,whoosh(.16,200,1500),.30,-.6+.3*i);clunk(c['clin']+.20+i*.30,.55)
add(c['meas']-.28,whoosh(.36,200,1700,0),.42);add(c['meas']-.02,squish(.3,500),.45);add(c['meas']+.02,drop(380),.35);clunk(c['meas']+.12,.55);add(c['meas']+.18,snap(),.4)
# tap, or bath? the hand comes back
clunk(c['tapq']+.03,.5);add(c['tapq']+.05,creak(.25,60),.25);add(c['bathq']+.02,squish(.45,170),.42);add(c['bathq']+.05,drop(300),.35)
add(E_-.75,whoosh(.5,200,1500),.35);add(E_-.22,squish(.12,300),.3)
done('/home/claude/px/vid/bathtub/mix.wav')
