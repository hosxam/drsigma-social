import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/steaksoup','/home/claude/px/vid/rentpaid']
from oldman import Man
from kit import *
import kit,functools
from scipy.ndimage import gaussian_filter as _gf
@functools.lru_cache(256)
def noise(h,w,s,seed=0):g=_gf(np.random.default_rng(seed).standard_normal((h,w)),s,mode='wrap');return g/g.std()
C,DUR=cues('rentpaid',dict(so=('so how',0,-.10),his=('his ulcer',0,-.10),since=('since last',0,-.05),inside=('on the',0,-.08),body=('his body',0,-.10),lost=('that just',0,-.06),income=('income',0,0),rent=('the rent',0,-.08),has=('has to be',0,0),other=('so everything',0,-.08),cut=('cut first',0,0),skin=('first the',0,-.10),ves=('the vessels',0,-.10),tight=('tighten',0,-.05),hand=('and his',0,-.08),cold=('and cold',0,-.05),kid=('then the',0,-.10),almost=('almost no',0,-.10),heart=('and the',0,-.10),keep=('to keep',0,-.06),mon=('the monitor',0,-.10),sees=('sees the',0,0),fridge=('it doesnt',0,-.10),but=('but his',0,-.10),wo=('without enough',0,-.08),burn=('they burn',0,-.08),leaves=('and it',0,-.05),two=('above',0,-.08),starv=('something in',0,-.06),that=('that is',0,-.10),low=('not a',0,-.10),tis=('tissue that',0,-.10),check=('so check',0,-.10),conf=('is he',1,-.10),q2=('is he',2,-.10),q3=('is he',3,-.10),lac=('whats the',0,-.10),sep=('and in early',0,-.10),warm=('the hands',0,-.06),paid=('the rent',2,-.10),was=('paid now',0,-.02),now=('now go',0,-.10),end=('the fridge',0,0)),tail=1.05)
c=C;LOOP=DUR-.42;A_='/home/claude/px/vid/rentpaid/a/'
ld=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
FR,TB,HO,MO=[ld(n) for n in('fridge','table','house','mon')];RI,UL,TI,HN=[ld(n) for n in('ring','ulcer','tissue','hands')]
GR=(96,246,160);AMB=(236,160,40);ICE=(110,180,240);ORG=(255,140,40);TL=(70,220,170)
BT=np.tile(B8+.5,(66,38))[:H,:W]
fwd=lambda t,a,b:cl((t-a)/(b-a))
def big(im,x,y,s,k,col,sh=(4,40,30),f=48):
    """chunky number, centre x,y"""
    q=Image.new('L',(len(s)*26+10,60),0);ImageDraw.Draw(q).text((5,4),s,font=VT(f),fill=255);a=np.array(q)>120;ys,xs=np.nonzero(a);a=a[ys.min():ys.max()+1,xs.min():xs.max()+1].astype(np.uint8);a=cv2.resize(a,None,fx=k,fy=k,interpolation=0)>0
    for o,cc in((2,sh),(0,col)):
        x0,y0=int(x-a.shape[1]/2)+o,int(y-a.shape[0]/2)+o;yy,xx=np.nonzero(a);yy=yy+y0;xx=xx+x0;m=(yy>=0)&(yy<im.shape[0])&(xx>=0)&(xx<im.shape[1]);im[yy[m],xx[m]]=cc
def rtxt(im,x,y,s,rot,col,f=32):
    q=Image.new('L',(150,60),0);ImageDraw.Draw(q).text((75,30),s,font=VT(f),fill=255,anchor='mm');a=cv2.warpAffine(np.array(q),cv2.getRotationMatrix2D((75,30),rot,1),(150,60),flags=0)>120;yy,xx=np.nonzero(a);yy=yy+int(y)-30;xx=xx+int(x)-75;m=(yy>=0)&(yy<H)&(xx>=0)&(xx<W);im[yy[m],xx[m]]=col
def cell(im,x,y,r,a=0.,q=1.,dim=0.,mask=None):
    """a red cell: disc with a dimple"""
    x,y=int(x),int(y)
    if not(-20<x<W+20 and -20<y<H+20) or r<1.5:return
    k=1-.45*dim;C_=lambda c:tuple(int(v*k) for v in c);T=im if mask is None else im.copy();b=max(1.2,r*q)
    for rr,cc,ox in((1.22,(34,4,14),0),(1.,C_((176,26,34)),0),(.86,C_((222,54,48)),-.08),(.46,C_((150,18,30)),.06)):cv2.ellipse(T,(int(round(x+ox*r)),int(round(y+ox*r))),(max(1,int(round(r*rr))),max(1,int(round(b*rr)))),a,0,360,cc,-1)
    if r>4:cv2.ellipse(T,(x,y),(int(r*.72),max(1,int(b*.72))),a,190,275,C_((255,150,126)),1 if r<9 else 2)
    if mask is not None:im[mask]=T[mask]
def cold(a,sk,k,warm=0):
    l=a.astype(float)@np.array([.3,.59,.11]);g=l[...,None]*np.array([.86,.89,.95])+np.array([4,6,12]);o=a.astype(float)
    if warm:g=l[...,None]*np.array([1.20,.86,.80])+np.array([30,6,6])
    o[sk]=(o*(1-k)+g*k)[sk];return np.clip(o,0,255).astype(np.uint8)
def add_(n,*ls):
    o=n
    for L,w in ls:
        if w>0:o=cv2.addWeighted(o,1.,L,float(w),0)
    return o
def motes(im,t,n=20,col=(210,190,160),s=1):
    r=np.random.default_rng(s)
    for i in range(n):x,y=(r.uniform(0,W)+t*r.uniform(-9,9))%W,(r.uniform(0,H)-t*r.uniform(4,12))%H;im[int(y),int(x)]=col
