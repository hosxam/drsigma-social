import sys;sys.path.insert(0,'/home/claude/px/vid/alcohol')
from scen import *
import kit;_b=kit._b
C,DUR=cues('alcohol',dict(why=('so why',0,-.06),look=('look at',0,-.10),brake=('it has',0,-.10),acc=('and an',0,-.04),years=('and for',0,-.08),push=('pushed',0,-.45),fought=('so the',0,-.10),weaker=('it made',0,-.06),built=('and it',0,-.0),only=('thats the',0,-.10),awake=('stay awake',0,-.1),
  take=('now take',0,-.10),away=('away',0,-.05),oneday=('in one',0,-.05),weak=('the break',2,-.05),stuck=('the accelerator',0,-.08),slam=('stuck',0,-.02),nothing=('and nothing',0,-.02),six=('six hours',0,-.10),shake=('his hands',0,-.05),sweat=('and he',0,-.02),h24=('by 24',0,-.10),seiz=('he can',0,.05),
  day=('by day',0,-.10),burn=('hes burning',0,-.10),bugs=('and hes',0,-.05),gone=('arent there',0,-.02),hung=('he isnt',0,-.08),fire=('his brain',1,-.10),dont=('so dont',0,-.10),off=('sleep it',0,.18),benzo=('a benzodiazepine',0,-.10),press=('pushes the',0,-.02),same=('same break',0,-.05),let=('then you',0,-.10),slowly=('slowly',0,-.05),
  thia=('and give',0,-.04),sugar=('any sugar',0,-.05),quit=('he quit',1,-.12),good=('good',0,-.05),now=('now dont',0,-.05),alone=('do it',0,-.10)),tail=1.05)
c=C
def mans(n):
    o=[]
    for d in ld(n):m=Man(d);m.d=d;o.append(m)
    return o
SWP,SHK,RST,TRM,SWT,STF=[mans(n) for n in('sweep','shake','rest','trem','swat','stiff')];CLO=mans('close')[0];SKN_,BRN=ld('side');BB,BBn=ld('brainB');HND=pickle.load(open('/home/claude/px/vid/appendix/hands.pkl','rb'))['flat']
AL=(60,20,4);TL=(2,30,24)
# ---------------------------------------------------------------- hud
def act(t):
    f=np.interp(t,[0,c['look'],c['years'],c['push']+.45,c['push']+1.1,c['fought'],c['weaker']+.3,c['only'],c['awake']+.2,c['away'],c['oneday'],c['weak'],c['slam'],c['slam']+.3,c['nothing'],c['six'],c['h24'],c['h24']+.8,c['day'],c['burn'],c['bugs'],c['fire'],c['fire']+.4,c['press'],c['press']+.6,c['same']+.3,c['let'],c['quit'],DUR],[.5,.5,.5,.42,.20,.19,.24,.42,.5,.5,.56,.62,.66,.76,.80,.80,.82,.92,.90,.93,.95,.95,1,1,.84,.60,.52,.5,.5]);return float(f)
def eeg(x,a):return a**1.5*(math.sin(x*(5+20*a))*.55+math.sin(x*(11+31*a)+1.3)*.45+(math.sin(x*(3+7*a))>.93)*.8*a)
def hud(v,t,t0=0,al=1):
    a=act(t);y=int(lp(-54,26,ss(t,t0,t0+.18)));x0,x1,h=14,256,42
    if y<-44:return
    st,col=('SLOWED',(110,190,255)) if a<.34 else ('NORMAL',(70,240,170)) if a<.60 else ('RACING',(255,190,70)) if a<.89 else ('STORM',(255,74,88))
    Z=np.zeros((h+6,x1-x0+6,3),np.uint8);Z[:]=(150,164,172);Z[1:-1,1:-1]=(10,20,28)
    # dial
    cx,cy,r=30,38,24
    for i in range(17):
        q=i/16;g=math.pi*(1-q);cc=(60,130,200) if q<.3 else (40,170,120) if q<.6 else (220,150,40) if q<.85 else (230,50,66);cv2.line(Z,(int(cx+(r-5)*math.cos(g)),int(cy-(r-5)*math.sin(g))),(int(cx+r*math.cos(g)),int(cy-r*math.sin(g))),cc,3)
    g=math.pi*(1-cl(a+(.03*math.sin(t*37) if a>.6 else .012*math.sin(t*9))));cv2.line(Z,(cx,cy),(int(cx+(r-3)*math.cos(g)),int(cy-(r-3)*math.sin(g))),(255,250,236),2);cv2.circle(Z,(cx,cy),4,(224,60,70),-1)
    # trace
    X0,X1=62,150;Z[6:h,X0:X1]=(6,14,20);Z[6:h:9,X0:X1]=(12,36,42);Z[6:h,X0:X1:11]=(12,36,42);p=np.array([(X0+i,int(np.clip(24-15*eeg((t-(X1-X0-i)/70)*2.2+0,act(max(0,t-(X1-X0-i)/70))),7,h-2))) for i in range(X1-X0)],np.int32);cv2.polylines(Z,[p],False,tuple(int(q*.4) for q in col),3);cv2.polylines(Z,[p],False,col,1)
    txt(Z,(158,5),'BRAIN',SK,(150,200,200));on=a<.89 or int(t*6)%2==0
    txt(Z,(157,12),st,VT(32),col if on else tuple(int(q*.55) for q in col))
    b0=max(0,-y);v[max(0,y)+3:y+h+9,x0+2:x1+8]=(v[max(0,y)+3:y+h+9,x0+2:x1+8]*.35).astype(np.uint8);v[max(0,y-3):y+h+3,x0-3:x1+3]=Z[max(0,3-y) if y<3 else 0:]
def since(v,t,t0,s,hrs):
    """clock since the last drink"""
    if t<t0:return
    y=int(lp(-40,78,ss(t,t0,t0+.18)));x0,w,h=11,146,38
    if y<2:return
    v[y+3:y+h+3,x0+3:x0+w+3]=(v[y+3:y+h+3,x0+3:x0+w+3]*.35).astype(np.uint8);v[y-1:y+h+1,x0-1:x0+w+1]=(150,164,172);v[y:y+h,x0:x0+w]=(10,20,28);cx,cy,r=x0+19,y+19,14;cv2.circle(v,(cx,cy),r,(236,228,208),-1);cv2.circle(v,(cx,cy),r,(90,100,110),1)
    for i in range(12):a=i*math.pi/6;v[int(cy-10*math.cos(a)),int(cx+10*math.sin(a))]=(60,52,66)
    a=hrs*2*math.pi/12;cv2.line(v,(cx,cy),(int(cx+6*math.sin(a)),int(cy-6*math.cos(a))),(22,18,30),2);b=a*12;cv2.line(v,(cx,cy),(int(cx+9*math.sin(b)),int(cy-9*math.cos(b))),(224,40,56),1)
    txt(v,(x0+38,y+3),'SINCE LAST DRINK',SK,(150,200,200));txt(v,(x0+38,y+8),s,VT(32),(255,214,110))
