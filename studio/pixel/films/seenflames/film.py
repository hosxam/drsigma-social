"""Seen flames: a normal smear, but a lump you can see on the cervix. Biopsy, not another smear."""
import sys;sys.path[:0]=['/home/claude/px/vid/seenflames','/home/claude/px']
from kit import *
import kit,cues as K
from facepe import paint as fpaint
ME='/home/claude/px/vid/seenflames/';_l=lambda n:pickle.load(open(ME+'a/'+n+'.pkl','rb'))
W_L=K.words('/home/claude/tts/vo_seenflames.json')
SPEC=dict(norm=('normal',0,-.05),but=('but the',0,-.05),lump=('lump',0,-.05),which=('which one',0,-.06),she=('shes 44',0,-.10),bleed=('shes been',0,-.08),past=('and last',0,-.08),fine=('was fine',0,-.02),
 brush=('a soft',0,-.10),coll=('collects',0,-.05),made=('that test',0,-.08),nosym=('no symptoms',0,-.05),hunt=('it hunts',0,-.08),small=('too small',0,-.05),this=('but this',0,-.08),right=('its right',0,-.10),cerv=('on her',0,-.05),
 only=('and a brush',0,-.10),cant=('it cant',0,-.06),under=('underneath',0,-.45),rep=('so repeat',0,-.08),alarm=('think of',0,-.10),for_=('its for',0,-.05),flames=('when you',0,-.08),dont=('you dont',0,-.05),test=('test the',0,-.10),
 look=('you look',0,-.02),scope=('magnifying',0,-.12),take=('and you take',0,-.08),biop=('biopsy',0,-.12),now=('now you',0,-.10),dust=('and not',0,-.05),may=('it may',0,-.10),tissue=('but only',0,-.08),wait=('so dont',0,-.06),
 end=('a normal',0,-.10),and_=('and a lump',0,-.05),bel=('believe',1,-.06))
C={k:round(K.find(W_L,a,n)+o,3) for k,(a,n,o) in SPEC.items()};DUR=round(W_L[-1][2]+1.02,3);json.dump(dict(c=C,dur=DUR),open(ME+'q.json','w'))
c=C;LOOP=DUR-.42;MINT=(60,196,160);AMB=(240,150,50);CR=(250,240,214);INK=(26,30,52)
CUTS=['she','bleed','past','brush','made','hunt','this','right','only','alarm','look','scope','take','now','may','tissue','wait','end']
BMK=np.tile(B8+.5,(70,40))[:H,:W];BMV=np.tile(B8+.5,(62,36))[:VH,:VW];u8=lambda a:np.clip(a,0,255).astype(np.uint8);RN=np.random.default_rng(7).random((160,4))
def rgba(a,m):return np.dstack([a,m.astype(np.uint8)*255]).astype(np.uint8)
def paste(im,s,x0,y0,al=1.,f=None):
    x0,y0=int(round(x0)),int(round(y0));h,w=s.shape[:2];a,b=max(0,-x0),max(0,-y0);e,d=min(w,im.shape[1]-x0),min(h,im.shape[0]-y0)
    if e<=a or d<=b or al<=0:return
    q=s[b:d,a:e];k=q[...,3]>0;T=im[y0+b:y0+d,x0+a:x0+e]
    if al<1:yy,xx=np.mgrid[y0+b:y0+d,x0+a:x0+e];k=k&((B8+.5)[yy%8,xx%8]<al)
    T[k]=q[...,:3][k] if f is None else u8(T[k]*f)
def spr(im,s,x,y,sc=1.,rot=0.,al=1.,sh=0):
    """centre paste with scale, turn, drop shadow"""
    h,w=s.shape[:2];A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x-w/2;A[1,2]+=y-h/2
    if sh:
        B=A.copy();B[0,2]+=sh*.6;B[1,2]+=sh;m=cv2.warpAffine(s[...,3],B,(im.shape[1],im.shape[0]),flags=0)>0;im[m]=(im[m]*.5).astype(np.uint8)
    a=cv2.warpAffine(s,A,(im.shape[1],im.shape[0]),flags=0);k=a[...,3]>0
    if al<1:k&=BMK[:im.shape[0],:im.shape[1]]<al
    im[k]=a[...,:3][k]
def motes(im,t,n=30,col=(255,214,150),v=7):
    for i in range(n):
        a,b,e,f=RN[(i*7+3)%160];x=int((a*W+i*31+t*v*(1+e))%W);y=int(lp(20,500,b)+5*math.sin(t*.8+f*6));im[y:y+1+(i%5==0),x:x+1+(i%4==0)]=col
def tick(v,x,y,k,col,s=1.):
    if k<=0:return
    p=[(x,y+6*s),(x+6*s,y+13*s),(x+18*s,y-3*s)];q=[p[0]]
    if k<.4:q.append((lp(p[0][0],p[1][0],k/.4),lp(p[0][1],p[1][1],k/.4)))
    else:q+=[p[1],(lp(p[1][0],p[2][0],(k-.4)/.6),lp(p[1][1],p[2][1],(k-.4)/.6))]
    q=[np.array(q).round().astype(np.int32)];cv2.polylines(v,q,False,(16,10,16),8);cv2.polylines(v,q,False,col,4)
def ring(im,x,y,r,col,k=1.,w=2):
    if k<=0:return
    a=int(360*cl(k));cv2.ellipse(im,(int(x),int(y)),(int(r),int(r)),-90,0,a,(20,8,18),w+3);cv2.ellipse(im,(int(x),int(y)),(int(r),int(r)),-90,0,a,col,w)
def text2(v,x,y,s,col,ol=(30,10,14),f=32,an='mm'):
    for a,b in((-2,0),(2,0),(0,-2),(0,2),(2,2)):txt(v,(x+a,y+b),s,VT(f),ol,an)
    txt(v,(x,y),s,VT(f),col,an)
