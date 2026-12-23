"""Three missed periods. Every clue points at the neck; look lower first."""
import sys;sys.path[:0]=['/home/claude/px/vid/quietbeat','/home/claude/px']
from kit import *
import kit
from facepe_b import paint
AD='/home/claude/px/vid/quietbeat/a/';_l=lambda n:pickle.load(open(n if n[0]=='/' else AD+n+'.pkl','rb'))
HR=_l('her');WB=_l('womb');PR=_l('props')
C,DUR=cues('quietbeat',dict(tired=('shes tired',0,-.08),cold=('shes cold',0,-.12),hair=('and her hair',0,-.05),thy=('is it her',0,-.08),before=('before you',0,-.06),test=('test',0,-.02),look=('look at the',0,-.10),month=('every month',0,-.08),build=('it builds',0,0),ov=('and the ovary',0,-.10),hold=('that holds',0,-.02),nop=('no pregnancy',0,-.10),fall=('the hormone falls',0,-.06),so=('and so does',0,-.08),per=('thats a',0,-.06),why=('so why',0,-.08),order=('maybe the',0,-.10),came=('never came',0,-.04),brain=('the brain',0,-.04),thy2=('the thyroid',0,-.03),ova=('or the',0,.05),quiet=('went quiet',0,.05),some=('or maybe',0,-.10),moved=('moved in',0,-.05),tiny=('a tiny',0,-.08),sends=('sends its',0,-.03),tells=('it tells',0,-.10),keep=('keep that',0,-.05),stays=('so the lining',0,-.06),out=('from the outside',0,-.10),same=('both look',0,-.05),either=('shes tired',1,-.06),slow=('her thyroid might',0,-.10),age=('but at her',0,-.08),com=('commonest',0,-.05),preg=('pregnancy',1,-.10),dates=('and her dates',0,-.10),rule=('cant rule',0,-.02),ask=('so ask',0,-.10),first=('and test',0,-.06),cheap=('its cheap',0,-.10),mins=('and it takes',0,-.06),neg=('if its',0,-.10),then=('then check',0,-.06),other=('and the other',0,-.04),clues=('all the',0,-.12),low=('somewhere',0,-.08),lower=('lower',0,-.04),beat=('there may',0,-.10)),tail=1.35)
c=C;BMx=np.tile(B8+.5,(66,38))[:H,:W];RN=np.random.default_rng(12).random((160,4));SEA=(40,170,140);PUR=(150,104,226)
BACK=DUR-.62
def LBt(v,t,a,b,s1,s2='',ptr=None,acc=GOLD,y=366):LB(v,t,a,b,s1,s2,ptr,acc,y)
def sp(im,s,x,y,sc=1.,rot=0,al=None,sh=0):
    if not(-140<x<W+140 and -160<y<H+160):return
    m=s[...,3]>200
    if sh:
        A=np.zeros((H,W,3),np.uint8);k=put(A,s[...,:3],m,x,y,sc,rot,al);z=np.roll(np.roll(k,sh,0),int(sh*.8),1)&~k;im[z]=(im[z]*.55).astype(np.uint8);im[k]=A[k]
    else:put(im,s[...,:3],m,x,y,sc,rot,al)
def glow(im,x,y,r,col,a=.8):
    x0,x1,y0,y1=max(0,int(x-r)),min(W,int(x+r)),max(0,int(y-r)),min(H,int(y+r))
    if x1<=x0 or y1<=y0:return
    s=(slice(y0,y1),slice(x0,x1));d=np.hypot(X_[s]-x,Y_[s]-y)/r;k=BMx[s]<np.clip(1-d,0,1)**1.4*a;R=im[s];R[k]=(R[k]*.45+np.array(col)*.55).astype(np.uint8)
def ring(im,x,y,r,col,th=2):
    if r>0:cv2.circle(im,(int(x),int(y)),int(r),(12,10,20),th+2);cv2.circle(im,(int(x),int(y)),int(r),col,th)
def add(k,dx,dy):return [k[0]+dx,k[1]+dy,k[2]]
def on(p,u):
    n=len(p)-1;a=cl(u)*n;i=min(int(a),n-1);return p[i]+(p[i+1]-p[i])*(a-i)
def back(q,s=1.9):q=cl(q);return 1+(s+1)*(q-1)**3+s*(q-1)**2
def arrow(im,tx,ty,ang,L=84,w=11,col=((255,120,110),(228,44,58),(150,16,42))):
    """thick arrow; the tip sits on (tx,ty) and it points along ang (degrees, 0 = right, 90 = down)"""
    a=math.radians(ang);d=np.array([math.cos(a),math.sin(a)]);n=np.array([-d[1],d[0]]);T=np.array([tx,ty],float);P=lambda u,v:tuple(int(round(z)) for z in T-d*u+n*v)
    if n[1]>0:n=-n
    poly=[P(0,0),P(34,25),P(34,w),P(L,w),P(L,-w),P(34,-w),P(34,-25)];q=np.array(poly,np.int32)
    k=np.zeros((H,W),np.uint8);cv2.fillPoly(k,[q+[6,8]],1);k=k>0;im[k]=(im[k]*.55).astype(np.uint8)
    cv2.polylines(im,[q],True,(24,8,20),7);cv2.fillPoly(im,[q],col[1]);cv2.fillPoly(im,[np.array([P(0,0),P(34,-25),P(34,-w),P(L,-w),P(L,-w+7),P(30,-w+7)],np.int32)],col[2]);cv2.fillPoly(im,[np.array([P(6,3),P(31,21),P(31,w-1),P(L-2,w-1),P(L-2,w-4),P(28,w-4)],np.int32)],col[0])
BTF=np.array([(0,4),(4,2),(7,-6),(9,-15),(13,-18),(17,-12),(18,-2),(16,8),(11,13),(6,11),(3,9),(0,9)],float);BTF=np.concatenate([BTF,(BTF*[-1,1])[::-1]])
def butterfly(im,x,y,s,t,col=(255,196,70)):
    """thyroid outline, glowing through the scarf"""
    q=np.round(BTF*s*(1+.05*math.sin(t*7))+[x,y]).astype(np.int32);glow(im,x,y,26*s,col,.55+.2*math.sin(t*7));k=np.zeros((H,W),np.uint8);cv2.fillPoly(k,[q],1);k=(k>0)&(BMx<.93);im[k]=(im[k]*.18+np.array((255,152,60))*.82).astype(np.uint8);cv2.polylines(im,[q],True,(70,24,20),max(3,int(2.4*s)));cv2.polylines(im,[q],True,(255,240,190),max(1,int(1.1*s)))
