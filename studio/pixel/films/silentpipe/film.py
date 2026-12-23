import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/silentpipe')
from scen import *
C,DUR=cues('silentpipe',dict(ran=('he ran',0,-.02),mon=('on monday',0,-.08),had=('he had',0,-.08),what=('what did',0,-.08),noth=('nothing',0,-.08),nor=('it didnt',0,-.04),back=('go back',0,-.10),into=('into the wall',0,-.06),smoke=('smoke and',0,-.08),press=('pressure have',0,0.),scr=('scratched',0,-.02),tiny=('tiny',0,-.10),slip=('slip',0,-.04),white=('white cells',0,-.08),eat=('they eat',0,-.06),stuff=('stuffed',0,-.03),stay=('and they stay',0,-.06),part=('particle by',0,-.10),lump=('a soft lump',0,-.04),bulge=('but the wall',0,-.06),thru=('so the blood',0,-.05),runs=('he runs',0,-.08),great=('he feels',0,-.05),
  mon2=('then on monday',0,-.08),cap=('the thin cap',0,-.04),tear=('tears',0,.02),treats=('the blood treats',0,.12),clot=('makes a clot',0,-.05),build=('years to build',0,-.42),block=('minutes',0,-.04),fine=('i feel fine',0,-.08),how=('thats how',0,-.05),until=('until the day',0,-.04),closes=('closes',0,0.),dont=('so dont',0,-.08),press2=('take his',0,-.08),chol=('his cholesterol',0,-.07),sug=('his sugar',0,-.07),smk=('does he',0,-.08),work=('work out',0,-.08),next=('next ten',0,-.05),treat=('and treat',0,-.07),sun=('next sunday',0,-.08),bef=('before the run',0,-.05),ask=('ask for',0,-.05)),tail=1.0)
c=C;SPEED=800.;LS=.74                                   # px/s of ground, seconds a stride
T0=c['mon']+.02;PER=T0/3.38;PH0=.72;NL=len(LEGS);phs=lambda t:(PH0+t/PER)%1;legi=lambda t:int(phs(t)*NL+1e-6)%NL
#                         # the stop
RS=DUR-.62*PER;RB_=RS-.26                                               # he sets off again
YOFF=352-(470-260)*LS
def _feet(d):
    a=d['im'].astype(int);k=d['m']&(a[...,0]>150)&(a[...,1]>90)&(a[...,2]<90);lab,n=cv2.connectedComponents(k.astype(np.uint8))[::-1] if 0 else cv2.connectedComponents(k.astype(np.uint8));o=[]
    for i in range(1,lab):
        ys,xs=np.nonzero(n==i)
        if len(xs)>900:o.append((float(xs.mean()),float(ys.max())+16))
    return o
FT={id(d):_feet(d) for d in LEGS+STOP}
def legs(im,d,x,mood=0):
    for a,b in FT[id(d)]:
        up=max(0,min(1,(462-b)/140.));floorsh(im,x+(a-310)*LS,344+(24 if b>474 else 0),62-30*up,8-3*up)
    man(im,d,x,YOFF,LS,mood)
STR=lambda t:min((phs(t)-p)%1 for p in(.36,.86))*PER          # seconds since a shoe hit the ground
def dust(im,q,x,y,n=20,seed=3,up=1.):
    if not 0<=q<.55:return
    r=np.random.default_rng(seed)
    for i in range(n):
        a=r.uniform(-3.0,-.2);s=r.uniform(40,190)*up;px,py=x+r.uniform(-24,24)+math.cos(a)*s*q,y+math.sin(a)*s*.5*q+260*q*q
        if py<y+12:cv2.circle(im,(int(px),int(py)),int(r.integers(1,4)*(1-q)+.6),[(250,232,210),(206,176,166),(255,250,240)][i%3],-1)
def runlegs(t,s,mood=0):
    im=corniche(t,s,mood);d=LEGS[legi(t)];legs(im,d,112,mood);q=STR(t);f=max(FT[id(d)] or [(400,470)],key=lambda a:a[1]);dust(im,q,112+(380-310)*LS-q*300,346+(22 if (phs(t)-.36)%1<.5 else 0),20,int(t/PER*2)+2,1.1)
    for j in range(9):
        r=np.random.default_rng(j);x=int((1-((t*r.uniform(2.4,4.)+r.random())%1))*400-60);y=int(r.uniform(300,480));cv2.line(im,(x,y),(x+int(r.uniform(20,60)),y),(255,246,226),1)
    return im
