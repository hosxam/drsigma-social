"""One drop. Sixty, ten years after her last period: one bleed is enough to look."""
import sys;sys.path[:0]=['/home/claude/px/vid/onedrop','/home/claude/px']
from kit import *
import kit
from facepe_o import paint
AD='/home/claude/px/vid/onedrop/a/';_l=lambda n:pickle.load(open(AD+n+'.pkl','rb'))
HR=_l('her');WB=_l('womb');LN=_l('lin');PR=_l('props');HD=_l('hand')
C,DUR=cues('onedrop',dict(ten=('10 years',0,-.06),why=('so why',0,-.08),book=('booking',0,-.05),sixty=('shes 60',0,-.10),hurt=('it didnt',0,-.10),stop=('and it stopped',0,-.02),womb=('come inside',0,-.10),after=('after menopause',0,-.10),thin=('thin and',0,-.08),but=('but sometimes',0,-.08),some=('something makes',0,-.05),grow=('grow',0,-.05),est=('estrogen',0,-.10),bal=('with nothing',0,-.04),fat=('body fat',0,-.10),layer=('so the lining',0,-.08),lay2=('layer on',0,-.04),crowd=('and in a',0,-.06),cells=('cells can',0,-.10),ves=('the new',0,-.10),frag=('fragile',0,-.05),brk=('one breaks',0,-.04),drop=('one drop',1,-.04),most=('most of',0,-.10),harm=('harmless',0,-.06),out=('but from',0,-.08),same=('look exactly',0,-.05),wait=('so dont',0,-.10),second=('second one',0,-.05),time=('it only',0,-.08),scan=('scan the',0,-.12),samp=('and take',0,.10),both=('most women',0,-.10),thick=('the scan shows',0,-.10),only=('only the sample',0,-.08),smear=('and a normal',0,-.10),count=('doesnt count',0,-.04),neck=('that test',0,-.10),nk=('the neck',0,-.05),end=('one drop',2,-.10),early=('caught early',0,-.05),gift=('that drop is',0,-.10)),tail=1.05)
c=C;BMx=np.tile(B8+.5,(66,38))[:H,:W];RN=np.random.default_rng(12).random((160,4));CY_=(110,220,236);PUR=(150,104,226)
_LB=LB
def LBt(v,t,a,b,s1,s2='',ptr=None,acc=GOLD,y=366):_LB(v,t,a,b,s1,s2,ptr,acc,y)
def dim(v,k):return (v*k).astype(np.uint8)
def sp(im,s,x,y,sc=1.,rot=0,al=None,sh=0):
    if not(-120<x<W+120 and -160<y<H+160):return
    m=s[...,3]>200
    if sh:
        A=np.zeros((H,W,3),np.uint8);k=put(A,s[...,:3],m,x,y,sc,rot,al);z=np.roll(np.roll(k,sh,0),int(sh*.8),1)&~k;im[z]=(im[z]*.55).astype(np.uint8);im[k]=A[k]
    else:put(im,s[...,:3],m,x,y,sc,rot,al)
def ring(im,x,y,r,col,th=2):
    if r>0:cv2.circle(im,(int(x),int(y)),int(r),(12,10,20),th+2);cv2.circle(im,(int(x),int(y)),int(r),col,th)
def glow(im,x,y,r,col,a=.8):
    x0,x1,y0,y1=max(0,int(x-r)),min(W,int(x+r)),max(0,int(y-r)),min(H,int(y+r))
    if x1<=x0 or y1<=y0:return
    s=(slice(y0,y1),slice(x0,x1));d=np.hypot(X_[s]-x,Y_[s]-y)/r;k=BMx[s]<np.clip(1-d,0,1)**1.4*a;R=im[s];R[k]=(R[k]*.45+np.array(col)*.55).astype(np.uint8)
def redge(v,t):return edge(v,(224,30,50)) if int(t*5)%2==0 else v
def tick(im,x,y,k,s=1.):
    a,b,d=(x-16*s,y),(x-4*s,y+13*s),(x+20*s,y-17*s);P=lambda u,w,q:(int(lp(u[0],w[0],q)),int(lp(u[1],w[1],q)))
    for w,cc in((11,(6,44,40)),(7,(50,214,164)),(2,(200,255,232))):
        if k>0:cv2.line(im,P(a,b,0),P(a,b,cl(k*2.5)),cc,int(w))
        if k>.4:cv2.line(im,P(b,d,0),P(b,d,cl((k-.4)/.6)),cc,int(w))
def add(k,dx,dy):return [k[0]+dx,k[1]+dy,k[2]]
# ================================================================ the cloth under the calendar
_q=np.clip(((Y_-222)*1.72).astype(int),0,H-1);_w=112+(Y_-222)*.50;CLM=(Y_>=222)&(np.abs(X_-150)<_w)
TBL=PR['table'];DESK=PR['wall'].copy();_k=Y_>=206;DESK[_k]=TBL[np.clip((Y_+150).astype(int),0,H-1),X_.astype(int)][_k];_k=(Y_>206)&(Y_>=280);DESK[_k]=TBL[np.clip(362+((Y_-206)%66).astype(int),0,H-1),X_.astype(int)][_k];DESK[206:208]=(250,206,140)
DESK[52:206,0:140]=PR['wall'][300:454,150:290] if False else DESK[52:206,0:140]
_s=np.roll(np.roll(CLM,7,0),6,1)&~CLM&(Y_>222);DESK[_s]=(DESK[_s]*.45).astype(np.uint8);_cx=np.clip(150+(X_-150)*150/_w,0,W-1).astype(int);DESK[CLM]=PR['cloth'][_q,_cx][CLM];_e=CLM&~(cv2.erode(CLM.astype(np.uint8),np.ones((3,3)))>0);DESK[_e&(Y_<516)]=(90,104,126)
SX,SY=150,352;_sq=np.clip((235+(Y_-SY)*1.55).astype(int),0,H-1);STN=np.where(CLM,PR['stain'][_sq,X_.astype(int)],999);LUMc=np.clip(PR['clv'][_q,_cx],0,1)
STP=hx('4a0612 7a0c1c a8162a c82436 dc4650');STI=ramp(np.clip(LUMc*.9-.10+.16*np.clip((24-STN)/24,0,1)*0,0,.99),STP,.8)
def stain(im,r):
    if r<=0:return
    k=STN<r;im[k]=STI[k];k=(STN<r)&(STN>r-2.2);im[k]=(118,8,24);k=(STN>=r)&(STN<r+3)&(BMx<.45);im[k]=(im[k]*.55+np.array([220,70,84])*.45).astype(np.uint8)
    k=((X_-SX+r*.25)/(r*.42))**2+((Y_-SY+r*.18)/(r*.20))**2<1;k&=BMx<.35;im[k]=np.clip(im[k].astype(int)+(56,40,40),0,255)
