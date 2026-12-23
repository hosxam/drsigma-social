import math
import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/lostmessage')
import sndlib as L;L.load('lostmessage','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F;c=F.c;DU=F.DUR
for k in F.CK:cut(c[k] if isinstance(k,str) else k)
def bub():t=T(.07);return np.sin(2*np.pi*(260*t+2400*t*t))*np.exp(-t*45)*np.minimum(1,t*500)
def clank():t=T(.16);return (np.sin(2*np.pi*1130*t)*.4+np.sin(2*np.pi*1873*t)*.3+np.sin(2*np.pi*2741*t)*.25)*np.exp(-t*42)+bp(rng.standard_normal(len(t)),1800,7000)*np.exp(-t*120)*.6
def shell(g=1.):t=T(.22);return (np.sin(2*np.pi*(310*t-300*t*t))*.6+np.sin(2*np.pi*690*t)*.25)*np.exp(-t*26)+bp(rng.standard_normal(len(t)),500,4500)*np.exp(-t*75)*1.1
def boom():t=T(.5);return np.sin(2*np.pi*(88*t-55*t*t))*np.exp(-t*9)
def bed(a,b,l,h,g,p=0.):n=int((b-a)*sr);z=np.arange(n)/sr;add(a,bp(rng.standard_normal(n),l,h)*np.minimum(1,np.minimum(z*6,(n/sr-z)*6)),g,p)
def paper(d=.13):t=T(d);return bp(rng.standard_normal(len(t)),1600,7000)*np.sin(np.pi*t/d)**1.2
def flap():t=T(.10);return (np.sin(2*np.pi*820*t)*.4+np.sin(2*np.pi*1460*t)*.25)*np.exp(-t*60)+bp(rng.standard_normal(len(t)),900,4000)*np.exp(-t*110)*.8
def pour(d,g0=1.):t=T(d);n=rng.standard_normal(len(t));return (bp(n,350,1500)*.8+bp(n,2200,6500)*.35)*(1+.45*np.sin(2*np.pi*13*t+3*np.sin(2*np.pi*3.1*t)))*np.minimum(1,np.minimum(t*9,(d-t)*9))
def creak(d,f=38):t=T(d);return bp(np.sign(np.sin(2*np.pi*(f*t+20*t*t)))*rng.uniform(.6,1,len(t)),200,1100)*np.sin(np.pi*t/d)**1.2
def cloth(d):t=T(d);n=rng.standard_normal(len(t));return bp(n,900,5200)*(.55+.45*np.sin(2*np.pi*23*t))*np.sin(np.pi*t/d)**.7
def bubbles(a,b,n,g=.28):
    for i in range(n):add(a+(b-a)*i/n+rng.uniform(0,.04),bub(),g,rng.uniform(-.6,.6))
def cross(t0):
    for d in(0,.16):add(t0+d,whoosh(.16,900,6000),.42);add(t0+d+.09,snap(),.75)
# helmet
add(0,whoosh(.34,300,2600),.5);h=F.IMP;add(h,shell(),1.);add(h,boom(),.7);add(h,snap(),.6);add(h+.42,shell(),.55,-.2);add(h+.66,shell(),.35,-.3);add(h+.75,creak(.25,60),.2,-.3);add(.05,paper(),.35)
bed(0,c['under'],250,1200,.05)
# seven jugs
a=c['sun']+.10;b=c['day']+.12;add(a-.02,paper(),.45,-.4);add(a,pour(b-a),.45)
for i in range(7):t_=a+(i+1)*(b-a)/7;add(t_,clank(),.22,-.6+i*.2);add(t_-.12,bub(),.4,-.6+i*.2);add(t_-.05,bub(),.35,-.6+i*.2);add(t_,snap(),.3,.4)
add(c['what'],cloth(.35),.3);add(c['what']+.05,thud(),.35)
# under the brain
bed(c['under'],c['kid'],90,330,.16);add(c['under']+.05,whoosh(.6,150,1500),.35);add(c['hang'],thud(),.5);add(c['hang']+.1,whoosh(.55,250,3000),.35)
add(c['size']+.26,thud(),.6,.4);add(c['size']+.55,thud(),.25,.4);add(c['size']+.42,snap(),.3)
def mail(t0,t1,sp=.40,g=.4):
    s=t0
    while s<t1:add(s,flap(),g,-.2);add(s+.04,paper(.10),g*.8,-.2);add(s+.74,bub(),g*.9,0);add(s+.76,drop(300),g*.25);s+=sp
mail(c['all']+.12,c['kid'])
bed(c['kid'],c['keep'],110,420,.18);add(c['kid']+.05,whoosh(1.1,200,2400),.4)
for i in range(5):add(c['kid']+.15+i*.2,paper(.09),.22,-.3+i*.15)
add(c['keep']-.45,thud(),.4,-.3);add(c['keep']-.3,thud(),.4,.3)
# the big letter
bed(c['keep'],c['arr'],120,420,.16);add(c['keep']+.04,paper(.24),.75);add(c['keep']+.12,cloth(.2),.4);add(c['horm']+.05,paper(.2),.6);add(c['horm']+.24,thud(),.4);add(c['vaso'],thud(),.6);add(c['vaso'],snap(),.5)
bubbles(c['keep']+.2,c['arr'],10,.16)
# it arrives, gates open
add(c['arr']+.05,whoosh(.6,200,2800),.5);bed(c['arr'],c['blow'],120,480,.15)
o=c['opens']
for i in range(5):add(o-.40+i*.06,flap(),.45,-.3+i*.15)
add(o-.38,paper(),.45);add(o-.12,servo(.28),.10);add(o+.0,clank(),.45);add(o+.02,thud(),.55);add(o+.1,pour(c['blow']-o-.1),.30);bubbles(o+.2,c['blow'],26,.30)
# the blow
q=c['blow']-.12+h;add(q,shell(),1.);add(q,boom(),.9);add(q,snap(),.6)
h=c['shook'];add(h,boom(),1.);add(h,thud(),.8);add(h+.02,creak(.7,46),.6)
for i in range(6):add(h+.04+i*.11,flap(),.42*(1-.1*i),(-1)**i*.2)
bed(h,c['so'],80,280,.16);add(c['stopd'],clank(),.6);add(c['stopd'],thud(),.8);add(c['stopd']+.12,paper(.2),.3)
# gates shut
add(c['so']+.15,servo(.6),.10);add(c['shut']+.08,clank(),.7);add(c['shut']+.08,boom(),.6);add(c['shut']+.10,thud(),.7)
add(c['run'],pour(c['out']-c['run']),.75);bed(c['shut'],c['out'],160,700,.14)
# jug and tap
add(c['out'],pour(c['salt']-c['out']),.62,.4);add(c['out'],clank(),.2,.5);bubbles(c['out'],c['salt'],14,.2);add(c['pale']+.1,snap(),.3)
# salt stays, sodium climbs
bed(c['salt'],c['too'],120,420,.16);add(c['salt'],pour(c['too']-c['salt']),.18,-.7)
for i in range(22):add(c['salt']+.1+i*.13,snap(),.10+.008*i,rng.uniform(.0,.7))
add(c['na'],creak(1.5,30),.45);add(c['climb'],thud(),.6)
def gulp(t0):t=T(.14);add(t0,np.sin(2*np.pi*(170*t+600*t*t))*np.sin(np.pi*t/.14)**2,.5);add(t0+.05,bub(),.35)
for i in range(3):gulp(c['too']+.1+i*.38)
add(c['too']+.05,paper(),.45)
bed(c['then'],c['his'],140,600,.18);add(c['then']+.05,pour(1.6),.30);bubbles(c['then'],c['his'],16,.28)
h=c['his'];add(h-.02,whoosh(.3,400,5000),.5);cross(h+.25)
for i in range(10):add(h+.1+i*.09,snap(),.16,rng.uniform(.1,.7))
for i in range(3):gulp(c['drink']+.05+i*.36)
# three checks
h=c['chk'];add(h+.02,whoosh(.15,300,3000,0),.3);add(h+.12,clank(),.4,-.3);add(h+.12,thud(),.55,-.3);add(c['strong']-.08,whoosh(.25,300,2600),.3,.4);add(c['strong']+.2,thud(),.5,.4)
for k,d in(('sug',0),('sod',0),('strong',.15)):add(c[k]+d+.12,paper(.12),.45,.2);add(c[k]+d+.2,snap(),.45,.2)
# the green letter
bed(c['send2'],c['start'],120,440,.15);add(c['send2']+.02,whoosh(.4,300,3600),.55,-.4);add(c['send2']+.34,paper(.18),.6);add(c['send2']+.36,thud(),.4)
l=c['desm']+.62
for i in range(5):add(l+i*.05,flap(),.45,-.3+i*.15)
add(l+.02,paper(),.5);add(l+.24,servo(.24),.10);add(l+.36,clank(),.5);add(l+.36,thud(),.55);add(l+.45,pour(c['bec']-l-.4),.32);bubbles(l+.4,c['bec'],14,.28)
add(c['bec'],pour(c['start']-c['bec']),.42,.3);bubbles(c['bec'],c['start'],26,.34)
for i in range(8):add(c['bec']+.15+i*.19,paper(.09),.28,rng.uniform(0,.6))
add(c['holds'],creak(.9,26),.45)
# back to the head, the kidneys wait
add(c['start']+.05,whoosh(.35,200,2200),.4);add(c['start']+.28,thud(),.5);bed(c['start'],c['kidn'],90,300,.12);bed(c['kidn'],F.END,100,380,.14)
t_=c['kidn']+.12
while t_<c['wait']+.3:add(t_,flap(),.42,(-1)**int(t_*4)*.2);t_+=.483/1.
add(c['wait']+.35,creak(.5,40),.35)
add(F.END+.05,creak(.3,70),.25,.4);add(DU-.17,flap(),.5,.4);add(DU-.16,whoosh(.16,300,2600),.35)
done('/home/claude/px/vid/lostmessage/mix.wav',[(c['kid'],c['blow']),(c['so'],c['out']),(c['salt'],c['too']),(c['then'],c['drink']),(c['send2'],c['start'])])