def years(t):
    K=[(c['back'],20),(c['into']-.05,0),(c['smoke'],0),(c['tiny'],1),(c['part'],3),(c['thru']+.4,19),(c['mon2'],20),(c['dont'],20),(c['press2']-.2,12),(DUR,12)];return float(np.interp(t,[a for a,_ in K],[b for _,b in K]))
def hud(v,t,feel=1,y=26):
    """year counter and how he feels"""
    box(v,14,y,112,38,(255,196,70));txt(v,(20,y+20),'YEAR',VT(32),(206,204,240),'lm');n=int(years(t)+1e-6);txt(v,(120,y+20),str(n),VT(32),(255,226,120),'rm')
    col=(60,214,150) if feel else (255,74,88);box(v,134,y,122,38,col);txt(v,(140,y+20),'FEELS',VT(32),(206,204,240),'lm');x,yy=236,y+19
    if feel:cv2.circle(v,(x,yy),12,(24,150,104),-1);cv2.circle(v,(x,yy),12,(150,250,200),1);cv2.line(v,(x-6,yy),(x-2,yy+5),(255,255,255),3);cv2.line(v,(x-2,yy+5),(x+6,yy-5),(255,255,255),3)
    else:
        f=int(t*7)%2;cv2.circle(v,(x,yy),12,(214,36,54) if f else (120,16,34),-1);cv2.circle(v,(x,yy),12,(255,170,170),1);cv2.line(v,(x-5,yy-5),(x+5,yy+5),(255,255,255),3);cv2.line(v,(x+5,yy-5),(x-5,yy+5),(255,255,255),3)
def rewind(v,t):
    """old film running backwards"""
    v=film(v);v=perf(v,-t)
    for i in range(3):y=int((t*900+i*170)%VH);v[y:y+3,24:-24]=np.clip(v[y:y+3,24:-24].astype(int)+60,0,255)
    for i in(0,1):x=112+i*24;P=np.array([(x+20,84),(x+20,116),(x,100)],np.int32);cv2.fillPoly(v,[P+2],(30,24,20));cv2.fillPoly(v,[P],(246,238,214))
    return v
# ------------------------------------------------ blood travel
_T=np.arange(0,DUR+2,.01)
def _spd(t):
    if t<c['clot']:return 92*(1+.35*math.sin(t*7.8))
    return 92*(1-ss(t,c['clot'],c['block']+.35))
_F=np.cumsum([_spd(x) for x in _T])*.01;TR=lambda t:float(np.interp(t,_T,_F))
# ------------------------------------------------ inside the wall
GAP=((118,186),(182,186));_r=np.random.default_rng(9)
PRT=[]                                                       # particles: start time, gap, resting place, size
for i in range(30):
    g=i%2;PRT.append((c['tiny']+.05+i*.062,g,(_r.uniform(46,254),_r.uniform(226,352)),(6,6,8)[i%3],_r.uniform(0,6.28)))
CELLS=[(c['white']-.05,0,(112,286),1),(c['white']+.30,1,(206,268),2),(c['white']+.62,1,(168,346),3),(c['stuff']-.1,0,(62,332),1),(c['stuff']+.2,1,(252,340),2)]
def cellpos(t,i):
    t0,g,p,s=CELLS[i];q=t-t0
    if q<0:return None
    gx,gy=GAP[g];gx+=1
    if q<.45:k=q/.45;return (lp(gx-150,gx-6,1-(1-k)**1.6),146+3*math.sin(q*20),1.,1.,0,q*7)
    if q<.80:k=(q-.45)/.35;e=math.sin(math.pi*k);return (gx+2*math.sin(k*9),lp(146,228,k),1-.52*e,1+.45*e,0,0)
    k=ss(q,.8,1.25);f=cl((t-max(c['eat'],t0+.95))/(c['stay']-c['eat'] if i<3 else .9));return (lp(gx,p[0],k)+1.6*math.sin(t*3+i),lp(228,p[1],k)+1.6*math.cos(t*2.4+i),1.,1.,f,0)
