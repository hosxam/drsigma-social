"""He left the shipyard thirty years ago. The needles did not leave him."""
import sys;sys.path[:0]=['/home/claude/px/vid/shipyard','/home/claude/px']
from scen import *
import man as MN
os.chdir('/home/claude/px')
C,DUR=cues('shipyard',dict(why=('so why',0,-.06),back=('back then',0,-.08),wrap=('wrapped',0,-.10),dust=('that dust',0,-.10),made=('made of',0,-.04),some=('and some',0,-.10),way=('way down',0,-.12),where=('to where',0,-.10),meet=('air meets',0,-.05),cell=('a cleaning',0,-.10),tries=('tries to',0,-.05),swal=('swallow',0,-.05),cant=('it cant',0,-.06),long=('the needle',0,-.08),calls=('so it',0,-.08),help=('and help',0,-.06),scar=('scar tissue',0,-.06),years=('years later',0,-.10),still=('can still',0,-.05),lit1=('a little',0,-.04),lit2=('a little',1,-.12),drive=('he drives',0,-.10),lungs=('but his',0,-.08),never=('never left',0,.02),thin=('the thin',0,-.06),stiff=('turned stiff',0,-.05),oxy=('and oxygen',0,-.05),that=('thats',0,-.10),nomed=('no medicine',0,-.08),stop=('he can',0,-.10),smoke=('smoke and',0,-.10),mult=('multiply',0,-.05),fluid=('and fluid',0,-.10),rule=('rule out',0,-.06),dont=('so dont',0,-.10),what=('what do',0,-.05),ask=('ask for',0,-.08),every=('every job',0,-.04),ever=('hes ever',0,-.05),count=('he counts',0,-.10),fing=('fingers',0,-.05),there=('and there',0,-.06),yard=('the shipyard',2,-.05)),tail=1.05)
c=C;END=DUR-.62
def lb(v,t,a,b,s1,s2='',ptr=None,acc=RST,y=366):LB(v,t,a+.03,b-.04,s1,s2,ptr,acc,y)
def yr(t):return keys(t,[(c['scar'],(0,)),(c['years'],(1,)),(c['lit2']+.5,(30,)),(99,(30,))])[0]
def wt(t):return keys(t,[(c['scar']-.1,(0,)),(c['scar']+.5,(.16,)),(c['years'],(.18,)),(c['still']+.2,(.36,)),(c['lit1'],(.40,)),(c['lit1']+.6,(.68,)),(c['lit2'],(.70,)),(c['lit2']+.6,(1.,)),(99,(1.,))])[0]
PIPE=ld('pipe');FACE=MN.Man('bust');DRV=ld('drive');PRP=ld('props');HND=ld('hand')
# ---- below deck, thirty years ago
def _below():
    v=.30+.07*noise(H,W,18,81)+.03*noise(H,W,1.1,82);im=ramp(np.clip(v,0,.99),hx('060e14 0c1a22 142a34 203c48 30505c 446670'),.9).astype(np.uint8)
    for x in(26,120,214,290):
        k=np.abs(X_-x-18*np.sin(Y_/170.))<9;u=(X_-x-18*np.sin(Y_/170.))/9;im[k]=ramp(np.clip(.52-.30*u,0,.99),HULLP,.85).astype(np.uint8)[k];e=np.abs(np.abs(u)-1)<.12;im[e]=INK
        for y in range(8,H,26):cv2.circle(im,(int(x+18*math.sin(y/170.)),y),3,(40,14,8),-1);im[y-1,min(W-1,int(x+18*math.sin(y/170.))-1)]=(240,180,130)
    k=np.hypot(X_-52,Y_-66);im[k<34]=(255,240,204);im[(k>=34)&(k<44)]=(150,96,44);im[(np.abs(k-34)<1.4)|(np.abs(k-44)<1.4)]=INK;return im
