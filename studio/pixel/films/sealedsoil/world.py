import sys;sys.path[:0]=['/home/claude/px']
from kit import *
from art import cells
A_='/home/claude/px/vid/sealedsoil/a/';LD=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
DM=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];OL=(24,10,10);N1=noise(H,W,1.5,31);N2=noise(H,W,6,32);N3=noise(H,W,19,33)
TL,AR,PN,FM,SG,HT=[LD(n) for n in('tool','arm','pinch','farmer','surg','hat')]
def mixc(im,k,c,a):im[k]=np.clip(im[k]*(1-a)+np.array(c)*a,0,255).astype(np.uint8)
def paste(im,d,x,y,sc=1.,rot=0.,sh=(9,12),al=None,tint=None,ol=True,k=.45):
    t=np.zeros_like(im);mm=put(t,d['im'],d['m'],x,y,sc,rot,al,tint)
    if sh:s=np.roll(np.roll(mm,int(sh[1]),0),int(sh[0]),1);s[:max(0,int(sh[1]))]=0;s[:,:max(0,int(sh[0]))]=0;im[s]=(im[s]*(1-k)).astype(np.uint8)
    if ol:im[cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0]=OL
    im[mm]=t[mm];return mm
def tipat(im,d,tx,ty,sc=1.,rot=0.,key='tip',**k):
    h,w=d['m'].shape;r=math.radians(rot);dx,dy=(d[key][0]-w/2)*sc,(d[key][1]-h/2)*sc;return paste(im,d,tx-(dx*math.cos(r)+dy*math.sin(r)),ty-(-dx*math.sin(r)+dy*math.cos(r)),sc,rot,**k)
def poly(im,P,c,w):cv2.polylines(im,[np.round(np.array(P)).astype(np.int32)],False,tuple(int(q) for q in c),w)
def ball(im,x,y,r,p,l=OL):
    n=int(r+4);a,b=int(x)-n,int(y)-n
    if a+2*n<0 or b+2*n<0 or a>=im.shape[1] or b>=im.shape[0]:return
    q=im[max(0,b):b+2*n+1,max(0,a):a+2*n+1]
    if q.shape[0]>1 and q.shape[1]>1:M.blob(q,x-max(0,a),y-max(0,b),r,r,p,l)
def glint(im,x,y,q,R=7,c=(255,255,255)):
    if not 0<q<1:return
    z=int(R*math.sin(math.pi*q));x,y=int(x),int(y)
    if 0<=y<im.shape[0] and 0<=x<im.shape[1]:im[y,max(0,x-z):x+z+1]=c;im[max(0,y-z):y+z+1,x]=c
# ------------------------------------------------------------ table top
def _table():
    pl=np.floor((X_+.06*Y_)/54).astype(int);r=np.random.default_rng(5);of=r.uniform(-.07,.07,20)[np.clip(pl+3,0,19)];ed=((X_+.06*Y_)%54)
    g=np.sin(ed*.9+2.2*np.sin(Y_/70.+pl*2)+N3*1.6+pl)*.10+.05*np.sin(ed*3.1+N2);v=.46+of+g+.05*N1-.10*np.hypot((X_-110)/220,(Y_-180)/330);im=ramp(np.clip(v,0,.99),hx('1e0e08 341a0e 4e2a16 6a3c20 86502c a2683c bc8452 d4a26e'),.9);im[ed<1.6]=(20,8,6);im[(ed>1.6)&(ed<3)]=(176,122,78)
    # linen sheet, laid over the wood
    e0=26+6*np.sin(Y_/37)+3*np.sin(Y_/13);e1=282+5*np.sin(Y_/41+2);k=(X_>e0)&(X_<e1);w=1.6*noise(H,W,50,9);p=(X_*.62+Y_*.35)/23+w*1.7;h=np.sin(p)+.4*np.sin(p*2.3+w*2);gy,gx=np.gradient(h*4+.35*N2);v=.62-.42*gx-.34*gy+.035*np.sin(X_*2.1)*np.sin(Y_*2.1)+.02*N1-.13*np.hypot((X_-110)/200,(Y_-190)/330)
    L=ramp(np.clip(v,0,.99),hx('4a3c2c 6c5a42 8e7a5c ae9a78 c8b692 dccdac ecdfc4 f8f0dc'),.85);s=np.roll(k,9,1)&~k;im[s]=(im[s]*.5).astype(np.uint8);im[k]=L[k]
    for e,q in((e0,1),(e1,-1)):
        d=(X_-e)*q;im[np.abs(d)<1.3]=(60,40,26);z=(np.abs(d-9)<1.1);im[z]=(168,72,44);z=(np.abs(d-13)<.8);im[z]=(168,72,44)
    return im
