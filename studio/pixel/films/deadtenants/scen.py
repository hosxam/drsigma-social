from skin import *
def pk(n):return pickle.load(open(HERE+'a/'+n+'.pkl','rb'))
def ID_(im):I=Image.fromarray(im);d=ImageDraw.Draw(I);d.fontmode='1';return I,d
def vw(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2);cy=cl(cy,b/2,h-b/2);A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
def small(d,s,g=(1,1,1),ol=(12,8,18),flip=False):
    """clean downscale"""
    im,m=(d['im'],d['m']) if isinstance(d,dict) else (d[0],d[1])
    ys,xs=np.nonzero(m);im=im[ys.min():ys.max()+1,xs.min():xs.max()+1].astype(np.float32);m=m[ys.min():ys.max()+1,xs.min():xs.max()+1].astype(np.float32)
    if flip:im,m=im[:,::-1],m[:,::-1]
    sz=(max(1,int(im.shape[1]*s)),max(1,int(im.shape[0]*s)));it=cv2.INTER_AREA if s<1 else 0;a=cv2.resize(m,sz,interpolation=it);c=cv2.resize(im*m[...,None],sz,interpolation=it)/np.maximum(a,.01)[...,None];c=np.clip((c-128)*(1.12 if s<1 else 1)+128,0,255)*np.array(g);return rgba(np.clip(c,0,255).astype(np.uint8),a>.5,ol)
# ------------------------------------------------------------------ skin, alive
IMM=[]   # immune cells: (loop index, target x, y, delay, kind)
_r=np.random.default_rng(11)
for j,(tx,ty_,k) in enumerate([(300,402,'L'),(338,372,'E'),(372,410,'L'),(404,380,'L'),(440,404,'E'),(470,368,'L'),(505,398,'L'),(540,376,'E'),(576,404,'L'),(262,376,'E'),(610,372,'L'),(520,346,'E'),(350,344,'L')]):
    IMM.append((int(np.argmin([abs(tx-c) for c in CAPS])),tx,ty_,(j*5%14)*.075,k,j))
DENP=[(322,352),(455,345),(588,350),(210,356)]
def immune(im,t,k,hot=0.):
    """k 0..1 arrival"""
    for i,(x,y) in enumerate(DENP):
        s=DEN[i%2];pst(im,s,x+1.5*math.sin(t*1.7+i),y+1.2*math.sin(t*2.1+i*2))
    if k<=0:return
    for li,tx,ty_,dl,kd,j in IMM:
        q=cl((k*2.1-dl)/1.05)
        if q<=0:continue
        ap=(CAPS[li],DEJ[CAPS[li]]+22)
        if q<.55:u=q/.55;x=ap[0]-9+3*math.sin(u*6);y=lp(620,ap[1],u**.8)
        else:u=ss(q,.55,1.);x=lp(ap[0],tx,u);y=lp(ap[1],ty_,u)
        a=.8+1.4*hot;x+=a*math.sin(t*(3+hot*5)+j*1.7);y+=a*math.cos(t*(2.6+hot*4)+j)
        S_=EOS if kd=='E' else LYM;pst(im,S_[j%2],x,y)
        if hot>0 and q>=1 and (t*2.3+j*.37)%1<.22:cv2.circle(im,(int(x),int(y)),int(17+20*((t*2.3+j*.37)%1)),(255,226,130),1)