BEL=_below();_a=np.arctan2(Y_-60,X_-46);_dd=np.hypot(X_-46,Y_-60);BEAM=np.clip(1-np.abs(_a-.92)/.30,0,1)*np.clip(1.15-_dd/520,0,1)*(_dd>30)
_q=np.random.default_rng(3);DS=_q.uniform(0,1,(260,5));ND=_q.uniform(0,1,(110,8))
def dust(im,t,g=1.):
    for a,b,s,p,q in DS:
        x=(a*340+t*(8+16*s))%340-20;y=(b*560+t*(10+20*p)+6*math.sin(t*1.3+q*9))%560-20;xi,yi=int(x),int(y)
        if 0<=xi<W-2 and 0<=yi<H-1 and BEAM[yi,xi]>.10+.4*q*(1-g*.4):
            l=1+int(3*s*q);im[yi,xi:xi+l]=(240,248,250) if math.sin(t*5+q*20)>-.4 else (170,196,206)
            if s>.75:im[yi+1,xi:xi+l]=(190,212,220)
def below(t):
    a=c['back'];im=BEL.copy();k=BEAM*.55>BW;u=(t-c['wrap'])/.40;i=int(cl(u,0,5)) if u<5 else 5;s=PIPE[i];im[s['m']]=s['im'][s['m']];im[k]=cl8(im[k]*.72+np.array([255,232,184])*.27);dust(im,t);return im
_md=ramp(np.clip(.26+.55*np.clip(1-np.abs((X_-Y_*.62+30)/150),0,1)+.03*noise(H,W,14,91),0,.99),hx('0a1a22 14303a 224a54 366a72 5a9090 8cb4aa c4d2b8 eee6c6'),.95).astype(np.uint8)
def needles(t):
    a=c['made'];im=_md.copy();q=t-c['dust'];o=np.argsort(ND[:,3])
    for i in o:
        x0,y0,p,z,s1,s2,s3,l=ND[i];sc=lp(.30,1.7,z**1.7)*lp(.35,1.,ss(t,c['dust'],a+.25));x=(x0*380+q*(14+40*z)*(1 if s1>.3 else -1))%380-40;y=(y0*620+q*(20+46*z))%620-50;th=s2*6.28+q*(.5+1.2*s3)*(1 if s1>.5 else -1);L=(50+80*l)*sc*(.45+.55*abs(math.cos(q*(.6+s3)+p*6)));needle(im,x,y,th,L,1+2.6*sc)
    return im
TR=OR['tra'];PTH=[(TR[0][0],TR[0][1]-30+20),(TR[1][0],TR[1][1]+20),(150,208),(178,238),(214,268),(232,300)]
def dive(t):
    a=c['some'];q=ss(t,a+.05,c['way']+.05);im=PLT.copy();im=cl8(im*.62);lungs(im,t,0,tree=.72,br=.02);p=bez(PTH,60);i=int(q*59);x,y=p[i];d=p[min(59,i+2)]-p[max(0,i-2)];an=math.atan2(d[1],d[0])
    for j in range(1,14):
        k=max(0,i-j*2);cv2.circle(im,(int(p[k][0]),int(p[k][1])),1,(255,216,120),-1)
    for j,o in enumerate((0,5,-6)):needle(im,x+o*math.sin(an)-j*9*math.cos(an),y-o*math.cos(an)-j*9*math.sin(an),an+.1*math.sin(t*9+j),24-3*j,3)
    return im,x,y
NX,NY=150,160
def land(t):
    a=c['where'];im,_=wall(t,0,.25);
    for j,(x,an,d,L) in enumerate(((82,1.15,.30,70),(222,1.95,.44,76),(150,1.45,.16,96),(40,1.7,.6,56),(268,1.2,.55,60))):
        u=cl((t-a-d+.25)/.25);y=lp(-60,YS[x]-L*.22,u**1.5);w=.05*math.sin((t-a-d)*40)*math.exp(-max(0,t-a-d)*8) if u>=1 else 0;needle(im,x,y,an+w,L,3)
    return im
