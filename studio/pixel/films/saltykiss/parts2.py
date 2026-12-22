from parts import *
# ------------------------------------------------ airway wall
AY=286;CWD=34
def awbg():
    im=bgd('0c0a1c 181432 2a204c 443064 6a4680 966a9c',11,(190,90,80))
    for i,(r_,y0) in enumerate(((210,-60),(168,-70),(128,-78))):   # rings of the tube fading into the distance
        d=np.abs(np.hypot((X-190)/1.1,Y-y0)-r_);k=(d<9)&(Y<250);v=.30+.10*i*0-.03*d+.08*noise(H,W,3,i);im[k]=ramp(np.clip(v,0,.99),hx('181432 2a204c 443064 6a4680 966a9c'),.9)[k]
    k=Y>=AY;n1=noise(H,W,1.2,31);n2=noise(H,W,5,33);u=(X)%CWD;j=np.floor(X/CWD);bt=404+4*np.sin(X/19)
    d=np.minimum(np.minimum(u,CWD-u),np.minimum(Y-AY,bt-Y));v=.40+.26*np.clip(d/9,0,1)-.0016*(Y-AY)-.10*(u/CWD-.4)+.05*n2+.03*n1;c=ramp(np.clip(v,0,.99),hx('4e1840 7c2e58 a84a6c cc6e80 e89a98 f8c6b4 ffe8da'),.8);c[d<1.3]=(66,14,48);c[(d>=1.3)&(d<2.4)]=(255,206,190);m=k&(Y<bt);im[m]=c[m]
    k=Y>=bt;w=np.sin((Y+7*np.sin(X/24))/3.4);v=.32+.12*w+.07*n2;im[k]=ramp(np.clip(v,0,.99),hx('2e0c1e 4c182c 702a3c 94434c b8685e d89a80'),.8)[k];k=(Y>=bt)&(Y<bt+5);im[k]=ramp(np.clip(.7-.1*(Y-bt)/5+.05*n1,0,.99),hx('6a3050 a05c78 d49aa6 f4ccc8'),.7)[k]
    for i in range(9):
        x=i*CWD+17
        if i%4==3:   # goblet cell : full of mucus granules
            r=np.random.default_rng(i)
            for q in range(22):gx,gy=r.uniform(-11,11),r.uniform(6,60);M.blob(im,x+gx*(1-gy/160),AY+gy,4.4,4.4,hx('2c5a4c 4e8a6c 80bc90 bce0b4 f0fadc'),(20,50,44))
            M.blob(im,x,AY+92,8,9,hx('2a1450 45247a 6a40a4 966cc8 c4a0e6'),(24,8,40))
        else:
            M.blob(im,x,AY+62+7*(i%3),10,15,hx('2a1450 45247a 6a40a4 966cc8 c4a0e6 eedcfc'),(24,8,40))
            for z,(ox,oy) in enumerate(((-8,34),(9,40),(-9,92),(8,98))):M.blob(im,x+ox,AY+oy,3.2,6.4,hx('6a240c a84a1c dc8034 f8b868 ffe8b8'),(54,14,14),rot=.3*(-1)**z)
    for y0,pal in((444,'4a0814 8c1420 c42c30 ec6050 ffa888'),(470,'16183e 2a3068 465498 7484c4 b0bce8')):
        d,_=polyd(X,Y,bez([(-10,y0),(90,y0-18),(200,y0+18),(310,y0-6)],30));k=d<8;im[k]=ramp(np.clip(.15+.75*np.sqrt(np.clip(1-(d/8)**2,0,1)),0,.99),hx(pal),.7)[k];im[(d>=8)&(d<9.4)]=(36,6,18)
    return im
