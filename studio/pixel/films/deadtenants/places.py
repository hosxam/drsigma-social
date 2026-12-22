"""his room, the ghost of a body, doctor and baby, the house, the washer, the tower of flats"""
from scen import *
sys.path.insert(0,'/home/claude/px/vid/deadtenants')
BY=pk('boy');DAD=pk('dad')
def winblock(d,x0,y0,x1,y1,seed,on=.35,cw=9,ch=12,lit_=(255,206,120),dk=(20,28,56)):
    r=np.random.default_rng(seed)
    for y in range(y0,y1-6,ch):
        for x in range(x0,x1-4,cw):d.rectangle((x,y,x+cw-5,y+ch-6),fill=lit_ if r.random()<on else dk)
def clock(im,cx,cy,r,t,h=2,mn=0,face='c'):
    I,d=ID_(im);ol=(12,10,20);d.ellipse((cx-r-4,cy-r-4,cx+r+4,cy+r+4),fill=ol);d.ellipse((cx-r-3,cy-r-3,cx+r+3,cy+r+3),fill=(150,96,40));d.ellipse((cx-r-2,cy-r-2,cx+r+1,cy+r+1),fill=(214,154,70));d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(238,230,206),outline=ol)
    for i in range(12):a=i*math.pi/6;q=r-(5 if i%3 else 8);d.line((cx+(r-2)*math.sin(a),cy-(r-2)*math.cos(a),cx+q*math.sin(a),cy-q*math.cos(a)),fill=(40,30,40),width=1 if i%3 else 2)
    for a,l,w,c in(((h+mn/60)*math.pi/6,r*.52,4,(30,22,34)),(mn*math.pi/30,r*.80,2,(30,22,34)),(int(t*2)*math.pi/30*.5+2.,r*.84,1,(220,50,60))):d.line((cx,cy,cx+l*math.sin(a),cy-l*math.cos(a)),fill=c,width=w)
    d.ellipse((cx-2,cy-2,cx+2,cy+2),fill=(30,22,34));im[:]=np.array(I)
