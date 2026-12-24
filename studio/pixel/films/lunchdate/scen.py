"""the lunch table by the sea, the glass man, the beads, the gauge"""
import sys;sys.path[:0]=['/home/claude/px/vid/lunchdate','/home/claude/px']
from kit import *
import functools
from man import Man
HERE='/home/claude/px/vid/lunchdate/';pk=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'))
HN,BD,ST_,FD,BODY,GUT,CAL=[pk(n) for n in('hand','bead','stone','food','body','gut','cal')];X,Y=X_,Y_
BB=lambda h,w:np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
BM=BB(H,W);dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),np.ones((n,n),np.uint8))>0;edge_=lambda m:dil(m)&~m
def tile(im,m,v,pal,d=.8):im[m]=ramp(np.clip(v,0,.99),hx(pal) if isinstance(pal,str) else pal,d)[m]
def ell(cx,cy,rx,ry):return ((X-cx)/rx)**2+((Y-cy)/ry)**2<1
def paste(im,a,m,x,y,al=1.):
    h,w=m.shape;x0,y0=int(round(x-w/2)),int(round(y-h/2));a0,b0=max(0,-x0),max(0,-y0);c,d=min(w,im.shape[1]-x0),min(h,im.shape[0]-y0)
    if c<=a0 or d<=b0:return
    k=m[b0:d,a0:c]
    if al<1:k=k&(BB(d-b0,c-a0)<al)
    im[y0+b0:y0+d,x0+a0:x0+c][k]=a[b0:d,a0:c][k]
def viewL(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2) if a<w else w/2;cy=cl(cy,b/2,h-b/2) if b<h else h/2;A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
# ---------------------------------------------------- small beads: shrink the big ones, one clean dark outline
def small(k,px,src,line):
    o=[]
    for a,m in BD[k,src]:
        f=np.where(m[...,None],a,0).astype(np.float32);M=cv2.resize(m.astype(np.float32),(px,px),interpolation=cv2.INTER_AREA);A=cv2.resize(f,(px,px),interpolation=cv2.INTER_AREA)/np.maximum(M,.01)[...,None];M=M>.45;A=np.pad(np.clip(A*1.06,0,255).astype(np.uint8),((2,2),(2,2),(0,0)));M=np.pad(M,2);e=dil(M)&~M;A[e]=line;o.append((A,M|e))
    return o
SP={('ca',s):small('ca',s,76,(24,26,62)) for s in(40,30,22,17,13)}|{('ox',s):small('ox',s,76,(4,30,18)) for s in(44,33,25,19,15)}|{('pr',s):small('pr',s,100,(20,20,40)) for s in(50,40,30,24)}|{('cr',j,s):small(('cr',j),s,90,(60,28,8)) if 0 else None for j in range(0) for s in()}
_a,_m=BD['ca',130][0];_a=_a.copy();_e=_m&~(cv2.erode(np.pad(_m,1).astype(np.uint8),np.ones((3,3),np.uint8))[1:-1,1:-1]>0);_a[_e]=(24,26,62);BD['ca',130]=[(_a,_m)]
for j in range(4):
    BD['c%d'%j,90]=BD['cr',j,90]
    for s in(60,44,32,24,17):SP['c%d'%j,s]=small('c%d'%j,s,90,(56,26,8))
def bead(im,k,s,x,y,i=0,al=1.,sh=True):
    if al<=0:return
    L=SP[k,s];a,m=L[int(i)%len(L)]
    if sh:q=np.zeros_like(a)+np.array([4,14,24],np.uint8);paste(im,q,m,x+2,y+3,.5*al)
    paste(im,a,m,x,y,al)
def big(im,k,px,x,y,i=0,al=1.):L=BD[k,px];a,m=L[int(i)%len(L)];paste(im,a,m,x,y,al)
def spark(im,x,y,q,r=22,col=(255,240,170),n=8):
    if not 0<=q<.32:return
    u=q/.32;R=r*(.35+.65*u)
    for i in range(n):a=i*6.283/n+.3;p=(int(x+R*.55*math.cos(a)),int(y+R*.55*math.sin(a)));e=(int(x+R*math.cos(a)),int(y+R*math.sin(a)));cv2.line(im,p,e,(150,90,30),3) if n>8 else None;cv2.line(im,p,e,col,2)