AWB=awbg()
MN=.42+.10*noise(H,W,6,41,2.6)+.05*noise(H,W,2,43,2)+.07*np.sin(X/300*2*np.pi*4+Y/7);MN2=.44+.13*noise(H,W,8,45,1.6)+.05*noise(H,W,2,46)
PH=hx('1c4a5c 34788a 5ca8b0 8cd0cc bceae0 e6fcf4');PG=hx('26260c 4a4a14 747020 a09a34 c8c058 e8e290 faf8cc');LQ=ramp(np.clip(.42+.09*noise(H,W,5,47,2.4)+.0*Y,0,.99),hx('0c2458 164488 2870bc 4e9edc 88cef4'),.8)
GERM=[]
for i in range(4):
    a=np.zeros((25,41,3),np.uint8);a[:]=(1,2,3);M.blob(a,20,12,13,6.5,hx('0c3a24 1a6a3e 38a45a 86d880 dcffc0'),(4,20,14));k=(a!=(1,2,3)).any(-1);GERM.append(np.dstack([a,k*255]).astype(np.uint8))
def germ(im,x,y,rot,t,i=0,sc=1.):
    """rod with a tail and hairs"""
    c,s=math.cos(rot),math.sin(rot);P=[(x-c*(12+j*3)*sc+s*3*math.sin(t*16+j*1.1+i)*(j/4),y-s*(12+j*3)*sc-c*3*math.sin(t*16+j*1.1+i)*(j/4)) for j in range(7)];q=[np.round(P).astype(np.int32)];cv2.polylines(im,q,False,(8,34,22),3);cv2.polylines(im,q,False,(150,230,150),1)
    A=cv2.getRotationMatrix2D((20,12),-math.degrees(rot),sc);A[0,2]+=0;A[1,2]+=8;b=cv2.warpAffine(GERM[0],A,(41,41),flags=0);spr(im,b,x,y)
