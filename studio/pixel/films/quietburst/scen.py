"""places: the fluid space under the skull, a vessel, the head in profile, the hearing nerve, his room, the booth, the two syringes"""
from man import *
_X,_Y=X_,Y_
PLUM_=hx('0c0718 170d2c 241542 34205a 4a2f76 644692')
# ================================================================ the fluid space (canvas 440 x 700)
WW,WH=440,700
def _world():
    Y,X=np.mgrid[0:WH,0:WW].astype(float);n1,n2,n3=noise(WH,WW,1.4,3),noise(WH,WW,5,4),noise(WH,WW,18,5);im=np.zeros((WH,WW,3),np.uint8);m=np.zeros((WH,WW),bool)
    b0=104+5*np.sin(X/61.)+2*np.sin(X/23.);d0=b0+24+2*np.sin(X/37.+1);a0=d0+9+3*np.sin(X/29.)
    BN=hx('2c2230 58465a 86707c b09a98 d2c0b0 eaddca fbf5e8')
    k=Y<b0;w=np.minimum(np.abs(noise(WH,WW,9,8)),np.abs(noise(WH,WW,9,9)));hole=k&(Y<b0-20)&(w>.24);im[k]=rp(.66+.06*n1+.07*n3+.10*(Y>b0-7),BN)[k];im[hole]=rp(.40+.10*n2,hx('1c0c1e 3a1630 5e2440 863a52 a85866'))[hole];e=hole&(w<.31);im[e]=(30,12,30);im[k&(np.abs(Y-b0)<1.4)]=(24,12,26)
    k=(Y>=b0)&(Y<d0);im[k]=rp(.58+.12*np.sin((Y*1.0-b0*.6)*1.3+n2*.8)+.05*n1-.012*(Y-b0),hx('3a2638 6a4a5c 9a7480 c29c98 e0c2b0 f6e4d2'))[k];im[np.abs(Y-d0)<1.3]=(34,14,32)
    k=(Y>=d0)&(Y<a0);im[k]=rp(.60+.10*n1+.10*np.sin(X/5.+n2),hx('301a5c 4e3088 7450ae 9c7ccc c6b0e6'))[k];im[np.abs(Y-a0)<1.2]=(20,10,40);m|=Y<a0+1.2
    T=np.zeros((WH,WW),np.uint8);r=np.random.default_rng(6)   # web strands from the thin layer down to the brain
    for i in range(15):
        x=12+i*30+r.uniform(-8,8);p=bez([(x,140),(x+r.uniform(-26,26),230),(x+r.uniform(-26,26),360),(x+r.uniform(-16,16),510)],40).astype(np.int32);cv2.polylines(T,[p],False,1,2 if i%3==0 else 1)
        for j in range(3):q=p[r.integers(5,34)];cv2.polylines(T,[bez([q,(q[0]+r.uniform(10,20),q[1]+14),(q[0]+30,q[1]+r.uniform(-20,40))],12).astype(np.int32)],False,1,1)
    t_=(T>0)&~m;o=(cv2.dilate(T,np.ones((3,3)))>0)&~m&~t_
    ed=.30*np.exp(-np.clip(Y-a0,0,99)/9.)
    # brain surface strip: folds, pia with fine vessels, grey matter with cells
    H2=330;Y2,X2=np.mgrid[0:H2,0:WW].astype(float);top=30+17*np.sin(X2/38.)+7*np.sin(X2/17.+1)+26*np.exp(-((X2-118)/11.)**2)+30*np.exp(-((X2-318)/12.)**2);cm=Y2>top;D=Y2-top;q1,q2=noise(H2,WW,1.5,13),noise(H2,WW,6,14)
    gy=cv2.GaussianBlur(top.astype(np.float32),(0,0),3);sl=np.gradient(gy,axis=1);ci=rp(.70-.0022*D-.16*np.clip(sl,-1,1)+.05*q1+.05*q2+.16*np.exp(-D/6.),hx('401432 682446 94405c ba6072 d6868a ecaca2 fbd4c2'))
    r=np.random.default_rng(3)
    for i in range(170):   # nerve cells
        x,y=r.integers(4,WW-4),r.integers(40,H2-6)
        if D[y,x]<16:continue
        s=r.uniform(2.6,4.6);P=np.array([(x,y-s*1.9),(x-s,y+s),(x+s,y+s)],np.int32);cv2.line(ci,(x,int(y-s)),(x,int(y-s*4)),(120,44,84),1);cv2.fillPoly(ci,[P],(104,40,92));cv2.circle(ci,(x,y),1,(236,196,220),-1)
    for i in range(9):     # surface vessels
        x=r.integers(10,WW-60);xs=np.arange(x,x+r.integers(40,90));xs=xs[xs<WW];ys=top[0,xs]+4+3*np.sin(xs/7.+i);cv2.polylines(ci,[np.stack([xs,ys],1).astype(np.int32)],False,(120,16,40),3);cv2.polylines(ci,[np.stack([xs,ys],1).astype(np.int32)],False,(226,74,78),1)
    e=cm&(D<2.2);ci[e]=(255,226,214);e=(D>-1.8)&(D<=0);ci[e]=(44,10,40);cm|=e
    return im,m,t_,o,ed,ci,cm
