"""shirtbutton: skin in section (terracotta roof, teal woven floor), the mole from above, block of skin, lab slide"""
import sys;sys.path[:0]=['/home/claude/px/vid/shirtbutton','/home/claude/px']
from kit import *
import kit
from scipy.ndimage import gaussian_filter as gf
HERE='/home/claude/px/vid/shirtbutton/';pk=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'))
u8=lambda a:np.clip(a,0,255).astype(np.uint8)
def dz(h,w):return np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
DZ=dz(VH,VW);RR=np.random.default_rng(11).random((900,6))
def paste(im,a,m,x,y,al=1.,tint=None):
    h,w=m.shape;x,y=int(round(x-w/2)),int(round(y-h/2));H_,W_=im.shape[:2];x0,y0,x1,y1=max(0,x),max(0,y),min(W_,x+w),min(H_,y+h)
    if x1<=x0 or y1<=y0 or al<=0:return
    q=m[y0-y:y1-y,x0-x:x1-x]
    if al<1:q=q&(dz(y1-y0,x1-x0)<al)
    b=a[y0-y:y1-y,x0-x:x1-x]
    if tint is not None:b=u8(b*(1-tint[1])+np.array(tint[0])*tint[1])
    im[y0:y1,x0:x1][q]=b[q]
def P_(im,d,x,y,s=1.,rot=0.,al=1.,tint=None):
    a,m=d['im'],d['m']
    if s!=1 or rot:
        h,w=m.shape;n=int(math.hypot(h,w)*s)+3;A=cv2.getRotationMatrix2D((w/2,h/2),rot,s);A[0,2]+=n/2-w/2;A[1,2]+=n/2-h/2;a=cv2.warpAffine(a,A,(n,n),flags=0);m=cv2.warpAffine(m.astype(np.uint8),A,(n,n),flags=0)>0
    paste(im,a,m,x,y,al,tint)
def viewL(im,cx,cy,z,clampy=True):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2) if a<w else w/2;cy=(cl(cy,b/2,h-b/2) if b<h else h/2);A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
def glow(im,x,y,r,k,col,mx=.6):
    h,w=im.shape[:2];x0,x1,y0,y1=max(0,int(x-r)),min(w,int(x+r)),max(0,int(y-r)),min(h,int(y+r))
    if x1<=x0 or y1<=y0 or k<=0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/r;q=B8[yy%8,xx%8]+.5<k*np.clip(1-d,0,1)**1.2;z=im[y0:y1,x0:x1];z[q]=u8(z[q]*(1-mx)+np.array(col)*mx)
# ================================================================ SECTION WORLD
SW,SH=420,760;SY,SX=np.mgrid[0:SH,0:SW].astype(float);SD=dz(SH,SW);MX=210.
def sn(s,seed):return noise(SH,SW,s,seed)
xs_=np.arange(SW,dtype=float)
TOPc=126+5*np.sin(xs_*.021+1)+2.2*np.sin(xs_*.083)+1.2*np.sin(xs_*.21)       # surface
DEJc=214+17*np.sin(xs_*2*np.pi/62.+.9+.25*np.sin(xs_*.03))+4*np.sin(xs_*.043+2)      # wavy border
top=lambda x:float(np.interp(x,xs_,TOPc));dej=lambda x:float(np.interp(x,xs_,DEJc));FATY=640
P_AIR=hx('0a1638 0f2150 162e68 1f3c80 2c4e98 3e64ae 587ec2');P_COR=hx('5a3410 86561c b47e30 d8a548 f0c86c fce2a0 fff4d4');P_EPI=hx('5a1a16 86301e ae4a2c cc663c e48552 f4a470 fcc496 ffe0c0')
P_DER=hx('03161e 07242e 0b3440 114654 195a68 24707c 348890 4ea2a4 74bcb8 a4d8d0');P_FAT=hx('5a2e06 8a4c08 b87012 dc9626 f2b944 fcd672 ffeea8 fffbe0')
def voro(cx,cy,ax=1.,ay=1.,w=SW,h=SH):
    """nearest two seeds: id, d1, d2"""
    from scipy.spatial import cKDTree
    t=cKDTree(np.stack([cx/ax,cy/ay],1));q=np.stack([(np.mgrid[0:h,0:w][1]/ax).ravel(),(np.mgrid[0:h,0:w][0]/ay).ravel()],1);d,i=t.query(q,k=2);return i[:,0].reshape(h,w),d[:,0].reshape(h,w),d[:,1].reshape(h,w)
VEN=bez([(-10,474),(60,452),(130,470),(210,446),(290,424),(360,448),(430,430)],60);ART=bez([(-10,540),(70,556),(150,528),(230,548),(310,520),(370,536),(430,512)],60)
LYM=bez([(300,306),(292,340),(318,384),(312,436),(338,500),(326,580),(350,660),(344,780)],70)
def _loops():
    o=[]
    for i in range(-1,8):
        # a papilla is where the border is highest
        x0=i*62+20;xx=np.arange(max(0,x0-31),min(SW-1,x0+31));
        if len(xx)<10:continue
        x=float(xx[np.argmin(DEJc[xx])]);y=dej(x)+17
        if not 14<x<SW-14:continue
        yv=float(np.interp(x-9,VEN[:,0],VEN[:,1]));ya=float(np.interp(x+9,ART[:,0],ART[:,1]));mid=y+74
        g=np.random.default_rng(i+30);k1,k2=g.uniform(9,17,2)*g.choice([-1,1],2);p1,p2=g.uniform(0,6,2)
        def side(sg,yb,k,p):
            yy=np.linspace(yb,y+4,44);w=np.clip((yy-y-14)/70,0,1)*np.clip((yb-yy)/30,0,1);xx=x+sg*(6.5+5*np.clip((yy-y)/160,0,1))+w*(k*np.sin((yy-y)/34+p)+4*np.sin((yy-y)/13+p*2));return np.concatenate([np.stack([xx,yy],1),[(x+sg*3.6,y+.8),(x,y)]])
        o.append((side(1,ya,k1,p1),side(-1,yv,k2,p2)[::-1]))
    return o
LOOPS=_loops()
def poly(im,P,w,c):cv2.polylines(im,[np.round(P*4).astype(np.int32)],False,tuple(int(q) for q in c),w,cv2.LINE_8,2)
def tubemask(P,r):m=np.zeros((SH,SW),np.uint8);cv2.polylines(m,[np.round(P).astype(np.int32)],False,1,int(r*2));return m>0
def tube_(im,P,r,pal,line,lum=None,lr=0):
    from scipy.ndimage import distance_transform_edt as edt
    m=tubemask(P,r);o=cv2.dilate(m.astype(np.uint8),np.ones((5,5)))>0;im[o]=line;d=edt(m)/r;ed=edt(~cv2.dilate(np.zeros((1,1),np.uint8),np.ones((1,1))).astype(bool)) if 0 else None
    g=gf(m.astype(float),2.2);gy,gx=np.gradient(g);v=.52+3.2*r*.14*(gx*.6+gy*.8)*1.6+.05*sn(2,5);k=ramp(np.clip(v,0,.99),pal,.7);im[m]=k[m]
    if lum is not None:
        q=tubemask(P,lr);im[q]=ramp(np.clip(.45+.12*sn(3,8)-.8*(gx*.6+gy*.8),0,.99),lum,.8)[q]
    return m