# ---------- desk
def _desk():
    v=.42+.05*np.sin((Y_+9*noise(H,W,34,3,5.))/3.6)+.10*noise(H,W,6,4,7.)+.42*np.exp(-(((X_-90)**2+(Y_-150)**2)/(2*170**2)))-.18
    im=ramp(np.clip(v,0,.99),hx('050c18 0a1a2a 10293c 173a50 215066 30697e 478698 6aa5b0'),.9)
    for y in(0,173,346,519):im[max(0,y-1):y+1]=(4,8,16)
    for i in range(60):x,y=int(RN[i,0]*290),int(RN[i,1]*510);im[y,x:x+int(4+9*RN[i,2])]=(im[y,x:x+int(4+9*RN[i,2])]*.7).astype(np.uint8)
    # pen
    a=np.zeros((H,W),np.uint8);cv2.line(a,(22,494),(92,430),1,9);s_=np.roll(np.roll(a,5,0),3,1)>0;im[s_]=(im[s_]*.5).astype(np.uint8);cv2.line(im,(22,494),(92,430),(20,8,12),10);cv2.line(im,(22,494),(92,430),(196,60,40),7);cv2.line(im,(22,491),(90,428),(250,150,90),2);cv2.line(im,(92,430),(99,424),(214,220,228),4)
    return im
DESK=_desk()
def paper(w,h,seed=1):
    v=.80+.05*noise(h,w,7,seed)-.05*np.mgrid[0:h,0:w][1]/w;a=ramp(np.clip(v,0,.99),hx('8a7c78 b4a698 d4c8b4 e8dec8 f4ecd8 fbf6e8'),.5);a[:1]=a[-1:]=(70,60,66);a[:,:1]=a[:,-1:]=(70,60,66);return a
def _report():
    a=paper(186,132,3);a[8:30,8:178]=(24,92,104);txt(a,(93,18),'SMEAR TEST',VT(32),(240,250,246),'mm')
    for i,w_ in enumerate((150,120,138)):a[41+i*8:43+i*8,12:12+w_]=(150,150,160)
    b=np.zeros((60,150,4),np.uint8);G=(18,140,96,255);b[2:52,2:146]=G;b[6:48,6:142]=0;I=b[...,:3].copy();txt(I,(75,26),'NORMAL',VT(48),(18,140,96),'mm');k=(I!=0).any(-1);b[k]=G
    r=np.random.default_rng(4).random((60,150))<.07;b[r]=0;A=cv2.getRotationMatrix2D((75,28),5,1.);A[0,2]+=18;A[1,2]+=66;q=cv2.warpAffine(b,A,(186,132),flags=0);k=q[...,3]>0;a[k]=q[...,:3][k];return np.dstack([a,np.full(a.shape[:2],255,np.uint8)])
REP=_report()
CUT=_l('cut');NEAR,ALL=CUT['near'],CUT['all']
def _sheet():
    """a drawing of the cervix on paper (same mesh cut-away), drawn small"""
    a=paper(216,268,8);s=.56;gx,gy=NEAR['g'];n=NEAR['im'].astype(float);A=np.float32([[s,0,28],[0,s,4]]);q=cv2.warpAffine(NEAR['im'],A,(216,268),flags=0);m=cv2.warpAffine(NEAR['m'].astype(np.uint8),A,(216,268),flags=0)>0;m[:12]=0;m[:,:10]=0;m[:,-10:]=0
    a[m]=u8(q*.80+np.array([250,240,220])*.20)[m];e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;a[e]=(60,30,50);a[10:12,10:206]=(120,110,116);return np.dstack([a,np.full(a.shape[:2],255,np.uint8)]),(28+s*gx,4+s*gy)
SHT,SG=_sheet()
SHX,SHY=150,244                                   # centre of the drawing on the desk
GX,GY=SHX-108+SG[0],SHY-134+SG[1]
def _glass(R):
    n=2*R+31;y,x=np.mgrid[0:n,0:n]-n//2;d=np.hypot(x,y);im=np.zeros((n,n,4),np.uint8);k=(d>R)&(d<R+8);a=np.arctan2(y,x);v=.55+.35*np.cos(a+2.3)-.10*np.abs(d-R-4);im[k]=np.dstack([ramp(np.clip(v,0,.99),hx('2a1408 5e2c10 9a5018 d8842a fcc05a fff0b8'),.6),np.full((n,n),255,np.uint8)])[k];k=(np.abs(d-R)<1.2)|(np.abs(d-R-8.5)<1.2);im[k]=(18,8,10,255);return im
LR=50;GLS=_glass(LR);HND=_l('hands');G2=HND['gr'][1];G2S=rgba(G2['im'],G2['m']);_y,_x=np.mgrid[-LR:LR+1,-LR:LR+1];_k=_x**2+_y**2<=LR*LR
def loupe(im,x,y,mag=2.1,hand=True):
    """magnifier: shows the drawing under it larger and in full colour"""
    x,y=int(round(x)),int(round(y));cv2.line(im,(x+45,y+52),(x+92,y+104),(im[min(H-1,y+60),min(W-1,x+60)]*.4).astype(int).tolist(),15)
    s=.56*mag;b=1-.12*(_x**2+_y**2)/LR**2;u=((x-GX)*1.0+_x*b)/s*1. +NEAR['g'][0]+0*(x-GX);w=((y-GY)+_y*b)/s+NEAR['g'][1]
    # keep the point under the middle of the lens in the middle
    u=(x-GX)/.56+_x*b/s+NEAR['g'][0];w=(y-GY)/.56+_y*b/s+NEAR['g'][1];ui,wi=np.round(u).astype(int),np.round(w).astype(int);ok=(ui>=0)&(ui<300)&(wi>=0)&(wi<520);ui,wi=np.clip(ui,0,299),np.clip(wi,0,519);m=NEAR['m'][wi,ui]&ok;q=np.where(m[...,None],NEAR['im'][wi,ui],np.array([248,240,222],np.uint8));hl=(np.abs(np.hypot(_x+8,_y+8)-39)<2)&(_x<-14)&(_y<4);q[hl]=(255,255,255)
    yy,xx=_y[_k]+y,_x[_k]+x;g=(yy>=0)&(yy<H)&(xx>=0)&(xx<W);im[yy[g],xx[g]]=q[_k][g]
    n=GLS.shape[0]//2;a=(x+38,y+41);e=(x+84,y+92)
    for th,col in((15,(18,8,12)),(12,(110,40,24)),(7,(170,74,36)),(2,(240,150,80))):cv2.line(im,a,e,col,th)
    paste(im,GLS,x-n,y-n)
    if hand:paste(im,G2S,x+84-90,y+92-127)
