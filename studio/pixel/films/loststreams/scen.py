from water import *
from water import _l,_gf
import micro as MI
from scipy.ndimage import gaussian_filter as gf
X,Y=X_,Y_;BB=np.tile(B8+.5,(66,38))[:H,:W];INK=(14,8,22);n1,n2,n6,n20=[noise(H,W,s,i+60) for i,s in enumerate((1,2,6,20))]
AMB=(240,170,40);VIO=(150,110,210);PNK=(220,100,130);CYA=(80,160,240);LEAF=(80,170,90)
HND=_l('hands');PRP=_l('prop');RM=_l('room');PA=_l('paint');FAR=Terr(_l('far'));_N=_l('near');NEAR=[Terr(q) for q in _N['L']];NP=_N['P'];NS=len(FAR.o['S'])
def dim(im,m,k=.5):im[m]=(im[m]*k).astype(np.uint8)
def shadow(im,m,x,y,sc=1.,rot=0.,off=9,k=.5):
    h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x-w/2+off*.7;A[1,2]+=y-h/2+off;mm=(cv2.warpAffine(m.astype(np.uint8),A,(im.shape[1],im.shape[0]),flags=0)>0)&(BB[:im.shape[0],:im.shape[1]]<.85);im[mm]=(im[mm]*k).astype(np.uint8)
# ------------------------------------------------ arm on the quilt
def _quilt(p):
    u=(X+.55*Y)/46;v_=(X-.55*Y)/46;a=np.abs(np.sin(u*np.pi))**.5*np.abs(np.sin(v_*np.pi))**.5;fo=.09*np.sin(X*.021-Y*.016+1.4*np.sin(Y*.011));v=.26+.30*a+fo+.02*n2+.03*n6+.12*((np.cos(u*np.pi)*np.sin(v_*np.pi))>0)*a
    im=ramp(np.clip(v,0,.99),p,.8).astype(np.uint8);st=((a<.16)&(((X+Y)%7)<3));im[st]=p[-2];return im
QLT=_quilt(hx('04141c 08242e 0e3844 16505c 226a74 34868c 50a2a2 78bcb6 a4d6cc'))
def light(im,lamp,x=236,y=70):
    """moon to lamp"""
    g=(im@np.array([.3,.59,.11]))[...,None];d=np.exp(-(((X-60)/210)**2+((Y-120)/330)**2))[...,None];N=(im*.50+g*.24)*np.array([.58,.70,1.14])*(.55+.75*d)+np.array([3,5,20])
    if lamp<=0:return np.clip(N,0,255).astype(np.uint8)
    q=np.hypot(X-x,(Y-y)*.8);q=np.clip(np.floor((1.18-q/430)*8+BB*.9)/8,.35,1.2)[...,None];L=im*q*np.array([1.10,.98,.80])+np.array([12,6,0]);return np.clip(L if lamp>=1 else N*(1-lamp)+L*lamp,0,255).astype(np.uint8)
AR=HND['arm'];_ax,_ay,_rot=126,304,66
def arm(t,lamp,scr=0.,away=0.,ph=0.,cream=0.,raw=False):
    """her forearm on the quilt ; scr = scratching on/off ; away = the hand leaves"""
    im=QLT.copy();shadow(im,AR['m'],_ax,_ay,1.,_rot,14,.45);m=put(im,AR['im'],AR['m'],_ax,_ay,1.,_rot)
    if cream>0:
        P=bez([(84,262),(112,292),(134,262),(160,306),(190,290)],40);n=max(2,int(40*cream));P=P[:n]
        for r,c in((13,(120,70,66)),(11,(196,190,206)),(9,(236,234,242)),(5,(255,255,255))):
            for x,y in P[::2]:cv2.circle(im,(int(x-(r<9)*2),int(y-(r<9)*2+(r>12)*3)),r,c,-1)
    if away<1:
        s=.5-.5*math.cos((t+ph)*2*math.pi*2.6) if scr>0 else .35;x=lp(100,152,s)+190*away;y=lp(256,284,s)-150*away+1.5*math.sin(t*2);c=HND['claw'][int(round(s*3))];shadow(im,c['m'],x+157,y-57,.88,50,8+16*away,.5);put(im,c['im'],c['m'],x+157,y-57,.88,50)
        if 0:
            for i in range(3):
                a=((t+ph)*5.2+i/3)%1
                if a<.6:xx=int(x+8-26*a);yy=int(y-36+i*17);cv2.line(im,(xx-8,yy-4),(xx-20-int(10*a),yy-10-int(5*a)),(255,244,214),2)
    return im if raw else light(im,lamp)
