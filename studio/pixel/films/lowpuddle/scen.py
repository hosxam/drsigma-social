"""perfect scar, a spill that runs downstairs, and the lowest pocket of the belly"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/lowpuddle']
from kit import *
from scipy.ndimage import gaussian_filter as _g
sin,cos,pi=math.sin,math.cos,math.pi
AD='/home/claude/px/vid/lowpuddle/a/';pk=lambda n:pickle.load(open(AD+n+'.pkl','rb'));X,Y=X_,Y_;INK=(18,8,22);GRNc=(20,150,138)
MAN,FOOD,REST,SEC=pk('man'),pk('food'),pk('rest'),pk('sec')
BB=lambda h,w:np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
RIM=BB(H,W);dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
def R(v,p,d=.8):p=hx(p) if isinstance(p,str) else p;return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+(BB(*v.shape)-.5)*d),0,len(p)-1).astype(int)].astype(np.uint8)
def viewL(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2) if a<w else w/2;cy=cl(cy,b/2,h-b/2) if b<h else h/2;A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
def ring(v,x,y,t,r=22,col=(255,214,110)):
    r=int(r+2*sin(t*7));cv2.ellipse(v,(int(x),int(y)),(r,r),0,0,360,INK,5);cv2.ellipse(v,(int(x),int(y)),(r,r),0,0,360,col,2)
def tick(v,x,y,q,s=1.,cc=(60,226,150)):
    if q<=0:return
    P=np.array([(-13,0),(-4,10),(15,-13)])*s+[x,y];q=cl(q);n=[P[0],P[1]] if q<=.4 else [P[0],P[1],P[1]+(P[2]-P[1])*(q-.4)/.6]
    if q<=.4:n[1]=P[0]+(P[1]-P[0])*q/.4
    n=np.round(n).astype(np.int32)
    for w,c in((12,INK),(7,cc)):cv2.polylines(v,[n],False,c,w)
# ------------------------------------------------ fever: one thermometer, no numbers, always there
def fever(v,t,k,x=240,y=122,L=84,big=0.):
    L=int(L+40*big);y=int(y+44*big);k=cl(k);hot=k>.55;jx=int(round(sin(t*41)*1.2*(k>.85)));x+=jx
    q=v[max(0,y-L-14):y+42,x-19:x+20];q[:]=(q*.45+np.array([10,6,20])*.55).astype(np.uint8)
    for w,c in((17,INK),(13,(214,228,240)),(7,(120,142,170))):cv2.line(v,(x,y),(x,y-L),c,w)
    cv2.circle(v,(x,y+8),15,INK,-1);cv2.circle(v,(x,y+8),13,(214,228,240),-1);c=(236,44,48) if hot else (60,190,150);c2=(255,160,140) if hot else (180,250,214)
    cv2.circle(v,(x,y+8),10,c,-1);cv2.line(v,(x,y+4),(x,int(y-(L-6)*k)),c,5);cv2.line(v,(x-1,y),(x-1,int(y-(L-6)*k)),c2,1);cv2.circle(v,(x-4,y+5),2,(255,240,236),-1);cv2.line(v,(x-5,y-4),(x-5,y-L),(255,255,255),1)
    for i in range(1,7):cv2.line(v,(x+3,y-int(i*L/7.)),(x+6,y-int(i*L/7.)),(50,50,74),1)
    txt(v,(x,y+33),'FEVER',SK,(255,220,170) if hot else (200,240,226),'mm')
# ------------------------------------------------ the patch of skin in its window of gown
def _height():
    dx=np.abs(X-150-3*np.sin(Y/60.))-66;dy=np.abs(Y-236)-112;d=np.hypot(np.maximum(dx,0),np.maximum(dy,0))+np.minimum(np.maximum(dx,dy),0)-14+2.*np.sin(Y/19.)+1.3*np.sin(X/13.+Y/31.)
    c=d>0;h=np.where(c,16*(1-np.exp(-d/7.))+5*np.exp(-((d-9)/6.)**2),0.);fo=7*np.sin((X*.8+Y*.35)/23.+2.1*noise(H,W,46,3))+3.2*np.sin((X*.3-Y)/19.+1.6*noise(H,W,38,7));h+=np.where(c,fo*np.clip(d/40.,0,1),0);return h+np.where(c,0,-((X-150)**2/900.+(Y-236)**2/7000.)),c,d
_HT,CLOTH,_DW=_height();SU=np.array([.86,.51]);SC0=np.array([150.,236.]);_a=(X-SC0[0])*SU[0]+(Y-SC0[1])*SU[1];_b=-(X-SC0[0])*SU[1]+(Y-SC0[1])*SU[0]+1.6*np.sin(_a/14.)
def shade(h,pal,am,k,tex):
    gy,gx=np.gradient(_g(h,.6));n=1/np.sqrt(1+gx**2+gy**2);return R(am*.5+k*np.clip((gx*.48+gy*.60+.64)*n,0,1.4)+tex,pal)
def _patch():
    n=noise(H,W,2,5);n9=noise(H,W,14,6);SL=44.;in_=np.abs(_a)<SL;z=np.clip(1-np.abs(_a)/SL,0,1)**.3;h=_HT+np.where(CLOTH|~in_,0,1.5*np.exp(-(_b/3.4)**2)*z);im=np.zeros((H,W,3),np.uint8)
    dot=np.hypot((X+(Y//22%2)*11)%22-11,Y%22-11)<2.6;c=shade(h,'16283e 2a4866 487092 6e9cb6 98c2d0 c0dee2 e0f2f0 fafffc',.30,.62,.02*n+.03*(((X.astype(int)+Y.astype(int))%4)==0));c[dot]=(c[dot]*np.array([.42,.58,.86])).astype(np.uint8)
    s=shade(h,'3c1a12 5e2e1e 84452c a8623e c88254 e0a474 f2c69a fce4c4',.34,.64,.022*n+.04*n9);im[CLOTH]=c[CLOTH];sk=~CLOTH;im[sk]=s[sk];gy,gx=np.gradient(_g(_DW,2));q=np.clip(1+_DW/14.,0,1)*np.clip(-gx*.55-gy*.75+.12,0,1);k=sk&(_DW>-14);im[k]=(im[k]*(1-.62*q[k][:,None])).astype(np.uint8);im[np.abs(_DW)<1.]=(14,20,40);k=CLOTH&(np.abs(_DW-9)<.9)&((Y.astype(int)+X.astype(int))%6<4);im[k]=(70,110,160)
    w=2.5*z;k=sk&in_&(np.abs(_b)<w);im[k]=R(.62-.18*_b+.08*n,'8a4a3c c07c68 e6ac98 f8d4c6 fff0e8')[k];k=sk&in_&(_b>=w)&(_b<w+1.2);im[k]=(im[k]*.72).astype(np.uint8)
    for a in np.arange(-36,37,12):
        for sd in(-7,7):im[(np.hypot(_a-a,_b-sd)<1.3)&sk]=(222,168,140)
    return im
SKIN=_patch()
def _plaster():
    a=np.zeros((74,124,3),np.uint8);yy,xx=np.mgrid[0:74,0:124];d=np.maximum(np.abs(xx-62)-50,0)**2+np.maximum(np.abs(yy-37)-25,0)**2;m=d<110;n=noise(74,124,1.4,5);b=R(.66-.002*(xx-62)-.004*(yy-37)+.03*n,'7a5a4c b08c74 dcc0a4 f2e0ca fff8ec')
    a[m]=b[m];k=(np.abs(xx-62)<30)&(np.abs(yy-37)<22);a[k]=R(.80-.004*(yy-37)+.03*n+.05*((xx//3+yy//3)%2),'a0a8bc c6cede e6ecf4 ffffff')[k];a[(np.abs(np.abs(xx-62)-30)<1)&(np.abs(yy-37)<22)|(np.abs(np.abs(yy-37)-22)<1)&(np.abs(xx-62)<30)]=(170,160,160)
    for sx in(-1,1):
        for i in(38,45,52):
            for j in(-14,-5,5,14):a[(np.hypot(xx-62-sx*i,yy-37-j)<1.3)]=(160,120,100)
    a[m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0)]=INK;u=a.copy();u[m]=R(.55+.05*n,'8a94a8 b4bccc d8dee8 f4f6fa')[m];u[m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0)]=INK;return a,u,m
PLA,PLU,PLM=_plaster();ANG=math.degrees(math.atan2(SU[1],SU[0]))
def plaster(im,q,lift=0.):
    """q 1 = stuck down, 0 = peeled back over its left end; returns the free edge"""
    c=cos(pi*(1-q));w=124*c;a=PLA if c>0 else PLU;p0=SC0-SU*62;nv=np.array([-SU[1],SU[0]]);up=np.array([-.25,-1.])*(sin(pi*(1-q))*46+lift);src=np.float32([(0,0),(124,0),(0,74)]);o=p0-nv*37+[0,-lift];e=o+SU*w+up;dst=np.float32([o,e,o+nv*74]);A=cv2.getAffineTransform(src,dst)
    aa=cv2.warpAffine(a,A,(W,H),flags=0);mm=cv2.warpAffine(PLM.astype(np.uint8),A,(W,H),flags=0)>0;s=np.roll(np.roll(mm,5,0),4,1)&~mm;im[s]=(im[s]*.6).astype(np.uint8);im[mm]=aa[mm];return e+nv*37
def handat(im,n,tip,x,y,sc=1.,rot=0.,flip=False):
    a,m,_=REST['hand'][n]
    if flip:a,m=a[:,::-1],m[:,::-1];tip=(m.shape[1]-1-tip[0],tip[1])
    A=cv2.getRotationMatrix2D(tip,rot,sc);A[0,2]+=x-tip[0];A[1,2]+=y-tip[1];h,w=im.shape[:2];aa=cv2.warpAffine(a,A,(w,h),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(w,h),flags=0)>0;s=np.roll(np.roll(mm,9,0),8,1)&~mm;s[:9]=0;s[:,:8]=0;im[s]=(im[s]*.55).astype(np.uint8);im[mm]=aa[mm]
def skin(t,red=0.):
    im=SKIN.copy()
    if red>0:k=(~CLOTH)&(np.hypot(_a/62.,_b/30.)+.12*np.sin(_a/7.+t*2)<1)&(RIM<red);im[k]=(im[k]*.5+np.array([232,40,44])*.5).astype(np.uint8)
    return im
# ------------------------------------------------ him
def face(t,st='hot',bg='1a1030 2c1c4a 46306c 644a8e 8a6cae',sweat=1.):
    im=bgd(bg,5,(70,110,150)).astype(np.uint8);yy=0
    for i in range(7):x=24+i*42;k=(np.abs(X-x-9*np.sin(Y/60.+i))<13);im[k]=(im[k]*(1.10-.02*np.abs(X-x))[k][:,None]).clip(0,255).astype(np.uint8)
    if st=='hot' and (t*.45)%1>.93:st='hotb'
    a=MAN['im'][st];m=MAN['m'];b=30+int(round(1.6*sin(t*4.2)));n=H-b;q=np.zeros((H,W),bool);p=np.zeros((H,W,3),np.uint8);q[b:]=m[:n,40:340];p[b:]=a[:n,40:340];s=np.roll(np.roll(q,9,1),6,0)&~q;im[s]=(im[s]*.55).astype(np.uint8);im[dil(q)]=INK;im[q]=p[q]
    f=(p[...,0].astype(int)-p[...,2]>34)&q;r=np.exp(-(((X-150)/62)**2+((Y-b-150)/52)**2))*.55;k=f&(RIM<r);im[k]=(im[k]*.72+np.array([250,70,50])*.28).astype(np.uint8)
    g=np.random.default_rng(3)
    for i in range(int(16*sweat)):
        x0,y0,u=g.uniform(94,206),g.uniform(b+66,b+150),(t*g.uniform(.25,.5)+g.random())%1;x,y=int(x0),int(y0+34*max(0,u-.4)**1.5)
        if f[min(H-1,y),x]:cv2.circle(im,(x,y),3,(70,50,80),-1);cv2.circle(im,(x,y),2,(190,226,250),-1);im[y-1,x-1]=(255,255,255)
    return im
def calendar(v,q,x=14,y=26):
    """a day page flips up to ten"""
    n=int(lp(1,10,cl(q)));f=0 if q>=1 else (lp(1,10,cl(q))%1);v[y+4:y+74,x+4:x+72]=(v[y+4:y+74,x+4:x+72]*.5).astype(np.uint8);cv2.rectangle(v,(x-2,y-2),(x+70,y+72),INK,-1);cv2.rectangle(v,(x,y),(x+68,y+70),(250,246,232),-1);cv2.rectangle(v,(x,y),(x+68,y+20),(206,34,48),-1);txt(v,(x+35,y+10),'DAY',VT(32),(255,240,230),'mm');txt(v,(x+35,y+47),str(n),VT(48),(40,24,44),'mm')
    if 0<f<.5:h=int(48*(1-2*f));cv2.rectangle(v,(x,y+22),(x+68,y+22+h),(226,218,200),-1);cv2.line(v,(x,y+22+h),(x+68,y+22+h),INK,1)
# ------------------------------------------------ germs
def germ(im,x,y,a,s=1.):
    x,y=float(x),float(y);d=np.array([cos(a),sin(a)])*5*s;p,q=(int(round(x-d[0])),int(round(y-d[1]))),(int(round(x+d[0])),int(round(y+d[1])));r=max(2,int(round(6*s)))
    cv2.line(im,p,q,(8,36,20),r+3);cv2.line(im,p,q,(60,176,74),r);cv2.line(im,(p[0]-1,p[1]-1),(q[0]-1,q[1]-1),(170,240,110),max(1,r//3))
G=np.random.default_rng(5).random((200,6))
# ------------------------------------------------ the appendix
def appendix(t,burst,gone):
    A=SEC['app'];im=bgd('060c1c 0c1830 142848 1e3c62 2a527c',7,(150,280,170)).astype(np.uint8);a,m=A['on'] if gone<=0 else A['off'];im[dil(m)]=INK;im[m]=a[m];(tx,ty),(bx,by)=A['pts'];c=np.array([(tx+bx)/2,(ty+by)/2])
    if gone<=0:
        p=.5+.5*sin(t*9);ap=A['app'][1];k=ap&(RIM<.25+.35*p);im[k]=np.minimum(255,im[k]*.8+np.array([90,30,10])).astype(np.uint8)
        if burst>0:                                       # the tip gives way
            for i in range(9):an=i*.7;r=lp(4,26,min(1,burst*2));cv2.line(im,(int(tx+3+r*.5*cos(an)),int(ty+r*.5*sin(an))),(int(tx+3+r*cos(an)),int(ty+r*sin(an))),(255,226,140),2)
            cv2.circle(im,(int(tx+3),int(ty)),9,INK,-1);cv2.circle(im,(int(tx+3),int(ty)),7,(120,130,40),-1)
    else:
        q=gone;s=A['app'];y0=-int(330*q**1.6);x0=int(60*q)
        put(im,s[0],s[1],150+x0,260+y0,1,20*q)
        pass
    if burst>0:
        for i in range(26):
            g=G[i];an=-.5+g[0]*3.0;r=(26+110*g[1])*(1-math.exp(-burst*3));x=tx+3+r*cos(an);y=ty+r*sin(an)*.8+26*burst*g[2]
            if i>=8 and gone>.35+.3*g[3]:continue
            germ(im,x,y,g[4]*6+t*(1+g[5]),.9)
    return im,(tx+3,ty)
# ------------------------------------------------ the spill on the stairs
SH=940;TR,RI=28,24;SYA,SYB=236,480
def _tread(x):                                            # height of flight one (left to right), then flight two (right to left)
    return np.where(x<62,SYA,SYA+RI*np.clip(np.floor((x-62)/TR)+1,0,7))
def _treadB(x):return np.where(x>238,SYB-0,SYB+RI*np.clip(np.floor((238-x)/TR)+1,0,7))
def _stairs():
    y,x=np.mgrid[0:SH,0:W].astype(float);n=noise(SH,W,3,3);nb=noise(SH,W,20,5);k=np.clip((y-150)/480.,0,1)
    a=R(.60+.04*n+.05*nb+.30*np.exp(-(((x-210)/110)**2+((y-90)/120)**2))-.10*((y%46)<1.4),'5a2a24 8e4a34 c07848 e2a868 f6d49a fff0cc');b=R(.40+.05*n+.06*nb-.16*k-.10*(((y%30)<1.4)|(((x+15*(np.floor(y/30)%2))%60)<1.4)),'070a1e 0e1838 182a54 264072 3a5c92 5880b0');q=BB(SH,W)<np.clip((y-250)/150.,0,1);im=np.where(q[...,None],b,a)
    im[y>704]=R(.42+.04*n-.002*(y-704),'060818 0e1430 1a2448 2a3a66 42588a')[y>704]
    for f,x0,x1,pal in((_treadB,0,W,'10162e 1e2a4c 304470 48639a 6c8cc0 9cbade'),(_tread,0,W,'3a1c18 683426 9a5838 c8854e ecb878 ffe2ae')):
        s=f(x);A=f is _tread;d=y-s;run=(x-62)*RI/TR+SYA if A else (238-x)*RI/TR+SYB;m=(d>=0)&(y<np.maximum(run,(SYA if A else SYB))+44)&((x<62+7*TR+42) if A else (x>238-7*TR-60))&(y<706)
        im[dil(m)&~m]=INK;im[m]=R(.56-.006*d+.05*n,pal)[m];t=m&(d<7);im[t]=R(.88-.03*d+.04*n,pal)[t];e=m&(np.abs(d-7)<.8);im[e]=INK
        for i in range(7):
            xe=62+i*TR if A else 238-i*TR;c=m&(np.abs(x-xe)<1)&(d<RI+2);im[c]=INK
    im[(x>262)&(x<268)&(y>SYB-120)&(y<SYB)]=INK
    # lamp upstairs, a dead bulb below, pipes
    for lx,ly,on in((210,52,1),(92,560,0)):
        im[(np.abs(x-lx)<1.5)&(y<ly)&(y>(0 if on else SYB+RI*5+36))]=INK;s=(np.abs(x-lx)<8+(y-ly)*.8)&(y>=ly)&(y<ly+20)
        if on:im[dil(s)&~s]=INK;im[s]=R(.8-.01*(x-lx),'0c3440 1c6470 34989c 8cdccc')[s]
    for py in(744,):q=np.abs(y-py)<0
    return im
STAIR=_stairs()
_P=[(40,SYA),(62,SYA)]
for i in range(7):_P+=[(62+i*TR+2,SYA+RI*(i+1)),(62+(i+1)*TR+2,SYA+RI*(i+1))]
_P+=[(270,SYA+RI*7+2),(276,SYB-2),(238,SYB)]
for i in range(7):_P+=[(238-i*TR-2,SYB+RI*(i+1)),(238-(i+1)*TR-2,SYB+RI*(i+1))]
_P+=[(20,SYB+RI*7),(18,712)];_P=np.array(_P,float);_L=np.r_[0,np.cumsum(np.hypot(*np.diff(_P,axis=0).T))]
_u=np.arange(0,_L[-1],2.);WPTH=np.stack([np.interp(_u,_L,_P[:,i]) for i in(0,1)],1)
def bucket(im,x,y,q):
    """a mop bucket, q tipped over"""
    a=math.radians(lp(0,104,q));c,s=cos(a),sin(a);T=lambda p:[(int(round(x+u*c-v*s)),int(round(y+u*s+v*c))) for u,v in p];b=T([(-17,-44),(17,-44),(12,0),(-12,0)])
    cv2.fillPoly(im,[np.array(b)],(40,120,190));cv2.fillPoly(im,[np.array(T([(-17,-44),(-6,-44),(-5,0),(-12,0)]))],(120,196,236));cv2.fillPoly(im,[np.array(T([(8,-44),(17,-44),(12,0),(7,0)]))],(22,74,140));cv2.polylines(im,[np.array(b)],True,INK,3);cv2.ellipse(im,T([(0,-44)])[0],(17,6),math.degrees(a),0,360,(16,40,90),-1);cv2.ellipse(im,T([(0,-44)])[0],(17,6),math.degrees(a),0,360,(190,226,250),2);cv2.ellipse(im,T([(0,-44)])[0],(16,20),math.degrees(a),180,360,(210,216,228),2)
def stairs(t,run=0.,pool=0.,tip=1.,frame=0.,dirty=0.):
    im=STAIR.copy()
    if frame>0:                                           # the proud picture of a perfect scar
        s=cv2.resize(SKIN[150:322,62:238],(88,86),interpolation=0);x0,y0=88,96;cv2.rectangle(im,(x0-3,y0+2),(x0+100,y0+100),(90,44,30),-1);cv2.rectangle(im,(x0-8,y0-8),(x0+95,y0+93),INK,-1);cv2.rectangle(im,(x0-6,y0-6),(x0+93,y0+91),(236,186,84),-1);cv2.rectangle(im,(x0-2,y0-2),(x0+89,y0+87),INK,-1);im[y0:y0+86,x0:x0+88]=s;cv2.line(im,(x0+44,y0-8),(x0+44,y0-20),INK,2)
    if pool>0:
        a=8+104*pool;cx=88;k=(((_X2-cx)/a)**2+((_Y2-724)/(4+13*pool))**2)<1;v=.46+.16*np.sin(_X2*.12+t*4)+.12*np.sin(_Y2*.8-t*5+_X2*.05);im[dil(k)&~k]=(6,10,30);im[k]=R(v,'08264a 104a80 1e7cb8 4cb4e0 a8e8fa' if dirty<=0 else '2a2408 54480e 86761e b8a83a e4dc7a')[k]
        for i in range(3):
            q=(t*.8+i/3)%1;r=int(a*.8*q)
            if r>3:cv2.ellipse(im,(int(lp(22,cx,min(1,pool*1.2))),724),(r,max(1,int(r*.13))),0,0,360,(190,236,250),1)
    n=int(run*len(WPTH));n0=0
    if n>2:
        p=WPTH[:n]
        ii=np.arange(n);rr=3.4+1.5*np.sin(ii*.21-t*9)+1.1*np.sin(ii*.083-t*5.2);rr*=np.clip((n-ii)/14.,.55,1) if run<1 else 1
        for g_,c,o in((1.8,(8,30,72),0),(0,(30,118,190),0),(-1.6,(92,190,236),-1)):
            for i in range(0,n,2):
                q=rr[i]+g_
                if q>.6:cv2.circle(im,(int(p[i,0]),int(p[i,1]-1+o)),int(round(q)),c,-1)
        for i in range(0,n,11):
            j=(i+int(t*170))%n;x,y=WPTH[j];cv2.line(im,(int(x)-2,int(y-3)),(int(x)+1,int(y-3)),(236,252,255),1)
        for i in range(0,n,30):                            # splash where it lands on each step
            g=G[i%200];u=(t*3.2+g[0])%1;x,y=p[i];cv2.circle(im,(int(x+(g[1]-.5)*18*u),int(y-6-22*u*(1-u))),1,(170,228,250),-1)
        x,y=WPTH[n-1]
        if run<1:
            for i in range(8):g=G[i+40];u=(t*3+g[0])%1;cv2.circle(im,(int(x+(g[1]-.4)*22*u),int(y-4-16*u*(1-u)*2)),2,(150,222,248),-1)
    if tip>=0:bucket(im,34,SYA+1,tip)
    if dirty>0:
        for i in range(9):g=G[i+60];germ(im,60+70*g[0]+4*sin(t+i),724+(g[1]-.5)*14,g[2]*6+t*.6,.8)
    return im
_Y2,_X2=np.mgrid[0:SH,0:W].astype(float)
# ------------------------------------------------ the lowest pocket
def pc(sc,z,y):h,w=sc['im'].shape[:2];return w/2-(z-sc['cz'])*sc['S'],h/2-(y-sc['cy'])*sc['S']
def pick(p,kind='close'):L=SEC[kind];return L[int(round(cl(p/(1.15 if kind=='close' else 1.))*(len(L)-1)))]
_YX={k:np.mgrid[0:SEC[k][0]['im'].shape[0],0:SEC[k][0]['im'].shape[1]].astype(float) for k in('close','wide')};_NS={k:(noise(*v.shape[1:],2,4),noise(*v.shape[1:],9,6)) for k,v in _YX.items()}
def pocket(sc,p,kind,t=0.,fix=False):
    """distance field of the pocket in mm (negative inside), angle, centre"""
    a=max(.004,.0205*p);b=max(.005,.0245*min(1,p*1.05));z0,y0=(-.0185-a,.0205+b) if not fix else (-.039,.045);cx,cy=pc(sc,z0,y0);yy,xx=_YX[kind];S=sc['S'];dx,dy=(xx-cx)/S,(yy-cy)/S;an=np.arctan2(dy/b,dx/a);r=np.hypot(dx/a,dy/b);w=1+.05*np.sin(an*3+.8)+.035*np.sin(an*5+2)+.012*np.sin(an*7+t*2.2);return (r/w-1)*min(a,b)*1000*1.05,an,(cx,cy)
def inside(t,p=.0,wall=0.,pus=1.,kind='close',level=None,germs=8,glow=0.,drain=None,twitch=0.,drops=None,abx=0.):
    """level: loose dirty fluid lying in the hollow; wall 0..1 sweeps round; pus 0..1"""
    sc=pick(p,kind);im=sc['im'].copy();yy,xx=_YX[kind];n1,n9=_NS[kind];B_=BB(*yy.shape);S=sc['S'];M=S/1000.
    if twitch:                                            # the squeezed rectum jumps
        k=sc['rec'];w=np.exp(-((yy-pc(sc,0,.04)[1])/(26*M))**2);g=(xx-twitch*2.2*M*w*np.sin(yy*.09-t*26)*(xx>pc(sc,-.03,0)[0])).astype(np.float32);im=cv2.remap(im,g,yy.astype(np.float32),0,borderMode=cv2.BORDER_REPLICATE)
    free=~(sc['rec']|sc['blad'])
    if level is not None and level>0:
        ly=pc(sc,0,.0205+level)[1]+1.5*np.sin(xx*.09+t*3.5);k=sc['cav']&free&(yy>ly)&(xx>pc(sc,-.012,0)[0]);im[k]=R(.42+.14*np.sin(xx*.07+t*2+n9)+.08*n1+.2*(yy-ly<3),'2a2006 54420e 86701c b89c34 e4d06a fff2b0')[k]
        for i in range(int(3+germs*min(1,level*50))):
            g=G[i+90];x,y=pc(sc,-.022-.022*g[0],.0225+level*.85*g[1]);x+=2*sin(t*2+i);im_ok=sc['cav'][int(cl(y,0,639)),int(x)] and free[int(cl(y,0,639)),int(x)] and y>pc(sc,0,.0205+level)[1]
            if im_ok:germ(im,x,y,g[2]*6+t*.8,.35*M if kind=='close' else .5)
    if wall>0 or (p>.12 and level is None):
        d,an,(cx,cy)=pocket(sc,p,kind,t,drain is not None);tk=4.6
        if glow>0:k=(d>0)&(d<16)&(B_<glow*.55*np.clip(1-d/16.,0,1));im[k]=np.minimum(255,im[k]*.6+np.array([255,96,40])*.5).astype(np.uint8)
        u=((an+pi/2)%(2*pi))/(2*pi);on=u<wall if wall<1 else np.ones_like(u,bool);seg=np.floor(u*22);lay=np.floor(np.clip(d,0,tk)/(tk/3));jn=np.abs((u*22+.5*(lay%2))%1-.5)>.5-.55/M/3.2
        k=on&(d>=0)&(d<tk);im[k&(d>=0)]=R(.70-.10*d+.10*np.sin(d*4.2+n9)+.05*n1-.16*(np.abs(d%(tk/3))<.22)-.20*jn+.10*((yy<cy)*.6-.3),'5a1c26 8c3a40 bc6a60 e09c84 f6cdb0 fff0da')[k];e=on&(np.abs(d-tk)<.55/M+.15);im[e]=INK
        k=d<0;im[k]=(R(.42+.14*np.sin(xx*.05+t*1.6+n9)+.10*np.sin(yy*.06-t)+.07*n1,'2a2006 54420e 86701c b89c34 d8c05c') if drain is None else R(.42+.05*n1+.06*np.sin(an*7+d*1.6),'3a0a14 6a1822 a03434 d06050'))[k];k=d<-1.1
        ly=cy+(.0245*S)*lp(1.15,-1.25,pus);k&=yy>ly+1.2*np.sin(xx*.1+t*3);im[k]=R(.66+.10*np.sin(xx*.045*3.5/M+n9*1.6+t*.9)+.10*np.sin(yy*.06*3.5/M-t*.6+n9*2)+.05*n1+.02*d,'9a7a26 c8ac46 e6d274 f6eaa6 fffbd8')[k]
        for i in range(int(germs)):
            g=G[i+20];q=g[0]*6.28+t*.25*(g[1]-.5);r=.72*math.sqrt(g[2]);x,y=cx+r*.0205*p*S*cos(q),cy+r*.0245*p*S*sin(q)
            if y>ly+6 or drain is None:germ(im,x,y,g[3]*6+t*.7,(.36 if kind=='close' else .55)*M/ (1 if kind=='close' else 1))
    if drops is not None:                                 # a few drops with germs find their way down between the loops
        for i in range(7):
            q=drops*1.5-i*.085
            if 0<q<1:
                P_=DRP;j=q**1.25*(len(P_)-1);x,y=pc(sc,*P_[int(j)]);x+=3*sin(i*2.1)
                for r_,c_ in((5.4,INK),(4.2,(150,124,34)),(2.4,(226,204,104))):cv2.ellipse(im,(int(x),int(y)),(max(1,int(r_*.8)),int(r_*1.2)),0,0,360,c_,-1)
                im[int(y)-2,int(x)-1]=(255,250,200);germ(im,x,y,i+t,.42)
    if abx>0:                                             # tablets of blue thrown at the wall
        d,an,(cx,cy)=pocket(sc,p,kind,t)
        for i in range(26):
            g=G[i+110];u=(t*.95+g[0])%1;a=-pi*.98+pi*1.0*g[1];R0=.0245*S*1.35+6;r=lp(170,R0,min(1,u/.55)) if u<.55 else lp(R0,R0+46*g[2]+16,(u-.55)/.45);a2=a+(u>.55)*(u-.55)*(g[3]-.5)*1.6;x,y=cx+r*cos(a2)*.9,cy+r*sin(a2)
            if BB(8,8)[i%8,int(t*30)%8]<(1.4-u*1.0):cv2.circle(im,(int(x),int(y)),5,INK,-1);cv2.circle(im,(int(x),int(y)),4,(60,150,240),-1);cv2.circle(im,(int(x)-1,int(y)-1),1,(220,244,255),-1)
            if .53<u<.60:cv2.circle(im,(int(cx+(R0-3)*.9*cos(a)),int(cy+(R0-3)*sin(a))),7,(255,240,170),1)
    if drain is not None:                                 # comes in past the side of the rectum, nearer to us, not through it
        q,fl=drain;P_=np.array([pc(sc,z,y) for z,y in DRN]);n=max(2,int(q*len(P_)));p_=np.round(P_[:n]).astype(np.int32)
        for w,c_ in((15,INK),(12,(120,150,176)),(9,(214,232,240))):cv2.polylines(im,[p_],False,c_,w)
        if fl>0:
            cv2.polylines(im,[p_],False,(232,212,120),6)
            for i in range(26):
                j=int((1-((i/26+t*.9)%1))*(n-1));x,y=P_[j];cv2.circle(im,(int(x),int(y)),2,(255,250,214) if i%3 else (120,190,80),-1)
        cv2.polylines(im,[p_-[1,3]],False,(255,255,255),1)
    return im,sc
def _sp(P,n=140):
    P=np.array(P,float);L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];u=np.linspace(0,L[-1],n);return np.stack([_g(np.interp(u,L,P[:,i]),4,mode='nearest') for i in(0,1)],1)
DRP=_sp([(.052,.215),(.040,.196),(.028,.172),(.012,.150),(.004,.126),(-.010,.108),(-.022,.088),(-.030,.062),(-.032,.026)])
DRN=np.concatenate([_sp([(-.082,.010),(-.070,.022),(-.056,.034),(-.044,.042)],90),np.array([(-.039+.0075*cos(a),.044+.0075*sin(a)) for a in np.linspace(3.4,8.4,40)])])
# ------------------------------------------------ scanner pictures
CP=hx('04060c 101622 1e2836 303e50 48586c 64768a 8496a8 a8b8c6 cedae2 f4fafc')
def ctshow(g,t):h,w=g.shape;return R(g/255.*(1+.03*sin(t*9)),CP,.9)
def ctside(t,p,hl,kind='wide'):
    sc=pick(p,kind);g=sc['ct'].astype(float);d,an,c=pocket(sc,p,kind);g[d<4.2]=236*hl+90*(1-hl);g[d<0]=78+8*_NS[kind][0][d<0]
    im=ctshow(g,t);k=(np.abs(d-5.5)<.8)&(np.sin(an*16+t*4)>-.2)&(hl>.5);im[k]=(255,190,70);k=(d<-.5)&(BB(*g.shape)<.8*hl);im[k]=(240,206,96);return im,c
def ctaxial(t,q,empt=0.):
    """slice from below as scanners show it; the thin drain slips in from behind through the buttock muscle, beside the bone"""
    A=SEC['ax'];g=A['ct'].astype(float);h,w=g.shape;yy,xx=np.mgrid[0:h,0:w];f=lambda x,z:(w/2+x*A['S'],h/2-z*A['S']);cx,cy=f(-.004,-.036);s=lp(1,.42,empt);a=np.arctan2(yy-cy,xx-cx);r=np.hypot((xx-cx)/(29*s),(yy-cy)/(22*s))/(1+.06*np.sin(a*3+1)+.03*np.sin(a*5));g[r<1.22]=236;g[r<1]=80;im=ctshow(g,t);k=(r<.97)&(BB(h,w)<.8);im[k]=(240,206,96)
    P0,P1=np.array(f(.118,-.128)),np.array(f(.006,-.040));e=P0+(P1-P0)*cl(q)
    for i in range(0,20,2):cv2.line(im,tuple(int(v) for v in P0+(P1-P0)*i/20),tuple(int(v) for v in P0+(P1-P0)*(i+1)/20),(90,220,240),1)
    P0=P0+(P0-P1)*.5
    for wd,c in((7,INK),(4,(250,254,255)),(1,(110,220,250))):cv2.line(im,tuple(int(v) for v in P0),tuple(int(v) for v in e),c,wd)
    return im,(cx,cy),e
