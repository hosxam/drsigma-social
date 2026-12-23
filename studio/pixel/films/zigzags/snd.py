import sys,math;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('zigzags','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;LOOP=D-.42
for k in('ache','why','eye','wave','back','fire','aura','but','high','add','mk','so1','says','clue','ask','nop','end','ex'):cut(c[k])
nz=lambda d:rng.standard_normal(int(d*sr))
def crackle(a,b,g=.10,dens=26):
    """the zigzag: dry static that shimmers, no pitch"""
    n=int((b-a)*dens)
    for i in range(n):t=a+(b-a)*(i+rng.random())/n;d=.012+.03*rng.random();k=int(d*sr);add(t,bp(nz(d)[:k],2600,10000)*np.exp(-np.arange(k)/sr*110),g*(.4+.6*rng.random()),rng.uniform(-.8,.8))
    d=b-a;k=np.arange(int(d*sr))/sr;add(a,bp(nz(d),3200,9000)*(.55+.45*np.sin(2*np.pi*1.1*k))*np.minimum(1,np.minimum(k*8,(d-k)*5)),g*.22,-.3)
def rush(a,b,g=.3,l=180,h=1500):
    d=b-a;x=bp(nz(d),l,h);k=np.arange(len(x))/sr;add(a,x*np.minimum(1,np.minimum(k*5,(d-k)*6))*(.7+.3*np.sin(2*np.pi*1.6*k)),g)
def scr(a,d,g=.5,p=0.):k=np.arange(int(d*sr))/sr;add(a,bp(nz(d),1300,6500)*(.6+.4*np.sin(2*np.pi*38*k))*np.minimum(1,np.minimum(k*50,(d-k)*40)),g,p)
def tick(t,g=.45,p=0.):add(t,snap(),g,p);add(t+.03,key(),g,p)
def block(t,g=1.):add(t,thud(),g);add(t+.004,bp(nz(.09),220,1500)*np.exp(-np.arange(int(.09*sr))/sr*48),g*.9);add(t+.02,rev(thud(),.5,.4),g*.4)
def pulse(a,b,g=.3):
    t=a
    while t<b:add(t,thud(),g);add(t+.16,thud(),g*.5);t+=.9
# hook
add(.20,snap(),.9);add(.20,whoosh(.35,600,6000),.6);add(.20,thud(),.5);crackle(.22,c['ache'],.24,34);add(.02,bp(nz(.05),900,4000)*np.hanning(int(.05*sr)),.2)
pulse(c['ache']+.05,c['why']-.1,.7);add(c['ache']+.1,breath(.7),.22)
def crossed(a,du=.55,g=.6):scr(a,du/2.4,g,-.2);scr(a+du*1.4/2.4,du/2.4,g,.2)
crossed(c['cr'],.55,.75)
crackle(c['eye'],c['arent']+.3,.16,24);add(c['wave']-.45,whoosh(.55,200,2400),.35)
# the wave, the cells, the vessel
rush(c['wave'],c['fire'],.24,90,700);crackle(c['wave']+.1,c['fire'],.12,20);add(c['back']-.05,whoosh(1.5,140,1500),.32)
for i in range(46):t=c['fire']+.12+i*(c['flow']-c['fire']-.1)/46;add(t,key(),.26*rng.uniform(.5,1),-.8+1.6*i/46);add(t+.01,snap(),.12,-.8+1.6*i/46)
rush(c['fire'],c['flow'],.16,150,1100);k=np.arange(int((c['aura']-c['flow'])*sr))/sr;x=bp(nz(c['aura']-c['flow'])[:len(k)],150,1000);dp=c['dip']-c['flow'];add(c['flow'],x*np.interp(k,[0,.2,dp,k[-1]-.4,k[-1]],[1,.9,.28,.35,.8]),.34)
# the aura
crackle(c['aura'],c['pas']+.1,.30,40);add(c['aura'],whoosh(1.1,300,4200),.35);add(c['pas'],whoosh(.75,300,5000,0),.5);crackle(c['but']+.45,c['high'],.14,24)
# the stack
block(c['high']+.22,1.);add(c['high'],whoosh(.22,200,1800),.4);add(c['age']+.05,whoosh(.5,200,1600),.28);add(c['still'],thud(),.35);crackle(c['still'],c['add']-.1,.10,16)
add(c['add']+.02,whoosh(.3,400,4000),.35);add(c['add']+.28,snap(),.35);add(c['pilln'],snap(),1.);add(c['pilln']+.01,bp(nz(.12),2500,9000)*np.exp(-np.arange(int(.12*sr))/sr*40),.6);add(c['pilln']+.05,whoosh(.35,400,3000),.3)
add(c['cont']+.05,snap(),.8);add(c['cont']+.06,thud(),.3)
for i in range(18):add(c['cont']+.1+i*.05,drop(420+rng.random()*420),.07,rng.uniform(-.7,.7))
rush(c['mk'],c['so1'],.32,160,1100);[add(c['mk']+.1+i*.13,drop(350+rng.random()*300),.05,rng.uniform(-.6,.6)) for i in range(14)]
for i in range(16):add(c['rdy']+.1+i*.05,bp(nz(.05),700,3200)*np.hanning(int(.05*sr)),.22,rng.uniform(-.4,.4))
add(c['stk']-.05,whoosh(.27,200,2200),.5);block(c['stk']+.21,1.15);add(c['stk']+.36,thud(),.3)
# not only a headache
pulse(c['says']+.15,c['isn']-.1,.34);scr(c['isn']+.05,.10,.6,-.2);scr(c['isn']+.21,.10,.6,.2)
add(c['clue']+.22,whoosh(.75,250,3200),.45);crackle(c['bef']-.2,c['ask'],.20,30)
for i,k_ in enumerate(('li','ln','bl')):add(c[k_]-.03,whoosh(.18,500,4500),.34);add(c[k_]+.13,thud(),.4)
for i in range(6):add(c['li']+.15+i*.09,key(),.18,rng.uniform(-.5,.5))
crackle(c['ln']+.1,c['bl'],.10,20);add(c['bl']+.15,whoosh(.4,150,1500),.25);add(c['pain'],thud(),.35)
[tick(c['yes']+.08+i*.07,.5,-.2+.2*i) for i in range(3)]
crossed(c['nop']+.12,.42);crossed(c['npa']+.02,.42);crossed(c['nri']+.02,.42)
for i in range(16):add(c['they']+.05+i*.07,drop(400+rng.random()*400),.07,rng.uniform(-.7,.7))
add(c['they']+.0,bp(nz(.2),500,3000)*np.hanning(int(.2*sr)),.2,.4);add(c['st']-.05,whoosh(.48,250,2800),.45)
for k_ in('pop','coil'):tick(c[k_]+.05,.8);add(c[k_]+.04,thud(),.35)
crackle(c['end']+.1,c['ex'],.22,30);add(c['end']+.1,whoosh(.4,500,5000),.25)
add(c['dn']-.12,bp(nz(.18),200,1400)*np.hanning(int(.18*sr)),.7);add(c['dn']+.02,whoosh(.7,250,4200),.6);add(c['dn']+.75,thud(),.18)
add(LOOP+.02,whoosh(.35,400,3000),.25)
done('/home/claude/px/vid/zigzags/mix.wav',((c['wave'],c['aura']),(c['mk'],c['so1'])))
