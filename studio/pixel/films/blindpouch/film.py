import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import kit,functools
D_='/home/claude/px/vid/blindpouch/';pk=lambda n:pickle.load(open(D_+'a/'+n+'.pkl','rb'))
BB=pk('baby');SE=pk('sec');OG=pk('org');XR=pk('xr')['im'];MU=pk('mum');MI=pk('mis')
X,Y=X_,Y_;BM8=np.tile(B8+.5,(66,38))[:H,:W];n1,n2,n3=noise(H,W,1.5,3),noise(H,W,5,4),noise(H,W,22,5)
rp=lambda v,p,d=.85:ramp(np.clip(v,0,.99),hx(p) if isinstance(p,str) else p,d)
C,DUR=cues('blindpouch',dict(blow=('keeps blowing',0,-.06),every=('everyone',0,-.08),what=('what is she',0,-.06),norm=('every newborn',0,-.08),cant=('she cant',0,-.05),food=('her food',0,-.04),ends=('just ends',0,-.02),road=('like a road',0,-.06),so=('so the spit',0,-.07),spill=('spills over',0,-.05),some=('some comes',0,-.07),slip=('and some slips',0,-.05),wind=('into her windpipe',0,-.03),nurse=('a nurse',0,-.08),stops=('it stops',0,-.10),hit=('stops',0,0),push=('push harder',0,-.05),no=('no the tube',0,-.02),isnt=('the tube isnt',0,-.04),found=('it has just',0,-.04),xray=('now an',0,-.08),low=('look lower',0,-.05),air=('theres air',0,-.04),how=('how did',0,-.05),bot=('the bottom half',0,.0),join=('joined to',0,-.04),milk=('so no milk',0,-.06),tube=('a tube in',0,-.07),suck=('with gentle',0,-.04),head=('head up',0,-.15),call=('call the',0,-.02),feed=('a baby who',0,-.08),choke=('chokes or',0,0),blue=('turns blue',0,0),at=('at her first',0,-.03),stop=('stop the feed',0,-.05),get=('get help',0,-.07),empty=('the pouch is',0,-.07),calm=('shes breathing',0,-.07),sight=('and there isnt',0,-.03)),tail=1.05)
c=C
# ---------- cloth, backdrops
def _cloth():
    f=.60+.10*n3+.07*np.sin((X*.7+Y*1.1)/26+n3*2.2)+.05*np.sin((X*1.2-Y*.5)/15+n2*.5)+.035*(((X+Y)%4<2)*1.-.5)+.02*n1;im=rp(f,'1c5a5a 3a8480 66aaa0 94c8ba bfe0d2 def2e8 f4fcf6')
    u=(X+Y*.32)/34;w=(Y-X*.32)/34;q=np.hypot((u%1)-.5,(w%1)-.5);a=np.arctan2((w%1)-.5,(u%1)-.5);im[q<.10+.05*np.cos(5*a)]=(242,190,92);return im
CLOTH=_cloth();DEEP=bgd('08161c 0c242c 12363e 1c4c52 2c666a',8,(150,200,150));WARM=bgd('2a1430 48203e 74304a a84c58 dc7c66 f8b888',4,(150,170,120));NAVY=bgd('060a1c 0c1432 16204c 24326c 3a4c90',6,(150,210,130))
def shd(im,m,dx=8,dy=10,f=.55):o=cv2.warpAffine(m.astype(np.uint8),np.float32([[1,0,dx],[0,1,dy]]),(W,H),flags=0)>0;o&=~m;im[o]=(im[o]*f).astype(np.uint8)
def paste(im,d,sh=1):
    if sh:shd(im,d['m'])
    im[d['m']]=d['im'][d['m']]
mix=lambda im,k,col,a:im.__setitem__(k,np.clip(im[k]*(1-a)+np.array(col)*a,0,255).astype(np.uint8))
def bub(im,x,y,r,a=.30):
    if r<1.2:cv2.circle(im,(int(x),int(y)),1,(230,250,255),-1);return
    x0,x1,y0,y1=[int(v) for v in(max(0,x-r-2),min(W,x+r+3),max(0,y-r-2),min(H,y+r+3))]
    if x1<=x0 or y1<=y0:return
    xx,yy=X[y0:y1,x0:x1],Y[y0:y1,x0:x1];q=np.hypot(xx-x,yy-y)/r;s=im[y0:y1,x0:x1];b=BM8[y0:y1,x0:x1];mix(s,q<1,(214,244,250),a*.55)
    if r>5:
        an=np.arctan2(yy-y,xx-x);mix(s,(q<1)&(q>.70)&(an>.2)&(an<1.9)&(b<.7),(250,150,196),.55);mix(s,(q<1)&(q>.66)&(an<-.6)&(an>-2.7)&(b<.6),(120,226,236),.6);mix(s,(q<1)&(q>.8)&(b<.8),(255,255,255),.45)
    s[(q>=1-1.3/r)&(q<1+.4/r)]=(244,254,255);s[(q>=1+.4/r)&(q<1+1.4/r)]=(40,60,96);k=np.hypot(xx-x+r*.42,yy-y+r*.45)<max(1.,r*.17);s[k]=(255,255,255)
