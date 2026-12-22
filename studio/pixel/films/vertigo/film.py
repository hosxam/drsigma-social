import sys;sys.path.insert(0,'/home/claude/px/vid/vertigo')
from people import *
import kit,functools,lab
from lab import Rx,Ry,Rz,slerp,draw,simulate,SL,SEND,PAL,LAT,crystal,at
noise=functools.lru_cache(64)(noise);LA='/home/claude/px/vid/vertigo/assets_local/'
C,DUR=cues('vertigo',dict(roll=('you roll',0,.08),room=('the whole room',0,-.06),why=('why',0,-.08),go=('go into',0,-.10),past=('past the',0,-.05),drum=('drum',0,.16),loops=('there are three',0,-.02),three=('three little',0,0),little=('little loops',0,0),lps=('loops filled',0,0),fluid=('filled with',0,-.03),turn=('thats how',0,-.06),
    moves=('the fluid moves',0,-.08),hairs=('and tiny',0,-.03),bend=('bend',0,-.05),nxt=('and next',0,-.08),bed=('a bed of',0,-.05),real=('real ones',0,-.06),made=('made of',0,-.06),night=('one night',0,-.08),loose=('come loose',0,-.02),fall=('and they fall',0,-.08),wrong=('the wrong',0,-.04),
    now=('now every',0,-.08),they=('they roll',0,-.04),withm=('the fluid moves with',0,-.08),hb2=('the hairs',0,-.04),brain=('and your brain',0,-.08),isnt=('that isnt',0,-.05),stop=('you stop',0,-.08),settle=('they settle',0,-.05),secs=('seconds',0,-.06),gone=('gone',0,-.05),
    hearing=('your hearing',0,-.02),normal=('normal',0,-.03),scan=('so you dont',0,-.05),noscan=('need a scan',0,.10),tab=('and a dizziness',0,-.08),cant=('cant lift',0,-.05),but=('but you can',0,-.05),lay=('lay him',0,-.08),tn=('and turn the head',0,-.04),eyes=('the eyes',0,-.08),which=('that tells',0,-.06),ear=('ear then',0,-.05),
    one=('then one',0,-.06),another=('and another',0,-.05),drop=('and the crystals',0,-.05),home=('back home',0,-.03),end=('you roll',1,-.10),still=('and the room',0,-.05)),tail=1.25)
BT=np.tile(B8+.5,(100,100));bbx=lambda im:BT[:im.shape[0],:im.shape[1]]
P_=lambda n:pickle.load(open(LA+n+'.pkl','rb'))
_bd=P_('bed');BED=[Man(_bd[i]) for i in range(9)];_tr=P_('tr');TRS=[Man(_tr[i]) for i in range(len(_tr))];_yw=P_('yaw');YAW=[Man(_yw[i]) for i in range(9)];EYE1=Man(P_('eye1')[0]);PROF=P_('prof');PM=Man(PROF[0])
S2=lambda n:np.mgrid[0:n[0],0:n[1]].astype(float)
def shp(im,pts,pal,v=.5,ol=(14,10,24),lw=1):
    k=np.zeros(im.shape[:2],np.uint8);p=np.round(np.array(pts,float)).astype(np.int32);cv2.fillPoly(k,[p],1);k=k>0;im[k]=rmp(np.broadcast_to(v,im.shape[:2]),pal,im)[k]
    if ol:cv2.polylines(im,[p],True,ol,lw)
    return k
def rmp(v,pal,im=None,d=.9):
    p=hx(pal) if isinstance(pal,str) else pal;b=BT[:v.shape[0],:v.shape[1]];return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+(b-.5)*d),0,len(p)-1).astype(int)].astype(np.uint8)
