"""the little hand, the cot at night, milk and its protein, the liver's wheel, the ward, one more tube, the drip, the phone"""
import sys;sys.path[:0]=['/home/claude/px/vid/brokenwheel','/home/claude/px']
from kit import *
import functools
from facep import paint
A_='/home/claude/px/vid/brokenwheel/a/';X,Y=X_,Y_
pk=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
BM=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W]
ker=lambda n:np.ones((n,n),np.uint8)
dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),ker(n))>0;er=lambda m,n=3:cv2.erode(m.astype(np.uint8),ker(n))>0
def sh(im,m,dy,dx,f=.6):s=np.roll(np.roll(m,dy,0),dx,1)&~m;im[s]=(im[s]*f).astype(np.uint8)
def mix(im,k,c,a):im[k]=np.clip(im[k]*(1-a)+np.array(c)*a,0,255).astype(np.uint8)
def R(im,k,v,p,d=.8):p=hx(p) if isinstance(p,str) else p;im[k]=ramp(np.clip(v,0,.99),p,d)[k]
def sp(im,s,x,y,al=1.):
    a,m=s;h,w=m.shape;x0,y0=int(round(x-w/2)),int(round(y-h/2));x1,y1=max(0,x0),max(0,y0);x2,y2=min(im.shape[1],x0+w),min(im.shape[0],y0+h)
    if x2<=x1 or y2<=y1:return
    q=m[y1-y0:y2-y0,x1-x0:x2-x0]
    if al<1:q=q&(np.tile(B8+.5,(70,40))[y1:y2,x1:x2]<al)
    im[y1:y2,x1:x2][q]=a[y1-y0:y2-y0,x1-x0:x2-x0][q]