AP=hx('3c0610 681018 981c22 c23430 e05a48 f48c74 ffc0a8');AL=hx('2a040c 440812 600e1a 7c1822');VP=hx('0a1040 141e66 22328e 364eb4 5272d0 7c9ce4 b0c8f6');VL=hx('060a2c 0c1444 14205e 1e2e78');LP_=hx('243c10 3e5e1c 5f8430 86ac48 aecb66 d2e492 f2facc');LL=hx('142806 203c0a 2e5210 3e6a18')
def _sec(vess=True):
    im=np.zeros((SH,SW,3),np.uint8);T=TOPc[None,:];D=DEJc[None,:];r=np.random.default_rng(2)
    v=np.clip(.22+.5*SY/140+.05*sn(20,3),0,.99);im[:]=ramp(v,P_AIR,.9)
    # dermis: collagen bundles like woven cloth
    n=sn(46,6);n2=sn(20,9);dep=SY-D
    a1=np.sin((SY*.30+SX*.10+7*n)*1.0);a2=np.sin((SX*.24-SY*.09+7*n2)*1.0);wv=np.where(np.sin(SX*.075+3*n2)*np.sin(SY*.075+3*n)>0,a1,a2);fine=np.where(np.sin(SX*.075+3*n2)*np.sin(SY*.075+3*n)>0,np.sin(SX*.9+SY*.3),np.sin(SY*.9+SX*.3))
    pap=np.exp(-np.clip(dep,0,None)/34.);v=.36+(.17-.09*pap)*wv+.03*fine+.05*sn(1.4,4)+.10*pap-.06*np.clip((SY-420)/300,0,1);im[:]=np.where((dep>0)[...,None],ramp(np.clip(v,0,.99),P_DER,.8),im)
    # fibroblasts
    for i in range(46):
        x,y=r.uniform(8,SW-8),r.uniform(270,620);a=r.uniform(-.6,.6);cv2.ellipse(im,(int(x),int(y)),(7,2),math.degrees(a),0,360,(4,20,40),-1);cv2.ellipse(im,(int(x),int(y)),(5,1),math.degrees(a),0,360,(120,190,220),-1)
    # fat
    c=[];
    for j in range(8):
        for i in range(15):c.append((i*32+16*(j%2)+r.uniform(-6,6)-10,FATY-16+j*26+r.uniform(-5,5)))
    c=np.array(c);i,d1,d2=voro(c[:,0],c[:,1],1.,.9);e=(d2-d1);ox=SX-c[i,0];oy=SY-c[i,1];fl=FATY+7*np.sin(SX*.05)+5*np.sin(SX*.021+1);k=SY>fl;v=np.clip(.62-.018*ox-.022*oy+.03*sn(1.4,3),0,.99);v=np.where(np.hypot(ox+7,oy+7)<3.2,.97,v);f=ramp(v,P_FAT,.7);f[e<2.0]=(90,40,14);im[k]=f[k];im[np.abs(SY-fl)<1.6]=(50,22,16)
    # vessels under the roof
    if vess:
     for a,b in LOOPS:tube_(im,a,2.6+.5*(len(a)%2),AP,(26,3,12));tube_(im,b,3.0,VP,(5,5,30))
    if vess:tube_(im,ART,12,AP,(26,3,12),AL,7.5);tube_(im,VEN,14,VP,(5,5,30),VL,10.5)
    if vess:tube_(im,LYM,11,LP_,(12,24,6),LL,8)
    for f in(.22,.42,.62,.82) if vess else ():   # lymph valves
        i=int(f*len(LYM));p=LYM[i];q=LYM[min(i+1,len(LYM)-1)]-LYM[i-1];q=q/np.linalg.norm(q);nn=np.array([-q[1],q[0]])
        for s in(-1,1):poly(im,np.array([p+nn*s*8,p+nn*s*4.5+q*7,p+nn*s*1.2+q*11]),2,(226,246,160))
    # epidermis: keratinocytes, flatter towards the top
    c=[];y=0
    rows=[(.97,11,8.0),(.84,14,9),(.70,16,9.5),(.56,18,9),(.42,21,8),(.30,25,7)]
    for j,(f,dx,_) in enumerate(rows):
        x=-10+dx*.5*(j%2)
        while x<SW+12:xx=x+r.uniform(-1.5,1.5);X0=cl(xx,0,SW-1);yy=lp(top(X0)+16,dej(X0),f)-(3 if j==0 else 0)+r.uniform(-1,1);c.append((xx,yy,j));x+=dx
    c=np.array(c);i,d1,d2=voro(c[:,0],c[:,1],1.25,.86);e=d2-d1;ox=SX-c[i,0];oy=SY-c[i,1];j=c[i,2];ep=(SY<D)&(SY>=T)
    v=.60-.030*ox-.040*oy+.035*sn(1.3,7)-.05*(j==0)+.03*j;v=np.where(e<1.5,.05,v);f=ramp(np.clip(v,0,.99),P_EPI,.75);nu=((ox/ (3.2+.5*j))**2+(oy/(3.0-.28*j))**2<1);f[nu]=ramp(np.clip(.55-.07*ox-.09*oy,0,.99),hx('3a0e2c 5c1c42 82305a a84c76 cc7494 e8a4b4'),.6)[nu];f[((ox/(4.4+.5*j))**2+(oy/(4.0-.3*j))**2<1)&~nu]=(96,30,36);im[ep]=f[ep]
    # horn layer: overlapping flat tiles
    th=20.;s=(SY-T)/th;k=(s>=0)&(s<1);l=np.floor(s*5);u=(SX+l*17+5*np.sin(l*3))/34.;fu=u-np.floor(u);fs=s*5-l;v=.72-.35*fs-.12*fu+.05*sn(1.5,8);v=np.where((fs>.78)|(fu<.05),.05,v);im[k]=ramp(np.clip(v,0,.99),P_COR,.7)[k];im[np.abs(SY-T)<1.3]=(40,16,16)
    # basement membrane
    b=np.abs(SY-D);im[b<2.6]=(30,6,30);im[b<1.1]=(255,214,150);return im
SEC=_sec();EPI=(SY<DEJc[None,:])&(SY>TOPc[None,:]);BODY=SY>=TOPc[None,:]
# ---- red and blue cells rolling in the vessels
def _ball(r,p,l):n=int(r*2+4)|1;q=np.zeros((n,n,3),np.uint8);q[:]=(1,2,3);kit._b(q,n//2,n//2,r,p,l);return dict(im=q,m=(q!=(1,2,3)).any(-1))
RC_=[_ball(r,hx('7a0c14 b81e22 e84438 ff8468 ffd0b8'),(40,2,10)) for r in(2.0,3.1)];BC_=[_ball(r,hx('4a0c3c 7a1a58 a83274 d25e94 f4a0c0'),(26,2,26)) for r in(2.0,3.3)];LC_=[_ball(2.6,hx('8a9c50 b8c878 dce8a8 f8fcd8 ffffff'),(24,44,10))]
def arc(P):L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];return L
class Way:
    def __init__(s,P):s.P=np.asarray(P,float);s.L=arc(s.P);s.n=s.L[-1]
    def at(s,d):return np.interp(d,s.L,s.P[:,0]),np.interp(d,s.L,s.P[:,1])