def glass_(v,x,y,r,t):
    """round loupe rim"""
    for rr,c in((r+6,INK),(r+4,(196,150,60)),(r+2,(250,214,120)),(r,INK)):cv2.circle(v,(int(x),int(y)),rr,c,2)
# ------------------------------------------------ the bedroom
def _sky(night=True):
    v=.16+.30*(Y/200.)+.03*n20;im=ramp(np.clip(v,0,.99),hx('050820 0a1034 121a4c 1e2a68 304084 4a60a0'),.9).astype(np.uint8);r=np.random.default_rng(3)
    for _ in range(46):x,y=int(r.integers(4,296)),int(r.integers(2,110));im[y,x]=(226,232,255)
    d=np.hypot(X-98,Y-42);im[d<17]=(246,240,214);k=(np.hypot(X-104,Y-37)<14)&(d<17);im[k]=(226,216,190);k=(d>=17)&(d<34)&(BB<(34-d)/40);im[k]=(120,130,180);x=0
    while x<W:
        w=int(r.integers(16,34));h=int(r.integers(14,52));y0=136-h;im[y0:190,x:x+w]=(16,18,44);im[y0:y0+2,x:x+w]=(50,58,104)
        for yy in range(y0+6,180,8):
            for xx in range(x+3,x+w-3,6):
                if xx<W-2 and r.random()<.33:im[yy:yy+3,xx:xx+2]=(250,206,110)
        x+=w+int(r.integers(0,5))
    return im
SKY=_sky()
def _rm(q,k):
    a=q[k].copy();a[q['sky']]=SKY[q['sky']]
    if k=='l':a[q['sky']]=(SKY[q['sky']]*.8+np.array([26,16,8])).astype(np.uint8)
    return a
ROOM=dict(n=[_rm(q,'n') for q in RM['room']],l=[_rm(q,'l') for q in RM['room']],nb=_rm(RM['roomb'],'n'),lb=_rm(RM['roomb'],'l'));FACE=[_rm(q,'l') for q in RM['face']];FACN=[_rm(q,'n') for q in RM['face']]
def blinkq(t,p=2.6,o=.7):return ((t+o)%p)<.12
def face(t,look=0,brow=0,liver=0.,lamp=1.):
    i=1 if blinkq(t) else (2 if look else (3 if brow else 0));im=(FACE if lamp>=.5 else FACN)[i].copy()
    if liver>0:
        L=RM['livf'];x0,y0=L['c'];m=L['m']&(BB<liver*1.05);R=78*liver;d=np.hypot(X-x0-2,(Y-y0)*1.0);w=(d<R)&(d>=0);hand=(Y>404)
        top=w&~hand;im[top&(BB<.72)]=(im[top&(BB<.72)]*.30+np.array([10,34,30])).astype(np.uint8);e=(np.abs(d-R)<1.6);im[e]=(255,214,110);p=.5+.5*math.sin(t*5)
        g=(cv2.dilate(m.astype(np.uint8),np.ones((5,5)))>0)&~m;im[g&(BB<.45+.5*p)]=(255,220,120);im[m]=L['im'][m]
    return im
# ------------------------------------------------ the liver, real mesh, pouring bile
GRNB=ramp(np.clip(.28+.06*n20+.02*n2+.42*np.exp(-(((X-150)/130)**2+((Y-230)/170)**2)),0,.99),hx('020a08 05160f 0a2619 113a25 1b5234 2c6c46 48885c'),.9).astype(np.uint8)
def liver(t,q):
    im=GRNB.copy();L=PA['liv'];y=236+2*math.sin(t*1.6);shadow(im,L['m'],150,y,.96,0,12);p=np.array([(170,196),(158,240),(158,290),(150,330),(154,372),(150,430),(150,530)],float)
    n=int(10*q)
    if q>0:
        d,T=polyd(X,Y,bez(p,24));k=(d<6.5+1.5*np.sin(Y*.09-t*9))&(T<q)&(Y>196);im[k]=ramp(np.clip(.56-.06*(X-152)*.5+.16*np.sin(Y*.13-t*11)+.04*n2,0,.99),GLD,.8).astype(np.uint8)[k];e=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k;im[e]=(70,30,8)
    put(im,L['im'],L['m'],150,y,.96)
    for i in range(7):
        u=(t*.7+i/7)%1
        if q>.3:x=152+10*math.sin(i*2.3+u*4);yy=300+230*u;cv2.circle(im,(int(x),int(yy)),4,(110,54,8),-1);cv2.circle(im,(int(x),int(yy)),3,(255,214,96),-1);im[int(min(H-1,yy-1)),int(x-1)]=(255,252,220)
    return im
