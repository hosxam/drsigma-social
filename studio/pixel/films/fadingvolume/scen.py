import sys;sys.path[:0]=['/home/claude/px/vid/fadingvolume','/home/claude/px']
from kit import *
import earsec as E, importlib.util
A_='/home/claude/px/vid/fadingvolume/a/';LD=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
BOY,FAC,PR,EAR,HR=LD('boy'),LD('face'),LD('props'),LD('ear'),LD('hair')
_BB=pickle.load(open('/home/claude/px/vid/chalknappy/a/baby.pkl','rb'));PPL=pickle.load(open('/home/claude/px/vid/tabletfortwo/a/ppl.pkl','rb'))
sp_=importlib.util.spec_from_file_location('facepe_','/home/claude/px/vid/tabletfortwo/facepe.py');FP=importlib.util.module_from_spec(sp_);sp_.loader.exec_module(FP)
from rend import color
def _bb(q):return dict(im=color(q['pid'],q['v']/255.,_BB['PAL']),m=q['pid']!=255)
BAB=dict(face=[_bb(q) for q in _BB['face']])
sin,cos=math.sin,math.cos;DM=np.tile(B8+.5,(66,38))[:H,:W];S_=E.S_
N1,N2,N3=noise(H,W,1.6,21),noise(H,W,6,22),noise(H,W,20,23);NV=noise(H,W,1.2,5,8);NW=noise(H,W,1.4,8,16)
GLD=[(90,44,6),(255,196,52),(255,244,184)]
def ov(im,k,c,a=.5):im[k]=np.clip(im[k]*(1-a)+np.array(c)*a,0,255).astype(np.uint8)
def paste(im,d,x,y,al=1.,sh=0,tint=None):
    """centre x,y"""
    h,w=d['m'].shape;x,y=int(round(x-w/2)),int(round(y-h/2));a,b,c,e=max(0,x),max(0,y),min(im.shape[1],x+w),min(im.shape[0],y+h)
    if c<=a or e<=b:return
    if sh:
        x2,y2=x+sh,y+sh;a2,b2,c2,e2=max(0,x2),max(0,y2),min(im.shape[1],x2+w),min(im.shape[0],y2+h)
        if c2>a2 and e2>b2:m=d['m'][b2-y2:e2-y2,a2-x2:c2-x2];q=im[b2:e2,a2:c2];q[m]=(q[m]*.55).astype(np.uint8)
    m=d['m'][b-y:e-y,a-x:c-x]
    if al<1:m=m&(np.tile(B8+.5,(100,100))[b:e,a:c]<al)
    s=d['im'][b-y:e-y,a-x:c-x][m]
    if tint is not None:s=np.clip(s*(1-tint[1])+np.array(tint[0])*tint[1],0,255).astype(np.uint8)
    im[b:e,a:c][m]=s
