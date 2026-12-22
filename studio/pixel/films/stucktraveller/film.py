"""A ball of cells sticks in the tube. The test says yes, the womb says no, and somebody has to find the address."""
import sys;sys.path.insert(0,'/home/claude/px/vid/pe')
from kit import *
import kit
from facepe import paint,LP
AD='/home/claude/px/vid/stucktraveller/a/';_l=lambda n:pickle.load(open(AD+n+'.pkl','rb'))
AN=_l('anat');BA=_l('ball');BO=_l('body');CW=_l('cutw');FA=_l('face');GR=_l('grow');PR=_l('props');SE=_l('sec');TU=_l('tun');CE=_l('cells');PT=_l('point')['point']
C,DUR=cues('stucktraveller',dict(empty=('her womb',0,-.08),where=('so where',0,-.08),starts=('it starts',0,-.08),nar=('narrow',0,-.10),rolls=('then it rolls',0,-.08),this=('this one got',0,-.08),stuck=('stuck',0,.02),old=('sometimes an',0,-.08),inf=('old infection',0,0),scar=('scarred',0,-.05),often=('often there',0,-.08),settle=('so it settles',0,-.08),grows=('and it grows',0,-.06),nine=('a womb',0,-.10),cant=('a tube',0,-.08),thin=('the wall gets',0,-.08),bleed=('it starts',1,-.06),ache=('she feels',0,-.08),ifn=('and if nobody',0,-.03),tube2=('the tube can',0,-.05),tear=('can tear',0,.0),early=('too early',0,-.08),maybe=('maybe',0,-.05),but=('but nobody',0,-.08),until=('until you',0,-.08),could=('it could',0,-.05),stable=('if shes',0,.02),rep=('repeat the',0,-.06),fe=('48',0,-.05),again=('and scan',0,-.08),sud=('sudden pain',0,-.10),faint=('faint',0,-.05),back=('she comes',0,-.08),pale=('already pale',0,-.08),num=('dont wait',0,-.08),op=('she needs',0,-.10),half=('a positive',0,-.10),addr=('the other',0,-.08),adr=('address',0,-.05)),1.25)
c=C;LOOP=DUR-.40;BM=np.tile(B8+.5,(66,38))[:H,:W];_X,_Y=X_,Y_;MINT=(60,214,180);RN=np.random.default_rng(11).random((90,4))
def sp(im,s,x,y,al=1.):
    x,y=int(round(x)),int(round(y));h,w=s.shape[:2];x0,y0=x-w//2,y-h//2;a,b=max(0,-x0),max(0,-y0);e,d=min(w,im.shape[1]-x0),min(h,im.shape[0]-y0)
    if e<=a or d<=b or al<=0:return
    q=s[b:d,a:e];k=q[...,3]>0;T=im[y0+b:y0+d,x0+a:x0+e]
    if al<1:k=k&(BM[y0+b:y0+d,x0+a:x0+e]<al)
    T[k]=q[...,:3][k]
rsz=lambda s,k:cv2.resize(s,None,fx=k,fy=k,interpolation=0)
CS=CE['hisps'];CT=[rsz(s,.62) for s in CS];CU=[rsz(s,.42) for s in CS]
BG=bgd('040c16 08182a 0e2840 163a56 20506c',5,(150,240,130))
def motes(im,t,n=26,col=(90,150,184)):
    for i in range(n):a,b,e,f=RN[(i*7+3)%90];x=int((a*W+t*9*(1+e))%W);y=int(b*510+5*math.sin(t+f*6));im[y,x:x+1+(i%4==0)]=col
# ---------------------------------------------------------------- the pelvis from the front
_AC={}
def an(vw,g=0.,k=.62,t=0.):
    n=len(AN[vw])-1;i=int(round(cl(g)*n));q=(vw,i,k)
    if q not in _AC:
        im=BG.copy();b=AN[vw+'_b'];im[b['m']]=(b['im'][b['m']]*k).astype(np.uint8);d=AN[vw][i];s=np.roll(np.roll(d['m'],7,0),5,1)&~d['m'];im[s]=(im[s]*.5).astype(np.uint8);im[d['m']]=d['im'][d['m']];_AC[q]=im
    im=_AC[q].copy();motes(im,t);return im
def glow(im,x,y,r,col=(255,214,110),a=.9):
    x0,x1,y0,y1=max(0,int(x-r)),min(W,int(x+r)),max(0,int(y-r)),min(H,int(y+r))
    if x1<=x0 or y1<=y0:return
    s=(slice(y0,y1),slice(x0,x1));d=np.hypot(_X[s]-x,_Y[s]-y)/r;k=BM[s]<np.clip(1-d,0,1)**1.4*a;R=im[s];R[k]=(R[k]*.45+np.array(col)*.55).astype(np.uint8)
def ring(im,x,y,r,col,th=2):
    if r>0:cv2.circle(im,(int(x),int(y)),int(r),(10,12,24),th+2);cv2.circle(im,(int(x),int(y)),int(r),col,th)
def trav(im,t,x,y,sz='sml',sc=1.,rot=None,g=1.):
    s=BA[sz][int((t*9 if rot is None else rot))%12];r=s.shape[0]*.5*sc
    if g:glow(im,x,y,r*(2.1+.25*math.sin(t*7)),a=.75*g)
    put(im,s[...,:3],s[...,3]>0,x,y,sc)