# ------------------------------------------------ hillside
_r=np.random.default_rng(12);ORD=_r.permutation(NS-1)+1
def far(t,cy,opn,sick,back=None,glow=0.,sp=1.):
    y0=int(cl(round(cy-H/2),0,FAR.h-H));return FAR.draw(t,y0,y0+H,opn,sick,back,glow=glow,sp=sp)[:,10:310].copy(),y0
def near(t,k,opn,sick,back=0.,glow=0.,sp=.7):
    N=NEAR[int(round(cl(k)*5))];return N.draw(t,20,540,np.array([opn]),sick,np.array([back]) if back>0 else None,fr=1.6,sp=sp,ov=.24,reach=1.15*max(back,.05),glow=glow)[:,15:315].copy()
def npix(u,side=0.,off=0.):
    """point on the near canvas at path parameter u ; off = sideways, in units"""
    i=u*(len(NP)-1);j=int(min(len(NP)-2,i));p=NP[j]+(NP[j+1]-NP[j])*(i-j);d=NP[j+1]-NP[j];d=d/np.hypot(*d);p=p+np.array([-d[1],d[0]])*off;x,y=TE.pix(NEAR[0].o,(p[0],.12,p[1]));return float(x)-15,float(y)-20
TCP=[(.36,-.50),(.44,.52),(.49,-.52),(.55,.50),(.60,-.50),(.66,.54),(.40,.95),(.54,-.98),(.70,-.56),(.62,1.0),(.75,.52)]
def tcells(im,t,q,n=11,sc=1.,spread=0.,away=None):
    """q 0..1 = how far they have rolled in"""
    L=[]
    for i,(u,o) in enumerate(TCP[:n]):
        x,y=npix(u,0,-o*(1+spread))
        if away is not None and abs(x-away[0])<64*away[2] and abs(y-away[1])<88*away[2]:continue
        k=1-(1-cl(q*1.5-i*.045))**3;s=-1 if x<150 else 1;xs=x+s*230;ys=y-150+37*(i%5);xx,yy=lp(xs,x,k),lp(ys,y,k);b=1.6*math.sin(t*5.2+i*1.9)*(k>.95);L.append((yy,xx+b*(-s),i,k))
    for yy,xx,i,k in sorted(L):
        a=PRP['tc'][int((t*2.0+i*1.3)*(1 if k<.99 else .5)+(1-k)*14)%8];z=(.70+.10*((i*7)%4)/3)*sc;shadow(im,a['m'],xx,yy,z,0,8,.45);put(im,a['im'],a['m'],xx,yy,z)
def rubble(im,t,t0,n=30):
    """bits of the lining drop into the stream"""
    r=np.random.default_rng(6)
    for i in range(n):
        q=(t-t0-r.uniform(0,.9))/.8;u=r.uniform(.33,.80);o=r.choice([-1,1])*.40;x,y=npix(u,0,o);x1,y1=npix(u+.05,0,o*.15);a=r.integers(3)
        if 0<q<1:xx=lp(x,x1,q);yy=lp(y,y1,q)-26*math.sin(math.pi*q);c=[(212,120,132),(150,60,92),(168,158,178)][a];s=2+int(a);im[int(yy)-1:int(yy)+s+1,int(xx)-1:int(xx)+s+1]=INK;im[int(yy):int(yy)+s,int(xx):int(xx)+s]=c
# ------------------------------------------------ antibody with its sign
def antibody(im,t,x,y,sc,sign=0.,l1='',l2=''):
    a=PRP['ab'][int(round(2+1.9*math.sin(t*1.7)))];y=y+3*math.sin(t*2.3);shadow(im,a['m'],x,y,sc,0,14,.5)
    if sign>0:
        w,h=112,int(64*sign);x0,y0=int(x-56),int(y-62*sc-10-h);cv2.rectangle(im,(int(x)-3,y0+h),(int(x)+3,int(y)),INK,-1);cv2.rectangle(im,(int(x)-2,y0+h),(int(x)+2,int(y)),(176,124,70),-1);dim(im,(X>x0+6)&(X<x0+w+6)&(Y>y0+7)&(Y<y0+h+7),.5);cv2.rectangle(im,(x0-2,y0-2),(x0+w+2,y0+h+2),INK,-1);k=(X>=x0)&(X<=x0+w)&(Y>=y0)&(Y<=y0+h);im[k]=ramp(np.clip(.84+.03*n2-.001*(Y-y0),0,.99),hx('b0a488 d8ccb0 f0e8d2 fcf6e6 fffdf4'),.6).astype(np.uint8)[k]
    put(im,a['im'],a['m'],x,y,sc)
    if sign>.95:
        if l2:txt(im,(int(x),y0+18),l1,VT(32),(30,22,40),'mm');txt(im,(int(x),y0+46),l2,VT(32),(30,22,40),'mm')
        else:txt(im,(int(x),y0+34),l1,VT(48) if len(l1)<5 else VT(32),(30,22,40),'mm')
