import sys;sys.path.insert(0,'/home/claude/px/vid/gout')
from parts import *
import kit
C,DUR=cues('gout',dict(but=('but his',0,-.08),normal=('normal',0,-.03),so=('so how',0,-.06),look=('look inside',0,-.08),those=('those are',0,-.08),uric=('uric acid',1,-.08),needles=('needles',0,-.03),been=('theyve been',0,-.08),night=('then one',0,-.08),few=('a few',0,-.08),brk=('break loose',0,-.02),white=('his own',0,-.08),eat=('eat them',0,-.05),cant=('you cant',0,-.08),ndl=('a needle',0,.05),burst=('burst and',0,.0),call=('call for',0,-.05),three=('and by',0,-.08),even=('even the',0,-.08),sheet=('bed sheet',0,-.02),now=('now test',0,-.08),norm2=('normal',1,-.02),during=('during an',0,-.10),drop=('can drop',0,-.05),third=('it happens',0,-.08),one=('one in',0,-.03),so2=('so a',0,-.08),clear=('doesnt clear',0,.10),high=('and a high',0,-.08),prove=('prove it',0,.0),needle=('the needle',0,-.08),adrop=('a drop',0,-.05),under=('under the',0,-.08),right=('right light',0,-.0),bright=('bright needles',0,-.05),thats=('thats gout',0,-.05),fever=('and if',0,-.08),check=('check that',0,-.08),bact=('bacteria',0,-.05),inf=('an infected',0,-.08),dont=('dont treat',0,-.08),number=('the number',0,.05),look2=('look in',0,-.05)),tail=1.25)
C['fill']=round(C['adrop']+.72,3);TEAL=(20,150,138);AMB=(230,150,30);ICEC=(70,130,220)
# ------------------------------------------------ gauges
def panel(v,x,y,w,h,col=None):
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,12);v[y-2:y+h+2,x-2:x+w+2]=(10,8,18);v[y-1:y+h+1,x-1:x+w+1]=(104,112,136);v[y:y+h,x:x+w]=(18,18,32)
def pain(v,t,k,y=26):
    """the score: PAIN bar, k 0..1"""
    j=int(round(2*math.sin(t*50))) if k>.9 else 0;x=14+j;panel(v,x,y,150,26);txt(v,(x+7,y+13),'PAIN',VT(32),(255,214,206) if k>.5 else (190,196,214),'lm')
    n=8
    for i in range(n):
        a=x+64+i*10;on=k*n>i+.4;c=((96,200,150),(150,206,110),(226,206,80),(250,180,60),(255,140,50),(255,96,50),(250,56,56),(255,40,70))[i] if on else (44,44,62)
        if on and k>.9 and int(t*8)%2:c=tuple(min(255,q+50) for q in c)
        v[y+6:y+20,a:a+8]=c
        if on:v[y+6:y+8,a:a+8]=tuple(min(255,q+60) for q in c)