TABLE=_table();paste(TABLE,HT,24,86,1.,10,(10,14))
# ------------------------------------------------------------ the arm and its wound
AR=AR['arm'];AY=-20;CXW,CYW=AR['c'][0],AR['c'][1]+AY
UP=np.array([AR['up'][0]-AR['c'][0],AR['up'][1]-AR['c'][1]]);UP=UP/np.linalg.norm(UP);_a=math.atan2(UP[1],UP[0])+math.radians(13);AX=(math.cos(_a),math.sin(_a))
WL,WW=66.,29.
_U=((X_-CXW)*AX[0]+(Y_-CYW)*AX[1])/WL;_V=(X_-CXW)*(-AX[1])+(Y_-CYW)*AX[0]
AIM=np.zeros((H,W,3),np.uint8);AMK=np.zeros((H,W),bool);_z=AR['im'][-AY:-AY+H];AIM[:_z.shape[0]]=_z;AMK[:_z.shape[0]]=AR['m'][-AY:-AY+H];ASL=np.zeros((H,W),bool);ASL[:_z.shape[0]]=AR['pid'][-AY:-AY+H]==1
ALM=(AIM@np.array([.3,.59,.11]))/255.
def _wtex():
    c=lambda pal,sd,sx=9,sy=8,ln=(120,64,20):cells(H,W,sx,sy,hx(pal),ln,sd,rot=.4)[0]
    fat=c('8a5614 b47c24 d8a43c eec260 fadc8c fff2c4',3);pfat=c('8a3a2c b45c44 d8846a eea48c fac8b0 ffe6d6',3,ln=(120,44,40))
    s=np.sin(_V*1.0+2.0*np.sin(_U*7)+N2*.8);mus=ramp(np.clip(.52+.24*s+.06*N1,0,.99),hx('4a0e14 701a20 94282c b43c3c cc5650 e27a6c f4a28e'),.8);g=noise(H,W,2.2,41);pk=ramp(np.clip(.56+.15*g+.05*N1,0,.99),hx('8c2c34 b0444a cc5e60 e27c7a f09a92 fabcb0 ffe0d4'),.8)
    dead=cells(H,W,10,6,hx('3c3a38 56544e 706e64 8c897c a8a596 c4c1b2'),(38,34,34),8,rot=.7)[0];return fat,pfat,mus,pk,dead
WF,WPF,WM_,WPK,WD=_wtex()
_rg=np.random.default_rng(12)
def _soil():
    o=[]
    for i in range(150):
        u=_rg.uniform(-.93,.93);q=_rg.uniform(-.80,.88);o.append((u,q,_rg.uniform(1.6,5.6),i,_rg.random()))
    for i in range(34):u=_rg.uniform(-1.15,1.15);q=_rg.choice([-1,1])*_rg.uniform(1.1,1.55);o.append((u,q,_rg.uniform(1.,2.2),200+i,_rg.random()*.6))
    return o
