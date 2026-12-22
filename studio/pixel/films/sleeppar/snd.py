import sndlib as L;L.load('sleeppar','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
_wh=whoosh
def whoosh(d=.4,l=300,h=3500,up=1):return _wh(d,l,max(h,1700),up)
for k in('see','why','night','brain','didnt','brake','eyes','musc','wake','ton','still','dream','room','chest','scr','stroke','br','minute','once','but','knees','test','aw2','give2'):cut(c[k])
nz=lambda d:rng.standard_normal(int(d*sr))
def fit(a,b):n=min(len(a),len(b));return a[:n]*b[:n]
def clank(f=310,d=.4):t=T(d);return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(14+6*i)) for i,k in enumerate((1,2.32,3.87,5.1)))/4+fit(.5*bp(nz(d),600,4000),np.exp(-t*60))
def ratchet(n=6,dt=.022):
    o=np.zeros(int((n*dt+.08)*sr))
    for i in range(n):a=snap();j=int(i*dt*sr);o[j:j+len(a)]+=a
    return o
def cloth(d=.4,h=2600):t=T(d);return fit(bp(nz(d),350,h),np.sin(np.pi*t/d)*(.6+.4*np.sin(2*np.pi*13*t)))
def buzz(d,f=52):t=T(d);return fit(bp(np.sign(np.sin(2*np.pi*f*t)),80,900)*np.minimum(1,np.minimum(t*20,(d-t)*20)),1+0*t)
def zit():t=T(.07);return fit(bp(nz(.07),1800,9000),np.exp(-t*50)*np.sign(np.sin(2*np.pi*110*t)))
def pop(f=420):t=T(.07);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*55)*np.minimum(1,t*900)
def pulses(a,b,r=9,g=.05,p=0.,s=4):
    q=np.random.default_rng(s);t=a
    while t<b:add(t,zit(),g*q.uniform(.4,1),p+q.uniform(-.3,.3));t+=q.uniform(.5,1.5)/r
def dreamw(a,b,g=.10):   # breathy swirl, no pitch
    d=b-a;t=T(d);x=fit(bp(nz(d),500,1500),(.5+.5*np.sin(2*np.pi*1.7*t)))+fit(bp(nz(d),1800,5200),(.5+.5*np.sin(2*np.pi*2.3*t+2)))*.6;add(a,x*np.minimum(1,np.minimum(t*5,(d-t)*5))[:len(x)],g)
def heart(a,b,hr,g=.3):
    t=a
    while t<b:add(t,thud(),g);add(t+.15,thud(),g*.55);t+=60/hr
def lever(t,on=True):add(t-.12,ratchet(),.5,.3);add(t,clank(150),1.0,.2);add(t,thud(),.9);add(t+.02,rev(clank(240),.6,.4),.35);add(t+.03,(whoosh(.2,300,2200,0)),.2)
def ticks(a,b,dt=.5,g=.14):
    t=a;i=0
    while t<b:add(t,key(),g,-.4 if i%2 else -.2);add(t+.01,snap(),g*.5,-.3);t+=dt;i+=1