tp=lambda vw,u:AN[vw][0]['tp'][int(cl(u)*129)]
# ---------------------------------------------------------------- opened womb and tube
_b=AN['med_b'];_A=np.float32([[1.375,0,150-1.375*150-(3.75-2.2)*27.5],[0,1.375,260-1.375*260+(7.4-7.3)*27.5]]);_bi=cv2.warpAffine(_b['im'],_A,(W,H),flags=0);_bm=cv2.warpAffine(_b['m'].astype(np.uint8),_A,(W,H),flags=0)>0
CUTI=BG.copy();CUTI[_bm]=(_bi[_bm]*.42).astype(np.uint8);_m=CW['im'][...,3]>0;_s=np.roll(np.roll(_m,7,0),5,1)&~_m;CUTI[_s]=(CUTI[_s]*.45).astype(np.uint8);CUTI[_m]=CW['im'][_m][:,:3]
_P=np.concatenate([CW['tube'][::-1],[(78,216),(66,222),(60,236)]]);_L=np.r_[0,np.cumsum(np.hypot(*np.diff(_P,axis=0).T))];_L/=_L[-1]
road=lambda u:(float(np.interp(u,_L,_P[:,0])),float(np.interp(u,_L,_P[:,1])))
# ---------------------------------------------------------------- inside the tube, side view
HW=66;TH=48;WOB=(7*np.sin(_Y/83.)+3*np.sin(_Y/37.+1));CXL=150+WOB;_DX=_X-CXL;BY=226;BX=float(CXL[BY,0])
def prof(R):
    y=np.arange(H);p=np.sqrt(np.clip(R*R-(y-BY)**2,0,None))+5-HW;p=np.clip(p,0,None);
    return cv2.GaussianBlur(p.astype(np.float32).reshape(-1,1),(1,41),1,sigmaY=11).ravel() if R>50 else np.zeros(H,np.float32)
INFL=np.clip(1-np.hypot((_X-BX)/120,(_Y-285)/95),0,1)
def tubev(t,scar=1.,R=0.,inf=0.,cil=1.):
    if scar>=1:im=SE['scar']
    elif scar<=0:im=SE['ok']
    else:im=SE['ok'].copy();k=BM<scar;im[k]=SE['scar'][k]
    p=prof(R);pk=p[:,None]
    if p.max()>.5:
        inn=HW+pk;T=np.maximum(8,TH-.95*pk);a=np.abs(_DX);u=(a-inn)/T;src=np.where(a<inn,a*HW/inn,np.where(u<1,HW+u*TH,HW+TH+(a-inn-T)));im=cv2.remap(im,(CXL+np.sign(_DX)*src).astype(np.float32),_Y.astype(np.float32),cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE)
    else:im=im.copy()
    if inf>0:
        k=(BM<INFL*1.5*inf)&(np.abs(_DX)<HW+TH);im[k]=np.clip(im[k]*np.array([1.10,.50,.42])+np.array([34,0,0]),0,255).astype(np.uint8)
    if cil:
        Q=SE['csc'] if scar>.5 else SE['cok'];x,y=Q[:,0],Q[:,1];yi=y.astype(int);x=CXL[yi,0]+(x-CXL[yi,0])*(1+p[yi]/HW);w=np.sin(t*11-y*.10);a=.55*w+.35
        nx,ny=Q[:,2],Q[:,3];ex=nx*np.cos(a)-ny*np.sin(a)*np.sign(-nx+1e-6);ey=ny*np.cos(a)+np.abs(nx)*np.sin(a);L=6.
        for i in range(len(x)):
            if scar>.5 and abs(y[i]-285)<50:continue
            cv2.line(im,(int(x[i]),int(y[i])),(int(x[i]+ex[i]*L),int(y[i]+ey[i]*L)),(255,226,190) if i%3 else (255,250,226),1)
        for i in range(22):
            a_,b,e,f=RN[(i*5+1)%90];q=(t*.30*(1+e)+a_)%1;yy=q*H;xx=CXL[int(yy)%H,0]+(b-.5)*52+4*math.sin(t*2+f*6)
            if R<30 and (scar<.5 or yy<250):im[int(yy)%H,int(xx):int(xx)+2]=(255,206,196)
    return im
def roots(im,x,y,R,k,t):
    for i in range(17):
        a=i/17*2*math.pi+.2;L=k*(9+13*RN[i][0]);p=[(x+math.cos(a+.05*math.sin(j*1.3+i))*(R-3+L*j/6),y+math.sin(a+.05*math.sin(j*1.3+i))*(R-3+L*j/6)) for j in range(7)];p=[np.array(p,np.int32)];cv2.polylines(im,p,False,(60,10,30),5);cv2.polylines(im,p,False,(236,140,120),3);cv2.polylines(im,p,False,(255,214,180),1)
def grown(im,t,R):
    if R<44:trav(im,t,BX,BY,'big',R/38,rot=2+.4*math.sin(t*2),g=.6)
    else:
        s=BA['grow'][int(t*5)%8];glow(im,BX,BY,R*1.25,(255,190,110),.55);put(im,s[...,:3],s[...,3]>0,BX,BY,R/76*(1+.012*math.sin(t*6)))
def seep(im,t,q,R):
    """clean bleeding from the thin wall: single cells and small streaks, to both sides"""
    x0=BX+R+10
    for i in range(int(6+34*cl(q*1.6))):
        a,b,e,f=RN[(i*3+5)%90];u=(t*(.55+.35*b)+a)%1;y0=BY+(e-.5)*74;x=x0+44*u**.7*(.5+f);y=y0+150*u*u+12*u*(b-.5);sp(im,(CT if i%3 else CS)[int(t*8+f*12)%12],x,y,1 if u<.8 else (1-u)*5)
    for i in range(int(18*cl(q*1.4))):
        a,b,e,f=RN[(i*7+9)%90];u=(t*(.5+.3*b)+a)%1;y=BY+74+170*u;x=BX+(e-.5)*70;sp(im,CU[int(t*8+f*12)%12],x,y,1 if u<.8 else (1-u)*5)
    for i in range(4):
        y=int(BY-22+16*i);L=int(9*cl(q*2-i*.2));cv2.line(im,(int(x0-6),y),(int(x0-6+L),y+3),(70,4,18),4);cv2.line(im,(int(x0-6),y),(int(x0-6+L),y+3),(226,40,44),2)
# ---------------------------------------------------------------- people and rooms
def rm(n):return PR[n].copy()
def face(t,bg,eye=1.,worry=.6,gaze=(0,0),pale=0.,dx=0,dy=0,sc=1.,blink=True):
    if blink and (t*.42)%1>.955:eye=.1
    d=FA[0];a=paint(d['im'],d['P'],d['face'],eye,worry,gaze,1.,pale=pale);im=bg;put(im,a,d['m'],150+dx,260+dy+1.6*math.sin(t*2.1),sc);return im
def body(im,i,x,y,sc=1.,t=0):
    a,m,s=BO['st'][int(round(cl(i)*5))];s_=1+.004*math.sin(t*2.3);k=np.zeros((H,W),bool);put(im,a,m,x,y,sc*s_);return x+(s[0]-150)*sc,y+(s[1]-260)*sc
