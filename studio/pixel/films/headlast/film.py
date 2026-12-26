"""Headlast: bottom first, the widest part comes last. A stacking toy in a round felt door, and the same thing in a cut-away womb."""
import sys;sys.path[:0]=['/home/claude/px/vid/headlast','/home/claude/px/vid/slowdoor','/home/claude/px']
from kit import *
import kit
from facepe import paint
ME='/home/claude/px/vid/headlast/';pk=lambda n:pickle.load(open(ME+'a/'+n+'.pkl','rb'))
C,DUR=cues('headlast',dict(body=('his body',0,-.06),mid=('the midwife',0,-.10),stop=('stopped',0,-.05),left=('whats left',0,-.10),big=('biggest',0,-.10),head=('his head',0,-.05),most=('most babies',0,-.08),wide=('the head is',0,-.06),push=('it pushes',0,-.10),until=('until the',0,-.05),then=('then the',0,-.10),this=('this baby',0,-.10),br=('breach',0,-.08),bot=('his bottom',0,-.10),nar=('and thats',0,-.05),so=('so the door',0,-.06),card=('for that',0,-.05),now=('now here',0,-.05),here=('comes the head',0,-.06),fit=('it may',0,-.05),cord=('and beside',0,-.10),oxy=('thats his',0,-.06),stuck=('a stuck',0,-.06),time=('so the time',0,-.10),doc=('a trained',0,-.10),tr=('can try',0,-.10),two=('with two',0,-.10),half=('it works',0,-.10),plan=('if it',0,-.10),foot=('one foot',0,-.10),neck=('or the head',0,-.10),cs=('a caesarean',0,-.08),oth=('otherwise',0,-.08),team=('with a',0,-.06),end=('head first',1,-.10),opens=('opens the',0,-.05),last=('head last',0,-.08),some=('somebody',0,-.10)),tail=.95)
c=C;LOOP=round(DUR-.34,3);MINT=(60,196,160);AMB=(236,160,40);DR=(232,72,64)
CUTS=['body','mid','left','big','most','push','then','this','bot','here','time','doc','tr','two','half','plan','foot','neck','cs','oth','end','last','some',LOOP]
u8=lambda a:np.clip(a,0,255).astype(np.uint8);BMK=np.tile(B8+.5,(66,38))[:H,:W];XF,YF=X_.astype(np.float32),Y_.astype(np.float32);RN=np.random.default_rng(5).random((120,4))
TOY=pk('toy');RG=pk('ring');BIG=pk('big');RO=pk('roll');HD=pk('hands')
PP=pickle.load(open('/home/claude/px/vid/slowdoor/a/people.pkl','rb'));ROOM=pickle.load(open('/home/claude/px/vid/slowdoor/a/room.pkl','rb'))['wall_day'];CLOTH=pickle.load(open('/home/claude/px/vid/slowdoor/a/misc.pkl','rb'))['belly'];CLN=pickle.load(open('/home/claude/px/vid/tabletfortwo/a/clin.pkl','rb'))['im']
N_=lambda s,k,a=1.:noise(H,W,s,k,a)
def paste(im,s,x0,y0,f=None,keep=None):
    x0,y0=int(round(x0)),int(round(y0));h,w=s.shape[:2];a,b=max(0,-x0),max(0,-y0);e,d=min(w,im.shape[1]-x0),min(h,im.shape[0]-y0)
    if e<=a or d<=b:return
    q=s[b:d,a:e];k=q[...,3]>0
    if keep is not None:k=k&keep[y0+b:y0+d,x0+a:x0+e]
    T=im[y0+b:y0+d,x0+a:x0+e];T[k]=q[...,:3][k] if f is None else u8(T[k]*f)
def lay(im,a,dy=0):
    if dy:a=np.roll(a,int(dy),0)
    k=a[...,3]>0;im[k]=a[...,:3][k]
def arr(im,x,y,dx,dy,s=1.,col=(255,214,90)):
    n=math.hypot(dx,dy)+1e-6;dx,dy=dx/n,dy/n;p=lambda a,b:(x+(a*dx-b*dy)*s,y+(a*dy+b*dx)*s);q=[np.array([p(10,0),p(0,-8),p(0,-3),p(-10,-3),p(-10,3),p(0,3),p(0,8)]).round().astype(np.int32)];cv2.polylines(im,q,True,(24,8,16),4);cv2.fillPoly(im,q,col)
def text2(v,x,y,s,col,ol=(26,12,34),f=32):
    for a,b in((-2,0),(2,0),(0,-2),(0,2),(2,2)):txt(v,(x+a,y+b),s,VT(f),ol,'mm')
    txt(v,(x,y),s,VT(f),col,'mm')
def dims(v,x0,x1,y,col):
    x0,x1,y=int(x0),int(x1),int(y)
    if x1-x0<14:return
    cv2.line(v,(x0,y),(x1,y),(20,8,22),6);cv2.line(v,(x0,y),(x1,y),col,2)
    for x,s in((x0,1),(x1,-1)):cv2.fillPoly(v,[np.array([(x-s*2,y),(x+s*8,y-6),(x+s*8,y+6)],np.int32)],(20,8,22));cv2.fillPoly(v,[np.array([(x,y),(x+s*6,y-4),(x+s*6,y+4)],np.int32)],col)
