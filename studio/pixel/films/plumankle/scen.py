from kit import *
import art
D_='/home/claude/px/vid/plumankle/';LD=lambda n:pickle.load(open(D_+'a/'+n+'.pkl','rb'))
DM=np.tile(B8+.5,(66,38))[:H,:W];S_=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
N1=noise(H,W,2.0,21);N2=noise(H,W,7,22);N3=noise(H,W,20,23);NV=noise(H,W,1.2,5,8);NH=noise(H,W,1.,6,14)
def glow(im,x,y,r,c,a,mask=None):
    h,w=im.shape[:2];x0,x1,y0,y1=int(max(0,x-r)),int(min(w,x+r+1)),int(max(0,y-r)),int(min(h,y+r+1))
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/r;k=np.clip(1-d,0,1)*a>B8[yy%8,xx%8]*.9+.45
    if mask is not None:k&=mask[y0:y1,x0:x1]
    s=im[y0:y1,x0:x1];s[k]=np.clip(s[k]*.45+np.array(c)*.6,0,255).astype(np.uint8)
def paste(im,d,x,y,al=1.,m=None):
    m=d['m'] if m is None else m;h,w=m.shape;x,y=int(round(x)),int(round(y));a,b,c,e=max(0,x),max(0,y),min(im.shape[1],x+w),min(im.shape[0],y+h)
    if c<=a or e<=b:return
    m=m[b-y:e-y,a-x:c-x]
    if al<1:m=m&(DM[b:e,a:c]<al)
    im[b:e,a:c][m]=d['im'][b-y:e-y,a-x:c-x][m]
def shadow(im,cx,cy,rx,ry,a=.5):
    k=(np.hypot((X_-cx)/rx,(Y_-cy)/ry)<1)&(DM<a+.2);im[k]=(im[k]*.5).astype(np.uint8)
# ------------------------------------------------- exam room, seen at couch level
CY_=431
def room():
    v=.60+.06*N3+.02*N1-.20*S_(X_,150,320)+.18*np.exp(-((X_-60)**2+(Y_-110)**2)/16000);im=ramp(np.clip(v,0,.99),hx('1c4a44 2e6a5c 4a8c76 72ae92 9eccae c6e4c6 e8f6dc'),.9)
    # window with blinds, left ; anatomy poster frame, right
    im[36:214,-0:92]=(30,52,50);im[40:210,0:88]=ramp(np.clip(1-(Y_[40:210,0:88]-40)/190,0,.99),hx('f8c878 fbe0a0 fff2c8 fffdf0'),.8)
    for y in range(40,210,13):im[y:y+4,0:88]=(214,232,214);im[y+4:y+5,0:88]=(110,150,136)
    im[210:219,0:98]=(232,244,230);im[219:221,0:98]=(30,52,50)
    im[330:336]=(40,72,68);im[336:340]=(190,222,204);k=(Y_>=340)&(Y_<CY_);im[k]=ramp(np.clip(.48+.05*N1+.06*N3,0,.99),hx('16403c 24584e 387464 589078 80ac90'),.9)[k]
    # couch: crinkled paper roll
    k=Y_>=CY_;f=.70+.13*np.sin(X_*.11+3.4*N2+Y_*.06)+.10*N1+.10*noise(H,W,5,31,3)-.0030*(Y_-CY_);im[k]=ramp(np.clip(f,0,.99),hx('6a7c98 94a6bc bccad6 dce6ea f2f6f4 ffffff'),.9)[k];im[CY_:CY_+2]=(255,255,255);im[CY_-2:CY_]=(28,44,52)
    k=Y_>488;im[k]=ramp(np.clip(.6-.012*(Y_-488)+.05*N1,0,.99),hx('0e2a34 1a4450 2a6470 44868e'),.8)[k];im[487:489]=(20,30,44)
    return im
def clock(im,x,y,h,R=33):
    cv2.circle(im,(x+3,y+5),R+3,(40,92,82),-1);cv2.circle(im,(x,y),R+3,(26,30,40),-1);cv2.circle(im,(x,y),R+1,(226,150,60),-1);cv2.circle(im,(x,y),R-3,(26,30,40),-1);cv2.circle(im,(x,y),R-4,(250,246,230),-1)
    for i in range(12):a=i*math.pi/6;r0=R-(11 if i%3==0 else 8);cv2.line(im,(int(x+r0*math.sin(a)),int(y-r0*math.cos(a))),(int(x+(R-6)*math.sin(a)),int(y-(R-6)*math.cos(a))),(60,50,60),2 if i%3==0 else 1)
    for a,L,w,c in((h/12*2*math.pi,R*.44,4,(30,26,40)),(h*2*math.pi,R*.68,2,(30,26,40))):cv2.line(im,(x,y),(int(round(x+L*math.sin(a))),int(round(y-L*math.cos(a)))),c,w)
    cv2.circle(im,(x,y),3,(206,40,48),-1)
