import sys;sys.path.insert(0,'/home/claude/px')
import sndlib as L;L.load('twistedlamp','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C
for k in('bec','why','pain','came','vom','hang','blood','ton','veins','every','sits','tor','later','scan','queue','call','thea','stitch','other','because2','end','this'):cut(c[k])
cut(D-.36)
def nz(d,l,h):t=T(d);return bp(rng.standard_normal(len(t)),l,h)
def rustle(t,g=.2,d=.4,p=0.):q=T(d);add(t,nz(d,900,5200)*np.sin(np.pi*q/d)*(.5+.5*np.abs(np.sin(2*np.pi*9*q))),g,p)
def groan(t,d=.6,g=.12):q=T(d);add(t,nz(d,300,1500)*np.sin(np.pi*q/d)**1.2*(.7+.3*np.sin(2*np.pi*21*q)),g)
def click(t,g=.6,p=0.):add(t,snap(),g,p);add(t+.01,thud(),g*.7,p)
def buzz(t,d,g=.05,p=0.):q=T(d);add(t,bp(np.sign(np.sin(2*np.pi*100*q)),200,2600)*np.minimum(1,np.minimum(q,d-q)*40),g,p)
def creak(t,d=.5,g=.16,p=0.):
    """rope fibres tightening: a burst of tiny ticks that gets faster"""
    q=T(d);a=np.zeros(len(q));x=0.
    while x<d-.02:
        i=int(x*sr);n=int(.012*sr);s=rng.standard_normal(n)*np.exp(-np.arange(n)/sr*320);a[i:i+n]+=s[:len(a[i:i+n])]*(.5+.5*x/d);x+=lerp(.045,.014,x/d)*rng.uniform(.7,1.3)
    add(t,bp(a,350,3200),g*4,p);add(t,nz(d,250,1200)*np.sin(np.pi*q/d)**2,g*.7,p)
lerp=lambda a,b,k:a+(b-a)*k
def slash(t):
    for d in(0,.16):add(t+d,whoosh(.16,900,6000),.45);add(t+.06+d,snap(),.8)
def bub(a,b,r=8,g=.05):
    t=a
    while t<b:add(t,drop(260+240*rng.random()),g,rng.uniform(-.5,.5));t+=rng.uniform(.5,1.5)/r
def beat_(a,b,r=1.25,g=.4):
    for t in np.arange(a,b,1/r):add(t,thud(),g);add(t+.17,thud(),g*.6)
def flesh(t,d,g=.2):add(t,nz(d,120,900)*np.sin(np.pi*T(d)/d)**1.5,g)
# bedroom : he folds, the lamp swings and flickers
rustle(.02,.5,.4);add(.1,whoosh(.35,250,2600),.35);add(.42,thud(),1.0);creak(.4,.4,.12,-.2);groan(.5,.8,.2)
for t in(.14,.3,.5,.66):buzz(t,.06,.10);click(t,.16)
creak(1.2,.5,.06);rustle(1.7,.12,.4);groan(1.75,.45,.09)
add(c['bec']+.1,breath(.6),.14);add(c['bec']+.85,breath(.7,0),.12)
a=c['why'];creak(a+.45,.5,.22);[buzz(a+.5+i*.13,.06,.09) for i in range(4)];add(a+.95,thud(),.35)
a=c['pain'];beat_(a+.05,c['came'],1.3,.5);add(a+.5,rev(thud(),.6,.6),.8)
a=c['came'];add(a+.12,whoosh(.25,300,4000),.5);add(a+.25,rev(thud(),.7,.7),1.);groan(a+.3,.5,.2);rustle(a+.12,.3,.35);buzz(a+.2,.1,.1)
b=c['vom'];click(b+.03,.35);flesh(b+.12,.32,.5);add(b+.24,rev(nz(.22,250,1500)*np.exp(-T(.22)*14),.4,.5),.45);flesh(b+.5,.36,.45);add(b+.62,rev(nz(.2,250,1500)*np.exp(-T(.2)*14),.4,.5),.35);add(b+.25,thud(),.5)
creak(c['hang']+.2,.6,.07);creak(c['hang']+.95,.5,.06,.3);click(c['like']+.12,.45);creak(c['like']+.35,.6,.10,-.4);buzz(c['like']+.2,.9,.018,-.4)
bub(c['blood'],c['ton'],13,.07);beat_(c['blood']+.05,c['ton'],1.25,.5)
buzz(c['ton']+.05,1.4,.016);creak(c['ton']+.5,.6,.06)
for k,n in(('one',.62),('two',.56)):creak(c[k]+.02,n,.34);add(c[k]+.02,whoosh(n,200,2200),.35);add(c[k]+n,thud(),.85);[buzz(c[k]+i*.12,.05,.07,-.4) for i in range(1,5)]
flesh(c['veins']+.3,1.1,.34);creak(c['veins']+.5,.9,.10);click(c['inn']-.15,.4)
bub(c['inn'],c['cant'],14,.08);beat_(c['inn'],c['art']+.5,1.4,.55);bub(c['cant'],c['swell'],6,.05);creak(c['cant']+.1,.6,.08)
s=c['swell'];d=c['art']-s;add(s,nz(d,150,1300)*(T(d)/d)**1.6,.34);creak(s+.1,d-.15,.14)
r=c['art'];flesh(r+.15,.6,.45);creak(r+.15,.5,.26);add(r+.62,rev(thud(),.8,.8),1.1);cut(r+.86)
for i in range(3):buzz(r+.88+i*.05,.03,.10)
click(r+1.02,.8);add(r+1.03,rev(snap(),.5,.6),.4)
a=c['every']
for x,n in((.10,.45),(.62,.40),(1.08,.38)):creak(a+x,n,.34);add(a+x,whoosh(n,200,1900),.3);add(a+x+n,thud(),.55)
a=c['sits'];add(a+.1,whoosh(.45,200,2600),.42);creak(a+.1,.45,.16);click(a+.55,.5);b=c['side'];add(b,whoosh(.45,300,2600,0),.35);flesh(b+.05,.4,.3);add(b+.42,thud(),.7);creak(b+.5,.4,.08)
a=c['tor'];add(a+.1,rev(thud(),1.,.9),1.3);add(a+.28,whoosh(.3,300,3000),.3);click(a+.55,.5)
t=c['after'];i=0
while t<c['still']:click(t,.42 if i%2 else .30,.25 if i%2 else -.25);t+=.20 if t<c['dam'] else .29;i+=1
add(c['four']+.55,rev(thud(),.7,.7),.8);add(c['dam'],nz(1.0,90,500)*np.sin(np.pi*T(1.)),.35)
a=c['later'];add(a+.05,nz(1.1,90,520)*np.linspace(.3,1,int(1.1*sr)),.3);b=c['still'];add(b-.16,whoosh(.42,400,4200),.45);add(b-.12,hiss(.35),.10);click(b+.25,.5)
a=c['scan'];click(a+.02,.5);add(a+.05,servo(.5),.05)
t=c['can']
while t<c['queue']:add(t,nz(.09,300,2200)*np.hanning(int(.09*sr)),.24);add(t+.2,nz(.07,250,1600)*np.hanning(int(.07*sr)),.15);t+=.62
slash(c['flow']+.55)
t=c['queue'];g=.12
while t<c['call']-.05:click(t,.42,.3 if int(t*50)%2 else -.1);t+=g;g=max(.06,g*.96)
groan(c['queue']+.5,.5,.12);rustle(c['queue']+.2,.12)
a=c['call'];add(a-.02,whoosh(.25,400,3600),.5);click(a+.22,.6)
for t in np.arange(a+.15,c['thea']-.2,.4545):add(t,nz(.24,120,420)*(.5+.5*np.sign(np.sin(2*np.pi*32*T(.24)))),.55)
a=c['thea'];click(a+.10,1.);add(a+.1,rev(thud(),.6,.7),.6);b=c['unt'];add(b,whoosh(.62,300,2600,0),.5);creak(b,.6,.22);add(b+.42,shimmer(.3),.05);click(b+.45,.5,-.4);bub(b+.3,c['stitch'],16,.08)
def stitch(t,p=0.):click(t+.02,.32,p);rustle(t+.03,.16,.14,p);add(t+.18,snap(),.5,p)
for i in range(3):stitch(c['stitch']+.06+i*.27,.4);stitch(c['other']+.12+i*.22,-.4)
beat_(c['stitch'],c['because2'],1.2,.34)
creak(c['because2']+.1,.6,.09,-.4);creak(c['because2']+.14,.6,.09,.4);buzz(c['because2'],1.5,.014)
a=c['end'];buzz(a,1.4,.010);rustle(a+.25,.14,.5,.4);add(a+.3,breath(.6),.08);add(c['this']+.02,breath(.4),.10)
add(D-.3,whoosh(.3,700,4200),.22)
done('/home/claude/px/vid/twistedlamp/mix.wav',((c['pain'],c['came']),(c['hang'],c['ton']),(c['veins'],c['art']+.86),(c['sits'],c['later']),(c['stitch'],c['because2'])))
