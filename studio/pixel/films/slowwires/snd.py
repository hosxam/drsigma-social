import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('slowwires','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;U=rng.uniform
for k in('same','look','one','tab','hrs','why','mood','notice','grass','so10','alone','eon','young','see','if_','no','end','keep'):cut(c[k])
cut(c['gap']+.08);cut(F.LOOP)
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def room(d,l=80,h=420):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t,d-t)*5)*(.8+.2*np.sin(2*np.pi*.4*t))
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def tock():return rev(nz(.08,500,2600,70)+.6*nz(.08,140,500,45),.25,.2)
def click():return nz(.06,900,4600,110)+.5*nz(.06,250,900,70)
def tick():return nz(.03,2200,6500,180)
def bub(f=300):t=T(.09);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*34)*np.minimum(1,t*300)
def page():return swish(.14,900,5200)
def grass(d,r=1.6,l=1200,h=6500):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*(.45+.55*np.sin(2*np.pi*r*t)**2)*np.minimum(1,np.minimum(t,d-t)*6)
def step():return rev(nz(.10,140,900,42)+.5*nz(.10,1400,5200,60),.2,.15)
def steps(a,b,per,g=.35):
    t=a+.08
    while t<b-.05:add(t,step(),g*U(.8,1.1),U(-.2,.2));t+=per
def under(a,b,g=.16):add(a,room(b-a,60,300),g)
def beads(a,b,n,g=.10):
    for i in range(n):add(a+(b-a)*(i+U())/n,bub(U(260,620)),g*U(.6,1.2),U(-.6,.6))
def lids(a,b,n0,n1,g=.5):
    for i in range(n1-n0+1):add(a+(b-a)*i/max(1,n1-n0),click(),g*U(.85,1.1),-.35 if n0+i<8 else .3)
# day box
add(0,room(c['same'],150,900),.07);add(0,swish(.18,900,3600),.3);add(.18,tock(),.95,.2);add(.24,tock(),.35,.2);lids(.22,.54,1,10,.62);add(.54,rev(thud(),.3,.3),.7,.2);add(.66,whoosh(.35,300,2600),.22)
# mirror
add(c['same'],room(c['look']-c['same'],180,900),.08);add(c['exact'],whoosh(.26,400,3200),.35);add(c['exact']+.06,page(),.4,-.4);add(c['exact']+.16,page(),.4,.4);add(c['fail'],breath(.7,0),.20)
# into the head, two cells
under(c['look'],c['one'],.24);add(c['look']+.1,whoosh(.5,150,1800),.45);add(c['gap']+.1,swish(.8,1500,6000),.22);add(c['gap']+.95,rev(nz(.12,900,4000,45),.3,.4),.5);add(c['one']-.35,whoosh(.35,200,2200),.35)
# the gap
under(c['one'],c['tab'],.24)
for w in range(3):t=c['sero']-.02+w*.95;add(t,rev(bub(170),.2,.3),.6,-.2);beads(t+.02,t+.6,12,.16)
for i in range(4):add(c['pump']+.35+i*.5,swish(.28,250,1500),.40,.35);add(c['pump']+.6+i*.5,nz(.06,300,1200,60),.4,.35)
ar=c['blk']+.14;under(c['tab'],c['hrs'],.26);add(c['tab']+.05,swish(.35,250,1500),.4);add(ar-.42,whoosh(.42,200,2400),.45);add(ar,rev(thud(),.4,.4),1.1);add(ar,tock(),.9);beads(ar+.2,c['hrs'],9,.16)
beads(c['hrs'],c['why'],16,.13);under(c['hrs'],c['why'],.2)
for i in range(11):add(c['hrs']+.08+i*.078,tick(),.45*(1-.02*i),-.4)
# evening
add(c['why'],room(c['mood']-c['why'],100,500),.10);add(c['why']+.25,breath(.9,0),.22)
for i in range(3):add(c['why']+.2+i*.5,tick(),.14,.4)
# tank
t=T(c['tank']+.35-c['mood']);w_=bp(rng.standard_normal(len(t)),350,1900)*(.6+.4*np.sin(2*np.pi*7*t))*np.minimum(1,np.minimum(t*10,(t[-1]-t)*8));add(c['mood']+.02,w_,.30);beads(c['mood'],c['notice']-.3,12,.13);x=c['tank']+.40
def crossed(x):
    for d in(0,.16):add(x+d-.02,whoosh(.14,900,6000),.42);add(x+.05+d,snap(),.8)