# ------------------------------------------------ gauges on top
def hud(v,t,t0,lac=None,x=8,y=24):
    y=int(lp(-60,y,ss(t,t0,t0+.16)));w,h=112,42
    if y+h<4:return
    a=max(0,y);v[max(0,y+3):y+h+3,x+3:x+w+3]=(6,6,10);v[max(0,y-1):y+h+1,x-1:x+w+1]=(120,140,140);v[a:y+h,x:x+w]=(6,22,22);v[a:max(0,y+2),x:x+w]=GR
    if y>0:
        p=(t*2.1)%1;cx,cy=x+20,y+22;s=1 if p<.18 else 0
        for dx in(-4,4):cv2.circle(v,(cx+dx,cy-2),5+s,(230,64,70),-1)
        cv2.fillPoly(v,[np.array([(cx-9-s,cy),(cx+9+s,cy),(cx,cy+11+s)],np.int32)],(230,64,70));cv2.circle(v,(cx-5,cy-4),1,(255,190,180),-1);txt(v,(x+w-9,y+h//2+2),'118',VT(48),GR,'rm')
    if lac is None:return
    l,t1=lac;y=int(lp(-60,24,ss(t,t1,t1+.16)));x=126;w=136
    if y+h<4:return
    hot=l>2;col=(255,84,70) if hot else ORG;fl=hot and int(t*7)%2;a=max(0,y);v[max(0,y+3):y+h+3,x+3:x+w+3]=(6,6,10);v[max(0,y-1):y+h+1,x-1:x+w+1]=(255,210,190) if fl else (140,130,120);v[a:y+h,x:x+w]=(44,10,14) if hot else (24,16,14);v[a:max(0,y+2),x:x+w]=col
    if y>0:
        txt(v,(x+7,y+2),'LACTATE',VT(32),(250,238,220));bx=x+8;L=w-16;v[y+30:y+38,bx:bx+L]=(60,44,40);v[y+30:y+38,bx:bx+int(L*cl(l/4))]=col;v[y+30:y+32,bx:bx+int(L*cl(l/4))]=(255,224,180);m=bx+L//2;v[y+29:y+41,m:m+2]=(255,250,230);txt(v,(x+w-6,y+2),'>2' if hot else '<2',VT(32),(255,220,120) if hot else (190,180,170),'ra')
def strip(v,t,k):
    """four things to check"""
    t0=c['check']+.12;w=59
    for i in range(4):
        x=10+i*64;y=int(lp(-60,24,ss(t,t0+i*.09,t0+i*.09+.14)));h=46
        if y<0:continue
        on=i==k;dn=i<k;v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(255,232,130) if on else (120,130,140);v[y:y+h,x:x+w]=(66,48,14) if on else (14,46,44) if dn else (14,20,30);cx,cy=x+(w//2 if not dn else 22),y+h//2;a,m=IC[i];q=v[cy-18:cy+18,cx-18:cx+18];q[m]=a[m]
        if dn:cv2.polylines(v,[np.array([(x+39,cy+1),(x+44,cy+7),(x+53,cy-7)],np.int32)],False,(4,30,24),5);cv2.polylines(v,[np.array([(x+39,cy+1),(x+44,cy+7),(x+53,cy-7)],np.int32)],False,GR,2)
def icons():
    o=[];d=asset('brain_side');ys,xs=np.nonzero(d['m']);a=d['im'][ys.min():ys.max()+1,xs.min():xs.max()+1];m=d['m'][ys.min():ys.max()+1,xs.min():xs.max()+1]
    def fit(a,m):
        k=34/max(m.shape);sz=(max(1,int(m.shape[1]*k)),max(1,int(m.shape[0]*k)));a=cv2.resize(a,sz,interpolation=cv2.INTER_AREA);m=cv2.resize(m.astype(np.uint8)*255,sz,interpolation=cv2.INTER_AREA)>120;A=np.zeros((36,36,3),np.uint8);M_=np.zeros((36,36),bool);y,x=(36-sz[1])//2,(36-sz[0])//2;A[y:y+sz[1],x:x+sz[0]]=a;M_[y:y+sz[1],x:x+sz[0]]=m;return A,M_
    o.append(fit(a,m));a,m,sk=HN['open'];m=m.copy();m[300:]=False;ys,xs=np.nonzero(m);s=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1));o.append(fit(cold(a,sk,.6)[s],m[s]))
    a=np.zeros((90,70,3),np.uint8);m=np.zeros((90,70),np.uint8);p=np.array([(35,3),(50,32),(60,52),(56,72),(35,84),(14,72),(10,52),(20,32)],np.int32);cv2.fillPoly(m,[p],1);cv2.ellipse(m,(35,58),(26,27),0,0,360,1,-1);a[m>0]=(236,180,40);cv2.ellipse(a,(28,60),(8,14),20,0,360,(255,240,160),-1);e=cv2.erode(m,np.ones((7,7)));a[(m>0)&(e==0)]=(90,50,10);o.append(fit(a,m>0))
    a=np.zeros((90,40,3),np.uint8);m=np.zeros((90,40),np.uint8);cv2.rectangle(m,(8,14),(32,76),1,-1);cv2.circle(m,(20,76),12,1,-1);cv2.rectangle(m,(4,2),(36,16),1,-1);a[m>0]=(214,232,238);k=(m>0)&(np.mgrid[0:90,0:40][0]>38);a[k]=(196,34,42);a[:17][m[:17]>0]=(130,140,150);a[20:80,11:15]=(255,220,220);e=cv2.erode(m,np.ones((5,5)));a[(m>0)&(e==0)]=(20,16,28);o.append(fit(a,m>0));return o
IC=icons()
# ------------------------------------------------ the bedside monitor
def monfr(t,on=1.,arm=None,lamp=1.,k=.72):
    im=add_(MO['n'],(MO['L'][0],lamp),(MO['L'][1],on*(.75+.08*math.sin(t*9))));x0,y0,x1,y1=54,174,246,317
    if on>0:
        im[y0:y1,x0:x1]=(6,24,24)
        for y in range(y0,y1,12):im[y,x0:x1]=(10,40,38)
        for x in range(x0,x1,12):im[y0:y1,x]=(10,40,38)
        q=np.arange(x0+4,x1-4);T=t-(x1-q)/70.;p=(T*1.9)%1;yy=y1-14-26*np.where(p<.14,p/.14,np.exp(-(p-.14)*3.6)*(1+.16*np.exp(-((p-.42)/.05)**2)));cv2.polylines(im,[np.stack([q,yy],1).astype(np.int32)],False,(20,96,70),3);cv2.polylines(im,[np.stack([q,yy],1).astype(np.int32)],False,(80,230,150),1)
        fl=t<.16 or (t<1.2 and int(t*9)%4==0);big(im,(x0+x1)//2,y0+49,'118',2,(226,255,236) if fl else GR,(4,70,50));txt(im,(x0+7,y0+5),'BLOOD PRESSURE',SK,(140,220,190))
        for y in range(y0,y1,3):im[y,x0:x1]=(im[y,x0:x1]*.86).astype(np.uint8)
    if arm is not None:
        a,m,sk=HN['arm'];x,y,r=arm;a=cold(a,sk,k)
        if on>0:   # shadow on the screen
            s=np.zeros_like(im);mm=put(s,a,m,x+7,y+9,1.06,r);im[mm]=(im[mm]*.42).astype(np.uint8)
        put(im,a,m,x,y,1.06,r)
    return im
def armpos(t):
    a,b=.10,.38
    if t<b:q=max(0,(t-a)/(b-a))**1.7;return lp(330,226,q),lp(30,300,q),lp(-46,2,q)
    q=t-b;s=math.exp(-q*5.5)*abs(math.sin(q*13));return 226-6*ss(q,.5,2.4),300-20*s+7*ss(q,.4,2.3)+.9*math.sin(t*2.2),2-9*s+4*ss(q,.5,2.4)
# ------------------------------------------------ him
class Him(Man):
    def __init__(s,n):
        super().__init__(n);o=hx('14060e 260a1a 3e1024 5a1830 78223c 96324a b04c5c c86e76 de9a98 f0c6c0 fff0ea');p=hx('1e0e04 3a1e06 5c340a 80500e a26c16 c48a22 dca638 ecc05c f6d68c fce8bc fff8e6');im=s.im.copy();s.sh=np.zeros(s.m.shape,bool)
        for a,b in zip(o,p):k=(s.im==a).all(-1);im[k]=b;s.sh|=k
        s.im=im;s.g={}
    def get(s,pale=.62,**k):
        a=s.draw(**k);key=(id(a),round(pale,2))
        if key not in s.g:
            if len(s.g)>40:s.g.clear()
            s.g[key]=(cold(a,s.m&~cv2.dilate(s.sh.astype(np.uint8),np.ones((3,3))).astype(bool),pale),a)
        return s.g[key][0]
HD=Him('head')
def pil():
    n=noise(H,W,20,4);im=ramp(.46+.10*n-.0004*Y_,hx('120816 22102a 361a42 4c285a 643a72 7e508a'),.9).astype(np.uint8);d=np.maximum(np.abs(X_-150)/150,np.abs(Y_-268)/175);f=1-(np.abs((X_-150)/164)**3.2+np.abs((Y_-262)/178)**3.2);k=f>0;f1=noise(H,W,(5,16),7);v=.52+.16*np.clip(f*2.4,0,1)+.09*f1-.12*(X_-150)/150-.05*(Y_-260)/200;im[k]=ramp(np.clip(v,0,.99),hx('2c3450 4a5674 6c7a98 92a0b8 b6c2d2 d4dce6 eef2f6'),.9)[k];e=k&(f<.035);im[e]=(24,22,44);return im
PIL=pil()
def facefr(t,pale=.44,dark=0.,**k):
    im=PIL.copy();a=HD.get(pale,**k);y0=int(1.6*math.sin(t*2.4));m=HD.m;x0=(420-W)//2;a=a[:,x0:x0+W];m=m[:,x0:x0+W];s=np.zeros((H,W),bool);s[10:,8:]=m[:-10,:-8];im[s]=(im[s]*.55).astype(np.uint8);im[m]=a[m]
    if y0:im=np.roll(im,y0,0)
    return im
def vague(t):
    """eyes drift, slow heavy blinks"""
    p=(t%2.3);b=1-.92*max(0,1-abs(p-1.75)/.22);o=.66*b;g=(3.6*math.sin(t*1.15+.6),1.4*math.sin(t*.8));return dict(open=(o,o),gaze=(round(g[0]*2)/2,round(g[1]*2)/2),worry=.45,brow=(.1,.1),mouth=.16)
# ------------------------------------------------ inside the stomach wall
def ulfr(t,t0,full=1.):
    im,lu,cav=UL;im=im.copy();r=np.random.default_rng(2);T=t-t0
    for i in range(int(26*full)+6):                       # blood in the artery, some of it lost
        sp=r.uniform(78,112);x=(r.uniform(0,340)+T*sp)%340-20;y=316+r.uniform(-19,19);cell(im,x,y+4*math.sin(x*.03),7,r.uniform(0,180)+t*50,.62+.3*abs(math.sin(t*2+i)))
    for i in range(30):
        a,b=r.uniform(0,1),r.uniform(-1,1);p=(T*.26+a)%1;q=p**.9;x=150+b*(9+105*max(0,q-.18)**1.25)+4*math.sin(t*2+i);y=306-250*q+34*max(0,q-.6);cell(im,x,y,6.6,r.uniform(0,180)+t*40*b,.55+.4*abs(math.sin(t*1.7+i)))
    return im
# ------------------------------------------------ the table
TPT=TB[0]['pt'];TF=[add_(d['n'],(d['L'][0],1.)) for d in TB]
def coin(im,x,y,a):
    q=abs(math.cos(a));b=max(3,int(24*q));x,y=int(x),int(y);cv2.ellipse(im,(x,y+3),(26,b+2),0,0,360,(40,18,4),-1);cv2.ellipse(im,(x,y+2),(25,b+1),0,0,360,(160,96,20),-1);cv2.ellipse(im,(x,y),(25,b),0,0,360,(226,172,56),-1);cv2.ellipse(im,(x,y),(20,max(1,b-4)),0,0,360,(246,206,98),-1);cv2.ellipse(im,(x,y),(20,max(1,b-4)),0,170,290,(255,244,190),2)
def tabfr(t):
    t0=c['other'];q=(t-t0-.10)/.24;i=int(np.clip(q,0,4)) if t>t0 else 0;im=TF[i].copy()
    x,y=TPT['pay'][0];rtxt(im,x-2,y-14,'PAY',-3,(60,30,12))
    if t>c['income']-.05:
        k=cl((t-c['income']+.05)/.12);a,b=(x-44,y+2),(x+40,y-30);e=(int(lp(a[0],b[0],k)),int(lp(a[1],b[1],k)));cv2.line(im,(int(a[0]),int(a[1])),e,(60,6,16),9);cv2.line(im,(int(a[0]),int(a[1])),e,(226,34,52),5)
    for (x,y),s in zip(TPT['card'],('RENT','SKIN','KIDNEYS')):rtxt(im,x,y,s,-3,(24,18,40) if s!='RENT' else (150,24,34))
    if c['rent']<t<c['other']+3:
        x,y=TPT['stack'][0];s=1 if int(t*6)%2 else 0;cv2.ellipse(im,(int(x),int(y-2)),(40+s*2,56+s*2),0,0,360,(20,60,44),4);cv2.ellipse(im,(int(x),int(y-2)),(40+s*2,56+s*2),0,0,360,GR,2)
    for j in range(4):
        for s,sg in((1,-1),(2,1)):
            u=(t-t0-.10-j*.24)/.42
            if 0<u<1.3:x,y=TPT['stack'][s];coin(im,x+sg*150*u,y+12*j-130*u+190*u*u,u*9)
    motes(im,t,14,(250,220,170),3);return im
# ------------------------------------------------ the house
def sky():
    n=noise(H,W,(8,40),3);im=ramp(np.clip(.98-Y_/330+.05*n,0,.99)*0+np.clip(Y_/330+.07*n,0,.99),hx('140c30 22123e 3a1c50 5c2a60 86406a b45c68 dc8466 f2b070'),.9).astype(np.uint8);r=np.random.default_rng(5)
    for i in range(50):im[int(r.integers(0,120)),int(r.integers(W))]=(240,226,240)
    x=-10
    while x<W:                                              # the town behind
        w=int(r.integers(22,46));h=int(r.integers(50,130));im[313-h:313,max(0,x):x+w]=ramp(.35+.1*noise(H,W,2,9),hx('1c1236 2a1a48 3a2458'),.9)[313-h:313,max(0,x):x+w]
        for a in range(max(0,x+5),min(W-4,x+w-6),9):
            for b in range(313-h+8,306,13):
                if r.random()<.35:im[b:b+5,a:a+4]=(238,170,80)
        x+=w+int(r.integers(-4,6))
    g=Y_>=311;v=.36+.12*noise(H,W,4,11)+.10*noise(H,W,1.3,12)-.0009*(Y_-311);im[g]=ramp(np.clip(v,0,.99),hx('0c0608 1a0e0c 2a1810 3c2416 52341e 6c4828'),.9)[g];im[311:314]=(90,120,60);im[314:317]=(44,60,30)
    for i in range(46):
        x,y=int(r.integers(W)),int(r.integers(326,514));a,b=int(r.integers(4,11)),int(r.integers(3,7));cv2.ellipse(im,(x,y),(a+1,b+1),0,0,360,(10,6,8),-1);cv2.ellipse(im,(x,y),(a,b),0,0,360,(84,66,60),-1);cv2.ellipse(im,(x-1,y-1),(max(1,a-3),max(1,b-2)),0,0,360,(118,96,84),-1)
    return im
SKY=sky();HP=HO['pt'];HM_=HO['m'];HB_=[]
for a,m in HB[::2]:
    ys,xs=np.nonzero(m);HB_.append((a,m))
_hy,_hx=np.nonzero(HB[0][1]);HBOX=(_hy.min(),_hy.max()+1,_hx.min(),_hx.max()+1)
def tag(im,x,y,s,col=(24,18,40),on=1.):
    w=len(s)*13+8;x,y=int(x-w/2),int(y);im[y+2:y+24,x+2:x+w+2]=(10,6,14);im[y-1:y+22,x-1:x+w+1]=(18,14,24);im[y:y+21,x:x+w]=(244,234,208) if on>.5 else (112,108,128);txt(im,(x+w//2+1,y+11),s,VT(32),col if on>.5 else (40,36,56),'mm')
def housefr(t,li,fl,hz=1.8,tags=True):
    """li = light in (rent, skin, kidneys, cellar); fl = flow in the two side pipes"""
    im=SKY.copy();d=add_(HO['n'],*[(L,w) for L,w in zip(HO['L'],li)]);im[HM_]=d[HM_];x,y=HP['scr'];x,y=int(x),int(y);im[y-15:y+15,x-24:x+25]=(6,30,28);txt(im,(x+1,y),'118',VT(32),GR,'mm')
    pj,pt,pb,pl,pr=[HP[k] for k in('pj','pt','pb','pl','pr')]
    r=np.random.default_rng(3)
    def dots(a,b,n,sp,f,s=0):
        L=math.hypot(b[0]-a[0],b[1]-a[1])
        for i in range(n):
            if r.random()>f:continue
            u=(i/n+t*sp/L)%1;x,y=lp(a[0],b[0],u),lp(a[1],b[1],u);cv2.circle(im,(int(x),int(y)),2,(255,150,120),-1);im[int(y),int(x)]=(255,240,220)
    dots(pb,pj,9,60,1);dots(pj,pt,4,60,1);dots(pj,pl,7,46*max(.2,fl[0]),fl[0]);dots(pj,pr,8,46*max(.2,fl[1]),fl[1])
    for (vx,vy),f in((HP['v0'],fl[0]),(HP['v1'],fl[1])):     # hand wheels on the pipes
        a=(1-f)*300;x,y=int(vx),int(vy);cv2.circle(im,(x,y),9,(20,12,16),-1);cv2.circle(im,(x,y),8,(196,146,50) if f>.4 else (210,50,50),2)
        for j in range(3):q=math.radians(a+j*60);cv2.line(im,(int(x-7*math.cos(q)),int(y-7*math.sin(q))),(int(x+7*math.cos(q)),int(y+7*math.sin(q))),(240,206,120) if f>.4 else (255,150,130),1)
    x,y=HP['tap'];p=(t*2.2)%1                                  # the tap runs, then drips
    if fl[1]>.5:cv2.line(im,(int(x),int(y)+1),(int(x),int(y)+17),(250,214,90),2)
    elif fl[1]>.12 or t%1.4<.3:im[int(y+2+15*p):int(y+5+15*p),int(x):int(x)+2]=(250,214,90)
    i=int(((t*hz)%1)*len(HB_));a,m=HB_[i];hx0,hy0=HP['heart'];s=100/(HBOX[1]-HBOX[0]);cy,cx=(HBOX[0]+HBOX[1])/2,(HBOX[2]+HBOX[3])/2;h,w=m.shape;put(im,a,m,hx0-(cx-w/2)*s,hy0+2-(cy-h/2)*s,s)
    if tags:tag(im,HP['sT'][0],HP['sT'][1]-15,'RENT',(150,24,34),li[0]*1.);tag(im,HP['sL'][0]-0,HP['g'][1]-20,'SKIN',on=li[1]);tag(im,HP['sR'][0]+1,HP['g'][1]-20,'KIDNEYS',on=li[2])
    return im
# ------------------------------------------------ one small artery
def ringfr(t,k,flow=1.):
    im,lu=RI[int(round(cl(k)*7))];im=im.copy();r=np.random.default_rng(8);R=math.sqrt(lu.sum()/math.pi);n=int(20*flow)+3
    for i in sorted(range(n),key=lambda j:((t*.55+j*.618)%1)):
        u=(t*.55+i*.618)%1;a=i*2.4;rr=(.10+.95*u)*R*.80*r.uniform(.4,1);cell(im,150+rr*math.cos(a),250+rr*math.sin(a),(2.5+9*u)*lp(.62,1,cl((R-15)/60)),i*40+t*60,.55+.4*abs(math.sin(i+t*2)),1-u,lu)
    return im
def handfr(t,k,which='open',warm=0,bg=None):
    im=(LIN if bg is None else bg).copy();a,m,sk=HN[which];a=cold(a,sk,k,warm);s=np.zeros((H,W),bool);s[14:,10:]=m[:-14,:-10];im[s]=(im[s]*.5).astype(np.uint8);im[m]=a[m];return im
def linen(p,s):
    n=noise(H,W,(26,9),s);n1=noise(H,W,9,s+1);n2=noise(H,W,1.2,s+2);return ramp(np.clip(.55+.15*n+.07*n1+.03*n2-.0003*(X_-150),0,.99),hx(p),.9).astype(np.uint8)
LIN=linen('241a3c 3a2c58 544478 72629a 9486b6 b8aed0 dad4e8',3);LINW=linen('3c1410 5c2418 823a22 a85834 c87c4c e2a470 f4cc9c',13)
# ------------------------------------------------ kidney, urine bag, heart, sample
KD=pickle.load(open('/home/claude/px/vid/quietpressure/a/kidney.pkl','rb'))[:,95:395].copy();KG=cold(KD,((X_-142)/112)**2+((Y_-243)/176)**2<1,.86);KP=bez([(222,270),(262,300),(253,390),(262,520)],40)
def kidfr(t,k,flow):
    im=np.where((BT<k)[...,None],KG,KD).copy();r=np.random.default_rng(4);n=10
    for i in range(n):
        if r.random()>flow:continue
        u=(i/n+t*.34)%1;x,y=KP[int(u*39)][:2];x,y=int(x),int(y);cv2.circle(im,(x,y),4,(96,54,8),-1);cv2.circle(im,(x,y),3,(255,216,70),-1);im[y-1,x-1]=(255,255,220)
    for i in range(12):
        if r.random()>1-.75*k:continue
        u=(i/12+t*.5)%1;cell(im,lp(300,182,u),228+3*math.sin(u*7),4,0,.8)
    return im
def bagfr(t,lv,seed=0):
    im=ramp(.42+.10*noise(H,W,20,6)-.0003*Y_,hx('120816 22102a 361a42 4c285a 643a72 7e508a'),.9).astype(np.uint8);im[60:74,:]=(28,34,48);im[61:72,:]=(150,160,176);im[62:65,:]=(226,232,240)
    x0,x1,y0,y1=62,238,122,430
    for x in(96,204):cv2.line(im,(x,68),(x,128),(20,20,34),7);cv2.line(im,(x,68),(x,128),(206,214,224),3)
    m=np.zeros((H,W),np.uint8);cv2.rectangle(m,(x0+14,y0),(x1-14,y1),1,-1);cv2.rectangle(m,(x0,y0+14),(x1,y1-14),1,-1)
    for a,b in((x0+14,y0+14),(x1-14,y0+14),(x0+14,y1-14),(x1-14,y1-14)):cv2.circle(m,(a,b),14,1,-1)
    k=m>0;sh=np.roll(np.roll(k,8,0),8,1);im[sh]=(im[sh]*.5).astype(np.uint8);v=.60+.07*noise(H,W,(14,5),3)+.16*np.exp(-((X_-88)/10)**2)+.10*np.exp(-((X_-214)/8)**2)-.0003*(Y_-270);im[k]=(ramp(np.clip(v,0,.99),hx('3a4c60 5c7488 86a0b0 b0c6d0 d6e4e8 f8fcfc'),.9)*.92)[k];top=y1-12-(y1-y0-60)*lv+1.5*np.sin(X_*.09+t*3);k2=k&(Y_>top)&(Y_<y1-8)&(X_>x0+8)&(X_<x1-8);im[k2]=ramp(np.clip(.62+.15*np.exp(-((X_-88)/10)**2)+.05*noise(H,W,3,2)-(Y_-top)*.006,0,.99),hx('7a3c06 a85c0c d08818 ecb234 fad668 fff0b0'),.9)[k2];im[k2&(Y_<top+2)]=(255,244,190)
    e=k&~(cv2.erode(m,np.ones((5,5)))>0);im[e]=(26,34,54)
    for i in range(1,9):y=y1-12-i*28;im[y:y+2,x1-54:x1-(30 if i%2 else 16)]=(40,70,110)
    cv2.rectangle(im,(136,96),(164,140),(24,30,46),-1);cv2.rectangle(im,(139,98),(161,138),(210,222,230),-1);cv2.rectangle(im,(143,0),(157,98),(24,30,46),-1);cv2.rectangle(im,(145,0),(155,98),(196,212,220),-1);im[0:98,147:149]=(250,252,255);p=(t*.75+.35)%1
    if p<.35:y=int(140+3*p/.35);cv2.circle(im,(150,y),int(2+3*p/.35),(120,66,8),-1);cv2.circle(im,(150,y),int(1+3*p/.35),(252,206,72),-1)
    else:y=int(146+(top[0,150]-150)*((p-.35)/.65)**2*1.);cv2.ellipse(im,(150,y),(4,6),0,0,360,(120,66,8),-1);cv2.ellipse(im,(150,y),(3,5),0,0,360,(252,206,72),-1);im[y-2:y,149]=(255,250,210)
    return im
def brk():
    yy=np.floor(Y_/26);xx=X_/58+.5*(yy%2);a=np.abs(Y_/26-np.round(Y_/26))*26;b=np.abs(xx-np.round(xx))*58;r=np.random.default_rng(3);tb=r.random((40,20));ix=np.floor(xx+.5).astype(int)%20;v=.40+.22*(tb[yy.astype(int)%40,ix]-.5)+.09*noise(H,W,2,3)+.05*noise(H,W,1,4)+.07*(np.minimum((Y_/26-yy)*26,9)<4)+.30*np.exp(-(((X_-120)/140)**2+((Y_-230)/190)**2))-.14;im=ramp(np.clip(v,0,.99),hx('1a060c 300c12 4c141a 6c2022 8c302a aa4636 c66448 de8c66'),.9).astype(np.uint8);im[(a<1.6)|(b<1.6)]=(22,8,16);return im
BRK=brk()
def heartbk(t,hz):
    im=BRK.copy();i=int((((t*hz)%1-.15)%1)*24);a,m=HB[i];s=np.roll(np.roll(np.pad(m[:H-38],((38,max(0,H-38-m.shape[0])),(0,0)))[:H],14,0),12,1);k=np.zeros((H,W),bool);w=min(W-15,s.shape[1]);k[:s.shape[0],15:15+w]=s[:,:w];im[k]=(im[k]*.42).astype(np.uint8);hput(im,a,m);return im
def shift(v,x,y,s,q,on):
    y=int(lp(-60,y,ss(q,0,.14)));w,h=122,38
    if y<0:return
    v[y+3:y+h+3,x+3:x+w+3]=(8,6,12);v[y-1:y+h+1,x-1:x+w+1]=(18,14,24);v[y:y+h,x:x+w]=(244,234,208);v[y:y+4,x:x+w]=(200,40,50);txt(v,(x+8,y+21),s,VT(32),(24,18,40),'lm')
    if on:cv2.polylines(v,[np.array([(x+w-20,y+21),(x+w-14,y+27),(x+w-5,y+13)],np.int32)],False,(20,140,90),3)
# ------------------------------------------------ cells
FED,DIM,CEL,MIT=TI
def tisfr(t,dim,o2=1.,grains=0.,burn=0.,flow=1.):
    im=np.where((BT<dim)[...,None],DIM,FED).copy();r=np.random.default_rng(6);n=15
    for i in range(n):
        if r.random()>flow:r.random(2);continue
        a,b=r.random(2);cell(im,(a*360+t*70)%360-30,82+(b-.5)*56,9.5,a*180+t*30,.6+.35*abs(math.sin(t+i)))
    for i in range(34):                                      # oxygen, blue pairs, sinks out of the capillary
        a,b,g=r.random(3)
        if i/34>o2:continue
        u=(t*.32+a)%1;x=20+b*260+9*math.sin(t*2+i);y=112+u*(150+240*g);mol(im,x,y,OX,3.6,t*2+i)
    if burn>0:
        for j,(x,y) in enumerate(MIT):
            if j%3:continue
            p=(t*2.4+j*.37)%1
            if BT[int(y),int(x)]<burn*1.2:
                h=5+5*math.sin(p*3.14);x,y=int(x),int(y);cv2.ellipse(im,(x,y),(5,int(h+2)),0,0,360,(120,24,6),-1);cv2.ellipse(im,(x,y),(4,int(h)),0,0,360,(255,120,30),-1);cv2.ellipse(im,(x,y+2),(2,int(h*.55)),0,0,360,(255,236,130),-1)
    for i in range(260):                                     # lactate, small orange grains between the cells
        a,b,g=r.random(3)
        if i/260>grains:continue
        x0,y0=MIT[i%len(MIT)];q=cl((grains-i/260)*7);x=x0+(a-.5)*92*q+2*math.sin(t*3+i);y=y0+(b-.5)*92*q+2*math.cos(t*2.6+i)
        if y<140:y=280-y
        x,y=int(x),int(y);k=3+(i%3==0)
        if 4<x<W-5 and y<H-5:cv2.fillPoly(im,[np.array([(x,y-k-1),(x+k+1,y),(x,y+k+1),(x-k-1,y)],np.int32)],(70,20,6));cv2.fillPoly(im,[np.array([(x,y-k),(x+k,y),(x,y+k),(x-k,y)],np.int32)],(250,130,30));im[y-1,x-1]=(255,236,170)
    return im
# ------------------------------------------------ the fridge
DK=(0,14,42,75,104,118)
def frfr(t,ang,lamp=.75,paid=None,green=0.,b18=0.):
    i=int(np.argmin([abs(ang-a) for a in DK]));d=FR[i];g=d['L'][0]
    if green>0:g=np.clip(g*np.array([lp(1,.42,green),1.1,lp(1,.72,green)]),0,255).astype(np.uint8)
    im=add_(d['n'],(d['L'][1],lamp),(g,1.) if i else (g,0))
    if i<2 or 1:                                            # the bill on the freezer door
        x,y,w,h=128,120,68,78;im[y+3:y+h+3,x+3:x+w+3]=(im[y+3:y+h+3,x+3:x+w+3]*.5).astype(np.uint8);cv2.rectangle(im,(x-1,y-1),(x+w,y+h),(20,16,24),-1);im[y:y+h,x:x+w]=(np.array([244,236,214])*(.55+.45*lamp)).astype(np.uint8);cv2.circle(im,(x+w//2,y+3),5,(40,8,14),-1);cv2.circle(im,(x+w//2,y+3),4,(222,54,60),-1);txt(im,(x+w//2+1,y+22),'RENT',VT(32),(24,18,40),'mm')
        for j in range(4):im[y+40+j*9:y+42+j*9,x+8:x+w-8-(j%2)*14]=(150,144,140)
        if paid is not None and paid>0:
            k=lp(1.9,1,ss(paid,0,.09));q=Image.new('L',(120,60),0);D=ImageDraw.Draw(q);D.rectangle((26,14,94,46),outline=255,width=3);D.text((60,30),'PAID',font=VT(32),fill=255,anchor='mm');a=cv2.warpAffine(np.array(q),cv2.getRotationMatrix2D((60,30),14,k),(120,60),flags=0)>120;yy,xx=np.nonzero(a);im[yy+y+54-30,xx+x+w//2-60]=(204,30,46)
    if green>0:
        k=d['in']&(Y_>205)&(BT<green*1.15);im[k]=(6,26,26);k&=((Y_.astype(int)%12==0)|(X_.astype(int)%12==0));im[k]=(12,58,50)
    if b18>0:big(im,154,300,'118',2,GR,(4,70,50))
    return im
def door(t,t0,sp=.62):q=cl((t-t0)/sp);e=1-(1-q)**2.2;return 118*e
def stamp(v,q,s,x,y,rot=8):
    if q<0:return
    k=lp(2.,1,ss(q,0,.10));w=len(s)*26+30;Q=Image.new('L',(270,130),0);D=ImageDraw.Draw(Q);D.rectangle((135-w//2,36,135+w//2,94),fill=90);D.rectangle((135-w//2,36,135+w//2,94),outline=255,width=5);D.text((135,65),s,font=VT(48),fill=255,anchor='mm');a=cv2.warpAffine(np.array(Q),cv2.getRotationMatrix2D((135,65),rot,k),(270,130),flags=0);yy,xx=np.nonzero(a>40);c_=np.where((a[yy,xx]>150)[:,None],(226,34,52),(250,236,214));yy=yy+y-65;xx=xx+x-135;m=(yy>=0)&(yy<VH)&(xx>=0)&(xx<VW);v[yy[m],xx[m]]=c_[m]
def cam(im,t,ks,sh=(0,0)):K=keys(t,ks);return view(im,K[0]+sh[0],K[1]+sh[1],K[2])
# ================================================================ film
def hook(t):
    if t<0:                                                 # last frames: the fridge light has become the screen
        return cam(monfr(0,1,None),0,[(0,(150,250,1.16))])
    on=1. if t>.0 else 0.;s=shake(t-.38,6);im=monfr(t,on,armpos(t) if t>.08 else None);v,p=cam(im,t,[(0,(150,246,1.32)),(.38,(150,250,1.18)),(c['so'],(150,256,1.24))],s)
    if t<.07:v=np.clip(v.astype(int)+np.array([20,70,45]),0,255).astype(np.uint8)
    return v,p
def fr0(t):
    if t<c['so']:
        v,p=hook(t);LB(v,t,.42,1.28,'BLOOD PRESSURE','118',None,TL);LB(v,t,1.32,c['so']-.05,'A LOVELY','NUMBER',None,TL);return v
    if t<c['his']:
        im=facefr(t,**vague(t+.3));v,p=cam(im,t,[(c['so'],(150,250,1.13)),(c['his'],(150,244,1.27))]);hud(v,t,c['so']-.3);LB(v,t,c['so']+.03,c['his']-.04,'SO HOW IS HE','IN SHOCK?');return v
    if t<c['body']:
        a=c['his'];im=ulfr(t,a-2);v,p=cam(im,t,[(a,(150,316,1.75)),(c['since'],(150,286,1.45)),(c['inside'],(150,262,1.16)),(c['body'],(150,240,1.12))]);LB(v,t,a+.05,c['since']-.04,'HIS ULCER','IS BLEEDING',p(150,300));LB(v,t,c['since'],c['inside']-.04,'SINCE','LAST NIGHT');LB(v,t,c['inside'],c['body']-.05,'ON THE INSIDE','NOBODY CAN SEE');return v
    if t<c['lost']:
        a=c['body'];im=housefr(t,(1,1,1,1),(1,1));v,p=cam(im,t,[(a,(148,260,1.32)),(c['lost'],(150,255,1.11))]);LB(v,t,a+.05,c['lost']-.05,'HIS BODY ACTS','LIKE A FAMILY',None,AMB,390);return v
    if t<c['skin']:
        a=c['lost'];im=tabfr(t);v,p=cam(im,t,[(a,(160,170,1.5)),(c['income']+.2,(160,180,1.42)),(c['rent'],(152,226,1.24)),(c['other'],(146,266,1.13)),(c['skin'],(142,276,1.12))]);LB(v,t,a+.04,c['rent']-.05,'THAT JUST LOST','ITS INCOME',None,RED,384);LB(v,t,c['rent'],c['other']-.05,'THE RENT','HAS TO BE PAID',None,TL,384);LB(v,t,c['other'],c['skin']-.05,'EVERYTHING ELSE','GETS CUT',None,RED,384);return v
    if t<c['ves']:
        a=c['skin'];k=ss(t,a+.42,a+.62);f=1 if t>a+.62 or int(t*22)%2 else .5;im=housefr(t,(1,(1-k)*f,1,1),(1-k*.95,1));v,p=cam(im,t,[(a,(110,238,1.45)),(c['ves'],(92,262,1.72))]);hud(v,t,a-.3);LB(v,t,a+.04,c['ves']-.05,'FIRST','THE SKIN',None,ICE);return v
    if t<c['hand']:
        a=c['ves'];k=ss(t,a+.25,c['tight']+.45);im=ringfr(t,k,1-.7*k);j=1.3*math.sin(t*66)*(.1<k<.95);v,p=cam(im,t,[(a,(150,250,1.12)),(c['hand'],(150,250,1.42))],(j,0));hud(v,t,a-.5);LB(v,t,a+.04,c['tight']-.02,'ITS VESSELS','');LB(v,t,c['tight'],c['hand']-.04,'ITS VESSELS','TIGHTEN');return v
    if t<c['kid']:
        a=c['hand'];k=.80*ss(t,a+.25,c['cold']+.1);im=handfr(t,k);
        if t>c['cold']:
            r=np.random.default_rng(3);q=ss(t,c['cold'],c['cold']+.3)
            for j in range(int(40*q)):x=(r.uniform(0,W)+9*math.sin(t*2+j))%W;y=(r.uniform(0,H)+t*r.uniform(20,46))%H;x,y=int(x),int(y);im[max(0,y-1):y+2,x]=(236,246,255);im[y,max(0,x-1):x+2]=(236,246,255)
        v,p=cam(im,t,[(a,(150,190,1.5)),(c['kid'],(150,206,1.24))],(.8*math.sin(t*31)*k,0));hud(v,t,a-.5);LB(v,t,a+.04,c['cold']-.05,'HIS HANDS','TURN GREY',None,ICE);LB(v,t,c['cold'],c['kid']-.05,'GREY','AND COLD',None,ICE);return v
    if t<c['heart']:
        a=c['kid'];b=c['almost'];m_=a+.52
        if t<m_:k=ss(t,a+.18,a+.36);f=1 if t>a+.36 or int(t*22)%2 else .5;im=housefr(t,(1,0,(1-k)*f,1),(.05,1-k*.97));v,p=cam(im,t,[(a,(196,240,1.5)),(m_,(204,262,1.72))])
        elif t<b:im=kidfr(t,ss(t,m_,b),1-.9*ss(t,m_,b-.1));v,p=cam(im,t,[(m_,(150,250,1.12)),(b,(146,250,1.2))])
        else:im=bagfr(t,.045);v,p=cam(im,t,[(b,(150,250,1.35)),(c['heart'],(150,274,1.12))])
        hud(v,t,a-.5);LB(v,t,a+.04,b-.05,'THEN','THE KIDNEYS',None,AMB);LB(v,t,b,c['heart']-.05,'ALMOST','NO URINE',None,AMB,78);return v
    if t<c['mon']:
        a=c['heart'];hz=2.3;pz=.05*max(0,math.sin((t*hz%1)*math.pi*2));im=heartbk(t,hz);v,p=cam(im,t,[(a,(150,250,1.45)),(c['keep'],(150,262,1.16)),(c['mon'],(150,240,1.24))]);v,p=view(im,*[i+q for i,q in zip(keys(t,[(a,(150,250,1.45)),(c['keep'],(150,262,1.14)),(c['mon'],(150,244,1.24))]),(0,0,pz))])
        if t<c['keep']:shift(v,9,26,'SHIFT 1',t-a-.15,True);shift(v,139,26,'SHIFT 2',t-a-.62,t>a+.9)
        else:hud(v,t,c['keep'])
        LB(v,t,a+.04,c['keep']-.05,'THE HEART WORKS','DOUBLE SHIFTS');LB(v,t,c['keep'],c['mon']-.05,'TO KEEP THAT','NUMBER UP',None,TL);return v
    if t<c['fridge']:
        a=c['mon'];im=housefr(t,(1,0,0,.55),(.05,.03),2.3);q=ss(t,a+.25,a+.6);v,p=cam(im,t,[(a,(150,255,1.11)),(c['sees'],(150,232,1.18)),(c['fridge'],(150,190,1.42))]);x0,y0=p(46,84);x1,y1=p(258,204);k=np.ones((VH,VW),bool);y0,x0=max(24,int(y0)),max(6,int(x0));y1,x1=int(y1),min(VW-6,int(x1));k[y0:y1,x0:x1]=False;kk=k&(BM[:VH,:VW]<q*1.1);v[kk]=(v[kk]*.30).astype(np.uint8)
        if q>.3:
            for th,cc in((9,(16,20,26)),(6,(196,206,212)),(2,(244,250,250))):cv2.rectangle(v,(x0,y0),(x1,y1),cc,th)
            y=y0+int(((t*.7)%1)*(y1-y0));v[y:y+2,x0+4:x1-4]=np.clip(v[y:y+2,x0+4:x1-4].astype(int)+[20,90,60],0,255)
        LB(v,t,a+.04,c['fridge']-.05,'THE MONITOR ONLY','SEES THE RENT',None,TL);return v
    if t<c['but']:
        a=c['fridge'];g=door(t,a+.22,.60);im=frfr(t,g,.45);v,p=cam(im,t,[(a,(150,260,1.12)),(a+.8,(160,280,1.24)),(c['but'],(154,310,1.60))],shake(t-a-.24,2));LB(v,t,a+.04,c['but']-.05,"IT DOESN'T SEE",'THE EMPTY FRIDGE',None,ICE);return v
    if t<c['that']:
        a=c['but'];b=c['burn'];d=c['leaves'];e=c['two'];dim=.80*ss(t,c['wo'],b+.3);o2=lp(.55,.0,ss(t,a+.3,c['wo']+.9));bu=ss(t,b,b+.3)*(1-.4*ss(t,d,e));g=ss(t,d,c['that'])*.95+.05*(t>d);lac=float(np.interp(t,[a,b,d,d+.6,e-.05,e+.12,c['that']],[.8,.9,1.1,1.45,1.92,2.3,3.2]))
        im=tisfr(t,dim,o2,g if t>d-.1 else 0,bu,lp(.55,.25,ss(t,a,b)));v,p=cam(im,t,[(a,(150,200,1.5)),(c['wo'],(150,220,1.18)),(b-.05,(150,250,1.12)),(b+.35,(150,300,1.75)),(d,(150,306,1.85)),(d+.6,(150,290,1.35)),(e,(150,270,1.16)),(c['that'],(150,276,1.30))],(1.5*math.sin(t*50)*(t>e),0));hud(v,t,a-.3 if t<c['wo'] else a-.5,(lac,a+.1))
        if t>e and int(t*4)%2==0:edge(v,(224,60,30))
        LB(v,t,a+.04,c['wo']-.05,'HIS CELLS DO','');LB(v,t,c['wo'],b-.05,'NOT ENOUGH','OXYGEN',None,BLU);LB(v,t,b,d-.05,'THEY BURN FUEL','THE EMERGENCY WAY',None,ORG);LB(v,t,d,e-.05,'IT LEAVES','LACTATE BEHIND',None,ORG);LB(v,t,e,c['starv']-.04,'ABOVE 2','' ,None,RED);LB(v,t,c['starv'],c['that']-.05,'SOMETHING IN HERE','IS STARVING');return v
    if t<c['low']:
        a=c['that'];im=facefr(t,.50,**vague(t+1.4));v,p=cam(im,t,[(a,(150,250,1.36)),(c['low'],(150,250,1.22))],shake(t-a-.24,6));hud(v,t,a-.5,(3.2,a-.5));stamp(v,t-a-.16,'SHOCK',135,384);int(t*3)%2==0 and edge(v,(224,30,50));return v
    if t<c['tis']:
        a=c['low'];im=monfr(t,1,(220,341,6),1.);v,p=cam(im,t,[(a,(150,240,1.15)),(c['tis'],(150,246,1.25))]);z=card(v,t-a-.02,'118','IS FINE',300);cross(v,t-a-.36,*z);return v
    if t<c['check']:
        a=c['tis'];im=tisfr(t,.92,.0,.9,.35,.2);v,p=cam(im,t,[(a,(150,330,1.6)),(c['check'],(150,262,1.14))]);LB(v,t,a+.04,c['check']-.05,'TISSUE WITHOUT','ITS OXYGEN',None,BLU);return v
    if t<c['sep']:
        k=0 if t<c['q2'] else 1 if t<c['q3'] else 2 if t<c['lac'] else 3
        if t<c['conf']:im=facefr(t,.44,open=(.7,.7),worry=.3,gaze=(0,0),mouth=.1);v,p=cam(im,t,[(c['check'],(150,250,1.12)),(c['conf'],(150,240,1.18))]);strip(v,t,-1);LB(v,t,c['check']+.04,c['conf']-.05,'SO CHECK','FOUR THINGS',None,TL);return v
        if k==0:
            im=facefr(t,.44,**dict(vague(t*1.7),worry=.8,brow=(.5,-.1)));v,p=cam(im,t,[(c['conf'],(150,236,1.30)),(c['q2'],(150,232,1.42))])
            for j in range(3):
                q=(t-c['conf'])*1.5-j*.33
                if q>0:y=int(150-26*math.sin(j*2)-30*(q%1));txt(v,(40 if j%2 else 232,y),'?',VT(48),(20,14,30),'mm');txt(v,(38 if j%2 else 230,y-2),'?',VT(48),(255,232,130),'mm')
        elif k==1:im=handfr(t,.80);v,p=cam(im,t,[(c['q2'],(150,206,1.24)),(c['q3'],(150,186,1.40))])
        elif k==2:im=bagfr(t+.2,.045);v,p=cam(im,t,[(c['q3'],(150,280,1.13)),(c['lac'],(150,330,1.45))])
        else:im=tubefr(t);v,p=cam(im,t,[(c['lac'],(150,250,1.30)),(c['sep'],(150,250,1.14))])
        strip(v,t,k);LB(v,t,c['conf'],c['q2']-.05,'IS HE CONFUSED?','',None,AMB);LB(v,t,c['q2'],c['q3']-.04,'IS HE COLD?','',None,ICE);LB(v,t,c['q3'],c['lac']-.05,'IS HE PASSING','URINE?',None,AMB,82);LB(v,t,c['lac'],c['sep']-.05,"WHAT'S",'THE LACTATE?');return v
    if t<c['paid']:
        a=c['sep'];im=handfr(t,.62,'opent',1,LINW)
        for j in range(16):
            u=(t*.7+j/16)%1;x=int(150+math.sin(j*5)*86+6*math.sin(t*4+j));y=int(330-290*u)
            if u<.85 and 0<y<H-12:q=np.array([(x+int(3*math.sin((y+i)*.35)),y+i) for i in range(0,16,2)],np.int32);cv2.polylines(im,[q],False,(255,214,140),2)
        v,p=cam(im,t,[(a,(150,200,1.20)),(c['paid'],(150,186,1.36))]);q=t-a-.35
        if q>0:
            y=int(lp(-50,30,ss(q,0,.14)));w=124;x=135-w//2;v[max(0,y+3):y+41,x+3:x+w+3]=(8,6,12);v[max(0,y-2):y+40,x-2:x+w+2]=(255,240,200) if int(t*5)%2 else (60,8,14);v[max(0,y):y+38,x:x+w]=(196,30,44);y>0 and txt(v,(135,y+20),'SEPSIS?',VT(32),(255,246,230),'mm')
        LB(v,t,a+.04,c['warm']-.05,'IN EARLY SEPSIS','');LB(v,t,c['warm'],c['paid']-.05,'THE HANDS','CAN STAY WARM',None,ORG);return v
    a=c['paid'];n=c['now'];g=door(t,n+.18,.62);gr=ss(t,LOOP-.34,LOOP-.06);im=frfr(t,g if t>n else 0,.75-.35*ss(t,n,n+.6),t-c['was']+.22,gr,t>LOOP-.20);v,p=cam(im,t,[(a,(160,170,1.75)),(n-.05,(156,190,1.5)),(n+.6,(156,268,1.16)),(LOOP-.34,(154,284,1.32)),(LOOP,(154,300,2.0))],shake(t-c['was']+.15,3));LB(v,t,a+.04,n-.05,'THE RENT','WAS PAID',None,TL);LB(v,t,n,LOOP-.36,'NOW GO LOOK','IN THE FRIDGE',None,ICE);return v
def tubefr(t):
    im=ramp(.42+.10*noise(H,W,20,6)-.0003*Y_,hx('061420 0c2434 14384a 1e4e60 2c6878'),.9).astype(np.uint8);x0,x1,y0,y1=112,188,120,400;sw=0
    g=ramp(np.clip(.5+.2*noise(H,W,(2,30),3),0,.99),hx('1a2434 2c3c50 44586e'),.9).astype(np.uint8);im[392:]=g[392:];im[392:395]=(120,150,170)
    m=np.zeros((H,W),np.uint8);cv2.rectangle(m,(x0,y0),(x1,y1-38),1,-1);cv2.circle(m,(150,y1-38),38,1,-1);k=m>0;s=np.roll(np.roll(k,8,0),12,1);im[s]=(im[s]*.5).astype(np.uint8);v=.55+.30*np.exp(-((X_-126)/6)**2)-.004*np.abs(X_-150);im[k]=ramp(np.clip(v,0,.99),hx('24384a 4c6a7c 80a0ae b8d0d8 ecf6f8'),.9)[k];top=206+2*np.sin(X_*.08+t*4);b=k&(Y_>top)&(np.abs(X_-150)<35);im[b]=ramp(np.clip(.44+.34*np.exp(-((X_-126)/6)**2)-.006*np.maximum(0,X_-150)+.04*noise(H,W,3,4),0,.99),hx('2a0410 500a18 80121e ae2428 d2463c f48a6c'),.9)[b];im[b&(Y_<top+3)]=(236,96,80);e=k&~(cv2.erode(m,np.ones((5,5)))>0);im[e]=(16,16,30)
    cv2.rectangle(im,(104,92),(196,138),(16,16,30),-1);im[95:136,107:194]=ramp(np.clip(.55+.3*np.exp(-((X_-126)/9)**2)-.12*(np.sin(X_*.9)>.4),0,.99),hx('2c3440 4a5666 6e7c8e 9aa8b6 ced8e0'),.9)[95:136,107:194]
    cv2.rectangle(im,(116,244),(184,336),(20,20,30),-1);im[246:335,118:183]=(244,238,220);im[246:252,118:183]=(214,100,30)
    for j in range(5):im[266+j*13:269+j*13,126:174-(j%2)*14]=(150,144,140)
    r=np.random.default_rng(2)
    for i in range(16):
        u=(t*.25+r.random())%1;x=int(120+60*r.random());y=int(388-(180)*u);kk=2
        if m[y,x] and not(240<y<340) and y>212:cv2.fillPoly(im,[np.array([(x,y-3),(x+3,y),(x,y+3),(x-3,y)],np.int32)],(255,150,40))
    return im
CK=['so','his','body','lost','skin','ves','hand','kid','almost','heart','mon','fridge','but','that','low','tis','check','conf','q2','q3','lac','sep','paid']
def frame(t):
    t=float(t)
    if t>=LOOP:
        q=(t-LOOP);v=hook(0. if 0 else -1)[0];return mosaic(v,max(0,1-q/.15))
    v=fr0(t);v=cuts(v,t,C,CK+[c['kid']+.52]);return v if t<LOOP-.1 else mosaic(v,max(0,1-(LOOP-t)/.1))
if __name__=='__main__':main('rentpaid',frame,DUR,sys.argv)