# ---------------------------------------------------- the room
YH=108.;WX,WY0,WR=196,96,70
def _room():
    im=np.zeros((H,W,3),np.uint8);n=noise(H,W,2,3);nb=noise(H,W,22,4)
    tile(im,Y>=0,.60+.07*nb+.03*n-.0010*(X-60)+.05*(noise(H,W,(1.2),9)>1.6),'7a2a34 a03c40 c4584e de7a66 f09c82 fbc0a2',.9)
    ar=((X-WX)/WR)**2+((Y-WY0)/66)**2<1;ar=(ar&(Y<=WY0))|((np.abs(X-WX)<WR)&(Y>WY0));fr=((np.abs(X-WX)<WR+9)&(Y>WY0))|((((X-WX)/(WR+9))**2+((Y-WY0)/75)**2<1)&(Y<=WY0));f=fr&~ar;tile(im,f,.74+.04*n-.12*(X>WX)+.06*(np.sin(np.arctan2(Y-WY0,X-WX)*22)*(Y<WY0)+np.sin(Y*.32)*(Y>=WY0)>.92)*-3,'7a5c58 b4948a dcc4b4 f4e6d6 fffaf0',.8);im[edge_(fr)]=(50,18,30);im[edge_(ar)&fr]=(70,40,50)
    tile(im,ar&(Y<122),.10+Y/150+.05*noise(H,W,6,5),'3aa4dc 62bee8 92d6f0 c4ecf6 f6f8ea',.9)
    for cx,cy,s in((168,70,1.),(232,58,.8)):
        c=np.zeros((H,W),bool)
        for dx,dy,r in((-14,3,8),(-4,-2,11),(8,0,9),(18,4,6)):c|=np.hypot(X-cx-dx*s,(Y-cy-dy*s)*1.35)<r*s
        c&=ar;tile(im,c,.85-.03*(Y-cy)+.05*n,'a8cce4 d4e8f4 ffffff ffffff')
    sea=ar&(Y>=122);tile(im,sea,.72-.006*(Y-122)+.10*np.sin(Y*1.5+2*np.sin(X/11+Y*.3))+.03*n,'0a5a86 1478a4 1e9abc 40bccc 80dcd8',.9);im[ar&(np.abs(Y-122)<1)]=(220,246,246)
    # bougainvillea hanging over the arch
    r=np.random.default_rng(5);P=bez([(300,8),(262,6),(226,22),(196,16),(150,34)],20);d,_=polyd(X,Y,P);im[d<1.6]=(66,44,30)
    for i in range(120):
        q=P[r.integers(20)];x,y=q[0]+r.normal(0,11),q[1]+r.normal(2,9)+abs(r.normal(0,9));s=r.uniform(3,5.5);k=np.hypot(X-x,(Y-y)*1.2)+.8*n<s;lf=i%3==0;tile(im,k,.62-.07*(Y-y)-.05*(X-x),'0c3a24 1a6234 38944a 80cc68' if lf else '7a0c50 b01c70 dc3c90 f878b4 ffb8d8',.7);e=edge_(k)&(Y>y);im[e]=(40,10,34)
    # table with a mint gingham cloth
    ty=184;tb=Y>=ty;D=np.maximum(Y-YH,1);u=(X-150)/D;z=300/D;c=.15;a=np.floor(u/c+.5)%2;b=np.floor(z/c)%2;v=.88-.20*a-.20*b+.025*n+.03*nb;fd=np.sin(u*3.1+z*1.1);v+=.03*fd;wv=((np.floor(X)+np.floor(Y))%2)*.03*(a+b==1);tile(im,tb,v+wv,'1c665c 348c7c 5cb29c 8ed0ba bce6d6 e2f6ec',.55)
    im[tb&(Y<ty+2)]=(60,110,104);k=(Y>=ty-3)&(Y<ty);im[k]=(im[k]*.55).astype(np.uint8);return im,ar&(Y>=123)&(Y<ty-3),ar