# ================================================================ her room
ROOM,TBL,TY=PR['room'],PR['table'],PR['ty'];WIN=PR['win'];PG=PR['pg'];CAL=(76,150);HX,HY,HS=205,320,.93;NECK=(HX+10*HS,HY-130*HS)
def drizzle(im,t,m=WIN):
    for i in range(34):
        a,b,e,f=RN[i];x=int(200+a*96-10*((t*1.6+b)%1));y=int(70+((t*(1.3+e)+b)%1)*180)
        for j in range(6):
            yy,xx=y+j,x-j//3
            if 0<=yy<H and 0<=xx<W and m[yy,xx]:im[yy,xx]=(196,212,240)
def her(im,st,t,dx=0.,k='L'):
    a,m=HR[k][st];y=HY+1.4*math.sin(t*2.1);put(im,a,m,HX+dx,y,HS)
def room(t,st=0,pg='APR',shiver=0.,props=True,she=True):
    im=ROOM.copy();drizzle(im,t);sp(im,PG[pg],*CAL,1.,0,None,5)
    if she:
        if (t*.37)%1>.95:st=1
        her(im,st,t,shiver*1.6*math.sin(t*74))
    k=Y_>=TY;im[k]=TBL[k];s=(Y_>TY+2)&(Y_<TY+10)&(np.abs(X_-HX)<92)&(BMx<.6);im[s]=(im[s]*.5).astype(np.uint8)
    if props:
        sp(im,PR['brush'],88,432,1.,0,None,4);sp(im,PR['glass'],176,424,1.,0,None,4)
        for i in range(5):
            u=(t*.5+i/5)%1;x=176+7*math.sin(t*2+i*2+u*5);y=394-46*u;R=4+7*u;k=((X_-x)/R)**2+((Y_-y)/(R*.8))**2<1;k&=BMx<.40*(1-u);im[k]=(255,240,224)
    for i in range(12):a,b,e,f=RN[i+40];x=int((a*W+t*7*(1+e))%W);y=int(b*380+4*math.sin(t+f*6));im[y,x:x+2]=(255,232,196)
    return im
RIP=[.03,.33,.66];ORD=['JAN','FEB','MAR']
def rip(im,t,off=0.):
    """three pages come off the calendar"""
    n=sum(t>=r+off for r in RIP);sp(im,PG[(ORD+['APR'])[n]],*CAL,1.,0,None,5)
    for i in reversed(range(3)):
        q=t-RIP[i]-off
        if 0<=q<.62:
            d=[1,-1,1][i];b=ss(q,0,.06);sp(im,PG[ORD[i]],CAL[0]+d*(16*b+230*q*q),CAL[1]+18*b-150*q+620*q*q,1+.35*q,d*(-10*b-120*q))
def hook(t):
    im=room(t,0,'APR');rip(im,t) if t<1.4 else None;return im
def coldfx(im,t,a):
    q=ss(t,a,a+.25);k=(BMx<.34*q);im[k]=(im[k]*np.array([.62,.80,1.]) +np.array([0,14,44])).clip(0,255).astype(np.uint8)
    for j in range(2):
        u=(t-a)*1.5-j*.55
        if 0<u<1:
            for i in range(9):x=HX-6-60*u*(.5+RN[i][0]);y=HY-160+22*(RN[i][1]-.5)*(.4+u*1.6)-16*u;R=3+12*u*(.4+RN[i][2]);k=np.hypot(X_-x,Y_-y)<R;k&=BMx<.62*(1-u);im[k]=(236,246,255)
# ---- face close-up
FBG=cv2.resize(ROOM[40:340,0:173],(W,H),interpolation=0);FBG=(FBG*np.array([.80,.72,.82])).astype(np.uint8);_FC={}
FN=(153,300)
def face(t,o=.5,worry=.75,smile=0.,tired=1.,gaze=(0,0),dx=0):
    if (t*.41)%1>.955:o=.1
    key=(round(o,1),round(worry,1),round(smile,1),round(tired,1),round(gaze[0]*12),round(gaze[1]*12));f=HR['face']
    if key not in _FC:
        if len(_FC)>50:_FC.clear()
        _FC[key]=paint(f['im'],f['P'],f['face'],o=key[0],worry=key[1],smile=key[2],tired=key[3],gaze=(key[4]/12,key[5]/12))
    im=FBG.copy();put(im,_FC[key],f['m'],150+dx,266+1.6*math.sin(t*2.1))
    for i in range(14):a,b,e,g=RN[i+20];X=int((a*W+t*8*(1+e))%W);Y=int((b*H+t*5*g)%H);im[Y:Y+2,X:X+2]=np.clip(im[Y:Y+2,X:X+2].astype(int)+(70,50,30),0,255)
    return im
# ================================================================ the womb on its own
GB=PR['deep'].copy();_m=WB['im'][0][...,3]>0;_s=np.roll(np.roll(_m,9,0),7,1)&~_m;WM=[]
for a in WB['im']:q=GB.copy();q[_s]=(q[_s]*.4).astype(np.uint8);q[_m]=a[_m][:,:3];WM.append(q)
OV=WB['ov'];BODY,DD,ENV,CLB=WB['body'],WB['d'],WB['env'],WB['cl'];FUL=WB['im'][-1]
NEST=(148,150)
TG=[(166,172),(158,196),(148,142),(104,142),(150,216),(94,166),(128,140)]
GPT=[bez([(238,218),(210,232),(190,206),(p[0],p[1])],24) for p in TG];HPT=bez([(NEST[0]+6,NEST[1]-8),(178,96),(232,112),(246,188)],30)
def dot(im,x,y,k,col,al=None):
    if 4<x<W-4 and 4<y<H-4:sp(im,PR[col][k],x,y,1,0,al)
def gold(im,t,g=1.,n=26):
    for i in range(n):
        u=(t*.62+RN[i][0])%1
        if i/n<g:x,y=on(GPT[i%7],u);dot(im,x+2*math.sin(t*3+i),y+2*math.cos(t*2.6+i*2),1+(i%4==0),'gold')
def green(im,t,q=1.,n=11):
    for i in range(n):
        u=(t*.75+i/n)%1
        if u<q:x,y=on(HPT,u);dot(im,x+2*math.sin(i*5),y+2*math.cos(i*3),1+(i%3==0),'green')
_r=np.random.default_rng(7);_ys,_xs=np.nonzero(BODY&(DD>3)&(DD<20*ENV));_j=_r.permutation(len(_ys))[:64];FL=[]
for a,b in zip(_ys[_j],_xs[_j]):
    w,h=_r.integers(7,12),_r.integers(6,10);yy,xx=np.mgrid[-h:h+1,-w:w+1];z=np.zeros((2*h+1,2*w+1,4),np.uint8);src=FUL[a-h:a+h+1,b-w:b+w+1];e=np.hypot(xx/w,yy/h)+.12*np.sin(np.arctan2(yy,xx)*5+a);z[...,:3]=src[...,:3];z[e<1,3]=255;z[(e<1)&(e>.80),:3]=(110,18,44);z[...,:3][(e<.8)&(src[...,:3].sum(-1)<190)]=(206,72,96);FL.append((b,a,z,_r.random(),_r.uniform(-1,1)))