# ---------------------------------------------------------------- people in places
def sweatb(im,m,t,x,y,n=10,k=1.,seed=2):
    """beads run down the face; m Man, x,y paste centre"""
    r=np.random.default_rng(seed)
    for i in range(n):
        tm=i%2==0;bx=r.choice([-1,1])*(r.uniform(58,68) if tm else r.uniform(4,52));y0=r.uniform(790,825) if tm else r.uniform(846,862);p=(t*r.uniform(.25,.55)+r.uniform())%1;by=y0-(max(0,p-.35)/.65)**1.6*(80 if tm else 20)
        if abs(bx)>74-max(0,(745-by))*.5 or by<700:continue
        px,py=m.px(bx,by);px+=x-m.w/2;py+=y-m.h/2;s=max(1,int(round(m.s/420*(.6+.5*min(1,p*3))*k)))
        px,py=int(px),int(py);w=max(1,s//2);L=s+int(p*1.2*s)
        if p>.4:cv2.line(im,(px,py-L-int(9*m.s/600)),(px,py),tuple(int(q_) for q_ in np.clip(im[int(np.clip(py-L-8,0,H-1)),int(np.clip(px,0,W-1))].astype(int)+34,0,255)),1)
        cv2.ellipse(im,(px+1,py+1),(w+1,L),0,0,360,(104,52,44),-1);cv2.ellipse(im,(px,py),(w,L),0,0,360,(186,214,232),-1);im[int(np.clip(py-L//2,0,H-2)):int(np.clip(py-L//2,0,H-2))+2,int(np.clip(px-w+1,0,W-1))]=(255,255,255)
def kitchen(t,m,f,arm=True,gl=None,x=120,warm=0.,pre=None):
    im=KIT_.copy();sh=1.0
    o=cv2.dilate(m.m.astype(np.uint8),np.ones((3,3),np.uint8))>0;put(im,np.zeros_like(m.im)+np.array([14,8,14],np.uint8),o,x,260);put(im,f,m.m,x,260)
    z=(Y_>386)&cv2.warpAffine(m.m.astype(np.uint8),np.float32([[1,0,x-m.w/2],[0,1,260-m.h/2]]),(W,H),flags=0).astype(bool);im[z]=(im[z]*np.array([.34,.30,.40])).astype(np.uint8)
    if pre:pre(im)
    im[TABM]=TAB[TABM]
    if gl:
        gx,gy,gr=gl;k=((X_-gx-5)/20)**2+((Y_-gy)/4)**2<1
        if gr==0:im[k&TABM]=(im[k&TABM]*.5).astype(np.uint8)
    if arm:
        a=m.d['armR'];s_=np.zeros((H,W),bool);A=np.float32([[1,0,x-m.w/2+5],[0,1,260-m.h/2+12]]);s_=cv2.warpAffine(a.astype(np.uint8),A,(W,H),flags=0)>0;s_&=TABM;im[s_]=(im[s_]*.55).astype(np.uint8)
    if gl:glass(im,gx,gy,gr)
    if arm:o=cv2.dilate(a.astype(np.uint8),np.ones((3,3),np.uint8))>0;put(im,np.zeros_like(m.im)+np.array([14,8,14],np.uint8),o&~m.m,x,260);put(im,f,a,x,260)
    return im
HIT0,HITG=.05,.40
def hook(t):
    k=cl((t-.0)/.24);i=int(round(6*k));q=t-HITG
    if t<.26:m=SWP[i]
    elif t<.62:m=SWP[int(round(lp(6,3,cl((t-.26)/.36))))]
    else:m=SHK[int(t*22)%4]
    f=m.face(open=(1,1) if t<.75 else (1.1,1.1),pup=(2.1,2.1),mouth=.35 if t<.7 else .12,brow=-.6 if t<.6 else .8,pain=.9 if t<.6 else .55,gaze=(1.8,-1.2) if t<.9 else (.8+.4*math.sin(t*3),-2.0),pale=.12)
    if t<HIT0:g=(165,356,0)
    elif t<.17:p=(t-HIT0)/.12;g=(lp(165,236,p),356-3*math.sin(p*3.1),-14*p)
    elif t<HITG:p=(t-.17)/(HITG-.17);g=(lp(236,254,p),356+70*p*p-8*math.sin(p*3.1),-14+150*p)
    else:g=None
    im=kitchen(t,m,f,True,None);
    if g:
        gx,gy,gr=g
        if gr==0:kk=((X_-gx-5)/20)**2+((Y_-gy)/4)**2<1;im[kk&TABM]=(im[kk&TABM]*.5).astype(np.uint8)
        glass(im,gx,gy,gr);a=m.d['armR'];put(im,f,a,120,260)
        if t>.05:
            for j in range(9):r=np.random.default_rng(j);p=t-.06;_b(im,gx+r.uniform(-16,20)+30*p,gy-46-r.uniform(4,20)*(1+3*p)+300*p*p,int(r.integers(2,4)),AMB,AL)
    shards(im,q,248,424);sweatb(im,m,t,120,260,8,.8);return im,q
SKW=np.clip((np.arange(520)[:,None]*np.ones((1,300))),0,520)
def sidehead(t,op,firek=0.,bg=None,glow=0.):
    """profile; op 0..1 opens a window on the brain"""
    im=(NET*.42).astype(np.uint8) if bg is None else bg.copy();y=1.5*math.sin(t*1.7);bx,by=136,214
    g=np.hypot((X_-bx),(Y_-by));z=(g<170)&(BT<.45*(1-g/170)*(.6+.4*math.sin(t*6)));im[z]=np.clip(im[z].astype(int)+(np.array([90,40,10]) if firek>.3 else np.array([20,40,80])),0,255).astype(np.uint8)
    o=cv2.dilate(SKN_['m'].astype(np.uint8),np.ones((3,3),np.uint8))>0;put(im,np.zeros_like(SKN_['im'])+np.array([14,8,14],np.uint8),o,150,260+y);put(im,SKN_['im'],SKN_['m'],150,260+y)
    if op>0:
        D_=np.hypot((_XS-bx)/1.12,(_YS-by)/.92)+2*NS;R=op*96;k=(D_<R)&SKN_['m'];a=np.zeros_like(SKN_['im']);a[:]=(26,14,34);b=BRN['im'] if firek<=0 else firebrain(BRN,t,firek);a[BRN['m']]=b[BRN['m']]
        e=(np.abs(D_-R)<2.2)&SKN_['m'];a[e]=(255,220,170);e2=(np.abs(D_-R+3)<1.2)&k;a[e2]=(120,40,36);put(im,a,k|e,150,260+y)
    return im
_YS,_XS=np.mgrid[0:520,0:300].astype(float);NS=noise(520,300,6,3);FN=[noise(1040,300,4,40,.8),noise(1040,300,11,41,.8)]
FP=hx('1a0408 460a0c 8a1610 cc3414 f4681c ffa032 ffd460 fff4b4 ffffff')
def firebrain(d,t,k):
    l=(d['im']@np.array([.3,.59,.11]))/255;o1,o2=int(t*150)%520,int(t*90)%520;n=.6*FN[0][o1:o1+520]+.8*FN[1][o2:o2+520];v=.16+.42*l+.16*n+.05*math.sin(t*17);f=FP[np.clip(np.floor(np.clip(v,0,.99)*9+np.tile(B8,(65,38))[:520,:300]*.9),0,8).astype(int)]
    if k<1:q=np.tile(B8+.5,(65,38))[:520,:300]<k;return np.where(q[...,None],f,d['im'])
    return f
def embers(im,t,x,y,w,n=30,h=170):
    for i in range(n):
        r=np.random.default_rng(i);p=(t*r.uniform(.5,1.1)+r.uniform())%1;px=x+r.uniform(-w,w)+10*math.sin(t*5+i);py=y-p*h;s=2 if p<.4 else 1;cv2.circle(im,(int(px),int(py)),s,(255,220,120) if p<.35 else (255,130,40) if p<.7 else (150,40,30),-1)
def arcs(im,t,spread,sc=1.,cx=150,cy=250,n=9,m=None):
    """lightning crawling over the cortex, spreading from one spot"""
    r=np.random.default_rng(int(t*20));src=np.array([cx-10,cy-46])
    for i in range(int(2+n*spread)):
        a=r.uniform(0,6.28);R=spread*r.uniform(40,150);p=src+np.array([math.cos(a)*R*.95,math.sin(a)*R*.72+18*spread]);b=a+r.uniform(-1.6,1.6);L=r.uniform(24,64);q=[p]
        for s in range(6):q.append(q[-1]+L/6*np.array([math.cos(b),math.sin(b)])+r.normal(0,5,2))
        q=np.round(np.array(q)).astype(np.int32)
        if m is not None:
            q=np.array([z for z in q if 0<=z[1]<H and 0<=z[0]<W and m[z[1],z[0]]],np.int32)
            if len(q)<2:continue
        cv2.polylines(im,[q],False,(70,90,255),6);cv2.polylines(im,[q],False,(150,200,255),3);cv2.polylines(im,[q],False,(255,255,255),1);cv2.circle(im,tuple(q[0]),4,(255,250,210),-1)
def storm(t,t0):
    im=(NET*.35).astype(np.uint8);sp=ss(t,t0+.12,t0+1.0);y=int(1.5*math.sin(t*50)*sp);bm=put(im,np.zeros_like(BB['im'])+np.array([10,4,12],np.uint8),cv2.dilate(BB['m'].astype(np.uint8),np.ones((3,3),np.uint8))>0,150,250+y)
    d=np.hypot((_XS-140)/1.25,(_YS-206));wv=d+5*NS;R=sp*185;a=BB['im'].copy();hot=(wv<R)&BB['m'];g=np.tile(B8+.5,(65,38))[:520,:300]<(.40+.25*np.sin(d*.16-t*24));z=hot&g;a[z]=np.clip(a[z]*.6+np.array([110,130,255])*.55,0,255).astype(np.uint8);e=(np.abs(wv-R)<4)&BB['m'];a[e]=(255,246,200);put(im,a,BB['m'],150,250+y);arcs(im,t,sp,m=bm);return im
def bed(t,m,f,by=330,dy=0.,dx=0.,arms=True,al='LR',br=1.):
    im=BED.copy();x,y=150+dx,284+dy;k=cv2.warpAffine(m.m.astype(np.uint8),np.float32([[1,0,x-m.w/2+6],[0,1,y-m.h/2+8]]),(W,H),flags=0)>0;im[k]=(im[k]*.55).astype(np.uint8)
    o=cv2.dilate(m.m.astype(np.uint8),np.ones((3,3),np.uint8))>0;put(im,np.zeros_like(m.im)+np.array([14,8,14],np.uint8),o,x,y);put(im,f,m.m,x,y);blanket(im,by+dy*.4,t,br)
    if arms:
        a=np.zeros_like(m.m)
        for q in al:a|=m.d['arm'+q]
        k=cv2.warpAffine(a.astype(np.uint8),np.float32([[1,0,x-m.w/2+5],[0,1,y-m.h/2+9]]),(W,H),flags=0)>0;k&=Y_>by;im[k]=(im[k]*.55).astype(np.uint8)
        o=(cv2.dilate(a.astype(np.uint8),np.ones((3,3),np.uint8))>0)&~m.m;put(im,np.zeros_like(m.im)+np.array([14,8,14],np.uint8),o,x,y);put(im,f,a,x,y)
    return im
def night(im,k,col=(24,30,84)):return np.clip(im*(1-k*.62)+np.array(col)*k*.45,0,255).astype(np.uint8)
def fever(im,t,k):
    z=(BT<.34*k*(.7+.3*math.sin(t*5)));im[z]=np.clip(im[z]*.7+np.array([255,70,30])*.34,0,255).astype(np.uint8);return im
BG_=[]
def bugs(im,t,al=1.,n=17,run=1.):
    for i in range(n):
        r=np.random.default_rng(50+i);x0,y0=r.uniform(20,280),r.uniform(330,500);a=r.uniform(0,6.28);sp=r.uniform(26,58);T=t*run
        f=lambda T:(x0+34*math.sin(T*sp/38+i)+16*math.sin(T*2.3+i*2),y0-6+30*math.cos(T*sp/44+i*1.7))
        x,y=f(T);x2,y2=f(T+.04)
        if i<4:x,y=[(100,300),(196,282),(170,340),(120,362)][i][0]+16*math.sin(T*2+i),[(100,300),(196,282),(170,340),(120,362)][i][1]+12*math.cos(T*2.6+i);x2,y2=x+math.cos(T*2+i),y-math.sin(T*2.6+i)
        bug(im,x,y,math.atan2(y2-y,x2-x),T*3+i,1.0+.25*(i%3==0),al)
# ---------------------------------------------------------------- pedals
BP=(96,234);AP=(216,234)
def well(t,bk='brake',b=0.,a=0.,pn=None,pa=0,more=0.,dim=0,wob=0.,rate=None):
    """pn list of dict(t0,n,pal,line,t1)"""
    im=WELL.copy();ac=act(t);g=(BT<.5*max(0,ac-.55))&(NETM);im[g]=np.clip(im[g]*.6+np.array([255,120,40])*.4,0,255).astype(np.uint8)
    cablepulse(im,t,'b',.35+.9*b*(bk=='brake')+.25*b);cablepulse(im,t,'a',.35+1.5*max(0,ac-.25))
    for j,x in enumerate((178,257)):
        n=cl((more-j*.35)/.4)
        if n>0:pedal(im,'acc',a,x+(1.5*math.sin(t*50) if a>.9 and wob else 0),176,.70*(1+.25*math.sin(math.pi*n)*(n<1)))
    sx=1.5*math.sin(t*57)*(a>.9)*wob;pedal(im,'acc',a,AP[0]+sx,AP[1]+(12 if more>0 else 0))
    cx,cy=pedal(im,bk,b,*BP);w=1. if bk=='brake' else .62
    for p in pn or []:pile(im,cx,cy,t,p['t0'],p.get('n',22),p['pal'],p['line'],w,p.get('t1'),8 if bk=='brake' else 7,p.get('dt',.045))
    return im
NETM=~((X_>10)&(X_<290)&(Y_>92)&(Y_<408))
def bounce(q):return math.exp(-q*5)*math.cos(q*26) if q>0 else 1.
def split(top,bot,k):
    """top view slides in over the lower one"""
    h=int(204*k);o=bot.copy()
    if h>4:o[:h]=top[204-h:204];o[h:h+2]=(236,226,200);o[h+2:h+5]=(14,12,20)
    return o
def lbl(v,t,a,b,s1,s2,ptr=None,acc=RED,y=366):LB(v,t,c[a]+.04 if isinstance(a,str) else a,(c[b]-.05 if isinstance(b,str) else b),s1,s2,ptr,acc,y)
def frame(t):
    if t<c['look']:
        im,q=hook(t);dx,dy=shake(q,7) if q>=0 else (0,0);cam=keys(t,[(0,(150,278,1.12)),(.45,(156,280,1.12)),(.62,(156,280,1.12)),(c['why'],(142,266,1.16)),(c['why']+.4,(126,190,1.62)),(c['look'],(126,178,1.75))]);v,p=view(im,cam[0]+dx,cam[1]+dy,cam[2]);v=np.clip(v.astype(int)+70,0,255).astype(np.uint8) if 0<=q<.05 else v
        LB(v,t,.50,c['why']-.05,'HE QUIT DRINKING','TO SAVE HIS LIFE',None,GRN,186);lbl(v,t,'why','look','SO WHY COULD IT','KILL HIM?')
    elif t<c['brake']:
        a=c['look'];im=sidehead(t,ss(t,a+.12,a+.62));v,p=view(im,*keys(t,[(a,(150,262,1.12)),(a+.5,(148,240,1.25)),(c['brake'],(140,216,2.3))]));lbl(v,t,'look','brake','LOOK AT','HIS BRAIN',None,BLU)
    elif t<c['fought']:
        a=c['brake'];y0=c['push'];b=.42*ss(t,a+.30,a+.42)*(1-ss(t,a+.55,a+.75))+.92*float(np.clip((t-y0)/.95,0,1))**.8;ac=.8*ss(t,c['acc']+.40,c['acc']+.52)*(1-ss(t,c['acc']+.62,c['acc']+.85))
        im=well(t,'brake',b,ac,[dict(t0=c['years']+.25,n=30,pal=AMB,line=AL,dt=.05)] if t>c['years']-.1 else None)
        v,p=view(im,*keys(t,[(a,(150,250,1.12)),(a+.4,(118,240,1.26)),(c['acc'],(118,240,1.26)),(c['acc']+.4,(178,240,1.30)),(c['years'],(176,242,1.30)),(c['years']+.35,(142,232,1.16)),(c['fought'],(124,238,1.24))]))
        lbl(v,t,'brake','acc','IT HAS A BRAKE','',p(96,276) if t>a+.4 else None,BLU);lbl(v,t,'acc','years','AND AN','ACCELERATOR',p(216,276),GOLD);lbl(v,t,'years','fought','FOR YEARS ALCOHOL','PUSHED THE BRAKE',None,GOLD)
        if t>c['years']:calendar(v,t,c['years'])
    elif t<c['only']:
        a=c['fought'];s=ss(t,c['weaker']-.12,c['weaker']+.14);wk=cl((t-c['weaker']-.1)/1.0);bl=cl((t-c['built'])/1.0);bot=membrane(t,wk,bl,.2+.25*bl);
        if s<1:v,p=view(bot,*keys(t,[(a,(150,262,1.12)),(c['weaker'],(142,268,1.5))]))
        else:v=None
        if s>0:
            bk='brake' if t<c['weaker']+.62 else 'weak';n0=[dict(t0=-9,n=20 if bk=='brake' else 14,pal=AMB,line=AL)];top=well(t,bk,.92 if bk=='brake' else .80,.0,n0,more=cl((t-c['built']-.2)/.9));T,_=view(top,150,223,1.12)
            q=t-c['weaker']-.62
            if 0<=q<.25:T=mosaic(T,1-q/.25) if q<.12 else T;cv2.circle(T,(76,262),int(20+260*q),(180,220,255),3)
            B_,_=view(bot,*keys(t,[(c['weaker'],(142,262,1.5)),(c['built'],(142,262,1.14)),(c['only'],(150,262,1.12))]));k=int(226*s);v2=v if v is not None else B_;o=np.zeros_like(B_);k0=B_
            o[:]=np.roll(k0,int(88*s),0);o[:k]=T[122+226-k:122+226];o[k:k+2]=(236,226,200);o[k+2:k+5]=(14,12,20);v=o if s>=1 else np.where((np.arange(VH)<k+5)[:,None,None],o,np.roll(v2,int(88*s),0))
        lbl(v,t,'fought','weaker','THE BRAIN','FOUGHT BACK',None,GRN);lbl(v,t,'weaker','built','A WEAKER','BRAKE',None,BLU,392);lbl(v,t,'built','only','AND MORE','ACCELERATOR',None,GOLD,392)
    elif t<c['take']:
        a=c['only'];w=c['awake'];o=float(np.interp(t,[a,a+.5,w-.35,w+.05,w+.3,c['take']],[.32,.22,.30,1.05,.95,.95]));f=CLO.face(open=(o,o),pup=(2.,2.),gaze=(1.2*math.sin(t*2),-.6 if t<w else 0),brow=lp(-.6,.5,ss(t,w-.3,w)),pale=.10,pain=.15);im=KIT_.copy();im=(im*.8).astype(np.uint8);y=260+(7-7*ss(t,w-.35,w))+1.5*math.sin(t*2)
        od=cv2.dilate(CLO.m.astype(np.uint8),np.ones((3,3),np.uint8))>0;put(im,np.zeros_like(CLO.im)+np.array([14,8,14],np.uint8),od,150,y+20);put(im,f,CLO.m,150,y+20);k=Y_>452;im[k]=TAB[np.clip((Y_-452).astype(int)+326,0,372),np.clip(X_.astype(int)*3//4,0,220)][k];im[451:453]=(14,6,8);z=kitglass;put(im,GLS[0],GLS[1],238,418,1.9)
        v,p=view(im,*keys(t,[(a,(150,250,1.12)),(w-.2,(150,240,1.2)),(c['take'],(150,232,1.32))]));lbl(v,t,'only','take','THE ONLY WAY','TO STAY AWAKE',None,GRN)
    elif t<c['nothing']:
        a=c['take'];r=c['away']+.18;q=t-r;b=.80 if t<r else max(0,.80*math.exp(-q*4)*abs(math.cos(q*13)));wb=0
        if t>c['weak']:q2=t-c['weak'];b=max(0,.55*abs(math.sin(q2*6.3))*math.exp(-q2*.9))
        s=c['slam'];ac=.45+.12*math.sin(t*3) if t<c['stuck'] else lp(.45,1,ss(t,s-.02,s+.07));q3=t-s;dx,dy=shake(q3,8)
        im=well(t,'weak',b,ac,[dict(t0=-9,n=14,pal=AMB,line=AL,t1=c['away']-.25)] if t<r+1 else None,more=2.,wob=1)
        if 0<=q3<.5:
            for i in range(26):
                rr=np.random.default_rng(i);aa=rr.uniform(-3.1,0);vv=rr.uniform(60,220);X,Y=216+vv*math.cos(aa)*q3,300+vv*math.sin(aa)*q3+300*q3*q3;cv2.line(im,(int(X),int(Y)),(int(X-5*math.cos(aa)),int(Y-5*math.sin(aa))),(255,226,120) if q3<.25 else (255,130,50),2)
        v,p=view(im,*[z+(dx if i==0 else dy if i==1 else 0) for i,z in enumerate(keys(t,[(a,(150,244,1.12)),(c['away']-.1,(146,244,1.14)),(c['weak'],(140,246,1.16)),(c['weak']+.35,(104,262,1.75)),(c['stuck']-.05,(104,262,1.8)),(c['stuck']+.25,(196,250,1.38)),(c['nothing'],(194,252,1.34))]))])
        lbl(v,t,'take','oneday','NOW TAKE','ALCOHOL AWAY');lbl(v,t,'oneday','weak','IN ONE DAY','',None,GOLD);lbl(v,t,'weak','stuck','THE BRAKE','IS WEAK',p(98,276),BLU);lbl(v,t,'stuck','nothing','THE ACCELERATOR','IS STUCK',None,GOLD)
        if t>s:edge(v,(224,30,50)) if int(t*6)%2==0 else 0
    elif t<c['six']:
        a=c['nothing'];im=net(t,.62+.38*ss(t,a,a+.5));v,p=view(im,*keys(t,[(a,(200,280,2.0)),(c['six'],(150,262,1.12))]));lbl(v,t,'nothing','six','NOTHING IS','HOLDING IT BACK')
    elif t<c['h24']:
        a=c['six'];s=c['sweat'];m=TRM[int(t*18)%4];jx=1.2*math.sin(t*49);f=m.face(open=(1.05,1.05) if (t*.6)%1<.94 else (0,0),pup=(2.9,2.9),gaze=(.5*math.sin(t*4),-3.2 if t<s else .4),brow=1,pain=.7,mouth=.14,pale=.25);im=KIT_.copy()
        o=cv2.dilate(m.m.astype(np.uint8),np.ones((3,3),np.uint8))>0;put(im,np.zeros_like(m.im)+np.array([14,8,14],np.uint8),o,150+jx*.3,260);put(im,f,m.m,150+jx*.3,260);sweatb(im,m,t,150+jx*.3,260,20,1.);im[TABM&(Y_>372)]=im[TABM&(Y_>372)];z=Y_>404;im[z]=TAB[np.clip((Y_-404).astype(int)+324,0,372),np.clip(X_.astype(int)*3//4,0,220)][z];im[403:405]=(14,6,8)
        if t<s:
            for sx in(66,236):
                for j in range(2):yy=262+14*math.sin(t*20+j);cv2.ellipse(im,(int(sx+(12*j if sx>150 else -12*j)),int(268)),(8+4*j,26+6*j),0,-50 if sx>150 else 130,50 if sx>150 else 230,(255,244,214),1) if int(t*12+j)%2 else 0
        v,p=view(im,*keys(t,[(a,(150,204,1.12)),(c['shake'],(150,216,1.16)),(c['shake']+.4,(150,300,1.45)),(s-.05,(150,300,1.45)),(s+.35,(150,150,1.9)),(c['h24'],(150,146,2.0))]));lbl(v,t,'six','shake','AFTER 6 HOURS','');lbl(v,t,'shake','sweat','HIS HANDS','SHAKE');lbl(v,t,'sweat','h24','AND HE SWEATS','',None,BLU)
    elif t<c['day']:
        a=c['h24'];s=a+1.02
        if t<s:im=storm(t,a);v,p=view(im,150,246,lp(1.12,1.25,cl((t-a)/1.0)));lbl(v,t,'h24',s-.02,'BY 24 HOURS','')
        else:
            m=STF[int(t*16)%2];f=m.face(open=(0,0),brow=0,pain=.3,mouth=0,pale=.25);j=5*math.sin(t*52);im=bed(t,m,f,332,2.2*math.sin(t*61),j*.6,al='LR',br=2.5);im=night(im,.45);sx=2.5*math.sin(t*44);v,p=view(im,150+sx,214+1.8*math.sin(t*57),1.15);lbl(v,t,s,'day','HE CAN HAVE','A SEIZURE')
        edge(v,(224,30,50)) if int(t*7)%2==0 else 0
    elif t<c['bugs']:
        a=c['day'];u=c['burn'];hot=ss(t,u,u+.35);pt=t*1.5;im=BED.copy();g=(2.8*math.sin(t*2.7),1.4*math.sin(t*1.9+1));f=CLO.face(open=(.85,.80) if (t*.9)%1<.9 else (.1,.1),pup=(3.1,3.1),gaze=g,brow=.8,pain=.6,mouth=.3+.2*math.sin(t*9),pale=.15);yy=330+1.5*math.sin(t*4);im[:]=cv2.warpAffine(BED,np.float32([[1.55,0,150-150*1.55],[0,1.55,-20]]),(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);rk=3.5*math.sin(t*1.8)
        o=cv2.dilate(CLO.m.astype(np.uint8),np.ones((3,3),np.uint8))>0;put(im,np.zeros_like(CLO.im)+np.array([14,8,14],np.uint8),o,150,yy,1,rk);put(im,f,CLO.m,150,yy,1,rk)
        if t<u:   # he sees double
            sh=int(9*math.sin((t-a)*3.2));G=np.roll(im,(3,sh),(0,1));z=BT<.32;im[z]=G[z];im=night(im,.35)
        else:
            z=(im[...,0]>im[...,2].astype(int)+30)&(BT<.55*hot);im[z]=np.clip(im[z]*.72+np.array([255,40,26])*.30,0,255).astype(np.uint8);im=night(im,.35*(1-hot));fever(im,t,hot)
            for y in range(0,H,2):im[y:y+2]=np.roll(im[y:y+2],int(round(2.2*hot*math.sin(y*.09-t*13))),1)
            embers(im,t,150,470,130,26,330)
        for sd in range(1):
            m=CLO;r=np.random.default_rng(2)
        sweatb(im,CLO,t,150,yy,16,1.);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(u,(150,232,1.26)),(c['bugs'],(150,236,1.34))]));lbl(v,t,'day','burn','BY DAY 2 OR 3','HE IS CONFUSED',None,GOLD);lbl(v,t,'burn','bugs','HE IS','BURNING UP')
    elif t<c['hung']:
        a=c['bugs'];g=c['gone'];q=(t-a)*2.5%2;q=q if q<1 else 2-q;k=q*q*(3-2*q)
        if t>g+.1:k=max(0,k*(1-ss(t,g+.1,g+.35)))
        m=SWT[int(round(6*k))];f=m.face(open=(1.15,1.15),pup=(3.,3.),gaze=(2.5*math.sin(t*6),-3.),brow=1.1,pain=.7,mouth=.75 if t<g else .2,pale=.2);im=bed(t,m,f,334,math.sin(t*20)*.8);al=1 if t<g else max(0,1-(t-g)/.22);al=al if al==1 or int(t*24)%2 else al*.4
        if al>0:bugs(im,t,al)
        im=night(im,.30 if t<g else .55);im=fever(im,t,.5) if t<g else im;sweatb(im,m,t,150,284,8,.8);v,p=view(im,*keys(t,[(a,(150,250,1.24)),(a+.4,(150,224,1.15)),(g,(150,222,1.13)),(c['hung'],(150,216,1.12))]));lbl(v,t,'bugs','hung','INSECTS THAT','ARE NOT THERE',None,GOLD,376)
    elif t<c['fire']:
        a=c['hung'];m=TRM[int(t*18)%4];f=m.face(open=(.8,.8),pup=(2.8,2.8),gaze=(0,-1),brow=.6,pain=.8,mouth=.1,pale=.3);im=KIT_.copy();o=cv2.dilate(m.m.astype(np.uint8),np.ones((3,3),np.uint8))>0;put(im,np.zeros_like(m.im)+np.array([14,8,14],np.uint8),o,150,260);put(im,f,m.m,150,260);sweatb(im,m,t,150,260,14,1.);v,p=view(im,150,216,1.13+.05*(t-a));q=card(v,t-a-.08,'JUST A','HANGOVER?',330);cross(v,t-a-.62,*q)
    elif t<c['dont']:
        a=c['fire'];im=sidehead(t,1.,ss(t,a+.05,a+.35));embers(im,t,140,200,80,46,190);arcs(im,t,.7,cx=140,cy=228,n=4,m=BRM);v,p=view(im,*keys(t,[(a,(142,214,1.9)),(c['dont'],(148,244,1.22))]));fever(v[None][0],t,0) if 0 else 0;lbl(v,t,'fire','dont','HIS BRAIN','IS ON FIRE');edge(v,(224,30,50)) if int(t*6)%2==0 and t<c['dont']-.12 else 0
    elif t<c['benzo']:
        a=c['dont'];m=SWT[0];f=m.face(open=(0,0),pain=.45,mouth=.08,pale=.3);im=bed(t,m,f,334,math.sin(t*30)*.7);sweatb(im,m,t,150,284,10,.8);im=night(im,.8);y=t-a
        for i in range(3):z=(y*.9+i*.33)%1;txt(im,(200+int(26*z)+8*i,int(120-60*z)),'Z',VT(32),(170,190,240))
        v,p=view(im,150,215,1.12+.04*(t-a));q=card(v,t-a-.1,'LET HIM','SLEEP IT OFF?',290);cross(v,t-c['off'],*q)
    elif t<c['thia']:
        a=c['benzo'];s=c['press'];l=c['let'];b=.0
        b=.10*abs(math.sin(t*9)) if t<s else lp(.0,.92,cl((t-s)/.85)**.8)
        if t>=l:
            n=(t-l)/(c['thia']-l)*4;b=.92-.18*(math.floor(n)+ss(n%1,0,.35))
        ac=1. if t<s+.3 else lp(1,.0,ss(t,s+.3,c['same']+.7));mr=2. if t<l else 2-.0
        im=well(t,'weak',b,ac,[dict(t0=s-.22,n=16,pal=TEA,line=TL,dt=.05,t1=l+.25 if t>l else None)] if t<l else [dict(t0=-9,n=max(2,16-4*int((t-l)/(c['thia']-l)*4)),pal=TEA,line=TL)],more=2.,wob=1)
        v,p=view(im,*keys(t,[(a,(156,240,1.12)),(s,(132,240,1.22)),(c['same'],(116,250,1.42)),(l,(116,250,1.42)),(l+.3,(140,244,1.18)),(c['thia'],(146,244,1.14))]));LB(v,t,a+.04,c['same']-.05,'A BENZODIAZEPINE','PUSHES THE BRAKE',None,GRN);lbl(v,t,'same','let','THE SAME BRAKE','ALCOHOL USED',p(98,276),BLU);lbl(v,t,'let','thia','THEN LET IT UP','SLOWLY',None,GRN)
    elif t<c['quit']:
        v=ward(t)
    else:v=endsc(t)
    if c['look']<=t<c['good']+.1:hud(v,t if t<c['good'] else c['look']+.18*(1-(t-c['good'])/.1),c['look']) if t<c['good'] else 0
    if c['take']<=t<c['benzo']:
        h=[(c['take'],c['oneday'],'0 HOURS',0),(c['oneday'],c['six'],None,0),(c['six'],c['h24'],'6 HOURS',6),(c['h24'],c['day'],'24 HOURS',24),(c['day'],c['benzo'],'DAY 3',72)]
        for a0,b0,s,hr in h:
            if a0<=t<b0:
                if s is None:hr=6*ss(t,a0,b0);s='%d HOURS'%int(hr)
                else:prev={6:6,24:6,72:24}.get(hr,0);hr=lp(prev,hr,ss(t,a0,a0+.5));s=('%d HOURS'%int(hr)) if hr<48 else s
                since(v,t,c['take'],s,hr)
    if t>DUR-.22:
        w=(t-DUR+.22)/.22
    return cuts(v,t,c,['look','brake','fought','only','take','nothing','six','h24','day','bugs','hung','fire','dont','benzo','thia','quit'])+0 if not c['h24']+.9<t<c['h24']+1.14 else mosaic(v,1-abs(t-c['h24']-1.02)/.12)
kitglass=None
BRM=np.zeros((H,W),bool);BRM[:520]=BRN['m'][:H,:W]
def calendar(v,t,t0):
    """years flip past"""
    x,y,w,h=184,82,72,74;u=ss(t,t0,t0+.15);y=int(lp(-90,y,u))
    if y<0:return
    v[y+4:y+h+4,x+4:x+w+4]=(8,8,14);v[y-1:y+h+1,x-1:x+w+1]=(18,16,24);v[y:y+h,x:x+w]=CREAM[y:y+h,x:x+w];v[y:y+16,x:x+w]=(200,52,60)
    for i in range(4):cv2.rectangle(v,(x+9+i*17,y-4),(x+12+i*17,y+5),(180,190,200),-1);cv2.rectangle(v,(x+9+i*17,y-4),(x+12+i*17,y+5),(18,16,24),1)
    n=(t-t0)*9;yr=int((t-t0)*5)+1;txt(v,(x+w//2,y+46),'YEAR',SK,(120,100,90),'mm') if 0 else None
    r=int(n)%12
    for j in range(4):
        for i in range(6):v[y+24+j*12:y+31+j*12,x+7+i*10:x+14+i*10]=(150,140,130) if (i+j*6+r)%7 else (224,60,70)
    p=n%1;k=int((h-16)*p);yy=y+16+k;hh=int((h-16)*(1-p)*.9)
    if hh>3:v[y+16:y+16+hh,x+int(6*p):x+w]=np.clip(CREAM[y+16:y+16+hh,x+int(6*p):x+w].astype(int)-int(50*p),0,255);v[y+16+hh-1,x:x+w]=(90,80,76)
def liquid(im,P,k,col,w=5):
    q=np.round(P).astype(np.int32);cv2.polylines(im,[q],False,(16,24,32),w+4);cv2.polylines(im,[q],False,(206,226,232),w+2);cv2.polylines(im,[q],False,(150,176,186),w)
    n=int(len(q)*k)
    if n>1:cv2.polylines(im,[q[:n]],False,col,w);cv2.polylines(im,[q[:n]-[1,1]],False,tuple(min(255,z+70) for z in col),1)
def ward(t):
    a=c['thia'];s=c['sugar'];im=WARD.copy();yl=(250,196,40);k1=ss(t,a+.25,a+.85);k2=ss(t,s+.10,s+.55)
    # his forearm and hand on the sheet
    d=HND;im_=np.zeros((H,W),bool);m=d['m'];z=cv2.warpAffine(m.astype(np.uint8),np.float32([[1,0,8],[0,1,258]]),(W,H),flags=0)>0;im[z]=(im[z]*.6).astype(np.uint8);hh,ww=m.shape;K=np.zeros((H,W),np.uint8);A=np.float32([[1,0,2],[0,1,248]]);aa=cv2.warpAffine(d['im'],A,(W,H),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;o=cv2.dilate(mm.astype(np.uint8),np.ones((3,3),np.uint8))>0;im[o]=(14,8,14);im[mm]=aa[mm]
    J=(149,276);E=(196,390)
    P2=bez([(212,196),(212,236),(170,240),J],24);P1=bez([(88,196),(88,236),(130,240),J],24);P3=bez([J,(149,322),(250,334),(238,378),E],30)
    liquid(im,P2,k2,(150,214,250));liquid(im,P1,k1,yl);liquid(im,P3,ss(t,a+.75,a+1.15),yl if k2<.95 else (200,206,150))
    cv2.circle(im,J,7,(16,24,32),-1);cv2.circle(im,J,5,(236,240,244),-1)
    poly(im,[(176,379),(214,383),(212,404),(174,400)],'9aa8b0 c8d2d8 eaf0f2 ffffff',.7);cv2.rectangle(im,(188,386),(202,395),(70,170,220),-1);cv2.rectangle(im,(188,386),(202,395),(16,24,40),1)
    # bottles: 1 thiamine (small, yellow)  2 sugar (big, clear)
    def bag(x,w,h,pal,lv,tag,on):
        y=78;sw=1.5*math.sin(t*2+x);pts=[(x-w,y),(x+w,y),(x+w,y+h-14),(x+w*.4,y+h),(x-w*.4,y+h),(x-w,y+h-14)];u=(X_-x)/w;v_=.52+.3*np.exp(-((u+.5)/.18)**2)-.18*np.clip(u,0,1);poly(im,pts,'5a7480 88a4ae b4ccd2 dcecee ffffff',v_)
        ly=y+14+(h-34)*(1-lv);q=(Y_>ly)&(Y_<y+h-6)&(np.abs(u)<.86-.5*np.clip((Y_-(y+h-16))/16,0,1));im[q]=ramp(np.clip(v_,0,.99),hx(pal),.9)[q];im[(np.abs(Y_-ly)<1)&(np.abs(u)<.84)]=(255,255,240)
        rect(im,x-w+6,y+28,x+w-6,y+60,'d8d0bc f0ead8 fffaf0',.7);txt(im,(x,y+45),tag,VT(32),(22,18,30),'mm');cv2.rectangle(im,(x-4,y+h),(x+4,y+h+18),(20,28,36),-1);cv2.rectangle(im,(x-3,y+h),(x+3,y+h+17),(220,234,238),-1)
        if on and (t*4)%1<.6:cv2.circle(im,(x,int(y+h+3+14*((t*4)%1)/.6)),2,(250,196,40) if x<150 else (90,170,230),-1)
        c0=(70,230,150) if on else (230,60,70);cv2.rectangle(im,(x-11,y+h+20),(x+11,y+h+34),(18,22,30),-1);cv2.rectangle(im,(x-9,y+h+22),(x+9,y+h+32),c0,-1);cv2.line(im,(x-6,y+h+27),(x+6,y+h+27) if not on else (x-6,y+h+27),(255,255,255),2);
        if on:cv2.line(im,(x,y+h+24),(x,y+h+30),(255,255,255),2)
    bag(88,38,82,'8a5a04 c88c10 f0b828 ffdc6a fff6c4',lp(1,.55,cl((t-a)/1.6)),'B1',t>a+.2);bag(212,44,82,'3c7ca0 6aaccc a0d4ea d2f0fa ffffff',lp(1,.9,k2),'SUGAR',t>s+.08)
    for x,n,on in((88,'1',t>a+.05),(212,'2',t>s-.05)):
        if on:
            cv2.circle(im,(x-30 if x<150 else x+32,226),15,(14,16,24),-1);cv2.circle(im,(x-30 if x<150 else x+32,226),13,(20,150,138) if n=='1' else (60,130,230),-1);txt(im,(x-29 if x<150 else x+33,227),n,VT(32),(255,255,255),'mm')
    v,p=view(im,*keys(t,[(a,(126,212,1.26)),(a+.5,(134,214,1.17)),(s,(150,215,1.12)),(c['quit'],(150,216,1.13))]));lbl(v,t,'thia','sugar','THIAMINE','GOES IN FIRST',None,GOLD);lbl(v,t,'sugar','quit','THEN SUGAR','',None,BLU);return v
def endsc(t):
    a=c['quit'];g=c['good'];h=c['alone']-.25;m=SWP[0];sm=ss(t,g,g+.3)*(1-ss(t,DUR-.35,DUR-.1));hl=ss(t,h,h+.28);bk=ss(t,DUR-.35,DUR-.08)
    f=m.face(open=(.95,.95) if (t*.45)%1<.95 else (0,0),pup=(1.9,1.9),gaze=(lp(lp(1.6,0,ss(t,g-.1,g+.1)),1.8,bk),lp(-2.2,0,ss(t,g-.1,g+.1))-1.2*bk),smile=.75*sm,brow=.35*(1-bk),pale=.05,mouth=.35*bk,pain=.9*bk)
    def friend(im):
        pass
    im=kitchen(t,m,f,True,(165,356,0),pre=friend)
    if hl>0:
        d=HND;A=cv2.getRotationMatrix2D((60,135),24,.72);X=lp(340,206,hl)-60;Y=lp(196,262-3*math.sin(math.pi*min(1,(t-h)/.5)),hl)-135;A[0,2]+=X;A[1,2]+=Y;aa=cv2.warpAffine(FRI,A,(W,H),flags=0);mm=cv2.warpAffine(d['m'].astype(np.uint8),A,(W,H),flags=0)>0;s=np.roll(mm,(7,-4),(0,1));s&=~mm;im[s]=(im[s]*.5).astype(np.uint8);o=cv2.dilate(mm.astype(np.uint8),np.ones((3,3),np.uint8))>0;im[o]=(14,8,14);im[mm]=aa[mm]
    v,p=view(im,*keys(t,[(a,(134,202,1.34)),(g-.05,(132,196,1.4)),(c['now'],(140,206,1.36)),(h,(158,226,1.24)),(DUR-.34,(154,236,1.17)),(DUR,(150,278,1.12))]));lbl(v,t,'quit','now','HE QUIT DRINKING','GOOD',None,GRN);LB(v,t,c['now']+.04,DUR-.12,"DON'T LET HIM",'DO IT ALONE',None,RED)
    return v
def mk_friend():
    a=HND['im'].astype(float);l=(a@np.array([.3,.59,.11]))/255;P=hx('1c0c0a 341a14 4e2a1e 6a3e2a 865438 a06c48 b8845c cc9e76 deb894 eed2b4');h,w=l.shape;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];o=P[np.clip(np.floor(l*9.4+b*.7),0,9).astype(int)];x=np.mgrid[0:h,0:w][1];k=x>196;S_=hx('06201c 0c3a34 145a50 1e7c6e 34a090 66c4b4 a8e4d8');n=noise(h,w,7,3);s=S_[np.clip(np.floor((l*.95-.05+.05*n)*7+b*.8),0,6).astype(int)];o[k]=s[k];o[(x>=194)&(x<197)]=(8,20,20);o[(x>=203)&(x<205)]=S_[1];return o.astype(np.uint8)
FRI=mk_friend()
if __name__=='__main__':main('alcohol',frame,DUR,sys.argv)