SL=None
def tag(im,x,y,s='?',k=1.):
    if k<=0:return
    r=int(15*k);cv2.circle(im,(int(x)+2,int(y)+3),r,(12,10,20),-1);cv2.circle(im,(int(x),int(y)),r+1,(24,10,14),-1);cv2.circle(im,(int(x),int(y)),max(1,r-1),(252,196,72),-1)
    if k>.8:txt(im,(int(x)+1,int(y)),s,VT(32),(40,16,20),'mm')
def desk(t,end=False):
    im=DESK.copy();spr(im,SHT,SHX,SHY,1.,0,1,6)
    if not end:
        q=ss(t,0,.27);sc=lp(1.75,1.,q*q);x,y=lp(120,140,q),lp(30,88,q);sk=shake(t-.27,5)
        spr(im,REP,x+sk[0],y+sk[1],sc,lp(16,-5,q),1,int(4+40*(1-q)))
        if t>.27:
            for i in range(14):a=RN[i,0]*6.28;d=(20+70*RN[i,1])*ss(t,.27,.7);X1,Y1=int(140+1.4*(60+d)*math.cos(a)),int(88+(50+d)*math.sin(a));k=1-ss(t,.4,.85);RN[i,2]<k and cv2.circle(im,(X1,Y1),1+int(RN[i,3]*1.6),(214,220,214),-1)
        k=ss(t,c['but']-.35,c['lump']+.05);lx,ly=lp(330,GX+2,k),lp(400,GY-4,k)+1.5*math.sin(t*2.1);lx+=1.5*math.sin(t*1.6)
        if k>0:loupe(im,lx,ly)
        if t>c['lump']+.1:ring(im,lx,ly,22+1.2*math.sin(t*4),(255,220,90),(t-c['lump']-.1)/.3)
        return im,(lx,ly)
    z=ss(t,LOOP,DUR);k=ss(t,c['end']+.15,c['end']+.75);sx=lp(lp(370,216,k),360,z)
    spr(im,SLD_S,sx,112+2*math.sin(t*1.2),1.,97,1,5)
    if k>.9 and z<.2:tag(im,sx+30,80,'?',ss(t,c['end']+.7,c['end']+.95))
    k2=ss(t,c['and_']-.15,c['and_']+.45);lx,ly=lp(330,GX+2,k2*(1-z)),lp(400,GY-4,k2*(1-z))+1.5*math.sin(t*2.1);lx+=1.5*math.sin(t*1.6)
    up=z*z;spr(im,REP,lp(140,120,up),lp(88,30,up),lp(1,1.75,up),lp(-5,16,up),1,int(4+40*up))
    if k2>0 and z<1:loupe(im,lx,ly)
    if t>c['and_']+.5 and z<.1:ring(im,lx,ly,22+1.2*math.sin(t*4),(255,220,90),(t-c['and_']-.5)/.3)
    return im,(lx,ly)
# ---------- people
FA=_l('face');CLN=_l('clin');TRI=_l('trio')
_F={}
def face(o=1.,wor=.5,gz=(0,0),smile=0.):
    k=(o,wor,gz,smile)
    if k not in _F:_F[k]=fpaint(FA['im'],FA['P'],FA['face'],o,wor,gz,1,0,smile,0,.0).astype(np.uint8)
    return _F[k]
WALL=ramp(np.clip(.34+.05*noise(H,W,3,5)+.10*noise(H,W,30,6)+.22*np.exp(-(((X_-250)**2+(Y_-120)**2)/(2*110**2))),0,.99),hx('0a1424 142238 20344e 304c6a 466888 6486a4 8aa8be'),.9)
_w=(X_>214)&(Y_>40)&(Y_<250);WALL[_w]=ramp(np.clip(.95-(Y_-40)/330+.04*noise(H,W,14,2,3),0,.99),hx('7a2c3a b44a3c e07840 f8a858 fcd08a'),.9)[_w]
for _a in((210,218,36,254),(296,300,36,254),(210,300,36,43),(210,300,247,256),(254,259,40,250)):WALL[_a[2]:_a[3],_a[0]:_a[1]]=(196,206,220)
def herface(t,wor,gz=(0,0),smile=0.,b0=.6):
    im=WALL.copy();motes(im,t,20,(250,200,150),4);b=((t-b0)%2.3);o=.86 if b>.16 else .45 if (b<.05 or b>.11) else .06;a=face(o,wor,gz,smile);dy=int(round(1.6*math.sin(t*1.7)));m=np.roll(FA['m'],dy+8,0);a=np.roll(a,dy+8,0);m[:20]=False;im[m]=a[m];return im
def clinic(t,k):
    n=len(CLN['fr'])-1;b=t%2.6;im=(CLN['fr'][n] if b<.12 and k<.2 else CLN['fr'][int(round(cl(k)*(n-1)))]).copy();(x0,y0),(x1,y1)=CLN['pos'];x0,x1,y0,y1=int(x0),int(x1),max(0,int(y0)),int(y1);h,w=y1-y0,x1-x0
    a=cv2.resize(CUT['plain']['im'][120:400],(int(300*h/280),h),interpolation=0);m=cv2.resize(CUT['plain']['m'][120:400].astype(np.uint8),(int(300*h/280),h),interpolation=0)>0;o=(a.shape[1]-w)//2;T=im[y0:y1,x0:x1];T[:]=np.where((B8[np.mgrid[0:h,0:w][0]%8,np.mgrid[0:h,0:w][1]%8]>0)[...,None],(238,230,210),(230,222,204))
    if o>=0:T[m[:,o:o+w]]=a[:,o:o+w][m[:,o:o+w]]
    else:T[:,-o:-o+a.shape[1]][m]=a[m]
    motes(im,t,16,(255,226,180),5);return im
