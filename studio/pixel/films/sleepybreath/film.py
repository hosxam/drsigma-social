"""Why must this baby wait: the scrub-room lamp says WAIT, his blood has gone alkaline, and the order to breathe is a whisper."""
import sys;sys.path[:0]=['/home/claude/px/vid/sleepybreath','/home/claude/px']
from kit import *
import kit
A_='/home/claude/px/vid/sleepybreath/a/'
_l=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
HK=_l('hook');FC=_l('face');OP=_l('oper');BB=_l('baby');PF=_l('prof');MC=_l('mic');ST_=_l('sto')
C,DUR=cues('sleepybreath',dict(baby=('the baby is',0,-.08),why=('so why',0,-.10),not_=('not today',0,-.08),five=('hes five',0,-.10),musc=('the muscle',0,-.08),thick=('grown too',0,-.10),milk=('and his milk',0,-.10),fix=('she can',0,-.08),look=('but look',0,-.10),every=('every vomit',0,-.08),full=('full of acid',0,-.06),when=('and when acid',0,-.10),swing=('the blood swings',0,-.06),alk=('it turns',0,-.06),brain=('now go',0,-.10),sens=('a sensor',0,-.10),tells=('tells him',0,-.06),list=('and it listens',0,-.10),less=('less acid',0,-.10),bless=('breathe less',0,-.08),so=('so that',0,-.10),whis=('already a',0,-.06),then=('then the',0,-.10),turns=('turns it down',0,-.06),op=('the operation',0,-.10),perf=('goes perfectly',0,-.06),aft=('and afterwards',0,-.10),stop=('just stop',0,-.08),drip=('thats why',0,-.10),first=('goes first',0,-.06),fluid=('fluid',0,-.06),salt=('salt',0,-.06),pot=('potassium',0,-.06),bic=('when his',0,-.10),norm=('back to normal',0,-.06),time=('its time',0,-.10),green=('if the',0,-.10),diff=('thats a different',0,-.08),emer=('that one',0,-.10),back=('the blood comes',0,-.10),wash=('the surgeon washes',0,-.10),this=('and this',0,-.08),nob=('nobody says',0,-.06)),tail=1.0)
c=C;RD=(224,52,74);GN=(24,160,120);GD=(236,160,30);BL=(60,130,230);PUR=(150,80,190)
u8=lambda a:np.clip(a,0,255).astype(np.uint8)
XF=X_.astype(np.float32);YF=Y_.astype(np.float32);BMK=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];RN=np.random.default_rng(11).random((240,6));NZ=noise(H,W,7,21);NL=noise(H,W,30,5)
def sp(im,a,x,y,al=None):
    h,w=a.shape[:2];x0=int(round(x-w/2));y0=int(round(y-h/2));X0,Y0=max(0,x0),max(0,y0);X1,Y1=min(W,x0+w),min(H,y0+h)
    if X1<=X0 or Y1<=Y0:return
    q=a[Y0-y0:Y1-y0,X0-x0:X1-x0];m=q[...,3]>0
    if al is not None and al<1:m&=BMK[Y0:Y1,X0:X1]<al
    im[Y0:Y1,X0:X1][m]=q[...,:3][m]