PG,PT=PR['pg'],PR['pgT']
def _num(n):
    s=PG.copy();I=Image.fromarray(s[...,:3].copy());d=ImageDraw.Draw(I);d.fontmode='1';p=I.getpixel((70,44));d.rectangle((6,42,139,160),fill=(246,240,222));d.text((72,86),str(n),font=VT(96),fill=(24,92,70),anchor='mm');d.text((72,140),'YEARS AGO' if n>1 else 'YEAR AGO',font=VT(32),fill=(70,60,70),anchor='mm');a=np.array(I);k=s[...,3]>200;s[...,:3][k]=a[k];return s
NUM=[_num(i) for i in range(1,11)]
def _scan(st):
    s=PT.copy();I=Image.fromarray(s[...,:3].copy());d=ImageDraw.Draw(I);d.fontmode='1'
    if st:
        d.rectangle((14,72,131,122),fill=(250,236,224));
        for w in range(4):d.rectangle((14+w,72+w,131-w,122-w),outline=(206,34,52))
        for o in(0,1,2):d.text((72+o,97),'SCAN',font=VT(48),fill=(206,34,52),anchor='mm')
    a=np.array(I);k=s[...,3]>200;s[...,:3][k]=a[k];return s
PS0,PS1=_scan(0),_scan(1)
CAL=(150,112)
def desk(t,r=0.,pg=None):
    im=DESK.copy();sp(im,PS0 if pg is None else pg,*CAL,1.,0,None,6);stain(im,r)
    for i in range(12):a,b,e,f=RN[i];x=int((a*W+t*6*(1+e))%W);y=int((b*200+4*math.sin(t+f*6)+8));im[y,x:x+2]=(236,220,160)
    return im
FALL=.26
def hook(t):
    q=t-FALL;r=0 if q<0 else 30*(1-math.exp(-q*7))+5*ss(q,.3,2.2);im=desk(t,r)
    if q<0:y=lp(196,SY-22,(t/FALL)**1.7);sp(im,PR['dropM'],SX,y);k=((X_-SX)/lp(8,20,t/FALL))**2+((Y_-SY)/lp(3,8,t/FALL))**2<1;im[k&(BMx<.6)&(Y_>y+30)]=(150,162,180)
    elif q<.34:
        for i in range(11):
            a=-math.pi*(i+.5)/11;v_=70+70*RN[i][0];x=SX+v_*math.cos(a)*q*1.7;y=SY+v_*math.sin(a)*q*1.9+420*q*q;R=max(1,int(4*(1-q*2)));cv2.circle(im,(int(x),int(y)),R+1,(50,4,16),-1);cv2.circle(im,(int(x),int(y)),R,(214,38,48),-1)
        for j in(0,1):
            R=(12+150*q)*(1-.3*j);cv2.ellipse(im,(SX,SY),(int(R),int(R*.5)),0,0,360,(176,30,46) if j else (226,90,100),2)
    return im
def back10(t,a,b):
    """the calendar runs backwards: ten sheets come off, one for each year"""
    u=(t-a)/(b-a)*10;n=int(min(10,max(0,u)));im=desk(t,35,PS0 if n==0 else NUM[n-1])
    for j in range(1,11):
        q=(u-j+.15)/2.2
        if 0<q<1:s=PS0 if j==1 else NUM[j-2];d=-1 if j%2 else 1;sp(im,s,CAL[0]+d*210*q,CAL[1]-60*math.sin(q*3)+130*q*q,1-.1*q,-d*70*q)
    return im
# ================================================================ her
FBG=cv2.resize(PR['wall'][20:340,0:185],(W,H),interpolation=0);_FC={}
def face(t,eye=.90,smile=.35,worry=0.,gaze=(0,0),dx=0,dy=0,sc=1.):
    if (t*.41)%1>.955:eye=.1
    key=(round(eye,1),round(smile,1),round(worry,1),round(gaze[0]*12),round(gaze[1]*12));f=HR['face']
    if key not in _FC:
        if len(_FC)>40:_FC.clear()
        _FC[key]=paint(f['im'],f['P'],f['face'],key[0],key[2],(key[3]/12,key[4]/12),1.,0.,key[1],0.,.15)
    im=FBG.copy();x,y=150+dx,262+dy+1.6*math.sin(t*2.1);put(im,_FC[key],f['m'],x,y,sc)
    for i in range(14):a,b,e,g=RN[i+20];X=int((a*W+t*8*(1+e))%W);Y=int((b*H+t*5*g)%H);im[Y:Y+2,X:X+2]=np.clip(im[Y:Y+2,X:X+2].astype(int)+(70,60,24),0,255)
    return im
def _tcl():
    """small cloth on the table with its mark; the fold runs over it"""
    y0,y1=364,436;w=62+(Y_-y0)*.42;m=(Y_>=y0)&(Y_<y1)&(np.abs(X_-150)<w);a=np.clip(150+(X_-150)*120/w,0,W-1).astype(int);b=np.clip((Y_-y0)*4.2+60,0,H-1).astype(int);return m,PR['cloth'][b,a],PR['back'][b,a],w
TM,TC_,TK,TW=_tcl()
def table(t,fold,look):
    im=PR['wall'].copy();e=1 if (t*.45)%1>.95 else 0;a,m=HR['L'][e];y=288+1.2*math.sin(t*2.2);put(im,a,m,158,y,.94);k=Y_>=PR['ty'];im[k]=TBL[k];s=(Y_>PR['ty']+2)&(Y_<PR['ty']+9)&(np.abs(X_-158)<96)&(BMx<.6);im[s]=(im[s]*.5).astype(np.uint8)
    s=np.roll(np.roll(TM,5,0),5,1)&~TM&(X_-150<TW*lp(1.,.04,fold)+5);im[s]=(im[s]*.5).astype(np.uint8);im[TM]=TC_[TM];z=((X_-150)/15)**2+((Y_-398)/7.5)**2+.10*np.sin(X_*.9)+.1*np.sin(Y_*1.7);k=TM&(z<1);im[k]=(196,30,48);k=TM&(z<1)&(z>.72);im[k]=(130,10,28)
    e_=TM&~(cv2.erode(TM.astype(np.uint8),np.ones((3,3)))>0);im[e_]=(86,100,124)
    if fold>0:
        # right half turns over to the left
        g=X_-150;ed=lp(1.,-.92,fold);w=TW;cr=lp(1.,.04,fold);out=TM&(g>w*cr);im[out]=TBL[out]
        lift=26*math.sin(math.pi*fold);x0=np.minimum(w*ed,w*cr);yy=np.clip((Y_+lift*np.clip((w*cr-g)/(w*1.0),0,1)),0,H-1);f=(yy>=364)&(yy<436)&(g>x0)&(g<=w*cr);sh=np.roll(np.roll(f,6,0),-5,1)&~f&(Y_>358);im[sh]=(im[sh]*.6).astype(np.uint8);im[f]=TK[f];ee=f&~(cv2.erode(f.astype(np.uint8),np.ones((3,3)))>0);im[ee]=(70,84,110);h=f&(np.abs(g-x0-3)<1);im[h]=(255,255,255)
    for i in range(12):a,b,e,f=RN[i+50];x=int((a*W+t*7*(1+e))%W);y=int(b*340);im[y:y+1,x:x+2]=(240,226,170)
    return im
