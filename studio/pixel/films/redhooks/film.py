import sys;sys.path[:0]=['/home/claude/px/vid/redhooks','/home/claude/px']
from scen import *
C,DUR=cues('redhooks',dict(both=('from both',0,-.06),single=('a single',0,-.05),how=('so how',0,-.06),floor=('on the floor',0,-.05),much=('in this',0,0),that=('that letter',0,-.10),part=('the part',0,-.06),soft=('a healthy',0,-.10),fold=('it can fold',0,-.05),slip=('and slip',0,-.05),hers=('hers can',0,-.10),
 let=('but when',0,-.08),go=('go the wrong',0,0),wrong=('the wrong',0,-.10),stick=('sticks together',0,0),stiff=('stiff rods',0,-.05),bend=('the soft cell',0,-.10),hook=('a hook',0,0),one=('one hook',0,-.10),wall=('the wall',0,.10),nxt=('the next',0,-.06),first=('the first',0,.10),now=('now the',0,-.04),jam=('jammed',0,0),bone=('behind it',0,-.06),pain=('thats the pain',0,-.10),
 give=('give her',0,-.08),dil=('to dilute',0,-.04),nots=('not for',0,-.06),no=('it doesnt',0,-.05),strong=('she needs',0,-.12),within=('within the',0,-.08),ask=('then ask',0,-.08),but=('but check',0,-.08),spl=('sickle cell wears',0,-.08),inf=('so an',0,-.06),wild=('run wild',0,0),fev=('fever',1,-.08),chest=('chest',0,-.05),breath=('short of',0,-.05),arm=('or a weak',0,-.05),emer=('thats an',0,-.06),end=('one wrong',0,-.10),bel=('believe',0,-.08)),tail=1.0)
