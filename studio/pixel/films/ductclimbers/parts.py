"""scene pieces for the duct film"""
import sys;sys.path.insert(0,'/home/claude/px/vid/ductclimbers')
from kit import *
import kit
from facepe import paint
HD_='/home/claude/px/vid/ductclimbers/';_l=lambda n:pickle.load(open(HD_+'a/'+n+'.pkl','rb'))
TUB=_l('tube');HOLD=_l('hold');HER=_l('her');PUN=_l('punch');SEC=_l('sec');SKC=_l('skc')
BB=np.tile(B8+.5,(130,80));INK=(20,5,16);VIOL=(168,84,214)
n1,n2,n3,n7,n26=noise(H,W,1,8),noise(H,W,2,3),noise(H,W,3,9),noise(H,W,7,4),noise(H,W,26,2)
def vw(im,cx,cy,z):
    """camera on any size of canvas"""
    h,w=im.shape[:2];ww,hh=VW/z,VH/z;cx=cl(cx,ww/2,w-ww/2);cy=cl(cy,hh/2,h-hh/2);A=np.float32([[z,0,VW/2-cx*z],[0,z,VH/2-cy*z]])
    return cv2.warpAffine(im,A,(VW,VH),flags=0),(lambda x,y:(int((x-cx)*z+VW/2),int((y-cy)*z+VH/2)))
def pst(im,a,m,x,y):
    h,w=m.shape;x0,y0=int(round(x-w/2)),int(round(y-h/2));X0,Y0=max(0,x0),max(0,y0);X1,Y1=min(im.shape[1],x0+w),min(im.shape[0],y0+h)
    if X1<=X0 or Y1<=Y0:return
    k=m[Y0-y0:Y1-y0,X0-x0:X1-x0];im[Y0:Y1,X0:X1][k]=a[Y0-y0:Y1-y0,X0-x0:X1-x0][k]
def shadow(im,m,x,y,sc=1.,rot=0.,d=7,k=.45,al=.8):
    h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x+d-w/2;A[1,2]+=y+d-h/2;q=cv2.warpAffine(m.astype(np.uint8),A,(im.shape[1],im.shape[0]),flags=0)>0;q&=BB[:im.shape[0],:im.shape[1]]<al;im[q]=(im[q]*k).astype(np.uint8)
# ---- rogue cells: pale purple body, one big dark nucleus
def mkcell(r,seed,pal='3a1458 5c2684 8040ac a864cc cc94e0 ecc8f4',line=(30,6,44)):
    g=np.random.default_rng(seed);s=int(r*2+7);c=s/2-.5;Y,X=np.mgrid[0:s,0:s].astype(float);th=np.arctan2(Y-c,X-c);R=np.hypot(X-c,Y-c);p=g.uniform(0,6,3);rr=r*(1+.07*np.sin(3*th+p[0])+.05*np.sin(5*th+p[1]))
    nz=noise(s,s,max(.7,r*.12),seed);v=.60-.34*((X-c)*.55+(Y-c)*.84)/r+.09*nz-.16*np.clip((R-rr*.75)/(rr*.25),0,1);a=ramp(np.clip(v,0,.99),hx(pal),.7);m=R<rr+1.2;a[(R>=rr-.2)]=line
    ox,oy=g.uniform(-.14,.14,2)*r;nr=r*.52;q=np.hypot((X-c-ox)/1.12,Y-c-oy);k=q<nr;a[k]=ramp(np.clip(.46-.34*((X-c-ox)*.5+(Y-c-oy)*.8)/nr+.14*nz,0,.99),hx('14062c 220c46 361866 4c2888 6c44a8'),.6)[k];a[(np.abs(q-nr)<.55)]=line
    if r>6:k=np.hypot(X-c-ox-nr*.2,Y-c-oy)<nr*.26;a[k]=(236,120,170)
    hi=(np.hypot(X-c+r*.45,Y-c+r*.52)<r*.15);a[hi]=(255,240,255);return a,m
PC={r:[mkcell(r,i*7+r) for i in range(6)] for r in(4,5,6,8,10,12,14,17,20,24)}
def cell(im,x,y,r,i,t=0.,wob=1.):
    if r<2.6:return
    k=min(PC,key=lambda q:abs(q-r));a,m=PC[k][i%6];pst(im,a,m,x+wob*math.sin(t*3+i*1.7),y+wob*math.cos(t*2.6+i*2.3))