def cellscene(t):
    a=c['cell'];im,Tt=wall(t,wt(t),.25 if t<c['calls'] else None);an=-.05+.03*math.sin(t*1.7);x=keys(t,[(a,(-70,)),(c['cell']+.95,(NX-46,)),(c['tries'],(NX-30,)),(c['swal']+.3,(NX,)),(99,(NX,))])[0];i=keys(t,[(a,(0,)),(c['tries'],(0,)),(c['swal']+.45,(9,)),(99,(9,))])[0]
    if t>c['swal']+.45:i=9+2+2*math.sin((t-c['swal'])*7)
    st=1.6*math.sin(t*38) if c['cant']<t<c['long'] else 0;ny=NY+2*math.sin(t*2);needle(im,NX,ny,an,258,5);g=.35*max(0,math.sin((t-c['calls'])*5)) if c['calls']<t<c['help']+.2 else 0;m=mac(im,x+st,ny+2-(8 if i<3 else 0)*0,i,-3+2*math.sin(t*3),1.0,g)
    n2=im.copy();needle(n2,NX,ny,an,258,5);k=m&(BW<.42)&(np.abs(X_-NX)<128);im[k]=n2[k];e=np.zeros((H,W),bool);e[:]=np.abs(X_-x-st)>96;k=e&~m;im[k]=n2[k]
    if t>c['calls']:
        for j in range(3):
            q=t-c['calls']-.05-j*.22
            if 0<q<.9:
                R=int(60+190*q);cv2.ellipse(im,(NX,int(ny)),(R,int(R*.62)),0,0,360,INK,4);cv2.ellipse(im,(NX,int(ny)),(R,int(R*.62)),0,0,360,(255,214,110),2)
    if t>c['calls']+.35:
        q=ss(t,c['calls']+.35,c['scar']);yy=lambda x:YS[int(cl(x,0,W-1))]+22+wt(t)*30
        for x0,x1,r,p in((-60,74,.10,0),(360,226,-.12,1),(-120,150,.02,2)):x=lp(x0,x1,q)+3*math.sin(t*2.4+p);fibro(im,x,yy(x)+(p==2)*10-(2 if p else 0),r+.08*math.sin(t*5+p),t+p,.95)
    return im
def grow(t):
    w=wt(t);im,Tt=wall(t,w,None);
    for j,(x,an,L) in enumerate(((150,1.02,104),(70,1.75,64),(238,1.3,72))):needle(im,x+.6*math.sin(t*1.5+j),YS[x]+20+j*2+12*w,an,L,5 if j==0 else 3)
    mv=ss((t*1.)%1.2,0,1.2)
    for x0,p,d in((60,0,1),(215,1.7,-1),(130,3.1,1)):
        x=x0+22*math.sin(t*1.6+p)*d;fibro(im,x,YS[int(cl(x,0,W-1))]+18+max(6,Tt-24)*(.25+.3*(p%2)),.1*math.sin(t*3+p),t+p,.85)
    return im
SHD=ramp(np.clip(1.02-Y_/520+.03*noise(H,W,(5,40),2),0,.99),hx('f8c890 f0b088 c8a090 86949c 4c7888 285868 143848 0a2434')[::-1],.95).astype(np.uint8)
crane(SHD,96,400,1.7,(20,40,54),(10,26,38));crane(SHD,230,400,1.35,(24,48,62),(14,32,44),-1)
def port(t,scar=1.,red=0.):
    im=PLT.copy();b=SHD.copy();k=Y_>352+2*np.sin(X_/9+t*3);b[k]=ramp(np.clip(.35+.12*np.sin(X_/11+Y_/3+t*3),0,.99),hx('081c28 103444 205464 4a8488'),.9).astype(np.uint8)[k];g=LM&(BW<2);l=b.copy();lungs(l,t,scar,br=.022);s=.66;A=np.float32([[s,0,150-150*s],[0,s,232-236*s]]);m=cv2.warpAffine(LM.astype(np.uint8),A,(W,H),flags=0)>0;l=cv2.warpAffine(l,A,(W,H),flags=0);b[m]=l[m];porthole(im,150,232,116,b,t);return im