def tick(v,x,y,k,col=(110,240,190),s=1.):
    if k<=0:return
    p=[(x,y+6*s),(x+6*s,y+13*s),(x+18*s,y-3*s)];q=[p[0]]+([(lp(p[0][0],p[1][0],k/.4),lp(p[0][1],p[1][1],k/.4))] if k<.4 else [p[1],(lp(p[1][0],p[2][0],(k-.4)/.6),lp(p[1][1],p[2][1],(k-.4)/.6))]);q=[np.array(q).round().astype(np.int32)];cv2.polylines(v,q,False,(16,10,26),8);cv2.polylines(v,q,False,col,4)
def motes(im,t,n=26,col=(255,250,226)):
    for i in range(n):
        a,b,e,f=RN[(i*7+3)%120];x=int((a*W+i*31+t*7*(1+e))%W);y=int(lp(30,500,b)+5*math.sin(t*.8+f*6));im[y:y+1+(i%5==0),x:x+1+(i%4==0)]=col
def stamp(v,q,s,y,col=(214,48,60)):
    k=ss(q,0,.12)
    if k<=0:return
    w=int((len(s)*19+26)*k);v[y-20:y+28,137-w//2:141+w//2]=(20,8,22);v[y-24:y+24,135-w//2:135+w//2]=col;v[y-21:y-19,139-w//2:131+w//2]=(255,190,170);v[y+18:y+20,139-w//2:131+w//2]=(255,190,170)
    if k>.8:text2(v,135,y,s,(255,246,228),tuple(int(z*.4) for z in col),48)
# ---------- score: how wide the door is, against how wide the head is
HWID=94
def hud(v,k,t0=-9,t=0):
    y=int(lp(-60,22,ss(t,t0,t0+.2)))
    if y<0:return
    x,w,h=13,244,48;ok=k>.97;v[y+3:y+h+3,x+3:x+w+3]=(14,10,30);v[y-1:y+h+1,x-1:x+w+1]=(14,10,30);v[y:y+h,x:x+w]=(38,34,78);v[y:y+2,x:x+w]=(130,120,210)
    m=x+w//2;g=int(HWID*k/2*.98)+1;a,b=y+27,y+42;v[a-1:b+1,x+6:x+w-6]=(12,8,24);v[a:b,x+7:x+w-7]=(250,214,120) if ok else (96,70,140)
    for s in(-1,1):                                 # two sliding leaves
        X0,X1=(x+7,m-g) if s<0 else (m+g,x+w-7);v[a:b,X0:X1]=(44,150,170);v[a:a+2,X0:X1]=(140,226,230);v[b-2:b,X0:X1]=(20,84,104);e=X1-2 if s<0 else X0;v[a:b,e:e+2]=(226,250,246)
        hx_=m+s*HWID//2;col=(110,240,190) if ok else (255,150,120);v[a-5:b+3,hx_-2:hx_+3]=(12,8,24);v[a-4:b+2,hx_-1:hx_+2]=col
    txt(v,(x+8,y+14),'DOOR',VT(32),(150,232,236),'lm');txt(v,(m,y+13),'HEAD',VT(32),(110,240,190) if ok else (255,170,140),'mm')
    if ok:tick(v,x+w-32,y+10,1.,s=.85)
# ---------- backgrounds
def _wall(pal,star,seed=2):
    im=ramp(np.clip(.50+.03*N_(24,seed)+.015*N_(2,4)-.0006*(YF-200)-.0006*(XF-100),0,.99),pal,.9).astype(np.uint8)
    for j in range(11):
        for i in range(7):
            x,y=int(i*52+(j%2)*26-6),int(j*50+14)
            if (i+j)%3==0:d=(XF-x)**2+(YF-y)**2<64;e=(XF-x-4)**2+(YF-y+2)**2<46;im[d&~e]=star
            else:
                r=np.hypot(XF-x,YF-y);an=np.arctan2(YF-y,XF-x);im[r<2.6+2.0*np.cos(5*an+1.57)]=star
    return im
BLUE=_wall(hx('24507a 3a6e98 5890b4 7aaeca 9cc8da c0dfe8'),(226,240,238));PEACH=_wall(hx('a8604c c67c60 dc9a78 ecb894 f6d0b0 fce6d0'),(255,240,214),5)
DEEP=bgd('0c1026 141c3e 20305c 30487e 48689c',5,(90,130,150)).astype(np.uint8)[:H,:W]
# ---------- the toy box: a shelf with a round felt door
CX_,CY_=150,268
def _box():
    im=PEACH.copy();v=.52+.05*N_(14,6,5)+.02*N_(1.6,3)
    P=hx('08303c 0e4a58 186a78 2a8c96 50b0b0 88d0c8 c4ece0');tone=lambda q:ramp(np.clip(q,0,.99),P,.85).astype(np.uint8)
    k=(XF>34)&(XF<266)&(YF>300)&(YF<492);im[k]=tone(.16+.05*N_(20,8)-.0006*(YF-300)+.0010*(150-XF))[k]
    for x0,x1 in((18,40),(260,282)):k=(XF>=x0)&(XF<x1)&(YF>296)&(YF<500);im[k]=tone(v+.10-.02*(XF-x0))[k];im[296:500,x0]=(12,20,34);im[296:500,x1]=(12,20,34)
    k=(YF>=232)&(YF<300)&(np.abs(XF-150)<116+(YF-232)*.28);im[k]=tone(v+.20-.0010*(XF-60)+.0006*(YF-232))[k];e=k&(cv2.erode(k.astype(np.uint8),np.ones((3,3)))==0);im[e]=(12,20,34)
    k=(YF>=300)&(YF<314)&(np.abs(XF-150)<136);im[k]=tone(v-.12)[k];im[299:301,15:286]=(196,240,230);im[314:316,14:287]=(8,14,28);k=(YF>=316)&(YF<326)&(np.abs(XF-150)<112);im[k]=u8(im[k]*.55)
    k=((XF-150)/92)**2+((YF-470)/22)**2<1;im[k]=ramp(np.clip(.62-.012*(YF-455)-.002*(XF-120)+.04*N_(3,6),0,.99),hx('3c1450 5e2474 843c98 aa60b8 cc90d4 ecc4ee'),.85).astype(np.uint8)[k];return im
BOX=_box();EL=np.hypot(XF-CX_,(YF-CY_)/.30);TH=np.arctan2((YF-CY_)/.30,XF-CX_)
FELT=hx('4a0a20 7a1630 a82a3c d04a4a ea7460 f8a484 fdd2b4')
def door(im,r):
    """felt petals like an iris; r = half width of the opening"""
    R=62;k=(EL<R)&(EL>=r);q=((TH+.022*(EL-r)+math.pi)/(2*math.pi)*14)%1;v=.62-.16*np.sin(TH+.6)-.35*(np.abs(q-.5)>.44)-.22*np.exp(-(EL-r)/3.)+.10*q+.03*N_(1.5,4);a=ramp(np.clip(v,0,.99),FELT,.85).astype(np.uint8);im[k]=a[k];im[(EL>=R)&(EL<R+3)]=(250,220,130);im[(EL>=R+3)&(EL<R+5)]=(14,16,30);k=EL<r;im[k]=(18,8,26);im[k&(YF<CY_-r*.12)]=(44,18,44);im[(EL>=r-1.2)&(EL<r+.6)]=(28,6,20)
def toyset(oy,rz,r,ox=0.,bodyw=30.):
    """oy = height of the toy's middle; what lies below the shelf shows in the box"""
    im=BOX.copy();door(im,r);T=TOY['big'][int(round(rz/15))%24]
    if T.shape[2]==4:
        dx=XF-CX_;rr=min(r,bodyw);lim=CY_+.30*np.sqrt(np.clip(rr*rr-dx*dx,0,None))+1;up=YF<np.where(np.abs(dx)<rr,lim,CY_+1);down=(YF>316)&(YF<492)
        if oy>190:sh=(EL>r)&(EL<62)&(np.hypot(XF-CX_-10,(YF-CY_-3)/.32)<44)&(BMK<.5);im[sh]=u8(im[sh]*.6)
        paste(im,T,CX_-120+ox,oy-120,keep=up|down)
    return im
JAM=266.
def hook(t):
    J=.34;r=33.
    if t<J:oy=lp(96,JAM,(cl((t+.10)/(J+.10)))**1.7);r=33
    else:q=t-J;oy=JAM-9*math.exp(-q*8)*abs(math.sin(q*22));r=33+3*math.exp(-q*9)*math.sin(q*40)
    im=toyset(oy,0,r,1.5*math.sin((t-J)*30)*math.exp(-(t-J)*5) if t>J else 0);motes(im,t);q=t-J
    if 0<=q<.4:
        for i in range(9):a=i*.75;d=52+120*q;cv2.circle(im,(int(150+math.cos(a)*d),int(268+math.sin(a)*d*.3-30*q)),2+(i%2),(255,236,200),-1)
    dx,dy=shake(q,6);v,p=view(im,*[a+b for a,b in zip(keys(t,[(0,(150,238,1.12)),(J,(150,250,1.2)),(c['body'],(150,252,1.32))]),(dx,dy,0))]);LB(v,t,.04,c['body']-.03,'HIS FEET','ARE OUT',None,AMB);hud(v,.62,.42,t);return v
# ---------- cut-away close at the door
def cordim(im,t,sq,o2):
    """the cord running down beside the head, pinched at the rim. sq 0..1"""
    n=CORDS[int(round(sq*6))];d,s,w=n;k=d<w;u=d/w;v=.80-.55*u**2+.05*np.sin(s*90);a=ramp(np.clip(v,0,.99),hx('5a3a5c 8a6480 b890a4 dcbcc4 f2dcd8 fff6ee'),.8).astype(np.uint8);im[d<w+1.6]=(28,8,30);im[k]=a[k];z=(s*7.+.34*SGN*u)%1
    for z0,w_,pal in((.20,.13,hx('401040 2c3a94 4c66c8 88a4e8')),(.52,.075,hx('500a24 a01c34 d83c4c f88a80')),(.72,.075,hx('500a24 a01c34 d83c4c f88a80'))):   # vessels wind round the jelly
        e=np.abs(z-z0)/w_;q=k&(e<1)&(u<.93);im[q]=ramp(np.clip(.95-.5*e-.45*u**2,0,.99),pal,.7).astype(np.uint8)[q]
    for i in range(11):                             # oxygen beads riding down the cord
        f=(i/11+t*.22*(1-.0*sq))%1 if sq<.5 else (i/11*.52+.02*math.sin(t*3+i))
        x,y=CPT[int(f*199)];g=o2 if f>.56 else 1.
        if BMK[int(y)%8,(i*3)%8]<g*1.2 and 0<y<H:cv2.circle(im,(int(x),int(y)),4,(26,10,40),-1);cv2.circle(im,(int(x),int(y)),3,(150,240,255),-1);im[int(y)-1,int(x)-1]=(255,255,255)
CPT=bez([(286,96),(262,214),(196,226),(202,296),(180,328),(177,346),(179,380),(181,440),(176,520)],200);_d,_s=polyd(XF.astype(float),YF.astype(float),CPT)[:2];_s=_s/max(1e-6,_s.max());_i=np.clip((_s*199).astype(int),1,198);_t=np.array(CPT)[_i+1]-np.array(CPT)[_i-1];SGN=np.sign((XF-np.array(CPT)[_i][...,0])*_t[...,1]-(YF-np.array(CPT)[_i][...,1])*_t[...,0]);CORDS=[(_d,_s,10.5-7*q*np.exp(-((YF-332)/22.)**2)) for q in np.linspace(0,1,7)]
def ring(t,key,k,dy=0,cord=None):
    im=DEEP.copy();motes(im,t,20,(150,170,220));L=RG[key];lay(im,L[int(round(cl(k)*(len(L)-1)))],dy)
    if cord:cordim(im,t,*cord)
    return im
def body(t):
    im=ring(t,'stuck',.5+.5*math.sin(t*5));v,p=view(im,*keys(t,[(c['body'],(150,300,1.45)),(c['mid'],(150,292,1.62))]));hud(v,.62);LB(v,t,c['body']+.04,c['mid']-.03,'HIS BODY','IS OUT',None,AMB);return v
_fc={}
def face(t,kind,smile,worry,gaze=(0,0)):
    bl=(t%2.7)<.10;key=(kind,round(smile*8),round(worry*8),bl,gaze)
    if key not in _fc:
        d=PP['face'][0];a=paint(d['ims'][kind],d['P'],d['face'],.10 if bl else 1.,key[2]/8,gaze,1.,0.,key[1]/8,0.,.12);b=ROOM.copy() if kind=='rose' else BLUE.copy();b=cv2.resize(cv2.resize(b,(75,130),interpolation=cv2.INTER_AREA),(W,H),interpolation=0);b[d['m']]=a[d['m']];_fc[key]=b
    return _fc[key].copy()
def mid(t):
    s=c['stop'];k=ss(t,s-.25,s+.45);im=face(t,'emer',.62*(1-k),.5*k,(0,-.16*round(k)));v,p=view(im,*keys(t,[(c['mid'],(150,232,1.14)),(s,(150,226,1.24)),(c['left'],(150,214,1.5))]));hud(v,.62);LB(v,t,c['mid']+.05,c['left']-.03,'THE MIDWIFE HAS','STOPPED SMILING',None,DR);return v
def left(t):
    q=t-c['left'];tug=max(0,math.sin(q*13));im=toyset(JAM+3*tug,0,33+1.5*tug,1.5*math.sin(q*26));v,p=view(im,*keys(t,[(c['left'],(150,300,1.7)),(c['big'],(150,262,1.55))]));hud(v,.62);LB(v,t,c['left']+.04,c['big']-.03,"WHAT'S LEFT?",'',None,AMB);return v
def big(t):
    b=c['head'];im=ring(t,'stuck',.5+.5*math.sin(t*5));v,p=view(im,*keys(t,[(c['big'],(150,300,1.5)),(b,(150,276,1.72)),(c['most'],(150,272,1.8))]));hud(v,.62);k=ss(t,c['big']+.25,c['big']+.55);x0,y=p(92,286);x1,_=p(190,286);m=(x0+x1)/2;dims(v,lp(m,x0,k),lp(m,x1,k),y-34,(255,214,90));LB(v,t,c['big']+.05,b-.03,'THE BIGGEST PART','',None,DR);LB(v,t,b,c['most']-.03,'HIS HEAD','',None,DR);return v
# ---------- head first
def womb(t,key,wall=None):
    im=(BLUE if wall is None else wall).copy();motes(im,t);lay(im,BIG[key][(0,1,2,3)[int(t*2.4)%4]]['im'],round(1.2*math.sin(t*1.7)));return im
def most(t):
    w=c['wide'];im=womb(t,'cep');v,p=view(im,*keys(t,[(c['most'],(134,250,1.75)),(c['most']+.4,(136,244,1.12)),(w-.1,(138,262,1.18)),(w+.4,(150,318,1.8)),(c['push'],(150,322,1.9))]));hud(v,.04)
    if t>w:
        k=ss(t,w+.1,w+.4);x0,y=p(103,336);x1,_=p(197,336);m=(x0+x1)/2;dims(v,lp(m,x0,k),lp(m,x1,k),y,(110,240,190))
    LB(v,t,c['most']+.06,w-.03,'MOST BABIES','COME HEAD FIRST',None,MINT);LB(v,t,w,c['push']-.03,'THE HEAD IS','WIDE AND FIRM',None,MINT);return v
def push(t):
    a=c['push'];u=c['until'];q=t-a;k=.18*ss(t,a+.2,a+.6)+.27*ss(t,a+.95,u)+.55*ss(t,u+.15,c['then']-.35);im=ring(t,'head',k)
    pw=.5+.5*math.sin(q*7)
    for x in(112,150,188):arr(im,x,196+8*pw-(8 if x!=150 else 0),0,1,1.3,(255,214,90))
    if k>.2:
        for s in(-1,1):arr(im,150+s*(66+7*pw),372,s,-.15,1.1,(110,240,190))
    v,p=view(im,*keys(t,[(a,(150,270,1.2)),(u,(150,308,1.42)),(c['then'],(150,316,1.55))]));hud(v,k);LB(v,t,a+.05,u-.03,'IT PUSHES ON THE','DOOR OF THE WOMB',None,AMB);LB(v,t,u,c['then']-.03,'UNTIL IT OPENS','WIDE ENOUGH',None,MINT);return v
def fall(t,a):
    """toy, head first, through the open door; a = start"""
    q=t-a;g=q/.62;oy=lp(150,408,cl(g)**1.8);oy-=10*math.exp(-(q-.62)*7)*abs(math.sin((q-.62)*16)) if q>.62 else 0;return toyset(oy,180,52+2*math.sin(q*9),0,52. if oy<330 else 26.)
def then(t):
    a=c['then'];q=t-a;im=fall(t,a+.1);motes(im,t)
    if .72<q<1.1:
        for s in(-1,1):cv2.ellipse(im,(150+s*int(50+60*(q-.72)),462),(9,5),0,0,360,(236,200,240),-1)
    v,p=view(im,*keys(t,[(a,(150,246,1.18)),(a+.5,(150,262,1.12)),(c['this'],(150,282,1.18))]));hud(v,1.);LB(v,t,a+.06,c['this']-.03,'THEN THE REST','USUALLY FOLLOWS',None,MINT,86);return v
# ---------- breech
def this(t):
    b=c['br'];a=c['this'];im=womb(t,'bre');
    v,p=view(im,*keys(t,[(a,(150,190,1.8)),(a+.9,(140,236,1.3)),(c['bot'],(138,246,1.12))]));hud(v,.04);LB(v,t,a+.06,b-.03,'THIS BABY SAT THE','OTHER WAY UP',None,AMB);stamp(v,t-b,'BREECH',392);return v
def bot(t):
    a=c['bot'];n=c['nar'];s=c['so'];k=.35*ss(t,a+.2,n)+.65*ss(t,s,c['card']-.1);im=ring(t,'bot',k);v,p=view(im,*keys(t,[(a,(150,282,1.25)),(n,(150,318,1.6)),(s,(150,322,1.62)),(c['here'],(150,318,1.45))]));hud(v,.62*k)
    if n<t<s:
        g=ss(t,n,n+.25);y=342;x0,yy=p(150-30,y);x1,_=p(150+30,y);m=(x0+x1)/2;dims(v,lp(m,x0,g),lp(m,x1,g),yy,(255,214,90))
        for sx in(-49,49):
            x,y0=p(150+sx,262)
            for y in range(int(y0),int(yy)+20,8):v[y:y+4,int(x)-1:int(x)+1]=(110,240,190)
        text2(v,m,p(150,262)[1]-6,'HEAD',(110,240,190))
    LB(v,t,a+.05,n-.03,'HIS BOTTOM','CAME FIRST',None,AMB);LB(v,t,n,s-.03,"THAT'S NARROWER",'',None,AMB);LB(v,t,s,c['card']-.03,'THE DOOR OPENED','ENOUGH FOR THAT',None,AMB)
    if t>c['card']:
        b=card(v,t-c['card'],'THE HARD PART','IS OVER',300)
        if t>c['now']-.02:cross(v,t-c['now']+.02,*b)
    return v
def here(t):
    a=c['here'];f=c['fit'];e=c['cord'];o=c['oxy'];s=c['stuck'];sq=ss(t,s+.1,s+.75);o2=1-ss(t,s+.4,s+1.1);dy=round(-42*(1-ss(t,a-.05,a+.55))) if t<e else 0
    im=ring(t,'stuck',.5+.5*math.sin(t*6)*(t>f),dy,None if t<e else(sq,o2));v,p=view(im,*keys(t,[(a,(150,262,1.3)),(f,(150,292,1.5)),(e-.05,(150,296,1.6)),(e+.3,(178,284,1.4)),(o,(186,292,1.55)),(s,(180,312,1.8)),(c['time'],(178,322,2.05))]));hud(v,.62)
    if f<t<e:
        k=ss(t,f,f+.25);x0,y=p(92,292);x1,_=p(190,292);m=(x0+x1)/2;dims(v,lp(m,x0,k),lp(m,x1,k),y-30,(255,110,100));x0,y=p(121,352);x1,_=p(179,352);m=(x0+x1)/2;dims(v,lp(m,x0,k),lp(m,x1,k),y,(255,214,90))
    if t>s+.05:                                     # pinch arrows
        x,y=p(180,332);r=22+5*math.sin(t*9);arr(v,x+r+8,y+5,-1,-.2,1.2,(255,120,100));arr(v,x-r-8,y-10,1,.35,1.2,(255,120,100))
    if t>o:                                         # oxygen lamps
        k=ss(t,o,o+.15);x=int(lp(-60,13,k));y=78;v[y:y+34,max(0,x):x+132]=(14,10,30);v[y+1:y+32,max(0,x+1):x+130]=(38,34,78);txt(v,(x+7,y+16),'OXYGEN',VT(32),(170,240,255) if o2>.5 else (150,130,170),'lm')
        for i in range(3):cv2.circle(v,(x+92+i*13,y+16),5,(14,10,30),-1);cv2.circle(v,(x+92+i*13,y+16),4,(150,240,255) if o2>(2-i)*.33+.02 else (74,62,104),-1)
    LB(v,t,a+.05,f-.03,'NOW HERE COMES','THE HEAD',None,DR);LB(v,t,f,e-.03,'AND IT MAY','NOT FIT',None,DR);LB(v,t,e+.03,o-.03,'BESIDE IT RUNS','THE CORD',None,AMB);LB(v,t,o,s-.03,"THAT'S HIS OXYGEN",'',None,MINT);LB(v,t,s,c['time']-.03,'A STUCK HEAD','SQUEEZES IT',None,DR);return v
# ---------- weeks before
def cal(t):
    a=c['time'];q=t-a;im=BLUE.copy();motes(im,t);x0,y0,w,h=44,104,212,244;im[y0+7:y0+h+7,x0+7:x0+w+7]=u8(im[y0+7:y0+h+7,x0+7:x0+w+7]*.5);im[y0-2:y0+h+2,x0-2:x0+w+2]=(20,14,40);im[y0:y0+h,x0:x0+w]=(250,242,222);im[y0:y0+36,x0:x0+w]=(104,74,184);im[y0:y0+3,x0:x0+w]=(190,166,240)
    for x in range(x0+22,x0+w-10,42):im[y0-10:y0+9,x:x+6]=(20,14,40);im[y0-8:y0+7,x+1:x+4]=(226,230,240)
    k=ss(q,.35,1.25);cur=34-k*24;g=lambda i:(x0+20+(i%7)*29,y0+58+(i//7)*39)
    for i in range(35):
        x,y=g(i);past=i>cur+.5;im[y-14:y+15,x-12:x+13]=(224,208,190) if not past else (206,190,226);im[y-13:y+14,x-11:x+12]=(255,250,236) if not past else (226,212,240)
    T=TOY['small'][0];x,y=g(34);paste(im,cv2.resize(T,None,fx=.42,fy=.42,interpolation=0),x-20,y-19)
    for i in range(int(cur)+1,34):x,y=g(i);arr(im,x,y,-1,0,.62,(150,110,220))
    i=int(round(cur));x,y=g(i);r=15+3*max(0,math.sin(t*9))*(k>=1);cv2.circle(im,(x,y),int(r)+2,(20,14,40),2);cv2.circle(im,(x,y),int(r),(228,60,70),3)
    v,p=view(im,*keys(t,[(a,(196,300,1.75)),(a+.55,(160,250,1.16)),(c['doc'],(150,232,1.2))]));hud(v,0.);LB(v,t,a+.06,c['doc']-.03,'THE TIME TO ACT','IS WEEKS BEFORE',None,MINT);return v
# ---------- the turn
def _stand(im,key,i,x,y,s=1.):a,m=PP[key][i];a=np.dstack([a,m.astype(np.uint8)*255]);a=cv2.resize(a,None,fx=s,fy=s,interpolation=0);paste(im,a,x-100*s+6,y-388*s+4,.6);paste(im,a,x-100*s,y-388*s)
def doc(t):
    a=c['doc'];im=ROOM.copy();motes(im,t,30,(255,240,200));k=ss(t,a-.05,a+.35);_stand(im,'doc',5,176+150*(1-k),760+round(.8*math.sin(t*2)),1.62);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['tr'],(150,232,1.35))]));hud(v,0.);LB(v,t,a+.05,c['tr']-.03,'A TRAINED','DOCTOR',None,MINT);return v
