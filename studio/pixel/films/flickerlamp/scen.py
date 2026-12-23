"""drawing for flickerlamp: kitchen, the room behind her eyes, ward, inside views"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/flickerlamp']
from kit import *
import kit
from facepe import paint as fpaint
HERE='/home/claude/px/vid/flickerlamp/';pk=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'))
TB={k:pk('tab_'+k) for k in('bg','bgw','quietw','up','slap','hold','lost','cup','talk','talk2','quiet','slap1','slap2','lost1')}
WD={k:pk('ward_'+k) for k in 'AB'};MD,FC,PR,HND=pk('mind'),pk('face'),pk('prop'),pk('hand')['B']
_s=open(HERE+'face0.py').read();_g={'np':np,'B8':B8};exec(_s[_s.index('def seg('):_s.index("if __name")],_g);age_,glasses_=_g['age'],_g['glasses']
DZ=np.tile(B8+.5,(66,38))[:H,:W];X,Y=X_,Y_;GR=(20,150,138);AM=(255,206,96);u8=lambda a:np.clip(a,0,255).astype(np.uint8);RR=np.random.default_rng(7).random((400,5))
LAVP=hx('1c1830 302a4c 48406c 62588c 7e74a8 9a90c0 b4acd2 cac4e0 dedaec f0eef6 ffffff');CRP=(244,236,216);INK=(30,22,44)
def paste(im,a,m,x,y,al=1.,tint=None):
    x,y=int(round(x)),int(round(y));h,w=m.shape;H_,W_=im.shape[:2];x0,y0,x1,y1=max(0,x),max(0,y),min(W_,x+w),min(H_,y+h)
    if x1<=x0 or y1<=y0:return
    q=m[y0-y:y1-y,x0-x:x1-x]
    if al<1:q=q&(np.tile(B8+.5,((y1-y0)//8+1,(x1-x0)//8+1))[:y1-y0,:x1-x0]<al)
    b=a[y0-y:y1-y,x0-x:x1-x]
    if tint is not None:b=u8(b*np.array(tint))
    im[y0:y1,x0:x1][q]=b[q]
def resz(a,m,s):sz=(max(1,int(m.shape[1]*s)),max(1,int(m.shape[0]*s)));return cv2.resize(a,sz,interpolation=0),cv2.resize(m.astype(np.uint8),sz,interpolation=0)>0
def rotz(a,m,ang,s=1.):
    h,w=m.shape;n=int(math.hypot(h,w)*s)+4;A=cv2.getRotationMatrix2D((w/2,h/2),ang,s);A[0,2]+=n/2-w/2;A[1,2]+=n/2-h/2;return cv2.warpAffine(a,A,(n,n),flags=0),cv2.warpAffine(m.astype(np.uint8),A,(n,n),flags=0)>0
def shadow(im,m,x,y,k=.6,f=.5):
    z=np.zeros(im.shape[:2],np.uint8)[...,None].repeat(3,2);paste(z,np.ones(m.shape+(3,),np.uint8),m,x,y);q=(z[...,0]>0)&(DZ[:im.shape[0],:im.shape[1]]<k);im[q]=u8(im[q]*f)
def glow(im,x,y,r,k,col=(255,206,96)):
    h,w=im.shape[:2];x0,x1,y0,y1=max(0,int(x-r)),min(w,int(x+r)),max(0,int(y-r)),min(h,int(y+r))
    if x1<=x0 or y1<=y0 or k<=0:return
    d=np.hypot(X_[:y1-y0,:x1-x0]+x0-x,Y_[:y1-y0,:x1-x0]+y0-y)/r;z=im[y0:y1,x0:x1].astype(float);q=np.floor((k*np.clip(1-d,0,1)**1.6)*10+DZ[y0:y1,x0:x1])/10;im[y0:y1,x0:x1]=u8(z+q[...,None]*np.array(col)*.8)
def dust(im,t,n=24,col=(255,238,190),k=1.):
    for a,b,c_,d,e in RR[:n]:
        x=int((a*W+t*(5+9*c_)+8*math.sin(t+d*6))%W);y=int((b*H-t*5*(.4+c_))%H)
        if math.sin(t*2+d*20)>-.4:im[y,x]=u8(im[y,x]*(1-.55*k)+np.array(col)*.55*k)
# ------------------------------------------------ playing cards: pictures only
def art(kind,w=46,h=66):
    a=np.zeros((h,w,3),np.uint8);a[:]=(24,18,34);a[1:-1,1:-1]=(250,244,228);a[[1,-2],1]=a[[1,-2],-2]=(24,18,34);cx,cy=w//2,h//2
    if kind=='back':
        a[4:-4,4:-4]=(122,34,62);k=((np.arange(h)[:,None]+np.arange(w)[None])%8<2)|((np.arange(h)[:,None]-np.arange(w)[None])%8<2);k[:5]=k[-5:]=False;k[:,:5]=k[:,-5:]=False;a[k]=(232,176,120);cv2.rectangle(a,(4,4),(w-5,h-5),(244,206,150),1);cv2.circle(a,(cx,cy),9,(122,34,62),-1);cv2.circle(a,(cx,cy),7,(250,220,160),-1);cv2.circle(a,(cx+3,cy-2),6,(122,34,62),-1);return a
    cv2.rectangle(a,(4,4),(w-5,h-5),(214,190,150),1)
    if kind=='lamp':
        a[6:-6,6:-6]=(38,34,86);
        for i in range(12):q=i/12*6.283;cv2.line(a,(int(cx+13*math.cos(q)),int(cy-6+13*math.sin(q))),(int(cx+18*math.cos(q)),int(cy-6+18*math.sin(q))),(255,206,96),2)
        cv2.circle(a,(cx,cy-6),11,(120,70,20),-1);cv2.circle(a,(cx,cy-6),10,(255,214,100),-1);cv2.circle(a,(cx-3,cy-9),4,(255,250,220),-1);cv2.rectangle(a,(cx-5,cy+4),(cx+5,cy+14),(60,40,40),-1)
        for y in(6,9,12):cv2.line(a,(cx-4,cy+y),(cx+4,cy+y),(206,196,214),1)
    elif kind=='sun':
        for i in range(8):q=i/8*6.283+.2;cv2.line(a,(cx,cy),(int(cx+17*math.cos(q)),int(cy+17*math.sin(q))),(226,120,40),3)
        cv2.circle(a,(cx,cy),10,(240,160,50),-1);cv2.circle(a,(cx-3,cy-3),3,(255,226,150),-1)
    elif kind=='moon':cv2.circle(a,(cx-1,cy),15,(70,80,170),-1);cv2.circle(a,(cx+6,cy-4),12,(250,244,228),-1);cv2.circle(a,(cx+9,cy-3),2,(70,80,170),-1)
    elif kind=='leaf':cv2.ellipse(a,(cx,cy),(8,18),28,0,360,(40,132,86),-1);cv2.line(a,(cx-7,cy+15),(cx+7,cy-14),(190,230,170),1)
    elif kind=='key':cv2.circle(a,(cx,cy-9),9,(186,60,66),4);cv2.line(a,(cx,cy),(cx,cy+19),(186,60,66),4);cv2.line(a,(cx,cy+17),(cx+8,cy+17),(186,60,66),4);cv2.line(a,(cx,cy+10),(cx+6,cy+10),(186,60,66),4)
    return a
ART={k:art(k) for k in('back','lamp','sun','moon','leaf','key')}
def _cam(yaw,p,ppm,c):
    y,q=np.radians([yaw,p]);R=np.array([[1,0,0],[0,np.cos(q),-np.sin(q)],[0,np.sin(q),np.cos(q)]])@np.array([[np.cos(y),0,np.sin(y)],[0,1,0],[-np.sin(y),0,np.cos(y)]]);return dict(R=R,c=np.array(c,float),ppm=ppm)
CT=_cam(-3,23,365,(.0,.07,0));CW=_cam(-3,20,292,(-.25,.12,0));CV=_cam(-7,14,305,(-.03,.265,0))
def proj(cam,P):q=(np.asarray(P,float)-cam['c'])@cam['R'].T;return np.stack([q[...,0]*cam['ppm']+W/2,H/2-q[...,1]*cam['ppm'],q[...,2]],-1)
def quad(im,cam,P,tex,z=None,sh=1.,eps=.012):
    """picture on a 3-D rectangle: P = tl,tr,br,bl"""
    q=proj(cam,P);h,w=tex.shape[:2];p=q[:,:2].astype(np.float32);x0,y0=np.maximum(np.floor(p.min(0)).astype(int)-1,0);x1=min(W,int(p[:,0].max())+2);y1=min(H,int(p[:,1].max())+2)
    if x1<=x0 or y1<=y0:return
    A=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),p-np.float32([x0,y0]));s=(x1-x0,y1-y0);a=cv2.warpPerspective(tex,A,s,flags=0);m=cv2.warpPerspective(np.ones((h,w),np.uint8),A,s,flags=0)>0
    if z is not None:
        G=np.linalg.lstsq(np.c_[q[:,:2],np.ones(4)],q[:,2],rcond=None)[0];zz=G[0]*X_[y0:y1,x0:x1]+G[1]*Y_[y0:y1,x0:x1]+G[2];m&=zz>z[y0:y1,x0:x1]-eps
    im[y0:y1,x0:x1][m]=u8(a[m]*np.array(sh))
CWD,CHT=.098,.140
def flat_(x,z,a,y=-.186,s=1.):
    c,q=math.cos(a),math.sin(a);u=np.array([c,0,q])*CWD/2*s;v=np.array([q,0,-c])*CHT/2*s;o=np.array([x,y,z]);return np.array([o-u+v,o+u+v,o+u-v,o-u-v])
def held(p,a,tilt=.25,up=.02,s=1.):
    """card held upright at point p, leaning a rad"""
    u=np.array([math.cos(a),-math.sin(a),0])*CWD/2*s;v=np.array([math.sin(a),math.cos(a),-tilt]);v=v/np.linalg.norm(v)*CHT*s;o=np.array(p,float)+v*up;return np.array([o-u+v,o+u+v,o+u,o-u])
# ------------------------------------------------ kitchen
def _sky(day):
    n=noise(H,W,18,5)
    if day:im=ramp(np.clip(.25+.5*(Y/260)+.18*n,0,.99),hx('5ab0d4 86c8dc b4dfe2 e2eed6 fbeec0 ffe2a0'),.9)
    else:
        im=ramp(np.clip(.10+.42*(Y/260)+.12*n,0,.99),hx('080a24 0e1236 181c4c 262a62 3a3a78 544c8a'),.9)
        for a,b,c_,d,e in RR[:60]:im[int(b*200),int(a*W)]=(230,226,250)
        cv2.circle(im,(262,60),13,(246,240,214),-1);cv2.circle(im,(268,56),11,(22,26,70),-1)
    return im
SKY=[_sky(0),_sky(1)]
def mixl(o,w):
    a,b,c=w;f=o['n'].astype(np.float32)*a;f+=o['d']*np.float32(b)
    if c>0:f+=o['l'].astype(np.float32)*np.float32(c)
    return u8(f)
def tint_(w):a,b,c=w;return np.clip(np.array([.22,.28,.46])*a+np.array([.62,.60,.58])*b+np.array([.62,.48,.30])*c,0,1.02)
def facep(im,f,w,o=1.,worry=0.,gaze=(0,0),smile=0.,gl=0.,open_=0.,boost=1.):
    if f is None:return
    a,b,c,e=f['o'];A=f['A'].astype(float);k=f['k'];sub=im[a:b,c:e];lm=(sub@np.array([.35,.5,.15]))[...,None];wq=np.clip((lm*np.array([1.26,.97,.78])*.6+sub*.4)*np.clip(1.12-.0010*lm,.8,1.12),0,255);sub[k]=u8(wq*boost)[k];q0=sub.copy();q=fpaint(sub,A,k,max(o,.06),worry,gaze,1.,0.,smile);x,y=A[...,0]+.0075,A[...,1]-.6985
    lp_=k&(np.abs(x)<.036)&(np.abs(y)<.020)&(q.sum(-1)>150)&(np.abs(q.astype(int)-q0).sum(-1)>0);q[lp_]=u8(q[lp_]*.62+q0[lp_]*.38*np.array([1.,.90,.88]))
    if open_>0:m=k&((x/.017)**2+((y+.004)/(.004+.010*open_))**2<1);q[m]=(54,14,24);m&=(y>.001+.004*open_);q[m]=(226,212,200)
    T=tint_(w)
    d=(np.abs(q.astype(int)-q0).sum(-1)>0);dark=q.sum(-1)<q0.sum(-1)*.8;q=np.where((d&~dark)[...,None],u8(q*T),q)
    q1=q.copy();q=age_(q,A,k);br=(A[...,1]>.770)&(A[...,1]<.794)&(np.abs(np.abs(A[...,0]+.006)-.0365)<.021);up=(q.sum(-1)>q1.sum(-1));q[up&~br]=q1[up&~br];j=up&br;q[j]=u8(q[j]*T);j=(q.sum(-1)<q1.sum(-1));ws=np.where(A[...,1]>.795,.16,.42)[...,None];q[j]=u8(q1*(1-ws)+q*ws)[j]
    if gl>0:
        P2=[]
        for ex in(-.0425,.0305):
            e_=np.where(k,np.hypot(A[...,0]-ex,A[...,1]-.760),9);j=e_.argmin();P2.append((j%k.shape[1],j//k.shape[1]))
        w_=max(3,int(round((P2[1][0]-P2[0][0])*.36)));col=tuple(int(v) for v in np.array([238,190,90])*T);
        for p in P2:cv2.ellipse(q,p,(w_,max(3,int(w_*.88))),0,0,360,col,1)
        m=((P2[0][0]+P2[1][0])//2,(P2[0][1]+P2[1][1])//2-1);cv2.line(q,(P2[0][0]+w_,m[1]),(P2[1][0]-w_,m[1]),col,1)
    im[a:b,c:e]=q
def bulb(im,o,k,cam,R=95):
    x,y=(proj(cam,np.array([-.03,.86,.10]))[:2]);m=o['bulb']
    if k>0:im[m]=u8(np.array([255,240,190])*min(1,.35+k*.7));glow(im,x,y+4,R,.42*k)
def leaf_cal(im,x,y,w,h,s,q=1.,s0=None,col=(196,46,58),lit=(1,1,1)):
    """tear-off calendar on the wall; q 0..1 = the old sheet s0 lifts away"""
    a=np.zeros((h,w,3),np.uint8);a[:]=(250,244,228);a[:13]=col;a[13]=(110,24,40);txt(a,(w//2,13+(h-13)//2+1),s,VT(32),INK,'mm')
    for i in range(3):cv2.circle(a,(int(w*(i+.5)/3),6),2,(60,16,28),-1)
    z=u8(a*np.array(lit));im[y+3:y+h+4,x+3:x+w+4]=u8(im[y+3:y+h+4,x+3:x+w+4]*.45);im[y-1:y+h+1,x-1:x+w+1]=(26,16,30);im[y:y+h,x:x+w]=z
    if q<.92 and s0:
        b=np.zeros((h-13,w,3),np.uint8);b[:]=(250,244,228);txt(b,(w//2,(h-13)//2+1),s0,VT(32),INK,'mm');hh=max(2,int((h-13)*(1-q)));b=cv2.resize(b,(w,hh),interpolation=0);yy=y+13-int(26*q*q);b=u8(b*np.array(lit)*(1-.25*q));dx=int(14*q*q)
        y0=max(0,yy);im[y0:yy+hh,x+dx:x+dx+w]=b[y0-yy:];cv2.rectangle(im,(x+dx,yy),(x+dx+w,yy+hh),(40,26,40),1)
def tile(im,x,y,s,ang=0.,al=1.,lit=(1,1,1),inv=False):
    """one spoken word on a paper tile"""
    w=int(VT(32).getlength(s))+14;a=np.zeros((30,w,3),np.uint8);a[:]=INK;a[1:-1,1:-1]=(255,250,234);txt(a,(w//2+1,15),s,VT(32),INK,'mm');m=np.ones((30,w),bool);a=u8(a*np.array(lit))
    if abs(ang)>.5:a,m=rotz(a,m,ang)
    paste(im,a,m,x-m.shape[1]/2,y-m.shape[0]/2,al)
WM,WN,WE=(.35,1.,.35),(.40,.66,.50),(.75,.0,.95)     # day, dull day, evening
def kitchen(t,k,w,day=1.,cal=None,calq=1.,cal0=None,glas=1.,cards=None,**face):
    o=TB[k];wide=k in('talk','talk2','bgw','quietw');cam=CW if wide else CT;im=mixl(o,w);s=o['sky']
    sk=SKY[1] if day>=1 else SKY[0] if day<=0 else np.where((DZ<day)[...,None],SKY[1],SKY[0]);im[s]=sk[s]
    if day>.5:
        g=s&(X_<40);
    if cal:leaf_cal(im,30,112,60,58,cal,calq,cal0,lit=np.clip(tint_(w)*1.25,0,1))
    bl=(t*.31+.55)%1<.035
    if o['f'] is not None:
        kw=dict(o=.80,worry=0.,smile=.3,gaze=(0,-.05));kw.update(face)
        if bl:kw['o']=.06
        facep(im,o['f'],w,gl=glas,**kw)
    bulb(im,o,w[2],cam);sh=np.clip(tint_(w)*1.12,0,1.05)
    for P,tx in(cards or ()):quad(im,cam,P,ART[tx],o['z'],sh)
    if day>.5:dust(im,t,20)
    return im,cam
PILE=[(-.27,.46,.35,'moon'),(.02,.66,-.30,'leaf'),(.24,.56,.5,'sun'),(.08,.47,1.2,'key'),(.17,.70,-.9,'moon')]
FANC=[-.62,-.31,0.,.31,.62]
def fan(p,n=5,s=1.,spread=1.):return [(held((p[0]+.02,p[1]-.02,p[2]+.012*i+.02),(FANC[i])*spread,s=s),'back') for i in range(n)]
def lerpP(a,b,k,hop=0.):q=a*(1-k)+b*k;q=q+np.array([0,hop*math.sin(math.pi*k),0]);return q
# ------------------------------------------------ the score
BATC=lambda L:(94,226,170) if L>5 else (255,190,70) if L>2.4 else (255,92,96)
def cells(v,x,y,w,h,L,t):
    """ten cells, L of them full"""
    c=BATC(L)
    for i in range(10):
        a=x+int(round(i*w/10));b=x+int(round((i+1)*w/10))-2;f=cl(L-i);v[y:y+h,a:b]=(30,34,54);v[y+h-2:y+h,a:b]=(18,20,36)
        if f>0:
            hh=int(round(h*f));v[y+h-hh:y+h,a:b]=c;v[y+h-hh:y+h-hh+2,a:b]=u8(np.array(c)*.5+128);v[y+h-2:y+h,a:b]=u8(np.array(c)*.55)
def hud(v,t,t0,L,x=20,al=1.):
    u=ss(t,t0,t0+.2);y=int(lp(-50,26,u))
    if y<0:return
    w,h=150,38;v[y+3:y+h+3,x+3:x+w+3]=(6,6,12);v[y:y+h,x:x+w]=(14,16,34);v[y:y+2,x:x+w]=BATC(L);txt(v,(x+8,y+10),'POWER TO SPARE',SK,(190,196,226),'lm');cv2.rectangle(v,(x+7,y+17),(x+w-14,y+h-6),(150,156,190),1);v[y+22:y+h-11,x+w-13:x+w-9]=(150,156,190);cells(v,x+10,y+20,w-26,h-28,L,t)
def spark(v,p,q,t,n=5,bend=26,col=(255,214,110),wire=True):
    """energy leaks from the battery p to the drain q"""
    m=((p[0]+q[0])/2+bend,(p[1]+q[1])/2);B=[np.array([(1-u)**2*p[0]+2*u*(1-u)*m[0]+u*u*q[0],(1-u)**2*p[1]+2*u*(1-u)*m[1]+u*u*q[1]]) for u in np.linspace(0,1,24)];P=[np.array(B,np.int32)]
    if wire:cv2.polylines(v,P,False,(16,12,26),6);cv2.polylines(v,P,False,(96,84,128),3);cv2.polylines(v,P,False,(158,146,190),1)
    for i in range(n):
        b=B[int(((t*1.1+i/n)%1)*23)];x,y=int(b[0]),int(b[1]);cv2.circle(v,(x,y),4,(120,60,14),-1);cv2.circle(v,(x,y),3,col,-1);v[max(0,y-1):y+1,max(0,x-1):x+1]=(255,252,226)
# ------------------------------------------------ the room behind her eyes
_h=asset('headm_f');_ys,_xs=np.nonzero(_h['m']);_c=_h['im'][_ys.min():_ys.max(),_xs.min():_xs.max()];_cm=_h['m'][_ys.min():_ys.max(),_xs.min():_xs.max()]
def _port():
    a=np.zeros((66,50,3),np.uint8);a[:]=ramp(np.clip(.4+.3*(1-np.mgrid[0:66,0:50][0]/66.),0,.99),hx('1c4a5a 2e6c7c 4c94a0 7cbcbe b0dcd6'),.9) if False else (92,156,164);s=62/_cm.shape[0];q,m=resz(_c,_cm,s);paste(a,q,m,25-m.shape[1]/2,7)
    f=lambda x,y:(lambda p:(int(round((p[0]-_xs.min())*s+25-m.shape[1]/2)),int(round((p[1]-_ys.min())*s+7))))(apix(_h,(x,y,.08)))
    for sx in(-1,1):
        x,y=f(sx*.0325,.8095);a[y-1:y+2,x-3:x+4]=(240,232,224);a[y-1:y+2,x-1:x+2]=(40,20,16);a[y-2,x-4:x+5]=(30,14,14);a[y-6:y-4,x-4:x+5]=(34,18,18)
    x,y=f(0,.7355);a[y,x-6:x+7]=(110,34,36);a[y-1,[x-7,x-6,x+6,x+7]]=(110,34,36);return a
PORT=_port()
BLUR=cv2.GaussianBlur(mixl(TB['bg'],WM).astype(np.float32),(0,0),6)
def litf(o,k,y0,y1,x0,x1):return np.array([.26,.29,.50])+o['lit'][y0:y1,x0:x1,None]*k*np.array([1.05,.86,.60])
def eyes(im,t,op=1.):
    for cx in(92,208):
        u=(X_-cx)/36.;hh=15*np.clip(1-u*u,0,1)**.8;m=np.abs(Y_-104)<hh*op;e=(np.abs(Y_-104)<hh*op+3)&(np.abs(u)<1.08)&~m;im[e]=(12,8,24)
        c=np.roll(BLUR,int(-150+cx),1);im[m]=u8(np.floor(c[m]*.62/16+DZ[m][:,None])*16);l=(Y_<104-hh*op+3)&m;im[l]=u8(im[l]*.55)
def mind(t,aim,k,L,aim0=None,q=1.,words=(1.,1.,1.),fall=0.,tiles=("IT'S",'YOUR','TURN'),op=1.,port=1.,cable=0.):
    """k lamp strength, L battery, words = how far each tile hangs in place"""
    o=MD[aim];im=u8(o['n'].astype(np.float32)+o['l']*np.float32(k));lit=o['lit']
    if aim0 and q<1:p=MD[aim0];z=DZ>=q;im[z]=u8(p['n'].astype(np.float32)+p['l']*np.float32(k))[z];lit=np.where(z,p['lit'],lit)
    oo=dict(lit=lit);eyes(im,t,op if (t*.31)%1>.035 else .1)
    ys,xs=np.nonzero(o['pic']);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;pic=cv2.resize(PORT,(x1-x0,y1-y0),interpolation=0);im[y0:y1,x0:x1]=u8(pic*litf(oo,k,y0,y1,x0,x1))
    ys,xs=np.nonzero(o['card']);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;im[y0:y1,x0:x1]=u8(cv2.resize(ART['lamp'],(x1-x0,y1-y0),interpolation=0)*litf(oo,k,y0,y1,x0,x1))
    a=o['pt'];x,y=a['lamp'];
    if aim!='you' and q>.5:                                  # the beam itself
        d=np.array(a['end'])-np.array(a['lamp']);d=d/(np.linalg.norm(d)+1e-9);n_=np.array([-d[1],d[0]]);P=np.array([np.array([x,y])-n_*13,np.array([x,y])+n_*13,np.array([x,y])+d*190+n_*105,np.array([x,y])+d*190-n_*105]);z=np.zeros((H,W),np.uint8);cv2.fillConvexPoly(z,P.astype(np.int32),1);r=np.hypot(X_-x,Y_-y);b=z*np.clip(1-r/190,0,1)*.30*k;g=np.floor(b*12+DZ*(b>0))/12;im=u8(im+g[...,None]*np.array([255,206,120]))
    im[o['bulb']]=u8(np.array([255,240,190])*min(1,.25+.8*k));glow(im,x,y,44,.5*k)
    for i,(s,xx,yy) in enumerate(zip(tiles,(208,224,214),(150,183,216))):
        w=words[i];f=1-w;xx=xx+f*(18 if i%2 else -22);yy=yy+240*f*f+1.6*math.sin(t*2+i*2)*w
        if yy<520:l=litf(oo,k,int(cl(yy/H)*(H-1)),int(cl(yy/H)*(H-1))+1,int(xx),int(xx)+1)[0,0];tile(im,xx,yy,s,(-4+5*i)+f*(80 if i%2 else -70),1.,np.clip(l,0,1))
    c0,c9=MD['cells'][0],MD['cells'][9];x0,y0=int(c0['a'][0]),int(c0['a'][1])+1;x1,y1=int(c9['b'][0])+2,int(c0['b'][1])-1;cells(im,x0,y0,x1-x0,y1-y0,L,t);return im
# ------------------------------------------------ ward
def ward(t,k,w,day=1.,glas=0.,cal=None,lamp=None,**face):
    o=WD[k];im=mixl(o,w);s=o['sky'];im[s]=(SKY[1] if day>.5 else SKY[0])[s]
    if w[2]>0:l=o['lsh'];im[l]=u8(im[l]*.45+np.array([255,214,140])*.62*min(1,w[2]));x,y=o['pt']['lamp'];glow(im,x,y,110,.30*w[2])
    if cal:x,y=o['pt']['cal'];leaf_cal(im,int(x)-6,int(y)-4,60,58,cal,lit=np.clip(tint_(w)*1.25,0,1))
    kw=dict(o=.70,worry=.2,smile=0.,gaze=(0,0));kw.update(face)
    if (t*.31)%1<.035:kw['o']=.06
    facep(im,o['f'],w,gl=glas,**kw);dust(im,t,16,k=.7);return im
# ------------------------------------------------ her face, close
def _fbg(day):
    c=mixl(TB['bgw'],WM if day else (.8,0,.55)).astype(np.float32);c=cv2.resize(c,None,fx=2.1,fy=2.1)[150:150+H,150:150+W] if False else cv2.warpAffine(c,np.float32([[1.9,0,-180],[0,1.9,-150]]),(W,H),borderMode=cv2.BORDER_REFLECT);c=cv2.GaussianBlur(c,(0,0),6);return u8(np.floor(c/14+DZ[...,None])*14)
FBG=[_fbg(0),_fbg(1)]
def face(t,k='F',day=1,o=.62,worry=.2,smile=0.,gaze=(0,0),gl=1.,lit=1.,dy=0,shade=None):
    """gl: 0 no glasses, 1 on; between: they come down onto her nose"""
    d=FC[k];im=FBG[1 if day else 0].copy();dust(im,t,20)
    if (t*.31+.2)%1<.04:o=.06
    a=fpaint(d['im'],d['P'].astype(float),d['face'],o,worry,gaze,1.,0.,smile);P=d['P'];x,y=P[...,0]+.0075,P[...,1]-.6985;lp_=d['face']&(np.abs(x)<.036)&(np.abs(y)<.020)&(a.sum(-1)>150);a[lp_]=u8(a[lp_]*.5+d['im'][lp_]*.5*np.array([1.,.90,.88]));a1=a.copy();a=age_(a,P,d['face'])
    j=(np.abs(a.astype(int)-a1).sum(-1)>0)&(a.sum(-1)>330)&~((P[...,1]<.795)&(np.abs(np.abs(P[...,0]+.006)-.036)<.027));a[j]=a1[j]
    if gl>0:
        g=glasses_(a.copy(),d);mm=(np.abs(g.astype(int)-a).sum(-1)>0)
        if gl>=1:a=g
        else:off=int(-150*(1-gl)**1.5);gg=np.roll(g,off,0);m2=np.roll(mm,off,0)&d['m'];a[m2]=gg[m2]
    if shade is not None:                                    # lamp light from one side
        f=np.clip(.5+.5*np.sin((X_-150)/110.),0,1)[...,None];a=u8(a*(np.array([.42,.44,.72])*(1-shade*f)+np.array([1.12,.92,.62])*shade*f));im=u8(im*(.55+.3*shade))
    a=u8(a*lit) if shade is None else a;b=int(round(1.2*math.sin(t*2)))+dy;m=d['m'];e=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;paste(im,np.zeros((H,W,3),np.uint8)+np.array([22,12,30],np.uint8),e,0,b);paste(im,a,m,0,b);return im
# ------------------------------------------------ painted solids: a mask pumped up and lit
def solid(m,pal,r=10.,nz=0.,seed=1,gl=.25,ol=(18,8,26),amb=.10):
    m=m.astype(np.uint8);d=cv2.distanceTransform(m,cv2.DIST_L2,5);h=np.sqrt(np.clip(1-(1-np.clip(d/r,0,1))**2,0,1))*r
    if nz:h=h+nz*noise(*m.shape,6,seed)
    h=cv2.GaussianBlur(h.astype(np.float32),(0,0),1.);gy,gx=np.gradient(h);n=np.sqrt(gx*gx+gy*gy+1);l=(.50*gx+.60*gy+.64)/n;sp=np.clip((.27*gx+.33*gy+.90)/n,0,1)**30;v=amb+.72*np.clip(l,0,1)+gl*sp;im=ramp(np.clip(v,0,.99),pal,.85);m=m>0;im[m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0)]=ol;return im,m
NRV=hx('100c2c 1c1846 2c2866 3e3c88 5454a6 7072c0 9296d6 b8bce8 dfe2f8');RCP=hx('04201e 0a3a36 125a52 1e7e70 36a08c 5ec0a6 92dcc0 c8f2de');MEMP=hx('3a1230 602048 8c3664 b45680 d67e9c eeaabc fcd8dc');GOLDP=hx('7a3c04 b86a0c eaa01e ffce4a fff0a8 ffffff');PLUG=hx('2a1050 481c80 6a34ac 9058d0 b888ea dcc0fa ffffff')
def _syn():
    n=noise(H,W,22,3);im=ramp(np.clip(.22+.20*n+.14*noise(H,W,7,8)+.12*(Y/H),0,.99),hx('0a0818 140e28 20163a 301e4c 442a5e'),.9)
    m=((X_-150)/118)**2+((Y_-128)/98)**2<1;m|=(np.abs(X_-150-16*np.sin(Y_*.02))<44)&(Y_<120);m&=Y_<220+0*X_;b,mm=solid(m,NRV,30,5.,4);im[mm]=b[mm]
    low=Y_>322+4*np.sin(X_*.05);c=ramp(np.clip(.30+.22*noise(H,W,16,9)+.10*noise(H,W,5,4)-.0008*(Y_-320),0,.99),hx('1a0a26 2c1238 44204e 5e3064 7a467a 9a6290'),.9);im[low]=c[low]
    for row,off in((316,0),(330,4)):
        for x in range(-4,W+8,8):kit._b(im,x+off,row+4*math.sin((x+off)*.05),4,MEMP,(40,10,30))
    for x in range(40,262,8):
        yy=128+98*math.sqrt(max(0,1-((x-150)/118)**2));yy=min(yy,220)
        if yy>150:kit._b(im,x,yy,4,MEMP,(40,10,30))
    return im
SYN=_syn();RX=[42,96,150,204,258]
def _rec(s):
    z=np.zeros((70,60),np.uint8);cv2.ellipse(z,(30+s*13,36),(9,30),s*-6,0,360,1,-1);cv2.ellipse(z,(30+s*17,12),(9,10),0,0,360,1,-1);return solid(z,RCP,9,2.,6)
REC={s:_rec(s) for s in(-1,1)}
def bead(im,x,y,r=5):kit._b(im,x,y,r,GOLDP,(70,30,4))
def plug(im,x,y):
    z=np.zeros((26,26),np.uint8);cv2.circle(z,(13,13),9,1,-1);a,m=solid(z,PLUG,9,0,1,.4);cv2.line(a,(8,13),(18,13),(60,24,110),2);paste(im,a,m,x-13,y-13)
def synapse(t,rel,plugq,blocked):
    """gold messenger leaves the nerve ending and opens the doors below; violet tablet pieces sit in the doors first"""
    im=SYN.copy()
    for i in range(16):                                      # packets waiting inside
        a,b,c_,d,e=RR[100+i];x=150+(a-.5)*150+2*math.sin(t*2+i);y=96+b*88+2*math.cos(t*1.7+i)
        z=((x-150)/104)**2+((y-128)/84)**2
        if z>1:continue
        cv2.circle(im,(int(x),int(y)),11,(18,14,50),-1);cv2.circle(im,(int(x),int(y)),10,(126,130,206),1)
        for q in range(4):bead(im,x+4.4*math.cos(q*1.57+i),y+4.4*math.sin(q*1.57+i),3)
    for i,x in enumerate(RX):
        pq=cl(plugq*5-i*.7);op=(1-ss(pq,.4,.9))*ss(rel,.1+.08*i,.3+.08*i);g=6*op
        if op>.3:
            for j in range(4):u=(t*1.4+j/4+i*.3)%1;cv2.circle(im,(int(x+5*math.sin(u*9+j)),int(352+u*70)),2,(150,255,210) if u<.6 else (70,170,150),-1)
            glow(im,x,360,44,.35*op,(80,220,170))
        for s in(-1,1):a,m=REC[s];paste(im,a,m,x-30+s*g,292)
        if op>.5:bead(im,x,300+math.sin(t*5+i),5)
        if pq>0:plug(im,x+(1-pq)*(-60+30*i),lp(180+20*i,301,ss(pq,0,1)))
    for i in range(22):
        a,b,c_,d,e=RR[150+i];u=(t*(.55+.35*c_)+a)%1;x0=70+b*160;x1=RX[i%5]+(d-.5)*30
        if blocked>.4:y=222+math.sin(u*3.14)*(62+8*e);x=lp(x0,x1,u)
        else:y=222+u*70;x=lp(x0,x1,u)
        if rel>.05+.5*e:bead(im,x,y,4.4)
    return im
# ------------------------------------------------ lungs
def lung(t,q):
    d=FC['lung'];im=LBG.copy();P=d['P'];br=1+.018*math.sin(t*4.2);a=d['im'].copy();n=LNZ;w=np.clip((.505-P[...,1])/.05,0,1)*(P[...,0]<-.01)*d['m'];h,wd=d['m'].shape;dz=np.tile(B8+.5,(h//8+1,wd//8+1))[:h,:wd];k=d['m']&(w*(.55+.6*n)*q>dz*.8);g=(a@np.array([.3,.59,.11]))/255;c=hx('4a1c10 86401c c07830 e4ac50 f6d88c fff2c8')[np.clip((g*6.2).astype(int),0,5)];a[k]=u8(a[k]*.25+c[k]*.75)
    A,M_=resz(a,d['m'],br*.98);paste(im,A,M_,150-M_.shape[1]/2,232-M_.shape[0]/2);dust(im,t,18,(150,170,220),.7)
    for i in range(12):                                      # germs riding down the windpipe
        a_,b,c_,e,f=RR[210+i];u=(t*.55+a_)%1;P_=[(146,60),(146,150),(118,196),(84,262+20*b)];pt=P_[0];s=u*3;j=min(2,int(s));r=s-j;x=lp(P_[j][0],P_[j+1][0],r)+5*(b-.5)*2;y=lp(P_[j][1],P_[j+1][1],r)
        if q>.05:kit._b(im,x,y,3,hx('0c3a20 1c6a34 3ea04a 86d070 d6f6b0'),(6,30,16));kit._b(im,x+4,y+2,3,hx('0c3a20 1c6a34 3ea04a 86d070 d6f6b0'),(6,30,16))
    if q>.3:glow(im,92,300,56,.30*(.8+.2*math.sin(t*4)),(255,150,60))
    return im
LBG=bgd('0a1024 101a38 18284e 243a66',4,(150,240,130));LNZ=cv2.resize(noise(H,W,14,6).astype(np.float32),(300,360))
# ------------------------------------------------ table top, for the glass and the tablet
def _tt():
    o=TB['bg'];c=mixl(o,(.4,.55,.75));c=cv2.warpAffine(c,np.float32([[1.5,0,-75],[0,1.5,-330]]),(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);up=cv2.GaussianBlur(c.astype(np.float32),(0,0),5);r=Y_<300;c[r]=u8(np.floor(up[r]/14+DZ[r][:,None])*14)
    v=.50+.06*noise(H,W,30,4)+.05*np.sin(X_*.9)*np.sin(Y_*.9)+.20*np.exp(-(((X_-150)/130)**2+((Y_-380)/80)**2))-.10*np.abs(X_-150)/150;k=Y_>=300;c[k]=ramp(np.clip(v,0,.99),hx('141a3c 1e2650 2a3466 3a467c 505c92 6c78aa 8e98c0'),.9)[k];c[298:301]=(20,18,44);return c
TT=_tt()
def drink(t,q):
    """the last drops from the jug; the glass stays empty"""
    im=TT.copy();j=PR['jug'];ang=44+8*math.sin(min(1,q*2)*1.57);a,m=rotz(j['im'][:,::-1].copy(),j['m'][:,::-1].copy(),-ang,1.05) if False else rotz(j['im'],j['m'],ang,1.05);paste(im,a,m,205-m.shape[1]/2,150-m.shape[0]/2)
    g=PR['glass'];gx,gy=62,220;shadow(im,g['m'],gx+16,gy+14);w=PR['water'][0];sx,sy=120,192
    n=max(0,1-q*2.6)
    if n>0:
        for y in range(sy,gy+190):
            ww=1+2.4*n*(math.sin(y*.3-t*30)*.3+.8);im[y,int(sx+18-ww):int(sx+18+ww+1)]=(150,212,236)
    for i in range(3):
        u=q*2.2-.55-i*.55
        if 0<u<.45:y=sy+u*u*980;kit._b(im,sx+18,min(y,gy+186),4,OX,(8,20,40))
    base=im.copy();paste(im,w['im'],w['m'],gx,gy);a=g['im'];m=g['m'];z=np.zeros((H,W),bool);z[gy:gy+m.shape[0],gx:gx+m.shape[1]]=m;ga=np.zeros((H,W,3));ga[gy:gy+m.shape[0],gx:gx+m.shape[1]]=a;im[z]=u8(im[z]*.66+ga[z]*.36);e=z&~(cv2.erode(z.astype(np.uint8),np.ones((3,3)))>0);im[e]=(226,238,246);hl=z&(np.abs(X_-(gx+34)-(Y_-gy)*.06)<2.5)&(Y_>gy+34)&(Y_<gy+170);im[hl]=(250,254,255);cv2.ellipse(im,(gx+80,gy+26),(60,14),0,0,360,(236,246,250),1);return im
def _boxart():
    d=PR['box'];a=d['im'].copy();txt(a,(88,48),'BLADDER',VT(32),(60,40,110),'mm');return a,d['m']
BOXA=_boxart()
def tablets(t,q,bl=0.):
    im=TT.copy();a,m=BOXA;s=1.25;a,m=resz(a,m,s);shadow(im,m,34,262);paste(im,a,m,24,250);d=PR['blis'];shadow(im,d['m'],84,372,.6);paste(im,d['im'],d['m'],76,362)
    d=PR['tab'];y=lp(-130,150,ss(q,0,1));r=math.sin(min(1,q)*3.14)*18;a,m=rotz(d['im'],d['m'],r,1.25);glow(im,150,y+70,110,.25,(190,160,255));paste(im,a,m,150-m.shape[1]/2,y+70-m.shape[0]/2);return im
def _bl():
    d=FC['blad'];a=d['im'].copy();m=d['m'];f=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9)));ff=f.copy();c,_=cv2.findContours(f,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);f=np.zeros_like(f);cv2.drawContours(f,[max(c,key=cv2.contourArea)],-1,1,-1);bad=(f>0)&(~m|(a.sum(-1)<110));bad&=cv2.erode(f,np.ones((5,5)))>0;bad=cv2.dilate(bad.astype(np.uint8),np.ones((3,3)));a=cv2.inpaint(a,bad,4,cv2.INPAINT_TELEA);return resz(a,f>0,1.38)
BLA=_bl()
def bladder(im,t,x,y,k=1.):
    a,m=BLA;s=1+.012*math.sin(t*4);a,m=resz(a,m,s);r=84;d=np.hypot(X_-x,Y_-y);im[d<r*k+4]=(14,8,26);im[d<r*k+2]=(250,226,170);z=d<r*k;im[z]=ramp(np.clip(.4+.3*noise(H,W,14,3),0,.99),hx('14183a 1e2650 2c3a6a'),.9)[z];b=im.copy();paste(b,a,m,x-m.shape[1]/2,y-m.shape[0]/2);im[z]=b[z]