def beacon(im,x,y,on,t):
    """red alarm lamp on a bracket"""
    x,y=int(x),int(y);ph=t*7.5;sw=math.cos(ph)
    if on>0:
        for s in(-1,1):
            c=s*sw
            if c>-.2:
                L=170*max(.15,c)*on;P=np.array([(x,y),(x+s*L,y-58*on),(x+s*L,y+58*on)],np.int32);k=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(k,[P],1);y0,y1=max(0,y-64),y+64;ds=np.hypot(XX[y0:y1]-x,YY[y0:y1]-y);kk=(k[y0:y1]>0)&(BB[y0:y1]<.72*np.clip(1-ds/(L+1),0,1)**.8);q=im[y0:y1];q[kk]=np.clip(q[kk]*.62+np.array([255,40,50])*.52,0,255).astype(np.uint8)
        glow(im,x,y,46,(230,30,40),.75*on*(.6+.4*abs(math.sin(ph))))
    I,d=ID_(im[max(0,y-30):y+30,x-30:x+30]);o=(30,30);ol=(12,6,16);b=(30,10)
    d.rectangle((18,40,42,47),fill=(70,74,96),outline=ol);d.rectangle((20,41,40,42),fill=(150,156,180));d.pieslice((18,16,42,54),180,360,fill=(196,24,40) if on>0 else (92,26,40),outline=ol);d.rectangle((18,35,42,40),fill=(196,24,40) if on>0 else (92,26,40));d.line((18,35,18,40),fill=ol);d.line((42,35,42,40),fill=ol)
    if on>0:d.ellipse((26+int(5*sw),24,34+int(5*sw),34),fill=(255,226,190))
    d.line((23,22,23,34),fill=(255,150,150) if on>0 else (150,70,84));im[max(0,y-30):y+30,x-30:x+30]=np.array(I)
BUL=[]
def bulb(im,x,y,on,mask=None):
    """corridor lamp hanging from the tunnel roof"""
    x,y=int(x),int(y)
    if not(4<x<im.shape[1]-4 and 8<y<im.shape[0]-12):return
    im[y-7:y,x]=(20,10,16);im[y-1:y+2,x-3:x+4]=(60,40,40);im[y+2:y+6,x-2:x+3]=(255,240,190) if on else (84,66,70);im[y+3:y+5,x-3:x+4]=(255,214,120) if on else (70,54,60)
FLK=[ballr(1,'000000')]
def _flake(n,s):
    r=np.random.default_rng(s);w,h=int(r.uniform(18,34)),int(r.uniform(5,8));im=np.zeros((h+6,w+6,3),np.uint8);yy,xx=np.mgrid[0:h+6,0:w+6];c=(yy-(h+5)/2-1.6*np.sin(xx*.16+s));m=(np.abs(c)<h/2*(1-np.abs((xx-(w+5)/2)/(w/2+.5))**4).clip(0,1)**.5);v=.62-.09*c+.10*noise(h+6,w+6,1.5,s);return rgba(ramp(np.clip(v,0,.99),hx('684a52 8c6864 b08a76 cfac8c e6caa4 f4e2c2'),.7),m,(34,20,34))
FL0=[_flake(0,s) for s in range(1,9)];FLKS=[[rsz(f,1.,a) for a in range(0,360,30)] for f in FL0]
def flakes(im,t,n,seed=2,x0=60,x1_=800,sp=1.):
    r=np.random.default_rng(seed)
    for i in range(int(n)):
        x=r.uniform(x0,x1_);u=(t*r.uniform(.30,.55)*sp+r.uniform())%1;f=FLKS[i%8];X_0=x+70*u+10*math.sin(u*9+i);Y0=SURF[int(cl(x,0,SW-1))]-3-130*u**1.15;pst(im,f[int(t*4*r.uniform(.5,1.3)+i)%12],X_0,Y0)
def creamtop(im,t,q,th=17):
    """white cream over the surface up to x=q"""
    a,b=70,int(SURF.max())+4;xx=x1;hgt=th*(1+.10*np.sin(xx*.06+1)+.06*np.sin(xx*.17))*np.clip((q-xx)/10+.2,0,1)+13*np.exp(-((xx-q+16)/20)**2)*(xx<q+6);hgt=np.where(xx<q+6,hgt,0);y=YY[a:b];top=(SURF-hgt)[None];k=(y>=top)&(y<SURF[None]+2);v=.62+.26*np.clip(1-(y-top)/9,0,1)-.10*np.clip((y-top)/20,0,1)+.05*np.sin(XX[a:b]*.21+y*.4)+.05*np.sin(XX[a:b]*.05);im[a:b][k]=ramp(np.clip(v,0,.99),hx('8a94ac aab4c8 c8d0de e2e8f0 f4f7fa ffffff'),.7)[k];e=(np.abs(y-top)<.9)&(hgt[None]>1);im[a:b][e]=(40,40,66)
