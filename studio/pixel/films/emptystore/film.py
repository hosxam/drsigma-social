"""The bakery: a full shop at the front, an empty storeroom at the back."""
import sys;sys.dont_write_bytecode=True;sys.path[:0]=['/home/claude/px/vid/eyebrow','/home/claude/px']
from kit import *
import facea as FA
HERE='/home/claude/px/vid/emptystore/'
pk=lambda n:pickle.load(open(HERE+f'a/{n}.pkl','rb'))
C,DUR=cues('emptystore',dict(so=('so why',0,-.05),still=('still handing',0,-.06),think=('think of',0,-.10),shop=('a shop',0,-.05),room=('a store room',0,-.12),your=('your red',0,-.10),bread=('are the bread',0,.02),iron=('iron is',0,-.10),when=('and when',0,-.10),empt=('empties first',0,-.10),looks=('the shop still',0,-.10),then=('then the',0,-.09),small=('small and',0,-.04),pale=('pale',0,-.05),stairs=('thats when',0,-.10),tired=('tired',0,-.05),
 now=('now he',0,-.10),once=('once a',0,-.05),flour=('the new',0,-.09),fills=('the shop fills',0,-.08),great=('he feels',0,-.09),open=('open the',0,-.10),bare=('the shelves',0,-.10),stop=('stop now',0,-.10),loss=('and one',0,-.05),emp2=('empties the',0,-.05),keep=('so keep',0,.10),about=('about three',0,-.10),fill=('fill the',0,-.08),ask=('and ask',0,-.09),hes=('hes 61',0,-.10),where=('where did',0,-.12),leak=('a slow leak',0,-.10),first=('be the first',0,0),cam=('so a camera',0,-.10),above=('from above',0,-.05),below=('and from',0,-.02),full=('a full',0,-.10),check=('check the',0,-.10)),tail=1.05)
c=C;END=DUR-.42
X,Y=X_,Y_;TL=np.tile(B8+.5,(66,38))[:H,:W]
SHOP,STORE,BITS,OVEN,DESK,BLIS,GUT,CLB=[pk(n) for n in('shop','store','bits','oven','desk','blis','gut','climb')]
GROW=pickle.load(open('/home/claude/px/vid/hiddenbump/a/t_grow.pkl','rb'));HND=pickle.load(open('/home/claude/px/vid/psacalendar/a/hand.pkl','rb'))
AMB=(232,160,40)
# ------------------------------------------------ helpers
def outl(im,m,col=(20,8,10)):o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o&~m]=col
def stand(im,s,x,yb,sc=1.,dy=0.,rot=0.,tint=None,al=None,sh=True):
    """paste a sprite so that its lowest pixel stands at yb"""
    a,m=s;ys=np.flatnonzero(m.any(1));h=m.shape[0];b=(ys[-1]+1-h/2)*sc
    if sh and dy>-6:
        w=m.any(0).sum()*sc*.46;k=((X-x-3)/w)**2+((Y-yb+1)/(4*sc**.5+1.5))**2<1;im[k]=(im[k]*.55).astype(np.uint8)
    return put(im,a,m,x,yb-b+dy,sc,rot,al,tint)
def puffs(im,x,y,q,n=14,seed=1,r=22,col=(255,246,226)):
    """flour cloud, q seconds after the puff"""
    if not 0<=q<.9:return
    g=np.random.default_rng(seed)
    for i in range(n):
        a=g.uniform(0,6.28);d=r*(1-math.exp(-q*5))*g.uniform(.4,1.4);s=g.uniform(3,8)*(1+q);k=((X-x-math.cos(a)*d)**2+((Y-y-math.sin(a)*d*.5+14*q)*1.2)**2<s*s)&(TL<.75*(1-q/.9));im[k]=np.clip(im[k]*.25+np.array(col)*.75,0,255).astype(np.uint8)
def dust(im,t,n=22,seed=3,col=(255,238,190)):
    g=np.random.default_rng(seed)
    for i in range(n):
        x=(g.uniform(0,W)+10*math.sin(t*.8+i)+t*g.uniform(-9,9))%W;y=(g.uniform(20,460)-t*g.uniform(4,14))%460
        if math.sin(t*2.2+i*1.9)>-.2:im[int(y),int(x)]=col
def beam(im,t,k=.35):
    """window light falling across the room"""
    u=(X*.55+Y*.42);b=((u>105)&(u<150))|((u>165)&(u<215));f=b&(TL<k*(1-Y/560))&(Y<370);im[f]=np.clip(im[f]*.72+np.array([255,226,150])*.30,0,255).astype(np.uint8)