ROOM,SEA,ARCH=_room()
def scol(im,cx,cy,rx,ry,k=.55):q=(((X-cx)/rx)**2+((Y-cy)/ry)**2<1)&(Y>186);im[q]=(im[q]*np.array([k,k+.02,k+.10])).astype(np.uint8)
def room(t):
    im=ROOM.copy();g=SEA&(np.sin(X*.55+3*np.sin(Y*.8)+t*2.2)*np.sin(Y*1.1-t*1.7+X*.05)>.62);im[g]=(214,252,246)
    bx=150+((t*5+20)%110);p=np.array([(bx-9,122),(bx+9,122),(bx+6,127),(bx-6,127)],np.int32);k=np.zeros((H,W),np.uint8);cv2.fillPoly(k,[p],1);cv2.fillPoly(k,[np.array([(bx,103),(bx,120),(bx+9,120)],np.int32)],2);cv2.fillPoly(k,[np.array([(bx-2,107),(bx-2,120),(bx-8,120)],np.int32)],2);im[(k==1)&ARCH]=(150,48,40);im[(k==2)&ARCH]=(255,250,236)
    s=(Y>186)&(np.abs(((X-(Y-186)*.7-110)%170)-50)<30+3*math.sin(t*1.3))&(BM<.30);im[s]=np.minimum(255,im[s].astype(int)+22);return im
def fd(im,k,x,y,al=1.):a,m=FD[k];paste(im,a,m,x,y,al)
SX,SY=88,318;GX,GY=206,356                              # stone's plate ; foot of the milk glass
def table(t,lunch=True,saucer=True,tea=True,salt=True):
    im=room(t)
    if tea:scol(im,262,226,40,17);fd(im,'tea',258,208)
    if lunch:scol(im,140,246,112,48);fd(im,'lunch',132,232)
    if salt:scol(im,42,218,26,9);im=stamp(im,'salt',30,176,.62)
    if saucer:scol(im,SX+8,SY+14,92,42);fd(im,'plate',SX,SY)
    return im
def stamp(im,k,x,y,s,rot=0):a,m=FD[k];put(im,a,m,x,y,s,rot);return im
def glass(im,x,y,lv=.84,hand=False,rot=0.,sh=True):
    """x,y = foot of the glass. hand: True = with his hand"""
    d=(HN['hand'] if lv>.7 else HN['hand2']) if hand else HN['empty'] if lv<.1 else HN['alone'][.84 if lv>.7 else .62];bx,by=d['base'];h,w=d['m'].shape
    if sh and im.shape[0]==H:scol(im,x+14,y-4,44,15)
    A=cv2.getRotationMatrix2D((float(bx),float(by)),rot,1.);A[0,2]+=x-bx;A[1,2]+=y-by-0;a=cv2.warpAffine(d['im'],A,(im.shape[1],im.shape[0]),flags=0);m=cv2.warpAffine(d['m'].astype(np.uint8),A,(im.shape[1],im.shape[0]),flags=0)>0
    if hand:m=dil_arm(m,a,d,A,im)
    im[m]=a[m];return im
def dil_arm(m,a,d,A,im):
    """run the sleeve on to the edge of the picture"""
    e=d['im'][:,-3];q=d['m'][:,-3];ys=np.flatnonzero(q)
    if len(ys)==0:return m
    x1=A[0,0]*(d['m'].shape[1]-3)+A[0,1]*ys+A[0,2];y1=A[1,0]*(d['m'].shape[1]-3)+A[1,1]*ys+A[1,2]
    for j in range(0,220):
        xx=np.round(x1+j*A[0,0]).astype(int);yy=np.round(y1+j*A[1,0]+j*.22).astype(int);k=(xx>=0)&(xx<im.shape[1])&(yy>=0)&(yy<im.shape[0])
        if not k.any():break
        a[yy[k],xx[k]]=e[ys[k]]
        yb=np.clip(yy+1,0,im.shape[0]-1);a[yb[k],xx[k]]=e[ys[k]];m[yy[k],xx[k]]=True;m[yb[k],xx[k]]=True
    return m
