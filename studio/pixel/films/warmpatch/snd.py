import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/warmpatch')
import sndlib as L;L.load('warmpatch','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;U=rng.uniform;_w=whoosh
def whoosh(d=.4,l=300,h=3500,up=1):return _w(d,l,max(h,1500),up)
import film as Fm
for k in Fm.CUT:cut(c[k])
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def bub(f=520):t=T(.10);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*34)*np.minimum(1,t*500)
def bubs(a,b,r,g,lo=420,hi=900):
    for t in np.arange(a,b,1/r):add(t+U(0,.5/r),bub(U(lo,hi)),g,U(-.6,.6))
def water(d):t=T(d);x=bp(rng.standard_normal(len(t)),500,3200);return x*np.sin(np.pi*t/d)**.6*(.55+.45*np.abs(np.sin(2*np.pi*(5*t+.6*np.sin(9*t)))))
def cloth(d=.2):t=T(d);return bp(rng.standard_normal(len(t)),700,4200)*np.sin(np.pi*t/d)**1.2*(.6+.4*np.sin(2*np.pi*31*t))
def squelch(d=.25):t=T(d);return bp(rng.standard_normal(len(t)),260,1700)*np.sin(np.pi*t/d)*(.4+.6*np.abs(np.sin(2*np.pi*(14*t+20*t*t))))
def pencil(d=.14):t=T(d);return bp(rng.standard_normal(len(t)),1500,6500)*np.sin(np.pi*t/d)
def hum(d):t=T(d);x=bp(rng.standard_normal(len(t)),90,420);return x*np.minimum(1,np.minimum(t*2,(d-t)*3))*(.7+.3*np.sin(2*np.pi*.8*t))
def crack(d=.8,g0=14,g1=44):
    n=int(d*sr);o=np.zeros(n);x=0.
    while x<d-.03:i=int(x*sr);s=nz(.028,900,6200,U(110,240))*U(.4,1.);o[i:i+len(s)]+=s[:n-i];x+=U(.4,1.6)/(g0+(g1-g0)*x/d)
    return o
def crossed(a):
    for d in(0,.16):add(a+d,whoosh(.16,900,6000),.45);add(a+d+.07,snap(),.85)
def fall(h,f=520,g=.7):add(h-.28,whoosh(.3,500,3000,0),.18);add(h,drop(f),g);add(h+.02,water(.28),.30)
# hook
add(0,whoosh(.42,250,3200),.7);add(.38,snap(),1.);add(.39,thud(),.8);add(.42,cloth(.3),.6);bubs(.8,c['light'],3,.10)
add(c['light']+.1,whoosh(.9,400,6000),.45);add(c['light']+.3,shimmer(.6),.05);add(c['light']+.3,breath(.7),.16)
add(c['soft']+.05,cloth(.7),.35);w=c['why'];add(w,whoosh(.35,300,3000),.4);add(w+.2,snap(),.7);add(w+.22,thud(),.5)
# asleep
for i in range(2):add(c['slept']+.05+i*.95,breath(.85),.22)
add(c['slept']+.3,rev(nz(.2,900,4000,20),.6,.5),.25)
# eyeball, broken wall, germs
add(c['on'],whoosh(1.0,140,1800),.4);add(c['on']+1.02,whoosh(.6,160,2200,0),.4);add(c['white'],bub(700),.5);add(c['white']+.1,thud(),.35)
s=c['surf'];add(s,crack(.6,40,16),.6);add(s,thud(),.55);b=c['bact']
for i in range(6):add(b-.2+i*.11,squelch(.22),.40,-.6+.12*i);add(b+.4+i*.12,bub(U(260,420)),.25,-.3+.1*i)
# blinks
o=c['open']
for x in(o+.55,o+1.35):add(x,cloth(.14),.40);add(x+.08,nz(.05,300,1200,50),.5)
k=c['blink'];add(k+.08,whoosh(.42,200,1800),.6);add(k+.12,squelch(.36),.45);add(k+.54,whoosh(.44,200,1800,0),.45);add(k+.58,squelch(.3),.25)
add(c['tears']-.05,water(.95),.30);bubs(c['tears'],c['put'],9,.10)
# patch on, shut, warm and still
p=c['put'];add(p-.1,whoosh(.35,250,2600),.45);add(p+.27,cloth(.2),.6);add(p+.29,thud(),.65)
s=c['stops'];add(s+.03,whoosh(.4,180,1500),.5);add(s+.38,thud(),.6);add(s+.5,rev(thud(),.8,.7),.8);add(s+.45,cloth(.2),.4)
add(s+.6,hum(c['keep']-s-.5),.55);bubs(c['warm'],c['one'],1.6,.10,180,300)
for k,n in(('two',1),('four',2)):
    for i in range(n):add(c[k]-.18+i*.07,squelch(.24),.6,-.2+.3*i);add(c[k]+.02+i*.06,bub(330+60*i),.55,-.2+.3*i)
d=c['deep'];
for i in range(4):add(d+.17+i*.06,squelch(.22),.5,-.4+.25*i);add(d+.37+i*.05,bub(300+50*i),.4,-.4+.25*i)
for i in range(10):add(d+.25+i*.13,nz(.12,180,1300,26),.45,U(-.3,.3))
add(d+.25,crack(1.4,20,46),.40);add(c['fast'],thud(),.7)
# medicine on gauze
a=c['keep']
for h in(a+.42,a+.95,a+1.45,a+1.95):add(h-.28,whoosh(.3,500,3000,0),.2);add(h,nz(.08,500,3600,45),.65);add(h+.02,thud(),.30);add(h+.05,drop(380),.25)
crossed(c['leave']+.16);add(c['leave']+.24,cloth(.3),.6);add(c['leave']+.3,whoosh(.4,300,3400),.45);add(c['lens']+.06,squelch(.14),.5);add(c['lens']+.12,whoosh(.5,500,4200),.4)
s=c['spec'];add(s+.2,servo(.35),.05);add(s+.28,snap(),.7);add(s+.3,nz(.05,1500,7000,90),.5);u=c['urg'];add(u+.02,thud(),.5);add(u+.05,shimmer(.4),.05);add(u,servo(.6),.03)
for i in range(4):add(c['samp']+.08+i*.17,pencil(.15),.38,-.2+.13*i)
a=c['start'];g=c['again']
for i,h in enumerate((a+.34,a+.74,a+1.12,g+.36,g+.68,g+1.0)):fall(h,500+30*(i%3));add(h+.05,squelch(.16),.3)
a=c['ster'];add(a,whoosh(.28,300,2600),.4);add(a+.28,snap(),.4);crossed(a+.62)
h=c['worse']+.26;fall(h,360,.75)
for i in range(6):add(h+.10+i*.12,squelch(.2),.5,U(-.5,.5));add(h+.2+i*.12,bub(U(260,420)),.4,U(-.5,.5))
f=c['plas'];add(f-.14,whoosh(.24,300,3000),.45);add(f+.1,cloth(.2),.7);add(f+.24,snap(),.7)
e=c['eye'];w=c['wants']
for x in(e+.30,w+.22,w+.78):add(x,cloth(.14),.42);add(x+.08,nz(.05,300,1200,50),.5)
bubs(e,D-.5,3,.10);add(D-.42,shimmer(.35),.05);add(D-.3,whoosh(.3,250,3000),.3)
done('/home/claude/px/vid/warmpatch/mix.wav',((c['surf'],c['open']),(c['blink'],c['put']),(c['stops'],c['leave']),(c['start'],c['ster']),(c['worse'],c['fing'])))