# ------------------------------------------------------------ bedroom: back wall that spins
RN=640
def mk_room():
    Y,X=S2((RN,RN));n=noise(RN,RN,1.2,3);n2=noise(RN,RN,30,4);L=np.exp(-(((X-472)/120)**2+((Y-330)/120)**2));Mn=np.exp(-(((X-190)/120)**2+((Y-230)/130)**2))
    st=(((X+9)//20).astype(int)%2)*.055;im=rmp(.17+st+.05*n2+.012*n+.52*L+.10*Mn,'0c0a22 16143a 241e52 382a66 54386e 7c4c6e aa6a68 d89668 f8c884')
    fl=(((X-10)%40-20)**2+((Y-10)%46-23)**2)<9;im[fl&(((X+9)//20).astype(int)%2>0)]=(im[fl&(((X+9)//20).astype(int)%2>0)]*.8+np.array([60,46,70])*.4).clip(0,255).astype(np.uint8)
    im[:96]=rmp(.10+.05*n2+.3*L,'0a081c 141232 201c48 30285a')[:96];im[96:102]=(84,70,110);im[102:104]=(10,8,24)          # ceiling
    im[448:462]=rmp(.45+.4*L,'1c1838 3a3260 6a5a8a a890b0 e0c8c0')[448:462];im[462:464]=(8,6,18);im[464:]=rmp(.34+.05*noise(RN,RN,.8,7,11.)+.3*L,'140a18 281424 402032 5e3240 804a4c a46a5a')[464:]
    # window with moon
    x0,x1,y0,y1=118,262,150,322;sk=rmp(.12+.30*(Y-y0)/170+.5*np.exp(-(((X-206)**2+(Y-204)**2)/(2*34**2))),'060a26 0c1640 163064 285090 5c86bc a8cce4');im[y0:y1,x0:x1]=sk[y0:y1,x0:x1];r=np.random.default_rng(2)
    for i in range(38):a,b=int(r.integers(y0+4,y1-40)),int(r.integers(x0+4,x1-4));im[a,b]=(230,236,255)
    k=np.hypot(X-206,Y-204)<21;im[k]=rmp(.80-.010*(X-196)-.006*(Y-200)+.07*noise(RN,RN,4,9),'6a7ca4 a4b4cc d8e0e4 f8f8ec ffffff')[k];hl=np.zeros((RN,RN),bool);hl[y0:y1,x0:x1]=1;k=(Y>288+10*np.sin(X*.05)+6*np.sin(X*.13))&hl;im[k]=(10,14,36)
    for a,b,c,d in((x0-8,y0-8,x1+8,y0),(x0-8,y1,x1+8,y1+9),(x0-8,y0-8,x0,y1+9),(x1,y0-8,x1+8,y1+9),(187,y0,192,y1),(x0,232,x1,237)):cv2.rectangle(im,(a,b),(c,d),(214,196,206),-1);cv2.rectangle(im,(a,b),(c,d),(24,16,36),1)
    for sd,cx in((-1,102),(1,278)):
        w=30+5*np.sin(Y*.02);k=(np.abs(X-cx)<w)&(Y>134)&(Y<430);im[k]=rmp(.45+.30*np.sin((X-cx)*.42+np.sin(Y*.02)*1.5)-.0006*(Y-134)+.12*Mn,'10244a 1a3c66 2a5c86 4684a4 78b2c0')[k];im[(np.abs(np.abs(X-cx)-w)<1)&(Y>134)&(Y<430)]=(8,12,30)
    cv2.rectangle(im,(66,126),(314,133),(200,150,90),-1);cv2.rectangle(im,(66,126),(314,133),(30,18,26),1)
    # lamp on a night table, picture, door
    cv2.rectangle(im,(428,392),(530,470),(92,54,48),-1);cv2.rectangle(im,(428,392),(530,398),(150,94,70),-1);cv2.rectangle(im,(428,392),(530,470),(22,10,20),2);cv2.rectangle(im,(438,406),(520,430),(70,38,40),-1);cv2.circle(im,(479,418),3,(230,180,100),-1);cv2.rectangle(im,(438,436),(520,460),(70,38,40),-1);cv2.circle(im,(479,448),3,(230,180,100),-1)
    cv2.rectangle(im,(474,352),(482,392),(180,120,70),-1);cv2.ellipse(im,(478,390),(17,5),0,0,360,(120,74,50),-1);p=np.array([(448,352),(508,352),(494,304),(462,304)]);cv2.fillPoly(im,[p],(255,226,140));cv2.fillPoly(im,[np.array([(466,350),(490,350),(486,308),(470,308)])],(255,248,208));cv2.polylines(im,[p],True,(60,26,26),2)
    cv2.rectangle(im,(352,190),(420,276),(190,140,80),-1);cv2.rectangle(im,(358,196),(414,270),(38,70,96),-1);cv2.fillPoly(im,[np.array([(358,270),(358,246),(376,222),(390,242),(400,230),(414,250),(414,270)])],(84,130,110));cv2.circle(im,(400,212),6,(250,220,140),-1);cv2.rectangle(im,(352,190),(420,276),(26,14,24),1)
    cv2.rectangle(im,(556,196),(636,452),(96,62,66),-1);cv2.rectangle(im,(556,196),(636,452),(22,12,24),2);cv2.rectangle(im,(568,212),(626,310),(78,48,56),-1);cv2.rectangle(im,(568,326),(626,440),(78,48,56),-1);cv2.circle(im,(566,330),4,(230,190,110),-1)
    cv2.rectangle(im,(8,180),(60,452),(70,48,66),-1);cv2.rectangle(im,(8,180),(60,452),(18,10,24),2)
    for i in range(4):
        y=236+i*54;cv2.line(im,(8,y),(60,y),(24,14,28),2);x=12
        while x<54:w=int(r.integers(4,8));h_=int(r.integers(26,42));c=[(190,70,70),(70,120,150),(220,170,80),(110,80,140),(80,140,110)][int(r.integers(5))];cv2.rectangle(im,(x,y-h_),(x+w,y-1),c,-1);cv2.rectangle(im,(x,y-h_),(x+w,y-1),(18,10,24),1);x+=w+1
    return im
ROOM=mk_room()
def rotroom(a,cx,cy,h=H,w=W,sc=1.,ox=320,oy=300):
    A=cv2.getRotationMatrix2D((ox,oy),a,sc);A[0,2]+=cx-ox;A[1,2]+=cy-oy;return cv2.warpAffine(ROOM,A,(w,h),flags=0,borderMode=cv2.BORDER_REFLECT)
def room(im,a,sp,cx=150,cy=230,**k):
    """sp = spin speed 0..1 : ghost copies trail behind"""
    q=round(a/6)*6 if sp>.03 else a;im[:]=rotroom(q,cx,cy,im.shape[0],im.shape[1],**k)
    if sp>.05:
        for j,th in((1,.42*sp),(2,.26*sp)):g=rotroom(q-j*13*sp,cx,cy,im.shape[0],im.shape[1],**k);m=np.roll(BT,j*3,1)[:im.shape[0],:im.shape[1]]<th;im[m]=g[m]
# ------------------------------------------------------------ the bed in front
def mk_bedfront():
    im=np.zeros((H,W,3),np.uint8);m=np.zeros((H,W),bool);n=noise(H,W,1,5);n2=noise(H,W,16,6);X,Y=X_,Y_
    e=334+4*np.sin(X*.03+1);k=Y>e;im[k]=rmp(.50+.10*n2+.02*n-.0022*(Y-e),'141a40 24305e 3c4c80 6072a4 90a4c8 c4d2e6 eef2fa')[k];m|=k
    q=np.abs((X-88)/112.)**3.4+np.abs((Y-322)/(38+5*np.sin(X*.05)))**3.0;k=q<1;v=.66-.0028*(X-60)-.0050*(Y-300)+.09*np.sin(X*.10+Y*.13+n2)-.30*np.exp(-(((X-98)/70)**2+((Y-296)/15)**2));im[k]=rmp(v,'2a2e5c 484e84 7480b0 a8b4d4 d6def0 f8faff')[k];im[(np.abs(q-1)<.05)]=(16,16,40);m|=q<1.05
    return im,m
BFI,BFM=mk_bedfront();NB=noise(H,W,26,9)
DUV='2a1a10 5c3a16 926020 c48c34 e6b85c f8dc98 fff2cc'
def bedman(im,t,k,sp=0.,face=None,dy=0,breath=True):
    """k 0 on his back .. 1 on his right side"""
    f=int(round(cl(k)*8));m=BED[f];kw=dict(open=(1.,1.),gaze=(0,0));kw.update(face or {});a=m.face(**kw);im[BFM]=BFI[BFM];br=1.3*math.sin(t*1.9) if breath else 0
    x,y=178,int(round(lp(268,256,cl(k))))+dy
    sh=np.zeros((H,W),bool);put(im,a,m.m,x,y)
    # hair sinks in the pillow: pillow lip in front
    lip=(np.abs((X_-104)/116.)**3.4+np.abs((Y_-338)/22.)**3<1)&(Y_>334+3*np.sin(X_*.07));im[lip]=BFI[lip];im[(np.abs(Y_-(334+3*np.sin(X_*.07)))<.8)&(X_<212)]=(60,66,110)
    # duvet over the shoulder
    u=cl(k);e=lp(222,238,u)+ (Y_-250)*(-.16)+6*np.sin(Y_*.05+1)+br;top=lp(232,176,u)+26*np.exp(-((X_-250)/40)**2)*0+ (300-X_)*lp(-.10,.05,u)+3*np.sin(X_*.09);k_=((X_>e)&(Y_>top))|(Y_>352+5*np.sin(X_*.04));v=.52+.15*np.sin(X_*.06+Y_*.045+NB*.35)+.08*np.sin(X_*.03-Y_*.09+u*2)-.0011*(Y_-200)+.012*br;q=((X_+Y_)%34<2)|((X_-Y_)%34<2);v=v-.13*q;im[k_]=rmp(v,DUV)[k_]
    ed=k_&~cv2.erode(k_.astype(np.uint8),np.ones((3,3),np.uint8)).astype(bool);im[ed]=(30,16,14);r2=k_&~cv2.erode(k_.astype(np.uint8),np.ones((9,9),np.uint8)).astype(bool)&~ed;im[r2]=rmp(v+.22,DUV)[r2]
SPIN0=lambda q:0 if q<0 else -(q**2*220 if q<.5 else 55+220*(q-.5))
# ------------------------------------------------------------ hud
def spinbar(v,t,val,x=26,y=26):
    w,h=218,28;v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y:y+h,x:x+w]=(12,20,34);cv2.rectangle(v,(x,y),(x+w-1,y+h-1),(150,164,172),1);c=(90,220,170) if val<.25 else (244,190,70) if val<.6 else (244,72,84);a=t*(1+9*val)
    cv2.circle(v,(x+15,y+14),9,CR_,-1);[cv2.line(v,(x+15,y+14),(int(x+15+8*math.cos(a+j*2.094)),int(y+14+8*math.sin(a+j*2.094))),(22,18,30) if j else (224,40,56),2) for j in range(3)];txt(v,(x+30,y+14),'SPIN',VT(32),c,'lm')
    n=int(math.ceil(10*cl(val)-.02))
    for i in range(10):x0=x+94+i*12;cv2.rectangle(v,(x0,y+7),(x0+8,y+20),c if i<n else (34,44,60),-1)
CR_=(238,230,210)
BONEBG=None
def mk_bone():
    """spongy temporal bone, dark, with a clean hollow in the middle"""
    a=noise(H,W,5,21);b=noise(H,W,2.2,22);r=np.hypot((X_-150)/1.0,(Y_-240)/1.15);v=.40+.10*noise(H,W,20,2)+.05*b-.0008*(Y_-200);hol=(a>.25+.0*r);v=np.where(hol,v*.42,v+.10*np.clip(np.roll(a,(2,2),(0,1))-a,-.6,.9));v*=np.clip((r-92)/85,0,1)**.8;v+=.055+.10*np.exp(-(r/80)**2);return rmp(v,'070714 0e0e24 1a1a3c 2c2a56 463f70 6c5f8c 9c8aa8 ccb8c4 ece0da')
BONEBG=mk_bone();NIGHT=(BONEBG*np.array([.62,.72,1.0])).astype(np.uint8)
def dust(im,t,n=26,c=(120,140,190),seed=1):
    r=np.random.default_rng(seed)
    for i in range(n):x,y=(r.uniform(0,W)+t*r.uniform(-9,9))%W,(r.uniform(0,H)+t*r.uniform(4,14))%H;im[int(y),int(x)]=c
def num(v,x,y,s,col):x,y=int(x),int(y);cv2.circle(v,(x+1,y+2),13,(6,6,12),-1);cv2.circle(v,(x,y),13,(18,16,30),-1);cv2.circle(v,(x,y),12,col,1);txt(v,(x+1,y),s,VT(32),col,'mm')
# ------------------------------------------------------------ ear canal fly-through
def tunnel(t,q):
    """q 0..1 travel; drum waits at the end"""
    cx,cy=150+10*math.sin(q*3),240+8*math.cos(q*4);dx,dy=X_-cx,(Y_-cy)*.92;r=np.hypot(dx,dy)+1e-3;th=np.arctan2(dy,dx);z=70./r;u=z*2.2+q*5.2;nz=TN[(u*36).astype(int)%512,((th+np.pi)/(2*np.pi)*511).astype(int)];ring=.07*np.sin(u*7+nz*.7)
    v=.92-.62*np.clip(z*.42,0,1.15)+.05*nz+ring-.16*np.sin(th+2.3)*0+.10*np.clip(-(dx*.6+dy*.8)/r,-.6,1);im=rmp(v,'1a0410 3a0c18 681e26 964038 bc6448 d88c64 eeb48c fcd8b4')
    r_=np.random.default_rng(8)
    for i in range(46):    # fine hairs of the outer canal
        a=r_.uniform(0,6.28);zz=(r_.uniform(0,1)*1.6-q*2.6)
        if zz<.12 or zz>1.0:continue
        R=70/zz*.55;x,y=cx+R*math.cos(a),cy+R*math.sin(a);l=16/zz*.5;cv2.line(im,(int(x),int(y)),(int(x-l*math.cos(a+.7)),int(y-l*math.sin(a+.7))),(70,34,24),1)
    return im,cx,cy
TN=noise(512,512,3,31)
def mk_drum():
    n=300;y,x=S2((n,n));x=(x-150)/138;y=(y-150)/138;r=np.hypot(x,y);a=np.arctan2(y,x);u=np.hypot(x-.02,y-.10);v=.62-.16*r+.07*np.sin(a*46+3*np.sin(a*3))*np.clip(r*1.2-.2,0,1)+.22*np.clip(1-u*1.3,0,1)+.03*noise(n,n,8,3)-.14*x*.5+.10*np.clip(-(x+y)*.6,0,1);im=rmp(v,'3a1a26 5c3040 84505c ac7c80 cea8a0 e6cebc f6eadb fffaf0');m=r<1
    k=(r>.90)&m;im[k]=rmp(.5+.4*np.clip(-(x+y),-1,1),'4a1a1c 7c3630 b06650 dca080 f6d0b0')[k]
    ca=np.radians(55);d=np.cos(ca)*(x-.02)+np.sin(ca)*(y-.10);e=np.abs(-np.sin(ca)*(x-.02)+np.cos(ca)*(y-.10));k=(d>.06)&(d<.66)&(e<d*.26);im[k&(BT[:n,:n]<.86-.5*d)]=(255,255,246)      # cone of light, front-low = 5 o'clock in a right ear
    P=lambda p:(int(150+p[0]*138),int(150+p[1]*138))
    for w,c in((17,(70,34,40)),(13,(214,176,146)),(6,(250,228,196))):cv2.line(im,P((.02,.10)),P((.20,-.60)),c,w);cv2.circle(im,P((.02,.10)),w//2+2,c,-1)     # malleus handle
    cv2.circle(im,P((.27,-.64)),10,(70,34,40),-1);cv2.circle(im,P((.27,-.64)),8,(250,228,196),-1);return im,m
DRI,DRM=mk_drum()
# ------------------------------------------------------------ hair cells under the jelly flap
GX,GY=150,330
def mk_amp():
    X,Y=X_,Y_;n=noise(H,W,1.3,3);n2=noise(H,W,18,4);top=128-34*np.exp(-((X-150)/92)**2)+4*np.sin(X*.04);bot=330-52*np.exp(-((X-150)/50)**4)+36*np.clip(np.abs(X-150)/130-.45,0,1)*0-46*np.clip((np.abs(X-150)-88)/60,0,1);lum=(Y>top)&(Y<bot)
    im=BONEBG.copy();fl=rmp(.30+.10*n2+.18*np.exp(-((Y-200)/90)**2)+.10*np.clip((190-X)/200,0,1),'04202c 083a48 0e5a66 1a7e84 34a49e 66c8ba a8ead6');im[lum]=fl[lum]
    d=np.minimum(np.abs(Y-top),np.abs(Y-bot));w=(~lum)&(((Y<=top)&(top-Y<24))|((Y>=bot)&(Y-bot<24)));cel=cells_(X,Y);dd=np.where(Y<=top,top-Y,Y-bot);im[w]=rmp(.72-.018*dd+cel,'2a0c24 4e1c3c 7c3456 aa5470 cc7e8c e6aaa8 f8d4c6')[w];im[(np.abs(Y-top)<1.2)|(np.abs(Y-bot)<1.2)]=(24,6,24);im[((np.abs(top-Y-24)<1)|(np.abs(Y-bot-24)<1))]=(20,8,28)
    # nerve bundle leaving the crest
    for i in range(15):
        x=112+i*5.4;p=bez([(x,300),(x+(150-x)*.2,360),(150+(x-150)*.35,410),(150+(x-150)*.25+30,520)],30).astype(np.int32);cv2.polylines(im,[p],False,(60,30,10),5);cv2.polylines(im,[p],False,[(214,160,60),(236,190,90),(190,132,44)][i%3],3);cv2.polylines(im,[p-[1,0]],False,(255,232,160),1)
    return im,lum,top,bot
def cells_(X,Y):return .07*np.sign(np.sin(X*.45+np.sin(Y*.3)))*(np.abs(np.sin(X*.225))<.16)*-1
AMP,ALUM,ATOP,ABOT=mk_amp();CN=noise(H,W,9,44);CN1=noise(H,W,1.6,45)
NV=[bez([(112+i*5.4,300),(112+i*5.4+(150-112-i*5.4)*.2,360),(150+(112+i*5.4-150)*.35,410),(150+(112+i*5.4-150)*.25+30,520)],40) for i in range(15)]
def ampulla(im,t,b,flow,fire=0.,S=None,red=0.):
    """b: bend of the flap (-1..1, + = to the right). flow: signed distance the fluid has moved"""
    im[:]=AMP;r=np.random.default_rng(11)
    for i in range(120):       # fluid specks with trails
        x=(r.uniform(0,W+40)+flow*r.uniform(.8,1.2))%(W+40)-20;y0=r.uniform(98,320);xi=int(np.clip(x,0,W-1));y=y0+3*math.sin(t*2+i)
        if not(ATOP[int(y),xi]+5<y<ABOT[int(y),xi]-4):continue
        L=int(2+5*abs(math.tanh(getattr(ampulla,'sp',0.))));cv2.line(im,(int(x),int(y)),(int(x)-L*(1 if getattr(ampulla,'sp',0)>0 else -1),int(y)),(130,226,214) if i%3 else (224,255,244),1)
    # jelly flap: rooted on the crest, reaches the roof, bulges with the fluid
    u=np.clip((282-Y_)/(282-98.),0,1);bow=b*46*np.sin(np.pi*np.clip(u,0,1)**.9);w=lp(38,25,u)+3*np.sin(u*9);xx=(X_-150-bow)/w;k=(np.abs(xx)<1)&(Y_<ABOT)&(Y_>ATOP);v=.60-.26*xx+.05*CN+.07*np.sin(u*34+xx*3)-.22*np.abs(xx)**4+.10*red*0;p='38123e 662458 984072 c4648c e490a4 f8c0c0 ffe8dc';J=rmp(v,p);see=k&(bbx(im)<.80);im[see]=J[see];im[k&(np.abs(np.abs(xx)-1)<2.2/w)]=(46,8,44);h_=k&(xx<-.55)&(xx>-.74);im[h_]=(255,232,230)
    # crest with hair cells
    for i in range(13):
        f=(i-6)/6.5;x=150+f*37;y=ABOT[300,int(x)]+1;L=74-12*abs(f)
        for j in range(4):
            s=np.linspace(0,1,9);px=x-f*17*s+(j-1.5)*1.7+b*46*np.sin(np.pi*np.clip(s*L/184,0,1)**.9);py=y-s*(L-j*7);q=np.round(np.stack([px,py],1)).astype(np.int32);cv2.polylines(im,[q],False,(60,26,20),2);cv2.polylines(im,[q],False,(255,228,150) if j<3 else (255,255,232),1)
    for i in range(13):
        f=(i-6)/6.5;x=150+f*40;y=ABOT[300,int(np.clip(x,0,299))]+15;hot=fire*(.5+.5*math.sin(t*21+i*1.7));kk=(((X_-x)/3.6)**2+((Y_-y)/14.)**2)<1;im[kk]=rmp(.55-.05*(X_-x)-.012*(Y_-y)+.38*hot,'241040 4a2468 7c4494 b070b4 dca4c8 fbe0d4 ffffe0')[kk];im[(np.abs(((X_-x)/3.6)**2+((Y_-y)/14.)**2-1)<.16)]=(26,8,34);cv2.circle(im,(int(x),int(y+4)),1,(60,20,70),-1)
    if fire>0:
        for i in range(0,15):
            q=(t*2.6+i*.37)%1
            if (i*7+int(t*2.6+i*.37)*5)%10<10*fire:x,y=NV[i][int(q*39)];cv2.circle(im,(int(x),int(y)),4,(255,170,60),-1);cv2.circle(im,(int(x),int(y)),2,(255,255,226),-1)
    if S is not None:
        for i,(x,y,a) in enumerate(S):put(im,*CRS[i%len(CRS)],x,y,.62,a)
# ------------------------------------------------------------ calcite crystals as real solids
def solid(R,n,rad,L=1.35):
    """hexagonal barrel with three-faced points, orthographic, flat faces"""
    N_=[];D_=[]
    for i in range(6):a=i*math.pi/3;N_.append([math.cos(a),math.sin(a),0.]);D_.append(.62)
    for s in(1,-1):
        for i in range(3):a=i*2*math.pi/3+(0 if s>0 else math.pi/3);v=np.array([.72*math.cos(a),.72*math.sin(a),s*.69]);N_.append(v);D_.append(L*.69*.98)
    N_=np.array(N_)/np.linalg.norm(N_,axis=1,keepdims=True)@R.T;D_=np.array(D_);y,x=S2((n,n));x=(x-n/2+.5)/rad;y=-(y-n/2+.5)/rad;z1=np.full((n,n),9.);z0=np.full((n,n),-9.);f=np.zeros((n,n),int)
    for i,(nn,d) in enumerate(zip(N_,D_)):
        s=d-nn[0]*x-nn[1]*y
        if nn[2]>1e-4:z=s/nn[2];k=z<z1;f=np.where(k,i,f);z1=np.minimum(z1,z)
        elif nn[2]<-1e-4:z0=np.maximum(z0,s/nn[2])
        else:z0=np.where(s<0,99,z0)
    m=z1>z0;nf=N_[f];df=np.clip(nf@lab.Lk,0,1);sp=np.clip(nf@lab.Hh,0,1);t=noise(n,n,max(1.,rad/14),7);t2=noise(n,n,max(.8,rad/30),8,10.);v=.20+.52*df+.40*sp**14+.035*t+.03*t2+.05*(y-x);im=rmp(v,lab.CRY);e=np.zeros((n,n),bool)
    for d in((0,1),(1,0)):e|=(np.roll(f,d,(0,1))!=f)&m
    im[e]=np.clip(im[e].astype(int)+46,0,255).astype(np.uint8);o=m&~cv2.erode(m.astype(np.uint8),np.ones((3,3),np.uint8)).astype(bool);im[o]=(54,38,20);return im,m
_r=np.random.default_rng(4);CRS=[solid(Rz(_r.uniform(0,180))@Rx(90+_r.uniform(-38,38))@Rz(_r.uniform(0,60)),36,_r.uniform(9,12.5)) for _ in range(18)];CRL=[solid(Rz(_r.uniform(0,180))@Rx(90+_r.uniform(-38,38))@Rz(_r.uniform(0,60)),84,_r.uniform(24,30)) for _ in range(12)]
BIG=[solid(Rz(-24)@Rx(68)@Rz(a),190,58) for a in np.linspace(0,120,12,endpoint=False)]
def mk_macula(holes=False):
    """otolith bed: chalk crystals on jelly, hair cells below"""
    im=rmp(.18+.12*noise(H,W,24,8)+.30*np.exp(-(((X_-110)/130)**2+((Y_-120)/110)**2)),'050a1c 0a1836 123058 1f5480 3a80a4 74b4c4');y0=262+5*np.sin(X_*.025);k=Y_>y0
    im[k]=rmp(.62-.006*(Y_-y0)+.05*noise(H,W,7,5)+.05*np.sin(X_*.2+Y_*.1),'38123e 662458 984072 c4648c e490a4 f8c0c0 ffe8dc')[k];y1=y0+52;k=Y_>y1;im[k]=rmp(.44+.04*noise(H,W,3,6)-.0012*(Y_-y1),'1c0c34 34185a 56307e 8050a0 aa7cbc d4acd4')[k]
    for i in range(17):
        x=10+i*18;yb=int(y1[300,min(x,299)])
        for j in range(5):q=np.array([(x-4+j*2,yb+4),(x-4+j*2+1,yb-20-j*4),(x-1+j*2,yb-32-j*3)]);cv2.polylines(im,[q],False,(70,30,30),2);cv2.polylines(im,[q],False,(255,228,160),1)
        kk=(((X_-x)/7.6)**2+((Y_-yb-24)/22.)**2)<1;im[kk]=rmp(.58-.035*(X_-x)-.010*(Y_-yb-24),'241040 4a2468 7c4494 b070b4 dca4c8 fbe0d4')[kk];cv2.ellipse(im,(x,yb+24),(8,22),0,0,360,(26,8,34),1);cv2.circle(im,(x,yb+30),3,(70,26,90),-1);p=bez([(x,yb+46),(x+4,yb+80),(x*.6+60,yb+130),(x*.4+100,yb+220)],20).astype(np.int32);cv2.polylines(im,[p],False,(60,30,10),4);cv2.polylines(im,[p],False,(230,180,84),2)
    r=np.random.default_rng(6);L=[]
    for row in range(6):
        for i in range(27):L.append((r.uniform(-2,3)+i*11.6+row%2*5,264-row*8.5+5*math.sin(i*.29)+r.uniform(-3,3)-9*math.exp(-((i*11.6-160)/80)**2)*(row/5),r.integers(18),r.uniform(0,360)))
    for x,y,i,a in L:
        sh=np.zeros_like(im);put(im,*CRS[i],x,y,1.0,a)
    return im,L
MAC,MACL=mk_macula()
# ------------------------------------------------------------ timelines for the crystals
def seq(ks):
    def f(t):
        if t<=ks[0][0]:return ks[0][1]
        for (a,A,_),(b,B,d) in zip(ks,ks[1:]):
            if t<b:return A
            if t<b+d:return slerp(A,B,ss(t,b,b+d))
        return ks[-1][1]
    return f
BED0=np.array([[0,-1,0],[0,0,1],[-1,0,0]],float);bedR=lambda a:BED0@Ry(-a)          # world: same axes as the bed picture
VB=Rx(24)@Ry(-14)                                                                       # camera on the bed scenes
F0=C['fall']-.35;RN_=seq([(0,bedR(4),0)]);SF=simulate(RN_,F0,C['now']+.1,[.15-.07*i for i in range(9)],mob=17,seed=4)
n_=C['now'];RT=seq([(0,bedR(2),0),(n_+.42,bedR(78),.62),(n_+1.52,bedR(18),.6)]);s0=[max(14.,float(x)) for x in SF(C['now'])];SR=simulate(RT,n_-.1,C['secs']+.5,s0,mob=13,seed=5,lo=10.)
B110=Rx(-110);VT_=Rx(30)@Ry(90)
RK=[Ry(-45),B110@Ry(-45),B110@Ry(45),B110@Ry(135),Ry(90)@Rx(18)];tl=[C['lay']+.10,C['one']+.10,C['another']+.02,C['drop']+.12];TD=[.72,.62,.60,.55]
RE=seq([(0,RK[0],0)]+[(a,R,d) for a,R,d in zip(tl,RK[1:],TD)]);SE=simulate(RE,C['but']-.2,DUR,[SEND-.02*i for i in range(9)],mob=13,seed=6)
def trk(t):
    f=0.
    for a,d in zip(tl,TD):f+=7*ss(t,a,a+d)
    return f
def travel(S,t,dt=.12):return float(np.mean(S(t)-S(t-dt)))/dt
qz=lambda R,k=60:np.round(R*k)/k
def lview(R,V):
    """quantised rotation so the renderer can reuse a pose"""
    return V@R
STP=['LIE BACK','','','']
# ------------------------------------------------------------ frames
def sc_bed(t,q,k,a,sp,face,cam):
    im=np.empty((H,W,3),np.uint8);room(im,a,sp);bedman(im,t,k,sp,face);return view(im,*cam)
def eyeface(t,w):   # dizzy eyes
    return dict(open=(lp(1.,1.28,w),)*2,brow=.9*w,mouth=.16*w,gaze=(2.2*w*(((t*3.4)%1)-.5)*2,0))
CLK=None
def watch(v,x,y,r,sec,col=(224,40,56)):
    x,y=int(x),int(y);cv2.rectangle(v,(x-5,y-r-12),(x+5,y-r),(150,164,172),-1);cv2.rectangle(v,(x-5,y-r-12),(x+5,y-r),(18,16,24),1);cv2.circle(v,(x+2,y+3),r+3,(6,6,10),-1);cv2.circle(v,(x,y),r+3,(18,16,24),-1);cv2.circle(v,(x,y),r+2,(150,164,172),-1);cv2.circle(v,(x,y),r-2,CR_,-1)
    for i in range(12):a=i*math.pi/6;cv2.line(v,(int(x+r*.74*math.sin(a)),int(y-r*.74*math.cos(a))),(int(x+r*.86*math.sin(a)),int(y-r*.86*math.cos(a))),(60,52,66),2 if i%3==0 else 1)
    a=sec*2*math.pi/60;cv2.ellipse(v,(x,y),(int(r*.62),)*2,-90,0,math.degrees(a),(244,170,150),-1);cv2.line(v,(x,y),(int(x+r*.8*math.sin(a)),int(y-r*.8*math.cos(a))),col,3);cv2.circle(v,(x,y),4,(22,18,30),-1)
def mk_clinic():
    X,Y=X_,Y_;im=rmp(.56+.06*noise(H,W,24,2)+.012*noise(H,W,1,3)-.0010*(Y-60)+.12*np.exp(-(((X-60)/90)**2+((Y-60)/80)**2)),'123038 1c4a50 2c6a6a 48908a 78b6a8 b0d8c6 e2f4e4');b=(Y>158);im[b]=rmp(.40+.05*noise(H,W,20,5)-.0012*(Y-150),'0e2028 16343c 224c52 35686a 528a86 80aea2')[b];im[156:160]=(226,240,228);im[160]=(14,34,40)
    cv2.rectangle(im,(206,76),(268,140),(226,236,228),-1);cv2.rectangle(im,(206,76),(268,140),(16,36,42),1)
    for i,(w_,y) in enumerate(((40,88),(30,100),(22,111),(16,121),(10,130))):
        for j in range(5):x=237+(j-2)*w_//4;cv2.rectangle(im,(x-max(1,w_//14),y-max(1,w_//11)),(x+max(1,w_//14),y+max(1,w_//11)),(30,40,50),1)
    I=im[252:];X2=X[252:];
    return im
CLIN=mk_clinic();NL=noise(H,W,14,12)
def couch(im,x0=118,y=150):
    top=[(x0+14,y-34),(W+10,y-34),(W+10,y+44),(x0-14,y+44)];shp(im,top,'0c2a4a 164470 24669a 3c8cc0 74b8dc b4e0f0',.56+.05*NL-.0015*(X_-x0));shp(im,[(x0-14,y+44),(W+10,y+44),(W+10,y+64),(x0-14,y+64)],'081c34 103456 1c5080 3070a4',.52);k=[(x0+13,y-34),(x0+60,y-34),(x0+34,y+44),(x0-13,y+44)];shp(im,k,'8a9aa8 b4c4cc dae6e8 f6fbfa ffffff',.62+.08*NL,(90,110,124));pass
_HF=(HA[:, ::-1].copy(),HMk[:, ::-1].copy());_y,_x=S2(HMk.shape);SLV=_HF[1]&(((299-_x)+ (_y)*.9)>330)
_hc=_HF[0].copy();_hc[SLV]=rmp(np.clip(.72+.10*np.sin(_x*.12+_y*.05)-.0016*(_y-150),0,.99),'5a6c80 8ea0b0 bccad2 e4ecee ffffff')[SLV]
def body(im,t,f,ox=0,oy=0,face=None,hand=True):
    i=int(round(f));m=TRS[i];x,y=150+ox,144+oy+int(round(math.sin(t*1.9)*.8));couch(im,122,168)
    s=ss(f,0,6);h_=_tr[i]
    # head centre in the sprite
    k=h_['P'][...,1]>.79;k&=m.m;ys,xs=np.nonzero(k);hx_,hy_=(xs.mean()-150)*.9+x,(ys.mean()-125)*.9+y
    a=m.face(**(face or {}))
    if hand:put(im,_hc,_HF[1],hx_-42,hy_+52,.56,lp(-8,14,ss(f,0,7))+3*math.sin(t*2))
    put(im,a,m.m,x,y,.9);return hx_,hy_
def panel(im,y0=238):
    im[y0:]=BONEBG[y0-60:H-60][:H-y0];im[y0-2:y0+1]=(214,196,120);im[y0+1:y0+3]=(8,8,18)
def arrowdown(v,x,y,t):
    y=int(y+3*abs(math.sin(t*5)));p=np.array([(x-4,y),(x+4,y),(x+4,y+16),(x+11,y+16),(x,y+30),(x-11,y+16),(x-4,y+16)],np.int32);cv2.fillPoly(v,[p],(255,214,90));cv2.polylines(v,[p],True,(30,18,20),1)
def frame(t):
    c=C;v=None
    if t<c['go']+.62:
        if t<c['go']:
            q=t-.34;k=ss(t,.02,.42);sp=ss(t,.36,.8);a=SPIN0(q);z=lp(1.115,1.24,ss(t,.3,3.));cx,cy=keys(t,[(0,(150,262,1)),(1.2,(146,258,1)),(3.2,(138,262,1))])[:2];tw=math.sin(t*3.2)*5*sp
            v,p=sc_bed(t,q,k,a,sp,eyeface(t,ss(t,.3,.7)),(cx+tw,cy,z))
            LB(v,t,.10,c['room']-.05,'YOU ROLL OVER','IN BED',None,GOLD);LB(v,t,c['room'],c['why']-.06,'THE WHOLE ROOM','SPINS',None,RED);LB(v,t,c['why'],c['go']-.04,'WHY?','',None,RED)
        else:
            q=(t-c['go'])/.62;im=NIGHT.copy();sc=lp(1.0,7.5,ss(q,0,1)**2);e=PEAR;x=150-(e[0]-150)*sc+0;y=240-(e[1]-170)*sc;im[:]=rotroom(0,150,200,sc=.9);im[BT[:H,:W]<.45]=(10,8,24);put(im,PM.im,PM.m,x,y,sc);v,p=view(im,150,240,1.12);LB(v,t,c['go'],c['past']-.04,'GO INTO','THE EAR',None,BLU)
    elif t<c['loops']:
        q=(t-c['go']-.62)/(c['loops']-c['go']-.62);im,cx,cy=tunnel(t,q);R=26/(1.12-ss(q,0,.80));im_=R/138
        if q<.90:
            sc=max(.1,(lp(.16,1.75,ss(q,0,.78)**2)));vib=1+.012*math.sin(t*60);put(im,DRI,DRM,cx,cy,sc*vib,0,None if q<.66 else 1-(q-.66)/.22)
        if q>.6:   # beyond the drum: the bony labyrinth glows
            g=(np.hypot(X_-cx,Y_-cy)<lp(0,330,ss(q,.62,1)))&(bbx(im)<ss(q,.62,.95)*1.1);b=BONEBG.copy();draw(b,V1,lp(10,17.5,ss(q,.6,1)),LX1,LY1,t=t);im[g]=b[g]
        v,p=view(im,150,240,1.12+.05*math.sin(q*3));LB(v,t,c['go'],c['past']-.04,'GO INTO','THE EAR',None,BLU);LB(v,t,c['past'],c['loops']-.05,'PAST','THE DRUM',None,BLU)
    elif t<c['moves']:
        im=BONEBG.copy();dust(im,t);tu=t-c['turn'];yaw=0 if tu<0 else 34*math.sin(tu*4.4)*ss(tu,0,.2);yq=round(yaw/4)*4;lag=0 if tu<0 else 9*math.sin(tu*4.4-.9);li={};b=.22
        for nm,i in(('three',3),('little',2),('lps',1)):
            if c[nm]-.05<t<c[nm]+.45:li[i]=b*(.55 if i==2 else 1)
        fl=t*9 if t<c['turn'] else lag*3
        R=V1@Ry(yq);draw(im,R,17.5,LX1,LY1,t=t,lit=li,flow={1:fl,2:fl+1,3:fl+2} if t>c['fluid'] else None)
        z=lp(1.12,1.2,ss(t,c['loops'],c['turn']));v,p=view(im,150,245,z);pr=lambda s_:p(*[float(u) for u in PRJ(s_,R,17.5)[:2]])
        for nm,j,s_,col in(('three','1','ant',(136,188,244)),('little','2','post',(122,220,203)),('lps','3','hor',(210,156,244))):
            if t>c[nm]-.02 and t<c['turn']:x,y=pr(s_);num(v,x,y,j,col)
        if t>c['turn']:
            j=int(round((yaw+50)/100*8));w_=ss(t,c['turn'],c['turn']+.15);x,y=VW-70,int(lp(-60,82,w_));cv2.circle(v,(x+2,y+3),52,(6,6,12),-1);cv2.circle(v,(x,y),52,(150,164,172),-1);cv2.circle(v,(x,y),50,(40,84,112),-1);g=np.zeros_like(v);gm=np.zeros(v.shape[:2],np.uint8);cv2.circle(gm,(x,y),49,1,-1);w2=v.copy();put(w2,YAW[8-j].face(),YAW[8-j].m,x,y+6,.86);v[gm>0]=w2[gm>0]
        LB(v,t,c['loops'],c['fluid']-.05,'THREE','LITTLE LOOPS',None,GOLD);LB(v,t,c['fluid'],c['turn']-.05,'FULL OF FLUID','',None,BLU);LB(v,t,c['turn'],c['moves']-.05,'HOW YOU FEEL','A TURN',None,GRN)
    elif t<c['nxt']:
        q=t-c['moves'];im=np.empty((H,W,3),np.uint8);b=.85*ss(t,c['moves']+.25,c['hairs']+.5)-.10*math.sin(q*7)*ss(q,.6,1.);ampulla.sp=1;ampulla(im,t,b,q*110+30*ss(q,0,.4),ss(t,c['bend']-.35,c['bend']+.1))
        z=keys(t,[(c['moves'],(150,225,1.14)),(c['hairs'],(150,225,1.16)),(c['bend'],(150,262,1.55)),(c['nxt'],(150,275,1.62))]);v,p=view(im,*z);LB(v,t,c['moves']+.05,c['hairs']-.05,'THE FLUID','MOVES',None,BLU);LB(v,t,c['hairs'],c['nxt']-.05,'TINY HAIRS','BEND',p(158,232),GOLD)
    elif t<c['night']:
        im=MAC.copy();dust(im,t,40,(150,200,220));r=np.random.default_rng(3)
        for i in range(12):
            a=(t*1.3+r.uniform())%1;j=r.integers(len(MACL));x,y=MACL[j][:2]
            if a<.28:g=int(2+4*math.sin(a/.28*math.pi));x,y=int(np.clip(x,8,W-9)),int(y);im[y-g:y+g+1,x]=(255,255,240);im[y,max(0,x-g):x+g+1]=(255,255,240)
        h=ss(t,c['real']-.02,c['real']+.28)
        if t>c['real']-.02:
            a=int((t-c['real'])*7)%12;gl=np.hypot(X_-150,Y_-150);kk=(gl<96*h)&(bbx(im)<.5*(1-gl/110));im[kk]=(255,236,170);x,y=lp(150,150,h),lp(240,152,h)+3*math.sin(t*2.4);put(im,*BIG[a],x,y,max(.12,h))
        z=keys(t,[(c['nxt'],(60,250,1.45)),(c['bed']+.4,(150,240,1.3)),(c['real'],(150,226,1.2)),(c['night'],(150,216,1.24))]);v,p=view(im,*z)
        LB(v,t,c['nxt'],c['real']-.05,'NEXT DOOR','A CRYSTAL BED',None,GOLD);LB(v,t,c['real'],c['made']-.05,'REAL CRYSTALS','',None,GOLD);LB(v,t,c['made'],c['night']-.05,'MADE OF CHALK','CALCIUM CARBONATE',None,GOLD)
    elif t<c['fall']:
        q=t-c['night'];im=(MAC*np.array([.55,.66,.98])).astype(np.uint8);dust(im,t,40,(120,150,220));w_=c['loose'];j_=0
        for i,(x0,d,vx) in enumerate(((132,0,-14),(168,.10,16),(150,.17,3),(114,.26,-30),(190,.33,34),(158,.42,10))):
            u=t-w_-d+.05;a=i*50.
            if u<0:x,y=x0+(1.6*math.sin(t*60+i) if u>-.5 else 0),212-6*math.sin(i*2)
            else:x,y=x0+vx*u*2.2+4*math.sin(u*6+i),212-6*math.sin(i*2)-86*u+6*u*u;a+=u*160
            put(im,*CRL[i],x,y,.62,a)
        # he is lying down: turn the bed picture so "down" is where the crystals go
        A=cv2.getRotationMatrix2D((150,235),lp(0,180,ss(q,0,.42)),1.);im=cv2.warpAffine(im,A,(W,H),flags=0,borderMode=cv2.BORDER_REFLECT)
        v,p=view(im,150,235,lp(1.35,1.22,ss(q,0,1.)));x,y=VW-52,60;k=np.hypot(np.arange(VW)[None]-x,np.arange(VH)[:,None]-y);v[k<22]=(244,244,228);k2=np.hypot(np.arange(VW)[None]-x-9,np.arange(VH)[:,None]-y+6);v[(k<22)&(k2<19)]=(18,30,66);LB(v,t,c['night'],c['loose']-.05,'ONE NIGHT','',None,BLU);LB(v,t,c['loose'],c['fall']-.05,'A FEW','COME LOOSE',None,GOLD)
    elif t<c['now']:
        im=NIGHT.copy();dust(im,t);w_=ss(t,c['wrong'],c['wrong']+.2);pal=dict(PAL)
        if w_>.5:pal[1]=lab.RED
        R=VB@bedR(4);draw(im,R,21,196,206,S=SF(t),pal=pal,t=t,ghost=.5,r=4.6);z=lp(1.12,1.22,ss(t,c['fall'],c['now']));v,p=view(im,150,245,z)
        LB(v,t,c['fall'],c['wrong']-.05,'THEY FALL','',None,GOLD);LB(v,t,c['wrong'],c['now']-.05,'INTO THE','WRONG LOOP',None,RED)
    elif t<c['withm']:
        q=t-c['now'];im=np.empty((H,W,3),np.uint8);im[:]=BONEBG;dust(im,t);R=RT(t);k=cl((2 if 0 else 0)+(ss(t,n_+.42,n_+1.04)-.78*ss(t,n_+1.52,n_+2.12)));sp=ss(t,n_+.55,n_+1.0);draw(im,VB@qz(R,24),13.5,176,250,S=SR(t),t=t,ghost=.55,r=4.)
        B_=np.empty((H,W,3),np.uint8);room(B_,-(t-n_-.55)*170*sp,sp);bedman(B_,t,k,sp,eyeface(t,sp));sm=cv2.warpAffine(B_,np.float32([[.86,0,22],[0,.86,-70]]),(W,222),flags=0);im[:222]=sm;im[222:225]=(214,196,120);im[225:227]=(8,8,18)
        v,p=view(im,150,240,1.115);spinbar(v,t,.92*sp+.05*math.sin(t*9)*sp);LB(v,t,c['now'],c['they']-.05,'TURN YOUR HEAD','',None,GOLD);LB(v,t,c['they'],c['withm']-.05,'THEY ROLL','',None,RED)
    elif t<c['brain']:
        q=t-c['withm'];im=np.empty((H,W,3),np.uint8);b=-.95*ss(q,.15,.9)+.07*math.sin(q*9);ampulla.sp=-1;X0=[(268+18*math.sin(i*2.1)-q*52-i*4,ABOT_(268-q*52-i*4)-9-5*(i%3)-3*abs(math.sin(q*6+i)),i*47-q*260) for i in range(9)] if 0 else [(128-i*9-q*34+6*math.sin(i*2.),ABOT_(max(4,128-i*9-q*34))-9-6*(i%3)-2*abs(math.sin(q*7+i)),i*47+q*220) for i in range(9)]
        ampulla(im,t,b,-q*120,ss(t,c['hb2'],c['hb2']+.3),S=[(x,y,a) for x,y,a in X0 if x>-10])
        z=keys(t,[(c['withm'],(128,240,1.18)),(c['hb2'],(136,236,1.22)),(c['brain'],(142,262,1.55))]);v,p=view(im,*z);spinbar(v,t,.95+.04*math.sin(t*9));LB(v,t,c['withm'],c['hb2']-.05,'THE FLUID','IS DRAGGED',None,BLU);LB(v,t,c['hb2'],c['brain']-.05,'THE HAIRS BEND','AGAIN',None,GOLD)
    elif t<c['stop']:
        q=t-c['brain'];im=rotroom(0,150,230,sc=.95);k=BT[:H,:W]<.30;im[k]=(10,8,24);x,y=138,316;o=np.zeros((H,W,3),np.uint8);m=put(o,PM.im,PM.m,x,y,1.);im[cv2.dilate(m.astype(np.uint8),np.ones((3,3),np.uint8))>0]=(150,190,230);sk=m&(BT[:H,:W]<.55);im[m]=(o[m]*.42+np.array([14,22,48])*.6).astype(np.uint8)
        put(im,BRI,BRM,x,y,1.,0,None,((255,120,90),.12+.10*math.sin(t*12)));ex,ey=x+PEAR[0]-150,y+PEAR[1]-170
        for i in range(5):   # false signal runs from ear to brain
            u=(t*2.2+i/5)%1;P=bez([(ex,ey),(ex+10,ey-16),(ex+4,ey-34),(ex-14,ey-52)],20);a,b=P[int(u*19)];cv2.circle(im,(int(a),int(b)),4,(255,170,60),-1);cv2.circle(im,(int(a),int(b)),2,(255,255,226),-1)
        for j in range(3):cv2.circle(im,(int(ex),int(ey)),int(6+((t*1.8+j/3)%1)*22),(255,210,90),1)
        # what his brain sees
        s_=ss(q,.02,.25);bx,by,R_=150,118,int(80*s_)+1;w=np.empty((H,W,3),np.uint8);room(w,-t*210,1.,bx,by,sc=.42);g=np.hypot(X_-bx,Y_-by);im[g<R_+4]=(18,14,30);im[g<R_+2]=(255,206,90);im[g<R_]=w[g<R_]
        for i,(a,b,r_) in enumerate(((150,212,7),(146,228,4))):cv2.circle(im,(a,b),r_+1,(18,14,30),-1);cv2.circle(im,(a,b),r_,(255,206,90),-1)
        v,p=view(im,150,240,1.115+.03*ss(q,0,2));LB(v,t,c['brain'],c['isnt']-.05,'YOUR BRAIN','FEELS A SPIN',None,RED);LB(v,t,c['isnt'],c['stop']-.05,"THAT ISN'T",'HAPPENING',None,RED)
        if t>c['isnt']:cross(v,t-c['isnt']-.25,72,36,126,122)
    elif t<c['secs']:
        q=t-c['stop'];im=BONEBG.copy();dust(im,t);draw(im,VB@qz(RT(t),24),21,196,188,S=SR(t),t=t,ghost=.5,r=4.8);v,p=view(im,150,245,lp(1.13,1.24,ss(q,0,1.7)));spinbar(v,t,.95*(1-ss(q,.25,1.7))+.02);LB(v,t,c['stop'],c['settle']-.05,'YOU STOP','',None,GRN);LB(v,t,c['settle'],c['secs']-.05,'THEY SETTLE','',None,GRN)
    elif t<c['hearing']:
        q=t-c['secs'];s_=1-ss(q,0,.7);a=-20*s_*s_;im=np.empty((H,W,3),np.uint8);room(im,a,.8*s_);bedman(im,t,.22,0,dict(open=(1-.1*s_,)*2,smile=.25*(1-s_)));v,p=view(im,150,258,1.16);watch(v,204,104,36,8+q*30);spinbar(v,t,.18*s_);LB(v,t,c['secs'],c['hearing']-.05,'GONE','IN SECONDS',None,GRN)
    elif t<c['tab']:
        q=t-c['hearing'];im=BONEBG.copy();dust(im,t);pal=dict(PAL);pal[4]=lab.GREEN;co=t*8;draw(im,V1,17.5,LX1-14,LY1,pal=pal,t=t,ghost=0,lit={4:.10+.06*math.sin(t*8)},flow={4:-co})
        cx,cy=[float(u) for u in PRJ('coch',V1,17.5)[:2]];cx-=14
        for j in range(4):r_=int(((t*1.5+j/4)%1)*70)+34;cv2.ellipse(im,(int(cx),int(cy)),(r_,r_),t*40,0,360,(120,240,170),1)
        cy_=keys(t,[(c['hearing'],(186,276,1.5)),(c['scan'],(180,266,1.38)),(c['scan']+.5,(150,245,1.14)),(c['tab'],(150,245,1.18))]);v,p=view(im,*cy_);LB(v,t,c['hearing'],c['scan']-.05,'HEARING','NORMAL',None,GRN)
        if t>c['scan']:x=card(v,t-c['scan'],'GET','A SCAN',140);cross(v,t-c['noscan'],*x)
        LB(v,t,c['noscan'],c['tab']-.05,'NO SCAN','TYPICAL CASE',None,RED)
    elif t<c['but']:
        q=t-c['tab'];im=BONEBG.copy();dust(im,t);R=VB@qz(RT(c['secs']),24);yb=212;draw(im,R,21,196,yb,S=SR(c['secs'])+0*q,t=t,ghost=.5,r=4.8,glint=.5+.5*math.sin(t*9))
        for i,(x0,d) in enumerate(((112,0.),(188,.22),(150,.44),(214,.7),(92,.85))):   # tablets drop, bounce off, roll away
            u=q-d
            if u<0:continue
            h_=yb-104+10*(i%2);T0=.34
            if u<T0:x,y=x0,lp(-20,h_,(u/T0)**2);a=u*300
            else:w_=u-T0;s_=-1 if x0<150 else 1;x,y=x0+s_*w_*120,h_-170*w_+420*w_*w_;a=u*420*s_
            tab(im,x,y,a)
        v,p=view(im,150,245,1.14);x=card(v,q-.25,'DIZZINESS','TABLET',56);cross(v,t-c['cant'],*x);LB(v,t,c['cant'],c['but']-.05,"CAN'T LIFT",'A CRYSTAL',None,RED)
    elif t<c['eyes'] or c['which']<=t<c['end']:
        im=np.empty((H,W,3),np.uint8);im[:]=CLIN;R=RE(t);f=trk(t);dz=ss(t,tl[0]+.5,tl[0]+.8)*(1-ss(t,c['drop'],c['drop']+.6))
        hx_,hy_=body(im,t,f,ox=-2,face=dict(open=(lp(1,1.2,dz),)*2,brow=.6*dz,gaze=(0,1.6*(((t*3)%1)-.5)*dz)))
        panel(im);dust_=im[212:];gq=ss(t,c['but'],c['but']+.3);S=SE(t);hm=ss(t,c['home']-.1,c['home']+.2);pal=dict(PAL)
        sub=im[241:].copy();sw=ss(t,c['drop']+.12,c['drop']+.72);fp=max(0,abs(travel(SE,t)));draw(sub,np.round(Rx(30)@Ry(90*(1-sw))@qz(R,24)*30)/30 if 0<sw<1 else Rx(30)@Ry(90*(1-sw))@qz(R,24),13.5,150,float(np.interp(f,[0,7,9,14,21,28],[60,32,18,10,56,72])),S=S,t=t,ghost=.55,r=lp(3.8,4.6,hm),pal=pal,front=sw<.5,lit={5:.10*hm+.05*hm*math.sin(t*8)},glint=.6 if hm>.5 else -1);im[241:]=sub
        if t<c['lay']:cy,z=lp(318,240,ss(t,c['lay']-.35,c['lay'])),lp(1.9,1.115,ss(t,c['lay']-.35,c['lay']))
        else:cy,z=240,1.115
        v,p=view(im,150,cy,z);
        if t>c['lay']:
            sv=.75*math.exp(-max(0,t-tl[0]-.6)*.55)*ss(t,tl[0]+.3,tl[0]+.7) if t<tl[1] else .32*(1-ss(t,c['drop'],c['home']));spinbar(v,t,max(0,sv))
        x,y=p(hx_,hy_)
        if c['which']<t<c['one']-.05:
            i=int(round(f));P=_tr[i]['P'];k=(np.abs(P[...,0]+.086)<.012)&(np.abs(P[...,1]-.80)<.03)&(np.abs(P[...,2])<.03)
            if k.any():
                ys,xs=np.nonzero(k);ex,ey=p((xs.mean()-150)*.9+148,(ys.mean()-125)*.9+144)
                for j in range(2):cv2.circle(v,(int(ex),int(ey)),int(9+((t*2+j/2)%1)*20),(255,70,80),2)
        arrowdown(v,VW-24,246,t)
        LB(v,t,c['but'],c['lay']-.05,'BUT YOU CAN','ROLL IT OUT',None,GRN);LB(v,t,c['lay'],c['tn']-.05,'LAY HIM BACK','',None,BLU);LB(v,t,c['tn'],c['eyes']-.05,'HEAD TURNED','TO THE BAD EAR',None,BLU)
        LB(v,t,c['which'],c['one']-.05,'THIS EAR','',None,RED);LB(v,t,c['one'],c['another']-.05,'ONE SLOW TURN','',None,GRN);LB(v,t,c['another'],c['drop']-.05,'AND ANOTHER','',None,GRN);LB(v,t,c['drop'],c['end']-.05,'THE CRYSTALS','DROP BACK HOME',None,GRN)
    elif t<c['which']:
        q=t-c['eyes'];im=np.empty((H,W,3),np.uint8);u=((q*2.7)+.15)%1;e=(1-u/.82) if u<.82 else (u-.82)/.18;EYE1.tor=round((e-.5)*.62,2);a=EYE1.face(open=(1.22,1.22),gaze=(0,round((e-.5)*3.0,1)),pup=(1.9,1.9));im[:]=(20,8,14);put(im,a,EYE1.m,150,245,1.05);o=np.hypot((X_-150)/150,(Y_-240)/250);k=(o>1)&(BT[:H,:W]<(o-1)*2.6);im[k]=(30,10,16)
        v,p=view(im,150,240,1.13);x,y=150*0+VW//2,300
        # little arrow: jump up and round
        P=[(int(135+104*math.cos(g)),int(222-104*math.sin(g))) for g in np.linspace(math.radians(62),math.radians(128),16)];al=1 if u>.78 or u<.22 else 0
        if al:
            for w_,cc in((7,(24,12,20)),(4,(255,214,90))):cv2.polylines(v,[np.array(P,np.int32)],False,cc,w_)
            hx_=np.array([(P[-1][0]-13,P[-1][1]+9),(P[-1][0]+9,P[-1][1]-11),(P[-1][0]+9,P[-1][1]+13)],np.int32);cv2.fillPoly(v,[hx_],(255,214,90));cv2.polylines(v,[hx_],True,(24,12,20),1)
        LB(v,t,c['eyes'],c['which']-.05,'THE EYES JUMP','WITH A TWIST',None,RED)
    else:
        q=t-c['end'];k=ss(q,.12,.62)-ss(t,DUR-.42,DUR-.04);im=np.empty((H,W,3),np.uint8);room(im,0,0);bl=1 if abs(q-1.45)>.09 else .1;bedman(im,t,k,0,dict(open=(bl,bl),smile=.55*ss(q,1.0,1.5)*(1-ss(t,DUR-.4,DUR-.1))))
        z=lp(1.26,1.16,ss(q,0,1.6));v,p=view(im,150,262,z)
        g=ss(t,c['still']+.35,c['still']+.6)*(1-ss(t,DUR-.55,DUR-.38))
        if g>0:      # the crystals are back in their bed
            R_=int(47*g);x,y=VW-64,116;w=cv2.warpAffine(MAC,np.float32([[.62,0,x-150*.62],[0,.62,y-232*.62]]),(VW,VH),flags=0,borderMode=cv2.BORDER_REFLECT);r=np.hypot(np.arange(VW)[None]-x,np.arange(VH)[:,None]-y);v[r<R_+4]=(18,14,30);v[r<R_+2]=(255,206,90);v[r<R_]=w[r<R_]
            if g>.9:u=(t*1.1)%1;h_=int(1+11*abs(math.sin(math.pi*u)));x,y=x-8,y-6;v[y-h_:y+h_+1,x]=(255,255,255);v[y,x-h_:x+h_+1]=(255,255,255);v[y-1:y+2,x-1:x+2]=(255,255,255)
        spinbar(v,t*0,0.);LB(v,t,c['end']+.05,c['still']-.05,'ROLL OVER','IN BED',None,GOLD);LB(v,t,c['still'],DUR-.45,'THE ROOM','STAYS STILL',None,GRN)
    return cuts(v,t,c,['loops','moves','nxt','night','fall','now','withm','brain','stop','secs','hearing','tab','but','eyes','which','end'])
def tab(im,x,y,a):
    R=17;c,s=math.cos(math.radians(a)),math.sin(math.radians(a));sq=.62+.30*abs(math.sin(math.radians(a*.7)));cv2.ellipse(im,(int(x),int(y+5)),(R,int(R*sq)),0,0,360,(120,140,160),-1);cv2.ellipse(im,(int(x),int(y+5)),(R,int(R*sq)),0,0,360,(20,20,34),1);cv2.ellipse(im,(int(x),int(y)),(R,int(R*sq)),0,0,360,(236,242,246),-1);cv2.ellipse(im,(int(x),int(y)),(R,int(R*sq)),0,150,280,(255,255,255),2);cv2.line(im,(int(x-c*R*.8),int(y-s*R*sq*.8)),(int(x+c*R*.8),int(y+s*R*sq*.8)),(150,164,180),2);cv2.ellipse(im,(int(x),int(y)),(R,int(R*sq)),0,0,360,(20,20,34),1)
def ABOT_(x):return float(ABOT[300,int(np.clip(x,0,299))])
V1=Rx(16)@Ry(80);LY1=238;LX1=162;LX2,LY2=150,238
def PRJ(nm,R,s):
    P,_=lab.PARTS[nm];q=P[{'ant':len(P)//2,'post':len(P)//2-8,'hor':len(P)//2,'coch':len(P)//2}[nm]];z=R@(q-lab.CEN);return LX1+z[0]*s,LY1-z[1]*s,0
_v=PROF[0]['view'];_k=(np.abs(PROF[0]['P'][...,0]+.080)<.012)&(np.abs(PROF[0]['P'][...,1]-.795)<.012)&(np.abs(PROF[0]['P'][...,2]-.008)<.012);_ys,_xs=np.nonzero(_k);PEAR=(float(_xs.mean()),float(_ys.mean())) if _k.any() else (160.,165.)
BRI,BRM=PROF[1]['im'],PROF[1]['m']
if __name__=='__main__':main('vertigo',frame,DUR,sys.argv)