def pop(im,x,y,q,r=24):
    if 0<=q<.32:
        for i in range(12):
            a=i*.5236+.2;R=r*(1+2.2*q);px,py=x+R*math.cos(a),y+R*math.sin(a)+60*q*q;cv2.circle(im,(int(px),int(py)),2 if q<.18 else 1,(40,60,96),-1);im[int(py)%H,int(px)%W]=(255,255,255)
MX,MY=121,291
POPS=[.30,1.62,2.62,3.9,5.2,38.6,39.7]
def lips(im,t,sc=1.,x=MX,y=MY,big=1):
    """froth at the lips; one big bubble that swells and pops"""
    r=np.random.default_rng(6)
    for i in range(9):
        p=(t*r.uniform(.5,.9)+r.uniform())%1;bub(im,x+(r.uniform(-15,15))*sc,y+(r.uniform(-1,8)+4*p)*sc,(1.5+4.2*math.sin(p*math.pi))*sc)
    if big:
        l=max([-1.]+[p for p in POPS if p<=t]);n=min([p for p in POPS if p>t]+[l+1.3]);k=cl((t-l)/(n-l)) if l>0 else .62+.38*t/.30;R=(6+22*k**.8)*sc;bub(im,x+3*sc+1.2*math.sin(t*9),y-R*.45+4*sc,R)
        if l>0:pop(im,x+3*sc,y-8*sc,t-l,24*sc)