def scale(s,k):a,m=s;return cv2.resize(a,None,fx=k,fy=k,interpolation=0),cv2.resize(m.astype(np.uint8),None,fx=k,fy=k,interpolation=0)>0
def ball(r,p,l=(16,6,24)):n=int(r*2+7)|1;a=np.zeros((n,n,3),np.uint8);a[:]=(1,2,3);M.blob(a,n//2,n//2,r,r,hx(p),l);return a,(a!=(1,2,3)).any(-1)
n2,n6,n14,n30=[noise(H,W,a,b) for a,b in((2,3),(7,4),(14,5),(30,6))]
PR=pk('props');BA=pk('baby');OR=pk('org');MO=pk('mom');HD=pk('hand')
rng=np.random.default_rng(12);RN=rng.random((160,6))
def pts(im,P,ws,cs):
    q=[np.round(P).astype(np.int32)]
    for w,c in zip(ws,cs):cv2.polylines(im,q,False,c,w)
def shp(im,a,m,x,y,sc=1.,rot=0.,al=None,d=(9,8),f=.55):
    k=np.zeros((H,W),bool);z=np.zeros((H,W,3),np.uint8);k=put(z,a,m,x,y,sc,rot,al);sh(im,k,*d,f);im[k]=z[k];return k
def star(im,x,y,r,c):
    x,y=int(x),int(y);cv2.line(im,(x-r,y),(x+r,y),c,1);cv2.line(im,(x,y-r),(x,y+r),c,1);cv2.circle(im,(x,y),max(1,r//3),c,-1)
def tick(v,x,y,k=1.,s=1.):
    P=np.array([(0,10),(9,21),(28,-7)])*s+[x,y]
    for w,c in((10,(10,34,26)),(6,(60,224,150))):
        if k>0:e=P[0]+(P[1]-P[0])*cl(k*2);cv2.line(v,tuple(P[0].astype(int)),tuple(e.astype(int)),c,w)
        if k>.5:e=P[1]+(P[2]-P[1])*(k*2-1);cv2.line(v,tuple(P[1].astype(int)),tuple(e.astype(int)),c,w)
# ------------------------------------------------ ammonia spark, protein beads
def _spk(r,s):
    n=int(r*5)|1;c=n//2;a=np.zeros((n,n,3),np.uint8);m=np.zeros((n,n),bool);g=np.random.default_rng(s);y,x=np.mgrid[0:n,0:n]-c;d=np.hypot(x,y)
    for w,col in((3,(34,8,70)),(1,(196,120,255))):
        g=np.random.default_rng(s)
        for i in range(7):
            t=i*2*math.pi/7+g.uniform(-.3,.3);L=r*g.uniform(1.6,2.3);p=[(c,c)];q=t+g.uniform(-.5,.5);p.append((c+L*.6*math.cos(q),c+L*.6*math.sin(q)));p.append((c+L*math.cos(t),c+L*math.sin(t)));z=np.zeros((n,n),np.uint8);cv2.polylines(z,[np.round(p).astype(np.int32)],False,1,w);a[z>0]=col;m|=z>0
    for rr,col in((r+1,(34,8,70)),(r,(112,40,200)),(r*.78,(168,84,248)),(r*.5,(222,170,255)),(r*.28,(255,250,255))):k=np.hypot(x+.12*r,y+.12*r)<rr if rr<r else d<rr;a[k]=col;m|=k
    return a,m
SPK={r:[_spk(r,s) for s in range(4)] for r in(3.,4.4,6.2,9.)}
def spark(im,x,y,t,r=4.4,i=0,al=1.):sp(im,SPK[r][int(t*14+i*1.7)%4],x,y,al)
BEADP=['3a0a10 7a1620 c03040 ec6a62 fcb0a0 fff0e6','04283a 08506c 1884a4 48bcd4 9ce4ec eafcff','3e2404 7c4c08 c4861a f0bc48 fce49c fffbe6','0c3010 1c6024 3c9c40 78d070 bcf0ac f2ffec']
BD=[ball(r,p,(30,10,30)) for r in(6.,) for p in BEADP];BDL=[ball(9.,p,(30,10,30)) for p in BEADP]
UR,SG=PR['urea'],PR['sug']
def chain(im,P,ids,big=True,link=(120,84,60)):
    pts(im,P,(7,4,2) if big else (5,3),((40,18,24),link,(230,196,150)));S_=BDL if big else BD
    for p,i in zip(P,ids):sp(im,S_[i%4],p[0],p[1])
def snake(cx,cy,n,t,ph,L=13.,amp=16,ang=0.):
    u=np.arange(n)-(n-1)/2;x=u*L;y=amp*np.sin(u*.85+ph+t*1.6)+4*np.sin(u*.4-t);c,s=math.cos(ang),math.sin(ang);return np.stack([cx+x*c-y*s,cy+x*s+y*c],1)
# ------------------------------------------------ cloth, baby, hands
def _cloth(p,s,q=1.):
    n=noise(H,W,34,s);v=.44+q*(.16*np.sin((X*.5+Y*.7)/22+3*n)+.08*np.sin((X*.9-Y*.4)/9+3*n))+.05*(((X//2)+(Y//2))%2)+.03*n2;return v
def _sheet(p,dot,s):
    im=ramp(np.clip(_cloth(p,s),0,.99),hx(p),.8);w=6*noise(H,W,34,s);a=((X+w)%34)-17;b=((Y+w+17*(((X+w)//34)%2))%34)-17;k=np.hypot(a,b)<3.0+1.0*np.cos(5*np.arctan2(b,a));im[k]=np.clip(im[k]*.45+np.array(dot)*.55,0,255).astype(np.uint8);return im
SHEET=_sheet('120a24 24164a 3a2470 54389a 7858c4 a68ce4','ffe08a' and (255,214,120),15)
SHEET=_sheet('2c1203 5a2a06 94500c c87c1c eaaa3c fad47e',(255,244,206),15)
HSH=_sheet('123236 1e5458 347c7e 5aa8a6 94d0ca d2f0ea',(236,255,250),21)
def pale(d,s):
    a=d['im']
    if s<=0:return a
    a=a.copy();k=d['sk'];g=(a[k]@np.array([.35,.5,.15]))[:,None];a[k]=np.clip(a[k]*(1-s)+(g*np.array([.96,.97,1.06])+np.array([12,14,24]))*s,0,255).astype(np.uint8);return a
def lay(im,d,dx=0,dy=0,rot=0.,sc=1.,c=(150,300),pl=0.,shd=(9,8),sy=1.):
    A=cv2.getRotationMatrix2D(c,rot,sc);A[0,2]+=dx;A[1,2]+=dy
    if sy!=1:A[1]*=sy
    a=cv2.warpAffine(pale(d,pl),A,(W,H),flags=0);m=cv2.warpAffine(d['m'].astype(np.uint8),A,(W,H),flags=0)>0
    if shd:sh(im,m,*shd,.55)
    im[m]=a[m];return m,A
_a,_m=HD['im'][:,::-1].copy(),HD['m'][:,::-1].copy();_ys,_xs=np.nonzero(_m);_i=np.argmin(_xs);TIP=(_xs[_i],_ys[_i])
def mhand(im,tx,ty,rot,sc,shd=(8,7)):
    """mother's hand, finger tip placed at tx,ty"""
    A=cv2.getRotationMatrix2D((float(TIP[0]),float(TIP[1])),rot,sc);A[0,2]+=tx-TIP[0];A[1,2]+=ty-TIP[1];a=cv2.warpAffine(_a,A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);m=cv2.warpAffine(_m.astype(np.uint8),A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE)>0;sh(im,m,*shd,.55);im[dil(m)&~m]=(36,12,12);im[m]=a[m]
BR=lambda t,n:int((t*.55)%1*n)%n
def bottle(im,x,y,sc=1.,rot=0.,low=False,d=(9,8)):a,m=PR['botlow' if low else 'bot'];shp(im,a,m,x,y,sc,rot,d=d)
def hook(t,q,pl=0.):
    """q 0 holding her finger .. 1 fallen open"""
    im=SHEET.copy();bottle(im,262,104,.66,-14);lay(im,BA['hbody'][BR(t,6)],pl=pl);j=.8*math.sin(t*2.1);b=max(0,min(1,(q-.25)/.75));mhand(im,82+10*b,322+j-6*b,-34,.84);d=BA['harm'][int(cl(q)*8+.5)];lay(im,d,0,.8*math.sin(t*3.4),pl=pl,shd=(7,6));return im
# ------------------------------------------------ night nursery
def _fb(d):ys,xs=np.nonzero(d['face']);return max(0,ys.min()-2),ys.max()+3,max(0,xs.min()-2),xs.max()+3
@functools.lru_cache(80)
def _mom(o,wo,gx,gy):
    d=MO;a,b,c_,e=_fb(d);z=(slice(a,b),slice(c_,e));f=d['face'][z];r=d['im'].copy();q=np.clip(d['im'][z]*1.10+6,0,255);r[z]=np.where(f[...,None],paint(q,d['P'][z],f,o=o,worry=wo,gaze=(gx,gy)),d['im'][z]);return r.astype(np.uint8)
def mom(im,x,y,rot=0.,o=.7,wo=.8,g=(-.3,-.3),sc=1.):
    a=_mom(round(o*6)/6,wo,*g);m=MO['m'];h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h),rot,sc);A[0,2]+=x-w/2;A[1,2]+=y-h
    a=cv2.warpAffine(a,A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);m=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;sh(im,m,8,-9,.6);im[m]=a[m]
def _room():
    im=np.zeros((H,W,3),np.uint8);A=np.ones((H,W),bool);v=.34+.05*n30+.03*n2+.42*np.exp(-(((X-36)/90)**2+((Y-190)/110)**2));s=(X//15)%2;R(im,A,v+.035*s,'0a0c22 14183c 222858 363c7a 565aa2 8c84c8 d0b8dc',.9)
    # window with a moon
    k=(X>86)&(X<204)&(Y>14)&(Y<168);R(im,k,.62-.002*(X-86)+.04*n2,'2a1a10 5a3820 90603a c69462 ecc89c',.7);k=(X>94)&(X<196)&(Y>22)&(Y<160);R(im,k,.18+.0036*(Y-22)+.05*n14,'04081e 0a1438 142458 243c80 3c60aa',.9)
    for i in range(26):im[int(26+RN[i,0]*110),int(97+RN[i,1]*96)]=(220,226,255)
    d=np.hypot(X-168,Y-56);R(im,(d<15)&k,.95-.03*(X-160)-.02*(Y-50)+.10*n6,'8a8460 c4bc90 ece6c4 fffdf0',.6);mix(im,(d>=15)&(d<24)&(BM<.3)&k,(200,210,255),.4)
    im[(np.abs(X-145)<2.5)&k]=(200,150,104);im[(np.abs(Y-92)<2.5)&k]=(176,126,84)
    # lamp on a shelf
    cv2.rectangle(im,(0,226),(74,234),(70,40,26),-1);cv2.rectangle(im,(0,226),(74,228),(176,116,74),-1);cv2.rectangle(im,(30,196),(42,226),(40,96,104),-1);cv2.rectangle(im,(31,196),(34,226),(120,196,196),-1)
    q=np.array([(14,196),(24,152),(50,152),(60,196)],np.int32);z=np.zeros((H,W),np.uint8);cv2.fillPoly(z,[q],1);R(im,z>0,.95-.010*np.abs(X-34)-.004*(196-Y)+.03*n2,'a85a14 e09430 f8c868 ffeeb4 fffbe8',.6);cv2.polylines(im,[q],True,(50,24,14),2)
    # cot: far rail and mattress
    R(im,(Y>262)&(Y<276),.72-.03*(Y-262)+.05*n6,WD);
    for x in range(8,300,26):R(im,(np.abs(X-x)<5)&(Y>=276)&(Y<338),.72-.06*(X-x)+.03*n6,WD)
    k=Y>330;im[k]=np.roll(SHEET,60,0)[k];mix(im,k&(Y<344),(40,14,6),.45);k=(Y>=262)&(Y<=338);e=(np.abs(Y-262)<1)|(np.abs(Y-276)<1);im[e]=(34,14,10);return im
WD='2e140a 5c2e18 8e5030 bc7a4e deaa7c f6d8b0 fff2dc'
ROOM=_room()
def rail(im,y=474):
    for x in range(-6,310,34):
        k=(np.abs(X-x)<7)&(Y>y+10);R(im,k,.74-.055*(X-x)+.03*n6,WD);im[(np.abs(np.abs(X-x)-7)<.8)&(Y>y+10)]=(34,14,10)
    k=(np.abs(Y-y)<11);sh(im,k,8,0,.6);R(im,k,.80-.032*(Y-y+8)+.04*np.sin(X/21.+n14)+.03*n2,WD);im[np.abs(np.abs(Y-y)-11)<.8]=(34,14,10)
def nursery(t,nud=0.):
    im=ROOM.copy();mom(im,216,452+1.2*math.sin(t*1.7),1.2*math.sin(t*1.3),.62,.9,sc=1.0)
    d=BA['top'][BR(t,6)];A=cv2.getRotationMatrix2D((150,250),88,1.02);S_=np.array([[1,0,0],[0,.74,0],[0,0,1.]]);A=(np.array([[1,0,8],[0,1,214],[0,0,1.]])@S_@np.vstack([A,[0,0,1]]))[:2];a=cv2.warpAffine(d['im'],A,(W,H),flags=0);m=cv2.warpAffine(d['m'].astype(np.uint8),A,(W,H),flags=0)>0;sh(im,m,7,4,.5);im[m]=a[m]
    for i in range(14):x,y=(i*61+t*7*(1+i%3))%300,(i*97-t*5)%300;im[int(y),int(x)]=(255,220,150)
    rail(im);return im
def face(t,lid=1.,pl=0.,dx=0,dy=0,rot=0.,sheet=None,sw=0):
    im=(SHEET if sheet is None else sheet).copy()
    if sw:d=BA['bigo'][0]
    elif lid>.93:d=BA['big'][BR(t,4)]
    else:d=BA['bigl'][int(np.argmin([abs(lid-l) for l in(.05,.35,.6,.8)]))]
    _,A=lay(im,d,dx,dy,rot,pl=pl);f=lambda p:tuple(A@np.array([p[0],p[1],1.]));return im,f(d['mouth']),f(d['corner'])
def dribble(im,q,x,y):
    if q<=0:return
    P=bez([(x,y),(x+10,y+9),(x+22,y+34),(x+20,y+66),(x+44,y+104)],30);n=max(2,int(30*cl(q/.5)));pts(im,P[:n],(14,11,7,2),((92,70,90),(206,198,206),(246,242,238),(255,255,255)))
    if q>.4:
        z=min(1,(q-.4)/.45);cx,cy=P[-1][0]+8,P[-1][1]+4;k=((X-cx)/(38*z+1))**2+((Y-cy)/(15*z+1))**2+.12*np.sin(X/5.+Y/3.)<1;R(im,k,.8-.012*(Y-cy)+.05*n2,'8c8494 b8b0b8 dcd6d6 f2eeea fdfbf8',.6);im[dil(k)&~k]=(92,70,90)
# ------------------------------------------------ milk
def _glow(p,c,s):return ramp(np.clip(.22+.10*n30+.03*n2+.62*np.exp(-(((X-c[0])/130)**2+((Y-c[1])/170)**2)),0,.99),hx(p),.9)
HERO=_glow('10102c 1c1c4a 30306e 4c4c9a 7a78c4 b8b0e6',(150,230),1)
def milkhero(t,x=150,y=240,sc=1.25,rot=0.,viol=0.,good=0.):
    im=HERO.copy()
    for i in range(3):
        r=70+((t*.5+i/3)%1)*150;q=(np.abs(np.hypot(X-x,(Y-y)*.8)-r)<1.4)&(BM<.5*(1-(r-70)/150)*max(viol,good));im[q]=(190,120,255) if viol>good else (130,240,180)
    k=(Y>y+158*sc)&(Y<H);R(im,k,.42-.002*(Y-y-158*sc)+.05*n6,'14142e 26264e 40406e 62628e');bottle(im,x,y,sc,rot);
    if viol>0:
        a=np.hypot((X-x)/(74*sc),(Y-y-20)/(120*sc));k=(a<1.25)&(BM<viol*.55*np.clip(1.25-a,0,1)*(1+.4*np.sin(Y/9.-t*6+3*n14)));mix(im,k,(130,50,220),.55)
    return im
def _mbg():
    im=np.zeros((H,W,3),np.uint8);v=.56+.16*n30+.08*n14+.03*n2+.14*np.sin((X*.4+Y)/38+3*n30);R(im,np.ones((H,W),bool),v,'9a7a68 c4a48c e0c8ae f0e0ca f9f0e2 fffcf4',.9);return im
MBG=_mbg();FG=[ball(r,'b08a58 d8b47c f0d8a4 fcf0cc fffdf2',(130,94,60)) for r in(7,11,16,23)]
def inmilk(t,z=0.):
    im=MBG.copy()
    for i in range(26):x=(RN[i,0]*360+t*(9+14*RN[i,1]))%360-30;y=(RN[i,2]*580-t*(10+16*RN[i,3]))%580-30;sp(im,FG[i%4 if i%4<3 or i%8==3 else 1],x,y)
    for j,(cx,cy,n,a) in enumerate(((120,120,11,.35),(190,245,13,-.30),(90,360,10,.55),(230,440,9,-.2))):
        P=snake(cx+8*math.sin(t+j),cy+6*math.cos(t*1.2+j),n,t,j*2.,L=15,amp=17,ang=a);sh_=P+[5,8];pts(im,sh_,(12,),((196,166,140),));chain(im,P,[(i*3+j)%4 for i in range(n)])
    return im
def _dbg():
    im=np.zeros((H,W,3),np.uint8);v=.30+.13*n30+.07*n14+.03*n2+.20*np.exp(-(((X-150)/120)**2+((Y-220)/170)**2));R(im,np.ones((H,W),bool),v,'0c0614 1e0a26 38123a 5a1e4c 842e58 b04c62',.95);return im
DBG=_dbg();RBC=[M.rbc(),M.rbc(lev=1)]
def split(t,q):
    """q 0..1 : the chains come apart from their ends, a spark leaves at every break"""
    im=DBG.copy()
    for i in range(16):x=(RN[i,0]*360+t*30*(.6+RN[i,1]))%360-30;y=RN[i,2]*520;sp(im,DIM[i%2],x,y+5*math.sin(t+i))
    for j,(cx,cy,n,a) in enumerate(((140,120,12,.22),(165,255,13,-.25),(140,385,12,.18))):
        P=snake(cx,cy,n,t*.7,j*2.1,L=17,amp=15,ang=a);ids=[(i*3+j)%4 for i in range(n)];nb=cl(q*1.35-.08*j)*n;c=int(nb)          # beads freed, from the right
        K=n-c
        if K>1:chain(im,P[:K],ids[:K])
        elif K==1:sp(im,BDL[ids[0]],*P[0])
        for i in range(K,n):
            age=max(0,(nb-(n-i))/n)*1.5;an=RN[i+j*13,3]*6.28;x=P[i][0]+math.cos(an)*70*age**.7+10*age;y=P[i][1]+math.sin(an)*46*age**.7+50*age*age;sp(im,BDL[ids[i]],x,y)
            u=age*2.0;sx=P[i][0]-8+math.sin(an*3)*22*u+3*math.sin(t*13+i);sy=P[i][1]-62*u
            if age<.10:cv2.circle(im,(int(P[i][0]-8),int(P[i][1])),int(4+130*age),(255,230,255),2)
            spark(im,sx,sy,t,6.2 if (i+j)%2 else 4.4,i)
    return im
def _dim(s):a,m=s;g=(a.astype(float)*.55+np.array([50,10,40])*.45);return np.clip(g,0,255).astype(np.uint8),m
def _rs(r):
    a=r if isinstance(r,tuple) else None
    if a:return a
    a=np.asarray(r);return (a[...,:3].astype(np.uint8),a[...,3]>0) if a.shape[-1]==4 else (a,(a!=a[0,0]).any(-1))
CELL=ball(12,'3a0610 7a1220 b82a34 e05c50 f49c84 ffd8c4',(40,4,16))
def _cellf(k):
    a,m=scale(CELL,1.);h,w=m.shape;y,x=np.mgrid[0:h,0:w]-h//2;r_=np.hypot(x,y);q=r_<4.6;a=a.copy();e=(r_<6.4)&~q;a[e]=np.clip(a[e]*.80,0,255).astype(np.uint8);a[q]=np.clip(a[q]*.45+np.array([250,176,150])*.55,0,255).astype(np.uint8);return cv2.resize(a,(w,int(h*k)),interpolation=0),cv2.resize(m.astype(np.uint8),(w,int(h*k)),interpolation=0)>0
CELLS=[_cellf(k) for k in(1.,.8,.5)];DIM=[_dim(c) for c in CELLS]
# ------------------------------------------------ brain with its lights
BRB=bgd('0a0620 140e34 22184e 34266e 4c3a94',8,(150,210,120));BRI,BRM=OR['brain']['im'],OR['brain']['m'];_by,_bx=np.nonzero(er(BRM,15));_r=np.random.default_rng(8);_j=_r.choice(len(_by),70,False);LT=[(_bx[i],_by[i],_r.uniform(0,9)) for i in _j]
def brain(t,dim=0.,q=1.,x=150,y=210,sc=1.,n=26,im=None):
    """dim 0..1 the lights go out ; q how far the sparks have come"""
    bg=im is None;im=BRB.copy() if bg else im;a=BRI.astype(float);g=(a@np.array([.35,.5,.15]))[...,None];a=np.clip(a*(1-.62*dim)+g*np.array([.62,.52,.92])*.42*dim,0,255).astype(np.uint8);h,w=BRM.shape;m=BRM;put(im,(a*0+[10,4,20]).astype(np.uint8),dil(m,5),x,y,sc);put(im,a,m,x,y,sc)
    for i,(lx,ly,p) in enumerate(LT):
        on=1 if (i/70)>dim*1.02 else 0
        if not on:continue
        f=.5+.5*math.sin(t*5+p*3)
        if dim>.1 and math.sin(t*31+p*7)>1.2-dim:continue
        px,py=int(x+(lx-w/2)*sc),int(y+(ly-h/2)*sc);r=2 if f>.35 else 1
        if f>.6:cv2.circle(im,(px,py),5,(250,196,70),1)
        cv2.circle(im,(px,py),r+1,(255,206,84),-1);im[py-1:py+1,px-1:px+1]=(255,255,230)
    for i in range(0,70,3):                                    # signals running between lights
        if i/70>dim:
            a0,b0=LT[i],LT[(i+7)%70];u=(t*1.4+i*.13)%1;px,py=lp(a0[0],b0[0],u),lp(a0[1],b0[1],u);px,py=int(x+(px-w/2)*sc),int(y+(py-h/2)*sc);im[py-1:py+1,px-2:px+2]=(180,246,255)
    for i in range(n):
        u=(t*.62+RN[i,0])%1
        if q<1 and u>q*1.6:continue
        an=RN[i,1]*6.28;R_=lp(230,46+50*RN[i,2],u**.8);px=x+R_*math.cos(an)*1.05;py=y+20+R_*math.sin(an)*1.0
        spark(im,px,py,t,(4.4,6.2)[i%2],i)
        if u>.93:cv2.circle(im,(int(px),int(py)),int(6+120*(u-.93)),(230,170,255),1)
    return im
# ------------------------------------------------ liver
LVB=bgd('0a1020 10203a 1a3656 285274 3c7696',18,(140,200,120));PV_=bez([(330,470),(230,420),(196,350),(176,286),(150,238)],50)
def liver(t,glow=0.):
    im=LVB.copy()
    pts(im,PV_,(30,26,16,5),((8,10,30),(54,76,160),(96,126,208),(176,200,246)))
    for i in range(14):x=(i*53+t*9)%300;y=(i*91-t*8)%520;im[int(y),int(x)]=(140,190,220)
    d=OR['liver'];shp(im,d['im'],d['m'],150,190+1.5*math.sin(t*2),1.06,0,d=(12,10))
    for i in range(20):
        u=(t*.75+i/20)%1;p=PV_[int(u*49)];spark(im,p[0]+5*math.sin(i*2.4),p[1]+4*math.cos(i*3.1),t,(3.,4.4)[i%2],i)
    if glow>0:c=(150,214);k=(np.hypot(X-c[0],Y-c[1])<48*glow)&(BM<.5);mix(im,k,(255,214,120),.5)
    return im
# ------------------------------------------------ inside the liver cell: the wheel
WX,WY=142,214;PX,PY=247,319
def _cell(cool=0.):
    im=np.zeros((H,W,3),np.uint8);v=.34+.13*n30+.07*n14+.035*n2+.16*np.exp(-(((X-142)/110)**2+((Y-214)/120)**2));p='1a0410 380a1a 5c1626 84282e ae4838 d0744e' if not cool else '0c0818 1a1230 2c1e48 422c60 5c4078 7e5c94';R(im,np.ones((H,W),bool),v,p,.95)
    # membrane round the edge, neighbours behind it
    d=np.minimum(np.minimum(X-4-5*np.sin(Y/37.),295+5*np.sin(Y/31.)-X),np.minimum(Y-6-5*np.sin(X/29.),514+4*np.sin(X/33.)-Y));k=(d>0)&(d<7);R(im,k,.72-.12*np.abs(d-3)+.05*n2,'5a2a10 9a5420 d08c44 f0c080 fce8c4' if not cool else '2a2048 4a3a74 7862a4 ac98cc dcd0ee');im[(np.abs(d)<.8)|(np.abs(d-7)<.8)]=(24,4,16)
    # mitochondria
    for (cx,cy,a,s) in((36,58,40,1.),(262,60,-30,1.),(34,420,-50,1.),(270,452,30,1.05),(140,470,8,1.1),(28,250,80,.8),(276,196,70,.8),(150,34,5,.8)):
        c_,s_=math.cos(math.radians(a)),math.sin(math.radians(a));u=((X-cx)*c_+(Y-cy)*s_)/(34*s);w=(-(X-cx)*s_+(Y-cy)*c_)/(16*s);e=(np.abs(u)**2.6+np.abs(w)**2)**.5;k=e<1;sh(im,k,5,4,.6);R(im,k,.62-.30*w-.12*u+.04*n2,'3a0e20 6e2030 a43e40 d2705c f0a888 fcdcc0' if not cool else '1c1434 34265a 523e80 7a62a8 a890cc d8cbee');q=(e<.80)&(np.abs(w-.55*np.sin(u*13))<.16);R(im,q,.35-.2*w,'2a0814 541424 7c2832 a0463e' if not cool else '140e28 261c48 3c2e66 5a4888');im[(e<1)&(e>.93)]=(30,6,18)
    return im
CLB=_cell();CLC=_cell(1.)
def pinion(im,a):a_,m=PR['pin'][int((a%60)/7.5)%8];shp(im,a_,m,PX,PY,1.,d=(8,7))
def ridepos(an,r=123):return WX+r*math.cos(an),WY-r*math.sin(an)
def wheel(t,sp_=70.,out=1.):
    """a = turned degrees, clockwise ; ammonia gets on at the upper left, urea drops off at the right"""
    im=CLB.copy();a=t*sp_;pinion(im,a*2+15);w,m=PR['wh'][int((a%60)/3.75)%16];shp(im,w,m,WX,WY,1.,d=(12,10))
    n0=int(math.floor((a)/30))                                # gaps between teeth sit at multiples of 30 deg
    for k in range(-1,9):
        th=180-((a%30)+30*k)+0
        if th<-28 or th>184:continue
        x,y=ridepos(math.radians(th));tr=cl((100-th)/30)      # turns into urea over the top
        if tr<1:spark(im,x,y,t,9. if tr<.5 else 6.2,k,1-tr*.8)
        if tr>.25:sp(im,UL[(n0-k)%4],x,y)
        if .25<tr<.6:cv2.circle(im,(int(x),int(y)),int(8+26*(tr-.25)),(255,240,170),2)
    # queue coming in from the left, grains leaving at lower right
    for i in range(7):u=(a/30+i)%7/7;spark(im,lp(-14,WX-126,u),lp(70,WY,u**1.5)+4*math.sin(i*2+t*5),t,(4.4,6.2)[i%2],i)
    e=ridepos(math.radians(-28))
    for i in range(12):
        u=((t*.9+i/12)%1);sp(im,UL[i%4] if i%3 else US[i%4],e[0]+16+34*u+6*math.sin(i*2.2),e[1]-8+230*u*u+10*u)
    return im
UL=[scale(s,1.5) for s in UR[1::2]];US=[scale(s,1.2) for s in UR[0::2]]
PILE=[];_q=np.random.default_rng(5)
for row in range(13):
    for i in range(12):PILE.append((_q.uniform(4,296),508-row*17+_q.uniform(-6,6)+0*i))
def broken(t,tj,pile=0.,look=0.,feed=()):
    """tj seconds since it began to fail: it turns, jerks, stops. pile 0..1"""
    im=(CLB if pile<.02 else CLC).copy();n=7
    if tj<0:i=5
    j=[0,1,2,3,4,5];
    if tj<.5:i=int(5*cl(tj/.45)**.7+.01)
    else:u=(tj-.5)%.62;i=5 if u>.30 else 6 if u<.10 else 4 if u<.18 else 5
    pinion(im,(t*170)%360);w,m=PR['br'][i];w=w if look<=0 else w;shp(im,w,m,WX+(1 if tj>.5 and (tj-.5)%.62<.12 else 0),WY,1.,d=(12,10))
    if tj>.45:
        th=-45;c=ridepos(math.radians(th),118);f=int(t*9)%3
        if f<2:
            for r in(20,24) if f else(22,):cv2.circle(im,(int(c[0]),int(c[1])),r,(255,86,70),2)
        for q in range(6):u=(t*2.4+q/6)%1;an=q*1.05+t;cv2.circle(im,(int(PX-14+46*u*math.cos(an)),int(PY-14+46*u*math.sin(an))),1,(255,210,110),-1)
    # sparks: stuck on the wheel, then heaping up from the floor
    for k,th in enumerate((180,150,120)):x,y=ridepos(math.radians(th-(0)));spark(im,x+2*math.sin(t*20+k),y+2*math.cos(t*23+k),t,9.,k)
    for i in range(8):u=(t*.5+i/8)%1;spark(im,lp(-14,WX-134-8*(i%3),u),lp(70,WY-10+12*(i%4),u**1.5),t,(4.4,6.2)[i%2],i)
    N=int(len(PILE)*pile)
    for i,(x,y) in enumerate(PILE[:N]):spark(im,x+1.5*math.sin(t*9+i),y+1.5*math.cos(t*8+i*2),t,(6.2,4.4,9.)[i%3],i)
    return im
# ------------------------------------------------ kidney
KDB=bgd('0a1a1e 10303a 184c58 28707c 4498a0',28,(170,240,130));KU=bez([(170,262),(136,280),(134,350),(128,430),(120,540)],60);KA=bez([(62,-20),(62,120),(60,250),(90,262),(128,250),(166,236)],60)
_ku=np.array([(172,258),(150,272),(140,296),(134,330),(132,370),(130,420),(126,470),(122,530)],float)
def kidney(t,q=1.):
    im=KDB.copy();d=OR['kid'];shp(im,d['im'],d['m'],150,260,1.,d=(12,10))
    for i in range(22):
        u=(t*.8+i/22)%1;p=KA[int(u*59)];sp(im,(UL if i%2 else US)[i%4],p[0]+7*math.sin(i*2.1)*(1-u),p[1]+4*math.cos(i))
    for i in range(16):
        u=(t*.7+i/16)%1;x=206+44*math.cos(u*3.1-1.6+i)*.6;y=250+90*math.sin(u*6.28+i*.7)*.6;al=.6*math.sin(math.pi*u);sp(im,US[i%4],x,y,al)
    n=int(60*cl(q));z=np.arange(60)/59.*(len(_ku)-1);P=np.stack([np.interp(z,np.arange(len(_ku)),_ku[:,i]) for i in(0,1)],1)[:max(2,n)]
    pts(im,P,(15,12,8,3),((70,36,4),(206,140,20),(250,206,70),(255,244,180)))
    for i in range(12):
        u=(t*.9+i/12)%1
        if u*59<n:p=P[min(len(P)-1,int(u*59))];sp(im,UR[(i%4)*2],p[0],p[1])
    return im
# ------------------------------------------------ hospital
def _floor():
    im=np.zeros((H,W,3),np.uint8);s=52.;u=(X%s)/s-.5;w=(Y%s)/s-.5;c=((X//s)+(Y//s))%2;v=.52+.12*c-.10*(u+w)+.05*n14+.03*n2;R(im,np.ones((H,W),bool),v,'1c3440 2c5260 447888 6ca4b0 a0ccd2 d6f0f0',.9);g=(np.abs(u)>.48)|(np.abs(w)>.48);im[g]=(24,50,62);return im
FLR=_floor()
def _hcot():
    a=np.zeros((H,W,3),np.uint8);k=(((X-150)/118)**10+((Y-250)/216)**10)<1;R(a,k,.70-.0018*(X-150)-.0010*(Y-250)+.03*n2,'2a3448 4a5870 76869e a8b6c8 d6dfe8 f8fbfd');q=(((X-150)/102)**10+((Y-250)/200)**10)<1;a[q]=HSH[q];e=dil(q,5)&~q;a[e]=(30,40,60);mix(a,q&~er(q,13),(8,30,40),.35)
    for y in(90,170,250,330,410):
        for x in(40,260):cv2.rectangle(a,(x-4,y-22),(x+4,y+22),(40,52,74),-1);cv2.rectangle(a,(x-3,y-21),(x,y+21),(226,234,242),-1)
    m=k.copy();a[m&~er(m)]=(16,20,34);return a,m
HCOT=_hcot()
TP=BA['top'][0];HANDP=(236,170)
def ward(t,roll=0.,line=0.,pl=.18,bg=None,tq=0.):
    """cot from above ; roll px of corridor passed ; line 0..1 drip line taped to his arm"""
    im=np.roll(FLR,int(roll)%520,0).copy() if True else None
    if roll:
        for i in range(-1,3):y=(roll*1.0+i*260)%780-130;k=(np.abs(Y-y)<56)&(BM<.42*(1-np.abs(Y-y)/56));mix(im,k,(255,255,240),.6)
    j=1.2*math.sin(t*37) if roll else 0;a,m=HCOT;sh(im,m,16,12,.45);im[m]=a[m];lay(im,BA['top'][BR(t,6)],j,8,pl=pl)
    if line>0:
        P=bez([(248,136),(252,168),(286,176),(280,214),(256,206),(243,172)],40)[:max(2,int(40*line))];pts(im,P,(6,4,2),((20,34,50),(150,200,224),(240,252,255)))
        if line>.95:
            cv2.rectangle(im,(233,160),(251,176),(30,30,50),-1);cv2.rectangle(im,(234,161),(250,175),(240,238,226),-1);cv2.rectangle(im,(234,161),(250,163),(255,255,255),-1)
            for i in range(5):u=(t*.9+i/5)%1;p=P[int(u*(len(P)-1))];im[int(p[1])-1:int(p[1])+2,int(p[0])-1:int(p[0])+2]=(255,190,90)
    return im
def lbag(k,lines,y0=86,big=False,band=(40,110,190)):
    a,m=PR[k];a=a.copy();h,w=m.shape;x0,x1=(26,w-26) if big else (20,w-20);y1=y0+28*len(lines)+10;cv2.rectangle(a,(x0,y0),(x1,y1),(24,40,60),-1);cv2.rectangle(a,(x0+1,y0+1),(x1-1,y1-1),(250,248,238),-1);cv2.rectangle(a,(x0+1,y0+1),(x1-1,y0+5),band,-1)
    for i,s in enumerate(lines):txt(a,(w//2+1,y0+20+28*i),s,VT(32),(20,34,60),'mm')
    return a,m
BAGG=lbag('bag',['10%','GLUCOSE'],84,True);BAGA=lbag('bag2',['ANTI-','BIOTIC'],80,False,(200,60,60))
def hang(im,B,x,y,t,sc=1.,sw=1.):shp(im,B[0],B[1],x+2*math.sin(t*2.2)*sw,y,sc,1.6*math.sin(t*2.2)*sw,d=(12,11))
# ------------------------------------------------ tubes
LAB=_glow('0a1626 12263e 1e3e5e 305e84 5488ac 8cb8d0',(160,220),2)
def _rack():
    im=np.zeros((H,W,3),np.uint8);k=(Y>352)&(Y<470)&(X>8)&(X<292);R(im,k,.62-.0036*(Y-352)+.05*np.sin(X/40.)+.03*n2,'24304a 3e5070 64789c 98aac6 ccd8e8 f4f8fc');im[k&(Y<358)]=(236,244,250);e=k&~er(k);im[e]=(14,18,32);return im,k
RACK=_rack()
def tubef(im,i,x,y,lev,t,name=None,sc=1.):
    d=PR['tubes'][i];a=d['im'].copy();top=-2.1+3.0*lev+.02*np.sin(d['x']*14+t*5);b=d['ins']&(d['y']<top);v=(a@np.array([.3,.5,.2]))/255.;h,w=b.shape;c=hx('3a0410 700a1c a81a2a d43c3c f07a60')[np.clip(((v*.82)*5+np.tile(B8,(h//8+1,w//8+1))[:h,:w]*.8).astype(int),0,4)].astype(np.uint8)
    if lev>0:a[b]=c[b];a[d['ins']&(np.abs(d['y']-top)<.03)]=(255,160,140)
    if name:
        f=np.zeros((30,112,3),np.uint8);f[:]=(250,246,232);f[:4]=f[-4:]=(140,70,220);txt(f,(57,15),name,VT(32),(44,14,80),'mm');f=np.rot90(f);y0,x0=92,w//2-15;a[y0-1:y0+113,x0-1:x0+31]=(30,16,50);a[y0:y0+112,x0:x0+30]=f
    shp(im,a,d['m'],x,y,sc,d=(10,9))
def rack(t,lev,drop,name=True,fl=0.):
    """two usual tubes, and one more"""
    im=LAB.copy();k=RACK[1];im[k]=(im[k]*.4).astype(np.uint8)
    tubef(im,0,52,262,.80,t);tubef(im,1,126,262,.80,t);y=lp(-190,262,drop);tubef(im,2,212,y,lev,t,'AMMONIA');
    if 0<fl<1:
        yb=lp(150,340,1);cv2.line(im,(212,int(-10)),(212,-8),(200,30,50),3)
    im[k]=RACK[0][k]
    for x in(52,126,212):cv2.ellipse(im,(x,356),(33,6),0,0,360,(14,18,32),-1);cv2.ellipse(im,(x,355),(29,4),0,0,360,(150,40,60),-1)
    return im
# ------------------------------------------------ paper: the name can wait
def _desk():
    im=np.zeros((H,W,3),np.uint8);v=.42+.10*np.sin(Y/5.+4*n30+X/60.)+.06*n14+.03*n2;R(im,np.ones((H,W),bool),v,'0c1c1c 143432 20504a 347268 549a8a 8cc6b2',.9);P=np.array([(38,54),(226,40),(250,372),(56,384)],np.int32);z=np.zeros((H,W),np.uint8);cv2.fillPoly(z,[P],1);z=z>0;sh(im,z,14,12,.45);R(im,z,.80-.0006*(X+Y)+.03*n14+.02*n2,'a89c84 cec4ac eae2cc f8f4e6 fffdf6',.6);cv2.polylines(im,[P],True,(40,30,30),1);return im
DESK=_desk()
def paper(t,k):
    im=DESK.copy();A=cv2.getRotationMatrix2D((144,212),4,1.);z=np.zeros((H,W,3),np.uint8);z[:]=(1,2,3)
    txt(z,(58,74),'LAB REPORT',VT(32),(30,40,70));cv2.rectangle(z,(56,108),(228,111),(40,130,120),-1);txt(z,(58,124),'NAME OF',VT(32),(60,60,80));txt(z,(58,150),'DISEASE',VT(32),(60,60,80))
    cv2.rectangle(z,(58,186),(226,236),(60,60,80),2);n=int(t*3)%4
    for i in range(3):cv2.circle(z,(104+38*i,211),7,(90,90,110) if i<n else (214,206,190),-1)
    for i in range(5):cv2.rectangle(z,(58,258+20*i),(58+[160,130,150,90,120][i],262+20*i),(200,190,170),-1)
    z=cv2.warpAffine(z,A,(W,H),flags=0,borderValue=(1,2,3));q=(z!=(1,2,3)).any(-1);im[q]=z[q];cx,cy=222,120;clock(im,cx,cy,40,k*30);return im
def clock(im,cx,cy,r,a):
    k=np.hypot(X-cx,Y-cy)<r+6;sh(im,k,10,9,.5)
    for q,c in((r+6,(16,12,26)),(r+4,(196,60,70)),(r,(250,244,230))):cv2.circle(im,(cx,cy),q,c,-1)
    for i in range(12):z=i*math.pi/6;cv2.line(im,(int(cx+(r-7)*math.cos(z)),int(cy+(r-7)*math.sin(z))),(int(cx+(r-2)*math.cos(z)),int(cy+(r-2)*math.sin(z))),(50,40,60),2)
    for q,l,w in((a,r-10,3),(a/12,r-18,4)):z=q-math.pi/2;cv2.line(im,(cx,cy),(int(cx+l*math.cos(z)),int(cy+l*math.sin(z))),(30,20,40),w)
    cv2.circle(im,(cx,cy),3,(210,40,50),-1)
# ------------------------------------------------ treatment
def stopp(t,q):
    """protein stream from the bottle halts at a barrier"""
    im=HERO.copy();bottle(im,96,132,.92,-128);s=1-q;ph=lp(t*46,0,0)
    P=bez([(196,214),(214,262),(196,330),(168,400),(160,540)],60);run=int(60*(1-.62*q))
    pts(im,P,(20,16),((40,34,80),(70,64,120)));sp_=(t if q<=0 else 0)
    for i in range(17):
        u=((sp_*.9 if q<=0 else .0)+i/17)%1
        if q>0 and u>.36+.5*(1-q):continue
        p=P[int(u*59)];sp(im,BDL[i%4],p[0],p[1]+(1.0*math.sin(t*20+i) if q>0 else 0))
    if q>0:
        k=ss(q,0,.6);r=int(46*(1+.25*(1-k))*k)
        if r>6:
            c=(198,318);cv2.circle(im,(c[0]+7,c[1]+8),r,(16,14,40),-1);cv2.circle(im,c,r,(60,6,16),-1);cv2.circle(im,c,r-2,(252,246,238),-1);cv2.circle(im,c,r-6,(222,36,54),-1);cv2.circle(im,(c[0]-3,c[1]-3),max(1,r-10),(238,66,78),-1);cv2.circle(im,c,max(1,r-11),(222,36,54),-1)
            if r>40:
                for x in(-15,5):cv2.rectangle(im,(c[0]+x,c[1]-20),(c[0]+x+10,c[1]+20),(255,250,240),-1)
    return im
def _vein():
    im=np.zeros((H,W,3),np.uint8);d=np.abs(Y-322-5*np.sin(X/44.));k=d<76;R(im,k,.46-.22*(d/60)**2+.08*n14+.03*n2,'22040e 460a1c 721628 a02838 c4484a');w=(d>=60)&(d<76);R(im,w,.62+.16*np.sin(d*1.2)+.05*n2-.02*(d-60),'141c4a 283a80 4866b4 80a0dc c0d6f4');im[(np.abs(d-60)<1)|(np.abs(d-76)<1)]=(14,8,34);return im,k
VEI=_vein();CRY=[scale(s,1.4) for s in SG[1::2]]
DL=bez([(112,206),(112,240),(150,222),(192,226),(208,252),(213,278)],50)
def drip(t,q,low=0.):
    im=LAB.copy();im[VEI[1]]=VEI[0][VEI[1]]
    for i in range(20):x=(RN[i,0]*380+t*90*(.7+.6*RN[i,1]))%380-40;y=322+(RN[i,2]-.5)*92;sp(im,CELLS[int(i+t*3)%3],x,y+3*math.sin(t*2+i))
    for i in range(34):
        s=.7+.6*RN[i,3];x=214+((t*100*s+RN[i,4]*150)%150);
        if x-214<220*q:sp(im,CRY[i%4],x,284+(x-214)*.35*(1)+ (RN[i,5]-.3)*60)
    n=max(2,int(50*cl(q*1.8)));pts(im,DL[:n],(11,8,4,2),((14,30,50),(120,176,206),(196,232,246),(250,255,255)))
    for i in range(10):
        u=(t*.8+i/10)%1
        if u*49<n:p=DL[int(u*49)];sp(im,SG[(i%4)*2],p[0],p[1])
    if q>.5:cv2.rectangle(im,(196,252),(230,268),(20,30,60),-1);cv2.rectangle(im,(197,253),(229,267),(250,140,170),-1);cv2.rectangle(im,(197,253),(229,256),(255,200,214),-1)
    hang(im,BAGG,106,90,t);return im
def _musc():
    im=np.zeros((H,W,3),np.uint8);u=X*.94+Y*.34;w=-X*.34+Y*.94;f=np.floor((w+4*np.sin(u/60.))/46.);d=((w+4*np.sin(u/60.))%46.)/46.-.5;v=.62-.95*d*d*2.2-.25*d+.03*n2+.05*n14;s=np.sin((u+f*9)*2*np.pi/13.);v=v+.13*np.sign(s)*(np.abs(s)>.25);R(im,np.ones((H,W),bool),v,'2a0610 56101e 8a2230 b84044 dc6c60 f4a48c fcd6c0',.8);g=np.abs(d)>.455;im[g]=(40,8,20);z=np.abs(s)<.06;im[z&~g]=(110,26,40)
    for i in range(9):cx,cy=RN[i,0]*300,RN[i,1]*520;k=(((X-cx)*.94+(Y-cy)*.34)/11)**2+((-(X-cx)*.34+(Y-cy)*.94)/4.4)**2<1;R(im,k,.6-.03*(X-cx)-.05*(Y-cy),'1c0c34 3c2060 684090 9c74c0')
    return im
MUS=_musc()
def muscle(t,q):
    """chains lie in the fibres; one end lifts as if to break off, then settles when sugar comes past"""
    im=MUS.copy()
    for j,(cx,cy) in enumerate(((120,110),(170,216),(130,318),(180,420))):
        n=13;P=snake(cx,cy,n,t*.4,j,L=17,amp=5,ang=.35);l=(1-q)*22*np.clip((np.arange(n)-8)/4,0,1)**1.3;P[:,1]-=l*(1+.25*math.sin(t*14+j));P[:,0]+=l*.3;pts(im,P+[5,8],(16,),((70,14,30),));chain(im,P,[(i*3+j)%4 for i in range(n)])
    for i in range(34):
        u=(t*.75+RN[i,0])%1;x=-30+360*u;y=RN[i,1]*560-60+90*u
        if u<q*1.3+.1:sp(im,CRY[i%4],x,y)
    return im
PHB=_glow('1a0c1e 34163a 582458 86387a b85c98 e498b8',(150,250),3)
def phone(t,q):
    im=PHB.copy();k=(Y>330);R(im,k,.40-.0012*(Y-330)+.06*np.sin(X/30.+Y/6.+3*n14)+.03*n2,'1a0c10 3a1a1e 60302e 8c4e42 b87a60 dcae8a');im[np.abs(Y-330)<1]=(20,8,14)
    a,m=PR['ph'];a=a.copy();txt(a,(143,74),'CALL'+'.'*(int(t*4)%4),VT(32) if False else VT(32),(150,255,200),'mm') if False else None;shp(im,a,m,150,318,1.22,0,d=(16,12))
    x0,y0=150+(143-115)*1.22,318+(69-95)*1.22
    b,mm=PR['hs'];x=lp(74,96,q);y=lp(306,176,q);r=lp(0,28,q)+2*math.sin(t*30)*(1-q);P=bez([(70,372),(20,360),(26,280),(60,300),(x-4,y+80)],40);n=np.arange(40);P=P+np.stack([4*np.sin(n*1.9),4*np.cos(n*1.9)],1);pts(im,P,(6,3),((10,16,34),(80,130,184)));shp(im,b,mm,x,y,1.22,r,d=(14,12))
    if q>.8:
        for i in range(3):
            u=(t*1.1+i/3)%1;c=(x+40,y-60);k=(np.abs(np.hypot(X-c[0],Y-c[1])-14-70*u)<1.5)&(np.abs(np.arctan2(Y-c[1],X-c[0])+.5)<.7)&(BM<1.1*(1-u));im[k]=(255,230,160)
    return im
# ------------------------------------------------ the score: a glass column of ammonia, one bottle per feed
def gauge(v,t,t0,val,feeds=0):
    w=np.pad(v,((0,0),(0,90),(0,0)),mode='edge');_gauge(w,t,t0,val,feeds);v[:]=w[:,:VW]
def _gauge(v,t,t0,val,feeds=0,x=238,y0=62,y1=262):
    k=ss(t,t0,t0+.18);
    if k<=.02:return
    dx=int(60*(1-k));x+=dx;bad=val>.55
    X0=x-9;cv2.rectangle(v,(X0-4,y0-6),(x+15,y1+10),(10,6,18),-1);cv2.rectangle(v,(X0-3,y0-5),(x+14,y1+9),(120,112,150),-1);cv2.rectangle(v,(X0-1,y0-3),(x+12,y1+7),(16,12,30),-1)
    h=y1-y0;top=int(y1-h*cl(val)+1.5*math.sin(t*6));yy=np.arange(max(y0,top),y1+5)
    for i in range(X0+2,x+10):
        u=(i-X0-2)/(x+7-X0);c=np.array((214,150,255)) if u<.16 else np.array((170,92,246)) if u<.5 else np.array((120,48,206)) if u<.82 else np.array((78,24,150));o=int(round(1.4*math.sin(i*.6+t*7)));v[max(y0,top+o):y1+5,i]=c
    v[max(y0,top)-1:max(y0,top)+1,X0+2:x+10]=(240,214,255)
    for i in range(7):
        u=(t*.6+i/7)%1;yy=int(lp(y1,top+4,u))
        if yy>top+3:xx=X0+5+(i*5)%14;v[yy-1:yy+1,xx:xx+2]=(236,204,255)
    for i in range(1,10):yy=int(y1-h*i/10);v[yy,X0-1:X0+(7 if i%5==0 else 4)]=(224,220,240)
    if bad and int(t*5)%2:cv2.rectangle(v,(X0-4,y0-6),(x+15,y1+10),(255,60,80),2)
    w=100;xa=264-w+dx;v[24:52,xa-2:xa+w][:]=(10,6,18);cv2.rectangle(v,(xa,25),(xa+w-3,50),(30,18,56),-1);cv2.rectangle(v,(xa,25),(xa+w-3,26),(180,100,250),-1);txt(v,(xa+w//2-1,39),'AMMONIA',VT(32),(255,150,160) if bad and int(t*5)%2 else (226,190,255),'mm')
    for i in range(feeds):
        yy=y1-16-34*i;xx=x-30;f=MBOT;hh,ww=f[1].shape;q=v[yy-hh//2:yy-hh//2+hh,xx-ww//2:xx-ww//2+ww];q[f[1]]=f[0][f[1]]
MBOT=scale(PR['bot'],.13)
MBOT=(cv2.resize(PR['bot'][0],(20,38),interpolation=cv2.INTER_AREA),cv2.resize(PR['bot'][1].astype(np.uint8),(20,38),interpolation=0)>0)