# room tone: the night clock
ticks(.0,3.2,.5);ticks(24.7,30.0,.5,.10)
# hook
add(.0,whoosh(.16,500,5000),.6);add(.13,snap(),.9);add(.13,thud(),.8);add(.16,breath(.5),.45);heart(.25,c['night'],112,.34)
for q in(.45,.62):add(c['see']+q,whoosh(.09,300,1600),.2)
add(c['see']+.05,cloth(.4),.12);add(c['why']+.05,buzz(.55,38),.05);add(c['why']+.05,cloth(.5,1200),.18);add(c['why']+.68,breath(.45),.24)
# dream
add(c['night']+.1,whoosh(.4,300,3000),.3);dreamw(c['night']+.1,c['brain'],.12);add(c['night']+.36,thud(),.7,.1);add(c['night']+.36,snap(),.4,.1);add(c['night']+.2,breath(1.),.16,-.4)
dreamw(c['brain'],c['sw']+.4,.09);pulses(c['brain'],c['sw']+.4,22,.10)
# power down
a=c['sw']+.35;d=c['off']+.3-a
for i in range(7):add(a+i*d/7,clank(420-40*i,.2),.24+.03*i,-.3 if i%2 else .3);add(a+i*d/7,snap(),.4)
t_=T(d);add(a,fit(bp(np.sign(np.sin(2*np.pi*(120*t_-32*t_*t_))),90,900),np.minimum(1,(d-t_)*6)),.10);add(a+d,thud(),1.0);add(a+d+.05,breath(.9,0),.14)
# acting out
a=c['didnt'];add(a+.05,cloth(.6),.40);add(a+.35,cloth(.5),.34);add(a+.62,thud(),.4);add(a+.9,thud(),.45);k=c['act']+.20;add(k-.22,whoosh(.26,300,3200),.5);add(k,thud(),1.0,.2);add(k,cloth(.25,4000),.8,.2);add(k+.02,rev(bp(nz(.15),200,1500)*np.exp(-T(.15)*30),.4,.3),.5,.2);add(k+.1,whoosh(.7,300,2600,0),.28,.4)
for i in range(9):add(k+.12+i*.06,key(),.10,.2+.05*i)
# brake
add(c['brake']+.1,whoosh(.8,200,2600),.30);dreamw(c['brake'],c['down'],.07);lever(c['down']+.28);pulses(c['down']+.3,c['eyes'],20,.12,.3)
for i in range(4):add(c['eyes']+.15+i*.33,whoosh(.12,400,2000),.16,-.3 if i%2 else .3)
add(c['musc']+.05,breath(.8),.34);add(c['musc']+.9,breath(.75,0),.28)
# morning: both at once
f=c['wake']+.42;add(f-.12,ratchet(),.4);add(f,clank(330),.7);add(f,snap(),.8);add(f+.02,whoosh(.4,400,4200,0),.35);add(f+.05,breath(.7),.30);pulses(f,c['same'],16,.07)
for i in range(5):add(c['same']+.05+i*.17,bp(nz(.05),3200,7500)*np.exp(-T(.05)*60),.10,.6)
add(c['same']+.05,cloth(.8),.30);add(c['same']+.2,breath(.7),.24)
# tonight
m=c['mind']+.42;ticks(c['ton'],m,.4);add(c['ton']+.05,breath(.7,0),.18);add(m,snap(),.9);add(m,thud(),.7);add(m+.03,breath(.4),.42);heart(m+.1,c['ghost'],118,.30)
for i in range(3):add(m+.2+i*.28,clank(190,.22),.22)
t=c['still']
while t<c['dream']-.05:add(t,clank(170,.2),.34,-.2);add(t+.05,cloth(.1),.2);t+=.19
add(c['still'],buzz(c['dream']-c['still'],46),.05);dreamw(c['dream'],c['some']+.3,.15)
# someone
add(c['room']+.05,whoosh(.3,300,1500),.2);d=c['chest']-c['some'];t_=T(d);add(c['some'],fit(bp(nz(d),60,260),np.minimum(1,t_*1.2)),.55);add(c['some']+.2,whoosh(1.0,120,900),.45,.4);add(c['some']+.75,rev(bp(nz(.35),300,1300)*np.sin(np.pi*T(.35)/.35),.9,.6),.3,.5);add(c['some']+.9,cloth(.3,1100),.2,.5)
# weight, no voice
add(c['chest']-.03,whoosh(.32,150,1600),.5);add(c['chest']+.30,thud(),1.1);add(c['chest']+.31,bp(nz(.4),50,240)*np.exp(-T(.4)*9),.8);add(c['chest']+.55,breath(.5),.26)
add(c['scr']+.05,breath(.5),.4);add(c['scr']+.45,buzz(.35,34),.07);add(c['noth'],thud(),.7)
def card_(t0,x):
    add(t0,thud(),.45);add(t0,snap(),.4)
    for d in(0,.16):add(x+d,whoosh(.16,900,6000),.45);add(x+.06+d,snap(),.8)
card_(c['ghost']+.04,c['g2']);add(c['g2']+.10,snap(),1.0);add(c['g2']+.11,clank(1500,.15),.2);add(c['g2']+.12,whoosh(.45,300,3600,0),.32);card_(c['stroke']+.04,c['s2'])
add(c['br']+.05,breath(.75),.40)
# a minute or two
a,f=c['minute'],c['lets']+.12;t=a;dt=.14
while t<f-.05:add(t,key(),.30,-.3);add(t+.01,snap(),.16,-.3);t+=dt
add(a,buzz(f-a,46),.03);add(f-.05,ratchet(8,.018),.6);add(f+.12,clank(260),.85);add(f+.12,thud(),.6);add(f+.14,whoosh(.6,300,4000,0),.4);pulses(f+.1,c['once'],24,.12,.3);add(f+.2,breath(.6,0),.34)
for i in range(3):add(c['once']+.12+i*.2,cloth(.12),.3);add(c['once']+.2+i*.2,bp(nz(.05),150,900)*np.exp(-T(.05)*70),.45)
add(c['harm']+.05,pop(300),.4);add(c['harm']+.15,snap(),.5);add(c['harm']+.1,breath(.6,0),.2)
# daytime
add(c['but']+.42,cloth(.25),.35);add(c['but']+.52,thud(),.8);add(c['but']+.55,clank(900,.12),.08,.5);add(c['but']+.75,breath(.6),.30);add(c['day']+.45,breath(.5,0),.22)
def ha(f=1.):t=T(.10);return fit(bp(nz(.10),500*f,1900*f),np.sin(np.pi*t/.1))
for i in range(5):add(c['knees']+.02+i*.12,ha(1-.03*i),.55,-.2)
g=c['give'];add(g+.05,cloth(.45),.45);add(g+.12,whoosh(.4,200,1500,0),.3);add(g+.42,thud(),.8);add(g+.58,thud(),1.0);add(g+.6,bp(nz(.2),120,700)*np.exp(-T(.2)*24),.7)
# sleep study: pens on paper
a,b=c['test'],c['aw2'];d=b-a;t_=T(d);add(a,fit(bp(nz(d),2200,6500),(.35+.65*np.abs(np.sin(2*np.pi*4.3*t_)*np.sin(2*np.pi*1.1*t_+1)))),.11)
for i in range(4):add(a+.05+i*.07,snap(),.25,-.4+.25*i)
add(a+.3,breath(.9),.16)
# coming
heart(c['aw2']+.1,c['coming'],84,.24);ticks(c['aw2'],c['coming'],.5,.16);add(c['give2']+.1,cloth(.6,1100),.10)
f=c['coming']+.16
for i in range(2):add(f+i*.42,cloth(.14),.36);add(f+.20+i*.42,bp(nz(.05),150,900)*np.exp(-T(.05)*70),.6)
add(f,snap(),.5);add(c['coming']+.75,breath(.7,0),.30);add(D-.22,whoosh(.22,400,3600),.3)
done('/home/claude/px/vid/sleeppar/mix.wav',())