def skin(t,dig=TX1,shed=0.,mt=None,eggs=99,poo=99,lamps=1.,imm=0.,hot=0.,bea=None,cream=None,drops=0.,fl=0,lit_=None,wake=0.,dead=(),mdig=False,allerg=0.,web=True):
    im=BGS.copy();A,OP=ty_open(dig);s=int(round(shed));a,b=150,330;k=SCM[a:b];src=A[a+s:b+s];im[a:b][k]=src[k];op=np.zeros((SH,SW),bool);op[a:b]=OP[a+s:b+s]&k
    e=np.abs(YY[a:b]-SURF[None])<1.1;im[a:b][e&~op[a:b]]=(250,232,204);
    if s>4:                                                       # open trough: remove rim line where the burrow has reached the air
        pass
    Lm=[x for x in LAMPS if x<dig-46]
    if lamps>0:
        for i,x in enumerate(Lm):
            fk=1 if lamps>=1 else (1 if (t*13+i*3.1)%1<lamps else 0);yy=ty(x)-RT+9-s
            if yy>SURF[x]+4:
                if fk:glow(im,x,yy+14,44,(210,120,44),.72,op)
                bulb(im,x,yy,fk)
    vis=lambda x,y:y>SURF[int(cl(x,0,SW-1))]-2
    def thing(sp,x,y,i):
        y2=y-s;x2=x
        if not vis(x,y2+4):u=(SURF[int(x)]-2-(y2+4));y2-=u*1.6;x2+=u*.9+6*math.sin(u*.2+i)
        if y2>-20:pst(im,sp,x2,y2)
    for i,(x,j) in enumerate(NMK['eggs']):
        if i<eggs and x<dig-40:thing(EGG[j%4],x,FLOORY(x)-8,i)
    for i,(x,j) in enumerate(NMK['poo']):
        if i<poo and x<dig-30:thing(POO[j%4],x,FLOORY(x)-2-(i%3),i+9)
    for x,f in dead:thing(DEADG[f],x,FLOORY(x)-20,x)
    if mt is not None:
        md,x,f=mt;sp={'walk':WALK,'roll':ROLL,'dead':DEADG}[md][f];thing(sp,x,FLOORY(x)-(25 if md=='walk' else 22),0)
        if mdig and md=='walk':
            r=np.random.default_rng(int(t*14))
            for _ in range(9):xx,yy=int(x+44+r.uniform(-10,8)),int(ty(x)-s+r.uniform(-20,24));im[yy:yy+2,xx:xx+3]=(240,214,176)
    if lit_ is not None:
        for i,(x,y) in enumerate(K_['nuc']):
            w=lit_(i,x,y)
            if w is not None and w!=lit(i):pst(im,(NUL if w else NUD)[i%3],x,y)
    for i,L in enumerate(LOOPS):                                  # blood runs through the loops
        for j in range(8):
            u=((t*.33+j/8+i*.13)%1)*(len(L)-1);q=int(u);p=L[q]
            if p[1]<SH-4:pst(im,RBC[(j+i)%4],p[0],p[1])
    if bea:beacon(im,bea[0],bea[1],bea[2],t)
    if imm>=0:immune(im,t,imm,hot)
    if allerg>0:
        r=np.random.default_rng(8)
        for i in range(int(46*allerg)):
            x0=[p[0] for p in NMK['eggs']+NMK['poo']][i%21]+r.uniform(-14,14) if i%4 else 690+r.uniform(-30,20);u=(t*r.uniform(.45,.75)+r.uniform())%1;y=lp(FLOORY(x0)-3,392,u);x=x0+lp(0,(440-x0)*.25,u)+4*math.sin(u*10+i);x,y=int(x),int(y);im[y-2:y+3,x-1:x+2]=(40,20,10);im[y-1:y+2,x-2:x+3]=(40,20,10);im[y-1:y+2,x-1:x+2]=(255,196,60);im[y-1,x-1]=(255,246,190)
    if cream is not None:creamtop(im,t,cream)
    if drops>0:
        r=np.random.default_rng(5)
        for i in range(60):
            x=r.uniform(40,820);u=(t*r.uniform(.5,.9)+r.uniform())%1
            if x>(cream or 0) or u>drops:continue
            y=SURF[int(x)]+u*(FLOORY(x)-SURF[int(x)]+6);x,y=int(x+2*math.sin(u*9+i)),int(y);im[y-2:y+3,x-1:x+2]=(70,90,120);im[y-1:y+2,x-2:x+3]=(70,90,120);im[y-1:y+2,x-1:x+2]=(226,244,255)
    if fl:flakes(im,t,fl)
    return im