WI,WM,WT,WO,WED,CIM,CM=_world()
CY0=462   # where the brain strip starts when calm
# the vessel: wall cells on both sides that can pull apart
VY,VR,SEG=246,31,55
def _vess(g):
    im=np.zeros((110,WW,3),np.uint8);m=np.zeros((110,WW),bool);Y,X=np.mgrid[0:110,0:WW].astype(float);c=55;n=noise(110,WW,3,4)
    lu=np.abs(Y-c)<VR;im[lu]=rp(.42+.09*n-.30*((Y-c)/VR)**2,hx('22040e 44081c 6e1028 98202e bc3a36'))[lu];m|=lu
    for s in(-1,1):
        for j in range(-1,9):
            cx=j*SEG+(27 if s>0 else 0)+14;L=SEG/2-1.0-13.*g;u=(X-cx)/L;v=(Y-(c+s*(VR+5)))/(8.5-1.5*g);d=np.abs(u)**4+np.abs(v)**2.4;k=d<1;o=(d<1.35)&~k;im[o]=(36,6,24);m|=o|k;im[k]=rp(.64-.18*v*1.-.10*u+.05*noise(110,WW,1.2,j+9)-.2*d,hx('5c1430 922844 c24a56 e4786c f6aa8c ffdcbc'))[k]
            q=((u)/.30)**2+(v/.55)**2<1;im[q]=rp(.55-.25*v-.2*u,hx('2e1450 50287e 7a4aa8 a87cd0'))[q]
    return im,m
VS=[_vess(i/5) for i in range(6)]
RCS=[]
for i in range(4):
    a,b=ball_(7.2-.5*i,hx('5c0a18 98141e ce2c2c ee5a46 ff9a7c'),(40,2,12));n=a.shape[0];y,x=np.mgrid[0:n,0:n]-n//2;k=(x/3.2)**2+(y/2.6)**2<1;a[k]=(136,18,30);RCS.append((a,b))
_r=np.random.default_rng(9);RCP=[(_r.uniform(0,480),_r.uniform(-20,20),_r.uniform(.8,1.2),int(_r.integers(4))) for _ in range(34)]
GP=[(66,205,.4),(172,176,-.7),(300,188,.9),(392,170,-.3),(36,330,1.1),(118,318,-.5),(206,338,.3),(292,316,-1.),(372,340,.6),(70,408,-.2),(160,404,.9),(250,412,-.6),(338,404,.2),(412,412,1.2),(236,176,.1),(20,252,.5)]
GP=[(x,y if abs(y-VY)>58 else y+80,r) for x,y,r in GP]
def world(t,cxyz,hot=0.,sw=0.,gap=0.,cool=0.,vess=True,hotb=None):
    """painted canvas; germs etc are added by the caller. returns im, view box"""
    cx,cy,z=cxyz;a,b=VW/z/2+4,VH/z/2+4;cx=cl(cx,a,WW-a);cy=cl(cy,b,WH-b);box=(max(0,cx-a),max(0,cy-b),min(WW,cx+a),min(WH,cy+b));im=WI.copy();fluid(im,box,t,hot,~WM,cool,.42,WED);im[WO]=(im[WO]*.55).astype(np.uint8);im[WT]=(im[WT]*.35+np.array([206,214,196])*.65).astype(np.uint8)
    if vess:
        a,m=VS[int(round(cl(gap)*5))];y0=VY-55;q=im[y0:y0+110];q[m]=a[m]
        for x,y,v,i in RCP:blit(im,*RCS[i],(x+t*46*v)%480-20,VY+y+1.5*math.sin(t*3+x))
    return im
def cortex(im,t,sw=0.,pulse=0.,flush=0.):
    y0=int(round(CY0-sw*118-pulse*3));h=min(CM.shape[0],WH-y0);q=im[y0:y0+h];m=CM[:h];c=CIM[:h]
    if flush>0:c=np.clip(c*np.array([1+.06*flush,1-.16*flush,1-.18*flush])+np.array([10,0,0])*flush,0,255).astype(np.uint8)
    sh=np.roll(m,-5,0)&~m;q[sh]=(q[sh]*.6).astype(np.uint8);q[m]=c[m];return y0