SOIL=_soil();LEFT=[(.66,.18,3.8,301,2),(.74,-.10,3.0,302,2),(.58,.42,2.8,303,2),(.80,.10,2.2,304,2)]
SP=hx('1e1008 34200e 503416 704c22 926832 b88a4c')
def grain(im,x,y,s,seed=0,line=(16,8,4)):
    x,y=int(round(x)),int(round(y));r=np.random.default_rng(seed);n=6;a=np.sort(r.uniform(0,6.28,n));q=np.stack([x+s*np.cos(a),y+s*.85*np.sin(a)],1).round().astype(np.int32)
    if s<1.7:
        if 0<=x<im.shape[1]-2 and 0<=y<im.shape[0]-2:im[y:y+2,x:x+2]=SP[2+seed%3]
        return
    cv2.fillPoly(im,[q],tuple(map(int,SP[1+seed%3])));cv2.polylines(im,[q],True,line,1)
    if 1<x<im.shape[1]-2 and 1<y<im.shape[0]-2:im[y-1,x-1]=SP[5];im[y-1,x]=SP[4]
_hw=lambda u:np.clip(1-u*u,0,1)**.62*(1+.07*np.sin(u*9+1)+.05*np.sin(u*17))
HWU=_hw(_U)
def w2s(u,q,o=1.):
    hw=float(_hw(np.array(u)))*WW*o;v=q*hw if abs(q)<=1 else math.copysign(hw+(abs(q)-1)*WW,q);return CXW+u*WL*AX[0]-v*AX[1],CYW+u*WL*AX[1]+v*AX[0]
def wound(im,o=1.,dirt=0.,left=True,pink=0.,dead=True,shake_=None):
    """o open 1 .. 0 shut line ; dirt 0..1 how much soil is there ; pink 0..1 healed-ready bed"""
    hw=np.maximum(HWU*WW*o,(np.abs(_U)<.97)*(.8 if o<.99 else 0));ins=(np.abs(_U)<1)&(np.abs(_V)<hw);q=np.where(ins,_V/np.maximum(hw,.01),2.)
    ring=(np.abs(_U)<1.06)&(np.abs(_V)<hw+3.4)&~ins;mixc(im,ring&(DM<.75),(214,96,80) if pink<.5 else (226,120,100),.42)
    if o<.06:
        im[ins]=(120,34,34);return
    aq=np.abs(q)+.05*N2*.6;f=ins&(aq>.46);fl=ins&(aq<=.46);d=ins&(aq>.85)
    P=DM<pink;F=np.where(P[...,None],WPF,WF);B=np.where(P[...,None],WPK,WM_);im[f]=F[f];im[fl]=B[fl];im[d]=np.where(((DM+q*.4)>.55)[...,None],np.array([246,190,170]),np.array([226,146,128]))[d].astype(np.uint8)
    if dead and pink<.5:k=ins&(q<-.40)&(aq<.86)&(_U>.02)&(_U<.80);im[k]=WD[k]
    sh=ins&(q<-.30)&(DM<.62);im[sh]=(im[sh]*.62).astype(np.uint8);sh=fl&(q<.05);im[sh]=(im[sh]*.70).astype(np.uint8);hi=ins&(q>.55)&(q<.62);im[hi]=np.clip(im[hi]*1.18+16,0,255).astype(np.uint8)
    e=ins&(np.abs(aq-.46)<.035);im[e]=(96,34,24);e=(np.abs(np.abs(_V)-hw)<1.1)&(np.abs(_U)<1);im[e]=(92,34,24)
    for u,qq,s,i,th in SOIL:
        if th<dirt:
            if abs(qq)>1 and o<.5:continue
            x,y=w2s(u,qq,o)
            if shake_:y-=shake_*abs(math.sin(i*7.))*7;x+=shake_*math.sin(i*3.)*4
            grain(im,x,y,s,i)
    if left and pink<.5 and o>.2:
        for u,qq,s,i,_ in LEFT:x,y=w2s(u,qq,o);grain(im,x,y,s,i)