def micro(t):
    d=ss(t,c['press']-.1,c['scr']+.35) if t<c['tiny'] else 1.;kn=0.
    im=MIC[int(round(d*5))].copy()
    for j,(u,v,k,p) in enumerate(CEL[:15]):x=(u*1.3+t*150*(1-.3*abs(v)))%380-40;M.spr(im,cv2.resize(RB[0][int(k+t*4)%8],None,fx=1.7,fy=1.7,interpolation=0),x,74+v*52+3*math.sin(t*4+p))
    if t<c['tiny']+.3:smoke(im,t,.95*ss(t,c['smoke']-.05,c['smoke']+.2)*(1-ss(t,c['tiny'],c['tiny']+.3)))
    if c['press']-.05<t<c['tiny']:                    # pressure slams the lining, three beats
        for k in range(4):
            q=t-(c['press']+.02+k*.30)
            if 0<=q<.30:
                y=40+q*640;w=q/.3
                for o in(0,9):z=(np.abs(Y-(y-o+10*np.sin(X/40.)))<2.6-o*.12)&(Y<176);im[z]=(255,226,130) if o==0 else (240,130,90)
                if q>.17:kn=max(kn,1-(q-.17)/.13)
        if kn>0:
            f=np.where(Y>150,np.clip(1-(Y-170)/190,0,1)*9*kn,0).astype(np.float32);im=cv2.remap(im,X.astype(np.float32),(Y-f).astype(np.float32),0,borderMode=cv2.BORDER_REPLICATE)
        dust(im,t-c['scr'],150,176,22,7,.9)
    cp=[cellpos(t,i) for i in range(len(CELLS))]
    for t0,g,p,r,ph in PRT:
        q=t-t0
        gx,gy=GAP[g];gx+=1
        if q<.55:
            k=(q+.6)/1.15
            if k<0:continue
            P=(gx-190*(1-k)**1.1-6*(1-k),lp(120+30*math.sin(ph),166,k**2))
        elif q<.80:k=(q-.55)/.25;P=(gx,lp(166,214,k))
        else:k=ss(q,.8,1.6);P=(lp(gx,p[0],k)+1.8*math.sin(t*3+ph),lp(214,p[1],k)+1.8*math.cos(t*2.6+ph))
        x,y=P;gone=False                                 # eaten?
        if t>c['eat']-.1 and q>.9:
            for i,s in enumerate(cp):
                if s is None or t<CELLS[i][0]+1.0:continue
                D=math.hypot(p[0]-s[0],p[1]-s[1]);te=max(c['eat'],CELLS[i][0]+1.05)+D*.009
                if D<120 and t>te:
                    k=cl((t-te)/.28)
                    x,y=lp(x,s[0],k),lp(y,s[1],k);gone=k>=1;break
        if not gone and -10<x<W+10:M.spr(im,LDL[r],x,y)
    for i,s in enumerate(cp):
        if s is None:continue
        x,y,sx,sy,f,rot=s;a=WC[(CELLS[i][3],int(cl(f)*7))]
        if rot:A=cv2.getRotationMatrix2D((a.shape[1]/2,a.shape[0]/2),-math.degrees(rot)%360,1);a=cv2.warpAffine(a,A,(a.shape[1],a.shape[0]),flags=0)
        g=1+.03*math.sin(t*9+i)*(f>0)*(f<1);floorsh(im,x+4,y+7,a.shape[1]*.36*sx,a.shape[0]*.36*sy,.5) if y>220 else None
        M.spr(im,squash(a,sx*g,sy/g) if sx!=1 or g!=1 else a,x,y)
    return im,kn
# ------------------------------------------------ year by year
def grow(t):return float(np.interp(t,[c['into'],c['part'],c['part']+.35,c['lump'],c['bulge'],c['bulge']+.9,c['mon2']],[0,.0,.10,.42,.60,1.,1.]))
def inflow(im,t,a,b,g):
    """particles keep slipping in through the lining over the lump"""
    if not a<t<b:return
    for i in range(12):
        q=((t*.9+i/12)%1);e=PT['cap'];f=PT['core'];w=np.array([-.62,-.79]);o=(i%5-2)*17;x,y=lp(e[0]-34,lp(e[0],f[0],.30+.55*g),q)+w[0]*o,lp(e[1]+26,lp(e[1],f[1],.30+.55*g),q)+w[1]*o
        M.spr(im,LDL[4 if i%2 else 6],x,y)
