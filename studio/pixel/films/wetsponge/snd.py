import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/wetsponge']
import sndlib as L;L.load('wetsponge','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;U=rng.uniform
for k in('breathe','ten','cough','fast','weeks','like','out','book','springs','vessels','squash','stretch','so','inside','rare','kill','cant','go','syr','grav','no','rule','listen','coughs','chest','clamp','rest','other','let'):cut(c[k])
cut(c['stretch']+.62);cut(c['let']+.98);cut(c['let']+1.62)
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def room(d,l=120,h=700):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t,d-t)*5)
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def tock():return rev(nz(.08,500,2600,70)+.6*nz(.08,140,500,45),.25,.2)
def click():return nz(.06,900,4600,110)+.5*nz(.06,250,900,70)
def tick():return nz(.03,2200,6500,180)
def blub(f=300):t=T(.09);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*34)*np.minimum(1,t*300)
def page():return swish(.16,900,5200)
def pour(d,l=350,h=2200,r=9.):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*(.6+.4*np.sin(2*np.pi*r*t+2*np.sin(5*t)))*np.minimum(1,np.minimum(t,d-t)*9)
def bubs(a,b,n,g=.12,lo=220,hi=620):
    for i in range(n):add(a+(b-a)*(i+U())/n,blub(U(lo,hi)),g*U(.6,1.2),U(-.6,.6))
def under(a,b,g=.2):add(a,room(b-a,60,300),g)
def beats(a,b,g=.34):
    t=a+.1
    while t<b-.2:add(t,thud(),g);add(t+.17,thud(),g*.6);t+=.74
def coughs(t,g=1.):
    d=.24;x=T(d);n=rng.standard_normal(len(x));s=(bp(n,350,1500)+.6*bp(n,1500,4200))*np.exp(-x*17)*np.minimum(1,x*220);s+=.35*np.sin(2*np.pi*(135*x-90*x*x))*np.exp(-x*24);add(t,rev(s,.25,.22),.85*g);add(t+.17,breath(.26),.16*g)
# the drain runs
add(0,room(c['ten'],150,900),.07);add(0,pour(c['breathe']+.2),.46,-.3);bubs(0,c['breathe'],16,.17);add(c['breathe']+.05,breath(1.0,0),.36);add(c['breathe']+.02,pour(1.,300,1200,6),.12,-.4)
for h in(c['ten']+.42,c['cough']+.06,c['cough']+.36,c['cough']+.85,c['what']+.15,c['what']+.52):coughs(h);bubs(h+.12,h+.4,5,.10,400,900)
add(c['ten'],room(c['fast']-c['ten'],150,900),.07)
add(c['fast'],pour(c['weeks']-c['fast'],300,3200,13),.75);bubs(c['fast'],c['weeks'],16,.22,150,420);add(c['fast']+.02,thud(),.7)
# inside the chest
under(c['weeks'],c['like'],.26);add(c['weeks']+.05,whoosh(.5,150,1900),.5);beats(c['weeks']+.5,c['like']);bubs(c['fluid'],c['pressed']+.4,14,.16,140,340);add(c['pressed'],swish(1.1,120,700),.40)
for i in range(6):add(c['weeks']+.42*(i+1),tick(),.32,.4)
add(c['like']+.02,whoosh(.24,250,2200,0),.4);add(c['like']+.24,rev(thud(),.4,.4),1.25);add(c['like']+.24,nz(.2,250,1300,20),.55);add(c['like']+.30,swish(.4,200,1100),.3)
under(c['out'],c['book'],.24);add(c['out']+.08,pour(c['book']-c['out']-.2,300,2800,11),.62,-.3);bubs(c['out'],c['book'],18,.18,150,440);beats(c['out'],c['book'],.26)
add(c['book']+.05,whoosh(.46,220,3000),.55);add(c['book']+.12,swish(.5,900,3600),.22)
o=c['open'];add(c['springs'],swish(o-c['springs'],150,800),.3);add(o-.02,rev(thud(),.4,.4),1.0);add(o,swish(.34,250,2400),.75);add(o+.02,breath(.6),.42);beats(o+.3,c['vessels'],.3)
# tiny vessels
under(c['vessels'],c['stretch'],.24);bubs(c['vessels'],c['stretch'],9,.09,130,260);add(c['squash'],swish(.8,120,600),.34)
s=c['stretch'];add(s+.05,swish(.28,300,2600),.70);add(s+.16,snap(),.7)
for i in range(9):add(s+.10+i*.025,nz(.05,300,1500,70),.34,U(-.6,.6))
under(s,c['so'],.24);add(s+.6,swish(.5,200,1500),.3)
for i in range(4):add(c['leak']+.02+i*.09,snap(),.55,-.4+i*.25)
add(c['leak']+.1,pour(c['so']-c['leak']-.05,900,5200,5),.24);bubs(c['leak']+.1,c['so'],14,.20,380,900)
under(c['so'],c['rare'],.24);add(c['so'],pour(c['rare']-c['so'],320,2000,8),.40);bubs(c['so'],c['rare'],34,.18,200,760);add(c['inside'],breath(.5),.2);add(c['inside']+.6,breath(.5,0),.2);beats(c['inside'],c['rare'],.3)
# rare, deadly, random
for a,b in((c['rare'],c['kill']),(c['cant'],c['dont']-.1)):
    under(a,b,.2);n0=int(np.ceil((a-c['rare'])*7))
    for i in range(n0,int((b-c['rare'])*7)+1):add(c['rare']+i/7,tick(),.62,U(-.5,.5));add(c['rare']+i/7,nz(.05,300,1200,60),.25)