def womb(t,th=0.,ovg=1.):
    im=WM[int(cl(th)*15+.5)].copy()
    if ovg<1:k=CLB&(BMx<1-ovg);im[k]=(im[k]@np.array([.3,.59,.11])*.62)[...,None].astype(np.uint8)+np.array([18,14,30],np.uint8)
    elif int(t*4)%1==0:glow(im,*OV,30+4*math.sin(t*5),(255,226,120),.35)
    for i in range(24):
        a,b,e,f=RN[(i*7+3)%150];x=int((a*W+t*9*(1+e))%W);y=int(b*510+5*math.sin(t+f*6))
        if not _m[y,x]:im[y,x:x+1+(i%4==0)]=(150,220,226)
    return im
def shed(im,t,a,b):
    """the whole soft layer lets go and slides out through the neck"""
    for x,y,z,d,w in FL:
        u=(t-a-d*(b-a)*.55)/((b-a)*.62)
        if u<=0 or u>=1:continue
        if u<.5:q=(u/.5)**1.6;px,py=lp(x,128+w*5,q),lp(y,262,q);s=lp(1,.72,q)
        else:q=(u-.5)/.5;px,py=128+w*4+2*math.sin(q*9+d*6),lp(262,392,q);s=lp(.72,.55,q)
        sp(im,z,px,py,s,w*70*u,1-ss(u,.90,1.))
def nest(im,t,q=1.,s=.62):
    x,y=NEST;glow(im,x,y,34+7*math.sin(t*5),(170,255,196),.8*q);sp(im,PR['blS'],x,y,s*(.8+.2*q)*(1+.05*math.sin(t*5)))
# ---- score: hormone bar + the month beside it
def hud(v,lev,mark,q,t):
    x,w,h=12,246,44;y=int(lp(-60,24,q))
    if y<-46:return
    a=lambda s,e:slice(max(0,s),max(0,e));lowq=lev<.35;col=(255,84,92) if lowq else (250,196,52);v[a(y+3,y+h+3),x+3:x+w+3]=(6,6,10);v[a(y-1,y+h+1),x-1:x+w+1]=(8,8,14);v[a(y,y+h),x:x+w]=(14,24,34);v[a(y,y+2),x:x+w]=col
    if y<4:return
    txt(v,(x+8,y+23),'HORMONE',VT(32),(246,241,226),'lm');bx,n=x+106,11
    for i in range(n):X=bx+i*8;c_=col if (i+.5)/n<lev else (40,50,62);v[y+13:y+33,X:X+6]=c_;v[y+13:y+15,X:X+6]=tuple(min(255,z+50) for z in c_)
    cx=x+w-24;v[y+4:y+41,cx-18:cx+19]=(24,20,34);v[y+5:y+40,cx-17:cx+18]=(248,242,226);v[y+5:y+13,cx-17:cx+18]=(36,70,160)
    for i in(-10,0,10):v[y+3:y+8,cx+i-1:cx+i+1]=(220,226,236)
    if mark=='full':cv2.circle(v,(cx,y+26),9,(130,14,38),-1);cv2.circle(v,(cx,y+26),8,(226,50,76),-1);v[y+21:y+24,cx-4:cx-1]=(255,180,180)
    else:
        for i in range(8):a0=i*45+t*20;cv2.ellipse(v,(cx,y+26),(9,9),0,a0,a0+26,(226,50,76),2)
# ================================================================ velvet: the lining close up
TOP,FUN,FM,TM,VTH,VY=PR['top'],PR['fun'],PR['fm'],PR['tm'],PR['TH'],PR['YB'];GX=np.arange(-4,W+20,27.);STR=[(-20,38),(38,92),(92,146),(146,200),(200,254),(254,320)];SD=[.16,.0,.30,.10,.38,.22]
STUD=[(23+54*i,VY+20) for i in range(-1,6)]
def velvet(t,h=1.,fallq=None,studs=1.,a0=0.):
    """h: how far it has grown; fallq: seconds since it let go"""
    im=PR['cav'].copy();sw=1.6*math.sin(t*1.7)
    if fallq is None:
        off=(1-h)*(VTH+8);yy=np.clip((Y_+off).astype(int),0,H-1);k=(Y_-(VY+18)>0)&FM[yy,X_.astype(int)] if h<1 else FM
        s=np.roll(k,12,0)&~k&(Y_>VY);im[s]=(im[s]*.45).astype(np.uint8)
        if h<1:im[k]=FUN[yy,X_.astype(int)][k]
        else:im[k]=FUN[k]
    else:
        for (x0,x1),d in zip(STR,SD):
            u=max(0,fallq-d*.8);dy=520*u*u*.9;wob=(6*np.sin(Y_/21+d*20)*min(1,u*4)).astype(int);xx=np.clip(X_.astype(int)+wob,0,W-1);yy=np.clip((Y_-dy).astype(int),0,H-1);ed=2.5*np.sin(Y_/6.+x0);k=(X_+wob>x0+ed)&(X_+wob<x1+ed)&FM[yy,xx]&(Y_-dy>0);
            if k.any():
                im[k]=FUN[yy,xx][k]
                if u>0:e=k&~(cv2.erode(k.astype(np.uint8),np.ones((3,3)))>0);im[e]=(110,18,44)
    im[TM]=TOP[TM]
    # red cells run in the coils, and light runs down with the hormone
    if fallq is None:
        for j,p in enumerate(PR['sp']):
            for i in range(9):
                q=(t*.16+i/9+j*.13)%1;x,y=on(p,q)
                if y<VY+18+h*VTH-10:cv2.circle(im,(int(x),int(y)),2,(255,150,130),-1)
    for i,(x,y) in enumerate(STUD):
        z=cl(studs*len(STUD)-(i*3%7)*.0) if studs<1 else 1
        if studs>=1 or RN[i][0]<studs:
            glow(im,x,y,24+3*math.sin(t*5+i),(255,226,120),.7);sp(im,PR['gold'][4],x,y)
    for i in range(18):a,b,e,f=RN[(i*3)%150];x=int((a*W+t*6*(1+e))%W);y=int(330+b*180+4*math.sin(t+f*6));y=min(H-1,y);im[y,x:x+2]=(150,96,140)
    return im
def rain(im,t,g=1.,n=20):
    for i in range(n):
        a,b,e,f=RN[(i*5+7)%150];u=(t*(.5+.3*b)+e)%1;j=i%7;x0,y0=STUD[j]
        if i<n*g:x=x0+(a-.5)*46*(1-u);y=lp(-6,y0-6,u);dot(im,x,y,1+(i%3==0),'gold')