def arrows(v,p,k,t):
    """the wall is pushed outwards"""
    for o in(-46,0,46):
        a=np.array(p(PT['core'][0]+18+o*.62-10,PT['core'][1]-14+o*.79),float);u=np.array([.79,-.62]);n=np.array([.62,.79]);L=30*k+4*math.sin(t*9);b=a+u*L
        if k<=0:continue
        P=np.array([a+n*4,b-u*12+n*4,b-u*12+n*10,b,b-u*12-n*10,b-u*12-n*4,a-n*4]).round().astype(np.int32);cv2.fillPoly(v,[P+2],(16,8,30));cv2.fillPoly(v,[P],(255,226,110));cv2.polylines(v,[P],True,(30,14,30),1)
def platelets(im,t):
    e=np.array(PT['cap'])+[-4,3]
    r=np.random.default_rng(4)
    for i in range(26):
        t0=c['tear']+.18+i*.055;q=t-t0
        if q<0:continue
        k=cl(q/.40);a=r.uniform(0,6.28);R=r.uniform(3,28);end=e+np.array([math.cos(a)*R*.7-8,math.sin(a)*R]);st=e+np.array([-70-50*r.random(),-120-60*r.random()]);k=k*k*(3-2*k);x,y=st*(1-k)+end*k
        if t<c['clot']+.75+i*.01:platelet(im,x,y,6.5,a+t*(3 if k<1 else 0),k)
def clotk(t):
    return float(np.interp(t,[c['clot'],c['clot']+.45,c['build'],c['block'],c['block']+.55],[-1,1.6,2.6,5.2,8.]))
def artscene(t):
    """from Monday morning to the shut channel"""
    q=t-c['tear'];k=clotk(t);st=ss(t,c['block'],c['block']+.45)
    if q<0:im=artery(t,TR(t),1.)
    elif t<c['clot']:im=artery(t,TR(t),1.,tear=min(2,int(q/.07)))
    else:im=artery(t,TR(t),1.,clot=int(cl(k,0,8)),stop=st)
    if q>0:platelets(im,t)
    if 0<=q<.5:
        r=np.random.default_rng(2);e=PT['cap']
        for i in range(24):
            a=r.uniform(1.6,4.4);s=r.uniform(60,230);x,y=e[0]+math.cos(a)*s*q,e[1]+math.sin(a)*s*q+60*q
            if i%3:M.spr(im,LDL[4],x,y)
            else:cv2.circle(im,(int(x),int(y)),2,(255,240,210),-1)
    return im
def smallwin(v,im,cx,cy,sz,x,y,r,col):
    r=int(r)
    if r<6:return
    x,y=int(x),int(y);x0,y0=int(cl(cx-sz/2,0,W-sz)),int(cl(cy-sz/2,0,H-sz));a=cv2.resize(im[y0:y0+sz,x0:x0+sz],(2*r,2*r),interpolation=0);D=np.hypot(XV-x,YV-y);s=np.hypot(XV-x-3,YV-y-4)<r+5;v[s]=(v[s]*.4).astype(np.uint8);v[D<r+5]=INK;v[D<r+3.4]=col;v[D<r+1]=INK;ys,xs=np.nonzero(D<r-.5);v[ys,xs]=a[np.clip(ys-y+r,0,2*r-1),np.clip(xs-x+r,0,2*r-1)]
KS=['press2','chol','sug','smk','work']
def tray4(v,t,y=44):
    for i,n in enumerate(ICO):
        a=c[KS[i]];on=t>=a+.05;icon(v,n,54+i*54,y,16+3*max(0,1-abs(t-a-.12)/.12),on,t>a+.42)
