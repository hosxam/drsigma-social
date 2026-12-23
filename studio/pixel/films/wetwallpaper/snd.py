import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/wetwallpaper')
import sndlib as L;L.load('wetwallpaper','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})
c=C;U=rng.uniform;_w=whoosh
def whoosh(d=.4,l=300,h=3500,up=1):return _w(d,l,max(h,1500),up)
import film as Fm
for k in Fm.CUT:cut(c[k])
def nz(d,l,h,a=30):t=T(d);return bp(rng.standard_normal(len(t)),l,h)*np.exp(-t*a)
def tick():return nz(.03,2400,8000,200)
def cloth(d=.9,l=250,h=2600):t=T(d);x=bp(rng.standard_normal(len(t)),l,h);return x*np.sin(np.pi*t/d)**1.4*(.55+.45*np.abs(np.sin(2*np.pi*(3.5+2*t)*t)))
def bub(f=520):t=T(.10);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*34)*np.minimum(1,t*500)
def bubs(a,b,r,g,lo=420,hi=900):
    for t in np.arange(a,b,1/r):add(t+U(0,.5/r),bub(U(lo,hi)),g,U(-.6,.6))
def peelx(d=1.2,g0=26,g1=60):
    """wet paper letting go: sticky crackle over a soft tear"""
    n=int(d*sr);o=np.zeros(n);t=T(d)
    x=0.
    while x<d-.03:
        i=int(x*sr);s=nz(.028,900,6200,U(110,240))*U(.4,1.);o[i:i+len(s)]+=s[:n-i];x+=U(.4,1.6)/(g0+(g1-g0)*x/d)
    return o+.35*bp(rng.standard_normal(n),500,3200)*np.sin(np.pi*t/d)
def drip(t,g=.3,p=0):add(t,drop(U(420,640)),g,p)
def zapx(t,g=.35):s=nz(.22,1600,9000,20);q=T(.22);add(t,s*(.4+.6*np.abs(np.sin(2*np.pi*63*q))),g,U(-.6,-.1));add(t,nz(.05,3000,11000,90),g*.8,-.3)
def crossed(a):add(a,whoosh(.16,900,6000),.45);add(a+.07,snap(),.85)
def clock(a,b,g=.22):
    for i,t in enumerate(np.arange(np.ceil(a*2)/2,b,.5)):add(t,nz(.03,1500 if i%2 else 2200,6000,190),g,.4);add(t,nz(.05,300,900,90),g*.5,.4)
# hook
add(.02,cloth(.5,200,2200),.95,-.4);add(.05,whoosh(.5,150,1500),.45,-.3);add(.34,thud(),.45,-.3);add(.6,cloth(1.6,160,1300),.40,-.2);clock(.3,c['hurt'])
add(c['hurt'],breath(1.),.10);w=c['wait'];add(w,snap(),.5,-.4);[add(w+.10+i*.05,tick(),.35) for i in range(5)];add(w+.14,snap(),.5,.4);add(w+.35,nz(.3,1200,5200,8),.22,.4)
add(c['why']+.4,whoosh(.85,160,1500),.34);add(c['why']+.1,rev(thud(),.7,.6),.35);add(c['began']-.35,whoosh(.4,300,2600),.25)
# sparks, specks
for i in range(3):
    t=c['spark']+i/3
    if t<c['then']-.05:zapx(t+.02,.5)