FS=[np.clip(f['n'].astype(int)+f['l'],0,255).astype(np.uint8) for f in SHOP['f']]
SL_=SHOP['slots']
def shop(t,door=0.,loaf=None,lit=1.,bell=None,cloud=True):
    """loaf(i)-> None or dict(kind,sc,dy,rot,al)"""
    i=int(round(cl(door)*6));f=SHOP['f'][i];im=FS[i].copy()
    if door>.02:im=np.clip(im.astype(int)+(f['s']*(lit*(.85+.15*math.sin(t*23)*(math.sin(t*3)>.6)))).astype(int),0,255).astype(np.uint8)
    for j,(x,y) in enumerate(SL_):
        L=dict(kind='crust',sc=1.,dy=0.,rot=0.,al=None) if loaf is None else loaf(j)
        if L is None:continue
        s=BITS['shelf'][L.get('kind','crust')][(j*3)%5];tn=(.98,.94,.90,.86)[j//4];a=np.clip(s[0]*np.array([tn*1.06,tn,tn*.94]),0,255).astype(np.uint8);stand(im,(a,s[1]),x,y+6,L.get('sc',1.),L.get('dy',0.),L.get('rot',0.),None,L.get('al'),L.get('dy',0.)>-6)
    # loaves in the basket
    if loaf is None or loaf(99) is not None:
        bx,by=SHOP['pt']['basket'];b0=im[int(by)+2:int(by)+40,190:290].copy()
        for k,(dx,dy) in enumerate(((-17,-4),(17,-4),(0,2))):s=BITS['shelf']['crust'][k];put(im,s[0],s[1],bx-7+dx,by+8+dy,.92)
        y0=int(by)+12;q=FS[i][y0:y0+30,190:290];im[y0:y0+30,190:290]=q
    beam(im,t);dust(im,t);return im
def store(t,n=9,lit=1.,flick=True,sackf=None,floor=True):
    """n sacks from the top left; sackf(i)->dict or None overrides"""
    k=lit*(1-.10*(math.sin(t*31)>.93)) if flick else lit;im=np.clip(STORE['n'].astype(int)+(STORE['l']*k).astype(int)+(STORE['s']*.55).astype(int),0,255).astype(np.uint8)
    for j,(x,y) in enumerate(STORE['slots']):
        L=dict() if sackf is None and j<n else sackf(j) if sackf else None
        if L is None:continue
        s=BITS['sack'][(j*3+1)%4];tn=(1.,.84,.72)[j//3]*(.55+.45*lit);a=np.clip(s[0]*np.array([tn*1.04,tn*.97,tn*.90]),0,255).astype(np.uint8);stand(im,(a,s[1]),x,y+7,L.get('sc',1.),L.get('dy',0.),L.get('rot',0.),None,L.get('al'))
    dust(im,t,16,5,(236,220,196));return im
# ------------------------------------------------ two gauges, painted like a shop board
def score(t):
    B=[(0,12),(c['then'],12),(c['pale']+.35,4),(c['flour']+.1,4),(c['great'],12),(c['loss']+.10,12),(c['keep']-.12,2),(c['keep']-.02,2),(c['keep'],12),(DUR,12)]
    S=[(0,12),(c['when']+.45,12),(c['empt']+.75,0),(c['about']+.1,0),(c['fill']+.75,12),(c['ask'],12),(c['full']-.01,12),(c['full'],0),(DUR,0)]
    f=lambda K:float(np.interp(t,[a for a,_ in K],[b for _,b in K]));return f(B),f(S)
_lo=BITS['shelf']['crust'][0];_sa=BITS['sack'][0]
def bars(v,t,t0=None,y=26):
    b,s=score(t);u=1. if t0 is None else ss(t,t0,t0+.2)
    if u<=0:return
    y=int(lp(-76,y,u));h,x0,w=62,14,242
    if y<-60:return
    P=np.zeros((h+7,w+7,3),np.uint8);P[:]=(18,10,10);P[3:3+h,3:3+w]=(70,36,20);P[3:3+h:9,3:3+w]=(58,28,16);P[3:5,3:3+w]=(196,132,58);P[h+1:h+3,3:3+w]=(40,18,10)
    for j,(nm,k) in enumerate((('BLOOD',b),('STORES',s))):
        yy=6+j*28;n=int(round(k));bad=n<=3;cc=((232,84,60) if not bad else (255,74,70)) if j==0 else ((246,226,180) if not bad else (255,74,70));txt(P,(11,yy-1),nm,VT(32),(255,236,200) if not bad or int(t*6)%2 else (255,120,100))
        for i in range(12):
            x=96+i*12
            if i<n:P[yy+4:yy+24,x:x+9]=cc;P[yy+4:yy+7,x:x+9]=tuple(min(255,q+60) for q in cc);P[yy+21:yy+24,x:x+9]=tuple(int(q*.6) for q in cc)
            else:P[yy+4:yy+24,x:x+9]=(120,24,24) if bad and int(t*6)%2 else (38,18,14);P[yy+6:yy+22,x+2:x+7]=(24,10,10)
    a=max(0,y);q=P[a-y:,:];v[a:a+len(q),x0-3:x0-3+q.shape[1]]=q
# ------------------------------------------------ desk with the result
def handp(im,k,x,y,sc,rot,flip=False):
    d=HND[k];a,m=d['im'],d['m']
    if flip:a,m=a[:,::-1],m[:,::-1]
    s=np.zeros_like(a)+np.array([24,16,10],np.uint8);put(im,s,m,x+9,y+12,sc,rot,.6);return put(im,a,m,x,y,sc,rot)
def gripp(im,x,y,sc=1.15,rot=-14):
    a,m=HND['pinch']['im'][::-1],HND['pinch']['m'][::-1];put(im,a*0+np.array([24,16,10],np.uint8),m,x+9,y+10,sc,rot,.45);put(im,a,m,x,y,sc,rot)
def desk(t,th,box=None,t2=9e9):
    """th = moment the stamp hits"""
    im=DESK['bg'].copy();q=t-th;sx,sy=DESK['pt']['stamp']
    if q>=0:a,m=DESK['mark'];im[m]=a[m]
    up=lp(210,0,cl((q+.17)/.17)**2) if q<0 else 0 if q<.14 else 330*ss(q,.14,.50)
    if up<325:
        a,m=DESK['stamp'];k=np.hypot((X-sx-up*.35)/(58+up*.1),(Y-sy-6)/(24+up*.05))<1;f=k&(TL<.62-.0014*up);im[f]=(im[f]*.45).astype(np.uint8);put(im,a,m,sx+up*.10,sy-34-up*.92,1.);d=HND['pinch'];gripp(im,sx+up*.10+42,sy-146-up*.92)
    if box is not None and box>0:
        bx,by=DESK['pt']['box'];e=1-(1-cl(box))**3;y=lp(-150,by-4,e);x=lp(196,bx,e);a,m=DESK['box'];s=np.zeros_like(a)+np.array([20,30,24],np.uint8);put(im,s,m,x+7,y+9,1.15,0,.6);put(im,a,m,x,y,1.15)
        r=ss(t,t2+.62,t2+1.0);handp(im,'push',x+8+60*r,y-160-330*r,1.0,180)
    if 0<=q<.16:
        for i in range(12):
            an=i*math.pi/6;r0,r1=72+q*260,84+q*330;cv2.line(im,(int(sx+math.cos(an)*r0),int(sy+math.sin(an)*r0*.55)),(int(sx+math.cos(an)*r1),int(sy+math.sin(an)*r1*.55)),(250,250,226),2)
    return im
# ------------------------------------------------ the man
FA.LA=HERE+'a/';FA.PAL['E']=dict(SK=(hx('3a1214 5e2220 86392c aa553c c87350 de9068 eeac82 f8c69e fddcbc ffeeda')*.40+hx('1c0c0a 341a14 4e2a1e 6a3e2a 865438 a06c48 b8845c cc9e76 deb894 eed2b4')*.60).astype(np.uint8),LIP=hx('2c0c12 562024 7c3a36 9c544a b87062 d09080 e8b4a2'),IR=hx('140a06 2a180c 442814 5e3a1e 7c5230 9c7046 c49c6c'),BR=hx('2a2a32 42424c 5e5e6a 82828e a8a8b2'))
MB=FA.Man('bust','E')
def clinic():
    n=noise(H,W,18,4);v=.50+.05*n-.12*np.abs(X-110)/200-.10*Y/H;im=ramp(np.clip(v,0,.99),hx('0c2422 143634 1e4c48 2c645e 3e7e76 58988e 7cb4a8 a8d0c4'),.9).copy()
    k=(X>206)&(X<330)&(Y>70)&(Y<300);w=ramp(np.clip(.78+.18*np.sign(np.sin(Y*.42))*.5-.0012*(X-206)-.0008*Y,0,.99),hx('8a6a3a b8904c dcb668 f4d890 fff0bc fffae4'),.8);im[k]=w[k];k=(np.abs(X-204)<4)&(Y>66)&(Y<304)|(X>200)&(np.abs(Y-302)<4)|(X>200)&(np.abs(Y-68)<4);im[k]=(60,34,22)
    k=(X>14)&(X<82)&(Y>84)&(Y<196);im[k]=(236,228,206);im[((X>10)&(X<86)&(Y>80)&(Y<200))&~k]=(96,58,34)
    for i,(cx,cy) in enumerate(((36,112),(60,130),(38,152),(62,168))):r=np.hypot(X-cx,Y-cy);im[r<11]=(186,40,44);im[r<5]=(226,110,100)
    k=Y>330;im[k]=(im[k]*np.array([.62,.60,.66])).astype(np.uint8);return im.astype(np.uint8)
CLN=clinic()
def him(t,dx=0,dy=0,**k):
    bl=(t*.43+.3)%1;k.setdefault('open',(1.,1.))
    if bl<.035:k['open']=(.05,.05)
    k={a:tuple(round(q*12)/12 for q in b) if isinstance(b,tuple) else round(b*12)/12 for a,b in k.items()};a=MB.face(**k);im=CLN.copy();h,w=MB.m.shape;ox=(w-W)//2+int(dx);oy=int(round(-1.6*math.sin(t*2.3)))-int(dy);yy=np.clip(np.arange(H)+oy,0,h-1);xx=np.clip(np.arange(W)+ox,0,w-1);mm=MB.m[yy][:,xx]&((np.arange(H)+oy)>=0)[:,None];aa=a[yy][:,xx]
    s=np.roll(np.roll(mm,14,1),10,0)&~mm;im[s]=(im[s]*.6).astype(np.uint8);o=cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0;im[o]=(16,6,12);im[mm]=aa[mm];return im
# ------------------------------------------------ loaf <-> red cell
def vessel():
    n=noise(H,W,16,7);n2=noise(H,W,3,8);d=np.abs((Y-250)+22*np.sin(X*.018+1));v=.46+.07*n+.03*n2-.0010*d;im=ramp(np.clip(v,0,.99),hx('14020a 2a0610 460c18 6a1420 8e2028 b23438'),.9).copy()
    k=d>212+5*np.sin(X*.09);im[k]=ramp(np.clip(.40+.10*np.sin(X*.35+d*.12)+.10*n2+.004*(d-212),0,.99),hx('3a0e1c 6a2030 9c3c44 cc6a60 eaa08c f8d0b8'),.8)[k];e=np.abs(d-212-5*np.sin(X*.09))<2;im[e]=(30,4,12);return im.astype(np.uint8)
VES=vessel();SHB=(cv2.resize(cv2.resize(shop(0.),(50,87),interpolation=cv2.INTER_AREA),(W,H),interpolation=0)*np.array([.62,.55,.55])).astype(np.uint8)
def cellbread(t,k):
    """k 0 red cell in the blood .. 1 loaf in the bakery; the change sweeps across"""
    e=(X*.8+Y)-lp(-60,840,k)+16*(TL-.5);M_=e<0;im=np.where(M_[...,None],SHB,VES).astype(np.uint8)
    if k<1:
        g=np.random.default_rng(6)
        for i in range(24):
            s=g.uniform(.13,.30);x=(g.uniform(0,380)+t*(70+130*s))%380-40;y=g.uniform(60,440);a,m=BITS['hero']['cell'][int(t*7+i*3)%12];b=im.copy();put(b,(a*(.45+1.4*s)).clip(0,255).astype(np.uint8),m,x,y+4*math.sin(t*2+i),s*1.0);q=~M_;im[q]=b[q]
    if k>0:
        q=M_.copy();b=im.copy();dust(b,t,40);im[q]=b[q]
    f=int(t*7)%12;A,mA=BITS['hero']['cell'][f];Bd,mB=BITS['hero']['crust'][f];y=252+5*math.sin(t*2.6)
    b1,b2=im.copy(),im.copy();s=np.zeros((H,W),bool)
    for b,(a,m) in((b1,(A,mA)),(b2,(Bd,mB))):
        z=np.zeros((H,W,3),np.uint8);sh=put(z,a,m,158,y+14,1.08);b[sh]=(b[sh]*.5).astype(np.uint8);put(b,a,m,150,y,1.08)
    im=np.where(M_[...,None],b2,b1).astype(np.uint8);z=np.abs(e)<5
    if 0<k<1:im[z&(TL<.8)]=(255,244,214)
    return im
# ------------------------------------------------ flour
NG=noise(H,W,6,12,.18);NE=noise(H,64,9,13)[:,0]
def stream(im,x,y0,y1,t,w=9,a=1.):
    """falling flour: a column with moving grain and loose grains round it"""
    if y1<=y0:return
    u=(Y-y0)/max(1,y1-y0);r=(np.arange(H)-int(t*420))%H;ed=NE[r][:,None];wd=w*(.72+.45*np.clip(u,0,1))+1.5*ed;d=np.abs(X-x);k=(d<wd)&(Y>=y0)&(Y<y1)
    v=.80-.22*(X-x)/w-.16*(d/np.maximum(wd,1))**2+.075*NG[r];im[k]=ramp(np.clip(v,0,.99),hx('b09c88 ccbcaa e6dccc f6f1e6 fffdf6'),.8)[k];e=(d>=wd-1)&(d<wd+3)&(Y>=y0)&(Y<y1)&(TL<.4);im[e]=(236,224,204)
    g=np.random.default_rng(int(t*30))
    for _ in range(26):
        yq=g.uniform(y0,y1);xq=x+g.normal(0,w*1.3);
        if 0<=yq<H-1 and 0<=xq<W-1:im[int(yq),int(xq)]=(255,248,232)
def bigsack(t,q):
    im=np.clip(STORE['n']*.85+STORE['l']*.55,0,255).astype(np.uint8);im=cv2.resize(cv2.resize(im,(60,104),interpolation=cv2.INTER_AREA),(W,H),interpolation=0);a,m=BITS['big'];k=((X-156)/130)**2+((Y-424)/16)**2<1;im[Y>418]=(im[Y>418]*np.array([1.1,.86,.72])).clip(0,255).astype(np.uint8);im[k]=(im[k]*.45).astype(np.uint8)
    put(im,a,m,150,298,1.12);stream(im,150,0,int(lp(0,198,cl(q/.16))),t,11)
    for i in range(3):puffs(im,150,196,(t*2.2+i/3)%1*.8,9,i+int(t*2.2+i/3)*7,46)
    dust(im,t,40,8,(255,246,226));return im
# ------------------------------------------------ oven bench
def oven(t):
    f=.88+.12*math.sin(t*17)+.07*math.sin(t*41+1);im=np.clip(OVEN['n'].astype(int)+(OVEN['f']*f).astype(int)+OVEN['l'],0,255).astype(np.uint8);x,y=150,206
    for i in range(15):                 # flames, inside the arch only
        g=(t*(1.4+.13*i)+i*.37)%1;px=150+(i-7)*8.5+4*math.sin(t*9+i*2);py=205-46*g;r=8.5*(1-g)*(.6+.4*math.sin(i*1.7)**2)+1
        k=((X-px)/r)**2+((Y-py)/(r*1.7))**2<1;k&=((X-150)/80)**2+((Y-212)/70)**2<1;im[k]=(255,240,150) if g<.3 else (255,176,54) if g<.65 else (236,92,28)
    for i in range(10):
        g=(t*.8+i*.1)%1;px=150+60*math.sin(i*2.4)+8*math.sin(t*4+i);im[int(200-150*g),int(px)]=(255,200,90)
    return im
def ring(im,x,y,rx,ry,t,k):
    n=int(28*k)
    for i in range(n):
        if (i+int(t*8))%2==0:a0,a1=i*360/28,(i+1)*360/28;cv2.ellipse(im,(int(x),int(y)),(int(rx),int(ry)),0,a0-90,a1-90,(30,8,8),5);cv2.ellipse(im,(int(x),int(y)),(int(rx),int(ry)),0,a0-90,a1-90,(255,244,214),2)
BEN=BITS['bench'];BEN['pale']=[(np.clip(a*np.array([1.10,.97,.84]),0,255).astype(np.uint8),m) for a,m in BEN['pale']]
def paledrop(t):
    a=c['then'];im=oven(t);k=ss(t,a+.05,c['small']-.05);q=ss(t,c['small']+.02,c['small']+.3)
    # a normal loaf from before is waiting on the left, the new one slides out
    stand(im,BEN['crust'][0],82,392,1.12)
    x,y,s=lp(150,214,k),lp(214,392,k**1.4),lp(.34,.70,k);stand(im,BEN['pale'][1],x,y,s,-14*math.sin(math.pi*k))
    if q>0:ring(im,214,354,62,48,t,q)
    puffs(im,214,390,t-(c['small']-.06),12,4,34);return im
def intobread(t):
    a=c['flour'];im=oven(t);sp=150.;L=[]
    for i in range(-3,9):
        x=40+(t-a)*sp-(i-1)*96
        if -70<x<370:L.append(x)
    for x in sorted(L):
        g=ss(x,64,200);s=lp(.62,1.02,ss(x,40,190));y=392;h=5*math.sin(min(1,max(0,(x-60)/60))*math.pi)
        if g<1:stand(im,BEN['dough'][0],x,y,s,-h)
        if g>0:
            stand(im,BEN['pale'][0],x,y,s,-h,al=min(1,g*2.2),sh=False);
            if g>.35:stand(im,BEN['crust'][0],x,y,s,-h,al=(g-.35)/.65,sh=False)
    d,m=BITS['mid'];put(im,d,m,22+3*math.sin(t*9),214,1.0,-112);stream(im,72,236,352,t,8)
    for i in range(3):puffs(im,72,352,(t*2.6+i/3)%1*.7,8,i+int(t*2.6+i/3)*5,34)
    return im
# ------------------------------------------------ tablets
def tablets(t,t0,step,n):
    j=int(cl((t-t0)/step,0,n)) if t>=t0 else 0;j=min(j,4);im=BLIS['f'][j].copy();q=(t-t0)-(j-1)*step
    if j>0 and 0<=q<.34:
        x,y=BLIS['q'][j-1];u=q/.34;a,m=BLIS['tab'];z=lp(1.,2.6,u);k=((X-x-10)/(20*z))**2+((Y-y-10-60*u)/(12*z))**2<1;f=k&(TL<.5*(1-u));im[f]=(im[f]*.5).astype(np.uint8);put(im,a,m,lp(x,150,u*u),y-lp(0,330,u**1.3)-20*math.sin(math.pi*u),z,q*300)
    return im,j
def daychip(v,t,days,j,last,x=182,y=100):
    w,h=72,60;d=days[max(0,j-1)%len(days)];v[y+4:y+h+4,x+4:x+w+4]=(12,8,10);v[y-2:y+h+2,x-2:x+w+2]=(18,10,12);v[y:y+h,x:x+w]=CREAM[y:y+h,x:x+w];v[y:y+14,x:x+w]=(196,64,36)
    for i in range(3):v[y-5:y+5,x+14+i*20:x+18+i*20]=(60,40,36)
    txt(v,(x+w//2+1,y+38),d,VT(32),(30,18,24),'mm');q=(t-last)/.12
    if 0<=q<1:hh=int((h-14)*(1-q));v[y+14:y+14+hh,x:x+w]=(214,204,184);v[y+14+hh:y+16+hh,x:x+w]=(90,70,60)
# ------------------------------------------------ three calendar pages
CWALL=(cv2.resize(cv2.resize(STORE['n']*.7+STORE['l']*.8,(100,174),interpolation=cv2.INTER_AREA),(W,H),interpolation=0)*np.array([.86,.72,.66])).clip(0,255).astype(np.uint8)
def page(m,done,w=196,h=196):
    p=np.zeros((h,w,3),np.uint8);p[:]=(246,238,220);p[:46]=(196,64,36);txt(p,(w//2+1,24),f'MONTH {m}',VT(48),(255,244,224),'mm')
    for i in range(30):
        x,y=12+(i%6)*30,58+(i//6)*27;p[y:y+20,x:x+22]=(214,200,176);p[y+1:y+19,x+1:x+21]=(255,250,238)
        if i<done:cv2.circle(p,(x+11,y+10),7,(120,34,20),-1);cv2.circle(p,(x+11,y+10),6,(206,84,46),-1);p[y+6:y+8,x+7:x+10]=(255,206,170)
    return p
def calendar(t):
    a,b=c['about'],c['fill'];n=3;st=(b-a)/n;u=(t-a)/st;m=int(cl(u,0,2));f=cl(u-m);im=CWALL.copy();x,y=52,128;q=page(m+1,int(31*cl(f/.74)));im[y+8:y+212,x+9:x+206]=(im[y+8:y+212,x+9:x+206]*.45).astype(np.uint8);im[y-3:y+199,x-3:x+199]=(24,12,12)
    fl=cl((f-.76)/.24) if m<2 else 0
    if fl>0:
        im[y:y+196,x:x+196]=page(m+2,0);h=int(150*(1-fl));sh=q[46:46+150];r=cv2.resize(sh,(196,max(1,h)),interpolation=0) if h>0 else None;im[y:y+46,x:x+196]=q[:46]
        if h>0:im[y+46:y+46+h,x:x+196]=(r*(1-.25*fl)).astype(np.uint8);im[y+46+h:y+49+h,x:x+196]=(110,84,70)
    else:im[y:y+196,x:x+196]=q
    for i in range(7):cx=x+16+i*27;im[y-9:y+7,cx:cx+4]=(40,30,34);im[y-9:y+6,cx+1:cx+3]=(214,214,222)
    dust(im,t);return im
# ------------------------------------------------ leaks
def leaksack(t):
    im=store(t,0,.8);x,y=112,int(STORE['slots'][6][1]+8);im=im;s=BITS['mid'];stand(im,(np.clip(s[0]*.9,0,255).astype(np.uint8),s[1]),x,y,.92);hx_,hy=x+34,y-30
    cv2.circle(im,(hx_,hy),5,(30,12,12),-1);cv2.circle(im,(hx_,hy),3,(250,244,230),-1);q=t-c['where'];yb=452
    L=lp(hy,yb,cl(q/.18)**2);stream(im,hx_+7,hy,L,t,3.2);r=lp(6,46,ss(t,c['where']+.1,c['leak']));k=((X-hx_-10)/r)**2+((Y-yb)/(r*.26))**2<1;im[k]=ramp(np.clip(.80-.004*(X-hx_)-.02*(Y-yb),0,.99),hx('a08c78 c8b8a4 e6dccc f6f1e6 fffdf6'),.8)[k];outl(im,k,(110,80,64));puffs(im,hx_+8,yb,(t*2)%1*.7,8,int(t*2),20);return im
def reddrop(im,x,y,r):
    cv2.line(im,(int(x),int(y-r*2)),(int(x),int(y)),(120,10,22),3);cv2.circle(im,(int(x),int(y)),int(r+1),(60,2,12),-1);cv2.circle(im,(int(x),int(y)),int(r),(196,22,38),-1);cv2.circle(im,(int(x-r*.35),int(y-r*.35)),max(1,int(r*.3)),(255,190,180),-1)
def gutleak(t):
    a,b=c['leak'],c['cam'];g=lp(9,21,ss(t,a+.1,b-.35));im=GROW[int(g)].copy();x0,y0=106,232;P=[(x0+5*math.sin(k*.05)+k*.12,y0+k) for k in range(0,230,5)];n=int(len(P)*cl((t-a+.15)/.9));p=np.array(P[:max(2,n)]).round().astype(np.int32)
    cv2.polylines(im,[p],False,(84,6,18),7);cv2.polylines(im,[p],False,(176,20,36),4);cv2.polylines(im,[p-[1,0]],False,(250,110,104),1)
    for i in range(3):
        u=((t-a)*.75+i/3)%1;j=u*(len(P)-1)
        if j<n:x,y=P[int(j)];reddrop(im,x,y,6)
    w=.5+.5*math.sin(t*8)+(g-15)*1.6;
    if t>c['first']:cv2.ellipse(im,(112,206),(int(44+6*w),int(40+6*w)),0,0,360,(40,6,10),5);cv2.ellipse(im,(112,206),(int(44+6*w),int(40+6*w)),0,0,360,(255,232,150),2)
    return im
GBG=bgd('0c0a18 141430 1e2248 2c3464 40508a',4,(150,250,110)).astype(np.uint8)
def _dim(a):g=(a@np.array([.3,.59,.11]))[...,None];return np.clip(g*np.array([.42,.44,.66])+np.array([8,8,24]),0,255).astype(np.uint8)
GD={k:(_dim(GUT[k][0]),GUT[k][1]) for k in('up','lo','sb')}
def _dmap(L):
    b=np.full((H,W),1e9);w=np.zeros((H,W));n=len(L)
    for i,(x,y) in enumerate(L):d=(X-x)**2+(Y-y)**2;k=d<b;b[k]=d[k];w[k]=i/(n-1)
    return w
WU,WL=_dmap(GUT['up_line']),_dmap(GUT['lo_line']);BLD=GUT['lo_line'][118]
def scopes(t):
    im=GBG.copy();u=ss(t,c['cam']+.45,c['below']+.05);l=ss(t,c['below']-.25,c['full']-.12);u=max(u,.02)
    for k in('sb','up','lo'):
        o=cv2.dilate(GD[k][1].astype(np.uint8),np.ones((3,3)))>0;im[o]=(8,4,14);a,m=GD[k];im[m]=a[m]
        if k!='sb':
            q=m&((WU if k=='up' else WL)<(u if k=='up' else l)+.02*(TL-.5));a=GUT[k][0];im[q]=np.clip(a[q]*1.05,0,255).astype(np.uint8)
    top=GUT['lo'][1]
    for L,k,st,z in((GUT['up_line'],u,(150,-12),0),(GUT['lo_line'],l,(147,534),1)):
        if z and l<=.001:continue
        n=max(2,int(k*(len(L)-1))+1);P=np.concatenate([[(L[0][0],st[1])],L[:n]]).round().astype(np.int32);cv2.polylines(im,[P],False,(8,8,14),8);cv2.polylines(im,[P],False,(52,60,76),5);cv2.polylines(im,[P-[1,1]],False,(140,156,172),1)
        x,y=P[-1];d=np.hypot(X-x,Y-y);kk=TL<.95*np.exp(-(d/24)**2);im[kk]=np.clip(im[kk]*.45+np.array([255,240,160])*.6,0,255).astype(np.uint8);cv2.circle(im,(int(x),int(y)),6,(10,10,16),-1);cv2.circle(im,(int(x),int(y)),4,(255,252,220),-1)
    x,y=BLD;w=(t*1.6)%1;cv2.circle(im,(int(x),int(y)),5,(60,2,12),-1);cv2.circle(im,(int(x),int(y)),4,(226,30,46),-1);cv2.circle(im,(int(x),int(y)),int(6+16*w),(255,110,110),1 if w>.5 else 2);return im
def arrowd(v,x,y,dy,t):
    y+=int(4*math.sin(t*9))*dy;P=np.array([(-6,-20),(6,-20),(6,0),(15,0),(0,18),(-15,0),(-6,0)])*np.array([1,dy])+[x,y];cv2.fillPoly(v,[P.astype(np.int32)],(255,220,100));cv2.polylines(v,[P.astype(np.int32)],True,(30,14,10),2)
# ------------------------------------------------ the film
KC=['still','think','room','your','iron','when','looks','then','stairs','now','flour','fills','great','open','bare','stop','keep','about','fill','ask','where','leak','cam','full',END]
def frame(t):
    t=float(t);sh=(0,0);p=None
    K=lambda ks:keys(t,ks)
    if t<c['still'] or t>=END:
        tt=t if t<c['still'] else t-DUR;th=.20 if t<c['still'] else .20;im=desk(tt if t<c['still'] else tt+0,th if t<c['still'] else .20,(t-c['so']-.05)/.42 if t<c['still'] else None,c['so']+.05);sh=shake(tt-.20,6)
        v,p=view(im,*[a+b for a,b in zip(K([(0,(150,262,1.30)),(.5,(150,256,1.20)),(c['so'],(150,262,1.16)),(c['still'],(152,318,1.26))]) if t<c['still'] else (150,262,1.30),(*sh,0))])
        if t<c['still']:LB(v,t,.32,c['so']-.04,'HIS BLOOD COUNT','IS PERFECT',None,GRN);LB(v,t,c['so'],c['still']+.0,'SO WHY','MORE IRON?',None,RED,30)
    elif t<c['think']:
        a=c['still'];b=ss(t,a+.12,a+.34);im=him(t,0,-10,brow=(.95*b,.75*b),gaze=(0,lp(-3.4,.4,b)),open=(.9+.15*b,.9+.15*b),mouth=.22*b);v,p=view(im,*K([(a,(150,190,1.16)),(c['think'],(150,184,1.32))]));LB(v,t,a-.6,c['think']-.04,'STILL TAKING','IRON?',None,RED)
    elif t<c['room']:
        a=c['think'];b=c['shop'];im=shop(t);v,p=view(im,*K([(a,(222,120,2.1)),(b-.25,(170,170,1.35)),(b+.1,(118,196,1.45)),(c['room']-.25,(124,250,1.55)),(c['room'],(214,250,2.0))]));LB(v,t,a+.12,b-.03,'THINK OF','A BAKERY',None,AMB);LB(v,t,b,c['room']-.12,'SHOP AT THE FRONT','FULL OF BREAD',None,AMB)
    elif t<c['your']:
        a=c['room'];im=store(t,9,ss(t,a+.05,a+.18));v,p=view(im,*K([(a,(150,230,1.75)),(a+.55,(150,240,1.14)),(c['your'],(150,232,1.24))]));LB(v,t,a+.12,c['your']-.05,'STORE AT THE BACK','FULL OF FLOUR',None,AMB)
    elif t<c['iron']:
        a,b=c['your'],c['bread'];im=cellbread(t,ss(t,b-.12,b+.30));v,p=view(im,*K([(a,(150,250,1.14)),(b,(150,252,1.26)),(c['iron'],(150,252,1.16))]));LB(v,t,a+.05,b-.05,'YOUR RED CELLS','',None,RED);LB(v,t,b,c['iron']-.04,'ARE THE BREAD','',None,AMB)
    elif t<c['when']:
        a=c['iron'];im=bigsack(t,t-a);v,p=view(im,*K([(a,(150,300,1.5)),(a+.4,(150,262,1.16)),(c['when'],(150,264,1.22))]));LB(v,t,a+.05,c['when']-.04,'IRON','IS THE FLOUR',None,AMB)
    elif t<c['looks']:
        a,e=c['when'],c['empt']
        def sk(j):
            q=(t-(a+.45+(8-j)*.17))/.26
            if q<=0:return {}
            if q>=1:return None
            return dict(dy=-10*math.sin(q*3.14),sc=1-.75*q,al=1-q)
        im=store(t,lit=lp(1,.55,ss(t,e,e+.6)),sackf=sk)
        for j in range(9):x,y=STORE['slots'][j];puffs(im,x,y-20,t-(a+.55+(8-j)*.17),9,j,24)
        v,p=view(im,*K([(a,(150,232,1.12)),(e,(150,236,1.18)),(c['looks'],(150,246,1.24))]));bars(v,t,a+.05);LB(v,t,a+.12,e-.05,'IRON RUNS SHORT','',None,RED);LB(v,t,e,c['looks']-.04,'STORES EMPTY','FIRST',None,RED)
    elif t<c['then']:
        a=c['looks'];im=shop(t);v,p=view(im,*K([(a,(146,226,1.12)),(c['then'],(128,218,1.24))]));bars(v,t);LB(v,t,a+.05,c['then']-.04,'THE SHOP STILL','LOOKS FINE',None,GRN)
    elif t<c['stairs']:
        a=c['then'];im=paledrop(t);v,p=view(im,*K([(a,(150,262,1.12)),(c['small'],(156,290,1.16)),(c['pale'],(164,304,1.24)),(c['stairs'],(166,306,1.28))]));bars(v,t);LB(v,t,a+.08,c['small']-.05,'NOW THE BREAD','COMES OUT...',None,RED,96);LB(v,t,c['small'],c['stairs']-.04,'SMALL','AND PALE',None,RED,96)
    elif t<c['now']:
        a,b=c['stairs'],c['tired']+.16
        if t<b:im=CLB['climb'][int(lp(3,11.9,cl((t-a)/(b-a))**.8))]['im']
        elif t<b+.42:im=CLB['slow'][min(5,int((t-b)/.07))]['im']
        else:im=CLB['tired'][int((t-b)*9)%8]['im']
        im=im.copy();dust(im,t,10,2);v,p=view(im,*K([(a,(150,250,1.12)),(b,(152,236,1.2)),(c['now'],(164,206,1.5))]));bars(v,t);LB(v,t,a+.05,c['now']-.04,'TIRED','ON THE STAIRS',None,RED)
        if t>b:edge(v,(120,20,30)) if int(t*3)%2 else None
    elif t<c['flour']:
        a=c['now'];t0=a+.42;st=.46;im,j=tablets(t,t0,st,4);v,p=view(im,*K([(a,(130,226,1.5)),(a+.4,(140,240,1.18)),(c['flour'],(146,244,1.24))]));bars(v,t);LB(v,t,a+.05,c['once']-.04,'NOW HE TAKES IRON','',None,GRN)
        j2=int((t-t0)//st+1) if t>=t0 else 0;LB(v,t,c['once'],c['flour']-.04,'ONCE A DAY','',None,GRN)
        if j2>0:daychip(v,t,['MON','TUE','WED','THU'],j2,t0+(j2-1)*st)
    elif t<c['fills']:
        a=c['flour'];im=intobread(t);v,p=view(im,*K([(a,(116,300,1.24)),(c['fills'],(156,302,1.14))]));bars(v,t);LB(v,t,a+.05,c['fills']-.04,'NEW FLOUR GOES','STRAIGHT TO BREAD',None,GRN)
    elif t<c['great']:
        a=c['fills']
        def lf(j):
            if j==99:return {}
            q=(t-(a-.02+(15-j)*.040))/.16
            return None if q<=0 else dict(dy=-26*(1-min(1,q))**2,sc=lp(.5,1,ss(q,0,1)),rot=20*(1-min(1,q)))
        im=shop(t,loaf=lf);v,p=view(im,*K([(a,(140,250,1.16)),(c['great'],(130,214,1.20))]));bars(v,t);LB(v,t,a+.05,c['great']-.04,'THE SHOP FILLS UP','',None,GRN)
    elif t<c['open']:
        a=c['great'];im=CLB['climb'][int((t-a)*30)%16]['im'].copy();dust(im,t,10,2)
        for i in range(5):y=int(200+i*34);x=int((150-(t-a)*500-i*60)%300);cv2.line(im,(x,y),(x+26,y),(214,236,228),1)
        v,p=view(im,*K([(a,(150,240,1.14)),(c['open'],(158,226,1.26))]));bars(v,t);LB(v,t,a+.04,c['open']-.03,'HE FEELS GREAT','',None,GRN)
    elif t<c['bare']:
        a=c['open'];im=shop(t,ss(t,a+.18,a+.75));v,p=view(im,*K([(a,(150,240,1.12)),(a+.3,(196,244,1.4)),(c['bare']-.12,(226,250,1.9)),(c['bare'],(238,250,2.6))]));bars(v,t);LB(v,t,a+.05,c['bare']-.08,'NOW OPEN','THE BACK DOOR',None,AMB)
    elif t<c['stop']:
        a=c['bare'];fl=1. if t>a+.55 else (.9 if int((t-a)*18)%3==1 else .12);im=store(t,0,fl);w=math.sin(t*2);x,y=STORE['bulb'];v,p=view(im,*K([(a,(150,250,1.3)),(a+.4,(150,236,1.12)),(c['stop'],(150,220,1.24))]));bars(v,t);LB(v,t,a+.08,c['stop']-.04,'THE SHELVES ARE','STILL BARE',None,RED)
    elif t<c['keep']:
        a,b,d=c['stop'],c['loss'],c['emp2']
        def lf(j):
            if j==99:return {} if t<d+.4 else None
            o=[5,14,2,9,12,0,7,11,3,15,6,1,13,4,10,8][j];q=t-(b+.28+o*.082)
            return {} if q<=0 else (None if q>.42 else dict(dy=30*q+900*q*q,rot=(-1)**j*260*q))
        im=shop(t,0,lf)
        q=t-b-.05
        if 0<=q<.5:reddrop(im,236,60+1200*q*q,9)
        sh=shake(t-d-.5,3);v,p=view(im,*[i+k for i,k in zip(K([(a,(150,238,1.12)),(b,(146,240,1.14)),(c['keep'],(132,232,1.22))]),(*sh,0))]);bars(v,t);bx=card(v,t-a-.04,'COUNT IS NORMAL','STOP THE IRON',298)
        if t>d+.45:cross(v,t-d-.45,*bx)
        LB(v,t,b+.02,c['keep']-.04,'ONE SMALL LOSS','',None,RED,96)
    elif t<c['about']:
        a=c['keep'];im,j=tablets(t,a+.12,.22,4);v,p=view(im,*K([(a,(140,240,1.18)),(c['about'],(150,250,1.30))]));bars(v,t);LB(v,t,a+.02,c['about']-.04,'KEEP GOING','',None,GRN)
    elif t<c['fill']:
        a=c['about'];im=calendar(t);v,p=view(im,*K([(a,(150,226,1.14)),(c['fill'],(150,230,1.20))]));bars(v,t);LB(v,t,a+.05,c['fill']-.04,'ABOUT 3 MORE','MONTHS',None,GRN)
    elif t<c['ask']:
        a=c['fill']
        def sk(j):
            q=(t-(a+.04+(8-j)*.075))/.16;return None if q<=0 else dict(dy=-40*(1-min(1,q))**2,sc=1.)
        im=store(t,sackf=sk)
        for j in range(9):x,y=STORE['slots'][j];puffs(im,x,y+4,t-(a+.18+(8-j)*.075),8,j+20,30)
        v,p=view(im,*K([(a,(150,250,1.18)),(c['ask'],(150,234,1.12))]));bars(v,t);LB(v,t,a+.05,c['ask']-.04,'FILL THE','BACK ROOM TOO',None,GRN)
    elif t<c['where']:
        a,h=c['ask'],c['hes'];b=ss(t,h,h+.25);im=him(t,0,-10,brow=(.35+.2*b,.35+.2*b),gaze=(3.2*math.sin((t-a)*3)*(1-b),1.2*(1-b)),worry=.55*b);v,p=view(im,*K([(a,(150,200,1.14)),(h,(150,190,1.22)),(c['where'],(150,186,1.42))]));LB(v,t,a+.05,h-.05,'ASK THE','BIGGER QUESTION',None,AMB);stat(v,t,h+.12,'61','HIS AGE',(255,190,70),73,28);LB(v,t,h,c['where']-.04,"HE'S 61",'',None,AMB)
    elif t<c['leak']:
        a=c['where'];im=leaksack(t);v,p=view(im,*K([(a,(130,372,1.5)),(c['leak']-.2,(140,402,1.68)),(c['leak'],(150,430,2.4))]));LB(v,t,a+.05,c['leak']-.06,'WHERE DID','THE FLOUR GO?',None,RED,30)
    elif t<c['cam']:
        a,b=c['leak'],c['first'];im=gutleak(t);v,p=view(im,*K([(a,(128,300,1.5)),(a+.4,(138,262,1.18)),(b,(126,250,1.32)),(c['cam'],(122,240,1.42))]));LB(v,t,a+.05,b-.05,'A SLOW LEAK','IN THE GUT',None,RED);LB(v,t,b,c['cam']-.04,'CAN BE THE FIRST','SIGN OF A CANCER',None,RED)
    elif t<c['full']:
        a=c['cam'];im=scopes(t);v,p=view(im,*K([(a,(150,262,1.10)),(c['above'],(154,196,1.42)),(c['below'],(152,300,1.18)),(c['full'],(152,316,1.16))]))
        LB(v,t,a+.05,c['above']-.04,'A CAMERA LOOKS','',None,(60,130,230));LB(v,t,c['above'],c['below']-.03,'FROM ABOVE','',None,(60,130,230));LB(v,t,c['below'],c['full']-.04,'AND FROM BELOW','',None,(60,130,230),30)
    else:
        a,b=c['full'],c['check'];d=ss(t,b+.02,b+.40);im=shop(t,d);v,p=view(im,*K([(a,(130,214,1.26)),(b-.05,(140,230,1.14)),(b+.3,(196,244,1.42)),(END,(230,250,1.95))]));bars(v,t,a+.05);LB(v,t,a+.05,b-.05,'A FULL SHOP','CAN FOOL YOU',None,AMB);LB(v,t,b,END-.04,'CHECK THE','STOREROOM',None,GRN)
    return cuts(v,t,C,KC)
if __name__=='__main__':main('emptystore',frame,DUR,sys.argv)
