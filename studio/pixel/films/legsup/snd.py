import sndlib as L;L.load('legsup','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
for k in('she','trac','inside','two','brk','body','strain','flat','blood','press','pause','one','didnt','then','faint','crash','skip','shock','down2'):cut(c[k])
cut(c['strain']+.62)
import film as F_
nz=lambda d,l,h:bp(rng.standard_normal(int(d*sr)),l,h)
def cloth(t,d=.3,g=.3,p=0.):add(t,nz(d,600,4200)*np.hanning(int(d*sr)),g,p)
def bub(t,g=.05,p=0.):add(t,drop(340+rng.random()*420),g,p)
def rush(a,b,g=.3,l=180,h=1500):
    d=b-a;x=nz(d,l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*5,(d-k)*6))*(.7+.3*np.sin(2*np.pi*1.7*k)),g)
def crossout(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+d+.06,snap(),.8)
def puff(t,d=.5,g=.3):q=T(d);add(t,nz(d,500,2800)*np.sin(np.pi*q/d)**1.3,g)
# every beat on the strip is a beat you can hear
for q,fast in F_.L:
    if not 0<=q<D-.1:continue
    loud=.34 if q<c['she'] else .22 if q<c['inside'] else .40 if q<c['two'] else .22 if q<c['one']-.1 else .62 if q<c['didnt'] else .28 if q<c['down2'] else .34
    add(q,thud(),loud)
    if not fast:add(q+.24,thud(),loud*.55)
    if q<c['inside'] or q>c['strain']:add(q,beep(880 if fast else 760,.05),.035,.3)
# hook: legs swing up
cloth(.04,.42,.65,.3);add(.05,whoosh(.42,220,2800),.55,.2);add(.46,thud(),.7,.3);cloth(.46,.18,.4,.3);add(.47,snap(),.3,.2);cloth(1.2,.3,.12,.3);add(c['why']+.05,whoosh(.5,250,2200),.26);cloth(c['why']+.9,.3,.14,.3)
puff(c['she']+.15,.4,.2);puff(c['she']+.8,.45,.15);[add(c['bp']+.12+i*.035,key(),.3,.3) for i in range(9)];add(c['bp']+.52,snap(),.5,.3)
# tracing: pen scratch and caliper clicks
d=c['nar']-c['trac'];add(c['trac'],nz(d+1.9,1800,5200)*(.5+.5*np.abs(np.sin(2*np.pi*3*T(d+1.9)))),.05)
[add(c['nar']+i*.06,key(),.45,-.4+.25*i) for i in range(4)]
for i in range(10):
    if c['reg']+i/7<c['inside']-.1:add(c['reg']+i/7,key(),.40,-.5+.33*(i%4))
# in
add(c['inside']-.05,whoosh(.8,160,2000),.4);[bub(c['inside']+i*.17,.05,rng.uniform(-.6,.6)) for i in range(13)];add(c['gate']-.15,whoosh(.35,400,3000),.2);add(c['gate']+.1,shimmer(.3),.05)
add(c['two']+.05,rev(thud(),.6,.5),.5);add(c['fast']+.02,snap(),.55,.4);add(c['fast']+.02,thud(),.3,.4);add(c['slow']+.02,snap(),.55,-.4);add(c['slow']+.02,thud(),.3,-.4)
for q in F_.NB:add(q-.3,whoosh(.34,500,3200),.14,.4)
# early beat, down the slow lane, up the quick one
def sizz(a,b,g,p):d=b-a;k=T(d);add(a,nz(d,1200,6500)*np.minimum(1,np.minimum(k,d-k)*14)*(.6+.4*np.sign(np.sin(2*np.pi*17*k))),g,p)
add(F_.E0,snap(),.5);sizz(F_.E0,c['down'],.10,0)
for i in range(9):add(c['down']+.02+i*.12,drop(230+12*(i%3)),.17,-.4)
sizz(c['down'],c['upf']-.1,.09,-.4);add(c['upf']+.0,whoosh(.55,400,4200),.34,.4);sizz(c['upf'],c['upf']+1.,.09,.4)
t=c['rnd']
while t<c['brk']-.05:
    r=float(np.interp(t-c['rnd'],[0,1.7],[1.25,3.]));add(t,whoosh(min(.5,.8/r),500,3600),.22,-.5);add(t+.5/r,whoosh(min(.5,.8/r),500,3600),.20,.5);t+=1/r