def hnd(im,o,x,y,sh=8):kx,ky=o['k'];paste(im,o['im'],x-kx+sh*.6,y-ky+sh,.6);paste(im,o['im'],x-kx,y-ky)
def _belly():
    """round clothed belly from above, the baby just guessed through the cloth"""
    im=CLOTH.astype(float);r=np.hypot((XF-150)/150,(YF-226)/176);z=np.sqrt(np.clip(1-(r/1.04)**2,0,1));l=np.clip(.52+.50*z-.26*((XF-150)/150+(YF-226)/176)*r,.30,1.10);l=np.where(r>1.04,.46+.10*np.clip(r-1.04,0,1),l);l=np.floor(l*14+BMK*.9)/14;im=u8(im*l[...,None]*np.array([.92,1.,1.]));b=BIG['bre'][0];a=np.dstack([b['im'][...,:3],b['b'].astype(np.uint8)*255]);a=cv2.warpAffine(a,np.float32([[.72,0,42],[0,.72,42]]),(W,H),flags=0);k=a[...,3]>0;q=k&(BMK<.34);im[q]=u8(im[q]*.35+a[q][:,:3]*.65);e=k&~(cv2.erode(k.astype(np.uint8),np.ones((3,3)))>0)&(BMK<.7);im[e]=(255,240,190);return im
