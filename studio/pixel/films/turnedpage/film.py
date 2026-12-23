"""Same fever, different day: a ward calendar, a temperature that never changes, and a bowel join that is weakest on days three to five."""
import sys;sys.path.insert(0,'/home/claude/px/vid/turnedpage')
from kit import *
import kit
from sect import *
from facepe import paint,LP
C,DUR=cues('turnedpage',dict(fev=('same fever',0,-.05),mon=('on monday',0,-.08),wait=('it can',0,-.02),fri=('by friday',0,-.07),cant=('it cant',0,-.03),why=('why',0,-.04),sun=('on sunday',0,-.08),took=('took out',0,-.10),sew=('and sewed',0,-.05),two=('the two',0,-.02),warm=('monday',1,-.08),warm2=('shes',0,-.05),inj=('an operation',0,-.08),heat=('and the',0,-.05),pul=('her pulse',0,-.08),bel=('her belly',0,-.08),most=('most fevers',0,-.08),sett=('settle',0,-.05),chk=('so check',0,-.08),well=('if she',0,-.05),walk=('get her',0,-.08),noab=('no antibiotics',0,-.30),turn=('now turn',0,-.06),d3=('three days',0,-.10),d4=('four',0,-.10),d5=('five',0,-.10),deep=('deep inside',0,-.08),old=('the old',0,-.05),clr=('being',0,0),new=('and the',1,-.05),weak=('isnt strong',0,0),join=('the joint',0,-.05),low=('weaker',0,0),if_=('and if',0,-.06),opens=('opens',0,-.10),leak=('the bowel',0,-.08),race=('her pulse',1,-.08),pain=('the pain',0,-.08),cut=('and the',2,-.08),clean=('clean',0,-.05),perf=('perfect',0,-.05),fools=('it fools',0,-.08),f1=('fever',1,-.08),f2=('fast pulse',0,-.06),f3=('growing pain',0,-.06),thats=('thats a',0,-.08),until=('until you',0,-.05),call=('call the',0,-.08),frm=('and from',0,-.08),c1=('check the',0,-.08),c2=('the urine',0,-.06),c3=('and the',3,-.06),num=('the thermometer',0,-.08),numb=('a number',0,-.02),cal=('the calendar',1,-.08),name=('a name',0,-.02)),1.25)
LOOP=DUR-.50
pk=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
MID=pk('mid');WID=pk('wide');DOC=pk('doc');BOW=pk('bowel');PR=pk('props');FACE=pk('face');LUNG=asset('lungs')
DAYC={'SUN':0,'MON':1,'TUE':2,'WED':3,'THU':4,'FRI':5};DL=['SUN','MON','TUE','WED','THU','FRI']
MONW=(1.,.85,.0);FRIW=(.80,.12,.52)
mixw=lambda a,b,k:tuple(lp(x,y,k) for x,y in zip(a,b))
def flat(o,w):return np.clip(o['f'].astype(np.float32)*w[0]+o['s'].astype(np.float32)*w[1]+o['r'].astype(np.float32)*w[2],0,255).astype(np.uint8)
def big(s,k,col,sh=None):
    """VT48 text blown up k times -> rgb, mask"""
    f=VT(48);d=ImageDraw.Draw(Image.new('1',(1,1)));w=int(d.textlength(s,font=f))+4;I=Image.new('1',(w,50));ImageDraw.Draw(I).text((2,0),s,font=f,fill=1);m=np.array(I);y=np.flatnonzero(m.any(1));x=np.flatnonzero(m.any(0));m=m[y[0]:y[-1]+1,x[0]:x[-1]+1];return np.repeat(np.repeat(m,k,0),k,1)
def stampm(im,m,cx,cy_,col):
    h,w=m.shape;y,x=int(cy_-h/2),int(cx-w/2);q=im[y:y+h,x:x+w];q[m[:q.shape[0],:q.shape[1]]]=col