# ------------------------------------------------------------------ hands under the lamp
HD=pk('hands');OPN=HD['open'];CLW=HD['claw']
_w=lambda f,j:np.array(OPN['J'][f][j]);WEB=((_w(2,0)*.52+_w(2,1)*.48)+(_w(3,0)*.52+_w(3,1)*.48))/2;WEB2=((_w(3,0)*.52+_w(3,1)*.48)+(_w(4,0)*.52+_w(4,1)*.48))/2
def quilt():
    u=(X*.8+Y*.6)/46;w=(-X*.6+Y*.8)/46;w+=.10*np.sin(u*2.1);u+=.08*np.sin(w*2.7);fu,fw=u%1,w%1;c=((np.floor(u)+np.floor(w))%2);v=.30+.34*np.clip(1-np.hypot(fu-.42,fw-.40)*1.3,0,1)+.05*noise(H,W,1.4,4)+.06*noise(H,W,20,5)
    a=ramp(np.clip(v,0,.99),hx('0a1620 10242e 183842 245058 34686c 4e8684'),.9);b=ramp(np.clip(v,0,.99),hx('101028 1a1a3e 2a2a58 3e3c74 565290 7670aa'),.9);im=np.where(c[...,None]>0,a,b);s=(np.minimum(fu,1-fu)<.035)|(np.minimum(fw,1-fw)<.035);im[s]=(8,10,20);st=s&(((X+Y)%6)<3);im[st]=(120,130,150)
    L=np.exp(-(((X-60)/170)**2+((Y-90)/190)**2));return np.clip(im*(.55+.75*L)[...,None]+np.array([64,34,6])*L[...,None],0,255).astype(np.uint8)
QLT=quilt();OX,OY=-22,24      # hand sprite offset on the canvas
LGT=(.72+.42*np.exp(-(((X-90)/170)**2+((Y-120)/230)**2)))[...,None]*np.array([1.06,1.0,.92])
WX,WY=WEB+np.array([OX,OY])
def handbase():
    im=QLT.copy();m=np.zeros((H,W),bool);a=np.zeros((H,W,3),np.uint8);h,w=OPN['m'].shape
    x0=max(0,OX);sx=max(0,-OX);ww=min(w-sx,W-x0);m[OY:H,x0:x0+ww]=OPN['m'][:H-OY,sx:sx+ww];a[OY:H,x0:x0+ww]=OPN['im'][:H-OY,sx:sx+ww]
    s=np.roll(np.roll(m,16,1),12,0)&~m;s[:12]=False;s[:,:16]=False;im[s]=(im[s]*.42).astype(np.uint8);o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[o]=(20,8,12);im[m]=np.clip(a*LGT,0,255).astype(np.uint8)[m];return im,m