def zoomd(d,s):h,w=d['m'].shape;z=(max(1,int(w*s)),max(1,int(h*s)));return dict(im=cv2.resize(d['im'],z,interpolation=0),m=cv2.resize(d['m'].astype(np.uint8),z,interpolation=0)>0)
def vE(im,cx,cy,z):
    eh,ew=im.shape[:2];w,h=VW/z,VH/z;cx=cl(cx,w/2,ew-w/2);cy=cl(cy,h/2,eh-h/2);A=np.array([[1/z,0,cx-w/2],[0,1/z,cy-h/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:(int((x-cx+w/2)*z),int((y-cy+h/2)*z)))
# ------------------------------------------------ words as pixels
def _word(s,f,sc=1,col=GLD,pad=4,skew=0):
    I=Image.new('L',(400,120),0);d=ImageDraw.Draw(I);d.fontmode='1';d.text((20,20),s,font=f,fill=255);a=np.array(I)>0;ys,xs=np.nonzero(a);a=a[ys.min():ys.max()+1,xs.min():xs.max()+1];a=np.kron(a,np.ones((sc,sc)))>0;a=np.pad(a,pad);o=cv2.dilate(a.astype(np.uint8),np.ones((5,5)))>0;im=np.zeros(a.shape+(3,),np.uint8);im[o]=col[0];h=a.shape[0];yy=np.arange(h)[:,None]*np.ones(a.shape[1])
    im[a]=col[1];im[a&(yy<h*.46)]=col[2];return dict(im=im,m=o)
AR=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',28)
WCUP=_word('CUP',VT(32));WCUPB=_word('CUP',VT(32),2);WAR=_word('\u0643\u0648\u0628',AR);DKW=[(246,241,226),(30,24,44),(30,24,44)]
WCUPd=_word('CUP',VT(48),1,DKW);WARd=_word('\u0643\u0648\u0628',AR,1,DKW)
GRW=[(40,38,52),(126,124,140),(168,166,180)];WG=_word('CUP',VT(32),1,GRW)
def smear(d,k,t):
    """the word arrives as a blur : blocks and lost edges"""
    h,w=d['m'].shape;b=int(2+5*k);P=np.pad(d['im'].astype(np.float32),((10,10),(16,16),(0,0)));M=np.pad(d['m'].astype(np.float32),((10,10),(16,16)));s=1+5*k;M2=cv2.GaussianBlur(M,(0,0),s*1.5,sigmaY=s*.7);P2=cv2.GaussianBlur(P,(0,0),s*1.5,sigmaY=s*.7);c=P2/(M2[...,None]+.05);M3=cv2.resize(M2[b//2::b,b//2::b],M.shape[::-1],interpolation=0);C3=cv2.resize(c[b//2::b,b//2::b],M.shape[::-1],interpolation=0)
    r=np.tile(B8+.5,(20,30))[:M.shape[0],:M.shape[1]];m=M3*1.15>(.18+.75*np.roll(r,int(t*12)%8,1)*(.4+.6*k));return dict(im=np.clip(C3,0,255).astype(np.uint8),m=m)
def arcw(im,x,y,rx,ry,a0=-62,a1=62,c=GLD,th=5):
    for w,cc in((th+3,c[0]),(th,c[1]),(max(1,th-3),c[2])):cv2.ellipse(im,(int(x),int(y)),(max(1,int(rx)),max(1,int(ry))),0,a0,a1,cc,w)
def rings(im,x,y,t,t0,n=4,dt=.16,sp=300,rmax=330,a0=0,a1=360,c=GLD,th=4,dec=True):
    for i in range(n):
        q=t-t0-i*dt;r=q*sp
        if q>0 and 26<r<rmax:arcw(im,x,y,r,r,a0,a1,c,max(1,int(th*(1-r/rmax)+1.5)) if dec else th)
# ------------------------------------------------ the ear
DR=E.DS;NP=bez([(E.CO[0]+4,E.CO[1]+10),(660,364),(700,392),(772,402)],60)
def ear(t,d=0.,glow_=None,fluid=0.,fade=0.,waves=(),sparks=None,quiet=1.):
    """waves: list of (x, amp, sprite or None, smear) ; glow_: list of (front 0..1, strength)"""
    im=EAR['bg'].copy();i=int(np.clip(round((cl(d,-1,1)+1)/2*(len(DR)-1)),0,len(DR)-1));im[E.BX]=EAR['fr'][i];rb=EAR['rb'];F=EAR['F'];B=E.B2
    if fluid>0:
        lv=346-222*fluid;sl=lv+2*np.sin(E.X2/9.+t*2.2);dr=np.interp(E.Y2,[p[1] for p in E.drum(0)],[p[0] for p in E.drum(0)]);k=EAR['me']&(E.Y2>sl)&(E.X2>dr+3);n=E.B2*.12+.10*np.sin(E.X2/11.+E.Y2/17.+t*.9);p=hx('5a2406 8a400a b8640e dc8e1e f2b43c ffd670');v=np.clip(.62-.0016*(E.Y2-200)+n-.1,0,.99);c=p[np.clip((v[k]*6).astype(int),0,5)];im[k]=np.clip(im[k]*.42+c*.62,0,255).astype(np.uint8);e=k&(E.Y2<sl+2.2);im[e]=(255,232,150)
        r=np.random.default_rng(3)
        for j in range(11):
            x=r.uniform(436,498);y=350-((t*r.uniform(5,12)+r.uniform(0,220))%max(1,346-lv));R=int(r.integers(2,6))
            if EAR['me'][int(y),int(x)] and y>lv+8:cv2.circle(im,(int(x),int(y)),R,(120,58,10),1);cv2.circle(im,(int(x),int(y)),max(1,R-1),(255,214,110),1);im[int(y)-1,int(x)-1]=(255,250,220)
    if fade>0:
        z=rb&((np.sin(np.floor(F*150)*12.9898)*43758.5%1)<fade);g=im[z].mean(-1,keepdims=True);im[z]=(g*.52+np.array([22,20,34])).astype(np.uint8)
    for f,a in(glow_ or ()):
        k=EAR['ch']&(np.abs(F-f)<.10)&(B<a*(1-np.abs(F-f)/.10)*1.3);ov(im,k,(255,214,96),.62);k=rb&(F<f)&(F>f-.35)&(B<a*1.1*(1-(f-F)/.35))
        if fade>0:k&=(np.sin(np.floor(F*150)*12.9898)*43758.5%1)>=fade
        im[k]=(255,240,150)
    for p,a in(sparks or ()):
        if 0<p<1:
            for j in range(3):x,y=NP[int(np.clip(p-j*.05,0,1)*59)];R=int(9-2*j);y+=(j-1)*5;cv2.circle(im,(int(x),int(y)),R,(255,170,40),-1);cv2.circle(im,(int(x),int(y)),max(1,R-3),(255,250,200),-1)
    for w in waves:
        x,a,s,sm=w[:4]
        if -40<x<415:
            y=E.cyl(x);R=E.crad(max(0,x))
            for j in range(3):
                xx=x-j*17
                if xx>-10 and a>.04:arcw(im,xx-8,E.cyl(xx),8+R*.32,R*.88*a,-66,66,GLD if not sm else GRW,max(1,int(1+4*a)))
            if s is not None:paste(im,smear(s,sm,t) if sm else s,x-74,E.cyl(x-74)+2*sin(t*13),1.)
    return im
hit=lambda t,ts,a=1.:sum(a*math.exp(-(t-q)*7)*cos((t-q)*44) for q in ts if t>=q)
# ------------------------------------------------ hair cells
P1=hx('16081e 341036 5a2050 8a3a6e b85e88 dc94a8 f6ccd0');P2=hx('4a1c08 8a3c10 c46a1c ec9c34 fcc864 ffe8a4 fffbe4');G2=hx('1a1622 2e2a38 484452 66606e 86808c a8a2aa cac6ca')
def _hc(n):
    d=HR[n];b=DM;v=d['v'];q=lambda p:p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+(b-.5)*.75),0,len(p)-1).astype(int)];im=np.where((d['pt']==1)[...,None],q(P1),q(P2));gr=np.where((d['pt']==1)[...,None],q(P1),q(G2));out=[]
    for a in(im,gr):a=a.astype(np.uint8);a[d['ed']]=(22,8,24);out.append(a)
    return out
HC={k:_hc(k) for k in HR};HBG=ramp(np.clip(.30+.12*N3+.05*N2+.0009*Y_,0,.99),hx('04142a 08284a 0e4466 1a6a84 3494a0'),.9).astype(np.uint8)
IDS=np.unique(HR['a0']['id']);IDS=IDS[IDS>=0];_r=np.random.default_rng(9);ORD=_r.permutation(len(IDS))/len(IDS);LUT=np.full(200,9.);LUT[IDS]=ORD
def hairs(t,fade=0.,amp=1.):
    im=HBG.copy();r=np.random.default_rng(6)
    for i in range(34):x=(r.uniform(0,W)+t*r.uniform(8,26))%W;y=r.uniform(20,200);cv2.circle(im,(int(x),int(y)),1,(120,210,214),-1)
    s=['a0','a1','a0','a2'][int(t*9*1)%4] if amp>.25 else ['a0','a0','a1','a0'][int(t*5)%4];d=HR[s];m=d['pt']>0;im[m]=HC[s][0][m]
    if fade>0:
        for nm,src in((s,1),):
            dead=(d['id']>=0)&(LUT[np.clip(d['id'],0,199)]<fade-.12);im[dead]=HC['a0'][1][dead] if 0 else HC[s][1][dead]
        # fully faded bundles droop: replace them with the faded bake
        f=HR['f'];gone=lambda idm:(idm>=0)&(LUT[np.clip(idm,0,199)]<fade-.30)
        a=gone(d['id']);bg_=HR['f'];im[a]=np.where((bg_['pt'][a]>0)[:,None],HC['f'][1][a],HBG[a]);b=gone(f['id'])&~((d['id']>=0)&~a&(d['id']//20<f['id']//20));im[b]=HC['f'][1][b]
        fl=(d['id']>=0)&(np.abs(LUT[np.clip(d['id'],0,199)]-(fade-.10))<.03);im[fl]=np.clip(im[fl].astype(int)+70,0,255)
    # the wave passing over the bundles
    x=(t*210)%420-60;k=(np.abs(X_-x-20*np.sin(Y_/40.))<26*amp+2)&(DM<.42*amp)&m;ov(im,k,(255,248,200),.6)
    for j in range(3):
        if amp>.1:
            yy=70+j*26;p=np.stack([np.arange(0,W,3),yy+8*amp*np.sin(np.arange(0,W,3)*.075-t*13+j)],1).astype(np.int32)
            for w_,c_ in((5,(60,40,10)),(3,GLD[1]),(1,GLD[2])):cv2.polylines(im,[p],False,c_,w_)
    return im
# ------------------------------------------------ home : coral wall, wooden floor, navy rug
FLY=372
WALLP=hx('4a1a2c 742c3c a0444a c8625a e28670 f2ac8c fccfae');WOODP=hx('2c1410 54281a 804428 ac6a3c d09458 ecc084 fbe2b4')
def stara(cx,cy,r):a=np.arctan2(X_-cx,cy-Y_);d=np.hypot(X_-cx,(Y_-cy));return d<(np.cos(5*a)*.22+.72)*r
def wall(seed=0):
    im=ramp(np.clip(.60+.05*N3+.03*N1-.0011*np.hypot(X_-90,Y_-120),0,.99),WALLP,.8).astype(np.uint8)
    for j in range(9):
        for i in range(8):
            x=i*44+(j%2)*22-4;y=14+j*42
            k=(np.hypot(X_-x,Y_-y)<4)&(Y_<300);im[k]=ramp(np.clip(.80+.03*N1,0,.99),WALLP,.8).astype(np.uint8)[k]
    k=Y_>300;im[k]=ramp(np.clip(.72+.03*N1-.02*((X_%37)<2)*8-.0008*(Y_-300)*3,0,.99),hx('6a4a4c 9c7a72 c8a898 e6cebc f8e8d8 fffaf0'),.7).astype(np.uint8)[k];k=k&((X_%37)<1.5);im[k]=(120,86,84);im[298:304]=(250,232,214);im[297]=im[304]=(74,34,42)
    k=Y_>=FLY;z=900/np.maximum(Y_-FLY+44.,9);px=(X_-150)*z/9.;pl=np.floor(px/3.4);v=.60+.06*NW+.10*((pl*7.31)%1-.5)-.0012*(Y_-FLY)*0+.02*N1;im[k]=ramp(np.clip(v,0,.99),WOODP,.8).astype(np.uint8)[k];e=k&(np.abs((px/3.4)%1)<.05);im[e]=(84,42,28);im[FLY-8:FLY]=(236,214,196);im[FLY-9]=im[FLY]=(66,30,36)
    return im
def window(im,x,y,w,h,night=False):
    im[y-5:y+h+5,x-5:x+w+5]=(250,236,220);im[y-6,x-6:x+w+6]=im[y+h+5,x-6:x+w+6]=(74,34,42);im[y-6:y+h+6,x-6]=im[y-6:y+h+6,x+w+5]=(74,34,42)
    s=ramp(np.clip(.95-(Y_-y)/h*.9+.04*N3,0,.99),hx('ffe2a0 fcc890 c8b4d0 88a4e0 5a88d8') if not night else hx('3c3a78 2a2c66 1c2054 141640'),.8).astype(np.uint8);im[y:y+h,x:x+w]=s[y:y+h,x:x+w]
    k=(np.hypot((X_-x-w*.3)/22,(Y_-y-h*.4)/7)<1)|(np.hypot((X_-x-w*.45)/14,(Y_-y-h*.36)/7)<1);q=np.zeros((H,W),bool);q[y:y+h,x:x+w]=True;im[k&q]=(255,246,236)
    im[y+h//2-2:y+h//2+2,x:x+w]=(250,236,220);im[y:y+h,x+w//2-2:x+w//2+2]=(250,236,220)
    for sd in(0,1):
        cx=(x-12) if sd==0 else x+w+12;k=(np.abs(X_-cx)<16+3*np.sin(Y_/40.))&(Y_>y-16)&(Y_<y+h+26);v=.56+.24*np.sin((X_-cx)*.75)+.03*N1;im[k]=ramp(np.clip(v,0,.99),hx('16324a 245270 3a7c98 62aab8 a0d4d0 dcf4e8'),.7).astype(np.uint8)[k]
    im[y-20:y-14,max(0,x-34):x+w+34]=(150,92,48);im[y-20,max(0,x-34):x+w+34]=(236,190,120)
def rug(im,cy=452,rx=150,ry=52):
    d=np.hypot((X_-146)/rx,(Y_-cy)/ry);k=d<1;im[(np.hypot((X_-150)/(rx+4),(Y_-cy-5)/(ry+3))<1)&~k]=(60,28,26);v=.46+.05*N2+.05*N1;im[k]=ramp(np.clip(v,0,.99),hx('10163c 1c2860 2c4088 4462b0 6c8cd0'),.8).astype(np.uint8)[k];e=k&(d>.90);im[e]=ramp(np.clip(.7+.05*N1,0,.99),hx('8a5a2a c8924a f0c878 fff0c0'),.8).astype(np.uint8)[e];e=k&(np.abs(d-.89)<.012);im[e]=(16,14,40)
    r=np.random.default_rng(2)
    for x,y in((40,440),(70,480),(230,470),(258,440),(200,492),(120,494),(90,420),(210,418)):
        a=np.arctan2(X_-x,(y-Y_)*2.4);q=np.hypot(X_-x,(Y_-y)*2.4)<(np.cos(5*a)*.22+.72)*11;im[q&k&(d<.88)]=(250,226,150)
def block(im,x,y,s,c,ch=None):
    c=np.array(c);im[y:y+s,x:x+s]=c;q=ramp(np.clip(.55+.05*N1-.004*(X_-x)*20/s,0,.99),np.array([c*.35,c*.6,c*.85,c,c*.6+102,c*.3+178]).clip(0,255),.7).astype(np.uint8);im[y:y+s,x:x+s]=q[y:y+s,x:x+s]
    p=np.array([(x,y),(x+s//4,y-s//4),(x+s+s//4,y-s//4),(x+s,y)]);cv2.fillPoly(im,[p],tuple(int(v) for v in (c*.5+128).clip(0,255)));p2=np.array([(x+s,y),(x+s+s//4,y-s//4),(x+s+s//4,y+s-s//4),(x+s,y+s)]);cv2.fillPoly(im,[p2],tuple(int(v) for v in c*.55));cv2.polylines(im,[p,p2],True,(36,16,28),1);cv2.rectangle(im,(x,y),(x+s,y+s),(36,16,28),1);cv2.rectangle(im,(x+3,y+3),(x+s-3,y+s-3),tuple(int(v) for v in (c*.6+100).clip(0,255)),1)
    if ch:txt(im,(x+s//2+1,y+s//2+1),ch,VT(32),(255,250,236),'mm')
def _homeb():
    im=wall();window(im,50,62,84,112);rug(im)
    im[196:202,14:176]=(150,92,48);im[202:204,14:176]=(66,30,36);im[196,14:176]=(240,196,126)
    im[250:256,18:170]=0+np.array((150,92,48),np.uint8) if 0 else im[250:256,18:170]
    # blocks he is stacking
    block(im,26,392,30,(222,72,60));block(im,62,398,30,(64,160,140));block(im,34,360,30,(240,180,60));block(im,240,414,26,(120,90,190))
    return im
def door(im,k):
    """k 0 open .. 1 shut"""
    x0,x1,y0,y1=206,284,84,FLY-1;im[y0-9:y1,x0-9:x1+9]=(250,236,220);cv2.rectangle(im,(x0-10,y0-10),(x1+9,y1),(74,34,42),1)
    im[y0:y1,x0:x1]=ramp(np.clip(.5+.05*N3-.0010*(Y_-90),0,.99),hx('140c24 22163a 342450 4c3a6c'),.8).astype(np.uint8)[y0:y1,x0:x1]
    fx=lp(x1-14,x0,k);g=lp(16,0,k);P=np.array([(x1,y0),(fx,y0-g),(fx,y1+g*1.5),(x1,y1)]);m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[P.astype(np.int32)],1);m=m>0;u=(X_-fx)/max(1,x1-fx);v=(Y_-y0)/(y1-y0);t_=.62+.07*NV+.03*N1-.25*(1-k)
    for a,b in((.10,.44),(.54,.92)):
        e=(np.abs(u-.5)<.36)&(v>a)&(v<b);r=(np.abs(u-.5)<.31)&(v>a+.018)&(v<b-.018);t_=np.where(e&~r,t_-.18,t_)
    im[m]=ramp(np.clip(t_,0,.99),hx('0c3a3c 145a58 22807a 3aa698 6ccab4 b0e6d0'),.8).astype(np.uint8)[m];cv2.polylines(im,[P.astype(np.int32)],True,(20,20,34),2);cx,cy=int(lp(fx,x1,.12)),int((y0+y1)/2+6);cv2.circle(im,(cx,cy),5,(40,24,16),-1);cv2.circle(im,(cx,cy),4,(236,180,70),-1);im[cy-2:cy,cx-2:cx]=(255,250,210)
HOMEB=_homeb()
def _homef():
    im=wall();window(im,96,52,108,128)
    # sofa
    k=(X_>-1)&(Y_>250)&(Y_<382);P=hx('0c3038 145058 22767a 3c9e98 70c4b4 b4e4d0')
    for x0,x1,y0,y1,b in((4,296,232,340,.10),(14,148,300,356,.24),(152,286,300,356,.24),(-20,26,262,386,.16),(274,320,262,386,.16),(4,296,350,388,.0)):
        q=np.minimum(np.minimum(X_-x0,x1-X_),np.minimum(Y_-y0,y1-Y_));m=q>0;c=(np.minimum(X_-x0,x1-X_)<8)&(np.minimum(Y_-y0,y1-Y_)<8)&(np.hypot(8-np.minimum(X_-x0,x1-X_),8-np.minimum(Y_-y0,y1-Y_))>8);m&=~c;v=.40+b+.05*N2+.04*N1+.05*np.clip(1-(Y_-y0)/14,0,1)*2-.12*np.clip(1-(y1-Y_)/16,0,1);im[m]=ramp(np.clip(v,0,.99),P,.8).astype(np.uint8)[m];e=m&(q<1.6);im[e]=(8,28,36)
    rug(im,446,150,64);return im
HOMEF=_homef()
def boyat(im,k,t,x=150,y=300,lid=False,br=True):
    d=BOY[k];b=int(sin(t*2.4)>.2) if br else 0;h,w=d['m'].shape
    m=np.zeros((H,W),bool);c=np.zeros((H,W,3),np.uint8);X0=x-w//2;Y0=y-h//2;a,e=max(0,X0),min(W,X0+w);yy=slice(max(0,Y0),min(H,Y0+h));m[yy,a:e]=d['m'][yy.start-Y0:yy.stop-Y0,a-X0:e-X0];c[yy,a:e]=d['im'][yy.start-Y0:yy.stop-Y0,a-X0:e-X0]
    s=np.roll(np.roll(m,10,1),6,0)&~m&(Y_>y+20)&(DM<.85);im[s]=(im[s]*.55).astype(np.uint8);k_=(np.hypot((X_-x-4)/104,(Y_-y-92)/17)<1)&~m&(DM<.8);im[k_]=(im[k_]*.55).astype(np.uint8);im[m]=c[m]
    if b:u=m.copy();u[y-10:]=False;u=np.roll(u,-1,0);im[u]=np.roll(c,-1,0)[u]
def back(t,turn=0.,dk=0.,shut=0.):
    im=HOMEB.copy();door(im,dk);boyat(im,'b%d'%int(round(4*cl(turn))),t,150,322);dust(im,t);return im
def dust(im,t):
    r=np.random.default_rng(4)
    for j in range(20):x=(r.uniform(0,W)-t*r.uniform(6,18))%W;y=(r.uniform(0,H)+t*r.uniform(5,14))%H;im[int(y):int(y)+2,int(x):int(x)+2]=[(255,230,170),(255,206,160)][j%2]
BL=lambda t,p=0:((t*.42+p)%1)>.955
def front(t,k='f0',cup=False):
    im=HOMEF.copy();boyat(im,k+('c' if BL(t,.3) else ''),t,150,338)
    if cup:paste(im,PR['cupM'],150-12,328+2*sin(t*4),sh=0)
    dust(im,t);return im
# ------------------------------------------------ faces
FBG=bgd('5a2438 8a3e48 b8605a dc8a74 f4b898',5,(210,120,150));SUN=bgd('2a5a74 4488a0 74b8bc b0dcc8 f0f4d4',9,(90,120,150));CLN=bgd('28406a 3c6494 6494bc a0c4d8 dcecf0',3,(80,110,150))
def face(t,k,bg=None,x=150,y=262,dx=0,ph=0.):
    im=(FBG if bg is None else bg).copy()
    if k in('b0','g0') and BL(t,ph):k+='c'
    d=FAC[k];b=int(round(1.2*sin(t*2.3)));m=np.roll(np.roll(d['m'],b+y-260,0),dx,1);c=np.roll(np.roll(d['im'],b+y-260,0),dx,1)
    if y>260:m[:y-260+b]=False
    sh=np.roll(np.roll(m,9,0),12,1)&~m;sh[:40]=False;im[sh]=(im[sh]*.66).astype(np.uint8);im[m]=c[m];return im
_LC={}
def lady(t,w,eye=1.,smile=.5,worry=0.,gaze=(0,0),bg=None,dy=0,flip=False):
    d=PPL[w];P=d['P'].astype(float).copy();P[...,0]=(P[...,0]+.006)/d['kx']-.006
    if BL(t,.5):eye=.06
    K_=(w,round(eye*12),round(worry*10),round(smile*10),round(gaze[0]*40),round(gaze[1]*40))
    if K_ not in _LC:_LC[K_]=FP.paint(d['im'],P,d['face'],K_[1]/12,K_[2]/10,(K_[4]/40,K_[5]/40),1.,0.,K_[3]/10,0.,.14)
    a=_LC[K_];m=d['m'];b=int(round(sin(t*2.)))+dy;im=(FBG if bg is None else bg).copy()
    if b:a=np.roll(a,b,0);m=np.roll(m,b,0);m=m.copy();(m[:max(0,b)].fill(False) if b>0 else None)
    if b<0:m[b:]=m[b-1];a[b:]=a[b-1]
    o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(28,8,22);im[m]=a[m]
    if flip:im=im[:,::-1].copy()
    return im
# ------------------------------------------------ small pictures for the shelf
def sol(h,p,im=None,tex=0.):
    im=np.zeros((60,60,3),np.uint8) if im is None else im;E.solid(im,h,hx(p) if isinstance(p,str) else p,(24,10,24),tex);return im
def icons():
    y,x=np.mgrid[0:60,0:60].astype(float);T=lambda p,r:E.tubeh(p,r,(60,60));O=[];blk=lambda:np.zeros((60,60,3),np.uint8)
    R='30060a 6e1018 a82028 d83e3a f46e54 fca884 ffe4cc';Yl='4a2404 8a4e08 c88414 f0b430 fcd868 fff2b0';B_='0a1440 183080 2c56c0 5488e0 90b8f4 d4e8fe';Gn='06281c 0e4c30 1c7a48 3aa864 74d08c c0f0c0';Wt='5a5468 8c8698 bcb8c6 e2e0e6 fbfaf8 ffffff';Br='2c140c 5a2c18 8c4c28 bc7844 e4aa70 f8dab0';Pk='6a1c38 a03c5c d06884 f09cac fcccd0 fff0ee'
    a=blk();h=T([(30,31)],[20]);sol(h,R,a);k=(h>0)&(np.abs((x-30)*.8+(y-31)*.6+.012*(x-30)**2)<4);a[k]=(250,240,220);O.append(a)                          # ball
    a=blk();h=np.maximum(np.maximum(T([(25,35)],[14]),T([(35,35)],[14])),T([(30,38)],[13]));sol(h,R,a);sol(T([(30,24),(32,13)],[2.2]),Br,a);sol(T([(35,17),(44,13)],[4,2]),Gn,a);O.append(a) # apple
    a=blk();sol(np.maximum(T([(44,30),(54,20)],[4,6]),T([(44,30),(54,40)],[4,6])),B_,a);sol(T([(17,30),(38,30)],[10,13]),B_,a,.10*np.sin(x*1.1)*np.sin(y*.9));cv2.circle(a,(17,27),4,(255,255,255),-1);cv2.circle(a,(16,27),2,(20,10,20),-1);O.append(a)   # fish
    a=blk();sol(T([(24,39),(42,37),(50,30)],[12,11,4]),Yl,a);sol(T([(21,22)],[10]),Yl,a);sol(T([(11,24),(5,25)],[3.6,2.4]),'5a1c04 a8400c e8701c fca050 ffd4a0',a);cv2.circle(a,(18,19),2,(20,10,20),-1);O.append(a)    # duck
    a=blk();sol(np.maximum(T([(10,36),(50,36)],[8]),T([(22,26),(38,26)],[9])),R,a);a[20:30,19:29]=(190,230,240);a[20:30,32:42]=(190,230,240)
    for q in(17,43):sol(T([(q,44)],[7]),'08080e 1c1c28 38384a 60607a',a);cv2.circle(a,(q,44),3,(220,224,232),-1)
    O.append(a)                                                                                                                                         # car
    a=blk();sol(T([(42,8),(22,18),(16,32),(24,46),(42,52)] and bez([(44,9),(6,14),(6,46),(44,52)],30),np.r_[np.linspace(2,9,15),np.linspace(9,2,15)]),Yl,a);O.append(a)                       # moon
    a=blk();sol(T([(18,14),(12,6)],[7,2]),Br,a);sol(T([(42,14),(48,6)],[7,2]),Br,a);sol(np.maximum(T([(30,30)],[19]),T([(22,34),(38,34)],[14])),Br,a)
    for q in(22,38):cv2.circle(a,(q,27),4,(190,230,120),-1);cv2.circle(a,(q,27),2,(16,8,16),-1)
    cv2.circle(a,(30,35),2,(240,130,140),-1)
    for s in(1,-1):
        for g in(-3,2):cv2.line(a,(30+s*8,36),(30+s*22,36+g*2),(255,240,220),1)
    O.append(a)                                                                                                                                         # cat
    a=blk();sol(T([(30,40),(30,54)],[4.5]),Br,a);sol(np.maximum(np.maximum(T([(30,18)],[14]),T([(20,30)],[11])),T([(40,30)],[11])),Gn,a,.10*np.sin(x*1.7)*np.sin(y*1.5));O.append(a)            # tree
    a=blk();sol(T(bez([(10,16),(14,50),(38,54),(52,36)],24),np.r_[np.linspace(3,8.5,12),np.linspace(8.5,3,12)]),Yl,a);O.append(a)                       # banana
    a=blk();sol(np.maximum(T([(14,42),(46,44)],[8]),T([(16,40),(17,20)],[8,8])),B_,a);a[49:54,7:55][a[49:54,7:55].any(-1)|True]=(246,240,226);cv2.rectangle(a,(6,49),(54,54),(24,10,24),1)
    for q in(26,33):cv2.line(a,(q,33),(q+5,38),(255,255,255),2)
    O.append(a)                                                                                                                                         # shoe
    a=blk();k=(np.cos(5*np.arctan2(x-30,30-y))*.22+.72)*26>np.hypot(x-30,y-30);sol(np.where(k,8+.3*(20-np.hypot(x-30,y-30)),0),Yl,a);O.append(a)            # star
    return [dict(im=a,m=a.any(-1)) for a in O]
IC=icons()
def _brain():
    n=noise(H,W,15,41);f=np.abs(n);v=.50+.45*np.clip(f*1.3,0,.7)-.22*(f<.08)+.05*N1-.0010*np.hypot(X_-120,Y_-140);im=ramp(np.clip(v-.1,0,.99),hx('1a0a2a 341648 5a2a64 86487e b26e92 d8a0ac'),.85).astype(np.uint8);k=f<.055;im[k]=(20,8,30);return (im*.72).astype(np.uint8)
BRN=_brain();CUB=[(26+j*84,58+i*92) for i in range(4) for j in range(3)];SLOT=4
def _shelf():
    im=BRN.copy();x0,x1,y0,y1=16,284,48,430;im[y0+6:y1+8,x0+7:x1+7]=(im[y0+6:y1+8,x0+7:x1+7]*.4).astype(np.uint8);w=ramp(np.clip(.62+.07*NW+.03*N1-.0004*(Y_-48),0,.99),WOODP,.8).astype(np.uint8);im[y0:y1,x0:x1]=w[y0:y1,x0:x1];cv2.rectangle(im,(x0,y0),(x1,y1),(36,14,16),2)
    for x,y in CUB:
        q=ramp(np.clip(.60+.05*N2-.006*np.clip(20-(Y_-y),0,20)*2-.004*np.clip(16-(X_-x),0,16)*2,0,.99),hx('2c1226 4a2038 6e3448 94504e bc7c60'),.8).astype(np.uint8);im[y:y+80,x:x+76]=q[y:y+80,x:x+76];cv2.rectangle(im,(x,y),(x+76,y+80),(36,14,16),1);im[y+81,x:x+77]=(252,224,170)
    return im
SHF=_shelf()
def shelf(t,cup=0.,plaque=True,blur=None,miss=True):
    im=SHF.copy();n=0
    for i,(x,y) in enumerate(CUB):
        if i==0 and plaque:
            im[y+8:y+72,x+6:x+70]=CREAM[:64,:64];cv2.rectangle(im,(x+5,y+7),(x+70,y+72),(36,14,16),2);txt(im,(x+39,y+31),'10',VT(48),(200,50,60),'mm');txt(im,(x+39,y+61),'WORDS',SK,(40,30,50),'mm');continue
        if i==SLOT:
            if cup<1:
                on=int(t*5)%2
                for a in range(0,76,8):
                    c=(255,214,90) if on else (190,140,90);im[y+3:y+5,x+a:x+a+4]=c;im[y+76:y+78,x+a:x+a+4]=c;im[min(H-1,y+a):y+a+4,x+3:x+5]=c;im[y+a:y+a+4,x+72:x+74]=c
                g=PR['cupM'];mm=g['m'];k=zoomd(g,.62);e=k['m']&~(cv2.erode(k['m'].astype(np.uint8),np.ones((3,3)))>0);q=dict(im=np.full(k['im'].shape,(236,190,130),np.uint8),m=e);paste(im,q,x+38,y+42)
            if cup>0:paste(im,zoomd(PR['cupM'],.72),x+38,y+42,cup,3)
            continue
        d=IC[(i-1)%len(IC)] if plaque else IC[(i+10)%11 if i else 10];paste(im,d,x+38,y+45+int(1.5*sin(t*4+i*1.3)),1.,3)
    return np.ascontiguousarray(im)
# ------------------------------------------------ the card and the stamp
def _desk():
    im=ramp(np.clip(.55+.09*NW+.03*N1+.04*N3-.0006*np.hypot(X_-110,Y_-120),0,.99),hx('14383e 1e5258 2e7476 4c9a94 7cc0b0 b4e0cc'),.85).astype(np.uint8);k=((X_%30<2)|(Y_%30<2));im[k]=(im[k]*.86).astype(np.uint8);r=np.random.default_rng(3)
    for i in range(9):
        for j in range(16):
            x,y=i*30+16+(j%2)*0,j*30+16
            if (i+j)%2==0:k=stara(x+0.,y+0.,6);im[k]=(214,240,222)
    return im
DSK=_desk();CX0,CY0,CW_,CH_=34,56,232,352
_I=Image.new('L',(200,80),0);_d=ImageDraw.Draw(_I);_d.fontmode='1';_d.text((10,10),'PASSED',font=VT(48),fill=255);_w=np.array(_I)>0;_ys,_xs=np.nonzero(_w);_w=_w[_ys.min():_ys.max()+1,_xs.min():_xs.max()+1];_wd=cv2.resize(_w.astype(np.uint8),(172,48),interpolation=0);_wd=cv2.dilate(_wd,np.ones((2,2)))>0
def _ink():
    a=np.zeros((90,220),np.uint8);h,w=_wd.shape;a[22:22+h,26:26+w]=_wd;cv2.rectangle(a,(8,8),(212,81),1,4);cv2.rectangle(a,(15,15),(205,74),1,1);A=cv2.getRotationMatrix2D((110,45),7,1);A[0,2]+=10;A[1,2]+=20;a=cv2.warpAffine(a,A,(240,130),flags=0)>0;g=noise(130,240,1.4,3)+.7*noise(130,240,7,4);return a&(g>-1.75),g
INK,INKG=_ink();PHB=None
def photo(who):
    if who=='baby':d=BAB['face'][0];c=(150,232);z=.50
    else:d=FAC['b1'];c=(160,232);z=.60
    w,h=118,122;A=np.array([[1/z,0,c[0]-w/2/z],[0,1/z,c[1]-h/2/z]],np.float32);f=cv2.WARP_INVERSE_MAP;im=cv2.warpAffine(d['im'],A,(w,h),flags=f);m=cv2.warpAffine(d['m'].astype(np.uint8),A,(w,h),flags=f)>0;b=(FBG if who!='baby' else SUN)[120:120+h,60:60+w].copy();b[m]=im[m];return b
PHO={k:photo(k) for k in('baby','boy')}
def cardp(ink=1.,old=0.,who='baby',head='WEEK 1',col=(20,132,110)):
    im=DSK.copy();x,y,w,h=CX0,CY0,CW_,CH_;im[y+7:y+h+8,x+8:x+w+8]=(im[y+7:y+h+8,x+8:x+w+8]*.5).astype(np.uint8);p=ramp(np.clip(.80+.03*N1+.03*N2-.16*old-.10*old*N3*.6,0,.99),hx('8a6a48 b89468 dcbe90 f0dcb8 faf0dc fffcf2'),.7).astype(np.uint8);im[y:y+h,x:x+w]=p[y:y+h,x:x+w];cv2.rectangle(im,(x,y),(x+w,y+h),(30,20,30),2)
    im[y+2:y+40,x+2:x+w-1]=(24,96,110);im[y+40:y+42,x+2:x+w-1]=(12,40,52);txt(im,(x+w//2,y+21),'HEARING TEST',VT(32),(244,250,236),'mm')
    ph=PHO[who];hh,ww=ph.shape[:2];a,b=x+14,y+56;im[b-4:b+hh+4,a-4:a+ww+4]=(252,250,244);cv2.rectangle(im,(a-5,b-5),(a+ww+4,b+hh+4),(60,44,52),1);q=ph.astype(float)
    if old>0:q=q*(1-.45*old)+(q@np.array([.3,.59,.11]))[...,None]*np.array([1.,.90,.72])*.45*old
    im[b:b+hh,a:a+ww]=q.astype(np.uint8);X=x+150;txt(im,(X,y+74),head.split()[0],VT(32),(60,44,60),'lm');txt(im,(X,y+100),head.split()[1] if ' ' in head else '',VT(32),(200,60,60),'lm')
    for i,l in enumerate(('L','R')):
        yy=y+130+i*30;txt(im,(X+2,yy),l,VT(32),(60,44,60),'lm');cv2.rectangle(im,(X+24,yy-10),(X+46,yy+11),(60,44,60),1)
        if who=='baby':cv2.polylines(im,[np.array([(X+28,yy),(X+34,yy+7),(X+45,yy-12)])],False,(20,150,110),3)
    for i in range(4):im[y+202+i*0,x+14:x+w-14]=(170,140,120)
    for i in range(3):im[y+322+i*9:y+323+i*9,x+20:x+w-20-i*40]=(170,140,120)
    if ink>0:
        gy,gx=y+192,x-2;k=INK&(INKG>-1.75+2.9*(1-ink)*1.15)&(np.tile(B8+.5,(17,30))[:130,:240]<.35+ink);s=im[gy:gy+130,gx:gx+240];c=np.array(col)*(.35+.65*ink)+np.array([190,170,140])*(.65*(1-ink));s[k]=np.clip(s[k]*.18+c*.82,0,255).astype(np.uint8)
    return im
def stampd(im,h,x=150,y=322):
    """h height above the paper"""
    k=(np.hypot((X_-x-10-h*.25)/(118-h*.1),(Y_-y-12-h*.05)/(34))<1)&(DM<.85-.002*h);im[k]=(im[k]*.55).astype(np.uint8);paste(im,PR['stamp'],x+h*.10,y-62-h)
