"""painted parts and small helpers"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/saltbrake']
from kit import *
import kit,facepe as FP
AA='/home/claude/px/vid/saltbrake/a/';ld=lambda n:pickle.load(open(AA+n+'.pkl','rb'))
BT=np.tile(B8+.5,(66,38))[:H,:W];K3=np.ones((3,3),np.uint8)
WARD=ld('ward');CE=ld('cells');SEC=ld('sec');WI=ld('wire');WG=ld('wag');PR=ld('prop');BAG=ld('bag');SYR=ld('syr');DOC=ld('doc');BR=asset('brain_side')
GN=(60,214,140);RD=(240,72,80);AM=(250,186,62);CYN=(110,220,255);SALTC=(196,176,214)
nz={k:noise(H,W,s,k) for k,s in((1,30),(2,7),(3,3),(4,14))}
def cl(x,a=0.,b=1.):return max(a,min(b,x))
def cube(im,x,y,s=4,a=0.):
    """a grain of salt: little lit cube"""
    x,y=int(round(x)),int(round(y));h=im.shape
    if not(-9<x<h[1]+9 and -9<y<h[0]+9):return
    P=np.array([(0,-1),(.9,-.45),(.9,.55),(0,1.05),(-.9,.55),(-.9,-.45)]);c,q=math.cos(a),math.sin(a);R=np.array([[c,-q],[q,c]]);f=lambda I:np.int32(np.round((np.array(I)@R.T)*s+[x,y]));o=(0,.05)
    cv2.fillPoly(im,[np.int32(np.round(P@R.T*(s+1.4)+[x,y]))],(26,14,44));cv2.fillPoly(im,[f([P[0],P[1],o,P[5]])],(255,255,255));cv2.fillPoly(im,[f([P[5],o,P[3],P[4]])],(222,212,238));cv2.fillPoly(im,[f([o,P[1],P[2],P[3]])],(158,142,192))
def dropw(im,x,y,r=3):
    x,y,r=int(round(x)),int(round(y)),int(r)
    if not(-9<x<im.shape[1]+9 and -9<y<im.shape[0]+9):return
    cv2.circle(im,(x,y),r+1,(6,20,60),-1);cv2.circle(im,(x,y),r,(48,150,236),-1);cv2.circle(im,(x+(r>2),y+(r>2)),max(1,r-2),(24,104,200),-1);im[max(0,y-r//2):max(0,y-r//2)+1+(r>3),max(0,x-r//2):max(0,x-r//2)+1+(r>3)]=(220,246,255)
def rbc(im,x,y,r,a,q=.55):
    x,y=int(x),int(y);b=max(2,int(r*q));cv2.ellipse(im,(x,y),(int(r)+1,b+1),a,0,360,(60,6,20),-1);cv2.ellipse(im,(x,y),(int(r),b),a,0,360,(204,44,48),-1);cv2.ellipse(im,(x,y),(int(r*.55),max(1,int(b*.5))),a,0,360,(136,18,34),-1);cv2.ellipse(im,(x,y),(int(r*.78),max(1,int(b*.75))),a,190,270,(255,138,116),2 if r>14 else 1)
# ---------------------------------------------- score: a little wagon on a slope
def score(v,t,t0,q,word=None,t1=99.):
    y=int(lp(-60,24,ss(t,t0,t0+.18)*(1-ss(t,t1-.14,t1))));x,w,h=36,198,50
    if y<-54:return
    a=max(0,y);v[max(0,y+3):y+h+3,x+3:x+w+3]=(10,6,18);v[max(0,y-2):y+h+2,x-2:x+w+2]=(206,190,220);v[a:y+h,x:x+w]=(26,16,46)
    if y<0:return
    col=RD if q<.4 else GN if q<.75 else AM;word=word or('LOW' if q<.4 else 'NORMAL' if q<.75 else 'HIGH');txt(v,(x+7,y+11),'SODIUM',VT(32),(244,236,250),'lm');txt(v,(x+w-7,y+11),word,VT(32),col,'rm')
    f=lambda k:(int(x+12+k*(w-24)),int(y+h-7-k*13))
    for k0,k1,c in((0,.4,RD),(.4,.75,GN),(.75,1,AM)):cv2.line(v,f(k0),f(k1),tuple(int(i*.75) for i in c),3)
    X,Y=f(cl(q));Y-=7;v[Y-4:Y+3,X-7:X+8]=(10,6,18);v[Y-3:Y+2,X-6:X+7]=(70,190,186);v[Y-6:Y-3,X-4:X+5]=(255,255,255);v[Y+2:Y+5,X-5:X-2]=v[Y+2:Y+5,X+3:X+6]=(230,220,240)
# ---------------------------------------------- the big gauge on the ward wall
def _dial():
    R=70;n=2*R+9;Y,X=np.mgrid[0:n,0:n]-(R+4.);d=np.hypot(X,Y);a=np.degrees(np.arctan2(-Y,X));im=np.zeros((n,n,3),np.uint8);m=d<R+2;b=np.tile(B8,(n//8+1,n//8+1))[:n,:n]
    rp=lambda v,p:hx(p)[np.clip(np.floor(np.clip(v,0,.99)*len(hx(p))+b*.8),0,len(hx(p))-1).astype(int)]
    im[m]=(20,8,26);k=d<R;im[k]=rp(.5-.45*(X+Y)/R/1.4,'5a3408 8c5a14 c48a28 eab848 fce08c fffae0')[k];k=d<R-9;im[k]=(40,22,30);k=d<R-11;im[k]=rp(.80-.15*(X+Y)/R/1.4-.12*(d/R)**4,'c0b4a0 dcd2be f0e8d8 fbf6ea ffffff')[k]
    g=(a+360+60)%360                                    # 240 deg sweep: left low .. right high
    s=(210-((a+360)%360 if True else 0)+360)%360/240.;r=(d>R-27)&(d<R-15)
    for p,q,c in((0,.38,RD),(.38,.66,(44,176,116)),(.66,1,(238,160,44))):k=r&(s>=p)&(s<q);im[k]=np.array(c)
    for i in range(13):
        k=(np.abs(s-i/12)*d<.9*(1.6 if i%3==0 else 1)*.35*0+.55)&(d>R-27)&(d<R-(12 if i%3==0 else 18));im[k]=(40,22,30)
    return im,m
DI,DM=_dial()
def gauge(im,cx,cy,q,tk=0.,jit=0.):
    h,w=DM.shape;y0,x0=cy-h//2,cx-w//2;sh=im[y0+7:y0+7+h,x0+6:x0+6+w];sh[DM]=(sh[DM]*.62).astype(np.uint8);s=im[y0:y0+h,x0:x0+w];s[DM]=DI[DM]
    py=cy+h//2+10;im[py-10:py+17,cx-42:cx+48]=(im[py-10:py+17,cx-42:cx+48]*.6).astype(np.uint8);im[py-13:py+13,cx-46:cx+46]=(30,12,24);im[py-12:py+12,cx-45:cx+45]=(214,162,62);im[py-12:py-10,cx-45:cx+45]=(255,232,160);txt(im,(cx+1,py),'SODIUM',VT(32),(44,20,30),'mm');wd,co=('LOW',(200,34,52)) if q<.38 else ('NORMAL',(20,130,84)) if q<.66 else ('HIGH',(190,110,10));txt(im,(cx+1,cy+27),wd,VT(32),co,'mm')
    a=math.radians(210-240*cl(q+jit,.02,.98));e=(int(cx+46*math.cos(a)),int(cy-46*math.sin(a)));b=(int(cx-11*math.cos(a)),int(cy+11*math.sin(a)));cv2.line(im,b,e,(30,10,22),7);cv2.line(im,b,e,(214,40,56),3);cv2.circle(im,(cx,cy),8,(30,10,22),-1);cv2.circle(im,(cx,cy),6,(234,184,72),-1);cv2.circle(im,(cx-2,cy-2),2,(255,244,200),-1)
def tick(im,x,y,s,q,col=GN):
    P=np.array([(-.55,.02),(-.16,.42),(.62,-.52)])*s+[x,y];n=2*cl(q);a=[P[0]]
    if n>0:a.append(lp(P[0],P[1],min(1,n)))
    if n>1:a.append(lp(P[1],P[2],n-1))
    if len(a)>1:cv2.polylines(im,[np.int32(np.round(a))],False,(8,50,34),int(s*.30)+4);cv2.polylines(im,[np.int32(np.round(a))],False,col,int(s*.30))
def day(v,t,t0,word,x=150,y=30,old=None,col=(206,48,62)):
    """tear-off calendar page; the old one flies off at t0"""
    w=len(word)*12+22;h=58;q=t-t0
    def page(s,px,py):
        px,py=int(px),int(py)
        if py<-h or py>VH-h or px<0 or px+w>VW:return
        a=max(0,py);v[max(0,py+3):py+h+3,px+3:px+w+3]=(16,8,20);v[max(0,py-1):py+h+1,px-1:px+w+1]=(26,12,26);v[a:py+h,px:px+w]=(250,244,232);v[a:max(0,py+15),px:px+w]=col
        if py>=0:
            for k in(.25,.75):cv2.circle(v,(int(px+w*k),py+7),3,(26,12,26),-1)
            txt(v,(px+w//2,py+37),s,VT(32),(30,18,36),'mm')
    if old is None:page(word,x,lp(-60,y,ss(q,0,.14)))
    else:
        page(word if q>0 else old,x,y)
        if 0<q<.3:
            u=q/.3;w0=w;page(old,x+0*u,y+ (260*u*u if u<.6 else 999)) if 0 else None
# ---------------------------------------------- ward
def ward(n,t):
    F=WARD[n][[0,1,2,1][int(t*1.7)%4]][1 if (t%2.9)<.11 else 0].copy()
    return F
# ---------------------------------------------- blood, close
def _bl():
    v=.50+.16*nz[1]+.10*nz[4]+.05*nz[2]-.5*np.abs(X_/W-.42)**1.6;im=ramp(np.clip(v,0,.99),hx('2c030c 520a18 7e1222 a81e2c cc3a3a e2604c'),.9)
    for s in(0,1):
        x=(lambda y:12+5*np.sin(y*.02+s*2)) (Y_);d=(X_-x) if s==0 else (W-x-X_);k=d<0;im[k]=ramp(np.clip(.55+.03*d+.08*nz[3],0,.99),hx('4a1428 7c2a3c ac4a52 d87468 f4a488'),.8)[k];e=np.abs(d)<1.2;im[e]=(30,6,20)
    return im
BL=_bl()
def blood(t,salt,water,seed=5,sp=60.):
    im=BL.copy();r=np.random.default_rng(seed);J=[]
    for i in range(24):J.append((r.uniform(.5,1),'r',r.uniform(26,274),r.uniform(0,600),r.uniform(0,180),r.uniform(.45,.85)))
    for i in range(110):
        if i<water:J.append((r.uniform(.3,.9),'w',r.uniform(20,280),r.uniform(0,600),r.uniform(0,6),0))
        else:r.uniform(size=4)
    r=np.random.default_rng(seed+1)
    for i in range(120):
        p=(r.uniform(.4,1.05),'s',r.uniform(20,280),r.uniform(0,600),r.uniform(0,6),0)
        if i<salt:J.append(p)
    for z,k,x,y0,a,q in sorted(J,key=lambda j:j[0]):
        y=(y0+t*sp*z*(1.25 if k=='r' else 1))%600-40;x+=6*math.sin(t*1.3*z+a)
        if k=='r':rbc(im,x,y,25*z,a+t*26*z,q)
        elif k=='w':dropw(im,x,y,2+5*z)
        else:cube(im,x,y,3+6*z,a+t*.8)
    return im
# ---------------------------------------------- cells
def cells(n,s):return CE[n]['F'][int(round((cl(s,-1,1)+1)*6))].copy()
def flowp(im,n,t,out,amt,kind='w',num=70,seed=3,sp=1.1,sz=0):
    """grains or drops crossing between the vessel and the cells. out: False into cells"""
    r=np.random.default_rng(seed);C=CE[n]['C'];xr=CE[n]['xr']
    for i in range(num):
        c=C[i%len(C)];a=r.uniform(0,6.28);q=r.uniform(.15,.8)*c[2];e=np.array([c[0]+q*math.cos(a),c[1]+q*math.sin(a)]);b=np.array([r.uniform(4,xr-16),np.clip(e[1]+r.uniform(-60,60),8,512)]);m=np.array([(e[0]+b[0])/2,(e[1]+b[1])/2+r.uniform(-34,34)]);u=(t*sp*r.uniform(.7,1.3)+r.uniform())%1
        if i>=amt*num:continue
        if out:u=1-u
        p=(1-u)**2*b+2*u*(1-u)*m+u*u*e
        (dropw(im,p[0],p[1],(4 if n=='near' else 3)+sz) if kind=='w' else cube(im,p[0],p[1],(5 if n=='near' else 4)+sz,a+t*2))
def vesrun(im,n,t,salt,water,sp=70,seed=9):
    """what streams by inside the vessel strip"""
    r=np.random.default_rng(seed);xr=CE[n]['xr'];q=im.copy()
    for i in range(7):rbc(q,r.uniform(8,xr-14),(r.uniform(0,600)+t*sp)%600-40,r.uniform(12,17),r.uniform(0,180)+t*30,r.uniform(.4,.7))
    for i in range(60):
        x,y,a=r.uniform(4,xr-8),(r.uniform(0,600)+t*sp*r.uniform(.8,1.2))%600-40,r.uniform(0,6)
        if i<salt:cube(q,x,y,4,a+t)
        r.uniform()
    for i in range(60):
        x,y=r.uniform(4,xr-8),(r.uniform(0,600)+t*sp*r.uniform(.8,1.2))%600-40
        if i<water:dropw(q,x,y,3)
    k=CE[n]['ves'];im[k]=q[k];return im
def inside(im,n,t,num,seed=6,s=0.):
    """salts kept inside the cells"""
    r=np.random.default_rng(seed);C=CE[n]['C']
    for i in range(60):
        c=C[i%len(C)];a,q=r.uniform(0,6.28),r.uniform(.50,.80)*c[2]*(1+.25*min(0,s))
        if i<num:cube(im,c[0]+q*math.cos(a+.1*math.sin(t+i)),c[1]+q*math.sin(a+.1*math.sin(t+i)),5 if n=='near' else 4,a+t*.4)
# ---------------------------------------------- wires
def wires(k,t,pulse=0.,stop=.42):
    im=WI['F'][int(round(cl(k)*13))].copy()
    if pulse:
        for i,P in enumerate(WI['path']):
            P=np.array(P)
            for j in range(2):
                u=(t*.85+i*.23+j*.5)%1;f=1. if stop>=1 else 1-ss(u,stop-.16,stop+.02)
                if f<=.03:continue
                for w in range(9):
                    uu=u-w*.011
                    if uu<0:continue
                    x,y=P[int(uu*(len(P)-1))];rr=int(round((9-w)*.95*f))
                    if rr>0:
                        k_=((X_-x)**2+(Y_-y)**2<rr*rr) if 0 else None;cv2.circle(im,(int(x),int(y)),rr,(255,252,214) if w<2 else (255,220,96) if w<5 else (240,150,40),-1)
    return im
# ---------------------------------------------- the track
PX=lambda n:(WG['x'][0]+n/2*.92-WG['xw'])*100;TS=math.tan(math.radians(13));SC=WG['scr']
def _pano():
    im=WG['pano'].copy()
    for n,s in((4,'+4'),(6,'+6'),(8,'+8'),(10,'+10')):
        x,y=(int(round(q)) for q in WG['plate'][n]);txt(im,(x+1,y-8),s,VT(48),(20,12,30),'mm');txt(im,(x+1,y+16),'mmol/L',VT(16),(20,12,30),'mm')
    return im
PANO=_pano()
def track(n,mode='push',i=0,bar=None,spd=0.,t=0.):
    im=PANO.copy();dx=PX(n);dy=-dx*TS
    if bar is not None:
        b,col,q=bar;x=int(WG['plate'][b][0]);y1=int(SC[1]-(x-SC[0])*TS)+6
        for y in range(int(lp(y1,WG['plate'][b][1]+30,q)),y1,1):
            if (y//7+0)%2==0:im[y,x-3:x+4]=col
            else:im[y,x-3:x+4]=(252,244,240)
    s=WG[mode][i%len(WG[mode])];x0,y0=int(s['o'][0]+dx),int(s['o'][1]+dy);h,w=s['m'].shape
    if spd:
        for j in range(9):
            yy=y0+30+j*14+int(5*math.sin(j*3));L=int((26+18*math.sin(j*7.+t*30))*spd);cv2.line(im,(x0-L-4,int(yy+L*TS)),(x0-4,yy),(255,236,240),2)
    a,b=max(0,y0),max(0,x0);k=s['m'][a-y0:560-y0,b-x0:900-x0];im[a:a+k.shape[0],b:b+k.shape[1]][k]=s['im'][a-y0:560-y0,b-x0:900-x0][k];return im
def viewp(im,cx,cy,z):
    hh,ww=im.shape[:2];w,h=VW/z,VH/z;cx=cl(cx,w/2,ww-w/2);cy=cl(cy,h/2,hh-h/2);A=np.array([[1/z,0,cx-w/2],[0,1/z,cy-h/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:(int((x-cx+w/2)*z),int((y-cy+h/2)*z)))
# ---------------------------------------------- brain in a storm
BBG=bgd('08061a 120e2c 1e1846 2c2464',7,(150,240,120))
def storm(im,x,y,sc,k,t,seed=0):
    m=put(im,BR['im'],BR['m'],x,y,sc)
    if k<=0:return
    r=np.random.default_rng(int(t*9)+seed);ys,xs=np.nonzero(m);ys_=ys<np.percentile(ys,72);xs,ys=xs[ys_],ys[ys_]
    for j in range(int(round(9*k))):
        i=r.integers(len(xs));p=np.array([xs[i],ys[i]],float);P=[p.copy()];a=r.uniform(0,6.28)
        for _ in range(6):a+=r.normal(0,1.);p=p+np.array([math.cos(a),math.sin(a)])*13*sc;P.append(p.copy())
        P=[np.int32(np.round(P))];cv2.polylines(im,P,False,(70,60,190),max(2,int(7*sc)));cv2.polylines(im,P,False,(150,220,255),max(1,int(3.2*sc)))
# ---------------------------------------------- senior on the phone
_dc={}
DBG=bgd('0c2024 143438 204c50 34686a 528a88',9,(80,150,110))
def senior(t):
    j=[0,1,2,1,3,1][int(t*8)%6];b=(t%2.6)<.10
    if (j,b) not in _dc:
        f=DOC['ph'][j];a=FP.paint(f['im'],f['P'],f['face'],o=.10 if b else .84,worry=.15,gaze=(.05,0)).copy();q=a.astype(int);k=(q[...,0]>q[...,1]*1.55)&(q[...,2]>q[...,1]*1.15)&~f['face'].astype(bool);a[k]=np.stack([q[...,1]*.9+10,q[...,2]*.75+10,q[...,0]*.98],-1).clip(0,255).astype(np.uint8)[k];_dc[(j,b)]=(a,f['m'])
    a,m=_dc[(j,b)];im=DBG.copy();im[m]=a[m];return im