# ------------------------------------------------ blood, nerve endings
SKN=PA['skin'];VY0,VY1=PA['VY'];_b2=np.random.default_rng(5);RC=sorted([(_b2.uniform(0,W+44),_b2.uniform(14,142),int(_b2.integers(8)),_b2.uniform(62,104),_b2.uniform(.85,1.35)) for _ in range(34)],key=lambda c:c[4]);PTL=[np.array(p) for p in PA['PT']]
def spark(im,x,y,k,t,s=1.,q=False):
    """the unnamed thing : shape 0 ball, 1 crystal, 2 star"""
    x,y=float(x),float(y);C=[(196,140,255),(132,240,220),(255,150,200)][k];D_=tuple(int(c*.45) for c in C);an=t*2+k
    n=[14,4,10][k];R=[7*s if k==0 else (9*s if k==1 else (10*s if i%2 else 4.6*s)) for i in range(n)];P=np.array([(x+R[i]*math.cos(an+2*math.pi*i/n),y+R[i]*math.sin(an+2*math.pi*i/n)) for i in range(n)],np.int32)
    cv2.polylines(im,[P],True,INK,max(3,int(3*s)));cv2.fillPoly(im,[P],C);P2=((P-np.array([x,y]))*.55+np.array([x+1.2*s,y+1.6*s])).astype(np.int32);cv2.fillPoly(im,[P2],D_);cv2.circle(im,(int(x-2*s),int(y-2.4*s)),max(1,int(1.6*s)),(255,255,255),-1)
    if q:txt(im,(int(x),int(y-9*s-13)),'?',VT(32),(255,250,220),'mm',(30,14,40))
def skin(t,cy,flow,rise,wake):
    """flow : sparks in the vessel ; rise 0..1 : they climb to the endings ; wake : pulses run down the nerve"""
    y0=int(cl(round(cy-H/2),0,SKN.shape[0]-H));im=SKN[y0:y0+H].copy();yy=Y+y0;a,b=VY0,VY1;w=4*np.sin(X*.04+1);k=(yy>a+w)&(yy<b+w)
    if k.any():
        im[k]=ramp(np.clip(.40+.12*np.cos((yy-754-w)/80*1.4)+.05*n6+.03*n2,0,.99),hx('200414 3c0a1e 60122a 8a1e34 b03442 d05650'),.9).astype(np.uint8)[k]
        for x,y,j,v_,s in RC:
            x=(x+t*v_)%(W+44)-22;yy_=a+y+3*math.sin(t*1.7+x*.03)-y0
            if -20<yy_<H+20:q=RB[0][(j+int(t*3))%8];q=cv2.resize(q,None,fx=s*1.2,fy=s*1.2,interpolation=0);MI.spr(im,q,x,yy_)
        for s,e in((-1,a),(1,b)):
            d=(yy-e-w)*s;k=(d>0)&(d<15);im[k]=ramp(np.clip(.60+.22*np.sin(X*.24+1.5*(s>0))-.02*d+.04*n2,0,.99),hx('4a1236 7c2450 ac4468 d47084 f0a2a0 fcd2c0'),.8).astype(np.uint8)[k];im[np.abs(d)<1.4]=INK;im[np.abs(d-15)<1.2]=INK
    if flow>0:
        for i in range(9):
            u=((t*.42+i*.137)%1.);x=-20+340*u;y=a+26+((i*41)%104)-y0+4*math.sin(t*2+i)
            if i/9<flow and -20<y<H+20:spark(im,x,y,i%3,t+i,1.0,i%3==int(t*1.5)%3)
    if rise>0:
        for i,(ex,ey) in enumerate(PA['ends']):
            for g in range(2):
                q=cl(rise*1.6-.10*((i*3)%7)*.9-.35*g);
                if 0<q:
                    sx=30+i*40;P=(lp(sx,ex+14*(g*2-1),q)+9*math.sin(q*9+i),lp(a+30,ey+14,q));y=P[1]-y0+(2*math.sin(t*4+i) if q>=1 else 0)
                    if -20<y<H+20:spark(im,P[0],y,(i+g)%3,t+i,.95)
    if wake>0:
        for i,(ex,ey) in enumerate(PA['ends']):
            q=cl(wake*2.2-i*.13)
            if q<=0:continue
            y=ey-y0
            for r in(0,.5):
                u=((t*1.9+i*.21+r)%1);cv2.circle(im,(ex,int(y)),int(5+20*u),(255,238,130) if u<.5 else (255,150,80),2 if u<.4 else 1)
            cv2.circle(im,(ex,int(y)),6,INK,-1);cv2.circle(im,(ex,int(y)),5,(255,250,200),-1);P=PTL[i][::-1]
            for r in range(3):
                u=((t*.9+i*.17+r/3)%1)*len(P);j=int(u)
                if j<len(P)-3 and u/len(P)<q*1.2:
                    p=(P[j:j+4]-np.array([0,y0])).astype(np.int32);cv2.polylines(im,[p],False,(255,255,235),5);cv2.polylines(im,[p],False,(255,120,90),1)
    return im