CLOTH=_belly()
def tr(t):
    q=t-c['tr'];a=ss(q,.0,.24);b=ss(q,.10,.34);im=CLOTH.copy();motes(im,t);pr=math.sin(max(0,q-.35)*8)*(q>.35);m=ss(q,.4,1.0)
    hnd(im,HD['R',(0,20,40)[int(m*2.4)]],214+(1-b)*70,238-16*m+(1-b)*170+2*pr,8+20*(1-b));hnd(im,HD['L',(-40,-20,0)[2-int(m*2.4)]],96-(1-a)*70,232+16*m+(1-a)*170-2*pr,8+20*(1-a));v,p=view(im,*keys(t,[(c['tr'],(150,250,1.12)),(c['two'],(150,240,1.3))]));hud(v,0.);LB(v,t,c['tr']+.05,c['two']-.03,'CAN TRY','TO TURN HIM',None,MINT);return v
def two(t):
    a=c['two'];e=c['half'];k=ss(t,a+.10,e-.22);i=int(round(k*30));im=BLUE.copy();motes(im,t);o=RO[i];lay(im,o['im']);st=math.sin(math.pi*k);rx,ry=108+17*st,132-6*st
    for nm,an in(('bot',lp(-52,24,ss(k,.30,.95))),('head',lp(62,150,ss(k,.12,.85)))):
        ks=[z[1] for z in HD if z[0]==nm];kk=min(ks,key=lambda x:abs(x-an));hnd(im,HD[nm,kk],135+math.cos(math.radians(an))*rx,224-math.sin(math.radians(an))*(ry if an>0 else ry*.86)+1.2*math.sin(t*5),6)
    if .05<k<.95:
        for x,y in(o['head'],o['bot']):dx,dy=x-150,y-240;arr(im,x+dy*.42,y-dx*.42,dy,-dx,1.1,(255,226,120))
    v,p=view(im,*keys(t,[(a,(150,244,1.25)),(e,(142,240,1.13))]));hud(v,0.);LB(v,t,a+.05,e-.03,'WITH TWO HANDS','ON HER BELLY',None,MINT,386);return v