# ring road
d=c['close']+.70-c['brk'];k=T(d);add(c['brk'],nz(d,70,420)*(1+.35*np.sin(2*np.pi*.86*k))*np.minimum(1,k*8),.55);add(c['close']+.04,servo(.34),.20,.3);add(c['close']+.36,thud(),.8,.3);add(c['close']+.36,snap(),.6,.3)
k=T(.45);add(c['close']+.36,nz(.45,1500,3400)*np.exp(-k*3.5)*np.minimum(1,k*60),.22,.2);[add(c['close']+.45+i*.25,beep(640,.07),.05,.3) for i in range(4)];add(c['close']+1.03,key(),.5)
# drug crossed out, nerve
cloth(c['body']+.02,.2,.25,.4);add(c['body']+.12,snap(),.5);crossout(c['body']+.80);k=T(.6);add(c['vag']-.1,nz(.6,900,5200)*np.linspace(0,1,len(k))**2*np.minimum(1,(.6-k)*20),.22);add(c['vag']+.42,rev(thud(),.5,.5),.7);[add(c['vag']+.05+i*.06,key(),.28,(-.4,.4)[i%2]) for i in range(9)]
# strain
puff(c['strain']-.02,.32,.45);cloth(c['strain']+.24,.3,.4);a,b=c['strain']+.62,c['flat']-.12;d=b-a;k=T(d);add(a,nz(d,120,520)*(.55+.45*np.sin(2*np.pi*23*k))*np.minimum(1,np.minimum(k*4,(d-k)*14)),.40)
[add(a+(b-a)*i/15,key(),.40+.02*i,-.3+.04*i) for i in range(15)];add(b,snap(),.6)
puff(c['flat']+.02,.6,.5);add(c['flat']+.05,servo(.5),.12);cloth(c['flat']+.2,.4,.3);add(c['flat']+.60,thud(),.6)
cloth(c['lup']+.0,.42,.6,.3);add(c['lup']+.02,whoosh(.42,220,2800),.5,.2);add(c['lup']+.42,thud(),.6,.3)
rush(c['blood']-.05,c['press']+.05,.55,160,1700);[bub(c['blood']+i*.06,.07,.7-i*.07) for i in range(19)];add(c['blood']+.62,rev(thud(),.6,.5),.9,-.3)
[add(c['press']+.05+i*.11,key(),.32,(-.4,.4)[i%2]) for i in range(11)];add(c['press']+.7,whoosh(.55,200,1600),.34)
# gate shuts, spark dies
p=c['pause'];add(p+.10,servo(.28),.20);add(p+.38,thud(),1.);add(p+.38,snap(),.8);add(p+.40,rev(thud(),.8,.6),.6);h=c['hits']+.10;sizz(p+.05,h,.10,-.2);add(h-.4,whoosh(.42,300,3600),.35,-.2);add(h,thud(),1.);add(h,snap(),1.);add(h,nz(.7,1800,7500)*np.exp(-T(.7)*7),.34);add(h+.02,rev(thud(),1.,.7),.5)
add(F_.ONE,rev(thud(),.9,.6),1.1);add(F_.ONE-.02,whoosh(.4,140,1700,0),.3);puff(F_.ONE+.75,.6,.14)
# second step
puff(c['didnt']+.1,.35,.28);z=c['then'];cloth(z,.2,.25,.4);add(z+.24,snap(),.6);k=T(.34);add(z+.28,nz(.34,700,3600)*np.minimum(1,np.minimum(k,.34-k)*20),.32,.3);[bub(z+.34+i*.07,.07,-.3) for i in range(7)]
f=c['faint'];cloth(f+.2,.4,.5,-.3);add(f+.32,thud(),.8,-.3);puff(f+.35,.5,.25)
[add(f+i*.24,beep(620 if i%2 else 780,.12),.045,.3) for i in range(9)];[add(c['crash']+.02+i*.09,key(),.45-.03*i,.3) for i in range(7)];add(c['crash'],whoosh(.7,160,1800,0),.42);add(c['crash']+.62,rev(thud(),.7,.6),.9)
add(c['skip']+.02,snap(),.5);crossout(c['skip']+.42)
s=c['shock'];add(s+.32,thud(),.6,-.4);add(s+.32,snap(),.5,-.4);add(s+.52,thud(),.6,.4);add(s+.52,snap(),.5,.4);d=F_.SHK-s-.45;k=T(d);add(s+.45,bp(np.sin(2*np.pi*(260*k+190*k*k)),200,2000)*np.minimum(1,k*8)*.5,.10)
for q in F_.R.T:
    if s+.2<q<F_.SHK-.05:add(q,key(),.55)
add(F_.SHK,zap(),1.1);add(F_.SHK,rev(thud(),1.,.7),1.1)
cloth(c['down2']+.12,.8,.42,.3);add(c['down2']+.95,thud(),.55,.3);puff(c['down2']+.9,.7,.2);cloth(D-.3,.25,.2,.3)
done('/home/claude/px/vid/legsup/mix.wav',((c['two'],c['brk']),(c['blood'],c['one'])))