def pin(im,a,ax,ay,x,y,sc=1.,rot=0.,sh=0,al=None):
    M_=cv2.getRotationMatrix2D((ax,ay),rot,sc);M_[0,2]+=x-ax;M_[1,2]+=y-ay;q=cv2.warpAffine(a,M_,(W,H),flags=0);m=q[...,3]>0
    if sh:s=np.roll(np.roll(m,sh,0),sh//2,1);im[s]=(im[s]*.62).astype(np.uint8)
    if al is not None and al<1:m&=BMK<al
    im[m]=q[...,:3][m]
rg=lambda d:np.dstack([d['im'],(d['m']*255).astype(np.uint8)])
for k in BB:BB[k]['a']=rg(BB[k])
def _ball(r,p,ol):
    n=2*r+5;y,x=np.mgrid[:n,:n]-r-2.;d=np.hypot(x,y);a=np.zeros((n,n,4),np.uint8);a[d<=r+1.2]=(*ol,255);k=d<=r+.2;q=np.clip(.80-np.hypot(x+r*.35,y+r*.40)/(r+.5)*.52+(B8[:n%9 or 8].mean()*0),0,.99);b=np.tile(B8,(n//8+1,n//8+1))[:n,:n];a[k,:3]=p[np.clip(np.floor(q*len(p)+b*.7),0,len(p)-1).astype(int)][k];h=(np.hypot(x+r*.38,y+r*.42)<max(.8,r*.24))&k;a[h,:3]=255;return a
for _n,_p,_o in(('acid','8c4c04 c07a10 e6a820 fccc44 ffe884 fffac8',(84,34,10)),('milk','a49cbc c8c4d6 e4e0ec f4f2f8 ffffff',(118,104,150)),('k','441a7a 6830ac 8e52d2 b27eea d2acf8 eed8fe',(34,10,70)),('h2o','0c4a80 1a74b0 389cd4 6cc2ec a8e2fa dcf6ff',(6,36,76))):
    for _r in(3,5,7,10,15,22):MC[_n][_r]=_ball(max(2,int(round(_r*.86))),hx(_p),_o)
def br6(t,per=2.4):return int(((t/per)%1)*6)
def dust(im,t,n=18,col=(255,240,224)):
    for i in range(n):x=int((RN[i,0]*W+t*6*(1+RN[i,1]))%W);y=int((RN[i,2]*H-t*7+5*math.sin(t+i))%H);im[y,x:x+1+(i%4==0)]=col
# ------------------------------------------------ the gauge: a dial for the blood, a line for the breath
def ph(t):
    if t<c['when']:return .5
    if t<c['drip']:return lp(.5,.92,ss(t,c['when']+.45,c['alk']+.35))
    return lp(.92,.5,ss(t,c['bic']+.05,c['norm']+.45))
def amp(t):
    if t<c['drip']:
        a=1-.42*ss(t,c['less'],c['bless']+.4)-.18*ss(t,c['so'],c['whis']+.2)-.22*ss(t,c['then']+.3,c['turns']+.5);return max(0,a*(1-ss(t,c['stop']-.35,c['stop']+.12)))
    return .40+.60*ss(t,c['bic']+.2,c['time']+.3)
DR=np.array([(255,140,60),(250,200,80),(80,220,150),(110,150,255),(150,96,255)],float)
def hud(v,t,t0):
    y=int(lp(-84,22,ss(t,t0,t0+.22)));x,w,h=11,248,66
    if y<-80:return
    y0=max(0,y);v[max(0,y+3):y+h+3,x+3:x+w+3]=(10,6,18);v[max(0,y-2):y+h+2,x-2:x+w+2]=(20,12,30);v[y0:y+h,x:x+w]=(44,26,58);v[y0:max(0,y+2),x:x+w]=(214,170,200)
    if y<4:return
    cx,cy=x+46,y+54;yy,xx=np.mgrid[y+6:y+60,x+4:x+90];r=np.hypot(xx-cx,yy-cy);an=np.clip(1-np.arctan2(cy-yy,xx-cx)/math.pi,0,1);k=(r>28)&(r<40)&(yy<=cy);sg=np.floor(an*15)/15+.033;col=np.stack([np.interp(sg,np.linspace(0,1,5),DR[:,i]) for i in range(3)],-1);gap=np.abs((an*15)%1-.5)>.42;S_=v[y+6:y+60,x+4:x+90];S_[(r>26)&(r<42)&(yy<=cy+2)]=(16,10,26);S_[k&~gap]=col[k&~gap].astype(np.uint8);S_[k&~gap&(r>37)]=u8(col[k&~gap&(r>37)]*.6+100)
    p=ph(t);a=math.pi*(1-(.06+.88*p))+.018*math.sin(t*9);q=(int(round(cx+35*math.cos(a))),int(round(cy-35*math.sin(a))));cv2.line(v,(cx,cy),q,(16,10,26),5);cv2.line(v,(cx,cy),q,(255,250,240),2);cv2.circle(v,(cx,cy),5,(16,10,26),-1);cv2.circle(v,(cx,cy),3,(255,250,240),-1)
    al=p>.66;txt(v,(x+100,y+16),'ALKALINE' if al else 'NORMAL',VT(32),(178,160,255) if al else (110,236,170),'lm');txt(v,(x+w-8,y+10),'BLOOD',SK,(214,190,220),'rm')
    X0,X1,ym=x+100,x+w-8,y+46;v[ym-15:ym+16,X0:X1]=(16,10,26);txt(v,(X1-3,ym-9),'BREATH',SK,(150,190,220),'rm');P=[];n=X1-X0
    for i in range(0,n,1):T=t-(n-i)/n*4.6;P.append((X0+i,int(round(ym+5-8.5*amp(T)*math.sin(T*3.6)))))
    A=amp(t);cc=(110,230,255) if A>.75 else (255,206,90) if A>.12 else (255,96,110);cv2.polylines(v,[np.array(P,np.int32)],False,tuple(int(q*.4) for q in cc),4);cv2.polylines(v,[np.array(P,np.int32)],False,cc,2);cv2.circle(v,P[-1],3,(255,255,255),-1)
# ------------------------------------------------ scrub room
RWM=hx('6ab0dc 98d0ee c6e8f8 e8f8ff ffffff')
def water(im,t,x,y0,y1,w=6,al=.80):
    k=(YF>y0)&(YF<y1)&(np.abs(XF-x-1.1*np.sin(YF/9-t*16))<w+(YF-y0)*.018);v=.52+.30*np.sin((XF-x)/2.0+np.sin(YF/14-t*20)*1.3)+.12*np.sin(YF/5-t*34);b=ramp(np.clip(v,0,.99),RWM,.9);im[k]=u8(im[k]*(1-al)+b[k]*al)
def drops(im,t,x,y,n,seed,spread=46,g=150,col=(214,242,255)):
    for i in range(n):
        r=RN[(i+seed)%240];z=(t*1.5+r[3])%1;vx=(r[0]-.5)*2*spread;X=x+vx*z;Y=y-(26+44*r[1])*z*1.6+g*z*z
        if 0<X<W-2 and 0<Y<H-2:cv2.circle(im,(int(X),int(Y)),2 if i%3 else 3,(60,110,160),-1);cv2.circle(im,(int(X),int(Y)),1 if i%3 else 2,col,-1)
def foam(im,t,x,y,n,sx,sy,k=1.):
    for i in range(n):
        r=RN[(i*3+7)%240];a=x+(r[0]-.5)*2*sx+1.5*math.sin(t*9+i);b=y+(r[1]-.5)*2*sy+1.5*math.cos(t*8+i);q=(2+5*r[2])*k
        if q>1.6:cv2.circle(im,(int(a),int(b)),int(q)+1,(120,140,180),-1);cv2.circle(im,(int(a),int(b)),int(q),(236,246,255),-1);im[int(b-q*.4):int(b-q*.4)+1,int(a-q*.4):int(a)]=255
(SX0,SY0),(SX1,SY1)=HK['pt']['sign'];SX0,SY0,SX1,SY1=[int(round(q)) for q in(SX0,SY0,SX1,SY1)]
def sign(im,word,k,col):
    """the lamp panel; k = how lit"""
    if k<=0:
        s=im[SY0:SY1,SX0:SX1];txt(im,((SX0+SX1)//2,(SY0+SY1)//2+1),word,VT(64) if 0 else VT(48),(98,80,92),'mm');return
    y,x=np.mgrid[SY0:SY1,SX0:SX1];d=np.maximum(np.abs(x-(SX0+SX1)/2)/((SX1-SX0)/2),np.abs(y-(SY0+SY1)/2)/((SY1-SY0)/2));b=np.clip(1.12-.38*d**2+.03*NZ[SY0:SY1,SX0:SX1],0,1.15)[...,None]*np.array(col);im[SY0:SY1,SX0:SX1]=u8(im[SY0:SY1,SX0:SX1]*(1-k)+b*k)
    e=u8(np.array((74,60,70))*(1-k)+np.array((255,250,240))*k);w_=cv2.resize(_word(word),None,fx=1.5,fy=1.25,interpolation=0);h,w=w_.shape;Y0=(SY0+SY1)//2-h//2;X0=(SX0+SX1)//2-w//2;m=w_>0;s=im[Y0+2:Y0+h+2,X0+2:X0+w+2];s[m]=u8(np.array(col)*.45);s=im[Y0:Y0+h,X0:X0+w];s[m]=e
_W={}
def _word(w):
    if w not in _W:
        a=np.zeros((60,220,3),np.uint8);txt(a,(110,30),w,VT(48),(255,255,255),'mm');m=a[...,0]>120;ys,xs=np.nonzero(m);_W[w]=(m[ys.min():ys.max()+1,xs.min():xs.max()+1]*255).astype(np.uint8)
    return _W[w]
def glow(a,red,k,col=(210,30,40)):
    return a if k<=0 else u8(a*(1-.16*k)+np.minimum(red,1.)[...,None]*np.array(col)*.42*k)
def scrub(t,i,sk,word,col,scol,wat=True,fo=1.):
    d=HK['L'][i];im=glow(d['im'].copy(),d['red'],sk,scol);sign(im,word,sk,col)
    if wat:
        tx,ty=HK['pt']['tap'];open_=i>=3;yb=418 if open_ else 312;water(im,t,tx-1,ty+4,yb,5+(1 if open_ else 0));
        if not open_:foam(im,t,150,322,34,34,24,fo);water(im,t,142,330,418,9,.5);drops(im,t,150,316,26,0,64)
        else:drops(im,t,tx,414,14,3,30,120)
        for s in(-1,1):
            for j in range(3):z=(t*1.1+j*.33+(s>0)*.17)%1;X=150+s*(62-4*j);Y=lp(372,418,z*z);cv2.circle(im,(int(X),int(Y)),2,(60,110,160),-1);cv2.circle(im,(int(X),int(Y)),1,(214,242,255),-1)
        foam(im,t,150,419,26,120,3,.7)
    return im
REDS=(236,40,52);GRNS=(40,190,110)
def hook(t):
    k=ss(t,.33,.42);turn=t>.62;im=scrub(t,3 if turn else (0,2,1,2)[int(t*7)%4],k,'WAIT',REDS,(230,30,40))
    if t<.40:drops(im,t+.3,150,300,40,40,110,110)
    v,p=view(im,*keys(t,[(0,(150,232,1.135)),(.36,(150,230,1.13)),(.62,(150,224,1.11)),(c['baby'],(150,222,1.14))]));LB(v,t,.04,c['baby']-.03,'THE SURGEON','IS READY',None,GD);return v
# ------------------------------------------------ baby on the trolley
def trolley():
    n=noise(H,W,26,4)+.5*noise(H,W,9,5);im=ramp(np.clip(.40+.05*n+.0007*(260-YF),0,.99),hx('2a1a34 402846 5c3c5c 7a5470 9a7084 ba9098'),.9);T=((np.abs((XF+NZ)%46)<1.4)|(np.abs((YF+NZ)%46)<1.4));im[T]=u8(im[T]*.72)
    r=np.hypot(np.maximum(np.abs(XF-150)-108,0),np.maximum(np.abs(YF-250)-176,0));k=(r<34);im[np.roll(np.roll(k,10,0),6,1)&~k]=u8(im[np.roll(np.roll(k,10,0),6,1)&~k]*.5);ST2=hx('20283a 48546a 808ea2 bec8d4 f2f6f8 ffffff');im[k]=ramp(np.clip(.62-.0011*(XF+YF-400)+.2*(r>30),0,.99),ST2,.9)[k];k2=r<25;v=.66+.05*n+.035*np.sin((XF*.7+YF)/12+n*2)+.0004*(300-YF);im[k2]=ramp(np.clip(v,0,.99),hx('5a4a26 86702f b89c48 dcc46c f2e29a fcf4c8 fffce8'),.9)[k2]
    st=k2&(np.hypot((XF+17*(np.floor(YF/34)%2))%34-17,YF%34-17)<2.6);im[st]=(120,170,214);e=np.abs(r-25)<1;im[e]=(26,24,44);e=np.abs(r-34)<1;im[e]=(20,16,34);return im
TRO=trolley()
def babysc(t):
    a,e=c['baby'],c['why'];im=TRO.copy();b=BB['dia%d'%br6(t)];pin(im,b['a'],150,260,152,262,1.02,0,9);k=BMK<np.clip(.42-np.hypot(XF-300,YF)/520,0,.4);im[k]=u8(im[k]*.70+np.array([230,40,50])*.30);dust(im,t)
    v,p=view(im,*keys(t,[(a,(150,256,1.13)),(e,(134,240,1.30))]));LB(v,t,a+.02,e-.03,'THE BABY IS HERE','',None,GD);return v
def why(t):
    a,m,e=c['why'],c['not_']-.42,c['five']
    if t<m:
        q=t-a;i=2 if .52<q<.62 else 1 if .46<q<.68 else 0;d=FC[i];im=glow(d['im'].copy(),d['red'],.85+.15*math.sin(t*3),(240,30,44));im[~d['m']]=(40,20,30);v,p=view(im,*keys(t,[(a,(150,246,1.12)),(m,(152,240,1.30))]))
    else:
        i=4 if .5<t-m<.62 else 3;im=scrub(t,i,1.,'WAIT',REDS,(230,30,40));v,p=view(im,*keys(t,[(m,(150,244,1.13)),(c['not_'],(150,150,1.40)),(c['not_']+.35,(150,140,1.42)),(e,(150,142,1.46))]))
    LB(v,t,a+.03,e-.03,'SO WHY','NOT TODAY?',None,RD);return v
def awake(t):
    a,e=c['five'],c['musc'];im=TRO.copy();q=(t-a);n='wake2' if .72<q<.76 or .84<q<.88 else 'big0' if .76<=q<=.84 else 'wake0';pin(im,BB[n]['a'],150,260,150,268,1.,1.2*math.sin(t*2.2),9);dust(im,t);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(a+.7,(150,262,1.16)),(e,(160,300,1.42))]));LB(v,t,a+.02,e-.03,'5 WEEKS OLD','',None,GD);return v
# ------------------------------------------------ stomach
SBG=bgd('140a24 24103a 3a1a50 542a68 6e3c7c',8,(110,170,150)).astype(np.uint8)
def _reg(d):
    from scipy.spatial import cKDTree
    q=np.stack([XF.ravel(),YF.ravel()],1);db=cKDTree(d['B'][d['L']>.028]).query(q)[0].reshape(H,W);de=cKDTree(d['E'][:34]).query(q)[0].reshape(H,W);dd=cKDTree(d['D']).query(q)[0].reshape(H,W);dp=cKDTree(d['B'][d['L']<=.028]).query(q)[0].reshape(H,W);g=np.argmin(np.stack([db,de,dd,dp]),0);px_=d['B'][int(np.argmin(np.abs(d['L']-.020)))][0];d['sto']=d['lum'].copy()&((g==0)|(g==3))&(XF>px_);d['eso']=d['lum']&(g==1);d['duo']=d['lum']&((g==2));o=d['im'].copy();o[~d['m']]=SBG[~d['m']];d['bg']=o
for d in [ST_['wide'],ST_['norm']]+ST_['pyl']:_reg(d)
ST_['norm']['all']=ST_['norm']['lum']&~ST_['norm']['eso']
MLK=hx('9a94b4 c0bccc dcd8e4 f0eef4 fcfbfa ffffff')
def milkfill(im,mask,lev,t,k=.92,pal=None):
    y=lev+2.4*np.sin(XF/11+t*5)+1.2*np.sin(XF/5-t*7);m=mask&(YF>y);v=.62+.10*NZ+.09*np.sin(XF/13+YF/17+t*2+NL)-.0008*(YF-lev);b=ramp(np.clip(v,0,.99),MLK if pal is None else pal,.9);q=m&(BMK<k);im[q]=b[q];e=mask&(np.abs(YF-y)<1.3);im[e]=(255,255,255) if pal is None else pal[-1]
def along(P,q):i=np.clip(q,0,1)*(len(P)-1);j=int(min(i,len(P)-2));return P[j]+(P[j+1]-P[j])*(i-j)
def nrm(P,q):i=int(np.clip(q,0,1)*(len(P)-2));d=P[i+1]-P[i];d=d/(np.linalg.norm(d)+1e-6);return np.array([-d[1],d[0]])
WD_=ST_['wide'];_lv=np.nonzero(WD_['sto'].any(1))[0];LT,LBt=_lv.min(),_lv.max()
def inside(t,surge=0.,acid=0.,up=None,d=None,lev=None):
    """the opened stomach; surge pushes the milk about, up = clock of what flies back up the gullet"""
    d=d or WD_;im=d['bg'].copy();l=lp(LT+74,LT+52,.5+.5*math.sin(t*2.2)) if lev is None else lev;l-=30*surge;milkfill(im,d['sto'],l,t);n=26
    for i in range(n):                              # curds and acid drifting in the milk
        r=RN[i+20];x=165+r[0]*118+5*math.sin(t*1.9+i);y=lp(l+12,LBt-10,r[1])+4*math.cos(t*2.3+i);xi,yi=int(cl(x,0,W-1)),int(cl(y,0,H-1))
        if not d['sto'][yi,xi]:continue
        if i%2==0 and acid>r[2]*.6:sp(im,MC['acid'][7 if i%4 else 5],x,y)
        elif i%2:sp(im,MC['milk'][5 if i%3 else 3],x,y)
    if up is not None:
        P=np.concatenate([d['B'][60:][::-1][8:],d['E'][::-1]])
        for i in range(44):
            r=RN[i+70];z=up*(1.0+.35*r[0])*1.15-r[1]*.95 if up<9 else (((up-9)*(.62+.2*r[0])+r[1])%1.04 if (up-9)*.8>r[1]*.9-.05 else -1)
            if not 0<z<1.05:continue
            q=along(P,z)+nrm(P,z)*(r[2]-.5)*(26*max(0,1-z*2.2)+11);go=i%5<3 and acid>0;sp(im,MC['acid' if go else 'milk'][5 if i%3 else 7],q[0],q[1])
    return im
def ring(v,x,y,r,t,col=(120,236,255)):cv2.circle(v,(int(x),int(y)),int(r+2*math.sin(t*7)),(16,10,30),5);cv2.circle(v,(int(x),int(y)),int(r+2*math.sin(t*7)),col,2)
def muscle(t):
    a,b,e=c['musc'],c['thick'],c['milk'];P0=WD_['B'][16]
    if t<b-.12:
        im=inside(t);v,p=view(im,*keys(t,[(a,(150,240,1.13)),(a+.45,(150,250,1.15)),(b-.12,(P0[0]+14,P0[1]-4,2.15))]));x,y=p(*P0);
        if t>a+.35:ring(v,x,y,lp(60,27,ss(t,a+.35,a+.7))*1.4,t)
        LB(v,t,a+.02,b-.15,'THE MUSCLE AT','THE WAY OUT',None,RD);return v
    k=ss(t,b+.02,b+.75);d=ST_['pyl'][int(round(k*5))];im=d['bg'].copy();milkfill(im,d['sto'],150,t);
    for i in range(16):r=RN[i+20];sp(im,MC['milk'][7 if i%3 else 10],205+r[0]*90+4*math.sin(t*2+i),270+r[1]*110+4*math.cos(t*2+i)) if d['sto'][int(270+r[1]*110),min(299,int(205+r[0]*90))] else None
    m=d['mus']&(BMK<.30*(.5+.5*math.sin(t*6)));im[m]=u8(im[m]*.75+np.array([255,70,60])*.25);v,p=view(im,*keys(t,[(b-.12,(150,232,1.16)),(e,(150,232,1.30))]));LB(v,t,b-.08,e-.03,'HAS GROWN','TOO THICK',None,RD);return v
def flyback(t):
    a,e=c['milk'],c['fix'];q=(t-a)/(e-a);s=max(0,math.sin(q*math.pi*2))*.8;im=inside(t,s,0,up=q*1.25);v,p=view(im,*keys(t,[(a,(140,300,1.45)),(a+.55,(150,262,1.14)),(e,(140,206,1.32))]));LB(v,t,a+.02,e-.03,'HIS MILK KEEPS','FLYING BACK',None,RD);return v
def fixit(t):
    a,e=c['fix'],c['look'];d=ST_['pyl'][5];im=d['bg'].copy();milkfill(im,d['sto'],150,t);k=ss(t,a+.12,a+.50);P=d['B'][8:26]-np.array([0,34]);n=int(k*(len(P)-1))+1
    for i in range(0,n-1):
        if i%3<2:cv2.line(im,tuple(P[i].astype(int)),tuple(P[i+1].astype(int)),(16,20,40),6);cv2.line(im,tuple(P[i].astype(int)),tuple(P[i+1].astype(int)),(130,246,255),3)
    v,p=view(im,*keys(t,[(a,(150,232,1.30)),(e,(140,222,1.42))]))
    if t>a+.45:tick(v,206,96,t-a-.45)
    LB(v,t,a+.02,e-.03,'SHE CAN FIX THAT','',None,GN);return v
def tick(v,x,y,q,r=19):
    k=int(r*ss(q,0,.14))
    if k<3:return
    cv2.circle(v,(x,y+2),k+3,(8,20,24),-1);cv2.circle(v,(x,y),k+1,(8,40,34),-1);cv2.circle(v,(x,y),k,(30,184,126),-1)
    if k>r-3:
        s=r/15;cv2.polylines(v,[np.array([(x-7*s,y),(x-2*s,y+6*s),(x+8*s,y-6*s)],np.int32)],False,(255,255,255),4)
def losing(t):
    a,f,e=c['look'],c['full'],c['when'];q=(t-a)/(e-a);im=inside(t,.6*max(0,math.sin((t-a)*4.4)),1.,up=9+(t-a-.30)*1.25 if t>a+.35 else None)
    v,p=view(im,*keys(t,[(a,(200,262,1.9)),(a+.7,(190,250,1.62)),(c['every'],(160,240,1.2)),(e,(120,140,1.9))]));hud(v,t,a+.05);LB(v,t,a+.02,c['every']-.03,"LOOK WHAT","HE'S LOSING",None,GD);LB(v,t,c['every'],e-.03,'EVERY VOMIT','IS FULL OF ACID',None,GD);return v
# ------------------------------------------------ flying along the inside of a vessel
_cx,_cy=150.,236.
RR=np.hypot((XF-_cx)*1.05,(YF-_cy)*.92)+1e-3;TH=np.arctan2(YF-_cy,XF-_cx)
PW=hx('1a0414 3a0a20 641428 902432 b83c42 d86256 f09078 fcc4a4 ffe8d0');PA=hx('100626 220e44 3a1c6a 543094 704cb8 9070d4 b498e8 d6c4f6 f2eafe')
def tunnel(t,k):
    z=26./RR+t*.55;u=TH/(2*math.pi)*9;row=np.floor(z*2.4);uu=(u+.5*(row%2))%1;vv=(z*2.4)%1;ce=np.minimum(np.minimum(uu,1-uu)*(RR*.7/ 26+.3)*3.2,np.minimum(vv,1-vv)*3.2);nu=np.hypot((uu-.5)*1.4,(vv-.5))<.17
    v=.09+.0034*np.minimum(RR,190)+.05*NZ+.07*np.clip(ce,0,1)-.07-.10*np.sin(TH+2.3)*np.clip(RR/160,0,1)+.05*np.sin(z*3+NL);v=np.where(nu,v+.10,v);v=np.where((ce<.14)&(RR>30),v-.09,v);v=np.clip(v,0,.99)
    a=ramp(v,PW,.9)
    if k<=0:return a
    b=ramp(v,PA,.9)
    if k>=1:return b
    m=(BMK+0*NL)<k;a[m]=b[m];return a
def fly(im,t,items,spd=.42,seed=0):
    """things in the stream grow as they come towards us. items: (kind, how many, chance shown 0..1)"""
    L=[]
    for j,(kind,n,kk) in enumerate(items):
        for i in range(n):
            r=RN[(i*7+j*31+seed)%240]
            if r[4]>=kk:continue
            z=(t*spd*(.8+.4*r[1])+r[0])%1;d=1/(1.12-z);R=(26+60*r[2])*d*.95;a=r[3]*6.283+.3*math.sin(t*.8+i);L.append((z,kind,i,_cx+R*math.cos(a)*.95,_cy+R*math.sin(a)*1.08,d))
    for z,kind,i,x,y,d in sorted(L):
        if not(-50<x<W+50 and -50<y<H+50):continue
        al=min(1,z*6)
        if kind=='r':s=(9,15,24,36)[int(np.digitize(d,(1.5,2.6,4.6)))];sp(im,MC['r'][s][int(t*4*(.6+RN[i,5])+i)%10],x,y,al)
        elif kind=='salt':sp(im,MC['salt'][(4,6,9,14)[int(np.digitize(d,(1.5,2.6,4.6)))]][int(t*5+i)%6],x,y,al)
        else:sp(im,MC[kind][(3,5,7,10,15)[int(np.digitize(d,(1.3,2,3.2,5)))]],x,y,al)
def blood(t):
    a,s,b,e=c['when'],c['swing'],c['alk'],c['brain'];k=ss(t,s,b+.3);im=tunnel(t,k);fly(im,t,[('r',22,1.),('acid',34,1-.93*ss(t,a+.1,b+.1))])
    if t<b+.2:                                   # acid pulled out towards us
        for i in range(12):
            r=RN[i+150];z=(t-a-.1-r[0]*1.7)/.7
            if 0<z<1:x=_cx+(r[1]-.5)*150*(1+z*1.3);y=lp(300,-20,z**1.5);sp(im,MC['acid'][(10,15,22)[min(2,int(z*3))]],x,y)
    v,p=view(im,*keys(t,[(a,(150,250,1.5)),(a+.5,(150,254,1.14)),(e,(150,250,1.2))]));hud(v,t,-9);LB(v,t,a+.02,s-.03,'WHEN ACID LEAVES','',None,GD);LB(v,t,s,b-.03,'THE BLOOD SWINGS','THE OTHER WAY',None,BL);LB(v,t,b,e-.03,'IT TURNS','ALKALINE',None,PUR);return v
def normal(t):
    a,n,m,e=c['bic'],c['norm'],c['time'],c['green']
    if t>=m:return order(t,'time')
    im=tunnel(t,1-ss(t,a+.15,n+.3));k=ss(t,a,n+.4);fly(im,t,[('r',22,1.),('acid',34,.07+.93*k),('h2o',16,.8),('salt',12,.8),('k',12,.8)]);v,p=view(im,*keys(t,[(a,(150,250,1.14)),(m,(150,252,1.26))]));hud(v,t,-9);LB(v,t,a+.02,m-.03,'BICARBONATE','BACK TO NORMAL',None,GN);return v
# ------------------------------------------------ him as glass: brain, wire, breathing muscle
PB=bgd('0a1030 121c4c 1c2e6c 2a448c 3a5ca4',6,(150,200,150)).astype(np.uint8)
O2=lambda x,y:(150+((x-150)/108-.25)*92,260-((260-y)/108-.30)*92)            # first sketch pixels -> this bake
def glassbase(o,i,br_=1.):
    g=o['gl'][i];im=PB.copy();m=g['m'];b=np.clip(.22+.55*g['l']+.05*NZ,0,.99);q=ramp(b,hx('0c1640 162660 223c84 3056a6 4676c4 6c9cde'),.9);im[m]=q[m];k=o['cord']['m'];im[k]=u8(o['cord']['im'][k]*.86)
    if o['lu']:l=o['lu'][i];im[l['m']]=l['im'][l['m']]
    im[o['br']['m']]=u8(o['br']['im'][o['br']['m']]*.72+np.array([10,14,50])*.28);s=o['st']['m'];im[s]=o['st']['im'][s]
    f=g['f'];k=m&(f>.10);w=np.clip(f*.80,0,.85)[...,None];q=u8(im*(1-w)+np.array([150,226,255])*w);im[k]=q[k];return im
PA_=PF['all'];GB=[glassbase(PA_,i) for i in range(len(PA_['gl']))]
def wirepath(o,i):
    j=int(np.argmin(np.hypot(*(o['cp']-o['np'][i][0]).T)));return np.concatenate([[o['sens']],o['cp'][3:j],o['np'][i]]).astype(np.float32)
WP=[wirepath(PA_,i) for i in range(len(GB))]
def breathk(t,per):q=(t/per)%1;return ss(q,.34,.62)*(1-ss(q,.70,1.0))
def order(t,mode):
    """the order goes from the sensor down to the breathing muscle. strength s sets pulses, lungs and glow"""
    s=dict(go=1.,less=amp(t),so=amp(t),then=amp(t),time=1.)[mode];per=1.25;tb=t-c[dict(go='sens',less='bless',so='bless',then='bless',time='time')[mode]]+.02;k=breathk(tb,per)*(s**1.1);i=int(round(k*(len(GB)-1)));im=GB[i].copy();P=WP[i]
    cv2.polylines(im,[P.astype(np.int32)],False,(60,30,20),4);cv2.polylines(im,[P.astype(np.int32)],False,(214,160,60) if s>.5 else (150,120,90),2);q=((tb/per)%1)/.42
    if q<1.1:
        for j in range(int(2+7*s)):
            z=q-j*.045
            if 0<=z<=1:x,y=along(P,z);r=max(1,int(round((5.2-j*.5)*(.30+.70*s))));cv2.circle(im,(int(x),int(y)),r+1,(120,60,10) if s>.3 else (70,60,80),-1);cv2.circle(im,(int(x),int(y)),r,(255,244,170) if j==0 else (255,206,80),-1)
    sx,sy=PA_['sens'];r=4+4*max(0,1-q*3)*s;cv2.circle(im,(int(sx),int(sy)),int(r)+2,(10,40,50),-1);cv2.circle(im,(int(sx),int(sy)),int(r),(120,255,232),-1);m=PA_['lu'][i]['m']&(BMK<.34*k);im[m]=u8(im[m]*.7+np.array([255,190,190])*.3)
    if k>.05:                                     # air coming in at the nose
        for j in range(12):
            z=((t*1.6+RN[j,0])%1);x,y=O2(lp(330,290,z),186+(RN[j,1]-.5)*26*(1-z*.6))
            if RN[j,2]<s:cv2.line(im,(int(x),int(y)),(int(x+6),int(y)),(214,244,255),1)
    return _ordview(im,t,mode,s,P)
def maskon(im,t,k):
    """clear cup over nose and mouth, a soft violet mist goes in and up"""
    dx=lp(70,0,ss(t,c['then'],c['then']+.35));pts=np.array([O2(*q) for q in((268,150),(284,150),(306,170),(318,190),(316,212),(296,238),(270,246),(262,226),(258,190))]);dx-=9;pts=(pts+[dx,0]).astype(np.int32);m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[pts],1);m=m>0;im[m&(BMK<.40)]=u8(im[m&(BMK<.40)]*.5+np.array([200,230,250])*.5);cv2.polylines(im,[pts],True,(16,20,44),4);cv2.polylines(im,[pts],True,(214,240,252),2);x0,y0=O2(318,202);x0=int(x0+dx);y0=int(y0);q=[np.array([(x0,y0),(x0+14,y0+4),(x0+30,y0+22),(W+10,y0+60)],np.int32)];cv2.polylines(im,q,False,(16,20,44),13);cv2.polylines(im,q,False,(110,160,196),9);cv2.polylines(im,[q[0]-[0,3]],False,(190,226,240),2)
    P=np.array([O2(*q) for q in((310,196),(292,188),(262,184),(230,188),(206,204),(186,196),(166,176),(156,160))],np.float32)
    for i in range(int(60*k)):
        r=RN[(i*3)%240];z=(t*.62+r[0])%1;q=along(P,z);x=q[0]+(r[1]-.5)*(10+44*z);y=q[1]+(r[2]-.5)*(10+44*z);rr=int(3+6*r[3]);q2=(np.hypot(XF-x,YF-y)<rr)&(BMK<.46);im[q2]=u8(im[q2]*.35+np.array([216,184,255])*.65)
def _ordview(im,t,mode,s,P):
    S0=PA_['sens']
    if mode=='go':
        a,b,e=c['sens'],c['tells'],c['list'];v,p=view(im,*keys(t,[(a,(S0[0]+16,S0[1]+2,2.3)),(a+.4,(S0[0]+16,S0[1]+4,2.2)),(b+.35,(152,284,1.12)),(e,(152,286,1.14))]));hud(v,t,-9);x,y=p(*S0)
        if t<b+.1:ring(v,x,y,16,t)
        LB(v,t,a+.02,b-.03,'A SENSOR','',None,GN);LB(v,t,b,e-.03,'TELLS HIM','WHEN TO BREATHE',None,GD);return v
    if mode=='less':a,e=c['bless'],c['so'];v,p=view(im,*keys(t,[(a,(150,284,1.12)),(e,(150,290,1.17))]));hud(v,t,-9);LB(v,t,a+.02,e-.03,'BREATHE LESS','',None,BL);return v
    if mode=='so':a,b,e=c['so'],c['whis'],c['then'];v,p=view(im,*keys(t,[(a,(146,294,1.20)),(e,(140,290,1.36))]));hud(v,t,-9);LB(v,t,a+.02,e-.03,'THE ORDER IS','ALREADY A WHISPER',None,BL);return v
    if mode=='then':
        a,b,e=c['then'],c['turns'],c['op'];maskon(im,t,ss(t,a+.25,b+.4));v,p=view(im,*keys(t,[(a,(172,262,1.28)),(a+.4,(174,262,1.30)),(e,(168,268,1.22))]));hud(v,t,-9);LB(v,t,a+.02,b-.03,'THE ANAESTHETIC','',None,PUR);LB(v,t,b,e-.03,'TURNS IT DOWN','AGAIN',None,PUR);return v
    a,e=c['time'],c['green'];v,p=view(im,*keys(t,[(a,(150,288,1.18)),(e,(150,284,1.12))]));hud(v,t,-9);tick(v,232,116,t-a-.18,16);LB(v,t,a+.02,e-.03,"IT'S TIME",'',None,GN);return v
def tobrain(t):
    """from his belly up into the head"""
    a,e=c['brain'],c['sens'];im=GB[int(round(breathk(t-a+.5,1.5)*(len(GB)-1)))].copy();P=WP[0];cv2.polylines(im,[P.astype(np.int32)],False,(60,30,20),4);cv2.polylines(im,[P.astype(np.int32)],False,(214,160,60),2);r=np.random.default_rng(4)
    Q=np.array([O2(*q) for q in bez([(168,520),(172,430),(196,340),(190,280),(178,236)],20).tolist()+bez([(178,236),(172,212),(164,196)],8).tolist()],np.float32);cv2.polylines(im,[Q.astype(np.int32)],False,(40,8,30),17);cv2.polylines(im,[Q.astype(np.int32)],False,(168,44,62),13);cv2.polylines(im,[(Q-[3,0]).astype(np.int32)],False,(222,98,98),2)
    for i in range(16):z=(t*.85+i/16)%1;q=along(Q,z);sp(im,MC['r'][9][int(t*6+i)%10],q[0]+(RN[i,1]-.5)*3,q[1])
    S0=PA_['sens'];v,p=view(im,*keys(t,[(a,(150,400,1.9)),(a+.75,(150,262,1.35)),(e,(S0[0]+16,S0[1]+2,2.3))]));hud(v,t,-9);LB(v,t,a+.02,e-.03,'UP TO HIS BRAIN','',None,GD);return v
# ------------------------------------------------ the cell that listens
def _nbg():
    n=NL;v=.36+.10*n+.05*NZ;im=ramp(np.clip(v,0,.99),hx('1a0a2c 2c1244 44205e 5e327a 784a92 9468aa'),.9)
    for i in range(16):                          # faint neighbours
        x,y=RN[i,0]*W,150+RN[i,1]*360;q=np.hypot((XF-x),(YF-y)*1.2)<16+14*RN[i,2];im[q&(BMK<.5)]=u8(im[q&(BMK<.5)]*.75+np.array([40,70,110])*.35)
    y=118+7*np.sin(XF/46);k=YF<y;c2=.42-.004*np.abs(YF-96)+.05*NZ;im[k]=ramp(np.clip(c2+.12,0,.99),PW,.9)[k];d=np.abs(YF-y);im[d<7]=ramp(np.clip(.72-.05*np.abs(YF-y+2)+.04*NZ,0,.99),PW,.9)[d<7];im[(d>6.4)&(d<7.6)]=(30,6,24);q=np.hypot(((XF+20)%74-37)/13,(YF-y+1)/3.4)<1;im[q]=(110,40,96);return im
NBG=_nbg();NBA=u8(NBG*np.array([.80,.80,1.10])+np.array([0,0,14]));CU=np.array(MC['cups']);AX=np.array(MC['ax']);CSH=MC['cell'][...,3]>0
def cellsc(t):
    a,l,e=c['list'],c['less'],c['bless'];k=ss(t,l,l+.55);im=NBG.copy();m=BMK<k*.9;im[m]=NBA[m];n=1-.88*k
    for i in range(9):r=RN[i+12];sp(im,MC['r'][15][int(t*4+i)%10],(r[0]*380+t*74)%380-40,76+r[1]*26)
    s_=np.roll(np.roll(CSH,8,0),5,1);im[s_]=u8(im[s_]*.6);im[CSH]=MC['cell'][...,:3][CSH];hit=0
    for i in range(20):                          # beads leave the blood and drop into the cups
        r=RN[i+40]
        if r[4]>=n:continue
        z=((t-a)*.95+r[0])%1;j=i%5;p0=np.array([CU[j][0]+(r[1]-.5)*70,96.]);p1=CU[j]+np.array([0,-2]);q=ss(z,0,.72);x,y=lp(p0,p1,q)+np.array([8*math.sin(t*3+i)*(1-q),0])
        if z<.94:sp(im,MC['acid'][10 if i%3 else 7],x,y)
        if .70<z<.95:hit=max(hit,1);R=int(6+50*(z-.70));cv2.circle(im,(int(p1[0]),int(p1[1])),R,(255,240,170),1)
    g=(.55+.45*math.sin((t-a)*9))*(1-k)+.10*k;m=CSH&(MC['mat']<=1)&(BMK<.36*g);im[m]=u8(im[m]*.6+np.array([170,255,220])*.4)
    npl=5 if k<.5 else 1
    for i in range(npl):                         # messages run off down the wire
        z=((t-a)*(1.5 if k<.5 else .8)+i/npl)%1;x,y=along(AX,z);r=6 if k<.5 else 3;cv2.circle(im,(int(x),int(y)),r+3,(150,50,10),-1);cv2.circle(im,(int(x),int(y)),r+1,(255,140,40),-1);cv2.circle(im,(int(x),int(y)),max(1,r-1),(255,255,232),-1)
    v,p=view(im,*keys(t,[(a,(150,190,1.7)),(a+.5,(150,214,1.13)),(l,(150,214,1.17)),(e,(152,216,1.22))]));hud(v,t,-9);LB(v,t,a+.02,l-.03,'IT LISTENS','FOR ACID',None,GD);LB(v,t,l,e-.03,'LESS ACID','',None,GD);return v
# ------------------------------------------------ theatre, and afterwards
def oper(t):
    a,b,e=c['op'],c['perf'],c['aft'];i=(0,1,0,2)[int((t-a)*3.4)%4];im=OP['L'][i]['im'].copy();k=(BMK<np.clip(.34-np.abs(XF-150)/(120+YF*.5),0,.3))&(YF>100);im[k]=u8(im[k]*.84+np.array([255,240,200])*.16);dust(im,t,26,(255,246,214))
    v,p=view(im,*keys(t,[(a,(150,262,1.12)),(e,(150,288,1.20))]));tick(v,226,200,t-b-.10);LB(v,t,a+.02,e-.03,'THE OPERATION','GOES PERFECTLY',None,GN);return v
NIT=u8(TRO*np.array([.56,.46,.58])+np.array([14,8,26]))
def after(t):
    a,s,e=c['aft'],c['stop'],c['drip'];im=NIT.copy();i=0 if t>s-.1 else int((t-a)*3.2)%6;q=BB['top%d'%i]['a'].copy();q[...,:3]=u8(q[...,:3]*np.array([.80,.72,.80])+np.array([8,4,14]));pin(im,q,150,260,150,300,1.04,0,9);dust(im,t,14,(170,190,240));v,p=view(im,*keys(t,[(a,(150,254,1.14)),(e,(150,232,1.42))]));hud(v,t,-9);LB(v,t,a+.02,c['stop']-.42,'AND AFTERWARDS','',None,BL);LB(v,t,c['stop']-.38,e-.03,'HE COULD STOP','BREATHING',None,RD);return v
# ------------------------------------------------ the drip first
DBG=bgd('0c2a30 144048 1e5a5e 2c7674 44948c',9,(120,220,150)).astype(np.uint8)
CHX=104
def _cham():
    """clear drip chamber, close up"""
    im=DBG.copy();x=XF-CHX;hw=np.where(YF<96,14+22*np.clip((YF-76)/20,0,1),np.where(YF>430,52-30*np.clip((YF-430)/46,0,1),52));k=(np.abs(x)<hw)&(YF>76)&(YF<520);s=np.roll(np.roll(k,10,0),7,1)&~k;im[s]=u8(im[s]*.6);u=x/np.maximum(hw,1);v=.30+.10*np.cos(u*3)+.05*NZ;q=ramp(np.clip(v,0,.99),hx('0c3a48 16586a 24788a 3c9aa8 6cbcc4 a8dce0 e4f6f6'),.9);im[k]=q[k];g=k&((np.abs(u+.70)<.07)|(np.abs(u+.52)<.025)|(np.abs(u-.80)<.04));im[g]=u8(im[g]*.35+np.array([225,248,250])*.65)
    e=k&~(cv2.erode(k.astype(np.uint8),np.ones((5,5)))>0);im[e]=(200,236,240);e=(cv2.dilate(k.astype(np.uint8),np.ones((5,5)))>0)&~k;im[e]=(8,24,34)
    k=(np.abs(x)<9)&(YF>96)&(YF<150);im[k]=ramp(np.clip(.7-.05*np.abs(x+3),0,.99),hx('48546a 808ea2 bec8d4 f2f6f8 ffffff'),.9)[k];k=(np.abs(np.abs(x)-9.5)<1)&(YF>96)&(YF<150);im[k]=(20,30,50);im[150:152,CHX-9:CHX+10]=(20,30,50);return im,(np.abs(x)<hw-3)&(YF<470)
CHM,CIN=_cham()
def bigdrop(im,x,y,s,kind,t):
    yy=(YF-y)/s;xx=(XF-x)/s;w=np.where(yy<0,np.clip(1+yy/1.55,0,1)**.8,np.sqrt(np.clip(1-yy*yy,0,1)));k=(np.abs(xx)<w)&(yy>-1.55)&(yy<1)
    v=.52+.24*yy-.26*xx+.05*NZ+.25*np.exp(-((xx+.35)**2+(yy+.15)**2)/.05);q=ramp(np.clip(v,0,.99),hx('0c4a80 1a74b0 389cd4 6cc2ec a8e2fa dcf6ff ffffff'),.9);im[k]=q[k];e=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k;im[e]=(6,30,60)
    if kind=='salt':
        for j,(a,b) in enumerate(((-.34,.20),(.30,.38),(.02,-.22),(.05,.62))):sp(im,MC['salt'][9][int(t*5+j)%6],x+a*s,y+b*s)
    if kind=='k':
        for j,(a,b) in enumerate(((-.34,.22),(.32,.36),(.0,-.20),(.02,.62))):sp(im,MC['k'][7],x+a*s,y+b*s)
def drip(t):
    a,f,l,s_,k_,e=[c[q] for q in('drip','first','fluid','salt','pot','bic')];im=CHM.copy();lv=398-2*math.sin(t*2)
    y=lv+2.0*np.sin(XF/8+t*7);m=CIN&(YF>y);q=ramp(np.clip(.60-.002*(YF-lv)+.05*NZ+.05*np.sin(XF/9+YF/14-t*3),0,.99),hx('0c4a80 1a74b0 389cd4 6cc2ec a8e2fa dcf6ff'),.9);im[m]=q[m];e_=CIN&(np.abs(YF-y)<1.4);im[e_]=(236,252,255)
    for i in range(22):                         # what has landed already
        r=RN[i+60];X=CHX+(r[0]-.5)*82;Y=lv+18+r[1]*70+3*math.sin(t*2+i);kd='salt' if i%2 else 'k'
        if (kd=='salt' and t>s_+.32) or (kd=='k' and t>k_+.32):sp(im,MC['salt'][6][int(t*3+i)%6] if kd=='salt' else MC['k'][5],X,Y)
    T=[(a+.35,''),(a+.95,''),(l-.22,''),(s_-.16,'salt'),(k_-.16,'k'),(k_+.40,''),]
    for t1,kd in T:
        z=(t-t1)/.42
        if -.5<z<0:bigdrop(im,CHX,160,lp(5,19,(z+.5)/.5),kd,t)
        elif 0<=z<1:bigdrop(im,CHX,lp(164,lv,z*z),20,kd,t)
        elif 1<=z<1.9:R=(z-1)*46;cv2.ellipse(im,(CHX,int(lv)),(int(8+R),int(2+R*.16)),0,0,360,(236,252,255),2)
    v,p=view(im,*keys(t,[(a,(150,248,1.13)),(l,(150,250,1.15)),(e,(146,256,1.24))]))
    if t<l:
        qd=card(v,t-a-.03,'OPERATE','NOW',100)
        if t>a+.42:cross(v,t-a-.44,*qd)
    else:hud(v,t,l-.05)
    for i,(t1,n,kd,cc) in enumerate(((l,'FLUID','h2o',(108,194,236)),(s_,'SALT','salt',(236,242,252)),(k_,'POTASSIUM','k',(190,140,246)))):
        k=ss(t,t1,t1+.14)
        if k>0:
            x1=int(lp(290,136,k));y1=150+44*i;v[y1+3:y1+37,x1+3:]=(8,24,30);v[y1:y1+34,x1:]=(18,14,40);v[y1:y1+34,x1:min(VW,x1+4)]=cc;txt(v,(x1+12,y1+17),n,VT(32),cc,'lm')
    LB(v,t,a+.05,e-.03,'THE DRIP','GOES FIRST',None,GN);return v
# ------------------------------------------------ green is another illness
NM_=ST_['norm'];GRP=hx('1c5010 347a18 54a428 80cc40 b4ec6c e0fca4 f8ffdc')
def greens(t):
    a,b,m,e=c['green'],c['diff'],c['emer'],c['back'];d=NM_;im=d['bg'].copy();cp=d['C'];DP=d['D'];jb=int(.60*(len(DP)-1));B_=DP[jb]
    fill=ss(t,a+.05,b+.3);from_=d['all'];X=np.hypot(XF-B_[0],YF-B_[1]);far=(XF>B_[0]+1)&(YF>B_[1]-22)&(XF<B_[0]+190)&d['duo'];g=from_&~far;y=lp(B_[1]+20,LT+128,fill)+2*np.sin(XF/9+t*5);k=g&(YF>y)&(BMK<.90);q=ramp(np.clip(.52+.10*NZ+.09*np.sin(XF/12+YF/10-t*3),0,.99),GRP,.9);im[k]=q[k];ek=g&(np.abs(YF-y)<1.3);im[ek]=(240,255,200)
    for i in range(9):                          # bile arriving, stuck, turning back
        z=(t*.8+i/9)%1;q=along(cp,.60+.40*z);sp(im,GDOT,q[0],q[1])
    for i in range(16):
        r=RN[i+30];z=((t-a)*.55+r[0])%1;q=along(DP[:jb][::-1],z);n=nrm(DP[:jb][::-1],z)*(r[1]-.5)*13
        if fill>.25:sp(im,GDOT2,q[0]+n[0],q[1]+n[1])
    v,p=view(im,*keys(t,[(a,(140,300,1.25)),(b,(120,330,1.55)),(m,(118,352,1.7)),(e,(118,352,1.82))]));x,y=p(*B_)
    if t>b:ring(v,x,y,20*1.3,t,(255,90,100))
    if t>m:edge(v,(214,40,56))
    LB(v,t,a+.02,b-.03,'IF THE VOMIT','IS GREEN',None,GN,34);LB(v,t,b,m-.03,'A DIFFERENT','BLOCKAGE',None,RD,34);LB(v,t,m,e-.03,'THAT ONE IS','AN EMERGENCY',None,RD,34);return v
def _dot(r,p):
    n=2*r+3;y,x=np.mgrid[:n,:n]-r-1;d=np.hypot(x,y);a=np.zeros((n,n,4),np.uint8);k=d<=r+.9;a[k]=(14,40,10,255);k=d<=r;a[k,:3]=p[3];k=k&(np.hypot(x+r*.3,y+r*.3)<r*.6);a[k,:3]=p[5];return a
GDOT,GDOT2=_ball(3,GRP[2:],(24,60,14)),_ball(5,GRP[2:],(24,60,14))
# ------------------------------------------------ the result
def result(t):
    a,e=c['back'],c['wash'];im=TRO.copy();pin(im,BB['top%d'%br6(t)]['a'],150,260,150,308,1.1,0,9);im=u8(im*.88);dust(im,t);v,p=view(im,*keys(t,[(a,(150,262,1.14)),(e,(150,258,1.18))]));hud(v,t,a-.3)
    y=int(lp(480,245,ss(t,a-.02,a+.26)));x0,w,h=22,226,118;Y1=min(VH,y+h)
    if y<VH:
        v[y+4:min(VH,Y1+4),x0+4:x0+w+4]=(24,16,34);v[y:Y1,x0:x0+w]=(250,246,236);v[y:min(VH,y+22),x0:x0+w]=(70,120,190);v[y:Y1,x0:x0+1]=(60,50,70);v[y:Y1,x0+w-1:x0+w]=(60,50,70)
        if y<360:
            txt(v,(x0+8,y+11),'BLOOD TEST',SK,(255,255,255),'lm')
            for i,n in enumerate(('BICARBONATE','POTASSIUM','ACID LEVEL')):
                yy=y+42+27*i;txt(v,(x0+10,yy),n,VT(32),(40,30,52),'lm');v[yy+12:yy+13,x0+8:x0+w-8]=(206,196,190);tick(v,x0+w-22,yy-1,t-a-.30-.17*i,9)
    LB(v,t,a+.02,e-.03,'THE BLOOD COMES','BACK RIGHT',None,GN);return v
def last(t):
    a,b,n=c['wash'],c['this'],c['nob'];g=ss(t,b+.02,b+.30);off=ss(t,DUR-.42,DUR-.22)
    if t<b:i=(0,2,1,2)[int(t*7)%4];k,w,cc,sc=1.,'WAIT',REDS,(230,30,40)
    else:k,w,cc,sc=g*(1-off),'READY',GRNS,(30,210,120);i=(4 if .55<t-b<.66 else 5) if t<DUR-.42 else (0,2,1,2)[int(t*7)%4]
    if off>.98:w='WAIT'
    im=scrub(t,i,k,w,cc,sc);v,p=view(im,*keys(t,[(a,(150,236,1.17)),(b-.1,(150,228,1.13)),(b+.4,(150,224,1.11)),(DUR-.45,(150,224,1.12)),(DUR-.05,(150,232,1.135))]));LB(v,t,a+.02,b-.03,'SHE WASHES','HER HANDS AGAIN',None,GD);LB(v,t,b+.02,DUR-.30,'NOBODY SAYS','WAIT',None,GN);return v
SC=[(-1,hook),('baby',babysc),('why',why),('five',awake),('musc',muscle),('milk',flyback),('fix',fixit),('look',losing),('when',blood),('brain',tobrain),('sens',lambda t:order(t,'go')),('list',cellsc),('bless',lambda t:order(t,'less')),('so',lambda t:order(t,'so')),('then',lambda t:order(t,'then')),('op',oper),('aft',after),('drip',drip),('bic',normal),('green',greens),('back',result),('wash',last)]
CUTS=['baby','why','five','musc','milk','fix','look','when','brain','list','bless','then','op','aft','drip','bic','time','green','back','wash']
def frame(t):
    f=hook
    for k,g in SC[1:]:
        if t>=c[k]:f=g
    return cuts(f(t),t,C,CUTS)
if __name__=='__main__':main('sleepybreath',frame,DUR,sys.argv)