crossed(x)
# the cells answer, contacts grow
under(c['notice'],c['grass'],.24)
for i in range(2):t=c['notice']+i*1.05;add(t,swish(.42,1500,6000),.20,-.2);add(t+.43,rev(nz(.2,300,1600,18),.4,.4),.35,.2)
for i,u in enumerate((1.,2.,3.,4.,4.95)):t=float(np.interp(u,[0,1.1,2.3,3.4,5.],[c['slow'],c['slow']+.75,c['know'],c['weeks'],c['grass']]));add(t-.3,swish(.3,400,2200),.20,.1);add(t,rev(bub(240+20*i),.25,.4),.55,.2)
add(c['slow'],page(),.4,.4);add(c['slow']+.95,page(),.45,.4)
for i in range(5):add(c['know']+.12+i*.12,tock(),.34,-.5+i*.25)
for i in (1,2):add(c['weeks']+i*.34,page(),.5,.4);add(c['weeks']+i*.34+.08,tick(),.4,.4)
# the field
a,b,e=c['grass'],c['every'],c['so10']
add(a,grass(b-a,1.9),.17);steps(a,b,.50,.38);add(b,grass(e-b,3.2),.13)
for i in range(10):t=b+i*(e-b-.25)/10;add(t,page(),.34,.4);add(t+.05,step(),.45+.02*i)
add(e,grass(c['alone']-e,1.4),.10);steps(e,c['many'],.52,.36);steps(c['many'],c['alone'],.46,.36)
add(e+.02,tock(),.7);crossed(c['isnt'])
for i in range(3):add(c['many']+i*.55,page(),.42,-.4)
# alone, darker
t=T(c['see']-c['alone']);wd=bp(rng.standard_normal(len(t)),180,900)*(.55+.45*np.sin(2*np.pi*.55*t-.8))*np.minimum(1,np.minimum(t,t[-1]-t)*2.5);add(c['alone'],wd,.32);add(c['alone'],grass(c['see']-c['alone'],1.1,900,4000),.09);add(c['rest'],breath(.5),.20);add(c['rest']+.55,breath(.45,0),.18);add(c['dark']+.1,whoosh(1.1,80,1600),.38);add(c['young']+.3,breath(.7,0),.16)
# clinic, call
add(c['see'],room(c['if_']-c['see'],150,900),.08);add(c['see']+.02,page(),.5,-.4);add(c['see']+.45,swish(.4,250,1300),.24,.3);add(c['ask'],rev(bub(320),.2,.3),.7)
add(c['if_'],room(c['no']-c['if_'],100,600),.08);add(c['if_']+.05,swish(.3,250,1300),.3,-.3)
for i in range(3):
    for j in range(6):add(c['if_']+.25+i*.32+j*.022,tick(),.22*(1-i*.15))       # a soft buzz of the line, no tone
add(c['call'],whoosh(.3,250,2600),.42);add(c['call']+.2,tock(),.75);beads(c['call']+.3,c['no'],8,.08)
# the signpost
add(c['no'],grass(c['end']-c['no'],1.2),.10);steps(c['no'],c['no']+.95,.42,.36);add(c['no']+.05,tock(),.5);add(c['chg'],grass(.9,4.),.30,.3);add(c['chg'],whoosh(.7,300,3000),.35,.3)
# day ten, on they go, loop
add(c['end']+.34,click(),.6,.2);add(c['end']+.60,tock(),.5,.2)
add(c['keep'],grass(F.LOOP-c['keep'],1.8),.14);steps(c['keep'],c['some'],.45,.38);steps(c['some'],F.LOOP,.23,.32);add(c['some']-.05,swish(.6,900,5200),.28,.5)
lids(F.LOOP+.03,F.LOOP+.30,1,10,.34);add(F.DUR-.24,swish(.22,900,3600),.24,.2)
done('/home/claude/px/vid/slowwires/mix.wav',[(c['one'],c['why'])])
