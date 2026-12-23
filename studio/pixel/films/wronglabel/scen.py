"""drawing for wronglabel: desk and folder, belt, kitchen, islet workshop, the door in the cell wall, fat and vessel, ward"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/wronglabel']
from kit import *
import kit
from facepe import paint
HERE='/home/claude/px/vid/wronglabel/';pk=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'));X,Y=X_,Y_;DZ=np.tile(B8+.5,(66,38))[:H,:W];u8=lambda a:np.clip(a,0,255).astype(np.uint8)
KIT,TABP,FULL,HUNG,SINK,BED_,CHEST,FACE,PR,CE,HAND,AGE=[pk(n) for n in('kit','tab','full','hung','sink','bed','chest','face','props','cells','hand','age')]
MINT=(30,170,130);ROSE=(226,72,92);AMBR=(240,160,40);INK=(26,22,48);RR=np.random.default_rng(11).random((900,6))
def paste(im,a,m,x,y,al=1.,tint=None,ctr=True):
    h,w=m.shape
    if ctr:x-=w/2;y-=h/2
    x,y=int(round(x)),int(round(y));H_,W2=im.shape[:2];x0,y0,x1,y1=max(0,x),max(0,y),min(W2,x+w),min(H_,y+h)
    if x1<=x0 or y1<=y0 or al<=0:return
    q=m[y0-y:y1-y,x0-x:x1-x]
    if al<1:q=q&(np.tile(B8+.5,((y1-y0)//8+1,(x1-x0)//8+1))[:y1-y0,:x1-x0]<al)
    b=a[y0-y:y1-y,x0-x:x1-x]
    if tint is not None:b=u8(b*(1-tint[1])+np.array(tint[0])*tint[1])
    im[y0:y1,x0:x1][q]=b[q]
def spr(im,d,x,y,s=1.,al=1.,tint=None,sh=None):
    a,m=d['im'],d['m']
    if s!=1:sz=(max(1,int(m.shape[1]*s)),max(1,int(m.shape[0]*s)));a=cv2.resize(a,sz,interpolation=0);m=cv2.resize(m.astype(np.uint8),sz,interpolation=0)>0
    if sh:paste(im,np.full_like(a,10),m,x+sh,y+sh*1.2,.5*al)
    paste(im,a,m,x,y,al,tint)
def glow(im,x,y,r,k,col=(255,206,96),mx=.55):
    h,w=im.shape[:2];x0,x1,y0,y1=max(0,int(x-r)),min(w,int(x+r)),max(0,int(y-r)),min(h,int(y+r))
    if x1<=x0 or y1<=y0 or k<=0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/r;q=B8[yy%8,xx%8]+.5<k*np.clip(1-d,0,1)**1.2;z=im[y0:y1,x0:x1];z[q]=u8(z[q]*(1-mx)+np.array(col)*mx)
def motes(im,t,n=22,col=(255,240,214)):
    for a,b,c,d,e,_ in RR[800:800+n]:
        x=int((a*W+t*(7+9*c)+9*math.sin(t+d*6))%W);y=int((b*H-t*5*c)%H)
        if math.sin(t*2.2+d*20)>-.2:im[y,x]=u8(im[y,x]*.3+np.array(col)*.7)
def dark(v,k,col=(8,6,26)):
    if k>0:v=u8(v*(1-k)+np.array(col)*k)
    return v
_cu={}
def cube(r):
    r=int(r)
    if r not in _cu:
        n=r*2+6;z=np.zeros((n,n,3),np.uint8);z[:]=(1,2,3);x=y=n//2;h=max(2,int(r*.58));T=np.array([(x,y-h-r//2),(x+r,y-r//2),(x,y+h-r//2),(x-r,y-r//2)]);L=np.array([(x-r,y-r//2),(x,y+h-r//2),(x,y+h+r//2),(x-r,y+r//2)]);R=np.array([(x+r,y-r//2),(x,y+h-r//2),(x,y+h+r//2),(x+r,y+r//2)])
        for q,c in((T,(255,255,250)),(L,(204,218,242)),(R,(148,164,208))):cv2.fillPoly(z,[q],c)
        cv2.polylines(z,[np.array([T[0],T[1],R[3],R[2],L[3],T[3]])],True,(30,28,64),1)
        if r>5:
            for a,b,c in((x-r//2,y+r//3,(168,186,222)),(x+r//2,y+r//4,(116,132,184)),(x+2,y-r//2,(214,226,248)),(x-3,y-r//2+1,(226,234,250))):z[b,a]=c
        _cu[r]=dict(im=z,m=(z!=(1,2,3)).any(-1))
    return _cu[r]
_rc={}
def rcell(im,x,y,r,a,q):
    k=(int(r),int(a/15)%24,int(q*5))
    if k not in _rc:
        n=int(r*2.6)|1;z=np.zeros((n,n,3),np.uint8);z[:]=(1,2,3);c=n//2;b=max(1.6,r*max(.22,k[2]/5));
        for rr,cc,o in((1.18,(34,4,14),0),(1.,(150,20,34),0),(.88,(214,46,46),-.08),(.72,(236,84,70),-.12),(.46,(140,16,32),.05)):cv2.ellipse(z,(int(c+o*r),int(c+o*r)),(max(1,int(r*rr)),max(1,int(b*rr))),k[1]*15,0,360,cc,-1)
        _rc[k]=dict(im=z,m=(z!=(1,2,3)).any(-1))
    spr(im,_rc[k],x,y)
# ------------------------------------------------ gauge: two or three tablets-shaped bars
def hud(v,t,t0,rows,y=26):
    u=ss(t,t0,t0+.16);h=8+27*len(rows);w=206;x=(VW-w)//2;y=int(lp(-80,y,u))
    if y<-60:return
    a,b=max(0,y),max(0,y+h);v[a+3:b+3,x+3:x+w+3]=(8,6,18);v[max(0,y-2):b+2,x-2:x+w+2]=(250,240,222);v[a:b,x:x+w]=(30,24,58)
    for i,(nm,q,col) in enumerate(rows):
        yy=y+7+27*i
        if yy<0:continue
        txt(v,(x+7,yy-5),nm,VT(32),(250,240,222));x0,x1=x+104,x+w-8;v[yy+4:yy+17,x0:x1]=(58,48,96);n=int((x1-x0)*cl(q));hot=(q>.85 and nm!='INSULIN') or (q<.12 and nm=='INSULIN')
        if hot and int(t*7)%2:v[yy+4:yy+17,x0:x1]=(120,34,70)
        if n>1:v[yy+4:yy+17,x0:x0+n]=col;v[yy+5:yy+7,x0:x0+n]=u8(np.array(col)*.55+116);v[yy+15:yy+17,x0:x0+n]=u8(np.array(col)*.62);v[yy+4:yy+17,x0+n-1]=(255,255,255)
        for k in range(1,5):v[yy+14:yy+17,x0+(x1-x0)*k//5]=(18,14,40)
# ------------------------------------------------ folder, sticker
def _photo(kind):
    F=FACE;im=paint(F['im'],F['P'],F['face'],.9,.1 if kind=='ok' else .9,(0,0),1.,0.,.45 if kind=='ok' else 0.,0.,.35 if kind=='ok' else 0.,pale=0 if kind=='ok' else .7,tired=0 if kind=='ok' else 1.);b=np.zeros_like(im);b[:]=(150,196,206);b[F['m']]=im[F['m']];return cv2.resize(b[20:398,-0+0:300][:, :],(71,79),interpolation=cv2.INTER_AREA)
PH={k:_photo(k) for k in('ok','ill')}
def _sticker(s1,s2,col,w=172,h=74):
    z=np.zeros((h,w,3),np.uint8);z[:]=(252,248,238);n=noise(h,w,1.2,3);z=u8(z-6*np.abs(n)[...,None]);z[:20]=col;z[3:5,4:-4]=u8(np.array(col)*.6+100);z[-4:]=col;z[:, :4]=col;z[:,-4:]=col;z[0]=z[-1]=(30,14,30);z[:,0]=z[:,-1]=(30,14,30);txt(z,(w//2,11),s1,SK,(255,240,230),'mm');txt(z,(w//2+1,46),s2,VT(48),INK,'mm');m=np.ones((h,w),bool)
    for a in(0,-1):
        for b in(0,-1):m[a,b]=False
    return dict(im=z,m=m)
ST2=_sticker('DIAGNOSIS','TYPE 2',(214,52,72));ST1=_sticker('DIAGNOSIS','TYPE 1',(20,150,118));STB=_sticker('DIAGNOSIS','',(120,116,160))
def rotz(d,a,s=1.):
    h,w=d['m'].shape;r=int(math.hypot(h,w)*s)+4;A=cv2.getRotationMatrix2D((w/2,h/2),a,s);A[0,2]+=r/2-w/2;A[1,2]+=r/2-h/2;return dict(im=cv2.warpAffine(d['im'],A,(r,r),flags=0),m=cv2.warpAffine(d['m'].astype(np.uint8),A,(r,r),flags=0)>0)
FO=CE['folder'];ANG=3.
def folder(photo='ok',ticks=(),t=0.):
    z=FO['im'].copy();x,y,w,h=FO['photo'];z[y:y+79,x:x+71]=PH[photo]
    for i,(s,q) in enumerate(ticks):
        if q<=0:continue
        yy=150+i*24;n=int(q*26);txt(z,(48,yy-4),s[:n],VT(32),(50,44,90))
        if q>.4:cv2.polylines(z,[np.array([(26,yy+8),(32,yy+15),(42,yy+1)])],False,(214,52,72),3)
    return dict(im=z,m=FO['m'])
def desk(t):im=CE['desk'].copy();motes(im,t,16,(190,200,255));return im
def fold(im,t,x=150,y=262,ang=ANG,**k):
    d=rotz(folder(t=t,**k),ang);spr(im,d,x,y,sh=8);a=math.radians(ang);return lambda u,w:(x+(u-120)*math.cos(a)+(w-158)*math.sin(a),y-(u-120)*math.sin(a)+(w-158)*math.cos(a))
def stick(im,d,x,y,s=1.,ang=-4,sh=3):
    spr(im,rotz(d,ang,s),x,y,sh=sh)
def peel(im,d,x,y,k,ang=-4):
    """sticker lifting from its right side, k 0..1 gone"""
    w=d['m'].shape[1];h=d['m'].shape[0];c=int(w*(1-k));z=np.zeros((h+30,w+60,3),np.uint8);m=np.zeros(z.shape[:2],bool)
    if c>0:z[30:30+h,:c]=d['im'][:,:c];m[30:30+h,:c]=d['m'][:,:c]
    f=min(int((w-c)*.72)+ (4 if k>0 else 0),c+50,96)
    if f>2:
        for i in range(f):
            xx=c-i+ (10 if i<3 else 6);dy=-int(18*math.sin(min(1,i/60)*1.5));sh_=.62+.42*math.sin(min(1.,i/22)*1.57)-.12*(i/f)
            if 0<=xx<w+60:z[30+dy:30+h+dy,xx]=u8(np.array([232,226,214])*sh_);m[30+dy:30+h+dy,xx]=True;z[30+dy,xx]=z[29+h+dy,xx]=(60,40,60)
        xx=c-f+6
        if 0<=xx<w+60:z[14:12+h,xx]=(60,40,60)
    spr(im,rotz(dict(im=z,m=m),ang),x+30*math.cos(math.radians(ang)),y-15,sh=3)
# ------------------------------------------------ belt
def belt(im,y,off,sag=0.,buck=138):
    """strap across the canvas im (any height), off = pixels the strap has slipped"""
    h=im.shape[0];st=CE['strap'];end=int(300-off-24)     # tail tip x
    L=st[:, :300].copy();yy=np.arange(46)
    im[y+46:y+56]=u8(im[y+46:y+56]*.55)
    im[y:y+46,:buck+6]=L[:,:buck+6]
    T=np.roll(st,-int(off),1)[:, :end-buck]                  # tail moves
    for i in range(end-buck):
        x=buck+i;tip=end-x;c=int(max(0,(16-tip))**1.0*.9) if tip<16 else 0;dy=int(sag*math.sin(i/90))
        if x<300 and c<22:im[y+c+dy:y+46-c+dy,x]=T[c:46-c,i];im[y+c+dy,x]=(30,6,16);im[y+45-c+dy,x]=(30,6,16)
    for k in range(-1,9):                                     # holes, 22 px apart, in the strap
        hx_=int(buck+4+22*k+66-off)
        if buck+4<=hx_<end-14:cv2.ellipse(im,(hx_,y+22),(4,5),0,0,360,(255,210,170),-1);cv2.ellipse(im,(hx_,y+23),(3,4),0,0,360,(26,6,14),-1)
    bx0,bx1,by0,by1=buck-30,buck+24,y-9,y+54
    for g,c in((0,(50,20,6)),(2,(230,164,52)),(4,(255,222,120)),(6,(176,112,30)),(8,(50,20,6))):cv2.rectangle(im,(bx0+g,by0+g),(bx1-g,by1-g),c,2)
    px=buck+4;cv2.line(im,(bx0+6,y+22),(px+3,y+22),(50,20,6),8);cv2.line(im,(bx0+6,y+22),(px+3,y+22),(240,184,70),5);cv2.line(im,(bx0+6,y+21),(px+2,y+21),(255,240,170),1)
def waist(t,off,shk=0):
    c=CE['cloth'].copy();belt(c,300,off,3);return c
# ------------------------------------------------ people in the kitchen
_kd={k:u8(d['im']) for k,d in KIT.items()}
def kitch(k,d=None,t=0.,warm=1.,x=0,y=0,tint=None):
    im=_kd[k].copy()
    if warm!=1:im=u8(im*warm)
    if d is not None:paste(im,np.full_like(d['im'],14),np.roll(np.roll(d['m'],6,1),4,0),x,y,.4,ctr=False);paste(im,d['im'],d['m'],x,y,1.,tint,ctr=False)
    motes(im,t);return im
FBG=u8(cv2.GaussianBlur(cv2.resize(_kd['w'][60:330,40:190],(300,520),interpolation=0),(0,0),2.0));FBG=u8((FBG//20)*20*.72+np.array([10,4,16]))
def face(t,eye=.85,worry=.6,smile=0.,tired=0.,pale=0.,flush=0.,y=300,gaze=(0,0),bg=None):
    if (t*.41+.29)%1<.045:eye=.06
    im=(FBG if bg is None else bg).copy();F=FACE;a=paint(F['im'],F['P'],F['face'],eye,worry,gaze,1.,0.,smile,0.,flush,tired=tired,pale=pale);b=int(round(1.4*math.sin(t*1.9)));m=F['m'];paste(im,np.full_like(a,14),cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0,150,y+b);paste(im,a,m,150,y+b)
    if y+b>260:im[y+b+258:]=(60,70,150)
    return im
# ------------------------------------------------ islet
IS=CE['islet'];_lab=IS['lab'];_ab=np.isin(_lab,IS['alpha']);BET=[i for i in IS['cen'] if i not in IS['alpha']]
# order in which they go out: from the edges where the T cells arrive
SRC=[(52,196),(248,214),(86,330),(226,326),(150,150),(150,246)]
def _ord():
    L=sorted(BET,key=lambda i:min(math.hypot(IS['cen'][i][0]-a,IS['cen'][i][1]-b)+12*k for k,(a,b) in enumerate(SRC)));r=np.random.default_rng(2);q=[i+r.uniform(0,7) for i in range(len(L))];return [L[j] for j in np.argsort(q)]
ORD=_ord();RANK={i:k for k,i in enumerate(ORD)};NB=len(ORD);_rk=np.full(int(_lab.max())+2,-1);_rk[[i for i in ORD]]=[RANK[i] for i in ORD];RK=np.where(_lab>=0,_rk[np.maximum(_lab,0)],-1)
ISB=IS['bg'].copy();_in=_lab>=0;ISB[~_in&IS['inn']]=IS['on'][~_in&IS['inn']];ISB[_ab]=IS['al'][_ab]
_rimk=(IS['on']==IS['bg']).all(-1)
def islet(t,nd,keys=1.,tc=0.,out=False):
    """nd cells already dark, tc 0..1 T cells arrived"""
    im=ISB.copy();L=RK>=0;on=L&(RK>=nd);of=L&(RK<nd);im[of]=IS['off'][of];w=.93+.07*np.sin(t*3.+RK*1.7);im[on]=u8(IS['on'][on]*w[on][:,None])
    k=L&(RK==int(nd))
    if 0<nd<NB and (nd%1)<.5:im[k]=u8(IS['on'][k]*.4+150) if int(t*30)%2 else IS['off'][k]
    im[IS['cm']]=IS['cap'][IS['cm']]
    for c in IS['caps']:
        P=c
        for i in range(9):
            q=(i/9+t*.11)%1;j=int(q*(len(P)-1));rcell(im,P[j][0],P[j][1],5,i*50+t*40,.55)
    # keys: out of a live cell, into the nearest vessel, away
    if keys>0:
        for i in range(34):
            a,b,c_,d,e,_=RR[i];per=1.5;q=(t/per+a)%1;n=int(t/per+a);j=ORD[int(RR[(i*7+n*13)%800][0]*NB)%NB]
            if RANK[j]<nd or b>keys:continue
            cx,cy=IS['cen'][j];P=min(IS['caps'],key=lambda P:np.hypot(P[:,0]-cx,P[:,1]-cy).min());m=int(np.argmin(np.hypot(P[:,0]-cx,P[:,1]-cy)))
            if q<.5:k=ss(q,.0,.5);x,y=lp(cx,P[m][0],k),lp(cy,P[m][1],k)-8*math.sin(k*3.14)
            else:mm=min(len(P)-1,m+int((q-.5)*2*22));x,y=P[mm]
            if q<.08:glow(im,cx,cy,18,1.,(255,255,220),.8)
            spr(im,PR['key'][int(t*6+i*3)%12],x,y,1.,1. if q<.9 else (1-q)*10)
    if tc>0:
        for i in range(17):
            a,b,c_,d,e,_=RR[60+i];ang=i*2.39963;s=SRC[i%6]
            tx,ty=(s[0]+(b-.5)*52,s[1]+(c_-.5)*52) if i>=6 else s
            if nd>4:                                         # hop to the cell being switched off
                g=ORD[min(NB-1,int(nd)+ (i*5)%17)];k=.55 if i%3 else .9;tx,ty=lp(tx,IS['cen'][g][0],k),lp(ty,IS['cen'][g][1],k)
            x0,y0=150+math.cos(ang)*330,250+math.sin(ang)*330;k=ss(tc,.02*i,.45+.025*i);x,y=lp(x0,tx,k)+3*math.sin(t*3+i*2),lp(y0,ty,k)+3*math.cos(t*2.6+i)
            spr(im,PR['t'][(i+int(t*3))%4],x,y,.74 if i>=6 else .92,sh=3)
    return im
# ------------------------------------------------ the door in the cell wall
WALL=CE['wall'];DX,DY=138,232;LX,LY=242,236
def _inside(lit):
    pal=hx('2a0e10 5e2214 9c4a1c d88a30 f8c860 fff0b0') if lit else hx('04040e 080a1c 0e122c 161c3e 202850 2c3664');z=np.zeros((H,W,3),np.uint8);v=(.80 if lit else .56)-.0040*np.hypot(X-DX,(Y-DY)*.8)+.09*noise(H,W,9,5)+.04*noise(H,W,2,6);z=ramp(np.clip(v,0,.99),pal,.9).astype(np.uint8);return z
INS_=[_inside(0),_inside(1)]
_wd=[int(round(i)) for i in np.linspace(0,8,9)]
def door(t,op=0.,keys=0.,lit=0.,pile=0.,enter=0.,tab=None,jam=0.,back=.0,want=None,flow=1.,lamp=False):
    """op door 0..1; keys amount of insulin; lit light inside; pile height of sugar 0..1; tab=(x,y,spin,scale); jam keys shake in the lock"""
    im=WALL.copy();q=(np.abs(X-DX)<50)&(np.abs(Y-DY)<70);z=np.where((DZ<lit)[...,None],INS_[1],INS_[0]);im[q]=z[q]
    # sugar passing through
    if enter>0:
        for i in range(12):
            a,b,c_,d,e,_=RR[200+i];p=(t*1.05+a)%1
            if b>enter:continue
            s=lp(11,4,p);x=lp(60+180*c_,DX+(d-.5)*18*op,ss(p,0,.6));y=lp(400,DY+18+(e-.5)*40,ss(p,0,.7))
            if p>.45:spr(im,cube(s),x,y,1.,1-max(0,p-.85)*6)
    D=PR['door'][int(round(cl(op)*8))];sh=np.zeros((H,W),bool);paste(im,np.full_like(D['im'],12),D['m'],DX+6,DY-2+8,.5);spr(im,D,DX,DY-2)
    if lit>0:glow(im,DX,DY+10,120,.55*lit*op,(255,214,120),.35)
    sx=2*math.sin(t*46)*jam;spr(im,PR['lock'][1 if lamp else 0],LX,LY,sh=4)
    if lamp:glow(im,LX,LY+20,26,.9,(140,255,210),.6)
    # keys floating, one or more trying the lock
    if keys>0:
        for i in range(15):
            a,b,c_,d,e,_=RR[230+i]
            if b>keys:continue
            x=(a*380-40+t*(16+22*c_))%380-40;y=60+d*330+10*math.sin(t*1.4+i);spr(im,PR['key'][int(t*2.4+i*3)%12],x,y,1.35)
        k=(t*1.3)%1;x,y=(LX+30-24*ss(k,0,.35)+sx*1.2,LY-6) if jam else (LX+6,LY-6);spr(im,PR['KEY'][2 if 0 else 0],x+18,y,.8,sh=2) if 0 else spr(im,dict(im=PR['KEY'][0]['im'][:, ::-1],m=PR['KEY'][0]['m'][:, ::-1]),x+16,y,.8,sh=2)
    # red cells drift in front
    for i in range(int(9*flow)):
        a,b,c_,d,e,_=RR[260+i];x=(a*400-50+t*(40+30*c_))%400-50;y=30+b*470
        if abs(y-DY)<80 and 60<x<270:y+=150
        rcell(im,x,y,15,30*e*12+t*30,.35+.6*abs(math.sin(t*.8+d*6)))
    # sugar in the blood
    if pile>0:
        n=int(150*pile)
        for i in range(n):
            a,b,c_,d,e,_=RR[300+i];lay=i/150;x=-10+a*320+2*math.sin(t*1.7+i);y=500-lay*230-14*b+1.5*math.sin(t*2.1+i*1.3);spr(im,cube(10+int(4*c_)),x,y)
    if want is not None:                                     # cubes knock at the closed door
        for i in range(5):
            p=(t*1.6+i*.2)%1;x=DX-44+22*i;y=DY+92-30*abs(math.sin(p*3.14));spr(im,cube(12),x,y)
    if tab is not None:
        x,y,s,sc=tab;spr(im,PR['TAB'][int(s)%6],x,y,sc,sh=7)
    return im
# ------------------------------------------------ fat burning over the vessel
FT=CE['fat'];VE=CE['ves'];FLP=hx('3a0a10 8a1a14 d8481c ff8c28 ffc84c fff2a8 ffffff')
_fn=[noise(H,W,8,i,.55) for i in(1,2)];ORB={r:None for r in(4,5,7)}
for r in ORB:
    n=int(r*2+5)|1;z=np.zeros((n,n,3),np.uint8);z[:]=(1,2,3);kit._b(z,n//2,n//2,r,hx('5a1e04 a84408 ee7a14 ffb03c ffe08a fffbe0'),(40,14,8));ORB[r]=dict(im=z,m=(z!=(1,2,3)).any(-1))
def burn(t,k,acid,sug=1.):
    """k 0..1 how far the fat has burnt, acid 0..1 the blood"""
    im=FT['bg'].copy()
    for i,c in enumerate(FT['cells']):
        s=1-.52*k*(.6+.8*RR[i][0]);wob=1+.015*math.sin(t*9+i*2)*(k>0);spr(im,c,c['x'],c['y'],max(.25,s*wob),sh=4)
    if k>0:                                                  # flames licking up from every drop
        n1=np.roll(_fn[0],-int(t*150)%H,0);n2=np.roll(_fn[1],-int(t*230)%H,0);F=np.zeros((H,W))
        for i,c in enumerate(FT['cells']):
            R=c['R']*(1-.5*k);dx=(X-c['x'])/(R*.95);dy=(c['y']+R*.55-Y)/(R*2.6);F=np.maximum(F,np.clip(1-dx*dx,0,1)**.7*np.clip(1.12-dy,0,1)*np.clip((dy+.22)*4,0,1))
        v=F*min(1,k*4+.25)*1.12+.17*n1+.12*n2-.26;q=(F>.02)&(v>.12);im[q]=ramp(np.clip(v*1.15,0,.99),FLP,.7)[q]
    m=VE['m'];a=m&(DZ<acid);im[m]=VE['n'][m];im[a]=VE['a'][a]
    for i in range(12):
        a_,b,c_,d,e,_=RR[500+i];rcell(im,(a_*380-40+t*(50+20*c_))%380-40,318+b*104,13,e*300+t*40,.4+.5*abs(math.sin(t+d*6)))
    for i in range(int(16*sug)):
        a_,b,c_,d,e,_=RR[520+i];spr(im,cube(8),(a_*380-40+t*(46+20*c_))%380-40,314+b*112)
    if k>0:
        for i in range(int(12+46*k)):
            a_,b,c_,d,e,_=RR[560+i];p=(t*.55+b)%1;x0=20+a_*260;r=4 if d<.4 else 5 if d<.8 else 7
            if p<.45:y=lp(170+60*c_,330+70*d,ss(p,0,.45));x=x0+8*math.sin(p*14+i)
            else:y=330+70*d+3*math.sin(t*3+i);x=(x0+(p-.45)*260)
            if x<320:spr(im,ORB[r],x,y)
    return im
# ------------------------------------------------ breathing: glass chest, real lungs
LU=asset('lungs');BGC=bgd('0a0626 160e3e 261a5c 3a2a7e 5444a2',6,(150,220,120))
_ld=LU['m'];_ys,_xs=np.nonzero(_ld);_lc=((_xs.min()+_xs.max())/2,(_ys.min()+_ys.max())/2);_lw=_xs.max()-_xs.min()
def chest(t,ph):
    """ph 0..1 breath in"""
    im=BGC.copy();d=CHEST[0];m=d['m'];g=(d['im']@np.array([.3,.59,.11]))/255.;s=1+.030*ph;A=np.float32([[s,0,150-150*s],[0,1+.012*ph,-2*ph]]);mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;gg=cv2.warpAffine(g.astype(np.float32),A,(W,H),flags=0);col=cv2.warpAffine(d['im'],A,(W,H),flags=0)
    c=ramp(np.clip(.12+.75*gg,0,.99),hx('10103c 1e2464 323e96 5062c4 7c92e6 b0c4fa e0ecff'),.9);hd=np.clip((150-Y)/34,0,1)
    im[mm]=c[mm];q=mm&(DZ<hd);im[q]=col[q];e=mm&~(cv2.erode(mm.astype(np.uint8),np.ones((3,3)))>0);im[e]=(160,196,255)
    sc=126./_lw;sx,sy=sc*(.92+.14*ph),sc*(.88+.20*ph);B=np.float32([[sx,0,150-_lc[0]*sx],[0,sy,196+9*ph-_lc[1]*sy]]);a=cv2.warpAffine(LU['im'],B,(W,H),flags=0);l=cv2.warpAffine(_ld.astype(np.uint8),B,(W,H),flags=0)>0;l&=(Y>112);o=cv2.dilate(l.astype(np.uint8),np.ones((3,3)))>0;im[o]=(24,8,30);im[l]=a[l];return im
def air(im,t,ph,up):
    for i in range(26):
        a,b,c_,d,e,_=RR[700+i];p=(t*1.9+a)%1;p=p if up else 1-p;sd=1 if b>.5 else -1;x=150+sd*lp(130,10,p);y=lp(108+(d-.5)*80,107,p);r=2 if c_<.6 else 3;cv2.circle(im,(int(x),int(y)),r,(30,40,90),-1);cv2.circle(im,(int(x),int(y)),r-1,(206,232,255) if up else (255,206,120),-1)
# ------------------------------------------------ clinic corner behind the figure
def _clin():
    v=.44+.05*noise(H,W,24,3)+.03*noise(H,W,1.4,4)-.0004*(X-60)-.10*(Y>330);z=ramp(np.clip(v+.22*np.exp(-(((X-150)/110)**2+((Y-190)/150)**2)),0,.99),hx('1a0f3c 2c1c58 443078 624a98 8468b4 aa90d0 d2c0ea'),.9)
    f=Y>408;q=.42+.06*noise(H,W,3,6,8)+.0012*(Y-408)-.10*(np.abs((X-150)/np.maximum(Y-300,1)*9%1-.5)<.03);z[f]=ramp(np.clip(q,0,.99),hx('140a2c 281846 3e2a62 584082 765ca2 9c84c0'),.9)[f];z[(Y>402)&(Y<=408)]=(214,196,236);z[(Y>400)&(Y<=402)]=(20,10,40);return z
CLN=_clin()
def stand(t,fat,x=138,y=262):
    """fat 1 = the few extra kilos, 0 = now"""
    im=CLN.copy();motes(im,t,14,(230,214,255));d=FULL[int(round((1-cl(fat))*5))];sc=PR['scale'];cx,cy,r=242,196,34;cv2.rectangle(im,(cx-7,cy),(cx+7,428),(20,14,40),-1);cv2.rectangle(im,(cx-5,cy),(cx+5,428),(120,130,190),-1);cv2.rectangle(im,(cx-3,cy),(cx-1,428),(214,222,250),-1);cv2.circle(im,(cx+5,cy+7),r+5,(26,16,54),-1);cv2.circle(im,(cx,cy),r+5,(40,20,8),-1);cv2.circle(im,(cx,cy),r+4,(232,176,64),-1);cv2.circle(im,(cx,cy),r,(60,30,10),-1);cv2.circle(im,(cx,cy),r-1,(252,248,236),-1);spr(im,sc,x,436)
    for i in range(11):a=math.radians(150+i*24);cv2.line(im,(int(cx+(r-(8 if i%5==0 else 5))*math.cos(a)),int(cy+(r-(8 if i%5==0 else 5))*math.sin(a))),(int(cx+(r-2)*math.cos(a)),int(cy+(r-2)*math.sin(a))),(60,50,80),1)
    a=math.radians(200+130*fat+3*math.sin(t*9));cv2.line(im,(cx,cy),(int(cx+(r-9)*math.cos(a)),int(cy+(r-9)*math.sin(a))),(214,40,60),3);cv2.circle(im,(cx,cy),4,(40,20,50),-1)
    b=int(round(math.sin(t*1.9)));e=((X-x)/64)**2+((Y-444)/9)**2<1;q=e&(DZ<.6);im[q]=u8(im[q]*.5);spr(im,d,x,y+26+0*b);return im
def ages(t,u):
    im=CLN.copy();motes(im,t,14,(230,214,255))
    for i,d in enumerate(AGE):
        k=ss(u,i*.17,i*.17+.16)
        if k<=0:continue
        y=int(40*(1-k));e=(((X-(65,117,179,236)[i])/34)**2+((Y-391)/6)**2<1)&(DZ<.6*k);im[e]=u8(im[e]*.5);paste(im,d['im'],d['m'],(20,8,0,-13)[i],y+(0 if k<1 else int(round(math.sin(t*2.2+i)))),k,None,False)
    return im
# ------------------------------------------------ hospital
def ward(t,insul=0.,better=0.):
    bl=(t*.45+.2)%1<.05;i=(3 if bl else 2) if better>.5 else (1 if bl else 0);im=BED_['o'][i].copy();x,y=BED_['pump'];x,y=int(x),int(y)
    if int(t*2)%2:cv2.rectangle(im,(x-6,y-6),(x+6,y+2),(120,255,200),-1)
    return im
# ------------------------------------------------ antibodies
BGA=bgd('04142a 08244a 0e3a6e 1a5690 3478b0',8,(150,240,120))
def tubes(t,u):
    im=BGA.copy()
    for i in range(22):
        a,b,c_,d,e,_=RR[740+i];x=(a*340-20+t*8*(c_-.4)*4)%340-20;y=(b*540-t*22*(.4+c_))%540-10;spr(im,PR['ab'][int(t*2+i*3)%8],x,y,.8+.5*d,1.,((10,40,90),.45*(1-d)))
    ty=lp(-180,250,1-(1-cl(u))**3)+3*math.sin(t*2);spr(im,PR['tube'],150,ty,1.04,sh=8);spr(im,PR['ab'][0],150,ty+34,1.0)
    for i in range(10):
        a=i*.628+t*.6;rr=86+8*math.sin(t*2+i);k=ss(u,.5+.04*i,.9+.04*i);x,y=150+math.cos(a)*lp(260,rr,k),262+math.sin(a)*lp(300,rr*1.35,k)
        if math.sin(a)>-.2 or 1:spr(im,PR['ab'][(int(-a/.785)+2)%8],x,y,1.25,sh=3)
    return im
# ------------------------------------------------ blister
def strip(t,n,x=150,y=250):
    im=desk(t);d=PR['bl'][int(cl(n,0,10))];spr(im,d,x,y,1.12,sh=9)
    return im,[(x+(a-115)*1.12,y+(b-160)*1.12) for a,b in d['c']]
def hand(im,x,y,s=1.,sh=8):spr(im,HAND,x,y,s,sh=sh)