def burrow(t,a):
    """a small ball of cells rolls in and settles in the lining"""
    im=velvet(t);q=ss(t,a,a+.75);x=lp(300,158,q);y=lp(384,268,q**.8)+4*math.sin(t*3)*(1-q);x+=1.2*math.sin(t*2);return im,x,y
# ================================================================ who could have gone quiet: three stations on one line
BR=asset('brain_side');_nk=pickle.load(open('/home/claude/px/vid/quietmanager/a/neck.pkl','rb'))['f'][0];_nm=list(_nk['names']);_keep=np.isin(_nk['pid'],[i for i,n in enumerate(_nm) if not any(z in n.lower() for z in('jug','car'))])
def _crop(im,m):ys,xs=np.nonzero(m);s=np.dstack([im,(m*255).astype(np.uint8)])[max(0,ys.min()-1):ys.max()+2,max(0,xs.min()-1):xs.max()+2];return s
TH_=_crop(_nk['im'],_nk['m']&_keep&(Y_>120)&(Y_<392)&(X_>66)&(X_<234));BS=_crop(BR['im'],BR['m'])
_om=np.hypot((X_-251)/40,(Y_-210)/30)<1;_om&=_m;_oo=WB['im'][0];_om&=~((Y_<184))
OS=_crop(_oo[...,:3],_om)
def small(s,k):return cv2.resize(s,(int(s.shape[1]*k),int(s.shape[0]*k)),interpolation=0)
ST3=[small(BS,.48),small(TH_,.50),small(OS,1.25)];greyed=lambda s:np.dstack([np.clip((s[...,:3]@np.array([.3,.59,.11]))[...,None]*np.array([.42,.44,.58])+np.array([10,10,22]),0,255).astype(np.uint8),s[...,3]]);SG3=[greyed(s) for s in ST3]
CP=[(96,152),(96,274),(96,394)];NAMES=['BRAIN','THYROID','OVARY']
def tagw(im,x,y,s,col,fg=(255,250,236)):
    w=len(s)*13+12;im[y-15:y+17,x-w//2+3:x+w//2+3]=(8,8,16);im[y-17:y+15,x-w//2:x+w//2]=(20,16,28);im[y-15:y+13,x-w//2+2:x+w//2-2]=col;txt(im,(x,y),s,VT(32),fg,'mm')
def column(t,off):
    im=PR['deepw'].copy();pts=[(96,60)]+CP
    for i in range(46):
        a_,b_,e_,f=RN[(i*3+1)%150];x=int((a_*W+t*22*(1+e_))%W);y=int((b_*H-t*16*(1+f))%H);im[y:y+2,x:x+2]=(176,140,206)
    for j in range(3):
        a,b=(CP[j][0],CP[j][1]),(96,CP[j+1][1] if j<2 else 516)
        live=not any(off[i]<=t<(off[i+1] if i<2 else 99) for i in range(j+1))
        for i in range(12):
            u=(i/12+(t*.55 if live else 0))%1;y=lp(a[1],b[1],u)
            if live:dot(im,96,y,2,'gold')
            else:cv2.circle(im,(96,int(y)),2,(92,80,120),-1)
    for j,(x,y) in enumerate(CP):
        dead=off[j]<=t<(off[j+1] if j<2 else 99);q=t-off[j];s=SG3[j] if dead else ST3[j]
        if not dead:glow(im,x,y,74,(255,216,130),.45)
        dx=4*math.exp(-q*8)*math.sin(q*60) if dead else 0;sp(im,s,x+dx,y+1.5*math.sin(t*2+j),1,0,None,5);tagw(im,212,y,NAMES[j],(74,66,98) if dead else (176,112,20),(190,180,214) if dead else (255,250,236))
        if dead:
            k=ss(q,0,.12);xx,yy=212,y+30
            for w,col in((6,(20,8,24)),(3,(240,70,84))):cv2.line(im,(xx-9,yy-9),(int(xx-9+18*k),int(yy-9+18*k)),col,w);cv2.line(im,(xx+9,yy-9),(int(xx+9-18*k),int(yy-9+18*k)),col,w)
    return im
# ================================================================ two women, one look
_hw=ROOM[:,:].copy();PW0=WM[1];PW1=WM[15]
def port(im,cx,cy,R,src,sx,sy,z,col):
    x0,x1,y0,y1=max(0,int(cx-R-5)),min(W,int(cx+R+6)),max(0,int(cy-R-5)),min(H,int(cy+R+6));s=(slice(y0,y1),slice(x0,x1));d=np.hypot(X_[s]-cx,Y_[s]-cy);a=np.clip(((X_[s]-cx)/z+sx).astype(int),0,W-1);b=np.clip(((Y_[s]-cy)/z+sy).astype(int),0,H-1);p=src[b,a];q=im[s];q[d<R+5]=(14,10,22);q[d<R+3]=col;k=d<R;q[k]=p[k];k=(d<R)&(d>R-4)&(BMx[s]<.5);q[k]=(q[k]*.5).astype(np.uint8)
def twins(t,a):
    im=np.zeros((H,W,3),np.uint8);
    for j in(0,1):
        x0=j*150;w=ROOM[40:560 if False else 520,10:160][:, ::(1 if j==0 else -1)];im[:480,x0:x0+150]=w;im[480:,x0:x0+150]=w[-40:]
        cx=78 if j==0 else 222;b,m=HR['F'][1 if (t*.45+.0)%1>.94 else 0];A=np.zeros((H,W,3),np.uint8);k=put(A,b,m,cx,272+1.4*math.sin(t*2.1),.66);k&=(X_<149) if j==0 else (X_>=151);im[k]=A[k]
    if True:
        k=Y_>=318;im[k]=(PR['felt'][k]*.8).astype(np.uint8);im[316:318]=(255,226,180);im[315]=(20,12,24)
    im[:,148:152]=(246,241,226);im[:,147]=(20,12,24);im[:,152]=(20,12,24)
    u=back((t-a-.06)/.32);
    if u>0:
        port(im,78,372,46*u,WM[2],128,190,.62,(120,112,140));s=WM[15].copy();nest(s,t);port(im,222,372,46*u,s,128,190,.62,(250,196,52))
    return im
# ================================================================ slow thyroid
NKG=_nk['im'].copy();_g=(_nk['im']@np.array([.3,.59,.11]))[...,None];_tm=np.isin(_nk['pid'],[i for i,n in enumerate(_nm) if any(z in n.lower() for z in('thy','gland','lob','isth'))])&_nk['m'];_dk=PR['deepw']
NKG=np.where(_tm[...,None],np.clip(_nk['im']*.35+_g*np.array([.50,.48,.70]),0,255),_nk['im']).astype(np.uint8)
def slowthy(t,a):
    im=_dk.copy();q=ss(t,a+.2,a+.8);k=BMx<q;b=np.where(k[...,None],NKG,_nk['im']);m=_nk['m'];im[m]=b[m]
    for i in range(6):
        u=((t-a)*.28+i/6)%1;s=-1 if i%2 else 1;x=150+s*(70+26*u);y=270-120*u+10*math.sin(i*3);dot(im,x,y,2,'gold')
    return im
# ================================================================ the commonest one
def reasons(t,a,b):
    im=PR['deepw'].copy();q=back((t-b)/.4,1.5) if t>b else 0
    for j,(x,y) in enumerate(((62,396),(150,412),(238,396))):
        d=0 if t<b else 1;s=cv2.resize((SG3 if d else ST3)[j],None,fx=.56,fy=.56,interpolation=0);R=36;cv2.circle(im,(x+4,y+5),R+3,(10,6,18),-1);cv2.circle(im,(x,y),R+3,(16,10,24),-1);cv2.circle(im,(x,y),R+1,(150,140,170),-1);cv2.circle(im,(x,y),R-1,(34,24,54),-1);sp(im,s,x,y+math.sin(t*3+j))
    s=WM[15].copy();nest(s,t);R=lp(44,112,q)+2*math.sin(t*5);y=lp(300,226,q) if t>b else 300
    glow(im,150,y,R*1.45,(255,214,120),.7*(.3+.7*(t>b)));port(im,150,y,R,s,136,172,lp(.6,1.25,q),(250,196,52));return im
# ================================================================ dates
def dates(t,a,b):
    im=PR['felt'].copy()
    for j,(n,x,y,r) in enumerate((('JAN',84,128,-7),('FEB',212,150,6),('MAR',96,318,5),('APR',214,340,-5))):
        q=back((t-a+.12-.06*j)/.25,1.2);sp(im,PG[n],x,lp(y-60,y,q),lp(1.3,1,q),r+1.2*math.sin(t*3+j),None,6)
        if t>b-.15:
            o=int(2*math.sin(t*7+j));[txt(im,(x-3+dx,y+16+o+dy),'?',VT(64),(24,14,40),'mm') for dx in(-3,0,3) for dy in(-3,3)];txt(im,(x-3,y+16+o),'?',VT(64),(255,206,70),'mm')
    return im
# ================================================================ the queue of tests
WXA,WXB=PR['wx'];WYA,WYB=PR['wy']
def stickim(wet=0.,ctrl=0.):
    s=PR['stick'].copy();w=WXB-WXA
    if wet>0:
        e=int(WXB-w*cl(wet));k=np.zeros(s.shape[:2],bool);k[WYA:WYB,max(WXA,e):WXB]=True;s[...,:3][k]=(s[...,:3][k]*np.array([1.,.93,.95])).astype(np.uint8)
        if wet<1:s[WYA:WYB,max(WXA,e):max(WXA,e)+3,:3]=(236,170,190)
    if ctrl>0:
        k=np.zeros(s.shape[:2],bool);k[WYA+1:WYB-1,WXA+16:WXA+21]=True;k&=np.tile(B8+.5,(8,30))[:s.shape[0],:s.shape[1]]<ctrl;s[...,:3][k]=(214,36,84)
    return s
TUBE=pickle.load(open('/home/claude/px/vid/tabletfortwo/a/tube.pkl','rb'));TUBs=_crop(TUBE['im'],TUBE['m']);TUBs=cv2.rotate(cv2.resize(TUBs,None,fx=.24,fy=.24,interpolation=0),cv2.ROTATE_90_COUNTERCLOCKWISE)
SLOT=[92,176,246,316]
def plate(im,y,hot,x=150,h=66,w=226):
    x0,x1=int(x-w/2),int(x+w/2);y0,y1=int(y-h/2),int(y+h/2)
    if x0>=W-2:return
    a=lambda p,q:slice(max(0,p),max(0,q));im[a(y0+5,y1+5),a(x0+5,x1+5)]=(im[a(y0+5,y1+5),a(x0+5,x1+5)]*.45).astype(np.uint8);im[a(y0-2,y1+2),a(x0-2,x1+2)]=(14,12,26);v_=ramp(np.full((max(0,y1)-max(0,y0),max(0,min(W,x1))-max(0,x0)),.62 if hot else .34),hx('1a1830 2c2a4a 48466c 8a86a0 ccc6c8 f2ead8 fffaec'),.6);im[a(y0,y1),a(x0,min(W,x1))]=v_;im[a(y0,y0+2),a(x0,x1)]=(250,196,52) if hot else (110,108,140)
def row(im,y,n,name,hot,x=150):
    plate(im,y,hot,x,56);t_=TUBs if hot else greyed(TUBs);sp(im,t_,x-66,y);txt(im,(int(x+48),int(y)),name,VT(32),(24,18,34) if hot else (168,164,190),'mm')
def queue(t,first,on2=99,on3=99,neg=0.,drop=99):
    """thyroid test starts in place one, then steps back"""
    im=PR['felt'].copy();q=ss(t,first-.18,first+.10);z=t-first
    for j,y in enumerate(SLOT):
        k=np.hypot(X_-21,Y_-y)<9;im[k]=(250,196,52) if j==0 else (110,120,160)
    row(im,lp(SLOT[0],SLOT[1],q),2,'THYROID',t<first-.18 or t>on2);qq=ss(t,first+.05,first+.3)
    if qq>0:row(im,SLOT[2],3,'PROLACTIN',t>on3,lp(420,150,qq));row(im,SLOT[3],4,'OVARY',t>on3+.16,lp(480,150,qq))
    if z>-.02:
        s=min(1,max(0,(z+.02)/.16));sc=lp(2.1,1,s**.6);plate(im,SLOT[0],1,h=76);glow(im,150,SLOT[0],120,(255,240,190),.35);sp(im,stickim(1 if neg else 0,neg),150,SLOT[0],.98*sc,0,None,5)
    return im
def strip(t,a,b,e):
    """close to the stick: one drop, the front runs along the window, a clock hand goes round"""
    im=PR['felt'].copy();sp(im,stickim(ss(t,a+.42,e-.1),0),142,300,1.12,-14,None,7);q=(t-a)/.36;tip=(254,274)
    if q<1:y=lp(60,tip[1]-4,max(0,q)**1.8);cv2.circle(im,(tip[0]-6,int(y)),9,(60,40,10),-1);cv2.circle(im,(tip[0]-6,int(y)),7,(246,206,84),-1);cv2.circle(im,(tip[0]-9,int(y)-3),2,(255,255,230),-1)
    elif q<2.2:R=int(26*(q-1));cv2.ellipse(im,(tip[0]-6,tip[1]),(R,int(R*.5)),0,0,360,(255,226,130),2)
    u=ss(t,a+.02,a+.2)*(1-ss(t,b-.12,b+.02))
    if u>0:
        w=abs(math.cos((t-a)*9*(1-ss(t,a,a+.5))))*.94+.06;x,y,R=96,lp(40,140,back(u,1.6)),40;e=lambda k,q=0:((X_-x-q)/max(2,(R-k)*w))**2+((Y_-y)/(R-k))**2<1
        z=e(-3,4);im[z]=(20,16,34);im[e(-3)]=(58,26,6);z=e(0);im[z]=ramp(np.clip(.70-.006*((X_-x)+(Y_-y)),0,.99),hx('8a5008 c48418 eeb634 fcdc6c fff4bc'),.8)[z];z=e(6)&~e(8);im[z]=(150,92,16);z=e(16);im[z]=ramp(np.clip(.55+.008*((X_-x)+(Y_-y)),0,.99),hx('8a5008 c48418 eeb634 fcdc6c fff4bc'),.8)[z]
    u=ss(t,b-.05,b+.15)
    if u>0:
        x,y,R=92,130,int(50*back(u,1.6));cv2.circle(im,(x+5,y+7),R+4,(16,20,44),-1);cv2.circle(im,(x,y),R+4,(24,16,30),-1);cv2.circle(im,(x,y),R+2,(214,220,232),-1);cv2.circle(im,(x,y),R-3,(252,246,230),-1)
        if u>.8:
            im[y-R-16:y-R-3,x-7:x+8]=(24,16,30);im[y-R-14:y-R-3,x-5:x+6]=(206,60,70);p=(t-b)/1.1*2*math.pi*.42;k=(np.hypot(X_-x,Y_-y)<R-8)&(((np.arctan2(X_-x,-(Y_-y)))%(2*math.pi))<p);im[k]=(120,216,186)
            for i in range(12):w=i*math.pi/6;cv2.line(im,(int(x+(R-6)*math.cos(w)),int(y+(R-6)*math.sin(w))),(int(x+(R-12)*math.cos(w)),int(y+(R-12)*math.sin(w))),(40,30,50),2 if i%3==0 else 1)
            cv2.line(im,(x,y),(int(x+(R-14)*math.sin(p)),int(y-(R-14)*math.cos(p))),(206,40,56),3);cv2.circle(im,(x,y),4,(40,30,50),-1)
    return im
# ================================================================ somewhere lower
FET=pickle.load(open('/home/claude/px/vid/twodates/a/fet.pkl','rb'))['row'][0];FS=[x[0] for x in FET]
def sac(t,a):
    im=WM[13].copy();p=(t*2.35)%1;b=math.exp(-p*7)+.55*math.exp(-abs(p-.24)*16);x,y=129,184
    k=((X_-x)/38)**2+((Y_-y)/30)**2;e=np.arctan2(Y_-y,X_-x);k=k+.05*np.sin(e*5+1);im[k<1.20]=(120,30,56);im[k<1.10]=(255,216,196);z=ramp(np.clip(.50-.25*k+.03*np.sin(X_/6),0,.99),hx('120a34 22185a 3a3084 5a54ac 8c8cd0'),.9);im[k<1]=z[k<1]
    s=FS[int(t*1.6)%len(FS)] if len(FS)>1 else FS[0];sp(im,s,x+1,y+3+1.4*math.sin(t*1.8),.50,-8+3*math.sin(t*1.1));hxx,hyy=x+4,y+4;glow(im,hxx,hyy,13+17*b,(255,236,150),.55+.45*b);cv2.circle(im,(hxx,hyy),int(2+2.2*b),(255,96,96),-1);cv2.circle(im,(hxx-1,hyy-1),1,(255,250,230),-1)
    for j in range(2):
        r=((t*2.35-j)%2)/2;R=20+120*r;d=np.hypot(X_-hxx,Y_-hyy);k=(np.abs(d-R)<1.6)&(BMx<.75*(1-r));im[k]=(255,226,150)
    glow(im,*OV,30,(255,226,120),.35)
    for i in range(24):
        a_,b_,e_,f=RN[(i*7+3)%150];xx=int((a_*W+t*9*(1+e_))%W);yy=int(b_*510+5*math.sin(t+f*6))
        if not _m[yy,xx]:im[yy,xx:xx+2]=(150,220,226)
    return im
def redge(v,t):return edge(v,(224,30,50)) if int(t*5)%2==0 else v
# ================================================================ the film
def frame(t):
    t=float(t)
    if t<c['tired']:
        im=hook(t);n=max([t-r for r in RIP if t>=r] or [9]);dx,dy=shake(n,3);v,p=view(im,*add(keys(t,[(0,(80,168,1.62)),(1.0,(80,166,1.78)),(c['tired'],(84,166,1.80))]),dx,dy));LBt(v,t,.04,c['tired']-.03,'THREE MISSED','PERIODS',None,RED)
    elif t<c['hair']:
        a,b=c['tired'],c['cold'];im=room(t,0 if t<a+.35 or t>a+.62 else 1,shiver=1. if t>b else 0.)
        if t>b:coldfx(im,t,b)
        v,p=view(im,*keys(t,[(a,(84,166,1.80)),(a+.30,(205,190,1.50)),(b,(205,186,1.60)),(c['hair'],(205,182,1.78))]));LBt(v,t,a+.10,b-.03,"SHE'S TIRED",'',None,GOLD);LBt(v,t,b,c['hair']-.03,"SHE'S COLD",'',None,BLU)
    elif t<c['thy']:
        a=c['hair'];im=room(t,0);q=t-a
        for i in range(7):                         # more strands float down
            u=(q*1.0-.10*i)
            if u>0:x=60+13*i+7*math.sin(u*6+i);y=min(449-3*(i%3),330+190*u);cv2.polylines(im,[np.round(bez([(x-12,y-3),(x-3,y+6),(x+5,y-7),(x+13,y+2)],10)).astype(np.int32)],False,(44,20,24),1)
        v,p=view(im,*keys(t,[(a,(205,182,1.78)),(a+.24,(90,424,2.05)),(c['thy'],(92,424,2.25))]));LBt(v,t,a+.12,c['thy']-.03,'HER HAIR','IS THINNING',None,GOLD,40)
    elif t<c['look']:
        a,b=c['thy'],c['before'];im=face(t,gaze=(0,-.1));q=t-a;k=back(q/.38,2.4);u=ss(t,c['test']+.12,c['look']);w=(8*math.sin((t-b)*13)*ss(t,b,b+.1)*(1-u) if t>b else 0)
        if q>.18:butterfly(im,FN[0],FN[1],1.7,t) if t<c['test']+.2 else None
        ang=lp(-70,28,k)+w;ang=lp(ang,90,u);tx,ty=FN[0]-28,FN[1]-12;tx,ty=lp(tx,FN[0],u),ty+260*max(0,u-.35)
        ang_=ang;arrow(im,lp(tx-90*(1-k),tx,1),ty-60*(1-k),ang_,104,13);v,p=view(im,*keys(t,[(a,(150,250,1.14)),(b,(150,262,1.24)),(c['test']+.1,(150,262,1.26)),(c['look'],(150,330,1.26))]))
        LBt(v,t,a+.03,b-.03,'IS IT HER','THYROID?',None,RED);LBt(v,t,b,c['look']-.03,'BEFORE YOU','ORDER THAT TEST',None,GOLD)
    elif t<c['ov']:
        a,b=c['look'],c['month'];g=ss(t,c['build']-.1,c['ov']-.15);im=womb(t,.06+.94*g);z=1-ss(t,b-.1,b+.12)
        if z>0:arrow(im,128,lp(-20,112,back((t-a)/.30))+4*math.sin(t*9)-160*(1-z),90,90,12)
        if g>0:glow(im,128,190,80,(255,190,170),.35*math.sin(math.pi*g))
        v,p=view(im,*keys(t,[(a,(168,230,1.11)),(b,(150,236,1.26)),(c['ov'],(132,210,1.95))]));hud(v,lp(.2,.55,g),'empty',ss(t,b,b+.2),t);LBt(v,t,a+.05,b-.03,'LOOK AT','THE WOMB',None,GOLD);LBt(v,t,b,c['ov']-.03,'EVERY MONTH','A SOFT LINING',None,RED)
    elif t<c['nop']:
        a,b=c['ov'],c['hold'];
        if t<b:im=womb(t,1);glow(im,*OV,52,(255,226,120),.6);gold(im,t,ss(t,a,a+.6));v,p=view(im,*keys(t,[(a,(236,214,2.15)),(a+.35,(232,212,2.0)),(b,(178,214,1.36))]));hud(v,lp(.55,1,ss(t,a,b)),'empty',1,t)
        else:im=velvet(t);rain(im,t);v,p=view(im,*keys(t,[(b,(150,140,1.9)),(c['nop'],(150,216,1.24))]));v=cuts(v,t,C,[b]);hud(v,1,'empty',1,t)
        LBt(v,t,a+.04,b-.03,'THE OVARY','SENDS A HORMONE',None,GOLD);LBt(v,t,b,c['nop']-.03,'IT HOLDS','THE LINING UP',None,GOLD)
    elif t<c['why']:
        a,f,s,e=c['nop'],c['fall'],c['so'],c['per'];lev=1-.93*ss(t,f,f+.6)
        if t<s+.55:
            im=velvet(t,studs=1 if t<f else 1-ss(t,f+.05,s-.05),fallq=None if t<s-.02 else t-s+.02);rain(im,t,1-ss(t,a,f+.4));v,p=view(im,*add(keys(t,[(a,(150,216,1.24)),(s,(150,196,1.30)),(s+.55,(150,252,1.14))]),*shake(t-s,5)))
        else:
            im=womb(t,1-ss(t,s+.5,e+.45),0.);shed(im,t,s+.35,c['why']+.1);v,p=view(im,*keys(t,[(s+.55,(136,236,1.40)),(c['why'],(136,268,1.30))]));v=cuts(v,t,C,[s+.55])
        hud(v,lev,'full' if t>e else 'empty',1,t);LBt(v,t,a+.03,f-.03,'NO PREGNANCY?','',None,GOLD);LBt(v,t,f,s-.03,'THE HORMONE','FALLS',None,RED);LBt(v,t,s,e-.03,'SO DOES','THE LINING',None,RED);LBt(v,t,e,c['why']-.03,"THAT'S A PERIOD",'',None,RED)
    elif t<c['order']:
        a=c['why'];im=room(t,3,'MAR',she=True);o=int(3*math.sin(t*8));q=ss(t,a+.05,a+.2)
        if q>0:[txt(im,(CAL[0]-3+dx,CAL[1]+17+o+dy),'?',VT(64),(24,14,40),'mm') for dx in(-3,0,3) for dy in(-3,3)];txt(im,(CAL[0]-3,CAL[1]+17+o),'?',VT(64),(255,206,70),'mm')
        v,p=view(im,*keys(t,[(a,(130,190,1.16)),(c['order'],(104,176,1.42))]));LBt(v,t,a+.03,c['order']-.03,'SO WHY WOULD','IT STOP?',None,RED)
    elif t<c['some']:
        a=c['order'];im=column(t,[c['brain']+.12,c['thy2']+.15,c['ova']+.18]);v,p=view(im,*keys(t,[(a,(150,240,1.16)),(c['came'],(150,240,1.11)),(c['some'],(150,240,1.11))]));LBt(v,t,a+.04,c['came']+.55,'MAYBE THE ORDER','NEVER CAME',None,GOLD,20);LBt(v,t,c['came']+.6,c['some']-.03,'ONE OF THEM','WENT QUIET',None,PUR,20)
    elif t<c['tells']:
        a,b,e=c['some'],c['tiny'],c['sends'];im,x,y=burrow(t,a+.05);s=PR['blast'][0 if t>a+.9 else int(-t*14)%4]
        gl=ss(t,b,b+.3);glow(im,x,y,58+10*math.sin(t*5),(170,255,196),.45+.35*gl);sp(im,s,x,y,1.05+.05*math.sin(t*5),0,None,5)
        for i in range(18):
            u=(t-e)*.95-i*.055
            if u>0:u%=1;an=-math.pi*(.15+.70*((i*7%18)/17));xx=x+(30+160*u)*math.cos(an);yy=y+(30+170*u)*math.sin(an);dot(im,xx,yy,1+(i%3==0)+(i%5==0),'green',1-ss(u,.85,1))
        v,p=view(im,*keys(t,[(a,(166,300,1.26)),(c['moved'],(158,282,1.55)),(b,(158,268,1.8)),(e,(158,254,1.62)),(c['tells'],(156,226,1.28))]));hud(v,1,'empty',ss(t,a,a+.2),t);LBt(v,t,a+.04,b-.03,'MAYBE SOMEBODY','MOVED IN',None,GRN);LBt(v,t,b,e-.03,'A TINY EMBRYO','',None,GRN,384);LBt(v,t,e,c['tells']-.03,'SENDS','ITS OWN SIGNAL',None,GRN)
    elif t<c['out']:
        a,b,e=c['tells'],c['keep'],c['stays'];im=womb(t,1);gold(im,t,ss(t,b-.1,b+.4));nest(im,t);green(im,t,1 if t>a+.7 else cl((t-a)/.7));
        if t>a+.6:r=((t-a)*1.6)%1;ring(im,OV[0]+3,OV[1],30+10*r,(120,240,180),2)
        v,p=view(im,*keys(t,[(a,(186,170,1.50)),(b,(184,196,1.44)),(e,(170,220,1.30)),(e+.35,(140,196,1.75)),(c['out'],(138,196,1.86))]));hud(v,1,'empty',1,t);LBt(v,t,a+.04,b-.03,'IT TELLS','THE OVARY',None,GRN);LBt(v,t,b,e-.03,'KEEP THAT','HORMONE COMING',None,GOLD);LBt(v,t,e,c['out']-.03,'SO THE','LINING STAYS',None,GRN)
    elif t<c['slow']:
        a,b=c['out'],c['either'];im=twins(t,a);v,p=view(im,*keys(t,[(a,(150,238,1.14)),(c['slow'],(150,246,1.11))]));LBt(v,t,a+.04,b-.03,'FROM OUTSIDE','BOTH LOOK ALIKE',None,GOLD,20);LBt(v,t,b,c['slow']-.03,"SHE'S TIRED",'EITHER WAY',None,GOLD,20)
    elif t<c['age']:
        a=c['slow'];v,p=view(slowthy(t,a),*keys(t,[(a,(150,262,1.55)),(c['age'],(150,250,1.24))]));LBt(v,t,a+.04,c['age']-.03,'HER THYROID','MIGHT BE SLOW',None,BLU)
    elif t<c['dates']:
        a,b=c['age'],c['com'];v,p=view(reasons(t,a,b),*add(keys(t,[(a,(150,300,1.30)),(b+.3,(150,262,1.12)),(c['dates'],(150,250,1.16))]),*shake(t-c['preg'],5)));LBt(v,t,a+.04,b-.03,'BUT AT HER AGE','',None,GOLD,22);LBt(v,t,b,c['dates']-.03,'COMMONEST REASON','IS PREGNANCY',None,GRN,22)
    elif t<c['ask']:
        a,b=c['dates'],c['rule'];v,p=view(dates(t,a,b),*keys(t,[(a,(150,232,1.12)),(c['ask'],(150,240,1.17))]));k=card(v,t-a-.02,'COUNT','HER DATES',176);cross(v,t-b+.02,*k);LBt(v,t,a+.08,c['ask']-.03,"DATES CAN'T",'RULE IT OUT',None,RED)
    elif t<c['cheap']:
        a,b=c['ask'],c['first']
        if t<b-.06:v,p=view(face(t,o=.8,worry=lp(.6,.1,ss(t,a,b)),smile=.4,tired=.7),*keys(t,[(a,(150,236,1.16)),(b,(150,226,1.32))]));LBt(v,t,a+.02,b-.09,'ASK KINDLY','',None,GRN)
        else:im=queue(t,b+.36);v,p=view(im,*add([150,236,1.11],*shake(t-b-.48,9)));v=cuts(v,t,C,[b-.06]);LBt(v,t,b+.02,c['cheap']-.03,'TEST FIRST','',None,GRN,390)
    elif t<c['neg']:
        a,b=c['cheap'],c['mins'];v,p=view(strip(t,a,b,c['neg']),*keys(t,[(a,(168,226,1.22)),(b,(156,226,1.16)),(c['neg'],(150,230,1.14))]));LBt(v,t,a+.03,b-.03,"IT'S CHEAP",'',None,GRN);LBt(v,t,b,c['neg']-.03,'TAKES MINUTES','',None,GRN)
    elif t<c['clues']:
        a,b,e=c['neg'],c['then'],c['other'];im=queue(t,a-9,b+.22,e+.05,ss(t,a+.05,a+.4)+.001);v,p=view(im,*keys(t,[(a,(144,140,1.42)),(b,(150,180,1.24)),(b+.35,(150,236,1.11)),(c['clues'],(150,238,1.12))]));LBt(v,t,a+.03,b-.03,'NEGATIVE?','ONE LINE',None,GOLD);LBt(v,t,b,e-.03,'THEN CHECK','THE THYROID',None,GOLD,388);LBt(v,t,e,c['clues']-.03,'AND THE OTHER','HORMONES',None,GOLD,388)
    elif t<c['beat']:
        a,b,e=c['clues'],c['low'],c['lower'];im=face(t,o=.7,worry=.4,tired=.9,gaze=(0,-.12*ss(t,b,b+.2)));u=ss(t,b,e+.05)
        for j,(s,x,y,an) in enumerate((('TIRED',66,154,24),('COLD',236,154,156),('HAIR',62,398,-52))):
            q=back((t-a-.10-.14*j)/.26,1.8)
            if q<=0 or t<a+.1+.14*j:continue
            r=math.radians(an);tx,ty=FN[0]-24*math.cos(r),FN[1]-20*math.sin(r)+4;an2=lp(an,90,u);ty2=ty+300*max(0,u-.3)
            if j==2:an2=lp(an,90,u)
            tx=lp(tx,FN[0]+(-46,46,0)[j],u);arrow(im,tx-50*(1-q)*math.cos(r),ty2-50*(1-q)*math.sin(r),an2,70,9)
        if t<b+.2:butterfly(im,FN[0],FN[1],1.7,t)
        v,p=view(im,*keys(t,[(a,(150,262,1.18)),(b,(150,266,1.26)),(c['beat'],(150,400,1.30))]))
        for j,(s,x,y) in enumerate((('TIRED',48,196),('COLD',226,196),('HAIR',46,350))):
            if t>a+.1+.14*j and t<b-.02:tagw(v,x,y,s,(178,34,52))
        LBt(v,t,a+.04,b-.03,'ALL THE CLUES','POINTED HERE',None,RED,384);LBt(v,t,b,c['beat']-.03,'SOMEWHERE LOWER','',None,GOLD,30)
    elif t<BACK:
        a=c['beat'];v,p=view(sac(t,a),*keys(t,[(a,(150,240,1.16)),(a+.6,(132,196,2.0)),(BACK,(130,190,2.2))]));LBt(v,t,a+.04,BACK-.03,'THERE MAY BE','A HEARTBEAT',None,GRN)
    else:
        a=BACK;im=room(t-DUR,0,'JAN');v,p=view(im,*keys(t,[(a,(96,196,1.30)),(DUR,(80,168,1.62))]));q=(t-a)/.42
        if q<1:
            w,_=view(sac(t,c['beat']),130,190,2.2);R=300*(1-ss(q,0,1));cx,cy=p(CAL[0]-3,CAL[1]+17);yy,xx=np.mgrid[0:VH,0:VW];d=np.hypot(xx-cx,yy-cy);v[d<R+4]=(255,226,150);v[d<R]=w[d<R]
    return cuts(v,t,C,['thy','look','ov','nop','why','order','some','tells','out','slow','age','dates','ask','cheap','neg','clues','beat'])
if __name__=='__main__':main('quietbeat',frame,DUR,sys.argv)