# ---- the tissue block, with cells climbing one duct
MP=SEC['main'];_s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(MP,axis=0),axis=1))]);ML=_s[-1]
def onduct(s):return np.interp(s,_s,MP[:,0]),np.interp(s,_s,MP[:,1])
S0=440.                                  # where it starts, measured down from the opening
_r=np.random.default_rng(5);CLB=[]
for i,s in enumerate(np.arange(S0+46,10,-3.1)):
    x,y=onduct(s);CLB.append((float(s),x+float(_r.uniform(-8,8)),y,int(_r.integers(6)),float(_r.uniform(3.8,6.2))))
EPC=[]
for i in range(56):
    q=(i+.5)/56;x=186+(1 if i%2 else -1)*(16+52*q)+_r.uniform(-3,3);EPC.append((x,float(np.interp(x,np.arange(360),SEC['ys']))+_r.uniform(8,17),q,i))
SMY=cv2.GaussianBlur(SEC['ys'][None].astype(np.float32),(0,0),7,borderType=cv2.BORDER_REPLICATE)[0]
_dE=np.abs(np.mgrid[0:900,0:360][1]-186.)
def sec(t,climb=0.,skin=0.,rash=0.,cream=0.,glow=0.,side=False,mote=True,ecz=0.,mass=0.):
    """climb 0..1 cells from S0 up to the opening; skin 0..1 spread inside the skin; rash redness; cream 0..1 spread of a white layer"""
    im=SEC['im'].copy();ys=SEC['ys'];g=np.random.default_rng(2)
    if mote:
        for i in range(26):x=(g.uniform(0,360)+t*g.uniform(2,7))%360;y=g.uniform(10,170)+3*math.sin(t+i);im[int(y),int(x)]=(110,150,180)
        for i in range(34):                       # slow drift in the ducts
            p,rd=SEC['ducts'][i%len(SEC['ducts'])];u=(g.uniform()+t*g.uniform(.03,.07))%1;q=p[int((1-u)*(len(p)-1))];k=q+g.uniform(-1,1,2)*(rd-6)*.6;a,b=int(k[0]),int(k[1])
            if 0<b<898 and 0<a<358 and SEC['tis'][b,a]:im[b:b+2,a:a+2]=(190,226,240)
    if rash>0:
        d=SEC['d'][:300];k=(d>0)&(d<26)&(np.tile(B8+.5,(38,46))[:300,:360]<rash*1.0*np.clip(1.35-_dE[:300]/74,0,1));q=im[:300][k].astype(float);im[:300][k]=np.clip(q*.55+np.array([232,34,44])*.50,0,255).astype(np.uint8)
    if ecz>0:
        d=SEC['d'][:300];k=(d>0)&(d<26)&(np.tile(B8+.5,(38,46))[:300,:360]<ecz*np.clip((_dE[:300]-80)/12,0,1)*np.clip((150-_dE[:300])/20,0,1));q=im[:300][k].astype(float);im[:300][k]=np.clip(q*.50+np.array([240,60,40])*.52,0,255).astype(np.uint8)
    if mass>0:
        for i in range(62):
            a=i*2.4;q=4.1*math.sqrt(i)
            if i<62*mass:cell(im,175+q*math.cos(a)*1.05,588+q*math.sin(a)*1.15,5.6*min(1,(62*mass-i)/8+.3),i,t,.7)
    F=lp(S0,8,climb)
    if climb>0:
        for s,x,y,i,r in CLB:
            if s>=F and s<S0+46*min(1,climb*9):gr=min(1.,(s-F)/26+.25);cell(im,x,y,r*gr,i,t+s,.7)
    if skin>0:
        for x,y,q,i in EPC:
            if q<skin:cell(im,x,y,4.6*min(1,(skin-q)*7+.4),i,t,.4)
    if rash>.3:                                    # dry flakes lift off the surface
        for i in range(15):
            x=128+i*8+g.uniform(-3,3);y=ys[int(x)]-1-g.uniform(0,2);l=g.uniform(4,8)*rash;u=.5+.3*math.sin(t*2+i);cv2.line(im,(int(x),int(y)),(int(x+l),int(y-l*u)),INK,3);cv2.line(im,(int(x),int(y)),(int(x+l),int(y-l*u)),(250,232,200),1)
    if cream>0:
        x0,x1=186-104*cream,186+104*cream
        for x in range(int(x0),int(x1)):
            e=min(1.,min(x-x0,x1-x)/12);th=(13+2.2*math.sin(x*.09)+1.0*math.sin(x*.21))*math.sqrt(max(0,e));y=ys[min(359,max(0,x))]+1;a=int(SMY[min(359,max(0,x))]-th);b=int(y);th=max(th,2)if b-a>2 else 0
            if th>1:
                im[a-1:b+1,x]=(60,66,96);im[a:b,x]=(238,240,246);im[a:a+2,x]=(255,255,255);im[max(a,b-4):b,x]=(176,188,212)
                if (x*7+a)%9<3:im[a+3:a+5,x]=(212,220,234)
    return im