NST=6
def stitches(im,k,c=(26,34,66)):
    """k 0..1 : how many stitches are in"""
    for i in range(NST):
        z=cl(k*NST-i)
        if z<=0:break
        u=lp(-.80,.80,i/(NST-1));a=w2s(u-.03,-1.36,0) ;b=w2s(u+.03,1.36,0);b=(lp(a[0],b[0],z),lp(a[1],b[1],z));poly(im,[(a[0]+1,a[1]+2),(b[0]+1,b[1]+2)],(110,54,34),2);poly(im,[a,b],(8,10,24),4);poly(im,[a,b],(70,92,160),2)
        if z>=1:
            x,y=int(a[0]),int(a[1]);cv2.circle(im,(x,y),3,(8,10,24),-1);im[y-1:y+1,x-1:x+1]=(120,146,210);poly(im,[(x,y),(x-5,y-4)],(30,40,84),1);poly(im,[(x,y),(x-6,y+2)],(30,40,84),1)
def armon(im,t=0,sh=True):
    if sh:
        for dx,dy,a in((12,16,.42),(5,20,.3)):s=np.roll(np.roll(AMK,dy,0),dx,1)&~AMK;s[:dy]=0;s[:,:dx]=0;im[s]=(im[s]*(1-a)).astype(np.uint8)
    im[AMK]=AIM[AMK]
AX2=np.array([UP[0],UP[1]]);_BU=((X_-CXW)*AX2[0]+(Y_-CYW)*AX2[1]);_BV=(X_-CXW)*(-AX2[1])+(Y_-CYW)*AX2[0]
_ad=cv2.dilate(AMK.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)))>0;_dt=cv2.distanceTransform(_ad.astype(np.uint8),cv2.DIST_L2,5)
def pad_(im,x,y,sc=1.,rot=0.,lift=0.):
    """square gauze pad, folded, woven"""
    h,w=150,86;yy,xx=np.mgrid[0:h,0:w].astype(float);g=noise(h,w,7,3);v=.72+.10*np.sin(xx*1.55)*np.sin(yy*1.55)+.07*g-.10*(xx/w)-.08*(yy/h);a=ramp(np.clip(v,0,.99),hx('7a7464 9c9684 bcb6a2 d6d0bc eae5d4 f7f4e8 ffffff'),.6);a[:3]=a[:,:3]=(255,255,250);a[-4:]=a[:,-4:]=(150,144,128);a[72:74]=(178,172,156);a[74:75]=(255,255,250);m=np.ones((h,w),bool);m[:3,:3]=m[-3:,:3]=m[:3,-3:]=m[-3:,-3:]=False
    return paste(im,dict(im=a,m=m),x,y,sc,rot,(4+22*lift,6+30*lift),k=.4)
PADR=-math.degrees(math.atan2(UP[0],-UP[1]))
def bandage(im,k):
    """k 0..1 rolled from the elbow side upward"""
    if k<=0:return
    L=92;y=-L+2*L*k;z=_ad&(_BU>-L+2*np.sin(_BV/9))&(_BU<y+2*np.sin(_BV/11));u=np.clip(_dt/46.,0,1);tw=(_BU+.42*_BV);fr=(tw/21.)%1
    v=.42+.50*np.sqrt(np.clip(1-((_BV+15)/66.)**2,0,1))-.22*(fr<.10)+.10*(fr>.86)+.045*np.sin(_BU*1.7)*np.sin(_BV*1.7)+.03*N1;a=ramp(np.clip(v,0,.99),hx('54483a 7a6c56 a09074 c0b094 d8caae eadfc8 f7f0e0 ffffff'),.7);s=np.roll(np.roll(z,9,0),5,1)&~z;im[s]=(im[s]*.7).astype(np.uint8);im[cv2.dilate(z.astype(np.uint8),np.ones((3,3)))>0]=(40,26,20);im[z]=a[z];q=z&(fr<.045);im[q]=(120,104,82)
