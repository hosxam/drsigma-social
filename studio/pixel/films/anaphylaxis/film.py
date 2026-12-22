from kit import *
import kit
_X,_Y=X_,Y_
sys.path.insert(0,'/home/claude/px/vid/anaphylaxis')
from facep import paint
AD='/home/claude/px/vid/anaphylaxis/assets_local/'
C,DUR=cues('anaphylaxis',dict(throat=('and her',0,-.05),why=('so why',0,-.06),look=('look inside',0,-.08),mast=('mass cells',0,-.06),burst=('bursting',0,-.05),histo=('they throw',0,-.02),more=('and a',0,-.05),wide=('the vessels',0,-.08),leak=('and they',0,-.05),lips=('her lips',0,-.08),air=('her airway',0,-.08),press=('her pressure',0,-.08),drops=('drops',0,-.10),anti=('now the',0,-.08),blocks=('it blocks',0,-.05),itch=('it helps',0,-.08),swell=('but the',0,-.08),leak2=('the leak',0,-.05),adr=('adrenaline is',0,-.08),sq=('it squeezes',0,-.05),opens=('it opens',0,-.08),calm=('and it',0,-.08),thigh=('into the',0,-.08),straight=('straight into',0,-.08),half=('half a',0,-.05),now=('now',1,-.05),flat=('lay her',0,-.08),not5=('not better',0,-.06),again=('give it',0,-.06),send=('send her',0,-.10),back=('it can',0,-.08),hours=('hours later',0,-.05),just=('just an',0,-.08),ah=('antihistamine',2,-.05),t1=('her throat',1,-.06),t2=('her breathing',0,-.04),t3=('her pressure',1,-.04),last=('adrenaline',1,-.06)),tail=1.75)
LOOP=DUR-.55
# ---------- baked art
HK=pickle.load(open(AD+'hook.pkl','rb'));CLO=pickle.load(open(AD+'close.pkl','rb'));AIR=pickle.load(open(AD+'airway.pkl','rb'));BD=pickle.load(open(AD+'body.pkl','rb'));ROOM=pickle.load(open(AD+'room.pkl','rb'))
BT=np.tile(B8+.5,(66,38))[:H,:W]
def ball(r,pal,line=(20,3,10),fn=None,ry=None):
    n=int(max(r,ry or r)*2+5)|1;im=np.zeros((n,n,3),np.uint8);im[:]=(1,2,3);M.blob(im,n//2,n//2,r,ry or r,hx(pal) if isinstance(pal,str) else pal,line,fn=fn);a=(im!=(1,2,3)).any(-1);return np.dstack([im,a*255]).astype(np.uint8)
GO='5b2c04 a05a08 d89018 ffc53a ffe98a fffbe0';CYA='06343e 0c6272 1698a8 3cd0d4 98f2ea f0fffc';MAG='3c0a3a 74186a ae2e98 e05cc4 f8a4e2 ffe8fa';GRE='0c3414 1c6426 3a9a3a 74cc54 bcee8c f6ffdc'
PALS=[GO,CYA,MAG,GRE];MED=[[ball(r,p) for r in(2.6,3.4,5.2,7.2)] for p in PALS]
GRA=[ball(r,'1c0620 3a0f42 5e1c68 8a3494 b85cc0 e8a8ea') for r in(3.2,4.2,5.2)];GRL=[ball(r,'4a0c30 8a1c4c c83a62 f06a78 ffa89a ffe8d8') for r in(4.2,5.4,6.6)]
PLA=[ball(r,'6a4a14 a87c28 dcb04c f8dc88 fff6cc',(60,34,14)) for r in(2.,2.8,3.8)];ADR=[ball(r,'06343a 0b6a68 14a890 46e8b8 b4ffe0 ffffff',(4,24,30)) for r in(2.6,3.6,5.4)];AIRB=[ball(r,OX,(8,20,40)) for r in(2.4,3.2,4.2)]
PEA=ball(3.,'4a2c0c 8a5a20 c89048 f0c888 fff0cc',(40,20,8))
def fly(im,sp,x,y):M.spr(im,sp,x,y)
# ---------- HUD
def gauge(v,s,y=27,x=14,t=0.):
    """airway width: s 0 open .. 1 shut"""
    w,h=112,34;o=cl(1-s*1.02);col=(70,240,170) if o>.6 else (255,186,70) if o>.36 else (255,74,88)
    if o<=.36 and int(t*5)%2:col=(255,170,170)
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(8,8,14);v[y:y+h,x:x+w]=(12,26,32);v[y:y+2,x:x+w]=col;txt(v,(x+36,y+5),'AIRWAY',SK,(170,214,214))
    cv2.circle(v,(x+18,y+18),12,(120,60,70),-1);cv2.circle(v,(x+18,y+18),12,(240,170,160),1);r=int(round(lp(1,10,o)));cv2.circle(v,(x+18,y+18),r,(6,6,12),-1);cv2.circle(v,(x+18,y+18),r,col,1)
    v[y+19:y+29,x+36:x+106]=(36,54,60);v[y+19:y+29,x+36:x+36+max(2,int(70*o))]=col;v[y+19:y+21,x+36:x+36+max(2,int(70*o))]=np.clip(np.array(col)+60,0,255)
    for i in range(1,7):v[y+19:y+29,x+36+i*10]=(12,26,32)
def chipbp(v,t,t0,a,b,x=142,y=27,bad=True):
    if t<t0:return
    y=int(lp(-50,y,ss(t,t0,t0+.15)));w,h=114,34;col=(255,74,88) if bad else (70,240,170)
    if y<3:return
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(8,8,14);v[y:y+h,x:x+w]=(12,26,32);v[y:y+2,x:x+w]=col;txt(v,(x+5,y+5),'PRESSURE',SK,(170,214,214));txt(v,(x+w-5,y+22),f'{a}/{b}',VT(32),col,'rm')
# ---------- the cafe behind her
def cafe():
    im=ramp(np.clip(.46+.03*noise(H,W,2,3)-.22*np.abs(_X-150)/150-.12*(_Y/520)+.35*np.exp(-((_X-40)**2+(_Y-70)**2)/5200),0,.99),hx('1a1020 2a1829 3e2233 56303c 744446 966050 bc845e e0b074'),.9)
    I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(18,10,18)
    for x in range(-6,W,38):d.line((x,0,x,H),fill=(40,22,34));d.line((x+1,0,x+1,H),fill=(104,62,60))
    d.rectangle((196,-4,304,232),fill=ol);d.rectangle((200,0,300,226),fill=(14,20,44))
    r=np.random.default_rng(3);
    for i in range(9):
        x=198+i*12;h=int(r.uniform(60,140));d.rectangle((x,226-h,x+12,226),fill=(24+i%3*6,30+i%3*6,62+i%2*10),outline=(12,14,32))
        for y in range(226-h+5,222,8):
            for k in(3,8):
                if r.random()<.5:d.rectangle((x+k-1,y,x+k,y+2),fill=(255,206,110) if r.random()<.7 else (130,200,240))
    for i in range(16):x,y=r.uniform(202,298),r.uniform(4,80);d.point((x,y),fill=(230,236,255))
    d.rectangle((246,0,250,226),fill=(74,44,44),outline=ol);d.rectangle((196,226,304,236),fill=(120,74,60),outline=ol);d.line((198,228,304,228),fill=(196,134,96))
    d.line((40,0,40,34),fill=ol,width=3);d.polygon([(26,34),(54,34),(74,66),(6,66)],fill=ol);d.polygon([(28,36),(52,36),(70,64),(10,64)],fill=(196,92,60));d.polygon([(28,36),(36,36),(24,64),(10,64)],fill=(236,146,96));d.rectangle((14,64,66,68),fill=(255,240,180));im=np.array(I)
    g=np.exp(-(((_X-40)/70)**2+((_Y-92)/80)**2))*(_Y>66);k=BT<g*.55;im[k]=np.clip(im[k]*.7+np.array([255,206,120])*.38,0,255);return im.astype(np.uint8)
CAFE=cafe();CAFE2=(CAFE*.55).astype(np.uint8)
@__import__('functools').lru_cache(64)
def _face(src,i,o,worry,sw,smile,hive,flush,pale,gx,gy):
    d=(HK if src=='hook' else CLO[src])[i];ys,xs=np.nonzero(d['face']);z=(slice(ys.min(),ys.max()+1),slice(ys.min()*0+xs.min()//8*8,xs.max()+1));z=(slice(ys.min()//8*8,ys.max()+1),z[1]);r=d['im'].copy();r[z]=paint(d['im'][z],d['P'][z],d['face'][z],o=o,worry=worry,gaze=(gx,gy),sw=sw,smile=smile,hive=hive,flush=flush,pale=pale,nz=d['nz'][z]);return r
def woman(im,src,i,o=1.,worry=0.,sw=0.,smile=0.,hive=0.,flush=0.,pale=0.,g=(0,0),dx=0,dy=0):
    q=lambda x,n:round(x*n)/n;a=_face(src,i,q(o,8),q(worry,6),q(sw,7),q(smile,5),q(hive,10),q(flush,6),q(pale,6),q(g[0],10),q(g[1],10));m=(HK if src=='hook' else CLO[src])[i]['m']
    A=np.float32([[1,0,dx],[0,1,dy]]);a=cv2.warpAffine(a,A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);m=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE)>0;im[m]=a[m];return im
def blink(t,o=1.):p=(t+.7)%2.9;return o*(1-math.sin(math.pi*p/.16)) if p<.16 else o
# peanut in its shell
def _pn():
    n=61;Y,X=np.mgrid[0:n,0:n]-30.;im=np.zeros((n,n,4),np.uint8);f=lambda x,y:np.minimum(np.hypot((x+9.5)/11.5,y/9.5),np.hypot((x-9)/12.5,y/10.5));f0=f(X,Y);f1=np.maximum(np.abs(X)/9,np.abs(Y)/7.4);d=np.minimum(f0,f1);nz=np.sqrt(np.clip(1-d*d,0,1));gy,gx=np.gradient(nz);v=.46+4.2*(-gx*-.55-gy*-.83)*-1+.18*nz
    v=.40+.34*nz-2.6*(gx*.55+gy*.83)*-1*.55;net=(np.abs(np.sin(X*.52+Y*.10))<.24)|(np.abs(np.sin(Y*.62+.5*np.sin(X*.3)))<.20);v-=.20*net;pal=hx('3e200a 6c3e14 9c6424 c88c40 e6b468 f8d898 fff2cc');c=ramp(np.clip(v,0,.99),pal,.7);a=d<1;im[a,:3]=c[a];im[a,3]=255;e=(d>=1)&(d<1.13);im[e]=(34,16,8,255);return im
PNUT=_pn()
def pnut(im,x,y,rot,sc=1.):
    a=PNUT;A=cv2.getRotationMatrix2D((30,30),rot,sc);b=cv2.warpAffine(a,A,(61,61),flags=0);M.spr(im,b,x,y)
# ---------- airway
def airway(t,s,flow=1.):
    s=cl(s,0,.86);im=AIR[int(round(s*27))].copy();R0=lp(74,14,s/.86);rr=random_air
    for i in range(26):
        sp,a,q0=rr[i];p=(t*sp+q0)%1;
        if i>=26*lp(1,.16,s/.86)*flow:continue
        q=1-p;R=(R0-3)*q**.8;x,y=150+R*math.cos(a+.6*p),214+R*math.sin(a+.6*p)
        if q>.08:fly(im,AIRB[2 if q>.66 else 1 if q>.33 else 0],x,y)
    return im
random_air=[(lambda r:(r.uniform(.5,.9),r.uniform(0,6.28),r.uniform()))(np.random.default_rng(i+40)) for i in range(26)]
def scope(v,cx,cy,R,t,s):
    """round window that shows the airway at a point of the picture"""
    if R<3:return
    a=airway(t,s);k=R/150;n=int(R);Y,X=np.mgrid[-n:n+1,-n:n+1];d=np.hypot(X,Y);sx=np.clip((150+X/k*1.02).astype(int),0,W-1);sy=np.clip((214+Y/k*1.02).astype(int),0,H-1);z=a[sy,sx]
    y0,x0=int(cy)-n,int(cx)-n;m=d<R
    for yy,xx,col in((3,3,None),):
        pass
    ys,xs=np.nonzero(m);Yv,Xv=ys+y0,xs+x0;g=(Yv>=0)&(Yv<VH)&(Xv>=0)&(Xv<VW);c=z[ys[g],xs[g]];dd=d[ys[g],xs[g]];c=c.copy();c[dd>R-6]=(14,18,28);c[(dd<=R-1.5)&(dd>R-5)]=(196,214,220);c[(dd<=R-3)&(dd>R-5)]=(120,140,152);v[Yv[g],Xv[g]]=c
# ---------- vessel with gaps
CEL=30
def wallstrip(g,seed=3):
    """25 px thick wall: endothelium on top (lumen side), thin muscle below; g px gap at every joint"""
    h=26;w=W+2*CEL;Y,X=np.mgrid[0:h,0:w].astype(float);u=(X+.5)%CEL;d=np.minimum(u,CEL-u)-g/2-.8;im=np.zeros((h,w,4),np.uint8);r=np.random.default_rng(seed)
    bul=2.2*np.exp(-((u-CEL/2)/7)**2);e0=3-bul;e1=11.;ro=np.clip(1-d/5,0,1)**2*4;k=(Y>e0+ro)&(Y<e1-ro*.6)&(d>0);yy=(Y-e0)/(e1-e0);v=.92-.62*yy-.10*(u-CEL/2)/CEL+.03*noise(h,w,1,seed);c=ramp(np.clip(v,0,.99),hx('5a1230 8a2246 b83c5c dc6476 f29a98 fcc8b8 ffeadc'),.7)
    o=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;im[o]=(34,6,20,255);im[k,:3]=c[k];nu=(((u-CEL/2)/5.4)**2+((Y-6.2)/2.5)**2);im[nu<1,:3]=(84,26,84);im[nu<.5,:3]=(134,58,132);im[(nu<.6)&(Y<5.6)&(u<CEL/2)]=(196,120,190,255)
    u2=(X+CEL/2)%CEL if False else u;ro2=np.clip(1-d/4,0,1)**2*3;k=(Y>13+ro2)&(Y<22-ro2)&(d>0);o=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;im[o]=(34,6,16,255);v=.40+.25*np.sin(Y*2.0+.6*np.sin(X/5))-.28*(Y-13)/9+.2;c=ramp(np.clip(v,0,.99),hx('4a0e1a 7c1c28 ac343a d45a50 ee8c74 ffc4a4'),.7);im[k,:3]=c[k];return im
WALLS=[wallstrip(g) for g in range(0,15)]
def tissue(seed,oed=0.):
    v=.42+.12*noise(H,W,5,seed,3)+.07*noise(H,W,14,seed+2)+oed*.12;pal=hx('220f2a 331a38 482648 603658 7a4a68 96647a b48490') if not oed else hx('30151e 4a2430 683844 865058 a46c6c c28c80 dcb098');im=ramp(np.clip(v,0,.99),pal,.9);r=np.random.default_rng(seed+5)
    for i in range(44):
        x0,y0=r.uniform(-40,W),r.uniform(0,H);p=bez([(x0,y0),(x0+34,y0+r.uniform(-26,26)),(x0+70,y0+r.uniform(-26,26)),(x0+110,y0+r.uniform(-20,20))],12);q=[np.round(p).astype(np.int32)];cv2.polylines(im,q,False,(46,20,44),3);cv2.polylines(im,q,False,(176,128,150) if not oed else (228,190,160),1)
    for i in range(7):
        x,y=r.uniform(10,290),r.uniform(20,500);M.blob(im,x,y,17,4.6,hx('3c1640 5c2a5c 84447c ac6a9c d09cc0'),(30,8,28),rot=r.uniform(-.5,.5));M.blob(im,x,y,6,2.6,hx('2a0e44 4a2068 7a4298 b07cc8'),(24,6,34),rot=0)
    return im
TI=tissue(4);TIO=tissue(4,1.)
LU=ramp(np.clip(.26+.10*noise(H,W,3,8,7)+.30*np.sin(np.clip((_Y-80)/180,0,1)*np.pi),0,.99),hx('1a030a 2a0610 3c0a18 50101e 681826'),.9)
VC=168
def vessel(t,hw,g,oed=0.,leak=0.,sp=1.):
    """hw half width of the lumen, g gap px, oed tissue swelling 0..1, leak 0..1 plasma flow"""
    im=TI.copy()
    if oed>0:k=BT<oed;im[k]=TIO[k]
    a,b=int(round(VC-hw)),int(round(VC+hw));im[a-2:b+2]=LU[a-2:b+2];sh=int(5+hw*.08);k=np.zeros((H,W),bool);k[a:a+sh]=BT[a:a+sh]<.6;k[b-sh:b]=BT[b-sh:b]<.5;im[k]=(im[k]*.5).astype(np.uint8)
    for i,r in enumerate(rb):
        x=(r['x']+t*r['v']*1.25*sp)%(W+28)-14;y=VC+(r['y']-146)/50*(hw-7)*.98+1.4*math.sin(t*2+r['p']);M.spr(im,RB[r['l']][int(r['k']+t*1.2)%8 if r['l']==0 else r['k']],x,y)
    gi=int(cl(round(g),0,14));s=WALLS[gi];o=int(CEL*.5)
    if gi>1:                       # open doors between the cells: blood colour shows through
        X=(np.arange(W)+o)%CEL;dd=np.minimum(X,CEL-X)<gi/2;
        for y0,y1 in((a-23,a+1),(b-1,b+23)):im[y0:y1,dd]=np.where((BT[y0:y1,dd]<.55)[...,None],(122,30,40),(168,64,52))
    def pst(y0,z):q=im[y0:y0+26];m=z[...,3]>0;q[m]=z[...,:3][m]
    pst(b-3,s[:,o:o+W]);pst(a-23,s[::-1,o:o+W])
    if leak>0:
        for i in range(int(110*leak)):
            z=i*.6180339;j=i%10;sd=1 if i%4 else -1;x0=j*CEL+CEL-o;p=(t*(.42+.25*(z%1))+z*7)%1;y=(VC+sd*(hw-14+p*(150 if sd>0 else 70)));x=x0+sd*0+(18*math.sin(i*2.4))*max(0,p-.2)+2*math.sin(t*3+i);fly(im,PLA[0 if p>.8 else 2 if p<.45 else 1],x,y)
    return im
# ---------- mast cell
def _mast(R):
    n=2*R+31;c=n//2;Y,X=np.mgrid[0:n,0:n]-float(c);th=np.arctan2(Y,X);r=np.hypot(X,Y);rim=R*(1+.035*np.sin(9*th+.5)+.03*np.sin(14*th+2)+.02*np.sin(23*th));d=r/rim;im=np.zeros((n,n,4),np.uint8);nz=np.sqrt(np.clip(1-d*d,0,1));v=.30+.30*(-(X*.5+Y*.78)/R)*.9+.26*nz+.04*noise(n,n,2.5,3);v+=.16*np.clip((d-.90)/.08,0,1);c_=ramp(np.clip(v,0,.99),hx('4a1440 74245c a0407a c66494 e490b0 f8bccc ffe6ea'),.8);a=d<1;im[a,:3]=c_[a];im[a,3]=255;e=(d>=1)&(d<1+2.2/R);im[e]=(30,4,26,255)
    J=im[...,:3].copy();M.blob(J,c+R*.16,c+R*.10,R*.36,R*.31,hx('1c0c40 32186a 4e2c94 7450bc a080dc d0bcf4'),(16,4,34),fn=lambda U,V,v:v+.10*noise(n,n,2,5)-.25*((U+.2)**2+(V-.1)**2<.07));im[a,:3]=J[a];return im
MR=58;MAST=_mast(MR);_r=np.random.default_rng(12);GR=[]
while len(GR)<92:
    a,q=_r.uniform(0,6.283),math.sqrt(_r.uniform(.02,.80));x,y=q*math.cos(a),q*math.sin(a)
    if ((x-.16)/.42)**2+((y-.10)/.37)**2>1 and all(math.hypot(x-b[0],y-b[1])>.105 for b in GR[-60:]):GR.append((x,y,a,_r.uniform(0,1),_r.integers(3)))
    elif len(GR)>70 and _r.random()<.02:GR.append((x,y,a,_r.uniform(0,1),_r.integers(3))) if ((x-.16)/.42)**2+((y-.10)/.37)**2>1 else 0
def mast(im,x,y,t,t0=1e9,sc=1.,kinds=(0,),target=None,calm=0.,ag=0.,sk=.018,seed=0,lim=1.,tk=None,gone=-1.):
    """t0 start of bursting; kinds: which messengers; calm 0..1 granules go back; ag 0..1 allergen on the antennas; tk time when all kinds appear"""
    q=t-t0;sh=(1.6*math.sin(t*53)*cl(1-q/1.6) if 0<=q<1.6 else 0) if calm<.5 else 0;br=1+.012*math.sin(t*2.4+seed);z=sc*br;X0=x+sh
    for i in range(15):          # IgE antennas
        a=i*2*math.pi/15+.12+seed;ux,uy=math.cos(a),math.sin(a);R=MR*z;b=(X0+ux*(R-1),y+uy*(R-1));e=(X0+ux*(R+8),y+uy*(R+8));px,py=-uy,ux;f=[(e[0]+ux*5+s*px*5,e[1]+uy*5+s*py*5) for s in(-1,1)];I=lambda p:(int(round(p[0])),int(round(p[1])))
        for w,c in((4,(24,8,30)),(2,(150,190,214))):
            cv2.line(im,I(b),I(e),c,w)
            for w_ in f:cv2.line(im,I(e),I(w_),c,w)
        if ag>0 and i/15<ag:fly(im,PEA,e[0]+ux*8,e[1]+uy*8)
    if abs(z-1)>.2:s=cv2.resize(MAST,None,fx=sc,fy=sc,interpolation=0)
    else:s=MAST
    fly(im,s,X0,y)
    for i,(gx,gy,a,d,k) in enumerate(GR):
        if d<gone:continue
        gx_,gy_=gx*MR*z+1.1*math.sin(t*2+i),gy*MR*z+1.1*math.cos(t*1.7+i*2);u=q-d*1.7 if d<lim else -1
        if u<0 or calm>=1:fly(im,GRA[k],X0+gx_,y+gy_);continue
        dst=math.hypot(gx_,gy_);R=MR*z
        if u<.30:
            w=ss(u,0,.30);f=lp(dst,R+2,w);fly(im,GRL[k] if w>.6 else GRA[k],X0+f*math.cos(a),y+f*math.sin(a))
        else:
            w=u-.30
            if w<.16:
                bx,by=X0+(R+3)*math.cos(a),y+(R+3)*math.sin(a);cv2.circle(im,(int(bx),int(by)),int(5+60*w),(255,236,190),1);cv2.circle(im,(int(bx),int(by)),int(3+36*w),(255,160,150),1)
            life=1.5
            for j in range(4):
                ks=(0,) if tk is not None and t0+d*1.7+.3<tk else kinds;kd=ks[(i+j)%len(ks)];ww=(w-j*.03);n=0
                if tk is not None and w>life:ww=(w+((i*4+j)*.618%1)*life)%life;kd=(0,1,2,3)[(i+j)%4] if t>tk else 0
                if 0<ww<life:
                    aa=a+(j-1.5)*.34;rr=(R+4)+150*ww**.75*(.7+.12*j);px,py=X0+rr*math.cos(aa),y+rr*math.sin(aa)-(26*ww*ww if target else 0);fly(im,MED[kd][0 if ww>1.2 else 1 if (i+j)%3 else 2],px,py)
    return im
# ---------- receptor doors
DX=(52,117,182,247);MY=276
def doorbg():
    im=ramp(np.clip(.30+.10*noise(H,W,16,9)+.25*np.exp(-((_Y-200)/90)**2),0,.99),hx('0e0716 1a0d26 2a1638 3e2350 56356c 744e88'),.9);r=np.random.default_rng(2)
    for i in range(22):x0,y0=r.uniform(-40,W),r.uniform(0,MY-30);p=[np.round(bez([(x0,y0),(x0+50,y0+r.uniform(-30,30)),(x0+100,y0+r.uniform(-20,20))],10)).astype(np.int32)];cv2.polylines(im,p,False,(70,44,92),1)
    k=_Y>MY;v=.44+.10*noise(H,W,6,5,2)+.05*noise(H,W,1.5,6)-.25*(_Y-MY)/250;c=ramp(np.clip(v,0,.99),hx('3a0c1e 5a182e 822a40 aa4452 cc6a66 e89880 fcc8a8'),.9);im[k]=c[k]
    for i in range(30):                      # the cell's cables
        x0,y0=r.uniform(-60,W),r.uniform(MY+34,H);p=[np.round(bez([(x0,y0),(x0+60,y0+r.uniform(-18,18)),(x0+130,y0+r.uniform(-18,18))],12)).astype(np.int32)];cv2.polylines(im,p,False,(66,14,34),3);cv2.polylines(im,p,False,(238,150,124),1)
    M.blob(im,84,452,40,24,hx('2b1748 40256a 59378c 7752ad 9a78cc c3a8e8'),(20,8,34));m=hx('6d2a12 97431a c46a28 e6963f f8c56a ffe6a4')
    for x,y,a in((214,430,.2),(262,380,-.3),(28,372,.3),(160,496,-.1)):M.blob(im,x,y,20,9,m,(44,12,14),rot=a,fn=lambda U,V,v:np.where((np.abs(V)<.62)&(((U*7+.35*np.sin(V*5))%1.)<.34)&(np.abs(U)<.84),v-.34,v+.08))
    for y0,s in((MY-11,1),(MY+11,-1)):
        for x in range(-2,W+6,9):
            for q in(-2,2):cv2.line(im,(x+q,y0+4*s),(x+q+s,MY-s),(206,140,110),1)
            M.blob(im,x,y0,4.2,4.2,hx('8a4a10 c47a22 eeac40 ffd67c fff4c8'),(56,24,20))
    return im
DBG=doorbg()
def door(im,i,on,block=0.,t=0.):
    p=hx(PALS[i]);x=DX[i];g=hx('20242e 343a46 4e5664 6e7888 929cac bcc6d0') if block>=1 else p
    for s in(-1,1):
        M.blob(im,x+s*13,MY-1,9,27,g,(16,6,18),rot=s*.10);M.blob(im,x+s*17,MY-30,8,10,g,(16,6,18),rot=s*.35)
    im[MY-26:MY+24,x-4:x+5]=(20,8,20);k=im[MY-26:MY+24,x-3:x+4]
    k[:]=np.array(p[4] if on else (30,12,28))
    if on:
        for y in range(MY-24,MY+22,6):o=int((t*50)%6);im[y+o:y+o+2,x-3:x+4]=(255,255,240)
def signal(im,i,t,on):
    if not on:return
    c=tuple(int(v) for v in hx(PALS[i])[3]);x=DX[i]
    for j in range(5):
        p=((t*1.1+j/5+i*.13)%1);y=int(MY+30+p*150);w=int(5+9*p)
        if BT[y%8,x%8]>-1:cv2.ellipse(im,(x,y),(w,4),0,20,160,c,2);cv2.ellipse(im,(x,y-1),(w,4),0,20,160,(255,250,230),1)
def _anti():
    im=np.zeros((41,41,3),np.uint8);im[:]=(1,2,3);M.blob(im,20,20,12,12,hx('5a6a86 8ea2c0 c4d4e6 eef6fc ffffff'),(14,20,40));M.blob(im,20,29,9,6,hx('123a7a 1e5cb4 3a88e0 84bef8 dcf0ff'),(10,20,50));a=(im!=(1,2,3)).any(-1);return np.dstack([im,a*255]).astype(np.uint8)
ANT=_anti();ANTs=ball(4.2,'2a4a86 4a78c0 9cc0ea e4f2fe ffffff',(12,20,44))
def capsule(im,x,y,rot,sc=1.,open_=0.):
    m=int(30*sc+open_+4);x0,y0=max(0,int(x)-m),max(0,int(y)-m);q=im[y0:max(y0,int(y)+m),x0:max(x0,int(x)+m)]
    if q.size:_caps(q,x-x0,y-y0,rot,sc,open_)
def _caps(im,x,y,rot,sc,open_):
    """a two colour capsule, drawn at any size"""
    c,s=math.cos(rot),math.sin(rot);R=15*sc;L=26*sc;U=(_X[:im.shape[0],:im.shape[1]]-x)*c+(_Y[:im.shape[0],:im.shape[1]]-y)*s;V=-(_X[:im.shape[0],:im.shape[1]]-x)*s+(_Y[:im.shape[0],:im.shape[1]]-y)*c
    for sg,p in((-1,hx('0e2c66 184a9a 2a70cc 5a9cec a8d0fc eaf6ff')),(1,hx('6a7890 9cacc0 ccd8e4 ecf4f8 ffffff ffffff'))):
        u=U*sg-open_;r=R*(1 if sg<0 else .94);q=np.where(u<L-R,np.where(u<0,9,np.abs(V)/r),np.hypot(u-(L-R),V)/r)if False else np.where(u<0,9.,np.hypot(np.clip(u-(L-R),0,None),V)/r);n=(V*c+0*U)/r;hh=-(V*c-0)/r;v=.52+.40*(-(V*c+U*s*0)/r)*1.+.0;v=.55+.42*np.clip(-(V*(c if abs(c)>.3 else 1))/r,-1,1)-.10*np.clip(u/L,0,1);a=q<1;w=ramp(np.clip(v,0,.99),p,.6);e=(q>=1)&(q<1+1.7/r);im[e]=(12,16,34);im[a]=w[a];b=a&(np.abs(V/r+.55*(1 if c>0 else -1))<.10)&(u>3*sc)&(u<L-R*.8);im[b]=(255,255,255)
        if open_<.5:im[a&(u<1.6)]=(30,40,70)
def _doors(on0):
    im=DBG.copy()
    for i in range(4):door(im,i,not(i==0 and not on0),0.,0.)
    return im
DOORS=[_doors(True),_doors(False)]
def door_scene(t,blk,fall,hits=True):
    """four doors, four messengers. fall 0..1 antihistamine on its way to door 0"""
    b=blk>=1;im=DOORS[int(b)].copy()
    for i in range(4):
        on=not(i==0 and b);signal(im,i,t,on)
        if on:
            im[MY-26:MY+24,DX[i]-3:DX[i]+4]=hx(PALS[i])[4]
            for y in range(MY-24,MY+18,6):q=int((t*50)%6);im[y+q:y+q+2,DX[i]-3:DX[i]+4]=(255,255,240)
    r0=np.random.default_rng(5)
    for i in range(4):
        for j in range(5):
            p=((t*.55+j/5+i*.21)%1);x0=DX[i]+r0.uniform(-46,46);y=lp(-14,MY-44,p);x=lp(x0,DX[i],p**1.6)
            if i==0 and blk>0 and p>.72:
                w=(p-.72)/.28;x=DX[0]+(-1 if j%2 else 1)*w*58;y=lp(MY-112,MY-60,math.sin(math.pi*min(1,w*1.0+.25))*.0+.35)-math.sin(math.pi*w)*34+w*22
            fly(im,MED[i][3 if p>.35 else 2],x,y)
    if fall>0:
        x,y=lp(150,DX[0],ss(fall,0,1)),lp(40,MY-38,fall**1.5);fly(im,ANT,DX[0] if b else x,MY-38 if b else y)
    return im
# ---------- her hand on the sheet
_hs=ROOM[226:526].copy();_Y2=np.arange(226,520)[:,None];_hs=ROOM[226:520];SKM=np.zeros((H,W),bool);_am,_mm=S.BK['hand'];_mm=np.roll(_mm,17,1);_mm[:,:17]=False;SKM[226:520]=_mm[:294];SKM=cv2.erode(SKM.astype(np.uint8),np.ones((5,5)))>0
HN=noise(H,W,7.5,31)+.35*noise(H,W,3,32);WHL=hx('8c2a30 b03e44 d25a58 ea8074 f8a894 fccab4');ROOMg=ROOM.astype(float)@np.array([.3,.59,.11])/255
def room(t,hive=0.,bp=(118,72),bad=False,pale=0.):
    im=ROOM.copy()
    if pale>0:k=SKM;im[k]=np.clip(ROOM[k]*(1-.4*pale)+ROOMg[k][:,None]*np.array([236,230,240])*.4*pale,0,255)
    if hive>0:
        th=lp(2.4,.62,hive);k=SKM&(HN>th);e=SKM&(HN>th-.28)&~k;im[e]=(im[e]*.5+np.array([206,44,50])*.5).astype(np.uint8);w=ramp(np.clip(ROOMg*.75+.05+.25*np.clip(HN-th,0,1),0,.99),WHL,.6);im[k]=w[k]
    x0,y0,x1,y1=S.MONB;im[y0:y1+1,x0:x1+1]=(6,18,22);im[y0:y1+1:9,x0:x1+1]=(10,36,40);im[y0:y1+1,x0:x1+1:9]=(10,36,40);col=(255,74,88) if bad else (70,240,170);f=2.5 if bad else 1.35
    amp=9*cl((bp[0]-40)/80)
    pts=np.array([(x0+3+i,int(y0+17-amp*(math.exp(-(((t-i/60)*f)%1-.25)**2/.012)+.4*math.exp(-(((t-i/60)*f)%1-.55)**2/.01))+3)) for i in range(x1-x0-5)],np.int32);cv2.polylines(im,[pts],False,tuple(int(c*.4) for c in col),3);cv2.polylines(im,[pts],False,col,1);txt(im,(x0+4,y0+27),'PRESSURE',SK,(150,220,240));txt(im,(x1-3,y1-14),f'{bp[0]}/{bp[1]}',VT(32),col,'rm');return im
# ---------- thigh
def sheetbg():
    v=np.full((H,W),.42);
    for i,(x0,sl,am,wd) in enumerate(((20,.35,.30,16),(78,-.25,.26,12),(210,.12,.30,18),(256,-.3,.24,13),(290,.3,.30,17),(230,.5,.16,9))):q=(_X-x0-sl*(_Y-260)-10*np.sin(_Y/47+i))/wd;v+=am*np.exp(-q*q)-am*.9*np.exp(-(q-1.5)**2)
    return ramp(np.clip(v+.02*noise(H,W,1,2),0,.99),hx('04363a 07504f 0c6b66 14877f 23a598 55c9b8 a4ecdc'),.7)
SHB=sheetbg();TH,THM=BD['thigh'];TG=(165,236)
def thigh(t,x,pl,ring=1.):
    im=SHB.copy();m=np.zeros((H,W),bool);A=np.float32([[1,0,-18],[0,1,-10]]);a=cv2.warpAffine(TH,A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);m=cv2.warpAffine(THM.astype(np.uint8),A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE)>0
    s=np.roll(np.roll(m,9,0),8,1)&~m;im[s]=(im[s]*.42).astype(np.uint8);im[m]=a[m]
    if ring>0:
        for j in range(2):
            p=(t*1.3+j*.5)%1;R=int(lp(30,8,p));cv2.ellipse(im,TG,(int(R*.8),R),0,0,360,(20,14,30),4);cv2.ellipse(im,TG,(int(R*.8),R),0,0,360,(255,206,70),2)
        cv2.circle(im,TG,4,(20,14,30),-1);cv2.circle(im,TG,3,(255,240,170),-1)
    if x<340:syringe(im,int(x),TG[1],pl)
    return im
def layers():
    im=np.zeros((H,W,3),np.uint8);w=5*np.sin(_Y/38)+3*np.sin(_Y/17+1);mu=np.rot90(IA[:300,:300].copy(),1);im[:]=(10,12,20)
    # muscle bundles running down the thigh
    b=(_X+6*np.sin(_Y/60)+3*np.sin(_Y/23+1));n=np.floor(b/17);u=b/17-n;r=np.random.default_rng(3);off=r.uniform(0,40,80)[(n+20).astype(int)];s=(_Y+off)%15;v=.26+.52*np.sin(np.pi*np.clip(u,0,1))**.7-.22*(u-.5)-.17*(s<2)+.09*((s>5)&(s<10))+.05*noise(H,W,1.3,4,1)+r.uniform(-.06,.06,80)[(n+20).astype(int)];im[:]=ramp(np.clip(v,0,.99),M.MUS,.7);im[u<.07]=(52,10,26)
    fa=106+w;sk=146+w*.8;cl_=166+w*.5;ou=184+w*.4
    f,_,_=cells(H,W,17,15,hx('8a5a18 b8842c dcb04c f2d078 fce8a8 fff8d8'),(120,70,24),4,jit=.3);k=_X>fa;im[k]=f[k];im[np.abs(_X-fa)<1.6]=(250,196,180);im[np.abs(_X-fa-2.2)<.8]=(90,24,40)
    v=.55+.10*np.sin(_X*1.1+np.sin(_Y/6)*2)+.05*noise(H,W,2,5)+.012*(_X-sk);d=ramp(np.clip(v,0,.99),hx('8a3a34 b45a48 d47e62 ecA684 fccaa8 ffe8d0'.lower()),.8);k=_X>sk;im[k]=d[k];im[np.abs(_X-sk)<.9]=(96,34,36);k=(_X>cl_-6+1.8*np.sin(_Y/2.6))&(_X<cl_);im[k]=(166,84,64);k=(_X>cl_-1.5)&(_X<cl_+.5);im[k]=(255,226,200)
    v=.45+.16*(((_X.astype(int)//3)+(_Y.astype(int)//3))%2)+.12*np.sin(_Y/2.2)*0-.02*(_X-cl_-9);c=ramp(np.clip(v,0,.99),hx('1c1e2e 2e334e 48527a 6a78a4 94a2cc c4d0ee'),.6);k=_X>cl_+1;im[k]=c[k];im[np.abs(_X-cl_-1)<.9]=(18,18,30)
    k=_X>ou;im[k]=ramp(np.clip(.30+.08*noise(H,W,12,3)+.2*(1-_Y/H),0,.99),hx('0d1119 151b26 212a37 34404f'),.9)[k];im[np.abs(_X-ou)<1.2]=(14,14,24)
    for x,y in((40,120),(70,330),(24,410),(84,60)):M.blob(im,x,y,7,7,hx('5a0c18 8c1a24 c03034 e8604e ffa88a'),(40,6,14));M.blob(im,x,y,3.6,3.6,hx('2a0408 4a0a12 7a1420'),(255,190,170))
    return im
LAY=layers()
def section(t,q,pl):
    """q 0..1 needle goes in ; pl 0..1 dose given"""
    im=LAY.copy();ny=232;tip=int(lp(250,66,q));hub=tip+120
    if pl>0:
        r=np.random.default_rng(9)
        for i in range(int(90*pl)):
            a,R=r.uniform(0,6.28),78*math.sqrt(r.uniform())*pl**.6;x,y=tip-6+R*math.cos(a)*.8+2*math.sin(t*3+i),ny+R*math.sin(a)*1.15
            if x<104:fly(im,ADR[i%3],x,y)
    im[ny-3:ny+4,max(0,tip+8):hub]=(30,34,48);im[ny-2:ny+3,max(0,tip+8):hub]=(176,190,204);im[ny-2:ny,max(0,tip+8):hub]=(248,252,255);cv2.fillPoly(im,[np.array([(tip,ny+3),(tip+9,ny-3),(tip+9,ny+3)],np.int32)],(214,224,232));cv2.polylines(im,[np.array([(tip,ny+3),(tip+9,ny-3),(tip+9,ny+3)],np.int32)],True,(30,34,48),1)
    if hub<330:syringe(im,hub+14,ny,pl);im[ny-3:ny+4,tip+10:hub-0]=im[ny-3:ny+4,tip+10:hub-0]
    return im
# ---------- lay her flat
def wardbg():
    im=ROOM.copy();im[232:]=im[200:201];J=ROOM[170:226];
    for y in range(226,400,50):im[y:y+50]=J[:50]
    k=_Y>392;im[k]=ramp(np.clip(.62-.30*(_Y-392)/130+.02*noise(H,W,1,3),0,.99),hx('4a4a5a 666a7a 868c9a a6aeb8 c4ccd2 dfe6e8'),.8)[k];im[392:395]=(70,74,88);im[384:392]=(150,164,172);im[383]=(60,64,78)
    I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(26,26,40);d.ellipse((20,440,284,462),fill=(96,100,116))
    d.rectangle((14,340,288,352),fill=(176,188,198),outline=ol);d.line((15,342,287,342),fill=(244,250,252))
    for x in(44,250):d.rectangle((x,352,x+7,432),fill=(150,162,174),outline=ol);d.line((x+2,353,x+2,431),fill=(232,240,244));d.ellipse((x-5,430,x+12,447),fill=(44,46,60),outline=ol);d.ellipse((x,435,x+7,442),fill=(150,160,172))
    d.line((50,428,254,360),fill=ol,width=5);d.line((50,428,254,360),fill=(160,172,184),width=2);d.line((254,428,50,360),fill=ol,width=5);d.line((254,428,50,360),fill=(176,188,198),width=2);im=np.array(I);return im
WARD=wardbg()
def ward(t,k,bp=(78,48),bad=True):
    """k 0 sitting .. 1 flat with the legs up"""
    im=WARD.copy();x0,y0,x1,y1=S.MONB;R_=room(t,0,bp,bad);im[y0-6:y1+16,x0-6:x1+8]=R_[y0-6:y1+16,x0-6:x1+8]
    I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(26,26,40);a=math.radians(52*(1-k));hx_,hy=150,338
    # mattress: seat part, back part (hinged), wedge under the legs
    def slab(x0,y0,ang,L,th):
        c,s=math.cos(ang),math.sin(ang);p=[(x0,y0),(x0-L*c,y0-L*s),(x0-L*c+th*-s*-1*0-th*s*-1*0,y0-L*s),(x0,y0)];n=(-s*th*-1,-c*th);q=[(x0,y0),(x0-L*c,y0-L*s),(x0-L*c+s*th,y0-L*s-c*th),(x0+s*th,y0-c*th)];d.polygon(q,fill=(20,120,116),outline=ol);d.line([q[2],q[3]],fill=(150,240,224),width=2);d.line([((q[0][0]+q[3][0])/2,(q[0][1]+q[3][1])/2),((q[1][0]+q[2][0])/2,(q[1][1]+q[2][1])/2)],fill=(12,84,84))
    d.rectangle((146,322,286,340),fill=(20,120,116),outline=ol);d.line((147,323,285,323),fill=(150,240,224),width=2);d.line((147,332,285,332),fill=(12,84,84));slab(150,340,a,130,18)
    if k>.05:
        h=int(30*k);d.polygon([(196,322),(284,322),(284,322-h)],fill=(214,226,232),outline=ol);d.line((198,321,283,323-h),fill=(255,255,255),width=2)
    im=np.array(I);a_,m=BD['body'][int(round(k*11))];oy=int(OY[int(round(k*11))]);h=a_.shape[0];q=im[oy:oy+h];q[m]=a_[m];return im
def _oy():
    o=[]
    for a_,m in BD['body']:
        ys=np.nonzero(m[:,120:190].any(1))[0];o.append(326-ys.max())
    return o
OY=_oy()
# ---------- wall clock for "hours later"
def clock(v,cx,cy,R,h):
    d=np.hypot(_X[:VH,:VW]-cx,_Y[:VH,:VW]-cy);v[d<R+5]=(16,14,24);v[d<R+3]=(150,164,172);v[d<R]=CREAM[d<R];k=(d<R)&(d>R-4)&(BT[:VH,:VW]<.4);v[k]=(206,196,176)
    for i in range(12):a=i*math.pi/6;cv2.line(v,(int(cx+(R-3)*math.sin(a)),int(cy-(R-3)*math.cos(a))),(int(cx+(R-(11 if i%3==0 else 7))*math.sin(a)),int(cy-(R-(11 if i%3==0 else 7))*math.cos(a))),(30,26,40),2 if i%3==0 else 1)
    for L,a,w,c in((R*.52,h*math.pi/6,4,(30,26,40)),(R*.80,h*2*math.pi,2,(30,26,40))):cv2.line(v,(cx,cy),(int(cx+L*math.sin(a)),int(cy-L*math.cos(a))),c,w)
    cv2.circle(v,(cx,cy),3,(224,60,70),-1)
exec(open('/home/claude/px/vid/anaphylaxis/story.py').read())
if __name__=='__main__':main('anaphylaxis',frame,DUR,sys.argv)
