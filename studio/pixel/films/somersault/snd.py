import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/somersault']
import sndlib as L
M='/home/claude/px/vid/somersault/'
L.HEAD=L.HEAD.replace("f'q_{NM}.json'","'"+M+"q.json'").replace("f'/home/claude/tts/vo_{NM}.wav'","'"+M+"vo_somersault.wav'")
L.load('somersault','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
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
for k in F.CUTS:cut(c[k] if isinstance(k,str) else k)
# hook
add(.0,whoosh(.26,400,5000),.5);pat(.26,1.1,-.3);pat(.29,.9,.3)
for t0 in(.35,.95,c['can']+.3,c['out']+.3):add(t0,cloth(.4),.4);add(t0+.05,squelch(.4),.22)
add(.48,rev(shimmer(.4),.4,.3),.08)
water(.0,c['now'],.012,500,1800,.3)
add(c['two']-.12,whoosh(.22,400,4000),.4);pat(c['two'],1.,-.2);pat(c['two']+.05,.8,.2)
# inside
water(c['now'],c['mat'],.05);add(c['door']+.05,whoosh(.3,300,2600),.35);add(c['door']+.32,tk(),.6);add(c['this']+.3,whoosh(.35,300,2200),.3);add(c['this']+.65,squelch(.35),.45);add(c['br'],slam(.9),.85);add(c['br']+.02,thud(),.5)
water(c['mat'],c['cs'],.04);add(c['mat']+.5,squelch(.6),.35);add(c['wide'],whoosh(.3,600,3800),.3);add(c['wide']+.25,tk(),.6);add(c['bot'],whoosh(.3,300,3500),.45);add(c['bot']+.2,thud(),.45);add(c['notop']-.3,squelch(.6),.4);add(c['notop']+.45,slam(.5),.4);add(c['last'],whoosh(.25,500,3000),.3);add(c['last']+.25,tk(),.6)
# caesarean
add(c['cs']+.02,paper(.2),.5);add(c['cs']+.05,thud(),.4)
for d in(0,.16):add(c['step']+d-.03,whoosh(.16,900,6000),.5);add(c['step']+.06+d,slam(.6),.6)
add(c['step']+.28,paper(.2),.5);add(c['step']+.38,thud(),.45)
# lie back, heartbeat, medicine
add(c['lies']+.08,cloth(.6),.6);add(c['lies']+.6,thud(),.35);heart(c['hb']+.05,c['med'],.42);heart(c['med'],c['lift'],.14);water(c['hb'],c['half'],.04)
for i in range(9):add(c['hb']+.1+i*.11,tk(),.12,.4)
for i in range(12):add(c['med']+.3+i*.05,plip(),.10,float(rng.uniform(-.6,.6)))
add(c['med']+.1,squelch(.3),.3);add(c['med']+.8,breath(.7,0),.22);add(c['med']+.8,whoosh(.6,150,1700,0),.3)
# the turn
add(c['lift'],whoosh(.22,400,3500),.35);pat(c['lift']+.22,.9,.4);add(c['lift']+.35,squelch(.7),.45);add(c['guide'],whoosh(.2,400,3500),.35);pat(c['guide']+.2,.9,.2);add(c['guide']+.35,squelch(.5),.35)
a,b=c['slow'],c['half'];add(a-.05,whoosh(b-a,120,1500),.75);water(a,b,.09,180,1500,2.2)
for i in range(6):add(a+.1+i*.22,cloth(.3),.3,lp(.4,-.4,i/5));add(a+.15+i*.22,squelch(.25),.22)
add(b-.2,snap(),.7);add(b-.16,thud(),.6)
# coin
h=c['half']+.04;add(h,clink(),.45)
for i in range(10):add(h+.06+i*.085,whoosh(.07,700,6500),.22)
for d,g in((.92,.7),(1.03,.4),(1.10,.25)):add(c['half']+d,clink(),g);add(c['half']+d,thud(),g*.8)
add(c['half']+1.16,snap(),.5)
# week 37, theatre
add(c['off']+.1,paper(.32),.6);add(c['off']+.42,slam(.5),.5);add(c['off']+.45,whoosh(.55,300,3000),.3)
add(c['hosp']+.05,whoosh(.4,200,1500),.3);add(c['ready']+.05,tk(),.8);add(c['ready']+.08,snap(),.5);add(c['ready']+.1,tone_(118,.7),.05);add(c['ready']+.1,breath(.6),.12)
# stops
water(c['every'],c['stay'],.04)
for k in('bleed','wat','plac'):add(c[k]-.05,whoosh(.14,500,5000),.35);add(c[k]+.10,slam(.8),.75)
for i in range(4):add(c['bleed']+.2+i*.14,plip(),.16)
add(c['wat']+.05,rev(squelch(.3),.3,.3),.5)
for i in range(9):add(c['wat']+.1+i*.07,plip(),.14,float(rng.uniform(-.4,.4)))
# plan
add(c['stay']+.05,squelch(.35),.45);add(c['stay']+.45,thud(),.4);add(c['plan']+.1,paper(.3),.5)
for i in range(3):add(c['plan']+.52+i*.22,tk(),.8);add(c['plan']+.56+i*.22,paper(.08),.4)
# end
add(c['end']-.12,whoosh(.25,400,4500),.4);pat(c['end']+.12,1.,-.3);pat(c['end']+.17,.8,.3)
for i in range(5):add(c['end']+.4+i*.28,cloth(.35),.36,lp(-.3,.3,i/4));add(c['end']+.45+i*.28,squelch(.3),.2)
add(c['worth']+.05,thud(),.35);add(F.LOOP-.40,whoosh(.42,300,3500,0),.35);add(F.LOOP,whoosh(.34,400,5000),.35)
done(M+'mix.wav',((c['now'],c['mat']),(c['lift'],c['half'])))
subprocess.run(['ffmpeg','-v','error','-y','-i',M+'mix.wav','-af','aresample=192000,alimiter=limit=0.72:attack=2:release=60:level=false,aresample=48000','-ar','48000',M+'m2.wav'],check=True);os.replace(M+'m2.wav',M+'mix.wav')