z=c['shower']-.25
for i in range(34):add(z+U(0,1.2),nz(.03,900,4200,150),U(.10,.30),U(-.8,.8))
add(z,whoosh(1.0,200,1800,0),.26)
# jelly
bubs(c['eye'],c['pulled'],3.5,.08,300,620);add(c['eye']+.1,whoosh(.9,140,900),.22);d=c['pulled']-c['age'];add(c['age']+.1,cloth(d,140,900),.42);add(c['age']+.2,peelx(d-.2,10,24),.16)
# tug, rip
r=c['rip'];add(c['pulled']+.05,peelx(r-c['pulled'],14,50),.30);[zapx(c['pulled']+.02+i/3,.28) for i in range(4)];zapx(r,.35)
add(r-.02,nz(.34,700,7000,11),.95);add(r,peelx(.42,60,40),.8);add(r,thud(),.75);add(r+.02,rev(snap(),.6,.6),.5);bubs(r+.3,c['film'],5,.08)
# inside the eye
add(c['film']+.05,rev(whoosh(1.1,160,1700),.9,.5),.36);[add(t,tick(),U(.05,.14),U(-.8,.8)) for t in np.arange(c['see']-.4,c['fluid']-.1,.05)]
bubs(c['fluid']+.1,c['peel'],11,.17,380,900);add(c['fluid'],bp(rng.standard_normal(int((c['peel']-c['fluid'])*sr)),300,1100)*np.sin(np.pi*T(c['peel']-c['fluid'])[:int((c['peel']-c['fluid'])*sr)]/(c['peel']-c['fluid'])),.16);add(c['behind']+.05,cloth(1.1,150,900),.32)
# peel and wallpaper
d=c['like']-c['peel'];add(c['peel']+.05,peelx(d,18,40),.42,-.2);add(c['peel'],cloth(d,200,1800),.35,-.2)
d=c['where']-c['like'];add(c['like'],peelx(d,34,70),.85,-.3);add(c['like']+.1,cloth(d,250,3000),.55,-.2);add(c['like']+.75,nz(.35,250,2400,9),.5,-.5);[drip(c['like']+.15+i*.23,.24,U(-.7,0)) for i in range(5)]
d=c['his']-c['where'];add(c['where']+.1,peelx(d,16,30),.32);add(c['stops'],nz(.4,120,700,10),.45);[add(c['stops']+.08*i,tick(),.3-.05*i) for i in range(5)];add(c['his']-.28,cloth(.55,200,2200),.95,-.3);add(c['his']+.13,thud(),.5,-.3)
# glasses
add(c['glas']+.02,whoosh(.3,400,3000),.3);add(c['glas']+.28,nz(.05,2200,8000,80),.55);add(c['glas']+.33,nz(.05,1800,7000,90),.35)
for d in(0,.16):crossed(c['glas']+.62+d)
d=c['now']-c['still'];add(c['still'],peelx(d,24,52),.55,-.2);add(c['still'],cloth(d,180,1600),.35)
# centre: a soft pulse
for t in np.arange(c['now']+.1,c['clear']-.2,.77):add(t,thud(),.22)
bubs(c['now'],c['read'],4,.07,300,600);add(c['read']+.05,nz(.35,900,5200,9),.40);add(c['read']+.2,nz(.2,1200,6000,16),.2);add(c['face']+.05,breath(1.1),.10)
i=c['iff'];add(i+.2,peelx(1.,30,80),.8);add(i+.72,thud(),.95);add(i+.74,rev(nz(.2,200,1500,18),.9,.7),.45);add(c['clear'],whoosh(.7,140,900,0),.42);add(c['clear']+.05,shimmer(.8),.05);add(c['clear']+.2,rev(thud(),1.,.8),.4)
# signs
for k in('so','fl2','cur'):add(c[k],whoosh(.2,400,3600),.34);add(c[k]+.15,snap(),.6)
[zapx(c['so']+.1+j/2.2,.35) for j in range(2)];[add(c['fl2']+.15+U(0,.5),nz(.03,900,4200,150),.22,U(-.6,.6)) for _ in range(12)];add(c['cur']+.1,cloth(.6,200,2000),.6,-.3)
add(c['spec']+.05,snap(),.55);add(c['spec']+.12,servo(.6),.05);add(c['spec']+.1,whoosh(.7,400,2200),.16)
t=c['today'];add(t,thud(),.6);crossed(t+.05);add(t+.12,nz(.28,1200,5200,8),.42)
for i in range(17):q=c['seal']+.02+(i+.3)/17*(c['settle']-c['seal']-.15);add(q,nz(.03,1800,8000,130),.42,-.2+.02*i);add(q,nz(.05,200,700,70),.2)
add(c['settle'],cloth(.9,160,1400),.55);bubs(c['settle'],c['settle']+.7,9,.12,300,600);add(c['settle']+.80,thud(),.6);add(c['settle']+.82,nz(.25,300,1800,14),.35)
add(c['pain'],breath(1.1),.12);clock(c['mon'],D-.1,.34);add(c['mon']+.4,whoosh(1.2,140,900),.26);add(c['mon']+.5,cloth(1.2,170,1500),.42,-.3);add(D-.42,shimmer(.35),.05)
done('/home/claude/px/vid/wetwallpaper/mix.wav',((c['eye'],c['pulled']),(c['fluid'],c['peel']),(c['now'],c['read']),(c['settle'],c['pain'])))