def _shelf():
    im=PEACH.copy()
    for y in(214,322):im[y+8:y+20,24:284]=u8(im[y+8:y+20,24:284]*.6);im[y-2:y+12,16:284]=(12,20,34);im[y:y+10,18:282]=(42,140,150);im[y:y+2,18:282]=(170,232,224);im[y+8:y+10,18:282]=(14,74,88)
    return im
SHELF=_shelf()
def half(t):
    a=c['half'];q=t-a;im=SHELF.copy();motes(im,t);good=(1,3,4,6,8)
    for i in range(10):
        x,y=44+(i%5)*53,(188 if i<5 else 296);k=ss(q,.22+.09*good.index(i),.52+.09*good.index(i)) if i in good else 0;T=TOY['small'][int(round(k*12))];hop=22*math.sin(math.pi*k)
        if i in good and k>=1:e=((XF-x)/25)**2+((YF-y+4)/40)**2<1;im[e&(BMK<.6)]=(190,240,206)
        paste(im,T,x-48+3,y-48-hop+3,.6);paste(im,T,x-48,y-48-hop+(0 if k>.5 else -2))
        if k>=1:tick(im,x+8,y-34,1.,s=.7)
    v,p=view(im,*keys(t,[(a,(150,252,1.12)),(c['plan'],(150,250,1.17))]));hud(v,0.);LB(v,t,a+.05,c['plan']-.03,'IT WORKS ABOUT','HALF THE TIME',None,AMB);return v