TB=bgd('0a1a2a 122c40 1c4256 2a5c6c 447e86',5,(150,200,120))
def trio(t):
    im=TB.copy();motes(im,t,30,(150,230,210),6);d=TRI[1 if (t%1.9)<.12 else 0];A=np.float32([[1.14,0,150-1.14*150],[0,1.14,-14+1.6*math.sin(t*2)]]);a=cv2.warpAffine(d['im'],A,(W,H),flags=0);m=cv2.warpAffine(d['m'].astype(np.uint8),A,(W,H),flags=0)>0;im[m]=a[m]
    for i,x in enumerate((58,150,242)):
        k=ss(t,c['nosym']-.25+i*.13,c['nosym']-.05+i*.13);y=[112,166,112][i]
        if k>0:cv2.circle(im,(x+2,y+3),int(17*k),(6,16,26),-1);cv2.circle(im,(x,y),int(17*k)+1,(6,20,24),-1);cv2.circle(im,(x,y),int(17*k),(24,150,116),-1);k>.7 and tick(im,x-9,y-3,ss(t,c['nosym']+i*.13-.05,c['nosym']+i*.13+.15),(240,255,240))
    return im
# ---------- last year
def past(t):
    im=DESK.copy();q=ss(t,c['past'],c['past']+.22);spr(im,REP,lp(-160,140,q),212+1.5*math.sin(t*2),1.22,lp(-24,-3,q),1,8);k=ss(t,c['past']+.30,c['past']+.44)
    if k>0:
        w,h=176,46;x,y=62,66+int(-16*(1-k));cv2.rectangle(im,(x+4,y+5),(x+w+4,y+h+5),(6,10,20),-1);cv2.rectangle(im,(x-2,y-2),(x+w+2,y+h+2),(20,10,18),-1);cv2.rectangle(im,(x,y),(x+w,y+h),(198,48,52),-1);im[y:y+3,x:x+w]=(250,130,110);txt(im,(x+w//2,y+h//2+1),'LAST YEAR',VT(32),(255,244,226),'mm')
        for dx in(26,w-26):cv2.line(im,(x+dx,y-9),(x+dx,y+7),(24,20,30),5);cv2.line(im,(x+dx,y-9),(x+dx,y+7),(200,210,220),2)
    k=ss(t,c['fine']-.05,c['fine']+.15)
    if k>0:cv2.circle(im,(234,300),int(27*k)+2,(8,24,24),-1);cv2.circle(im,(234,300),int(27*k),(24,150,110),-1);tick(im,217,296,ss(t,c['fine']+.05,c['fine']+.28),(240,255,240),1.7)
    motes(im,t,14,(255,226,180),5);return im
# ---------- the lining, as a block
TI=_l('tis');OF=20;tI=TI['im'][OF:OF+H];tD=TI['dark'][OF:OF+H];tM=TI['m'][OF:OF+H];tF=TI['face'][OF:OF+H];tU=TI['u'][OF:OF+H];tG=TI['G'][OF:OF+H];YF=TI['yf']-OF;SIL=TI['sil']-OF
BB=bgd('050d18 0a1a28 10293a 183c4e 265868',11,(80,60,110));CTR=cv2.GaussianBlur(YF.astype(np.float32)[None],(0,0),4)[0]
LUMPY=CTR[158]
GE=tG&~(cv2.erode(tG.astype(np.uint8),np.ones((3,3)))>0)
def cellfl(im,x,y,r,rot,odd=False,al=1.):
    M.blob(im,x,y,r,r*.62,hx('8a3a48 c46a5e eca07e fdd0a4 fff0d4') if not odd else hx('1c2458 384c98 6c84cc b4c4f0'),(70,20,40),rot=rot);cv2.ellipse(im,(int(x),int(y)),(max(1,int(r*(.24 if not odd else .52))),max(1,int(r*(.2 if not odd else .40)))),0,0,360,(76,24,84) if not odd else (12,8,40),-1)
def brush(im,x,y,t,stuck=0,al=1.,tilt=.30,turn=6.):
    """soft brush, tip at x,y: wire core with a spiral of bristles that turns; the stem leaves the frame at the top"""
    ax=np.array([math.sin(tilt),-math.cos(tilt)]);pr=np.array([ax[1],-ax[0]])*-1;P0=np.array([x,y],float);p=lambda a,b:tuple(int(round(q)) for q in P0+ax*a+pr*b)
    L=78;cv2.line(im,p(L-6,0),p(560,0),(10,20,32),13);cv2.line(im,p(L-6,0),p(560,0),(150,178,196),10);cv2.line(im,p(L-6,-2),p(560,-2),(232,244,250),4);cv2.line(im,p(L-6,4),p(560,4),(96,122,146),2)
    bk,fr=[],[]
    for j in range(50):
        a=j/50*L;ph=j*2.05+t*turn;w=(27-8*(a/L))*min(1,.45+a/12);s,z=math.sin(ph),math.cos(ph);bend=-5*s*s;(fr if z>0 else bk).append((p(a,0),p(a+bend+3,w*s),z))
    for A,sh in((bk,.55),):
        for a,b,z in A:cv2.line(im,a,b,(96,72,120),2)
    cv2.line(im,p(2,0),p(L,0),(30,34,54),5);cv2.line(im,p(2,0),p(L,0),(190,200,214),2)
    for a,b,z in fr:cv2.line(im,a,b,(40,20,54),4)
    for a,b,z in fr:cv2.line(im,a,b,(250,236,250) if z>.5 else (206,176,226),2);cv2.circle(im,b,1,(255,250,255),-1)
    cv2.line(im,p(L-4,0),p(L+16,0),(10,20,32),19);cv2.line(im,p(L-4,0),p(L+16,0),(240,150,60),15);cv2.line(im,p(L-4,-4),p(L+16,-4),(255,214,140),4)
    for i in range(int(stuck)):
        a=RN[i,0]*L*.8;ph=i*2.4+t*turn*.5;q=P0+ax*a+pr*(20*math.sin(ph))
        cellfl(im,q[0],q[1],6.5+2*RN[i,1],RN[i,2]*3)
def surfy(x):return float(np.interp(x,np.arange(W),CTR))
def block(t,lit=0.,glow=0.):
    """lit 0 dark front .. 1 fully seen (wipes downward)"""
    im=BB.copy();motes(im,t,30,(120,200,200),8);im[tM]=tD[tM]
    if lit>0:k=tF&(tU<lit*330+7*np.sin(X_/13+t*3));im[k]=tI[k]
    if glow>0:
        g=glow*(.5+.5*math.sin(t*3.2));k=tG&(BMK<.55*g);im[k]=u8(im[k]*.6+np.array([150,170,255])*.4);im[GE]=(255,226,120) if g>.0 else im[GE]
    return im
def loose(im,x,t,n=22,on=True):
    """thin top cells lying on the surface; the brush at x lifts those it has passed"""
    for i in range(n):
        a,b,e,f=RN[i+20];cx=14+a*272;cy=surfy(cx)-8-b*62*(1 if abs(cx-158)>52 else .35);
        if on and cx<x-4:
            q=cl((x-4-cx)/46);
            if q>=1:continue
            cx+=q*30;cy-=18*math.sin(q*2.6)+q*22
        cellfl(im,cx,cy+.8*math.sin(t*2+i),6+2.4*e,f*3)
def dbar(v,k,t,t0):
    """DEPTH SEEN score"""
    y=int(lp(-44,30,ss(t,t0,t0+.18)));x,w,h=14,242,36;y0=max(0,y)
    v[max(0,y+3):max(0,y+h+3),x+3:x+w+3]=(4,6,12);v[y0:max(0,y+h),x:x+w]=(12,24,36);v[y0:max(0,y+2),x:x+w]=(96,150,190)
    if y>0:
        txt(v,(x+8,y+18),'DEPTH SEEN',VT(32),(226,238,240),'lm');X0=x+142
        for i in range(12):on=i<k*12-.01;v[y+8:y+28,X0+i*8:X0+i*8+6]=((84,220,170) if k>.5 else (250,120,70)) if on else (34,50,66)
        if 0<k<.2:v[y+8:y+28,X0:X0+3]=(250,120,70)
# ---------- cells: hunting
CF=[(14+RN[i,0]*280,20+RN[i,1]*480,11+6*RN[i,2],RN[i,3]*3.1) for i in range(78)];ODD=(186,214)
_cf=bgd('08202c 0e3240 184a58 286a74 3c868a',21,(150,240,130))
for _q in CF:
    if math.hypot(_q[0]-ODD[0],_q[1]-ODD[1])>24:cellfl(_cf,*_q)
cellfl(_cf,ODD[0],ODD[1],6.5,.5,True)
def hunt(t):
    im=_cf.copy();motes(im,t,24,(170,230,230),9);q=(t-c['hunt'])/(c['this']-c['hunt']);x,y,_=keys(q,[(0,(60,90,0)),(.22,(236,130,0)),(.42,(80,250,0)),(.62,(ODD[0],ODD[1],0)),(2,(ODD[0],ODD[1],0))])
    d=np.hypot(X_-x,Y_-y);k=d>36;im[k]=(im[k]*np.array([.46,.52,.60])).astype(np.uint8);ring(im,x,y,37,(255,214,90),1,3)
    if q>.66:ring(im,ODD[0],ODD[1],12+1.5*math.sin(t*6),(255,120,90),1,1)
    return im,(ODD[0],ODD[1])
# ---------- womb
WB=bgd('0a0818 160e2a 261740 3a2456 543670',31,(150,250,120));NB=bgd('080614 130c26 20143a 32204e',33,(200,330,90))
def womb(t):
    im=WB.copy();motes(im,t,30,(214,170,230),6);d=int(round(1.5*math.sin(t*1.8)));m=np.roll(ALL['m'],d,0);im[m]=np.roll(ALL['im'],d,0)[m];return im,(ALL['g'][0],ALL['g'][1]+d)
def neck(t):
    im=NB.copy();motes(im,t,30,(214,170,230),6);d=int(round(1.5*math.sin(t*1.8)));m=np.roll(NEAR['m'],d,0);im[m]=np.roll(NEAR['im'],d,0)[m];g=np.roll(NEAR['gm'],d,0);w=.5+.5*math.sin(t*3.);k=g&(BMK<.30*w);im[k]=u8(im[k]*.7+np.array([255,220,160])*.3);return im,(NEAR['g'][0],NEAR['g'][1]+d)
# ---------- kitchen
KT=_l('kit');KN,KF=KT['n'].astype(np.int16),KT['f'].astype(np.float32);PN=rgba(HND['pt']['im'],HND['pt']['m'])[:,::-1];PX_,PY_=KT['pan'];FN=noise(900,150,13,41,.8);FN2=noise(900,150,6,42,.7);FN=(FN-FN.min())/(FN.max()-FN.min());FN2=(FN2-FN2.min())/(FN2.max()-FN2.min());FP=hx('5a0c10 9c1e14 d84018 f8742a fdac44 ffdc7c fff6cc')
def flame(im,t,g):
    """slow flames standing in the pan: the shape drifts up, the brightness stays steady"""
    if g<=0:return
    w,h=78,150;y1=int(PY_)+5;x0=int(PX_)-w//2;yy,xx=np.mgrid[0:h,0:w].astype(float);o=(h-yy)/h/max(g,.05);s=int(t*46);n=FN[(yy.astype(int)+s)%900,xx.astype(int)]*.62+FN2[(yy.astype(int)+int(t*66))%900,xx.astype(int)]*.38
    u=(xx-w/2-5*np.sin(o*4-t*1.7)*o)/(w/2);v=1.02-o*1.02-np.abs(u)**1.7*(.55+1.2*o)+(n-.5)*(.30+1.0*o);k=(v>.10)&(o<1.25);a=ramp(np.clip(.12+v*1.05,0,.99),FP,.8);T=im[y1-h:y1,x0:x0+w];e=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k;T[e]=(70,12,18);T[k]=a[k]
    for i in range(12):
        q=(t*.35+RN[i,0])%1;x=PX_+(RN[i,1]-.5)*60+9*math.sin(q*6+i);y=PY_-30-q*190*g
        if RN[i,2]>q*.8:im[int(y):int(y)+2,int(x):int(x)+2]=(255,190,90)
def kitchen(t):
    f=ss(t,c['flames']-.05,c['flames']+.6);gl=f*(.92+.08*math.sin(t*2.));im=u8(KN+KF*gl)
    # a thin thread of smoke from inside the cupboard
    k=ss(t,c['alarm']+.25,c['for_']+.55)*(1-ss(t,c['flames'],c['flames']+.5))
    if k>0:
        lx,ly=KT['alarm'];n=34
        for i in range(n):
            q=i/n
            if q>k:break
            x=lp(173,lx+20,q)+11*math.sin(q*9-t*1.8)*(.3+q);y=lp(410,ly+18,q);r=2.5+7*q;yy,xx=np.mgrid[int(y-r):int(y+r)+1,int(x-r):int(x+r)+1];g=(yy>=0)&(yy<H)&(xx>=0)&(xx<W)&((xx-x)**2+(yy-y)**2<r*r)&(BMK[np.clip(yy,0,H-1),np.clip(xx,0,W-1)]<.42);im[yy[g],xx[g]]=u8(im[yy[g],xx[g]]*.45+np.array([210,206,222])*.55)
    flame(im,t,f);m=KT['front'];im[m]=u8(KN+KF*gl*.6)[m]
    lx,ly=KT['led'];on=t>c['for_']+.35
    if on:cv2.circle(im,(int(lx),int(ly)),3,(255,96,60),-1);im[int(ly)-1,int(lx)-1]=(255,240,220)
    if on and t<c['flames']+.2:
        for j in range(3):
            q=((t-c['for_']-.35)*.9-j*.33);
            if q>0:
                q%=1;r=int(52+46*q);al=1-q
                for a0 in(-28,152):cv2.ellipse(im,(int(KT['alarm'][0]),int(KT['alarm'][1])),(r,int(r*.55)),0,a0,a0+56,tuple(int(z) for z in np.array([255,170,90])*al+np.array([80,84,140])*(1-al)),2)
    h=ss(t,c['flames']+.75,c['dont']+.35)
    if h>0:
        bx,by=KT['btn'];p=1-.5*abs(math.sin(max(0,t-c['test'])*4.2)) if t>c['test'] else 1;y=lp(520,by-2,h)+6*(1-p)*2;fx,fy=HND['pt']['J'][2][3];fx=PN.shape[1]-1-fx;s=.98;paste(im,PN,bx-fx-3,y-fy+12)
    return im
# ---------- scope
SP=_l('scope');SN,SFl=SP['n'].astype(np.float32),SP['f'].astype(np.float32)
def scope(t):
    q=ss(t,c['look']+.18,c['look']+.75);im=u8(SN+SFl*q);x,y=SP['c'];ang=(np.abs((Y_-y)-(X_-x)*-.12)<(16+.42*(x-X_)))&(X_<x-26);k=ang&(BMK<.34*q*np.clip(.4+(X_/x),0,1));im[k]=u8(im[k]*.5+np.array([255,232,170])*.5)
    if q>.3:r=SP['ring'];k=r&(BMK<q*.8);im[k]=u8(im[k]*.45+np.array([255,244,200])*.55)
    motes(im,t,18,(255,236,190),5);return im
_vy,_vx=np.mgrid[0:VH,0:VW].astype(float);VD=np.hypot(_vx-135,_vy-196)
def eyepiece(t):
    im=block(t);k=ss(t,c['scope'],c['take']);v,p=view(im,158+4*math.sin(t*1.3),190,lp(1.55,2.5,k));o=VD>122;v[o]=(8,10,18);v[(VD>118)&(VD<=122)]=(60,72,96);v[(VD>122)&(VD<131)]=ramp(np.clip(.6-.4*(_vx-135)/130,0,.99),hx('0c1220 1c2638 36465e 5c7090'),.7)[(VD>122)&(VD<131)];d=(VD>108)&(VD<118)&(((np.arctan2(_vy-196,_vx-135)*36/math.pi)%1)<.12);v[d]=(240,236,210)
    v[np.abs(VD-52)<.7]=(250,240,200);return v,p
# ---------- the piece and the slides
X0C,X1C=182,238;Y0C=int(YF[X0C:X1C].min())-3;UC=150
_cm=np.zeros((H,W),bool);_cm[:,X0C:X1C]=True;_cm&=(tU>=-1.5)&(tU<UC);_ys=np.flatnonzero(_cm.any(1));CY0,CY1=_ys[0],_ys[-1]+1
def _core():
    a=rgba(tI,_cm)[CY0-3:CY1+3,X0C-3:X1C+3];m=a[...,3]>0;o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;a[o]=(255,226,130,255);return a
CORE=_core();CMO=cv2.dilate(_cm.astype(np.uint8),np.ones((3,3)))>0
def _slide(w,h,kind):
    v=np.zeros((h,w,4),np.uint8);yy,xx=np.mgrid[0:h,0:w].astype(float);g=ramp(np.clip(.62+.16*(1-xx/w)+.10*np.sin((xx+yy*.6)/22),0,.99),hx('3c6a7c 5c90a0 86b4be b4d6da dceff0'),.8);v[...,:3]=g;v[...,3]=255
    v[:52,:,:3]=ramp(np.clip(.7+.05*noise(52,w,2,4)-.1*xx[:52]/w,0,.99),hx('8a92a8 b4bccc d8dee6 f2f4f6'),.6);v[52:54,:,:3]=(50,84,100);v[62:h-10,8:w-8,:3]=u8(v[62:h-10,8:w-8,:3]*.35+np.array([250,246,240])*.65);
    for a in(np.s_[:2],np.s_[-2:]):v[a]=(24,44,60,255);v[:,:2]=v[:,-2:]=(24,44,60,255)
    v[2:4,2:-2,:3]=255
    if kind=='tis':
        s=(h-84)/CORE.shape[0];q=cv2.resize(CORE,None,fx=s,fy=s,interpolation=0);x=(w-q.shape[1])//2;k=q[...,3]>0;v[70:70+q.shape[0],x:x+q.shape[1]][k]=q[k]
    else:
        I=v[...,:3].copy()
        for i in range(9):cellfl(I,18+RN[i,0]*(w-36),78+RN[i,1]*(h-104),7+2*RN[i,2],RN[i,3]*3)
        v[...,:3]=I
    for x in(int(w*.80),):v[56:h-6,x:x+3,:3]=u8(v[56:h-6,x:x+3,:3]*.6+np.array([255,255,255])*.4)
    return v
SLD=_slide(122,256,'tis');SLB=_slide(88,196,'dust');SLD_S=_slide(64,154,'tis')
LBX=bgd('0a1420 12263a 1c3c54 2c5a72 4a8498',51,(118,250,120))
def piece(t):
    q=ss(t,c['take']+.35,c['now']-.15);im=block(t,1.,0);b=ss(t,c['take']+.02,c['take']+.32);k=_cm
    if q>0:im[k]=u8(tD[k]*.55);im[CMO&~k]=(255,214,120)
    elif b>0:ed=CMO&~k&(Y_<lp(CY0,CY1,b)+3);im[ed]=(255,232,120)
    if q>0:
        o=~k&tM;im[o]=(im[o]*lp(1,.55,q)).astype(np.uint8);s=lp(1,1.18,q);spr(im,CORE,lp(210,150,q),lp((CY0+CY1)/2,190,q)+1.2*math.sin(t*2.4),s,0,1,int(8*q))
    return im
def slides(t,second=False):
    im=LBX.copy();motes(im,t,24,(190,230,240),6);q=ss(t,c['now']-.05,c['now']+.25);d=0 if second else ss(t,c['dust']-.20,c['dust']+.05)
    if second:
        g=.5+.5*math.sin(t*2.6);spr(im,SLD,150,226+2*math.sin(t*1.5),1.,-3,1,10);ring(im,150,250,58+2*g,(255,220,100),(t-c['tissue']-.1)/.45,2);tag(im,208,140,'?',ss(t,c['tissue']+.3,c['tissue']+.5));return im
    spr(im,SLD,lp(150,100,d),lp(330,232,q),1.,lp(8,-3,q),1,10)
    if d>0:
        spr(im,SLB,lp(380,232,d),262+2*math.sin(t*1.7),1.,6,1,8)
    return im
# ---------- frame
def frame(t):
    if t<c['she']:
        im,(lx,ly)=desk(t);k=ss(t,c['but']-.2,c['lump']+.2);cx,cy,z=keys(t,[(0,(142,214,1.14)),(.27,(142,214,1.14)),(c['but']-.2,(142,218,1.17)),(c['lump']+.25,(158,246,1.22)),(c['she'],(162,254,1.28))]);sk=shake(t-.27,4);v,p=view(im,cx+sk[0],cy+sk[1],z)
        LB(v,t,.10,c['but']-.02,'THE TEST','SAYS NORMAL',None,MINT);LB(v,t,c['but']+.02,c['which']-.03,'BUT THE DOCTOR','CAN SEE A LUMP',None,RED);LB(v,t,c['which'],c['she']-.03,'WHICH ONE','DO YOU BELIEVE?',None,AMB)
    elif t<c['bleed']:
        v,p=view(herface(t,.38,(0,0),0,c['she']+.35),150,196+6*(t-c['she']),1.14+.05*(t-c['she']));LB(v,t,c['she']+.05,c['bleed']-.02,"SHE'S 44",'',None,AMB)
    elif t<c['past']:
        q=(t-c['bleed'])/(c['past']-c['bleed']);v,p=view(clinic(t,ss(t,c['bleed']+.2,c['bleed']+.9)),150,lp(206,212,q),lp(1.10,1.15,q));LB(v,t,c['bleed']+.12,c['past']-.03,"SHE'S BEEN",'BLEEDING',None,RED) if t<c['bleed']+.72 else LB(v,t,c['bleed']-.5,c['past']-.03,'BLEEDING','AFTER SEX',None,RED)
    elif t<c['brush']:
        q=(t-c['past'])/(c['brush']-c['past']);v,p=view(past(t),146,lp(206,212,q),lp(1.12,1.2,q));LB(v,t,c['past']+.25,c['brush']-.03,'HER SMEAR','WAS FINE',None,MINT)
    elif t<c['made']:
        im=block(t);q=(t-c['brush'])/(c['made']-c['brush']);x=lp(-24,286,ss(t,c['brush']-.25,c['made']+.35));y=surfy(cl(x,0,299))-22-(6 if abs(x-158)<60 else 0);loose(im,x,t);brush(im,x,y,t,stuck=int(6*cl((x-20)/200)));v,p=view(im,lp(112,170,q),lp(182,194,q),lp(1.62,1.5,q))
        LB(v,t,c['brush']+.08,c['coll']-.03,'A SOFT BRUSH','',None,AMB);LB(v,t,c['coll'],c['made']-.03,'COLLECTS LOOSE','SURFACE CELLS',None,AMB)
    elif t<c['hunt']:
        q=(t-c['made'])/(c['hunt']-c['made']);v,p=view(trio(t),150,lp(214,220,q),lp(1.10,1.16,q));LB(v,t,c['made']+.08,c['hunt']-.03,'MADE FOR WOMEN','WITH NO SYMPTOMS',None,MINT)
    elif t<c['this']:
        im,o=hunt(t);q=(t-c['hunt'])/(c['this']-c['hunt']);v,p=view(im,lp(150,172,q),lp(230,226,q),lp(1.12,1.40,q));LB(v,t,c['hunt']+.08,c['this']-.03,'IT HUNTS CHANGES','TOO SMALL TO SEE',None,AMB)
    elif t<c['right']:
        im,g=womb(t);q=ss(t,c['this']+.3,c['right']+.1);ring(im,g[0],g[1],24+2*math.sin(t*4),(255,220,90),(t-c['this']-.45)/.35);v,p=view(im,lp(150,176,q),lp(228,318,q),lp(1.12,1.75,q));LB(v,t,c['this']+.08,c['right']-.03,"THIS ONE ISN'T",'TOO SMALL TO SEE',None,RED,34)
    elif t<c['only']:
        im,g=neck(t);q=(t-c['right'])/(c['only']-c['right']);ring(im,g[0]+3,g[1]+1,48+2*math.sin(t*4),(255,220,90),(t-c['right']-.1)/.3);v,p=view(im,lp(170,186,q),lp(290,312,q),lp(1.2,1.42,q));LB(v,t,c['right']+.08,c['only']-.03,"IT'S RIGHT THERE",'ON HER CERVIX',None,RED,40)
    elif t<c['alarm']:
        q=(t-c['only'])/(c['cant']-c['only']);x=lp(20,250,ss(t,c['only']-.1,c['cant']+.15));lit=ss(t,c['under'],c['under']+.75);im=block(t,lit,ss(t,c['under']+.6,c['under']+.9));loose(im,x,t)
        off=ss(t,c['cant']+.1,c['cant']+.6);y=surfy(cl(x,0,299))-20-8*(abs(x-158)<54)-240*off
        if off<1:brush(im,x+60*off,y,t,stuck=5)
        cx,cy,z=keys(t,[(c['only'],(150,214,1.34)),(c['cant'],(156,226,1.26)),(c['under']+.7,(156,270,1.16)),(c['alarm'],(156,274,1.18))]);v,p=view(im,cx,cy,z)
        if t>=c['rep']-.02:v[:]=(v*lp(1,.55,ss(t,c['rep'],c['rep']+.2))).astype(np.uint8);t>=c['rep'] and card(v,t-c['rep'],'REPEAT','THE SMEAR?',176)
        dbar(v,.07,t,c['only']+.1);LB(v,t,c['only']+.12,c['cant']-.03,'A BRUSH ONLY','BRUSHES THE TOP',None,AMB);LB(v,t,c['cant'],c['rep']-.03,'NOT WHAT GROWS','UNDERNEATH',None,RED)
    elif t<c['look']:
        cx,cy,z=keys(t,[(c['alarm'],(168,150,1.42)),(c['for_']+.2,(160,190,1.24)),(c['flames'],(156,214,1.14)),(c['flames']+.7,(150,272,1.12)),(c['look'],(150,274,1.15))]);v,p=view(kitchen(t),cx,cy,z)
        if t>c['test']-.1:B_=card(v,t-c['test']+.1,'REPEAT','THE SMEAR?',150);t>c['test']+.12 and cross(v,t-c['test']-.12,*B_)
        LB(v,t,c['alarm']+.1,c['for_']-.03,'A SMOKE ALARM','',None,AMB);LB(v,t,c['for_'],c['flames']-.03,'IT IS FOR FIRE',"YOU CAN'T SEE",None,AMB);LB(v,t,c['flames'],c['dont']-.03,'WHEN YOU CAN','SEE THE FLAMES',None,RED);LB(v,t,c['dont'],c['look']-.02,"DON'T TEST",'THE ALARM',None,RED)
    elif t<c['scope']:
        q=(t-c['look'])/(c['scope']-c['look']);v,p=view(scope(t),lp(144,137,q),lp(250,244,q),lp(1.10,1.22,q));LB(v,t,c['look']+.06,c['scope']-.03,'YOU LOOK','CLOSELY',None,MINT)
    elif t<c['take']:
        v,p=eyepiece(t);LB(v,t,c['scope']+.06,c['take']-.03,'A MAGNIFYING','SCOPE',None,MINT)
    elif t<c['now']:
        cx,cy,z=keys(t,[(c['take'],(184,276,1.36)),(c['take']+.5,(180,276,1.30)),(c['now'],(150,262,1.14))]);v,p=view(piece(t),cx,cy,z);LB(v,t,c['take']+.05,c['biop']-.03,'TAKE A','SMALL PIECE',None,MINT);LB(v,t,c['biop'],c['now']-.03,'A BIOPSY','',None,MINT)
        dbar(v,lp(.07,1,ss(t,c['take']+.5,c['now']-.1)),t,c['take']-.1)
    elif t<c['may']:
        v,p=view(slides(t),150,250,1.12);dbar(v,1.,t,c['now']-1);LB(v,t,c['now']+.08,c['dust']-.03,'NOW YOU SEE','THE WHOLE SLICE',None,MINT);LB(v,t,c['dust'],c['may']-.03,'NOT JUST','THE DUST',None,AMB)
    elif t<c['tissue']:
        q=t-c['may'];v,p=view(herface(t,.12,(0,0),.30,c['may']+.5),150,200-6*q,1.2+.04*q);LB(v,t,c['may']+.05,c['tissue']-.03,'IT MAY NOT','BE CANCER',None,MINT)
    elif t<c['wait']:
        q=(t-c['tissue'])/(c['wait']-c['tissue']);v,p=view(slides(t,True),150,lp(250,246,q),lp(1.12,1.24,q));LB(v,t,c['tissue']+.05,c['wait']-.03,'ONLY THE TISSUE','CAN TELL HER',None,AMB)
    elif t<c['end']:
        q=(t-c['wait'])/(c['end']-c['wait']);v,p=view(clinic(t,1-.5*q),150,206,lp(1.10,1.15,q));LB(v,t,c['wait']+.03,c['end']-.03,"SO DON'T WAIT",'',None,RED)
    else:
        im,(lx,ly)=desk(t,True);cx,cy,z=keys(t,[(c['end'],(160,216,1.14)),(c['and_']-.1,(162,220,1.17)),(c['and_']+.5,(160,246,1.22)),(LOOP,(162,252,1.27)),(DUR,(142,214,1.14))]);v,p=view(im,cx,cy,z)
        LB(v,t,c['end']+.05,c['and_']-.03,'A NORMAL SMEAR','',None,MINT);LB(v,t,c['and_'],c['bel']-.03,'A LUMP','YOU CAN SEE',None,RED);LB(v,t,c['bel'],DUR-.05,'BELIEVE','YOUR EYES',None,AMB)
    return cuts(v,t,C,CUTS)
if __name__=='__main__':
    if sys.argv[1]=='time':
        import time
        for x in np.linspace(.1,DUR-.1,30):a=time.time();frame(x);print(round(x,1),int(1000*(time.time()-a)),end=' | ')
    else:main('seenflames',frame,DUR,sys.argv)