fr=lambda L,t,s=.7:L[int((t*s)%1*len(L))]
def tubl(im,P,w=5,hole=0,pal=((50,24,20),(246,206,120),(255,248,222))):
    q=[np.round(np.array(P)*8).astype(np.int32)];
    for th,cc in((w+2,pal[0]),(w,pal[1])):cv2.polylines(im,q,False,cc,th,0,3)
    z=[np.round((np.array(P)-[1,1])*8).astype(np.int32)];cv2.polylines(im,z,False,pal[2],max(1,w//3),0,3)
def face(t,froth=1,tube=0,big=1):
    im=CLOTH.copy();d=fr(BB['face'],t);paste(im,d)
    if tube:
        tubl(im,bez([(MX+2,MY+1),(150,316),(196,318),(240,350),(310,372)],30),6);k=(np.abs(X-190-(Y-318)*.2)<13)&(np.abs(Y-319)<15);im[k]=(248,244,232);im[k&((X+Y)%5==0)]=(214,206,190)
    if froth:lips(im,t,big=big)
    return im
GP=hx('241a5a 3c3088 5a4cb4 8074d4 aaa2ec d4d0fa ffffff');_g=np.zeros((H,W,3),np.uint8);_m=np.zeros((H,W),bool)
_l=np.clip(((HA@np.array([.3,.59,.11]))/255-.22)/.76,0,.99);_q=GP[np.clip((_l*7+np.tile(B8,(38,38))[:300,:300]*.7).astype(int),0,6)];_q[HMk&(_l<=0)]=(20,14,44)
def glove(im,x,y,rot=0,sc=1.):
    """gloved hand; x,y = fingertips"""
    A=cv2.getRotationMatrix2D((12,64),rot,sc);A[0,2]+=x-12;A[1,2]+=y-64;a=cv2.warpAffine(_q.astype(np.uint8),A,(W,H),flags=0);m=cv2.warpAffine(HMk.astype(np.uint8),A,(W,H),flags=0)>0;shd(im,m,7,9);im[cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0]=(20,14,44);im[m]=a[m]
def gauge(v,l,t):
    x,y=57,26;v[y-3:y+28,x-4:x+160]=(10,12,26);v[y-2:y+27,x-3:x+159]=(22,28,50);txt(v,(x+2,y+3),'POUCH LEVEL',SK,(190,226,236))
    n=16
    for i in range(n):
        on=i<l*n-.02;cc=((84,214,190) if i<8 else (246,200,84) if i<12 else (240,72,84)) if on else (44,52,80);v[y+14:y+24,x+2+i*9:x+9+i*9]=cc
        if on:v[y+14:y+16,x+2+i*9:x+9+i*9]=np.minimum(255,np.array(cc)+50)
    rx=x+2+12*9-2;v[y+11:y+27,rx:rx+2]=(255,60,76)
    if l>.76 and int(t*2.2)%2==0:v[y-3:y-1,x-4:x+160]=(255,70,86);v[y+26:y+28,x-4:x+160]=(255,70,86)
# ---------- cut-away
CS,CX,CY=2.15,86.,170.
cp=lambda P:(np.array(P,float)-[CX,CY])*CS
SW=[(60,167),(80,163),(100,162),(118,166),(132,176),(142,192),(152,212),(159,232),(165,250),(167,262)]
SN=[(60,167),(80,163),(100,162),(118,166),(132,176),(142,192),(152,212),(159,236),(166,262),(172,296),(178,334),(174,372),(163,392),(150,408)]
SL=[(150,206),(143,198),(135,197),(133,208),(136,222),(140,245),(145,270),(150,298),(153,314),(148,330),(141,343)]
def along(P,u):P=np.array(P,float);s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];return np.array([np.interp(cl(u)*s[-1],s,P[:,0]),np.interp(cl(u)*s[-1],s,P[:,1])])
def dropl(im,p,r=4.):x,y=p;bub(im,x,y,r,.9);k=np.hypot(X-x,Y-y)<r-1;mix(im,k,(196,240,246),.45)
FL=hx('1c7a9c 38a6bc 66ccd2 9ce8e4 d0faf4 ffffff')
def fluid(im,S,lev,t,s=1.):
    """spit in the pouch: 0 empty, .75 = at the way into the windpipe, 1 = up to the mouth"""
    if lev<=.01:return
    V=S['V'];yv=np.interp(lev,[0,.75,1.],[270,203,184]);wv=yv+(.9*np.sin(S['U']*.5+t*5)+.5*np.sin(S['U']*.9-t*7))/s;k=S['E']&(V>wv)&(V<276)
    v=.52+.10*n2+.06*n1-.10*np.sin(X/5+Y/9+t*2)*.4+.16*np.exp(-(V-wv)/2.);im[k]=(im[k]*.08+rp(v,FL)[k]*.92).astype(np.uint8);k&=(V-wv)<1.6/s**.4;im[k]=(250,255,255)
    r=np.random.default_rng(3)
    for i in range(14):
        p=(t*r.uniform(.25,.5)+r.uniform())%1;yy=lp(268,yv+1,p);x0=np.interp(yy,[196,212,232,250,262],[144,152,159,165,167])+r.uniform(-5,5)
        q=((x0,yy)) if s==1. else cp((x0,yy));bub(im,q[0],q[1],(1.2+1.6*r.random())*(1 if s==1. else 1.7))
def wide(kind,t):
    im=DEEP.copy();d=SE['w'+kind];paste(im,d);return im,d
def widetube(t,lev,u,flow=0):
    im,d=wide('ea',t);fluid(im,d,lev,t);P=[along([(20,178),(46,170),(60,167),(80,163),(100,162),(118,166),(132,176),(142,192),(152,212),(159,232),(165,250),(167,262)],k) for k in np.linspace(0,u,60)];tubl(im,P,3)
    for i in range(8*flow):q=P[int((1-(t*.7+i/8)%1)*59)];cv2.circle(im,(int(q[0]),int(q[1])),1,(60,170,214),-1)
    return im
def swallow(im,t,t0,P,T=1.35,n=3,gap=.16,e=1.):
    for i in range(n):
        u=(t-t0-i*gap)/T
        if 0<u<e:dropl(im,along(P,u**.9),3.6-.5*i)
def ring(v,p,q,r=26,col=(255,226,110),th=2):
    if q<0:return
    R=int(r*(1.7-.7*ss(q,0,.25))+1.5*math.sin(q*7));x,y=int(p[0]),int(p[1]);cv2.circle(v,(x,y),R,(30,14,30),th+2);cv2.circle(v,(x,y),R,col,th)
def close(t,lev,tube=None,coil=0.,holes=0,flow=0):
    S=SE['c'];im=S['im'].copy();fluid(im,S,lev,t,CS)
    if tube is not None and tube>0:
        P=np.array([along([(120,150),(133,172),(143,193),(152,211),(160,232),(166,252),(167.5,265)],u) for u in np.linspace(0,tube,60)])
        if coil>0:
            n=int(46*coil)+2;a=np.linspace(0,1,46)[:n];e=[(166.3-2*q+(7.2-2.4*q)*math.sin(q*9.2),257.5-5*q+(7.4-2.4*q)*math.cos(q*9.2)) for q in a];P=np.r_[P,np.array(e)]
        Q=cp(P);m0=im.copy();tubl(im,Q,7);bad=~cv2.dilate((S['E']|S['P']).astype(np.uint8),np.ones((3,3))).astype(bool);im[bad]=m0[bad]
        if holes:
            for u in(.80,.86,.92,.97):q=Q[int(u*(len(Q)-1))];cv2.circle(im,(int(q[0])+1,int(q[1])),2,(16,40,66),-1)
        if flow:
            for i in range(9):u=1-(t*1.1+i/9)%1;q=Q[int(u*(len(Q)-1))];cv2.circle(im,(int(q[0]),int(q[1])),2,(60,170,214),-1);im[int(q[1])%H,int(q[0])%W]=(255,255,255)
    return im
# ---------- travelling down a pipe
VX,VY=np.meshgrid(np.arange(VW)-VW/2+.5,np.arange(VH)-190.);_b8=np.tile(B8,(61,35))[:VH,:VW];NT=noise(256,256,5,2)*.6+noise(256,256,2,9)*.4;NT=(NT+NT[:,::-1]+NT[::-1])/2
def pipe(t,go,D):
    cx,cy=10*math.sin(t*1.7),7*math.cos(t*2.1);x=VX-cx;y=VY-cy;th=np.arctan2(y,x);wob=1+.022*np.sin(th*3+t*2)+.014*np.sin(th*5-t*1.3);r=np.hypot(x,y*.92)/wob+1e-3;z=150/r;zz=z+go;dn=np.abs(np.angle(np.exp(1j*(th-np.pi/2))))
    tx=NT[(np.abs(zz)*38).astype(int)%256,((th+np.pi)/(2*np.pi)*255).astype(int)%256];lit=.60*np.exp(-z/3.0)+.10-.12*np.sin(th-.6)
    if 1:
        v=lit+.13*np.sin(th*7+.8*np.sin(zz*2.2)+tx)*.8+.08*np.sin(zz*5+tx)+.06*tx;v0=rp_(v,'26061a 54102e 8a2442 b84660 dc7682 f4aca4 ffdcd0')
        rd=dn<.40;w=rp_(lit*.9+.05*tx,'10101e 24243a 40405a 646480 9090a8');v0[rd]=w[rd];v0[(np.abs(dn-.40)<.022)]=(246,240,226);v0[(dn<.045)&((zz%1.)<.55)]=(255,214,84)
    return v0,z,zz,th,dn,r,x,y
def rp_(v,p):p=hx(p);return p[np.clip((np.clip(v,0,.99)*len(p)+_b8*.8).astype(int),0,len(p)-1)].astype(np.uint8)
def roadend(t,q):
    D=lp(4.6,1.02,ss(q,.0,1.05)**.9);v,z,zz,th,dn,r,x,y=pipe(t,(4.6-D),D);R=150/D;k=r<R
    u,w=x/R,y/R;row=np.floor((w+1)*4.5);f=(w+1)*4.5-row;g=(u*3.2+.5*(row%2))%1;mo=(f<.12)|(g<.07);nn=NT[((w+1)*60).astype(int)%256,((u+1)*60).astype(int)%256]
    l=.30+.42*np.exp(-D/3.2)-.18*(u+w)*.7-.18*(r/R)**4+.10*nn+.12*((f>.12)&(f<.28));b=rp_(l,'3a0a22 742038 a83c4e d8646c f2948c ffc8b4');m=rp_(l*.6,'26061a 54102e 7a2440 a04058');b[mo]=m[mo];v[k]=b[k];v[(r>=R)&(r<R+4)]=(34,6,26)
    if q>1.05:a=shake(q-1.05,7);v=np.roll(np.roll(v,int(a[0]),1),int(a[1]),0)
    return v
JN=[(134,196),(133,207),(136,222),(140,245),(145,270),(150,295),(160,300),(170,309),(177,327),(179,350),(174,374),(163,392),(152,408)]
def joinv(t,q):
    """air slips from the windpipe through the opening into the lower half"""
    im=close(t,level(t),1,1.);S=SE['c']
    for w in range(5):
        for j in range(5):
            u=(t*.55+w*.2-j*.012)%1;P=cp(along(JN,u));x,y=P[0]+3.4*math.sin(j*2.1+w),P[1]+2*math.cos(j*3.);bub(im,x,y,3.4-.3*j,.9)
    k=ss(q,.05,.4)*(.6+.4*math.sin(q*9));o=S['L']&(S['U']<166);e=(cv2.dilate(o.astype(np.uint8),np.ones((3,3)))>0)&~o&~S['lum'];mix(im,e,(255,220,110),k);return im
# ---------- front picture
def front(t,q):
    i=int(round(lp(0,12,ss(q,.05,1.0))));d=OG[i];im=NAVY.copy();l=d['lung'];g=(l['im']@np.array([.3,.59,.11]))/255.;k=l['m']&(BM8<.86);im[k]=rp(g*.62,'0a1232 142456 24407e 3c62a4 6a92c4 a4c4e0')[k];im[d['m']]=d['im'][d['m']];hot=(d['pid']==3)
    hl=ss(q,.1,.5);e=(cv2.dilate(hot.astype(np.uint8),np.ones((5,5)))>0)&~d['m'];im[e]=(255,214,96) if hl>.5 else im[e]
    T=np.r_[d['tr'],d['lo'][8:],d['st'][3:]];s=np.r_[0,np.cumsum(np.hypot(*np.diff(T,axis=0).T))]
    for w in range(4):
        for j in range(5):
            u=((t*.62+w*.25)%1)-j*.013
            if u>0:x=np.interp(u*s[-1],s,T[:,0])+2.2*math.sin(j*2.1);y=np.interp(u*s[-1],s,T[:,1]);cv2.circle(im,(int(x),int(y)),3,(20,50,90),-1);cv2.circle(im,(int(x),int(y)),2,(206,244,255),-1)
    return im,d
def xray(t):
    im=XR.copy();P=bez([(150,18),(150,60),(151,100),(152,132),(153,146)],24);a=np.linspace(0,1,24);co=np.array([(153-2*q+(8-2*q)*math.sin(q*9.2),138-4*q+(8-2*q)*math.cos(q*9.2)) for q in a]);q=np.r_[P,co]
    for w,cc in((4,(60,110,124)),(2,(244,255,255))):cv2.polylines(im,[np.round(q).astype(np.int32)],False,cc,w)
    txt(im,(249,208),'L',VT(32),(240,252,250),'mm');sc=(t*150)%700-60;mix(im,np.abs(Y-sc)<9,(190,240,240),.10);return im
def cot(t,q):
    im=WARM.copy();a=lp(0,30,ss(q,.10,.55));r=math.radians(a);im[402:]=rp(.40+.05*n2-.0016*(Y-402),'1a0e26 38203e 5c3450 8a5066')[402:]
    hinge=np.array([54.,330.]);ux=np.array([math.cos(r),-math.sin(r)]);uy=np.array([math.sin(r),math.cos(r)])
    f=lambda x,y:tuple(int(v) for v in hinge+ux*x+uy*y);poly=lambda p,cc,o=(24,14,40):(cv2.fillPoly(im,[np.array(p,np.int32)],cc),cv2.polylines(im,[np.array(p,np.int32)],True,o,2))
    for x in(64,236):poly([(x-4,352),(x+4,352),(x+4,440),(x-4,440)],(150,170,190));cv2.circle(im,(x,444),8,(40,44,70),-1);cv2.circle(im,(x,444),4,(170,180,196),-1)
    poly([(48,342),(252,342),(252,356),(48,356)],(196,212,224));cv2.line(im,(230,342),f(176,14),(120,140,160),5)
    poly([f(-6,0),f(196,0),f(196,16),f(-6,16)],(120,196,190));poly([f(-4,0),f(194,0),f(194,5),f(-4,5)],(226,246,240))
    d=fr(BB['cot'],t);h_,w_=d['m'].shape;A=cv2.getRotationMatrix2D((w_/2,h_/2),-90+a,1.);ctr=hinge+ux*97+uy*-34;A[0,2]+=ctr[0]-w_/2;A[1,2]+=ctr[1]-h_/2;b=cv2.warpAffine(d['im'],A,(W,H),flags=0);m=cv2.warpAffine(d['m'].astype(np.uint8),A,(W,H),flags=0)>0;im[m]=b[m]
    if q>.1:
        R=110;cv2.ellipse(im,(54,330),(R+34,R+34),0,-a,0,(30,14,40),5);cv2.ellipse(im,(54,330),(R+34,R+34),0,-a,0,(255,232,130),3);e=(54+(R+34)*math.cos(r),330-(R+34)*math.sin(r));cv2.fillPoly(im,[np.array([(e[0]-9,e[1]+5),(e[0]+7,e[1]+4),(e[0]-3,e[1]-12)],np.int32)],(255,232,130))
    return im
def wall(t,q):
    im=NAVY.copy();s=1 if (q*2.2)%1<.62 else 0;j=int(2*math.sin(t*70))*s;b,m=MI['wall']['base'];h,hm=MI['wall']['hs'];mm=m|hm
    for k in range(3):
        u=(q*1.6+k/3)%1;cv2.circle(im,(150,262),int(70+110*u),tuple(int(v) for v in np.array((255,200,110))*(1-u)+np.array((30,40,90))*u),3)
    im2=im.copy();shd(im2,m);im2[m]=b[m]
    hh=np.roll(np.roll(h,j,1),-3*s,0);h2=np.roll(np.roll(hm,j,1),-3*s,0);im2[h2]=hh[h2];return im2
def lamps(v,t):
    v[24:66,16:254]=(12,14,30);v[26:64,18:252]=(26,32,58)
    for x,a,s in((57,c['feed']+.5,'BUBBLES'),(135,c['choke'],'CHOKES'),(212,c['blue'],'TURNS BLUE')):
        on=t>=a;cc=(255,92,84) if on else (62,70,104);cv2.circle(v,(x,39),8,(8,8,20),-1);cv2.circle(v,(x,39),7,cc,-1);cv2.circle(v,(x-2,37),2,(255,230,220) if on else (110,120,150),-1);txt(v,(x,56),s,SK,(255,240,230) if on else (130,140,170),'mm')
def button(t,q):
    im=WARM.copy();im[:]=(im*.6).astype(np.uint8);k=(np.abs(X-150)<84)&(np.abs(Y-216)<104);shd(im,k);im[k]=rp(.72-.0012*(X-150)-.0012*(Y-216)+.03*n1,'5a6a80 8a9cb0 b8c8d4 dfe9ee f8fcfc')[k];p=ss(q,.10,.18)-.6*ss(q,.30,.40);r=np.hypot(X-150,Y-206);im[r<60]=(40,40,60)
    yy=206-8*(1-p);r2=np.hypot(X-150,(Y-yy));k=r2<52;im[(np.abs(X-150)<52)&(Y>yy)&(Y<212)&(r<52)]=(110,10,26);lit=.25*(q>.16);im[k]=rp(.50+lit-.0045*(X-150)-.0055*(Y-yy)-.12*(r2/52)**6+.02*n1,'5a0616 8e0e20 c41c2c ec4444 ff8468 ffd0b0')[k];cv2.circle(im,(150,int(yy)),52,(40,4,16),2)
    for i in range(4):u=(q*1.8+i/4)%1;R=int(64+90*u);q>.16 and cv2.circle(im,(150,206),R,(255,int(120+90*u),110),2)
    txt(im,(150,292),'HELP',VT(48),(40,50,70),'mm');glove(im,142+60*ss(q,.34,.6),204-8*(1-p)+46*(1-ss(q,-.02,.12))+40*ss(q,.34,.6),-14,1.);return im
def bottle(im,x,y,rot=0,key='bot',sc=1.):
    s=BB[key];h,w=s.shape[:2];A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x-w/2;A[1,2]+=y-h/2;a=cv2.warpAffine(s[...,:3],A,(W,H),flags=0);m=cv2.warpAffine(s[...,3],A,(W,H),flags=0)>0;shd(im,m,8,10);im[m]=a[m]
def phone(im,ox,oy,scr,sc=1.,flip=0):
    h=MI['hand'];x0,y0,x1,y1=[int(v) for v in h['box']];a=h['im'].copy();m=h['m'];s=np.zeros((H,W),bool);s[y0+8:y1-8,x0+5:x1-5]=1;s&=h['front'];z=cv2.resize(scr,(x1-x0-10,y1-y0-16),interpolation=0);a[s]=(14,16,28);s[:y0+14]=0;s[y1-14:]=0;s[:,:x0+10]=0;s[:,x1-10:]=0;t_=a.copy();t_[y0+8:y1-8,x0+5:x1-5]=z;a[s]=t_[s]
    sl=m&(X>250);a[sl]=rp(.55+.12*np.sin(Y/5)+.04*n1,'0c3a30 166050 2a8a70 58b898 a0e0c4')[sl]
    if flip:a=a[:,::-1];m=m[:,::-1]
    A=np.float32([[sc,0,ox],[0,sc,oy]]);a=cv2.warpAffine(a,A,(W,H),flags=0);m=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;shd(im,m,9,11);im[m]=a[m]
def baby_w(t):im=CLOTH.copy();paste(im,fr(BB['wide'],t));return im
# level the viewer follows
def level(t):
    if t<c['so']:return .0
    if t<c['tube']:return max(0,lp(.12,.76,ss(t,c['so'],c['spill']+.25)))+.10*ss(t,c['some'],c['some']+.8)-.02*math.sin(t*3)*(t>c['some'])
    return .84*(1-ss(t,c['suck']-.1,c['head']-.1))+.0
def frame(t):
    g=1;K=None
    if t<c['every']:
        im=face(t);v,p=view(im,*keys(t,[(0,(MX+18,256,1.34)),(1.2,(MX+16,268,1.46)),(c['every'],(MX+14,276,1.72))]));g=0
        LB(v,t,.06,c['blow']-.02,'1 HOUR OLD','',None,GRN);LB(v,t,c['blow'],c['every']-.1,'SHE KEEPS','BLOWING BUBBLES',None,RED)
    elif t<c['what']:
        q=t-c['every'];im=baby_w(t);lips(im,t,.42,154,185,0);im=(im*(1-.45*ss(q,0,.35))).astype(np.uint8);s,_=view(face(t),MX+22,264,1.25)
        phone(im,-46,lp(560,236,ss(q,.18,.55)),s,.62,1);phone(im,176,lp(560,250,ss(q,.32,.70)),s,.56);phone(im,lp(130,52,ss(q,0,.35)),lp(420,64,ss(q,0,.35)),s,.80)
        v,p=view(im,152,238+4*math.sin(t),1.12+.05*q);g=0;LB(v,t,c['every'],c['what']-.08,'EVERYONE REACHES','FOR A CAMERA',None,GOLD)
    elif t<c['norm']:
        q=t-c['what'];im=CLOTH.copy();im[:]=(im*.62).astype(np.uint8);i=min(4,int(q/.17));
        if 1.12<q<1.22:i=5
        put(im,MU['fr'][i],MU['m'],150,276+1.4*math.sin(t*2.3),1.);phone(im,30,lp(250,560,ss(q,.05,.75)),baby_s(t),.86)
        v,p=view(im,150,lp(206,196,ss(q,0,1.4)),lp(1.16,1.42,ss(q,0,1.4)));g=0;LB(v,t,c['what'],c['norm']-.08,'WHAT IS SHE','TELLING THEM?',None,RED)
    elif t<c['cant']:
        im,_=wide('no',t);q=t-c['norm'];swallow(im,t,c['norm']+.10,SN,1.25,4,.10);v,p=view(im,*keys(q,[(0,(126,212,1.45)),(.35,(130,214,1.45)),(1.15,(146,330,1.45)),(1.7,(146,330,1.40))]));g=0
        if q>1.2:ring(v,p(150,406),q-1.2,24,(120,240,190))
        LB(v,t,c['norm'],c['cant']-.06,'EVERY NEWBORN','SWALLOWS SPIT',None,GRN)
    elif t<c['road']:
        im,_=wide('ea',t);q=t-c['cant'];swallow(im,t,c['food']+.05,SW,2.2,4,.17,.99);k=ss(t,c['ends']-.6,c['ends']+.35)
        v,p=view(im,*keys(t,[(c['cant'],(130,200,1.20)),(c['food'],(124,196,1.55)),(c['food']+1.2,(140,206,1.9)),(c['ends']+.15,(158,240,2.5)),(c['road'],(160,244,2.7))]));g=0
        if t>c['ends']+.08:ring(v,p(167,266),t-c['ends']-.08,44)
        LB(v,t,c['cant'],c['food']-.05,"SHE CAN'T",'',None,RED);LB(v,t,c['food'],c['ends']-.06,'HER FOOD PIPE','GOES A LITTLE WAY',None,GOLD);LB(v,t,c['ends'],c['road']-.08,'AND JUST ENDS','',p(165,274) if t>c['ends']+.2 else None,RED)
    elif t<c['so']:
        v=roadend(t,t-c['road']);g=0;LB(v,t,c['road'],c['so']-.08,'LIKE A ROAD WITH','A WALL ACROSS IT',None,GOLD)
    elif t<c['some']:
        im=close(t,level(t));q=t-c['so']
        for i in range(8):
            u=(q-.0-.27*i)/.45
            if 0<u<1:dropl(im,cp(lp(np.array([141,184]),np.array([158+3*math.sin(i*3),lp(262,206,ss(t,c['so'],c['spill']))]),u**1.6)),5)
        v,p=view(im,*keys(t,[(c['so'],(168,190,1.36)),(c['spill'],(156,178,1.46)),(c['some'],(138,166,1.62))]));LB(v,t,c['so'],c['spill']-.05,'THE SPIT FILLS','THAT POUCH',None,CY_);LB(v,t,c['spill'],c['some']-.08,'AND SPILLS OVER','',None,RED)
    elif t<c['slip']:
        im,d=wide('ea',t);fluid(im,d,1.,t);k=ss(t,c['some'],c['some']+.5);m0=im.copy()
        for i in range(12):u=(t*1.3+i/12)%1;q_=along([(139,184),(128,171),(112,163),(90,162),(70,165),(59,168)],u);bub(im,q_[0],q_[1]+math.sin(i*4),2.0)
        r=(t-c['some'])
        for i in range(4):u=(r*1.1+i*.27)%1;bub(im,53-20*u-2*i,170-14*u+5*math.sin(i*2),(3+6*u)*(1 if r>.1 else .3))
        bub(im,56,165,4+8*((r*1.4)%1));v,p=view(im,*keys(t,[(c['some'],(100,190,1.75)),(c['slip'],(94,184,2.1))]));LB(v,t,c['some'],c['slip']-.08,'SOME COMES OUT','AS BUBBLES',None,CY_)
    elif t<c['nurse']:
        im=close(t,level(t));q=t-c['slip']
        for i in range(9):
            u=(q-.05-.19*i)/1.25
            if 0<u<1:dropl(im,cp(along(SL,u**1.1)),5.2-(i%3)*.8)
        v,p=view(im,*keys(t,[(c['slip'],(118,152,1.75)),(c['wind'],(116,160,1.75)),(c['nurse'],(130,262,1.45))]));LB(v,t,c['slip'],c['wind']-.05,'SOME SLIPS','NEXT DOOR',None,GOLD);LB(v,t,c['wind'],c['nurse']-.08,'INTO HER','WINDPIPE',p(*cp((146,280))),RED)
    elif t<c['stops']:
        q=t-c['nurse'];im=face(t,1,0,0);k=ss(q,.0,1.5);hx_,hy_=lp(262,176,k),lp(262,262,k)-8*math.sin(k*math.pi);pts=bez([(MX+2,MY+1),(lp(MX,hx_,.4),MY-26),(hx_,hy_),(hx_+44,hy_+16),(310,hy_+70)],26);tubl(im,pts,6)
        for j in range(0,26):
            if j%4==0:u=(j/26-q*.35)%1;a=pts[int(u*25)];cv2.circle(im,(int(a[0]),int(a[1])),1,(120,60,30),-1)
        glove(im,hx_-3,hy_,2,.95);v,p=view(im,*keys(q,[(0,(150,262,1.14)),(1.7,(146,268,1.38))]));LB(v,t,c['nurse'],c['stops']-.08,'A NURSE PASSES','A SOFT TUBE',None,GRN)
    elif t<c['xray']:
        h0=c['hit']+.02;u=lp(.35,1,ss(t,c['stops']-.05,h0)**1.0);co=.62*ss(t,h0+.05,h0+.5)+.38*ss(t,c['isnt'],c['isnt']+.5);b=0
        if c['push']<t<c['no']:b=.03*math.sin((t-c['push'])*22)
        im=close(t,level(t),u,cl(co+b));sx,sy=shake(t-h0,6);v,p=view(im,*[a+b_ for a,b_ in zip(keys(t,[(c['stops'],(168,170,1.40)),(c['push'],(172,200,1.50)),(c['isnt'],(172,206,1.55)),(c['found'],(176,204,1.75)),(c['xray'],(178,206,1.95))]),(sx,sy,0))])
        if h0<t<c['push']:ring(v,p(*cp((167,268))),t-h0,34,(255,110,100))
        if t>c['found']:ring(v,p(*cp((167,270))),t-c['found'],40,(255,226,110))
        LB(v,t,c['stops'],c['push']-.04,'IT STOPS','',None,RED)
        if c['push']<=t<c['isnt']-.02:
            bx=card(v,t-c['push'],'PUSH','HARDER?',334)
            if t>c['no']:cross(v,t-c['no'],*bx)
        LB(v,t,c['isnt'],c['found']-.05,'THE TUBE','IS NOT STUCK',None,GRN);LB(v,t,c['found'],c['xray']-.08,'IT HAS JUST','FOUND THE WALL',None,GOLD)
    elif t<c['bot']:
        v,p=view(xray(t),*keys(t,[(c['xray'],(150,178,1.18)),(c['low'],(151,150,1.62)),(c['low']+.55,(176,292,1.62)),(c['how'],(186,300,1.75)),(c['bot'],(190,300,2.0))]))
        if t<c['low']:ring(v,p(153,138),t-c['xray']-.25,26,(255,226,110))
        if t>c['air']-.15:ring(v,p(196,298),t-c['air']+.15,58,(255,226,110))
        LB(v,t,c['xray'],c['low']-.05,'NOW AN X-RAY','',None,CY_);LB(v,t,c['low'],c['air']-.05,'LOOK LOWER','',None,GOLD);LB(v,t,c['air'],c['how']-.05,'THERE IS AIR','IN HER STOMACH',None,RED);LB(v,t,c['how'],c['bot']-.06,'HOW DID IT','GET THERE?',None,RED)
    elif t<c['bot']+DW:
        q=t-c['bot'];v,p=view(joinv(t,q),*keys(q,[(0,(128,150,1.7)),(.75,(150,286,2.1)),(1.2,(158,290,2.2))]));ring(v,p(*cp((157,300))),q-.45,32);LB(v,t,c['bot'],c['bot']+DW-.05,'DOWN HER WINDPIPE','A SIDE OPENING',None,GOLD)
    elif t<c['milk']:
        q=t-c['bot']-DW;im,d=front(t,q);v,p=view(im,*keys(q,[(0,(150,262,1.12)),(.8,(152,276,1.16)),(2.,(156,284,1.24))]));ring(v,p(*d['lo'][6]),q-.35,24);LB(v,t,c['bot']+DW,c['milk']-.08,'LOWER HALF JOINS','HER WINDPIPE',None,GOLD)
    elif t<c['tube']:
        q=t-c['milk'];im=WARM.copy();bottle(im,150,250+3*math.sin(t*5),lp(-26,-8,ss(q,0,.4)),sc=1.35);v,p=view(im,150,246,lp(1.15,1.28,ss(q,0,.7)));cross(v,q-.16,62,96,146,236) if q>.16 else 0;LB(v,t,c['milk'],c['tube']-.08,'SO NO MILK','',None,RED)
    elif t<c['head']:
        w=t<c['suck']-.1
        if w:v,p=view(widetube(t,level(t),lp(.12,1,ss(t,c['tube'],c['tube']+.6))),lp(112,130,ss(t,c['tube'],c['suck'])),204,lp(1.55,1.7,ss(t,c['tube'],c['suck'])))
        else:v,p=view(close(t,level(t),.965,0,1,1),*keys(t,[(c['suck']-.1,(172,170,1.42)),(c['head'],(178,196,1.66))]))
        LB(v,t,c['tube'],c['suck']-.05,'A TUBE IN','THE POUCH',None,GRN);LB(v,t,c['suck'],c['head']-.08,'GENTLE SUCTION',"THAT DOESN'T STOP",None,GRN)
    elif t<c['call']:
        im=cot(t,t-c['head']);v,p=view(im,150,284,1.14);LB(v,t,c['head'],c['call']-.05,'HEAD UP','',None,GRN)
    elif t<c['feed']:
        q=t-c['call'];v,p=view(wall(t,q),150,266,lp(1.11,1.22,ss(q,0,.8)));LB(v,t,c['call'],c['feed']-.08,'CALL THE SURGEON','',None,RED)
    elif t<c['get']:
        q=t-c['feed'];im=face(t,1,0,t<c['stop']);a=ss(t,c['feed']+.5,c['at']+.2);b=ss(t,c['stop']+.42,c['stop']+.85);bottle(im,lp(330,222,a)+150*b,lp(330,336,a)+60*b,0,'botd',.92)
        v,p=view(im,*keys(t,[(c['feed'],(140,250,1.14)),(c['stop'],(148,262,1.32)),(c['get'],(138,262,1.24))]));lamps(v,t);g=0
        if c['stop']<=t:(lambda P:cross(v,t-c['stop']-.02,P[0]-42,P[1]-42,84,84))([int(z) for z in p(214,330)]) if t<c['stop']+.42 else 0
        LB(v,t,c['feed'],c['choke']-.3,'A BABY','WHO BUBBLES',None,RED);LB(v,t,c['choke']-.25,c['at']-.05,'THEN CHOKES','OR TURNS BLUE',None,RED);LB(v,t,c['at'],c['stop']-.05,'AT HER','FIRST FEED?',None,RED);LB(v,t,c['stop'],c['get']-.08,'STOP THE FEED','',None,RED)
    elif t<c['empty']:
        v,p=view(button(t,t-c['get']),150,240,1.16);g=0;LB(v,t,c['get'],c['empty']-.08,'GET HELP','',None,RED)
    elif t<c['calm']:
        im=widetube(t,0,1,1);v,p=view(im,*keys(t,[(c['empty'],(150,226,2.3)),(c['calm'],(118,196,1.35))]));LB(v,t,c['empty'],c['calm']-.08,'THE POUCH','IS EMPTY',None,GRN)
    else:
        im=face(t,0,1);v,p=view(im,*keys(t,[(c['calm'],(150,290,1.12)),(c['sight'],(MX+30,276,1.24)),(DUR,(MX+18,256,1.34))]));LB(v,t,c['calm'],c['sight']-.05,'SHE IS BREATHING','QUIETLY',None,GRN);LB(v,t,c['sight'],DUR-.35,'NOT A BUBBLE','IN SIGHT',None,GRN)
    if g:gauge(v,cl(level(t)),t)
    return cuts(v,t,C,CUTS)
baby_s=lambda t:view(face(t),MX+22,264,1.25)[0]
CY_=(50,150,220);DW=.98
C['front']=C['bot']+DW
C['suck2']=C['suck']-.1
CUTS=['suck2','every','what','norm','cant','road','so','some','slip','nurse','stops','xray','bot','front','milk','tube','head','call','feed','get','empty','calm']
if __name__=='__main__':main('blindpouch',frame,DUR,sys.argv)