c=C;HOME,WRD,ARM=pk('home'),pk('ward'),pk('arm')
# ---------------- at home, a tape from each parent on either side
SKY=rp(.30+.0016*Y_+.05*nz(H,W,30,4),'1c2c5a 34508a 5a7eb4 8eaed0 c4d4dc f2e4c8')
def _bg(o):im=o['im'].copy();im[~o['m']]=SKY[~o['m']];return im
HM={k:_bg(o) for k,o in HOME.items() if k!='bone'}
_p=HM['cfl'][436:520,252:290];FLO=np.concatenate([_p,_p[:,::-1]]*4,1)[:,:W].copy()
for _x in range(-2,W,98):FLO[:,max(0,_x):_x+3]=(20,8,20)
CLS=lambda o:np.clip(o['f'].astype(float)*1.+o['s']*.75+o['r']*.0,0,255).astype(np.uint8)
WD={k:CLS(o) for k,o in WRD.items()}
def home(t):
    f=c['floor'];z=t-f
    if t<.16:k='st'
    elif t<.32:k='b0'
    elif t<f:k='b2' if (t*1.15)%1<.40 else 'be'
    elif z<.16:k='d0'
    elif z<.32:k='d1'
    else:k='f1' if (t*1.1)%1<.35 else 'fl'
    im=HM[k];s=shake(t-.24,5) if t<.8 else shake(z-.30,6) if .30<z<.8 else (0,0);dy=1.3*sin(t*5.2)
    v,p=vE(im,key(t,[(0,138),(f,136),(f+.4,126)])+(1.0*sin(t*31) if t>.3 else 0),key(t,[(0,220),(.5,228),(3.8,238),(f,250),(f+.4,300),(9,306)])+dy,key(t,[(0,1.10),(3.6,1.15),(f+.1,1.15),(f+.5,1.22),(7,1.27)]),s)
    q=p(92,400)
    if t>f+.35:glow(v,*q,30,.45+.25*sin(t*9),(255,70,50))
    sc=lambda a:-(1-ss(t,a,a+.24))*TH*1.6
    y0=176+int(2*sin(t*2.2));tape(v,6,t,.24,y0,sc(0));tape(v,VW-6-TW,t,c['both']+.34,y0,sc(0) if t<1 else 0)
    if t>c['both']:
        for x,n,a in((6+TW//2,'MUM',c['both']+.02),(VW-6-TW//2,'DAD',c['both']+.20)):
            if t>a:h=int(20*ss(t,a,a+.1));cv2.rectangle(v,(x-24,96-h//2-2),(x+24,96+h//2+2),INK,-1);cv2.rectangle(v,(x-22,96-h//2),(x+22,96+h//2),(255,214,110),-1);txt(v,(x+1,97),n,VT(32),(40,20,40),'mm') if h>15 else None
    return v,p
# ---------------- letters build haemoglobin
BK2=bgd('120a2c 1e1244 30205e 48327e 684a9c',5,(150,210,110));BK3=bgd('0c1430 14204a 203268 32508c 4a74ac',8,(150,250,120))
def build(t):
    q=t-c['that'];im=BK2.copy();v,p=vE(im,150,260,1.1);cx,cy=158,216;n=[ss(q,.35+.26*i,.75+.26*i) for i in range(4)];ox=ss(t,c['part']+.35,c['part']+.9)
    if n[3]<1:
        for i in range(4):
            if n[i]>0:a=n[i];paste(v,hb(24,int(-30+20*q)//3*3%360,0,0,4,i),lp(20,cx,a),lp(200+20*i,cy,a)-40*sin(pi*a),1)
    else:paste(v,hb(25,int(-30+20*q)//3*3%360,int(ox*16)),cx,cy,1,8)
    tape(v,int(lp(-6,-60,ss(t,c['part'],c['part']+.3))),t,99,150,(q*90)%(TH*12) if q<1.7 else 0,False)
    r=np.random.default_rng(6)
    for i in range(16):
        u=(t*.12+i/16)%1;x,y=(i*61+30*sin(t+i))%VW,480-520*u
        if i<4:
            hx_,hy_=cx+(-44,44,-44,44)[i]*.8,cy+(-40,-40,44,44)[i]*.8;a=ss(t,c['part']+.15+.12*i,c['part']+.65+.12*i);x,y=lp((-20,290,-20,290)[i],hx_,a),lp((90,100,330,340)[i],hy_,a)
            if t>c['part']:paste(v,O2,x+1.2*sin(t*6+i),y)
        elif t>c['part']-.3:paste(v,O2S,x,y,.7)
    return v,p
# ---------------- the tiniest vessel
def thin(t):
    q=t-c['soft'];im=TIN[0].copy();out=im.copy()
    if t<c['fold']:                                      # one soft cell, held up close, wobbles
        v,p=vE(BK3,150,260,1.1);w=sin(q*6.5);k=.5+.5*w;r=94
        for i in range(12):x,y=(i*53+t*26)%310-20,(i*97)%420+20+8*sin(t+i);paste(v,cell(9+i%4,0,0,i*40),x,y,.8)
        paste(v,cell(r,0,.34*k*ss(q,.5,.9),4*sin(q*3)),135+3*sin(q*2),214,1,10);return v,p
    z=t-c['fold']
    r_=np.random.default_rng(2)
    for i in range(7):
        x=-250+i*118+z*235 if i!=3 else 104+z*215;x+=0
        if not -40<x<800:continue
        R=tr_(np.float32(x+10));f=cl((56-float(R))/30);y=float(tc(np.float32(x)))+(0 if f>.3 else 14*sin(i*2.4+t*2)*(1-f));sl=math.degrees(math.atan(20/88*cos(x/88+.6)))
        paste(im,cell(25,0,f,-sl+(1-f)*(i*50+z*70),0),x-4*f,y,1,3)
    for i in range(18):
        u=(t*.9+i*.37)%1;x=190+i*22;s=1 if i%2 else -1;y=float(tc(np.float32(x)))+s*(float(tr_(np.float32(x)))+4+46*u)
        if u<.9:paste(im,O2S,x,y,1-u*.6)
    x=104+z*215;return vE(im,key(t,[(c['fold'],150),(c['slip'],240),(c['hers'],470)]),255,key(t,[(c['fold'],1.35),(c['slip'],1.7),(c['hers'],1.6)]))
# ---------------- inside her own cell
CR=92;_r=np.random.default_rng(21);_k=np.arange(40);HBS=np.stack([.80*np.sqrt((_k+.5)/40)*np.cos(_k*2.39996),.80*np.sqrt((_k+.5)/40)*np.sin(_k*2.39996)],1);_o=np.argsort(HBS[:,0]);SLOT=np.zeros((40,2));_n=(7,8,10,8,7);_i=0
for j,m in enumerate(_n):
    I=_o[_i:_i+m];I=I[np.argsort(HBS[I,1])];SLOT[I]=[(u,(j-2)/2.) for u in np.linspace(-1,1,m)*(.62,.72,.80,.72,.62)[j]];_i+=m
OFX=_r.uniform(0,2*pi,40)
def inside(t,cx=135,cy=212):
    """oxygen leaves, the haemoglobin lines up into rods, the rods bend the cell"""
    hook=ss(t,c['bend']+.12,c['hook']+.35);rod=ss(t,c['stick']-.2,c['stiff']+.2);out=ss(t,c['let']+.35,c['wrong']+.25);v,p=vE(BK2 if 0 else BK3,150,260,1.1)
    for i in range(9):x,y=(i*67+t*22)%320-24,(i*113)%430+10+6*sin(t+i);paste(v,cell(9+i%4,0 if t<c['let'] else hook*.9,0,i*40,.7*out),x,y,.8)
    wob=(1-hook)*(1-rod);rt=4*sin(t*2.4)*wob;j=1.5*sin(t*40)*(ss(t,c['bend'],c['bend']+.1)-ss(t,c['hook']+.2,c['hook']+.5));s=cell(CR,hook,.10*wob*(.5+.5*sin(t*4)),rt,.75*out,.8);sh=(s[1].shape[0]);paste(v,s,cx+j,cy,1,9)
    A,wm,k,g=law(CR,hook,0);off=CR*.62*hook;pts=[]
    for i in range(40):
        a0=HBS[i]*CR*.92+2.2*np.array([sin(t*2.1+OFX[i]),cos(t*1.7+OFX[i])])*(1-rod);u,n=SLOT[i];s_=u*A*.95;w=float(wid(s_*1.02,A,wm,g,hook,0))*.74;X1,Y1=bendxy(s_,n*w,k);b=np.array([X1+off,Y1]);pts.append((lp(a0,b,rod),))
    P=[(cx+j+q[0][0],cy+q[0][1]) for q in pts]
    if rod>.55:
        i0=0
        for m in _n:
            I=_o[i0:i0+m];I=I[np.argsort(HBS[I,1])];i0+=m;L=[np.array([P[i] for i in I]).round().astype(np.int32)];w=int(8*ss(rod,.55,1))
            if w>1:cv2.polylines(v,L,False,INK,w+4);cv2.polylines(v,L,False,(206,96,60),w);cv2.polylines(v,[L[0]-[1,2]],False,(255,190,120),max(1,w//4))
    for i,(x,y) in enumerate(P):
        paste(v,HBM(1-out),x,y)
        for z in(-1,1):
            if out<1:
                a=OFX[i]+z*.9;e=max(0,(out*1.5-(i%7)/14.));d=8+150*e**1.3;X,Y=x+d*cos(a)*(.55 if e<.02 else 1),y+d*sin(a)*(.55 if e<.02 else 1)
                if (z>0 or i%2) and out<.95:paste(v,O2S,X,Y,1-.8*ss(e,.5,1.2))
    return v,p
def rods(t):
    """close up: one after another they snap end to end"""
    q=t-c['wrong'];v,p=vE(BK2,150,260,1.1);sn=[c['wrong']-.5,c['stick']-.08,c['stick']+.38,c['stiff']+.05];x,y0=135,86+0;st=74;v2=v
    for row in(0,1):
        dx=(0,0)[row];gy=0
        for i,a in enumerate(sn):
            k=ss(t,a-.32,a);jx=0
            if t<a-.32 and i:k=0
            X=x+(1-k)*(150 if i%2 else -150)+dx;Y=116+i*st+(1-k)*30*sin(t*3+i)
            if row==0:
                if k>=1 and t>a+.02 and i:cv2.line(v,(int(x),int(Y-st+18)),(int(x),int(Y-18)),INK,26);cv2.line(v,(int(x),int(Y-st+18)),(int(x),int(Y-18)),(196,60,44),20);cv2.line(v,(int(x-5),int(Y-st+18)),(int(x-5),int(Y-18)),(255,160,110),4)
            else:
                paste(v,hb(15,(int((1-k)*160)+24)//4*4%360,0,1),X,Y,1,6);z=t-a
                if 0<=z<.25 and i:
                    for g in range(10):an=g*.628;r0=16+130*z;xx_,yy_=int(x+r0*cos(an)),int(Y-st/2+r0*.6*sin(an));cv2.rectangle(v,(xx_,yy_),(xx_+3,yy_+3),(255,236,150),-1)
    return v,p
# ---------------- the jam
PLUG=[('wall',0,344,222,-52,34),('first',0,338,262,-20,32),('now',0,322,296,30,33),('now',.18,312,240,-70,31),('now',.32,354,286,70,30),('now',.46,300,270,10,33),('now',.60,292,226,-30,32),('now',.72,284,300,46,32),('jam',0,266,256,-10,33),('jam',.16,262,214,-64,31),('jam',.30,250,294,24,32),('jam',.48,234,240,-36,32),('jam',.62,222,280,60,32),('jam',.85,204,218,10,31),('jam',1.0,196,300,-30,32),('jam',1.2,180,256,-60,32)]
PLUG=[(c[a]+b,x,y,r,s) for a,b,x,y,r,s in PLUG]
def jam(t,starve,fresh=0.,t0=0.):
    im=bone(starve);l=JAM[2]
    for i in range(16):                                    # soft cells that still get by before the first catch, and the few last ones washing out
        x=60+i*52+(min(t,c['wall']+.1)-c['one'])*190+max(0,t-c['wall']-.1)*120-560
        y=float(jc(np.float32(x)))+26*sin(i*2.3)*(float(jr(np.float32(x)))/70)
        if x>392 or (t<c['wall'] and x>-30):
            if x<650:paste(im,cell(22,0,.35 if 290<x<420 else 0,i*47+t*60,.5),x,y,1,3)
    P=[]
    for a,x,y,r,s in PLUG:
        z=t-a
        if z<0:X=x+z*230;Y=y+(float(jc(np.float32(X)))-y)*cl(-z*2);R=r+z*260
        else:e=math.exp(-z*8);X=x+4*e*sin(z*50)+.7*sin(t*5+x);Y=y+3*e*cos(z*46)+.6*sin(t*4.3+y);R=r+14*e*sin(z*40)+1.5*sin(t*3+y)
        P.append((X,Y,R,s,z))
    if fresh>0:
        r=np.random.default_rng(8)
        for i in range(15):
            a=.16*i;z=t-t0-a
            if z>0:x1=164-(i//3)*44;y1=214+(i%3)*44+6*(i//3%2);X=min(x1,-40+z*230);b=0 if X<x1 else 1;paste(im,cell(23,0,0,i*50+(1-b)*z*90,0),X+b*2*sin(t*6+i),y1+b*1.5*cos(t*5+i),1,3)
    for X,Y,R,s,z in P:
        if X>-60:paste(im,cell(s,1,0,R,.8),X,Y,1,3)
    for i in range(22):                                    # oxygen reaches the bone only while blood moves
        s=1 if i%2 else -1;x=20+i*28;u=(t*.8+i*.37)%1;al=1-ss(t,c['now'],c['jam']+.4) if x>300 else 1-.6*ss(t,c['now'],c['jam']+.4)
        if t0:al*=0 if x>200 else 1
        if al>.05:paste(im,O2S,x,float(jc(np.float32(x)))+s*(float(jr(np.float32(x)))+4+50*u),al*(1-u*.7))
    return im
def score(t):
    if t<c['hers']:p,o=key(t,[(0,.15),(.24,.2),(.5,.8),(c['floor'],.84),(c['floor']+.4,1)]),key(t,[(0,.5),(.5,.2)])
    elif t<c['give']:p,o=key(t,[(c['hers'],.1),(c['wall'],.12),(c['nxt'],.3),(c['jam'],.7),(c['bone'],.8),(c['pain'],1)]),key(t,[(c['hers'],1),(c['wall'],1),(c['now'],.7),(c['jam']+.2,.35),(c['bone']+.8,.12)])
    else:p,o=key(t,[(c['within'],1),(c['within']+.5,.85),(c['ask'],.62),(c['but'],.40),(c['bel'],.40),(c['bel']+1.2,.25)]),.14
    return p+.02*sin(t*9)*(p>.7),o
# ---------------- ward and the rest
def ward(t,k,z0=1.12,z1=1.25,a=0.,b=1.,cx=(150,150),cy=(270,300)):
    im=WD[k];q=ss(t,a,b);return vE(im,lp(*cx,q),lp(*cy,q)+1.2*sin(t*3),lp(z0,z1,q))
BUS=ORG['bust'];_g=(BUS['im']@np.array([.3,.59,.11]))/255.;GH=rp(.10+.75*_g,'061430 0c2450 163a74 2456a0 3c7cc4 6ea8e0');BGB=bgd('080c24 0e1638 16244e 22386c',4,(170,280,120))
def spleen(t):
    q=t-c['spl'];k=ss(t,c['spl']+.55,c['spl']+1.35)
    if t<c['inf']:
        im=BGB.copy();im[BUS['m']]=GH[BUS['m']];n=int(cl(k)*8+.5);v,p=vE(im,key(t,[(c['spl'],150),(c['spl']+.5,196)]),key(t,[(c['spl'],250),(c['spl']+.5,322)]),key(t,[(c['spl'],1.12),(c['spl']+.5,1.5)]))
        a=ss(t,c['spl']+.05,c['spl']+.4);x,y=p(203,347);s=ORG['spl'][n];h,w=s[1].shape;e=lp(.24,.92,a);z=(cv2.resize(s[0],None,fx=e,fy=e,interpolation=0),cv2.resize(s[1].astype(np.uint8),None,fx=e,fy=e,interpolation=0)>0);glow(v,x,y,70*a+10,.5,(120,200,255));paste(v,z,lp(x,150,a),lp(y,226,a),1,6);return v,p
    z=t-c['inf'];v,p=vE(BGB,150,260,1.1);s=ORG['spl'][8];paste(v,s,135,216,1,8);r=np.random.default_rng(3);n=int(5+z*7+26*ss(t,c['wild']-.1,c['wild']+.6))
    for i in range(min(n,44)):
        a=.10*i if i<14 else (c['wild']-c['inf'])+.018*(i-14);w=max(0,z-a*.6);x0=-20 if i<14 else r.uniform(150,260);tx=r.uniform(0,1);y=70+(i*83)%300;x=x0+w*150 if i<14 else x0+8*sin(t*4+i)
        if 60<x<200 and 120<y<310 and i<14:y+=(-60 if y<214 else 70)*sin(pi*(x-60)/140)
        if w>0 or i>=14:germ(v,x,y+5*sin(t*3+i),t,1.25 if i<14 else 1.25*min(1,.4+w*2))
    return v,p
TL=[('fev','FEVER'),('chest','CHEST PAIN'),('breath','SHORT BREATH'),('arm','WEAK ARM')]
def tiles(t):
    v,p=vE(BGB,150,260,1.1);u=.5+.5*sin((t-c['emer'])*7)
    for i,(k,n) in enumerate(TL):
        q=t-c[k]-.02;x,y=10+(i%2)*128,34+(i//2)*166;w,h=122,158;cv2.rectangle(v,(x,y),(x+w,y+h),(22,30,60),1)
        if q<0:continue
        s=np.zeros((h,w,3),np.uint8);s[:]=(30,44,86)
        if i==0:thermo(s,60,100,cl(.3+q*.9,0,.86),78)
        elif i==1:
            L=ORG['lung'];a=cv2.resize(L[0][110:375,40:270],(108,124),interpolation=0);m=cv2.resize(L[1][110:375,40:270].astype(np.uint8),(108,124),interpolation=0)>0;s[4:128,7:115][m]=a[m];glow(s,40,84,30,.6+.3*sin(t*8),(255,60,40))
        elif i==2:f=face(t,.55+.45*sin(t*8),1.,.9);s[:128]=cv2.resize(f[60:350,12:288],(w,128),interpolation=cv2.INTER_AREA)
        else:
            j=int(cl((q-.10)/.34)*2.99);a,m=ARM[j];a=a[128:300,60:300] if 0 else a;hh=a[110:330,10:300];mm=m[110:330,10:300];hh=cv2.resize(hh,(w,int(w*220/290)),interpolation=cv2.INTER_AREA);mm=cv2.resize(mm.astype(np.uint8),(w,int(w*220/290)),interpolation=0)>0;s[24:24+hh.shape[0]][mm]=hh[mm]
            if j==2:cv2.arrowedLine(s,(108,30),(108,int(56+4*u)),(255,90,70),3,tipLength=.4)
        s[128:]=(214,40,52) if t>c['emer'] else (244,238,222);b=np.zeros((30,180,3),np.uint8);b[:]=s[140,2];txt(b,(90,16),n,VT(32),(255,250,240) if t>c['emer'] else (30,20,40),'mm');W2=min(180,max(w-4,len(n)*13+6));s[128:158,2:w-2]=cv2.resize(b[:,90-W2//2:90+W2//2],(w-4,30),interpolation=cv2.INTER_AREA if W2>w else 0)
        g=ss(q,0,.12);d=int((1-g)*10);cv2.rectangle(v,(x-2+d,y-2+d),(x+w+1-d,y+h+1-d),INK,-1);v[y+d:y+h-d,x+d:x+w-d]=s[d:h-d,d:w-d]
    return (edge(v,(236,50,56)) if t>c['emer'] else v),p
def lastview(t):
    q=t-c['bel'];v,p=ward(t,'e1' if (t*1.0)%1.7>1.56 or .1<q<.55 else 'e0',1.14,1.34,c['bel'],DUR,(134,120),(262,290))
    a=ss(t,DUR-.42,DUR-.12)
    if a>0:
        for x0,x1 in((-70,6),(VW+20,VW-6-TW)):tape(v,int(lp(x0,x1,a)),t,99,176,-(1-a)*60,False)
    return v,p
def letter(t):
    q=t-c['end'];v,p=vE(BK2,150,260,1.1);w=np.zeros((160,VW,3),np.uint8);big=np.zeros((240,TW+40,3),np.uint8);big[:]=(48,32,96);tape(big,20,t,c['end']+.16,96,0);f=3;b=cv2.resize(big[48:208],None,fx=f,fy=f,interpolation=0);x=(VW-b.shape[1])//2;v[:]=np.clip(v.astype(int)-10,0,255);b=b[:480];v[:b.shape[0],max(0,x):max(0,x)+b.shape[1]]=b[:,max(0,-x):max(0,-x)+VW];return v,p
def frame(t):
    p=None;hq=1.
    if t<c['that']:
        v,p=home(t);LB(v,t,.05,c['both']-.05,'ONE WRONG LETTER','IN HER GENES',None,RED);LB(v,t,c['both'],c['single']-.05,'FROM BOTH PARENTS','',None,AM);LB(v,t,c['single'],c['how']-.05,'A SINGLE LETTER','',None,RED);LB(v,t,c['how'],c['that']-.1,'SO WHY DOES IT','HURT THIS MUCH?',None,RED)
    elif t<c['soft']:v,p=build(t);hq=0;LB(v,t,c['that']+.05,c['part']-.05,'IT HELPS BUILD','HAEMOGLOBIN',None,AM);LB(v,t,c['part'],c['soft']-.1,'IT CARRIES','OXYGEN',None,BLU)
    elif t<c['hers']:v,p=thin(t);hq=0;LB(v,t,c['soft']+.05,c['fold']-.05,'A HEALTHY RED','CELL IS SOFT',None,GRN);LB(v,t,c['fold']+.05,c['hers']-.1,'IT FOLDS AND','SLIPS THROUGH',None,GRN)
    elif t<c['wrong']:v,p=inside(t);hq=ss(t,c['hers'],c['hers']+.2);LB(v,t,c['hers']+.05,c['let']-.05,'HERS CAN TOO,','WITH OXYGEN ON',None,BLU);LB(v,t,c['let']+.05,c['wrong']-.08,'BUT WHEN IT LETS','THE OXYGEN GO...',None,AM)
    elif t<c['bend']:v,p=rods(t);LB(v,t,c['wrong']+.08,c['stiff']-.3,'IT STICKS','TOGETHER',None,AM);LB(v,t,c['stiff']-.25,c['bend']-.08,'INTO STIFF RODS','',None,RED)
    elif t<c['one']:v,p=inside(t);LB(v,t,c['bend']+.08,c['one']-.08,'THE SOFT CELL','BENDS INTO A HOOK',None,RED)
    elif t<c['pain']:
        s=[shake(t-a,3) for a in(c['wall'],c['first']) if 0<t-a<.4];im=jam(t,ss(t,c['jam'],c['pain']-.2)*1.);v,p=vE(im,key(t,[(c['one'],290),(c['wall'],330),(c['now'],318),(c['bone'],330),(c['bone']+.7,430)]),258,key(t,[(c['one'],1.25),(c['wall'],1.62),(c['first'],1.62),(c['jam'],1.30),(c['bone'],1.25),(c['pain'],1.15)]),s[0] if s else (0,0))
        LB(v,t,c['one']+.08,c['nxt']-.04,'ONE HOOK CATCHES','THE WALL',None,RED);LB(v,t,c['nxt'],c['now']-.04,'THE NEXT CATCHES','THE FIRST',None,RED);LB(v,t,c['now'],c['bone']-.05,'THE VESSEL','IS JAMMED',None,RED);LB(v,t,c['bone']+.05,c['pain']-.06,'BEHIND IT, BONE','IS STARVING',None,AM)
    elif t<c['give']:
        k='cf1' if (t-c['pain'])%.7>.35 else 'cfl';im=HM[k].copy();b=HOME[k]['bone'];q=ss(t,c['pain']+.02,c['pain']+.2);m=b['m']&(BT[:H,:W]<q*.9);im[m]=b['im'][m];x,y=b['a'];im=np.concatenate([im,FLO],0);v,p=vE(im,136,350,lp(1.12,1.18,ss(t,c['pain'],c['give'])),(1.2*sin(t*40),0));X,Y=p(92,416);glow(v,X,Y,44,.55+.25*sin(t*11),(255,56,40));LB(v,t,c['pain']+.06,c['give']-.06,"THAT'S THE PAIN",'',None,RED)
    elif t<c['dil']:
        im=BK3.copy();q=t-c['give'];sw=3*sin(q*3);bagb(im,150+sw,lp(120,236,ss(q,0,.28)),lp(.92,.8,q),t);r=int((t*3)%1*60)
        for i in(-1,1):cv2.line(im,(int(150+sw+i*22),336),(int(150+i*8),520),INK,9);cv2.line(im,(int(150+sw+i*22),336),(int(150+i*8),520),(196,36,46),5)
        v,p=vE(im,150,262,1.12);LB(v,t,c['give']+.06,c['dil']-.04,'GIVE HER BLOOD?','',None,AM)
    elif t<c['strong']:
        im=jam(t,1.,1.,c['dil']);v,p=vE(im,key(t,[(c['dil'],190),(c['nots'],226)]),262,key(t,[(c['dil'],1.45),(c['nots'],1.32),(c['strong'],1.42)]))
        b=card(v,t-c['dil'],'GIVE HER BLOOD','TO DILUTE IT',88);cross(v,t-c['nots']-.1,*b);LB(v,t,c['nots']+.05,c['no']-.05,'NOT FOR A SIMPLE','PAIN CRISIS',None,RED);LB(v,t,c['no']+.02,c['strong']-.1,"IT DOESN'T HELP",'',None,RED)
    elif t<c['but']:
        k=('p1' if (t*1.3)%1<.3 else 'p0') if t<c['ask'] else ('q1' if (t*4)%1<.5 else 'q0');v,p=ward(t,k,1.14,1.30,c['strong'],c['but'],(132,150),(250,252))
        q=t-c['strong'];x=int(lp(300,140,ss(q,.05,.3))+200*ss(t,c['within']+.5,c['within']+.8))
        if x<VW+40:syringe(v,x,304,ss(q,.40,1.5));glow(v,x-46,304,16,.5,(255,220,120))
        z=ss(t,c['within']-.1,c['within']+.12)
        if z>0:clock(v,int(lp(-60,58,z)),130,38,.92*ss(t,c['within'],c['but']),0)
        if t>c['ask']+.1:X,Y=222,102;cv2.ellipse(v,(X,Y),(43,21),0,0,360,INK,-1);cv2.fillPoly(v,[np.array([(X-24,Y+12),(X-34,Y+44),(X-4,Y+20)])],INK);cv2.ellipse(v,(X,Y),(40,18),0,0,360,(250,246,234),-1);cv2.fillPoly(v,[np.array([(X-20,Y+12),(X-31,Y+37),(X-7,Y+18)])],(250,246,234));txt(v,(X-8,Y),'PAIN?',VT(32),(190,30,50),'mm') if 0 else txt(v,(X,Y),'PAIN?',VT(32),(190,30,50),'mm')
        LB(v,t,c['strong']+.08,c['within']-.04,'STRONG','PAIN RELIEF',None,GRN);LB(v,t,c['within'],c['ask']-.05,'WITHIN THE HOUR','',None,AM);LB(v,t,c['ask'],c['but']-.06,'THEN ASK HER','AGAIN',None,GRN)
    elif t<c['spl']:
        f=face(t,.12,.72 if (t%1.3)>.1 else .06,.9,(.12*sin(t*2),0),flush=.8,sweat=1.);v,p=vE(f,176,250,1.12);thermo(v,240,322,lp(.25,.88,ss(t,c['but']+.2,c['spl']-.2)),170);LB(v,t,c['but']+.06,c['spl']-.06,'BUT CHECK FOR','A FEVER',None,RED)
    elif t<c['fev']:v,p=spleen(t);LB(v,t,c['spl']+.08,c['inf']-.05,'SICKLE CELL WEARS','OUT THE SPLEEN',None,AM);LB(v,t,c['inf']+.02,c['fev']-.08,'AN INFECTION','CAN RUN WILD',None,GRN)
    elif t<c['end']:v,p=tiles(t);hq=0;LB(v,t,c['emer'],c['end']-.08,'EMERGENCY','',None,RED,372)
    elif t<c['bel']:v,p=letter(t);hq=0;LB(v,t,c['end']+.06,c['bel']-.06,'ONE WRONG LETTER','',None,RED)
    else:v,p=lastview(t);LB(v,t,c['bel']+.06,DUR-.30,'BELIEVE HER','THE FIRST TIME',None,GRN)
    if t<.6:hq=ss(t,.34,.52)
    if t>DUR-.45:hq=1-ss(t,DUR-.42,DUR-.25)
    if hq>0:hud(v,t,*score(t),hq)
    return cuts(v,t,C,['that','soft','fold','hers','wrong','bend','one','pain','give','dil','strong','but','spl','inf','fev','end','bel'])
if __name__=='__main__':main('redhooks',frame,DUR,sys.argv)
