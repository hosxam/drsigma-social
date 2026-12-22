"""places and props for falsefire"""
import sys;sys.path.insert(0,"/home/claude/px");sys.path.insert(0,"/home/claude/px/vid/falsefire")
from kit import *
import kit
from scipy.ndimage import gaussian_filter
Q_='/home/claude/px/vid/falsefire/';A_=Q_+'a/';X,Y=X_,Y_;TL=np.tile(B8+.5,(140,140))
def pk(n):return pickle.load(open(A_+n+'.pkl','rb'))
def dz(h,w):return TL[:h,:w]
def cache(f,fn):
    p=A_+'c_'+f+'.pkl'
    if not os.path.exists(p):pickle.dump(fn(),open(p,'wb'))
    return pickle.load(open(p,'rb'))
TW=lambda x:np.clip(x,0,255).astype(np.uint8)
def tint(im,k,col,a):im[k]=TW(im[k]*(1-a)+np.array(col)*a)
def viewT(im,cx,cy,z):
    h_,w_=im.shape[:2];w,h=VW/z,VH/z;cx=cl(cx,w/2,w_-w/2);cy=cl(cy,h/2,h_-h/2);A=np.array([[1/z,0,cx-w/2],[0,1/z,cy-h/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:(int((x-cx+w/2)*z),int((y-cy+h/2)*z)))
def paste(im,a,m,x0,y0):
    x0,y0=int(round(x0)),int(round(y0));h,w=m.shape;H_,W_=im.shape[:2];a0,b0,a1,b1=max(0,-y0),max(0,-x0),min(h,H_-y0),min(w,W_-x0)
    if a0>=a1 or b0>=b1:return
    q=im[y0+a0:y0+a1,x0+b0:x0+b1];k=m[a0:a1,b0:b1];q[k]=a[a0:a1,b0:b1][k]
def spr(im,a,m,x,y,sc=1.,rot=0.,anchor=None,al=None,shade=0.):
    h,w=m.shape;ax,ay=anchor if anchor else (w/2,h/2);H_,W_=im.shape[:2];A=cv2.getRotationMatrix2D((ax,ay),rot,sc);A[0,2]+=x-ax;A[1,2]+=y-ay
    aa=cv2.warpAffine(a,A,(W_,H_),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(W_,H_),flags=0)>0
    if al is not None:mm&=dz(H_,W_)<al
    if shade:s=np.roll(np.roll(mm,8,0),7,1)&~mm&(dz(H_,W_)<.75);im[s]=TW(im[s]*(1-shade))
    im[mm]=aa[mm];return mm
def ball(r,pal,line):
    n=int(r*2+5)|1;q=np.zeros((n,n,3),np.uint8);q[:]=(1,2,3);kit._b(q,n//2,n//2,r,hx(pal),line);return q,(q!=(1,2,3)).any(-1)
GOP=('7a3c04 b86a0c eaa01e ffce4a fff0a8 ffffff',(60,24,4));VIP=('220a4a 44168a 7434c8 a86cf0 dab8ff ffffff',(24,6,50));MIP=('06342c 0c6050 1c9c80 52d0ac b4f4dc ffffff',(4,34,30));RCP=('3a0610 7a101c b82028 e2443c fc8a70 ffd0bc',(40,4,14));VCP=('1c0c3a 38186a 5a2c98 8450c0 b48ce0 e6d4fa',(18,6,38));HTP=('7a1404 c43408 f4701a ffac3c ffe48c ffffff',(80,14,4))
_BL={}
def bead(im,x,y,r=4.,p=GOP):
    if r<.75:return
    k=(round(r*2)/2,p[0])
    if k not in _BL:_BL[k]=ball(k[0],*p)
    a,m=_BL[k];paste(im,a,m,x-m.shape[1]//2,y-m.shape[0]//2)
GHP=hx('04122a 08244a 0e3e70 1a629a 3090c4 66c2e4 b0ecfa f2ffff')
def glass(a,m,gain=.62):
    h,w=m.shape;g=(a.astype(float)@np.array([.3,.59,.11]))/255.;z=GHP[np.clip(np.floor(np.clip(g*gain,0,.99)*8+(dz(h,w)-.5)*.8),0,7).astype(int)].astype(np.uint8);e=m&(cv2.erode(m.astype(np.uint8),np.ones((3,3)))==0);z[e]=(150,240,255);return z
# ---------------------------------------------------------------- the freezing office
ICE=hx('0c1830 142a4a 1e4068 2c5a86 447aa4 689cc0 94bed8 c0dcec e6f4fa')
def _office():
    v=.47+.05*noise(H,W,22,51)+.02*noise(H,W,2,52)+.16*np.exp(-((X-150)**2+(Y-20)**2)/22000)-.16*Y/H;im=ramp(np.clip(v,0,.99),ICE,.9).astype(np.uint8)
    for x in range(-10,W,62):im[34:,x:x+2]=(26,52,84);im[34:,x+2]=(120,160,190)
    I=Image.fromarray(im);d=ImageDraw.Draw(I);K=(12,20,38)
    # ceiling with light panels
    d.rectangle((0,0,300,30),fill=(56,92,128));[d.polygon([(x,4),(x+60,4),(x+52,20),(x+2,20)],fill=(232,246,255),outline=K) for x in(18,208)];d.line((0,31,300,31),fill=K,width=2)
    # window on the left: grey sky, towers, frost
    d.rectangle((-10,48,92,214),fill=(40,64,96),outline=K,width=2);im=np.array(I);s=ramp(np.clip(.95-.0028*(Y-50)+.05*noise(H,W,18,3),0,.99),hx('5a7ea2 7c9cba 9cb8d0 bcd2e2 dcecf4'),.9);im[54:208,0:86]=s[54:208,0:86];r=np.random.default_rng(3)
    for x,w,h in((4,16,70),(22,14,104),(38,20,58),(60,12,120),(74,14,82)):
        im[208-h:208,x:x+w]=(92,120,150);im[208-h:208,x:x+2]=(130,158,184);
        for yy in range(212-h,204,7):
            for xx in range(x+4,x+w-2,4):im[yy:yy+3,xx:xx+2]=(196,220,236) if r.random()<.35 else (66,92,122)
    im[54:208,42:46]=(206,222,232);im[54:208,46]=K;im[128:132,0:86]=(206,222,232);im[132,0:86]=K
    e=np.minimum(np.minimum(np.abs(X-44),np.minimum(X,86-X)),np.minimum(np.abs(Y-130),np.minimum(Y-54,208-Y)));fr=(Y>=54)&(Y<208)&(X<86)&(TL[:H,:W]<.95*np.exp(-np.clip(e-2,0,99)/9)+.25*(noise(H,W,3,6)>1.1));im[fr&(im[...,0]!=206)]=(244,252,255)
    im[208:216,0:96]=(214,228,236);im[216,0:96]=K
    # cold-air unit
    I=Image.fromarray(im);d=ImageDraw.Draw(I);d.rounded_rectangle((116,44,226,86),5,fill=(226,236,242),outline=K,width=2);d.rectangle((118,46,224,52),fill=(250,254,255));d.rectangle((124,72,218,81),fill=(30,48,72));[d.line((124,y,218,y),fill=(120,150,176)) for y in(74,77)];d.line((118,66,224,66),fill=(168,188,202))
    for a in range(0,180,60):q=math.radians(a);d.line((206-6*math.cos(q),59-6*math.sin(q),206+6*math.cos(q),59+6*math.sin(q)),fill=(40,140,220),width=1)
    d.rectangle((126,56,136,60),fill=(60,220,160))
    # shelf right
    d.rectangle((250,60,300,200),fill=(66,92,122),outline=K,width=2);r=np.random.default_rng(9)
    for y in(104,148,194):
        x=253
        while x<298:w=int(r.integers(5,10));h=int(r.integers(26,37));d.rectangle((x,y-h,x+w-1,y),fill=[(170,60,72),(60,120,150),(226,190,96),(120,150,170),(80,96,140)][r.integers(5)],outline=K);x+=w
        d.rectangle((250,y,300,y+4),fill=(150,176,196),outline=K)
    return np.array(I)
OFF=cache('office',_office)
def _far():
    a=cv2.resize(OFF[40:300,40:190],(300,520),interpolation=0);a=cv2.blur(a,(9,9));g=(a@np.array([.3,.59,.11]))/255.;return ramp(np.clip(g*.62+.03,0,.99),ICE,1.).astype(np.uint8)
OFC=cache('officeclose',_far)
def desk(im,y0=432,things=True,fold=False):
    k=Y>=y0;im[k]=ramp(np.clip(.62-.0022*(Y-y0)+.05*np.sin(X/9.+3*noise(H,W,30,4)+Y*.6)-.0004*X,0,.99),hx('2a160e 4a2a1a 6e4428 966240 bc865c dcb084 f4d8b0'),.9)[k];im[y0:y0+2]=(250,226,190);im[y0-2:y0]=(24,14,20)
    I=Image.fromarray(im);d=ImageDraw.Draw(I);K=(16,14,26)
    if fold:
        d.polygon([(66,y0+16),(176,y0+8),(196,y0+44),(78,y0+56)],fill=(20,96,86),outline=K);d.polygon([(74,y0+13),(170,y0+6),(186,y0+36),(84,y0+46)],fill=(244,248,248),outline=K);d.polygon([(64,y0+15),(168,y0+9),(190,y0+42),(76,y0+53)],fill=(56,180,158),outline=K);d.line((68,y0+18,164,y0+12),fill=(170,232,216),width=2);d.polygon([(100,y0+22),(140,y0+19),(146,y0+31),(105,y0+34)],fill=(244,240,226),outline=K)
    if things:d.ellipse((222,y0+22,262,y0+34),fill=(20,16,30));d.rectangle((226,y0-6,254,y0+27),fill=(196,58,66),outline=K);d.ellipse((226,y0-11,254,y0-1),fill=(70,30,26),outline=K);d.arc((248,y0,268,y0+18),-90,90,fill=K,width=5);d.arc((249,y0+1,266,y0+17),-90,90,fill=(196,58,66),width=2);d.line((230,y0-1,230,y0+22),fill=(250,140,130),width=2)
    im[:]=np.array(I)
# ---------------------------------------------------------------- inside: the thermostat wall
WP=hx('12060c 220c14 38141e 52202a 703038 90463f b2644c d08a62')
def _wall(w=300):
    x,y=np.meshgrid(np.arange(w,dtype=float),np.arange(H,dtype=float));r=np.random.default_rng(17);pt=np.array([(a+r.uniform(-9,9)+(j%2)*18,b+r.uniform(-9,9)) for j,b in enumerate(range(-10,540,30)) for a in range(-20,w+30,36)]);D=np.sort(np.stack([np.hypot(x-a,(y-b)*1.05) for a,b in pt]),0);e=(D[1]-D[0])/2;n1,n2,n3=noise(H,w,1.4,2),noise(H,w,6,3),noise(H,w,26,4)
    v=.20+.020*np.clip(e,0,9)+.05*n2+.02*n1+.07*n3+.20*np.exp(-((x-110)**2+(y-110)**2)/16000);im=ramp(np.clip(v,0,.99),WP,.9).astype(np.uint8);im[(e<1.2)&(dz(H,w)<.8)]=(22,8,14);c=D[0]<3.4;im[c]=(38,12,30);im[D[0]<2.]=(104,52,82)
    for i in range(16):
        p=bez([(r.uniform(-20,w),r.uniform(0,H)) for _ in range(4)],40);cv2.polylines(im,[np.array(p,np.int32)],False,(70,30,44),2);cv2.polylines(im,[np.array(p,np.int32)-1],False,(120,62,66),1)
    return im
WALLS={300:cache('wall',_wall),480:cache('wall480',lambda:_wall(480))}
SC=pk('sculpt');NV=SC['nerve'];TH=SC['thermo'];FU=SC['furn'];WO=SC['womb'];GT=SC['gate']
TX_,TY_,TS=150,128,.80;NX=(56,150,244);NY=(296,290,296);NS=.95
def thermo(im,val,t,x=TX_,y=TY_,sc=TS,glow=0.):
    if glow>0:
        dd=np.hypot(np.arange(im.shape[1])[None]-x,np.arange(H)[:,None]-y);k=(dd<120*sc+26)&(dz(H,im.shape[1])<glow*.9*(1-(dd-90*sc)/(44+30*sc)));tint(im,k,(255,90,40),.6)
    spr(im,TH['im'],TH['m'],x,y,sc,0,TH['c'],shade=.55);an=math.radians(-125+250*cl(val,0,1.03));R=TH['R']*1.18*sc;e=(x+math.sin(an)*R,y-math.cos(an)*R);b=(x-math.sin(an)*R*.24,y+math.cos(an)*R*.24);n=(math.cos(an)*3.4*sc+.5,math.sin(an)*3.4*sc+.5)
    P=np.array([(b[0]-n[0],b[1]-n[1]),(b[0]+n[0],b[1]+n[1]),e],np.int32);cv2.fillPoly(im,[P+[2,3]],(150,130,104));cv2.fillPoly(im,[P],(206,34,40));cv2.polylines(im,[P],True,(40,8,14),1);bead(im,x,y,8*sc,(('4a2a08 8a5a18 c89030 f0c868 fff4c8 ffffff'),(30,14,6)))
def axon(im,i,hot,t,q=-1):
    """from the cell up into the thermostat; q 0..1 = the shout on its way"""
    x0,y0=NX[i],NY[i]-92*NS*.86;P=np.array(bez([(x0,y0+6),(x0+(150-x0)*.10,y0-16),(150+(i-1)*34,226),(150+(i-1)*13,TY_+62*TS)],24));c=((20,70,74),(48,148,148),(150,226,218)) if hot<.5 else ((110,24,8),(236,88,26),(255,212,130))
    for w,cc in((9,(16,4,10)),(6,c[0]),(4,c[1]),(1,c[2])):cv2.polylines(im,[P.astype(np.int32)-(1 if w==1 else 0)],False,cc,w)
    if 0<=q<=1:
        for j in range(5):
            u=cl(q-j*.05);k=int(u*(len(P)-1));bead(im,P[k][0],P[k][1],7-j,HTP)
def nerve(im,i,hot,t,jit=0.,scr=1.):
    d=NV[i];j=jit*math.sin(t*61+i*2);jy=jit*math.cos(t*53+i);br=1+.012*math.sin(t*2.4+i*2)+.05*hot*max(0,math.sin(t*17+i))
    a=d['a']
    if hot>0:k=dz(*d['m'].shape)<hot;a=a.copy();a[k]=d['b'][k]
    x,y=NX[i]+j,NY[i]+jy;spr(im,a,d['m'],x,y,NS*br*scr,0,d['c'],shade=.5);return x,y
_r=np.random.default_rng(6);DR=_r.uniform(-1,1,(80,5))
def seats():
    o=[]
    for j in range(5):
        for i in range(3):s=NV[i]['seat'][j];o.append((i,(s[0]-NV[i]['c'][0])*NS,(s[1]-NV[i]['c'][1])*NS))
    return o
SEAT=seats()
def world(t,val=.40,hot=(0,0,0),jit=(0,0,0),n=15.,q=-1,qi=1,glow=0.,arrive=None,rings=0.,im=None):
    """n = beads still resting on the cells (falling ones drift away); arrive = start time of a refill"""
    im=WALLS[300].copy() if im is None else im
    r=np.random.default_rng(2)
    for i in range(22):x,y=int((r.uniform(0,W)+7*math.sin(t*.6+i))%W),int((r.uniform(0,H)-t*8*r.uniform(.4,1.2))%H);im[y:y+1+i%2,x:x+1+i%2]=(196,120,96)
    for i in range(3):axon(im,i,hot[i],t,q if i==qi else -1)
    thermo(im,val,t,glow=glow)
    P=[nerve(im,i,hot[i],t,jit[i]) for i in(0,2,1)];P=[P[0],P[2],P[1]]
    for k,(i,dx,dy) in enumerate(SEAT):
        x,y=P[i][0]+dx,P[i][1]+dy+1.2*math.sin(t*2.3+k)
        if arrive is not None:
            u=ss(t,arrive+k*.055,arrive+k*.055+.45);bx,by=x+DR[k][0]*60,-20-30*abs(DR[k][1]);x,y=lp(bx,x,u),lp(by,y,u*u)
            if u<=0:continue
        else:
            g=cl(n-k,-9,1)
            if g<1:
                z=1-g
                if z>1.9:continue
                x+=DR[k][0]*34*z;y+=z*z*70+DR[k][2]*5*math.sin(t*3+k)
                if TL[k%8,(k*3)%8]<(z-1.1)/.8:continue
        bead(im,x,y,6.5)
    if rings>0:
        x,y=P[qi];[cv2.circle(im,(int(x),int(y)),int(34+((t*1.7+j/4)%1)*96),(255,226,150) if j%2 else (255,110,50),2 if ((t*1.7+j/4)%1)<.5 else 1) for j in range(4)]
    return im,P
# ---------------------------------------------------------------- the skin
SK_=pk('skin');SKY=ramp(np.clip(.62-.0022*Y+.05*noise(H,W,24,9),0,.99),ICE,.9).astype(np.uint8)
_LP=[np.array(p) for p in SK_['loop']];_rs=np.random.default_rng(4)
def along(P,u):f=(u%1)*(len(P)-1);i=int(f);j=min(i+1,len(P)-1);return P[i]*(1-f+i)+P[j]*(f-i)
def skin(t,d,sweat=0.,heat=0.,trap=False):
    """d 0 tight .. 1 wide open"""
    im=SK_['f'][int(round(cl(d)*8))].copy();a=SK_['air'];im[a]=SKY[a];rb=lp(1.2,4.6,d);sp=lp(.22,.62,d)
    for P,p,s in((SK_['AP'],RCP,1),(SK_['VP'],VCP,-1)):
        for i in range(15):u=(i/15+s*t*sp*.35+.013*math.sin(i*5))%1;q=along(P,u);bead(im,q[0],q[1]+(i%3-1)*rb*.8,rb+1.2,p)
    for k,P in enumerate(_LP):
        for i in range(9):u=(i/9+t*sp*.8+k*.13)%1;q=along(P,u);bead(im,q[0],q[1],rb,RCP if u<.55 else VCP)
    if heat>0:
        r=np.random.default_rng(12)
        for i in range(int(46*heat)):
            x=r.uniform(4,296);sp_=r.uniform(.35,.7);u=(t*sp_+r.uniform())%1;w=6*math.sin(t*4+i)
            if trap:y=400-160*(1-abs(2*u-1))**.7+0*w      # rises to the skin, turned back
            else:y=400-430*u
            bead(im,x+w,y,3.2 if i%3 else 4.2,HTP)
        if trap:
            k=(np.abs(Y-SK_['sy'][None]-30)<20)&(TL[:H,:W]<.34+.1*math.sin(t*6));tint(im,k,(255,120,40),.55)
    if sweat>0:
        for g,P in enumerate(SK_['duct']):
            for i in range(9):
                u=(i/9+t*.9)%1
                if u<sweat*1.6:q=along(P,u);bead(im,q[0],q[1],2.6,('1c4a7a 2c7cb8 5cb4e4 a8e0fa f0fcff ffffff',(10,30,60)))
            x0=P[-1][0]
            for i in range(6):
                u=(t*.75+i/6+g*.21)%1
                if sweat<.3+i*.1:continue
                s=(-1 if i%2 else 1);x=x0+s*u*36;y=SK_['sy'][int(cl(x,0,299))]-5+(u*u*0);bead(im,x,y,2.5+3.5*min(1,u*3)*(1-.5*u),('1c4a7a 2c7cb8 5cb4e4 a8e0fa f0fcff ffffff',(10,30,60)))
            bead(im,x0,SK_['sy'][int(x0)]-6,(4+3.5*abs(math.sin(t*3+g)))*sweat,('1c4a7a 2c7cb8 5cb4e4 a8e0fa f0fcff ffffff',(10,30,60)))
    return im
# ---------------------------------------------------------------- the boiler room with nothing burning
def _boiler():
    n=noise(H,W,14,5);yy=np.floor(Y/15);bx=(X+(yy%2)*16)/32;r=np.random.default_rng(2).uniform(-1,1,997);v=.36+.05*n+.05*r[((yy*37+np.floor(bx)*11)%997).astype(int)]+.22*np.exp(-((X-150)**2+(Y-190)**2)/20000);im=ramp(np.clip(v,0,.99),hx('0c0a18 181428 28203c 3c3052 56466c 766488 9a88a4'),.9).astype(np.uint8);mo=(Y%15<1.5)|((bx%1)<.05);im[mo]=(20,14,30)
    f=Y>420;im[f]=ramp(np.clip(.5-.003*(Y-420)+.05*n+.05*np.sin(X/16.)*(Y%26<2),0,.99),hx('10121e 1c2230 2c3646 42505e 5e6e7a'),.9)[f];im[418:421]=(12,10,20);I=Image.fromarray(im);d=ImageDraw.Draw(I);K=(12,8,18)
    for x in(6,234):       # wall vents, slats wide open
        d.rectangle((x,96,x+60,166),fill=(176,190,190),outline=K,width=2);d.rectangle((x+6,102,x+54,160),fill=(14,14,24),outline=K)
        for y in range(106,158,10):d.polygon([(x+7,y),(x+53,y),(x+53,y+3),(x+7,y+3)],fill=(214,226,224),outline=K)
    for y in(40,):d.rectangle((0,y,300,y+22),fill=(150,78,44),outline=K,width=2);d.rectangle((0,y+3,300,y+7),fill=(236,160,108));d.rectangle((0,y+17,300,y+20),fill=(88,38,24))
    for x in(36,264):d.rectangle((x-9,60,x+9,96),fill=(150,78,44),outline=K,width=2);d.rectangle((x-6,62,x-3,95),fill=(236,160,108))
    return np.array(I)
BOI=cache('boiler',_boiler)
def boiler(t,op,spray=1.,lamp=0.):
    im=BOI.copy();d=FU[int(round(cl(op)*7))];x0,y0=150-115,86
    s=np.zeros((H,W),np.uint8);cv2.ellipse(s,(154,410),(104,14),0,0,360,1,-1);k=(s>0)&(dz(H,W)<.7);im[k]=TW(im[k]*.4)
    a=d['im'].copy();c=d['cav'];h,w=c.shape;yy,xx=np.mgrid[0:h,0:w];g=(a@np.array([.3,.59,.11]))/255.;a[c]=ramp(np.clip(g*.42-.02,0,.99),hx('06060c 0c0e18 141a28 20283a 32405a 4a5e80'),.8)[c]
    if op>.5:           # cold ash and a cobweb, no ember
        ash=c&(yy>h*.655+3*np.sin(xx/7.));a[ash]=ramp(np.clip(.5+.2*np.sin(xx*1.3+yy),0,.99),hx('2a2c34 464a54 6a6e78 9296a0'),.9)[ash]
        ys,xs=np.nonzero(c);X1,Y1=xs.max(),ys.min();lay=a.copy()
        for q in range(6):an=math.radians(90+q*18);cv2.line(lay,(X1,Y1),(int(X1+44*math.cos(an)),int(Y1+44*math.sin(an))),(150,166,190),1)
        for rr in(14,24,35):cv2.ellipse(lay,(X1,Y1),(rr,rr),0,90,180,(150,166,190),1)
        a[c]=lay[c]
    paste(im,a,d['m'],x0,y0)
    if spray>0:         # water from both sides, falling over the cold boiler
        for sx,dr in((8,1),(292,-1)):
            for i in range(150):
                r=np.random.default_rng(i);u=(t*1.5*r.uniform(.8,1.2)+r.uniform())%1
                if r.uniform()>spray:continue
                x=sx+dr*(14+u*r.uniform(70,190));y=200-95*u+r.uniform(170,300)*u*u;L=6;cv2.line(im,(int(x),int(y)),(int(x-dr*L),int(y-3*(u-.3)*5)),(196,236,252) if i%3 else (90,170,226),2 if i%4==0 else 1)
            I=Image.fromarray(im);dd=ImageDraw.Draw(I);p=[(sx-dr*20,186),(sx+dr*14,190),(sx+dr*14,208),(sx-dr*20,212)];dd.polygon(p,fill=(196,48,52),outline=(20,8,16));dd.rectangle((min(sx+dr*14,sx+dr*22),187,max(sx+dr*14,sx+dr*22),211),fill=(230,180,80),outline=(20,8,16));im=np.array(I)
        for i in range(12):r=np.random.default_rng(i+90);u=(t*2+r.uniform())%1;cv2.ellipse(im,(int(r.uniform(40,260)),int(r.uniform(424,470))),(int(3+12*u),int(1+4*u)),0,0,360,(120,180,214),1)
    return im