def splash(im,x,y,q,n=12,col=(250,252,255)):
    if not 0<q<.45:return
    r=np.random.default_rng(8)
    for i in range(n):
        a=r.uniform(-2.7,-.45);v=r.uniform(60,150);px=x+math.cos(a)*v*q;py=y+math.sin(a)*v*q+260*q*q;s=2+i%3
        if 0<py<H-4 and 0<px<W-4:im[int(py)-1:int(py)+s+1,int(px)-1:int(px)+s+1]=(110,130,176);im[int(py):int(py)+s,int(px):int(px)+s]=col
def stone(im,x,y,i=0,b=False):a,m=ST_['b' if b else 's'][int(i)%len(ST_['b' if b else 's'])];paste(im,a,m,x,y)
# ---------------------------------------------------- him at the table
def _back():
    im=cv2.resize(ROOM[0:300],(420,420),interpolation=0)[:, 60:360];o=np.zeros((H,W,3),np.uint8);o[:420]=im[:420];o[420:]=im[419];return o
BACK=_back();BUST=Man('bust')
def cloth(im,y0):
    k=Y>y0;D=np.maximum(Y-y0+70,1);u=(X-150)/D;z=170/D;a=np.floor(u/.22+.5)%2;b=np.floor(z/.22)%2;tile(im,k,.88-.20*a-.20*b+.025*N2,'1c665c 348c7c 5cb29c 8ed0ba bce6d6 e2f6ec',.55);im[k&(Y<y0+2)]=(50,100,96)
N2=noise(H,W,2,3)
def him(t,y0=2,ty=386,**k):
    a=BUST.draw(**k);m=BUST.m;h,w=m.shape;br=int(round(1.4*math.sin(t*2.1)));im=BACK.copy();x0=(w-W)//2;sy=max(0,-(y0+br));dy=max(0,y0+br);n=min(h-sy,H-dy);q=np.zeros((H,W),bool);p=np.zeros((H,W,3),np.uint8);q[dy:dy+n]=m[sy:sy+n,x0:x0+W];p[dy:dy+n]=a[sy:sy+n,x0:x0+W];s=np.roll(np.roll(q,9,1),7,0)&~q;im[s]=(im[s]*.62).astype(np.uint8);im[dil(q)]=(30,10,20);im[q]=p[q]
    if ty:s=(Y>ty-10)&(Y<=ty);im[s]=(im[s]*.6).astype(np.uint8);cloth(im,ty)
    return im
def blink(t):return 0. if (t*.37+.31)%1>.96 else 1.
# ---------------------------------------------------- the glass man
def _body():
    m=BODY['skin']['m'];d=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,5);im=bgd('0a1024 101a38 18284e 223a66',4,(150,240,150));n=noise(H,W,2,5);nb=noise(H,W,16,7);v=.26+.10*nb*.6+.03*n+.42*np.clip(1-d/18,0,1)**1.6+.06*np.sin(X*.09+Y*.02+nb)-.0005*(X-150);tile(im,m,v,'0c2450 143a74 1c5496 2c74b4 54a0d0 98d4ec',.9);im[m&(d<1.7)]=(170,232,246);cv2.polylines(im,[np.array([(112,30),(150,74),(188,30)],np.int32)],False,(150,214,238),2);cv2.polylines(im,[np.array([(106,30),(150,82),(194,30)],np.int32)],False,(24,66,120),1);return im
BODY0=_body()
def body(t,gut=1.,kid=1.):
    im=BODY0.copy()
    for k,l in(('gut',gut),('kid',kid)):
        d=BODY[k];m=d['m'].copy()
        if k=='kid':m&=~((Y<120)&(BM>np.clip((Y-50)/70,0,1)));m&=~(BODY['gut']['m'] if gut>kid else np.zeros_like(m))
        elif kid>gut:pass
        a=d['im'];z=l if l>.05 else .0;q=(BM<max(.35,l))&m if l<1 else m;im[dil(m)&~m&(l>.5)]=(8,10,30);im[q]=np.clip(a[q]*lp(.55,1.,l)+np.array([20,50,90])*(1-l)*.8,0,255).astype(np.uint8)
    return im
