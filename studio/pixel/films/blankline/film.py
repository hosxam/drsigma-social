"""blankline: day three after a new hip he pulls insects off a clean sheet. The line nobody filled in was: how much do you drink?"""
import sys;sys.path[:0]=["/home/claude/px","/home/claude/px/vid/blankline"]
from kit import *
import kit
import face as FC_
V_='/home/claude/px/vid/blankline/';pk=lambda n:pickle.load(open(V_+'a/'+n+'.pkl','rb'))
C,DUR=cues('blankline',dict(so=('so why',0,-.08),pull=('is he pulling',0,-.06),none=('there are no',0,-.08),gone=('no insects',0,.10),sixty=('hes 60',0,-.08),soak=('hes soaked',0,-.04),heart=('his heart',0,-.08),lost=('and he doesnt',0,-.08),psy=('somebody says',0,-.10),word=('psychotic',0,-.05),but=('but he was',0,-.04),joke=('he was making',0,-.04),what=('so what',0,-.06),rew=('rewind',0,-.10),hip=('he came in',0,-.08),allg=('they asked',0,-.08),t1=('allergies',0,.18),teeth=('they asked',1,-.03),t2=('teeth',0,.16),nob=('nobody asked',0,-.05),
 ev=('every evening',0,-.12),alc=('alcohol has',0,-.10),push=('and his brain',0,-.04),stay=('to stay',0,-.03),bed=('then we',0,-.10),glass=('and took',0,-.08),now=('now its',0,-.05),noth=('and nothing',0,-.03),d1=('on day one',0,-.12),shake=('his hands',0,-.04),wrote=('they wrote',0,-.08),anx=('anxious',0,-.02),warn=('that was',0,-.04),benzo=('he needs',0,-.10),bz=('benzodiazepine',0,-.05),thi=('theamine',0,-.12),sug=('before any',0,-.02),watch=('and a very',0,-.08),inf=('look for',0,-.10),best=('but the best',0,-.12),mon=('was on monday',0,-.02),much=('how much do',0,-.08),last=('when was',0,-.08),ask=('ask everyone',0,-.12),kind=('kindly',0,-.10),bef=('before the',0,-.10)),tail=1.25)
_b=kit._b;c=C;TL=np.tile(B8+.5,(90,80))[:H,:W];VI=(150,104,206);TE=(28,140,150);AM=(214,140,30);REDC=(224,60,70);GR=(24,150,104)
def kf(t,K):return float(np.interp(t,[a for a,_ in K],[b for _,b in K]))
dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
clip8=lambda a:np.clip(a,0,255).astype(np.uint8)
def dust(im,t,n=16,col=(200,190,160),s=1):
    r=np.random.default_rng(s)
    for i in range(n):x,y=(r.uniform(0,W)+t*r.uniform(-8,8))%W,(r.uniform(0,H)-t*r.uniform(3,9))%H;im[int(y),int(x)]=col