# ================================================================ the womb on its own
GB=bgd('04100e 081e1a 0e2e28 164238 205a4a 2e7460',5,(150,190,150));WM=[]
_m=WB['im'][0][...,3]>0;_s=np.roll(np.roll(_m,9,0),7,1)&~_m
for a in WB['im']:q=GB.copy();q[_s]=(q[_s]*.4).astype(np.uint8);q[_m]=a[_m][:,:3];WM.append(q)
BODY,CAN,DD=WB['body'],WB['can'],WB['d'];FUN=WB['fund'];OS=WB['ose'];MID=WB['mid']
def womb(t,th=0.,di=1.):
    im=WM[int(cl(th)*13+.5)].copy()
    if di<1:im=dim(im,di)
    for i in range(26):
        a,b,e,f=RN[(i*7+3)%150];x=int((a*W+t*9*(1+e))%W);y=int(b*510+5*math.sin(t+f*6))
        if not _m[y,x]:im[y,x:x+1+(i%4==0)]=(150,206,176)
    return im
# ================================================================ the lining, close up
BA=LN['base'];Q=Y_-BA[None];TN,TCc=LN['n'].copy(),LN['c'].copy();VP=[bez([(30,112),(20,215),(120,230),(110,322),(176,336),(236,322),(212,220),(286,240),(270,112)],70),bez([(120,112),(150,180),(196,170),(188,112)],30),bez([(-10,170),(40,190),(30,260),(-10,280)],30)]
VW_=[5.2,3.4,3.6];VD=[]
for p,w in zip(VP,VW_):
    d,T=polyd(X_,Y_,p);w2=w*(1+.13*np.sin(T*46)+.08*np.sin(T*23+1));VD.append((d,T))
    for m in(TN,TCc):
        k=(d<w2+2.4)&(Q>-20);m[k]=(60,6,26);k=(d<w2+1.4)&(Q>-20);m[k]=(255,196,160);k=(d<w2)&(Q>-20);m[k]=ramp(np.clip(.66-.07*d,0,.99),hx('5a0814 8c1220 bc2030 de4040'),.8)[k]
HT,HK_=30.,214.;_xx=np.arange(W);BR=(172,float(np.interp(172,_xx,BA))+HK_)
def surf(h,t):k=ss(h,40,150);return BA+h*(1+k*(.05*np.sin(_xx/23+1)+.03*np.sin(_xx/9.)))+(1.0+1.6*k)*np.sin(_xx/17+t*1.5)*.6
COL=(X_/5.2);CID=np.floor(COL);CFR=COL-CID;JT=(np.sin(CID*12.9)*43758.5)%1
PATd=np.hypot((X_-196)/62,(Y_-262)/78)+.10*LN['n2'];PATg=PATd.copy()
for i in np.unique(LN['I']):            # a whole gland changes at once
    k=(LN['I']==i)&(LN['F']<1.05);
    if k.any():PATg[k]=PATd[k].mean()
LOW=LN['lum'].copy();_ly=394+5*np.sin(X_/31+2)+3*np.sin(X_/12);_ld=Y_-_ly;_lk=_ld>0;_src=TN[np.clip((BA[None]+HT-_ld).astype(int),0,H-1),(W-1-X_).astype(int)];LOW[_lk]=(_src[_lk]*np.array([.46,.40,.60])).astype(np.uint8)
_b1=(_ld>0)&(_ld<9);LOW[_b1]=(ramp(np.clip(.55-.3*np.clip(np.abs(CFR-.5)*2-.5,0,1),0,.99),hx('3c1034 5c1e44 7e3450 9c4c5c'),.7))[_b1];LOW[_lk&(_ld<1.3)]=(168,120,136)
def lin(t,h,pat=0.,nu=0.,cellsmv=True,low=True):
    ys=surf(h,t)[None];D=ys-Y_;im=(LOW if low else LN['lum']).copy();sf=int(66*(1-ss(h,60,150)))
    if low and sf:im[:H-sf]=LOW[sf:]
    k=D>0;im[k]=TN[k]
    if pat>0:z=k&(PATg<pat)&(Q>14);im[z]=TCc[z];e=z&(PATg>pat-.05)&(BMx<.6)&(pat<1.05);im[e]=(232,190,255)
    if cellsmv:
        for j,(p,w) in enumerate(zip(VP,VW_)):
            n=[20,8,7][j]
            for i in range(n):
                u=(t*.10*(1+.0*j)+i/n+.013*math.sin(i*5))%1;a=u*(len(p)-1);i0=min(int(a),len(p)-2);x,y=p[i0]+(p[i0+1]-p[i0])*(a-i0);y+=1.2*math.sin(i*3);x+=1.2*math.cos(i*4)
                if y<ys[0,int(cl(x,0,W-1))]-9 and y>BA[int(cl(x,0,W-1))]-16:r=3 if j==0 else 2;cv2.ellipse(im,(int(x),int(y)),(r+1,r),i*40,0,360,(84,6,20),-1);cv2.ellipse(im,(int(x),int(y)),(r,max(1,r-1)),i*40,0,360,(244,84,76),-1)
    # surface: one row of tall cells
    b=(D>0)&(D<11);v=np.clip(.62-.30*np.clip(np.abs(CFR-.5)*2-.5,0,1)-.018*D+.12*(CFR<.4),0,.99);pal=hx('8c2444 bc4458 e07468 f8a68a ffd6b6 fff2de');im[b]=ramp(v,pal,.7)[b];im[(D>0)&(D<1.3)]=(255,240,214);im[(D<=0)&(D>-1.6)]=(40,8,28);im[(D>=11)&(D<12.2)]=(96,16,46);im[b&((CFR<.12))]=(140,36,62)
    e=((CFR-.55)/.30)**2+((D-6.6-1.6*JT)/2.6)**2<1;im[b&e]=(84,26,96)
    if nu>0:k=(D>0)&(D<15)&(BMx<nu*.7);im[k]=np.clip(im[k]*.6+np.array([255,232,130])*.42,0,255).astype(np.uint8)
    # drifting specks below
    for i in range(20):a,b_,e_,f=RN[(i*3)%150];x=int((a*W+t*6*(1+e_))%W);y=int(330+b_*180+4*math.sin(t+f*6));y=min(H-1,y);im[y,x:x+2]=(118,84,140) if y>ys[0,x]+4 else im[y,x]
    return im
