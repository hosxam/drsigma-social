import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('shirtbutton','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F
c=C;U=rng.uniform
for k in('why','cut','roof','edge','then','rest','says','but','freeze','shave','pho','whole','lab','thin','any','matters'):cut(c[k])
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def room(d,l=80,h=420):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.minimum(1,np.minimum(t,d-t)*5)
def swish(d=.2,l=300,h=1300):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.sin(np.pi*t/d)**2
def tock():return rev(nz(.08,500,2600,70)+.6*nz(.08,140,500,45),.25,.2)
def clink():return nz(.18,3200,7800,46)+.35*nz(.18,1500,2600,60)
def btn():return rev(nz(.07,1500,5200,80)+.7*nz(.07,500,1600,70),.2,.2)          # plastic on skin
def bub(f=300):t=T(.09);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*34)*np.minimum(1,t*300)
def page():return swish(.16,900,5200)
def under(a,b,g=.2):add(a,room(b-a,60,300),g)
def squish(g=1.):return nz(.10,200,900,34)*g+.4*nz(.10,900,2400,60)
def slice_(d=.3):t=T(d);return bp(rng.standard_normal(len(t)),3500,9500)*np.sin(np.pi*t/d)**1.2
def pull(d=.3):t=T(d);return bp(rng.standard_normal(len(t)),900,3000)*(.5+.5*np.sign(np.sin(2*np.pi*55*t)))*np.sin(np.pi*t/d)**2
def crossx(t):
    for d in(0,.16):add(t+d-.02,whoosh(.14,900,6000),.42);add(t+.05+d,snap(),.8)
