"""places and moving parts: a pink terrace, a palm, one filter fed from a tank"""
import sys;sys.path[:0]=['/home/claude/px/vid/thirdtablet','/home/claude/px']
from kit import *
import facea as FA
HERE='/home/claude/px/vid/thirdtablet/';pk=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'));X,Y=X_,Y_
TL=np.tile(B8+.5,(160,60));BMW=TL[:H,:W];BV=TL[:VH,:VW]
dclip=lambda a:np.clip(a,0,255).astype(np.uint8)
dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
TER,CLI,HAN,PR,FI,BAC,KDN=[pk(n) for n in('ter','cli','hand','prop','filt','back','kidney')]
KC_=pickle.load(open('/home/claude/px/vid/latebill/a/kcut.pkl','rb'));RB=pickle.load(open('/home/claude/px/vid/latebill/a/prop.pkl','rb'))['rbc']
def vw(im,cx,cy,z,rot=0.):
    h_,w_=im.shape[:2];w,h=VW/z,VH/z
    if not rot:cx=min(max(cx,w/2),w_-w/2);cy=min(max(cy,h/2),h_-h/2);A=np.array([[1/z,0,cx-w/2],[0,1/z,cy-h/2]],np.float32)
    else:
        c,s=math.cos(math.radians(rot))/z,math.sin(math.radians(rot))/z;A=np.array([[c,-s,cx-c*VW/2+s*VH/2],[s,c,cy-s*VW/2-c*VH/2]],np.float32)
    return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REFLECT_101),(lambda x,y:(int((x-cx+w/2)*z),int((y-cy+h/2)*z)))
def stamp(v,a,m,x,y,al=None):
    h,w=m.shape;x,y=int(round(x-w/2)),int(round(y-h/2));a0,b0,c0,d0=max(0,y),min(v.shape[0],y+h),max(0,x),min(v.shape[1],x+w)
    if a0<b0 and c0<d0:
        q=v[a0:b0,c0:d0];k=m[a0-y:b0-y,c0-x:d0-x]
        if al is not None and al<1:k=k&(TL[a0:b0,c0:d0]<al)
        q[k]=a[a0-y:b0-y,c0-x:d0-x][k]
def big(im,d,x,y,sc=1.,rot=0.,sh=None,al=None,f=None,at=None):
    a,m=d['im'],d['m'];h,w=m.shape;p=at or (w/2,h/2);A=cv2.getRotationMatrix2D(p,rot,sc);A[0,2]+=x-p[0];A[1,2]+=y-p[1];s=(im.shape[1],im.shape[0]);a=cv2.warpAffine(a,A,s,flags=0);m=cv2.warpAffine(m.astype(np.uint8),A,s,flags=0)>0
    if al is not None and al<1:m&=TL[:s[1],:s[0]]<al
    if sh:k=np.roll(np.roll(m,sh[1],0),sh[0],1)&~m;im[k]=(im[k]*np.array([.56,.52,.68])).astype(np.uint8)
    im[m]=a[m] if f is None else dclip(a[m]*np.array(f));return m
def halo(im,x,y,r,col,k):
    x0,x1,y0,y1=max(0,int(x-r)),min(im.shape[1],int(x+r)+1),max(0,int(y-r)),min(im.shape[0],int(y+r)+1)
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/r;q=(d<1)&(TL[y0:y1,x0:x1]<k*(1-d**1.4));s=im[y0:y1,x0:x1];s[q]=dclip(s[q]*.45+np.array(col)*.62)
def along(Q,u):
    u=cl(u)*(len(Q)-1);i=int(u);j=min(len(Q)-1,i+1);return Q[i]*(1-u+i)+Q[j]*(u-i)
def nrm2(Q,u,d=.02):a=along(Q,min(1,u+d))-along(Q,max(0,u-d));a=a/(np.linalg.norm(a)+1e-6);return np.array([-a[1],a[0]])
def k1(t,K):
    for (a,p),(b,q) in zip(K,K[1:]):
        if t<=b:return lp(p,q,ss(t,a,b))
    return K[-1][1]