def roomst():
    v=.36+.07*noise(H,W,22,4)+.05*(np.sin(X*.52)>.3)+.04*(np.sin(X*.26+.4)>.93)-.12*Y/H;im=ramp(np.clip(v,0,.99),hx('081418 0e2226 163238 20464c 2e5e62 44797a 6a9a94'),.9)
    I,d=ID_(im);ol=(8,8,16)
    # window: another block of flats, asleep
    d.rectangle((158,40,276,196),fill=ol);d.rectangle((162,44,272,192),fill=(14,20,50));r=np.random.default_rng(2)
    for _ in range(30):d.point((int(r.integers(163,271)),int(r.integers(45,110))),fill=(190,206,246))
    d.ellipse((232,54,256,78),fill=(248,240,212));d.ellipse((236,60,241,65),fill=(222,212,184));d.ellipse((246,66,250,70),fill=(222,212,184))
    d.rectangle((168,84,212,192),fill=(34,34,74),outline=ol);winblock(d,172,90,212,190,4,.22,9,13);d.rectangle((220,106,268,192),fill=(26,28,62),outline=ol);winblock(d,224,112,268,190,7,.2,9,13)
    for a in(158,214,272):d.rectangle((a,40,a+4,196),fill=(206,196,176),outline=ol)
    for a in(40,114,190):d.rectangle((158,a,276,a+4),fill=(206,196,176),outline=ol)
    d.rectangle((150,194,284,204),fill=(188,174,150),outline=ol)
    im=np.array(I)
    for x0,x1_ in((138,170),(264,300)):
        k=(X>=x0+3*np.sin(Y*.03))&(X<x1_+4*np.sin(Y*.025))&(Y>30)&(Y<222);vv=.45+.30*np.sin(X*.62+1.2*np.sin(Y*.02))+.05*noise(H,W,3,6);im[k]=ramp(np.clip(vv,0,.99),hx('2a0c14 4c1620 74262c 9c3c38 c05c4a dc8464'),.8)[k];e=k&~np.roll(k,1,1);im[e]=ol
    im[28:32,130:]=(176,120,60);im[27,130:]=ol;im[32,130:]=ol
    # bed: headboard, mattress, quilt
    I,d=ID_(im);d.rounded_rectangle((-20,296,34,470),8,fill=(96,54,34),outline=ol,width=2);d.rounded_rectangle((-20,304,26,470),6,fill=(134,78,46));
    im=np.array(I);k=(Y>388+4*np.sin(X*.05));im[k]=ramp(np.clip(.72-.004*(Y-388)+.06*noise(H,W,5,3)-.10*(np.abs((X+Y*.2)%46-23)<2),0,.99),hx('28324a 48546e 74809a a4aec2 ccd2de eef0f4'),.8)[k];im[k&(np.abs(Y-388-4*np.sin(X*.05))<1.2)]=ol
    k=(Y>404+6*np.sin(X*.045+1)+.10*X);q=np.clip(QLT.astype(int)*1.12+10,0,255).astype(np.uint8);im[k]=q[k];im[k&(np.abs(Y-404-6*np.sin(X*.045+1)-.10*X)<1.4)]=ol
    # bedside table and lamp on the left
    I,d=ID_(im);d.rectangle((8,300,74,312),fill=(150,92,54),outline=ol,width=2);d.rectangle((12,312,70,388),fill=(112,64,38),outline=ol,width=2);d.rectangle((18,320,64,348),fill=(134,80,46),outline=ol);d.ellipse((38,331,44,337),fill=(226,180,90),outline=ol);d.rectangle((18,354,64,382),fill=(134,80,46),outline=ol);d.ellipse((38,365,44,371),fill=(226,180,90),outline=ol)
    d.rectangle((20,296,62,300),fill=(60,110,130),outline=ol);d.rectangle((34,240,46,296),fill=(214,196,160),outline=ol);d.ellipse((28,262,52,297),fill=(92,150,146),outline=ol);d.ellipse((32,266,40,282),fill=(160,206,196))
    d.polygon([(24,190),(56,190),(74,244),(6,244)],fill=(255,222,140),outline=ol);d.polygon([(26,192),(38,192),(30,242),(9,242)],fill=(255,244,200));d.line((6,244,74,244),fill=(180,110,50),width=2);im=np.array(I)
    L=np.exp(-(((X-40)/120)**2+((Y-250)/130)**2));L=L+.55*np.exp(-(((X-40)/60)**2+((Y-120)/90)**2))*(Y<200);L=np.floor(np.clip(L,0,1.1)*9+BM*.9)/9;k=(im.astype(float)*(.50+.62*L[...,None])+np.array([88,50,8])*L[...,None]);shd=(X>6)&(X<74)&(Y>190)&(Y<245)&(np.abs(X-40)<17+(Y-190)*.33);k[shd]=im[shd];return np.clip(k,0,255).astype(np.uint8)
RM=roomst();_lb=np.exp(-(((np.arange(300)[None]-40)/190)**2+((np.arange(420)[:,None]-190)/240)**2))[...,None]
def blit(im,d,x,y,g=None,sh=True):
    a,m=d['im'],d['m'];h,w=m.shape;x,y=int(x),int(y);aa,bb=max(0,-x),max(0,-y);c,e=min(w,im.shape[1]-x),min(h,im.shape[0]-y);M_=np.zeros(im.shape[:2],bool);M_[y+bb:y+e,x+aa:x+c]=m[bb:e,aa:c]
    if sh:s=np.roll(M_,12,1)&~M_;s[:,:12]=False;im[s]=(im[s]*.6).astype(np.uint8)
    o=(cv2.dilate(M_.astype(np.uint8),np.ones((3,3)))>0)&~M_;im[o]=(12,8,16);z=im[y+bb:y+e,x+aa:x+c];q=m[bb:e,aa:c];s_=a[bb:e,aa:c]
    if g is not None:s_=np.clip(s_*(g[bb:e,aa:c] if isinstance(g,np.ndarray) and g.ndim==3 else np.array(g)),0,255).astype(np.uint8)
    z[q]=s_[q]
BG_=(.62+.60*_lb)*np.array([1.06,.98,.90])
def room(t,look=0,sp=2.2):
    im=RM.copy();clock(im,98,136,27,t);d=(BY['up'] if look else BY['scr'])[int(t*sp*6)%6];blit(im,d,18,118,BG_)
    r=np.random.default_rng(4)
    for i in range(16):x,y=int(20+(r.uniform(0,150)+t*5)%150),int(150+r.uniform(0,150)+5*math.sin(t+i));im[y,x]=(255,232,170)
    # window lights go on and off across the street
    return im