# ---------------------------------------------------------------- calendar pages
PW,PH=160,180
def _page(day,name=None):
    y,x=np.mgrid[0:PH,0:PW].astype(float);v=.80-.10*(y/PH)-.05*(x/PW)+.03*noise(PH,PW,8,DAYC[day]+3)+.02*noise(PH,PW,1.2,9);im=ramp(np.clip(v,0,.99),hx('a89a84 c4b69c dccfb4 ece2ca f8f0dc fffaf0'),.8).astype(np.uint8)
    hot=day in('WED','THU','FRI');hd=ramp(np.clip(.72-.5*y/46+.03*noise(PH,PW,3,2),0,.99),hx('4a0a18 7c1424 ae2234 d63e48 f06a66') if hot else hx('0a3038 145058 1e7476 349894 62bcb0') if day!='SUN' else hx('1a1840 2c2a68 444494 6464ba 9090da'),.8);k=y<44;im[k]=hd[k];im[44:46]=(40,16,24)
    n=DAYC[day];s='OPERATION' if n==0 else f'DAY {n}';txt(im,(PW//2,23),s,VT(32),(255,246,226),'mm')
    m=big(day,2,None);col=(120,20,34) if hot else (20,60,70) if day!='SUN' else (40,38,100);yf=78 if name else 96;stampm(im,m,PW//2+2,yf+2,(196,184,160));stampm(im,m,PW//2,yf,col)
    for i in range(0 if name else 6):                                     # little week strip, today ringed
        cx=20+i*24;cv2.rectangle(im,(cx-9,146),(cx+9,164),(150,138,120),1);txt(im,(cx+1,156),'SMTWTF'[i],SK,(90,80,76),'mm')
        if i==n:cv2.rectangle(im,(cx-10,145),(cx+10,165),(214,40,54),2)
        elif i<n:cv2.line(im,(cx-7,162),(cx+7,148),(190,120,110),1)
    if name:
        t=np.zeros_like(im);mm=big(name,2,None);tm=np.zeros((PH,PW),np.uint8);h,w=mm.shape;y0,x0=136-h//2,PW//2-w//2;tm[y0:y0+h,x0:x0+w]=mm;cv2.rectangle(tm,(x0-7,y0-8),(x0+w+6,y0+h+7),1,4);A=cv2.getRotationMatrix2D((PW/2,136),6,.94);tm=cv2.warpAffine(tm,A,(PW,PH),flags=0)>0;tm&=np.tile(B8+.5,(PH//8+1,PW//8+1))[:PH,:PW]<.94;im[tm]=(206,24,42)
    im[:2]=im[-2:]=im[:,:2]=im[:,-2:]=(96,80,70);return im
PG={d:_page(d) for d in DL};PGL=_page('FRI','LEAK')
HOLES=[(40,6),(80,6),(120,6)]
def quadA(q,w=PW,h=PH):return cv2.getAffineTransform(np.float32([[0,0],[w,0],[0,h]]),np.float32([q[0],q[1],q[3]]))
def oncal(im,o,pg,sh=1.):
    A=quadA(o['cal']);a=cv2.warpAffine(pg,A,(W,H),flags=0);m=cv2.warpAffine(np.full((PH,PW),255,np.uint8),A,(W,H),flags=0)>0;m&=o['mcal'];im[m]=np.clip(a[m]*np.array(sh),0,255).astype(np.uint8)
    for x,y in HOLES:p=(A@np.array([x,y-7,1])).astype(int);cv2.line(im,(p[0],p[1]-5),(p[0],p[1]+9),(30,30,44),4);cv2.line(im,(p[0],p[1]-5),(p[0],p[1]+8),(196,206,220),2)
def lcd(im,o,s='38.6',t=0.,hot=True):
    q=o['lcd'];w,h=112,54;p=np.zeros((h,w,3),np.uint8);p[:]=(8,28,30);p[::3]=(10,34,36);txt(p,(6,4),'TEMP',SK,(130,200,190));txt(p,(w-26,h//2+4),s,VT(48),(255,120,84) if hot else (90,240,180),'rm');txt(p,(w-5,h//2-2),'C',VT(32),(255,170,130) if hot else (150,240,200),'rm');cv2.circle(p,(w-20,h//2-14),2,(255,170,130),1);k=int(5+3*(math.sin(t*7)>0));cv2.circle(p,(10,h-12),k//2,(255,80,70),-1)
    A=quadA(q,w,h);a=cv2.warpAffine(p,A,(W,H),flags=0);m=(cv2.warpAffine(np.full((h,w),255,np.uint8),A,(W,H),flags=0)>0)&o['mlcd'];im[m]=a[m]
def flypage(v,pg,quad,u,side=1,tint=1.):
    """a torn page leaves the wall and comes past the camera. quad in screen px"""
    if not 0<u<1:return
    c=np.float32(quad).mean(0);e=u*u*(1.6-.6*u);s=1+.85*e;a=side*(70*u+20*u*u);A=np.radians(a);R_=np.array([[math.cos(A),-math.sin(A)],[math.sin(A),math.cos(A)]]);sq=1-.62*math.sin(math.pi*min(1,u*1.25));Q=(np.float32(quad)-c)*np.array([sq,1.]);Q=Q@R_.T*s;Q+=c+np.array([side*(235*e+50*u),-40*math.sin(math.pi*min(1,u*1.4))+300*e*u]);bend=np.float32([[0,0],[0,0],[-22*side*math.sin(u*3),-26*math.sin(u*3)],[10*side*math.sin(u*3),-34*math.sin(u*3)]]);Q=np.float32(Q+bend*s*.6)
    P=cv2.getPerspectiveTransform(np.float32([[0,0],[PW,0],[PW,PH],[0,PH]]),Q);a_=cv2.warpPerspective(pg,P,(VW,VH),flags=0);m=cv2.warpPerspective(np.full((PH,PW),255,np.uint8),P,(VW,VH),flags=0)>0
    sm=np.roll(np.roll(m,int(16*s*.6),0),int(10*side),1);v[sm]=(v[sm]*.62).astype(np.uint8);yy,xx=np.mgrid[0:VH,0:VW];sh=.86+.22*np.sin((xx*math.cos(A)+yy*math.sin(A))/ (30*s)+u*7);v[m]=np.clip(a_*sh[...,None],0,255).astype(np.uint8)[m];o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;v[o]=(30,16,22)
def hand(v,x,y,sc=1.,rot=0.):
    """pinch point of the hand at screen x,y"""
    q=PR['hand'];j=(np.array(q['J'][2][3])+np.array(q['J'][1][3]))/2;h,w=q['m'].shape;a=np.radians(rot);d=j-np.array([w/2,h/2]);d=sc*np.array([d[0]*math.cos(a)+d[1]*math.sin(a),-d[0]*math.sin(a)+d[1]*math.cos(a)]);cx,cy_=x-d[0],y-d[1]
    A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=cx-w/2;A[1,2]+=cy_-h/2;aa=cv2.warpAffine(q['im'],A,(VW,VH),flags=0);m=cv2.warpAffine(q['m'].astype(np.uint8),A,(VW,VH),flags=0)>0;s=np.roll(np.roll(m,9,0),-7,1)&~m;v[s]=(v[s]*.6).astype(np.uint8);v[m]=aa[m]
def rip(v,p,o,t,T,pgs,side0=1,D=.46):
    """T: rip times, pgs: page leaving at each"""
    Q=[p(*c) for c in o['cal']]
    for i,(tt,pg) in enumerate(zip(T,pgs)):flypage(v,pg,Q,(t-tt)/D,1 if (i+side0)%2 else -1)
    return Q
def dust(v,t,n=26):
    r=np.random.default_rng(2)
    for i in range(n):
        x=(r.uniform(0,VW)+t*r.uniform(3,9))%VW;y=(r.uniform(0,330)-t*r.uniform(2,8))%330
        if math.sin(t*2+i)>-.2:v[int(y),int(x)]=np.minimum(255,v[int(y),int(x)].astype(int)+60)
# ---------------------------------------------------------------- small instruments
def box(v,x,y,w,h,c=(70,220,240)):v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(8,8,14);v[y:y+h,x:x+w]=(12,26,32);v[y:y+2,x:x+w]=c
def calchip(v,day,x=12,y=26,flip=1.,al=1.):
    w,h=58,58;yy=int(lp(-80,y,al))
    if yy<0:return
    hot=DAYC[day]>2;I=Image.fromarray(v);d=ImageDraw.Draw(I);d.fontmode='1';d.rectangle((x+3,yy+3,x+w+3,yy+h+3),fill=(6,6,12));d.rectangle((x-1,yy-1,x+w+1,yy+h+1),fill=(16,14,24));d.rectangle((x,yy,x+w,yy+h),fill=(246,238,220));d.rectangle((x,yy,x+w,yy+14),fill=(206,44,58) if hot else (68,68,148) if day=='SUN' else (30,116,118))
    for k in(13,44):d.rectangle((x+k-2,yy-5,x+k+2,yy+5),fill=(180,190,206),outline=(20,20,32))
    ox=int(d.textlength(day,font=VT(32))/2);yo=int(26*(1-flip));d.text((x+w//2-ox+1,yy+15+yo),day,font=VT(32),fill=(24,20,34));s=f'DAY {DAYC[day]}' if day!='SUN' else 'DAY 0';d.text((x+w//2-int(d.textlength(s,font=SK)/2)+1,yy+46),s,font=SK,fill=(150,30,44) if hot else (60,60,90));v[:]=np.array(I)
def wavef(ph):
    ph=ph%1;g=lambda c,s:np.exp(-((ph-c)/s)**2);return .12*g(.12,.035)-.14*g(.215,.012)+1.*g(.245,.016)-.26*g(.28,.014)+.26*g(.48,.055)
def pulse(v,t,rate,x=80,y=26,w=176,h=58,word='CALM',col=(70,240,170)):
    box(v,x,y,w,h,col);v[y+3:y+h:9,x:x+w]=(14,40,44);v[y+2:y+h,x:x+w:11]=(14,40,44);txt(v,(x+7,y+6),'PULSE',SK,(150,200,200));xs=np.arange(x+4,x+w-66);ph=(t-(x+w-66-xs)/62.)*rate;yy=(y+h-13-30*wavef(ph)).astype(int);P=[np.stack([xs,yy],1).astype(np.int32)];cv2.polylines(v,P,False,tuple(int(q*.4) for q in col),3);cv2.polylines(v,P,False,col,1);b=wavef(t*rate-.24+.245);txt(v,(x+w-8,y+h//2+4),word,VT(32),col if not(word=='FAST' and int(t*8)%2) else (255,226,220),'rm')
def gauge(v,t,k,x=80,y=26,w=176,h=58):
    n=10;f=int(round(k*n));c=(70,230,160) if k>.55 else (255,186,70) if k>.3 else (255,74,88);box(v,x,y,w,h,c);txt(v,(x+8,y+7),'JOIN STRENGTH',SK,(190,214,214))
    for i in range(n):x0=x+8+i*16;q=c if i<f else (30,52,60);v[y+24:y+48,x0:x0+13]=q;v[y+24:y+26,x0:x0+13]=np.minimum(255,np.array(q)+40)
    if k<.3 and int(t*7)%2:cv2.rectangle(v,(x-2,y-2),(x+w+1,y+h+1),(255,90,90),2)
def tick(v,x,y,q,c=(40,200,140),s=1):
    if q<=0:return
    P=[(x,y+6*s),(x+6*s,y+13*s),(x+18*s,y-3*s)]
    for w,cc in((6+2*(s-1),(8,20,22)),(3+2*(s-1),c)):
        cv2.line(v,P[0],P[1],cc,w)
        if q>.5:cv2.line(v,P[1],P[2],cc,w)
# ---------------------------------------------------------------- her face
def _fbg(pal,win):
    im=ramp(np.clip(.42+.08*noise(H,W,26,3)+.30*np.exp(-((X-win)**2+(Y-120)**2)/16000),0,.99),hx(pal),.9).astype(np.uint8);im[300:308]=(np.array(im[300:308])*.6).astype(np.uint8);return im
FBM=_fbg('5c2a1c 80402a a25a3a c0764e d89066 e8a880 f3bf9c fad4b8',250);FBF=_fbg('14081c 24102c 3a1a3c 54264a 74344e 94484e',20)
_K=[cv2.dilate(d['m'].astype(np.uint8),np.ones((3,3)))>0 for d in FACE]
def face(t,o=0.,eye=1.,worry=0.,gaze=(0,0),pale=0.,smile=0.,flush=0.,bg=None,dy=0,tint=(1,1,1),sweat=0.):
    i=int(round(cl(o)*5));d=FACE[i];P=d['P'];im=(FBM if bg is None else bg).copy();a=paint(d['im'],P,d['face'],eye,worry,gaze,1.,0.,smile,0.,flush,pale);x,y=P[...,0],P[...,1];sk=d['face']&(P[...,2]>-.045);mx,my=-.0075,.6985;u=(x-mx)/.0262;g=(d['im']@np.array([.3,.59,.11]))/255.
    if i>0:
        q=i/5.;bot=my-.0004-.0150*q*np.clip(1-np.abs(u)**2.3,0,1)**.65;k=sk&(np.abs(u)<1)&(y<my+.0002)&(y>bot-.0085*np.clip(1-np.abs(u)**2.4,0,1)**.7);w=ramp(np.clip(g*.9+.10,0,.99),LP,.7);a[k]=w[k];z=sk&(np.abs(u)<.97)&(y<my-.0002)&(y>bot);a[z]=(40,6,16);a[z&(y<bot+.004*q)&(np.abs(u)<.6)]=(150,52,60);tq=.0036 if i>2 else -1;a[z&(y>my-tq)&(np.abs(u)<.72)]=(238,230,218);e=sk&(np.abs(u)<1)&(np.abs(y-bot)<.0007);a[e]=(58,10,20)
    a=np.clip(a*np.array(tint),0,255).astype(np.uint8)
    if sweat>0:
        r=np.random.default_rng(4)
        for j in range(15):
            bx,by=r.uniform(-.050,.040),r.uniform(.800,.832)
            if j>10:bx=(-.066 if j%2 else .056)+r.uniform(-.004,.004);by=r.uniform(.70,.77)
            by-=.022*((t*.35+j*.37)%1)*(j%3==0);e=np.hypot(x-bx,(y-by)*.75)<.0017;e&=sk;a[e]=(196,206,214);e=np.hypot(x-bx+.0005,(y-by)*.75-.0005)<.0008;a[e&sk]=(255,255,255)
    m=d['m'];s=np.roll(m,dy,0) if dy else m;a=np.roll(a,dy,0) if dy else a;ol=np.roll(_K[i],dy,0) if dy else _K[i];im[ol]=(12,6,18);im[s]=a[s];return im
def gsp(t,T=.62):return max(0,math.sin(2*math.pi*t/T))**.7
def blink(t,o):return .06 if (t%2.3)>2.19 else o
FT=(1.0,.82,.86)
def fmon(t):return face(t,.0,blink(t,.74),.0,(.04*math.sin(t*1.3),0),0,.38,.38,None,int(round(1.5*math.sin(t*2.4))))
def ffri(t):o=gsp(t,.50);return face(t,.25+.6*o,blink(t,1.05),1.,(.05*math.sin(t*2),0),.35,0,.55,FBF,-int(round(4*o)),FT,1.)
# ---------------------------------------------------------------- the room
def sky(im,o,w,night=0.):
    q=o['win'];x0,y0=q.min(0);x1,y1=q.max(0);k=o['sky']&(X>=x0-3)&(X<=x1+3)&(Y>=y0-3)&(Y<=y1+3);u=np.clip((Y-y0)/(y1-y0),0,1);a=ramp(np.clip(.35+.6*u,0,.99),hx('2a6cb0 4a90cc 78b4de a8d4ea d8eef0'),.9);b=ramp(np.clip(.2+.75*u,0,.99),hx('2a1440 5a2456 9c3a58 dc6a4c f8a858'),.9);im[k]=(a*(1-night)+b*night).astype(np.uint8)[k];r=np.random.default_rng(6);x=x0-2
    while x<x1+2:
        wd=int(r.integers(4,9));h=r.uniform(.10,.42)*(y1-y0)
        if abs(x-(x0*.62+x1*.38))<4:h=.80*(y1-y0);wd=3
        m=k&(X>=x)&(X<x+wd)&(Y>y1-h);c=np.array([92,128,168])*(1-night)+np.array([50,24,56])*night;im[m]=c;im[m&(X<x+1.5)]=np.minimum(255,c*1.35);x+=wd+r.integers(0,3)
def midroom(o,w,pg,t,temp='38.6',sh=(1,1,1)):
    im=flat(o,w);oncal(im,o,pg,sh);lcd(im,o,temp,t,temp>'38');return im
def calm(t):return MID['calm'][int(round(1+math.sin(t*2.2)))]
def worry(t):return MID['worry'][[0,1,2,1][int(t*3.2)%4]]
SHF=(1.0,.80,.82)
WHO=lambda k:mixw(MONW,FRIW,k)
def wide(t,u):
    """walking past her empty bed. u 0..1 along the floor"""
    o=WID['empty'];im=flat(o,MONW);sky(im,o,MONW);oncal(im,o,PG['MON']);lcd(im,o,'38.6',t);w=WID['walk'][int(t*7.5)%8];dx=int(lp(-34,150,u));a=flat(w,MONW);k=np.roll(w['her'],dx,1);k[:,:max(0,dx)]=False
    s=np.roll(k,(5,8),(0,1))&~k&(Y>300);im[s]=(im[s]*.72).astype(np.uint8);im[k]=np.roll(a,dx,1)[k];return im,dx
TH=hx('06041c 140a3c 2c1060 541a78 8a2078 c03058 e85a34 f8922a fcc83e fff08a ffffff')
def thermal(t,q):
    """heat camera: q seconds since the heat starts to spread from the belly"""
    o=calm(t);g=(o['f']@np.array([.3,.59,.11],np.float32))/255.;b=np.array([128.,352.]);d=np.hypot(X-b[0],(Y-b[1])*1.0);h=ss(q,.0,1.5);spread=np.clip((q*150-d)/40.,0,1) if q>0 else 0*d
    v=.06+.40*g;k=o['her'];v[k]=(.44+.20*(g-.4)+.26*spread*(.85+.15*np.sin(t*4))+.18*np.exp(-(d/20)**2)*(1+.4*math.sin(t*9)))[k];r=(d-(t*120)%150);v[k&(np.abs(r)<5)&(q>0)]+=.09;v[~k]+=(.10*np.exp(-(d/90)**2)*h)[~k];v+=.02*n4;return ramp(np.clip(v,0,.95),TH,1.),k
# ---------------------------------------------------------------- the bowel from outside
SHI,DYJ=BOW['shift'],BOW['dy'];RG,RGL,RGR=BOW['ring'],BOW['ringL'],BOW['ringR']
def _gutbg():
    g=BOW['gut'];im=ramp(np.clip(.34+.10*n3-.0004*Y,0,.99),hx('12040e 240a18 3c1222 541c2c 6c2a36'),.9).astype(np.uint8);a=(g['im']*np.array([.50,.42,.52])).astype(np.uint8);im[g['m']]=a[g['m']]
    # mesentery: a fan of fat with its vessels feeding the bowel from below
    e=258+7*np.sin(X/33.)+5*np.sin(X/13.+2);k=(Y>e)&(Y<520);t=cells(H,W,13,11,hx('3a1c06 6a3a0c 9c6418 c48c2c e0b04a f2d078 fce8ac'),(44,20,8),23,jit=.45)[0].astype(np.uint8);fold=.80+.20*np.sin((X-150)/(10+.05*np.maximum(Y-258,0))+n3);t=(t*np.clip(fold*(1.02-.0012*(Y-258)),0,1.05)[...,None]).clip(0,255).astype(np.uint8);im[k]=t[k];im[(np.abs(Y-e)<1.3)]=(40,14,12)
    r=np.random.default_rng(8)
    for i in range(9):
        x1=8+i*36;x0=150+(x1-150)*.42;P=bez([(x0,520),(lp(x0,x1,.4)+r.uniform(-9,9),430),(x1+r.uniform(-8,8),340),(x1,262)],24)
        for w,c in((7,(50,10,16)),(5,(168,34,44)),(2,(244,140,110))):cv2.polylines(im,[P.round().astype(np.int32)],False,c,w)
        P=P+[7,0]
        for w,c in((6,(12,14,44)),(4,(58,72,150)),(1,(150,170,226))):cv2.polylines(im,[P.round().astype(np.int32)],False,c,w)
        for s in(-1,1):
            Q=bez([P[14],P[14]+[s*10,-18],P[14]+[s*17,-50]],10).round().astype(np.int32);cv2.polylines(im,[Q],False,(50,10,16),4);cv2.polylines(im,[Q],False,(196,52,54),2)
    return im
GBG=_gutbg()
_BX=(BOW['L']['m'].shape[1]-W)//2
def pc(im,k,dx,dy,sq=0.,al=None):
    a,m=BOW[k]['im'],BOW[k]['m'];x,y=int(round(dx)),int(round(dy));h,w=m.shape;x0=_BX-x;ys=np.arange(H)-y;xs=np.arange(W)+x0;ok=(ys>=0)&(ys<h);okx=(xs>=0)&(xs<w);M_=np.zeros((H,W),bool);M_[np.ix_(ok,okx)]=m[np.ix_(ys[ok],xs[okx])];A=np.zeros((H,W,3),np.uint8);A[np.ix_(ok,okx)]=a[np.ix_(ys[ok],xs[okx])]
    if al is not None:M_&=RIM<al
    s=np.roll(M_,9,0)&~M_;im[s]=(im[s]*.55).astype(np.uint8);im[M_]=A[M_];return M_
def rp(R,i):return np.array([R[0][i],R[1][i]]) if R.shape[0]==2 else R[i]
NST=len(RG);RG_=np.array([rp(RG,i) for i in range(NST)])-[_BX,0];_l=np.r_[0,np.cumsum(np.hypot(*np.diff(RG_,axis=0).T))];NST=11;RG_=np.stack([np.interp(np.linspace(0,_l[-1],NST),_l,RG_[:,i]) for i in(0,1)],1)[::-1]
ST_=[i for i in range(1,NST-1)]
def stitch(im,i,q,loose=0.,t=0.):
    """one thread across the seam; q 0..1 drawn"""
    c=RG_[i];n=RG_[min(NST-1,i+1)]-RG_[max(0,i-1)];n=n/np.linalg.norm(n);u=np.array([n[1],-n[0]]);u=u if u[0]>0 else -u;L=7+loose*4;a=c-u*L;b=c+u*L;e=a+(b-a)*q;mid=(a+e)/2+np.array([0,-2-6*loose])
    P=[bez([a,mid,e],8).round().astype(np.int32)]
    for w,cc in((4,(24,10,40)),(2,(84,92,220)),(1,(170,186,255))):cv2.polylines(im,P,False,cc,w)
    if q>=1:
        k=(c+u*3).round().astype(int);cv2.circle(im,tuple(int(z) for z in k),3,(20,12,50),-1);cv2.circle(im,(int(k[0])-1,int(k[1])-1),1,(120,134,240),-1)
        for s in(-1,1):f=(k+np.array([5+3*loose,s*5+math.sin(t*3+i)])).astype(int);cv2.line(im,tuple(int(z) for z in k),tuple(int(z) for z in f),(90,100,220),1)
HOLE=5
def bowel(t,cutk=0.,out=0.,close=0.,sew=0.,gap=0.,flu=0.):
    """cutk: cut lines glow; out: middle piece lifted away; close: ends brought together; sew 0..1 stitches; gap: one stitch gives; flu: fluid"""
    im=GBG.copy();w=1.2*math.sin(t*2.1);dl=SHI*close;dy=DYJ*close
    pc(im,'R',-dl,-dy+w)
    if out<1:pc(im,'M',10*out,-w*0+w-300*out**1.6,al=None)
    pc(im,'L',dl,dy+w)
    if 0<cutk and out<=0:
        for s in(-1,1):
            c=np.array([(q[0]+s*SHI,q[1]-s*DYJ*0-s*4) for q in RG_]);n=max(2,int(len(c)*cl(cutk*1.3)));P=[(c[:n]+[0,w]).round().astype(np.int32)];cv2.polylines(im,P,False,(255,246,200),3);cv2.polylines(im,P,False,(255,120,70),1)
    if close>=1:
        P=[(RG_+[0,w]).round().astype(np.int32)];cv2.polylines(im,P,False,(120,30,44),3);cv2.polylines(im,P,False,(236,140,124),1)
        if flu>0 or gap>0:
            c=RG_[HOLE]+[0,w];h=(cv2.ellipse(np.zeros((H,W),np.uint8),(int(c[0]),int(c[1])),(max(1,int(8*gap)),max(1,int(19*gap))),6,0,360,1,-1)>0);r2=cv2.dilate(h.astype(np.uint8),np.ones((5,5)))>0;r3=cv2.dilate(h.astype(np.uint8),np.ones((9,9)))>0;im[r3]=(im[r3]*np.array([1,.5,.5])).astype(np.uint8);im[r2]=(255,150,130);im[h]=(46,6,20)
        for j,i in enumerate(ST_):
            q=cl(sew*len(ST_)-j)
            if q>0 and not(gap>0 and i==HOLE):stitch(im,i,q,.8*gap*(abs(i-HOLE)==1),t)
        if gap>0:                                            # the one that gave way
            c=RG_[HOLE]+[0,w];
            for s in(-1,1):P=[bez([c+[s*10,-6],c+[s*18,-16*gap],c+[s*(20+3*math.sin(t*5+s)),4-10*gap]],8).round().astype(np.int32)];cv2.polylines(im,P,False,(24,10,40),4);cv2.polylines(im,P,False,(110,124,236),2)
        if flu>0:
            m=np.zeros((H,W),np.uint8);c=RG_[HOLE]+[0,w]
            for a,p,r,ph in FL_:
                u=(p+t*.38)%1;s=u*330
                if s>flu*340:continue
                spread=lp(4,16,cl(s/70)) if s<70 else 16+(s-70)*.62;x=c[0]+3+a*spread+(3*math.sin(t*2+ph));y=c[1]+4+s*.92+(9*(1-abs(a)) if s>70 else 0);cv2.circle(m,(int(x),int(y)),int(r+1+(s>70)*3),1,-1)
            cv2.ellipse(m,(int(c[0]+1),int(c[1]+2)),(6,12),0,0,360,1,-1);goo(im,cv2.GaussianBlur(m*255,(13,13),0)>100,t)
    return im
# ---------------------------------------------------------------- paper temperature chart
def chart(t,q):
    im=ramp(np.clip(.80+.04*n3+.02*n1-.0002*Y,0,.99),hx('b8a88c d2c4a6 e6dcc2 f4ecd8 fcf8ea'),.8).astype(np.uint8);g=((X.astype(int)%12)==0)|((Y.astype(int)%12)==0);im[g]=(im[g]*np.array([.92,.95,.99])).astype(np.uint8);x0,x1,y0,y1=76,290,92,312
    for i,s in enumerate(('39','38','37')):
        y=y0+20+i*84;cv2.line(im,(x0,y),(x1,y),(150,170,190),1);txt(im,(x0-8,y),s,VT(32),(60,56,80),'rm')
    cv2.line(im,(x0,y0),(x0,y1),(40,36,60),2);cv2.line(im,(x0,y1),(x1,y1),(40,36,60),2);txt(im,(44,y0-22),'TEMPERATURE',VT(32),(60,56,80),'lm')
    for i,s in enumerate(('MON','TUE','WED')):txt(im,(x0+36+i*72,y1+18),s,VT(32),(60,56,80),'mm')
    Yt=lambda T:y0+20+(39-T)*84;P=np.array([(x0+8,Yt(37.3)),(x0+36,Yt(38.6)),(x0+62,Yt(38.35)),(x0+92,Yt(37.7)),(x0+120,Yt(37.25)),(x0+160,Yt(37.0)),(x0+200,Yt(36.95))]);u=np.linspace(0,1,120);P=np.stack([np.interp(u,np.linspace(0,1,len(P)),gaussian_(P[:,i])) for i in(0,1)],1);n=max(2,int(120*q));p=[P[:n].round().astype(np.int32)]
    cv2.polylines(im,[p[0]+[2,3]],False,(200,186,160),5);cv2.polylines(im,p,False,(206,40,54),4);cv2.polylines(im,p,False,(250,120,110),1);e=p[0][-1]
    k=np.array([(0,0),(9,-20),(50,-86),(66,-76),(24,-11)])+e;cv2.fillPoly(im,[k[[1,2,3,4]].astype(np.int32)],(236,176,40));cv2.fillPoly(im,[k[[0,1,4]].astype(np.int32)],(248,222,180));cv2.polylines(im,[k[[0,1,2,3,4]].astype(np.int32)],True,(40,24,20),2);cv2.line(im,tuple(int(z) for z in k[1]+[7,5]),tuple(int(z) for z in k[2]+[8,5]),(255,220,110),2);cv2.circle(im,tuple(int(z) for z in e),2,(40,20,30),-1)
    return im,e
def gaussian_(a):return a.astype(float)
# ---------------------------------------------------------------- other pictures
def rings(v,x,y,t,k=1.,R=60):
    for j in range(3):
        u=(t*1.1+j/3)%1;r=int(8+R*u);c=(255,70,70) if u<.6 else (190,40,60);cv2.ellipse(v,(int(x),int(y)),(r,int(r*.72)),0,0,360,(40,4,14),4);cv2.ellipse(v,(int(x),int(y)),(r,int(r*.72)),0,0,360,c,2)
    cv2.circle(v,(int(x),int(y)),int(6+2*math.sin(t*12)),(255,226,190),-1);cv2.circle(v,(int(x),int(y)),4,(230,40,50),-1)
def therm(im,x,y,t,sc=1.,rot=0.,s='38.6',col=(255,150,60)):
    d=PR['therm'];a=d['im'].copy();h,w=d['m'].shape;p=np.zeros((40,126,3),np.uint8);p[:]=(16,38,34);p[::3]=(18,44,40);txt(p,(60,21),s,VT(48),col,'mm');txt(p,(112,21),'C',VT(32),col,'mm');cv2.circle(p,(102,11),2,col,1);A=quadA(d['q'],126,40);k=cv2.warpAffine(np.full((40,126),255,np.uint8),A,(w,h),flags=0)>0;a[k]=cv2.warpAffine(p,A,(w,h),flags=0)[k]
    m=d['m'];s_=np.zeros((h,w),bool);put(im,np.zeros_like(a)+np.array([20,8,22],np.uint8),m,x+8,y+13,sc,rot,al=.5);put(im,a,m,x,y,sc,rot)
def phone(t,q):
    im=PR['tray'].copy();d=PR['phone'];r=(math.sin(t*70)*2.2 if (t*1.6)%1<.62 else 0);p=np.zeros((180,92,3),np.uint8);g=np.linspace(0,1,180)[:,None];p[:]=np.clip(np.array([12,60,70])*(1-g[...,None])+np.array([8,22,44])*g[...,None],0,255)
    txt(p,(46,26),'WARD',VT(32),(214,240,236),'mm');txt(p,(46,52),'CALLING',VT(32),(130,240,200),'mm')
    for i in range(3):
        u=(t*1.2+i/3)%1;cv2.circle(p,(46,98),int(8+26*u),tuple(int(z*(1-u)+20*u) for z in(120,240,200)),2)
    cv2.circle(p,(46,98),11,(240,246,240),-1);cv2.rectangle(p,(44,90),(48,106),(214,40,54),-1);cv2.rectangle(p,(38,96),(54,100),(214,40,54),-1);cv2.circle(p,(22,152),13,(210,44,56),-1);cv2.circle(p,(70,152),13,(40,190,110),-1);cv2.line(p,(17,152),(27,152),(255,240,236),3);cv2.line(p,(65,152),(70,157),(240,255,244),3);cv2.line(p,(70,157),(76,146),(240,255,244),3)
    a=d['im'].copy();A=quadA(d['q'],92,180);k=cv2.warpAffine(np.full((180,92),255,np.uint8),A,(W,H),flags=0)>0;a[k]=cv2.warpAffine(p,A,(W,H),flags=0)[k];m=d['m'];put(im,np.zeros_like(a)+np.array([10,16,40],np.uint8),m,150+9+r,260+11,1.25,0,al=.55);put(im,a,m,150+r,260,1.25,2*math.sin(t*50)*(r!=0))
    for s in(-1,1):
        for j in range(3):
            if r!=0:rr=112+j*14+int(6*((t*4)%1));cv2.ellipse(im,(150,258),(rr,rr),0,(-24 if s>0 else 156),(24 if s>0 else 204),(255,240,200) if j%2 else (110,230,220),3)
    return im
BLK=ramp(np.clip(.36+.10*n3+.14*np.exp(-((X-90)**2+(Y-200)**2)/26000),0,.99),hx('08101c 0e1a2c 162840 203a56 2e4e6c'),.9).astype(np.uint8)
def tile(v,y,h,im,cx,cy_,z,s,q,col,t):
    """one picture strip sliding in"""
    if q<=0:return
    dx=int(VW*(1-ss(q,0,.16)));a=cv2.warpAffine(im,np.float32([[1/z,0,cx-VW/2/z],[0,1/z,cy_-h/2/z]]),(VW,h),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP);v[y:y+h,dx:]=a[:,:VW-dx];v[y-2:y,dx:]=(12,10,22);v[y+h:y+h+2,dx:]=(12,10,22);v[y:y+h,dx:dx+5]=col
    if q>.12 and s:
        w=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=VT(32)))+14;v[y+h-37:y+h-5,14+3:14+w+3]=(10,8,16);v[y+h-40:y+h-8,14:14+w]=CREAM[y+h-40:y+h-8,14:14+w];v[y+h-12:y+h-10,20:20+w-14]=col;txt(v,(21,y+h-40),s[:int((q-.1)*60)],VT(32),(22,18,30))
def lungsim(t):
    im=BLK.copy();b=1+.025*math.sin(t*4);put(im,LUNG['im'],LUNG['m'],150,250,.98*b);y=int(110+((t*150)%270));k=np.abs(Y-y)<2;im[k]=np.minimum(255,im[k].astype(int)+[30,70,80]).astype(np.uint8);return im
def potim(t):
    im=ramp(np.clip(.40+.08*n3+.12*np.exp(-((X-120)**2+(Y-220)**2)/20000)-(Y>300)*.12,0,.99),hx('08202a 0e3440 164a56 20626c 2e7a82'),.9).astype(np.uint8);p=PR['pot'];a=p['im'].copy();put(im,np.zeros_like(a),p['m'],168,268,1.,0,al=.5);put(im,a,p['m'],160,258,1.)
    for i in range(12):u=(t*.5+i*.37)%1;x=128+((i*37)%62);y=lp(318,276,u);cv2.circle(im,(int(x+2*math.sin(t*3+i)),int(y)),1+i%2,(255,240,170),1)
    return im
def skinim(t,scan=0.):
    im=SKIN.copy()
    if scan:
        y=int(130+((t*170)%240));k=(np.abs(Y-y)<2)&(np.abs(X-150)<92);im[k]=np.minimum(255,im[k].astype(int)+[50,60,50]).astype(np.uint8)
    return im
FBIG=lambda k:PGL if k else PG['FRI']
_OH=(150,240)
# ---------------------------------------------------------------- the film
CAMM=(158,232,1.13)
def hook0(t,T):
    """the frame the film starts and ends on"""
    im=midroom(calm(t),MONW,PG['MON'],t);return view(im,*CAMM)
def handcorner(p,o,dx=0,dy=0):q=p(*o['cal'][2]);return q[0]-8+dx,q[1]-8+dy
RT=[.10,.32,.54,.76]
def frame(t):
    c=C;t=float(t)
    if t<c['mon'] or t>=LOOP:                              # the pages fly, the number stays
        T=t if t<LOOP else 0.;tt=t if t<LOOP else t-DUR;n=sum(T>=r for r in RT) if t<LOOP else 0;k=ss(T,.5,1.0);o=worry(t) if n>=4 else calm(tt);im=midroom(o,WHO(k),PG[DL[1+n]],t,sh=[lp(1,x,k) for x in SHF]);dx,dy=shake(T-.76,4);v,p=view(im,*[a+b for a,b in zip(keys(T,[(0,CAMM),(.9,(158,236,1.16)),(1.12,(160,244,1.2)),(c['mon'],(190,262,1.34))]),(dx,dy,0))]);dust(v,t)
        rip(v,p,calm(0),T,RT,[PG[d] for d in DL[1:5]])
        x,y=handcorner(p,calm(0));u=ss(T,.06,.36);
        if u<1:hand(v,x+190*u,y+60*u-30*math.sin(u*3.1),.92,-14*u)
        if t<LOOP:
            LB(v,t,.02,c['fev']-.04,'SAME PATIENT','');LB(v,t,c['fev'],c['mon']-.05,'SAME FEVER','',p(296,240) if 0 else None,RED)
            if t>c['fev']:
                q=calm(0)['lcd'];a,b=p(*q.min(0)),p(*q.max(0));
                if int(t*7)%2:cv2.rectangle(v,(a[0]-5,a[1]-5),(min(VW-3,b[0]+5),b[1]+5),(255,236,120),2)
    elif t<c['sun']:                                       # Monday against Friday
        a=c['mon'];b=c['fri'];s=ss(t,b,b+.18);K=keys(t,[(a,(150,238,1.14)),(b,(150,236,1.2)),(c['why'],(150,236,1.24)),(c['sun'],(150,232,1.34))]);v,_=view(fmon(t),*K)
        if s>0:
            w2,_=view(ffri(t),*K);x0=int(lp(VW,VW//2,s));v[:,x0:]=w2[:,x0:];v[:,max(0,x0-3):x0+3]=(14,10,22);v[:,max(0,x0-1):x0+1]=(255,214,120)
        calchip(v,'MON',12,26);box(v,12,322,72,34,(255,150,90));txt(v,(48,339),'38.6',VT(32),(255,160,96),'mm')
        if s>=1:
            calchip(v,'FRI',200,26);box(v,186,322,72,34,(255,74,88));txt(v,(222,339),'38.6',VT(32),(255,110,96),'mm')
            if int(t*6)%2:v[:,-5:]=v[:5,135:]=v[-5:,135:]=(224,30,50)
        LB(v,t,c['wait'],b-.03,'IT CAN WAIT','',None,GRN);LB(v,t,b+.10,c['why']-.02,'BY FRIDAY',"IT CAN'T");LB(v,t,c['why'],c['sun']-.03,'WHY?','')
    elif t<c['warm']:                                      # Sunday: the operation
        a=c['sun'];k=c['took'];s=c['sew'];ck=ss(t,k-.30,k-.02);ou=ss(t,k+.05,k+1.0);cz=ss(t,s-.25,s+.30);sw=cl((t-s-.32)/.78);im=bowel(t,ck,ou,cz,sw);v,p=view(im,*keys(t,[(a,(150,236,1.12)),(k,(150,234,1.30)),(k+.9,(150,234,1.14)),(s+.3,(152,236,1.6)),(c['warm'],(158,238,1.9))]));calchip(v,'SUN',al=ss(t,a-.02,a+.12));LB(v,t,a+.05,k-.04,'SUNDAY:','THE OPERATION',None,BLU);LB(v,t,k,s-.05,'A PIECE OF BOWEL','COMES OUT');LB(v,t,s,c['warm']-.05,'TWO ENDS','SEWN TOGETHER',None,GRN)
        if ck>0 and ou<=0 and int(t*20)%2:flash(v,.12)
    elif t<c['inj']:                                       # Monday: warm
        a=c['warm'];o=calm(t);im=midroom(o,MONW,PG['MON'],t);g=ss(t,c['warm2'],c['warm2']+.4)*(.55+.45*math.sin(t*5));k=o['her']&(RIM<.55*g);im[k]=np.clip(im[k]*[1.05,.72,.6]+[60,16,4],0,255).astype(np.uint8);v,p=view(im,*keys(t,[(a,(176,170,1.5)),(a+.5,(168,200,1.3)),(c['inj'],(134,300,1.62))]));dust(v,t);LB(v,t,a+.05,c['inj']-.05,'MONDAY:',"SHE'S WARM",None,GOLD)
    elif t<c['pul']:                                       # heat camera
        a=c['inj'];h=c['heat'];im,k=thermal(t,t-h);v,p=view(im,*keys(t,[(a,(134,340,2.0)),(a+.5,(132,330,1.9)),(h,(132,330,1.94)),(h+.9,(138,320,1.5)),(c['pul'],(138,318,1.46))]));x,y=p(128,352);r=int(24+4*math.sin(t*8))
        for sx in(-1,1):
            for sy in(-1,1):cv2.line(v,(x+sx*r,y+sy*r),(x+sx*(r-9),y+sy*r),(240,255,250),2);cv2.line(v,(x+sx*r,y+sy*r),(x+sx*r,y+sy*(r-9)),(240,255,250),2)
        for i in range(120):v[90+i,250:258]=TH[int((1-i/120)*10.9)]
        cv2.rectangle(v,(249,89),(258,210),(230,240,240),1);calchip(v,'MON');box(v,186,26,72,34,(255,150,90));txt(v,(222,43),'38.6',VT(32),(255,160,96),'mm');LB(v,t,a+.05,h-.04,'AN OPERATION','IS AN INJURY',None,GOLD);LB(v,t,h,c['pul']-.05,'THE BODY ANSWERS','WITH HEAT')
    elif t<c['bel']:                                       # calm pulse
        a=c['pul'];v,p=view(fmon(t),*keys(t,[(a,(150,244,1.14)),(c['bel'],(150,238,1.26))]));calchip(v,'MON');pulse(v,t,1.15);LB(v,t,a+.05,c['bel']-.04,'CALM PULSE','',None,GRN)
    elif t<c['most'] or c['chk']<=t<c['walk']:             # hands on
        first=t<c['most'];a=c['bel'] if first else c['chk'];b=.5-.5*math.cos((t-a)*2*math.pi/1.15);o=DOC[int(round(b*2))];im=flat(o,MONW);oncal(im,o,PG['MON']);lcd(im,o,'38.6',t);z=[(a,(150,300,1.35)),(c['most'],(122,316,1.62))] if first else [(a,(140,280,1.18)),(c['walk'],(140,286,1.26))];v,p=view(im,*keys(t,z));dust(v,t)
        if first:calchip(v,'MON');LB(v,t,a+.05,c['most']-.05,'SOFT BELLY','',None,GRN)
        else:
            w,h,x,y=214,122,42,236;q=ss(t,a+.02,a+.16);hh=max(3,int(h*q));v[y+4:y+hh+4,x+4:x+w+4]=(6,6,10);v[y-2:y+hh+2,x-2:x+w+2]=(110,200,190);v[y:y+hh,x:x+w]=(10,24,30)
            if q>.98:
                for i,(s,dt) in enumerate((('CALM PULSE',.20),('SOFT BELLY',.42),('CLEAN WOUND',.64))):
                    if t>a+dt-.08:txt(v,(x+48,y+7+i*37),s,VT(32),(236,240,236))
                    tick(v,x+14,y+19+i*37,(t-a-dt)/.10,(70,240,170))
            LB(v,t,a+.05,c['well']-.03,'CHECK HER OVER','',None,GOLD);LB(v,t,c['well'],c['walk']-.05,'IF SHE','LOOKS WELL...',None,GRN)
    elif t<c['chk']:                                       # the chart comes down by itself
        a=c['most'];q=lp(.12,1,ss(t,a+.15,c['chk']-.35));im,e=chart(t,q);v,p=view(im,*keys(t,[(a,(146,240,1.12)),(c['chk'],(150,244,1.15))]));LB(v,t,a+.05,c['sett']-.04,'MOST FEVERS','THIS EARLY',None,GOLD);LB(v,t,c['sett'],c['chk']-.05,'SETTLE BY','THEMSELVES',None,GRN)
    elif t<c['turn']:                                      # walking, no antibiotics
        a=c['walk'];u=(t-a)/(c['turn']-a);im,dx=wide(t,u);v,p=view(im,*keys(t,[(a,(100,290,1.42)),(c['turn'],(186,290,1.36))]));dust(v,t);LB(v,t,a+.03,c['noab']-.02,'GET HER WALKING','',None,GRN);n=c['noab']
        if t>=n:z=card(v,t-n,'ANTIBIOTICS','FOR EVERY FEVER',34);cross(v,t-n-.34,*z)
    elif t<c['deep']:                                      # turn the calendar
        a=c['turn'];T=[a+.42,c['d3'],c['d4'],c['d5']];n=sum(t>=r for r in T);k=[0,.12,.40,.70,1.][n];k0=[0,0,.12,.40,.70][n];q=1 if n==0 else ss(t,T[n-1],T[n-1]+.3);kk=lp(k0,k,q);o=calm(t) if n<3 else worry(t);im=midroom(o,WHO(kk),PG[DL[1+n]],t,'37.0' if 0<n<4 else '38.6',sh=[lp(1,x,kk) for x in SHF]);sx=int(lp(-60,360,((t-a)*.42)%1));d=(X+.45*Y-sx-90);g=(np.abs(d)<34)&(Y<380);im[g]=np.minimum(255,im[g].astype(int)+[26,20,8]).astype(np.uint8)
        dx,dy=shake(t-(T[n-1] if n else -9),5);v,p=view(im,*[x+y for x,y in zip(keys(t,[(a,(158,200,1.2)),(a+.45,(172,132,1.54)),(c['d5']+.1,(172,130,1.62)),(c['deep']-.18,(166,140,1.6)),(c['deep'],(128,350,3.4))]),(dx,dy,0))]);rip(v,p,calm(0),t,T,[PG[d] for d in DL[1:5]]);x,y=handcorner(p,calm(0))
        nx=min([r-t for r in T if r>t]+[9]);ls=min([t-r for r in T if r<=t]+[9])
        if nx<.30:hand(v,x+130*ss(nx,.06,.30),y+40*ss(nx,.06,.30),1.,-6)
        elif ls<.22:u=ls/.22;hand(v,x+150*u,y+50*u-20*math.sin(3*u),1.,-14*u)
        LB(v,t,a+.05,c['d3']-.05,'NOW TURN','THE CALENDAR',None,GOLD)
        for i,(k_,s) in enumerate((('d3','3 DAYS'),('d4','4 DAYS'),('d5','5 DAYS'))):LB(v,t,c[k_]+.02,(c[('d4','d5','deep')[i]])-.05,s,'',None,RED if i==2 else GOLD)
    elif t<c['race']:                                      # inside the join
        a=c['deep'];d1=a+.62;st=lp(.62,.42,ss(t,c['old'],c['new']))-.27*ss(t,c['weak'],c['low']);lk=c['leak']
        if t<d1:v,p=view(bowel(t,0,1,1,1),*keys(t,[(a,(158,238,1.5)),(d1-.15,(164,232,2.3)),(d1,(166,230,5.)) ]))
        elif t<lk:
            cr=ss(t,c['clr']-.25,c['new']);gr=ss(t,c['new']-.05,c['weak']+.7);op=ss(t,c['opens']-.12,lk)+.10*ss(t,c['if_'],c['opens']);im=joinscene(t,cr,gr,op,cl((t-c['opens']+.02)*2.4));dx,dy=shake(t-c['opens'],8);v,p=view(im,*[x+y for x,y in zip(keys(t,[(d1,(150,240,2.4)),(d1+.35,(150,246,1.34)),(c['new'],(150,262,1.5)),(c['join'],(150,250,1.7)),(c['if_'],(150,262,1.42)),(lk,(150,270,1.18))]),(dx,dy,0))])
        else:dx,dy=shake(t-lk,7);v,p=view(bowel(t,0,1,1,1,ss(t,lk,lk+.25),cl((t-lk)*1.05+.12)),*[x+y for x,y in zip(keys(t,[(lk,(166,250,2.1)),(c['race'],(160,280,1.42))]),(dx,dy,0))])
        dd=3+min(2,int(max(0,(t-c['old'])/1.55)));f=(t-c['old'])/1.55;calchip(v,DL[dd],flip=cl((f%1)*8) if 0<f<2.9 else 1);gauge(v,t,st*(1-ss(t,c['opens'],c['opens']+.2)))
        LB(v,t,a+.05,c['old']-.05,'DEEP INSIDE','',None,BLU);LB(v,t,c['old'],c['new']-.04,'THE OLD EDGES','ARE CLEARED AWAY',None,GOLD);LB(v,t,c['new'],c['join']-.04,'NEW TISSUE',"ISN'T STRONG YET",None,GOLD);LB(v,t,c['join'],c['if_']-.04,'THE JOIN IS','AT ITS WEAKEST');LB(v,t,c['if_'],lk-.03,'IF IT OPENS...','');LB(v,t,lk,c['race']-.05,'BOWEL LEAKS','INTO HER BELLY')
        if t>c['opens'] and int(t*7)%2:edge(v,(224,30,50))
    elif t<c['pain']:                                      # the pulse races
        a=c['race'];v,p=view(ffri(t),*keys(t,[(a,(150,240,1.16)),(c['pain'],(150,232,1.40))]));calchip(v,'FRI');pulse(v,t,2.5,word='FAST',col=(255,84,92));LB(v,t,a+.05,c['pain']-.05,'HER PULSE RACES','')
        if int(t*5)%2:edge(v,(224,30,50))
    elif t<c['cut']:                                       # the pain climbs
        a=c['pain'];o=worry(t);im=midroom(o,FRIW,PG['FRI'],t,sh=SHF);j=1.5*math.sin(t*31);v,p=view(im,*[x+y for x,y in zip(keys(t,[(a,(140,300,1.36)),(c['cut'],(134,318,1.72))]),(j,0,0))]);x,y=p(*o['pt']);rings(v,x,y,t,1,int(lp(34,96,ss(t,a,c['cut']))));q=ss(t,a+.05,c['cut']-.15);box(v,236,96,20,220,(255,74,88));hh=int(212*q);v[312-hh:312,240:252]=(230,50,60);v[312-hh:312-hh+3,240:252]=(255,210,180);txt(v,(246,84),'PAIN',SK,(255,226,220),'mm');LB(v,t,a+.05,c['cut']-.05,'THE PAIN CLIMBS','')
    elif t<c['f1']:                                        # the skin looks perfect
        a=c['cut'];f=c['fools'];im=skinim(t)
        if t>f:
            u=ss(t,f,f+.5);b=bowel(t,0,1,1,1,1,1.);b=cv2.warpAffine(b,np.float32([[1.15,0,150-1.15*160],[0,1.15,250-1.15*262]]),(W,H),flags=0);d=np.hypot(X-150,(Y-250)*.86);R=u*92;k=d<R;im[k]=b[k];e=np.abs(d-R)<2.4;im[e]=(255,240,190);im[np.abs(d-R-4)<1.6]=(30,14,24)
        v,p=view(im,*keys(t,[(a,(150,240,1.14)),(c['clean'],(150,238,1.5)),(f,(150,240,1.6)),(f+.45,(150,246,1.22)),(c['f1'],(150,246,1.3))]));calchip(v,'FRI')
        if t>c['clean'] and t<f:tick(v,196,40,(t-c['clean'])/.12,(70,240,170),2)
        if t>c['clean'] and t<f:                            # a glint runs along it
            y=lp(130,360,((t-c['clean'])*1.6)%1);x_,y_=p(150,y);cv2.line(v,(x_-9,y_),(x_+9,y_),(255,255,240),2);cv2.line(v,(x_,y_-9),(x_,y_+9),(255,255,240),2)
        LB(v,t,a+.05,c['clean']-.04,'THE CUT','ON HER SKIN',None,GOLD);LB(v,t,c['clean'],f-.04,'CLEAN.','PERFECT.' if t>c['perf'] else '',None,GRN);LB(v,t,f,c['f1']-.05,'IT FOOLS','EVERYONE')
    elif t<c['thats']:                                     # three signs together
        a=c['f1'];v=(BLK[:VH,:VW]*.7).astype(np.uint8);b1=ramp(np.clip(.4+.08*n3+.2*np.exp(-((X-90)**2+(Y-240)**2)/9000),0,.99),hx('3a0a18 5c1424 82222e aa3a38 d05c44'),.9).astype(np.uint8);therm(b1,152,254+2*math.sin(t*3),t,.82,3+1.2*math.sin(t*2.2));tile(v,24,136,b1,150,238,1.05,'FEVER',t-a-.02,(255,150,60),t)
        b2=np.zeros((H,W,3),np.uint8);b2[:]=(6,18,22);b2[::10]=(10,38,42);b2[:,::10]=(10,38,42);xs=np.arange(4,296);ph=(t-(296-xs)/110.)*2.5;yy=(262-64*wavef(ph)).astype(int);P=[np.stack([xs,yy],1).astype(np.int32)];cv2.polylines(b2,P,False,(110,24,34),7);cv2.polylines(b2,P,False,(255,84,92),3);tile(v,164,136,b2,150,245,1.,'FAST PULSE',t-c['f2'],(255,84,92),t)
        o=worry(t);b3=midroom(o,FRIW,PG['FRI'],t,sh=SHF);x,y=o['pt'];rings(b3,x,y,t,1,48);tile(v,304,136,b3,146,342,.96,'GROWING PAIN',t-c['f3'],(224,40,60),t)
    elif t<c['call']:                                      # leak until proven otherwise
        a=c['thats'];dx,dy=shake(t-a-.04,11);v,p=view(bowel(t,0,1,1,1,1,1),*[x+y for x,y in zip(keys(t,[(a,(166,240,2.6)),(a+.16,(164,262,1.62)),(c['call'],(162,268,1.44))]),(dx,dy,0))]);calchip(v,'FRI');gauge(v,t,0);flash(v,t-a-.03);LB(v,t,a+.05,c['until']-.04,"THAT'S A LEAK",'');LB(v,t,c['until'],c['call']-.05,'UNTIL YOU PROVE',"IT ISN'T",None,GOLD)
        if int(t*6)%2:edge(v,(224,30,50))
    elif t<c['frm']:                                       # phone
        a=c['call'];v,p=view(phone(t,t-a),*keys(t,[(a,(150,262,1.14)),(c['frm'],(150,262,1.3))]));LB(v,t,a+.04,c['frm']-.05,'CALL THE SURGEON','')
    elif t<c['num']:                                       # day five on
        a=c['frm'];b=c['c1']
        if t<b:im=midroom(worry(t),FRIW,PG['FRI'],t,sh=SHF);v,p=view(im,*keys(t,[(a,(170,170,1.3)),(b,(172,128,1.58))]));q=calm(0)['cal'];x,y=p(q[0][0]+PW*.80,q[0][1]+PH*.86);LB(v,t,a+.05,b-.05,'FROM DAY 5 ON','CHECK THREE MORE',None,GOLD)
        else:
            v=(BLK[:VH,:VW]*.7).astype(np.uint8);v[:]=v;tile(v,24,136,lungsim(t),150,226,1.0,'CHEST',t-b+.02,(90,200,240),t);tile(v,164,136,potim(t),158,258,1.0,'URINE',t-c['c2'],(255,200,70),t);tile(v,304,136,skinim(t,1),150,240,1.35,'WOUND',t-c['c3'],(70,230,170),t)
            for y,k in((24,b),(164,c['c2']),(304,c['c3'])):tick(v,232,y+16,(t-k-.22)/.12,(70,240,170))
    elif t<c['cal']:                                       # a number
        a=c['num'];b=ramp(np.clip(.42+.08*n3+.24*np.exp(-((X-100)**2+(Y-190)**2)/15000),0,.99),hx('3a1812 5c2a1c 80402a a25a3a c0764e d89066 e8a880'),.9).astype(np.uint8);therm(b,150,232+3*math.sin(t*2.6),t,.92,-26+2*math.sin(t*1.7));v,p=view(b,*keys(t,[(a,(150,240,1.14)),(c['numb'],(176,226,1.5)),(c['cal'],(180,224,1.62))]));dust(v,t);LB(v,t,a+.05,c['numb']-.03,'THE THERMOMETER','',None,GOLD);LB(v,t,c['numb'],c['cal']-.05,'GIVES YOU','A NUMBER',None,GOLD)
    else:                                                  # a name, and back to Monday
        a=c['cal'];n=c['name'];R=[LOOP-.46,LOOP-.34,LOOP-.22,LOOP-.10];k=sum(t>=r for r in R);d=5-k;kk=1-k/4;pg=(PGL if t>n else PG['FRI']) if k==0 else PG[DL[d]];o=worry(t) if k<2 else calm(t-DUR);im=midroom(o,WHO(kk),pg,t,sh=[lp(1,x,kk) for x in SHF]);dx,dy=shake(t-n,6);v,p=view(im,*[x+y for x,y in zip(keys(t,[(a,(160,190,1.24)),(n-.1,(172,128,1.58)),(R[0],(172,128,1.62)),(LOOP,CAMM)]),(dx,dy,0))]);dust(v,t);Q=[p(*q) for q in calm(0)['cal']]
        for i,r in enumerate(R):u=1-(t-r+.20)/.20;flypage(v,PG[DL[4-i]],Q,u*.9 if 0<u<1 else 0,1 if i%2 else -1)
        x,y=handcorner(p,calm(0));u=ss(t,LOOP-.24,LOOP)
        if u>0:hand(v,x+170*(1-u),y+60*(1-u),.92,0)
        LB(v,t,a+.05,n-.03,'THE CALENDAR','',None,GOLD);LB(v,t,n,R[0]+.05,'GIVES YOU','A NAME')
    return cuts(v,t,C,['mon','sun','warm','inj','pul','bel','most','chk','walk','turn','deep',c['deep']+.62,'leak','race','pain','cut','f1','thats','call','frm','c1','num','cal'])
if __name__=='__main__':main('turnedpage',frame,DUR,sys.argv)