_ar=np.random.default_rng(17);CIL=[(x+_ar.uniform(-.8,.8),_ar.uniform(-.2,.2)) for x in np.arange(-6,308,3.1) if not (abs((x-17)%CWD)<6.5 or abs((x-17)%CWD-CWD)<6.5) and int((x)//CWD)%4!=3]
GTX=[i*CWD+17 for i in range(9) if i%4!=3]
AS=[(_ar.integers(len(GTX)),_ar.uniform(),_ar.uniform(-1,1),i) for i in range(30)]
def airway(t,g,bad=0,ger=0.,tg=0.):
    """g 0 wet .. 1 glue ; ger 0..1 germs settled ; tg start of the germs"""
    im=AWB.copy();sp=t*46;ys=lp(236,262,g)+1.6*np.sin(X[0]/21+t*2.2)*(1-g);yt=ys-lp(30,92,g)+lp(2.2,5,g)*np.sin(X[0]/lp(26,34,g)+t*lp(1.6,.25,g)+1)+lp(0,3.5,g)*np.sin(X[0]/13.)
    for i in range(20):   # air
        x=(i*47+t*70*(1+.4*(i%3)))%330-15;y=20+(i*37)%150+4*math.sin(t*2+i)
        if y<yt[int(cl(x,0,W-1))]-6:cv2.line(im,(int(x),int(y)),(int(x)-6,int(y)),(150,130,180),1)
    z=slice(100,AY+1);y=Y[z];lq=y>ys;o=int(sp*.5)%W;L=np.roll(LQ[z],o,1);im[z][lq]=L[lq]
    # cilia
    for i,(x,j) in enumerate(CIL):
        ph=t*11-x*.085;b=math.sin(ph);h=lp(42,24,g)+3*j*10;lean=lp(13*b+3,17+2*math.sin(t*2+x),g)+j*6;P=[(x,AY),(x+lean*.10,AY-h*.4),(x+lean*.45,AY-h*.75),(x+lean,AY-h+abs(lean)*.25)];q=[np.round(P).astype(np.int32)];cv2.polylines(im,q,False,(58,20,60),3)
    for i,(x,j) in enumerate(CIL):
        ph=t*11-x*.085;b=math.sin(ph);h=lp(42,24,g)+3*j*10;lean=lp(13*b+3,17+2*math.sin(t*2+x),g)+j*6;P=[(x,AY),(x+lean*.10,AY-h*.4),(x+lean*.45,AY-h*.75),(x+lean,AY-h+abs(lean)*.25)];cv2.polylines(im,[np.round(P).astype(np.int32)],False,(250,196,206) if g<.6 else (196,150,140),1)
    # mucus
    m=(y<=ys)&(y>yt);u=np.clip((y-yt)/np.maximum(ys-yt,1),0,1);o=int(sp*(1-g)**1.5) if g<=0 else int(SPG(t));v=np.roll(MN[z],o%W,1)*(1-g)+np.roll(MN2[z],int(t*2)%W,1)*g+.16*(1-u)-.12*(u>.86);a=ramp(np.clip(v,0,.99),PH,.8);b=ramp(np.clip(v,0,.99),PG,.8);w=BT[z]<g;a[w]=b[w];see=(BT[z]<lp(.30,0,g));k=m&~see;im[z][k]=a[k];e=m&(y-yt<1.6);im[z][e]=(230,255,250) if g<.5 else (252,250,206);e=(np.abs(y-yt+.6)<.7);im[z][e]=(16,40,52) if g<.5 else (40,40,10);e=m&(ys-y<1.4);im[z][e]=(20,70,90) if g<.5 else (60,58,18)
    if g>.4:
        for i in range(7):   # strings of glue
            x=20+i*43;cv2.ellipse(im,(x,int(ys[x%W])-22-(i*17)%36),(13,3),20*(-1)**i,0,300,(244,240,170),1)
    # doors
    for i,x in enumerate(GTX):spr(im,SE['ico'][.8][2 if bad else 1],x,AY+2)
    for gi,ph,s,i in AS:
        x=GTX[gi];u=(t*.9+ph)%1
        if not bad:
            if u<.45:px,py=x+s*9*(1-u/.45),AY+58-u/.45*50
            else:w=(u-.45)/.55;px,py=x+s*30*w,AY-12-34*w
            if i%2:spr(im,SE['salt'][1][(i+int(t*6))%8],px,py)
            else:drop(im,px,py,3.6 if u>.45 else 2.6)
        else:
            if i%2:spr(im,SE['salt'][1][(i+int(t*6))%8],x+s*11,AY+26+abs(math.sin(t*4+i))*24)
    if ger>0:
        r=np.random.default_rng(5);n=17
        for i in range(n):
            a_=i/n*.85;u=cl((ger-a_)/.30)
            if u<=0:continue
            x1=r.uniform(26,274);dd=r.uniform(18,72);y1=yt[int(x1)]+dd;ro=r.uniform(-.6,.6);x=lp(x1-90,x1,ss(u,0,1))+2.0*math.sin(t*3+i);y_=lp(60,y1,ss(u,0,1)**1.3)+1.2*math.cos(t*2.6+i);germ(im,x,y_,ro+.25*math.sin(t*2+i)+(.6*(1-u)),t,i,1.05 if i%3 else .8)
            if u>=1 and i%2:germ(im,x+15*math.cos(ro+1.3),y_+13*math.sin(ro+1.3),ro+.2,t,i+5,.7*ss(ger,a_+.35,a_+.6)+.05) if ger>a_+.36 else None
    return im
SPG=lambda t:_spg[0]
_spg=[0.]
# ------------------------------------------------ organs
def over(im,n,al=None,tint=None):put(im,OR[n]['im'],OR[n]['m'],150,260,1.,0,al,tint)
PC=OR['pc'];PBG=bgd('12060e 220c1a 381828 54283a 7a4450',17,(180,200,110))
_pim=PBG.copy();sh(_pim,PC['m'],9,7,.55);_pim[PC['m']]=PC['im'][PC['m']]
PP=[(lambda p:(p[0]*1.,p[1]))(p) for p in PC['path']];PP[0]=(PP[0][0]-6,PP[0][1]+3);DP=bez(PP,60)
BR=[]
_b2=np.random.default_rng(3)
for i in range(4,50,5):
    a=np.array(DP[i]);d=np.array(DP[min(59,i+2)])-np.array(DP[i-2]);d/=np.linalg.norm(d);n=np.array([-d[1],d[0]])
    for s in(-1,1):e=a-d*14+n*s*_b2.uniform(17,30);BR.append((e,a-d*8+n*s*10,a))
def _duct():
    im=_pim.copy();D_=np.full((H,W),9.);T_=np.zeros((H,W))
    pm=cv2.erode(PC['pm'].astype(np.uint8),np.ones((5,5)))>0
    for q in BR:
        d,u=polyd(X,Y,bez(q,8));r=2.4;k=pm&(d<r+1.8);im[k]=(120,56,20);k=pm&(d<r);im[k]=(96,150,190)
    d,u=polyd(X,Y,[tuple(p) for p in DP]);r=6.4;k=pm&(d<r+3.2);k|=(d<r+3.2)&(u>.80);im[k]=ramp(np.clip(.55+.3*(d-r)/3-.1*((X-150)/150),0,.99),hx('7a3414 b8682c e8a45c fcd89c'),.7)[k];im[(d<r+4.4)&(d>=r+3.2)&(pm|(u>.8))]=(66,24,12);L=(d<r)&(pm|(u>.8));return im,L,u,d
PDI,PDL,PDU,PDD=_duct()
def panc(t,pl):
    """pl 0..1 : the pipe fills with glue from the far end of the flow back"""
    im=PDI.copy();v=.45+.35*np.sqrt(np.clip(1-(PDD/6.4)**2,0,1))-.0*X;w=ramp(np.clip(v,0,.99),hx('123a5c 2470a0 4eaad0 90dcec dcfafc'),.7);f=((PDU*26-t*3.2*(1-pl))%1)<.24;w[f]=(236,254,255);im[PDL]=w[PDL]
    if pl>0:
        g=PDL&(PDU>1-pl*1.02);vv=v+.12*np.roll(MN2,40,0)-.05;q=ramp(np.clip(vv,0,.99),PG,.9);im[g]=q[g]
        for i,(e,c1,a) in enumerate(BR):
            if i/len(BR)>1-pl:x,y=(np.array(a)*.45+np.array(e)*.55);M.blob(im,x,y,3.6,3.6,PG,(40,40,10))
    for i in range(22):     # juice beads
        u=((i/22+t*.16*(1-pl)) if pl<=0 else (i/22))%1
        if u<1-pl*1.02-.02:x,y=DP[int(u*59)];M.blob(im,x+1.5*math.sin(i*3+t*5),y+1.5*math.cos(i*5+t*4),2.6,2.6,hx('6a1a5a b03c94 e880c8 ffd0ee'),(40,8,40))
    if 0<pl:
        for i in range(9):
            if i/9<pl*1.1:p=DP[59-int(i*4.6)];M.blob(im,p[0]+2*math.sin(i*2),p[1]+1.5*math.cos(i*3),6.2+.4*math.sin(t*4+i),5.6,PG,(40,40,10))
    return im
# ------------------------------------------------ bowel : milk fat runs straight through
def _tele():
    s=open('/home/claude/px/vid/sockbowel/bake_tele.py').read();out=[];g=dict(hx=hx,np=np)
    for ln in s.split('\n'):
        if ln.startswith(('SER,','PAL=','PAL[')):out.append(ln)
    exec('\n'.join(out),g);d=OR['tele'];im=bgd('0e040a 1a0812 2a0e1a 3e1826 542636',7,(60,200,150));P=g['PAL']
    for i,p in P.items():
        k=d['pid']==i
        if k.any():im[k]=p[np.clip(np.floor(np.minimum(d['v']/255.,.999)*len(p)+(BT-.5)*.75),0,len(p)-1).astype(int)][k]
    return im
TEI=_tele();FAT=[]
for r in(4.,6.,8.5,11.5):
    n=int(r*2+7)|1;a=np.zeros((n,n,3),np.uint8);a[:]=(1,2,3);M.blob(a,n//2,n//2,r,r,hx('6a4208 a87414 e0a828 fcd45c fff0a8 ffffe8'),(60,30,8));k=(a!=(1,2,3)).any(-1);FAT.append(np.dstack([a,k*255]).astype(np.uint8))
_fr=np.random.default_rng(23);FS=[(_fr.uniform(-1,1),_fr.uniform(),_fr.uniform(.8,1.3),int(_fr.choice([0,1,1,2,2,3])),i) for i in range(60)]
MLK=ramp(np.clip(.62+.13*noise(H,W,9,51,.4)+.05*noise(H,W,2,52),0,.99),hx('b49a84 d8c4a8 f0e2cc fcf6e8 ffffff'),.8)
def bowel(t):
    sx=3.0*np.sin(Y/60+t*2.4);g=1+.05*np.sin(Y/44-t*5);mx=(132+(X-132)*g+sx).astype(np.float32);im=cv2.remap(TEI,mx,Y.astype(np.float32),cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE)
    hw=np.interp(Y,[0,130,215,520],[17,20,58,62])*(1+.07*np.sin(Y/17-t*8))/g;cx=132-sx;k=np.abs(X-cx)<hw;o=int(t*190)%H;w=np.roll(MLK,o,0);kk=k&(BT<.84);im[kk]=w[kk];e=np.abs(np.abs(X-cx)-hw)<1.2;im[e]=(255,250,236)
    for x0,q,s,z,i in FS:
        y=(q*600+t*200*s)%600-40;yy=cl(y,0,519);w_=float(np.interp(yy,[0,130,215,520],[11,14,50,54]));spr(im,FAT[z if y>170 else min(z,1)],132-3*math.sin(yy/60+t*2.4)+x0*w_,y)
    return im
# ------------------------------------------------ bottle
BO=OR['bot'];_bm=BO['m']
def bottle(im,t,lev,dx=0,dy=0):
    l,v=BO['l'],BO['v'];c=np.zeros((H,W,3),np.uint8);k=_bm&(l<18);c[k]=ramp(np.clip(v*.9+.12,0,.99),hx('7a4a20 b47c3c e0b06c f8dca4 fff6dc'),.7)[k];k=_bm&(l>=18)&(l<40);c[k]=ramp(np.clip(v+.06*np.sin(BO['nx']*26),0,.99),hx('0c4a4c 188078 34b0a0 7cdcc8 d4fbee'),.7)[k]
    b=_bm&(l>=40);g=ramp(np.clip(v*.8+.10,0,.99),hx('2c4a6c 5880a4 8cb4d0 c0dcec eaf6fc ffffff'),.7);c[b]=g[b];top_=lp(330,436,1-lev)+2.0*math.sin(t*7);ml=b&(Y>top_+.05*(X-200))&(l<146);w=ramp(np.clip(v*.62+.42,0,.99),hx('b8a48c dccab0 f4ead8 fffaf0 ffffff'),.7);c[ml]=w[ml];s=b&(np.abs(Y-top_-.05*(X-200))<1.2);c[s]=(255,255,255)
    for q in range(56,140,12):e=b&(np.abs(l-q)<.8)&(BO['nx']>-.1)&(BO['nx']<.45);c[e]=(40,120,150)
    for i in range(7):   # bubbles run up when he sucks
        u=(t*1.4+i/7)%1;bx,by=195+22*math.sin(i*2.1)-10*u,lp(404,top_,u)
        if by>top_:cv2.circle(c,(int(bx),int(by)),2,(196,220,232),1)
    c[_bm&BO['e']]=(16,20,44);h=_bm&(BO['nx']<-.50)&(BO['nx']>-.66)&(l>62)&(l<134);c[h]=(255,255,255);A=np.float32([[1,0,dx],[0,1,dy]]);c=cv2.warpAffine(c,A,(W,H),flags=0);m=cv2.warpAffine(_bm.astype(np.uint8),A,(W,H),flags=0)>0;sh(im,m,7,6,.6);o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[o]=(16,18,40);im[m]=c[m]
# ------------------------------------------------ paper growth chart (screen space)
def growth(v,q,y=30):
    w,h=224,150;x=23;y0=int(lp(-h-10,y,ss(q,0,.16)))
    I=np.zeros((h,w,3),np.uint8);I[:]=(250,246,232);I[::12]=(206,222,226);I[:,::14]=(206,222,226);I[:26]=(40,130,130)
    P=lambda f:[np.array([(16+i*2,h-14-f(i/96)) for i in range(97)],np.int32)]
    for f,c_ in((lambda u:20+92*u**.62,(120,196,150)),(lambda u:14+74*u**.62,(60,160,110)),(lambda u:8+56*u**.62,(120,196,150))):cv2.polylines(I,P(f),False,c_,2)
    k=ss(q,.10,.50);n=max(2,int(97*k));p=P(lambda u:14+40*min(u,.34)**.62*1.45+(-3*(u-.34) if u>.34 else 0))[0][:n];cv2.polylines(I,[p],False,(130,16,34),6);cv2.polylines(I,[p],False,(230,50,64),3);cv2.circle(I,tuple(int(z) for z in p[-1]),5,(130,16,34),-1);cv2.circle(I,tuple(int(z) for z in p[-1]),3,(255,120,110),-1);txt(I,(8,14),'HIS WEIGHT',VT(32),(240,255,250),'lm')
    a,b=max(0,y0),y0+h
    if b>a+2:v[a+4 if y0>0 else a:b+4,x+4:x+w+4]=(v[a+4 if y0>0 else a:b+4,x+4:x+w+4]*.4).astype(np.uint8);v[max(0,a-2):b+2,x-2:x+w+2]=(18,16,24);v[a:b,x:x+w]=I[a-y0:]
# ------------------------------------------------ name tags
def tag(v,x,y,s,col,k=1.,rot=0.):
    """cream luggage tag with a hole; centre x,y in screen px"""
    if k<=.05:return
    w,h=22+13*len(s),36;I=np.zeros((h+10,w+30,3),np.uint8);p=np.array([(16,4),(w+22,4),(w+22,h+2),(16,h+2),(4,h//2+3)],np.int32);cv2.fillPoly(I,[p],(248,240,222));k_=(I.sum(2)>0)&(np.arange(h+10)[:,None]>h-3);I[k_]=(222,206,180);cv2.polylines(I,[p],True,(18,16,24),2);cv2.rectangle(I,(20,6),(w+20,10),col,-1);cv2.circle(I,(14,h//2+3),4,(18,16,24),-1);txt(I,((w+36)//2,h//2+6),s,VT(32),(22,18,30),'mm');m=np.zeros(I.shape[:2],np.uint8);cv2.fillPoly(m,[p],1);cv2.polylines(m,[p],True,1,2)
    A=cv2.getRotationMatrix2D(((w+30)/2,(h+10)/2),rot,k);A[0,2]+=x-(w+30)/2;A[1,2]+=y-(h+10)/2;a=cv2.warpAffine(I,A,(VW,VH),flags=0);m=cv2.warpAffine(m,A,(VW,VH),flags=0)>0;s_=np.roll(np.roll(m,4,0),4,1)&~m;v[s_]=(v[s_]*.5).astype(np.uint8);v[m]=a[m]
def rope(v,a,b,sag=8,c=(236,220,190)):q=[np.round(bez([a,((a[0]+b[0])/2,(a[1]+b[1])/2+sag),b],10)).astype(np.int32)];cv2.polylines(v,q,False,(30,16,24),4);cv2.polylines(v,q,False,c,2)
DO=OR['doc']
SKT=[MSK,hx('5e2a20 8a4630 b46a48 d89268 f0b88c fcd8b4 fff0d8'),hx('2a120e 4a261a 6c3c28 8e563a b07850 d09c72')]
_dv=(DO['im']@np.array([.3,.59,.11]))/255.;_db=np.tile(B8,(30,30))[:180,:220];DHS=[]
for p in SKT:a=DO['im'].copy();k=DO['pid']==0;a[k]=rampx(_dv*1.0,p,_db)[k];DHS.append(a)
def dochand(v,x,y,i,flip=False,rot=0.,sc=1.35):
    """pinch lands on x,y"""
    a,m=DHS[i],DO['m'];px,py=DO['pinch']
    if flip:a,m,px=a[:,::-1],m[:,::-1],219-px
    A=cv2.getRotationMatrix2D((px,py),rot,sc);A[0,2]+=x-px;A[1,2]+=y-py;aa=cv2.warpAffine(np.ascontiguousarray(a),A,(VW,VH),flags=0);mm=cv2.warpAffine(np.ascontiguousarray(m).astype(np.uint8),A,(VW,VH),flags=0)>0;s=np.roll(np.roll(mm,6,0),5,1)&~mm;v[s]=(v[s]*.55).astype(np.uint8);v[mm]=aa[mm]
# ------------------------------------------------ sweat collector on his forearm
_hp=pickle.load(open('/home/claude/px/vid/battery/assets_local/hands.pkl','rb'))['palm'];_pv2=(_hp['im']@np.array([.3,.59,.11]))/255.;_pb=np.tile(B8,(60,60))[:420,:300];PALM=(rampx(_pv2*1.02-.02,SKP[:8],_pb),_hp['m'])
SHEET=ramp(np.clip(.52+.10*np.sin((X*.8+Y*.6)/22+2.2*noise(H,W,50,61))+.04*noise(H,W,2,62)+.12*np.exp(-(((X-110)/130)**2+((Y-200)/200)**2)),0,.99),hx('2c1a44 46305e 66507e 8a74a0 b09cc0 d4c6de f2ecf6'),.8)
def armbase():
    im=SHEET.copy();a,m=PALM;A=cv2.getRotationMatrix2D((178,330),-6,.96);A[0,2]+=152-178;A[1,2]+=306-330
    a2=np.concatenate([a[:410]]+[a[409:369:-1],a[370:410]]*3,0);m2=np.concatenate([m[:410],np.repeat(m[409:410],240,0)],0);yy,xx=np.mgrid[0:650,0:300];ex=(yy>=410)&m2;row=a[380:410].mean(0);a2[ex]=a2[ex];aa=cv2.warpAffine(a2,A,(W,H),flags=0);mm=cv2.warpAffine(m2.astype(np.uint8),A,(W,H),flags=0)>0;sh(im,mm,12,10,.5);im[mm]=aa[mm];return im,mm
ARM,ARMM=armbase()
CX,CY_=150,312;_q=np.hypot(X-CX,Y-CY_);_th=np.arctan2(Y-CY_,X-CX)
def collector(im,t,fill):
    st=ARMM&(np.abs(Y-CY_-.10*(X-CX)-3*np.cos((X-CX)/40))<19);v=.55-.12*np.abs(Y-CY_-.1*(X-CX))/19-.25*np.abs(X-CX)/75+.05*np.sin(X*1.6);im[st]=ramp(np.clip(v,0,.99),hx('0c3a48 14607a 2088a0 4cb4c0 94dcdc e4fafa'),.7)[st];e=ARMM&(np.abs(np.abs(Y-CY_-.10*(X-CX)-3*np.cos((X-CX)/40))-19)<1.2);im[e]=(8,28,40)
    k=_q<46;s=(np.hypot(X-CX-6,Y-CY_-8)<46)&~k;im[s]=(im[s]*.55).astype(np.uint8);v=.70-.0052*((X-CX)+(Y-CY_))+.04*noise(H,W,2,71);im[k]=ramp(np.clip(v,0,.99),hx('6a7c90 98acbc c4d4de e6f0f4 ffffff'),.7)[k];im[(_q>=46)&(_q<48)]=(18,26,40);im[np.abs(_q-41)<.8]=(120,140,156)
    # spiral : three turns, sweat climbs out from the middle
    T_=(_q-7)/10.2;ph=(_th/(2*np.pi))%1;n=np.round(T_-ph);r0=7+(n+ph)*10.2;u=(n+ph)/3.05;tube=(np.abs(_q-r0)<3.3)&(u>=0)&(u<=1);ed=(np.abs(_q-r0)<4.6)&(u>=-.01)&(u<=1.01)&~tube;im[ed]=(52,72,100);im[tube]=(214,230,238);f=tube&(u<fill);w=ramp(np.clip(.62-.09*(_q-r0)*1.4,0,.99),hx('1040a0 1c68d8 48a0f8 a4d8ff ffffff'),.6);im[f]=w[f];f=tube&(np.abs(u-fill)<.012)&(fill<1);im[f]=(255,255,255)
    for i in range(16):
        q=((i/16)*1.+t*.10)%1
        if q<fill-.02:tt=q*3.05;a=(tt%1)*2*math.pi;r=7+tt*10.2;spr(im,SE['salt'][0][(i+int(t*5))%8],CX+r*math.cos(a),CY_+r*math.sin(a))
    cv2.circle(im,(CX,CY_),4,(20,40,80),-1)
    for i in range(20):      # beads of sweat on the skin round it
        r=np.random.default_rng(i+90);x,y=CX+r.uniform(-52,52),CY_+(-1)**i*r.uniform(30,88);g=(t*.7+r.uniform())%1
        if np.hypot(x-CX,y-CY_)>52 and ARMM[int(y),int(x)]:drop(im,x,lp(y,y+(CY_-y)*.25,g),1.6+2.2*g)
    return im
# ------------------------------------------------ chloride tube
LAB=bgd('0a1420 12243a 1e3a56 305674 507e98',29,(150,240,130))
def _lab():
    im=LAB.copy()
    for y in range(20,520,26):im[y]=(im[y]*.86).astype(np.uint8)
    for x in range(8,300,26):im[:,x]=(im[:,x]*.86).astype(np.uint8)
    return im
LAB=_lab();TX0,TX1,TT,TB=112,188,128,452;val2y=lambda q:TB-22-q/100*280
def chlor(t,val):
    im=LAB.copy();cx=150;q=np.abs(X-cx);r=38;bot=np.where(Y>TB-r,np.sqrt(np.clip(r*r-(Y-(TB-r))**2,0,None)),r);k=(q<bot)&(Y>TT)&(Y<TB);g=(q<bot+4)&(Y>TT-0)&(Y<TB+4);s=np.roll(np.roll(g,10,0),9,1)&~g;im[s]=(im[s]*.5).astype(np.uint8);im[g]=(150,190,210);im[k]=ramp(np.clip(.24+.10*np.cos((X-138)/22)+.02*noise(H,W,2,8),0,.99),hx('14283c 22425c 38647e 6494aa a8cedc'),.8)[k]
    y0=val2y(val)+2*np.sin(X/9+t*7);hot=val>=60;w=k&(Y>y0);v=.42+.22*np.cos((X-136)/24)+.08*np.roll(noise_l,-int(t*40)%H,0);p=hx('0a2478 1450c0 2e8cf0 7ccaff dcf6ff') if hot else hx('0c2c70 1a54ac 3a88dc 7cc0f8 d0eeff');im[w]=ramp(np.clip(v,0,.99),p,.8)[w];im[k&(np.abs(Y-y0)<1.4)]=(255,255,255)
    for x0,qq,s_,ph,i in GS+[(a*.9,(b+.37)%1,c_,d,e+40) for a,b,c_,d,e in GS]:
        x=cx+x0/120*30;yb=TB-14-((qq*420+t*46*s_)%420)
        if yb>val2y(val)+8:spr(im,SE['salt'][1+(i%3==0)][(ph+int(t*5))%8],x,yb)
    h=k&(X>cx-27)&(X<cx-21)&(BT<.75);mix(im,h,(255,255,255),.6)
    cv2.rectangle(im,(cx-46,TT-12),(cx+46,TT+2),(18,26,40),-1);cv2.rectangle(im,(cx-44,TT-10),(cx+44,TT),(170,206,220),-1);im[TT-9:TT-6,cx-42:cx+42]=(236,250,255)
    for n in range(0,101,10):
        y=int(val2y(n));cv2.line(im,(cx+42,y),(cx+(54 if n%30 else 60),y),(210,230,240),2)
    return im
noise_l=noise(H,W,7,77,.6)