def scanim(t,sweep=True):
    im=PR['scan'][int(t*9)%6].copy();im[8:]=im[:-8]
    if sweep:
        a=-.80+1.6*((t*.62)%1);d=np.arctan2(_X-150,_Y-78);k=(d>a-.10)&(d<a)&(im.sum(-1)>30);im[k]=np.clip(im[k].astype(int)+np.array([10,60,60]),0,255)
    return im
def scanhud(v,t,s='TRANSVAGINAL SCAN'):txt(v,(16,28),s,SK,(120,220,230));txt(v,(VW-16,28),'PELVIS',SK,(120,220,230),'ra')
def dash(im,cx,cy,rx,ry,rot,t,col=(255,214,110)):
    for i in range(0,360,18):cv2.ellipse(im,(cx,cy),(rx,ry),rot,i+t*40,i+9+t*40,(20,16,10),4);cv2.ellipse(im,(cx,cy),(rx,ry),rot,i+t*40,i+9+t*40,col,2)
ST=PR['stick'].copy();_x0,_x1,_y0,_y1=PR['win'];cv2.rectangle(ST,(_x0,_y0),(_x1,_y1),(70,84,104,255),1)
def stickim(l1,l2,flash_=0.):
    s=ST.copy();
    for x,l in((_x0+22,l1),(_x0+48,l2)):
        if l>0:h=int(18*l);s[_y0+2:_y0+2+h,x:x+7]=(214,44,96,255);s[_y0+2:_y0+2+h,x+1:x+3]=(255,120,160,255)
    if flash_>0:k=s[_y0+1:_y1,_x0+1:_x1];k[...,:3]=np.clip(k[...,:3]*(1-.5*flash_)+255*.5*flash_,0,255)
    return s
_DESK=PR['desk'].copy()
def hook(t):
    im=_DESK.copy();s=scanim(t);z=cv2.resize(s[74:386,0:300],(240,234),interpolation=0);im[30:264,30:270]=z
    im[30:264:3,30:270]=(im[30:264:3,30:270]*.86).astype(np.uint8)
    f=.20
    if t<f:u=t/f;y=lp(120,372,u*u);r=lp(-58,-9,u);x=lp(196,150,u);h=1-u
    else:q=t-f;y=372-30*abs(math.sin(q*13))*math.exp(-q*8);r=-9+13*math.sin(q*13)*math.exp(-q*7);x=150;h=(372-y)/250
    st=stickim(ss(t,.30,.38),ss(t,.40,.50),max(0,1-abs(t-.46)/.10));sh=np.zeros((H,W,3),np.uint8);sm=put(sh,st[...,:3],st[...,3]>0,x+8+50*h,384+20*h,.84,r);sm&=_Y>322;im[sm]=(im[sm]*lp(.40,.75,cl(h))).astype(np.uint8)
    if t>.40:glow(im,170,366,90*ss(t,.40,.55),(255,150,190),.35)
    put(im,st[...,:3],st[...,3]>0,x-4,y,.84,r);return im
# ---------------------------------------------------------------- instruments
def gauge(v,t,w,wk,y=24):
    col=(70,230,170) if w>.62 else (255,186,70) if w>.33 else (255,74,88);x,W_,h=12,246,44;v[y+3:y+h+3,x+3:x+W_+3]=(6,6,10);v[y-1:y+h+1,x-1:x+W_+1]=(8,8,14);v[y:y+h,x:x+W_]=(12,26,32);v[y:y+2,x:x+W_]=col;txt(v,(x+8,y+7),'TUBE WALL',SK,(150,200,200));n=w*12
    for i in range(12):
        c_=col if i<n and not(w<.33 and int(t*8)%2 and i>=n-1) else (34,48,56);v[y+20:y+36,x+8+i*11:x+17+i*11]=c_
        if i<n:v[y+20:y+22,x+8+i*11:x+17+i*11]=tuple(min(255,q+50) for q in c_)
    v[y+6:y+h-5,x+150:x+151]=(50,70,80);txt(v,(x+160,y+7),'WEEK',SK,(150,200,200));txt(v,(x+W_-10,y+24),f'{int(wk)}',VT(48),(246,241,226),'rm')
def counter(v,t,s,n,y=26):
    w,h=112,44;x=VW-w-12;v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(8,8,14);v[y:y+h,x:x+w]=(12,26,32);v[y:y+2,x:x+w]=MINT;txt(v,(x+8,y+8),s,SK,(150,200,200));txt(v,(x+w-10,y+24),str(n),VT(48),(246,241,226),'rm')
def redge(v,t):return edge(v,(224,30,50)) if int(t*5)%2==0 else v
def arrow(im,x,y,sd,t,col=(255,226,110)):
    x=int(x+3*sd*math.sin(t*9));p=np.array([(0,-4),(12,-4),(12,-10),(23,0),(12,10),(12,4),(0,4)])*[sd,1]+[x,int(y)];cv2.fillPoly(im,[p.astype(np.int32)],col);cv2.polylines(im,[p.astype(np.int32)],True,(40,16,16),2)
def clock(im,x,y,r,a):
    for q,cc in((r+4,(14,16,28)),(r+2,(214,170,70)),(r-2,(110,70,20)),(r-4,(250,246,230))):cv2.circle(im,(x,y),q,cc,-1)
    for i in range(12):b=i*math.pi/6;cv2.line(im,(int(x+math.sin(b)*(r-7)),int(y-math.cos(b)*(r-7))),(int(x+math.sin(b)*(r-11)),int(y-math.cos(b)*(r-11))),(40,40,60),2)
    for b,L,w,cc in((a/12,.50,5,(30,30,48)),(a,.74,3,(30,30,48))):cv2.line(im,(x,y),(int(x+math.sin(b)*r*L),int(y-math.cos(b)*r*L)),cc,w)
    cv2.circle(im,(x,y),4,(214,44,60),-1)