# ---------- the plan
def plan(t):
    a=c['plan'];q=t-a;im=CLN[0 if q<.3 else 2 if int(t*7)%3 else 1].copy();im[10:140,76:194]=(20,14,40);im[13:137,79:191]=(250,242,222);im[13:35,79:191]=(104,74,184)
    for i,f in enumerate((.35,.6,.85)):
        y=58+i*30;im[y-7:y+7,88:102]=(60,46,90);im[y-5:y+5,90:100]=(255,250,236);w=int(66*ss(q,f,f+.2));im[y-2:y+2,110:110+w]=(120,104,150);tick(im,89,y-5,ss(q,f+.15,f+.3),(40,180,130),.7)
    motes(im,t,14);v,p=view(im,*keys(t,[(a,(150,232,1.14)),(c['foot'],(150,196,1.32))]));LB(v,t,a+.05,c['foot']-.03,"IF IT DOESN'T,",'THEY PLAN',None,AMB);return v
def circ(im,x,y,r,t,col=(255,226,110)):cv2.ellipse(im,(int(x),int(y)),(int(r),int(r)),t*90,0,300,(24,8,26),5);cv2.ellipse(im,(int(x),int(y)),(int(r),int(r)),t*90,0,300,col,2)
def foot(t):
    a=c['foot'];im=womb(t,'foot',PEACH);circ(im,136,372,lp(60,28,ss(t,a+.2,a+.5)),t);v,p=view(im,*keys(t,[(a,(140,250,1.2)),(a+.5,(142,320,1.6)),(c['neck'],(142,326,1.7))]));hud(v,0.);LB(v,t,a+.05,c['neck']-.03,'ONE FOOT','HANGING LOW',None,DR);return v