# ------------------------------------------------ three suspects
PLM=ramp(np.clip(.30+.07*n20+.02*n2+.30*np.exp(-(((X-150)/130)**2+((Y-210)/150)**2)),0,.99),hx('100618 1e0c2c 301444 461f5c 602e74 7e4690'),.9).astype(np.uint8)
def suspects(t,q):
    im=PLM.copy()
    for i,(x,y) in enumerate(((92,196),(208,172),(152,292))):
        k=ss(q,.0+i*.14,.22+i*.14)
        if k>0:
            s=4.6*k*(1+.05*math.sin(t*5+i*2));y=y+4*math.sin(t*2.4+i*2);cv2.circle(im,(int(x+6),int(y+10)),int(11*s),(24,8,36),-1);spark(im,x,y,i,t*.5,s);txt(im,(int(x),int(y)),'?',VT(48),(255,255,245),'mm',(40,14,50))
    return im
# ------------------------------------------------ cream tube, blood tube, scan, tablets
CRP=bez([(84,262),(112,292),(134,262),(160,306),(190,290)],40)
def cream(im,t,q,squ=1.):
    c=PRP['cream'];p=CRP[int(cl(squ)*39)];x,y=p[0]+lp(190,82,q)+1.5*math.sin(t*30)*(0<squ<1),p[1]-lp(190,92,q);shadow(im,c['m'],x,y,.86,-42,14);put(im,c['im'],c['m'],x,y,.86,-42)
    return im