def ballspr(r,pal,line):
    n=int(r)+3;z=np.zeros((2*n+1,2*n+1,3),np.uint8);M.blob(z,n,n,r,r,hx(pal),line);yy,xx=np.mgrid[-n:n+1,-n:n+1];return z,np.hypot(xx,yy)<=r+.9
GO={r:ballspr(r,'5a2e02 a05c06 dc9418 fcc83c ffe884 fffbdc',(50,20,4)) for r in range(2,12)};MG={r:ballspr(r,'4a0430 8a0e5a cc2484 f45aae ffa4d2 ffe6f4',(40,4,30)) for r in range(2,12)}
def bead(im,x,y,r,S):
    r=int(min(11,max(2,round(r))));stamp(im,*S[r],x,y);xx,yy=int(x-r*.35),int(y-r*.4);R=max(1,r//3)
    if 0<=xx<im.shape[1]-R and 0<=yy<im.shape[0]-R:im[yy:yy+R,xx:xx+R]=255
def rbc(im,x,y,j,s=18):d=RB[s][int(j)%10];stamp(im,d['im'],d['m'],x,y)
def drop(im,x,y,s):
    """a clean drop, falling"""
    p=lambda k,o=0:np.array([(x,y-1.7*s*k-o)]+[(x+s*k*math.cos(a),y+s*k*math.sin(a)) for a in np.linspace(-.35,math.pi+.35,10)]).round().astype(np.int32)
    cv2.fillPoly(im,[p(1.0,1)+0],(6,40,70));cv2.polylines(im,[p(1.12,1)],True,(6,40,70),1);cv2.fillPoly(im,[p(.86)],(70,206,236));cv2.circle(im,(int(x+s*.25),int(y+s*.3)),max(1,int(s*.35)),(150,240,250),-1);cv2.circle(im,(int(x-s*.35),int(y-s*.05)),max(1,int(s*.22)),(255,255,255),-1)
# ------------------------------------------------ the filter
GW,GH,OFX,OFY,PPM=330,580,165,320,82.
wp=lambda q:np.stack([OFX+PPM*np.asarray(q)[...,0],OFY-PPM*np.asarray(q)[...,1]],-1)
AF,EF,TU=wp(FI['aff']),wp(FI['eff']),wp(FI['tub'])
def _tis():
    a,_,_=cells(GH,GW,30,25,hx('1c6a5c 2f8a76 48a88e 66c0a4 8ad4ba b2e6d0'),(14,70,62),seed=11,nuc=(6,4,[(24,80,90),(46,120,130),(120,196,190)],.8));yy,xx=np.mgrid[0:GH,0:GW];return dclip(a*np.clip(1.10-.0010*np.hypot(xx-120,yy-190),.62,1.1)[...,None])
def shaded(d,l,f):
    a=d['im'].copy();q=l&d['m'];a[q]=dclip(a[q]*np.array(f));return dict(im=a,m=d['m'],pid=d['pid'])
def shd(im,m,dx=6,dy=9,k=.52):q=np.roll(np.roll(m,dy,0),dx,1)&~m;q[:dy]=False;im[q]=dclip(im[q]*np.array([k,k*.95,k*1.12]))
TX0,TX1,TY0,TY1=34,108,64,150        # glass tank
def _base():
    im=_tis();c=shaded(FI['cup'],FI['lcup'],(.30,.15,.36));shd(im,c['m']);im[c['m']]=c['im'][c['m']]
    k=np.zeros((GH,GW),bool);k[TY0:TY1,TX0:TX1]=True;shd(im,k,8,10);return im
FBASE=_base();FIN=[shaded(FI['in'][k],FI['lin'][k],(.50,.16,.34)) for k in range(9)];FOUT=[shaded(FI['out'][k],FI['lout'][k],(.42,.16,.42)) for k in range(5)]
SLK=hx('1a1024 34223e 503a56 6e5470 8c7088 a88ea0 c4aeba dccdd2 f2eaec')
def _tufts():
    o=[]
    for i,d in enumerate(FI['tuft']):
        a=d['im'].astype(float);g=(a@np.array([.34,.5,.16]))/255.;b=SLK[np.clip(np.floor(g*1.15*9+TL[:GH,:GW]*.8-.3),0,8).astype(int)];k=.85*(i/8)**1.6;q=TL[:GH,:GW]<k;a[q]=b[q];o.append((dclip(a),d['m']))
    return o
TUF=_tufts();TC=wp(np.array([0,-.05]));WINE=hx('2a0410 560a1c 86142a b42436 da4448 f47a6c')
def tank(im,lev,t,rip=0.):
    x0,x1,y0,y1=TX0,TX1,TY0,TY1;im[y0-4:y1+4,x0-4:x1+4]=(14,30,44);im[y0-2:y1+2,x0-2:x1+2]=(206,236,240);im[y0:y1,x0:x1]=(26,58,76)
    yy,xx=np.mgrid[y0:y1,x0:x1].astype(float);im[y0:y1,x0:x1]=ramp(np.clip(.30+.25*(xx-x0)/(x1-x0)+.12*np.sin((xx+yy)/17),0,.99),hx('0e2a3c 1a4458 2a6276 44869a'),.9)
    s=y1-(y1-y0)*lev+2.0*np.sin(xx/9+t*3.1)*(1+2.5*rip)+1.0*np.sin(xx/4.3-t*4.4);k=yy>s;v=.62-.0042*(yy-s)-.004*np.abs(xx-(x0+x1)/2)+.05*np.sin(xx/5+yy/7+t*2);q=im[y0:y1,x0:x1];w=ramp(np.clip(v,0,.99),WINE,.9);q[k]=w[k];q[k&(yy<s+2.5)]=(255,150,130)
    n=int(16*lev)
    for j in range(n):
        r=np.random.default_rng(j);x=x0+12+r.uniform(0,1)*(x1-x0-24)+3*math.sin(t*1.3+j);yb=y1-10-r.uniform(0,1)*max(0,(y1-y0)*lev-24);rbc(im,x,yb+2*math.sin(t*2+j*2),j+int(t*2+j*.3),18)
    im[y0+6:y1-8,x0+6:x0+10]=dclip(im[y0+6:y1-8,x0+6:x0+10]*.5+125);im[y0+6:y0+26,x0+13:x0+15]=dclip(im[y0+6:y0+26,x0+13:x0+15]*.5+110)
    for i in range(1,8):yk=int(y1-(y1-y0)*i/8);im[yk:yk+2,x1-(14 if i%2==0 else 8):x1-2]=(236,248,248)
    ax=int(AF[0][0]);im[y1-2:y1+6,ax-21:ax+21]=(14,30,44);im[y1:y1+4,ax-19:ax+19]=(150,190,200)
def props(im,t,L,rad,hold=1.):
    """golden struts across the way in: L = list of strengths 0..1 (or >1 while popping)"""
    for j,k in enumerate(L):
        if k<=0:continue
        u=.40+j*.105;p=along(AF,u);n=nrm2(AF,u);i=min(69,int(u*69));R=rad[i]*PPM
        if k>1:                                  # going: a ring and crumbs
            q=k-1
            for s in range(8):a=s*.785+j;cv2.circle(im,(int(p[0]+math.cos(a)*26*q),int(p[1]+math.sin(a)*26*q)),2 if q<.6 else 1,(255,214,90),-1)
            cv2.circle(im,(int(p[0]),int(p[1])),int(4+18*q),(255,120,200),2);continue
        e=ss(k,0,1);a,b=p-n*R*e,p+n*R*e
        halo(im,p[0],p[1],R*1.5,(255,214,90),.34*e*(.8+.2*math.sin(t*5+j)))
        for w,c in((7,(60,26,4)),(5,(214,140,24)),(2,(255,232,140))):cv2.line(im,tuple(a.round().astype(int).tolist()),tuple(b.round().astype(int).tolist()),c,w)
        for z in(a,b):bead(im,z[0],z[1],4.6*e,GO)
        bead(im,p[0]+.8*math.sin(t*6+j),p[1],3.4*e,GO)
def filt(t,I,O_,sl,lev,ph,phd,dr,prop=(),flow=1.,sig=None,mag=None,rip=0.):
    """I 0..8 way in, O_ 0..4 way out, sl 0..8 slack; ph = blood travelled; phd = drops travelled; dr 0..1 share of drops; flow 0..1 share of cells"""
    im=FBASE.copy();tank(im,lev,t,rip);i=int(cl(round(I),0,8));o=int(cl(round(O_),0,4));pu=math.sin(t*6.6);k=int(cl(round(sl+.55*pu*(1-sl/9)),0,8));r=np.random.default_rng(7)
    # drops behind and below the coils
    n=30
    for j in range(n):
        a=r.uniform(-1,1);off=r.uniform(-1,1);sz=r.uniform(4.4,6.2)
        if j>=n*dr:continue
        u=(j*.618+phd)%1;x0=TC[0]+a*58*(1-.35*sl/8);y0=TC[1]+34*math.sqrt(max(0,1-a*a))+8
        if u<.12:x,y=x0,y0+4*u/.12;s=sz*u/.12
        elif u<.55:
            q=(u-.12)/.43;y=y0+4+(TU[14][1]-y0)*q*q;x=lp(x0,TU[14][0]+off*9,ss(q,.35,1.));s=sz
        else:q=(u-.55)/.45;p=along(TU,.17+.83*q)+nrm2(TU,.17+.83*q)*off*8;x,y=p;s=sz*.9
        drop(im,x,y,max(1.2,s))
    a,m=TUF[k];q=np.roll(np.roll(m,7,0),5,1)&FI['lcup']&~m;im[q]=dclip(im[q]*.6);im[m]=a[m]
    # colour running through the coils
    g=m&(TL[:GH,:GW]<.30*(.5+.5*pu)*flow);im[g]=dclip(im[g]*1.12+18)
    for d in(FOUT[o],FIN[i]):shd(im,d['m'],5,8,.6);im[d['m']]=d['im'][d['m']]
    ri,ro=FI['rin'][i]*PPM,FI['rout'][o]*PPM
    nc=34;
    for j in range(nc):
        a=r.uniform(-1,1);b=r.uniform()
        if j>=nc*flow:continue
        u=(j*.618+ph)%1*.93;kk=min(69,int(u*69));R=ri[kk];p=along(AF,u)+nrm2(AF,u)*a*max(0,R-8);rbc(im,p[0],p[1],j+int(t*4+j*.7),18) if R>8 else (cv2.ellipse(im,(int(p[0]),int(p[1])),(4,2),50,0,360,(214,60,54),-1) if j%2 else None)
    for j in range(30):
        a=r.uniform(-1,1)
        if j>=30*flow:continue
        u=.07+(j*.618+ph*.8)%1*.93;kk=min(69,int(u*69));p=along(EF,u)+nrm2(EF,u)*a*max(0,ro[kk]-8);rbc(im,p[0],p[1],j+int(t*4+j*.7),18)
    props(im,t,prop,FI['rin'][i])
    if sig:                                       # gold signals drift from the filter to the way in
        for j in range(16):
            q=(j*.618+t*.9)%1;e=along(AF,.40+.42*(j%5)/4);s0=TC+np.array([math.cos(j*2.4)*40,-30+math.sin(j*2.4)*20]);p=s0*(1-q)+e*q+np.array([-22*math.sin(math.pi*q)*(1 if j%2 else -1),0])
            if q<sig or sig>=1:halo(im,p[0],p[1],9,(255,220,110),.45);bead(im,p[0],p[1],4.4,GO)
    if mag is not None:                           # the painkiller arrives
        for j in range(26):
            r2=np.random.default_rng(j+3);q=cl((mag-r2.uniform(0,.45))/.5);e=along(AF,.40+.42*(j%5)/4)+r2.normal(0,9,2);s0=np.array([r2.uniform(150,300),r2.uniform(20,90)])
            if 0<q<1:p=s0*(1-q)+e*q;bead(im,p[0],p[1],5,MG)
    return im
def gauge(v,t,p,t0=-9):
    """FILTER PRESSURE, always the same place"""
    q=ss(t,t0,t0+.2);x,w,h=73,193,46;y=int(lp(-60,16,q));s=v[max(0,y+3):max(0,y+h+3),x+3:x+w+3];s[:]=(s*.45).astype(np.uint8);a=max(0,y)
    if y+h<4:return
    bad=p<.36;v[max(0,y-2):y+h+2,x-2:x+w+2]=(18,14,30);v[max(0,y-1):y+h+1,x-1:x+w+1]=(230,240,236);v[a:y+h,x:x+w]=(70,12,34) if bad else (10,46,48)
    if y<6:return
    txt(v,(x+w//2,y+12),'FILTER PRESSURE',VT(32),(255,226,230) if bad else (232,250,244),'mm');n=16
    for i in range(n):
        f=(i+.5)/n;c=(232,54,74) if f<.34 else (246,184,50) if f<.52 else (60,214,150);on=f<=p;xx=x+7+i*11;v[y+25:y+39,xx:xx+9]=c if on else tuple(int(z*.25) for z in c)
        if on:v[y+25:y+28,xx:xx+9]=tuple(min(255,int(z*1.3+20)) for z in c)
    xx=int(x+7+cl(p)*175);cv2.fillPoly(v,[np.array([(xx,y+23),(xx-5,y+42),(xx+5,y+42)])],(18,14,30));cv2.fillPoly(v,[np.array([(xx,y+27),(xx-3,y+41),(xx+3,y+41)])],(255,255,255))
# ------------------------------------------------ white table with flower shadows
def _table(h=660,w=420,ox=0,oy=0):
    yy,xx=np.mgrid[0:h,0:w].astype(float);u=xx/70.+.02*np.sin(yy/60);b=np.floor(u);f=u-b;id_=(np.sin(b*37.7)*437.5)%1;g=noise(h,w,1.4,3);gr=np.sin(xx*.55+4*noise(h,w,34,5)+id_*9);v=.72+.05*noise(h,w,30,7)+.05*(id_-.5)+.035*gr+.02*g-.34*(f<.03)-.10*((f<.075)|(f>.965));im=ramp(np.clip(v,0,.99),hx('3a3458 6c688c a09cba c8c6d8 e2e2ea f2f3f4 fdfdfa'),.8)
    # shadow of the bougainvillea across it
    r=np.random.default_rng(4);S_=np.zeros((h,w),np.uint8);p0=np.array([-20.,120.])
    for br in range(5):
        p=np.array([-20.,-40+br*150.]);a=.30+.1*br
        for i in range(26):
            q=p+np.array([math.cos(a),math.sin(a)])*17;cv2.line(S_,tuple(p.astype(int).tolist()),tuple(q.astype(int).tolist()),1,2);a+=r.normal(0,.16);p=q
            for k in range(3):c=p+r.normal(0,20,2);cv2.ellipse(S_,tuple(c.astype(int).tolist()),(int(r.uniform(7,13)),int(r.uniform(4,8))),r.uniform(0,180),0,360,1,-1)
    S_=cv2.warpAffine(S_,np.float32([[1,.008*ox,ox],[0,1,oy]]),(w,h),flags=0,borderMode=cv2.BORDER_REPLICATE);k=S_>0;im=im.astype(float);im[k]*=np.array([.74,.72,.90]);im[~k]*=np.array([1.0,.985,.95]);return dclip(im)
TABS=[_table(ox=2*i,oy=i//2) for i in range(-3,4)];TAB=TABS[3];TABW=TAB[60:60+H,40:40+W];TWS=[a[60:60+H,40:40+W] for a in TABS]
swi=lambda t:int(cl(round(3+2.4*math.sin(t*1.7)+.8*math.sin(t*3.9+1)),0,6))      # the branch moves in the wind, its shadow with it
def tint(col):return [dclip((a.astype(float).mean(-1,keepdims=True)/255.)**1.35*np.array(col)*1.04) for a in TWS]
BG1,BG2,BG3=tint((128,206,236)),tint((255,214,104)),tint((255,150,196))
PETAL=[]
def petals(im,t,n=7,top=None):
    """a few loose petals sliding over the table in the wind"""
    h,w=im.shape[:2]
    for i in range(n):
        r=np.random.default_rng(i+40);x=(r.uniform(0,w)+t*r.uniform(26,60))%(w+30)-15;y=(r.uniform(0,h)+t*r.uniform(8,26))%(h+30)-15;a=t*r.uniform(60,160)+i*50
        for d,c in(((5,7),(150,120,160)),((0,0),(196,30,130)),((-1,-1),(248,120,190))):cv2.ellipse(im,(int(x+d[0]),int(y+d[1])),(6 if d!=(-1,-1) else 4,4 if d!=(-1,-1) else 2),a,0,360,c,-1)
PX,PY=212,392       # palm sprite centre on the big table canvas
TP={1:(-46,18),2:(14,-20),3:(-10,58)}
def tab(im,n,x,y,sc=.60,rot=0.,sh=(4,6),i=0,al=None):big(im,PR['t%d'%n][i],x,y,sc,rot,sh,al)
def palm(t,L=(1,2),q3=None,dy=0.,bg=None):
    """his open hand on the white table. q3: 0..1 fall of the third tablet, >=1 seconds since it landed + 1"""
    im=TABS[swi(t)].copy();b=1.4*math.sin(t*2.1)+dy;big(im,HAN['palm'],PX,PY+b,1.12,0,(16,20))
    for n in L:x,y=TP[n];tab(im,n,PX+x,PY+y+b)
    if q3 is not None:
        x,y=PX+TP[3][0],PY+TP[3][1]+b
        if q3<1:
            z=q3*q3;yy=lp(PY-236,y,z);s=lp(1.35,.62,z);e=(int(14+16*z),int(8+10*z));k=np.zeros(im.shape[:2],np.uint8);cv2.ellipse(k,(int(x+4),int(y+6)),e,0,0,360,1,-1);k=(k>0)&(TL[:im.shape[0],:im.shape[1]]<.3+.5*z);im[k]=dclip(im[k]*.55);tab(im,3,x,yy,s,30*(1-q3),None,int(q3*11)%5)
            for l in(-16,0,16):cv2.line(im,(int(x+l),int(yy-70-abs(l))),(int(x+l),int(yy-34-abs(l))),(255,255,255),2)
        else:
            h=q3-1;tab(im,3,x,y-16*abs(math.sin(h*15))*math.exp(-h*9),.62,10*math.exp(-h*6)*math.sin(h*30))
            if h<.22:cv2.ellipse(im,(int(x),int(y)),(int(28+220*h),int(20+160*h)),0,0,360,(255,250,255),3)
    return im
# ------------------------------------------------ boxes with words
def words(im,quad,s,col,size=48,pad=(.08,.24)):
    """print a word on a flat face"""
    f=VT(size);d=ImageDraw.Draw(Image.new('L',(1,1)));w=int(d.textlength(s,font=f));T_=Image.new('L',(w+4,size),0);ImageDraw.Draw(T_).text((2,size//2),s,font=f,fill=255,anchor='lm');T_=np.array(T_);h=T_.shape[0];q=np.array(quad,np.float32);L=lambda a,b,k:a+(b-a)*k
    P=[]
    for u,v in((pad[0],pad[1]),(1-pad[0],pad[1]),(pad[0],1-pad[1]),(1-pad[0],1-pad[1])):P.append(L(L(q[0],q[1],u),L(q[2],q[3],u),v))
    A=cv2.getPerspectiveTransform(np.float32([(0,0),(w+4,0),(0,h),(w+4,h)]),np.float32(P));m=cv2.warpPerspective(T_,A,(im.shape[1],im.shape[0]),flags=cv2.INTER_LINEAR)>110;im[m]=col
def carton(which,i,front,back=None,col=(150,16,96)):
    d=PR[which][i];a=d['im'].copy()
    if (which,i)[1]<4 or which=='par':words(a,d['front'],front,col)
    elif back:q=d['back'];words(a,(q[1],q[0],q[3],q[2]),back,col)
    return dict(im=a,m=d['m'])
IBU=[carton('ibu',i,'PAINKILLER','IBUPROFEN') if i!=4 else dict(im=PR['ibu'][4]['im'],m=PR['ibu'][4]['m']) for i in range(9)];PAR=carton('par',0,'PARACETAMOL',None,(8,92,70))
def _hold():
    """fingertips and thumb of the turning hand, in front of the box"""
    d=HAN['turn'];m=d['m'];k=np.zeros(m.shape,np.uint8);j=d['jp']
    for f,a in((1,1),(2,2),(3,2),(4,2),(5,2)):
        p=[np.array(j[f][q]) for q in range(a,4)]
        for x,y in zip(p,p[1:]):cv2.line(k,tuple(int(z) for z in x),tuple(int(z) for z in y),1,34 if f==1 else 26)
    return dict(im=d['im'],m=m&(k>0))
HFR=_hold()
# ------------------------------------------------ his face
FA.LA=HERE+'a/';FA.PAL['K']=dict(SK=hx('240e0c 42201a 6a3828 8c5036 ac6c48 c8885e dca47c ecc09a f6d8b8 fcecd4'),LIP=hx('300c10 5e2024 883a34 a8544a c27464 da9680 eeb8a2'),IR=hx('140a06 2a160c 44260f 64391a 865026 a86c36 c8904e'),BR=hx('4a4a56 6c6c78 8e8e98 b0b0b8 d0d0d6'))
BHR=hx('5a5a68 7c7c88 9c9ca6 babac0 d2d2d6 e4e4e8 f2f2f4 ffffff')
class Man(FA.Man):
    def __init__(s,n):
        super().__init__(n,'K');Xq,Yq=s.X,s.Y;ax=np.abs(Xq);b=np.tile(B8,(s.h//8+1,s.w//8+1))[:s.h,:s.w]+.5;n_=noise(s.h,s.w,1.3,8,.6);top=np.interp(ax,[0,10,22,29,38,48,58,66,74],[752,750,745,733,722,731,752,778,806]);low=686+15*np.clip(ax/60,0,1.4)**2.6
        mo=(ax/27.)**2+((Yq-728)/8.)**2<1;q=np.clip(np.minimum((top-Yq)/5.,(Yq-low)/4.),0,1);k=s.m&~mo&(q>.05)&(q*1.35+.22*n_>b);lum=(s.im@np.array([.3,.59,.11]))/255.;v=.16+.72*lum+.10*n_;s.im[k]=FA.q_(v,BHR,b-.5)[k]
        for sd in(-1,1):              # crow's feet
            for j_ in range(3):
                u=(Xq*sd-54)/9.;k=(u>0)&(u<1)&(np.abs(Yq-(810+(j_-1)*(2.5+4*u)))<.7)&s.m;s.im[k]=dclip(s.im[k]*.72)
HEAD=Man('head')
def _bk(a,z=5):a=cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC);a=cv2.GaussianBlur(a,(0,0),z);return dclip(np.floor(a/20.+BMW[...,None]*.9)*20)
BKC=_bk(CLI['fr'][0]['im'][20:250,150:290]);BKT=_bk(TER['calm'][0]['im'][120:420,120:300],4)
def face(t,dx=0,dy=0,bg=None,**k):
    im=(BKC if bg is None else bg).copy();a=HEAD.face(**{q:(tuple(round(z,1) for z in w) if isinstance(w,tuple) else round(w,1)) for q,w in k.items()});br=1.3*math.sin(t*2.2);o=dil(np.pad(HEAD.m,2));stamp(im,np.zeros(o.shape+(3,),np.uint8)+np.array([20,8,14],np.uint8),o,150+dx,260+dy+br);stamp(im,a,HEAD.m,150+dx,260+dy+br);return im
# ------------------------------------------------ through the shirt: his two kidneys
def _bback():
    yy,xx=np.mgrid[0:H,0:W].astype(float);a=TER['calm'][0]['im'];o=_bk(a[60:420,150:300],6);d=BAC['skin'];m=d['m'];shd(o,m,10,10,.6);o[m]=d['im'][m];return o
BKB=_bback();KIDc=[np.array(k) for k in BAC['kc']]
def back(t,k,g):
    """k 0..1 the shirt clears in two round windows; g 0..1 the kidneys lose colour"""
    im=BKB.copy();c=np.array([150,238]);R=104*k
    if R>4:
        d=np.hypot(X-c[0],(Y-c[1])*1.12);w=d<R;v=.30+.22*np.exp(-((X-130)**2+(Y-200)**2)/9000.)+.05*noise_(t);a=ramp(np.clip(v,0,.99),hx('2a0c30 4a1848 6c2860 8c3c78 b05c90'),.9);im[w]=a[w];s=BAC['kid'];q=s['m']&w;z=np.roll(np.roll(s['m'],6,0),5,1)&w&~s['m'];im[z]=dclip(im[z]*.55);im[q]=s['im'][q]
        kp=np.zeros((H,W),bool)
        for p in KIDc:kp|=(np.hypot(X-p[0],Y-p[1])<44)
        kd=q&(BAC['kidpid']<2)&(BAC['kidpid']>=0)
        if g>0:gg=(im@np.array([.4,.45,.15]))/255.;b=SLK[np.clip(np.floor(gg*1.3*9+BMW*.8-.3),0,8).astype(int)];z=kd&(BMW<g);im[z]=b[z]
        for r_,cc,th in((R,(20,8,24),6),(R,(255,236,220),3)):cv2.ellipse(im,(int(c[0]),int(c[1])),(int(r_),int(r_/1.12)),0,0,360,cc,th)
    return im
_nz=noise(H,W,18,9)
def noise_(t):return np.roll(_nz,int(t*14),1)
# ------------------------------------------------ the pressure dial
def dial(v,x,y,R,k,t):
    yy,xx=np.mgrid[max(0,y-R-8):y+R+10,max(0,x-R-8):x+R+10];q=v[max(0,y-R-8):y+R+10,max(0,x-R-8):x+R+10];yy=yy[:q.shape[0],:q.shape[1]];xx=xx[:q.shape[0],:q.shape[1]];d=np.hypot(xx-x,yy-y);a=np.degrees(np.arctan2(y-yy,xx-x))
    s=(np.hypot(xx-x-5,yy-y-7)<R+4)&(d>R+4);q[s]=dclip(q[s]*.5);q[d<R+5]=(18,14,30);q[d<R+3]=(196,208,220);q[(d<R+3)&((xx-x)+(yy-y)<0)]=(244,248,250);q[d<R-1]=(250,246,236);g=((225-a)%360)/270.
    for lo,hi,c in((0,.55,(40,190,130)),(.55,.75,(244,180,50)),(.75,1.0,(226,56,70))):q[(d<R-4)&(d>R-14)&(g>=lo)&(g<hi)]=c
    for i in range(11):b=math.radians(225-27*i);cv2.line(v,(int(x+(R-17)*math.cos(b)),int(y-(R-17)*math.sin(b))),(int(x+(R-22)*math.cos(b)),int(y-(R-22)*math.sin(b))),(40,30,50),1)
    b=math.radians(225-270*k);cv2.line(v,(x,y),(int(x+(R-15)*math.cos(b)),int(y-(R-15)*math.sin(b))),(30,20,40),3);cv2.circle(v,(x,y),5,(200,40,60),-1);cv2.circle(v,(x,y),5,(30,20,40),1)
def tick(v,x,y,q,s=1.):
    a=[(x-12*s,y),(x-3*s,y+10*s),(x+15*s,y-12*s)];n=cl(q/.14)
    if n<=0:return
    for th,col in((9,(8,50,36)),(6,(40,200,130)),(2,(200,255,226))):
        p=[a[0],a[1] if n>.4 else (lp(a[0][0],a[1][0],n/.4),lp(a[0][1],a[1][1],n/.4))]
        if n>.4:p.append((lp(a[1][0],a[2][0],(n-.4)/.6),lp(a[1][1],a[2][1],(n-.4)/.6)))
        cv2.polylines(v,[np.array(p).round().astype(np.int32)],False,col,th)
