"""tools and sets for the goodbye rash film"""
import sys;sys.path.insert(0,'/home/claude/px/vid/goodbyerash')
from kit import *
import hosp
D_='/home/claude/px/vid/goodbyerash/';pk=lambda n:pickle.load(open(D_+'a/%s.pkl'%n,'rb'))
SIT,FACE,ARM,MAP,PR,MIC,RHC,SL=[pk(n) for n in('sit','face','arm','map','props','mic','rhc','slab')];ARM=ARM['a']
sin,pi=math.sin,math.pi;X,Y=X_,Y_;PINK=np.array([232,60,104.]);RD=(236,70,72);PK=(255,120,170);GOLD=(255,206,84)
BMF=np.tile(B8+.5,(130,130));B=BMF[:H,:W];n1,n2,n3=noise(H,W,2,4),noise(H,W,6,5),noise(H,W,24,6)
R_=lambda v,p,d=.85:ramp(np.clip(v,0,.99),hx(p) if isinstance(p,str) else p,d).astype(np.uint8)
def mixc(im,k,c,a):im[k]=np.clip(im[k]*(1-a)+np.array(c)*a,0,255).astype(np.uint8)
def blit(im,a,m,x,y,al=1.):
    x,y=int(round(x)),int(round(y));h,w=m.shape;y0,y1,x0,x1=max(0,y),min(im.shape[0],y+h),max(0,x),min(im.shape[1],x+w)
    if y0>=y1 or x0>=x1:return
    u=np.s_[y0-y:y1-y,x0-x:x1-x];k=m[u]
    if al<1:k=k&(BMF[y0:y1,x0:x1]<al)
    im[y0:y1,x0:x1][k]=a[u][k]