def bead(im,x,y,k=1,al=None):
    if 6<x<W-6 and 6<y<H-6:sp(im,PR['bead'][k],x,y,1,0,al)
def rain(im,t,h,n=34,g=1.):
    """gold beads leave the wall and sink into the lining"""
    ys=surf(h,t)
    for i in range(n):
        a,b,e,f=RN[(i*5+7)%150];u=(t*(.42+.25*b)+e)%1;x=a*W+9*math.sin(t*1.7+f*6);y=lp(20,float(ys[int(cl(x,0,W-1))])-8,u)
        if i<n*g:bead(im,x,y,1+(i%3==0))
def gauge(v,x_,q,t):
    """x_ 0..1 fill; the mark sits at .40"""
    x,w,h=12,246,44;y=int(lp(-60,24,q));
    if y<-46:return
    a=lambda s,e:slice(max(0,s),max(0,e));hot=x_>.40;col=(255,84,92) if hot else (60,214,180);v[a(y+3,y+h+3),x+3:x+w+3]=(6,6,10);v[a(y-1,y+h+1),x-1:x+w+1]=(8,8,14);v[a(y,y+h),x:x+w]=(12,26,32);v[a(y,y+2),x:x+w]=col
    if y<4:return
    txt(v,(x+8,y+22),'LINING',VT(32),(246,241,226),'lm');bx,bw=x+92,144;v[y+24:y+38,bx:bx+bw]=(34,48,56);f=int(bw*cl(x_));v[y+24:y+38,bx:bx+f]=col;v[y+24:y+27,bx:bx+f]=tuple(min(255,q_+60) for q_ in col);m=bx+int(bw*.40);v[y+6:y+41,m-1:m+3]=(8,8,14);v[y+6:y+41,m:m+2]=(255,226,120);txt(v,(m+6,y+13),'4 MM',VT(32),(255,226,120),'lm')
gx=lambda h:lp(.17,.95,(h-HT)/(HK_-HT))
# ================================================================ balance
BB=bgd('0c0714 1c1026 30193a 4a264c 683858 8a4e5c',8,(140,230,150))
def scale(t,a,b):
    q=ss(t,b-.05,b+.45)+.05*math.sin((t-b)*9)*math.exp(-max(0,t-b)*3)*(t>b);i=int(cl(q)*9+.5);s,pn=PR['bal'][i];im=BB.copy();sp(im,s,150,240,1.,0,None,8);n=0
    (xl,yl),(xr,yr)=[(x+0,y+60) for x,y in pn];spots=[(dx,dy) for dy,row in((0,(-30,-18,-6,6,18,30)),(-9,(-24,-12,0,12,24)),(-18,(-17,-5,7,18)),(-27,(-10,2,12)),(-35,(-3,6)))for dx in row]
    for j,(dx,dy) in enumerate(spots):
        t0=a+.05+j*.045;u=(t-t0)/.34
        if u<=0:continue
        y=lp(-20,yl-6+dy,min(1,u)**1.8);bead(im,xl+dx,y,2)
    # the other pan stays empty
    if t>b+.12:
        k=(((X_-xr)/50)**2+((Y_-yr+30)/34)**2);e=(np.abs(k-1)<.07)&(((np.arctan2(Y_-yr+30,X_-xr)*8/math.pi+t*2)%1)<.55);im[e]=(255,110,110)
    return im,(xl,yl),(xr,yr)
def fat(t,a):
    im=PR['fat'].copy();P=PR['fatP'];n=len(P)-1
    for i in range(22):
        u=(t*.35+i/22)%1*n;j=min(int(u),n-1);x,y=P[j]+(P[j+1]-P[j])*(u-j);o=8*math.sin(i*2.4);
        if i%2:cv2.ellipse(im,(int(x),int(y+o)),(6,4),i*30,0,360,(70,4,16),-1);cv2.ellipse(im,(int(x),int(y+o)),(5,3),i*30,0,360,(226,62,60),-1)
        elif t>a+.35:bead(im,x,y+o,2)
    for i,(cx,cy,R) in enumerate(PR['fatC']):
        for j in range(3):
            q=((t-a)*1.15+RN[i*3+j][0])%1;d=np.hypot(P[:,0]-cx,P[:,1]-cy);e=P[int(d.argmin())];k=ss(q,.25,1.);r=ss(q,0,.25);x,y=lp(cx+10*(j-1),e[0],k*min(1,60/max(60,d.min()))),lp(cy+6,e[1],k*min(1,60/max(60,d.min())));bead(im,x,y,3 if (r>.8 and k<.3) else 2 if r>.4 else 0,1-ss(k,.75,1))
    return im
# ================================================================ drops side by side
CLO=PR['cloth'];CLD=ramp(np.clip(PR['clv']*.72+.02,0,.99),hx('2a3a4a 40566a 5e788c 86a0b0 b0c4cc d2dfe0 ecf2ee fcfffa'),.7)
GX,GY=[72,148,224],[108,200,292]
def tag(im,x,y,col,q):
    if q>0:ring(im,x,y,int(35*q),col,3)
def nine(t,a,b,z):
    im=CLD.copy();i=0
    for gy in GY:
        for gx_ in GX:
            u=(t-a-.03*i)/.24;y=lp(-60,gy,min(1,max(0,u))**1.6)-(8*abs(math.sin((u-1)*7))*math.exp(-(u-1)*3) if u>1 else 0);k=((X_-gx_-9)/22)**2+((Y_-gy-36)/6)**2<1;im[k&(BMx<.75)]=(70,92,108)
            if u>0:sp(im,PR['dropM'],gx_,y)
            bad=(i==5);q=ss(t,b+.05*i,b+.05*i+.15)*(1-ss(t,z,z+.18));tag(im,gx_,gy+12,PUR if bad else (40,190,150),q);i+=1
    return im