# ------------------------------------------------- football pitch at dusk
GY=430
def pitch():
    v=np.clip(1-Y_/320+.05*N3*.5,0,.99);im=ramp(v,hx('ffc05c ff9450 f06a58 c24c72 80407e 44387c 24306a 141f4a'),.9)
    r=np.random.default_rng(6)
    for y,l,c in((150,120,(255,150,104)),(186,170,(255,184,120)),(118,100,(214,96,116))):x0=r.integers(-20,170);b=(np.abs(Y_-y-3*np.sin(X_*.05+y))<4*np.clip(1-np.abs(X_-x0-l/2)/(l/2),0,1)**.6)&(DM<.8);im[b]=c
    for i in range(26):x,y=r.integers(0,W),r.integers(0,90);im[y,x]=(236,226,255)
    # stands with crowd and tree line
    k=(Y_>262+6*np.sin(X_*.02))&(Y_<330);im[k]=(30,26,58);
    for y in range(270,326,6):
        for x in range(2,W,5):
            if r.random()<.72:im[y:y+3,x:x+3]=[(210,150,70),(196,84,74),(92,92,150),(222,210,190),(64,60,110)][r.integers(5)] if r.random()<.6 else (48,42,84)
    im[258:264]=(20,16,40);im[256:258]=(120,86,140)
    for px in(34,262):     # floodlights
        im[60:330,px-2:px+3]=(24,24,50);im[60:330,px-2]=(120,104,150);im[44:78,px-20:px+21]=(20,20,44)
        for a in range(4):
            for b in range(3):im[47+b*10:54+b*10,px-17+a*9:px-10+a*9]=(255,250,214)
        glow(im,px,60,58,(255,244,196),1.25)
    im[326:346]=ramp(np.clip(.5+.05*NV[326:346],0,.99),hx('1c2c5a 28509a e8ecf4'),.4);
    for x in range(-10,W,60):im[329:343,max(0,x+8):max(0,x+44)]=(236,196,70) if (x//60)%2 else (232,236,244)
    im[345:347]=(14,26,30)
    k=Y_>=347;u=np.maximum(Y_-326,1);z=5200/u;st=(np.floor((X_-150)/u*1.1+40)%2);v=.44+.13*st+.13*N1*S_(Y_,340,460)+.05*N2+.12*S_(Y_,347,520);im[k]=ramp(np.clip(v,0,.99),hx('0c3a2c 14563a 20784a 38985a 60b868 98d47a'),.9)[k]
    k=np.abs((Y_-398)-.10*(X_-150))<2.6;im[k&(DM<.9)]=(236,246,232)
    for i in range(700):
        x,y=r.integers(0,W),r.integers(352,518);h=int(1+5*(y-347)/170);c=[(118,204,108),(20,86,54),(66,160,86)][r.integers(3)];im[max(0,y-h):y,x]=c
    return im
def turf():
    """ground level, blades up close"""
    v=np.clip(1-Y_/470+.04*N3,0,.99);im=ramp(v,hx('ffb45c fa8450 d85a62 98487c 583c80 2c3070 182450'),.9);r=np.random.default_rng(12)
    for x,y,R,c in((40,70,38,(255,240,190)),(256,96,34,(255,240,190)),(120,220,17,(255,150,110)),(210,250,14,(250,196,120)),(24,250,14,(236,120,120)),(282,236,16,(255,170,120)),(76,280,12,(255,210,140))):k=np.hypot(X_-x,Y_-y)<R;kk=k&(DM<.55);im[kk]=np.clip(im[kk]*.5+np.array(c)*.55,0,255).astype(np.uint8);k=np.abs(np.hypot(X_-x,Y_-y)-R)<1;im[k&(DM<.6)]=c
    k=Y_>330+5*N2;im[k]=ramp(np.clip(.30+.12*N1+.002*(Y_-330),0,.99),hx('0c3a2c 14563a 20784a 38985a 60b868'),.9)[k];return im
def blades(n,y0,y1,h0,h1,seed,pal,lean=0.):
    im=np.zeros((H,W,3),np.uint8);r=np.random.default_rng(seed);L=[]
    for i in range(n):L.append((r.uniform(-6,W+6),r.uniform(y0,y1),r.uniform(h0,h1),r.uniform(-.45,.45),r.integers(len(pal))))
    for x,y,h,b,c in sorted(L,key=lambda q:q[1]):
        p=bez([(x,y),(x+b*h*.3,y-h*.55),(x+b*h,y-h)],8);w=2.2;P=np.concatenate([p+np.c_[w*(1-np.linspace(0,1,8)),np.zeros(8)],(p-np.c_[w*(1-np.linspace(0,1,8)),np.zeros(8)])[::-1]]).astype(np.int32);cv2.fillPoly(im,[P],tuple(int(q*.45) for q in pal[c]));cv2.polylines(im,[p.astype(np.int32)],False,pal[c],1)
    return dict(im=im,m=im.any(-1))
# ------------------------------------------------- inside: ink background
def ink(glo=(150,280,170)):
    im=bgd('030b12 07161f 0d2530 163a46 23535c',4,glo);r=np.random.default_rng(3)
    for i in range(120):x,y=r.integers(0,W),r.integers(0,H);im[y,x]=(60,120,126)
    return im
def glass(im,sm,nz,b=None,pu=None,t=0.,tint=(92,206,196),dim=1.):
    k=sm&(DM<.62);im[k]=np.clip(im[k]*.70+np.array([10,40,46]),0,255).astype(np.uint8)
    if b is not None:im[b['m']]=(b['im'][b['m']]*dim).astype(np.uint8)
    if pu is not None:
        q=pu.astype(float)/(255. if pu.dtype==np.uint8 else 1);w=q*(.92+.22*np.sin(X_*.12+t*2+3*N2)+.10*N1);k=sm&(w>.30)&(DM<np.clip(w*.95,0,.80));im[k]=np.clip(im[k]*.40+np.array([118,34,150])*.72,0,255).astype(np.uint8);k=sm&(np.abs(w-.34)<.035)&(DM<.7);im[k]=(196,92,204)
    f=np.clip(1-nz.astype(float),0,1)**1.3;lv=np.round((f*1.25+(DM-.5)*.25)*5)/5;k=sm&(lv>.2);im[k]=np.clip(im[k]*(1-.6*lv[k][:,None])+np.array(tint)*lv[k][:,None]*.95,0,255).astype(np.uint8);e=(cv2.dilate(sm.astype(np.uint8),np.ones((3,3)))>0)&~sm;im[e]=(170,250,232);return im
# ------------------------------------------------- corridor for the four steps (wide strip, loops)
CWD=480;FLY=446
def corridor():
    Y,X=np.mgrid[0:H,0:CWD].astype(float);r=np.random.default_rng(9);n1=np.tile(N1,(1,2))[:,:CWD];n3=np.tile(N3[:,:240],(1,2));dm=np.tile(B8+.5,(65,60))
    def rp(v,p,d=.9):return p_(v,p,d,dm)
    def p_(v,p,d,dm):p=hx(p);return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+(dm-.5)*d),0,len(p)-1).astype(int)].astype(np.uint8)
    im=rp(.62+.03*n1+.10*np.sin(X*2*np.pi/240+1)-.14*S_(Y,0,330)*0,'8a4a2e b86a3c dc9050 f2b468 fad08c ffe6b4')
    for k0 in(0,240):        # tall windows with evening light, plants, bars
        x0=k0+22;im[46:300,x0:x0+96]=(70,44,40);im[50:296,x0+4:x0+92]=rp(1-(Y[50:296,x0+4:x0+92]-50)/280+0*X[50:296,x0+4:x0+92],'fff0c0 ffe0a0 bfe4e4 86c8e0 58a8d4')[:0].copy() if 0 else p_(1-(Y[50:296,x0+4:x0+92]-50)/280,'fff0c0 ffe0a0 bfe4e4 86c8e0 58a8d4',.9,dm[50:296,x0+4:x0+92]);im[50:296,x0+46:x0+50]=(255,248,226);im[168:172,x0+4:x0+92]=(255,248,226)
        for i in range(5):h=int(r.integers(30,90));x=x0+6+i*17;im[296-h:296,x:min(x+15,x0+92)]=(112,150,176) if i%2 else (136,172,190)
        im[50:296,x0+46:x0+50]=(255,248,226);im[296:304,x0-6:x0+102]=(255,246,222);im[304:306,x0-6:x0+102]=(110,66,48)
        x=k0+150
        for y in range(70,330,20):im[y:y+6,x:x+72]=(196,122,66);im[y:y+2,x:x+72]=(246,190,120);im[y+6:y+7,x:x+72]=(96,50,36)
        for q in(x-4,x+70):im[60:FLY-30,q:q+7]=(168,96,54);im[60:FLY-30,q:q+2]=(236,172,104);im[60:FLY-30,q+7]=(80,42,32)
    im[330:334]=(255,240,206);im[334:FLY-30]=rp(.5+.05*n1,'5c2c2a 7c3e34 9c5440 bc7050')[334:FLY-30];im[FLY-32:FLY-26]=(250,232,196);im[FLY-26:FLY-24]=(70,34,34)
    k=Y>=FLY-24;z=np.maximum(Y-(FLY-60),1);im[k]=rp(.52+.10*np.sin(X*2*np.pi/240-1)+.05*n1+.12*S_(Y,FLY,H),'5a4a5e 7c6c7c a4949a c8b8b2 e4d6c6 f8eedc')[k]
    for y in(FLY-10,FLY+12,FLY+44):im[y:y+1]=(120,102,112)
    for x in range(0,CWD,48):cv2.line(im,(x,FLY-24),(x-30,H),(120,102,112),1);cv2.line(im,(x+CWD,FLY-24),(x+CWD-30,H),(120,102,112),1)
    return im