def field(t0=0):return None
# ------------------------------------------------------------ farm
def palm(im,x,y,h,s,t,pal='18200c 2c3a14 465a1e 688030 90a848 c0d074',tr='2a160c 4a2a16 70442a 946442 b88a60',lean=0.,seed=1,dates=1):
    T=hx(tr);G=hx(pal);r=np.random.default_rng(seed);sw=math.sin(t*1.3+seed)*2.2*s;n=int(h/5)
    for i in range(n):
        u=i/n;xx=x+lean*u*u*h*.25;yy=y-h*u;w=int((8-3*u)*s);cv2.rectangle(im,(int(xx-w-1),int(yy-5)),(int(xx+w+1),int(yy+1)),(16,8,6),-1);cv2.rectangle(im,(int(xx-w),int(yy-4)),(int(xx+w),int(yy)),tuple(map(int,T[2])),-1);cv2.rectangle(im,(int(xx-w),int(yy-4)),(int(xx-w*.2),int(yy-2)),tuple(map(int,T[4])),-1);cv2.rectangle(im,(int(xx+w*.4),int(yy-4)),(int(xx+w),int(yy)),tuple(map(int,T[1])),-1)
    cx,cy=x+lean*h*.25,y-h
    A=[(a,L) for a,L in zip(np.linspace(-212,32,13),r.uniform(60,80,13))];r.shuffle(A)
    for j,(a,L) in enumerate(A):
        a=math.radians(a);L=L*s;dr=L*.62*(1-.45*abs(math.sin(a)));P=bez([(cx,cy),(cx+math.cos(a)*L*.55+sw*.4,cy+math.sin(a)*L*.62),(cx+math.cos(a)*L+sw,cy+math.sin(a)*L*.55+dr)],12);D=np.gradient(P,axis=0)
        for w_,c in((3,(10,14,8)),):poly(im,P,c,w_)
        for i in np.arange(1,12):
            d=D[i]/(np.linalg.norm(D[i])+1e-6);l=(15*math.sin(math.pi*min(1,.15+i/12.))+4)*s
            for sd in(-1,1):
                q=(P[i][0]+d[0]*l*.55-d[1]*sd*l*.55,P[i][1]+d[1]*l*.55+abs(d[0])*l*.75*(1 if sd*d[0]>0 else -.12)+2);k=1+((j+i)%2)+(2 if sd*d[0]<0 else 0);poly(im,[P[i],q],G[min(5,k)],1)
        poly(im,P-[0,1],G[4],1)
    if dates:
        for dx in(-9,8):
            for i in range(9):ball(im,cx+dx*s+r.uniform(-5,5)*s,cy+(8+i*2.3)*s,2.4*s+.6,hx('5a2408 9c4a14 d88428 f8c060') if dates==1 else hx('0c1020 1c2038 30344e 4a4e68'))
def _farm(night):
    v=np.clip(Y_/300,0,1);im=ramp(np.clip(v*.95+.03*N3,0,.99),hx('2a7a9c 4a9cb4 7cbec4 aed8cc dce8c8 f6ecc0 fce4a0') if not night else hx('060a1c 0a1230 101e46 1a3060 2a477a 40608e 5a7a9c'),.95)
    if night:
        r=np.random.default_rng(4)
        for _ in range(90):x,y=r.integers(1,W-2),r.integers(1,250);im[y,x]=(200,214,240) if r.random()<.6 else (255,240,200)
    d=Y_-(262+9*np.sin(X_/47)+4*np.sin(X_/17+1));k=d>0;im[k]=ramp(np.clip(.5+.2*np.cos(X_/47)+.08*N1,0,.99),hx('8a5a34 a87444 c4905a dcae78') if not night else hx('10182c 182440 22324e 30425e'),.9)[k]
    # ploughed rows run to the horizon
    k=Y_>300;z=1/np.maximum(Y_-286,1);p=(X_-150)*z*13;rw=np.sin(p*2*np.pi/2.2);cl_=.13*noise(H,W,2.4,7)+.08*N1;v=np.clip(.46+.30*rw+cl_+.10*np.clip((Y_-300)/200,0,1),0,.99);v=v if not night else np.clip(.30+.22*rw+.4*cl_,0,.99);im[k]=ramp(v,hx('2c140a 4a2412 6a381e 8a502c a86c3e c48a54 dcaa74') if not night else hx('060812 0c1020 141a30 1e2842 2c3a58 3e4e6c 54668a'),.9)[k]
    r=np.random.default_rng(8)
    for i in range(150):     # rows of green shoots
        yy=r.uniform(306,500);rowi=r.integers(-6,7);xx=150+(rowi*2.2+.55)/(13/(yy-286));s=(yy-286)/60
        if -10<xx<W+10:
            for a in(-.6,0,.6):poly(im,[(xx,yy),(xx+a*7*s,yy-8*s)],((70,120,40) if i%2 else (110,160,60)) if not night else ((20,44,50) if i%2 else (32,62,66)),max(1,int(1.4*s)))
    im[np.abs(Y_-300)<1.2]=(70,36,18) if not night else (8,10,20);return im