RKB=ramp(np.clip(.32+.06*n20+.02*n2+.32*np.exp(-(((X-90)/110)**2+((Y-190)/190)**2))-.10*(np.abs(((X+20)%60)-30)<1),0,.99),hx('1a0a16 2e1426 44203a 5e3050 7a4468 9a6286 bc88a6'),.9).astype(np.uint8)
def blood(t,fill,alp):
    im=RKB.copy();x0,x1,y0,y1=62,126,92,372;cx=94
    wd=(Y>330);im[wd]=ramp(np.clip(.5+.10*np.sin(Y*.5+2*n20)+.04*n2-.001*(Y-330),0,.99),hx('241008 44200e 683418 8c4c26 ae6a3a cc8c58'),.8).astype(np.uint8)[wd];im[np.abs(Y-330)<1.5]=INK
    dim(im,(X>x0+14)&(X<x1+20)&(Y>y0+14)&(Y<y1+8)&(BB<.8),.6);r=(x1-x0)/2;tb=(np.abs(X-cx)<r)&(Y>y0)&(Y<y1-r)|((np.hypot(X-cx,Y-(y1-r))<r)&(Y>=y1-r));u=(X-cx)/r;im[tb]=ramp(np.clip(.52-.16*u+.03*n2,0,.99),hx('2c3c54 50688a 7e98b4 aec4d6 d8e6ee f6fbfd'),.7).astype(np.uint8)[tb]
    lv=lp(y1,158,fill)+3*np.sin(X*.10+t*4)*(1.2-fill);k=tb&(Y>lv)&(np.abs(u)<.90);im[k]=ramp(np.clip(.50-.20*u+.05*n6+.03*n2+.05*np.sin(Y*.04+t),0,.99),hx('2a0410 4c0818 780f22 a41c2e c83440 e65c58'),.8).astype(np.uint8)[k];k2=k&(np.abs(Y-lv)<2.5);im[k2]=(246,130,116)
    k=tb&(np.abs(u+.62)<.09)&(Y>y0+20)&(Y<y1-34);im[k]=(255,255,255);e=(cv2.dilate(tb.astype(np.uint8),np.ones((3,3)))>0)&~tb;im[e]=INK;cp=(np.abs(X-cx)<r+6)&(Y>y0-30)&(Y<y0+16);im[cp]=ramp(np.clip(.60-.24*u+.12*np.sin(X*.9)*(Y<y0+2)+.02*n2,0,.99),hx('2c2008 5a4210 8c6a18 c09a28 e8c848 fcec94'),.8).astype(np.uint8)[cp];e=(cv2.dilate(cp.astype(np.uint8),np.ones((3,3)))>0)&~cp;im[e]=INK
    if alp>=0:   # the enzyme from the ducts : gold grains fill the blood
        for i in range(int(8+20*alp)):
            y=y1-22-((i*47+t*(16+i%5*7))%180);x=cx+math.sin(t*1.8+i*2.3)*22;cv2.circle(im,(int(x),int(y)),4,(90,30,10),-1);cv2.circle(im,(int(x),int(y)),3,(255,204,70),-1);im[int(y)-1,int(x)-1]=(255,252,220)
    if alp>=0:   # gauge : normal band, needle column climbs past it
        gx,gy0,gy1=196,112,336;cv2.rectangle(im,(gx-31,gy0-50),(gx+37,gy1+16),INK,-1);cv2.rectangle(im,(gx-29,gy0-48),(gx+35,gy1+14),(20,24,42),-1);cv2.rectangle(im,(gx-29,gy0-48),(gx+35,gy0-45),(250,190,70),-1);txt(im,(gx+3,gy0-26),'ALP',VT(48),(255,220,130),'mm')
        cv2.rectangle(im,(gx-12,gy0+2),(gx+18,gy1),INK,-1);cv2.rectangle(im,(gx-10,gy0+4),(gx+16,gy1-2),(44,48,72),-1);nb=gy1-78;cv2.rectangle(im,(gx-10,nb),(gx+16,gy1-2),(34,84,76),-1);h=lp(gy1-46,gy0+26+3*math.sin(t*7),alp);
        for y in range(int(h),gy1-2,1):
            if (gy1-y)%8<6:im[y,gx-8:gx+15]=(255,96,84) if y<nb else (96,214,170)
        cv2.line(im,(gx-16,nb),(gx+22,nb),(240,236,220),2)
        if alp>.6:
            p=.5+.5*math.sin(t*9);yy=int(h);P=np.array([(gx+22,yy),(gx+32,yy-7),(gx+32,yy+7)],np.int32);cv2.fillPoly(im,[P],(255,220,120) if p>.4 else (255,96,84));
    return im
UP=hx('020306 0a0e16 161c2a 262e40 3a445c 566280 7a88a6 a6b2ca d2daea f8faff');_sp=lambda s,r:(lambda a:a/a.mean())(np.sqrt(gf(np.random.default_rng(s).standard_normal((H,W)),(.7,r))**2+gf(np.random.default_rng(s+50).standard_normal((H,W)),(.7,r))**2));SPK=[_sp(i,1.7) for i in range(5)]
def _us():
    b=.40+.05*n20+.04*n6
    for P,r in(([(70,262),(110,240),(160,250),(214,226)],4.6),([(150,246),(176,286),(226,306)],3.2),([(106,244),(98,206),(116,176)],2.6)):
        d,T=polyd(X,Y,bez(P,20));r=r*(1.15-.6*T)+.5*n6;b=np.where(d<r,.05,b)+.16*np.exp(-((d-r-1)/1.7)**2)
    b+=.75*np.exp(-((Y-392+.0016*(X-150)**2)/3.)**2);b=np.where(Y>394-.0016*(X-150)**2,b*.45,b);g=np.hypot((X-222)/24,(Y-196)/15)-1;b=np.where(g<0,.02,b)+.40*np.exp(-(g*20/2.)**2);return b
USB=_us();_sr=np.random.default_rng(9);TINY=[]
for _i,(P,_ra,_rb) in enumerate(FAR.o['S']):
    _q=np.array(P)*np.array([72,62])+np.array([150,240]);
    if _q[:,1].max()>40 and _q[:,1].min()<470:TINY.append((_q,_i==0,float(np.clip((_q[-1,1]-40)/430,0,1))))