def risk(t):return float(np.interp(t,[c['work'],c['work']+.35,c['next']+.25,c['treat']+.05,c['treat']+.75],[.10,.34,.80,.80,.22]))
def frame(t):
    t=float(t)
    if t<T0:                                         # Sunday: shoes slap the corniche
        im=runlegs(t,SPEED*t);q=STR(t);v,p=view(im,*[a+b for a,b in zip(keys(t,[(0,(150,262,1.12)),(.5,(150,262,1.14)),(T0,(154,262,1.18))]),(0,2.4*math.exp(-q*16)*math.cos(q*60),0))]);cal(v,t-.10,'SUNDAY');LB(v,t,c['ran']-.02,T0-.05,'HE RAN','5 KILOMETRES',None,GRN)
    elif t<c['had']:                                 # Monday: the same shoes stop dead
        q=t-T0;s=SPEED*T0+SPEED*.12*(1-math.exp(-q/.10));im=corniche(t,s,1);d=STOP[min(7,int(q/.045))];legs(im,d,112,1);dust(im,q-.03,152,347,26,5,1.2);dx,dy=shake(q-.03,6);v,p=view(im,126+dx,262+dy,1.16+.05*q);cal(v,q-.02,'MONDAY',col=(70,84,120));LB(v,t,T0+.12,c['had']-.04,'ON MONDAY','',None)
    elif t<c['noth']:                                # hand on his chest; he stands
        a,b=c['had'],c['what'];im=corniche(t,SPEED*T0+334,1);d=PAIN[int(t*3.2)%4];man(im,d,150,268,1.,1);hx_,hy=150+d['pts']['heart'][0]-150+6,268+d['pts']['heart'][1]-260+4;g=np.hypot(X-hx_,Y-hy);pz=(t*1.9)%1;k=d['m'][np.clip(Y.astype(int)-8,0,519),X.astype(int)]&(g<18+66*pz)&(TL<.62*(1-pz)*np.clip(1-g/90,0,1)+.0);im[k]=np.clip(im[k]*.5+np.array([255,70,60])*.55,0,255);z=keys(t,[(a,(150,250,1.12)),(b,(150,238,1.20)),(b+.3,(158,176,1.62)),(c['noth'],(158,172,1.70))]);v,p=view(im,*z);cal(v,1.,'MONDAY',y=int(lp(26,-130,ss(t,b,b+.25))),col=(70,84,120))
        if t<b and int(t*7)%2:edge(v,(224,30,50))
        LB(v,t,a+.05,b-.05,'HE HAD A','HEART ATTACK');LB(v,t,b+.02,c['noth']-.05,'WHAT DID HIS BODY','FORGET TO SAY?',None,GOLD)
    elif t<c['back']:                                # look in: no message
        a,n=c['noth'],c['nor'];im,(hx_,hy)=glass(PAIN[int(t*3.2)%4],150,268,1.,t,big=.40);v,p=view(im,*keys(t,[(a,(158,180,1.60)),(a+.35,(150,236,1.16)),(c['back']-.15,(150,240,1.20)),(c['back'],(hx_,hy,2.6))]));LB(v,t,a+.03,n-.04,'NOTHING','',None);LB(v,t,n,c['back']-.06,"IT DIDN'T KNOW",'EITHER',None,GOLD)
    elif t<c['smoke']:                               # twenty years back, into one artery of the heart
        a,i_=c['back'],c['into'];sw=i_+.42
        if t<sw:
            im=CH.copy();heart(im,-t,'beat');sc=1+.02*math.sin(t*8);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(i_-.1,(150,250,1.20)),(sw,(140,262,4.2))]))
        else:v,p=view(artery(t,TR(t),0.),*keys(t,[(sw,(142,250,2.4)),(sw+.35,(150,250,1.12)),(c['smoke']-.12,(150,250,1.16)),(c['smoke'],(176,190,3.2))]))
        if t<i_-.02:v=rewind(v,t)
        hud(v,t);LB(v,t,a+.05,i_-.04,'GO BACK','20 YEARS',None,GOLD);LB(v,t,i_,c['smoke']-.06,'INTO THE WALL','OF ONE ARTERY',p(PT['cap'][0]+14,PT['cap'][1]-6) if t>sw+.36 else None)
    elif t<c['part']:                                # the lining, close
        im,kn=micro(t);s=c['smoke'];z=keys(t,[(s,(150,214,1.16)),(c['press'],(150,200,1.30)),(c['scr'],(150,192,1.62)),(c['tiny'],(150,192,1.70)),(c['tiny']+.35,(140,196,1.36)),(c['slip'],(150,214,1.62)),(c['white'],(150,250,1.40)),(c['white']+.4,(140,206,1.24)),(c['eat'],(150,262,1.40)),(c['stuff'],(150,292,1.74)),(c['stay'],(150,290,1.62)),(c['stay']+.5,(150,268,1.12)),(c['part'],(150,268,1.14))]);v,p=view(im,z[0]+1.6*kn*math.sin(t*61),z[1]+3*kn*math.cos(t*47),z[2]);hud(v,t)
        LB(v,t,s+.05,c['scr']-.04,'SMOKE AND','PRESSURE',None);LB(v,t,c['scr'],c['tiny']-.05,'SCRATCHED THE','LINING',p(150,180));LB(v,t,c['tiny']+.03,c['slip']-.04,'TINY CHOLESTEROL','PARTICLES',None,GOLD);LB(v,t,c['slip'],c['white']-.05,'SLIP','UNDERNEATH',None,GOLD);LB(v,t,c['white']+.03,c['eat']-.05,'WHITE CELLS','COME TO CLEAN UP',None,BLU);LB(v,t,c['eat'],c['stay']-.05,'THEY EAT UNTIL',"THEY'RE STUFFED",None,GOLD);LB(v,t,c['stay'],c['part']-.05,'AND THEY STAY','',None)
    elif t<c['runs']:                                # year after year
        g=grow(t);im=artery(t,TR(t),g);inflow(im,t,c['part'],c['thru'],g);b,h=c['bulge'],c['thru'];v,p=view(im,*keys(t,[(c['part'],(164,206,1.75)),(c['lump'],(170,206,1.50)),(b,(172,214,1.34)),(b+.5,(160,236,1.14)),(h,(158,240,1.12)),(h+.4,(114,264,1.18)),(c['runs'],(110,268,1.26))]))
        if b+.1<t<h+.05:arrows(v,p,ss(t,b+.1,b+.4)*(1-ss(t,h-.1,h+.05)),t)
        hud(v,t);LB(v,t,c['part']+.03,c['lump']-.04,'YEAR','AFTER YEAR',None,GOLD);LB(v,t,c['lump'],b-.04,'A SOFT LUMP','GROWS',p(PT['core'][0]-8,PT['core'][1]+4),GOLD);LB(v,t,b,h-.04,'THE WALL BULGES','OUTWARDS',None);LB(v,t,h,c['runs']-.05,'THE BLOOD STILL','GETS THROUGH',None,GRN)
    elif t<c['mon2']:                                # he runs, he feels great
        a,b=c['runs'],c['great']
        s=(t-a)*SPEED*.8;im=corniche(t,s)
        if t<b+.02:i=int((t-a)/PER*12+3)%12;floorsh(im,152,428,52,8);man(im,FULL[i],142,290,.80);v,p=view(im,*keys(t,[(a,(150,270,1.12)),(b,(150,262,1.20))]))
        else:im=corniche(t,254.);d=OK[int(t*3)%4];man(im,d,150,292,1.);v,p=view(im,*keys(t,[(b,(150,250,1.14)),(c['mon2'],(150,224,1.30))]))
        hud(v,t);LB(v,t,a+.04,b-.03,'HE RUNS','',None,GRN);LB(v,t,b+.02,c['mon2']-.05,'HE FEELS GREAT','',None,GRN)
    elif t<c['fine']:                                # Monday, inside
        q=t-c['tear'];im=artscene(t);dx,dy=shake(q,9);z=keys(t,[(c['mon2'],(150,250,1.12)),(c['cap']-.1,(150,250,1.16)),(c['cap']+.3,(146,224,1.80)),(c['tear'],(144,228,1.95)),(c['tear']+.5,(142,238,1.62)),(c['clot'],(136,246,1.52)),(c['build'],(136,252,1.36)),(c['build']+.4,(124,262,1.14)),(c['fine'],(118,262,1.22))]);v,p=view(im,z[0]+dx,z[1]+dy,z[2]);flash(v,q)
        if q>.1 and int(t*8)%2:edge(v,(224,30,50))
        if t<c['build']:hud(v,t,0 if q>0 else 1)
        else:
            for j,(t0,s,w,col,k) in enumerate(((c['build'],'20 YEARS',228,(255,196,70),ss(t,c['build']+.1,c['block']-.1)),(c['block'],'MINUTES',9,(255,64,80),ss(t,c['block']+.05,c['block']+.15)))):
                u=ss(t,t0,t0+.12)
                if u>0:
                    y=26+j*58;h=int(50*u);box(v,14,y,242,h,col)
                    if u>.9:txt(v,(21,y+14),s,VT(32),(246,241,226),'lm');v[y+30:y+43,21:249]=(34,38,78);v[y+30:y+43,21:21+max(1,int(w*k))]=col;v[y+30:y+32,21:21+max(1,int(w*k))]=tuple(min(255,x+60) for x in col)
        if t<c['cap']+.1:cal(v,t-c['mon2'],'MONDAY',x=146,y=76,col=(70,84,120))
        LB(v,t,c['mon2']+.06,c['cap']-.05,'THEN ON MONDAY','');LB(v,t,c['cap'],c['tear']-.05,'THE THIN CAP','OVER THE LUMP',p(PT['cap'][0]+3,PT['cap'][1]-2) if t>c['cap']+.3 else None);LB(v,t,c['tear'],c['treats']-.05,'TEARS','',None);LB(v,t,c['treats'],c['clot']-.04,'THE BLOOD TREATS','IT LIKE A CUT',None);LB(v,t,c['clot'],c['build']-.05,'AND MAKES A CLOT','');LB(v,t,c['build']+.05,c['block']-.04,'20 YEARS','TO BUILD',None,GOLD);LB(v,t,c['block'],c['fine']-.05,'MINUTES','TO BLOCK')
    elif t<c['dont']:                                # the tempting thought
        a,h,u=c['fine'],c['how'],c['until'];im=corniche(t,254.);d=OK[int(t*3)%4];man(im,d,150,274,1.);v,p=view(im,*keys(t,[(a,(150,226,1.24)),(c['dont'],(150,222,1.34))]))
        w=ss(t,h+.05,h+.25)
        if w>0:
            q=t-c['closes'];k=ss(t,c['closes']-.12,c['closes']+.22);wi=artery(t,t*92,1.) if q<-.12 else artery(t,(c['closes']-.12)*92,1.,clot=int(8*k),stop=ss(t,c['closes']-.05,c['closes']+.4));smallwin(v,wi,150,254,190,206+(2*math.sin(t*60) if 0<q<.3 else 0),84,52*w,(255,74,88) if q>0 else (90,230,170))
            if q>0 and int(t*8)%2:edge(v,(224,30,50))
        x=card(v,t-a,'I FEEL FINE,',"SO I'M FINE",282);cross(v,t-u-.02,*x);LB(v,t,u,c['dont']-.05,'UNTIL THE DAY','IT CLOSES')
    elif t<c['press2']:                              # wind it all back to before
        a,b=c['dont'],c['press2'];k=(t-a)/(b-a);u=1-k
        im=artery(t,-t*260,1.,clot=int(cl(8*(1-k/.35),0,8))) if k<.35 else artery(t,-t*260,1.,tear=int(2*(1-(k-.35)/.1))) if k<.45 else artery(t,-t*260,lp(1.,.5,ss(k,.45,.95)));v,p=view(im,*keys(t,[(a,(150,250,1.14)),(b,(160,232,1.34))]));v=rewind(v,t);LB(v,t,a+.05,b-.06,"DON'T WAIT",'FOR PAIN',None,GOLD)
    elif t<c['work']:                                # an ordinary clinic, four questions
        i=sum(t>=c[k] for k in KS[1:4]);a,b=c[KS[i]],c[KS[i+1]];q=t-a
        if i==0:
            im=CLIN.copy();d=SIT[int(t*3)%4];man(im,d,150,265,.74);m=d['pts']['mon'];mx,my=150+(m[0]-150)*.74,265+(m[1]-260)*.74;I,dr=ID_(im);dr.rectangle((mx-26,my-14,mx+22,my+14),fill=(16,40,50),outline=(80,94,130));im[:]=np.array(I);k=.5+.5*math.sin(t*16);n=int(7*ss(q,.1,.6))
            for j in range(7):x_=int(mx-22+j*6);im[int(my-8):int(my+9),x_:x_+4]=(120,240,170) if j<n else (34,72,78)
            cx,cy=d['pts']['cufR'];cx,cy=150+(cx-150)*.74,270+(cy-260)*.74
            for j in range(2):cv2.circle(im,(int(cx),int(cy)),int(16+((t*2+j*.5)%1)*26),(255,240,190),1)
            v,p=view(im,*keys(t,[(a,(150,250,1.22)),(b,(148,250,1.27))]))
        elif i==1:im=BLR.copy();btube(im,t,q);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(b,(150,246,1.26))]))
        elif i==2:im=BLR.copy();sugar(im,t,q);v,p=view(im,*keys(t,[(a,(150,246,1.14)),(b,(134,250,1.28))]))
        else:
            im=trayscene(BLR,3);k=ss(q,.08,.30);y=lp(190,246,k);cr=ss(q,.24,.40);ex,ey=handcig(im,150,y,lp(46,20,cr),1-ss(q,.28,.36),cr,0,t);sparks(im,ex,ey,q-.28);v,p=view(im,*keys(t,[(a,(150,240,1.12)),(b,(150,256,1.24))]))
        tray4(v,t)
        for j,(s1,s2) in enumerate((('HIS PRESSURE',''),('HIS CHOLESTEROL',''),('HIS SUGAR',''),('DOES HE SMOKE?',''))):LB(v,t,c[KS[j]]+.03,c[KS[j+1]]-.04,s1,s2,None,GRN)
    elif t<c['sun']:                                 # one dial
        a,n,r=c['work'],c['next'],c['treat'];val=risk(t);im=bgd('0a0a2c 14164a 22286e 363e92 5660b4',6,(150,200,120));N=int(lp(4,46,val));R_=np.random.default_rng(3)
        for i in range(46):
            x,y,f=R_.uniform(10,290),R_.uniform(20,500),R_.uniform(10,26)
            if i<N:M.spr(im,LDL[(4,6,8)[i%3]],(x+t*f)%300,y+4*math.sin(t*2+i))
        v,p=view(im,150,250,1.12);cy=240;dx,dy=shake(t-n-.2,3);riskdial(v,135+dx,cy+dy,112,val,t);box(v,42,264,186,38,(38,176,126) if val<.4 else (240,130,44) if val<.7 else (214,40,56));txt(v,(135,284),'10-YEAR RISK',VT(32),(246,241,226),'mm')
        for i,k in enumerate(ICO):
            q=ss(t,a+.06+i*.11,a+.34+i*.11);x,y=lp(54+i*54,135,q),lp(44,cy-30,q)-40*math.sin(math.pi*q)
            if q<1:icon(v,k,x,y,16-4*q,True)
        LB(v,t,a+.05,n-.04,'WORK OUT','HIS RISK',None);LB(v,t,n,r-.05,'FOR THE NEXT','10 YEARS',None);LB(v,t,r,c['sun']-.05,'AND TREAT THAT','',None,GRN)
    else:                                            # next Sunday
        a,b,k=c['sun'],c['bef'],c['ask'];s=-SPEED*(DUR-t) if t>RS else -SPEED*(DUR-RS)-60*(1-ss(t,RB_,RS))
        if t<RS:
            im=corniche(t,s);legs(im,STOP[7-int(7.9*ss(t,RB_,RS))],112+1.2*math.sin((t-a)*5)*(t<RB_));z=keys(t,[(a,(148,318,2.0)),(b-.1,(146,314,1.85)),(b+.3,(126,262,1.18)),(RB_,(126,262,1.16)),(RS,(150,262,1.14))])
        else:im=runlegs(t-DUR+PER*4,s);z=keys(t,[(RS,(150,262,1.14)),(DUR-.05,(150,262,1.12)),(DUR,(150,262,1.12))])
        v,p=view(im,*z)
        if t>b-.05 and t<DUR-.06:cal(v,t-b+.05,'SUNDAY',y=int(lp(26,-130,ss(t,DUR-.22,DUR-.06))))
        if t>=k-.02 and t<DUR-.08:
            for i,n in enumerate(ICO):
                q=ss(t,k+.02+i*.09,k+.16+i*.09)
                if q>.1:icon(v,n,32+i*0,48+i*46,16*q,True,t>k+.28+i*.09)
        LB(v,t,a+.05,b-.04,'NEXT SUNDAY','',None,GRN);LB(v,t,b,k-.04,'BEFORE THE RUN','',None,GRN);LB(v,t,k,DUR-.10,'ASK FOR','YOUR NUMBERS',None,GRN)
    return cuts(v,t,C,[T0,'had','noth','back',c['into']+.42,'smoke','part','runs','great','mon2','fine','dont','press2','chol','sug','smk','work','sun'])
if __name__=='__main__':main('silentpipe',frame,DUR,sys.argv)