def two(t,a,s):
    im=CLD.copy();q=ss(t,a+.42,a+.95);r=ss(t,a+.98,a+1.45);th=math.pi*(q+r);P=[(150-57*math.cos(th),232-24*math.sin(th)),(150+57*math.cos(th),232+24*math.sin(th))]
    for x,y in sorted(P,key=lambda p:p[1]):
        k=((X_-x-20)/40)**2+((Y_-y-88)/11)**2<1;im[k&(BMx<.75)]=(70,92,108);sp(im,PR['dropB'],x,y+1.5*math.sin(t*4))
    if t>s:
        for x,y in P:
            o=int(3*math.sin(t*8));[txt(im,(int(x)+dx,int(y)-112+o),'?',VT(96),(20,14,30),'mm') for dx in(-3,3,0)];txt(im,(int(x),int(y)-114+o),'?',VT(96),(255,226,120),'mm')
    return im,P
# ================================================================ burning calendar
BN=noise(170,150,9,3)*.13+noise(170,150,3,4)*.05;_by,_bx=np.mgrid[0:170,0:150]
def burnt(s,q,sd=0):
    f=np.hypot((_bx-(120 if sd else 26))/200,(_by-160)/210)+BN*(1 if not sd else -1);o=s.copy();k=f<q;o[k,3]=0;e=(f>=q)&(f<q+.05)&(s[...,3]>200);o[e,:3]=(255,214,96);e=(f>=q+.03)&(f<q+.09)&(s[...,3]>200);o[e,:3]=(232,96,28);e=(f>=q+.09)&(f<q+.17)&(s[...,3]>200)&(np.tile(B8+.5,(22,19))[:170,:150]<.7);o[e,:3]=(74,34,22);return o,f
WALLD=dim(cv2.resize(PR['wall'][60:330,130:286],(W,H),interpolation=0),.62)
def burn(t,a):
    im=WALLD.copy()
    for j,(x,y,d,sd,ro) in enumerate(((78,130,.0,0,-5),(222,128,.22,1,4),(78,318,.40,1,3),(222,320,.12,0,-4))):
        q=(t-a-d*.8+.02)*.62;s,f=burnt(PG,max(-.4,q),sd);sp(im,s,x,y,1.,ro,None,6)
        if q>0:
            for i in range(26):
                e=RN[(i*3+j*17)%150];u=(t*1.7+e[0])%1;k=np.nonzero(np.abs(f-q)<.05);
                if len(k[0])==0:break
                n=int(e[1]*(len(k[0])-1));fx,fy=x+k[1][n]-75,y+k[0][n]-85-34*u;R=int(7*(1-u)*(.5+e[2]))+1;cv2.circle(im,(int(fx+4*math.sin(t*9+i)),int(fy)),R,(236,84,24) if u>.45 else (255,170,50) if u>.2 else (255,240,170),-1)
    for i in range(24):a_,b_,e,f=RN[i+90];y=int((b_*H-t*90*(1+e))%H);x=int((a_*W+10*math.sin(t*3+f*6))%W);im[y:y+2,x:x+2]=(255,176,70)
    return im