FARM,NIGHT=_farm(0),_farm(1)
for _p in((44,300,150,.95,.2,3),(262,304,186,1.12,-.25,5),(196,296,84,.55,.1,9),(108,296,66,.45,-.1,7)):
    palm(NIGHT,*_p[:4],0,'04060e 08101a 0e1c28 162a38 22404c 38606a','04040a 0a0a14 12141f 1c2030 2a3246',_p[4],_p[5],2)
def farm(t):
    im=FARM.copy();cv2.circle(im,(214,70),25,(255,244,190),-1);k=(np.hypot(X_-214,Y_-70)<46+3*math.sin(t*4))&(DM<.32);mixc(im,k,(255,246,190),.6)
    for _p in((196,296,84,.55,.1,9),(108,296,66,.45,-.1,7),(44,300,150,.95,.2,3),(262,304,186,1.12,-.25,5)):palm(im,*_p[:4],t,lean=_p[4],seed=_p[5])
    return im
# ------------------------------------------------------------ clinic window behind the surgeon
def _clinic():
    im=ramp(np.clip(.60+.05*N3+.035*N1-.16*np.hypot((X_-90)/210,(Y_-160)/330),0,.99),hx('4e2a1a 72422a 98603c b87e52 d09c6c e4ba8c f2d6b0'),.9);k=Y_>400;im[k]=(im[k]*.72).astype(np.uint8);im[398:401]=OL;im[394:398]=(236,206,160)
    x0,x1,y0,y1=26,274,34,300;im[y0-14:y1+14,x0-14:x1+14]=OL;f=ramp(np.clip(.55+.10*np.sin(X_/3+N2)+.05*N1,0,.99),hx('2e4a40 44685a 5e8876 80a894 a8c8b4'),.8);im[y0-12:y1+12,x0-12:x1+12]=f[y0-12:y1+12,x0-12:x1+12];im[y0-12:y0-9,x0-12:x1+12]=(196,222,206);im[y0-12:y1+12,x0-12:x0-9]=(196,222,206);im[y0-2:y1+2,x0-2:x1+2]=OL
    return im,(slice(y0,y1),slice(x0,x1))
CLIN,WIN=_clinic()
def clinic(t):
    im=CLIN.copy();f=farm(t);im[WIN]=np.clip(f[WIN[0].start-6:WIN[0].stop-6,WIN[1]]*.96+6,0,255).astype(np.uint8)
    im[34:300,147:153]=OL;im[34:300,148:152]=(110,150,130);im[34:300,148:149]=(196,222,206);im[176:182,26:274]=OL;im[177:181,26:274]=(110,150,130);im[177:178,26:274]=(196,222,206);k=np.zeros((H,W),bool);k[WIN]=True;q=(X_+Y_*.8)%190;z=k&((q<14)|((q>20)&(q<25)));im[z]=np.clip(im[z].astype(int)+24,0,255).astype(np.uint8);return im
