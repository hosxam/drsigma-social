import math,sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/copymachine')
import sndlib as L;L.load('copymachine','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
import film as F;c=F.c;DU=F.DUR
for k in F.CUTS_:cut(c[k] if isinstance(k,str) else k)
def bed(a,b,l,h,g,p=0.):n=int((b-a)*sr);z=np.arange(n)/sr;add(a,bp(rng.standard_normal(n),l,h)*np.minimum(1,np.minimum(z*6,(n/sr-z)*6)),g,p)
def squish(d=.3,f=300):t=T(d);return bp(rng.standard_normal(len(t)),f,f*4)*np.sin(np.pi*t/d)**2*(1+.6*np.sin(2*np.pi*31*t))
def creak(d,f=38):t=T(d);return bp(np.sign(np.sin(2*np.pi*(f*t+20*t*t)))*rng.uniform(.6,1,len(t)),200,1100)*np.sin(np.pi*t/d)**1.2
def cloth(d):t=T(d);n=rng.standard_normal(len(t));return bp(n,900,5200)*(.55+.45*np.sin(2*np.pi*23*t))*np.sin(np.pi*t/d)**.7
def boom():t=T(.45);return np.sin(2*np.pi*(84*t-50*t*t))*np.exp(-t*10)
def step():t=T(.12);return bp(rng.standard_normal(len(t)),120,900)*np.exp(-t*40)+.9*np.sin(2*np.pi*(120*t-200*t*t))*np.exp(-t*34)
def crisp():t=T(.05);return bp(rng.standard_normal(len(t)),1800,7500)*np.exp(-t*85)
def clack():t=T(.12);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*(55+i*9)) for i,f in enumerate((1430,2310,3870)))/3+bp(rng.standard_normal(len(t)),1500,7000)*np.exp(-t*130)*.6
def throb(t,g=.4):x=T(.16);add(t,np.sin(2*np.pi*(78*x-70*x*x))*np.exp(-x*20),g)
def paper(d=.3):t=T(d);return bp(rng.standard_normal(len(t)),1500,6200)*np.sin(np.pi*t/d)**.6*(.6+.4*np.sin(2*np.pi*17*t))
def roll(d=.6):t=T(d);return bp(rng.standard_normal(len(t)),140,700)*(.5+.5*np.sin(2*np.pi*13*t*(1-.4*t/d)))*np.exp(-t*3)
def scan(d=.3):t=T(d);return (bp(np.sign(np.sin(2*np.pi*(118+60*t/d)*t)),300,1600)*.5+bp(rng.standard_normal(len(t)),900,4200)*.6)*np.sin(np.pi*t/d)**.8
def grind(d):t=T(d);return bp(rng.standard_normal(len(t))*(np.sin(2*np.pi*27*t)>.2),260,2200)*np.minimum(1,np.minimum(t*8,(d-t)*8))
def jamr(d):t=T(d);return bp(np.sign(np.sin(2*np.pi*46*t))*rng.uniform(.4,1,len(t)),180,1500)*(.6+.4*np.sign(np.sin(2*np.pi*9*t)))*np.minimum(1,(d-t)*8)
street=lambda a,b:(bed(a,b,160,700,.06),bed(a,b,2200,4200,.012,.3))
# shop hook
street(0,c['blood']);add(0,cloth(.3),.6);add(.0,creak(.26,60),.4,-.3);add(.29,boom(),.7);add(.30,creak(.35,40),.45,.2);add(.44,step(),1.1,-.3);add(.46,paper(.25),.45,-.3)
for i,x in enumerate((.60,.66,.72,.80)):add(x,step(),.35,-.3+.1*i)
add(.62,roll(.8),.45,-.2);throb(.34,.5);throb(.85,.4)
add(c['blood'],whoosh(.17,700,5200),.5);add(c['blood']+.16,snap(),1.);add(c['blood']+.17,step(),.8);add(c['blood']+.2,paper(.14),.35);add(c['kid0'],paper(.22),.55);add(c['kid0']+.18,paper(.26),.6);add(c['kid0']+.24,boom(),.5)
bed(c['what'],c['he'],90,320,.10);[throb(c['what']+.1+i*.5,.55) for i in range(3)];[add(c['what']+.15+i*.07,crisp(),.22,(-1)**i*.4) for i in range(7)]
street(c['he'],c['but']);add(c['he']+.3,breath(1.1),.10);add(c['every']+.05,snap(),.45)
x=c['but']-.24;add(x,whoosh(.16,900,6000),.45);add(x+.1,snap(),.8);add(x+.16,whoosh(.16,900,6000),.45);add(x+.26,snap(),.8)
add(c['but']+.1,whoosh(.55,200,2600),.55);add(c['into']+.2,whoosh(.62,150,3000),.55);add(c['into']+.25,creak(.4,52),.25)
# marrow
bed(c['these'],c['like'],90,320,.10)
for i in range(6):add(c['these']+.1+i*.17,squish(.14,240+20*i),.30,-.4+.16*i);add(c['each']+.05+.11*i,drop(330+45*i),.30,-.4+.16*i)
add(c['then']+.05,whoosh(.4,200,1600),.35);add(c['jams'],jamr(c['like']-c['jams']+.1),.55);add(c['jams'],clack(),.7)
# copier
bed(c['like'],c['copies'],90,240,.14);add(c['like'],jamr(.55),.5)
for i in range(6):add(c['like']+.18+.15*i,paper(.16),.55,-.3);add(c['like']+.60+.15*i,snap(),.35,-.35)
bed(c['copies'],c['wake'],90,320,.10)
for i,a in enumerate(F.gens()):
    add(a-.14,scan(.28),.60);add(a+.06,clack(),.45)
    for j in range(min(6,1+i)):add(a+.08+j*.035,squish(.12,260+30*j),.40,-.4+.16*j)