def sp(im,s,x,y,al=1.,tint=None,sc=1.):
    if sc!=1:s=cv2.resize(s,None,fx=sc,fy=sc,interpolation=0)
    a=s[...,:3];a=a if tint is None else (a*(1-tint[1])+np.array(tint[0])*tint[1]).astype(np.uint8);blit(im,a,s[...,3]>0,x-s.shape[1]//2,y-s.shape[0]//2,al)
def halo(im,x,y,r,col,al=.6):
    d=np.hypot(X-x,Y-y)/r;k=(d<1)&(B<al*(1.2-d));mixc(im,k,col,.5)
def shad(im,x,y,rx,ry):k=((X-x)/rx)**2+((Y-y)/ry)**2<1-.5*B;im[k]=(im[k]*.55).astype(np.uint8)
# ------------------------------------------------ the rash: her own skin coordinates, each spot grows from its centre
SK16=ImageFont.truetype('/home/claude/px/silk.ttf',16)
def rashy(q,k,col=PINK,a=None,al=.60,hold=None,big=1.):
    a=q['im'].copy() if a is None else a
    if k>0:
        dr,od=q['dr'].astype(np.float32),q['od'].astype(np.float32);g=np.clip((k*1.35-od)*4.5,0,1)
        if hold is not None:g=g*hold
        b=BMF[:g.shape[0],:g.shape[1]];g=g*big;z=(dr<g*.80);e=(dr<g*1.12)&~z&(b<.55);mixc(a,z,col,al);mixc(a,e,col,al*.55)
    return a
def her(q,rk=0.,fl=0.,glow=0.):
    a=q['im'].copy()
    if fl>0:
        c=(q['ck']/255.)[...,None]*fl*.62;a=(a*(1-c)+np.array([232,62,52])*c)
        k=q['sk'];a[k]=a[k]*(1-.10*fl)+np.array([240,90,60])*.10*fl;a=a.astype(np.uint8)
    s_=q['wh'][1]==400;return rashy(q,rk,a=a,al=.80 if s_ else .62,big=1.42 if s_ else 1.1)
# ------------------------------------------------ her corner: honey wall, moon-and-star paper, window, foam mat
def _room(k):
    """k 0 day .. 1 night"""
    v=.70+.03*n3+.02*n1-.0002*(Y-100)+.05*((X//25)%2)-.35*k*(1-.0*X);im=R_(v,'2a1430 52264a 84405a b8645e de8e5c f2b668 fad488 feeab0 fff6d6')
    r=np.random.default_rng(8)
    for i in range(26):       # paper stars
        x,y=(i%6)*52+20+(i//6%2)*26,(i//6)*58+30;p=[(x+(6 if j%2==0 else 2.6)*sin(j*pi/5),y-(6 if j%2==0 else 2.6)*math.cos(j*pi/5)) for j in range(10)];cv2.fillPoly(im,[np.array(p,np.int32)],(255,248,214) if k<.5 else (214,160,130))
    # window
    x0,y0,x1,y1=26,70,122,196;im[y0-8:y1+12,x0-8:x1+9]=(70,34,40);im[y0-6:y1+6,x0-6:x1+7]=(250,238,214);im[y1+4:y1+11,x0-12:x1+13]=(222,196,164)
    sk=R_(.55+.004*(Y-120)+.10*(n2>.5),'2a7cc8 4a9ce0 74bcf0 a4d8f8 d0eefc f4fcff') if k<.5 else R_(.30+.003*(Y-80)+.03*n2,'0a0c2c 141a48 222c6c 384890 5a6cb4')
    im[y0:y1,x0:x1]=sk[y0:y1,x0:x1]
    if k<.5:
        for cx,cy,rr in((58,150,13),(74,146,17),(92,152,12)):m=(np.hypot(X-cx,(Y-cy)*1.3)<rr)&(Y<156);im[m]=(255,255,255)
        m=np.hypot(X-98,Y-94)<13;im[m]=(255,232,120)
    else:
        for i in range(14):im[int(r.integers(y0,y1)),int(r.integers(x0,x1))]=(255,250,220)
        m=(np.hypot(X-92,Y-96)<13)&(np.hypot(X-86,Y-92)>11);im[m]=(255,246,200)
    im[y0:y1,72:76]=(250,238,214);im[130:134,x0:x1]=(250,238,214)
    # shelf
    im[176:182,196:292]=(150,84,52);im[182:185,196:292]=(84,40,34);blit(im,PR['b2']['im'],PR['b2']['m'],204,138);
    for i,(c,h) in enumerate((((40,130,140),44),((214,74,84),50),((80,96,190),40),((236,180,60),47))):x=248+i*10;im[176-h:176,x:x+9]=c;im[176-h+6:176-h+9,x+1:x+8]=(250,240,214);im[176-h:176,x+8]=(40,20,40);im[176-h:176-h+1,x:x+9]=(40,20,40)
    # skirting, mat of foam tiles in perspective
    im[330:344]=(250,232,204) if k<.5 else (170,130,140);im[343:345]=(90,44,52);f=Y>=345;d=np.maximum(Y-300,1.);wz=5200/d;wx=(X-150)*90/d;ti=(np.floor(wz/22)+np.floor(wx/22+.5)).astype(int)%2;v=.62+.08*n2+.03*n1-.25*k;im[f]=np.where((ti==0)[...,None],R_(v,'16304c 1e5070 2c7c94 46a8ae 78ccc0 b0e6d4 e2f8ee'),R_(v,'2a1c58 463088 6a50b4 9276d2 b8a0e6 dccaf6 f4ecff'))[f]
    e=f&((np.abs((wz/22)%1-.0)<.035)|(np.abs((wx/22+.5)%1)<.05));im[e]=(im[e]*.72).astype(np.uint8)
    # light from the window on the wall and mat
    if k<.5:q=(np.abs((X-(Y*.55-20))-60)<44)&(Y>210)&(B<.7);mixc(im,q,(255,250,206),.22)
    return im
ROOMS=[_room(0.),_room(1.)]
def rooms(k):
    if k<=.02:return ROOMS[0].copy()
    if k>=.98:return ROOMS[1].copy()
    return np.where((B<k)[...,None],ROOMS[1],ROOMS[0])
def toys(im,ringx=True):
    shad(im,250,424,44,12);q=PR['stack'];blit(im,q['im'],q['m'],214,428-q['m'].shape[0]);shad(im,42,392,34,8);q=PR['b1'];blit(im,q['im'],q['m'],14,398-q['m'].shape[0])
GX,GY=2,86
def sit(im,n,rk=0.,fl=0.,dx=0,dy=0,sh=True):
    q=SIT[n]
    if sh:shad(im,150+dx,430+dy,112,20)
    blit(im,her(q,rk,fl),q['m'],GX+q['o'][0]+dx,GY+q['o'][1]+dy);return q
def blk(t,n,p=2.7,o=1.):return n+'b' if (t+o)%p<.13 and n+'b' in SIT else n
def motes(im,t,n=20,col=(255,250,214)):
    r=np.random.default_rng(3)
    for i in range(n):a,b,c=r.random(3);x,y=int((a*W+t*(3+5*c))%W),int((b*330+8*sin(t*.8+c*9))%330);im[y:y+1+(c>.6),x:x+1+(c>.6)]=col
# ------------------------------------------------ thermometer
def thermo(im,T,x=258,y0=120,h=190,num=True,s=1.):
    """37..40 scale; T degrees"""
    y1=y0+h;w=9;bt=y1+14;o=(np.abs(X-x)<w+3)&(Y>y0-10)&(Y<y1)|(np.hypot(X-x,Y-bt)<21);im[o]=(24,12,30);o=(np.abs(X-x)<w)&(Y>y0-7)&(Y<y1)|(np.hypot(X-x,Y-bt)<18);im[o]=R_(.80-.035*(X-x),'8090b0 b0c0d8 d8e4f0 f2f8fc ffffff')[o]
    f=(T-36.)/5.;ly=y1-6-f*(h-14);c=(np.abs(X-x)<4)&(Y>ly)&(Y<y1+4)|(np.hypot(X-x,Y-bt)<14);hot=cl((T-37)/2.6);P=hx('5a0410 a00e20 d8242c f8584a ffa88c')*hot+hx('083a4a 0e6a78 189a9c 44c8bc a8f0e0')*(1-hot);im[c]=R_(.62-.06*(X-x)-.02*(Y-bt)*(Y>y1),P)[c]
    for i in range(6):yy=int(y1-6-i/5*(h-14));im[yy:yy+2,x-w+1:x-w+(7 if i in(1,4) else 5)]=(40,30,60)
    im[y0-2:y1-6,x+5:x+7]=(255,255,255)
def degrees(v,T,x,y,big=True):
    s=f'{int(round(T))}°C';c=RD if T>38.4 else (70,224,196);f=VT(48);txt(v,(x+3,y+3),s,f,(14,8,22),'mm');txt(v,(x,y),s,f,c,'mm',(20,10,28))
# ------------------------------------------------ score strip: fever line, then rash line
FV=lambda d:40+.12*sin(d*7)*(d<4) if d<4. else 37+3*(1-ss(d,4.0,4.55))
def RS(d):return ss(d,4.5,5.1)*(1-ss(d,5.9,6.7))
def strip(v,t,d,t0=0.,al=1.):
    y=int(lp(-60,24,ss(t,t0,t0+.18)));x0,x1,h=10,VW-10,46
    if y<-50:return
    a=max(0,y);v[max(0,y+3):y+h+3,x0+3:x1+3]=(10,6,18);v[a:y+h,x0:x1]=(20,14,38);v[max(0,y):max(0,y+1),x0:x1]=(110,90,150)
    gx0,gx1=x0+66,x1-8;fx=lambda q:int(gx0+(gx1-gx0)*(q/7.))
    for i in range(8):
        X0=fx(i);v[max(0,y+4):max(0,y+h-4),X0]=(48,38,78)
    lab=((236,86,84),(255,132,178));txt(v,(x0+6,y+13),'FEVER',SK16,lab[0],'lm');txt(v,(x0+6,y+33),'RASH',SK16,lab[1],'lm')
    v[max(0,y+23),gx0:gx1]=(48,38,78)
    p=[(fx(q),int(y+20-13*cl((FV(q)-37)/3.))) for q in np.linspace(0,d,60)];g=[(fx(q),int(y+41-13*RS(q))) for q in np.linspace(4.5,max(4.5,d),40)]
    cv2.polylines(v,[np.array(p,np.int32)],False,(120,20,40),4);cv2.polylines(v,[np.array(p,np.int32)],False,(255,84,80),2)
    if d>4.5:cv2.polylines(v,[np.array(g,np.int32)],False,(120,24,80),4);cv2.polylines(v,[np.array(g,np.int32)],False,(255,130,180),2)
    e=p[-1] if d<=4.6 else g[-1]
    if int(t*4)%2 or 1:r=2+int(1.5+1.4*sin(t*7));cv2.circle(v,e,r,(255,250,230),-1)
def dayflag(v,x,y,s,q=1.,col=(214,58,70)):
    w,h=74,64;y=int(lp(-80,y,ss(q,0,.16)));a=max(0,y);v[a+4:max(0,y+h+4),x+4:x+w+4]=(14,8,22);v[a:max(0,y+h),x:x+w]=(250,244,228);v[a:max(0,y+20),x:x+w]=col;cv2.rectangle(v,(x-1,y-1),(x+w,y+h),(24,14,30),1)
    for i in(16,w-17):cv2.rectangle(v,(x+i-2,y-6),(x+i+2,y+5),(60,50,70),-1)
    txt(v,(x+w//2+1,y+11),'DAY',SK,(255,250,240),'mm');txt(v,(x+w//2+1,y+42),s,VT(48),(30,18,40),'mm')
# ------------------------------------------------ blood, the cell the virus lives in, antibodies
def _blood():v=.36+.10*n3+.07*n2+.03*n1+.06*np.sin(Y/40+n3*2);return R_(v,'120414 26081e 460e28 6c162e 921f30 b83a3c d8604e')
BLD=_blood()
VC={k:[np.dstack([(np.dstack([.55*s[...,2]+.25*s[...,0],.80*s[...,1]+20,.75*s[...,1]+.35*s[...,0]+30])).clip(0,255).astype(np.uint8)*(s[...,3:]>0),s[...,3]]) for s in L] for k,L in MIC['v'].items()}      # teal coat
def vir(im,t,x,y,r=18,ph=0.,al=1.,tint=None,sc=1.):sp(im,VC[r][int(t*3+ph)%8],x,y,al,tint,sc)
def yy(im,x,y,deg,sc=12,al=1.):sp(im,MIC['yg'][sc][int(round(deg/22.5))%16],x,y,al)
RKS=list(RHC)
def flow(t,sp_=30,n=26,k=0):
    im=np.roll(BLD,int(t*sp_*.8)%W,1).copy();r=np.random.default_rng(12+k)
    for i in range(n):
        a,b,c,e=r.random(4);L=RHC['herm' if e<.5 else 'herl'] if 'herm' in RHC else RHC[RKS[i%2]];s=L[int(t*4+c*12)%len(L)];s=s if not isinstance(s,dict) else np.dstack([s['im'],s['m']*255]).astype(np.uint8);sp(im,s,(a*(W+90)+t*sp_*(.8+e))%(W+90)-45,20+b*(H-40)+4*sin(t*1.3+c*6))
    return im
_r=np.random.default_rng(21);NV=32;VP=[]
for i in range(NV):
    for _ in range(200):
        a,rr=_r.uniform(0,2*pi),_r.uniform(66,200);x,y=150+rr*.62*math.cos(a),232+rr*.86*math.sin(a)
        if 40<x<260 and 90<y<395 and all(np.hypot(x-p,y-q)>25 for p,q in VP):break
    VP.append((x,y))
def cellv(im,t,x,y,s=1.,dim=0.):
    L=MIC['G'][(0,62)];sp(im,L[int(t*2)%8],x,y,1.,((40,20,60),dim) if dim else None,s)
def vpos(i,t,t0,dt):
    """where virus i is: buds from the cell, drifts to its place"""
    b=t0+dt*math.log2(i+1);k=ss(t,b,b+.32)
    if t<b:return None
    a=math.atan2(VP[i][1]-232,VP[i][0]-150);x,y=150+30*math.cos(a),232+30*math.sin(a);return lp(x,VP[i][0],k)+2.5*sin(t*2+i),lp(y,VP[i][1],k)+2.5*math.cos(t*1.7+i),k
# ------------------------------------------------ skin block (real loops rendered at seven widths)
SW=hx('6a3430 98503e c07656 dca078 f0c49c fadcbc feeedc fff8ee');PA_=hx('24060c 460c14 74161c a0242a c43a38 de5a4e ee806c f8a88e fdcbb2');PV_=hx('0a0c26 141a42 212c64 304488 4662a8 6484c2');PM_=hx('3a1408 6e2c14 a04e24 cc7a3c ecaa64 fcd8a0')
def _spots():
    r=np.random.default_rng(9);P=[]
    for _ in range(900):
        x,y=r.uniform(6,294),r.uniform(48,126);z=.45+.55*(y-48)/78.;d=r.uniform(9,14)*z
        if all(np.hypot(x-a,(y-b)*1.7)>(d+c)*1.18 for a,b,c,_ in P):P.append((x,y,d,r.random()))
    f=np.full((H,W),9.);o=np.ones((H,W))
    for x,y,d,q in P:g=np.hypot(X-x,(Y-y)*1.75)/d+.10*n2;k=g<f;f[k]=g[k];o[k]=q
    return f,o
SF,SO=_spots();SLAB=[]
for i in range(7):
    l=SL['lv'][i];im=SL['bg'].astype(float);s=SL['sk'];sv=SL['sv']/255.;im[s]=R_(sv,SW)[s];im[SL['air']]=R_(.30+.10*n3+.0030*Y,'0c2036 143656 1e527a 2e74a0 4a9ac0')[SL['air']];im[l['sh']]*=.5;v=l['v']/255.;p=l['p']
    warm=(Y>126)&(Y<300)&(p<0);im[warm]=im[warm]*(1-.028*i)+np.array([236,70,90])*.028*i
    for q,Pp in((3,PV_),(0,PA_),(1,PA_),(2,PA_),(7,PM_)):k=p==q;im[k]=R_(v+(.04*i-.06 if q==2 else 0),Pp)[k]
    im[l['e']]=(26,6,14);SLAB.append(np.clip(im,0,255).astype(np.uint8))
def _cell(r):
    n=2*r+3;y,x=np.mgrid[0:n,0:n]-n//2;d=np.hypot(x,y);a=np.zeros((n,n,4),np.uint8);a[d<=r+.6]=(70,4,14,255);a[d<=r-.2]=(196,24,36,255);a[(d<=r-.2)&(x+y<-r*.5)]=(255,120,104,255);a[d<r*.42]=(140,12,26,255);return a
CE=[_cell(5),_cell(4),_cell(3)]
def slab(t,wide,blush,ab=0.,abt=0.):
    """wide 0..1 vessel width, blush 0..1 spots on the surface, ab antibodies riding the loops"""
    im=SLAB[int(round(cl(wide)*6))].copy();r=np.random.default_rng(3);s=SL['sk'];g=np.clip((blush*1.35-SO)*4,0,1);z=s&(SF<g*.85);e=s&~z&(SF<g*1.15)&(B<.5);mixc(im,z,PINK,.58);mixc(im,e,PINK,.32)
    for n,(C,kd) in enumerate(SL['paths']):
        if kd==3:continue
        num,v,c=((16,.22,0),(5,.42,0),(int(3+3*wide),.5,2 if wide<.5 else 1))[kd]
        for j in range(num):u=(t*v+j/num+n*.137)%1;x,y=C[int(u*(len(C)-1))];sp(im,CE[c],x+(r.uniform(-7,7) if kd==0 else 0),y+(r.uniform(-8,8) if kd==0 else 0))
    if ab>0:
        for n,(C,kd) in enumerate(SL['paths']):
            if kd not in(1,2):continue
            for j in range(2):
                u=(t*.42+j/2.+n*.31)%1
                if r.random()>ab:continue
                x,y=C[int(u*(len(C)-1))];yy(im,x,y,(t*160+n*70+j*50)%360,7.5 if kd==2 else 12)
        for i in range(int(26*ab)):          # and out through the skin
            a,b,c=r.random(3);u=(t*(.30+.2*b)+c)%1;x=20+a*260+6*sin(t*3+i);y=lp(214,60,u);yy(im,x,y,(i*47+t*120)%360,12 if b>.4 else 7.5,cl((1-u)*3.2)*cl(u*6))
    return im
# ------------------------------------------------ body map: flat blue figure, no features
def _map():
    """a rounded toddler doll: her own standing outline, smooth head, round tummy, no features"""
    q=MAP['f'];h,w=q['m'].shape;pt=q['pt'];yy_,xx=np.indices((h,w)).astype(float);J=q['J'];ox,oy=q['o'];hd=np.isin(pt,(3,4,5,6,7));fc=pt==3;ys,xs=np.nonzero(fc);cx=150-ox;fw=(xs.max()-xs.min())/2;ct=ys.max();hy=ct-fw*1.24
    head=((xx-cx)/(fw*1.03))**2+((yy_-hy)/(fw*1.26))**2<1;ty=J['spine03'][1]-oy-4;tm=((xx-cx)/50.)**2+((yy_-ty)/72.)**2<1;nk=(np.abs(xx-cx)<15)&(yy_>ct-14)&(yy_<ct+26)
    m=(q['m']&~hd)|head|tm|nk;m=cv2.GaussianBlur(m.astype(np.float32),(0,0),2.)>.5
    d=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,5);z=np.sqrt(np.clip(1-(1-np.minimum(d,30)/30.)**2,0,1))*30;z=cv2.GaussianBlur(z.astype(np.float32),(0,0),3);gy,gx=np.gradient(z);nz=1/np.sqrt(1+gx*gx+gy*gy);L=np.clip(.16+.62*(gx*.55+gy*.60+.62)*nz,0,.99);b=BMF[:h,:w];P=hx('0c2c5c 124480 1c62a8 2e86cc 52a8e2 86caf2 bce6fc');im=P[np.clip((L*7+(b-.5)).astype(int),0,6)].astype(np.uint8);e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);im[e]=(206,240,255);return im,m,q['o'],pt
MPI,MPM,MPO,MPT=_map();MOX,MOY=MPO[0],MPO[1]+4
def _mspots():
    r=np.random.default_rng(14);o=[];J=MAP['f']['J'];m=np.zeros((H,W),bool);h,w=MPM.shape;m[MOY:MOY+h,MOX:MOX+w]=MPM[:H-MOY,:W-MOX];m=cv2.erode(m.astype(np.uint8),np.ones((7,7)))>0
    sh=J['upperarm01.L'];y0=sh[1]+4+4;y1=J['upperleg01.L'][1]-6
    for _ in range(4000):
        x,y=r.uniform(20,280),r.uniform(170,360);ix,iy=int(x),int(y)
        if not m[iy,ix]:continue
        torso=abs(x-150)<46 and y0-4<y<y1;neck=abs(x-150)<17 and y0-26<y<y0-6;arm=abs(x-150)>=52 and y<330
        if not(torso or neck or arm):continue
        d=r.uniform(3.2,5.4) if torso else r.uniform(2.2,3.6)
        if any(np.hypot(x-a,y-b)<(d+c)*1.25 for a,b,c,*_ in o):continue
        o.append((x,y,d,0 if torso else 1,r.random()))
    return o
MSP=_mspots()
GRID=R_(.24+.06*n3+.0003*Y,'081430 0c2044 12305e 1a447c');GRID[::20]=(26,64,108);GRID[:,::20]=(26,64,108)
def bodymap(t,a,b):
    im=GRID.copy();sy=int(40+((t*110)%440));k=np.abs(Y-sy)<1;mixc(im,k,(90,190,240),.5);blit(im,MPI,MPM,MOX,MOY)
    for x,y,d,g,o in MSP:
        q=cl(((a if g==0 else b)*1.4-o)*4)
        if q>0:
            pul=1+.08*sin(t*6+o*9);r=d*q*pul;c=np.s_[int(y-9):int(y+10),int(x-9):int(x+10)];e=np.hypot(X[c]-x,Y[c]-y);z=im[c];z[(e<r+2.5)&(B[c]<.45)]=(255,150,196);z[e<r]=(240,64,122);z[(e<r)&(X[c]+Y[c]<x+y-r*.7)]=(255,176,206)
    return im
# ------------------------------------------------ big chart
CHT=R_(.30+.08*n3+.0005*(Y-100),'100a26 1a1240 281c5c 3a2a7c 5040a0')
CX=lambda d:34+d*33.5;CYF=lambda T:304-(T-37)*46;CYR=lambda r:330-r*62
def chart(t,d,gl=0.):
    im=CHT.copy();e=(int(CX(d)),int(CYF(FV(d))))
    for i in range(8):x=int(CX(i));im[140:334,x]=(70,54,120)
    for T in(37,38,39,40):y=int(CYF(T));im[y,34:270]=(70,54,120)
    if d>.05:
        p=[(int(CX(q)),int(CYF(FV(q)))) for q in np.linspace(0,min(d,7),120)];z=np.array([(p[0][0],306)]+p+[(p[-1][0],306)],np.int32);m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[z],1);k=(m>0)&(B<.16+.5*(1-(Y-160)/150.));mixc(im,k,(236,60,70),.55);cv2.polylines(im,[np.array(p,np.int32)],False,(90,10,34),9);cv2.polylines(im,[np.array(p,np.int32)],False,(240,56,66),5);cv2.polylines(im,[np.array([(a,b-1) for a,b in p],np.int32)],False,(255,160,140),1);e=p[-1]
    if d>4.5:
        p=[(int(CX(q)),int(CYR(RS(q)))) for q in np.linspace(4.5,min(d,7),60)];z=np.array([(p[0][0],332)]+p+[(p[-1][0],332)],np.int32);m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[z],1);mixc(im,(m>0)&(B<.6),(255,110,170),.6);cv2.polylines(im,[np.array(p,np.int32)],False,(100,16,70),9);cv2.polylines(im,[np.array(p,np.int32)],False,(255,120,176),5);e=p[-1]
    halo(im,e[0],e[1],26,(255,230,190),.8);cv2.circle(im,e,8,(40,10,30),-1);cv2.circle(im,e,6,(255,248,230),-1);return im,e
# ------------------------------------------------ brain and its dial
BR=asset('brain_side');GH=MAP['side']
def _gh():
    """a smooth child's profile from her own head, curls taken off"""
    m=np.zeros((H,W),np.uint8);q=GH;h,w=q['m'].shape;k=np.isin(q['pt'],(1,2,3,4,5))|(q['pt']==6);y,x=q['o'];m[q['o'][1]:q['o'][1]+h,q['o'][0]:q['o'][0]+w]=q['m'];m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17)));return cv2.GaussianBlur(m.astype(np.float32),(0,0),5)>.5
GHM=_gh()