def depth(v,t,k,q=1.):
    """DEPTH gauge at the right edge; k 0 skin .. 1 deep"""
    x=int(lp(292,232,q));y0,y1=62,322;v[y0-22:y1+16,x-3:x+36]=(8,10,20)
    v[y0-20:y1+14,x-1:x+34]=(12,26,36);v[y0-20:y0-18,x-1:x+34]=(98,214,226);txt(v,(x+16,y0-9),'DEPTH',SK,(170,214,220),'mm') if x<240 else None
    for i in range(27):
        y=y0+4+int(i*(y1-y0-8)/26);l=11 if i%5==0 else 6;v[y,x+30-l:x+30]=(110,150,164)
    c=hx('f4c8a0 e48a7a c4567c 8a3a8c 54287c')
    for j in range(y0+4,y1-4):v[j,x+4:x+11]=c[min(4,int((j-y0-4)/(y1-y0-8)*5+B8[j%8,3]*.8))]
    y=int(y0+4+k*(y1-y0-8));p=np.array([(x+12,y),(x+20,y-6),(x+20,y+6)],np.int32);cv2.fillPoly(v,[p],(255,220,90));cv2.polylines(v,[p],True,(20,10,10),1);v[y-1:y+2,x+3:x+12]=(255,250,220)
# ---- close-up: two rows of tidy cells, one of them stops obeying
def goodcell(w,h,seed):
    Y,X=np.mgrid[0:h,0:w].astype(float);e=np.minimum(np.minimum(X,w-1-X),np.minimum(Y,h-1-Y));cr=np.hypot(np.clip(5-X,0,9)+np.clip(X-w+6,0,9),np.clip(5-Y,0,9)+np.clip(Y-h+6,0,9));m=cr<5.4;v=.66-.30*((X-w/2)/w*.8+(Y-h/2)/h)+.07*noise(h,w,2,seed)-.25*np.clip(1-e/4,0,1);a=ramp(np.clip(v,0,.99),hx('7a3428 a85440 cc7a56 e6a274 f8cc9c ffecc8'),.7);a[(e<1)|(cr>4.2)]=(66,20,28)
    q=np.hypot((X-w*.5)/1.15,Y-h*.5);nr=h*.24;k=q<nr;a[k]=ramp(np.clip(.55-.4*((X-w/2)+(Y-h/2))/nr/2,0,.99),hx('4a1638 742c50 9c4c68 c47a88'),.6)[k];a[np.abs(q-nr)<.6]=(50,14,30);a[2:4,6:w//2]=(255,246,222);return a,m
GC=[goodcell(50,33,i) for i in range(5)]
_dcbg=ramp(np.clip(.20+.06*n26+.05*n7+.30*np.clip(1-Y_/300,0,1)+.12*np.exp(-((X_-150)/50)**2),0,.99),hx('060a20 0c1836 143052 1e4a74 3474a0 78b4d0'),.9)
_f=np.abs(X_-150)+5*np.sin(Y_*.02);_w=ramp(np.clip(.50+.24*np.sin(_f*.55+n7)+.08*n2,0,.99),hx('3a0c28 5a1838 7c284c 9c3e58 c0606e dc8a8a'),.8);_k=np.abs(X_-150)>112;_dcbg[_k]=_w[_k];_dcbg[np.abs(np.abs(X_-150)-112)<1.5]=INK;_dcbg[np.abs(np.abs(X_-150)-115)<1.2]=(246,190,170)
_g=np.random.default_rng(12);REB=[(1,4),(1,5),(0,7),(1,6),(0,6),(1,3),(0,5)]
PILE=[(150+_g.uniform(-52,52),470-i*3.6+_g.uniform(-10,10),int(_g.integers(6)),_g.uniform(12,17)) for i in range(118)]
def duct(t,bad=0.,fill=0.):
    """bad 0..7 cells turned; fill 0..1 of the tunnel packed from below"""
    im=_dcbg.copy()
    for i in range(20):x=100+(i*37)%100+5*math.sin(t+i);y=(i*61-t*(12+i%5*4))%520;cv2.circle(im,(int(x),int(y)),1+i%2,(170,210,226),-1)
    top=lp(540,-30,fill)
    if fill>0:
        for x,y,i,r in PILE:
            if y>top:cell(im,x,y,r*min(1,(y-top)/40+.3),i,t+y,1.2)
    for sd in(0,1):
        for j in range(-1,16):
            y=j*34+14;x=(62 if sd==0 else 238)+(1.5*math.sin(t*2.2)*(1 if sd==0 else -1));n=REB.index((sd,j)) if (sd,j) in REB else 99;q=cl(bad-n);turned=q>0 or (fill>0 and y>top+30)
            if turned:q=max(q,cl((y-top)/90) if fill>0 else 0);cell(im,x+(1 if sd==0 else -1)*(18*q+4*math.sin(t*5+j)*q),y,lp(14,20,q),j+3*sd,t*1.4,2.)
            else:a,m=GC[(j+sd*2)%5];pst(im,a if sd==0 else a[:,::-1],m if sd==0 else m[:,::-1],x,y)
    n=0
    for s,j in REB:                                    # daughters pushed into the tunnel
        q=cl(bad-REB.index((s,j))-.6)
        if q>0 and fill<.95:
            for d_ in range(2):n+=1;cell(im,(62 if s==0 else 238)+(1 if s==0 else -1)*(26+30*q+d_*17),j*34+14+(-1)**d_*13+4*math.sin(t*2+n),11*q+3,n,t,1.5)
    return im
# ---- riding up the inside of the tunnel, towards the light
_cx,_cy=150.,216.;_R=np.hypot(X_-_cx,(Y_-_cy)*.80)+1e-3;_T=np.arctan2(Y_-_cy,X_-_cx);_Z=150./_R
TH,TZ=256,768
def _tex():
    a,_,_=cells(TZ,TH,25.6,21.33,hx('5e2430 8c4038 b4624a d68a64 f0b688 ffdeb4'),(52,14,28),21,jit=.32,lw=1.8,nuc=(5.5,5,[(70,20,44),(110,44,66),(170,90,96)],1.));a[:, :3]=a[:,-3:];return a
TEX=_tex();_u=((_T/(2*math.pi)+.5)*TH).astype(int)%TH;_fog=np.clip((_R-17)/120,0,1)
_g=np.random.default_rng(3);TC=sorted([(float(_g.uniform(.2,9)),float(_g.uniform(-math.pi,math.pi)),int(_g.integers(6)),float(_g.uniform(.74,.93))) for _ in range(150)],key=lambda q:-q[0])
def ride(t,s,front):
    """s distance travelled; front: how far ahead of us (in depth units) the purple cells have got"""
    v=((_Z*62+s*62).astype(int))%TZ;im=TEX[v,_u].astype(float);l=_fog**.8*(.62+.38*np.cos(_T+2.3));q=np.clip(1-_R/60,0,1)[...,None]**1.2;im=im*(l[...,None]*1.0+.10)+np.array([255,236,176])*q*1.1
    im=np.clip(im,0,255);b=np.floor(im/22+BB[:H,:W,None]*.9)*22;im=np.clip(b,0,255).astype(np.uint8);k=_R<13+1.5*np.sin(_T*5+t*3);im[k]=(255,252,226)
    for z0,th,i,rr in TC:
        z=(z0-s)%9.+.18
        if z>front:continue
        r=150/ z*rr/1.0 if z>0 else 0;r=min(r,900);x=_cx+math.cos(th)*r*.92;y=_cy+math.sin(th)*r*1.10;sz=34/z*.62
        if sz<2.6:continue
        if -40<x<340 and -40<y<560:cell(im,x,y,min(24,sz),i,t*1.5+i,min(2.5,sz*.1))
    return im
# ---- skin close-up
SKS=SKC['S'];_g=np.random.default_rng(8);SP=[]
for i in range(64):
    q=(i+.5)/64;sd=1 if i%2 else -1;x=150+sd*(44+100*q**.9)+_g.uniform(-6,6);y=130+_g.uniform(28,190)
    if all(math.hypot(x-a[0],y-a[1])>21 for a in SP) and 4<x<296:SP.append((x,y,q,i))
SD=[(150+_g.uniform(-17,17),540-i*8.2,i,_g.uniform(9,13)) for i in range(52)]
def skc(t,up=0.,slip=0.,red=0.,cream=0.,flake=0.):
    im=SKC['im'].copy();d=SKC['d']
    if red>0:k=SKC['tis']&(d>-1)&(d<240)&(BB[:H,:W]<red*.55*np.clip(1.25-np.abs(X_-150)/170,0,1));im[k]=np.clip(im[k]*.55+np.array([236,30,44])*.45,0,255).astype(np.uint8)
    F=lp(560,128,up)
    for x,y,i,r in SD:
        if y>F:cell(im,x,y+2*math.sin(t*2+i),r*min(1,(y-F)/30+.4),i,t,1.)
    for x,y,q,i in SP:
        k=cl((slip-q*.8)/.2)
        if k>0:e=k*k*(3-2*k);X=lp(150+(24 if x>150 else -24),x,e);Y=lp(y+34,y,e);cell(im,X,Y,lp(7,12.5,e),i,t,.8);
    if flake>0:
        for i in range(9):
            x=(16+i*33+(5 if i%2 else 0));x+=0 if abs(x-150)>40 else 60
            if x>290:continue
            y=SKS[int(x)]+2;l=26*flake;u=.32+.10*math.sin(t*1.8+i);p=np.array([(x,y),(x+l*.55,y-l*u*1.3),(x+l,y-l*u*1.1),(x+l*.7,y-l*u*.4),(x+5,y+3)],np.int32);cv2.fillPoly(im,[p],(240,220,180));cv2.polylines(im,[p],True,(84,48,40),1);cv2.line(im,(int(x+3),int(y-2)),(int(x+l*.55),int(y-l*u*1.1)),(255,250,226),1)
    if cream>0:
        e=lp(-10,310,cream);xx=np.arange(W);th=26+4*np.sin(xx*.07+t*.4)+2*np.sin(xx*.19);th=th*np.sqrt(np.clip((e-xx)/22,0,1));top=SKS-th-8*np.exp(-((xx-150)/30.)**2)*0;k=(Y_>top[None])&(Y_<SKS[None]+1)&(th[None]>1);v=.80-.014*(Y_-top[None])+.10*np.sin((X_*.10+Y_*.25))+.04*n2;im[k]=ramp(np.clip(v,0,.99),hx('8290b0 a8b4cc ccd4e2 e6eaf0 f8f8f8 ffffff'),.7)[k];o=(np.abs(Y_-top[None])<1.2)&(th[None]>1);im[o]=(44,50,80);o=(Y_-top[None]>1.2)&(Y_-top[None]<3)&(th[None]>3);im[o]=(255,255,255)
    return im
# ---- a flat patch of skin seen from above: texture only
_gx=np.gradient(n3+.6*n2+.4*n1,axis=1);_gy=np.gradient(n3+.6*n2+.4*n1,axis=0);_ln=np.abs(np.sin((X_*.8+Y_*.45+6*n7)*.22))**.25*np.abs(np.sin((X_*.5-Y_*.85+6*n7)*.20))**.25
_sv=.60+.05*n26-.5*(_gx+_gy)*.35-.16*(1-_ln)+.10*(1-(X_+Y_)/(W+H));PAT=ramp(np.clip(_sv,0,.99),hx('5e2e20 7e452e a06240 be8056 d89e70 ecbc8e f8d8b0'),.8)
_rf=1-np.hypot((X_-150)/118,(Y_-196)/150)+.16*n7+.12*n26+.05*n3
REDP=ramp(np.clip(_sv-.10-.06*np.clip(_rf,0,1),0,.99),hx('4a0a14 7c1420 aa2430 cc3e40 e2625a f28e7a fcc0a4'),.8)
_g=np.random.default_rng(6);SCL=[]
while len(SCL)<46:
    x,y=_g.uniform(20,280),_g.uniform(40,360)
    if _rf[int(y),int(x)]>.12:s=_g.uniform(5,13);a=_g.uniform(0,6);n=8;th=np.linspace(0,2*np.pi,n,endpoint=False);SCL.append((x,y,np.stack([np.cos(th)*s*_g.uniform(.7,1.2,n),np.sin(th)*s*.7*_g.uniform(.7,1.2,n)],1),a))
def patch(t,red=1.,scale=1.,cream=0.):
    im=PAT.copy();k=_rf>lp(.9,.02+.10*0,red)+.22*(BB[:H,:W]-.5);im[k]=REDP[k]
    for i,(x,y,p,a) in enumerate(SCL):
        q=cl(scale*len(SCL)-i)
        if q<=0:continue
        b=(p*q+np.array([x,y])+np.array([.8*math.sin(t*1.6+i),0])).astype(np.int32);cv2.fillPoly(im,[b+np.array([2,3])],(92,18,26));cv2.fillPoly(im,[b],(232,208,182));cv2.polylines(im,[b],True,(150,104,86),1);cv2.line(im,tuple(int(z) for z in b[5]),tuple(int(z) for z in b[6]),(255,248,230),2)
    if cream>0:
        P=CRP[:max(2,int(cream*len(CRP)))].astype(np.int32)
        for w_,c,o in((40,(96,24,34),(3,5)),(38,(120,130,160),(0,0)),(35,(214,222,234),(0,0)),(27,(240,242,248),(-2,-3)),(6,(255,255,255),(-8,-9)),(3,(196,206,224),(7,8))):cv2.polylines(im,[P+np.array(o)],False,c,w_)
    return im
CRP=np.concatenate([bez([(60,120),(150,70),(250,110),(226,170)],30),bez([(226,170),(180,220),(70,170),(70,236)],30),bez([(70,236),(90,300),(210,230),(236,300)],30)])
# ---- her
ROOM=ramp(np.clip(.52+.05*n26+.02*n1+.26*np.exp(-(((X_-60)/120)**2+((Y_-110)/150)**2)),0,.99),hx('5a2418 7e3826 a25238 c2704e dc926c f0b890 fcdab8'),.8)
for i in range(0,W,38):ROOM[:,i:i+2]=(ROOM[:,i:i+2]*.72).astype(np.uint8);ROOM[:,i+2:i+3]=np.minimum(255,ROOM[:,i+2:i+3].astype(int)+30).astype(np.uint8)
for j in range(8,H,38):ROOM[j:j+2]=(ROOM[j:j+2]*.72).astype(np.uint8);ROOM[j+2]=np.minimum(255,ROOM[j+2].astype(int)+30).astype(np.uint8)
def tile(cx,cy):
    for k in range(4):a=k*math.pi/2;cv2.ellipse(ROOM,(int(cx+9*math.cos(a)),int(cy+9*math.sin(a))),(8,4),k*90,0,360,(38,110,96),-1);cv2.ellipse(ROOM,(int(cx+9*math.cos(a)),int(cy+9*math.sin(a))),(8,4),k*90,0,360,(18,50,50),1)
    cv2.circle(ROOM,(int(cx),int(cy)),4,(240,196,92),-1)
for i in range(8):
    for j in range(14):
        if (i+j*3)%5==0:tile(i*38+20,j*38+28)
def her(t,worry=.6,gaze=(0,0),smile=0.,o=.95):
    im=ROOM.copy();b=max(0,1-abs(((t+1.1)%2.9)-.10)/.10);a=paint(HER['im'],HER['P'],HER['face'],o=max(.05,o*(1-b)),worry=worry,gaze=gaze,smile=smile);dy=2*math.sin(t*1.5);shadow(im,HER['m'],150,262+dy,1.,0,10);put(im,a,HER['m'],150,262+dy);return im
CTR=ramp(np.clip(.60+.13*np.sin(Y_*.16+4*n26+1.2*np.sin(X_*.02))+.05*n2+.08*n7+.12*(1-(X_+Y_)/(W+H)),0,.99),hx('241408 3e220e 5e3616 805022 a47034 c69252 e2b67a'),.8)
def tubep(im,q,x,y,rot,sc=1.,sh=8):
    d=TUB[int(cl(round(q*8),0,8))];shadow(im,d['m'],x,y,sc,rot,sh);m=put(im,d['im'],d['m'],x,y,sc,rot);return m
def tag(im,x,y,rot,sc=1.):
    """CREAM printed on the tube body"""
    I=np.zeros((60,120,3),np.uint8);txt(I,(60,30),'CREAM',VT(32),(255,255,255),'mm');A=cv2.getRotationMatrix2D((60,30),rot,sc);A[0,2]+=x-60;A[1,2]+=y-30;k=cv2.warpAffine(I[...,0],A,(im.shape[1],im.shape[0]),flags=0)>128;im[k]=(30,60,116)
CT0=CTR.copy();_g=np.random.default_rng(7)
_p0=[(70,452,62),(228,470,-50),(150,478,96),(48,372,24),(256,384,-20)]
for x,y,a in _p0:tubep(CT0,1.,x,y,a,.72)
# ---- films and lenses
def mammo():
    g=.40+.13*n26+.09*n7+.05*n3+.03*n1;r=np.random.default_rng(4);f=np.zeros((H,W))
    for i in range(46):
        x0,y0=r.uniform(-20,320),-20.;q=bez([(x0,y0),(x0+r.uniform(-60,60),170),(x0+r.uniform(-110,110),340),(x0+r.uniform(-150,150),540)],40).astype(np.int32);cv2.polylines(f,[q],False,float(r.uniform(.05,.17)),int(r.integers(1,4)))
    f=cv2.GaussianBlur(f,(0,0),.8);return ramp(np.clip(g*.86+f,0,.99),hx('04070c 0b141c 162430 263a48 405866 688290 9cb2ba d2dfe0 f6fafa'),.9)
MAM=mammo()
def scan(t,q):
    im=ramp(np.clip(.30+.05*n26,0,.99),hx('0a0e18 121a2a 1c2840 2a3a58'),.8);x0,y0,x1,y1=34,58,266,356;im[y0-8:y1+8,x0-8:x1+8]=(8,10,16);im[y0-6:y1+6,x0-6:x1+6]=(196,212,222);im[y0-6:y0-3,x0-6:x1+6]=(255,255,255);im[y0:y1,x0:x1]=MAM[y0:y1,x0:x1]
    e=int(lp(y0,y1,q));im[e:y1,x0:x1]=(im[e:y1,x0:x1]*.16).astype(np.uint8)
    if q<1:im[e-1:e+2,x0:x1]=(150,250,255);k=np.zeros((H,W),bool);k[max(y0,e-26):e,x0:x1]=True;k&=BB[:H,:W]<.32;im[k]=(110,210,230)
    return im
_md=np.hypot(X_-150,Y_-206);_a,_,_=cells(H,W,25,21,hx('8c3c6a b25e88 d084a4 e8acc0 f8d2da fff0f0'),(110,40,80),31,jit=.42,lw=1.4,nuc=(5,4.6,[(70,30,110),(96,54,140),(150,110,190)],1.))
_mb=ramp(np.clip(.30+.06*n26+.2*np.exp(-((_md-150)/40)**2),0,.99),hx('05060c 0a0c16 121624 1c2236 2c3450'),.9)
_g=np.random.default_rng(15);MC=[]
while len(MC)<17:
    p=_g.uniform(-100,100,2)
    if np.hypot(*p)<104 and all(np.hypot(p[0]-a,p[1]-b)>31 for a,b in MC):MC.append((p[0],p[1]))
def scope(t,q):
    im=_mb.copy();F=np.roll(np.roll(_a,int(12*(1-q)),1),int(-18*(1-q)),0).copy()
    for i,(x,y) in enumerate(MC):cell(F,150+x+12*(1-q),206+y-18*(1-q),17 if i%3 else 14,i,t,.8)
    if q<1:s=max(1,int(1+9*(1-q)));F=cv2.resize(cv2.resize(F,(W//s,H//s),interpolation=cv2.INTER_AREA),(W,H),interpolation=0) if s>1 else F
    k=_md<122;im[k]=F[k];k=(_md>=122)&(_md<131);im[k]=ramp(np.clip(.5-.4*((X_-150)+(Y_-206))/171,0,.99),hx('10121c 262c3e 48526a 7c88a2 bcc6d8'),.7)[k];im[np.abs(_md-122)<1.5]=(6,6,12);sh=(_md<122)&(_md>108)&((X_-150)+(Y_-206)<0)&(BB[:H,:W]<.7);im[sh]=(im[sh]*.55).astype(np.uint8);return im
