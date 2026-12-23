import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('jumpremote','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;END=D-.42;RATE=1.33
def squelch(f=260,d=.14):t=T(d);return (np.sin(2*np.pi*(f*t+900*t*t))*.6+bp(rng.standard_normal(len(t)),250,1500)*.7)*np.exp(-t*26)*np.minimum(1,t*300)
def creak(d=.5):t=T(d);return bp(np.sign(np.sin(2*np.pi*(58*t+16*t*t)))*(.6+.4*rng.standard_normal(len(t))),200,1100)*np.sin(np.pi*t/d)**1.4
def beats(a,b):return [x for x in (.04+np.arange(0,70)/RATE) if a<=x<b]
def clack():                                     # plastic remote landing on cloth
    t=T(.09);return bp(rng.standard_normal(len(t)),900,3800)*np.exp(-t*70)+.8*np.sin(2*np.pi*(230*t-300*t*t))*np.exp(-t*45)
def cloth(d=.12):t=T(d);return bp(rng.standard_normal(len(t)),400,2200)*np.sin(np.pi*t/d)**2
def hop(a,b,g=1.):
    for x in beats(a,b):add(x,thud(),.62*g);add(x+.05,cloth(),.26*g);add(x+.345,clack(),.55*g,.15);add(x+.43,clack(),.20*g,.15)
def heartb(a,b,g=.3):
    for x in beats(a,b):add(x,thud(),g);add(x+.13,thud(),g*.5)
def rush(a,b,g=.14):
    d=b-a;t=T(d);n=bp(rng.standard_normal(len(t)),160,800);add(a,n*(.45+.55*np.exp(-(((t+a-.04)*RATE)%1)*4))*np.minimum(1,np.minimum(t*8,(d-t)*8)),g)
def page():t=T(.2);return bp(rng.standard_normal(len(t)),900,6500)*np.sin(np.pi*t/.2)**1.5
def tvm(a,b,g=.02):
    d=b-a;t=T(d);n=bp(rng.standard_normal(len(t)),300,1800);e=np.repeat(rng.uniform(.2,1,int(d*7)+2),int(sr/7)+1)[:len(t)];add(a,n*e,g,.6)
for k in('he71','smoked','deep','aorta','every','but','so1','wider','wider2','so2','usually','nott','pulse','hand','us','three','small','stops','five','woman','sudden','still'):cut(c[k])
cut(END)
hop(0,c['he71']);hop(c['he71'],c['smoked'],.45);tvm(0,c['smoked'],.05)
add(c['smoked'],hiss(c['deep']-c['smoked']),.05);add(c['smoked']+.35,breath(1.),.12)
hop(c['deep'],c['deep']+.4,.5);add(c['deep']+.30,whoosh(.5,200,2400),.45);add(c['deep']+.75,squelch(170,.25),.36);add(c['runs']+.1,squelch(150,.3),.34);add(c['runs']+.5,whoosh(.6,150,1600),.34);heartb(c['deep']+.5,c['every'],.42);add(c['aorta'],rev(thud()),.5)
rush(c['every'],c['wider'],.20);heartb(c['every'],c['but'],.44)
for x in beats(c['back'],c['but']):add(x+.05,creak(.22),.20)
add(c['gone'],creak(.7),.34);heartb(c['but'],c['so1'],.34)
for i in range(6):add(c['gone']+.05+i*.09,snap(),.16,rng.uniform(-.5,.5))
for x in beats(c['so1'],c['wider']):add(x,thud(),.52);add(x+.04,creak(.35),.32)
rush(c['wider'],c['usually'],.17);heartb(c['wider'],c['usually'],.40);add(c['wider']+.1,creak(1.),.32)
for i in range(4):add(c['wider2']+.4+i*.6,creak(.55),.20+.05*i)
add(c['so2']+.1,creak(1.05),.42)
tvm(c['usually'],c['nott'],.04);add(c['usually']+.25,breath(.9),.10)
heartb(c['nott'],c['tears'],.5);add(c['tears'],rev(thud()),1.);add(c['tears'],snap(),.8);add(c['tears']+.01,bp(rng.standard_normal(int(.35*sr)),500,4200)*np.exp(-T(.35)*11),.55);add(c['tears']+.1,squelch(140,.35),.4)
tvm(c['pulse'],c['hand'],.04);add(c['pulse']+.10,thud(),.5);add(c['pulse']+.10,snap(),.4)
add(c['hand']+.28,cloth(.2),.4);heartb(c['hand']+.3,c['us'],.42)
for q in(0,.16):add(c['cant']+q,whoosh(.14,900,6000),.6);add(c['cant']+.08+q,snap(),.6)
add(c['us'],whoosh(.4,300,1800),.36);add(c['us']+.36,squelch(210,.18),.42);add(c['us']+.45,hiss(c['three']-c['us']-.5),.03)
for i in range(6):add(c['us']+.5+i*.42,key(),.4,-.2)
heartb(c['us']+.5,c['three'],.22)
add(c['three'],hiss(c['stops']-c['three']),.028);heartb(c['three'],c['stops'],.24)
add(c['three']+.72,key(),.7);add(c['three']+.78,key(),.7);add(c['three']+.36,snap(),.4);add(c['aneur'],rev(thud()),.5)
for k in(0,.36,.72):add(c['scan']+k,page(),.46,.5);add(c['scan']+k+.17,snap(),.24,.5)
add(c['stops'],hiss(.38),.05);add(c['stops']+.38,thud(),.6);add(c['stops']+.38,bp(rng.standard_normal(int(.4*sr)),2200,9000)*np.exp(-T(.4)*9),.34);add(c['stops']+.40,creak(.2),.3)
heartb(c['five'],c['woman'],.34);add(c['man']-.35,snap(),.45);add(c['man']-.35,thud(),.4)
for i in range(9):add(c['plan']+.05+i*.055,key(),.5,-.2+.05*i)
add(c['plan']+.05,whoosh(.5,500,3200),.34);add(c['wfive'],snap(),.45);add(c['wfive'],thud(),.4)
add(c['sudden'],rev(thud()),1.);add(c['sudden']+.03,cloth(.3),.4);add(c['sudden']+.2,breath(.5),.30);add(c['belly'],thud(),.6);add(c['backp'],thud(),.7);heartb(c['sudden'],c['still'],.5)
add(c['emer'],rev(thud()),.8)
for i in range(3):add(c['emer']+.05+i*.30,bp(np.sign(np.sin(2*np.pi*620*T(.10))),400,1800)*np.sin(np.pi*T(.10)/.10),.10)
hop(c['still'],END,1.);tvm(c['still'],D,.05);add(c['measure'],whoosh(.3,400,3000),.35);add(c['measure']+.5,key(),.7);add(c['measure']+.55,key(),.7)
for x in(D+.04-.0,):pass
done('/home/claude/px/vid/jumpremote/mix.wav',[(c['every'],c['usually']),(c['nott'],c['pulse'])])