WA,WV,WL=Way(ART),Way(VEN),Way(LYM);WLP=[(Way(a),Way(b)) for a,b in LOOPS]
def flow(im,t,lit=0.,hide=None):
    for w,sp,rad,v,n in((WA,RC_[1],4.2,46,26),(WV,BC_[1],6.4,28,34)):
        for i in range(n):a,b,c,_,_,_=RR[i+(40 if w is WV else 0)];d=(a*w.n+t*v*(.85+.3*c))%w.n;x,y=w.at(d);paste(im,sp['im'],sp['m'],x,y+(b-.5)*2*rad)
    for i,(p,q) in enumerate(WLP):
        for j in range(4):
            u=((t*.30+j/4+i*.13)%1)*(p.n+q.n)
            if u<p.n:x,y=p.at(u);s=RC_[0]
            else:x,y=q.at(u-p.n);s=BC_[0]
            paste(im,s['im'],s['m'],x,y)
    for i in range(7):d=(i/7*WL.n+t*12)%WL.n;x,y=WL.at(d);paste(im,LC_[0]['im'],LC_[0]['m'],x+3*math.sin(i*9),y,.9)
def light(im,P,t,k,col,w=10):
    """a road lights up: bright pulse line along it, k 0..1 length lit"""
    n=max(2,int(k*len(P)));q=P[:n];m=np.zeros((SH,SW),np.uint8);cv2.polylines(m,[np.round(q).astype(np.int32)],False,1,w*2+6);m=m>0;z=m&(SD<.34+.14*math.sin(t*9));im[z]=u8(im[z]*.45+np.array(col)*.6)
# ---- pigment cells
P_MEL=hx('2c1204 4e240a 764010 a0621c c88a34 e8b860 fce0a0');P_BAD=hx('0c0410 1a0a1c 2e1428 48203a 663250 8a4a6c b47690');P_BAD2=hx('060a1e 0e1634 1a284e 2a3e6c 42588c 6480ae 94aed0')
def _mel(seed,ph,pal=P_MEL,line=(26,8,4),body=(8,7)):
    n=61;q=np.zeros((n,n,3),np.uint8);q[:]=(1,2,3);r=np.random.default_rng(seed);c=n//2;A=[-2.75,-2.1,-1.55,-1.0,-.4]
    for z,cc in((5,line),(3,tuple(int(a) for a in pal[3])),(1,tuple(int(a) for a in pal[5]))):
        r=np.random.default_rng(seed)
        for a in A:
            a=a+r.uniform(-.15,.15)+.10*math.sin(ph+a*3);L=r.uniform(17,25);b=a+r.uniform(-.4,.4);p=np.array([(c+4*math.cos(a),c+4*math.sin(a)),(c+L*.55*math.cos(a),c+L*.55*math.sin(a)),(c+L*math.cos(b),c+L*math.sin(b))]);cv2.line(q,*[tuple(int(e) for e in np.round(w)) for w in p[:2]],cc,z);cv2.line(q,*[tuple(int(e) for e in np.round(w)) for w in p[1:]],cc,max(1,z-2))
    kit.M.blob(q,c,c,body[0],body[1],pal,line);kit.M.blob(q,c,c+1,3.6,3.2,hx('2a0c30 4c1c4c 763468 a45a88'),(20,4,20))
    return dict(im=q,m=(q!=(1,2,3)).any(-1))
MEL=[[_mel(s,p*math.pi/2) for p in range(4)] for s in range(4)];MELB=[_mel(s,p*math.pi/2,P_BAD,(6,2,8),(10,9)) for s in(0,) for p in range(4)]
def _bad(r,pal,seed):
    n=int(r*2.5+5)|1;q=np.zeros((n,n,3),np.uint8);q[:]=(1,2,3);c=n//2;g=np.random.default_rng(seed);kit.M.blob(q,c,c,r,r*g.uniform(.8,.98),pal,(6,2,8),rot=g.uniform(0,3));kit.M.blob(q,c+g.uniform(-1,1),c+g.uniform(-.5,1),r*.46,r*.42,hx('3a0c34 6a1c54 a03c78 d06c9c'),(10,2,14));q[c-int(r*.5):c-int(r*.5)+2,c-int(r*.5):c-int(r*.5)+2]=(236,190,210) if pal is P_BAD else (210,230,250);return dict(im=q,m=(q!=(1,2,3)).any(-1))
BADS=[[_bad(r,p,i*7+j) for i,r in enumerate((5.0,6.2,7.4,8.4))] for j,p in enumerate((P_BAD,P_BAD2))]
MELX=[]                                     # one pigment cell at the bottom of each peg
for i in range(-1,8):
    xx=np.arange(max(0,i*62-12),min(SW-1,i*62+50))
    if len(xx)<20:continue
    x=float(xx[np.argmax(DEJc[xx])]);
    if 6<x<SW-6 and (not MELX or x-MELX[-1]>40):MELX.append(x)
MELX+= [x+31 for x in MELX[:-1] if x+31<SW-6];MELX.sort()
MC=min(MELX,key=lambda x:abs(x-MX));MX=MC
def _cells():
    """(x,y,kind,size,phase:0 side/1 down,threshold,start x,y)"""
    r=np.random.default_rng(6);o=[]
    # sideways, inside the epidermis just above the border (a few climb)
    n=0
    while n<170:
        u=r.uniform(-1,1);x=MX+u*(104 if u<0 else 90);y0,y1=top(x)+26,dej(x)-6;f=1-abs(r.normal(0,.30));
        if f<.08:continue
        y=lp(y0,y1,f)
        if any((x-a[0])**2+(y-a[1])**2<92 for a in o):n+=.12;continue
        th=abs(u)*.86+.10*(1-f)+r.uniform(0,.06);o.append((x,y,int(u>.28 and r.random()<.75),r.integers(4),0,th));n+=1
    m=0
    while m<260:
        v=r.uniform(0,1)**.85;y=lp(212,470,v);hw=lp(66,16,v**.8)*(1+.12*math.sin(v*17));x=MX+r.uniform(-1,1)*hw+6*math.sin(v*5)
        if y<dej(x)+4:continue
        if any((x-a[0])**2+(y-a[1])**2<104 for a in o):m+=.2;continue
        o.append((x,y,int(r.random()<.24),r.integers(4),1,v*.94+.05*abs(x-MX)/60));m+=1
    return sorted(o,key=lambda c:c[5])