for i in range(16):add(c['prints']+.2+i*.14,drop(420+rng.integers(0,160)),.16,rng.uniform(-.5,.5));add(c['prints']+.24+i*.14,paper(.07),.18,rng.uniform(-.5,.5))
# bone
bed(c['wake'],c['holes'],80,280,.11);add(c['wake']+.30,creak(.35,30),.5,-.3);add(c['wake']+.34,squish(.3,170),.6,-.3);add(c['eat']-.1,grind(c['off']-c['eat']+.9),.42,-.25)
for i in range(4):add(c['off']+.38+.20*i,thud(),.75,-.1+.15*i);add(c['off']+.38+.20*i,snap(),.4,-.1+.15*i)
bed(c['holes'],c['ache'],90,300,.09)
for i in range(16):add(c['holes']+.18+i*.085,clack(),.32*(1 if i%2 else .7),rng.uniform(-.5,.5));add(c['holes']+.18+i*.085,crisp(),.45,rng.uniform(-.5,.5))
add(c['holes']+.12,boom(),.5);street(c['ache'],c['slow']);throb(c['ache']+.05,.7);throb(c['ache']+.5,.55);add(c['ache']+.1,creak(.5,36),.35,.2)
bed(c['slow'],c['tired'],140,600,.12);add(c['slow'],squish(.7,170),.5);[throb(c['slow']+.05+x,.5-.1*i) for i,x in enumerate((0,.36,.8))];add(c['slow']+.9,boom(),.4)
street(c['tired'],c['prot']);add(c['tired']+.06,breath(.8),.22);add(c['tired']+.05,cloth(.4),.4)
bed(c['prot'],c['wash']-.1,80,260,.11);add(c['prot']+.02,whoosh(.4,200,2000),.35);add(c['prot']+.52,snap(),.9);add(c['prot']+.55,clack(),.5);add(c['prot']+.8,whoosh(.6,300,2400,0),.35)
bed(c['wash']-.1,c['sett'],200,900,.16);[add(c['wash']+i*.11,drop(360+rng.integers(0,90)),.18,.4-.08*i) for i in range(9)]
bed(c['sett'],c['calc'],180,700,.10)
for i in range(9):add(c['sett']+.1+i*.13,squish(.14,220-10*i),.45,(-1)**i*.35)
add(c['sett']+.35,boom(),.5);add(c['tiny']+.1,creak(.6,24),.5)
bed(c['calc'],c['three'],90,320,.09);[add(c['calc']+.08+i*.085,crisp(),.38,(-1)**i*.45) for i in range(22)];add(c['makes']+.05,creak(.6,22),.5);throb(c['makes']+.1,.5)
bed(c['three'],c['so'],80,260,.10);[(add(c['three']+.1*i,whoosh(.14,600,4200),.35),add(c['three']+.1*i+.12,snap(),.8)) for i in range(3)];add(c['one']-.02,whoosh(.32,250,3200),.6);add(c['one']+.28,boom(),.9);throb(c['cancer']+.05,.6);throb(c['mye']+.05,.6)
street(c['so'],c['check']);add(c['pain'],creak(.4,42),.45,.2);throb(c['pain']+.25,.7);throb(c['pain']+.8,.55);add(c['pain']+.02,cloth(.3),.45)
bed(c['check'],c['weak'],180,600,.035);add(c['check'],paper(.2),.6)
for i,k in enumerate(('check','cal','kids','look')):add(c[k]+.10,paper(.13),.55,-.3);add(c[k]+.2,clack(),.65,-.45+.3*i);add(c[k]+.21,ting((2100,3170)),.07,-.45+.3*i)
street(c['weak'],c['scan']);add(c['weak']+.12,cloth(.6),.55);add(c['weak']+.45,step(),.9,-.2);add(c['weak']+.72,step(),.8,.2);add(c['weak']+.3,hiss(.8),.16)
bed(c['scan'],c['back'],100,360,.14);add(c['scan'],servo(c['back']-c['scan']),.26);t_=c['scan']+.25
while t_<c['back']-.08:add(t_,thud(),.40);t_+=.125
street(c['back'],c['it']);add(c['back']+.2,breath(.9),.10)
bed(c['it'],c['fault'],90,240,.13);add(c['it']+.05,jamr(.3),.25);[(add(c['it']+x,clack(),.45,.4),add(c['it']+x+.01,beep(620,.12),.10,.4)) for x in(.33,1.24)]
street(c['fault'],DU);add(c['fault']+.05,cloth(.7),.45);add(c['fault']+.62,creak(.25,60),.35,-.3)
done('/home/claude/px/vid/copymachine/mix.wav',[(c['wash']-.1,c['calc'])])