def neck(t):
    a=c['neck'];im=womb(t,'ext',PEACH);circ(im,170,192,lp(90,58,ss(t,a+.2,a+.5)),t);v,p=view(im,*keys(t,[(a,(150,240,1.2)),(a+.5,(156,206,1.5)),(c['cs'],(156,204,1.62))]));hud(v,0.);LB(v,t,a+.05,c['cs']-.03,'OR THE HEAD','TIPPED BACK',None,DR);return v
def cs(t):
    a=c['cs'];q=t-a;v=np.zeros((VH,VW,3),np.uint8);v[:]=(20,14,40);k=ss(q,-.1,.16)
    for i,(key,cx) in enumerate((('foot',142),('ext',144))):
        w,_=view(womb(t,key,PEACH),cx,250,1.12);x=int(lp(-134 if i==0 else 270,2+i*134,k));P=w[80:440,68:200];b,e=max(0,x),min(VW,x+132)
        if e>b:v[80:440,b:e]=P[:,b-x:e-x]
    hud(v,0.);stamp(v,q-.12,'CAESAREAN',300,(104,74,184));return v
def sign(im,x,y,w,l,k,col):
    if k<=0:return
    y=int(lp(-60,y,k)+4*math.sin(k*9)*(1-k));h=22+22*len(l);x0=x-w//2
    for dx in(18,w-20):im[0:y,x0+dx:x0+dx+2]=(60,40,60)
    im[y+5:y+h+5,x0+5:x0+w+5]=u8(im[y+5:y+h+5,x0+5:x0+w+5]*.55);im[y-2:y+h+2,x0-2:x0+w+2]=(20,14,40);im[y:y+h,x0:x0+w]=col;im[y+2:y+4,x0+3:x0+w-3]=(255,246,226)
    for i,s in enumerate(l):txt(im,(x,y+23+i*22),s,VT(32),(255,250,234),'mm')