def pin(im,x,y,sc=1.):p=PR['pin'];put(im,p[...,:3],p[...,3]>0,x,y-52*sc,sc)
def qmark(im,x,y,al=1.,col=(255,226,110)):txt(im,(int(x),int(y)),'?',VT(48),col,'mm',(20,14,30))
def dim(v,k):return (v*k).astype(np.uint8)
# ---------------------------------------------------------------- scenes that need a little more
def burst(im,t,x,y):
    q=t-c['tear']
    if q<0:return
    k=ss(q,0,.12);p=[(x-34,y-40),(x-22,y-22),(x-26,y-8),(x-8,y+2),(x-12,y+18),(x+8,y+28),(x+6,y+46)];n=len(p);L=[];R_=[]
    for i,(a,b) in enumerate(p):w=k*(3+15*math.sin(math.pi*i/(n-1)));L.append((a-w,b+w*.3));R_.append((a+w,b-w*.3))
    P=np.array(L+R_[::-1],np.int32);cv2.polylines(im,[P],True,(255,196,170),4);cv2.fillPoly(im,[P],(56,2,16));cv2.polylines(im,[P],True,(90,6,24),1)
    trav(im,t,x-4,y+4,'mid',.62*k,rot=3,g=.0)
    # a clean ribbon of cells running down behind the ovary, plus the first burst
    for i in range(46):
        a,b,e,f=RN[(i*3)%90];u=(q*1.05+a*1.0);
        if u<a*1.0+.02:continue
        z=(q*(.9+.5*b)-a*.35)
        if z<0:continue
        z=z%.95;px=x+(e-.5)*34+120*(b-.5)*z;py=y+16+18*(f-.5)+230*z*z+40*z;sp(im,(CS if i%3 else CE['hispm'])[int(t*8+f*12)%12],px,py)
    if q<.35:
        for i in range(26):a,b,e,f=RN[i+40];an_=a*6.28;r=20+260*q*(.5+b);sp(im,CT[int(f*12)],x+math.cos(an_)*r,y+math.sin(an_)*r,1-q/.35)
def radar(im,t,x,y):
    a=(t*3.2)%(2*math.pi);d=np.hypot(_X-x,_Y-y);an_=(np.arctan2(_Y-y,_X-x)-a)%(2*math.pi);k=(d<150)&(an_>5.4)&(BM<(an_-5.4)*.62);im[k]=np.clip(im[k]*.6+np.array([40,190,170])*.5,0,255).astype(np.uint8)
    for r in(50,100,149):cv2.circle(im,(int(x),int(y)),r,(50,150,150),1)
    cv2.line(im,(int(x),int(y)),(int(x+149*math.cos(a)),int(y+149*math.sin(a))),(150,255,230),2)
def tubes(t):
    im=rm('ward');a=c['stable'];im[330:]=(im[330:]*.4).astype(np.uint8);x0=78;x1=222
    im[392:408,14:286]=(150,164,186);im[392:395,14:286]=(226,234,242);im[408:412,14:286]=(20,26,44);im[340:352,14:286]=(150,164,186);im[340:343,14:286]=(226,234,242);im[352:355,14:286]=(20,26,44)
    f1=ss(t,a+.05,a+.65);f2=ss(t,c['fe']+.12,c['fe']+.50)
    for x,f,on in((x0,f1,1),(x1,f2,ss(t,c['rep'],c['rep']+.2))):
        s=PR['tube'][int(round(f*7*.86))];put(im,s[...,:3],s[...,3]>0,x,lp(-160,268,ss(t,a-.2,a+.05) if x==x0 else on),1.18)
    for x in(x0,x1):cv2.rectangle(im,(x-30,392),(x+30,400),(196,206,222),-1);im[400:404,x-30:x+30]=(90,104,130)
    q=ss(t,c['rep']-.05,c['fe']+.35)
    if t>c['rep']-.2:clock(im,150,220,34,q*4*2*math.pi);txt(im,(150,276),f'{int(q*48)} H',VT(48),(255,240,190),'mm',(16,20,40));arrow(im,128,306,1,t,MINT)
    return im
def sheetim(t):
    """written advice, held up beside her"""
    s=np.zeros((176,196,4),np.uint8);s[4:,4:]=(20,30,44,255);s[:172,:192]=(28,34,50,255);s[2:170,2:190]=(250,247,236,255);s[2:30,2:190]=(22,130,124,255);I=Image.fromarray(s[...,:3].copy());d=ImageDraw.Draw(I);d.fontmode='1';d.text((96,16),'COME BACK IF',font=VT(32),fill=(250,255,250),anchor='mm')
    for y,l,k in((62,'SUDDEN PAIN',c['sud']+.05),(102,'A FAINT',c['faint'])):
        on=t>k;d.rectangle((10,y-9,27,y+8),outline=(40,50,70),width=2)
        d.text((34,y),l,font=VT(32),fill=(200,30,50) if on else (90,96,112),anchor='lm')
        if on:d.line((12,y-1,18,y+6),fill=(214,34,52),width=4);d.line((18,y+6,30,y-13),fill=(214,34,52),width=4)
    for i in range(2):d.rectangle((12,130+i*14,12+(140,104)[i],133+i*14),fill=(180,184,190))
    s[...,:3]=np.array(I);return s
def advice(t):
    im=rm('ward');q=ss(t,c['sud']-.1,c['sud']+.18);face(t,im,.80,.12,(.10,-.20),0,-34,-44,.74);k=np.abs(im[406].astype(int)-PR['ward'][406]).sum(-1)>0;k[196:]=False;im[406:][:,k]=im[404][k];s=sheetim(t);put(im,s[...,:3],s[...,3]>0,lp(420,186,q),352+2*math.sin(t*2),.92,-4+1.2*math.sin(t*1.7));return im