coughs(c['kill']+.12,1.1);coughs(c['kill']+.5,1.1);add(c['kill'],thud(),.8)
# take it all out
q=c['dont'];cut(q-.10);add(q-.08,pour(c['go']-q,300,1500,7),.18);add(q-.08,tock(),.6)
for d in(0,.16):add(q+.42+d-.02,whoosh(.14,900,6000),.42);add(q+.47+d,snap(),.8)
for j in range(2):add(c['just']+.45*j,swish(.2,500,2600),.35,.3);add(c['just']+.18+.45*j,click(),.5)
# slowly
add(c['go'],whoosh(.36,250,2600,0),.5);bubs(c['go'],c['go']+.34,8,.16);add(c['go']+.6,rev(blub(300),.3,.4),.55)
add(c['syr'],swish(.22,500,2600),.3,-.3);add(c['syr']+.18,rev(nz(.07,300,1600,50),.2,.2),.65);add(c['syr']+.24,swish(.7,250,1100),.30,-.3);bubs(c['syr']+.3,c['grav'],4,.12)
def drips(a,b,g=.5):
    for n in range(int(a*1.15)-1,int(b*1.15)+2):
        t=(n+.74)/1.15
        if a<t<b:add(t,rev(blub(U(270,330)),.3,.4),g)
add(c['grav'],room(c['no']-c['grav'],150,900),.07);drips(c['grav'],c['no']);add(c['grav']+.3,rev(blub(300),.3,.4),.45)
add(c['no'],hiss(c['rule']-c['no']),.20);add(c['no'],pour(c['rule']-c['no'],140,700,24),.55);bubs(c['no'],c['rule'],12,.2,150,420)
for d in(0,.16):add(c['no']+.40+d-.02,whoosh(.14,900,6000),.42);add(c['no']+.45+d,snap(),.8)
add(c['rule'],room(c['listen']-c['rule'],150,900),.07);drips(c['rule'],c['listen']);add(c['rule']+.05,pour(c['stop']+.4-c['rule'],300,1300,6),.16);add(c['stop']+.02,swish(.25,500,3600),.4);add(c['stop']+.24,tock(),1.0);add(c['stop']+.24,thud(),.8)
# listen
add(c['listen'],room(c['clamp']-c['listen'],150,900),.07);add(c['listen']+.2,breath(.6),.22);coughs(c['coughs']+.22);coughs(c['coughs']+.52,.8);beats(c['chest']-.05,c['clamp'],.62);add(c['tight'],swish(.8,120,650),.42);add(c['chest']+.1,breath(.4),.24);add(c['tight']+.2,breath(.4,0),.22)
add(c['clamp']-.1,swish(.28,300,1800),.4,-.3);add(c['clamp']+.06,pour(.3,350,1900),.35)
for i in range(5):add(c['clamp']+.18+i*.045,click(),.7+.1*i)
add(c['clamp']+.41,rev(thud(),.3,.3),1.0)
under(c['rest'],c['other'],.22);beats(c['rest'],c['other'],.3);bubs(c['rest'],c['other'],4,.1,140,260)
add(c['other']+.03,page(),.8,.2);add(c['other']+.14,page(),.6,.2);add(c['other']+.32,swish(.2,1500,6500),.42,.2)
a=c['let'];add(a+.05,whoosh(.8,160,1500),.30);add(a+.1,swish(1.,200,1400),.34);under(a+.98,a+1.62,.22);beats(a+.95,a+1.6,.3);add(a+1.0,breath(.62),.36);drips(a,F.DUR,.3)
add(a+1.62,room(F.DUR-a-1.62,150,900),.07);add(a+1.66,breath(.55,0),.26)
done('/home/claude/px/vid/wetsponge/mix.wav',[(c['weeks'],c['like']),(c['vessels'],c['rare'])])