def scan(t,on=1.,z=1.,tiny=0.,cx=150,cy=250):
    i=int(t*13);sp=.6*SPK[0]+.4*SPK[1+i%4];an=np.arctan2(X-150,Y+20);ds=np.hypot(X-150,Y+20);fan=(np.abs(an)<.44)&(ds>84)&(ds<84+372*on);v=np.clip(USB,0,1.4)*(.30+.72*sp)*np.clip(1.14-.0009*(ds-84),.5,1.2)+.02*sp;im=np.zeros((H,W,3),np.uint8);im[:]=(10,16,18);g=(X%20<1)|(Y%20<1);im[g]=(16,30,32);im[fan]=ramp(np.clip(v,0,.99),UP,.7).astype(np.uint8)[fan];e=(cv2.dilate(fan.astype(np.uint8),np.ones((3,3)))>0)&~fan;im[e]=(80,130,120)
    sw=84+((t*380)%372);k=fan&(np.abs(ds-sw)<1.5);im[k]=np.clip(im[k].astype(int)+40,0,255);return im
_tk=[_gf(np.random.default_rng(31+i).standard_normal((H,W)),(5.0,9.5)) for i in range(3)];_tk=[a/a.std() for a in _tk]
def tiny(t,q):
    """inside the grey : one grain of the picture is wider than a whole stream"""
    i=int(t*9)%3;v=np.clip(.40+.17*(.8*_tk[0]+.45*_tk[i]),0,.99);im=ramp(v,UP,.7).astype(np.uint8)
    for w_,co in((3,(60,26,6)),(1,(255,200,70))):
        for j,(P,tr_,z) in enumerate(TINY):
            k=cl(q*1.9-z*.7);n=int(k*len(P))
            if n>1:cv2.polylines(im,[np.round(P[len(P)-n:] if not tr_ else P[:n]).astype(np.int32)],False,co,w_+(1 if tr_ else 0))
    for j,(P,tr_,z) in enumerate(TINY):
        if q*1.9-z*.7>1:u=P[int((t*(30 if tr_ else 14)+j*5)%len(P))];x,y=int(u[0]),int(u[1]);im[max(0,y):max(0,y+2),max(0,x):max(0,x+2)]=(255,255,235)
    return im