ZN=(((58,120,214),(120,176,246),'LOW'),((24,150,110),(90,216,160),'NORMAL'),((214,96,40),(255,160,84),'HIGH'))
def slip(v,q,pos,y=40):
    """lab slip with the three-zone gauge, pos 0..1 (no numbers: only zones)"""
    w,h=242,92;x=14;y=int(lp(-110,y,ss(q,0,.16)));I=v
    if y<-h:return
    a=max(0,y);v[max(0,y+4):max(0,y+h+4),x+4:x+w+4]=(8,8,16);v[max(0,y-2):max(0,y+h+2),x-2:x+w+2]=(18,16,24);v[a:max(0,y+h),x:x+w]=CREAM[a:max(0,y+h),x:x+w]
    if y<4:return
    txt(v,(x+10,y+15),'URIC ACID',VT(32),(22,18,30),'lm');txt(v,(x+w-10,y+15),'BLOOD',VT(32),(190,40,54),'rm')
    X0=x+10;zs=((0,62),(62,154),(154,222));nm=[i for i,(l,r) in enumerate(((0,.28),(.28,.69),(.69,1.01))) if l<=pos<r][0]
    for i,((l,r),(c,b,s)) in enumerate(zip(zs,ZN)):
        f=1 if i==nm else .55;v[y+48:y+76,X0+l:X0+r-2]=[int(z*f+(1-f)*150) for z in c];v[y+48:y+51,X0+l:X0+r-2]=[int(z*f+(1-f)*180) for z in b];txt(v,(X0+(l+r)//2-1,y+63),s,VT(32),(255,255,255) if i==nm else (206,206,212),'mm')
    px=int(X0+pos*222);cv2.fillPoly(v,[np.array([(px-9,y+31),(px+9,y+31),(px,y+47)])],(18,16,24));cv2.fillPoly(v,[np.array([(px-6,y+33),(px+6,y+33),(px,y+44)])],(224,44,60));v[y+76:y+82,px-1:px+2]=(18,16,24)
def tag(v,x,y,s,col=(246,241,226),bg=(18,16,24)):
    f=VT(32);w=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=f))+12;x=int(cl(x-w/2,4,VW-w-4));y=int(y);v[y-1:y+29,x-1:x+w+1]=(230,224,206);v[y:y+28,x:x+w]=bg;txt(v,(x+w//2+1,y+14),s,f,col,'mm')
# ------------------------------------------------ blood tube on a night lab bench
def labbg():
    im=bgd('0a1420 10202e 173040 204454 2e5c6a',11,(90,220,130));k=Y_>400;im[k]=ramp(np.clip(.5-.3*(Y_-400)/120+.08*noise(H,W,1.2,5,8),0,.99),hx('10141e 1c2432 2a3648 3e5064 5c7288'),.8)[k];im[399:402]=(128,150,168)
    for x,h,c in((250,60,(56,120,130)),(272,86,(70,90,140))):
        im[400-h:400,x:x+18]=tuple(int(q*.5) for q in c);im[400-h//2:400,x+2:x+16]=c;im[400-h:400,x+3:x+5]=(190,220,226)
    im[330:338,6:140]=(140,152,170);im[330:332,6:140]=(214,222,232);im[388:398,6:140]=(96,108,128);im[388:390,6:140]=(170,182,198)
    for x in(8,132):im[330:398,x:x+6]=(116,128,148)
    return im
LAB=labbg()
def tube(im,x,y0,y1,f,t,w=26,cap=(206,150,30)):
    """blood tube, fill 0..1"""
    d=np.abs(X_-x);rr=np.where(Y_>y1-w,np.hypot(X_-x,np.maximum(0,Y_-(y1-w))),d);g=(rr<w)&(Y_>y0)&(Y_<y1);o=(rr<w+2)&(Y_>y0)&(Y_<y1+2);im[o]=(14,16,28);im[g]=(im[g]*.35+np.array([150,186,200])*.42).astype(np.uint8)
    yl=lp(y1,y0+34,f)+1.6*np.sin(X_*.22+t*5)*(f<1);b=(rr<w-3)&(Y_>yl)&(Y_<y1-3)&(Y_>y0);u=(X_-x)/w;v=.42-.34*u-.35*np.abs(u)**3+.05*N1+.05*np.sin(Y_*.12+t*2+N2);im[b]=ramp(np.clip(v,0,.99),hx('2a0408 560810 8a101a b81c26 dc3c3c f47660'),.8)[b];k=b&(np.abs(Y_-yl)<2.5);im[k]=(240,120,104)
    if f<1:
        k=(np.abs(X_-x)<2.5)&(Y_>y0)&(Y_<yl);im[k]=(200,30,40)
    k=g&(np.abs(X_-x+w*.62)<2.4)&(Y_>y0+6)&(Y_<y1-w);im[k]=(236,246,250);k=g&(np.abs(X_-x+w*.36)<1)&(Y_>y0+6)&(Y_<y1-w);im[k]=(196,216,226)
    k=(np.abs(X_-x)<w+5)&(np.abs(Y_-(y0-9))<17);im[k]=(20,12,16);k=(np.abs(X_-x)<w+3)&(np.abs(Y_-(y0-9))<15);im[k]=ramp(np.clip(.6-.4*(X_-x)/w+.12*np.sin(X_*1.6),0,.99),hx('5a3408 8a560e c08018 e6ac34 ffdc7c'),.7)[k]
    k=g&(np.abs(X_-x-4)<15)&(Y_>y0+92)&(Y_<y0+150);im[k]=(240,236,222)
    for i in range(7):
        q=int(y0+104+i*6);im[q:q+(2 if i%3 else 3),int(x-7):int(x+15)]=(60,56,70)
# ------------------------------------------------ three men
MAN,MEN=LD('man')
def small(a,m,h):
    s=h/a.shape[0];w=int(a.shape[1]*s);return cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA),cv2.resize(m.astype(np.uint8),(w,h),interpolation=0)>0
_hs=[small(a,m,98) for a,m in MEN]
_fa,_fm,_fp=LD('feet')[5];_k=(_fp==0);_yy,_xx=np.nonzero(_k);_fs=small(_fa[_yy.min():_yy.max()+1,:240],_k[_yy.min():_yy.max()+1,:240],98)
T3=bgd('0c0c20 14152e 1d2040 2a2e58',13)
def three(t,q,lit):
    im=T3.copy()
    for i in range(3):
        y=46+i*106;d=cl((q-.05-.13*i)/.14)
        if d<=0:continue
        on=lit and i==1;x=int(lp(-300,0,ss(d,0,1)));bx=np.array([24,276])+x
        k=(X_>=bx[0])&(X_<bx[1])&(Y_>=y)&(Y_<y+98);e=(X_>=bx[0]-3)&(X_<bx[1]+3)&(Y_>=y-3)&(Y_<y+101)&~k;im[e]=(90,226,166) if on else (70,76,112);c=hx('0e3030 164444 20605a 2e8074') if on else hx('161830 1e2142 282c56 343a6c');im[k]=ramp(np.clip(.4+.12*N3+.3*(X_-bx[0])/250,0,.99),c,.9)[k]
        for (a,m),px in((_hs[i],26),(_fs,112)):
            h,w=m.shape;h=min(h,98);X0=px+x;l=max(0,-X0);r=min(w,W-X0)
            if r<=l:continue
            z=m[:h,l:r];s=im[y+98-h:y+98,X0+l:X0+r];o=cv2.dilate(z.astype(np.uint8),np.ones((3,3)))>0;s[o]=(12,8,16);b=a[:h,l:r];s[z]=(b if (on or not lit) else (b*.55).astype(np.uint8))[z]
        if not lit or on:glow(im,112+x+int(185*98/334*1.02),y+34,26,(255,70,40),.5+.2*math.sin(t*8+i))
    return im
# ------------------------------------------------ needle into the joint
def syr(L=116):
    n=np.zeros((60,300,3),np.uint8);m=np.zeros((60,300),bool);c=30
    def R(x0,x1,h,pal,v=None):
        y=np.arange(60)[:,None]-c;k=(np.abs(y)<h)&np.ones((1,300),bool);k[:,:x0]=False;k[:,x1:]=False;u=y/h*np.ones((1,300));n[k]=ramp(np.clip(.62-.42*u-.25*np.abs(u)**3,0,.99),hx(pal),.6)[k];m[k]=True
    def B(x0,x1,h):R(x0-2,x1+2,h+2,'140e1c 140e1c')
    B(4,96,1);R(4,96,1.6,'8494a8 dce8f2 ffffff');B(96,112,7);R(96,112,7,'8a5010 c8801c f0b03c ffe08a');B(112,228,17);R(112,228,17,'50707e 86a8b4 b8d4da e2f2f4 ffffff');B(228,234,25);R(228,234,25,'6a8896 a0bcc6 d4e6ea ffffff')
    n[c-1:c+1,0:6]=(255,255,255);m[c-1:c+1,0:6]=True;return n,m
SY_,SYm=syr()
def syringe2(im,x,y,rot,f,t):
    """tip at x,y ; f fluid drawn 0..1"""
    a=SY_.copy();c=30;e=int(116+100*f);y0,y1=c-13,c+13
    if f>0:
        k=np.zeros(SYm.shape,bool);k[y0:y1,114:e]=True;u=(np.arange(60)[:,None]-c)/13*np.ones((1,300));a[k]=ramp(np.clip(.62-.4*u+.10*N1[:60,:300],0,.99),hx('7a5a14 b08c28 d8b850 f0dc8c fff8d0'),.8)[k]
    a[c-15:c+15,e:e+7]=(34,32,46);a[c-14:c-10,e:e+7]=(90,88,108);a[c-4:c+4,e+7:228]=(222,230,236);a[c-4:c-2,e+7:228]=(255,255,255)
    for i in range(1,9):a[c-16:c-(6 if i%4 else 1),112+i*12]=(24,28,44)
    m=SYm.copy();r=int(e+124);m[c-4:c+4,234:min(300,r)]=True;a[c-4:c+4,234:min(300,r)]=(222,230,236);a[c-4:c-2,234:min(300,r)]=(255,255,255)
    if r<290:m[c-17:c+17,r:r+7]=True;a[c-17:c+17,r:r+7]=(150,176,190);a[c-17:c-12,r:r+7]=(230,240,244)
    ca,sa=math.cos(math.radians(rot)),math.sin(math.radians(rot));dx,dy=150-2,0;put(im,a,m,x+dx*ca,y+dx*sa,1.,-rot)
# ------------------------------------------------ microscope
_r=np.random.default_rng(31);FIELD=[]
while len(FIELD)<26:
    p=_r.uniform(-118,118,2);a=_r.choice([0,math.pi/2,0.1,1.5,.8])+_r.normal(0,.22)
    if np.hypot(*p)<108 and all(np.hypot(p[0]-q[0],p[1]-q[1])>21 for q in FIELD):FIELD.append((p[0],p[1],a,_r.uniform(26,58),_r.uniform(3,4.6)))
MCX,MCY,MR=150,214,122;MD=np.hypot(X_-MCX,Y_-MCY);AX=-math.pi/4
CLS=[(-52,-44,0),(48,52,2),(66,-54,4),(-40,66,5)]
_mb=ramp(np.clip(.30+.08*N3+.2*np.exp(-((MD-150)/40)**2),0,.99),hx('05060c 0a0c16 121624 1c2236 2c3450'),.9)
FB={0:ramp(np.clip(.62+.08*N3+.04*N2-.25*(MD/MR)**4,0,.99),hx('8a7c5c b0a27c d0c49c e8dfbc f8f2dc'),.9),1:ramp(np.clip(.22+.07*N3+.05*N2,0,.99),hx('02030a 060814 0c1022 141a34'),.9),2:ramp(np.clip(.55+.10*N3+.05*N2-.2*(MD/MR)**4,0,.99),hx('4a0c3a 6c1650 8c2468 a83880 c45496'),.9),3:ramp(np.clip(.62+.09*N3+.05*N2-.25*(MD/MR)**4,0,.99),hx('a86c86 c88ea2 e2b2c0 f2d0d6 fce8ea'),.9)}
YE=((70,40,4),(230,180,20),(255,234,70),(255,255,200));BU=((6,20,60),(30,110,230),(90,190,255),(220,246,255));PLN=((120,108,84),(196,188,160),(214,208,184),(236,232,214))
COC=[]
for cx,cy in((-10,-8),(62,14),(-72,18),(14,-78),(20,72),(-16,40)):
    for i in range(11):a=i*2.4;q=5.6*math.sqrt(i);COC.append((cx+q*math.cos(a)*1.05,cy+q*math.sin(a),4.0))
def scope(t,mode,rot=0.,bac=0.,foc=1.):
    """mode 0 plain light, 1 crossed polarisers, 2 with compensator, 3 stained for bacteria"""
    im=_mb.copy();F=FB[mode].copy();c,s=math.cos(rot),math.sin(rot);R=lambda x,y:(MCX+x*c-y*s,MCY+x*s+y*c)
    for i,(x,y,z) in enumerate(CLS if mode!=3 else CLS+[(0,-46,1),(-64,-14,3),(38,-18,6)]):
        X,Y=R(x,y)
        if mode==3:wcell(F,X,Y,t,0,rot,.80,seed=z,tint=((236,120,150),.42))
        elif mode==0:wcell(F,X,Y,t,0,rot,.8,seed=z,tint=((206,196,170),.62))
        else:wcell(F,X,Y,t,0,rot,.8,seed=z,tint=((14,16,34) if mode==1 else (128,40,104),.80))
    if mode!=3:
        for x,y,a,L,w in FIELD+[(q[0],q[1],q[2]*.9,46,3.6) for q in CLS]:
            X,Y=R(x,y);b=a+rot;k=math.cos(2*(b-AX))
            if mode==0:ndl(F,X,Y,b,L,w,PLN)
            elif mode==1:
                g=.30+.70*abs(k)**.7;tw=1+.0*math.sin(t*9+x);P=tuple(tuple(int(min(255,z*g*tw)) for z in q) for q in((40,60,110),(180,214,255),(236,246,255),(255,255,255)))
                if g>.6:glow(F,X,Y,L*.62,(150,190,255),.42*g)
                ndl(F,X,Y,b,L,w,P)
            else:
                P=YE if k>0 else BU;g=abs(k)**.5;bg=(140,48,112);P=tuple(tuple(int(z*g+(1-g)*q2) for z,q2 in zip(q,bg)) for q in P);ndl(F,X,Y,b,L,w,P)
    if bac>0:
        for i,(x,y,r) in enumerate(COC):
            if i/len(COC)>bac:continue
            X,Y=R(x+.8*math.sin(t*5+i),y+.8*math.cos(t*4+i));mb(F,X,Y,r,hx('24083c 401266 5e2490 8444bc b684e4'),(20,4,34))
    k=MD<MR;im[k]=F[k];k=(MD>=MR)&(MD<MR+9);im[k]=ramp(np.clip(.5-.4*((X_-MCX)+(Y_-MCY))/MR/1.4,0,.99),hx('10121c 262c3e 48526a 7c88a2 bcc6d8'),.7)[k];im[(MD>=MR-1.5)&(MD<MR+1)]=(6,6,12);im[(MD>=MR+9)&(MD<MR+11)]=(4,4,8)
    sh=(MD<MR)&(MD>MR-13)&((X_-MCX)+(Y_-MCY)<0)&(DM<.7);im[sh]=(im[sh]*.55).astype(np.uint8)
    return im
def axis(v,p):
    """double arrow = marked axis of the compensator"""
    c=np.array([208,64]);d=np.array([math.cos(AX),math.sin(AX)])
    a,b=c-d*26,c+d*26;
    for w,col in((8,(10,8,18)),(4,(246,241,226))):
        cv2.line(v,tuple(np.int32(a)),tuple(np.int32(b)),col,w)
        for e,g in((a,1),(b,-1)):
            for z in(.6,-.6):r=np.array([math.cos(AX+z),math.sin(AX+z)])*g*13;cv2.line(v,tuple(np.int32(e)),tuple(np.int32(e+r)),col,w)
    txt(v,(240,82),'AXIS',SK,(246,241,226),'mm',(10,8,18))
# ------------------------------------------------ fever
HB_=bgd('1a0610 2c0a16 44121c 641c22 8c2e2a',17,(150,210,130))
def fever(t,q):
    im=HB_.copy();a,m=MAN;r=np.random.default_rng(3);dy=1.5*math.sin(t*3);mm=put(im,a,m,142,250+dy,1.,1.5*math.sin(t*1.7));glow(im,128,150+dy,56,(255,70,40),.30,mm)
    for x,y in((90,236),(184,236)):glow(im,x,y+dy,24,(255,60,50),.42,mm)
    
    for i in range(15):                  # sweat beads that run
        x=int(r.uniform(62,194));y0=r.uniform(162,262);p=(t*r.uniform(.25,.5)+r.uniform())%1;y=int(y0+34*p)
        if 0<y<H-6 and mm[y,x] and mm[y+4,x]:cv2.line(im,(x,max(int(y0+6),y-9)),(x,y),(255,206,176),1);cv2.circle(im,(x,y),3,(90,60,80),-1);cv2.circle(im,(x,y),2,(170,220,246),-1);im[y-1,x-1]=(255,255,255)
    # glass thermometer, no number
    x=250;k=(np.hypot(X_-x,Y_-326)<15)|((np.abs(X_-x)<9)&(Y_>92)&(Y_<326))|(np.hypot(X_-x,Y_-92)<9);im[cv2.dilate(k.astype(np.uint8),np.ones((5,5)))>0]=(14,10,20);im[k]=ramp(np.clip(.7-.5*(X_-x)/16,0,.99),hx('8aa0ac b8ccd4 dcecf0 ffffff'),.7)[k]
    for i in range(12):im[112+i*16:114+i*16,x+2:x+(9 if i%3==0 else 6)]=(40,44,60)
    top=lp(270,112,ss(q,.05,.6))+2*math.sin(t*6);k=(np.hypot(X_-x,Y_-326)<11)|((np.abs(X_-x)<4)&(Y_>top)&(Y_<326));im[k]=ramp(np.clip(.7-.5*(X_-x)/11,0,.99),hx('7a0a16 b81824 e83a3c ff8070'),.6)[k];im[318:324,x-6:x-3]=(255,230,220);return im
# ------------------------------------------------ the fight in the joint
def arrow_dots(im,t,x,y,n=10,k=1.):
    for i in range(n*3):
        z=(t*.8+i/(n*3))%1;a=(i*2.399);x2=x+(26+z*170)*math.cos(a);y2=y+(26+z*170)*math.sin(a)*.8
        if 30<x2<W-4 and 50<y2<300 and DM[int(y2),int(x2)]<(1.2-z)*k:im[int(y2)-2:int(y2)+2,int(x2)-2:int(x2)+2]=(96,30,6);im[int(y2)-1:int(y2)+1,int(x2)-1:int(x2)+1]=(255,190,70)
FN=[(150,150,-.35,72,5.6),(236,112,.9,60,5.),(66+22,226,-1.0,56,4.8),(214,226,.25,58,4.8)]
def loose(t,t0,i,hold=0.):
    """needle i leaves the bed at t0 and floats to its fight position"""
    x0,b0,L0,w0=LOOSE[i];fx,fy,fa,L,w=FN[i];k=ss(t,t0,t0+1.05);sx,sy=x0+math.cos(b0)*L0/2,SY(x0)+4+math.sin(b0)*L0/2
    return lp(sx,fx,k)+2*math.sin(t*1.7+i),lp(sy,fy,k)-14*math.sin(math.pi*k)+2*math.cos(t*1.4+i*2),lp(b0,fa,k)+.05*math.sin(t*2+i),L,w
def fight(t):
    c=C;hot=t>c['call'];im=bedded(int(hot),20).copy();motes(im,t,hot)
    if t<c['white']:
        for i in range(4):
            t0=c['brk']-.14+.14*i;q=t-t0
            j=1.6*math.sin(t*60+i) if -.7<q<0 else 0;n=loose(t,t0,i);ndl(im,n[0]+j,n[1],*n[2:])
            if 0<q<.5:
                x0=LOOSE[i][0];y0=float(SY(x0));r=np.random.default_rng(i)
                for z in range(12):a=r.uniform(-2.8,-.3);d=(10+90*q)*r.uniform(.3,1);u,v=int(x0+d*math.cos(a)),int(y0+d*math.sin(a)+50*q*q);im[max(0,v-1):v+2,max(0,u-1):u+2]=(230,242,255)
        return im
    P=[(-40,150),(330,60),(-30,250),(330,250)];T=[c['white']+.02,c['white']+.22,c['white']+.42,c['white']+.55];B=[c['burst'],c['burst']+.26,c['burst']+.44,c['burst']+.62]
    for i in range(4):
        x,y,a,L,w=loose(t,-9,i);k=ss(t,T[i],T[i]+1.05);e=ss(t,c['eat']+.06*i-.1,c['eat']+.06*i+.18);side=1 if P[i][0]>150 else -1;toward=math.atan2(y-P[i][1],x-P[i][0]);sc=1.22
        ex,ey=x-math.cos(toward)*44*(1-e),y-math.sin(toward)*44*(1-e);cx,cy=lp(P[i][0],ex,k),lp(P[i][1],ey,k);st=ss(t,c['cant'],c['ndl'])*(1+.10*math.sin(t*30))
        if t<B[i]:
            tr=math.sin(t*55+i)*1.6*(t>B[i]-.35);arm=(1-e)*ss(t,T[i]+.4,T[i]+.8)
            if e<.5:ndl(im,x,y,a,L,w);wcell(im,cx,cy,t,arm,toward,sc,seed=i)
            else:
                wcell(im,cx+tr,cy,t,0,a,sc*lp(1,1.05,st),None,lp(1.,1.24,st),((255,120,90),.30*st) if st>0 else None,seed=i)
                ndl(im,cx+tr,cy,a,L*1.16,w)
                hw=30*sc*lp(1,1.2,st)          # the tips spear the rim
                if st>.35:
                    for s in(-1,1):
                        u,v=cx+tr+s*math.cos(a)*hw,cy+s*math.sin(a)*hw;r=np.random.default_rng(int(t*14)+i*7+s)
                        for z in range(4):b=a+(0 if s>0 else math.pi)+r.uniform(-1.1,1.1);d=r.uniform(7,17);cv2.line(im,(int(u),int(v)),(int(u+d*math.cos(b)),int(v+d*math.sin(b))),(255,120,50),2);cv2.line(im,(int(u),int(v)),(int(u+d*.7*math.cos(b)),int(v+d*.7*math.sin(b))),(255,250,210),1)
        else:burst(im,cx,cy,t-B[i],a,sc,seed=i+2);ndl(im,x,y,a+1.2*(t-B[i])*.3,L,w)
    if t>c['call']-.15:
        q=t-c['call'];arrow_dots(im,t,150,150,10,min(1,q*3+.5));r=np.random.default_rng(12)
        for i in range(13):               # reinforcements squeeze out of the joint lining and in from the right
            z=ss(q,.04+i*.045,.60+i*.05);lft=i%3!=2;x0=8 if lft else 330;y0=r.uniform(70,270);x1,y1=r.uniform(50,150) if lft else r.uniform(170,270),r.uniform(74,276)
            if z>0:wcell(im,lp(x0,x1,z),lp(y0,y1,z)+2*math.sin(t*3+i),t,.35,0 if lft else math.pi,1.0,seed=i,sx=1.15 if z<.5 else 1.)
    return im
# ------------------------------------------------ years
def cal(v,t,t0):
    n=(t-t0)*6;p=n%1;x,y,w,h=176,30,80,84;panel(v,x,y,w,h);v[y:y+h,x:x+w]=CREAM[y:y+h,x:x+w];v[y:y+22,x:x+w]=(196,44,56);v[y+22:y+24,x:x+w]=(90,14,26);txt(v,(x+w//2+1,y+11),'YEARS',VT(32),(255,246,236),'mm')
    for i in range(4):
        for j in range(5):v[y+32+i*12:y+38+i*12,x+9+j*13:x+18+j*13]=(170,160,150) if (i*5+j)<int(n*7)%20 else (222,214,196)
    if p<.8:                 # a page tears off and flips up
        q=p/.8;hh=int((h-24)*(1-q));dx=int(40*q*q)
        if hh>3:
            yy=y+24-int(26*q);v[max(0,yy):yy+hh,x+dx:min(VW,x+w+dx)]=(250,246,234);v[max(0,yy+hh-2):yy+hh,x+dx:min(VW,x+w+dx)]=(120,110,110)
    for a in(18,60):v[y-7:y+7,x+a:x+a+4]=(60,60,80);v[y-7:y+7,x+a]=(200,206,220)
def porthole(im,sec_,x,y,r):
    if r<3:return
    d=np.hypot(X_-x,Y_-y);S=sec_;yy,xx=np.nonzero(d<r);u=np.clip((150+(xx-x)*1.5).astype(int),0,W-1);w=np.clip((292+(yy-y)*1.5).astype(int),0,H-1);im[yy,xx]=S[w,u];im[(d>=r)&(d<r+4)]=(236,244,250);im[(d>=r+4)&(d<r+6)]=(14,12,24);im[(d>=r-1.4)&(d<r)]=(14,12,24)
# ------------------------------------------------ film
def frame(t):
    c=C;ptr=None
    if t<c['look']:
        f=3+t*30*.62 if t<.45 else 11.4+.5*math.sin(t*2.2)+(t-.45)*.0;f=min(f,12.4);hit=.17;sh=shake(t-hit,9);jk=shake(t-hit-.05,6)[0]
        im=bedside(t,'fall',f,'3:00');z=keys(t,[(0,(150,232,1.10)),(.55,(138,212,1.24)),(c['but'],(137,216,1.22)),(c['but']+.4,(150,228,1.12)),(c['so'],(148,226,1.14)),(c['look']-.35,(180,190,1.5)),(c['look'],(MT[0],MT[1],2.6))]);v,p=view(im,z[0]+sh[0],z[1]+sh[1],z[2])
        flash(v,(t-hit)*2.2)
        if t<c['but']:pain(v,t,ss(t,hit-.03,hit+.12));edge(v,(214,30,40)) if hit<t<.95 and int(t*7)%2 else 0
        if c['but']<=t<c['look']-.1:slip(v,t-c['but'],.485+.17*math.exp(-3*(t-c['but']))*math.cos(9*(t-c['but'])))
        LB(v,t,.04,c['but']-.04,'HIS TOE','IS ON FIRE',p(*MT) if t>.5 else None,RED)
        LB(v,t,c['but'],c['so']-.04,'BUT HIS URIC ACID','IS NORMAL',None,TEAL);LB(v,t,c['so'],c['look']-.03,'SO HOW CAN IT','BE GOUT?',None,AMB)
    elif t<c['those']:
        q=t-c['look'];im=section(t,.7,.3);v,p=view(im,*keys(t,[(c['look'],(150,290,2.6)),(c['look']+.5,(150,268,1.14)),(c['those']-.3,(150,262,1.12)),(c['those'],(150,300,1.9))]))
        LB(v,t,c['look'],c['those']-.03,'LOOK INSIDE','THE JOINT',None,TEAL)
        if .55<q<1.2:tag(v,p(150,150)[0],p(150,150)[1]-14,'BONE');tag(v,p(150,430)[0],p(150,352)[1]-14,'BONE')
    elif t<c['uric']:
        im=section(t,.4,0);v,p=view(im,*keys(t,[(c['those'],(150,300,1.7)),(c['uric'],(142,312,2.15))]));LB(v,t,c['those'],c['uric']-.03,'THOSE ARE','CRYSTALS',p(112,300),ICEC,366)
    elif t<c['been']:
        g=int(round(20*cl((t-c['uric'])/(c['needles']-c['uric']+.15))));im=bedded(0,g).copy();motes(im,t,0)
        r=np.random.default_rng(2)          # dissolved urate drifting down on to the bed
        for i in range(46):
            z=(t*r.uniform(.5,.9)+r.uniform())%1;x=r.uniform(40,290)+8*math.sin(t*2+i);y=lp(56,float(SY(x))-26,z)
            if g<19:mb(im,x,y,2.8,hx('8ab0dc cfe4f8 ffffff'),(20,40,80))
        if t>c['needles']:
            for i in range(6):
                a=BN[(i*13+int(t*3)*5)%len(BN)];x,y=int(a[0]+math.cos(a[2])*a[3]*.8),int(a[1]+math.sin(a[2])*a[3]*.8);z=int(6*abs(math.sin(t*6+i)))
                if 8<x<W-8:im[y,x-z:x+z+1]=255;im[y-z:y+z+1,x]=255
        v,p=view(im,*keys(t,[(c['uric'],(150,230,1.15)),(c['needles'],(160,262,1.5)),(c['been'],(168,256,1.72))]));LB(v,t,c['uric'],c['been']-.03,'URIC ACID, FROZEN','INTO NEEDLES',None,ICEC)
    elif t<c['night']:
        im=section(t,0,0);v,p=view(im,*keys(t,[(c['been'],(150,280,1.55)),(c['night'],(150,268,1.2))]));pain(v,t,0);cal(v,t,c['been']);LB(v,t,c['been'],c['night']-.03,'THERE FOR YEARS','QUIETLY',None,TEAL)
    elif t<c['few']:
        im=bedside(t,'feet',0,'2:00' if False else '1:00',heat=0.);v,p=view(im,*keys(t,[(c['night'],(148,240,1.1)),(c['few'],(138,212,1.24))]));pain(v,t,0);LB(v,t,c['night'],c['few']-.03,'THEN ONE NIGHT','',None,ICEC)
    elif t<c['three']:
        im=fight(t);sh=(0,0)
        for b in(0,.26,.44,.62):
            if t>c['burst']+b:s_=shake(t-c['burst']-b,5);sh=(sh[0]+s_[0],sh[1]+s_[1])
        z=keys(t,[(c['few'],(150,262,1.25)),(c['white']-.1,(155,216,1.12)),(c['white']+.6,(150,190,1.12)),(c['eat'],(150,166,1.32)),(c['cant'],(150,156,1.75)),(c['burst']-.05,(150,152,2.0)),(c['burst']+.30,(150,176,1.2)),(c['three'],(150,196,1.10))]);v,p=view(im,z[0]+sh[0],z[1]+sh[1],z[2]);k=.0+.14*ss(t,c['brk'],c['brk']+.4)+.16*ss(t,c['white'],c['eat'])+.2*ss(t,c['cant'],c['burst'])+.35*ss(t,c['burst'],c['call']+.5);pain(v,t,k)
        if c['burst']<t<c['burst']+.2:flash(v,t-c['burst'])
        LB(v,t,c['few'],c['white']-.03,'A FEW','BREAK LOOSE',None,ICEC);LB(v,t,c['white'],c['cant']-.03,'WHITE CELLS','TRY TO EAT THEM',None,(130,80,200));LB(v,t,c['cant'],c['burst']-.12,"YOU CAN'T EAT",'A NEEDLE',None,RED);LB(v,t,c['burst']-.08,c['three']-.03,'THE CELLS BURST','AND CALL FOR MORE',None,RED)
    elif t<c['now']:
        fs=c['sheet']-.10;cs=c['three']
        if t<fs:k=ss(t,cs+.1,cs+.95);clk='2:58' if t<cs+.32 else '2:59' if t<cs+.55 else '3:00';im=bedside(t,'feet',5*k,clk,heat=k)
        else:im=bedside(t,'fall',min(2+(t-fs)*30*.75,11.6+.4*math.sin(t*3)),'3:00')
        hit=fs+.24;s_=shake(t-hit,10);z=keys(t,[(cs,(148,220,1.12)),(cs+.9,(137,208,1.24)),(c['even'],(146,214,1.13)),(hit,(138,208,1.23)),(c['now'],(180,190,1.5))]);v,p=view(im,z[0]+s_[0],z[1]+s_[1],z[2]);pain(v,t,lp(.8,1,ss(t,cs,cs+.9)));flash(v,(t-hit)*2)
        if t>hit and int(t*7)%2:edge(v,(214,30,40))
        LB(v,t,cs,c['even']-.03,'3 IN THE MORNING','',None,RED);LB(v,t,c['even'],c['now']-.03,'EVEN THE SHEET','HURTS',None,RED)
    elif t<c['third']:
        n=c['now'];im=LAB.copy();f=ss(t,n+.05,n+1.15);tube(im,72,196,396,f,t);a,m,_=FEET[5]
        im2=im;h=.62;ft=_k;A=np.float32([[h,0,132],[0,h,140]]);aa=cv2.warpAffine(_fa,A,(W,H),flags=0);mm=cv2.warpAffine(ft.astype(np.uint8),A,(W,H),flags=0)>0;
        k=(X_>128)&(X_<288)&(Y_>180)&(Y_<396);e=(X_>125)&(X_<291)&(Y_>177)&(Y_<399);im[e]=(90,100,128);im[k]=ramp(np.clip(.4+.12*N3+.2*(Y_-180)/216,0,.99),hx('0c0f28 141a40 1e2858 2c3c78'),.9)[k];mm&=k;im[mm]=aa[mm];o=k&~mm&(cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0);im[o]=(14,8,16);glow(im,132+MT[0]*h,140+MT[1]*h,40+5*math.sin(t*8),(255,70,40),.6,k)
        v,p=view(im,*keys(t,[(n,(110,270,1.35)),(n+.9,(150,262,1.10)),(c['third'],(150,258,1.13))]))
        # the reading: found normal ; then the look back at how it fell during the attack
        if t<c['during']:pos=.485+.05*math.sin(t*22)*math.exp(-4*max(0,t-c['norm2']+.3))
        else:pos=lp(.485,.86,ss(t,c['during'],c['during']+.32)) if t<c['during']+.75 else lp(.86,.485,ss(t,c['during']+.8,c['drop']+.35))
        if t>n+.75:slip(v,t-n-.75,pos,64)
        pain(v,t,1 if (t<c['during'] or t>c['during']+.75) else .1)
        LB(v,t,n,c['norm2']-.36,'NOW TEST','HIS BLOOD',None,RED);LB(v,t,c['norm2']-.33,c['during']-.03,'IT IS NORMAL','',None,TEAL);LB(v,t,c['during'],c['during']+.78,'BEFORE','THE ATTACK',None,AMB);LB(v,t,c['during']+.82,c['third']-.03,'DURING AN ATTACK','IT CAN DROP',None,ICEC)
        if c['during']+.8<t<c['third']-.1:
            yy=64+31+int(4*math.sin(t*10));x=188-int(((t*60)%26));cv2.arrowedLine(v,(x+16,152+20),(x-14,152+20),(10,8,18),8,tipLength=.45);cv2.arrowedLine(v,(x+16,172),(x-14,172),(120,190,255),4,tipLength=.45)
    elif t<c['so2']:
        im=three(t,t-c['third'],t>c['one']);v,p=view(im,*keys(t,[(c['third'],(150,250,1.12)),(c['one'],(150,248,1.11)),(c['so2'],(150,216,1.16))]))
        if t>c['one']:x,y=p(236,162);tag(v,min(x,226),y,'NORMAL',(200,255,226),(12,92,70))
        LB(v,t,c['third'],c['so2']-.03,'THIS HAPPENS IN','ABOUT 1 IN 3',None,TEAL)
    elif t<c['needle']:
        hi=t>c['high'];im=bedside(t,'feet',5,'3:00',heat=1.);im=(im*.80).astype(np.uint8);v,p=view(im,*keys(t,[(c['so2'],(160,226,1.25)),(c['high'],(166,220,1.32)),(c['needle'],(174,214,1.4))]));slip(v,9,lp(.485,.86,ss(t,c['high']+.05,c['high']+.35)),34);j=shake(t-(c['prove'] if hi else c['clear']),4)
        if not hi:b=card(v,t-c['so2']-.05,'NORMAL URIC ACID:','NOT GOUT',214);cross(v,t-c['clear'],*b)
        else:b=card(v,t-c['high']-.12,'HIGH URIC ACID:','IT IS GOUT',214);cross(v,t-c['prove'],*b)
        v=np.roll(v,(int(j[1]),int(j[0])),(0,1));LB(v,t,c['so2'],c['high']-.03,"NORMAL DOESN'T",'CLEAR HIM',None,RED);LB(v,t,c['high'],c['needle']-.03,"HIGH DOESN'T",'PROVE IT',None,RED)
    elif t<c['adrop'] or c['fill']<=t<c['under']:
        n=c['needle'];b=t>=c['fill'];im=footzoom(t);k=ss(t,n+.05,n+.50);tx,ty=(lp(96,156,k),lp(150,268,k)) if not b else (156,268+.8*math.sin(t*8));glow(im,156,270,20,(90,10,20),.8*k,FOOTZ[0][1]);syringe2(im,tx,ty,-115,ss(t,c['adrop']+.2,c['under']-.15),t)
        v,p=view(im,*(keys(t,[(n,(150,250,1.10)),(c['adrop'],(146,226,1.22))]) if not b else keys(t,[(c['fill'],(136,196,1.34)),(c['under'],(134,186,1.44))])))
        LB(v,t,n,c['adrop']-.03,'THE NEEDLE','DOES',None,TEAL);LB(v,t,c['adrop'],c['under']-.03,'A DROP OF FLUID','FROM THE JOINT',None,AMB)
    elif t<c['fill']:
        n=c['adrop'];im=section(t,1,.4);wob=.6*math.sin(t*9);r=np.random.default_rng(5);X0,Y0=100,286
        for i in range(18):            # fluid with a few needles streams into the tip
            z=(t*1.2+i/18)%1;a=r.uniform(-.7,.55);d=(1-z)*r.uniform(26,84);x,y=X0+d*math.cos(a),Y0+d*math.sin(a)*.4-6*(1-z)
            im[int(y)-1:int(y)+2,int(x)-1:int(x)+2]=(255,232,150)
            if i%4==0:ndl(im,x,y,a+math.pi*.5*(1-z),13,2.4)
        syringe2(im,X0,Y0+wob,-150,0,t);cv2.circle(im,(X0,int(Y0+wob)),int(3+2*math.sin(t*14)),(255,240,170),-1);v,p=view(im,*keys(t,[(n,(128,284,2.0)),(c['fill'],(140,280,1.45))]));LB(v,t,n,c['under']-.03,'A DROP OF FLUID','FROM THE JOINT',None,AMB)
    elif t<c['fever']:
        m=0 if t<c['right'] else 1 if t<c['bright']+.62 else 2;rot=-.35+.30*(t-c['under']);im=scope(t,m,rot);v,p=view(im,*keys(t,[(c['under'],(150,230,1.5)),(c['under']+.4,(150,250,1.10)),(c['fever'],(150,246,1.12))]));flash(v,t-c['right']);
        if m==2:flash(v,(t-c['bright']-.62)*1.6);axis(v,p)
        LB(v,t,c['under'],c['bright']-.03,'UNDER THE','RIGHT LIGHT',None,AMB);LB(v,t,c['bright'],c['thats']-.03,'BRIGHT NEEDLES','',None,ICEC);LB(v,t,c['thats'],c['fever']-.03,"THAT'S GOUT",'',None,TEAL)
    elif t<c['check']:
        im=fever(t,t-c['fever']);v,p=view(im,*keys(t,[(c['fever'],(150,240,1.12)),(c['check'],(150,226,1.22))]));LB(v,t,c['fever'],c['check']-.03,'AND IF HE HAS','A FEVER?',None,RED)
    elif t<c['inf']:
        im=scope(t,3,.10*(t-c['check']),cl((t-c['check']-.45)/.7));v,p=view(im,*keys(t,[(c['check'],(150,250,1.10)),(c['bact'],(152,232,1.22)),(c['inf'],(152,226,1.3))]));LB(v,t,c['check'],c['inf']-.03,'CHECK THAT DROP','FOR BACTERIA',None,(130,80,200))
        if t>c['bact']:
            x,y=p(MCX-10,MCY-8);r=int(lp(44,30,ss(t,c['bact'],c['bact']+.2)))
            for sx in(-1,1):
                for sy in(-1,1):
                    a,b=x+sx*r,y+sy*r
                    for w,q in((5,(18,12,26)),(3,(255,240,120))):cv2.line(v,(a,b),(a-sx*12,b),q,w);cv2.line(v,(a,b),(a,b-sy*12),q,w)
    elif t<c['dont']:
        a,_=view(footzoom(t),176,250,1.12);q=t-c['inf'];v=a.copy();o=np.zeros_like(v);k=ss(q,0,.22);top=a[104:264];gap=int(lp(240,0,k));v[:]=(10,8,18);v[24:184]=np.roll(top,-gap,1) if k<1 else top;v[190:350]=np.roll(top,gap,1) if k<1 else top;v[184:190]=(236,240,246);v[186:188]=(18,16,24);v[350:]=(14,12,26);v[:24]=(14,12,26);v[350:353]=(90,100,128);v[21:24]=(90,100,128)
        show=t>c['inf']+.95;tag(v,56,34,'GOUT' if show else '?',(255,255,255),(24,84,150) if show else (18,16,24));tag(v,66 if show else 56,200,'INFECTED' if show else '?',(255,255,255),(110,40,150) if show else (18,16,24));LB(v,t,c['inf'],c['dont']-.03,'AN INFECTED JOINT','LOOKS THE SAME',None,RED,402-26)
    else:
        n=c['dont'];l=c['look2'];e=DUR-.36
        if t<l-.35:im=bedside(t,'fall',11.6+.4*math.sin(t*3))
        elif t<l:im=bedside(t,'fall',11-(t-l+.35)/.35*9)
        elif t<e:im=bedside(t,'feet',5+.4*(math.sin(t*8)>0))
        else:im=bedside(t,'fall',lp(0,3,cl((t-e)/.36)))
        if l<t<e+.1:r=88*ss(t,l+.02,l+.28)*(1-ss(t,e-.16,e+.05));porthole(im,section(t,1,.4),MT[0]-18,MT[1]+34,r)
        v,p=view(im,*keys(t,[(n,(160,226,1.16)),(l,(160,226,1.16)),(l+.35,(166,216,1.26)),(e-.1,(166,216,1.28)),(DUR,(150,232,1.10))]));pain(v,t,1) if t<l-.0 else 0
        if t<l+.1:
            q=t-n;f=ss(t,l-.32,l+.02);
            if f<.02:slip(v,q,.485,64);cross(v,t-c['number'],26,70,216,80)
            else:
                u=np.zeros_like(v);u[:]=(1,2,3);slip(u,9,.485,64);cross(u,9,26,70,216,80);A=cv2.getRotationMatrix2D((135,110),-50*f,1);A[0,2]+=300*f;A[1,2]-=60*f;u=cv2.warpAffine(u,A,(VW,VH),flags=0,borderValue=(1,2,3));k=(u!=(1,2,3)).any(-1);v[k]=u[k]
        LB(v,t,n,l-.04,"DON'T TREAT",'THE NUMBER',None,RED);LB(v,t,l,DUR-.30,'LOOK IN','THE JOINT',None,TEAL)
    return cuts(v,t,C,['those','uric','been','night','few','three','now','third','so2','needle','adrop','fill','under','fever','check','inf','dont'])
if __name__=='__main__':main('gout',frame,DUR,sys.argv)
