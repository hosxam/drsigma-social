import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('snappedrope','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;U=rng.uniform
for k in('go','two','front','now','shoe','body','rope','that','fills','torn','usual','coach','then','dam','test','heal','thats','rehab','some','one','know'):cut(c[k])
cut(c['nxt']+.16)
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def mixn(*a):
    n=max(map(len,a));return sum(np.pad(x,(0,n-len(x))) for x in a)
def rm(d,l=100,h=650):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t,d-t)*5)*(.8+.2*np.sin(2*np.pi*.4*t))
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def step():return rev(mixn(nz(.10,100,700,42),.5*nz(.08,1500,4800,80)),.4,.35)
def sq(d=.16):
    """rubber sole on a sports floor: stick-slip chirp, noisy"""
    t=T(d);f=1500+900*t/d+120*np.sin(2*np.pi*38*t);s=np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))*.4+rng.standard_normal(len(t))*.5;return rev(bp(s,1100,4200)*np.sin(np.pi*t/d)**.7,.5,.4)
def popp():return rev(mixn(nz(.14,90,700,34)*1.6,nz(.05,900,6500,90)*1.3,.8*nz(.22,60,260,22)),.5,.35)
def bounce():return rev(mixn(nz(.12,90,420,36),.4*nz(.05,600,2200,90)),.4,.35)
def creak(d):
    t=T(d);g=np.zeros(len(t));p=0.
    while p<d-.02:i=int(p*sr);n=nz(.02,400,2600,160);g[i:i+len(n)]+=n[:len(g)-i]*(.5+.5*p/d);p+=lp_(.045,.014,p/d)*U(.7,1.3)
    return g
lp_=lambda a,b,k:a+(b-a)*k
def fibre():return mixn(nz(.05,1400,7000,90),.6*nz(.06,300,1400,70))
def bub():t=T(.09);f0=U(200,420);return np.sin(2*np.pi*(f0*t+1800*t*t))*np.exp(-t*42)*np.minimum(1,t*500)
def tock():return rev(nz(.08,500,2600,70)+.6*nz(.08,140,500,45),.25,.2)
def gasp():t=T(.5);return bp(rng.standard_normal(len(t)),700,3600)*np.minimum(1,t*14)*np.exp(-t*6)
def drop_s(t0):
    for i,(d,g) in enumerate(((.36,.9),(.78,.6),(1.05,.4),(1.25,.25))):add(t0+d,bounce(),g,.2+.1*i)
