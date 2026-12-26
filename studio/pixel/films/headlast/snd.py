import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/headlast']
import sndlib as L
M='/home/claude/px/vid/headlast/'
L.load('headlast','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F,os
c=C;lp=lambda a,b,k:a+(b-a)*k
def slam(g=1.):t=T(.4);n=rng.standard_normal(len(t));return g*(np.sin(2*np.pi*(120*t-90*t*t))*np.exp(-t*16)+bp(n,150,1500)*np.exp(-t*26)*.8)
def paper(d=.25):t=T(d);n=rng.standard_normal(len(t));return bp(n,1800,8500)*np.exp(-t*13)*(1+.7*np.sign(np.sin(2*np.pi*43*t)))*.5
def tk():t=T(.03);return bp(rng.standard_normal(len(t)),2200,5200)*np.exp(-t*170)
def cloth(d=.3):t=T(d);return bp(rng.standard_normal(len(t)),350,2600)*np.sin(np.pi*t/d)**2
def squelch(d=.35):t=T(d);n=rng.standard_normal(len(t));return bp(n,180,900)*np.exp(-t*9)*(.6+.4*np.sin(2*np.pi*(24*t-18*t*t)))+np.sin(2*np.pi*(260*t-330*t*t))*np.exp(-t*16)*.4
def plip():return drop(float(rng.uniform(420,760)))
def water(a,b,g=.05,l=250,h=1300,wob=1.2):
    d=b-a;n=int(d*sr);q=np.arange(n)/sr;e=np.minimum(1,np.minimum(q,d-q)*6);add(a,bp(rng.standard_normal(n),l,h)*e*(.65+.35*np.sin(2*np.pi*wob*q+1.5*np.sin(q*5))),g)
def pat(t,g=1.,p=0.):add(t,thud(),.8*g,p);add(t-.01,cloth(.16),.7*g,p);add(t,slam(.5),.5*g,p)
def heart(a,b,g=.3):
    t=a
    while t<b:add(t,thud(),g);add(t+.12,thud(),g*.6);t+=1/2.33
def clink():t=T(.35);return bp(rng.standard_normal(len(t)),3200,7800)*np.exp(-t*24)*.8+np.sin(2*np.pi*3370*t)*np.exp(-t*20)*.22+np.sin(2*np.pi*5210*t)*np.exp(-t*28)*.14
def wood(g=1.,f=310):t=T(.22);n=rng.standard_normal(len(t));return g*(np.sin(2*np.pi*f*t)*np.exp(-t*38)+.6*np.sin(2*np.pi*f*2.42*t)*np.exp(-t*55)+bp(n,500,3200)*np.exp(-t*80)*.8)
for k in F.CUTS:cut(c[k] if isinstance(k,str) else k)
# toy drops and jams
add(.0,whoosh(.30,300,4200),.45);add(.33,wood(),.9);add(.34,slam(.8),.7);add(.35,cloth(.25),.5)
for i,d in enumerate((.50,.64,.77)):add(d,wood(.5,340),.4-.1*i)
water(c['body'],c['mid'],.05);add(c['body']+.05,squelch(.4),.4)
add(c['stop'],breath(.5,0),.28);add(c['stop']+.05,thud(),.4)
for i in range(3):add(c['left']+.08+i*.24,cloth(.18),.5);add(c['left']+.16+i*.24,wood(.5,260),.4)
water(c['big'],c['most'],.05);add(c['big']+.25,whoosh(.3,600,3800),.3);add(c['big']+.5,tk(),.6);add(c['head'],slam(.6),.5)
# head first
water(c['most'],c['then'],.05);add(c['wide']+.1,whoosh(.3,600,3800),.3);add(c['wide']+.36,tk(),.6)
for t0 in(c['push']+.2,c['push']+.95,c['until']+.15,c['until']+.7):add(t0,squelch(.6),.4);add(t0,whoosh(.55,120,1300),.45)
add(c['then']-.36,snap(),.5)
add(c['then']+.1,whoosh(.55,400,4200,0),.5);add(c['then']+.72,slam(.8),.6);add(c['then']+.74,cloth(.3),.6);add(c['then']+.9,wood(.5,280),.3)
# breech
water(c['this'],c['time'],.05);add(c['this']+.4,squelch(.4),.35);add(c['br'],slam(.9),.8);add(c['br']+.02,thud(),.5)
add(c['bot']+.2,squelch(.6),.45);add(c['nar'],whoosh(.25,600,3800),.3);add(c['nar']+.25,tk(),.6);add(c['so'],squelch(.7),.45);add(c['card']-.1,slam(.4),.35);add(c['card'],paper(.2),.5)
for d in(0,.16):add(c['now']+d-.03,whoosh(.16,900,6000),.5);add(c['now']+.06+d,slam(.6),.6)
add(c['here']+.1,whoosh(.5,200,2000,0),.45);add(c['here']+.5,squelch(.35),.5);add(c['fit'],thud(),.5);add(c['fit']+.24,tk(),.6)
for i in range(12):add(c['cord']+.1+i*.2,plip(),.09,.3)
add(c['oxy'],tk(),.6);add(c['oxy']+.05,rev(shimmer(.3),.3,.3),.08);add(c['stuck']+.1,squelch(.7),.7);add(c['stuck']+.2,whoosh(.6,120,1500,0),.5)
for d in(.62,.82,1.02):add(c['stuck']+d,tk(),.7);add(c['stuck']+d,thud(),.3)
# weeks before
for i in range(12):add(c['time']+.38+i*.07,paper(.07),.35,lp(.4,-.4,i/11))
add(c['time']+1.25,snap(),.6);add(c['time']+1.26,thud(),.4)
for i in range(4):add(c['doc']+.2+i*.09,cloth(.12),.3)
pat(c['tr']+.24,.9,-.3);pat(c['tr']+.34,.8,.3);add(c['tr']+.5,cloth(.5),.4)
add(c['two']+.05,whoosh(1.1,120,1500),.6);water(c['two'],c['half'],.07,180,1500,2.2)
for i in range(4):add(c['two']+.15+i*.25,cloth(.3),.3,lp(.4,-.4,i/3));add(c['two']+.2+i*.25,squelch(.25),.25)
for i in range(5):add(c['half']+.22+.09*i,whoosh(.12,500,4500),.25,lp(-.5,.5,i/4));add(c['half']+.52+.09*i,wood(.7,300+25*(i%3)),.5,lp(-.5,.5,i/4))
# plan
for f in(.35,.6,.85):add(c['plan']+f,paper(.14),.4);add(c['plan']+f+.18,tk(),.7)
water(c['foot'],c['cs'],.05)
for k in('foot','neck'):add(c[k]+.2,whoosh(.3,300,2400),.35);add(c[k]+.48,thud(),.45)
add(c['cs']+.02,whoosh(.18,400,4000),.4);add(c['cs']+.14,slam(.9),.8)
for t0 in(c['oth']+.68,c['team']-.52):add(t0-.2,whoosh(.2,400,3000,0),.3);add(t0,wood(.8,220),.6)
for i in range(3):add(c['team']+.0+i*.15,cloth(.25),.4,lp(-.4,.4,i/2));add(c['team']+.18+i*.15,thud(),.3)
# end
add(c['opens'],cloth(.4),.5);add(c['opens']+.3,whoosh(.4,400,4200,0),.45);add(c['opens']+.72,slam(.7),.5);add(c['opens']+.74,cloth(.3),.5)
add(c['last']+.05,whoosh(.25,400,4000),.4);add(c['last']+.3,wood(),.9);add(c['last']+.31,slam(.6),.5);add(c['last']+.46,wood(.5,340),.3)
add(c['some']+.4,breath(.8,0),.2);add(F.LOOP,whoosh(.32,400,4500),.35)
done(M+'mix.wav',((c['body'],c['mid']),(c['big'],c['then']),(c['this'],c['time'])))
subprocess.run(['ffmpeg','-v','error','-y','-i',M+'mix.wav','-af','aresample=192000,alimiter=limit=0.72:attack=2:release=60:level=false,aresample=48000','-ar','48000',M+'m2.wav'],check=True);os.replace(M+'m2.wav',M+'mix.wav')