def leak(im,t,k,seed=3):
    """fluid pushes out between the wall cells"""
    r=np.random.default_rng(seed)
    for s in(-1,1):
        for j in range(8):
            gx=j*SEG+(27 if s>0 else 0)+14+SEG/2
            for i in range(5):
                p=(t*r.uniform(.8,1.2)+i/5+r.uniform())%1;f=r.uniform(-1,1);rr=int(4.6*(1-p)+1.5)
                if r.uniform()<k and p<.95:x,y=int(gx+f*34*p),int(VY+s*(VR-4+62*p));cv2.circle(im,(x,y),rr+1,(120,40,10),-1);cv2.circle(im,(x,y),rr,(255,196,96),-1);cv2.circle(im,(x-1,y-1),max(1,rr//2),(255,238,180),-1)
# ================================================================ head in profile (400 x 560)
HD=pk('head')
def _head():
    b,h=HD['b'],HD['h'];HH,HW=b['m'].shape;Y,X=np.mgrid[0:HH,0:HW].astype(float);bm=b['m'];s=b['view']['s'];yb=lambda y:b['view']['h']/2-(y-b['view']['c'][1])*s
    n=61;K=cv2.getStructuringElement(2,(n,n));cl_=cv2.morphologyEx(cv2.copyMakeBorder(bm.astype(np.uint8),70,70,70,70,cv2.BORDER_CONSTANT),cv2.MORPH_CLOSE,K)[70:-70,70:-70];cl_=(cv2.GaussianBlur(cl_.astype(np.float32),(0,0),3)>.5).astype(np.uint8)
    cav=cv2.dilate(cl_,cv2.getStructuringElement(2,(15,15)))>0;sk=(cv2.dilate(cl_,cv2.getStructuringElement(2,(37,37)))>0)&~cav
    ys,xs=np.nonzero(bm);yl=ys.max();sx=xs[ys>yl-4].mean();stem=(np.abs(X-sx)<11)&(Y>yl-14)&(Y<yl+90)   # way out for the stem
    cav=cav&((Y<yl+2)|(np.abs(X-sx)<11));cord=(np.abs(X-sx+(Y-yl)*.10)<6)&(Y>=yl-2);chan=(np.abs(X-sx+(Y-yl)*.10)<10)&(Y>=yl-2)
    gy=(h['im']@np.array([.3,.59,.11]))/255.;hair=h['pid']==1;shirt=h['pid']==2;im=np.zeros((HH,HW,3),np.uint8);n1=noise(HH,HW,24,3)
    im[:]=rp(.30+.10*n1+.22*np.exp(-((X-210)**2+(Y-220)**2)/26000.),PLUM_,.9)
    m=h['m'];v=np.where(hair,.16+gy*.9,.10+gy*.62);sk1=hx('101238 1a2256 283a7c 3c5aa2 5a82c2 84aedc b8d8f0');im[m]=rp(v,sk1)[m];im[shirt]=rp(.10+gy*.72,hx('18323e 245262 387a86 5aa2a6 8ac8c2 c4ece0'))[shirt];e=(cv2.dilate(m.astype(np.uint8),np.ones((5,5)))>0)&~m;im[e]=(120,196,232)
    ch=chan&m;im[ch]=(8,60,62);k=cord&m;im[k]=rp(.62-.05*(X-sx+(Y-yl)*.1),hx('64360e a06c2c d2a458 f4d698'))[k]
    sk&=~(chan&(Y>yl-20));sk&=~((np.abs(X-sx)<10)&(Y>yl-12));bv=cv2.GaussianBlur(sk.astype(np.float32),(0,0),2.5);gyy,gxx=np.gradient(bv);w=noise(HH,HW,1.5,5);im[sk]=rp(.70-1.6*(-gxx-gyy)*-1*1.+.07*w-.14*(w<-1.4),hx('3c2c3c 6e5a62 a28e88 ccbca6 e8dcc4 fbf5e4'))[sk];e=((cv2.dilate(sk.astype(np.uint8),np.ones((3,3)))>0)&~sk);im[e]=(26,12,30)
    return im,cav,b['im'],bm,(xs.mean(),ys.min()*.45+yl*.55)
HB_,HCAV,HBI,HBM,HBC=_head()
HTOP=np.arange(560)[:,None]*np.ones((1,400))<np.nonzero(HBM)[0].max()-26
HED=cv2.distanceTransform((~HCAV).astype(np.uint8),2,3)
def head(t,hot=0.,sw=0.,germs=0,glow=0.,pulse=True,cool=0.):
    """sw 0..1: the brain swells until the fluid ring is gone"""
    im=HB_.copy();Z=im.copy();ys,xs=np.nonzero(HCAV);fluid(im,(xs.min(),ys.min(),xs.max()+1,ys.max()+1),t,hot,HCAV,cool,.52);sc=.985+.085*sw+(.006*math.sin(t*2*math.pi*1.25) if pulse else 0);A=np.float32([[sc,0,HBC[0]*(1-sc)],[0,sc,HBC[1]*(1-sc)]]);s=(im.shape[1],im.shape[0]);a=cv2.warpAffine(HBI,A,s,flags=0);m=(cv2.warpAffine(HBM.astype(np.uint8),A,s,flags=0)>0)&HCAV
    if sw>0:a=np.clip(a*np.array([1+.05*sw,1-.20*sw,1-.20*sw])+np.array([14,0,0])*sw,0,255).astype(np.uint8)
    e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&HCAV;im[e]=(40,10,36);im[m]=a[m]
    if germs:
        for i,(x,y,r) in enumerate(HGP[:germs]):blit(im,*GT.f[int((r+t*.4)*5)%NR],x+1.2*math.sin(t*2+i),y+1.2*math.cos(t*1.7+i))
    if glow>0:
        k=(HED>0)&(HED<16)&HTOP&((B8[(np.arange(560)%8)[:,None],(np.arange(400)%8)[None]]+.5)<glow*.55*(1-HED/16));im[k]=np.clip(im[k]*.4+(np.array([255,150,70]) if hot>.3 else np.array([110,255,200]))*.6,0,255).astype(np.uint8)
    return im
GT=G(4.0,6)
def _hgp():
    a=(cv2.erode(HCAV.astype(np.uint8),np.ones((5,5)))>0)&~(cv2.dilate(HBM.astype(np.uint8),np.ones((5,5)))>0);ys,xs=np.nonzero(a);r=np.random.default_rng(4);o=[]
    for _ in range(4000):
        i=r.integers(len(ys));p=(xs[i],ys[i])
        if all((p[0]-q[0])**2+(p[1]-q[1])**2>150 for q in o):o.append((*p,r.uniform(0,3)))
        if len(o)>=44:break
    return o
HGP=_hgp()
# ================================================================ close brain for the hook (420 x 520 sprite)
BIG=pk('big')
def hookbg(t,hot=0.,dx=-26,dy=52,k=1.):
    im=np.zeros((H,W,3),np.uint8);fluid(im,(0,0,W,H),t,hot,None,0,.40);sc=1.+.016*math.sin(t*2*math.pi*1.3)*k;A=np.float32([[sc,0,dx+130*(1-sc)],[0,sc,dy+330*(1-sc)]]);a=cv2.warpAffine(BIG['im'],A,(W,H),flags=0);m=cv2.warpAffine(BIG['m'].astype(np.uint8),A,(W,H),flags=0)>0;s=np.roll(np.roll(m,-7,0),6,1);im[s]=(im[s]*.55).astype(np.uint8);e=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[e]=(40,8,36);im[m]=a[m];return im,m
# ================================================================ the hearing nerve: ear -> nerve -> brain stem (1130 x 520)
EAR=pk('ear');STEM=pk('stem');NW=1130
def _nerve():
    im=np.zeros((520,NW,3),np.uint8);e=EAR['bg'].copy();e[110:410,376:566]=EAR['fr'][4];Y,X=np.mgrid[0:520,0:NW].astype(float);edge=742+10*np.sin(Y/33.)+5*np.sin(Y/13.)-46*np.exp(-((Y-398)/24.)**2);im[:,:760]=e;pet=X<edge
    sm=np.zeros((520,NW),bool);S_=np.zeros((520,NW,3),np.uint8);x0,y0=712,132;h=520-y0;S_[y0:,x0:x0+418]=STEM['im'][:h,:418];sm[y0:,x0:x0+418]=STEM['m'][:h,:418];sm&=X>edge+34;fl=~pet&~sm;im[sm]=S_[sm];eg=(cv2.dilate(sm.astype(np.uint8),np.ones((3,3)))>0)&~sm&~pet;fl&=~eg;im[eg]=(40,12,36)
    d=np.abs(X-edge);k=(d<3.4)&pet;im[k]=(226,196,190);k=(X>edge-5)&(X<edge-3.4);im[k]=(40,18,40);k=(X>=edge)&(X<edge+1.6);im[k]=(34,14,34);fl&=~k
    return im,fl
NIM,NFL=_nerve()
NPT=np.concatenate([bez([(632,302),(660,364),(700,392),(748,400)],50),bez([(748,400),(790,408),(806,384),(842,398)],50)[1:]])   # hearing nerve, inner ear to the stem
NPAL=hx('4a2806 7e4a0c b47818 dea630 f6cc5c ffe89c');NDEAD=hx('241e2c 3e3646 5c5262 7c7080 9a8e9a b8aeb4')
from earsec import tubeh,litv
_x0,_y0=640,330
def _nv():
    P=NPT[int(.20*99):]-np.array([_x0,_y0]);h=tubeh(P,np.linspace(15,12,len(P)),(150,230));Y,X=np.mgrid[0:150,0:230].astype(float);v=litv(h,.42,1.,.12*np.sin((Y-X*.12)*1.25+.8*noise(150,230,6,2)));m=h>.6;q=np.stack([X,Y],-1).reshape(-1,1,2)-P[None];d=np.hypot(q[...,0],q[...,1]).argmin(1).reshape(150,230)/len(P);o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;return v,m,o,d
NV,NM_,NO,ND_=_nv()
def nerve(t,hot=0.,sig=1.,sick=0.,germs=0):
    """sig: how much sound still runs along the nerve"""
    im=NIM.copy();fluid(im,(680,0,NW,520),t,hot,NFL,0,.44);r=im[_y0:_y0+150,_x0:_x0+230];r[NO]=(30,12,22);a=rp(NV,NPAL);k=(B8[(np.arange(150)%8)[:,None],(np.arange(230)%8)[None]]+.5)<sick;a=np.where(k[...,None],rp(NV,NDEAD),a);r[NM_]=a[NM_]
    if sick>0:
        n=NM_&(B8[(np.arange(150)%8)[:,None],(np.arange(230)%8)[None]]+.5<.5*sick*(1-.5*sick))&(ND_>.45);r[n]=(214,60,40)
    if sig>.02:
        for j in range(4):
            p=(t*.95+j/4)%1.;g=np.exp(-((ND_-p)/.036)**2)*sig;n=NM_&(g>B8[(np.arange(150)%8)[:,None],(np.arange(230)%8)[None]]*.8+.45);r[n]=(255,252,220)
    if germs:
        for i,(x,y,a) in enumerate(((776,330,.4),(800,300,-.6),(770,452,1.),(792,474,.2),(764,250,-.3),(786,220,.8),(768,180,.1),(806,140,.6),(782,96,-.8),(832,66,.4),(900,90,.2),(980,70,-.4))[:germs]):GS_.draw(im,x+3*math.sin(t*1.7+i),y+3*math.cos(t*1.4+i),a+.3*math.sin(t+i))
    return im
def earpulse(im,t,sig):
    """rings of sound inside the shell"""
    P=EAR['P']
    for j in range(5):
        p=(t*.55+j/5)%1;x,y=P[int(p*(len(P)-1))]
        if sig>.05:cv2.circle(im,(int(x),int(y)),int(4+2*sig),(255,240,150),-1);cv2.circle(im,(int(x),int(y)),int(6+3*sig),(255,206,90),1)
# ================================================================ his room at night
def _room():
    n=noise(H,W,20,3);im=rp(.40+.10*n+.05*noise(H,W,1.2,5)-.10*_Y/H,hx('100a22 1c1236 2c1d50 3e2c6a 544088'),.9);r=np.random.default_rng(3)
    for x in range(0,W,30):im[:,x:x+1]=(im[:,x:x+1]*.72).astype(np.uint8)
    x0,y0,x1,y1=206,26,296,170;im[y0-7:y1+7,x0-7:x1+7]=(22,14,34);im[y0-5:y1+5,x0-5:x1+5]=(96,84,130);Yy=np.linspace(0,1,y1-y0)[:,None]*np.ones((1,x1-x0));im[y0:y1,x0:x1]=rp(.2+.5*Yy,hx('050a22 0a1638 122650 20406e 386088'),.9)
    for i in range(16):x=x0+i*6;h=int(r.integers(14,58));im[y1-h:y1,x:x+6]=(12,14,34);[im.__setitem__((slice(y1-h+4+j*6,y1-h+6+j*6),slice(x+2,x+4)),(255,206,110)) for j in range(h//7) if r.random()<.5]
    im[y0:y1,(x0+x1)//2-2:(x0+x1)//2+2]=(96,84,130);im[95:98,x0:x1]=(96,84,130)
    im[232:240,186:300]=(120,72,58);im[240:243,186:300]=(30,14,24)       # shelf with books
    x=192
    for i in range(12):
        w,h=int(r.integers(6,12)),int(r.integers(28,46));c=np.array([(196,64,72),(52,140,150),(224,170,70),(90,96,190),(200,206,214),(70,150,98)][i%6]);im[232-h:232,x:x+w]=(c*.8).astype(np.uint8);im[232-h:232,x:x+2]=np.minimum(255,c*1.2).astype(np.uint8);im[232-h:232,x+w-1]=(20,10,26);im[232-h+6:232-h+8,x+1:x+w-1]=(244,232,200);x+=w
        if x>290:break
    return im
ROOM=_room();LMP=(46,92)
def room(t,on):
    im=ROOM.copy();x,y=LMP;d=np.hypot(_X-x-10,_Y-y-22);g=np.exp(-(d/120.)**1.5)*on+.10*np.exp(-(d/200.)**2);k=(np.tile(B8+.5,(66,38))[:H,:W]*.9)<g*1.05;im[k]=np.clip(im[k]*.55+np.array([255,196,104])*.42,0,255).astype(np.uint8);k=(np.tile(B8+.5,(66,38))[:H,:W])<g*1.25-.55;im[k]=(255,236,176);return im
def lamp(im,on):
    x,y=LMP
    for w,c in((11,(18,10,24)),(7,(196,60,70)),(2,(255,150,130))):cv2.polylines(im,[np.array([(-8,250),(14,150),(-2,64),(30,60)],np.int32)],False,c,w)
    P=np.array([(20,40),(50,48),(84,104),(8,118),(12,60)],np.int32);cv2.fillPoly(im,[P],(212,64,74));cv2.fillPoly(im,[np.array([(20,40),(34,44),(34,112),(8,118),(12,60)],np.int32)],(255,132,112));cv2.polylines(im,[P],True,(18,10,24),3)
    c=np.array([250,238,190])*(.35+.65*on);cv2.ellipse(im,(46,112),(38,9),-10,0,360,(18,10,24),-1);cv2.ellipse(im,(46,112),(35,7),-10,0,360,tuple(int(q) for q in c),-1)
ARM=pk('arm')[-1];ARM['im']=np.clip(ARM['im']*np.array([.95,.86,.79]),0,255).astype(np.uint8)
# ================================================================ hearing booth and a morning room
def _booth():
    im=np.zeros((H,W,3),np.uint8);s=50;u,v=(_X%s)/s-.5,((_Y+((_X//s)%2)*0)%s)/s-.5;k=np.where(np.abs(u)>np.abs(v),np.where(u<0,.74,.24),np.where(v<0,.62,.34));alt=((_X//s+_Y//s)%2)>0;k=np.where(alt,np.where(np.abs(v+.0)<.5,np.interp((np.abs(v)*2+0)%1,[0,1],[.66,.30])*0+k*.86,k),k);im=rp(k+.035*noise(H,W,1.2,3)-.10*_Y/H+.06*noise(H,W,30,4),hx('24102c 3e1e46 5c3060 7e487a a2688f c690a6'),.7);e=(_X%s<1)|(_Y%s<1);im[e]=(26,10,32);return im
BOOTH=_booth();PH=pk('phones')
def _morn():
    im=rp(.60+.08*noise(H,W,28,3)-.22*_Y/H+.02*noise(H,W,1.1,4),hx('2c4668 42688c 6490ac 90b8c6 bcd8d8 e2f0e6'),.9);x0,y0,x1,y1=14,20,118,204;im[y0-6:y1+6,x0-6:x1+6]=(36,52,80);im[y0-4:y1+4,x0-4:x1+4]=(232,240,240);q=np.linspace(0,1,y1-y0)[:,None]*np.ones((1,x1-x0));im[y0:y1,x0:x1]=rp(.3+.6*q,hx('4c8cc4 7ab4da a8d2e6 d8ecec fff0cc ffe0a0'),.9);im[y0:y1,64:68]=(232,240,240);im[104:108,x0:x1]=(232,240,240)
    im[300:308]=(150,176,190);im[308:310]=(40,60,86);im[310:]=rp(.46+.05*noise(H,W,20,8),hx('24405e 34587a 4c7694 6c98ae'),.9)[310:];return im
MORN=_morn()
# ================================================================ two syringes, one line
def _tray():
    n=noise(H,W,1.2,3,13.);im=rp(.42+.07*n+.10*noise(H,W,40,4)+.15*np.exp(-((_X-110)**2+(_Y-170)**2)/26000.),hx('06222e 0c3844 14525a 247072 3e928c 6ab6a6'),.9);return im
TRAY=_tray()
def syr(im,x,y,p,name,pal,cap,L=190,R=29):
    """nozzle to the left at x; p 0..1 pressed; the name is printed on the barrel"""
    ol=(14,12,26);x,y=int(x),int(y);X=lambda a:x+a;s=lambda x0,y0,x1,y1,c:im.__setitem__((slice(max(0,y0),max(0,y1)),slice(max(0,x0),max(0,x1))),c)
    s(X(8),y-R+10,X(L+8),y+R+10,(4,24,32));s(X(-20),y-5,X(2),y+5,ol);s(X(-20),y-3,X(2),y+3,(226,236,240));s(X(-20),y-3,X(2),y-1,(255,255,255));s(X(-3),y-12,X(8),y+12,ol);s(X(-1),y-10,X(6),y+10,cap)
    e=int(8+(L-18)*(1-p*.72));s(X(e+6),y-6,X(L+44),y+6,ol);s(X(e+6),y-4,X(L+42),y+4,(224,230,236));t0=e+L-10;s(X(t0),y-24,X(t0+11),y+24,ol);s(X(t0+2),y-22,X(t0+9),y+22,(230,236,240));s(X(e+6),y-4,X(t0+2),y+4,(224,230,236));s(X(e+6),y-6,X(t0),y-4,ol);s(X(e+6),y+4,X(t0),y+6,ol)
    s(X(6),y-R,X(L),y+R,ol);s(X(8),y-R+2,X(L-2),y+R-2,(178,208,220));s(X(8),y-R+2,X(L-2),y-R+6,(240,250,252))
    for q in range(2*R-6):c=pal[int(np.clip((.92-.75*q/(2*R-6))*len(pal),0,len(pal)-1))];s(X(9),y-R+3+q,X(e),y-R+4+q,tuple(int(v) for v in c))
    s(X(e-1),y-R+2,X(e+9),y+R-2,(34,30,50));s(X(e+1),y-R+4,X(e+3),y+R-4,(90,84,116))
    for i in range(1,12):s(X(8+i*16),y+R-(12 if i%3 else 17),X(9+i*16),y+R-2,(30,40,60))
    s(X(L-2),y-R-8,X(L+5),y+R+8,ol);s(X(L),y-R-6,X(L+3),y+R+6,(214,226,232))
    w=int(len(name)*13.3);s(X(14),y-15,X(14+max(w+10,60)),y+16,ol);s(X(15),y-14,X(13+max(w+10,60)),y+15,(246,241,226));s(X(15),y+12,X(13+max(w+10,60)),y+15,cap);txt(im,(X(20),y-17),name,VT(32),(22,18,30))
YELP=hx('6a7a10 9cae22 cede48 ecf684 fbffc8');BLUP=hx('143a86 2a62be 5494e4 94c4fa d6ecff')
def syringes(t,pa,pd,xa=0,xd=0,tag=0.,flow=(0,0)):
    im=TRAY.copy();j=(32,262)
    for y in(182,344):
        for w,c in((13,(8,20,30)),(9,(150,190,204)),(3,(226,244,248))):cv2.polylines(im,[bez([(58,y),(40,y),(j[0],y+(20 if y<262 else -20)),j],16).astype(np.int32)],False,c,w)
    for w,c in((15,(8,20,30)),(11,(150,190,204)),(3,(226,244,248))):cv2.line(im,j,(-20,262),c,w)
    cv2.circle(im,j,12,(8,20,30),-1);cv2.circle(im,j,10,(206,224,232),-1);cv2.circle(im,(j[0]-3,j[1]-3),3,(255,255,255),-1)
    for k,(y,f,c) in enumerate(((182,flow[0],(214,238,80)),(344,flow[1],(80,150,250)))):
        if f>0:
            P=np.concatenate([bez([(58,y),(40,y),(j[0],y+(20 if y<262 else -20)),j],20),np.array([(x,262+(k*4-2)) for x in range(30,-10,-4)])]);n=int(f*len(P));cv2.polylines(im,[P[:max(2,n)].astype(np.int32)],False,c,4)
            for q in range(4):i=int(((t*1.8+q/4)%1)*n);cv2.circle(im,tuple(P[min(i,len(P)-1)].astype(int).tolist()),3,(255,255,236),-1)
    syr(im,56+xa,182,pa,'ANTIBIOTIC',YELP,(150,176,40));syr(im,56+xd,344,pd,'DEXAMETHASONE',BLUP,(50,110,214))
    return im
# ================================================================ score
def hud(v,t,sw,hr,q=1.,x=12,y=22):
    """SWELLING and HEARING, always together"""
    if q<=0:return
    w,h=246,62;y=int(lp(-70,y,q));Y0=max(0,y)
    def s(x0,y0,x1,y1,c):
        if y1>0:v[max(0,y0):y1,x0:x1]=c
    s(x+3,y+3,x+w+3,y+h+3,(6,4,12));s(x-1,y-1,x+w+1,y+h+1,(150,120,190));s(x,y,x+w,y+h,(18,10,34));s(x,y+30,x+w,y+31,(62,44,92))
    if y<0:return
    c=(80,220,160) if sw<.4 else (255,184,70) if sw<.72 else (255,80,74);txt(v,(x+7,y-1),'SWELLING',VT(32),c)
    for i in range(10):on=i<round(sw*10);s(x+128+i*11,y+7,x+137+i*11,y+24,c if on else (44,32,66));(s(x+128+i*11,y+7,x+137+i*11,y+10,tuple(min(255,q_+60) for q_ in c)) if on else None)
    c=(110,214,255) if hr>.6 else (255,184,70) if hr>.25 else (255,80,74);txt(v,(x+7,y+30),'HEARING',VT(32),c);xs=np.arange(x+126,x+w-6);u=(xs-x-126)/114.;ys=y+46-(.4+11*hr)*np.sin(u*30-t*13)*(.45+.55*np.sin(u*7.1-t*4.1)**2)*(1 if hr>.03 else 0);P=[np.stack([xs,ys],1).round().astype(np.int32)];cv2.polylines(v,P,False,tuple(int(q_*.4) for q_ in c),4);cv2.polylines(v,P,False,c,2)
def arrow(v,x,y,a,t,col=(255,214,90),s=1.):
    o=4*math.sin(t*8);ca,sa=math.cos(a),math.sin(a);R=lambda u,w:(int(x+(u*s+o)*ca-w*s*sa),int(y+(u*s+o)*sa+w*s*ca));P=np.array([R(-13,-5),R(1,-5),R(1,-11),R(14,0),R(1,11),R(1,5),R(-13,5)],np.int32);cv2.fillPoly(v,[P],col);cv2.polylines(v,[P],True,(40,14,20),2)
def clockf(v,x,y,R,m,prog):
    cv2.circle(v,(x+4,y+5),R+5,(6,4,12),-1);cv2.circle(v,(x,y),R+5,(18,12,30),-1);cv2.circle(v,(x,y),R+3,(206,170,84),-1);cv2.circle(v,(x,y),R,(18,12,30),-1);cv2.circle(v,(x,y),R-2,(246,241,226),-1)
    if prog>0:cv2.ellipse(v,(x,y),(R-6,R-6),-90,0,360*prog,(112,214,150),-1)
    for i in range(12):a=i*math.pi/6;q=(math.sin(a),-math.cos(a));cv2.line(v,(int(x+q[0]*(R-5)),int(y+q[1]*(R-5))),(int(x+q[0]*(R-(14 if i%3 else 20))),int(y+q[1]*(R-(14 if i%3 else 20)))),(22,18,30),2 if i%3 else 4)
    a=m/60*2*math.pi
    for L,w,b in((R*.50,6,a/12+.0),(R*.80,4,a)):cv2.line(v,(x,y),(int(x+math.sin(b)*L),int(y-math.cos(b)*L)),(22,18,30),w)
    cv2.circle(v,(x,y),6,(214,50,62),-1)
if __name__=='__main__':
    import time;o=[];t=1.
    for f in(lambda:hookbg(t)[0],lambda:cam((lambda i:(cortex(i,t,.3),i)[1])(world(t,(220,350,1.1),.3,0,.6)),*(220,350,1.1))[0],lambda:cam(head(t,0,0,30,.6),210,240,1.15)[0],lambda:cam(head(t,1,1,0,1),210,200,1.5)[0],lambda:cam(nerve(t,.8,1.,.3,12),800,380,1.1)[0],lambda:cam(nerve(t,0,1.,0,12),650,330,1.1)[0],lambda:syringes(t,.5,.5,flow=(1,1)),lambda:(lambda i:(man(i,MA,t,worry=.4),i)[1])(BOOTH.copy()),lambda:(lambda i:(man(i,MB,t,worry=1.,open=(.2,.2)),lamp(i,1),i)[2])(room(t,1.)),lambda:MORN):
        t0=time.time();q=f();print(round((time.time()-t0)*1000),end=' ');v=q if q.shape==(VH,VW,3) else view(q,150,260,1.12)[0]
        o.append(v.copy())
    hud(o[1],t,.6,.4)
    cv2.imwrite(HERE+'t/sc.png',np.concatenate([np.concatenate(o[:5],1),np.concatenate(o[5:],1)])[...,::-1])
