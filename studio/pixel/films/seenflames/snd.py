import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/seenflames']
import sndlib as L
M='/home/claude/px/vid/seenflames/'
L.HEAD=L.HEAD.replace("f'q_{NM}.json'","'"+M+"q.json'")
L.load('seenflames','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F,os
c=C;lp=lambda a,b,k:a+(b-a)*k
def slam(g=1.):t=T(.4);n=rng.standard_normal(len(t));return g*(np.sin(2*np.pi*(120*t-90*t*t))*np.exp(-t*16)+bp(n,150,1500)*np.exp(-t*26)*.8)
def paper(d=.25):t=T(d);n=rng.standard_normal(len(t));return bp(n,1800,8500)*np.exp(-t*13)*(1+.7*np.sign(np.sin(2*np.pi*43*t)))*.5
def tk():t=T(.03);return bp(rng.standard_normal(len(t)),2200,5200)*np.exp(-t*170)
def cloth(d=.3):t=T(d);return bp(rng.standard_normal(len(t)),350,2600)*np.sin(np.pi*t/d)**2
def squelch(d=.35):t=T(d);n=rng.standard_normal(len(t));return bp(n,180,900)*np.exp(-t*9)*(.6+.4*np.sin(2*np.pi*(24*t-18*t*t)))+np.sin(2*np.pi*(260*t-330*t*t))*np.exp(-t*16)*.4
def plip():return drop(float(rng.uniform(420,760)))
def bed(a,b,g,l,h,wob=1.2):
    d=b-a;n=int(d*sr);q=np.arange(n)/sr;e=np.minimum(1,np.minimum(q,d-q)*6);add(a,bp(rng.standard_normal(n),l,h)*e*(.7+.3*np.sin(2*np.pi*wob*q+1.5*np.sin(q*5))),g)
def clink():t=T(.35);return bp(rng.standard_normal(len(t)),3200,7800)*np.exp(-t*24)*.8+np.sin(2*np.pi*3370*t)*np.exp(-t*20)*.22+np.sin(2*np.pi*5210*t)*np.exp(-t*28)*.14
def bristle(d=.12):t=T(d);return bp(rng.standard_normal(len(t)),2600,9000)*np.sin(np.pi*t/d)**2*(1+.6*np.sign(np.sin(2*np.pi*70*t)))*.6
def crackle(a,b,rate,g):
    t=a
    while t<b:add(t,tk(),g*float(rng.uniform(.3,1)),float(rng.uniform(-.5,.2)));t+=float(rng.exponential(1/rate))
def brushing(a,b,g=.3):
    n=int((b-a)/.13)
    for i in range(n):add(a+i*.13,bristle(.15),g*float(rng.uniform(.7,1)),lp(-.5,.5,i/max(1,n-1)))
def lens(t):add(t,whoosh(.4,300,3000),.4);add(t+.42,clink(),.4)
for k in F.CUTS:cut(c[k] if isinstance(k,str) else k)
# hook: paper slaps down, lens swings in
add(.0,whoosh(.26,500,5000),.5);add(.25,slam(.9),.9);add(.25,paper(.3),.7);add(.36,paper(.12),.3)
lens(c['but']-.25);add(c['lump']+.1,snap(),.5);add(c['which']+.05,thud(),.35)
# her
bed(c['she'],c['past'],.012,300,1600,.3);add(c['she']+.15,cloth(.4),.3);add(c['bleed']+.25,cloth(.5),.35);add(c['bleed']+.85,cloth(.3),.2)
add(c['past'],whoosh(.22,500,4500),.4);add(c['past']+.2,paper(.3),.7);add(c['past']+.22,thud(),.5);add(c['past']+.42,slam(.6),.6);add(c['fine'],snap(),.5);add(c['fine']+.12,paper(.12),.35)
# the brush
bed(c['brush'],c['made'],.04,250,1300);brushing(c['brush']+.15,c['made'],.42)
for i in range(12):add(c['coll']-.3+i*.12,plip(),.10,lp(-.4,.5,i/11))
bed(c['made'],c['hunt'],.010,300,1600,.3);add(c['made']+.1,cloth(.4),.3)
for i in range(3):add(c['nosym']-.2+i*.13,snap(),.45,(-.4,0,.4)[i]);add(c['nosym']-.02+i*.13,tk(),.5)
bed(c['hunt'],c['this'],.035,250,1300)
for d in(.02,.35,.70):add(c['hunt']+d,whoosh(.3,400,3000),.28)
add(c['hunt']+1.05,tk(),.8);add(c['hunt']+1.12,snap(),.4)
# the lump
bed(c['this'],c['only'],.035,120,700,.8);add(c['this']+.45,snap(),.45);add(c['this']+.5,whoosh(.9,120,1500),.45);add(c['right']+.1,slam(.8),.7);add(c['right']+.12,squelch(.35),.4)
# top only
bed(c['only'],c['alarm'],.04,250,1300);brushing(c['only']+.05,c['cant']+.1,.42);add(c['only']+.15,tk(),.7);add(c['cant']+.1,whoosh(.45,400,4000,0),.35)
add(c['under'],whoosh(.75,90,1500),.7);add(c['under']+.15,squelch(.6),.5);add(c['under']+.7,slam(.7),.6)
add(c['rep']+.02,paper(.2),.5);add(c['rep']+.05,thud(),.5)
# smoke, alarm, flames
bed(c['alarm'],c['look'],.010,150,900,.3);add(c['alarm']+.3,breath(1.1),.18)
for i in range(2):add(c['for_']+.38+i*.42,beep(2100,.11),.10,.2)
bed(c['flames'],c['look']+.05,.13,90,620,.6);add(c['flames'],whoosh(.6,90,1600),.75);crackle(c['flames']+.15,c['look'],13,.55)
add(c['dont']-.1,cloth(.4),.45);add(c['test']+.02,snap(),.8);add(c['test']+.05,beep(2100,.10),.09,.2);add(c['test']-.06,paper(.2),.45)
for d in(0,.16):add(c['test']+.10+d,whoosh(.16,900,6000),.5);add(c['test']+.18+d,slam(.6),.6)
# scope
add(c['look']+.05,servo(.45),.05);add(c['look']+.22,tk(),1.);add(c['look']+.25,snap(),.5);add(c['look']+.25,breath(.6),.12)
bed(c['scope'],c['now'],.035,120,700,.8);add(c['scope']+.1,servo(.5),.05)
for i in range(7):add(c['scope']+.1+i*.09,tk(),.3)
add(c['take']+.05,tk(),.6);add(c['take']+.33,squelch(.3),.6);add(c['take']+.4,whoosh(.7,200,2200),.4)
for i in range(11):add(c['take']+.62+i*.075,tk(),.35,lp(-.2,.5,i/10))
add(c['biop']+.05,thud(),.5)
# the slides
add(c['now'],whoosh(.25,500,4500),.35);add(c['now']+.22,clink(),.7);add(c['now']+.24,thud(),.4);add(c['dust']-.15,whoosh(.25,500,4500),.3,.4);add(c['dust']+.05,clink(),.5,.5)
bed(c['may'],c['tissue'],.012,300,1600,.3);add(c['may']+.15,cloth(.45),.3);add(c['tissue']+.02,clink(),.45);add(c['tissue']+.12,whoosh(.4,400,3000),.25);add(c['tissue']+.42,snap(),.6);add(c['wait']+.05,cloth(.4),.4);add(c['wait']+.12,thud(),.45)
# end
add(c['end']+.02,paper(.25),.5);add(c['end']+.15,whoosh(.5,500,4000),.35);add(c['end']+.7,clink(),.45);add(c['end']+.75,snap(),.4);lens(c['and_']-.1);add(c['and_']+.5,snap(),.45);add(c['bel']+.05,slam(.8),.65);add(F.LOOP,whoosh(.42,300,4000),.45);add(F.LOOP+.02,paper(.3),.4)
done(M+'mix.wav',((c['brush'],c['made']),(c['only'],c['alarm'])))
subprocess.run(['ffmpeg','-v','error','-y','-i',M+'mix.wav','-af','aresample=192000,alimiter=limit=0.72:attack=2:release=60:level=false,aresample=48000','-ar','48000',M+'m2.wav'],check=True);os.replace(M+'m2.wav',M+'mix.wav')