def doors(im,k,cx=150,y0=92):
    """two leaves swinging away; k 0 shut .. 1 open"""
    l=PR['leaf'];h=300;w=104;ww=max(8,int(w*(1-.80*k)));a=cv2.resize(l,(ww,h),interpolation=0);x0,x1=cx-w,cx+w;im[y0-10:y0+h,x0-10:x1+10]=(150,166,178);im[y0-10:y0-7,x0-10:x1+10]=(226,236,242);g=np.zeros((h,2*w,3),np.uint8);yy,xx=np.mgrid[0:h,0:2*w].astype(float);g=ramp(np.clip(.30+.75*np.exp(-(((xx-w)/70)**2+((yy-60)/90)**2)),0,.99),hx('0c2a34 14505a 249088 6cccb4 c8f8dc fffff0'),.9);im[y0:y0+h,x0:x1]=g
    la=PR['lamp'];R=im[y0:y0+h,x0:x1];z=np.zeros((h,2*w,3),np.uint8);kk=cv2.resize(la,None,fx=.7,fy=.7,interpolation=0);yy0=10;xx0=w-kk.shape[1]//2;m=kk[...,3]>0;R[yy0:yy0+kk.shape[0],xx0:xx0+kk.shape[1]][m]=kk[...,:3][m]
    im[y0:y0+h,x0:x0+ww]=(a*(1-.35*k)).astype(np.uint8);im[y0:y0+h,x1-ww:x1]=(a[:,::-1]*(1-.35*k)).astype(np.uint8)
    im[y0-46:y0-16,cx-66:cx+66]=(12,18,30);im[y0-44:y0-18,cx-64:cx+64]=(196,36,48);txt(im,(cx,y0-31),'THEATRE',VT(32),(255,244,230),'mm')
def _lie():
    l,m=BO['lie'];z=l.copy();m=m.copy();xs=np.arange(300);top=np.array([np.argmax(m[:,x]) if m[:,x].any() else 200 for x in xs],float);T=cv2.GaussianBlur(top.reshape(1,-1).astype(np.float32),(31,1),6).ravel()-4;yy,xx=np.mgrid[0:300,0:300].astype(float);hem=186+3*np.sin(xs/9.)+2*np.sin(xs/4.1);bl=(xx>84+3*np.sin(yy/9))&(xx<292)&(yy>T[None])&(yy<hem[None]);n=noise(300,300,6,4)
    d=yy-T[None];v=.78-.0085*d+.09*np.sin(xx/8.+d*.06+n*1.2)+.05*np.sin(xx/3.4+n)*(d>25)+.02*n;q=ramp(np.clip(v,0,.99),hx('102a40 1c4460 2e6684 4a8caa 74b2c8 a6d6e0 dcf4f4'),.8);z[bl]=q[bl];m|=bl;e=bl&~(cv2.erode(bl.astype(np.uint8),np.ones((3,3)))>0);z[e]=(10,20,36);k=bl&(np.abs(xx-90-3*np.sin(yy/9))<4);z[k&~e]=(226,240,244);return z,m
LIE=_lie()
def trolley(t):
    a=c['op'];q=t-a;im=rm('corr');k=ss(q,.30,.62);x=lp(20,196,ss(q,-.1,1.15));doors(im,k,186,110)
    b=1.2*math.sin(t*34);tr=PR['trol'];y=362+b;put(im,tr[...,:3],tr[...,3]>0,x,y,.86);put(im,LIE[0],LIE[1],x+2,y-52,.86)
    for i in range(7):yy_=int(110+i*30);xx_=int((RN[i][0]*W-t*640)%W);im[yy_,max(0,xx_-26):xx_]=(150,196,204)
    return im
def slip(t):
    """the lab slip that is still waiting"""
    s=np.zeros((150,190,4),np.uint8);s[:]=(24,30,46,255);s[2:148,2:188]=(246,244,234,255);s[2:26,2:188]=(96,70,160,255);I=Image.fromarray(s[...,:3].copy());d=ImageDraw.Draw(I);d.fontmode='1';d.text((95,14),'LAB',font=VT(32),fill=(255,255,255),anchor='mm');d.text((14,56),'HORMONE',font=VT(32),fill=(40,44,62),anchor='lm');d.rectangle((14,78,176,128),fill=(222,220,212),outline=(120,124,140))
    d.text((95,103),'WAITING'+'.'*(int(t*5)%4),font=VT(32),fill=(150,60,70),anchor='mm');s[...,:3]=np.array(I);return s