# ---------------------------------------------------------------- HUD: his wristband, and the clock since the last drink
def band(v,t,day,t0=-9,x=8,y=22):
    y=int(lp(-40,y,ss(t,t0,t0+.18)));w,h=(96 if len(day)<6 else 112),32
    if y<4:return
    v[y+3:y+h+3,x+3:x+w+3]=(v[y+3:y+h+3,x+3:x+w+3]*.35).astype(np.uint8);v[y-1:y+h+1,x-1:x+w+1]=(22,30,40);v[y:y+h,x:x+w]=(232,240,244);v[y:y+4,x:x+w]=(60,160,178);v[y+h-4:y+h,x:x+w]=(60,160,178)
    for i in range(3):cv2.circle(v,(x+7,y+9+i*7),1,(40,60,70),-1)
    txt(v,(x+(w+12)//2,y+h//2+1),day,VT(32),(22,30,44),'mm')
def clock(v,t,hrs,storm,t0=-9):
    x,y,w,h=112,int(lp(-60,22,ss(t,t0,t0+.18))),150,50
    if y<2:return
    v[y+3:y+h+3,x+3:x+w+3]=(v[y+3:y+h+3,x+3:x+w+3]*.35).astype(np.uint8);v[y-1:y+h+1,x-1:x+w+1]=(150,164,172);v[y:y+h,x:x+w]=(12,18,30);col=(240,84,60) if storm>.66 else (246,176,56) if storm>.3 else (80,206,160);v[y:y+2,x:x+w]=col
    cx,cy=x+17,y+22;cv2.circle(v,(cx,cy),11,(236,232,218),-1);cv2.circle(v,(cx,cy),11,(60,70,90),1);a=hrs/12*2*math.pi;cv2.line(v,(cx,cy),(int(round(cx+6*math.sin(a))),int(round(cy-6*math.cos(a)))),(30,30,46),2);b=(hrs%1)*2*math.pi;cv2.line(v,(cx,cy),(int(round(cx+9*math.sin(b))),int(round(cy-9*math.cos(b)))),(200,50,60),1)
    txt(v,(x+34,y+5),'SINCE LAST DRINK',SK,(170,196,210));txt(v,(x+w-8,y+25),f'{int(hrs)} HOURS',VT(32),(250,244,228),'rm')
    n=12
    for i in range(n):
        a=x+9+i*11;v[y+40:y+46,a:a+8]=(34,44,60)
        if storm*n>i+.2:v[y+40:y+46,a:a+8]=(80,206,160) if i<4 else (246,176,56) if i<8 else (240,84,60)
# ---------------------------------------------------------------- the insects only he sees: small round beetles
def beetle(im,x,y,a,t,s=1.,al=1.,mask=None):
    """a small shiny beetle, about ten pixels"""
    n=19;yy,xx=np.mgrid[0:n,0:n]-n//2;ca,sa=math.cos(a),math.sin(a);u=(xx*ca+yy*sa)/s;w=(-xx*sa+yy*ca)/s;b=(u/5.2)**2+(w/3.9)**2<1;hd=((u-5.4)/2.0)**2+(w/2.3)**2<1;lg=np.zeros((n,n),bool);p=math.sin(t*34)
    for i,o in enumerate((-2.8,.3,3.2)):
        for sd in(-1,1):q=o+p*1.0*sd*(1 if i%2 else -1);lg|=(np.abs(u-q-(w*sd-3)*.25*(i-1))<.62)&(w*sd>3)&(w*sd<5.4)
    q=np.zeros((n,n,3),np.uint8);q[lg]=(40,34,50);q[b]=(36,84,96);q[b&((u*.4-w*.5-yy*.6)>1.2)]=(84,158,160);q[b&(np.abs(w)<.5)]=(20,36,48);q[hd]=(34,40,56);m=(b|hd|lg)&(np.tile(B8+.5,(3,3))[:n,:n]<al);x,y=int(x),int(y)
    if x<11 or y<11 or x>W-12 or y>H-12:return
    r=np.s_[y-n//2:y+n//2+1,x-n//2:x+n//2+1];sh=np.roll(np.roll(m,3,0),2,1)&~m;ok=np.ones((n,n),bool) if mask is None else ~mask[r];im[r][sh&ok]=(im[r][sh&ok]*.65).astype(np.uint8);im[r][m&ok]=q[m&ok]
RB=np.random.default_rng(12);BT=[(RB.uniform(40,250),RB.uniform(120,420),RB.uniform(0,6.28),RB.uniform(.8,1.15),RB.uniform(18,44)) for _ in range(13)]
# ---------------------------------------------------------------- close on the sheet
HK=pk('hook');HO=['in0','in1','in2','pin','p1','p2','p3'];GX=np.clip(1-np.hypot(X_-250,Y_-150)/330,0,1)[...,None]
def sheetc(name,night):
    im=HK[name]['im'][20:20+H,15:15+W].astype(np.float32);g=np.floor((GX+TL[...,None]*.07)*14)/14;n=im*(np.array([.40,.48,.76])+g*np.array([.62,.42,.10]));d=im*np.array([.93,.93,.88]);return clip8(n*night+d*(1-night))
_SC={}
def sc(name,night):
    k=(name,round(night*12)/12)
    if k not in _SC:_SC[k]=sheetc(*k)
    return _SC[k].copy()
def hook(t):
    seq=[(-1,'bare'),(.03,'in0'),(.09,'in1'),(.16,'in2'),(.23,'pin'),(.30,'p1'),(.37,'p2'),(.46,'p3'),(1.02,'p2'),(1.10,'p1'),(1.22,'p2'),(1.32,'p3')];n=[b for a,b in seq if t>=a][-1];im=sc(n,1.);mk=HK[n]['m'];mk=None if mk is None else mk[20:20+H,15:15+W];q=ss(t,.16,.60);pc=(178,275)
    for x,y,a,s,sp in BT:
        d=math.atan2(y-pc[1],x-pc[0]);r=52*q*(1.2-.0025*math.hypot(x-pc[0],y-pc[1]))+sp*max(0,t-.2)*.8;w=.5*math.sin(t*7+a);beetle(im,x+r*math.cos(d+w*.3),y+r*math.sin(d+w*.3),lp(a,d+w,ss(t,.1,.25)) if abs(a-d)<9 else d,t,s,1.,mk)
    return im
# ---------------------------------------------------------------- the ward
PK=pk('pick');LO=pk('lost');WT=pk('watch');MO=pk('mon');AS=pk('ask')
SKN=hx('060a20 0a1230 101c46 182a60 24407e');SKD=hx('7ab4d8 90c4e2 a8d4ea c0e2f2 d8eef8 ecf8fc')
def ward(o,t,day=0.,lamp=1.,txt_=None):
    im=o['n']*np.float32(1.02*(1-day)+.10*day)+o['l']*np.float32((1.02+.03*math.sin(t*5))*(1-day)*lamp)+o['d']*np.float32(.10*(1-day)+1.14*day);k=o['sky'];g=(TL*.9+(1-Y_/300.)*0+Y_/70.)
    s=(SKN[np.clip(g,0,4).astype(int)]*(1-day)+SKD[np.clip(g*1.1,0,5).astype(int)]*day);im[k]=s[k];im=clip8(im)
    if day<.4:
        r=np.random.default_rng(6);ys,xs=np.nonzero(k)
        for i in range(16 if len(ys) else 0):
            j=r.integers(len(ys))
            if math.sin(t*r.uniform(1,3)+i)>-.3:im[ys[j],xs[j]]=(226,234,255)
    if txt_:
        q=np.array(o['board']);w,h=120,96;b=np.full((h,w,3),(238,242,244),np.uint8);b[:16]=(200,74,74)
        for i in(24,96):cv2.circle(b,(i,8),3,(240,240,240),-1)
        L=txt_.split()
        if len(L)==2:txt(b,(w//2,36),L[0],VT(32),(40,50,70),'mm');txt(b,(w//2,70),L[1],VT(48),(196,46,56),'mm')
        else:txt(b,(w//2,56),L[0],VT(48),(196,46,56),'mm')
        A=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),np.float32(q));a=cv2.warpPerspective(b,A,(W,H),flags=1);m=cv2.warpPerspective(np.ones((h,w),np.uint8),A,(W,H),flags=0)>0;m&=(np.abs(o['bz'])<1) if 'bz' in o else True;cc=(np.array([.62,.66,.86])*(1-day)+np.array([.97,.97,.94])*day);im[m]=clip8(a*cc)[m]
    dust(im,t,12);return im
def mend(o,box,test,g=1):
    """close small mesh gaps in the clothes: skin at the gown seam, hijab and trouser specks in the tunic"""
    x0,y0,x1,y1=box;d=o['d'].astype(int);m=np.zeros((H,W),bool);m[y0:y1,x0:x1]=test(d[...,0],d[...,1],d[...,2])[y0:y1,x0:x1]
    if m.any():
        m=dil(m,2*g+1).astype(np.uint8)
        for k in 'nld':o[k]=cv2.inpaint(o[k],m,3,cv2.INPAINT_TELEA)
_skin=lambda r,g,b:r>b+4
for o in PK['w']:mend(o,(70,214,97,243),_skin)
for o in PK['m']:mend(o,(68,228,106,268),_skin)
for o in WT:
    mend(o,(42,214,62,242),lambda r,g,b:(g>r*.82)&(g>70));mend(o,(46,318,64,356),lambda r,g,b:b>r*1.45)
for L in(PK['w'],PK['m'],LO,WT,MO,AS):
    for o in L:o['n']=o['n'].astype(np.float32);o['l']=o['l'].astype(np.float32);o['d']=o['d'].astype(np.float32)
SHEETPT=[(150+22*math.cos(i*2.4)*math.sqrt(i+1),330+15*math.sin(i*2.4)*math.sqrt(i+1),i*1.7) for i in range(12)]
def pickf(t,k='m',rate=1.05):
    p=(t*rate)%1;i=[0,1,2,3,3,2,1,0][int(p*8)];return PK[k][i]
def bugs(im,o,t,al=1.,s=.95):
    sm=o['sheet']&(Y_>262)
    for i,(x,y,a) in enumerate(SHEETPT):
        x+=9*math.sin(t*1.3+i*2);y+=6*math.cos(t*1.7+i);d=math.atan2(-6*1.7*math.sin(t*1.7+i),9*1.3*math.cos(t*1.3+i*2));xi,yi=int(cl(x,0,W-1)),int(cl(y,0,H-1))
        if sm[yi,xi]:beetle(im,x,y,d,t,s,cl(al*3-i*.16) if al<1 else 1.,o['man'])
# ---------------------------------------------------------------- his face
MB=FC_.Man('head');FW=(MB.w-W)//2
FBN=bgd('04100e 081c18 0e2c26 164038 20584c 307264',8,(230,120,110));FBD=bgd('244a3c 326450 46806a 62a088 88bca6 b0d6c4',8,(70,110,150))
def facep(night,**k):
    a=MB.draw(**k)[:H,FW:FW+W];m=MB.m[:H,FW:FW+W];im=(FBN if night else FBD).copy();im[dil(m)&~m]=(8,12,18);g=np.floor((np.clip((X_-40)/230,0,1)[...,None]+TL[...,None]*.08)*12)/12
    q=clip8(a*((np.array([.44,.50,.74])+g*np.array([.62,.36,.02])) if night else np.array([1.02,.99,.93])));im[m]=q[m];return im,m
RS=np.random.default_rng(5);SW=[(RS.uniform(84,216),RS.uniform(170,330),RS.uniform(0,1),RS.uniform(.25,.6)) for _ in range(26)]
def sweat(im,m,t,n=26,x0=0):
    n=int(n*.75)
    for x,y,p,sp in SW[:n]:
        q=(t*sp+p)%1;y=y+46*q**2;x=x+1.5*math.sin(y*.2)
        if x<x0 or not m[int(y),int(x)] or q>.94:continue
        x,y=int(x),int(y)
        if abs(abs(x-150)-47)<27 and 226<y<264:continue
        L=int(3+16*q);cv2.line(im,(x,y-L),(x,y),clip_t(im[y,x],34),2);cv2.ellipse(im,(x,y),(3,4),0,0,360,(70,104,140),-1);cv2.ellipse(im,(x,y),(2,3),0,0,360,(166,208,228),-1);cv2.line(im,(x,y-5),(x,y-3),(120,164,190),1);im[y-2:y,x-1]=(255,255,255)
clip_t=lambda p,d:tuple(int(min(255,int(v)+d)) for v in p)
CHB=clip8(CH.astype(float)*np.array([.60,.92,.95]))
def bigheart(t,t0):
    im=CHB.copy();p=((t-t0)*2.35+.90)%1;a,m=HB[int(p*24)%24];hput(im,a,m,0,0);return im
# ---------------------------------------------------------------- tape
def tape(v,t,k):
    r=np.random.default_rng(int(t*15));o=v.copy();y=int((t*330)%(VH+90))-45
    for q,h,d in((y,34,9),((y+190)%VH,16,-6)):
        a,b=max(0,q),min(VH,q+h)
        if b>a:o[a:b]=np.roll(v[a:b],d,1);z=r.random((b-a,VW))<.10*k;o[a:b][z]=(210,214,220)
    o[::4]=(o[::4]*(1-.22*k)).astype(np.uint8);return o
def rewmark(v,t):
    x,y=VW-58,44
    for i in(0,1):p=np.array([(x+i*22,y),(x+i*22+18,y-11),(x+i*22+18,y+11)]);cv2.fillPoly(v,[p+2],(10,10,16));cv2.fillPoly(v,[p],(250,244,228))
# ---------------------------------------------------------------- hip
HP_=pk('hip');HBG=bgd('030810 050e1a 081626 0c2034 122c44 1a3a56',4,(170,250,130))
def hipim(t,k):
    im=HBG.copy();im[HP_['m']]=clip8(HP_['im'][HP_['m']]*.92);m=HP_['mm']&(TL<k);dy=int(round(-26*(1-k)));q=np.roll(HP_['mi'],dy,0);m=np.roll(m,dy,0);im[m]=q[m];x,y=int(HP_['c'][0]),int(HP_['c'][1]);r=int(46+3*math.sin(t*5));cv2.circle(im,(x+6,y+4),r,(255,214,110),1) if k>.95 else None;return im
# ---------------------------------------------------------------- clipboard
PN=pk('pen');HW='ALLERGIES','TEETH','ALCOHOL'
def paper(title,seed):
    v=.80+.030*noise(H,W,9,seed)-.10*np.clip((X_-60)/260,0,1);im=ramp(np.clip(noise(H,W,2,seed+1,15)*.045+.42+.12*(1-X_/W),0,.99),hx('2a1410 46261a 643a26 805034 9c6846 b8845e d2a27c'),.8);p=(slice(62,506),slice(34,270))
    im[72:H,42:280]=(im[72:H,42:280]*.55).astype(np.uint8);im[p]=ramp(np.clip(v,0,.99),hx('b0a89c c8c0b2 dcd6c8 eae6da f4f1e8 fbf9f2'),.8)[p];cv2.rectangle(im,(34,62),(270,506),(50,40,44),1)
    cv2.rectangle(im,(104,40),(200,80),(34,40,54),-1);cv2.rectangle(im,(106,42),(198,76),(140,154,170),-1);im[44:50,108:196]=(214,224,232);cv2.circle(im,(152,58),7,(34,40,54),-1);cv2.circle(im,(152,58),5,(120,82,56),-1);txt(im,(152,104),title,VT(32),(56,66,96),'mm');im[120:122,50:256]=(120,132,160);return im
P1=paper('BEFORE SURGERY',3);RY=(172,246,320)
for n_,y in zip(HW,RY):
    txt(P1,(52,y),n_,VT(32),(34,38,56),'lm');cv2.rectangle(P1,(216,y-15),(246,y+15),(70,80,104),2)
    if n_!='ALCOHOL':P1[y+26:y+27,52:246]=(178,176,176)
def tick(im,x,y,k):
    a,b,d=np.array((x-9,y)),np.array((x-2,y+9)),np.array((x+13,y-13))
    if k<=0:return a
    q=min(1,k*2.5);e=a+(b-a)*q;cv2.line(im,tuple(a),tuple(int(v) for v in e),(20,120,96),4)
    if k>.4:q=(k-.4)/.6;e=b+(d-b)*q;cv2.line(im,tuple(b),tuple(int(v) for v in e),(20,120,96),4)
    return e
SCR=np.array([(54+i*3.0,372+8*math.sin(i*1.05)*(.5+.5*math.sin(i*.37+1))-3*math.sin(i*.4)) for i in range(60)])
def pen(im,x,y,al=1.):
    h,w=PN['m'].shape;A=cv2.getRotationMatrix2D(PN['tip'],38,.92);A[0,2]+=x-PN['tip'][0];A[1,2]+=y-PN['tip'][1];a=cv2.warpAffine(PN['im'],A,(W,H),flags=0);m=cv2.warpAffine(PN['m'].astype(np.uint8),A,(W,H),flags=0)>0;s=np.zeros_like(m);s[14:,:-10]=m[:-14,10:];s&=~m;im[s]=(im[s]*.6).astype(np.uint8);im[m]=a[m]
def board(t,k1,k2,fill,glow,px,py):
    im=P1.copy();y=RY[2]
    if glow>0:g=np.exp(-((X_-150)/110)**2-((Y_-348)/40)**2)*glow*(.8+.2*math.sin(t*5));k=(TL<g*1.1)&(im.sum(-1)>560);im[k]=(255,222,110)
    im[384:387,52:246]=(196,60,60) if glow>0 else (120,120,140);e=np.array((px,py),float)
    if 0<k1<1 or k1>=1:q=tick(im,231,RY[0],k1);e=q if k1<1 else e
    if k2>0:q=tick(im,231,RY[1],k2);e=q if k2<1 else e
    if fill>0:
        n=max(2,int(60*min(1,fill/.75)));cv2.polylines(im,[np.round(SCR[:n]).astype(np.int32)],False,(34,54,140),2);e=SCR[n-1]
        if fill>.8:q=tick(im,231,RY[2],(fill-.8)/.2);e=q if fill<1 else e
    pen(im,int(e[0]),int(e[1]));return im
P2=paper('DAY 1 NOTES',5)
for y in range(156,480,36):P2[y+18:y+19,50:256]=(170,180,204)
AXP=[]        # ANXIOUS in single pen strokes
for i,ch in enumerate(dict(A=[[(0,2),(1,0),(2,2)],[(.45,1.2),(1.55,1.2)]],N=[[(0,2),(0,0),(2,2),(2,0)]],X=[[(0,0),(2,2)],[(2,0),(0,2)]],I=[[(1,0),(1,2)]],O=[[(1,0),(.2,.5),(.2,1.5),(1,2),(1.8,1.5),(1.8,.5),(1,0)]],U=[[(0,0),(.1,1.6),(1,2),(1.9,1.6),(2,0)]],S=[[(1.9,.3),(1,0),(.2,.5),(1.7,1.4),(1,2),(.1,1.7)]])[q] for q in 'ANXIOUS'):
    for s in ch:AXP.append(np.array([(58+i*27+x*9.5+2.4*(1-y),226+y*17+1.5*math.sin(i*2)) for x,y in s]))
def notes(t,k,ring):
    im=P2.copy()
    for j,(y,w) in enumerate(((172,170),(330,120),(366,176),(402,90))):p=np.array([(56+i*4,y+3.4*math.sin(i*1.7+j)*(1 if (i+j*3)%9 else .1)) for i in range(w//4)]);cv2.polylines(im,[np.round(p).astype(np.int32)],False,(120,130,168),1)
    n=len(AXP);e=(70,240)
    for i,s in enumerate(AXP):
        q=cl(k*n-i)
        if q<=0:break
        L=np.r_[0,np.cumsum(np.hypot(*np.diff(s,axis=0).T))];z=np.linspace(0,L[-1]*q,14);p=np.stack([np.interp(z,L,s[:,0]),np.interp(z,L,s[:,1])],1);cv2.polylines(im,[np.round(p).astype(np.int32)],False,(34,48,130),4);e=p[-1]
    if ring>0:cv2.ellipse(im,(151,244),(110,40),-3,-100,-100+int(370*ring),(214,40,54),4);a=math.radians(-100+370*ring);e=(151+110*math.cos(a),244+40*math.sin(a))
    pen(im,int(e[0]+(60 if k>=1 and ring<=0 else 0)),int(e[1]+(40 if k>=1 and ring<=0 else 0)));return im
# ---------------------------------------------------------------- his head, then the brain
HD=pk('head');GHP=hx('0a1420 10283a 184258 226078 348298 58a4b4 88c6cc c4e6e4');EVE=ramp(np.clip(1-Y_/420+.05*noise(H,W,20,3),0,.99),hx('f8a860 e4785a b8506a 7c3a72 4a2c6a 281e50 161238'),.9)
def headim(t,k,n):
    im=EVE.copy();a=2*math.pi*(n%1);cv2.circle(im,(int(70+26*math.sin(a)),int(90+300*(n%1)*.5)),22,(255,226,150),-1);m=HD['m'];im[dil(m)&~m]=(12,8,24);im[m]=clip8(HD['im'][m]*np.array([1.,.84,.86]));z=m&(TL<k);g=ramp(np.clip(HD['v']*.85,0,.99),GHP,.9);im[z]=g[z];b=HD['bm'];q=dil(b)&(TL<k);im[q]=(14,8,24);q=b&(TL<k);im[q]=HD['bi'][q];return im
# ---------------------------------------------------------------- the door
DR=pk('door');AN=np.array(DR['an'],float);DL=[{k:(o[k].astype(np.float32) if k in 'cs' else o[k]) for k in o} for o in DR['d']];LN=[l for l in DR['lines'] if len(l)>2]
SPK=np.random.default_rng(9)
def arm(im,z,L,w,dx=0,dy=0,al=1.,alpha=1.,bias=0.,front=False):
    dx,dy=int(round(dx)),int(round(dy));A=np.float32([[1,0,dx],[0,1,dy]]);wa=lambda a,b=0:cv2.warpAffine(a,A,(W,H),flags=0,borderValue=b);m=wa(L['m'].astype(np.uint8))>0;zz=wa(L['z'],-99.);k=m&((zz+bias>z)|front)&(TL<al);a=clip8(wa(L['c']).astype(np.float32)*w[0]+wa(L['s']).astype(np.float32)*w[1]);im[k]=a[k] if alpha>=1 else clip8(im[k]*(1-alpha)+a[k]*alpha+8);z[k&(alpha>=1)]=zz[k&(alpha>=1)]
def door(t,ang,storm,amb=None,brain=None,beads=0.,sway=0.):
    """ang degrees open; storm 0..1; amb=(dx,lift,alpha) amber arm and glass; brain=(px it has moved left)"""
    i=int(np.argmin(np.abs(AN-ang)));o=DL[i];pu=.5+.5*math.sin(t*2*math.pi*.9);w=(.98,round((.22+storm*(.86+.14*pu))*24)/24);im=clip8(o['c']*w[0]+o['s']*w[1]);z=o['z'].copy();r=np.random.default_rng(3)
    for j,l in enumerate(LN):                 # impulses run along the arms
        n=1 if storm<.4 else 2
        for q in range(n):
            p=(t*(.5+1.7*storm)*r.uniform(.8,1.3)+r.uniform())%1
            if r.uniform()>.35+storm:continue
            a=p*(len(l)-1);b=int(a);x,y=l[b]+(l[min(b+1,len(l)-1)]-l[b])*(a-b)
            if 2<x<W-3 and 2<y<H-3 and z[int(y),int(x)]<-.6:x,y=int(x),int(y);cv2.circle(im,(x,y),3,(255,170,70),-1);cv2.circle(im,(x,y),1,(255,250,214),-1)
    if brain is not None:
        b=DR['B'][0];rs=brain;arm(im,z,DR['BR'],w,-brain,0,bias=.0);arm(im,z,b,w,-rs+sway+3,0,bias=-.03)
    if amb is not None:
        dx,lf,al=amb;arm(im,z,DR['A'],w,dx+sway,-lf,al,front=True);arm(im,z,DR['Q'],w,dx,-lf,1.,.75,front=True);arm(im,z,DR['G'],w,dx,-lf,1.,.42,front=True)
    if storm>.3 and ang>12:                  # sparks blow through the open door
        n=int(54*storm);k=ss(ang,10,60)
        for q in range(n):
            s=r.uniform(.35,.8);p=(t*s+r.uniform())%1;y0=r.uniform(150,370);x=lp(200,-20,p)*1.;y=y0+(r.uniform(-60,60))*p+7*math.sin(t*6+q)
            if r.uniform()<k and 3<x<W-3 and 3<y<H-3:
                x,y=int(x),int(y);cv2.line(im,(x,y),(min(W-1,x+int(6+8*s)),y-int(2*math.sin(q))),(236,96,60),1);im[y-1:y+1,x-1:x+1]=(255,226,140)
    if beads>0:heap(im,t,beads,ang)
    dust(im,t,16,(170,150,210));return im
fx=np.interp(np.arange(0,89),AN,[f[1][0] for f in DR['free']])
BH=[];
for row in range(9):
    for q in range(8-int(row*.8)):BH.append((-11-q*13-(row%2)*6.5+row*.0,366-row*11.6-q*.6,row*8+q))
def heap(im,t,k,ang):
    n=len(BH);x0=fx[int(cl(ang,0,88))]-2
    for i,(dx,y,_) in enumerate(BH):
        p=cl(k*(n+14)/14-i/14)
        if p<=0:continue
        ex,ey=x0+dx,y;sx,sy=-14.-(i%5)*8,70+(i*37)%90;q=p**1.2;x=lp(sx,ex,q);yy=lp(sy,ey,q**1.8)
        if -8<x<W:_b(im,x,yy,6.6,hx('06343a 0c5a5e 168684 32b2a6 74dcc8 d6fff0'),(4,24,32))
# ---------------------------------------------------------------- trembling hands, tray, lens
HN=pk('hands');VL=pk('vial')
def tremble(t,x0,A_=1.,night=.45):
    im=sc('bare',night);k=t*2*math.pi*7.5
    for s in(1,-1):
        a,m=(HN['im'],HN['m']) if s>0 else (HN['im'][:,::-1],HN['m'][:,::-1]);j=A_*1.5*math.sin(k+(.4 if s>0 else 0));x,y=(77,304) if s>0 else (223,304);x+=j*.6;y+=x0+A_*1.7*math.sin(k*1.02+s);sh=np.zeros((H,W),bool);A=cv2.getRotationMatrix2D((95,430),-3*s+A_*math.sin(k+s),.72);A[0,2]+=x-95;A[1,2]+=y-215;mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;aa=cv2.warpAffine(a,A,(W,H),flags=0);sh[14:,:-12]=mm[:-14,12:];sh&=~mm;im[sh]=(im[sh]*.6).astype(np.uint8);im[mm]=clip8(aa*np.array([.94,.90,.96]))[mm]
        if A_>0:
            for q in(0,1):       # little motion marks beside the fingers
                u=x+s*(-62-6*q);cv2.ellipse(im,(int(u),int(y-86)),(5,16+5*q),0,100 if s>0 else -80,260 if s>0 else 80,(240,120,80),1)
    return im
def vials(t,ka,kb):
    im=clip8(VL['bg']*.92);r=[]
    for n,k,s in(('a',ka,'B1'),('b',kb,'')):
        a,m=VL[n];x,y=VL[n+'c'];dy=int(-150*(1-k));dy=dy if k<1 else 0;al=1. if k>0 else 0
        if n=='b' and k<=0:al=.0
        if al:
            mm=np.zeros_like(m);aa=np.roll(a,dy,0);mm[:H+dy if dy<0 else H]=m[-dy:] if dy<0 else m;sh=np.zeros_like(mm);sh[4:,18:]=mm[:-4,:-18];sh&=~mm;im[sh&(Y_>300)]=(im[sh&(Y_>300)]*.6).astype(np.uint8);im[mm]=aa[mm];r.append((n,x,y+dy))
    return im,r
LG=asset('lungs')
BG2=bgd('06141c 0a222c 10343e 184a54 24646c 34807f',6,(150,240,130))
ROD=[(RS.uniform(0,6.28),RS.uniform(8,62),RS.uniform(0,6.28),RS.uniform(.3,1)) for _ in range(20)]
def lensim(t,x,y,R=62):
    im=BG2.copy();put(im,LG['im'],LG['m'],150,250,1.0);d=np.hypot(X_-x,Y_-y);k=d<R;v=.42+.16*noise(H,W,7,4)-.25*(d/R)**3;g=ramp(np.clip(v,0,.99),hx('2a0c1c 4c1830 702a44 963f58 ba5f70 da8a90'),.9);im[k]=g[k]
    for a,r,an,s in ROD:
        cx,cy=x+r*math.cos(a+t*.5*s),y+r*math.sin(a+t*.5*s);an+=t*s
        if r<R-9:p0,p1=(int(cx-6*math.cos(an)),int(cy-6*math.sin(an))),(int(cx+6*math.cos(an)),int(cy+6*math.sin(an)));cv2.line(im,p0,p1,(20,40,14),8);cv2.line(im,p0,p1,(110,186,64),5);cv2.line(im,(p0[0]-1,p0[1]-1),(p1[0]-1,p1[1]-1),(200,240,140),1)
    q=np.array([x,y]);u=np.array([.70,.71]);a=tuple(np.round(q+u*(R+2)).astype(int));b=tuple(np.round(q+u*(R+74)).astype(int));cv2.line(im,a,b,(16,16,26),19);cv2.line(im,a,b,(150,86,50),13);cv2.line(im,(a[0]-3,a[1]-1),(b[0]-3,b[1]-1),(214,146,96),2);cv2.circle(im,(int(x),int(y)),R+2,(16,16,26),9);cv2.circle(im,(int(x),int(y)),R+2,(206,214,224),5);cv2.ellipse(im,(int(x),int(y)),(R-9,R-9),0,195,250,(255,240,240),2);return im
# ================================================================ film
NL=round(DUR-.45,3)
def frame(t):
    t=float(t);v=None
    if t<c['so']:
        im=hook(t);v,p=view(im,*keys(t,[(0,(150,262,1.12)),(.5,(150,262,1.20)),(c['so'],(160,268,1.36))]));band(v,t,'DAY 3');LB(v,t,.12,c['so']-.04,'THE OPERATION','WENT PERFECTLY',None,TE)
    elif t<c['pull']:
        o=pickf(t,'w');im=ward(o,t,0,1,'DAY 3');v,p=view(im,*keys(t,[(c['so'],(110,200,1.34)),(c['pull'],(140,250,1.13))]));LB(v,t,c['so']+.04,c['pull']-.04,'SO WHY,','ON DAY THREE...',None,REDC)
    elif t<c['sixty']:
        g=1. if t<c['gone'] else 1-ss(t,c['gone'],c['gone']+.45);o=pickf(t,'m') if t<c['gone']+.2 else PK['m'][3 if t<c['gone']+.35 else 1];im=ward(o,t);bugs(im,o,t,g) if g>0 else None;v,p=view(im,*keys(t,[(c['pull'],(150,250,1.14)),(c['none'],(152,268,1.22)),(c['sixty'],(152,276,1.28))]));band(v,t,'DAY 3');LB(v,t,c['pull']+.02,c['none']-.04,'IS HE PULLING','INSECTS OFF?',None,REDC);LB(v,t,c['none'],c['sixty']-.04,'THERE ARE','NO INSECTS',None,TE)
    elif t<c['heart']:
        bl=7.05<t<7.15;im,m=facep(1,open=(.08,.08) if bl else (1.02,1.02),gaze=(3.0*math.sin(t*2.6),-1.5),worry=.9,mouth=.22+.10*math.sin(t*5));sweat(im,m,t,int(kf(t,[(c['sixty'],8),(c['soak'],26)])));v,p=view(im,*keys(t,[(c['sixty'],(150,296,1.12)),(c['heart'],(150,300,1.26))]));band(v,t,'DAY 3');LB(v,t,c['sixty']+.02,c['soak']-.04,"HE'S SIXTY",'',None,TE);LB(v,t,c['soak'],c['heart']-.04,'HE IS SOAKED','IN SWEAT',None,TE)
    elif t<c['lost']:
        a=c['heart'];im=bigheart(t,a);v,p=view(im,150,lp(256,250,ss(t,a,c['lost'])),lp(1.14,1.30,ss(t,a,c['lost'])));band(v,t,'DAY 3');LB(v,t,a+.02,c['lost']-.04,'HIS HEART','IS RACING',None,REDC)
    elif t<c['psy']:
        a=c['lost'];o=LO[0 if t<a+.55 else 1 if t<a+1.0 else 2];im=ward(o,t);k=ss(t,a,a+.5);xs=(X_+k*5*np.sin(Y_/38+t*2.4)).astype(np.float32);ys=(Y_+k*3*np.sin(X_/46+t*2.0)).astype(np.float32);q=cv2.remap(im,xs,ys,0,borderMode=cv2.BORDER_REPLICATE);z=np.roll(q,int(9*k),1);kk=TL<.34*k;q[kk]=z[kk];v,p=view(q,*keys(t,[(a,(150,236,1.14)),(c['psy'],(146,214,1.44))]));band(v,t,'DAY 3');LB(v,t,a+.02,c['psy']-.04,"HE DOESN'T KNOW",'WHERE HE IS',None,VI)
    elif t<c['joke']:
        a=c['psy'];im,m=facep(1,open=(.92,.92),gaze=(-2,-2.5),worry=1.,mouth=.12);sweat(im,m,t);v,p=view(im,*keys(t,[(a,(150,236,1.22)),(c['joke'],(150,232,1.28))]));band(v,t,'DAY 3');LB(v,t,a+.02,c['joke']-.03,'SOMEBODY SAYS','',None,VI) if t<c['word'] else None
        if t>c['word']-.1:bx=card(v,t-c['word']+.1,"HE'S",'PSYCHOTIC',312);cross(v,t-c['but']+.26,*bx)
    elif t<c['what']:
        a=c['joke'];sw=a+.72
        if t<sw:im,m=facep(0,open=(.62,.62),smile=1.,mouth=.35+.45*abs(math.sin(t*13)),gaze=(1.5,-1),brow=(.35,.35));v,p=view(im,*keys(t,[(a,(150,312,1.18)),(sw,(150,316,1.26))]));band(v,t,'MONDAY')
        o=MO[[1,2,1,0][int((t-a)*4.6)%4]];
        if t>=sw:im=ward(o,t,1.,0);v,p=view(im,*keys(t,[(sw,(108,262,1.26)),(c['what'],(150,262,1.12))]));band(v,t,'MONDAY')
        for i,(x,y) in enumerate(((196,96),(214,128),(178,150)) if t>=sw else ((206,112),(226,142))):
            k=t-(sw+.12+i*.16 if t>=sw else a+.18+i*.18)
            if k>0:txt(v,(x,int(y-10*min(1,k*3)+1.5*math.sin(t*9+i))),'HA!',VT(32),(255,226,120),'mm',(30,24,34));LB(v,t,a+.02,c['what']-.04,'HE WAS MAKING','JOKES ON MONDAY',None,GR)
    elif t<c['rew']:
        a=c['what'];A,_=facep(0,open=(.80,.80),smile=1.,mouth=.35);B_,m=facep(1,open=(1.02,1.02),gaze=(0,-1.5),worry=1.,mouth=.12);sweat(B_,m,t,26,152);im=A;im[:,150:]=B_[:,150:];im[:,149:151]=(250,244,228);v,p=view(im,*keys(t,[(a,(150,256,1.14)),(c['rew'],(150,244,1.26))]));band(v,t,'MON',x=8);band(v,t,'DAY 3',x=166);LB(v,t,a+.02,c['rew']-.04,'SO WHAT','CHANGED?',None,AM)
    elif t<c['hip']:
        a,b=c['rew'],c['hip'];k=(t-a)/(b-a);o=PK['w'][int((1-k)*13)%4];o=PK['w'][[0,1,2,3,2,1][int((1-k)*12)%6]];im=ward(o,t,ss(k,.1,.95),1-k,('DAY 3','DAY 2','DAY 1','MON')[min(3,int(k*4))]);v,p=view(im,*keys(t,[(a,(140,250,1.16)),(b,(120,220,1.30))]));v=tape(v,t,1.);band(v,t,('DAY 3','DAY 2','DAY 1','MONDAY')[min(3,int(k*4))]);rewmark(v,t);LB(v,t,a+.02,b-.03,'REWIND','',None,REDC)
    elif t<c['allg']:
        a=c['hip'];im=hipim(t,ss(t,a+.10,a+.45));v,p=view(im,*keys(t,[(a,(160,236,1.12)),(c['allg'],(176,236,1.44))]));band(v,t,'MONDAY');LB(v,t,a+.02,c['allg']-.04,'HE CAME IN','FOR A NEW HIP',None,TE)
    elif t<c['ev']:
        a,b,n=c['allg'],c['teeth'],c['nob'];K=[(a,(228,150)),(c['t1'],(222,172)),(c['t1']+.45,(250,190)),(c['t2'],(222,246)),(c['t2']+.45,(246,290)),(n+.35,(222,428)),(c['ev'],(226,424))];px=np.interp(t,[q[0] for q in K],[q[1][0] for q in K]);py=np.interp(t,[q[0] for q in K],[q[1][1] for q in K])+1.5*math.sin(t*5)
        im=board(t,ss(t,c['t1'],c['t1']+.30),ss(t,c['t2'],c['t2']+.30),0,ss(t,n+.1,n+.5),px,py);v,p=view(im,*keys(t,[(a,(150,214,1.16)),(b,(150,222,1.18)),(n,(150,262,1.18)),(n+.5,(150,318,1.30)),(c['ev'],(150,326,1.38))]));LB(v,t,a+.02,b-.04,'ALLERGIES?','ASKED.',None,GR) if t<b else None;LB(v,t,b,n-.05,'TEETH?','ASKED.',None,GR);LB(v,t,n,c['ev']-.04,'NOBODY ASKED HOW','MUCH HE DRINKS',None,REDC,34)
    elif t<c['alc']:
        a=c['ev'];n=1+19*ss(t,a+.05,c['alc']-.25);im=headim(t,ss(t,a+.55,a+1.05),n*.45);x,y=HD['c'];v,p=view(im,*keys(t,[(a,(150,262,1.12)),(a+.6,(150,250,1.25)),(c['alc'],(x,y,3.2))]));LB(v,t,a+.02,c['alc']-.04,'EVERY EVENING,',f'FOR 20 YEARS',None,AM)
    elif t<c['bed']:                            # one arm calms, the other learns to push back
        a,b,s=c['alc'],c['push'],c['stay'];h=t-a-.12;dx=-46*(1-ss(h,0,.22));k=ss(t,b+.05,b+.42);sw=1.1*math.sin(t*9)*k;im=door(t,0 if h>.18 else 9 if h>.08 else 16,kf(t,[(a,.62),(a+.35,.16),(b,.12),(b+.5,.36),(c['bed'],.42)]),(dx,0,1.),-70*(1-k) if k>0 else None,0,sw);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(100,290,1.36)),(b,(112,282,1.20)),(b+.4,(150,276,1.12)),(c['bed'],(146,270,1.16))]),(*shake(h-.2,3),0))]);LB(v,t,a+.02,b-.04,'ALCOHOL CALMS','HIS BRAIN',None,AM,34);LB(v,t,b,s-.03,'HIS BRAIN','PUSHES BACK',None,REDC,34);LB(v,t,s,c['bed']-.04,'TO STAY AWAKE','',None,REDC,34)
    elif t<c['glass']:
        a=c['bed'];im=ward(WT[0],t,1.,0);v,p=view(im,*keys(t,[(a,(150,270,1.12)),(c['glass'],(140,240,1.24))]));band(v,t,'MONDAY');LB(v,t,a+.02,c['glass']-.03,'WE GAVE HIM','A BED',None,TE)
    elif t<c['d1']:                             # the glass goes, the door flies open
        a,n,z=c['glass'],c['now'],c['noth'];lf=300*ss(t,a+.18,n-.02)**1.5;al=1-ss(t,a+.22,a+.62);h=t-n-.02;ang=88*ss(h,0,.46)-6*math.exp(-max(0,h-.46)*7)*math.sin(max(0,h-.46)*26) if h>0 else 4*ss(t,n-.35,n);st=kf(t,[(a,.40),(n-.2,.42),(n+.5,.92),(c['d1'],1.)]);im=door(t,ang,st,(0,lf,al) if t<n else None,34*ss(h,0,.4)+2*math.sin(t*8),0,0)
        v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(104,300,1.32)),(n-.1,(136,262,1.14)),(n+.5,(150,258,1.12)),(z,(150,254,1.14)),(c['d1'],(158,246,1.30))]),(*shake(h-.40,6),0))]);clock(v,t,kf(t,[(a+.3,0),(n,1),(c['d1']-.1,23.9),(c['d1'],24)]),kf(t,[(a,.08),(n,.14),(n+.6,.5),(c['d1'],.62)]),a+.05);LB(v,t,a+.02,n-.04,'AND TOOK AWAY','THE GLASS',None,AM);LB(v,t,n,z-.04,"IT'S STILL",'PUSHING',None,REDC);LB(v,t,z,c['d1']-.04,'NOTHING PUSHES','THE OTHER WAY',None,REDC)
    elif t<c['wrote']:
        a=c['d1'];im=tremble(t,40*(1-ss(t,a,a+.25)));v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['wrote'],(150,234,1.26))]));band(v,t,'DAY 1');clock(v,t,24,.45);LB(v,t,a+.02,c['shake']-.03,'ON DAY ONE','',None,AM);LB(v,t,c['shake'],c['wrote']-.04,'HIS HANDS','WERE SHAKING',None,AM)
    elif t<c['benzo']:
        a,b,w=c['wrote'],c['anx'],c['warn'];im=notes(t,ss(t,a+.05,b+.42),ss(t,w+.02,w+.42));v,p=view(im,*keys(t,[(a,(150,236,1.12)),(w,(150,250,1.24)),(c['benzo'],(150,248,1.36))]));LB(v,t,a+.02,w-.04,'THEY WROTE','"ANXIOUS"',None,AM);LB(v,t,w,c['benzo']-.04,'THAT WAS','THE WARNING',None,REDC)
    elif t<c['thi']:                            # calm beads push the door shut again
        a,b=c['benzo'],c['bz'];k=ss(t,a+.05,c['thi']-.28);ang=88*(1-ss(t,b-.05,c['thi']-.30));st=kf(t,[(a,1.),(b,.95),(c['thi']-.25,.24)]);im=door(t,ang,st,None,36*(1-ss(t,b-.05,c['thi']-.30))+1.5*math.sin(t*8),.25+.75*k);v,p=view(im,*keys(t,[(a,(150,256,1.13)),(b,(136,268,1.17)),(c['thi'],(134,276,1.32))]));band(v,t,'DAY 3');clock(v,t,72,st*.98);LB(v,t,a+.02,c['thi']-.03,'HE NEEDS A','BENZODIAZEPINE',None,TE)
    elif t<c['watch']:
        a,b=c['thi'],c['sug'];im,r=vials(t,ss(t,a-.06,a+.20),ss(t,b+.20,b+.45));v,p=view(im,*keys(t,[(a,(104,250,1.42)),(b,(140,250,1.18)),(c['watch'],(150,250,1.12))]))
        for n,x,y in r:
            X0,Y0=p(x,y);S_='THIAMINE' if n=='a' else 'SUGAR';txt(v,(X0,Y0),'B1' if n=='a' else 'SUGAR',VT(32),(30,40,64),'mm');X1,Y1=p(x,y-150);cv2.circle(v,(X1,Y1),17,(14,18,28),-1);cv2.circle(v,(X1,Y1),15,(24,150,140) if n=='a' else (90,110,190),-1);txt(v,(X1+1,Y1),'1' if n=='a' else '2',VT(32),(255,250,236),'mm')
        LB(v,t,a+.02,b-.03,'1. THIAMINE','(VITAMIN B1)',None,GR);LB(v,t,b,c['watch']-.04,'BEFORE','ANY SUGAR',None,GR)
    elif t<c['inf']:
        a=c['watch'];o=WT[int((t-a)*1.8)%2];im=ward(o,t,0,1,'DAY 3');v,p=view(im,*keys(t,[(a,(140,250,1.13)),(c['inf'],(120,226,1.34))]));clock(v,t,72,kf(t,[(a,.24),(c['inf'],.16)]));LB(v,t,a+.02,c['inf']-.04,'AND A VERY','CLOSE WATCH',None,TE)
    elif t<c['best']:
        a=c['inf'];u=ss(t,a,a+.8);im=lensim(t,lp(214,112,u),lp(170,248,u));v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['best'],(142,246,1.24))]));band(v,t,'DAY 3');LB(v,t,a+.02,c['best']-.04,'LOOK FOR','INFECTION TOO',None,GR)
    elif t<c['ask']:                            # Monday again: she sits down and asks
        a,m,b,l=c['best'],c['mon'],c['much'],c['last'];d=ss(t,a-.05,a+.3);o=AS[0] if t<b else AS[int((t-b)*7)%2] if t<b+.75 else AS[2 if int(t*4)%2 else 3] if t<l else AS[int((t-l)*7)%2] if t<l+.62 else AS[2];im=ward(o,t,1.,0);v,p=view(im,*keys(t,[(a,(150,226,1.12)),(m,(150,240,1.16)),(b,(186,250,1.42)),(l-.05,(182,250,1.42)),(l+.35,(140,250,1.16)),(c['ask'],(118,246,1.24))]))
        if t<a+.42:v=tape(v,t,1-ss(t,a+.2,a+.42));rewmark(v,t)
        band(v,t,'MONDAY');LB(v,t,a+.02,m-.03,'THE BEST','TREATMENT',None,GR);LB(v,t,m,b-.04,'WAS ON MONDAY','',None,GR);LB(v,t,b,l-.04,'"HOW MUCH','DO YOU DRINK?"',None,VI);LB(v,t,l,c['ask']-.04,'"WHEN WAS','THE LAST ONE?"',None,VI)
    elif t<c['kind']:
        a=c['ask'];im=board(t,1,1,ss(t,a-.05,c['kind']-.06),1-ss(t,c['kind']-.3,c['kind']-.05),84,372);v,p=view(im,*keys(t,[(a,(150,316,1.36)),(c['kind'],(150,300,1.22))]));LB(v,t,a+.02,c['kind']-.03,'ASK EVERYONE','',None,GR,384)
    elif t<c['bef']:
        a=c['kind'];o=AS[3 if t<a+.28 else 0];im=ward(o,t,1.,0);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['bef'],(146,250,1.20))]));band(v,t,'MONDAY');LB(v,t,a+.02,c['bef']-.03,'KINDLY','',None,GR)
    else:                                       # the sheet lies still
        a=c['bef'];n=ss(t,NL-.35,DUR-.02);im=tremble(t,330*ss(t,NL-.42,NL+.05)**1.4,0.,n) if t<NL+.06 else sc('bare',n);v,p=view(im,*keys(t,[(a,(150,262,1.20)),(DUR,(150,262,1.12))]));xx=X_[:VH,:VW]
        g=((xx*.8+Y_[:VH,:VW]*.5+t*26)%230)<70;k=g&(TL[:VH,:VW]<.45);v[k]=clip8(v[k]*(1+.10*(1-n)));band(v,t,'MONDAY') if t<NL else band(v,t,'DAY 3');LB(v,t,a+.02,NL-.02,'BEFORE','THE OPERATION',None,GR)
    return cuts(v,t,C,['so','pull','sixty','heart','lost','psy','joke',C['joke']+.72,'what','rew','hip','allg','ev','alc','bed','glass','d1','wrote','benzo','thi','watch','inf','best','ask','kind','bef'])
if __name__=='__main__':main('blankline',frame,DUR,sys.argv)