hallr=lambda a,b,g=.10:add(a,rm(b-a,120,800),g)
# hook
hallr(0,c['go'],.12);add(F.P0-.02,step(),1.2);add(F.P0+.03,sq(.17),.42);add(F.P0+.05,whoosh(.32,200,2600),.5);add(F.POP0,popp(),1.9);drop_s(F.POP0);add(F.POP0+.25,swish(.3,300,2200),.4)
add(c['turn'],sq(.28),.30);add(c['turn']+.05,swish(.6,250,1500),.45);add(c['turn']+.30,creak(.4),.35)
add(c['heard']+.05,gasp(),.35,-.3);add(c['heard']+.16,gasp(),.28,.3);add(c['pop'],popp(),1.5)
# in
add(c['go']+.05,whoosh(1.2,120,2800),.5);add(c['go']+.42,swish(.4,900,5000),.35);add(c['two'],rm(c['now']-c['two'],60,300),.2);add(c['two']+.1,swish(1.3,300,1500),.22);add(c['cross'],tock(),.5)
g=c['stops'];add(g,swish(.35,150,900),.6);add(g+.35,rev(thud(),.3,.3),.9);add(g+.35,creak(.2),.5);add(g+.72,rev(thud(),.3,.3),.6);add(g+1.33,rev(thud(),.3,.3),.6)
# again, slowly
r_=T(.36);add(c['now'],swish(.36,800,5200),.45);[add(c['now']+i*.04,key(),.3) for i in range(9)];hallr(c['now'],c['rope'],.10)
add(c['shoe']-.12,rev(thud(),.6,.5),.9);add(c['shoe']+.08,sq(.40),.20);add(c['shoe']+.5,creak(.6),.3);add(c['body'],swish(1.6,120,900),.7);add(c['body']+.7,creak(.9),.35)
s,z=c['stret'],c['snap'];add(c['rope'],rm(z-c['rope'],50,240),.35);add(c['rope']+.1,creak(s-c['rope']),.75);add(s,creak(z-s-.02),1.1)
for i in range(6):add(s+.10+i*.10*(1-i*.05),fibre(),.55,U(-.4,.4))
add(z,popp(),2.1);add(z+.01,fibre(),1.2);add(z+.05,whoosh(.35,200,3000,0),.6)
# blood
add(c['that'],rm(c['torn']-c['that'],50,280),.4)
for i in range(16):add(c['that']+.5+i*.09,bub(),.22,U(-.5,.5))
for i in range(22):add(c['fills']+i*.075,bub(),.24,U(-.5,.5))
add(c['fills'],swish(1.6,200,900),.45);t=c['fills'];i=0
while t<c['huge']:add(t,tock(),.32,(-.2,.2)[i%2]);t+=.2;i+=1
add(c['huge'],rev(thud(),.5,.4),1.2);add(c['huge'],creak(.25),.5)
add(c['torn']+.12,nz(.35,500,3600,9),.55);add(c['men']+.05,swish(.3,400,2200),.25)
t=c['usual'];i=0
while t<c['coach']-.4:add(t,tock(),.30,(-.3,.3)[i%2]);t+=.16;i+=1
add(c['usual']+.1,swish(.5,200,900),.35,-.4);add(c['day']-.2,swish(1.1,200,900),.4,.4)
# coach
hallr(c['coach'],c['dam'],.12);add(c['walk']-.05,whoosh(.18,300,2400),.4);add(c['walk']+.06,tock(),.6)
for d in(-.12,.04):add(c['nxt']+d,whoosh(.14,900,6000),.42);add(c['nxt']+.05+d,snap(),.8)
t=c['nxt']+.22
while t<c['then']:add(t,step(),.55,U(-.2,.2));t+=.42
add(c['then']+.02,step(),.5);add(c['turns']-.03,step(),.8);add(c['turns'],sq(.2),.32);add(c['turns']+.05,swish(.4,250,1500),.4);add(c['gives']+.05,rev(thud(),.5,.4),1.3);add(c['gives']+.06,creak(.2),.6);add(c['gives']+.1,gasp(),.25)
add(c['dam']+.10,swish(.25,150,900),.7);add(c['dam']+.32,rev(thud(),.4,.4),1.1);add(c['cush']+.05,rev(thud(),.3,.3),.9);add(c['cush']+.06,nz(.35,500,3600,9),.7)
# the test
add(c['test'],rm(c['thats']-c['test'],80,350),.12)
for k,g_ in(('bend',.4),('hold',.4),('pull',.5)):add(c[k]+.02,swish(.28,300,2200),g_)
add(c['hold']+.12,nz(.12,150,900,38),.8);add(c['pull']+.2,swish(.3,150,900),.5)
for q in(c['hstop'],c['hard']):add(q-.12,swish(.13,200,1200),.5);add(q,popp(),.55);add(q,rev(thud(),.3,.25),1.4)
add(c['hers']+.05,swish(c['soft']-c['hers']+.4,120,700),.9);add(c['soft']+.25,nz(.4,80,300,10),.7)
add(c['thats']+.05,tock(),.5);add(c['acl'],rev(thud(),.4,.35),1.)
hallr(c['rehab'],c['some'],.10);add(c['rehab']+.1,creak(.5),.4);add(c['rehab']+.1,swish(.5,200,1200),.4);add(c['rehab']+.65,swish(.45,200,1200),.35)
add(c['some']+.1,swish(.8,400,2600),.45);add(c['some']+.15,creak(.7),.45);add(c['newr']+.24,rev(thud(),.4,.35),1.1);add(c['newr']+.25,nz(.15,2000,6000,40),.4)
# loop
hallr(c['one'],c['know'],.12);add(c['one']+.12,step(),1.2);add(c['one']+.15,sq(.18),.38);add(c['one1'],sq(.22),.28);add(c['one1'],swish(.5,250,1600),.5);add(c['bang'],popp(),1.9);drop_s(c['bang'])
add(c['snd'],fibre(),.7);hallr(F.LOOP,D,.12);add(F.LOOP+.08,step(),.6);add(F.LOOP+.42,step(),.7);add(D-.25,whoosh(.25,200,2200),.4)
done('/home/claude/px/vid/snappedrope/mix.wav',((c['go'],c['now']),(c['rope'],c['usual'])))