# ------------------------------------------------------------------ ghost of a body: neck down
GS=BY['stand'];_gm=GS['m'];_gh,_gw=_gm.shape;GX,GY=20,28
_g=(GS['im']@np.array([.3,.59,.11]))/255.;NECK=GY+102
def ghostst():
    v=.18+.08*noise(H,W,26,5)+.05*((X%20<1)|(Y%20<1))+.22*np.exp(-(((X-150)/110)**2+((Y-260)/210)**2));im=ramp(np.clip(v,0,.99),hx('04101c 08192c 0e263e 173a58 245474 3a7894'),.8)
    m=np.zeros((H,W),bool);g=np.zeros((H,W));m[GY:GY+_gh,GX:GX+_gw]=_gm;g[GY:GY+_gh,GX:GX+_gw]=_g;q=ramp(np.clip(g*1.15+.05,0,.99),hx('0c2c4c 16466e 246a94 3c92b8 6cbcd6 b0e4f0'),.8);im[m]=q[m];o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[o]=(150,236,250)
    w=ramp(np.clip(g*.75+.42,0,.99),hx('7a90a8 a2b6c8 c4d4e0 dfe9f0 f3f7fa ffffff'),.8);return im,m,w
GB,GM,GWH=ghostst()
def ghost(t,q,ring=True):
    """cream from the neck down as far as q 0..1"""
    im=GB.copy();y=lp(NECK,GY+_gh-14,q);k=GM&(Y>NECK+3*np.sin(X*.2))&(Y<y+5*np.sin(X*.11+t*3)+3*np.sin(X*.31));im[k]=GWH[k];r=np.random.default_rng(int(t*20)%7)
    if 0<q<1:
        e=GM&(np.abs(Y-y-5*np.sin(X*.11+t*3))<3);im[e]=(255,255,255)
        for _ in range(26):x,yy=int(r.uniform(60,240)),int(y+r.uniform(-4,16));im[yy:yy+2,x:x+2]=(230,244,255)
    if ring:
        x0,x1_=88,212;c=(255,214,96);im[NECK-1:NECK+1,x0-30:x1_+30:1][:, (np.arange(x1_-x0+60)+int(t*20))%8<5]=c
        for s,x in((1,x0-34),(-1,x1_+34)):cv2.fillPoly(im,[np.array([(x,NECK-6),(x+s*9,NECK),(x,NECK+6)])],c)
    sc=int((t*90)%520);im[sc:sc+1]=np.clip(im[sc:sc+1].astype(int)+40,0,255).astype(np.uint8);return im