# ================================================================ phone
_hm,_hi=HD['m'],HD['im'].copy();_g=_hi@np.array([.3,.59,.11])/255.;_sl=_hm&~HD['front']&(X_>228+.18*(Y_-250));_hi[_sl]=ramp(np.clip(_g*1.0,0,.99),hx('14241a 1e3828 2a4e36 3a6646 4e7e58 68966c 88b088 aecaa8'),.7)[_sl];_e=_hm&(np.abs(X_-228-.18*(Y_-250))<1.6)&~HD['front']&(X_>205);_hi[_e]=(12,26,16)
def phone(t,a):
    im=FBG.copy();im=dim(im,.8);j=2.*math.sin(t*46)*(t<a+.30);x0,y0,x1,y1=[int(q) for q in HD['box']];h=_hi.copy();z=h[y0+5:y1-4,x0+4:x1-4].copy();hh,ww=z.shape[:2];yy,xx=np.mgrid[0:hh,0:ww];z[:]=ramp(np.clip(.30+.45*yy/hh+.02*noise(hh,ww,3,2) if False else .30+.45*yy/hh,0,.99),hx('082420 0e3a32 165246 22705c 348c70'),.9)
    I=Image.fromarray(z);d=ImageDraw.Draw(I);d.fontmode='1';d.text((ww//2-12,40),'CLINIC',font=VT(32),fill=(246,241,226),anchor='mm');d.text((ww//2,74),'CALLING'+'.'*(int(t*4)%3+1),font=VT(32),fill=(150,230,196),anchor='mm');q=(t*1.6)%1
    for r_ in(0,.5):R=int(34+36*((q+r_)%1));d.ellipse((ww//2-R,150-R,ww//2+R,150+R),outline=(80,200,150),width=2)
    d.ellipse((ww//2-32,118,ww//2+32,182),fill=(230,240,226));d.ellipse((ww//2-29,121,ww//2+29,179),fill=(40,170,120));d.rectangle((ww//2-4,132,ww//2+4,168),fill=(255,255,250));d.rectangle((ww//2-18,146,ww//2+18,154),fill=(255,255,250));d.ellipse((ww//2-24,236,ww//2+24,284),fill=(214,48,60));d.rectangle((ww//2-13,256,ww//2+13,264),fill=(255,240,236));z=np.array(I)
    f=HD['front'][y0+5:y1-4,x0+4:x1-4];h[y0+5:y1-4,x0+4:x1-4][f]=z[f];up=ss(t,a-.05,a+.25);put(im,h,_hm,158+j,280+lp(170,0,up));return im
# ================================================================ scan and sample
def beamf(t,ph):
    im=womb(t,.95);A=np.degrees(np.arctan2(X_-150,Y_+36));R=np.hypot(X_-150,Y_+36);f=(np.abs(A)<34)&(R<330);sw=((t-ph)*1.1)%1;arc=np.abs(((R/330-sw)*4)%1-.5)*2;k=f&(BMx<.16+.40*np.clip(1-arc*3,0,1));im[k]=np.clip(im[k]*.5+np.array(CY_)*.55,0,255).astype(np.uint8);e=(np.abs(np.abs(A)-34)<.35)&(R<330);im[e]=CY_
    k=BODY&(DD<19)&(BMx<.25+.25*math.sin(t*9));im[k]=(220,255,255);return im
def tubef(t,a,th=.95,im=None):
    im=womb(t,th) if im is None else im;u=ss(t,a,a+.62);tip=lp(560,FUN[1]+26,u)+(4*math.sin((t-a)*16) if u>=1 else 0);s=PR['tube'];h=s.shape[0];x=int(OS[0]);w=s.shape[1]//2;y0=int(tip)
    for yy in range(max(0,y0),H):
        r=s[min(h-1,yy-y0)] if yy-y0<h else s[60+(yy-y0)%200];k=r[:,3]>0;im[yy,x-w:x+w][k]=r[k,:3]
    if u>=1:
        for i in range(12):
            q=((t-a)*1.6+i/12)%1;y=tip+14+q*220
            if y<H-8:cv2.ellipse(im,(x+(i%3)-1,int(y)),(3,4),0,0,360,(140,20,46),-1);cv2.ellipse(im,(x+(i%3)-1,int(y)),(2,3),0,0,360,(244,120,106),-1)
    return im,tip
def usscr(t,a,meas):
    im=PR['usK'].copy();sw=int((t*70)%44)-22;A=np.degrees(np.arctan2(X_-150,Y_-20));k=(np.abs(A-(-44+((t*70)%88)))<1.6)&(im.sum(-1)>30);im[k]=np.clip(im[k].astype(int)+40,0,255);r=np.random.default_rng(int(t*12));k=(r.random((H,W))<.05)&(im.sum(-1)>60);im[k]=np.clip(im[k].astype(int)+26,0,255);q=ss(t,meas,meas+.35);(x1,y1),(x0,y0)=PR['cal'];mx,my=(x0+x1)/2,(y0+y1)/2
    if q>0:
        A_=(lp(mx,x0,q),lp(my,y0,q));B_=(lp(mx,x1,q),lp(my,y1,q))
        for i in range(0,20,2):p=lambda k:(int(lp(A_[0],B_[0],k)),int(lp(A_[1],B_[1],k)));cv2.line(im,p(i/20),p((i+1)/20),(255,226,90),2)
        for x,y in(A_,B_):
            for w,col in((5,(20,16,8)),(2,(255,226,90))):cv2.line(im,(int(x)-8,int(y)),(int(x)+8,int(y)),col,w);cv2.line(im,(int(x),int(y)-8),(int(x),int(y)+8),col,w)
    return im
_sc=np.zeros((H,W,3),np.uint8);_ys=np.clip((Y_-236)*.62+226,0,H-1).astype(int);_xs=np.clip((X_-150)*.62+196,0,W-1).astype(int)
def scope(t,a):
    im=bgs.copy();R=118;d=np.hypot(X_-150,Y_-222);dx=3*math.sin(t*.9);xs=np.clip(_xs+int(dx),0,W-1);k=d<R;o=ss(t,a+.05,a+.40);z=TN[_ys,xs];y=TCc[_ys,xs];p=PATg[_ys,xs]<2.*o;z=np.where(p[...,None],y,z)
    if o<.9:b=max(1,int(9*(1-o)));z=cv2.resize(z[::b,::b],(W,H),interpolation=0)
    im[d<R+13]=(14,16,24);im[(d<R+11)]=ramp(np.clip(.55-.0036*((X_-150)+(Y_-222)),0,.99),hx('1c2430 344252 566a7c 8ea2b0 ccd8dc'),.8)[d<R+11];im[d<R+2]=(8,8,14);im[k]=z[k];s=k&(d>R-9)&(BMx<(d-R+9)/9);im[s]=(im[s]*.35).astype(np.uint8);return im
bgs=bgd('06080e 0c121c 14202c 1e303e 2c4452',4,(150,220,130))
def splitv(t,a):
    """both tests, side by side"""
    L_=usscr(t,a,a-1);R_=scope(t,a-1);im=np.zeros((H,W,3),np.uint8);im[:]=(10,12,18);u=ss(t,a-.12,a+.12)
    A=L_[90:410,82:218];B=R_[90:410,82:218];dy=int(lp(-420,0,u));
    for x0,Z,s in((14,A,1),(150,B,-1)):
        y0=78+dy*s;ys0,ys1=max(0,y0),min(H,y0+320)
        if ys1>ys0:im[ys0:ys1,x0:x0+136]=Z[ys0-y0:ys1-y0]
    im[:,148:152]=(246,241,226);im[74:78,14:286]=(246,241,226);im[398:402,14:286]=(246,241,226);im[74:402,12:16]=(246,241,226);im[74:402,284:288]=(246,241,226)
    tick(im,80,296,ss(t,a+.18,a+.42),1.15);tick(im,216,296,ss(t,a+.42,a+.66),1.15);return im
def smear(t,a):
    im=womb(t,.55);q=ss(t,a,a+.35);s=PR['brush'][int(t*14)%8 if q>=1 else 0];y=lp(560,OS[1]-6,q);x=OS[0]+(6*math.sin(t*11) if q>=1 else 0);sp(im,s,x,y+150);return im
# ================================================================ the film
def hang(t,a):
    """the drop, about to fall again"""
    im=desk(t,0,PS1);z=DUR-t;y0=214
    q=ss(t,a,a+.8);y=lp(-70,y0,q)+2*math.sin(t*3.2)*(z>.5);glow(im,150,y+8,84+6*math.sin(t*4),(255,224,120),.75)
    f=ss(z,.17,0);sp(im,PR['dropB'],150,y,.74)
    for i in range(12):
        a_=i*math.pi/6+t*.5;r=66+7*math.sin(t*5+i);cv2.line(im,(int(150+r*math.cos(a_)),int(y+8+r*math.sin(a_))),(int(150+(r+13)*math.cos(a_)),int(y+8+(r+13)*math.sin(a_))),(255,240,170),2)
    return im
def frame(t):
    t=float(t)
    if t<c['ten']:
        dx,dy=shake(t-FALL,6);v,p=view(hook(t),*add(keys(t,[(0,(150,270,1.14)),(.3,(150,290,1.26)),(c['ten'],(150,318,1.60))]),dx,dy));LBt(v,t,.05,c['ten']-.03,'ONE DROP','OF BLOOD',None,RED,372)
    elif t<c['why']:
        a=c['ten'];v,p=view(back10(t,a+.05,c['why']-.45),*keys(t,[(a,(150,250,1.30)),(a+.35,(150,196,1.18)),(c['why'],(150,190,1.26))]));LBt(v,t,a+.04,c['why']-.03,'TEN YEARS AFTER','HER LAST PERIOD',None,GRN)
    elif t<c['sixty']:
        a=c['why'];b=c['book'];im=desk(t,35,PS1 if t>b else PS0);dx,dy=shake(t-b,8)
        if t<b and t>b-.14:cv2.rectangle(im,(60,int(lp(-40,92,(t-b+.14)/.14))),(240,int(lp(10,142,(t-b+.14)/.14))),(150,20,36),-1)
        v,p=view(im,*add(keys(t,[(a,(150,200,1.14)),(b,(150,170,1.36)),(c['sixty'],(150,166,1.46))]),dx,dy));LBt(v,t,a+.04,c['sixty']-.03,'WHY BOOK A SCAN','TODAY?',None,RED)
    elif t<c['hurt']:
        a=c['sixty'];v,p=view(face(t,gaze=(.12*math.sin(t*1.7),-.02),smile=.4),*keys(t,[(a,(150,236,1.12)),(c['hurt'],(150,226,1.30))]));LBt(v,t,a+.03,c['hurt']-.03,"SHE'S 60",'',None,GRN)
    elif t<c['womb']:
        a=c['hurt'];b=c['stop'];f=ss(t,b+.05,b+.75);v,p=view(table(t,f,0),*keys(t,[(a,(152,250,1.11)),(b,(152,254,1.13)),(c['womb'],(152,276,1.28))]));LBt(v,t,a+.04,b-.03,"IT DIDN'T HURT",'',None,GRN,250);LBt(v,t,b,c['womb']-.03,'IT STOPPED','BY ITSELF',None,GRN,250)
    elif t<c['after']:
        a=c['womb'];v,p=view(womb(t),*keys(t,[(a,(150,268,1.10)),(a+.5,(150,256,1.26)),(c['after'],(150,196,2.7))]));LBt(v,t,a+.04,c['after']-.05,'INSIDE THE WOMB','',None,GOLD)
    elif t<c['but']:
        a=c['after'];b=c['thin'];im=lin(t,HT);y=float(BA[150]+16);v,p=view(im,*keys(t,[(a,(150,150,2.0)),(b,(150,206,1.42)),(c['but'],(146,216,1.30))]));gauge(v,gx(HT),ss(t,a+.05,a+.2),t);LBt(v,t,a+.05,b-.03,'AFTER MENOPAUSE','',None,GRN);LBt(v,t,b,c['but']-.03,'THIN AND QUIET','',p(150,y+10),GRN)
    elif t<c['est']:
        a=c['but'];b=c['grow'];h=HT+6*ss(t,c['some'],b)+16*ss(t,b,b+.3)+1.5*math.sin(t*16)*ss(t,c['some'],b);im=lin(t,h,nu=ss(t,c['some'],b)*(.6+.4*math.sin(t*10)));glow(im,150,60,150,(255,206,90),.55*ss(t,a,b));rain(im,t,h,34,ss(t,a+.2,b));v,p=view(im,*keys(t,[(a,(146,216,1.30)),(c['est'],(150,180,1.62))]));gauge(v,gx(h),1,t);LBt(v,t,a+.04,c['some']-.03,'BUT SOMETIMES','',None,GOLD);LBt(v,t,c['some'],c['est']-.03,'SOMETHING MAKES','IT GROW',None,GOLD)
    elif t<c['fat']:
        a=c['est'];b=c['bal'];im,pl,pr=scale(t,a,b);v,p=view(im,*keys(t,[(a,(118,236,1.40)),(b,(140,246,1.16)),(c['fat'],(158,250,1.18))]));LBt(v,t,a+.03,b-.03,'ESTROGEN','',None,GOLD,376);LBt(v,t,b,c['fat']-.03,'WITH NOTHING','TO BALANCE IT',None,RED,376)
    elif t<c['layer']:
        a=c['fat'];v,p=view(fat(t,a),*keys(t,[(a,(150,250,1.6)),(c['layer'],(150,276,1.18))]));LBt(v,t,a+.03,c['layer']-.03,'BODY FAT','MAKES SOME',None,GOLD,40)
    elif t<c['crowd']:
        a=c['layer'];e=c['crowd']-.30;u=(t-a)/(e-a)*6;n=math.floor(u);k=cl((n+ss(u-n,.05,.6))/6);h=lp(52,HK_,k);im=lin(t,h,nu=.9*(1-ss(u-n,.4,1)) if u<6 else 0);rain(im,t,h,22,1);v,p=view(im,*keys(t,[(a,(150,190,1.60)),(c['crowd'],(150,266,1.12))]));gauge(v,gx(h),1,t);LBt(v,t,a+.04,c['lay2']-.03,'THE LINING','THICKENS',None,RED,376);LBt(v,t,c['lay2'],c['crowd']-.03,'LAYER ON LAYER','',None,RED,390)
    elif t<c['ves']:
        a=c['crowd'];b=c['cells'];pt=1.05*ss(t,b,c['ves']-.1)+.12*ss(t,b-.05,b+.05);im=lin(t,HK_,pt);v,p=view(im,*keys(t,[(a,(150,262,1.14)),(b,(186,250,1.86)),(c['ves'],(190,254,1.60))]));gauge(v,gx(HK_),1-ss(t,a,a+.2),t);LBt(v,t,a+.04,b-.03,'A CROWDED LINING','',None,GOLD);LBt(v,t,b,c['ves']-.03,'CELLS CAN START','TO CHANGE',None,PUR)
    elif t<c['most']:
        a=c['ves'];b=c['brk'];d=c['drop'];im=lin(t,HK_,1.12,low=False);x,ye=BR[0],float(surf(HK_,t)[BR[0]]);yv=float(VP[0][np.abs(VP[0][:,0]-x).argmin()][1]);yv=min(yv,ye-12)
        q=t-b;z=t-d
        if t<b:
            if t>c['frag']:r=((t-c['frag'])*2)%1;ring(im,x,yv,12+20*r,(255,226,120),2)
        else:
            w=int(lp(1,9,ss(q,0,.25)));k=(np.abs(X_-x-2*np.sin(Y_*.4))<w)&(Y_>yv-2)&(Y_<ye+1);im[k]=ramp(np.clip(.7-.06*np.abs(X_-x),0,.99),hx('5a0814 8c1220 bc2030 e24444'),.8)[k];e=(np.abs(np.abs(X_-x-2*np.sin(Y_*.4))-w-.8)<.9)&(Y_>yv+4)&(Y_<ye);im[e]=(255,190,150)
            for i in range(9):
                u=((q*1.7)+i/9)%1
                if q>.1+u*.3:y_=lp(yv,ye+2,u);cv2.circle(im,(int(x+(i%3-1)*3),int(y_)),3,(84,6,20),-1);cv2.circle(im,(int(x+(i%3-1)*3),int(y_)),2,(250,96,84),-1)
            g=ss(q,.12,max(.2,d-b+.10));f=max(0,z-.22)
            if f<=0:s=PR['hang'][int(cl(ss(z,-.15,.2))*5)];sc=.16+.34*g;sp(im,s,x,ye+90*sc*.66,sc)
            else:
                sp(im,PR['dropB'],x,ye+42+900*f*f,.5);sp(im,PR['dropR'],x,ye+5,.7)
        dx,dy=shake(q,6);v,p=view(im,*add(keys(t,[(a,(150,262,1.5)),(c['frag'],(168,316,2.35)),(b+.3,(172,332,2.35)),(d,(172,352,1.95)),(c['most'],(166,356,1.36))]),dx,dy));v=redge(v,t) if b<t<b+.5 else v;LBt(v,t,a+.04,b-.03,'NEW VESSELS','ARE FRAGILE',None,GOLD,40);LBt(v,t,b,d-.03,'ONE BREAKS','',None,RED,40);LBt(v,t,d,c['most']-.03,'ONE DROP','',None,RED,40)
    elif t<c['out']:
        a=c['most'];b=c['harm'];im=nine(t,a-.24,b-.45,99);v,p=view(im,*keys(t,[(a,(148,240,1.14)),(c['out'],(148,232,1.11))]));LBt(v,t,a+.04,b-.12,'MOST OF THE TIME','',None,GRN,384);LBt(v,t,b-.08,c['out']-.03,'USUALLY HARMLESS','',None,GRN,384)
    elif t<c['wait']:
        a=c['out'];s=c['same']
        if t<a+.42:im=nine(t,a-5,a-5,a+.08);v,p=view(im,*keys(t,[(a,(148,232,1.11)),(a+.42,(186,214,1.95))]))
        else:im,P=two(t,a,s);v,p=view(im,*keys(t,[(a+.42,(150,226,1.20)),(c['wait'],(150,226,1.11))]));v=cuts(v,t,C,[a+.42])
        LBt(v,t,a+.04,s-.03,'BUT FROM OUTSIDE','',None,GOLD,384);LBt(v,t,s,c['wait']-.03,'THEY LOOK','EXACTLY THE SAME',None,RED,376)
    elif t<c['time']:
        a=c['wait'];im=burn(t,a);v,p=view(im,*keys(t,[(a,(150,232,1.12)),(c['time'],(150,240,1.22))]));k=card(v,t-a-.02,'SEE IF IT','HAPPENS AGAIN',176);cross(v,t-c['second']+.05,*k);LBt(v,t,a+.10,c['time']-.03,"DON'T WAIT","FOR A SECOND ONE",None,RED)
    elif t<c['scan']:
        a=c['time'];v,p=view(phone(t,a),*keys(t,[(a,(140,262,1.12)),(c['scan'],(134,250,1.24))]));LBt(v,t,a+.06,c['scan']-.03,'IT ONLY COSTS','HER TIME',None,GRN,384)
    elif t<c['both']:
        a=c['scan'];b=c['samp']
        if t<b:v,p=view(beamf(t,a),*keys(t,[(a,(150,240,1.12)),(b,(150,212,1.34))]))
        else:im,_=tubef(t,b-.05);v,p=view(im,*keys(t,[(b,(150,262,1.14)),(b+.6,(150,226,1.32)),(c['both'],(150,222,1.40))]));v=cuts(v,t,C,[b])
        LBt(v,t,a+.05,b-.03,'SCAN THE LINING','',None,CY_);LBt(v,t,b,c['both']-.03,'TAKE A SMALL','SAMPLE',None,GOLD,30)
    elif t<c['thick']:
        a=c['both'];v,p=view(splitv(t,a),*keys(t,[(a,(150,246,1.10)),(c['thick'],(150,246,1.115))]));LBt(v,t,a+.04,c['thick']-.03,'MOST WOMEN','NEED BOTH',None,GRN,384)
    elif t<c['only']:
        a=c['thick'];v,p=view(usscr(t,a,a+.35),*keys(t,[(a,(150,240,1.14)),(c['only'],(140,240,1.62))]));LBt(v,t,a+.04,c['only']-.03,'THE SCAN SHOWS','HOW THICK IT IS',None,CY_)
    elif t<c['smear']:
        a=c['only'];v,p=view(scope(t,a),*keys(t,[(a,(150,232,1.12)),(c['smear'],(150,226,1.26))]));LBt(v,t,a+.04,c['smear']-.03,'ONLY THE SAMPLE','SHOWS WHAT IT IS',None,PUR,376)
    elif t<c['end']:
        a=c['smear'];b=c['neck'];im=smear(t,a)
        if c['count']<t<b+.35:
            q=ss(t,c['count'],c['count']+.15);e=(np.abs(((X_-150)/66)**2+((Y_-190)/80)**2-1)<.05)&(((np.arctan2(Y_-190,X_-150)*9/math.pi+t*1.2)%1)<.58)&(BMx<q);im[e]=(255,96,104)
            if t<b+.2 or int(t*3)%2==0 or True:o=int(2*math.sin(t*6));[txt(im,(150+dx,178+o),'?',VT(64),(20,8,24),'mm') for dx in(-3,3)];txt(im,(150,177+o),'?',VT(64),(255,226,120),'mm')
        if t>b:r=((t-b)*1.3)%1;ring(im,OS[0],OS[1]-22,40+10*r,(196,170,250),2)
        v,p=view(im,*keys(t,[(a,(150,300,1.20)),(c['count'],(150,268,1.12)),(b,(150,272,1.14)),(c['nk'],(150,318,1.42)),(c['end'],(150,316,1.46))]));LBt(v,t,a+.04,b-.03,'A NORMAL SMEAR',"DOESN'T COUNT",None,RED,30);LBt(v,t,b,c['end']-.03,'THAT TEST LOOKS','AT THE NECK',None,PUR,30)
    elif t<c['gift']:
        a=c['end'];b=c['early'];v,p=view(face(t,gaze=(.04,.0),smile=lp(.3,1.,ss(t,b-.2,b+.3))),*keys(t,[(a,(150,226,1.34)),(c['gift'],(150,238,1.12))]));LBt(v,t,a+.03,b-.03,'ONE DROP','',None,RED);LBt(v,t,b,c['gift']-.03,'CAUGHT EARLY','',None,GRN)
    else:
        a=c['gift'];im=hang(t,a-.25);v,p=view(im,*keys(t,[(a,(150,214,1.46)),(DUR-.35,(150,264,1.14)),(DUR,(150,270,1.14))]));LBt(v,t,a+.04,DUR-.16,'THAT DROP','IS A GIFT',None,GOLD)
    return cuts(v,t,C,['ten','why','sixty','hurt','womb','after','est','fat','layer','ves','most','wait','time','scan','both','thick','only','smear','end','gift'])
if __name__=='__main__':main('onedrop',frame,DUR,sys.argv)