def ring(v,x,y,r,t,col=(255,226,110)):
    R=int(r+2.5*math.sin(t*8))
    for i in range(16):a=i*22.5+t*40;cv2.ellipse(v,(int(x),int(y)),(R,R),0,a,a+13,(30,16,10),4);cv2.ellipse(v,(int(x),int(y)),(R,R),0,a,a+13,col,2)
# ---------------------------------------------------- score
def gauge(v,t,t0,val):
    y=int(lp(-52,26,ss(t,t0,t0+.2)));x0,x1,h=14,256,40
    if y<-38:return
    a,b=max(0,y),y+h;v[a:b+3,x0+2:x1+3]=(6,6,12);v[a:b,x0:x1]=(14,24,34);col=(90,230,150) if val<.4 else (250,190,60) if val<.7 else (255,84,84);v[a:max(a,y+2),x0:x1]=col
    if y<4:return
    x,cy=x0+13,y+14;cv2.fillPoly(v,[np.array([(x,cy-9),(x-6,cy+2),(x+6,cy+2)],np.int32)],(246,196,60));cv2.circle(v,(x,cy+3),6,(246,196,60),-1);cv2.circle(v,(x-2,cy+3),1,(255,246,200),-1);txt(v,(x0+26,y+14),'OXALATE IN URINE',VT(32),(232,240,236),'lm')
    n=14;f=val*n
    for i in range(n):
        xx=x0+9+i*16;c=col if i<f-.02 else (34,50,62);v[y+27:y+35,xx:xx+13]=c
        if i<f-.02:v[y+27:y+29,xx:xx+13]=np.minimum(255,np.array(c)+60)
def tick(v,x,y,q=1.):
    p=[(x-10,y),(x-2,y+9),(x+13,y-11)]
    for w,c in((8,(6,40,30)),(4,(60,220,140))):
        if q>0:cv2.line(v,p[0],p[1],c,w)
        if q>.5:cv2.line(v,p[1],p[2],c,w)
def xx_(v,x,y,q,r=15,w=1.):
    for a,b,t0 in(((x-r,y-r),(x+r,y+r),0),((x+r,y-r),(x-r,y+r),.12)):
        k=cl((q-t0)/.09)
        if k>0:
            e=(int(lp(a[0],b[0],k)),int(lp(a[1],b[1],k)))
            for th,c in((9,(60,6,16)),(6,(226,34,52)),(2,(255,140,140))):cv2.line(v,(int(a[0]),int(a[1])),e,c,int(th*w))
def _ic(a,m,s):
    ys,xs=np.nonzero(m);a=a[ys.min():ys.max()+1,xs.min():xs.max()+1];m=m[ys.min():ys.max()+1,xs.min():xs.max()+1];k=s/max(m.shape);z=(max(1,int(m.shape[1]*k)),max(1,int(m.shape[0]*k)));return cv2.resize(a,z,interpolation=cv2.INTER_AREA),cv2.resize(m.astype(np.float32),z,interpolation=cv2.INTER_AREA)>.5
IC=dict(milk=_ic(HN['alone'][.84]['im'],HN['alone'][.84]['m'],44),salt=_ic(*FD['salt'],44))
_w=HN['alone'][.84];_a=_w['im'].copy();_a[_w['milk']]=np.clip(_a[_w['milk']]*np.array([.36,.70,.98]),0,255).astype(np.uint8);WATER=dict(im=_a,m=_w['m']);IC['water']=_ic(_a,_w['m'],44)
def chip3(v,t,t0,y,ic,a,ok=True):
    q=t-t0
    if q<0:return
    x=int(lp(-250,16,ss(q,0,.2)));w,h=238,56;x0=max(0,x);x1=x+w
    if x1<4:return
    v[y+4:y+h+4,x0+4:x1+4]=(20,30,40);v[y-2:y+h+2,x0:x1+2]=(24,20,34);v[y:y+h,x0:x1]=CREAM[y:y+h,x0:x1];v[y:y+3,x0:x1]=(40,170,140);A,M_=IC[ic]
    if x>=0:paste(v,A,M_,x+25,y+h//2+1);txt(v,(x+50,y+h//2+1),a,VT(32),(22,18,30),'lm');tick(v,x+32,y+h//2+12,cl((q-.2)/.15)) if q>.2 else None