CELLS=_cells();TIP=(MX+5,466.)
def tumour(im,t,s,d,glowk=0.,only=None):
    """s sideways 0..1, d down 0..1"""
    b=np.zeros((SH,SW),np.uint8)
    for x,y,k,z,ph,th in CELLS:
        if (s if ph==0 else d)>th+.05:cv2.circle(b,(int(x),int(y)),10,1,-1)
    b=cv2.erode(b,np.ones((3,3)))>0;im[b]=u8(im[b]*.18+np.array([30,8,30]));e=(cv2.dilate(b.astype(np.uint8),np.ones((3,3)))>0)&~b;im[e]=(10,2,12)
    for i,(x,y,k,z,ph,th) in enumerate(CELLS):
        g=(s if ph==0 else d)
        if g<=th and not(ph==0 and False):continue
        q=cl((g-th)/.07);sp=BADS[k][z] if q>=1 else BADS[k][max(0,int(z*q))]
        # comes from the neighbour nearer the start
        ox,oy=(x-(x-MX)*.10*(1-q),y) if ph==0 else (x,y-14*(1-q));a=t*2.2+i*1.7;paste(im,sp['im'],sp['m'],ox+.9*math.sin(a),oy+.7*math.cos(a*1.1),1. if q>.4 else q*2.5)
def melas(im,t,bad=0.,skip=None):
    for i,x in enumerate(MELX):
        y=dej(x)-9;p=int(t*3+i)%4
        if x==MC and bad>0:
            s=1+.45*bad+.06*math.sin(t*11)*bad;P_(im,MELB[p] if bad>.35 or int(t*14)%2 else MEL[0][p],x,y-1,s)
        elif skip is not None and abs(x-MX)<skip:continue
        else:d=MEL[i%4][p];paste(im,d['im'],d['m'],x,y)
def pigment(im,t,k):
    """grains handed up from each pigment cell to its neighbours"""
    for i,x in enumerate(MELX):
        for j in range(9):
            u=(t*.55+j/9+i*.17)%1;a=-math.pi/2+(j%5-2)*.52;L=9+30*u;px,py=x+L*math.cos(a),dej(x)-9+L*math.sin(a)
            if py>top(cl(px,0,SW-1))+22 and u<k*1.2:xx,yy=int(px),int(py);im[yy-1:yy+2,xx-1:xx+2]=(50,20,8);im[yy-1:yy+1,xx-1:xx+1]=(206,140,56)
def section(t,s=0.,d=0.,bad=0.,pig=0.,pre=None,mel=True):
    im=SEC.copy();
    if pre:pre(im)
    flow(im,t)
    if pig>0:pigment(im,t,pig)
    if mel:melas(im,t,bad,skip=(20+90*s if s>0 else None))
    if s>0 or d>0:tumour(im,t,s,d)
    for i in range(12):   # dust over the skin
        a,b,c,_,e,_=RR[300+i];x=int((a*SW+t*6*(1+c))%SW);y=int((b*110+4*math.sin(t+e*9)));im[y:y+1,x:x+1]=(170,200,236)
    return im