# hook
add(0,room(c['why'],120,700),.09)
add(0,whoosh(.28,400,4200),.45);add(.27,btn(),1.4);add(.27,thud(),1.1);add(.42,swish(.3,400,2400),.3);add(.84,btn(),1.);add(.84,thud(),.5);add(.98,btn(),.45);add(1.09,btn(),.22);add(1.15,pull(.22),.3);add(c['why']-.45,whoosh(.45,150,3600),.5)
# lab
under(c['why'],c['cut'],.14);add(c['why']+.05,clink(),.6);add(c['why']+.4,whoosh(.3,300,3600),.35);add(c['why']+.66,swish(.25,900,3400),.3);add(c['why']+.8,tock(),.5)
for i in range(12):add(c['deep']-.08+i*.052,key(),.6,.3)
add(c['deep']+.56,tock(),.8,.3)
# cut
add(c['cut']+.05,slice_(.36),.55);add(c['cut']+.36,squish(),.6);add(c['cut']+.4,whoosh(.7,100,1500,0),.45);add(c['cut']+.95,rev(thud(),.5,.4),.7)
under(c['roof'],c['edge'],.24);add(c['roof']+.1,swish(.4,300,1800),.3);add(c['nob'],swish(.8,1200,4200),.22);add(c['floor'],whoosh(.6,120,1800,0),.45)
for i in range(int((c['bord']-c['floor'])*4)):add(c['floor']+.2+i*.25,nz(.12,70,260,24),.8);add(c['floor']+.31+i*.25,bub(U(220,380)),.10,U(-.6,.6))
add(c['bord'],whoosh(.5,150,2600),.4);add(c['bord']+.5,tock(),.5)
for i in range(10):add(c['make']+.05+i*.09,bub(U(420,760)),.18,U(-.5,.5))
add(c['day']+.4,swish(.5,150,900),.35);add(c['stop'],rev(thud(),.6,.5),1.);add(c['stop']+.05,squish(),.7)
a,b=c['first'],c['edge']
for i in range(26):add(a+.1+i*(b-a-.25)/26,squish(U(.6,1.)),.42,(-.6,.6)[i%2])
# from above
add(c['edge'],room(c['then']-c['edge'],120,700),.09);add(c['edge']+.1,pull(.7),.32);add(c['second'],pull(.6),.26);add(c['second']+.1,rev(nz(.2,140,900,14),.5,.4),.6)
# down
under(c['then'],c['rest'],.28);add(c['then']+.3,whoosh(1.7,70,1500),.55)
for i in range(24):add(c['then']+.3+i*.075,squish(U(.6,1.)),.45,U(-.4,.4))
add(c['roads'],rev(thud(),.6,.5),1.1);add(c['roads']+.3,rev(thud(),.5,.4),.5)
add(c['blood'],whoosh(.7,200,3200),.5);add(c['blood']+.45,whoosh(.5,300,4200),.3)
for i in range(9):add(c['blood']-.1+i*.13,bub(U(240,500)),.22,U(-.2,.7))
add(c['rest'],whoosh(1.2,120,3600),.55);under(c['rest'],c['says'],.22)
for i in range(16):add(c['rest']+.05+i*.07,key(),.5,-.3+.04*i)
# she speaks
add(c['says'],room(c['but']-c['says'],120,800),.10);add(c['been']-.05,page(),.4);crossx(c['but']-.30)
# photos on the line
add(c['but'],room(c['freeze']-c['but'],120,700),.09);add(c['but'],swish(.22,400,2600),.3,.5);add(c['but']+.15,tock(),.9,.5);add(c['lasty']-.55,swish(.22,400,2600),.3,-.5);add(c['lasty']-.36,tock(),.9,-.5)
for i in range(5):t=c['change']+i*.19;add(t,rev(nz(.09,700,2300,34),.25,.3),.75*(1-.09*i),(-.3,.3)[i%2]);add(t,thud(),.4)
# three wrong ways
add(c['freeze'],hiss(c['shave']-c['freeze']),.40);add(c['freeze']+.2,nz(.3,4000,9000,12),.2)
for i in range(7):add(c['freeze']+.12+i*.06,clink(),.14,U(-.5,.5))
crossx(c['freeze']+.36);add(c['shave']+.05,slice_(.38),.6);add(c['shave']+.40,squish(),.5);crossx(c['shave']+.42)
add(c['pho']+.32,snap(),1.);add(c['pho']+.35,nz(.06,1800,6000,80),.6)
for i in range(8):add(c['pho']+.4+i*.08,page(),.18,.5)
crossx(c['wait']+.02)
# cut it out whole
under(c['whole'],c['lab'],.16);add(c['whole']+.0,slice_(.38),.55);add(c['whole']+.42,squish(),.8);add(c['whole']+.42,whoosh(1.2,90,1700),.45);add(c['rim']+.05,tock(),.5,-.5);add(c['rim']+.12,tock(),.5,.5)
# measure
under(c['lab'],c['any'],.14);add(c['lab']+.05,clink(),.5);add(c['lab']+.42,swish(.25,900,3400),.3)
for i in range(12):add(c['lab']+.66+i*.052,key(),.6,.3)
add(c['mm']+.10,tock(),.9,.3);add(c['mm'],snap(),.7)
add(c['thin']-.05,swish(.28,400,2600),.35);add(c['thin']+.22,thud(),.8);add(c['thin']+.42,snap(),.8,-.4);add(c['thin']+.48,clink(),.45,-.4)
# sewn
add(c['any'],room(D-c['any'],120,700),.09);add(c['any']+.14,btn(),1.2);add(c['any']+.14,thud(),.6);add(c['any']+.2,pull(.28),.55,-.3);add(c['any']+.48,pull(.28),.55,.3)
add(c['matters']-.02,tock(),.5);add(c['matters'],pull(.6),.55);add(c['matters']+.45,pull(.6),.55);add(c['matters'],whoosh(1.1,80,1300,0),.4);add(c['sewn']+.25,rev(thud(),.5,.45),1.);add(c['sewn']+.25,btn(),.5);add(F.LOOP-.1,whoosh(.4,300,2600),.3)
done('/home/claude/px/vid/shirtbutton/mix.wav',((c['roof'],c['edge']),(c['then'],c['rest'])))