HB0,HBM=handbase()
def rash(im,q):
    r=np.random.default_rng(6)
    for (cx,cy),n in((WX-1,WY+4),16),((WEB2[0]+OX,WEB2[1]+OY+4),9):
        for i in range(n):
            x,y=int(cx+r.normal(0,11)),int(cy+r.normal(4,11))
            if r.uniform()>q or not HBM[y,x]:continue
            R=r.integers(1,3);cv2.circle(im,(x,y),int(R)+1,(176,76,60),-1);cv2.circle(im,(x,y),int(R),(214,96,76),-1);im[y-1,x-1]=(248,176,150)
BL=bez([(0,0),(8,6),(-3,13),(9,19),(1,27),(8,33)],40)+np.array([WX-6,WY+6])
def burrow(im,q,t=0,new=False,at=None):
    P=(BL if at is None else BL-BL[0]+np.array(at))[:max(2,int(40*q))]
    P=[np.round(P).astype(np.int32)]
    if new:cv2.polylines(im,P,False,(255,214,90) if int(t*6)%2 else (240,150,50),5)
    cv2.polylines(im,P,False,(120,56,44),3);cv2.polylines(im,P,False,(244,214,190),1)
TOP=[rsz(rgba(d['im'],d['m'],(20,8,14)),1.) for d in MT['top']]
TSM=[small(d,.30,ol=(40,14,12)) for d in MT['top']]
def hand(t,sc=0.,f=4.2,enter=1.,rs=1.,bur=None,mite_=None,red=0.):
    """sc scratch strength, f strokes a second"""
    im=HB0.copy()
    if red>0:
        g=np.exp(-(((X-WX)/26)**2+((Y-WY-6)/24)**2))*red;k=HBM&(g>.07+BM*.86);im[k]=np.clip(im[k]*np.array([1.04,.74,.72])+np.array([18,0,0]),0,255).astype(np.uint8)
    if rs>0:rash(im,rs)
    if bur is not None:burrow(im,*bur)
    if mite_ is not None:
        x,y,a=mite_;s=TSM[int(t*14)%8];pst(im,rsz(s,1.,a),x,y)
    if enter>0:
        ph=2*math.pi*f*t;p=.5+.5*math.sin(ph);d=CLW[int(round(cl(p*sc if sc else .2)*4))];k=(sc>0);cx,cy=CLW[0]['J'][2][3];cy=(cy+CLW[0]['J'][3][3][1])/2;x0=int(round(WX-11-cx-(7*p-3)*k*1.+(1-enter)*230));y0=int(round(WY+7-cy+(13*p-6)*k-(1-enter)*70))
        m=d['m'];h,w=m.shape;a,b=max(0,-x0),max(0,-y0);c,e=min(w,W-x0),min(h,H-y0)
        if c>a and e>b:
            mm=np.zeros((H,W),bool);mm[y0+b:y0+e,x0+a:x0+c]=m[b:e,a:c];s=np.roll(np.roll(mm,9,1),11,0)&~mm;s[:11]=False;s[:,:9]=False;im[s]=(im[s]*.55).astype(np.uint8);o=(cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0)&~mm;im[o]=(20,8,12);z=im[y0+b:y0+e,x0+a:x0+c];q=m[b:e,a:c];z[q]=np.clip(d['im'][b:e,a:c]*1.12*LGT[y0+b:y0+e,x0+a:x0+c],0,255).astype(np.uint8)[q]
        if sc>0 and p>.75:
            for i in range(5):an=-2.4+i*.42;cv2.line(im,(int(WX+22*math.cos(an)),int(WY-6+20*math.sin(an))),(int(WX+31*math.cos(an)),int(WY-6+29*math.sin(an))),(255,236,190),1)
    r=np.random.default_rng(2)
    for i in range(14):x,y=int((r.uniform(0,W)+t*7*r.uniform(.4,1))%W),int((r.uniform(0,300)+9*math.sin(t*.8+i)));im[y:y+1,x:x+1]=(255,226,160)
    return im
