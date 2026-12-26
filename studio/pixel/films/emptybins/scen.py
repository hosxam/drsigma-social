"""painted parts: gauges, lab sheet, blood jar, muscle fibres, kidneys, computer, cells"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/emptybins']
from kit import *
import kit
AA='/home/claude/px/vid/emptybins/a/';ld=lambda n:pickle.load(open(AA+n+'.pkl','rb'))
BT=np.tile(B8+.5,(66,38))[:H,:W];K3=np.ones((3,3),np.uint8);OL=(28,12,34)
YE=hx('4a2c02 8a5a08 c88e1c eab42c fcd84c fff0a0 ffffff');VI=hx('1e0a3c 40207a 6a3cb0 9460d8 bc92f0 e2ccff ffffff')
PLUMD=(38,18,48);PKL=(240,176,190);GRNL=(96,220,150);REDL=(244,82,84);AMB=(246,186,70)
@__import__('functools').lru_cache(64)
def nz(s,seed):return noise(H,W,s,seed)
YD=ld('yard');PR=ld('prop');KD=ld('kid');IC={k:ld(k)['F'] for k in('wide','mid','arm')}
def spr(im,s,x,y,sc=1.):
    """paste cropped sprite with its top left at x,y"""
    a,m=s['im'],s['m'];h,w=m.shape;x,y=int(round(x)),int(round(y));x0,y0,x1,y1=max(0,x),max(0,y),min(im.shape[1],x+w),min(im.shape[0],y+h)
    if x1<=x0 or y1<=y0:return
    k=m[y0-y:y1-y,x0-x:x1-x];im[y0:y1,x0:x1][k]=a[y0-y:y1-y,x0-x:x1-x][k]
def shadow(im,x,y,rx,ry,k=.62):
    m=(((X_-x)/rx)**2+((Y_-y)/ry)**2<1);im[m]=(im[m]*k).astype(np.uint8)
# ------------------------------------------------ two dials
def dial(v,cx,cy,r,q,name,num,col,live=1.,t=0.):
    for a0,a1,c in((180,240,(214,58,64)),(240,290,(236,166,52)),(290,360,(64,178,120))):cv2.ellipse(v,(cx,cy),(r,r),0,a0,a1,c if live else (112,92,112),7)
    cv2.ellipse(v,(cx,cy),(r+4,r+4),0,180,360,(16,6,22),1);cv2.ellipse(v,(cx,cy),(r-4,r-4),0,180,360,(16,6,22),1)
    if live:
        a=math.pi*(1-cl(q,.03,.97))+.02*math.sin(t*9);e=(int(round(cx+(r+1)*math.cos(a))),int(round(cy-(r+1)*math.sin(a))));cv2.line(v,(cx,cy),e,(16,6,22),5);cv2.line(v,(cx,cy),e,(255,244,226),2)
    cv2.circle(v,(cx,cy),4,(16,6,22),-1);cv2.circle(v,(cx,cy),2,(255,220,190),-1)
def cl(x,a=0.,b=1.):return max(a,min(b,x))
def hud(v,t,t0,rep,real,num=None,ask=False,t1=99.):
    y=int(lp(-72,24,ss(t,t0,t0+.18)*(1-ss(t,t1-.12,t1))));h=62
    if y<-60:return
    for x0,x1 in((8,112),(116,262)):
        a=max(0,y-2);v[max(0,y+3):y+h+4,x0+3:x1+4]=(18,8,24);v[a:y+h+2,x0-2:x1+2]=PKL;v[max(0,y):y+h,x0:x1]=PLUMD
    if y<4:return
    dial(v,44 if num else 60,y+31,22,rep,'','',1,t=t);dial(v,189,y+31,22,real,'','',1,0 if ask else 1,t)
    if num:txt(v,(91,y+20),num,VT(32),GRNL if rep>.62 else AMB if rep>.33 else REDL,'mm')
    if ask:txt(v,(190,y+18),'?',VT(32),(255,244,226),'mm')
    txt(v,(60,y+48),'REPORT',VT(32),(255,238,228),'mm');txt(v,(189,y+48),'REAL KIDNEY',VT(32),(255,238,228),'mm')
def tick(im,x,y,s,q,col=(40,164,104)):
    P=np.array([(-.55,.02),(-.16,.42),(.62,-.52)])*s+[x,y];n=2*cl(q);a=[P[0]]
    if n>0:a.append(lp(P[0],P[1],min(1,n)))
    if n>1:a.append(lp(P[1],P[2],n-1))
    if len(a)>1:cv2.polylines(im,[np.int32(np.round(a))],False,(14,58,40),int(s*.30)+4);cv2.polylines(im,[np.int32(np.round(a))],False,col,int(s*.30))
# ------------------------------------------------ the lab sheet (170 x 236 sprite)
def _sheet():
    h,w=250,186;im=np.zeros((h,w,3),np.uint8);Y,X=np.mgrid[0:h,0:w];im[:]=ramp(np.clip(.78+.03*noise(h,w,6,3)-.0007*X-.0003*Y,0,.99),hx('b48ca0 cca8b6 e0c6cc f0dedc f8eee6 fdf8f0 ffffff'),.6)
    im[:44]=ramp(np.full((44,w),.55),hx('8e2a56 a83a68 c04c78 d46288'),.8);im[44:46]=(92,20,54);txt(im,(w//2,23),'KIDNEY TEST',VT(32),(255,244,236),'mm')
    for y in(66,):txt(im,(16,y-8),'EGFR',VT(48),(70,34,76))
    for y in range(196,240,10):im[y:y+2,16:w-60+(y*7)%40]=(196,164,182)
    return im
SHT=_sheet()
def sheetim(num=1.,tk=1.,val='110'):
    im=SHT.copy();h,w=im.shape[:2]
    if num>0:
        n=np.zeros((40,80,3),np.uint8);txt(n,(1,-4),val,VT(48),(255,255,255));k=n[...,0]>90;ys,xs=np.nonzero(k);k=k[ys.min():ys.max()+1,xs.min():xs.max()+1];k=np.kron(k,np.ones((2,2)))>0;hh,ww=k.shape;y0,x0=112,14;s=im[y0+3:y0+3+hh,x0+3:x0+3+ww];s[k]=(206,222,196);im[y0:y0+hh,x0:x0+ww][k]=(28,128,84)
    if tk>0:tick(im,150,142,44,tk)
    im[0]=im[-1]=(60,22,56);im[:,0]=im[:,-1]=(60,22,56);return im
def quad(im,a,cx,cy,sc,rot,sh=0,sk=1.):
    h,w=a.shape[:2];A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[1]*=1;A[0,2]+=cx-w/2;A[1,2]+=cy-h/2;m=cv2.warpAffine(np.full((h,w),1,np.uint8),A,(W,H),flags=0)>0;b=cv2.warpAffine(a,A,(W,H),flags=0)
    if sh:s=np.roll(np.roll(m,int(sh),0),int(sh*.7),1);im[s]=(im[s]*.55).astype(np.uint8)
    im[m]=b[m];return m
# ------------------------------------------------ the jar
def _fill(im):
    for x in range(W):
        c=im[:,x].max(-1);b=H-1
        while c[b]<14 and b>300:b-=1
        if b<H-1:b-=3;im[b:,x]=im[b-1-(np.arange(H-b)%6),x]
JB=PR['jar'];[_fill(q['im']) for q in(JB,PR['pc'])];JX0,JX1,JY0,JY1=58,242,120,412;LV=160
def _jar():
    im=JB['im'].copy();u=(X_-JX0)/(JX1-JX0);ex=np.sqrt(np.clip(1-(2*u-1)**2,0,1));bot=JY1+18*ex;ins=(u>0)&(u<1)&(Y_>JY0-4+8*ex*0)&(Y_<bot)
    top=LV+0*u;v=.42+.16*np.exp(-((u-.18)/.07)**2)-.30*(np.abs(u-.55)**2)*1.6+.05*nz(9,4)+.02*nz(2,5)-.10*(Y_-LV)/260;bl=ins&(Y_>top)
    g=ins&~bl;im[g]=(im[g]*.72+np.array([210,226,236])*.22).astype(np.uint8);im[bl]=ramp(np.clip(v,0,.99),hx('3a0414 5c0a1c 841424 a8202c c43234 da4c42 ec7258'),.9)[bl]
    e=ins&(np.abs(Y_-top)<9*ex)&(Y_<top+9*ex);sf=((X_-150)/92)**2+((Y_-LV)/9)**2<1;im[sf]=ramp(np.clip(.60+.10*nz(5,2)-.3*(Y_-LV)/18,0,.99),hx('7a1220 a8242c cc3e3c e4604e f48c70 ffbca0'),.9)[sf]
    ed=ins&~(cv2.erode(ins.astype(np.uint8),K3)>0);im[ed]=(70,24,50);r=JB['tap']|(cv2.dilate(JB['tap'].astype(np.uint8),K3)>0);im[r]=JB['im'][r]
    rim=(Y_<126)&(np.hypot((X_-150)/102,(Y_-105)/27)<1)&(np.hypot((X_-150)/79,(Y_-101)/14)>1);im[rim]=JB['im'][rim];return im,ins,bl
JAR,JIN,JBL=_jar();GL=JIN&((np.abs(X_-78)<7)&(Y_>135)&(Y_<388)|(np.abs(X_-93)<2)&(Y_>150)&(Y_<350)|(np.abs(X_-229)<3)&(Y_>140)&(Y_<380));RIMF=JB['tap']
def glassfx(im):k=GL&(BT<.55);im[k]=np.clip(im[k].astype(int)+[74,70,72],0,255).astype(np.uint8);e=cv2.dilate(RIMF.astype(np.uint8),K3)>0;im[e]=JB['im'][e]
def tag(im,x,y,s,col=(255,246,232),bg=(150,40,84)):
    w=len(s)*13+12;im[y+3:y+33,x+3:x+w+3]=(30,14,34);im[y-1:y+31,x-1:x+w+1]=(48,16,44);im[y:y+30,x:x+w]=bg;txt(im,(x+w//2+1,y+15),s,VT(32),col,'mm')
def rbc(im,x,y,r,a,q=.55,d=1.):
    x,y=int(x),int(y);c=lambda *k:tuple(int(v*d) for v in k);b=max(2,int(r*q));cv2.ellipse(im,(x,y),(int(r)+1,b+1),a,0,360,c(70,6,20),-1);cv2.ellipse(im,(x,y),(int(r),b),a,0,360,c(206,44,48),-1);cv2.ellipse(im,(x,y),(int(r*.5),max(1,int(b*.45))),a,0,360,c(140,18,34),-1);cv2.ellipse(im,(x,y),(int(r*.75),max(1,int(b*.72))),a,190,270,c(255,136,116),1)
def bead(im,x,y,r=4,p=YE,sq=True):
    """waste: a small faceted yellow lump; violet beads are round"""
    x,y,r=int(round(x)),int(round(y)),int(r)
    if not(-8<x<W+8 and -8<y<H+8):return
    c=[tuple(int(k) for k in q) for q in p]
    if sq:
        P=np.array([(-1,-.35),(-.25,-1),(.8,-.7),(1,.3),(.3,1),(-.75,.75)])
        cv2.fillPoly(im,[np.int32(np.round(P*(r+1.4)+[x,y]))],c[0]);cv2.fillPoly(im,[np.int32(np.round(P*r+[x,y]))],c[3]);cv2.fillPoly(im,[np.int32(np.round(P[[0,1,2]]*r+[x,y])) if r<4 else np.int32(np.round(np.array([P[0],P[1],P[2],(0,-.05)])*r+[x,y]))],c[5]);cv2.fillPoly(im,[np.int32(np.round(np.array([P[3],P[4],(0,-.05)])*r+[x,y]))],c[2])
    else:cv2.circle(im,(x,y),r+1,c[0],-1);cv2.circle(im,(x,y),r,c[3],-1);cv2.circle(im,(x+1,y+1),max(1,r-1),c[2],-1) if r>3 else 0;cv2.circle(im,(x-r//3,y-r//3),max(1,r//2),c[5],-1)
# small tablets heap (greedy settle) for the hook
def _heap(n=44,R=11.5):
    r=np.random.default_rng(12);P=[]
    for i in range(n):
        best=None
        for x in r.uniform(JX0+16,JX1-16,26):
            y=JY1+12*math.sqrt(max(0,1-((x-150)/92)**2))-R*.8
            for a,b in P:
                dx=abs(x-a)
                if dx<2*R*.92:y=min(y,b-math.sqrt((1.84*R)**2-dx*dx)*.82)
            if best is None or y>best[1]:best=(x,y)
        P.append(best)
    return P
HEAP=_heap()
def jarcells(im,t,n=20,sp=1.,seed=3,dim=.92):
    r=np.random.default_rng(seed)
    for i in range(n):
        x=r.uniform(76,224)+7*math.sin(t*sp*r.uniform(.5,1.2)+i);y=LV+18+(r.uniform(0,235)+t*sp*r.uniform(4,12))%235;rbc(im,x,y,r.uniform(6,9),r.uniform(0,180)+t*sp*30,r.uniform(.4,.8),dim)
def jarhook(t,t0,rate=15.,cnt=44):
    im=JAR.copy();jarcells(im,t,16)
    for i,(x,y) in enumerate(HEAP[:cnt]):
        s=t0+i/rate;q=t-s
        if q<0:break
        a=PR['small'][(i*7)%10];d=.16;y0=-20
        if q<d:yy=lp(y0,LV,(q/d)**1.4)
        else:k=1-math.exp(-(q-d)*7.5);yy=lp(LV,y,k)
        h,w=a['m'].shape;wob=3*math.sin(q*9+i)*math.exp(-q*3) if q>d else 0
        if abs(yy-LV)<26 and q>=d*.8:cv2.ellipse(im,(int(x),LV),(int(8+60*(q-d*.8)),int(2+8*(q-d*.8))),0,0,360,(255,190,160),1)
        spr(im,a,x-w/2+wob,yy-h/2)
    glassfx(im);tag(im,150-55,440,'HIS BLOOD') if 0 else None;return im
BIG=PR['tab_whole'];_ys,_xs=np.nonzero(BIG['m']);_c=(slice(_ys.min(),_ys.max()+1),slice(_xs.min(),_xs.max()+1));BT_=dict(im=BIG['im'][_c],m=BIG['m'][_c])
def jardose(t,drops,tap=0.,beads=0,tagk=False):
    """drops: landing starts for the full doses 1,2,3; tap 0..1 open"""
    im=JAR.copy();jarcells(im,t,14)
    r=np.random.default_rng(8)
    for i in range(beads):x=r.uniform(76,224)+5*math.sin(t+i*2);y=LV+20+(r.uniform(0,220)+t*9)%220;bead(im,x,y,4)
    h,w=BT_['m'].shape
    for i,s in enumerate(drops):
        q=t-s
        if q<0:continue
        ty=372-i*62;d=.18;yy=lp(-60,LV,(q/d)**1.4) if q<d else lp(LV,ty,1-math.exp(-(q-d)*7));xx=150+[-4,7,-6][i]
        spr(im,BT_,xx-w/2,yy-h/2)
        if d*.8<q<.8:e=q-d*.8;cv2.ellipse(im,(150,LV),(int(min(88,30+190*e)),int(min(9,3+20*e))),0,0,360,(255,204,176),2)
        if q>.35:
            x,y=int(xx+46),int(yy+2);cv2.circle(im,(x,y),13,(48,16,44),-1);cv2.circle(im,(x,y),11,(255,246,232),-1);txt(im,(x+1,y),str(i+1),VT(32),(150,30,70),'mm')
    glassfx(im);k=JB['wh'][int(round(tap*6))];spr(im,k,*k['o'])
    tag(im,163,392,'KIDNEYS') if tagk else None
    # one slow drop from the tap
    x,y=JB['pt'][2];p=(t*(.55+2.5*tap))%1
    if p<.5:cv2.circle(im,(int(x),int(y+3+4*p)),1+int(5*p),(196,40,44),-1)
    else:yy=y+6+62*((p-.5)/.5)**2;cv2.circle(im,(int(x),int(yy)),3,(196,40,44),-1);im[int(yy)-1,int(x)-1]=(255,170,150)
    return im
# ------------------------------------------------ muscle fibres beside a vessel
MU=hx('2a0616 4e0e26 7a1a34 a42a40 c8424c e0645c f08e76 fbbc9c ffe2c8');GAP=hx('1c0a26 2c1238 42204e 5e3468 7e5086 a078a4');NU=hx('1e0c40 3a1e70 5c38a0 8058c8 a884e6 d0b8fa');EN=hx('4a1224 7a2436 a83e48 d0645c ec9078 fbc0a0')
VX0,VX1=212,278
def _mus(w):
    im=np.zeros((H,W,3),np.uint8);yy=Y_+7*np.sin(X_*.016+.4)+.12*X_;im[:]=ramp(np.clip(.34+.12*nz(3,2)+.16*np.sin(yy*.5+nz(9,3)*2)*(nz(6,5)>0),0,.99),GAP,.9)
    per=62;i=np.floor(yy/per).astype(int);c=(i+.5)*per;R=(28.5*w)+1.5*np.sin(i*2.1);wob=(1-w)*4*np.sin(X_*.05+i*1.7);d=(yy-c-wob)/R;f=np.abs(d)<1
    b=np.sqrt(np.clip(1-d*d,0,1));xs=X_-6*b+4*np.sin(i*1.3);v=.18+.50*b-.16*d+.11*np.sign(np.sin(xs*2*math.pi/7))*b+.05*nz(1.2,7)+.05*np.sin(d*14)
    if w<.8:v=v*.86-.02
    im[f]=ramp(np.clip(v,0,.99),MU,.9)[f];e=(np.abs(d)>=1)&(np.abs(d)<1+2.2/R);im[e]=(26,4,18)
    r=np.random.default_rng(4)
    for k in range(-1,10):
        for j in range(3):
            x=r.uniform(10,200);s=1 if r.random()<.5 else -1;y=(k+.5)*per-7*math.sin(x*.016+.4)-.12*x+s*(28.5*w-3.5);M.blob(im,x,y,10,3.4,NU,(20,8,40),k)
    # vessel
    u=(X_-VX0)/(VX1-VX0);wl=(u>-.16)&(u<1.16);im[wl]=ramp(np.clip(.55+.12*np.sin(Y_*.11+nz(12,8))+.05*nz(2,9)-.25*(u>.5),0,.99),EN,.9)[wl];lu=(u>0)&(u<1);im[lu]=ramp(np.clip(.38+.4*np.sin(np.pi*np.clip(u,0,1))*.6+.05*nz(5,6),0,.99),hx('24040e 420818 661022 8c1c2c ac2c34 c84440'),.9)[lu]
    for q in(-.16,0,1,1.16):e=np.abs(X_-(VX0+q*(VX1-VX0)))<1;im[e]=(26,4,18)
    for y in range(20,520,74):M.blob(im,VX0-5,y,3.5,11,NU,(20,8,40),y);M.blob(im,VX1+5,y+36,3.5,11,NU,(20,8,40),y)
    return im
MW=[1.,.88,.76,.64,.52,.40,.30];MUS=[_mus(w) for w in MW]
def musfr(t,w,rate,t0=0.,flow=1.,pal=YE):
    """rate = lumps per second leaving the fibres"""
    im=MUS[int(np.argmin([abs(w-q) for q in MW]))].copy();r=np.random.default_rng(5)
    for i in range(12):y=H+20-((t*78*flow+i*47+r.uniform(0,20))%(H+40));rbc(im,VX0+10+((i*23)%46),y,r.uniform(8,11),r.uniform(0,180)+t*40,r.uniform(.45,.8))
    n0=int(math.floor((t-t0)*rate));L=2.3
    for i in range(max(0,n0-int(L*rate)-1),n0+1):
        q=(t-t0)-i/rate
        if q<0 or q>L:continue
        g=np.random.default_rng(i+50);k=int(g.integers(1,7));x0=g.uniform(24,170);y0=(k+.5)*62-7*math.sin(x0*.016+.4)-.12*x0+g.uniform(-9,9);a=ss(q,.12,.95);x=lp(x0,g.uniform(VX0+12,VX1-12),a);y=y0+(8*math.sin(a*3.1))-max(0,q-.85)*(130*flow);s=5 if q>.12 else 2+int(q*26);bead(im,x,y,s,pal,pal is YE)
        if q<.14:cv2.circle(im,(int(x0),int(y0)),int(4+60*q),(255,232,150),1)
    return im
# ------------------------------------------------ arm in slice: skin, fat, muscle, bone
SKC=hx('6a2e24 a85a40 d28a62 eeb48a fbd8b4');FAT=hx('8a5a10 c08a24 e2b444 f4d678 fdeeb4');BON=hx('7c6a4e b8a684 dccdaa f2ead2 ffffff')
def _slice(k):
    """k 0 full .. 1 wasted; 150x150"""
    n=150;Y,X=np.mgrid[0:n,0:n].astype(float);x,y=X-75,Y-75;im=np.zeros((n,n,3),np.uint8);R=lp(64,35,k);th=np.arctan2(y,x);rr=np.hypot(x,y*1.08)/(1+.03*np.sin(th*2+.6));S=rr<R;fat=lp(7,5,k);nn=noise(n,n,1.3,4);n2=noise(n,n,5,6)
    im[S]=ramp(np.clip(.55-.003*(x+y)+.05*nn,0,.99),SKC,.9)[S];F=rr<R-3.5;im[F]=ramp(np.clip(.60+.10*nn+.08*n2-.002*(x+y),0,.99),FAT,.9)[F];Mu=rr<R-3.5-fat;Ry=R-3.5-fat
    im[Mu]=ramp(np.clip(.52+.09*nn+.08*n2-.004*(x+y)+.05*np.sin(x*1.1+n2)*np.sin(y*1.0),0,.99),MU,.9)[Mu]
    bx,by=2,3;bd=np.hypot(x-bx,y-by)
    # septa: biceps in front (top), brachialis on the bone, triceps behind
    s1=np.abs(y-by+.10*(x-bx)-2)<1.3;im[Mu&s1&(np.abs(x-bx)>11)]=(246,196,150);a=((x-bx)/(Ry*.80))**2+((y-by+Ry*.18)/(Ry*.42))**2;s2=(np.abs(a-1)<.10)&(y<by-3);im[Mu&s2]=(246,196,150)
    s3=(np.abs(x-bx-1.2*np.sin(y*.2))<1.1)&(y>by+13);im[Mu&s3]=(240,184,140)
    im[bd<13.5]=(60,20,24);B=bd<12;im[B]=ramp(np.clip(.7-.02*(x-bx+y-by)+.06*nn,0,.99),BON,.9)[B];im[bd<6]=ramp(np.clip(.6+.12*nn,0,.99),FAT,.9)[bd<6]
    for ax,ay,c in((-Ry*.80+2,by-2,(206,40,50)),(-Ry*.80+8,by+3,(70,96,190)),(-Ry*.70,by-7,(250,226,130))):cv2.circle(im,(int(75+ax),int(75+ay)),4,(40,10,24),-1);cv2.circle(im,(int(75+ax),int(75+ay)),3,c,-1)
    e=S&~(cv2.erode(S.astype(np.uint8),K3)>0);im[e]=(48,16,30);return im,S
SLI=[_slice(k) for k in np.linspace(0,1,9)]
def inset(v,k,cx,cy,q,r=62):
    """round window with the slice, screen space"""
    r=int(r*ss(q,0,.18))
    if r<6:return
    Y,X=np.mgrid[0:VH,0:VW];d=np.hypot(X-cx,Y-cy);v[d<r+5]=(30,12,36);v[d<r+3]=(255,238,226);m=d<r;v[m]=(58,30,74);a,s=SLI[int(round(k*8))];y0,x0=cy-75,cx-75;h=np.zeros((VH,VW),bool);sub=s.copy();ys,xs=np.nonzero(sub);yy,xx=ys+y0,xs+x0;ok=(yy>=0)&(yy<VH)&(xx>=0)&(xx<VW);ys,xs,yy,xx=ys[ok],xs[ok],yy[ok],xx[ok];k2=m[yy,xx];v[yy[k2],xx[k2]]=a[ys[k2],xs[k2]]
# ------------------------------------------------ kidneys
_kb=ramp(np.clip(.30+.10*nz(24,3)+.04*nz(3,4)+.40*np.exp(-((X_-150)**2+(Y_-230)**2)/(2*120**2)),0,.99),hx('062018 0c3226 144838 1e604a 2c7a5e 429476'),.9)
for i in range(0,520,26):_kb[i]=(_kb[i]*.80).astype(np.uint8)
for i in range(0,300,26):_kb[:,i]=(_kb[:,i]*.80).astype(np.uint8)
def _kid(sick):
    im=_kb.copy();m=KD['m'];s=np.roll(np.roll(m,7,0),5,1)&~m;im[s]=(im[s]*.6).astype(np.uint8);im[m]=KD['im'][m];k=KD['kid']
    if sick:
        g=(KD['im']@np.array([.3,.59,.11]))/255;g=np.clip(g*.70+.03*nz(5,3)-.10*(nz(9,8)>.7),0,.99);a=ramp(g,hx('160c14 2c1a26 46303c 624a52 7e666a 9a8482 b8a49c d4c4b6'),.9);q=k&(BT<sick);im[q]=a[q]
    return im
KIDS=[_kid(s) for s in(0,.25,.5,.75,.999)]
PU=KD['pu']
def pth(P,u):q=cl(u)*(len(P)-1);i=min(len(P)-2,int(q));return P[i]*(1-q+i)+P[i+1]*(q-i)
IV=np.array([(146,-10),(150,60),(152,120),(152,160)],float)
def kidfr(t,sick=0.,flow=1.,n=16,pal=YE,heap=0.):
    im=KIDS[int(round(sick*4))].copy();ao=KD['ao'];hl=KD['hil']
    AX=ao[0][0]
    for i in range(n):
        s=1 if i%2 else -1;u=(t*.42*(.35+.65*flow)+i/n)%1;x0=AX;hx_,hy=hl[0] if s>0 else hl[1];P=np.array([(x0,-10),(x0,70),(x0,hy-22),(x0+(hx_-x0)*.5,hy-6),(hx_,hy)],float)
        if u<.5:x,y=pth(P,u/.5);bead(im,x,y,4,pal,pal is YE)
        elif flow>.5 or (i%8<2 and flow>.05):x,y=pth(PU[s],(u-.5)/.5);bead(im,x,y,4,pal,pal is YE)
    if heap>0:
        r=np.random.default_rng(3);N=int(heap*56)
        for i in range(N):
            s=1 if i%2 else -1;hx_,hy=hl[0] if s>0 else hl[1];l=i//2;x0=AX;f=(l%7)/7;x=lp(hx_,x0,f)+r.uniform(-4,4);y=hy-8-(l//7)*7+r.uniform(-2,2);bead(im,x,y+1.2*math.sin(t*7+i),4,pal,pal is YE)
    return im
# ------------------------------------------------ computer
PC=PR['pc'];_sq=np.float32(PC['q']);SW,SH=202,176;_PM=cv2.getPerspectiveTransform(np.float32([(0,0),(SW,0),(SW,SH),(0,SH)]),_sq)
def pcfr(t,rows,blink=None):
    """rows: [(text,colour,time shown)]"""
    s=np.zeros((SH,SW,3),np.uint8);s[:]=(10,34,30);s[::3]=(14,46,40);y=14
    for a,c,t0 in rows:
        q=t-t0
        if q>0:
            n=int(q*34)+1;txt(s,(7,y),a[:n],VT(32),c)
            if n<=len(a):s[y+6:y+26,7+13*n:16+13*n]=c
        y+=36
    y=int((t*60)%SH);s[y:y+5]=np.clip(s[y:y+5].astype(int)+16,0,255);im=PC['im'].copy();b=cv2.warpPerspective(s,_PM,(W,H),flags=0);k=PC['scr'];im[k]=b[k];g=k&(np.abs((X_-90)+(Y_-130)*.6)<9)&(BT<.22);im[g]=(70,110,100);return im
# ------------------------------------------------ every cell sheds violet beads
_cc=cells(H,W,58,54,hx('0c2a3a 144052 1e5a6c 2c7686 42929e 64b0b4 92cec8 c4e8dc'),(6,20,30),seed=9,nuc=None) if 0 else None
def _cells():
    r=np.random.default_rng(2);P=[]
    for j in range(-1,11):
        for i in range(-1,7):P.append((i*52+26*(j%2)+r.uniform(-7,7),j*50+r.uniform(-7,7)))
    P=np.array(P);D=np.stack([np.hypot(X_-x,(Y_-y)*1.04) for x,y in P]);o=np.argsort(D,0)[:2];d1=np.take_along_axis(D,o[:1],0)[0];d2=np.take_along_axis(D,o[1:2],0)[0];e=(d2-d1)+1.6*nz(4,2);i=o[0];cx,cy=P[i][...,0],P[i][...,1]
    v=.40+.018*np.clip(e,0,14)-.0045*((X_-cx)+(Y_-cy))+.05*nz(2,3)+.03*((i*13)%5-2);im=ramp(np.clip(v,0,.99),hx('062a34 0c4048 145a5e 207674 34928a 54aea0 84cab8 bce4d2'),.9);im[e<4]=(8,24,34);k=(e>=4)&(e<6.5);im[k]=np.clip(im[k]*1.25,0,255).astype(np.uint8)
    for a,b in P:M.blob(im,a,b,10,9,NU,(18,8,40),int(abs(a)));cv2.circle(im,(int(a)+2,int(b)+1),3,(40,20,80),-1)
    return im,P
CEL,CP=_cells()
def celfr(t,t0):
    im=CEL.copy()
    for j,(x,y) in enumerate(CP):
        for k in range(2):
            g=np.random.default_rng(j*3+k);ph=g.random();q=(t-t0)*.9+ph*.95-.30
            if q<0:continue
            q%=1.;a=g.uniform(0,6.28);d=14+34*ss(q,.0,.75);bead(im,x+d*math.cos(a),y+d*math.sin(a)-26*q,2+int(min(1,q*6)*3),VI,False)
    return im
