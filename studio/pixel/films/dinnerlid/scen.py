"""places of the film: her kitchen through one day, the eye socket from the side, the nerve-muscle gap"""
from facem import *
Yg,Xg=np.mgrid[0:H,0:W].astype(float);BB=np.tile(B8,(H//8+1,W//8+1))[:H,:W];BB5=BB+.5
def rmp(v,s,d=.9):return ramp(np.clip(v,0,.999),hx(s) if isinstance(s,str) else s,d)
def light(im,m):return np.clip(im*np.array(m),0,255).astype(np.uint8)
def add(im,k,c,a=.5):im[k]=np.clip(im[k]*(1-a*.5)+np.array(c)*a,0,255).astype(np.uint8)
def pline(im,pts,c,w=1):cv2.polylines(im,[np.round(pts).astype(np.int32)],False,c,w)
# ================================================= kitchen
WX0,WX1,WY0,WY1=14,104,30,196      # window
CKX,CKY,CKR=224,74,31
def _wall():
    n=noise(H,W,14,3);v=.62+.05*n-.0007*(Yg-60)-.0010*(Xg-60);im=rmp(v,'6a4a44 8c6454 b08468 cca47e e2c298 f2dab2 fbebca')
    k=Yg>214;u,w=Xg%26,(Yg-214)%26;t=.60+.10*noise(H,W,20,8)-.10*((Xg//26+(Yg-214)//26)%2)+.10*(u<3)+.10*(w<3)-.16*(u>23)-.16*(w>23);q=rmp(t,'16383c 235258 34706f 4c8f88 74b0a4 a4cfc0 d6ece0');im[k]=q[k];im[(k&((u<1)|(w<1)))]=(30,58,60);im[210:216]=(236,214,176);im[216:218]=(70,44,40)
    I=Image.fromarray(im);d=ImageDraw.Draw(I);d.rectangle((186,150,300,158),fill=(150,92,56),outline=(40,20,18));d.rectangle((187,151,299,152),fill=(208,146,92))   # shelf with jars
    for x,w,h,c in((192,16,26,(206,86,64)),(212,18,32,(228,184,76)),(234,14,22,(96,150,110)),(252,20,30,(170,110,150)),(276,16,24,(214,140,70))):
        d.rectangle((x,150-h,x+w,149),fill=c,outline=(40,20,18));d.rectangle((x+2,152-h,x+4,146),fill=tuple(min(255,q+60) for q in c));d.rectangle((x+w-4,152-h,x+w-2,147),fill=tuple(int(q*.6) for q in c));d.rectangle((x-1,146-h,x+w+1,150-h),fill=(236,222,190),outline=(40,20,18))
    d.rectangle((WX0-7,WY0-7,WX1+7,WY1+7),fill=(240,226,196),outline=(50,28,26));d.rectangle((WX0-12,WY1+6,WX1+12,WY1+13),fill=(246,234,208),outline=(50,28,26));return np.array(I)
WALL=_wall();WIN=(slice(WY0,WY1),slice(WX0,WX1))
def _sky(p,seed):
    h,w=WY1-WY0,WX1-WX0;y,x=np.mgrid[0:h,0:w].astype(float);n=noise(h,w,(9),seed);return rmp(.10+.78*y/h+.05*n,p),y,x
def _town(im,col,lit,f):
    r=np.random.default_rng(7);h,w=im.shape[:2];x=-3
    while x<w:
        bw=int(r.integers(10,20));bh=int(r.integers(22,62));a=max(0,x);im[h-bh:,a:x+bw]=col;im[h-bh:,a:a+1]=tuple(min(255,q+22) for q in col)
        for yy in range(h-bh+4,h-2,6):
            for xx in range(a+3,min(w,x+bw)-2,4):
                if r.random()<f:im[yy:yy+3,xx:xx+2]=lit
        x+=bw+int(r.integers(0,3))
    return im
SKY=[]
for p,c,l,f in(('6fb4e4 94cbea bcdfec e4eedc fff0c4 ffe2a0',(150,170,190),(206,222,230),.5),('4c98dc 6cb2e8 94caf0 bce0f4 dceef4 eef6f4',(130,156,180),(190,214,228),.5),('4a2c6a 80406e c05a62 ea8250 fcb45c ffde90',(70,40,72),(255,214,130),.35),('04081e 0a1232 121e4a 1e2e62 2e4078 3c508a',(16,18,44),(255,208,112),.42)):
    a,y,x=_sky(p,5);SKY.append(_town(a,c,l,f))
def skyat(h):
    """hour of day -> window picture"""
    q=np.interp(h,[7,9,12,16,18,19.3,24],[0,.4,1,1.2,2,3,3]);i=min(2,int(q));k=q-i;a=SKY[i].copy();m=(np.tile(B8+.5,(22,13))[:a.shape[0],:a.shape[1]]<k);a[m]=SKY[i+1][m];yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]]
    s=(h-6.2)/12.4                                                      # sun crosses the window
    if 0<s<1.06:
        sx,sy=8+76*s,118-104*math.sin(math.pi*min(1,s));d=np.hypot(xx-sx,yy-sy);bb=np.tile(B8+.5,(22,13))[:a.shape[0],:a.shape[1]];kk=(bb<.75*(1-d/40))&(d<40);a[kk]=np.clip(a[kk]*.6+np.array([255,226,140])*.5,0,255);a[d<10]=(255,238,170);a[d<8]=(255,250,220)
    if h>18.8:
        d=np.hypot(xx-62,yy-34);a[d<9]=(236,236,214);a[np.hypot(xx-66,yy-31)<8]=SKY[3][34,62]
        for j in range(14):
            q_=np.random.default_rng(j);a[int(q_.integers(4,70)),int(q_.integers(2,86))]=(230,236,255)
    return a
def tone(h):
    p=np.array([[1.04,1.0,.92],[1.03,1.02,.99],[1.12,.84,.66],[.60,.56,.80]]);q=np.interp(h,[7,11,16,18,19.4],[0,1,1.2,2,3]);i=min(2,int(q));return p[i]*(1-q+i)+p[i+1]*(q-i)
def clock(im,x,y,r,h,blur=0.):
    d=np.hypot(Xg-x,Yg-y);k=d<r+5;im[(np.hypot(Xg-x-3,Yg-y-5)<r+5)&~k]=(im[(np.hypot(Xg-x-3,Yg-y-5)<r+5)&~k]*.6).astype(np.uint8);im[k]=(30,16,22);k=d<r+4;v=.55-.35*((Xg-x)+(Yg-y))/(2*r);im[k]=rmp(v,'5a1c22 8c2c2c c04a3c e4745a f8a888')[k];k=d<r;im[k]=(30,16,22);k=d<r-1;im[k]=rmp(.82-.10*((Xg-x)+(Yg-y))/r-.25*(d>r-4),'b8a488 d8c8a8 efe4c8 fbf6e4 ffffff')[k]
    for i in range(12):a=i*math.pi/6;R0=r-(8 if i%3==0 else 5);cv2.line(im,(int(round(x+R0*math.sin(a))),int(round(y-R0*math.cos(a)))),(int(round(x+(r-3)*math.sin(a))),int(round(y-(r-3)*math.cos(a)))),(40,24,34),2 if i%3==0 else 1)
    am=(h%1)*2*math.pi;ah=(h%12)/12*2*math.pi
    if blur>0:
        an=(np.arctan2(Xg-x,-(Yg-y))-am)%(2*math.pi);k=(d<r-5)&(an>2*math.pi-2.6*blur)&(BB5<.75*(an-(2*math.pi-2.6*blur))/(2.6*blur));im[k]=(224,96,74)
    for a,l,w,c in((ah,r*.52,4,(40,24,34)),(am,r*.80,3,(200,48,48))):cv2.line(im,(x,y),(int(round(x+l*math.sin(a))),int(round(y-l*math.cos(a)))),c,w)
    cv2.circle(im,(x,y),3,(40,24,34),-1)
def ellip(cx,cy,a,b):return ((Xg-cx)/a)**2+((Yg-cy)/b)**2
TB=332
def _table():
    im=np.zeros((H,W,3),np.uint8);m=Yg>TB+3*np.sin(Xg*.02);n=noise(H,W,1.2,4);u=(Xg-150)/(1+.0035*(Yg-TB));p=(np.floor(u/22)+np.floor((Yg-TB)/20))%2;v=.70+.03*n+.14*p-.10*(Yg-TB)/190-.10*(Yg<TB+5);im[:]=rmp(v,'5a3a4c 86586a b48a92 d8b8b0 f0dccc fdf4e6 ffffff');k=m&(p<1);im[k]=rmp(v+.05,'5a1c24 8a3034 b85048 da7a62 f0a688 fbd0b4')[k];im[(np.abs(Yg-TB-3*np.sin(Xg*.02))<1.2)]=(50,24,30);return im,m
TAB,TABM=_table()
def disc(im,cx,cy,a,b,pal,d=0.):k=ellip(cx,cy,a,b)<1;v=.62-.22*(Xg-cx)/a*.6-.2*(Yg-cy)/b+d;im[k]=rmp(v,pal)[k];return k
WHT='6a6884 9694ac bcbccc dcdce4 f2f2f4 ffffff'
def plate(im,cx,cy,a,b):
    k=(ellip(cx+5,cy+6,a,b)<1);im[k]=(im[k]*.55).astype(np.uint8);im[ellip(cx,cy+2,a+1,b+1)<1]=(40,24,34);disc(im,cx,cy,a,b,WHT);k=(ellip(cx,cy,a*.72,b*.70)<1)&(ellip(cx,cy-1,a*.70,b*.66)>1);im[k]=(150,148,170)
def glass(im,x,y,c='7a2a10 b04a18 dc7a28 f4a848 ffd88a'):
    k=(np.abs(Xg-x)<11-(Yg-y)*.06)&(Yg>y-16)&(Yg<y+14);v=.55-.03*(Xg-x)+.25*(np.abs(Xg-x+6)<1.5);im[(np.abs(Xg-x)<12.5-(Yg-y)*.06)&(Yg>y-21)&(Yg<y+16)]=(40,24,34);q=(np.abs(Xg-x)<11-(Yg-y)*.06)&(Yg>y-20)&(Yg<y+14);im[q]=(214,226,226);im[k]=rmp(v,c)[k];im[(ellip(x,y-15,10.5,3)<1)]=(255,214,140);im[q&(np.abs(Xg-x+7)<1)]=(255,255,250)
def _bf():
    """breakfast: eggs, bread, dates, tea"""
    im=TAB.copy();plate(im,196,364,46,19)
    for ex,ey in((184,360),(207,366)):disc(im,ex,ey,17,8,'b0a8a0 dcd6cc f6f2ea ffffff ffffff');disc(im,ex+1,ey-2,7,4.6,'c86a10 f09a1c ffc030 ffe070 fff4b0')
    for i in range(4):disc(im,170+i*5,372+i*1.6,6,3,'2a120a 4e2412 7a3c1c a86030 d0905c')
    glass(im,122,366);
    k=(ellip(58,366,38,15)<1);im[ellip(60,370,40,17)<1]=(60,30,34);disc(im,58,366,38,15,'5a3014 8a5424 b8803c dcac5c f2d088');
    for i in range(5):y0=360-i*3;disc(im,58+(i%2)*3-1,y0,27,9,'7a4418 a86a2c d09a50 ecc480 fbe4b4');k=(noise(H,W,1.4,20+i)>1.0)&(ellip(58+(i%2)*3-1,y0,25,8)<1);im[k]=(156,92,40)
    return im
def _dn():
    """dinner: soup, rice and chicken, water"""
    im=TAB.copy();plate(im,186,366,58,23);k=disc(im,186,361,42,15,'8a6020 b88a34 dcb458 f2d688 fdf0c0');q=k&(noise(H,W,.7,9)>.6);im[q]=(255,250,226);q=k&(noise(H,W,.8,12)<-1.3);im[q]=(190,90,30)
    im[ellip(182,352,25,12.5)<1]=(50,20,16);disc(im,182,351,24,11.5,'5a200c 8c3a14 bc5e20 dc8a38 f4bc6c ffe4a8');im[ellip(206,346,5,3.4)<1]=(50,30,26);im[ellip(206,346,4,2.6)<1]=(250,240,220)
    for i in range(7):disc(im,150+i*11,370+4*math.sin(i*2),4,2.4,'0c3a18 1c6428 3a9440 78c464 c0eca0')
    glass(im,112,362,'5a90b0 80b4cc a8d4e2 d0ecf2 f4fdff')
    im[ellip(50,372,37,17)<1]=(40,24,34);disc(im,50,370,36,16,'24486a 386a8e 5890b0 8cbcd0 cce8ec');disc(im,50,363,31,10,'8a2a10 b84818 dc6e28 f4984c ffc88a');
    for i in range(5):disc(im,34+i*8,362+3*math.sin(i*3),3,1.7,'c85a10 f0902c ffc870')
    return im
MEAL=(_bf(),_dn());BU=Face('bust');FC=Face('face');EYS=Face('eyes');ONE=Face('one')
def pend(im,on,x=150):
    """hanging lamp"""
    cv2.line(im,(x,0),(x,14),(30,18,22),2);k=(Yg>12)&(Yg<30)&(np.abs(Xg-x)<4+(Yg-12)*1.5);im[(Yg>11)&(Yg<32)&(np.abs(Xg-x)<6+(Yg-12)*1.5)]=(30,18,22);im[k]=rmp(.6-.012*(Xg-x),'5a3408 946014 cc9428 f0c050 ffe89a')[k]
    if on>0:
        d=np.hypot((Xg-x)*.62,Yg-34);q=(d<250)&(BB5<on*.40*(1-d/250));im[q]=np.clip(im[q]*1.18+np.array([44,26,2]),0,255).astype(np.uint8);im[ellip(x,31,16,4)<1]=(255,246,206)
def steam(im,x,y,t,n=3):
    for i in range(n):
        q=(t*.6+i/n)%1;pts=[(x+(i-1)*7+4*math.sin(j*.7+t*3+i*2),y-j*4-q*10) for j in range(8)];lay=np.zeros((H,W),np.uint8);pline(lay,pts,1,2);k=(lay>0)&(BB5<.5*math.sin(math.pi*q));add(im,k,(255,250,240),.6)
def kitchen(t,h,meal,o,blur=0.,smile=0.,worry=0.,gaze=(0,0),mouth=0.,brow=0.,up=0.,pour=None):
    im=WALL.copy();s=skyat(h);im[WIN]=s;im[WY0:WY1,57:61]=(240,226,196);im[WY0:WY1,61:62]=(120,84,70);im[108:112,WX0:WX1]=(240,226,196);im[112:113,WX0:WX1]=(120,84,70)
    nt=ss(h,17.2,19.2);tn=tone(h);bright=im[WIN].copy();im=light(im,tn);im[WIN]=bright
    if h<17:                       # a slab of sunlight slides over the wall
        a=(h-7)/10*120;k=(Yg>40)&(Yg<330)&(np.abs(Xg-(130+a*.7)+(Yg-60)*.35)<34)&(BB5<.45);add(im,k,(255,236,180),.32)
    clock(im,CKX,CKY,CKR,h,blur);dy=int(round(1.1*math.sin(t*1.9)+up));f=BU.face(o,gaze,worry,smile,brow,mouth=mouth);m=BU.m;ff=light(f,tn*np.array([1.06,1.03,1.0]) if nt<.5 else lerp3(tn*1.05,np.array([.98,.86,.80]),nt))
    ox,oy=-34,-26+dy;M=np.float32([[1,0,ox],[0,1,oy]]);a=cv2.warpAffine(ff,M,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);mm=cv2.warpAffine(m.astype(np.uint8),M,(W,H),flags=0)>0;sh=np.roll(np.roll(mm,9,1),7,0)&~mm;im[sh]=(im[sh]*.62).astype(np.uint8);im[mm]=a[mm]
    e=mm&~np.roll(mm,1,1);im[e]=(16,20,30)
    T_=light(MEAL[meal],tn if nt<.5 else (.95,.82,.74));im[TABM]=T_[TABM];pend(im,nt)
    if meal==0:steam(im,122,344,t)
    else:steam(im,184,336,t);steam(im,50,350,t+.4,2)
    return im
def lerp3(a,b,k):return a*(1-k)+b*k
# ------------- a wall behind the close-ups (blurred kitchen)
def _soft(h,meal):
    im=WALL.copy();im[WIN]=skyat(h);im=light(im,tone(h));s=cv2.resize(im,(38,65),interpolation=cv2.INTER_AREA);return ramp_img(cv2.resize(s,(W,H),interpolation=cv2.INTER_CUBIC))
def ramp_img(a):return np.clip(np.floor(a.astype(float)/16+BB[...,None]*.9+.0)*16+8,0,255).astype(np.uint8)
SOFT={7:_soft(8,0),19:_soft(20,1)}
def close(F,t,h,o,dy=0.,tn=None,**k):
    im=SOFT[7 if h<17 else 19].copy();a=F.face(o,**k);q=np.array([1.03,1.0,.95]) if h<17 else np.array([1.0,.88,.80]);a=light(a,q if tn is None else tn);d=int(round(dy+1.2*math.sin(t*1.9)));m=np.roll(F.m,d,0);a=np.roll(a,d,0);im[m]=a[m]
    if F.n=='face':e=m&~np.roll(m,1,1);im[e]=(16,20,30)
    return im
# ================================================= the gap between nerve and muscle
FR=[(64,302),(113,305),(162,303),(211,305),(260,302)];BK=[(89,274),(138,276),(187,276),(236,274)]     # wrist points of the hands
HD=[(x,y,1.,0) for x,y in FR]+[(x,y,.80,1) for x,y in BK];ORD=[5,6,7,8,0,1,2,3,4]
ALIVE=(1,3,4,5,7)
def surf(x):return 326-7*np.cos((x-58)/49*2*np.pi)
def _junc(kind=0):
    n1,n2,n3=noise(H,W,2.2,1),noise(H,W,12,2),noise(H,W,.8,3)
    im=rmp(.34+.10*n2+.05*n1+.28*np.exp(-((Yg-235)/50)**2),'020c14 04161f 08242e 0e3640 164a52 226066 34787a')
    r=np.random.default_rng(4)
    for i in range(26):   # fine mesh in the gap
        x=r.uniform(0,W);p=[(x+18*math.sin(j*.9+i)+j*r.uniform(-3,3),190+j*17) for j in range(8)];pline(im,p,(24,78,84),1)
    # nerve ending
    neck=np.abs(Xg-150)-(26+.0045*np.clip(Yg-0,0,99)**2*1.2);d=(np.sqrt(((Xg-150)/139)**2+((Yg-104)/88)**2)-1)*88+3.0*np.sin(Xg*.06)*(Yg>120);d2=np.where(Yg<70,np.minimum(d,neck),d);h=np.exp(-np.clip(-d2,0,99)/16.)
    k=d2<0;v=.40+.07*n2+.045*n1+.20*(-(Xg-150)/150*.6-(Yg-104)/100*.35)+.16*h;im[k]=rmp(v,'0c0a2e 181548 262464 3a3a88 5454aa 7678c8 a2a6e2 d4d6f8')[k]
    for i in range(9):   # threads running down from the axon
        x=126+i*6;p=bez([(x,-5),(x,40),(150+(x-150)*3.4,90),(150+(x-150)*4.2,150)],20);pline(im,p,(116,116,196),1);pline(im,p+[1,0],(30,28,84),1)
    for dd,c in((0,(18,8,40)),(-2.6,(196,200,250)),(-5.0,(70,70,150)),(-7.2,(170,174,236))):e=np.abs(d2-dd)<1.25;im[e]=c
    kk=(np.abs(d2+3.8)<4)&(((Xg*1.0+Yg*.6)%5)<1.4);im[kk]=(120,124,206)
    for x,y,a in((92,62,.5),(212,66,-.45),(150,86,.05)):   # mitochondria
        c,s=math.cos(a),math.sin(a);U,V=((Xg-x)*c+(Yg-y)*s)/27,(-(Xg-x)*s+(Yg-y)*c)/11;q=(np.abs(U)**2.4+np.abs(V)**2.4);im[q<1.18]=(40,12,30);vv=.55-.25*V-.12*U+.20*(np.sin(U*17+3*V)>.2)*(q<.78);im[q<1]=rmp(vv,'5a1a34 8c3040 bc5448 e08658 f6b878 ffe0ac')[q<1]
    for x in(52,101,150,199,248):   # places where the parcels open
        y0=np.interp(x,[52,101,150,199,248],[170,185,189,185,170]);q=(np.abs(Xg-x)<10)&(np.abs(Yg-y0+4)<3);im[q]=(24,10,46);q&=(Xg.astype(int)%4<2);im[q]=(240,120,190)
    # muscle: folded wall, then striped fibre
    S=surf(Xg);u=(Xg-58+24.5)%49-0.;fd=np.abs(u-0)*1.;fd=np.minimum(u,49-u);w=2.6+1.4*np.sin(Yg*.13);fold=(fd<w)&(Yg<S+44)&(Yg>S-2);tip=np.hypot(fd,Yg-S-44)<w+2.4;gap=fold|tip;body=(Yg>S)&~gap
    st=np.abs(((Yg+.10*Xg+2.2*np.sin(Xg*.05)+1.2*n2)%13)-6.5);v=.50+.07*n1+.05*n3-.20*(st>4.6)+.10*(st<1.4)-.0009*(Yg-330);v+=.10*np.exp(-np.clip(Yg-S,0,99)/9.);v=np.where(Yg<S+58,.50+.08*n1+.16*np.exp(-np.clip(Yg-S,0,99)/10.)-.10*np.exp(-fd/5.),v);im[body]=rmp(v,'2a040e 4c0a18 761424 a02430 c83c3a e4604c f68c6a ffbe98')[body]
    back=(Yg>S-24-4*np.cos((Xg-83)/49*2*np.pi)*-1)&(Yg<=S);v=.36+.07*n1+.18*np.exp(-np.clip(Yg-S+26,0,99)/7.);im[back]=rmp(v,'1c040e 3a0a1a 5e1428 842238 aa3a48 cc5c5c')[back];sb=S-24+4*np.cos((Xg-83)/49*2*np.pi);im[np.abs(Yg-sb)<1.1]=(236,150,140)
    a=np.zeros((H,W),bool);a[:]=body
    e=body&~(np.roll(body,1,0)&np.roll(body,1,1)&np.roll(body,-1,1));im[e]=(255,196,172);e2=np.roll(e,1,0)&body&~e;im[e2]=(150,40,48);im[gap&(Yg<S+50)&(Yg>S-1)]=rmp(.2+.05*n1,'08060e 1a0a18 34121e 4a1a26')[gap&(Yg<S+50)&(Yg>S-1)]
    for x,y,a in((78,404,.1),(214,418,-.08)):
        c,s=math.cos(a),math.sin(a);U,V=((Xg-x)*c+(Yg-y)*s)/24,(-(Xg-x)*s+(Yg-y)*c)/9;q=U*U+V*V;im[q<1.2]=(30,8,40);im[q<1]=rmp(.5-.3*V-.1*U+.1*n3,'2c1450 482474 6c3c98 9860bc c492dc')[q<1]
    return im,body&(Yg>S)
JUN,MUS=_junc();CUP=pickle.load(open(HERE+'a/cup.pkl','rb'))
def bead(im,x,y,r=4.6,g=1.):
    x,y=int(round(x)),int(round(y))
    if not(-9<x<W+9 and -9<y<H+9):return
    if g>0:
        a,b=max(0,y-12),max(0,x-12);z=im[a:y+13,b:x+13];d=np.hypot(Xg[a:y+13,b:x+13]-x,Yg[a:y+13,b:x+13]-y);k=(d<12)&(BB5[a:y+13,b:x+13]<.55*g*(1-d/12));z[k]=np.clip(z[k]*.6+np.array([255,190,60])*.5,0,255).astype(np.uint8)
    R=int(math.ceil(r));cv2.circle(im,(x,y),R,(60,26,6),-1);cv2.circle(im,(x,y),R-1,(238,156,28),-1);cv2.circle(im,(x-1,y-1),max(1,R-3),(255,214,84),-1);im[max(0,y-2):max(0,y),max(0,x-2):max(0,x)]=(255,252,220)
def hand_(im,i,close_=0.,gone=0.,lit=0.,sick=0.,t=0.,dx=0.,dy=0.):
    """one catching hand on its stalk; gone 0..1 crumbles"""
    x,y,s,b=HD[i];fl=1;x+=dx;y+=dy;n=len(CUP);c=CUP[int(round(cl(close_)*(n-1)))];a,m=c['im'],c['m']
    if fl<0:a,m=a[:,::-1],m[:,::-1]
    h,w=m.shape;ax=c['wr'][0] if fl>0 else w-1-c['wr'][0];ay=c['wr'][1]
    y+=1.2*math.sin(t*2.3+i*1.7);x+=1.0*math.sin(t*1.7+i*2.6);nw,nh=int(round(w*s)),int(round(h*s))
    if s!=1.:a=cv2.resize(a,(nw,nh),interpolation=0);m=cv2.resize(m.astype(np.uint8),(nw,nh),interpolation=0)>0
    X0,Y0=int(x-6*s),int(y+20*s);cv2.ellipse(im,(X0,Y0),(int(12*s),int(6*s)),0,0,360,(40,8,20),-1);cv2.ellipse(im,(X0,Y0),(int(10*s),int(5*s)),0,0,360,(96,24,42),-1)
    a=a.astype(float)
    if b:a=a*np.array([.72,.66,.82])
    if sick>0:g=(a@np.array([.3,.59,.11]))[...,None]*np.array([.80,.92,.62]);a=a*(1-sick)+g*sick
    if lit>0:a=a*(1+.12*lit)+np.array([70,44,0])*lit
    x0,y0=int(round(x-ax*s)),int(round(y-ay*s));m=m.copy()
    if gone>0:
        nz=noise(h,w,1.2,30+i)[:nh,:nw] if s==1. else cv2.resize(noise(h,w,1.2,30+i),(nw,nh),interpolation=0);yy=np.arange(nh)[:,None]/nh;thr=lp(-2.8,3.6,gone);cut_=(nz+1.6*(1-yy)*1.-.8)>-thr+.8;fall=m&(((nz+1.6*(1-yy)-.8)>-thr+.8)&((nz+1.6*(1-yy)-.8)<-thr+1.5));ys,xs=np.nonzero(fall)
        for j in range(0,len(ys),5):
            q=(ys[j]*7+xs[j]*13)%17/17;px,py=int(x0+xs[j]+(q-.5)*22*gone),int(y0+ys[j]+26*gone*q+6)
            if 1<px<W-3 and 1<py<H-3:im[py:py+2,px:px+2]=(np.clip(a[ys[j],xs[j]],0,255)).astype(np.uint8)
        m&=~cut_
        if gone>=1:m[:]=False
    ya,yb,xa,xb=max(0,y0),min(H,y0+nh),max(0,x0),min(W,x0+nw)
    if ya<yb and xa<xb:q=m[ya-y0:yb-y0,xa-x0:xb-x0];im[ya:yb,xa:xb][q]=np.clip(a,0,255).astype(np.uint8)[ya-y0:yb-y0,xa-x0:xb-x0][q]
    # collar in front of the stalk
    cv2.ellipse(im,(X0,Y0),(int(11*s),int(6*s)),0,-8,188,(40,8,20),int(max(3,6*s)));cv2.ellipse(im,(X0,Y0),(int(11*s),int(6*s)),0,-4,184,(176,58,62) if gone<1 else (92,30,44),int(max(2,4*s)));cv2.ellipse(im,(X0,Y0-1),(int(11*s),int(6*s)),0,90,170,(240,130,112) if gone<1 else (120,46,56),1)
def palm(i,t=0.):
    x,y,s,b=HD[i];fl=1;c=CUP[1];w=c['m'].shape[1];ax=c['wr'][0];return x+(c['pl'][0]-ax)*s*fl+1.0*math.sin(t*1.7+i*2.6),y+(c['pl'][1]-c['wr'][1])*s+1.2*math.sin(t*2.3+i*1.7)
def ygrec(im,x,y,rot,s=1.,sh=0.):
    """antibody"""
    c,sn=math.cos(rot),math.sin(rot);f=lambda a,b:(int(round(x+(a*c-b*sn)*s)),int(round(y+(a*sn+b*c)*s)))
    seg=[((0,0),(0,-13)),((0,0),(-9,10)),((0,0),(9,10))]
    for w,cc in((8,(16,30,6)),(6,(96,150,30)),(3,(176,226,70)),(1,(238,255,170))):
        for a,b in seg:o=-1 if w<4 else 0;p,q=f(*a),f(*b);cv2.line(im,(p[0]+o,p[1]+o),(q[0]+o,q[1]+o),cc,max(1,int(round(w*s))))
    for a in((-9,10),(9,10)):p=f(*a);cv2.circle(im,p,max(2,int(4*s)),(16,30,6),-1);cv2.circle(im,p,max(1,int(3*s)),(250,120,60),-1)
_vr=np.random.default_rng(11);VES=[]
while len(VES)<46:
    x,y=_vr.uniform(38,262),_vr.uniform(98,176)
    if ((x-150)/122)**2+((y-104)/70)**2<1 and all(np.hypot(x-a,y-b)>14 for a,b in VES):VES.append((x,y))
VES.sort(key=lambda p:-p[1])
def vesicles(im,t,store):
    n=int(round(len(VES)*store))
    for j,(x,y) in enumerate(VES[::-1]):
        if j>=n:break
        x+=1.6*math.sin(t*1.3+j);y+=1.4*math.cos(t*1.1+j*2);X,Y=int(round(x)),int(round(y));cv2.circle(im,(X,Y),7,(16,14,52),-1);cv2.circle(im,(X,Y),6,(150,190,240),-1);cv2.circle(im,(X,Y),5,(52,62,136),-1)
        for a,b in((-2,0),(1,-2),(1,2)):im[Y+b-1:Y+b+1,X+a-1:X+a+1]=(255,206,84)
        im[Y-5:Y-3,X-4:X-2]=(232,244,255)
FL=.42                      # flight time
def yrel(x):return float(np.interp(x,[52,101,150,199,248],[172,187,191,187,172]))
def junction(t,vol,alive=range(9),store=1.,gone=None,sick=None,flash_=0.,slow=1.,ring=False):
    """vol = list of (t0, hands that catch, places where a bead is dropped)"""
    im=JUN.copy();gone=gone or {};sick=sick or {}
    if flash_>0:
        w=(np.sin((Yg*.10-t*13))*.5+.5);k=MUS&(BB5<flash_*(.35+.55*w));im[k]=np.clip(im[k]*1.22+np.array([64,40,14]),0,255).astype(np.uint8)
    vesicles(im,t,store);cls={};lit={};B=[]
    for (t0,ca,mi) in vol:
        for z,(lst,ok) in enumerate(((ca,1),(mi,0))):
            for j,i in enumerate(lst):
                sx=[52,101,150,199,248][[0,1,2,3,4,0,1,3,4][i]];d0=t0+.035*((i*3)%7);q=(t-d0)/(FL*slow);X,Y=palm(i,t);
                if q<-.35:continue
                if q<0:      # parcel opening at the edge
                    r=int(3+6*(1+q/.35));y0=int(yrel(sx));cv2.circle(im,(sx,y0-4),r,(255,214,110),1)
                elif q<1:
                    k=q*q*.4+q*.6;x=lp(sx,X,k)+7*math.sin(q*math.pi)*(1 if i%2 else -1);y=lp(yrel(sx),Y,k)
                    for g in(1,2):kk=max(0,q-.07*g);im[int(lp(yrel(sx),Y,kk*kk*.4+kk*.6)):,:][:2,int(lp(sx,X,kk)+7*math.sin(kk*math.pi)*(1 if i%2 else -1)):][:,:2]=(255,196,70)
                    B.append((x,y,1.))
                    if ok and q>.55:cls[i]=(q-.55)/.45*.35
                elif ok and q<1+.75/slow+.1:
                    e=(q-1)*FL*slow;cls[i]=min(1,.35+e/.08) if e<.42 else max(0,1-(e-.42)/.14);lit[i]=max(0,1-e/.45)
                    if e<.45:B.append((X,Y,1-e/.5))
                elif not ok and q<2.4:      # nobody there: it sinks and fades
                    e=(q-1);yy=Y+30*e;r=int(5+13*min(1,e*1.6));
                    if e<1.1 and ring:cv2.circle(im,(int(X),int(Y+6)),r,(255,86,86),1 if e>.5 else 2)
                    if (int(t*30)%2 or e<.7):B.append((X+3*math.sin(e*5),yy,.5*max(0,1-e)))
    for i in ORD:
        g=gone.get(i,0. if i in alive else 1.);hand_(im,i,cls.get(i,0.),g,lit.get(i,0.),sick.get(i,0.),t)
        for (x,y,gl) in [b for b in B if i==ORD[-1]]:bead(im,x,y,5.6 if gl else 4,gl)
    return im
# ------------------------------------------------ score: lamps + how high the lid is
IBX=None
def inset(o,w=74,h=46):
    a=FC.face((o,1.));cx,cy=FC.px(0,0.,3.0);x0,y0=int(cx-w/2),int(cy-h/2);return a[y0:y0+h,x0:x0+w]
def lamps(v,x,y,n,need=4,tot=9,t=0.,dx=13):
    for i in range(tot):
        X=x+i*dx;on=i<n;cv2.circle(v,(X,y),6,(150,164,172),-1);cv2.circle(v,(X,y),5,(28,30,40),-1)
        if on:cv2.circle(v,(X,y),5,(232,146,26),-1);cv2.circle(v,(X-1,y-1),3,(255,214,84),-1);v[y-3:y-1,X-3:X-1]=(255,252,220)
    X=x+need*dx-dx//2-1;v[y-10:y+11,X:X+2]=(90,240,170) if n>=need or int(t*6)%2 else (255,80,90)
def hud(v,t,t0,n,o,tag='CAUGHT'):
    y=int(lp(-60,24,ss(t,t0,t0+.18)));x0,x1,h=12,258,48
    if y<2:return
    ok=n>=4 or n<0;nz_=n<0;n=max(0,n);v[y+3:y+h+3,x0+3:x1+3]=(6,6,10);v[y-1:y+h+1,x0-1:x1+1]=(150,164,172) if ok or int(t*8)%2 else (255,90,90);v[y:y+h,x0:x1]=(12,18,30);txt(v,(x0+8,y+5),tag,SK,(176,206,214));txt(v,(x0+88,y+5),'' if nz_ else 'ENOUGH' if ok else 'TOO FEW',SK,(90,240,170) if ok else (255,100,110));lamps(v,x0+16,y+30,n,t=t);q=inset(o,100,46);v[y+1:y+47,x1-101:x1-1]=q;v[y:y+h,x1-103:x1-101]=(150,164,172)
# ================================================= eye socket from the side (she looks left)
def _orbit(o):
    n1,n2,n3=noise(H,W,2,1),noise(H,W,10,2),noise(H,W,.8,3);im=rmp(.32+.08*n2,'060a1c 0c1430 142044 1e3058 2c426c');ol=(24,6,14)
    def fill(k,v,p):im[k]=rmp(v,p)[k]
    def tube(pts,r,p,s=.0,stripe=0):
        d,u=polyd(Xg,Yg,pts);R=r(u) if callable(r) else r;k=d<R;im[d<R+1.6]=ol;gy=(Yg-np.interp(Xg,[q[0] for q in sorted(map(tuple,pts))],[q[1] for q in sorted(map(tuple,pts))]))/np.maximum(R,1);fill(k,.60-.26*gy+.05*n1+s-(.12*(np.sin(gy*9+n1*.5)>.55) if stripe else 0),p);return k
    head=(Xg>np.interp(Yg,[0,60,120,150,175,200,235,262,300,340,420,520],[26,20,20,30,44,58,60,62,50,44,40,30]));fill(head,.56+.06*n1+.04*n2,'7a4a1a a8742c d09c44 ecc468 fbe39c fff4c8')   # fat
    c=cells(H,W,17,15,hx('8a5a1c b8842e dcae4a f2ce74 fce6a4 fff8d8'),(120,74,24),3)[0];im[head]=c[head]
    sk=head&(Xg<np.interp(Yg,[0,60,120,150,175,200,235,262,300,340,420,520],[26,20,20,30,44,58,60,62,50,44,40,30])+9);fill(sk,.66-.05*(Xg%7<1)+.05*n1,'86392c aa553c c87350 de9068 eeac82 f8c69e');e=head&~np.roll(head,1,1);im[e]=(60,20,16)
    for poly in([(38,-5),(34,80),(44,128),(70,148),(130,150),(210,160),(305,190),(305,-5)],[(62,330),(90,346),(160,344),(240,326),(305,304),(305,525),(60,525),(58,400)]):
        q=np.zeros((H,W),np.uint8);cv2.fillPoly(q,[np.array(poly,np.int32)],1);d=cv2.distanceTransform(q,cv2.DIST_L2,5);k=q>0;im[cv2.dilate(q,np.ones((5,5),np.uint8))>0]=ol;fill(k,.80-.05*n2+.05*n1-.10*(d<4)-(d>9)*(.18+.12*(np.abs(n1)<.35)),'4a3420 7a5c3a a68a60 ccb48a e8d6b0 f8eed4 ffffff')
    if 1:q=((Xg-72)/22)**2+((Yg-104)/26)**2;im[q<1.15]=ol;fill(q<1,.24+.05*n1,'0c0a18 1c1628 30243a 48344a')
    # brain above
    MR='3a0810 641420 942432 be3c40 dc6050 f08a70 fab89c'
    tube(bez([(300,232),(230,214),(170,184),(104,196)],30),lambda u:9-3*u,MR,-.06,1);tube(bez([(300,262),(230,300),(170,322),(108,306)],30),lambda u:9-3*u,MR,-.10,1);tube(bez([(305,250),(250,262),(210,262),(176,256)],20),11,'7a5a1c a8842e d0ac4c ecd080 fbecb8 fffbe4',-.02)
    # eyeball
    d=np.hypot(Xg-120,Yg-250);cor=np.hypot((Xg-82)*1.0,Yg-250);k=(d<63);im[(d<65.5)|((cor<29)&(Xg<82))]=ol;q=(cor<27)&(Xg<76);fill(q,.70-.01*(Yg-250)-.02*(27-cor),'3a6a8a 5a94b4 84bcd4 b4dcea e4f8fc');fill(k,.86-.0055*(Yg-250)-.12*np.clip((d-52)/10,0,1),'7a7084 a8a0ac cec8ca e8e4de faf8f2 ffffff');q=d<56;fill(q,.44+.06*n2-.004*(Yg-250)-.002*(Xg-120),'1a0c10 3c1418 6c2420 9c4430 c46e4c e29a74 f6c8a4');q=d<52;fill(q,.36+.05*n2+.25*np.exp(-((Xg-100)**2+(Yg-222)**2)/700),'081a34 103056 1c4a7a 3070a4 5a9cc8 9accea');q=q&(Xg<78);fill(q,.6+0*Xg,'5a94b4 84bcd4 b4dcea')
    for s in(-1,1):q=(np.abs(Xg-76-.10*np.abs(Yg-250))<3.2)&((Yg-250)*s>7)&((Yg-250)*s<34);im[q]=(120,66,28);im[q&(Xg<75)]=(190,122,58)
    q=((Xg-88)/9.5)**2+((Yg-250)/20)**2;im[q<1.2]=(30,40,60);fill(q<1,.62-.02*(Yg-250)-.03*(Xg-88),'7a9ab0 a8c4d2 d2e6ec f4fcfc ffffff')
    # lids: the upper one hangs on the lifting muscle
    ym=lp(262,222,o);lv=np.concatenate([bez([(300,214),(240,186),(176,160),(112,166)],24),bez([(112,166),(84,174),(66,190),(lp(58,64,o),ym-14)],12)]);tube(lv,lambda u:np.where(u<.62,8.5-2*u,np.clip(8.5-9*(u-.5),3.2,9)),'4a0a12 7c1826 b03038 d8504a f47c64 ffb090 ffdcc4',.06,1)
    x1=lp(50,60,o);up=np.array([(44,170),(50,186),(x1-5,ym-26),(x1-2,ym-4)]);d,u=polyd(Xg,Yg,bez(up,16));im[d<9.5]=ol;fill(d<8,.68-.03*(Xg-55)+.05*n1,'86392c aa553c c87350 de9068 eeac82 f8c69e fddcbc');d,u=polyd(Xg,Yg,np.array([(x1+4,ym-28),(x1+4,ym-5)]));fill(d<3,.75+0*Xg,'b8a08a e0d0b8 fbf4e2')
    for j in range(4):a=2.75-.12*j-(1-o)*.25;pline(im,bez([(x1-6+j,ym+2),(x1-14+j,ym+4+3*(1-o)),(x1-22+j*2,ym-3*o+8*(1-o))],8),(26,10,12),1)
    lw=bez([(46,330),(48,306),(58,290),(62,284)],14);d,u=polyd(Xg,Yg,lw);im[d<9.5]=ol;fill(d<8,.64-.03*(Xg-55)+.05*n1,'86392c aa553c c87350 de9068 eeac82 f8c69e fddcbc')
    return im
NV=bez([(305,268),(270,240),(250,214),(214,186)],40);NB=[bez([(236,204),(222,190),(206,178),(196,168)],10),bez([(228,198),(206,192),(186,180),(172,170)],10),bez([(244,210),(240,196),(236,188),(232,184)],8)]
ORB=[_orbit(q) for q in(0.,.25,.5,.75,1.)]
def orbit(t,o,pulse=1.,glow=0.):
    im=ORB[int(round(cl(o)*4))].copy()
    for p,w in[(NV,7)]+[(q,4) for q in NB]:
        for ww,c in((w+4,(40,22,4)),(w,(206,150,34)),(max(1,w-4),(255,226,120))):pline(im,p-[0,1 if ww<w else 0],c,ww)
    if glow>0:
        d,_=polyd(Xg,Yg,NV);k=(d<16)&(BB5<glow*.6*(1-d/16));im[k]=np.clip(im[k]*.6+np.array([255,240,150])*.5,0,255).astype(np.uint8)
    for j in range(3):
        q=(t*1.6+j/3)%1
        if pulse>0:
            p=NV[int(q*39)];bead2(im,p,6);
            if q>.7:
                for b in NB:z=b[int((q-.7)/.3*(len(b)-1))];bead2(im,z,4)
    return im
def bead2(im,p,r):
    x,y=int(p[0]),int(p[1]);d=np.hypot(Xg-x,Yg-y);k=(d<r*2.4)&(BB5<1-d/(r*2.4));im[k]=(255,250,190);im[d<r*.6]=(255,255,255)

# ================================================= ice, blood test, throat, hospital door
ICE=pickle.load(open(HERE+'a/ice.pkl','rb'))[0]
def _pack():
    h,w=84,112;y,x=np.mgrid[0:h,0:w].astype(float);u,v=(x-56)/50,(y-42)/34;d=np.abs(u)**3.2+np.abs(v)**3.2;m=d<1;im=np.zeros((h,w,3),np.uint8);n=noise(h,w,1.4,3);c=cells(h,w,19,17,hx('1c5c94 2e84bc 54acd8 8cd0ee c4ecfa f4fdff'),(20,64,110),8,jit=.36)[0];im[:]=c;k=np.clip((1-d)*3,0,1);e=(d>.80);im[e]=ramp(np.clip(.55-.25*v-.15*u+.04*n,0,.99),hx('124a86 1e6cae 3c94d0 74bcea b8e4fa'),.9)[e];g=(np.abs(u+v*.8+.55)<.10)&(d<.75);im[g]=np.clip(im[g]*.6+110,0,255);out=(d>=1)&(d<1.13);im[out]=(8,24,48);return im,m|out
PCK=_pack()
def rotput(im,a,m,ax,ay,x,y,sc,rot):
    A=cv2.getRotationMatrix2D((ax,ay),rot,sc);A[0,2]+=x-ax;A[1,2]+=y-ay;q=cv2.warpAffine(a,A,(W,H),flags=0);k=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;im[k]=q[k];return k
def ice(im,t,x,y,k,cold=0.):
    """k 0 away, 1 on the lid"""
    dx,dy=-150*(1-k),190*(1-k);X,Y=x+dx,y+dy+1.2*math.sin(t*1.9);A,m=PCK
    z=np.zeros_like(im);kk=rotput(z,A,m,56,42,X,Y,1.22,-12);sh=np.roll(np.roll(kk,6,0),4,1)&~kk;im[sh]=(im[sh]*.6).astype(np.uint8);im[kk]=z[kk]
    a,m2=ICE['im'],ICE['m'];z=np.zeros_like(im);kk=rotput(z,light(a,(1.,.90,.84)),m2,100,74,X+4,Y+12,1.62,-24);sh=np.roll(kk,5,0)&~kk;im[sh]=(im[sh]*.62).astype(np.uint8);im[kk]=z[kk]
    if cold>0:
        r=np.random.default_rng(5)
        for j in range(26):
            q=(t*r.uniform(.3,.7)+r.random())%1;px,py=int(X-58+r.random()*116+6*math.sin(t*2+j)),int(Y-50+q*110)
            if 1<px<W-3 and 1<py<H-3 and r.random()<cold:im[py:py+2,px:px+2]=(226,246,255)
def _tube():
    bg=rmp(.30+.08*noise(H,W,16,3)+.30*np.exp(-((Xg-120)**2+(Yg-220)**2)/16000),'0a1420 10222e 18343e 224a52 32666a 4c8684');im=bg.copy();x=(Xg-98)/30;m=(np.abs(x)<1)&(Yg>96)&(Yg<372+22*np.sqrt(np.clip(1-x*x,0,1))-14);o=(np.abs(Xg-98)<33)&(Yg>94)&(Yg<376+22*np.sqrt(np.clip(1-((Xg-98)/33)**2,0,1))-14);im[np.roll(np.roll(o,9,1),8,0)]=(im[np.roll(np.roll(o,9,1),8,0)]*.5).astype(np.uint8);im[o]=(14,20,30);sh=np.sqrt(np.clip(1-x*x,0,1))
    im[m]=rmp(.30+.4*sh-.2*x,'2c4650 4c6c78 7898a2 a8c4ca d8ecee')[m];q=m&(Yg>150);im[q]=rmp(.18+.55*sh-.22*x+.04*noise(H,W,2,5),'2a040c 520a18 86142a b4263a d8483e f08060')[q];q=m&(np.abs(Yg-150)<4);im[q]=(240,120,110);q=(np.abs(x+.62)<.10)&(Yg>104)&(Yg<362);im[q&(BB5<.8)]=(255,236,232);q=(np.abs(x-.78)<.05)&(Yg>110)&(Yg<350);im[q&(BB5<.4)]=(255,190,180)
    q=(np.abs(Xg-98)<38)&(np.abs(Yg-78)<26);im[(np.abs(Xg-98)<40)&(np.abs(Yg-78)<28)]=(14,20,30);im[q]=rmp(.62-.35*((Xg-98)/38)+.10*(np.abs(((Xg-98)%7)-3)<1.2),'5a3a08 8c6010 c08c20 e8b840 fce088 fff8d0')[q]
    q=m&(np.abs(Yg-250)<44)&(Xg<122);im[q]=rmp(.86-.2*x-.10*(np.abs(((Yg)%11)-5)<1)*(np.abs(Yg-262)<26),'8a8478 c0b8a6 e6dfcc fbf6e8 ffffff')[q];return im
TUBE=_tube()
def tube(t,k,neg=0.):
    """k = magnifier opens, neg 0..1 the slip of paper"""
    im=TUBE.copy()
    for j in range(9):yy=300+((j*37-t*16)%62);cv2.circle(im,(int(78+(j*29)%42),int(yy)),2,(250,120,110),-1)
    if k>0:
        cx,cy,R=194,172,int(68*k);d=np.hypot(Xg-cx,Yg-cy);im[(np.hypot(Xg-cx-5,Yg-cy-7)<R+5)&(d>R)]=(8,14,20);q=np.array([[118,262],[150,226]]);cv2.line(im,(112,322),(int(cx-R*.62),int(cy+R*.8)),(230,220,190),2);kk=d<R;im[d<R+5]=(16,12,20);im[d<R+4]=(214,176,96);im[d<R+1]=(16,12,20);im[kk]=rmp(.42+.08*noise(H,W,9,6)-.0024*(Yg-cy)-.0016*(Xg-cx),'3a0a14 641426 92283a bc4a4e dc7a68 f4ae92')[kk]
        z=im.copy()
        for j,(a,b,r) in enumerate(((-34,-26,.4),(20,-38,-.5),(34,14,.9),(-10,14,-.2),(-42,30,1.4),(10,48,2.6))):
            if neg<=j/6.5:ygrec(z,cx+a+3*math.sin(t*1.4+j),cy+b+3*math.cos(t*1.1+j*2),r+.25*math.sin(t*.9+j),1.15)
        im[kk]=z[kk]
    return im
XR=pickle.load(open(HERE+'a/xr.pkl','rb')) if os.path.exists(HERE+'a/xr.pkl') else None
def throat(t,q):
    a,m=XR['bust'];g=(a@np.array([.3,.59,.11]))/255.;im=rmp(.22+.06*noise(H,W,14,2),'060c1c 0a162c 10223e 183252 224668');b=rmp(.08+.62*g,'071830 0c2c50 124474 1c6298 3488bc 68b8dc b8ecfa');im[m]=b[m];e=m&~(np.roll(m,1,0)&np.roll(m,1,1)&np.roll(m,-1,1));im[e]=(120,220,250)
    L,lm=XR['lung'];s=1+.022*math.sin(t*7.5);A=cv2.getRotationMatrix2D((150,360),0,s);l=cv2.warpAffine(L,A,(W,H),flags=0);lm=cv2.warpAffine(lm.astype(np.uint8),A,(W,H),flags=0)>0;im[lm]=l[lm]
    p=np.array([(145,178),(147,206),(150,228),(150,262),(150,300),(150,372)],float);d,u=polyd(Xg,Yg,p);r=np.interp(u*5,[0,.8,1.6,2.3,3,5],[5,13,15,11,8,8]);z0=im.copy();k=d<r;im[d<r+2]=(24,6,14);im[k]=rmp(.62-.035*(Xg-150)+.05*noise(H,W,2,8),'5a1424 943044 c45a60 e48a80 f8bca8')[k];k=d<r-4;im[k]=rmp(.45+.18*np.sin((Xg-150)*1.1+np.sin(Yg*.1))-.02*(Xg-150),'3a0c1c 5c1a2c 86303e aa4a50')[k];im[lm]=l[lm]
    pts=bez([(146,196),(148,212),(150,232),(150,250)],30)
    i=9+2.2*math.sin(t*9);x,y=pts[int(i)];x+=0;r=11;cv2.circle(im,(int(x),int(y)),r+1,(50,20,8),-1);z=np.hypot(Xg-x,Yg-y)<r;im[z]=rmp(.62-.03*(Xg-x)-.03*(Yg-y)+.08*noise(H,W,1.5,7),'6a3a10 a86a24 d89c44 f4cc7c fff0bc')[z];R=(t*1.6)%1;cv2.circle(im,(int(x),int(y)),int(14+18*R),(255,90,80),2 if R<.5 else 1)
    return im,(int(x),int(y))
def door(t,k,q):
    """emergency entrance, doors slide apart"""
    n=noise(H,W,2,4);im=rmp(.40+.04*n-.0006*Yg-.12*((Yg%26)<1.5)-.10*(((Xg+13*((Yg//26)%2))%44)<1.5),'0c1226 141e38 1e2c4c 2a3e62 3a527a 506c94');gx=np.abs(Xg-150);fl=Yg>392
    im[fl]=rmp(.42+.05*n-.0012*(Yg-392)+.42*np.exp(-(gx/(60+np.clip(Yg-392,0,999)*.8))**2),'0a0e1c 161e30 283448 44586a 7a94a0 c4dcdc')[fl]
    k0=(gx<92)&(Yg>150)&(Yg<=394);im[(gx<98)&(Yg>144)&(Yg<=394)]=(16,20,32);im[(gx<96)&(Yg>146)&(Yg<=394)]=(150,164,178);im[k0]=(16,20,32);ins=(gx<90)&(Yg>152)&(Yg<=394);v=.72-.0012*(Yg-150)-.003*gx+.03*n;im[ins]=rmp(v,'3a6a78 5c94a0 8cbec4 c0e4e2 ecfcf6 ffffff')[ins]
    I=Image.fromarray(im);d=ImageDraw.Draw(I);d.polygon([(112,392),(188,392),(170,312),(130,312)],fill=(176,214,214));d.rectangle((128,214,172,312),fill=(120,170,180),outline=(50,90,104));d.rectangle((131,217,149,311),fill=(158,204,208));d.rectangle((151,217,169,311),fill=(158,204,208))
    for y in(168,184,200):d.rectangle((122+(y-168)//3,y,178-(y-168)//3,y+4),fill=(255,255,240))
    d.rectangle((84,300,116,340),fill=(70,120,140),outline=(20,40,56));d.rectangle((82,294,118,302),fill=(220,232,232),outline=(20,40,56))     # desk
    im[:]=np.array(I);o=int(70*k)
    for s in(-1,1):
        a,b=(150-90-o,150-1-o) if s<0 else (150+1+o,150+90+o);kk=(Xg>=a)&(Xg<=b)&(gx<90)&(Yg>152)&(Yg<=394);im[kk]=np.clip(im[kk]*.55+np.array([26,54,72]),0,255).astype(np.uint8);f=kk&((Xg<a+5)|(Xg>b-5)|(Yg<158)|(Yg>386)|(np.abs(Yg-280)<2));im[f]=(196,208,216);g=kk&(np.abs((Xg-a)-(Yg-152)*.25-10)<5)&(BB5<.4);im[g]=(220,244,250)
    im[92:140,40:260]=(16,8,14);bl=.86+.14*math.sin(t*18);im[95:137,43:257]=(int(206*bl),int(28*bl),int(44*bl));im[95:98,43:257]=(255,110,110);txt(im,(158,116),'EMERGENCY',VT(48),(255,250,244),'mm');im[112:120,50:62]=(255,250,244);im[106:126,54:58]=(255,250,244)
    d_=np.hypot(Xg-150,(Yg-116)*1.4);kk=(d_<190)&(BB5<.30*(1-d_/190));im[kk]=np.clip(im[kk]*.8+np.array([110,16,28]),0,255).astype(np.uint8);return im