# ------------------------------------------------------------ surgeon
exec(open('/home/claude/px/vid/quietmanager/facep.py').read().split('def paint')[0].split('hx=lambda')[0].replace('import numpy as np,sys','')) if 0 else None
import importlib.util as _iu
_s=_iu.spec_from_file_location('sfp','/home/claude/px/vid/quietmanager/facep.py');FP=_iu.module_from_spec(_s);_s.loader.exec_module(FP)
_sg={}
def surgeon(o=1.,gaze=(0,0),worry=0.,smile=0.):
    key=(round(o,1),round(gaze[0],1),round(gaze[1],1),round(worry,1),round(smile,1))
    if key in _sg:return _sg[key]
    im=FP.paint(SG['im'],SG['P'],SG['face'],key[0]*(1-.35*key[4]),key[3],(key[1],key[2]),smile=key[4]);P=SG['P'];x,y=P[...,0]+.0075,P[...,1];fc=SG['face'];g=(SG['im']@np.array([.3,.59,.11]))/255.;h,w=fc.shape;top=.742-.35*np.abs(x)**1.3+.003*np.cos(x*60)
    mk=SG['m']&(SG['pid']==0)&(y<top)&(y>.62);pl=.05*np.sign(np.sin(y*560));b=np.tile(B8+.5,(66,38))[:h,:w];pal=hx('2e4a5a 486a7c 688c9c 8cacb8 b0c8d0 d0e0e4 ecf4f4 ffffff');im[mk]=pal[np.clip(np.floor(np.clip(g*.72+.26+pl*(np.abs(y-.700)<.026),0,.99)*8+(b-.5)*.8),0,7).astype(int)][mk]
    e=mk&~(cv2.erode(mk.astype(np.uint8),np.ones((3,3)))>0);im[e]=(24,44,56);z=mk&(np.abs(y-top+.006)<.0011);im[z]=(110,140,152)
    if len(_sg)>40:_sg.clear()
    _sg[key]=dict(im=im,m=SG['m']);return _sg[key]
# ------------------------------------------------------------ farmer
_src=open('/home/claude/px/vid/sleeppar/sp_face.py').read();_ns=dict(globals());exec(_src[_src.index('SKP='):],_ns);_ns['SKP']=hx('2a120c 5a2818 7c3a22 9c5230 b86c42 cc8458 dc9c70 eab488 f4ceaa fce4ca')
def _groom():
    d=dict(FM['bust']);im=d['im'].copy();s=d['view']['s'];h,w=d['m'].shape;y,x=np.mgrid[0:h,0:w];X=((x+.5-w/2)/s)*1000;Yy=(d['view']['c'][1]-(y+.5-h/2)/s)*1000;r=np.random.default_rng(7);b=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w];a=np.abs(X)
    z=~d['hat']&d['m']&(Yy>838)&(a<90);g=(im@np.array([.3,.59,.11]))[...,None]*np.array([.62,.36,.24]);im[z]=np.clip(g+8,0,255).astype(np.uint8)[z];k=~d['hat']&d['m']&(Yy>815)&(Yy<=838)&(a<84)&(b<(Yy-812)/26);im[k]=np.clip(g*1.35+10,0,255).astype(np.uint8)[k]
    # short grey beard and moustache
    yc=np.interp(a,[0,20,30,45,60,72,80],[718,719,734,742,756,780,812]);lo=np.interp(a,[0,30,58,78],[668,674,690,724]);bd=(Yy<yc)&(Yy>lo)&(a<79);ms=(a<30)&(Yy<750-.010*a**2)&(Yy>735.5-.10*a);k=(bd|ms)&d['m'];hr=np.sin(X*1.6+np.sin(Yy*.3)*2)*.5+.5;c=hx('3a3436 5e5658 847c7a a8a09c cac4be e6e2da');v=np.clip(.30+.45*hr-.25*(X/80)+.1*r.standard_normal((h,w)),0,.99);q=c[(v*6).astype(int)];z=k&(b<.80);im[z]=q[z];d['im']=im;return d
FARMER=_ns['Man'](_groom())
def farmer(im,x,y,sc,**k):
    a=FARMER.face(**k);return paste(im,dict(im=a,m=FARMER.m),x,y,sc,0,(0,0))