# ------------------------------------------------- props
def form():
    w,h=172,206;a=np.zeros((h,w,3),np.uint8);k=np.tile(B8,(27,23))[:h,:w];a[:]=(246,240,222);a[k>.36]=(236,228,206);a[0]=a[-1]=(30,20,30);a[:,0]=a[:,-1]=(30,20,30);a[1:30,1:-1]=(34,96,104);txt(a,(w//2,16),'X-RAY REQUEST',VT(32),(240,250,240),'mm')
    for i,y in enumerate(range(48,120,14)):a[y:y+3,14:14+[70,58,74,46,66,52][i]]=(150,142,140)
    a[42:128,96:158]=(18,24,34);x=np.array([(120,46),(119,84),(114,96),(118,104),(132,104),(134,96),(130,84),(131,46)],np.int32);cv2.fillPoly(a,[x],(196,212,222));cv2.polylines(a,[np.array([(140,46),(140,92),(143,102),(138,106)],np.int32)],False,(196,212,222),5);cv2.ellipse(a,(124,114),(20,8),0,0,360,(216,228,234),-1);cv2.ellipse(a,(108,116),(9,5),0,0,360,(196,212,222),-1)
    a[140:142,14:158]=(150,142,140);a[156:158,14:120]=(150,142,140);a[176:190,14:28]=(255,255,255);cv2.rectangle(a,(14,176),(28,190),(40,30,40),1);a[182:184,36:110]=(150,142,140);return a
def drawer(im,openk,frm=None,fy=0):
    """cabinet with one drawer pulled out towards us; form drops behind its front"""
    im[:]=ramp(np.clip(.50+.05*N3+.02*N1-.10*S_(X_,140,320),0,.99),hx('123038 1c464c 2c6264 46827e 6ea69a'),.9)
    im[0:26]=ramp(np.clip(.6+.05*N1[0:26],0,.99),hx('5a7c78 8cb0a4 c0dccc'),.8);im[26:28]=(10,26,32)
    for y in(300,):im[y-2:y]=(10,26,32);im[y]=(120,180,166)
    o=int(30*openk);x0,x1=34,266;top=300-0
    if openk>.02:im[top:top+44,x0+6:x1-6]=(10,14,20);im[top:top+4,x0+6:x1-6]=(4,6,10)
    if frm is not None:
        h,w=frm.shape[:2];x=150-w//2;y=int(fy);yb=top+30;hh=min(h,yb-y)
        if hh>0:
            s=max(0,-y);sh=slice(max(0,y)+6,max(0,y+hh));im[sh,x+7:x+w+7]=(im[sh,x+7:x+w+7]*.55).astype(np.uint8);im[y+s:y+hh,x:x+w]=frm[s:hh]
    y=top+4+o;im[y:y+138,x0-3-o//6:x1+3+o//6]=(8,18,24);q=slice(y+2,y+136),slice(x0-o//6,x1+o//6);v=.60-.0022*(Y_[q]-y)+.05*N1[q]+.05*(X_[q]<x0+8);im[q]=ramp(np.clip(v,0,.99),hx('1c5058 2a7074 429690 6abcac a6dcc8'),.8);im[y+2:y+5,x0-o//6:x1+o//6]=(206,242,226)
    im[y+52:y+72,112:188]=(16,34,40);im[y+54:y+66,114:186]=(214,226,230);im[y+54:y+57,114:186]=(255,255,255);im[y+66:y+68,114:186]=(110,130,140);im[y+20:y+40,104:196]=(246,240,222);cv2.rectangle(im,(104,y+20),(196,y+40),(20,34,40),1)
    im[y+136:y+146,x0:x1]=(im[y+136:y+146,x0:x1]*.5).astype(np.uint8);return y
def stamp(v,cx,cy,s,k,col=(206,34,48)):
    """rotated rubber stamp"""
    if k<=0:return
    a=np.zeros((60,230,3),np.uint8);txt(a,(115,30),s,VT(48),(255,255,255),'mm');cv2.rectangle(a,(6,5),(223,54),(255,255,255),3);z=1+.9*(1-k);A=cv2.getRotationMatrix2D((115,30),10,z);A[0,2]+=cx-115;A[1,2]+=cy-30;m=cv2.warpAffine(a,A,(v.shape[1],v.shape[0]),flags=0)[...,0]>128
    n=np.tile(B8+.5,(66,40))[:v.shape[0],:v.shape[1]];v[m&(n<.93)]=col
def plum(R=46):
    n=2*R+30;Y,X=np.mgrid[0:n,0:n]-n/2.;Y=Y-6;d=np.hypot(X/1.0,Y/1.04)/R;g=np.exp(-((X+R*.30*np.sqrt(np.clip(1-(Y/R)**2,0,1)))/2.6)**2);z=np.sqrt(np.clip(1-d*d,0,1));N=np.stack([X/R,-Y/R,z],-1);L=np.array([-.48,.60,.64]);df=np.clip(N@L,0,1);nn=noise(n,n,3,4)*.05+noise(n,n,9,5)*.08;v=.10+.55*df+.10*(1-z)**2-.20*g*(z>.1)+nn;im=ramp(np.clip(v,0,.99),hx('16061e 2c0c3e 48164e 6a2064 8a3480 a8549a c484b8 e0b8d8'),.9) if n<=300 else None;m=d<1;e=(d>=1)&(d<1+2/R);im[e]=(20,4,20);sp=np.hypot(X+R*.38,Y+R*.42)<R*.13;im[sp&m]=(250,232,246)
    m=m|e;c=bez([(n/2,n/2-R+8),(n/2+2,n/2-R-4),(n/2+10,n/2-R-14)],8).astype(np.int32);cv2.polylines(im,[c],False,(40,20,14),5);cv2.polylines(im,[c],False,(134,88,46),2);mm=m.astype(np.uint8);cv2.polylines(mm,[c],False,1,5);l=bez([(n/2+8,n/2-R-10),(n/2+26,n/2-R-22),(n/2+42,n/2-R-6)],10);l2=bez([(n/2+42,n/2-R-6),(n/2+24,n/2-R-2),(n/2+8,n/2-R-10)],10);P=np.concatenate([l,l2]).astype(np.int32);cv2.fillPoly(im,[P],(66,140,66));cv2.polylines(im,[P],True,(16,44,28),1);cv2.polylines(im,[np.array([l[0],l[-1]]).astype(np.int32)],False,(140,204,110),1);cv2.fillPoly(mm,[P],1);cv2.polylines(mm,[P],True,1,1);return dict(im=im,m=mm>0)
XP=hx('04060a 0a1018 131c28 1f2c3a 2e3e4e 415365 57697c 6f8194 899aab a5b4c2 c0ccd7 d8e1e8 ecf2f5')
def xfilm(b,nz,sm,w=150,h=200):
    """plate made from our own bone picture: adult ankle, no fracture"""
    g=(b['im'].astype(float)@np.array([.3,.59,.11]))/255;x0,y0=75,190;s=lambda a:cv2.resize(a[y0:y0+260,x0:x0+195].astype(np.float32),(w-12,h-12),interpolation=cv2.INTER_AREA);e=cv2.erode(b['m'].astype(np.uint8),np.ones((5,5)))>0;v=.13*sm+b['m']*(.30+.28*g)+(b['m']&~e)*.16;v=cv2.GaussianBlur(s(v),(0,0),.7);bb=np.tile(B8,(h//8+1,w//8+1))[:h-12,:w-12];f=XP[np.clip(np.floor(v*len(XP)+bb*.8),0,len(XP)-1).astype(int)].astype(np.uint8);a=np.zeros((h,w,3),np.uint8);a[:]=(12,16,24);a[1:-1,1:-1]=(150,166,182);a[4:-4,4:-4]=(12,16,24);a[6:-6,6:-6]=f;txt(a,(w-18,20),'L',VT(32),(240,244,248),'mm');return a