def drive(t):
    a=c['drive'];q=t-a;im=QU.copy();paste(im,HU,HUM,-330+250*q,-6);y0=392;ground(im,y0-6,-q*300);s=DRV[1 if .55<q<.68 else 0];x=lp(-120,-176,ss(t,a,c['lungs']));y=int(202+1.2*math.sin(t*17));k=(np.abs(Y_-(y0+8))<10)&(X_>x+60)&(X_<x+560)&(BW<.6);im[k]=cl8(im[k]*.4);paste(im,s['im'],s['m'],x,y)
    w,k=sign(np.zeros((300,600,3)),s['sgn']);paste(im,w,k,x,y)
    for wx,wy,_ in s['wh']:
        X0,Y0=int(wx+x),int(wy+y);cv2.circle(im,(X0,Y0),19,(150,160,176),-1);cv2.circle(im,(X0,Y0),19,INK,1)
        for j in range(5):an=-q*16+j*1.257;cv2.circle(im,(int(X0+11*math.cos(an)),int(Y0+11*math.sin(an))),4,(34,36,48),-1)
        cv2.circle(im,(X0,Y0),4,(220,226,232),-1)
    for j in range(5):
        yy=int(424+j*18);xx=int((j*97+q*620)%420)-60;cv2.line(im,(xx,yy),(xx+46,yy),(214,216,206),1)
    return im
def face(t):
    im=QU.copy();paste(im,HU,HUM,-150,-40);im=cl8(im*.92);q=t-c['why'];br=.5-.5*math.cos(q*2*math.pi/.86);fr=FACE.draw(mouth=.15+.75*br,brow=(.35*br,.35*br),worry=.7,open=((.1 if .95<q<1.06 else .95),)*2,gaze=(-1.,0));y=300-5*br;m=FACE.m;o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0);paste(im,np.zeros_like(fr)+np.array(INK,np.uint8),o,150-190,y-300+10);paste(im,fr,m,150-190,y-300+10);return im,br
def view2(im,cx,cy,z):
    A=np.float32([[z,0,VW/2-cx*z],[0,z,VH/2-cy*z]]);return cv2.warpAffine(im,A,(VW,VH),flags=0,borderMode=cv2.BORDER_REPLICATE),lambda x,y:(int(x*z+VW/2-cx*z),int(y*z+VH/2-cy*z))
def _dusty():
    p=PRP['peg'];im=p['im'].copy();k=(p['pn']=='helm')|(p['pn']=='helm');n=noise(520,860,2.2,5)+.6*noise(520,860,.8,6);A=p['A'];d=k&(n*.35+.42*(p['v']>.55)>TB(520,860)*.9+.1);im[d]=cl8(im[d]*.35+np.array([206,216,222])*.62);return im
PEG=_dusty()
_pr=np.random.default_rng(7).uniform(0,1,(40,4))
def smokeicon(v,x,y,k):
    if k<=0:return
    y=int(lp(-60,y,k))
    if y<26:return
    v[y-22:y+26,x-46:x+50]=(8,8,14);v[y-24:y+24,x-48:x+48]=INK;v[y-22:y+22,x-46:x+46]=ramp(.5-.2*np.linspace(-1,1,44)[:,None]+.0*np.zeros((1,92)),hx('223642 304a58 42606e 587a86'),.8)