def days(t,q):
    """one tablet a day, page after page"""
    im=ramp(np.clip(.36+.05*n20+.02*n2+.18*np.exp(-((Y-220)/170)**2),0,.99),hx('04140f 08241a 0e3a28 17543a 27704e 459068 74b48c'),.9).astype(np.uint8);sc=q*210
    for r in range(-1,11):
        for c in range(4):
            x=36+c*62;y=int(44+r*62-sc%62);i=(r+int(sc//62))*4+c
            if y>H or y<-60:continue
            y0=max(0,y);im[max(0,y+5):max(0,y+57),x+5:x+57]=(im[max(0,y+5):max(0,y+57),x+5:x+57]*.5).astype(np.uint8);im[max(0,y-2):max(0,y+54),x-2:x+54]=INK;im[y0:max(0,y+52),x:x+52]=(246,240,224);im[y0:max(0,y+11),x:x+52]=(58,140,110)
            on=q*64-i*1.0-0
            if on>0 or i<8:
                a=PRP['tab'][i%3];k=cl(on*.8) if i>=8 else 1;put(im,a['im'],a['m'],x+26,y+32-26*(1-k),.40*(1+.5*(1-k)))
    return im
SHB=ramp(np.clip(.34+.06*n20+.02*n2+.34*np.exp(-(((X-150)/120)**2+((Y-190)/150)**2)),0,.99),hx('140a22 241238 381c52 4e2a6c 663c86 8052a0 9a6cb8'),.9).astype(np.uint8)
def bottles(t,q):
    im=SHB.copy();k=Y>356;im[k]=ramp(np.clip(.5+.10*np.sin(Y*.5+2*n20)+.04*n2-.001*(Y-356),0,.99),hx('241008 44200e 683418 8c4c26 ae6a3a cc8c58'),.8).astype(np.uint8)[k];im[np.abs(Y-356)<1.5]=INK
    for n,x,y in(('btA',lp(150,86,ss(q,.0,.25)),262),('btB',214,lp(-140,262,ss(q,.12,.36)))):
        b=PRP[n];cv2.ellipse(im,(int(x)+8,360),(52,9),0,0,360,(40,16,16),-1);put(im,b['im'],b['m'],x,y,1.);x0,y0=int(x-45),int(y+0)
        cv2.rectangle(im,(x0,y0-6),(x0+90,y0+72),INK,-1);cv2.rectangle(im,(x0+2,y0-4),(x0+88,y0+70),(18,58,38) if n=='btA' else (60,26,66),-1);cx,cy=int(x),y0+33
        if n=='btA':
            for P in([(cx-30,cy-26),(cx-14,cy-6),(cx,cy+6),(cx+2,cy+32)],[(cx+30,cy-28),(cx+18,cy-4),(cx,cy+6)],[(cx+6,cy-32),(cx-4,cy-18),(cx-12,cy-5)]):
                p=[bez(P,16).astype(np.int32)];cv2.polylines(im,p,False,INK,9);cv2.polylines(im,p,False,(250,184,48),6);cv2.polylines(im,p,False,(255,236,150),2)
            u=(t*1.4)%1;p=bez([(cx-30,cy-26),(cx-14,cy-6),(cx,cy+6),(cx+2,cy+32)],16)[int(u*15)];cv2.circle(im,(int(p[0]),int(p[1])),3,(255,255,240),-1)
        else:
            for dx in(-24,-8,8,24):p=[bez([(cx,cy+34),(cx,cy+12),(cx+dx,cy+4),(cx+dx,cy-18)],14).astype(np.int32)];cv2.polylines(im,p,False,INK,7);cv2.polylines(im,p,False,(244,200,96),3);u=(t*1.2+dx*.02)%1;f=1-float(ss(q,.45,.9));cv2.circle(im,(cx+dx,cy-20),int(3+9*u*f),(255,150,90),1);cv2.circle(im,(cx+dx,cy-20),4,(255,250,200) if f>.3 else (170,150,190),-1)
    return im
def pages(im,x,y,w,h,q):
    im[y+5:y+h+5,x+5:x+w+5]=(im[y+5:y+h+5,x+5:x+w+5]*.45).astype(np.uint8);im[y-2:y+h+2,x-2:x+w+2]=INK;im[y:y+h,x:x+w]=(246,240,224);im[y:y+15,x:x+w]=(58,140,110);im[y:y+3,x:x+w]=(130,200,170)
    for a in(.25,.75):cx=int(x+w*a);cv2.circle(im,(cx,y+1),3,INK,-1);im[y-6:y+3,cx-1:cx+1]=(220,224,230)
    def gr(A,ox,oy):
        for r in range(3):
            for c in range(4):xx=ox+6+c*12;yy=oy+6+r*11;A[yy:yy+7,xx:xx+8]=(186,176,160)
    gr(im,x,y+15)
    if 0<q<1:A=np.full((h-15,w,3),(250,246,234),np.uint8);A[0:2]=(150,140,130);A[:,:1]=INK;A[:,-1:]=INK;A[-1:]=INK;gr(A,0,0);put(im,A,np.ones(A.shape[:2],bool),x+w/2+60*q*q,y+15+(h-15)/2+150*q*q-24*math.sin(q*3.1),1.,-60*q)
# ------------------------------------------------ score
def hud(v,t,op,q=1.,steady=0.):
    """STREAMS OPEN : twelve little streams"""
    y=int(lp(-62,22,q))
    if y<-54:return
    x,w,h=50,170,52
    def bx(a,b,c,d,col):v[max(0,a):max(0,b),c:d]=col
    bx(y+4,y+h+4,x+4,x+w+4,(4,8,8));bx(y-2,y+h+2,x-2,x+w+2,(8,6,14));bx(y,y+h,x,x+w,(12,36,28));bx(y,y+2,x,x+w,(250,190,70))
    if y>-2:txt(v,(x+w//2,y+16),'STREAMS OPEN',VT(32),(255,226,140),'mm')
    n=12
    for i in range(n):
        xx=x+9+i*13;f=cl(op*n-i);yy=y+30;bx(yy-1,yy+17,xx-1,xx+10,(6,14,12));bx(yy,yy+16,xx,xx+9,(70,58,64))
        if f>0:
            hh=int(16*f)
            for r in range(hh):
                c=(255,232,130) if (r-int(t*16)+i*3)%8<3 else (246,172,42);bx(yy+15-r,yy+16-r,xx,xx+9,c)
    if steady>0:
        c=(110,240,170)
        for a in range(2):cv2.rectangle(v,(x-3-a,y-3-a),(x+w+2+a,y+h+2+a),c,1)