_v=np.rot90(stickim(1,1));_v=cv2.resize(_v,None,fx=1.2,fy=1.2,interpolation=0);_mid=_v.shape[0]//2+6
def halfsc(t):
    a=c['half'];q=t-a;im=BG.copy();motes(im,t);k=ss(q,.70,.95);d=int(11*k);oy=int(lp(-70,0,ss(q,0,.22)));U=_v.copy();U[_mid:]=0;D=_v.copy();D[:_mid]=0;y=206+oy
    glow(im,150,140+oy,104+6*math.sin(t*6),(255,130,180),.5);put(im,U[...,:3],U[...,3]>0,150,y-d)
    if k<1:put(im,D[...,:3],D[...,3]>0,150,y+d,1.,0,1-k)
    if k>0:
        u=np.zeros((H,W,3),np.uint8);mm=put(u,D[...,:3],D[...,3]>0,150,y+d);im[mm&(BM<.35)]=(20,60,84);e=mm&~(cv2.erode(mm.astype(np.uint8),np.ones((5,5)),borderValue=1)>0);e&=((_X+_Y+int(t*20))//6%2==0);im[e]=(255,226,110)
        if k>.5:qmark(im,150,274+3*math.sin(t*6))
    return im
def finalsc(t):
    a=c['addr'];q=t-a;b=c['adr'];g=1.;im=an('med',g,.62,t);wx,wy=113,250;sx,sy=AN['med'][-1]['site'];h=ss(q,.42,.72)
    if t<b:x=lp(wx,sx,h)+(5*math.sin(q*42) if .18<q<.42 else 0);y=lp(wy-30,sy-46,h)-26*math.sin(math.pi*h)+3*math.sin(t*8);y=lp(-20,y,ss(q,-.08,.10))
    else:z=t-b;x=sx;y=lp(sy-46,sy-8,ss(z,0,.09))-8*abs(math.sin(z*12))*math.exp(-z*7)
    if t<b:
        yy=wy+4 if h<.5 else sy+6;xx=lp(wx,sx,h);k=(((_X-xx)/16)**2+((_Y-yy)/5)**2<1)&(BM<.6);im[k]=(im[k]*.4).astype(np.uint8)
        if q<.42:dash(im,113,238,30,38,0,t)
    else:
        z=t-b
        for i in range(3):r=((z*1.5+i/3)%1);ring(im,sx,sy,18+58*r,(255,226,110) if r<.6 else (190,140,60),2)
    pin(im,x,y,.92);return im
def frame(t):
    t=float(t)
    if t>=LOOP:
        q=t-LOOP;im=hook(0.);return cuts(view(im,150,lp(252,262,q/.4),1.12)[0],t,C,[LOOP])
    if t<c['where']:
        im=hook(t);dx,dy=shake(t-.20,7)
        if t>c['empty']:
            z=ss(t,c['empty']+.1,c['empty']+.35)
            if z>0:dash(im,144,144,int(92*lp(1.3,1,z)),int(42*lp(1.3,1,z)),17,t)
        v,p=view(im,*[a+b for a,b in zip(keys(t,[(0,(150,262,1.12)),(.5,(150,296,1.18)),(c['empty']-.05,(150,300,1.26)),(c['empty']+.28,(150,172,1.22)),(c['where'],(150,164,1.40))]),(dx,dy,0))])
        LB(v,t,.10,c['empty']-.03,'HER TEST','IS POSITIVE',None,GRN,24);LB(v,t,c['empty'],c['where']-.04,'HER WOMB','IS EMPTY',p(150,150),RED)
    elif t<c['starts']:
        a=c['where'];im=rm('ward');g=(.30*math.sin((t-a)*5),-.10) if t-a<.75 else (0,-.34);face(t,im,1.,.95,g,.10,0,0,1.,False);v,p=view(im,*keys(t,[(a,(142,196,1.22)),(c['starts'],(142,206,1.48))]));LB(v,t,a+.04,c['starts']-.04,'SO WHERE IS','THE PREGNANCY?',None,GOLD)
    elif t<c['nar']:
        a=c['starts'];x,y=tp('med',.80);im=an('med',0,.62,t);trav(im,t,x,y,'sml',.80);r=((t-a)*1.6)%1;ring(im,x,y,10+34*r,(255,226,110),2);v,p=view(im,*keys(t,[(a,(150,262,1.10)),(a+.25,(150,250,1.14)),(c['nar'],(236,236,2.1))]));LB(v,t,a+.05,c['nar']-.03,'IT STARTS','UP HERE',p(x,y),GOLD)
    elif t<c['rolls']:
        a=c['nar'];im=TU[int(t*17)%len(TU)].copy();x,y=172+8*math.sin(t*3),262+6*math.sin(t*4.1);trav(im,t,x,y,'big',lp(.74,.60,ss(t,a,c['rolls'])),rot=t*11)
        for i in range(12):b,e,f,g=RN[i+20];u=(t*.9+b)%1;r=8+190*u*u;an_=e*6.28;xx,yy=int(170+math.cos(an_)*r),int(260+math.sin(an_)*r);cv2.circle(im,(xx,yy),1+int(2*u),(255,226,214),-1) if 0<xx<W and 0<yy<H else 0
        v,p=view(im,*keys(t,[(a,(160,262,1.12)),(c['rolls'],(166,262,1.36))]));LB(v,t,a+.04,c['rolls']-.04,'IN A','NARROW TUBE',None,GOLD)
    elif t<c['this']:
        a=c['rolls'];u=ss(t,a-.25,c['this']-.42);im=CUTI.copy();motes(im,t);x,y=road(.12+.88*u)
        for i in range(1,8):
            xx,yy=road(max(.12,.12+.88*u-.035*i));im[int(yy)-1:int(yy)+1,int(xx)-1:int(xx)+1]=(255,214,110)
        trav(im,t,x,y,'sml',.78,rot=t*14);
        if u>.985:r=((t*1.8)%1);ring(im,x,y,8+30*r,(110,240,190),2)
        z=ss(t,c['this']-.55,c['this']-.1);v,p=view(im,lp(x,92,z),lp(y+20,240,z),lp(1.95,1.62,z));LB(v,t,a+.05,c['this']-.05,'IT ROLLS DOWN','INTO THE WOMB',None,GRN)
    elif t<c['old']:
        a=c['this'];b=c['stuck'];y=lp(20,BY,min(1,((t-a+.1)/(b-a+.1)))**1.15) if t<b else BY-13*abs(math.sin((t-b)*11))*math.exp(-(t-b)*6);im=tubev(t);x=float(CXL[int(y),0])+4*math.sin(y/19)*(t<b);trav(im,t,x,y,'mid',1.12,rot=(t*13 if t<b else b*13+1.2*math.sin((t-b)*18)*math.exp(-(t-b)*4)))
        dx,dy=shake(t-b,7);v,p=view(im,*[u+w for u,w in zip(keys(t,[(a,(150,150,1.30)),(b,(150,226,1.40)),(c['old'],(150,238,1.72))]),(dx,dy,0))])
        if t>b:v=redge(v,t)
        LB(v,t,a+.05,c['old']-.05,'THIS ONE','GOT STUCK',None,RED)
    elif t<c['often']:
        a=c['old'];s=c['scar'];im=tubev(t,scar=ss(t,s-.10,s+.38),inf=ss(t,a+.12,c['inf']+.30)*(1-.92*ss(t,s,s+.45)))
        if t<s+.1:
            for i in range(26):
                b,e,f,g=RN[(i*3+7)%90];k=ss(t,a+.1+.3*b,a+.35+.3*b)*(1-ss(t,s-.15,s+.1))
                if k>0:x,y=BX+(e-.5)*112+3*math.sin(t*5+g*6),285+(f-.5)*130+3*math.cos(t*4+g*7);cv2.circle(im,(int(x),int(y)),3,(12,50,34),-1);cv2.circle(im,(int(x),int(y)),2,(120,226,120),-1);im[int(y)-1,int(x)-1]=(230,255,220)
        v,p=view(im,*keys(t,[(a,(150,262,1.42)),(s,(148,276,1.62)),(c['often'],(148,276,1.92))]));LB(v,t,a+.05,s-.03,'AN OLD INFECTION','',None,GOLD);LB(v,t,s,c['often']-.05,'SCARRED','THE TUBE',None,RED)
    elif t<c['settle']:
        a=c['often'];im=rm('home');body(im,0,140,290,.98,t);
        for i in range(10):b,e,f,g=RN[i+50];x=int(178+(b*108+t*5)%108);y=int(66+e*190+4*math.sin(t+g*6));im[y,x]=(255,255,240)
        v,p=view(im,*keys(t,[(a,(150,230,1.12)),(c['settle'],(144,184,1.42))]));LB(v,t,a+.05,c['settle']-.05,'OFTEN, THERE WAS','NO WARNING',None,GOLD)
    elif t<c['nine']:
        a=c['settle'];b=c['grows'];R=lp(21,30,ss(t,a,b)) if t<b else lp(30,62,ss(t,b,c['nine']+.1));im=tubev(t,R=R);k=ss(t,a+.15,a+.75);roots(im,BX,BY,R,k*(1-ss(R,46,60)),t);grown(im,t,R) if R>24 else trav(im,t,BX,BY,'mid',R/19,rot=3)
        v,p=view(im,*keys(t,[(a,(150,232,2.0)),(b,(150,228,1.72)),(c['nine'],(150,232,1.34))]))
        LB(v,t,a+.05,b-.04,'IT SETTLES','WHERE IT IS',None,GOLD)
        if t>b-.05:gauge(v,t,lp(1,.80,ss(t,b,c['nine'])),4 if t<b+.45 else 5,int(lp(-60,24,ss(t,b-.05,b+.1))));LB(v,t,b,c['nine']-.04,'AND IT GROWS','',None,RED)
    elif t<c['cant']:
        a=c['nine'];u=ss(t,a+.15,c['cant']-.35);g=u*9;i=min(9,int(round(g)));im=BG.copy();motes(im,t);b=GR['b'];im[b['m']]=(b['im'][b['m']]*.62).astype(np.uint8);d=GR['g'][i];put(im,d['im'],d['m'],150,260,1+.006*math.sin(t*6));v,p=view(im,*keys(t,[(a,(150,318,1.75)),(c['cant'],(150,264,1.16))]));counter(v,t,'MONTH',max(1,min(9,int(u*9.2))));LB(v,t,a+.05,c['cant']-.05,'A WOMB CAN','STRETCH 9 MONTHS',None,GRN)
    elif t<c['thin']:
        a=c['cant'];g=lp(.15,.72,ss(t,a,c['thin']));sh=1.6*math.sin(t*70)*ss(t,a+.3,a+.5);im=an('close',g,.46,t);x,y=AN['close'][0]['site'];v,p=view(im,*[u+w for u,w in zip(keys(t,[(a,(150,250,1.14)),(c['thin'],(146,232,1.42))]),(sh,0,0))]);gauge(v,t,lp(.80,.55,ss(t,a,c['thin'])),6);LB(v,t,a+.04,c['thin']-.04,"A TUBE CAN'T",'',None,RED)
    elif t<c['ache']:
        a=c['thin'];b=c['bleed'];R=lp(66,97,ss(t,a-.1,b));im=tubev(t,R=R);q=t-b;grown(im,t,R)
        if t<b:
            for i in range(3):arrow(im,BX+R-34,BY-30+30*i,1,t+i*.2);arrow(im,BX-R+34,BY-30+30*i,-1,t+i*.2)
        else:seep(im,t,q,R)
        v,p=view(im,*keys(t,[(a,(168,232,1.30)),(b,(196,228,1.95)),(b+.3,(186,246,1.55)),(c['ache'],(184,250,1.42))]));gauge(v,t,lp(.55,.20,ss(t,a,b)) if t<b else .16,7);
        LB(v,t,a+.04,b-.03,'THE WALL','GETS THIN',p(BX+R+10,BY+14),RED);LB(v,t,b,c['ache']-.04,'IT STARTS','TO BLEED',None,RED)
        if t>b:v=redge(v,t)
    elif t<c['ifn']:
        a=c['ache'];i=ss(t,a+.02,a+.42);im=rm('home');im=dim(im,.72);x,y=body(im,i,150,236,.98,t);y-=4;r=((t-a)*2.2)%1;glow(im,x+4,y+4,46+10*math.sin(t*9),(255,40,40),.85*i);ring(im,x+4,y+4,16+44*r,(255,120,96),2) if i>.4 else 0;v,p=view(im,*keys(t,[(a,(150,262,1.11)),(c['ifn'],(160,288,1.16))]));LB(v,t,a+.04,c['ifn']-.03,'SHE FEELS','AN ACHE',None,RED,288)
    elif t<c['early']:
        a=c['ifn'];b=c['tear'];x,y=AN['close'][-1]['site'];g=1. if t>a+.3 else .85;im=an('close',g,.46,t);th=1+.035*max(0,math.sin((t-a)*15))*(t<b)
        if t<b and th>1.005:
            d=np.hypot(_X-x,_Y-y);f=1/(1+(th-1)*np.clip(1-(d/105)**2,0,1));im=cv2.remap(im,(x+(_X-x)*f).astype(np.float32),(y+(_Y-y)*f).astype(np.float32),cv2.INTER_NEAREST)
        burst(im,t,x,y);dx,dy=shake(t-b,13);v,p=view(im,*[u+w for u,w in zip(keys(t,[(a,(150,262,1.14)),(b,(144,226,1.62)),(b+.12,(146,240,1.30)),(c['early'],(148,250,1.22))]),(dx,dy,0))]);flash(v,t-b) if t>=b else 0;gauge(v,t,lp(.16,.08,ss(t,a,b)) if t<b else 0.,8);v=redge(v,t)
        LB(v,t,a+.05,c['tube2']-.03,'IF NOBODY','FINDS IT',None,RED);LB(v,t,c['tube2'],c['early']-.04,'THE TUBE','CAN TEAR',None,RED)
    elif t<c['until']:
        a=c['early'];b=c['but'];im=scanim(t);v,p=view(im,*keys(t,[(a,(150,236,1.12)),(b,(150,228,1.24)),(c['until'],(150,222,1.42))]));scanhud(v,t);z=card(v,t-a-.03,'TOO EARLY TO SEE','COME BACK LATER',246) if t>a+.03 else None
        if z:cross(v,t-b-.02,*z)
        LB(v,t,c['maybe'],b-.03,'MAYBE...','',None,GOLD);LB(v,t,b,c['until']-.05,'NOBODY KNOWS','THAT YET',None,RED)
    elif t<c['stable']:
        a=c['until'];b=c['could'];vw='wide' if t<b else 'med';im=an(vw,0,.62,t);x,y=tp(vw,.62);radar(im,t,*((150,250) if t<b else (113,236)))
        if t<b:
            for i,(xx,yy) in enumerate(((150,246),(x+8,y-24),(300-x-8,y-24))):
                if t>a+.08+.15*i:qmark(im,xx,yy-3*abs(math.sin(t*5+i)))
        else:
            r=((t-b)*1.7)%1;glow(im,x,y,44,(255,120,80),.8);ring(im,x,y,14+44*r,(255,110,96),3);qmark(im,x,y)
        v,p=view(im,*keys(t,[(a,(150,256,1.30)),(b-.02,(150,250,1.62)),(b,(190,232,1.30)),(b+.35,(226,222,1.75)),(c['stable'],(230,220,1.85))]));LB(v,t,a+.05,b-.03,'UNTIL YOU FIND IT','',None,GOLD);LB(v,t,b,c['stable']-.04,'IT COULD BE','IN THE TUBE',None,RED)
    elif t<c['again']:
        a=c['stable'];im=tubes(t);v,p=view(im,*keys(t,[(a,(110,250,1.40)),(c['rep'],(140,258,1.16)),(c['again'],(154,258,1.12))]));LB(v,t,a+.05,c['rep']-.03,"IF SHE'S STABLE",'',None,GRN,24);LB(v,t,c['rep'],c['again']-.05,'REPEAT HORMONE','AFTER 48 HOURS',None,GRN)
    elif t<c['sud']:
        a=c['again'];im=scanim(t);q=((t-a)*.9)%1;x=int(lp(70,232,q));y=int(200+44*q+18*math.sin(q*9));ring(im,x,y,24,(255,226,110),2);cv2.line(im,(x+17,y+17),(x+34,y+34),(255,226,110),5);v,p=view(im,*keys(t,[(a,(150,240,1.32)),(c['sud'],(150,234,1.12))]));scanhud(v,t,'SCAN 2');LB(v,t,a+.05,c['sud']-.05,'AND SCAN AGAIN','',None,GRN)
    elif t<c['back']:
        a=c['sud'];im=advice(t);v,p=view(im,*keys(t,[(a,(150,240,1.12)),(c['back'],(158,268,1.19))]))
    elif t<c['pale']:
        a=c['back'];q=t-a;im=rm('corr');im[108:300,146:262]=(20,34,48);im[112:300,150:258]=ramp(np.clip(.55+.4*np.exp(-((_X-204)/50)**2),0,.99),hx('1c5a62 2c8a86 6cc4ac c4f0d4 fffff0'),.9)[112:300,150:258];im[76:104,148:260]=(196,36,48);txt(im,(204,91),'HOSPITAL',VT(32),(255,244,230),'mm')
        x=lp(-10,196,ss(q,-.15,.95));b=5*abs(math.sin(t*11));k=(((_X-x)/60)**2+((_Y-470)/9)**2<1)&(BM<.6);im[k]=(im[k]*.4).astype(np.uint8);body(im,.35,x,312-b,.80,t)
        for i in range(8):yy_=int(130+i*36);xx_=int(x-60-40*RN[i][0]);im[yy_:yy_+2,max(0,xx_-34):max(0,xx_)]=(190,226,226)
        v,p=view(im,*keys(t,[(a,(140,262,1.12)),(c['pale'],(172,256,1.18))]));LB(v,t,a+.05,c['pale']-.05,'SHE COMES','STRAIGHT BACK',None,RED)
    elif t<c['num']:
        a=c['pale'];q=t-a;im=dim(rm('ward'),.62);face(t,im,.62-.30*max(0,math.sin(q*5)),1.0,(.12*math.sin(t*3),-.05),.85,4*math.sin(t*2.6),5*math.sin(t*1.9),1.,False);s=int(7+5*math.sin(t*4));g=np.roll(im,s,1);k=BM<.42;im[k]=g[k];v,p=view(im,142+7*math.sin(t*2.4),200+5*math.sin(t*3.1),1.26+.05*math.sin(t*2));v=redge(v,t);LB(v,t,a+.05,c['num']-.05,'PALE AND DIZZY?','',None,RED)
    elif t<c['op']:
        a=c['num'];q=t-a;im=dim(rm('ward'),.55);s=slip(t);put(im,s[...,:3],s[...,3]>0,150,lp(-90,196,ss(q,0,.16)),1.12,-4+1.5*math.sin(t*3));v,p=view(im,*keys(t,[(a,(150,240,1.12)),(c['op'],(150,226,1.24))]))
        cross(v,q-.30,34,96,200,150);v=redge(v,t);LB(v,t,a+.04,c['op']-.05,"DON'T WAIT",'FOR A NUMBER',None,RED)
    elif t<c['half']:
        a=c['op'];im=trolley(t);v,p=view(im,*keys(t,[(a,(130,262,1.14)),(c['half'],(168,268,1.17))]));LB(v,t,a+.04,c['half']-.05,'SHE NEEDS','AN OPERATION',None,RED)
    elif t<c['addr']:
        a=c['half'];im=halfsc(t);v,p=view(im,*keys(t,[(a,(150,190,1.36)),(a+.7,(150,240,1.12)),(c['addr'],(150,240,1.17))]));LB(v,t,a+.05,c['addr']-.05,'A POSITIVE TEST','IS HALF AN ANSWER',None,GOLD)
    else:
        a=c['addr'];b=c['adr'];im=finalsc(t);dx,dy=shake(t-b-.08,5);v,p=view(im,*[u+w for u,w in zip(keys(t,[(a,(120,232,1.30)),(a+.35,(130,232,1.26)),(b,(206,222,1.34)),(b+.5,(222,220,1.62)),(LOOP,(222,220,1.66))]),(dx,dy,0))]);LB(v,t,a+.04,LOOP-.05,'THE OTHER HALF','IS AN ADDRESS',None,GOLD)
    return cuts(v,t,C,['where','starts','nar','rolls','this','old','often','settle','nine','cant','thin','ache','ifn','early','until','could','stable','again','sud','back','pale','num','op','half','addr'])
if __name__=='__main__':main('stucktraveller',frame,DUR,sys.argv)