# ================================================================ THE MOLE FROM ABOVE
MW,MH=360,560;MYY,MXX=np.mgrid[0:MH,0:MW].astype(float);MD=dz(MH,MW);mc=(180.,280.)
P_SK=hx('844632 a86248 c67f5c dc9a72 ecb48c f6caa6 fcdec2 fff0de');P_M1=hx('2c1008 48200e 683416 8c4c22 ae6a34 cc8c50');P_M2=hx('0c0812 181222 282238 3a3450 524e6a 6e6c86')
def _skin(h=MH,w=MW,sc=1.):
    yy,xx=np.mgrid[0:h,0:w].astype(float);r=np.random.default_rng(3);c=[(i*11+5*(j%2)+r.uniform(-4,4),j*8+r.uniform(-3,3)) for j in range(-1,h//8+3) for i in range(-1,w//11+3)];c=np.array(c)*sc;i,d1,d2=voro(c[:,0],c[:,1],1.,1.,w,h);e=(d2-d1);ox=xx-c[i,0];oy=yy-c[i,1]
    v=.60-.012*ox-.014*oy-.075*np.exp(-(e/1.3)**2)-.05*np.exp(-(noise(h,w,9,21)/.10)**2)+.035*noise(h,w,1.4,5)+.08*noise(h,w,60,8)-.10*((xx/w-.42)**2+(yy/h-.42)**2)*2.2;return v
SKV=_skin();SKIN=ramp(np.clip(SKV,0,.99),P_SK,.8)
_th=np.arctan2(MYY-mc[1],MXX-mc[0]);_r=np.hypot(MXX-mc[0],MYY-mc[1]);_an=lambda f,s:np.interp(_th,np.linspace(-np.pi,np.pi,361),f(np.linspace(-np.pi,np.pi,361)))
_IR=_an(lambda a:.10*np.sin(2*a+.6)+.085*np.sin(3*a+2.1)+.045*np.sin(5*a+.4)+.03*np.sin(9*a)+.10*np.cos(a-.5),0)
_net=np.abs(np.sin(MXX*.36+2.*noise(MH,MW,14,2))*np.sin(MYY*.36+2.*noise(MH,MW,14,4)));_n1=noise(MH,MW,16,12);_n2=noise(MH,MW,1.5,13);_n3=noise(MH,MW,30,14)
def mole(k,R=62.,base=None):
    """top view; k 0 = last year: round, one colour. 1 = today: crooked, a second colour. returns image, mask"""
    im=(SKIN if base is None else base).copy();Rk=R*(1+.24*k)*(1+_IR*k+.02*_an(lambda a:np.sin(7*a),0));q=_r/Rk;m=q<1+.03*_n2
    hal=(q>=1)&(q<1.16)&(MD<.5*(1.16-q)/.16);im[hal]=u8(im[hal]*.72+np.array([110,50,24])*.2)
    v=.62-.30*np.clip(1-q,0,1)**.6+.16*(_net-.4)+.05*_n2-.004*(MXX-mc[0])*.6-.004*(MYY-mc[1])*.6+.14*k*_n3+.25*np.clip(q-.86,0,.14)/.14*(1-k);im[m]=ramp(np.clip(v,0,.99),P_M1,.8)[m]
    if k>0:
        z=np.hypot((MXX-mc[0]-34)/52.,(MYY-mc[1]+18)/50.)+.20*_n1+.10*_n2;zz=(k*1.06-z)/.42;b=m&(MD<zz);v2=.62-.30*np.clip(1-z,0,1)+.10*(_net-.4)+.08*_n2;im[b]=ramp(np.clip(v2,0,.99),P_M2,.8)[b];
    # skin lines run on over it, a small soft shine
    l=m&(SKV<.45)&(MD<.6);im[l]=u8(im[l]*.78);sh=m&(np.hypot((MXX-mc[0]+24)/22,(MYY-mc[1]+30)/9)<1)&(MD<.30);im[sh]=u8(im[sh]*.6+np.array([255,226,200])*.32)
    return im,m
MOLES=[mole(k) for k in np.linspace(0,1,13)]
def molek(k):return MOLES[int(round(cl(k)*12))]

# ================================================================ BLOCK OF SKIN (two halves, a boat-shaped piece that lifts out)
EA,EB,ED=150.,150.,520.;Y0=128.;TOPT=None
SECP=section(0.,0,0,0,0,mel=True);SECT=section(0.,1.,1.);SECT[:128]=0;SECP=SECP.copy()
def _topt(k):
    im,m=molek(k);return cv2.resize(im,None,fx=1.5,fy=1.5,interpolation=0)
TOPM=_topt(1.);TOPN=cv2.resize(SKIN,None,fx=1.5,fy=1.5,interpolation=0);TOPB=np.roll(TOPM,-150,0)
_px,_py=np.meshgrid(np.arange(VW)+.5-VW/2,np.arange(VH)+.5-VH/2)
def block(cam,cut=0.,lift=None,front=True,topt=None,bg=(38,20,60),tex=SECT,line=0.,rim=0.,zb=-300.,sink=True):
    """cam=(cx,cy,zoom,pitch,yaw) looking at the cut face z=0. cut: front half slid away 0..1. lift: px the piece has risen (None = whole)"""
    cx,cy,Z,pi_,yw=cam;dist=1100.;a,b=math.radians(pi_),math.radians(yw);ca,sa,cb,sb=math.cos(a),math.sin(a),math.cos(b),math.sin(b)
    # camera basis, y grows down
    R=np.array([[cb,0,-sb],[-sa*sb*-1*-1,ca,-sa*cb],[ca*sb,sa,ca*cb]]);R[1]=np.cross(R[2],R[0]);R=np.stack([R[0],R[1],R[2]]);f=np.array([sb*ca,-sa,cb*ca]);r_=np.array([cb,0,-sb]);u=np.cross(f,r_)
    O=np.array([cx,cy,0.])+f*dist;D=(_px[...,None]/Z)*r_+(_py[...,None]/Z)*u-f*dist
    T=np.full((VH,VW),1e9);im=np.zeros((VH,VW,3));im[:]=bg;ID=np.zeros((VH,VW),int)
    def put_(t,ok,col,i):
        k=ok&(t>0)&(t<T);T[k]=t[k];im[k]=(col(k) if callable(col) else col)[k] if not callable(col) else col(k);ID[k]=i
    sm=lambda tx,x,y:tx[np.clip(y,0,tx.shape[0]-1).astype(int),np.clip(x,0,tx.shape[1]-1).astype(int)]
    ell=lambda x,y,z:((x-MX)/EA)**2+((y-Y0)/ED)**2+(z/EB)**2
    def half(z0,z1,off,tx,tt,hole,i,yb=758.):
        ox,oy,oz=off;Ox,Oy,Oz=O-np.array(off)
        with np.errstate(all='ignore'):
            t=(Y0-Oy)/D[...,1];x,z=Ox+t*D[...,0],Oz+t*D[...,2];ok=(x>0)&(x<SW)&(z>z0)&(z<z1);h=ell(x,Y0,z)<1 if hole else np.zeros_like(ok);X_a,Z_a=x,z
            put_(t,ok&~h,lambda k:sm(tt,(x[k]-MX)+270,z[k]+420)*1.,i)
            t2=(z1-Oz)/D[...,2];x2,y2=Ox+t2*D[...,0],Oy+t2*D[...,1];ok2=(x2>0)&(x2<SW)&(y2>Y0)&(y2<yb);h2=(ell(x2,y2,0.)<1) if hole else np.zeros_like(ok2)
            put_(t2,ok2&~h2,lambda k:sm(tx,x2[k],y2[k])*.97,i+1)
            for xs,ii in((0.,2),(float(SW),3)):
                t3=(xs-Ox)/D[...,0];y3,z3=Oy+t3*D[...,1],Oz+t3*D[...,2];put_(t3,(y3>Y0)&(y3<yb)&(z3>z0)&(z3<z1),lambda k:sm(tx,np.full(k.sum(),20.)+(z3[k]%360),y3[k])*(.62 if ii==2 else .5),i+ii)
            if hole:
                A=(D[...,0]/EA)**2+(D[...,1]/ED)**2+(D[...,2]/EB)**2;p=(Ox-MX)/EA;q=(Oy-Y0)/ED;w=Oz/EB;B=p*D[...,0]/EA+q*D[...,1]/ED+w*D[...,2]/EB;Cc=p*p+q*q+w*w-1;ds=B*B-A*Cc;tq=(-B+np.sqrt(np.maximum(ds,0)))/A;X,Y_h,Z_h=Ox+tq*D[...,0],Oy+tq*D[...,1],Oz+tq*D[...,2]
                put_(tq,(ds>0)&((ok&h)|(ok2&h2))&(Z_h<=0.5)&(Y_h>=Y0-1),lambda k:u8(sm(SECP,X[k]*.9+30*np.sin(Z_h[k]*.02),Y_h[k])*(.34+.30*np.clip(-Z_h[k]/EB,0,1))[:,None]+np.array([26,4,14])),i+5)
    half(zb,0.,(0,0,0),tex,TOPM if topt is None else topt,lift is not None,1)
    if front and cut<1:
        e=cut*cut;half(0.01,260.,(0,520*e,300*cut),SECP,TOPM if topt is None else TOPN,False,10)
    if lift is not None:
        Ox,Oy,Oz=O-np.array([0,-lift,.6])
        with np.errstate(all='ignore'):
            t=(Y0-Oy)/D[...,1];x,z=Ox+t*D[...,0],Oz+t*D[...,2];put_(t,(ell(x,Y0,z)<1)&(z<0),lambda k:sm(TOPM,(x[k]-MX)+270,z[k]+420)*1.06,20)
            t2=-Oz/D[...,2];x2,y2=Ox+t2*D[...,0],Oy+t2*D[...,1];put_(t2,(ell(x2,y2,0.)<1)&(y2>Y0),lambda k:sm(tex,x2[k],y2[k])*1.05,21)
    if line>0:                              # the blade's path drawn on the top, before the cut
        with np.errstate(all='ignore'):t=(Y0-O[1])/D[...,1];x,z=O[0]+t*D[...,0],O[2]+t*D[...,2];k=(ID>0)&(np.abs(z)<2.2)&(x<SW*line)&(np.abs(T-t)<1e-3);im[k]=(255,250,220)
    if rim>0:
        with np.errstate(all='ignore'):t=(Y0-O[1])/D[...,1];x,z=O[0]+t*D[...,0],O[2]+t*D[...,2];q=np.sqrt(((x-MX)/EA)**2+(z/EB)**2);an=(np.arctan2(z/EB,(x-MX)/EA)/(2*np.pi)+.5);k=(np.abs(q-1)<.022)&(np.abs(T-t)<1e-3)&(an<rim);im[k]=(255,250,230);k=(np.abs(q-1.035)<.014)&(np.abs(T-t)<1e-3)&(an<rim);im[k]=(60,16,30)
    e=np.zeros((VH,VW),bool);e[1:]|=ID[1:]!=ID[:-1];e[:,1:]|=ID[:,1:]!=ID[:,:-1];im[e]=(24,6,22)
    def proj(p):
        q=np.array(p,float)-O;dn=-(q@f);s=dist*Z/dn;return int(VW/2+(q@r_)*s),int(VH/2+(q@u)*s)
    return u8(im),proj
# ================================================================ THE LEG
LG=pk('leg');BT=pk('btn');LW_,LH_=LG['m'].shape[1],LG['m'].shape[0];LM=(372,560)
def _denim():
    y,x=np.mgrid[0:LH_,0:LW_].astype(float);n=noise(LH_,LW_,70,3);v=.34+.16*np.sin((x*.9+y*.5)/60+3.*n)*.5+.05*np.sin((x+y)*1.5)+.04*noise(LH_,LW_,1.5,6)+.10*n;im=ramp(np.clip(v,0,.99),hx('060a24 0c1438 14204e 1e3066 2c4480 3e5c9a 587ab4 84a2cc'),.8)
    for j in range(-1,LH_//54+1):
        for i in range(-1,LW_//54+1):
            cx,cy=int(i*54+27*(j%2)+4*math.sin(j)),int(j*54+3*math.sin(i*2));cv2.circle(im,(cx+1,cy+2),7,(6,10,32),-1);cv2.circle(im,(cx,cy),7,(214,222,240),-1);cv2.circle(im,(cx-2,cy-2),3,(250,250,255),-1)
    m=LG['m'];s=cv2.dilate(np.roll(np.roll(m,26,1),20,0).astype(np.uint8),np.ones((9,9)))>0;q=s&(dz(LH_,LW_)<.86);im[q]=u8(im[q]*.36);o=cv2.dilate(m.astype(np.uint8),np.ones((5,5)))>0;im[o]=(18,6,20);im[m]=LG['im'][m]
    # a few fine hairs would be too much; two thread ends and a pin on the cloth
    for P,c in((bez([(20,760),(90,700),(60,860),(170,900),(140,1000)],40),(226,64,84)),(bez([(30,520),(70,470),(130,560),(90,640)],40),(250,196,70))):cv2.polylines(im,[np.round(P).astype(np.int32)+2],False,(6,8,26),3);cv2.polylines(im,[np.round(P).astype(np.int32)],False,c,2)
    return im
LEGW=_denim();MSP=[dict(im=MOLES[i][0],m=MOLES[i][1]) for i in range(13)]
_xs=np.flatnonzero(MOLES[12][1].any(0));_ys=np.flatnonzero(MOLES[12][1].any(1));MOX=(_xs[0]+_xs[-1])/2-MW/2;MOY=(_ys[0]+_ys[-1])/2-MH/2;print('mole px',np.ptp(_xs)*.262)
def legshot(cx,cy,z,k=1.):
    v,p=viewL(LEGW,cx,cy,z);x,y=p(*LM);d=MSP[int(round(k*12))];P_(v,dict(im=u8(d['im']*np.array([.93,.90,.88])),m=d['m']),x-MOX*.262*z,y-MOY*.262*z,.262*z);return v,p
# ================================================================ LAB
def _histo():
    a=_sec(False);g=(a@np.array([.3,.59,.11]))/255;n=sn(30,6);im=ramp(np.clip(.98-.62*g-.06*n+.10*np.sin((SY*.32+SX*.12+7*sn(46,6)))*.5,0,.99),hx('8c2a62 b0447e cc6496 e08aae eeaac4 f6c6d8 fcdee8 fff2f4'),.8);e=EPI;im[e]=ramp(np.clip(g*1.05,0,.99),hx('2a0a4a 4a1a72 6e3294 9452b2 b678ca d2a0dc e8c6ea'),.7)[e]
    t=((SY-TOPc[None,:])>=0)&((SY-TOPc[None,:])<20);im[t]=ramp(np.clip(g*.9,0,.99),hx('7a1c50 a83272 d05a92 e88cb2 f8bcd2'),.7)[t];f=SY>FATY+7*np.sin(SX*.05)+5*np.sin(SX*.021+1);im[f]=ramp(np.clip(g*1.15,0,.99),hx('a03a72 d890b4 f4d4e2 fff6fa ffffff'),.6)[f];im[SY<TOPc[None,:]-1]=(250,244,250);im[np.abs(SY-TOPc[None,:])<1.3]=(100,20,70)
    r=np.random.default_rng(8)
    for i in range(80):x,y=int(r.uniform(5,SW-5)),int(r.uniform(270,630));cv2.ellipse(im,(x,y),(6,2),r.uniform(0,180),0,360,(90,30,120),-1)
    for i in range(9):x,y=int(r.uniform(20,SW-20)),int(r.uniform(290,600));cv2.ellipse(im,(x,y),(15,10),r.uniform(0,90),0,360,(150,50,110),-1);cv2.ellipse(im,(x,y),(11,7),0,0,360,(255,236,244),-1);cv2.circle(im,(x+3,y),3,(224,70,90),-1)
    return im
HIS=_histo()
def histo(s,d):
    im=HIS.copy();tumour(im,0.,s,d);return im
HS=histo(1.,1.);HTN=histo(1.,.16)
YTIP=TIP[1]+10;YTHIN=max(c[1] for c in CELLS if c[4]==1 and c[5]<.16)+9
def scope(t,im,cx,cy,z,r=126,c=(135,206)):
    """round field of the microscope"""
    v,p=viewL(im,cx,cy,z);y,x=np.mgrid[0:VH,0:VW];d=np.hypot(x-c[0],y-c[1]);b=ramp(np.clip(.25+.35*np.exp(-((x-60)**2+(y-60)**2)/40000.)+.0*x,0,.99),hx('05060e 0b0e1c 141a30 202a4a 324066'),.9);o=d>r;v[o]=b[o];k=o&(d<r+13);w=.5+.42*np.cos(np.arctan2(y-c[1],x-c[0])+2.3);v[k]=ramp(np.clip(w,0,.99),hx('10121e 262b40 444c6a 6e7898 a4aec6 e0e6f0'),.7)[k];v[np.abs(d-r)<1.3]=(6,6,14);v[np.abs(d-r-13)<1.3]=(4,4,10);k=(d<r)&(d>r-16)&(DZ<(d-r+16)/22);v[k]=u8(v[k]*.55);return v,p
def ruler(v,x,y0,y1,step,q=1.,pal=((246,250,255),(30,40,70))):
    """glass ruler: millimetre ticks, no numbers"""
    h=int((y1-y0)*q);w=24
    if h<4:return
    s=v[y0:y0+h,x:x+w];s[:]=u8(s*.30+np.array(pal[0])*.70);v[y0:y0+h,x-1]=pal[1];v[y0:y0+h,x+w]=pal[1];v[y0-1,x-1:x+w+1]=pal[1];v[y0+h-1,x-1:x+w+1]=pal[1];i=0;y=float(y0)
    while y<y0+h-1:v[int(y),x:x+(16 if i%5==0 else 9)]=pal[1];y+=step;i+=1
def measure(v,x0,x1,ya,yb,q,c=(230,40,70)):
    """callipers from the top of the skin to the deepest cell"""
    y=int(lp(ya,yb,q))
    for yy in(ya,y):
        for w,cc in((5,(20,6,24)),(2,c)):cv2.line(v,(x0,yy),(x1,yy),cc,w)
    xm=x1-4
    for w,cc in((5,(20,6,24)),(2,c)):cv2.line(v,(xm,ya),(xm,y),cc,w)
    for s,yy in((1,ya),(-1,y)):
        if abs(y-ya)>16:cv2.fillPoly(v,[np.array([(xm-5,yy+8*s),(xm+5,yy+8*s),(xm,yy)],np.int32)],c)
# ================================================================ TOOLS
BL2=hx('24304a 40507a 6a7ea8 9cb0d0 ccdaec f2f8ff')
def blade(v,x,y,w=150,h=30):
    """plain razor blade, edge down-left"""
    k=np.zeros((VH,VW),np.uint8);p=np.array([(x-w//2,y+6),(x+w//2,y-8),(x+w//2,y-8-h),(x-w//2+4,y+6-h)],np.int32);cv2.fillPoly(k,[p],1);k=k>0;o=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;v[o]=(10,12,28);yy,xx=np.mgrid[0:VH,0:VW];u=.50+.25*np.sin((xx-yy)*.045)+.2*((y-yy)/h);v[k]=ramp(np.clip(u,0,.99),BL2,.7)[k];cv2.line(v,(x-w//2,y+5),(x+w//2,y-9),(255,255,255),2);s=np.array([(x-34,y-9),(x+36,y-16),(x+36,y-23),(x-34,y-16)],np.int32);cv2.fillPoly(v,[s],(16,20,44))
def nozzle(v,x,y):
    I=Image.fromarray(v);d=ImageDraw.Draw(I);ol=(10,14,34);d.rectangle((x-22,y-66,x+22,y-20),fill=(70,120,200),outline=ol,width=2);d.rectangle((x-18,y-63,x-10,y-22),fill=(150,196,244));d.rectangle((x-22,y-48,x+22,y-40),fill=(240,246,255));d.polygon([(x-15,y-20),(x+15,y-20),(x+6,y-6),(x-6,y-6)],fill=(196,210,230),outline=ol);d.rectangle((x-4,y-6,x+4,y),fill=(120,136,164),outline=ol);v[:]=np.array(I)
def frost(v,p,k,t):
    """cold stops at the top"""
    x0,y0=p(MX-130,Y0-6);x1,y1=p(MX+130,Y0+95);yy,xx=np.mgrid[0:VH,0:VW];u=(xx-(x0+x1)/2)/((x1-x0)/2);w=(yy-y0)/max(1,(y1-y0));n=np.interp(u,np.linspace(-1,1,80),.12*np.sin(np.linspace(0,30,80))+.08*np.sin(np.linspace(0,71,80)));m=(w>-.02)&(np.abs(u)<k)&(w<((1-u*u)*1.08+n)*k);g=(v@np.array([.3,.59,.11]))/255;im=ramp(np.clip(.25+.9*g,0,.99),hx('1c3c74 3a6cae 6aa2d8 a0ccf0 d4ecfc ffffff'),.8);q=m&(DZ<.88);v[q]=im[q]
    for i in range(60):
        a,b,c,d_,e,f=RR[500+i];z=(t*(1.6+c)+a)%1;X=(x0+x1)/2+(b-.5)*150*z;Y_=y0-46+50*z
        if 0<int(X)<VW-2 and 0<int(Y_)<VH-2 and k>.02:v[int(Y_):int(Y_)+2,int(X):int(X)+2]=(236,248,255) if c>.4 else (150,204,246)
def photo(v,x,y,k,w=118,h=128,tilt=0.,dark=1.,peg=None):
    """paper print of the mole"""
    q=np.zeros((h+34,w+14,3),np.uint8);q[:]=(248,244,232);q[-22:]=(238,232,216);im,_=molek(k);s=im[int(mc[1]-h*.72):int(mc[1]+h*.72),int(mc[0]-w*.72):int(mc[0]+w*.72)];q[7:7+h,7:7+w]=cv2.resize(s,(w,h),interpolation=0);q=u8(q*dark);q[0]=q[-1]=(20,16,28);q[:,0]=q[:,-1]=(20,16,28);d=dict(im=q,m=np.ones(q.shape[:2],bool));sh=dict(im=np.zeros_like(q)+np.array([14,8,28],np.uint8),m=d['m']);P_(v,sh,x+5,y+6,1.,tilt,.7);P_(v,d,x,y,1.,tilt)
    if peg:
        c=peg;yy=int(y-(h+34)/2);cv2.rectangle(v,(int(x)-6,yy-12),(int(x)+6,yy+16),(30,14,18),-1);cv2.rectangle(v,(int(x)-4,yy-10),(int(x)+4,yy+14),c,-1);cv2.line(v,(int(x)-3,yy-10),(int(x)-3,yy+13),tuple(min(255,a+60) for a in c),1);cv2.line(v,(int(x)-5,yy),(int(x)+5,yy),(200,206,220),2)
def phone(v,x,y,k,fl=0.):
    w,h=96,150;cv2.rectangle(v,(x-w//2+4,y-h//2+5),(x+w//2+4,y+h//2+5),(8,6,16),-1);cv2.rectangle(v,(x-w//2,y-h//2),(x+w//2,y+h//2),(16,18,34),-1);cv2.rectangle(v,(x-w//2+2,y-h//2+2),(x+w//2-2,y+h//2-2),(74,82,112),1);im,_=molek(k);s=im[int(mc[1])-90:int(mc[1])+90,int(mc[0])-66:int(mc[0])+66];a,b=w-12,h-24;v[y-h//2+10:y-h//2+10+b,x-w//2+6:x-w//2+6+a]=cv2.resize(s,(a,b),interpolation=0)
    for sx in(-1,1):
        for sy in(-1,1):cx,cy=x+sx*32,y-3+sy*48;cv2.line(v,(cx,cy),(cx-sx*10,cy),(255,240,170),2);cv2.line(v,(cx,cy),(cx,cy-sy*10),(255,240,170),2)
    cv2.circle(v,(x,y+h//2-7),4,(210,216,232),-1)
    if fl>0:q=v[y-h//2:y+h//2,x-w//2:x+w//2];q[:]=u8(q+255*fl)
def calpage(v,x,y,u):
    """pages fall, nothing is written on them"""
    w,h=60,56;cv2.rectangle(v,(x-w//2+3,y-h//2+4),(x+w//2+3,y+h//2+4),(8,6,16),-1);cv2.rectangle(v,(x-w//2-1,y-h//2-1),(x+w//2+1,y+h//2+1),(20,14,30),-1);cv2.rectangle(v,(x-w//2,y-h//2),(x+w//2,y+h//2),(246,240,226),-1);cv2.rectangle(v,(x-w//2,y-h//2),(x+w//2,y-h//2+13),(214,48,64),-1)
    for j in range(3):
        for i in range(5):xx,yy=x-23+i*11,y-7+j*11;cv2.rectangle(v,(xx,yy),(xx+5,yy+5),(130,124,146) if (j*5+i)>int(u*15) else (224,60,70),-1)
def gauge(v,k,t,x=12,y=26):
    w,h=112,40;c=(90,226,170) if k<.12 else (255,190,70) if k<.45 else (255,74,88);v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(8,8,14);v[y:y+h,x:x+w]=(12,26,32);v[y:y+2,x:x+w]=c;txt(v,(x+8,y+7),'DEPTH',SK,(170,212,212));n=12
    for i in range(n):v[y+20:y+33,x+8+i*8:x+14+i*8]=c if i<max(1 if k>0 else 0,round(k*n)) else (34,54,62)
def mmrule(v,p,yd,t,al=1.):
    """ruler standing in the skin, filled to the deepest cell"""
    x=238;y0=p(0,126)[1];y1=min(p(0,520)[1],VH-60);yy=int(cl(yd,y0,y1));w=18
    if y1-y0<10:return
    a=max(0,y0);v[a:y1,x-2:x+w+2]=(10,14,26);v[a:y1,x:x+w]=(226,234,240);
    if yy>a:v[a:yy,x:x+w]=(255,120,110)
    z=p(0,126)[1]-0.;st=(p(0,146)[1]-p(0,126)[1]);i=0
    while z<y1-1:
        if z>=a:v[int(z),x:x+(12 if i%5==0 else 7)]=(20,26,46)
        z+=max(3,st);i+=1
    if a<yy<=y1:cv2.fillPoly(v,[np.array([(x-3,yy),(x-14,yy-7),(x-14,yy+7)],np.int32)],(16,6,20));cv2.fillPoly(v,[np.array([(x-5,yy),(x-12,yy-5),(x-12,yy+5)],np.int32)],(255,90,96))
def tick(v,x,y,q,c=(60,214,150)):
    P=[(x,y+8),(x+8,y+17),(x+24,y-4)]
    for w,cc in((10,(8,22,24)),(5,c)):
        if q>0:cv2.line(v,P[0],P[1],cc,w)
        if q>.5:cv2.line(v,P[1],P[2],cc,w)
# ================================================================ BODY
BO=pk('body')
def _bod():
    im=BO['im'].astype(float);b=(im[...,2]>im[...,0]*1.25)&(im[...,2]>=im[...,1]);g=im@np.array([.2,.4,.4]);v=np.stack([g*.72+6,g*.50+2,g*1.12+14],-1);im[b]=v[b]*.92;return u8(im)
BODW=_bod();ROAD=BO['road'];_g=int(np.argmin(np.abs(ROAD[:,1]-735)));_a=ROAD[:_g]+np.array([-17.,0]);_b=np.array([(418,735),(405,700),(399,640),(397,560),(396,470),(400,400),(414,350),(430,332)],float);LYB=np.concatenate([_a[::4],np.stack([np.interp(np.linspace(0,1,60),np.linspace(0,1,8),_b[:,i]) for i in(0,1)],1)]);LYB=np.stack([gf(LYB[:,i],2.,mode='nearest') for i in(0,1)],1);_at=lambda y:LYB[int(np.argmin(np.abs(LYB[:,1]-y)))];NODES=[(int(_at(y)[0]+dx),y) for y,dx in((1190,-2),(1170,6),(752,-8),(736,7),(718,-6),(700,8),(600,0),(500,0))]
def bodyshot(t,q,cx,cy,z):
    im=BODW.copy();n=max(2,int(q*len(ROAD)))
    for P,cs in((ROAD,((22,(24,8,60)),(13,(80,110,240)),(5,(200,220,255)))),(LYB,((20,(16,30,10)),(11,(130,190,60)),(4,(236,255,170))))):
        k=max(2,int(q*len(P)));R=np.round(P[:k]).astype(np.int32)
        for w,c in cs:cv2.polylines(im,[R],False,c,w)
    for i,(x,y) in enumerate(NODES):
        d=int(np.argmin(np.hypot(*(LYB-np.array([x,y])).T)))/len(LYB)
        if q>d:cv2.ellipse(im,(x,y),(13,9),30,0,360,(16,30,10),-1);cv2.ellipse(im,(x,y),(10,7),30,0,360,(168,222,84),-1);cv2.circle(im,(x-3,y-2),3,(244,255,200),-1)
    for P in(ROAD,LYB):
        for j in range(9):
            a=(t*.5+j/9)%1
            if a<q:i=int(a*(len(P)-1));sp=BADS[0][3];P_(im,sp,P[i][0],P[i][1],1.6)
    v,p=viewL(im,cx,cy,z);return v,p
# ================================================================ CLOTH: a button sewn deep
def _cloth():
    y,x=np.mgrid[0:SH,0:SW].astype(float);im=ramp(np.clip(.30+.4*y/170+.05*sn(26,3),0,.99),hx('1a0e34 26164a 362062 4a2e7c 624296 7e5cb0'),.9);n=sn(40,31)
    def lay(y0,y1,pal,per,seed):
        a=y0+5*np.sin(x*.018+seed)+3*np.sin(x*.05);b=y1+5*np.sin(x*.020+seed+1);k=(y>a)&(y<b);u=np.floor(y/per);o=np.sin(x*2*np.pi/(per*2.6)+np.pi*(u%2))*np.sin((y/per-u)*np.pi);v=.40+.34*o+.05*sn(1.4,int(seed)+4)+.06*n+.10*np.clip(1-(y-a)/12,0,1);im[k]=ramp(np.clip(v,0,.99),pal,.7)[k];im[np.abs(y-a)<1.5]=(20,8,24);im[np.abs(y-b)<1.5]=(20,8,24)
    lay(192,262,P_EPI,9,1.);lay(266,560,P_DER,13,2.);lay(564,800,P_FAT,15,3.);return im
CLO=_cloth()
def _cv():
    y,x=np.mgrid[0:H,0:W].astype(float);u=np.floor(y/3.);v=.44+.17*np.sin(x*2*np.pi/7+np.pi*(u%2))*1.+.10*np.sin((x*.7+y*.4)/30+2*noise(H,W,40,5))+.04*noise(H,W,1.4,3);return ramp(np.clip(v,0,.99),hx('5a1a16 86301e ae4a2c cc663c e48552 f4a470 fcc496'),.8)
CLV=_cv()
def _wall():
    v=.36+.10*np.sin((X_*.6+Y_*.2)/26+2*noise(H,W,40,6))+.05*noise(H,W,1.6,3)+.14*np.exp(-((X_-90)**2+(Y_-120)**2)/26000);im=ramp(np.clip(v,0,.99),hx('10082a 1e1046 30205f 463080 60489e 8068ba a48cd4'),.9).astype(np.uint8)
    for j in range(0,H,40):
        for i in range(0,W-24,40):x,y=i+20*((j//40)%2),j+10;cv2.circle(im,(x,y),2,(150,120,214),-1);im[y-5:y+6,x]=(120,92,190);im[y,max(0,x-5):x+6]=(120,92,190)
    return im
WAL=_wall()
THR=((60,6,24),(226,48,84),(255,150,170))
def thread(v,P,w=4,c=THR):
    q=[np.round(np.asarray(P)).astype(np.int32)];cv2.polylines(v,q,False,c[0],w+3);cv2.polylines(v,q,False,c[1],w);cv2.polylines(v,[q[0]-1],False,c[2],1)
SHOP=pk('shop')
if __name__=='__main__':
    a=section(1.,0,0,0,1);b=section(1.,1.,0);c=section(1.,1.,1.);z=np.concatenate([a,b,c],1);cv2.imwrite(HERE+'t/sec.png',z[...,::-1]);cv2.imwrite(HERE+'t/mole.png',np.concatenate([MOLES[0][0],MOLES[6][0],MOLES[12][0]],1)[...,::-1]);import time;t0=time.time();[section(i/9,1,1) for i in range(5)];print((time.time()-t0)/5,MX,MELX,len(CELLS))