def frame(t):
    t=float(t)
    if t<c['why'] or t>=END:                                                  # the door slams; he cannot catch his breath
        T=t if t<END else 0.;car=0 if T<.07 else 1 if T<.12 else 2 if T<.17 else 3;q=T-.17;mn=0 if T<.42 else 1 if (T-.42)%.9<.45 else 2;im=street(T,car,mn,ss(T,.25,1.25));sx,sy=shake(q,7);v,p=view(im,*[a+b for a,b in zip(keys(T,[(0,(128,250,1.12)),(.5,(130,248,1.14)),(c['why'],(152,216,1.32))]),(sx,sy,0))])
        if t<END:lb(v,t,.10,c['why'],'HE LEFT THE JOB','30 YEARS AGO',None,AMB)
    elif t<c['back']:                                                        # why today
        im,br=face(t);v,p=view(im,*keys(t,[(c['why'],(150,250,1.14)),(c['back'],(150,226,1.36))]));lb(v,t,c['why'],c['back'],"WHY CAN'T HE",'BREATHE TODAY?')
    elif t<c['dust']:                                                        # below deck
        a=c['back'];im=below(t);v,p=view(im,*keys(t,[(a,(136,250,1.12)),(c['wrap'],(140,250,1.16)),(c['dust'],(150,256,1.28))]));n=int(lp(0,30,cl((t-a-.05)/.55)));u=ss(t,a,a+.12)*(1-ss(t,c['wrap']+.15,c['wrap']+.3))
        if u>0:
            y=int(lp(-60,36,u));v[max(0,y+4):y+48,30:VW-22]=(8,8,14);v[max(0,y-2):y+44,24:VW-24]=INK;v[max(0,y):y+42,26:VW-26]=(34,54,66)
            if y>0:txt(v,(VW//2,y+21),f'{n} YEARS AGO',VT(48),(255,206,96),'mm')
        lb(v,t,c['wrap'],c['dust'],'HE WRAPPED PIPES','IN ASBESTOS',None,STL)
    elif t<c['some']:                                                        # the dust is needles
        v,p=view(needles(t),*keys(t,[(c['dust'],(150,250,1.12)),(c['some'],(150,262,1.45))]));lb(v,t,c['dust'],c['made'],'THAT DUST','',None,STL);lb(v,t,c['made'],c['some'],'MADE OF','TINY NEEDLES',None,STL)
    elif t<c['way']+.1:
        im,x,y=dive(t);v,p=view(im,*keys(t,[(c['some'],(150,190,1.14)),(c['way']+.1,(190,262,1.9))]));lb(v,t,c['some'],c['where'],'SOME WENT','ALL THE WAY DOWN',None,STL)
    elif t<c['where']:
        a=c['way']+.1;q=(t-a)/(c['where']-a+.05);im=tunnel(t,q);
        for j,(ox,oy,L) in enumerate(((0,10,92),(-52,46,60),(48,-40,48))):needle(im,150+ox*(1-.4*q)+4*math.sin(t*9+j),236+oy*(1-.4*q),-1.1+.5*j+.8*q,L*(1-.35*q),6-j)
        v,p=view(im,150,250,lp(1.12,1.5,q));lb(v,t,c['some'],c['where'],'SOME WENT','ALL THE WAY DOWN',None,STL)
    elif t<c['cell']:
        im=land(t);v,p=view(im,*keys(t,[(c['where'],(150,250,1.12)),(c['cell'],(150,238,1.34))]));score(v,t,0,0,c['where']+.1);lb(v,t,c['where'],c['cell'],'WHERE AIR','MEETS BLOOD',p(196,int(YS[196])+20) if t>c['where']+.3 else None,STL)
    elif t<c['years']:
        im=cellscene(t);v,p=view(im,*keys(t,[(c['cell'],(140,240,1.12)),(c['tries'],(150,222,1.24)),(c['cant'],(150,218,1.32)),(c['long']+.6,(150,226,1.12)),(c['help'],(150,248,1.12)),(c['years'],(150,250,1.30))]));score(v,t,yr(t),wt(t))
        lb(v,t,c['cell'],c['tries'],'A CLEANING CELL','FINDS ONE',None,(130,96,200));lb(v,t,c['tries'],c['cant'],'IT TRIES TO','SWALLOW IT',None,(130,96,200));lb(v,t,c['cant'],c['long'],"IT CAN'T",'');lb(v,t,c['long'],c['calls'],'THE NEEDLE','IS TOO LONG');lb(v,t,c['calls'],c['help'],'IT CALLS','FOR HELP',None,AMB);lb(v,t,c['help'],c['years'],'HELP BRINGS','SCAR TISSUE',p(110,int(YS[110])+22) if t>c['scar']+.2 else None,TEA)
    elif t<c['drive']:
        im=grow(t);v,p=view(im,*keys(t,[(c['years'],(150,252,1.16)),(c['still'],(150,248,1.40)),(c['lit1'],(150,252,1.30)),(c['drive'],(150,256,1.13))]));score(v,t,yr(t),wt(t));lb(v,t,c['years'],c['lit1'],'YEARS LATER','STILL THERE',p(150,int(YS[150])+20+12*wt(t)) if t>c['still']-.1 else None,STL);lb(v,t,c['lit1'],c['lit2'],'A LITTLE','MORE SCAR',None,AMB);lb(v,t,c['lit2'],c['drive'],'AND A LITTLE','MORE')
    elif t<c['lungs']:
        v,p=view(drive(t),*keys(t,[(c['drive'],(150,268,1.12)),(c['lungs'],(140,262,1.26))]));lb(v,t,c['drive'],c['lungs'],'HE DRIVES','A TAXI NOW',None,AMB)
    elif t<c['thin']:
        v,p=view(port(t),*keys(t,[(c['lungs'],(150,246,1.12)),(c['thin'],(150,240,1.20))]));k=c['never']+.14;lb(v,t,c['lungs'],k,'HIS LUNGS','NEVER LEFT')
        if t>k:bx=card(v,t-k,'HE LEFT, SO',"HE'S SAFE",364);cross(v,t-k-.36,*bx)
    elif t<c['that']:
        im,_=wall(t,1.,2.6);needle(im,150,YS[150]+34,1.02,104,5);sx=0;v,p=view(im,*keys(t,[(c['thin'],(150,262,1.12)),(c['stiff']+.2,(150,268,1.32)),(c['oxy'],(140,248,1.22)),(c['that'],(150,252,1.38))]));score(v,t,30,1.);lb(v,t,c['thin'],c['oxy'],'THE THIN WALLS','TURNED STIFF',None,AMB);lb(v,t,c['oxy'],c['that'],'OXYGEN','STRUGGLES THROUGH',None,(60,150,220))
    elif t<c['stop']:
        im=cl8(PLT*.75);lungs(im,t,1.,br=.010);a=c['nomed']
        if t>a:
            for j in range(6):
                q=t-a-.10-j*.17
                if q>0:
                    x0=(66,226,96,250,60,214)[j];yh=(250,262,286,292,300,240)[j];tf=.26
                    if q<tf:x,y=x0,lp(-40,yh,(q/tf)**1.6)
                    else:u=q-tf;x=x0+(70 if x0>150 else -70)*u*1.5;y=yh-210*u+620*u*u
                    A=cv2.boxPoints(((x,y),(26,13),40*q*8+j*40)).astype(np.int32);an=math.radians(40*q*8+j*40);dx,dy=10*math.cos(an),10*math.sin(an);P0,P1=(int(x-dx),int(y-dy)),(int(x+dx),int(y+dy));cv2.line(im,P0,P1,INK,17);cv2.line(im,(int(x),int(y)),P1,(246,240,226),13);cv2.line(im,P0,(int(x),int(y)),(76,150,200),13);cv2.line(im,(P0[0]-1,P0[1]-3),(P1[0]-1,P1[1]-3),(255,255,255),2)
        v,p=view(im,*keys(t,[(c['that'],(150,240,1.105)),(a,(150,246,1.13)),(c['stop'],(150,254,1.16))]));score(v,t,30,1.);q=t-c['that']
        if .25<q<a-c['that']:
            for x,y in((62,300),(240,300)):X0,Y0=p(x,y);R=int(lp(80,40,ss(q,.25,.45))+2*math.sin(t*8));cv2.ellipse(v,(X0,Y0),(int(R*.8),R),0,0,360,INK,5);cv2.ellipse(v,(X0,Y0),(int(R*.8),R),0,0,360,(255,206,96),2)
        lb(v,t,c['that'],a,"THAT'S",'ASBESTOSIS');lb(v,t,a,c['stop'],'NO MEDICINE','TAKES IT AWAY',None,STL)
    elif t<c['smoke']:
        s=PRP['ash'];im=s['im'].copy();im[~s['m']]=(40,70,80);x0,y0=PRP['tip'];fa=1-ss(t,c['stop']+.1,c['stop']+.75)
        for j in range(60):
            u=j/60;y=y0-6-200*u;x=x0+(4+22*u)*math.sin(u*7-t*4)+8*u;r=2+7*u
            if (1-u*.7)*fa>.12:k=(np.hypot(X_-x,Y_-y)<r)&(BW<.40*fa*(1-u*.7));im[k]=cl8(im[k]*.5+np.array([210,220,226])*.5)
        v,p=view(im,*keys(t,[(c['stop'],(150,240,1.12)),(c['smoke'],(150,250,1.32))]));a,b=p(56,196),p(226,300);cross(v,t-c['stop']-.42,a[0],a[1],b[0]-a[0],b[1]-a[1]);lb(v,t,c['stop'],c['smoke'],'HE CAN','STOP SMOKING',None,TEA)
    elif t<c['fluid']:
        a=c['smoke'];m=c['mult'];im=cl8(PLT*.7);rd=.12*ss(t,a+.2,a+.5)+.42*ss(t,m,m+.45);lungs(im,t,1.,br=.012,red=rd)
        for j,(p0,p1,p2,p3) in enumerate(_pr):
            u=((t-a)*.9+p0)%1;
            if j%2:x=lp(20,96+40*p1,u);y=lp(70,250+60*p2,u);r=3+6*p3;k=(np.hypot(X_-x,Y_-y)<r)&(BW<.34);im[k]=cl8(im[k]*.6+np.array([200,206,214])*.4)
            else:needle(im,lp(282,176+40*p1,u),lp(70,250+60*p2,u),2.2+.4*math.sin(t*3+j),18+10*p3,2)
        v,p=view(im,*keys(t,[(a,(150,226,1.12)),(c['fluid'],(150,236,1.20))]));k1,k2,k3=ss(t,a,a+.14),ss(t,a+.38,a+.52),ss(t,m,m+.12);smokeicon(v,64,52,k1);smokeicon(v,206,52,k2)
        if k1>.95:cv2.line(v,(32,56),(92,48),INK,15);cv2.line(v,(34,56),(72,51),(240,238,232),11);cv2.line(v,(74,50),(90,48),(226,160,80),11);cv2.line(v,(34,53),(70,48),(255,255,255),2)
        if k2>.95:
            for o in(-8,0,8):needle(v,206,52+o,-.18+.02*o,74,3,split=False)
        if k3>0:
            R=int(lp(40,15,k3))
            for th,cc in((13,INK),(8,(240,70,60)),(2,(255,180,150))):cv2.line(v,(135-R,52-R),(135+R,52+R),cc,th);cv2.line(v,(135+R,52-R),(135-R,52+R),cc,th)
        lb(v,t,a,m,'SMOKE AND','ASBESTOS',None,STL);lb(v,t,m,c['fluid'],'MULTIPLY THE','RISK OF CANCER')
    elif t<c['dont']:
        a=c['fluid'];f=ss(t,a+.15,a+1.15);im=xray(t,f);v,p=view(im,*keys(t,[(a,(150,220,1.12)),(c['rule'],(172,232,1.34)),(c['dont'],(186,240,1.5))]))
        if t>c['rule']:
            q=ss(t,c['rule'],c['rule']+.25);X0,Y0=p(lp(290,216,q),lp(150,264,q)+3*math.sin(t*3));cv2.line(v,(X0+36,Y0+36),(X0+74,Y0+74),INK,15);cv2.line(v,(X0+36,Y0+36),(X0+74,Y0+74),(176,70,40),9);cv2.circle(v,(X0,Y0),50,INK,9);cv2.circle(v,(X0,Y0),50,(228,170,76),5)
        lb(v,t,a,c['rule'],'FLUID AROUND','ONE LUNG',p(222,262) if t>a+.9 else None,STL);lb(v,t,c['rule'],c['dont'],'RULE OUT','CANCER FIRST')
    elif t<c['count']:
        Q=PRP['pt'];h=Q['cap'];r=Q['apron'];g=Q['helm'];im=PEG.copy()
        z=keys(t,[(c['dont'],(h[0]+10,h[1]+40,1.25)),(c['ask'],(h[0],h[1]+36,1.55)),(c['every'],(r[0],r[1]-20,1.10)),(c['every']+.35,(r[0],r[1]-10,1.14)),(c['ever']+.15,(g[0]-10,g[1]+30,1.35)),(c['count'],(g[0],g[1]+26,1.75))]);k=[(x,y) for x,y in((g[0],g[1]),)]
        for j,(p0,p1,p2,p3) in enumerate(_pr):
            u=(t*.45+p0)%1;x=g[0]+90*(p1-.5);y=g[1]+30+120*u;l=int(4+9*p2);an=p3*3+t
            if j<26:cv2.line(im,(int(x),int(y)),(int(x+l*math.cos(an)),int(y+l*math.sin(an))),(226,238,242),1)
        v,p=view2(im,*z)
        if t<c['ask']+.05:
            if t>c['what']-.02:bx=card(v,t-c['what']+.02,'WHAT DO','YOU DO?',342);cross(v,t-c['what']-.46,*bx)
            lb(v,t,c['dont'],c['what'],"DON'T ASK",'')
        else:lb(v,t,c['ask']+.05,c['ever'],'ASK FOR','EVERY JOB',None,TEA);lb(v,t,c['ever'],c['count'],"HE'S EVER HAD",'',None,TEA)
    else:
        a=c['count'];r=ss(t,c['there'],c['yard']+.35);im=QU.copy();paste(im,HU,HUM,-110,lp(430,-26,r));ground(im,452,0);f=[a+.12,a+.20,a+.62,a+.70,c['yard']-.10,c['yard']-.02];i=sum(t>x for x in f);d=HND[i];y=64+3*math.sin(t*3);o=cv2.dilate(d['m'].astype(np.uint8),np.ones((3,3)))>0;paste(im,np.zeros_like(d['im'])+np.array(INK,np.uint8),o,-8,y);paste(im,d['im'],d['m'],-8,y);v,p=view(im,*keys(t,[(a,(140,268,1.12)),(c['there'],(150,262,1.16)),(END,(156,250,1.24))]))
        def tag(s,q0,x,y,col):
            q=t-q0
            if q<=0:return
            w=14+13*len(s);hh=int(34*ss(q,0,.12));y=y+(34-hh)//2;v[y+3:y+hh+3,x+3:x+w+3]=(10,8,14);v[y-1:y+hh+1,x-1:x+w+1]=INK;v[y:y+hh,x:x+w]=CREAM[y:y+hh,x:x+w]
            if q>.1:txt(v,(x+w//2,y+16),s,VT(32),(22,18,30),'mm');v[y+29:y+31,x+6:x+w-6]=col
        x1,y1=p(*(d['tip'][2]+[-8,y]));tag('TAXI',a+.24,14,96,AMB);tag('SHOP',a+.74,100,44,TEA)
        if t<c['there']:lb(v,t,a+.2,c['there'],'HE COUNTS THEM','ON HIS FINGERS',None,STL)
        elif t>c['yard']:LB(v,t,c['yard'],END+.1,'THE SHIPYARD','',None,RST,366)
    KS=['why','back','dust','some','where','cell','years','drive','lungs','thin','that','stop','smoke','fluid','dont','count']
    return cuts(v,t,C,KS+[c['way']+.1,END])
if __name__=='__main__':main('shipyard',frame,DUR,sys.argv)