def oth(t):
    a=c['oth'];tm=c['team'];im=ROOM.copy();motes(im,t,26,(255,240,200))
    for key,i,x,d in(('mid',5,30,c['oth']-tm+.1),('mid2',5,186,.0),('doc',5,108,.18)):
        k=ss(t,tm-.15+d,tm+.2+d);y=lp(980,656,k)+round(.8*math.sin(t*2+x))
        if k>0:_stand(im,key,i,x+39,y,1.3)
    z=keys(t,[(a,(150,226,1.12)),(tm,(150,232,1.12)),(c['end'],(150,250,1.2))]);v,p=view(im,*z);sign(v,69,64,122,('CAESAREAN',),ss(t,a+.45,a+.7),(104,74,184));sign(v,209,64,104,('BREECH','BIRTH'),ss(t,c['team']-.75,c['team']-.5),(24,132,130))
    if t>c['team']-.5:text2(v,143,88,'OR',(255,240,200))
    LB(v,t,a+.05,tm-.03,'OTHERWISE','',None,AMB);LB(v,t,tm,c['end']-.03,'WITH A','SKILLED TEAM',None,MINT);return v
def _re(a,m):a=a.astype(int);k=m&(a[...,1]>a[...,0]+6);o=a.copy();g=(a@np.array([.3,.59,.11]))[...,None]/255.;q=np.clip(g*np.array([330,190,230]),0,255);o[k]=q[k];return u8(o)
def _eyes(a):
    """open eyes and brows for the standing people"""
    a=a.copy();S1,S2,DK,WT=(186,104,72),(204,122,86),(38,16,20),(244,234,226);B=a[35:44,89:104];k=(B.sum(-1)<330)&(B[...,0]>B[...,1]+20);yy,xx=np.nonzero(k)
    for y,x in zip(yy,xx):B[y,x]=S1 if (x+y)%2 else S2
    for x0,x1,ix in((96,102,97),(89,93,89)):
        a[36,x0:x1+1]=(70,34,30);a[37,x0]=(70,34,30);a[40,x0:x1]=DK;a[41,x0:x1]=WT;a[42,x0+1:x1-1]=WT;a[41:43,ix:ix+2]=(74,38,22);a[41,ix]=(20,10,12)
    a[56,90:98]=(120,40,42);a[57,91:97]=(186,92,84);return a
for _k in('mid','doc'):a_,m_=PP[_k][5];PP[_k][5]=(_eyes(a_),m_)
PP['mid2']=[(_re(a,m),m) for a,m in PP['mid']]
# ---------- end
def end(t):
    a=c['end'];o=c['opens'];q=t-o;r=lp(24,52,ss(q,-.05,.35))
    if t<o+.30:
        oy=lp(140,176,ss(t,a-.1,a+.35))+(5*math.sin((t-a)*8));im=toyset(oy,180,r,0,52.) if oy<330 else 0
    else:
        g=(t-o-.30)/.42;oy=lp(176,408,cl(g)**1.7);im=toyset(oy,180,52,0,52. if oy<330 else 26.)
    motes(im,t);v,p=view(im,*keys(t,[(a,(150,216,1.45)),(o,(150,236,1.3)),(c['last'],(150,276,1.14))]));hud(v,(r-1)/51.);LB(v,t,a+.05,o-.03,'HEAD FIRST','',None,MINT);LB(v,t,o,c['last']-.03,'THE HEAD OPENS','THE DOOR',None,MINT,86 if t>o+.3 else 86);return v
def last(t):
    a=c['last'];q=t-a;oy=lp(150,JAM,ss(q,.0,.30)**2);im=toyset(oy,0,33);motes(im,t);v,p=view(im,*keys(t,[(a,(150,240,1.3)),(c['some'],(150,234,1.7))]));hud(v,.62);LB(v,t,a+.04,c['some']-.03,'HEAD LAST','',None,DR);return v
def some(t):
    a=c['some'];im=face(t,'emer',.55*ss(t,a+.3,a+.9),0.);v,p=view(im,*keys(t,[(a,(150,214,1.5)),(LOOP,(150,232,1.16))]));hud(v,.62);LB(v,t,a+.04,LOOP-.03,'SOMEBODY HAS TO','PLAN FOR IT',None,MINT);return v
def frame(t):
    t=float(t)
    if t>=LOOP:im=toyset(lp(120,96,ss(t,LOOP,DUR)),0,33);motes(im,t);v,_=view(im,150,238,1.12)
    else:
        for a,fn in SC:
            if t<a:break
            g=fn
        v=g(t)
    return cuts(v,t,C,CUTS)
SC=[(-9,hook)]+[(c[f.__name__],f) for f in(body,mid,left,big,most,push,then,this,bot,here)]+[(c['time'],cal)]+[(c[f.__name__],f) for f in(doc,tr,two,half,plan,foot,neck,cs,oth,end,last,some)]
if __name__=='__main__':
    if sys.argv[1]=='time':
        import time
        for a,fn in SC:t=max(0,a)+.5;frame(t);z=time.time();[frame(t+i*.03) for i in range(3)];print(fn.__name__,round((time.time()-z)*333),end=' ')
    else:main('headlast',frame,DUR,sys.argv)