# ------------------------------------------------------------------ the tube
def tube(t,sq=0.):
    """cream tube, pointing down left, squeezing a white worm"""
    im=TBG.copy();I=Image.new('RGBA',(300,420));d=ImageDraw.Draw(I);ol=(14,16,34,255)
    s=int(5*sq);d.polygon([(66+s,20),(234-s,20),(206-s//2,290),(94+s//2,290)],fill=(232,238,244,255),outline=ol);d.polygon([(74+s,24),(100+s,24),(112+s//2,286),(98+s//2,286)],fill=(255,255,255,255));d.polygon([(206-s,24),(226-s,24),(202-s//2,286),(190-s//2,286)],fill=(176,190,208,255))
    d.rectangle((64+s,4,236-s,24),fill=(196,206,220,255),outline=ol)
    for x in range(70+s,232-s,7):d.line((x,6,x,22),fill=(140,152,172,255))
    d.polygon([(74+s,118),(226-s,118),(218-s//2,206),(82+s//2,206)],fill=(28,142,140,255));d.polygon([(74+s,110),(226-s,110),(226-s,117),(74+s,117)],fill=(246,182,64,255))
    d.fontmode='1';d.text((150,140),'PERMETHRIN',font=VT(32),fill=(255,255,255,255),anchor='mm');d.text((150,172),'5% CREAM',font=VT(32),fill=(210,246,240,255),anchor='mm')
    d.polygon([(94+s//2,290),(206-s//2,290),(176,318),(124,318)],fill=(206,216,228,255),outline=ol);d.rectangle((128,318,172,344),fill=(28,142,140,255),outline=ol)
    for x in range(133,172,6):d.line((x,320,x,342),fill=(16,96,100,255))
    a=np.array(I);m=a[...,3]>0;put(im,a[...,:3],m,150,196+2*math.sin(t*3),1.,-6+1.5*math.sin(t*2.2))
    if sq>0:
        n=int(60*sq)
        for i in range(n):x,y=int(161+7*math.sin(i*.16+1)*min(1,i/20)),int(338+i*2.2);cv2.circle(im,(x,y),9,(120,134,160),-1)
        for i in range(n):x,y=int(161+7*math.sin(i*.16+1)*min(1,i/20)),int(338+i*2.2);cv2.circle(im,(x,y),7,(226,234,242),-1);cv2.circle(im,(x-2,y-1),4,(255,255,255),-1)
    return im
TBG=ramp(np.clip(.26+.10*noise(H,W,26,9)+.30*np.exp(-(((X-150)/120)**2+((Y-220)/160)**2)),0,.99),hx('0a1024 121c38 1e3050 2e4a6a 466c88 6c94a6'),.9)
# ------------------------------------------------------------------ doctor and baby
def _scarf(a):
    a=a.copy();y=np.arange(a.shape[0])[:,None];c=a.astype(int);ys=np.nonzero(a.any(-1).any(1))[0];g=c@np.array([.3,.59,.11])
    print(c[ys[0]+8:ys[0]+50:6].max((1)).tolist()) if 0 else 0;face=(y<ys[0]+90)&(c[...,0]>c[...,1]+22)&(g<128)&(c[...,0]>40);a[face]=np.clip(c*1.45+18,0,255).astype(np.uint8)[face];k=(y<ys[0]+90)&(c[...,0]>c[...,2]+9)&(c[...,0]>c[...,1]-8)&(g>128);a[k]=ramp(np.clip(g/255.,0,.99),hx('062010 0e3a1e 1a5a30 2c7c46 4c9c64 7cbc8c b4dcbc'),.6)[k];return a
DOC=[dict(im=_scarf(a),m=m) for a,m in pickle.load(open('/home/claude/px/vid/slowdoor/a/people.pkl','rb'))['doc']];BABY=pickle.load(open('/home/claude/px/vid/rhesus/assets_local/baby.pkl','rb'))
def clinic():
    v=.55+.06*noise(H,W,22,3)+.05*(np.sin(X*.26)>.96)-.16*Y/H;im=ramp(np.clip(v,0,.99),hx('123038 1c4850 2c666a 448684 6caaa0 a0ccba d2e8d4'),.9);I,d=ID_(im);ol=(10,20,28)
    d.rectangle((20,60,104,170),fill=(232,236,224),outline=ol,width=2);d.rectangle((26,66,98,164),fill=(250,250,240));
    for i in range(6):d.line((34,82+i*13,34+(56 if i%2 else 44),82+i*13),fill=(150,180,190),width=2)
    d.rectangle((-5,424,305,525),fill=(178,126,86),outline=ol,width=2);d.rectangle((-5,424,305,434),fill=(216,166,118));return np.array(I)
CLN=clinic();_mm=pickle.load(open('/home/claude/px/vid/saltykiss/assets_local/mom.pkl','rb'))
def _coat(d):
    a=d['im'].copy();c=a.astype(int);h,w=d['m'].shape;yy,xx=np.mgrid[0:h,0:w];k=d['pid']==2;g=c@np.array([.3,.59,.11])/255.;a[k]=ramp(np.clip(g*1.08+.10,0,.99),hx('2a3448 4c5a72 7888a0 a4b2c6 cad4e0 e6ecf2 f8fafc ffffff'),.6)[k]
    for w_,cc in((9,(12,14,26)),(6,(34,120,116)),(2,(120,214,200))):cv2.polylines(a,[np.array([(208,266),(204,296),(212,330),(232,352),(262,356),(284,340)],np.int32)],False,cc,w_)
    cv2.circle(a,(290,336),13,(12,14,26),-1);cv2.circle(a,(290,336),11,(196,206,220),-1);cv2.circle(a,(288,334),6,(244,248,252),-1);return rsz(rgba(a,d['m'],(12,14,26)),.80)
def _fm(o):
    while isinstance(o,(list,tuple)) and not isinstance(o[0],np.ndarray):o=o[0]
    return o
DOCS=[_coat(_fm(_mm) if not isinstance(_mm,dict) else (_mm if 'im' in _mm else _fm(list(_mm.values()))))]
BBS=[rsz(np.pad(b,((3,3),(3,3),(0,0))),.52,-62) for b in BABY]
def doctor(t,q):
    im=CLN.copy();pst(im,DOCS[0],190+int(26*(1-q)),254-int(14*(1-q))+1.5*math.sin(t*1.9));im[424:]=CLN[424:]
    k=np.exp(-(((X-120)/110)**2+((Y-432)/14)**2))>.4;im[k]=(im[k]*.6).astype(np.uint8);pst(im,BBS[int(t*3)%len(BBS)],98,414+1.5*math.sin(t*2.4));return im
# ------------------------------------------------------------------ the house
_gm_=pickle.load(open('/home/claude/px/vid/emptychair/a/girlM.pkl','rb'))
MOM=[small(d,.36) for d in _gm_['mom']];GRL=[small(d,.47) for d in _gm_['sit']];DD=[small(d,.315) for d in DAD];BOYS=[small(d,.33) for d in BY['scr']]
HR_=[(24,150,146,278),(154,150,276,278),(24,292,146,420),(154,292,276,420)]
def houseim(lo):
    v=.30+.30*(Y/H)+.05*noise(H,W,24,3);im=ramp(np.clip(v,0,.99),hx('060a1e 0c1432 142250 22386e 345488 5478a4'),.9);r=np.random.default_rng(8)
    for _ in range(60):im[int(r.integers(4,140)),int(r.integers(0,W))]=(210,222,250)
    I,d=ID_(im);ol=(10,8,18);d.ellipse((232,26,262,56),fill=(248,240,212));d.ellipse((224,22,252,50),fill=(12,20,50))
    d.rectangle((-5,430,305,525),fill=(20,48,44));d.rectangle((-5,430,305,433),fill=(60,104,84))
    d.polygon([(4,144),(150,66),(296,144)],fill=(116,52,46),outline=ol);
    for i in range(7):d.line((4+i*21,144-i*11.2,296-i*21,144-i*11.2),fill=(78,32,34),width=2)
    d.polygon([(4,144),(150,66),(154,70),(18,144)],fill=(176,92,70));d.rectangle((222,72,246,112),fill=(134,70,58),outline=ol,width=2)
    d.rectangle((14,142,286,432),fill=(216,190,156),outline=ol,width=2);im=np.array(I)
    P=[('0e2226 1c3c42 305c5e 4c8480 78aea4','bed'),('24142e 40264c 623e6e 8a5c92 b688b4','girl'),('2e1810 54301c 80502c ac7a44 d6a868','liv'),('10202e 1c384a 2e5870 487e96 7aaabc','kit')]
    for i,((x0,y0,x1_,y1),(p,n)) in enumerate(zip(HR_,P)):
        k=(X>=x0)&(X<x1_)&(Y>=y0)&(Y<y1);g=np.exp(-(((X-(x0+x1_)/2)/60)**2+((Y-y0-26)/80)**2))*(1 if i in lo else .25);im[k]=ramp(np.clip(.16+.60*g+.05*noise(H,W,9,i)+.05*(np.sin(X*.5)>.4),0,.99),hx(p),.9)[k]
    I,d=ID_(im)
    for i,(x0,y0,x1_,y1) in enumerate(HR_):
        on=i in lo;d.rectangle((x0-1,y0-1,x1_,y1),outline=ol,width=2);d.rectangle((x0+1,y1-9,x1_-2,y1-2),fill=(132,82,50) if on else (62,42,44),outline=ol);cx=(x0+x1_)//2;d.line((cx,y0,cx,y0+12),fill=ol,width=2);d.polygon([(cx-11,y0+22),(cx+11,y0+22),(cx+5,y0+12),(cx-5,y0+12)],fill=(255,226,150) if on else (92,84,96),outline=ol)
    f=lambda c,on:c if on else tuple(int(q*.42) for q in c)
    x0,y0,x1_,y1=HR_[0];o=0 in lo;d.rectangle((x0+6,y1-34,x0+92,y1-14),fill=f((206,212,224),o),outline=ol);d.rectangle((x0+4,y1-22,x0+94,y1-9),fill=f((60,120,120),o),outline=ol);d.rectangle((x0+2,y1-56,x0+8,y1-9),fill=f((134,80,46),o),outline=ol);d.rectangle((x0+84,y0+34,x0+112,y0+66),fill=(16,24,54),outline=f((210,200,180),o),width=2)
    x0,y0,x1_,y1=HR_[1];o=1 in lo;d.rectangle((x0+20,y1-32,x0+106,y1-12),fill=f((224,206,220),o),outline=ol);d.rectangle((x0+18,y1-22,x0+108,y1-9),fill=f((190,96,130),o),outline=ol);d.rectangle((x0+8,y0+36,x0+34,y0+60),fill=f((240,210,120),o),outline=ol);d.polygon([(x0+21,y0+40),(x0+25,y0+50),(x0+31,y0+50),(x0+26,y0+54),(x0+21,y0+57),(x0+16,y0+54),(x0+11,y0+50),(x0+17,y0+50)],fill=f((200,80,90),o))
    x0,y0,x1_,y1=HR_[2];o=2 in lo;d.rounded_rectangle((x0+6,y1-52,x0+66,y1-10),6,fill=f((152,60,54),o),outline=ol,width=2);d.rounded_rectangle((x0+2,y1-36,x0+16,y1-9),4,fill=f((176,76,64),o),outline=ol);d.rounded_rectangle((x0+56,y1-36,x0+70,y1-9),4,fill=f((176,76,64),o),outline=ol);d.rectangle((x0+16,y0+32,x0+52,y0+58),fill=f((92,140,130),o),outline=f((220,180,100),o),width=2)
    x0,y0,x1_,y1=HR_[3];o=3 in lo;d.rectangle((x0+52,y1-48,x1_-3,y1-9),fill=f((206,212,206),o),outline=ol);d.rectangle((x0+50,y1-52,x1_-3,y1-46),fill=f((150,96,60),o),outline=ol);d.rectangle((x0+60,y1-40,x0+82,y1-14),outline=f((120,130,130),o));d.rectangle((x0+88,y1-40,x0+110,y1-14),outline=f((120,130,130),o));d.rectangle((x0+56,y0+32,x1_-8,y0+54),fill=f((180,120,76),o),outline=ol);d.rectangle((x0+70,y1-62,x0+84,y1-52),fill=f((210,80,60),o),outline=ol)
    return np.array(I)
HO=houseim((0,1,2,3));HD_=houseim((0,))
PPL=[(80,248-14,'b'),(214,238-6,'g'),(108,350,'m'),(182,350,'d')]
def house(t,itch=(),cream=0.,lights=4):
    im=HO.copy()
    if lights<4:
        for i,(x0,y0,x1_,y1) in enumerate(HR_):
            if i>=lights:im[y0-2:y1+2,x0-2:x1_+2]=HD_[y0-2:y1+2,x0-2:x1_+2]
    for i,(x,y,k) in enumerate(PPL):
        S_={'b':BOYS,'g':GRL,'m':MOM,'d':DD}[k];n=len(S_);f=int(t*(9 if k=='b' and cream<=0 else 2.4)+i)%n;x0,y0,x1_,y1=HR_[i];s=S_[f];yy=y1-8-s.shape[0]//2
        if k in 'bg':yy=y1-6-s.shape[0]//2
        if cream>0:
            s=s.copy();h=s.shape[0];nk=int(h*(.30 if k in 'bg' else .22));e=int(lp(nk,h,cl(cream)));z=s[nk:e];m_=z[...,3]>0;c=z[...,:3].astype(float);g=(c@np.array([.3,.59,.11]))[...,None];z[...,:3][m_]=np.clip(c*.45+g*.25+np.array([112,120,126]),0,255).astype(np.uint8)[m_]
        elif i>=lights:s=shade(s,(.42,.42,.55))
        pst(im,s,x,yy)
        if i in itch and cream<=0:
            for j in range(2):
                q=(t*1.6+j*.5+i*.2)%1;cv2.circle(im,(x+(6 if k!='d' else -8),int(yy-2)),int(6+20*q),(255,110,70) if q<.5 else (170,60,60),1)
    return im
# ------------------------------------------------------------------ the washer
def wash0():
    v=.40+.07*noise(H,W,22,5)+.16*np.exp(-(((X-60)/140)**2+((Y-60)/160)**2));im=ramp(np.clip(v,0,.99),hx('1a1430 2c2348 443862 645486 8a7aa8 b4a6c8'),.9);I,d=ID_(im);ol=(12,10,24)
    d.rounded_rectangle((12,66,288,500),12,fill=(222,228,236),outline=ol,width=3);d.rectangle((16,70,28,496),fill=(250,252,254));d.rectangle((272,72,284,496),fill=(168,178,196));d.line((16,130,284,130),fill=ol,width=2);d.rounded_rectangle((28,80,108,120),4,fill=(196,206,218),outline=ol);d.ellipse((128,80,168,120),fill=(236,240,244),outline=ol,width=2);d.line((148,100,160,88),fill=(220,70,60),width=3);d.rectangle((186,82,270,118),fill=(10,30,36),outline=ol)
    d.ellipse((32,156,268,392),fill=(120,132,154),outline=ol,width=3);d.ellipse((38,160,262,384),fill=(204,212,224));d.ellipse((52,174,248,370),fill=ol);return np.array(I)
W0=wash0();_wx,_wy=X-150,Y-272;_wr=np.hypot(_wx,_wy);_wa=np.arctan2(_wy,_wx);WK=_wr<94
_wn=[noise(256,256,s,q) for s,q in((14,1),(5,2))]
def washer(t):
    im=W0.copy();a=_wa-t*4.6-.7*np.sin(t*2.6)-(_wr/94)*.8;U_,V_=np.cos(a)*_wr,np.sin(a)*_wr;u=((U_+128)%256).astype(int);w=((V_+128)%256).astype(int);n=_wn[0][w,u];n2=_wn[1][w,u]
    fo=np.sin(U_*.085+n*1.5)*np.cos(V_*.05+n2*.5);v=.60+.26*fo+.035*n2-.16*np.clip((_wr-70)/24,0,1);c=(V_+16*np.sin(U_*.04+1)+7*n)
    A=ramp(np.clip(v,0,.99),hx('4a5470 78849c a8b4c8 d0d8e4 eef2f8 ffffff'),.8);B_=ramp(np.clip(v,0,.99),hx('0c2c34 164a52 246e70 3e9690 72beb0 b0e2d2'),.8);C_=ramp(np.clip(v,0,.99),hx('3a1a4a 5a2c6e 7e4694 a468b4 c892cc e6c0e4'),.8);D_=ramp(np.clip(v,0,.99),hx('5a3208 8c5410 c07c1c e6a83a f8cc70 ffe8b0'),.8)
    q=np.where((c<-26)[...,None],B_,np.where((c>34)[...,None],C_,A));st=(c>=-26)&(c<=34)&(np.mod(U_+5*n,26)<5);q[st]=D_[st];e=(np.abs(c+26)<1.6)|(np.abs(c-34)<1.6);q[e]=(24,26,50);im[WK]=q[WK]
    wl=272+34+5*np.sin(X*.07+t*9)+3*np.sin(X*.15-t*6);k=WK&(Y>wl);im[k]=np.clip(im[k]*.62+np.array([40,96,140])*.5,0,255).astype(np.uint8);im[WK&(np.abs(Y-wl)<1.5)]=(230,246,255);r=np.random.default_rng(1)
    for i in range(34):
        x=150+r.uniform(-84,84);yy=366-((t*r.uniform(30,80)+r.uniform(0,100))%100);R=int(r.integers(1,5))
        if math.hypot(x-150,yy-272)<88:cv2.circle(im,(int(x),int(yy)),R,(232,246,255),1)
    g=WK&(np.abs(_wx*.7+_wy*.7+58)<7)&(_wr<86);im[g]=np.clip(im[g].astype(int)+60,0,255).astype(np.uint8);txt(im,(228,100),'60:00',VT(32),(90,240,190),'mm') if 0 else [cv2.rectangle(im,(196+i*9,108-int(6+14*abs(math.sin(t*5+i)))),(200+i*9,110),(90,240,190),-1) for i in range(8)];return im
# ------------------------------------------------------------------ the tower: its top floor is the tunnel
def tower(t,on,left=1.):
    """on 0..1 share of lit windows"""
    im=TW.copy();r=np.random.default_rng(12);I,d=ID_(im)
    for j in range(6):
        for i in range(5):
            x,y=50+i*42,214+j*46;l=r.random();w=l<on;c=(255,206,112) if w else (22,24,54);d.rectangle((x,y,x+24,y+28),fill=(12,8,20));d.rectangle((x+2,y+2,x+22,y+26),fill=c)
            if w:d.rectangle((x+2,y+2,x+22,y+7),fill=(255,236,176));q=r.integers(3);d.rectangle((x+3,y+2,x+7,y+26),fill=(196,96,70)) if q==0 else (d.rectangle((x+13,y+15,x+20,y+26),fill=(150,90,60)) if q==1 else None)
            else:d.line((x+5,y+22,x+16,y+5),fill=(48,54,96))
            d.line((x+12,y+2,x+12,y+26),fill=(12,8,20))
    im[:]=np.array(I)
    for i,x in enumerate((78,150,222)):
        k=on>.12+.2*i
        if k:glow(im,x,136,34,(200,120,44),.6,TWM)
        bulb(im,x,124,k)
    for x,f in((92,9),(160,8),(224,9)):s=DEADT[f-8];h_,w_=s.shape[:2];s=s.copy();s[...,3][BM_[:h_,:w_]>=left]=0;pst(im,s,x,168)
    return im
DEADT=[shade(small(MT['roll'][i],.80,ol=(30,12,16)),(.86,.82,.86)) for i in(8,9)]
def tw0():
    v=.22+.30*(Y/H)+.06*noise(H,W,26,8);im=ramp(np.clip(v,0,.99),hx('060818 0b1028 121c40 1e2e5a 304676 4a6690'),.9);r=np.random.default_rng(3)
    for _ in range(80):im[int(r.integers(4,200)),int(r.integers(0,W))]=(206,218,248)
    I,d=ID_(im);ol=(10,6,18);d.ellipse((222,30,262,70),fill=(250,242,214));d.ellipse((232,40,240,48),fill=(226,216,188));d.ellipse((246,52,252,58),fill=(226,216,188))
    for x0,x1_,y in((-10,28,250),(274,310,220)):d.rectangle((x0,y,x1_,530),fill=(20,24,52),outline=ol);winblock(d,x0+4,y+8,x1_,520,y,.16,9,14)
    im=np.array(I);k=(X>34)&(X<266)&(Y>98);b=(((Y//6)%2*7+X)%14<1)|(Y%6<1);im[k]=ramp(np.clip(.52+.07*noise(H,W,16,2)-.10*(X-34)/232-.15*b,0,.99),hx('2a1624 482638 6c3c48 94585a b87a6c d6a088'),.8)[k]
    I,d=ID_(im);d.rectangle((28,90,272,102),fill=(206,180,150),outline=ol,width=2);d.rectangle((34,100,266,520),outline=ol,width=2)
    d.rectangle((40,108,260,192),fill=ol);im=np.array(I);k=TWM;im[k]=TT[210:210+0+H-0 if 0 else 210+H if 210+H<=SH else SH][:0] if 0 else ramp(np.clip(.36+.10*noise(H,W,6,21)+.10*np.sin(X*.2),0,.99),hx('180a16 2c1420 44222a 603634 80503e a27050'),.8)[k]
    I,d=ID_(im)
    for x in(112,186):d.rectangle((x-1,126,x+20,184),fill=(74,38,34),outline=ol);d.rectangle((x+3,131,x+16,152),outline=(40,18,20));d.rectangle((x+3,157,x+16,180),outline=(40,18,20));d.point((x+16,155),fill=(240,200,110))
    d.rectangle((42,185,258,190),fill=(196,146,110),outline=ol);d.rectangle((30,194,270,202),fill=(206,180,150),outline=ol)
    d.rectangle((-5,494,305,525),fill=(24,26,44),outline=ol);return np.array(I)
TWM=(X>41)&(X<259)&(Y>109)&(Y<190);TW=tw0()
if __name__=='__main__':
    L=[room(.1),room(.4,1),ghost(.4,.5),tube(.5,.7),doctor(.3,.6),house(.3,(0,1,2),0,3),house(.4,(),.7),washer(1.3),tower(.2,.45)]
    cv2.imwrite(HERE+'t/pl.png',np.concatenate([np.concatenate(L[:5],1),np.concatenate(L[5:]+[L[0]*0],1)])[...,::-1])
