"""tension pneumothorax. Every organ is ray traced from the HRA body (geo.py, bake.py); the flap close-up is painted by hand."""
from kit import *
import kit
_b=kit._b
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter
D=os.path.dirname(os.path.abspath(__file__))+'/'
def ck(n):
    if n=='G' and not os.path.exists(D+'cache/G.pkl'):return None
    return pickle.load(open(D+'cache/'+n+'.pkl','rb'))
PT_=json.load(open(D+'pts.json'))
C,DUR=cues('tension',dict(how=('how',0,-.05),look=('look at',0,-.08),hole=('a hole',0,-.05),flap=('and that',0,-.05),in1=('when he',0,-.05),slips=('air slips',0,-.02),out1=('when he',1,-.05),shuts=('flap shuts',0,.12),so=('so the',0,-.05),never=('and it',0,-.05),
    breath=('breath after',0,-.08),climbs=('the pressure',0,-.05),first=('first the',0,-.05),falls1=('collapses',0,-.08),heart=('then the',0,-.05),shove=('shoved',0,-.10),veins=('and the',0,-.08),squeeze=('squeezed',0,-.12),noin=('no blood',0,-.06),noout=('so no',0,-.05),press=('his pressure',0,-.05),neck=('his neck',0,-.08),
    some=('someone says',0,-.08),no=('no he',0,-.06),low=('low pressure',0,-.08),silent=('and one',0,-.05),know=('you already',0,-.06),vent=('and dont',0,-.08),pumps=('that just',0,-.06),let=('let the',0,-.08),needle=('a needle',0,-.05),fourth=('fourth or',0,-.05),hear=('hear that',0,-.28),fills=('the heart fills',0,-.08),drain=('then a',0,-.06),now=('and now',0,-.08),save=('is saving',0,-.05)),1.0)
YS=C
RIM=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W]
AIRP=hx('1c4a66 4f9cc0 9fd8ea e4f8ff');OUTL=(8,24,40)
# ------------------------------------------------------------------ static backdrops
def glass():
    y0,x0,a,m,z=ck('Cglass');Z=np.full((H,W),-9.);M_=np.zeros((H,W),bool);Z[y0:y0+a.shape[0],x0:x0+a.shape[1]]=z;M_[y0:y0+a.shape[0],x0:x0+a.shape[1]]=m
    bg=bgd('060910 0a0f1a 101826 182234',4,(150,230,120));zf=gaussian_filter(np.where(M_,Z,Z[M_].min()),1.2);gy,gx=np.gradient(zf);nz=1/np.sqrt(1+(gx**2+gy**2)*(520/.56)**2);v=np.clip((1-nz)**1.3*.95+.10+.05*noise(H,W,3,8),0,.99)
    k=ramp(v,hx('0a1424 10203a 173152 21486e 3370a0 5aa6cc a4def0'),.9);im=bg.copy();im[M_]=k[M_];e=M_&~(cv2.erode(M_.astype(np.uint8),np.ones((3,3)))>0);im[e]=(120,200,226);return im
GL=glass()
PBG=bgd('0c1220 121a2c 1b2740 283a58 3a5276',2,(150,150,95))
CA={k:ck(k) for k in('Ccage','Crl','Cll','Cmisc','Cheart','Pcage','Prl','Pll','Pmisc','Pheart')};PMAN=ck('Pman');BIG=ck('G');LAT=ck('L');NK=ck('N')
def place(im,z,c,dx=0,dy=0,dim=None):
    y0,x0,a,m,zz=c;y0+=dy;x0+=dx;h,w=m.shape;ya,xa=max(0,-y0),max(0,-x0);yb,xb=min(h,H-y0),min(w,W-x0)
    if yb<=ya or xb<=xa:return
    s=(slice(y0+ya,y0+yb),slice(x0+xa,x0+xb));q=(slice(ya,yb),slice(xa,xb));k=m[q]&(zz[q]>z[s]);im[s][k]=a[q][k];z[s][k]=zz[q][k]
def mk(c,dx=0):
    M_=np.zeros((H,W),bool);y0,x0,a,m,z=c;x0+=dx;h,w=m.shape;xb=min(w,W-x0);M_[y0:y0+h,x0:x0+xb]=m[:,:xb];return M_
SPX=dict(C=.036*520/.56,P=.036*520/.70)
def _cav(g):
    M_=np.zeros((H,W),bool)
    for d in np.linspace(0,SPX[g]*1.05,8):M_|=mk(CA[g+'rl'][0][2],int(d))
    return cv2.morphologyEx(M_.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9)))>0
CAV={g:_cav(g) for g in 'CP'}
def _spots(g,n,md):
    r=np.random.default_rng(11);ys,xs=np.nonzero(cv2.erode(CAV[g].astype(np.uint8),np.ones((9,9))));o=[]
    for _ in range(9000):
        j=r.integers(len(ys));p=(xs[j],ys[j])
        if all((p[0]-a)**2+(p[1]-b)**2>md*md for a,b in o):o.append(p)
        if len(o)>=n:break
    return o
SPOT=dict(C=_spots('C',110,11),P=_spots('P',90,8))
def _spr(r,pal,ol):
    k=np.zeros((H,W,3),np.uint8);k[:]=(255,0,255);_b(k,20,20,r,pal,ol);k=k[8:33,8:33];return k,(k!=(255,0,255)).any(-1)
_BS={}
def ball(im,x,y,r,pal,ol):
    key=(r,pal.tobytes())
    if key not in _BS:_BS[key]=_spr(r,pal,ol)
    a,m=_BS[key];x=int(round(x))-12;y=int(round(y))-12;ya,xa=max(0,-y),max(0,-x);yb,xb=min(25,im.shape[0]-y),min(25,im.shape[1]-x)
    if yb>ya and xb>xa:q=(slice(ya,yb),slice(xa,xb));s=im[y+ya:y+yb,x+xa:x+xb];s[m[q]]=a[q][m[q]]
def bead(im,x,y,r=3):ball(im,x,y,r,AIRP,OUTL)
def body(g,t,k,s,b,press,hr=2.1,front=.0,fill=None,hole=True,puff=0.,bg=None,beads=True):
    """the chest: k lung collapse, s shove, b breath 0..1, press 0..1 trapped air"""
    im=(GL if g=='C' else PBG).copy() if bg is None else bg.copy();z=np.full((H,W),-8.);A=CA;bi=int(round(b*2));sh=SPX[g]
    rl=A[g+'rl'];nk=len(rl)-1;ki=int(round(cl(k)*nk));ll=A[g+'ll'];ns=len(ll)-1;si=int(round(cl(s)*ns));ms=A[g+'misc'];hs=A[g+'heart'];nh=len(hs[0])
    place(im,z,A[g+'cage']['back'][bi]);j=~ (z<-7);im[j]=(im[j]*.80+np.array([10,18,34])*.2).astype(np.uint8)
    place(im,z,ms['di'][min(ns,int(round(max(s,k*.5)*ns)))][bi]);place(im,z,ll[si][bi]);z1=z.copy();place(im,z,rl[ki][bi],int(round(s*sh)));rm=(z>z1+1e-4)
    if press>.02 and beads:
        cav=CAV[g]&~rm&(z<.02);w=.10+.34*press;q=cav&(RIM<w);im[q]=(im[q]*.40+np.array([110,206,236])*.60).astype(np.uint8)
        n=int(len(SPOT[g])*press);a=1.2+3.2*press
        for i,(x,y) in enumerate(SPOT[g][:n]):
            x+=a*math.sin(t*(5+i%5)+i*2.1);y+=a*math.cos(t*(4+i%7)+i*1.3)
            if cav[int(cl(y,0,H-1)),int(cl(x,0,W-1))]:bead(im,x,y,3 if i%3 else 4)
    hx_,hy_=np.array(PT_['h'+g][int(round(cl(k)*8))]);hx_+=s*sh
    if hole and k<.9:
        cv2.circle(im,(int(hx_),int(hy_)),5 if g=='C' else 3,(60,6,14),-1);cv2.circle(im,(int(hx_),int(hy_)),3 if g=='C' else 2,(8,4,12),-1);cv2.circle(im,(int(hx_),int(hy_)),6 if g=='C' else 4,(255,120,104),1)
        for i in range(int(7*puff)):
            q=(t*2.3+i/7)%1;an=math.pi*(1.0+.55*math.sin(i*2.4));bead(im,hx_+math.cos(an)*(6+26*q),hy_-math.sin(an)*(6+26*q),3 if i%2 else 2)
    si2=int(round(s*ns));res=int(round((s-si2/ns)*sh));place(im,z,ms['air'][si2]);place(im,z,ms['ijv'][si2]);f=s if fill is None else fill;fi=int(round(cl(f)*ns));place(im,z,hs[fi][int((t*hr%1)*nh)],res+int(round((si2-fi)/ns*sh)))
    if front:
        y0,x0,a,m,zz=A[g+'cage']['front'][bi];q=m&(RIM[y0:y0+m.shape[0],x0:x0+m.shape[1]]<front);r=im[y0:y0+m.shape[0],x0:x0+m.shape[1]];r[q]=(a[q]*.75+np.array([40,70,90])*.25).astype(np.uint8)
    return im,(hx_,hy_)
def br(t,T=.8):return .5-.5*math.cos(2*math.pi*t/T)
WIN=np.hypot((_X-150)/106.,(_Y-292)/112.) if '_X' in globals() else np.hypot((X_-150)/106.,(Y_-292)/112.)
def person(t,k,s,b,press,mood='bad',win=1.,blink=True,hr=2.1):
    """the patient, with a window through the skin of his chest"""
    P=PMAN[int(round(b*2))];mood='shut' if blink and (t%2.3)>2.18 else mood;im=PBG.copy();z=np.full((H,W),-9.);place(im,z,P[mood])
    if win>0:
        I,h=body('P',t,k,s,b,press,hr,hole=press>0,puff=b if k<.9 and press>0 else 0,bg=ramp(np.clip(.25+.05*noise(H,W,4,3),0,.99),hx('0a0710 180c1a 2a1424'),.8));d=WIN+.03*np.sin(np.arctan2(Y_-292,X_-150)*9);q=(d+(RIM-.5)*.16<win)&(z>-8);im[q]=I[q];e=(np.abs(d-win*1.03)<.022)&(z>-8);im[e]=(92,28,30);e=(np.abs(d-win*1.03-.03)<.014)&(z>-8);im[e]=(255,190,150)
    return im
# ------------------------------------------------------------------ instruments
def hud(v,t,air=None,bp=None,y=26):
    if air is not None:
        x,w,h=11,122,44;v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y:y+h,x:x+w]=(12,26,32);c=(90,210,240) if air<.45 else (255,186,70) if air<.8 else (255,74,88);v[y:y+2,x:x+w]=c;txt(v,(x+7,y+6),'TRAPPED AIR',SK,(150,200,200))
        n=int(round(14*cl(air)))
        for i in range(14):v[y+21:y+36,x+7+i*8:x+7+i*8+6]=c if i<n and not(air>.8 and i==n-1 and int(t*8)%2) else (34,52,60)
        
        for i in range(n-1):v[y+21:y+23,x+7+i*8:x+13+i*8]=np.minimum(255,np.array(c)+60)
    if bp is not None:
        x,w,h=138,121,44;v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y:y+h,x:x+w]=(12,26,32);c=(70,240,170) if bp>=100 else (255,186,70) if bp>=80 else (255,74,88);v[y:y+2,x:x+w]=c;txt(v,(x+7,y+6),'BLOOD PRESSURE',SK,(150,200,200));a=(bp-45)/80
        xs=np.arange(x+7,x+62);ph=(t-(x+62-xs)*.022)*2.1%1;yy=(y+37-20*a*np.exp(-((ph-.25)/.13)**2)-8*a*np.exp(-((ph-.52)/.12)**2)).astype(int);cv2.polylines(v,[np.stack([xs,yy],1).astype(np.int32)],False,c,1);txt(v,(x+w-7,y+29),str(int(bp)),VT(32),(255,225,225) if bp<80 and int(t*8)%2 else c,'rm')
# ------------------------------------------------------------------ the flap, painted: chest wall | trapped air | lung
YC=172
def _lungtex():
    h,w=H,360;r=np.random.default_rng(7);Yq,Xq=np.mgrid[0:h,0:w].astype(float);sx,sy=27.,25.;U=Xq/sx+.12*noise(h,w,9,1);V=Yq/sy+.12*noise(h,w,9,2);gu,gv=np.meshgrid(np.arange(-2,w/sx+3),np.arange(-2,h/sy+3));P=np.stack([gu+.5*(gv%2)+r.uniform(-.34,.34,gu.shape),gv+r.uniform(-.28,.28,gu.shape)],-1).reshape(-1,2)
    d,i=cKDTree(P).query(np.stack([U,V],-1).reshape(-1,2),k=2);g=((d[:,1]-d[:,0])*sx).reshape(h,w);q=P[i[:,0]].reshape(h,w,2);du,dv=U-q[...,0],V-q[...,1]
    WALL=hx('7c2c40 a4475a c66a78 e2919a f6bcbc ffe2dc');IN=hx('1c0a18 2e1022 451a30 5e2840 783850');im=ramp(np.clip(.46+.30*(dv*.9+du*.6)+.10*noise(h,w,3,3),0,.99),IN,.9);k=g<8.5;im[k]=ramp(np.clip(.55-.55*(dv*1.1+du*.5)*(g/8.5)+.10*noise(h,w,2,4),0,.99),WALL,.8)[k];e=(g>=8.5)&(g<10);im[e]=(24,6,16);im[(g<1.0)]=(120,34,54)
    cap=(np.abs(g-3.8)<1.5)&(noise(h,w,3.2,9)>.55);im[cap]=(196,34,44);im[cap&(np.roll(cap,1,0)==0)]=(255,130,110)
    # airway to the hole
    yc=YC+5*np.sin(Xq/46.);dd=np.abs(Yq-yc);hw=15.;k=dd<hw+13;im[k]=ramp(np.clip(.56-.030*(Yq-yc)*np.sign(dd-hw)*.6+.12*np.sin(Xq*.9)+.08*noise(h,w,2,6),0,.99),hx('5c1e34 8c3a4e b65e6a d88a8c f2b6ac ffe0d2'),.8)[k];im[(dd>hw+11.5)&k]=(40,10,24)
    m=(dd>hw)&(dd<hw+6);im[m]=ramp(np.clip(.62+.2*np.sin(Xq*1.25)-.02*(Yq-yc),0,.99),hx('8a3e58 bc6c7c e2a0a0 fcd4c4'),.6)[m];n=m&(np.abs(dd-hw-3.2)<1.4)&(np.sin(Xq*1.25)>.55);im[n]=(92,34,84);im[(dd>hw-1.2)&(dd<=hw)]=(34,8,22);k=dd<=hw-1.2;im[k]=ramp(np.clip(.32+.018*(Yq-yc)+.06*noise(h,w,3,5),0,.99),hx('0a0a18 101428 182040 223054'),.9)[k]
    # shiny outer skin of the lung
    k=(Xq<8)&(dd>hw+1);im[k]=ramp(np.clip(.95-.10*Xq+.07*noise(h,w,2,10),0,.99),hx('8a3048 b85468 dc8488 f6b8b0 fff0e6'),.7)[k];im[(Xq<1.3)&(dd>hw+1)]=(30,6,18);im[(np.abs(Xq-8)<.8)&(dd>hw+8)]=(70,18,34);return im
RIBY=(90,250,410)
def _wall():
    h,w=H,112;r=np.random.default_rng(3);Yq,Xq=np.mgrid[0:h,0:w].astype(float);im=np.zeros((h,w,3),np.uint8);wv=2.5*np.sin(Yq/52.)+1.0*noise(h,w,14,2);x=Xq+wv
    sk=ramp(np.clip(.62-.045*(x-0)+.10*noise(h,w,2,1),0,.99),hx('6a2a22 9c4c38 cc7c58 eeaa82 ffd8b4'),.8);fa,_,_=cells(h,w,13,12,hx('8a5a18 b8822a dcae48 f2d272 fff0b0'),(96,56,16),5);st=np.sin((x*.55+Yq*.95+3*noise(h,w,7,3))*.62);mu=ramp(np.clip(.44+.24*st+.09*noise(h,w,2,8)-.10*((x-66)/30)**2,0,.99),hx('3a0810 5e121a 861f24 ac3634 cc5a4c ec8e78'),.8)
    im[:]=mu;k=x<40;im[k]=fa[k];im[np.abs(x-40)<1]=(70,22,22);k=x<13;im[k]=sk[k];im[np.abs(x-13)<.9]=(96,40,34);im[x<1.3]=(40,14,14)
    for yy in RIBY:
        for (cx,cy,rx,ry) in((70,yy,18,27),):
            e=((x-cx)/rx)**2+((Yq-cy)/ry)**2;k=e<1;im[k]=ramp(np.clip(.82-.020*(x-cx)-.012*(Yq-cy)+.08*noise(h,w,1.5,6),0,.99),hx('6e5a40 9a8462 c4b088 e6d8b4 fffaea'),.7)[k];k=e<.52;s,_,gp=cells(h,w,6,6,hx('5a1a1e 7e2c2c a8483e c87058'),(236,214,176),9);im[k]=s[k];im[(e<1)&(e>.90)]=(34,18,18);im[(e<.56)&(e>.50)]=(120,92,66)
        for j,(px,py,p) in enumerate(((74,yy+33,hx('1c2a5a 3a55a0 6a8ad0 c0d4f4')),(72,yy+43,hx('5a0c14 a41e26 e0483e ffb09a')),(74,yy+51,hx('7a5410 c09030 eccc60 fff4c0')))):M.blob(im,px,py,5.5 if j<2 else 3.6,5 if j<2 else 3.6,p,(24,6,16))
    k=(x>96);im[k]=ramp(np.clip(.95-.10*(x-96)+.06*noise(h,w,2,12),0,.99),hx('8a3048 b85468 dc8488 f6b8b0 fff0e6'),.7)[k];im[np.abs(x-96)<.8]=(70,18,34);m=x<104;im[(x>102.6)&m]=(30,6,18);return im,m
OUTS=bgd('0c1220 14203a 1e3050 2c456c 3f6290',9,(20,374,90));LT=_lungtex();WL,WLM=_wall();SPC=ramp(np.clip(.30+.10*noise(H,W,22,6)+.10*np.sin(Y_/70),0,.99),hx('070a16 0d1428 152040 20305a'),.9)
RT=np.random.default_rng(21);TG=[(RT.uniform(.10,.90),RT.uniform(-1,1)) for _ in range(80)]
def flapscene(t,opens,gap,b,vent=None,slam=None):
    """opens: list of (start,end) in-breaths; gap px of trapped air; vent: time the needle opened"""
    im=SPC.copy();q=RIM<.10+.30*cl((gap-20)/90);im[q]=(im[q]*.45+np.array([96,170,206])*.40).astype(np.uint8);wx=-int(round(4*b));Ls=104+wx+gap;L=int(Ls);im[:,L:]=LT[:,:W-L]
    # flap angle 0 shut .. 1 open
    a=0.
    for s,e in opens:
        a=max(a,ss(t,s,s+.22)*(1-ss(t,e,e+.10)));q=t-e-.10
        if 0<q<.5:a=max(a,.16*math.exp(-q*9)*abs(math.sin(q*26)))
    if a>.5:a-=.06*math.sin(t*23)
    yc=YC+5*math.sin(0);live=any(s<=t<e for s,e in opens)
    # breath moving in the airway
    ph=0
    for s,e in opens:ph+=150*max(0,min(t,e)-s)
    ph-=46*(max(0,t-opens[0][0])-sum(max(0,min(t,e)-s) for s,e in opens))
    for i in range(15):
        x=(i*23+7*(i%3)-ph)%345+L-10
        if x>L+12-(16 if live else 0):bead(im,x,YC+5*math.sin((x-L)/46.)+7*math.sin(i*2.6+t*3),4 if i%3 else 3)
    if live:                                             # rushing streaks
        for i in range(5):
            x=L+300-((t*330+i*61)%300);y=int(YC+(-9+4.5*i));cv2.line(im,(int(x),y),(int(x)+16,y),(150,214,240),1)
    n=0
    for w_,(s,e) in enumerate(opens):                     # what got out
        for j in range(int((e-s)/.075)):
            u=t-s-.10-j*.075;q=TG[n%80];n+=1
            if u<0 or s+.1+j*.075>e:continue
            k=1-math.exp(-u*3.2);gx=104+wx+7+q[0]*max(8,gap-14);gy=YC+20+q[1]*(150 if vent is None else 210)*min(1,.35+.65*k);x=lp(L+6,gx,k);y=lp(YC,gy,k**1.3)+2.2*math.sin(t*5+n);x+=1.8*math.cos(t*4.3+n*1.7)
            if vent is not None:
                g=t-vent-(n%37)*.055
                if g>0:
                    p=cl(g/.42);x,y=lp(x,NT[0],p**1.5),lp(y,NT[1],p**1.2)
                    if p>=1:continue
            bead(im,x,y,4 if n%4 else 5)
    im[:,:112][np.roll(WLM,wx,1)&(np.arange(112)<112+wx)]=np.roll(WL,wx,1)[np.roll(WLM,wx,1)&(np.arange(112)<112+wx)]
    im[max(0,YC-24):YC-15,L-3:L+9]=(214,120,120);im[YC-24,L-3:L+9]=(40,10,24)
    an=math.radians(4+66*a);hx0,hy0=L+3,YC-17;p1=(int(hx0-math.sin(an)*37),int(hy0+math.cos(an)*37));m_=(int(lp(hx0,p1[0],.5)-3*a*math.cos(an)),int(lp(hy0,p1[1],.5)-3*a));pl=np.array(bez([(hx0,hy0),m_,p1],9)).round().astype(np.int32)
    for w_,c,o in((13,(26,6,18),0),(10,(176,70,84),0),(7,(228,132,132),-1),(3,(255,214,200),-2)):cv2.polylines(im,[pl+np.array([o,0])],False,c,w_)
    if slam is not None and 0<=t-slam<.22:
        for i in range(7):
            an2=math.pi*(.55+.9*i/6);r0=22+90*(t-slam);cv2.line(im,(int(L+r0*math.cos(an2)),int(YC+r0*math.sin(an2))),(int(L+(r0+9)*math.cos(an2)),int(YC+(r0+9)*math.sin(an2))),(255,240,200),2)
    return im,(L,YC)
NT=(128,374)
def needle(im,x,y,L_=190,hub=True,t=0,flow=False):
    """steel needle, tip at x,y pointing right"""
    I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(16,18,30);d.polygon([(x-L_,y-5),(x-14,y-5),(x,y+5),(x-L_,y+5)],fill=(176,190,204),outline=ol);d.line((x-L_,y-3,x-14,y-3),fill=(246,250,255));d.line((x-L_,y+3,x-6,y+3),fill=(110,122,142));d.line((x-L_,y,x-9,y),fill=(30,44,66),width=3)
    im[:]=np.array(I)
    if flow:
        for i in range(12):
            q=(t*3.4+i/12)%1;xx=int(x-8-q*L_);im[y-1:y+2,xx-3:xx+1]=(214,246,255)
# ------------------------------------------------------------------ big heart (same framing as the flat line film)
def bigheart(t,lv,hr=2.1,jam=0.,flow=1.,out=1.):
    im=CH.copy();q=int(round(lv));y0,x0,a,m,z=BIG[q][int((t*hr%1)*8)];h=min(m.shape[0],H-38-y0);k=m[:h].copy();fy=np.clip((np.arange(y0,y0+h)-335)/80,0,1)[:,None];k&=RIM[:h,:m.shape[1]]>=fy;s=im[38+y0:38+y0+h,15+x0:15+x0+m.shape[1]];o=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;s[o]=(8,4,10);s[k]=a[:h][k]
    def run(P,n,sp,stop,pal,seed):
        P=np.array(P)+[15,38];L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
        for i in range(n):
            u=((t*sp+i/n)%1);lim=stop;d=u*L[-1]
            if lim is not None:
                lane=i%3;cap=L[-1]*lim-(i//3)*9;d=min(cap,d+0) if d>cap or jam>.9 else d
                if cap<0:continue
            x,y=np.interp(d,L,P[:,0]),np.interp(d,L,P[:,1]);x+=(-7,0,7)[i%3]*(.35 if lim is None and jam>.3 else 1)+1.2*math.sin(t*6+i);ball(im,x,y+1.2*math.cos(t*5+i*2),4,pal,(16,6,30))
    ven=hx('3a1040 742058 a83a6a dc7a94');art=hx('5a0a12 b01c26 ec4a44 ffb4a0')
    run(PT_['svc'],9 if jam<.5 else 15,.75*flow,None if jam<.5 else .34,ven,1);run(PT_['ivc'],7 if jam<.5 else 9,.75*flow,None if jam<.5 else .28,ven,2)
    n=int(round(9*out))
    if n:run(PT_['ao'],n,1.1,None,art,3)
    return im
# ------------------------------------------------------------------ side of the chest
MAL=[PT_[f'mal{i}'] for i in range(3,10)];SITE=(int(PT_['mal6'][0]),int(PT_['mal6'][1]-12))
def side(t,win,nq,glow=0.,inn=0.,rl=1):
    im=PBG.copy();a,m,z=LAT['skin'];im[m]=a[m]
    if win>0:
        ca,cm,cz=LAT['cage'];la,lm,lz=LAT['lung1' if rl else 'lung0'];I=ramp(np.clip(.25+.06*noise(H,W,4,3),0,.99),hx('0a0710 180c1a 2a1424'),.8);I[lm]=(la[lm]*.8).astype(np.uint8)
        for i,(x,y) in enumerate(SIDEB):
            if t>-1 and i<len(SIDEB)*(1 if rl else 0):bead(I,x+2.5*math.sin(t*5+i*2),y+2.5*math.cos(t*4+i),3)
        k=cm&(cz>lz-(0 if True else 9));I[k]=ca[k]
        if glow>0:
            for nme,(p,q) in enumerate(((4,5),(5,6))):
                A_,B_=np.array(PT_[f'lat{p}']),np.array(PT_[f'lat{q}']);po=np.concatenate([A_+[0,7],(B_-[0,7])[::-1]]).round().astype(np.int32);w=np.zeros((H,W),np.uint8);cv2.fillPoly(w,[po],1);w=(w>0)&(RIM<glow*(.62+.30*math.sin(t*9+nme*2)));I[w]=(I[w]*.25+np.array([255,206,70])*.75).astype(np.uint8)
        d=np.hypot((X_-SITE[0]-14)/92.,(Y_-SITE[1]+6)/92.)+.03*np.sin(np.arctan2(Y_-SITE[1]+6,X_-SITE[0]-14)*8);q=(d+(RIM-.5)*.14<win)&m;im[q]=I[q];e=(np.abs(d-win*1.03)<.022)&m;im[e]=(92,28,30);e=(np.abs(d-win*1.03-.03)<.014)&m;im[e]=(255,190,150)
    if glow>0 or nq>0:
        for y in range(196,350,12):
            x=int(np.interp(y,[c[1] for c in MAL],[c[0] for c in MAL]));im[y:y+7,x-1:x+2]=(20,16,24);im[y:y+6,x]=(255,246,220)
    if nq>0:
        sx,sy=SITE;off=int((1-nq)*150);x=sx-off;y=sy+int(off*.35);j_=int(20*inn);I=Image.fromarray(im);dr=ImageDraw.Draw(I);ol=(16,18,30);e=(x-58+j_,y+20-int(j_*.35))
        dr.line((x,y,*e),fill=ol,width=7);dr.line((x,y,*e),fill=(196,208,220),width=4);dr.line((x-1,y-1,e[0],e[1]-1),fill=(252,254,255),width=1)
        b=cv2.boxPoints(((x-74+j_,y+26-int(j_*.35)),(36,17),-19));dr.polygon([tuple(map(int,p)) for p in b],fill=(240,140,40),outline=ol);b=cv2.boxPoints(((x-75+j_,y+22-int(j_*.35)),(32,4),-19));dr.polygon([tuple(map(int,p)) for p in b],fill=(255,206,130));im[:]=np.array(I)
    return im
_r=np.random.default_rng(5);SIDEB=[(_r.uniform(110,215),_r.uniform(190,350)) for _ in range(44)]
# ------------------------------------------------------------------ bag, drain, stethoscope
def bag(im,t,q):
    """self-inflating bag and tube into the windpipe; q squeeze 0..1"""
    I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(16,22,34);P=[tuple(p) for p in bez([(150,112),(149,90),(160,84),(182,84)],14)]
    for w,c in((15,ol),(11,(150,196,214)),(5,(206,236,244))):d.line(P,fill=c,width=w,joint='curve')
    r=int(27-12*q);d.ellipse((182,84-r,262,84+r),fill=(38,120,150),outline=ol,width=2);d.ellipse((190,84-r+4,248,84-int(r*.25)),fill=(84,176,200));d.ellipse((198,84-r+6,222,84-int(r*.5)),fill=(190,236,246))
    for x in(208,226,242):d.line((x,84-r+3,x,84+r-3),fill=(24,88,116))
    d.rectangle((172,74,186,94),fill=(226,232,238),outline=ol);d.rectangle((258,76,272,92),fill=(226,232,238),outline=ol);im[:]=np.array(I)
    for j in(-1,1):                                       # squeezing fingers of a gloved hand read as pressure arrows
        y=84+j*(r+9);cv2.fillPoly(im,[np.array([(222-9,y+j*9),(222+9,y+j*9),(222,y-j*2)],np.int32)],(255,206,70));cv2.polylines(im,[np.array([(222-9,y+j*9),(222+9,y+j*9),(222,y-j*2)],np.int32)],True,ol,1)
DRP=bez([(-6,300),(16,292),(36,280),(58,232),(74,176)],40)
def drain(im,t,u,flow):
    n=max(2,int(40*u));P=[np.array(DRP[:n]).round().astype(np.int32)]
    for w,c in((11,(14,22,34)),(8,(150,206,226)),(4,(224,246,252))):cv2.polylines(im,P,False,c,w)
    for i in range(4,n,5):x,y=DRP[i].astype(int);im[y-1:y+2,x-1:x+2]=(40,70,96)
    for i in range(int(12*flow)):
        q=1-(t*1.5+i/12)%1;j=int(q*(n-1));bead(im,*DRP[j],2)
def bottle(v,t,u,rate=1.):
    y0=int(lp(480,268,u));x0,w,h=186,72,132;I=Image.fromarray(v);d=ImageDraw.Draw(I);ol=(14,20,32)
    d.line([tuple(p) for p in bez([(-4,y0+90),(60,y0+66),(150,y0-44),(222,y0-34),(222,y0+4)],24)],fill=ol,width=9);d.line([tuple(p) for p in bez([(-4,y0+90),(60,y0+66),(150,y0-44),(222,y0-34),(222,y0+4)],24)],fill=(170,216,232),width=6);d.line([tuple(p) for p in bez([(-4,y0+89),(60,y0+65),(150,y0-45),(222,y0-35),(222,y0+4)],24)],fill=(236,250,255),width=2)
    d.rounded_rectangle((x0,y0,x0+w,y0+h),8,fill=(24,44,62),outline=ol,width=2);d.rectangle((x0+4,y0+62,x0+w-4,y0+h-5),fill=(44,120,170));d.rectangle((x0+4,y0+62,x0+w-4,y0+65),fill=(150,220,244));d.rectangle((x0+10,y0-8,x0+w-10,y0+5),fill=(226,232,238),outline=ol);d.rectangle((219,y0+4,225,y0+100),fill=(214,240,250),outline=ol);d.rectangle((x0+5,y0+8,x0+9,y0+h-10),fill=(120,176,200))
    for i in range(1,8):d.line((x0+w-16,y0+22+i*13,x0+w-6,y0+22+i*13),fill=(200,224,236))
    v[:]=np.array(I)
    if u>.9:
        for i in range(int(14*rate)):
            q=(t*1.25+i/14)%1;x=222+(10+16*q)*math.sin(i*2.4+t*2);y=y0+100-q*36
            if y<VH-6:bead(v,x,y,2+int(2*q))
def steth(v,x,y,t):
    P=bez([(x,y),(x+34,y+46),(x+90,y+30),(VW+20,y+120)],16).round().astype(np.int32)
    cv2.polylines(v,[P],False,(10,12,20),9);cv2.polylines(v,[P],False,(44,52,72),6);cv2.polylines(v,[P-np.array([1,2])],False,(104,120,152),1)
    for r,c in((19,(12,14,24)),(17,(150,162,178)),(14,(214,224,234)),(11,(120,134,154)),(9,(236,242,248))):cv2.circle(v,(x,y),r,c,-1)
    cv2.circle(v,(x-3,y-4),3,(255,255,255),-1)
def sound(v,t,x,y,on,name):
    w,h=112,52;v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(150,164,172);v[y:y+h,x:x+w]=(6,18,22);v[y:y+h:9,x:x+w]=(10,38,42);v[y:y+h,x:x+w:9]=(10,38,42);txt(v,(x+5,y+3),name,SK,(150,200,200));c=(70,240,170) if on else (255,80,92);r=np.random.default_rng(1);n_=r.uniform(-1,1,400);p=[]
    for i in range(w-6):
        T=t-(w-6-i)*.014;e=(max(0,math.sin(2*math.pi*T/.8))**1.2+.45*max(0,-math.sin(2*math.pi*T/.8))**1.5) if on else .03;yy=y+32-int(17*e*n_[int(T*71)%400]);p.append((x+3+i,yy))
    cv2.polylines(v,[np.array(p,np.int32)],False,c,1)
OP=[(C['in1']+.15,C['out1']+.05),(C['so'],C['never']-.02),(C['never']+1.02,C['never']+1.0201)]
def frame(t):
    c=C;t=float(t)
    if t<c['look']:                                       # three breaths, each one worse
        B=[.10,.92,1.74,2.56];T=.82;k=s=p=0.
        for i,b0 in enumerate(B):
            u=ss(t,b0,b0+.34);k+=(.52,.26,.14,.08)[i]*u;s+=(.16,.30,.34,.20)[i]*ss(t,b0+.10,b0+.36);p+=(.30,.26,.24,.20)[i]*u
        b=.5-.5*math.cos(2*math.pi*(t-B[0])/T) if t>B[0] else 0;j=max(0,*[math.exp(-(t-b0-.2)*9) if t>b0+.2 else 0 for b0 in B]);im=person(t,k,s,b,p,'bad' if t>.12 else 'calm');bp=118-24*ss(t,.3,.6)-16*ss(t,1.1,1.4)-12*ss(t,1.9,2.2)-6*ss(t,2.7,3)
        v,q=view(im,*keys(t,[(0,(150,238,1.10)),(1.3,(150,250,1.18)),(c['how'],(150,276,1.34)),(c['look'],(150,282,1.42))]));hud(v,t,p,bp);LB(v,t,.06,c['how']-.05,'EVERY BREATH','IS KILLING HIM');LB(v,t,c['how'],c['look']-.05,'HOW?','')
        if t>.3 and j>.35:edge(v,(224,30,50))
    elif t<c['flap']:                                     # dive to the lung, the hole
        a=c['look'];b=br(t,1.5);im,h=body('C',t,.10,0,b,.10,1.8,puff=b if t>c['hole'] else 0);v,q=view(im,*keys(t,[(a,(150,270,1.10)),(a+.5,(150,270,1.10)),(c['hole']-.2,(96,266,1.75)),(c['flap']-.25,(74,262,2.1)),(c['flap'],(h[0],h[1],4.2))]));LB(v,t,a+.1,c['hole']-.05,'LOOK AT','HIS LUNG',q(100,220),CY);LB(v,t,c['hole'],c['flap']-.05,'THERE IS','A HOLE IN IT',q(*h))
    elif t<c['breath']:                                   # the flap
        gap=26+18*ss(t,OP[0][0],OP[0][1])+34*ss(t,OP[1][0],OP[1][1]);b=max(ss(t,s,s+.5)*(1-ss(t,e,e+.6)) for s,e in OP[:2]);im,h=flapscene(t,OP[:2],gap,b,slam=OP[0][1]+.10 if t<c['so'] else OP[1][1]+.10)
        v,q=view(im,*keys(t,[(c['flap'],(140,186,1.9)),(c['in1']-.1,(144,186,1.75)),(c['in1']+.5,(142,190,1.45)),(c['out1'],(140,188,1.5)),(c['so'],(144,190,1.5)),(c['breath'],(150,236,1.12))]))
        A=.10+.16*ss(t,*OP[0])+.20*ss(t,*OP[1]);hud(v,t,A);LB(v,t,c['flap']+.05,c['in1']-.05,'THE HOLE','HAS A FLAP',q(h[0]-1,h[1]+4));LB(v,t,c['in1'],c['out1']-.05,'BREATHE IN','AIR SLIPS OUT',q(h[0]-16,h[1]+12) if t>c['slips'] else None,CY);LB(v,t,c['out1'],c['so']-.05,'BREATHE OUT','THE FLAP SHUTS',q(h[0]-1,h[1]+4) if t>c['shuts'] else None);LB(v,t,c['so'],c['never']-.05,'AIR GETS IN','',None,CY);LB(v,t,c['never'],c['breath']-.05,'IT NEVER','GETS OUT',q(h[0]-30,h[1]+60))
    elif t<c['veins']:                                    # collapse, then the shove
        a=c['breath'];f=c['falls1'];g=c['shove'];b=br(t-a,.86);k=.12+.20*ss(t,a+.1,c['first'])+.40*ss(t,f,f+.35)+.28*ss(t,f+.35,f+.75);s=.42*ss(t,g,g+.20)+.33*ss(t,g+.34,g+.52)+.25*ss(t,g+.68,g+.86);p=.32+.33*ss(t,a+.1,c['first'])+.13*ss(t,f,f+.7)+.12*ss(t,g,g+.8);q0=min([t-x for x in(g+.06,g+.40,g+.74) if t>=x] or [9]);dx,dy=shake(q0,5);im,h=body('C',t,k,s,b,p,2.1,puff=b*(k<.6))
        v,q=view(im,*[x+d for x,d in zip(keys(t,[(a,(150,262,1.10)),(c['first'],(132,264,1.24)),(c['heart']-.15,(120,264,1.42)),(c['heart']+.3,(156,262,1.30)),(c['veins'],(160,258,1.36))]),(dx,dy,0))]);hud(v,t,p,96-16*ss(t,g,g+.8));LB(v,t,a+.05,c['first']-.05,'BREATH BY BREATH','PRESSURE CLIMBS',None,GOLD);LB(v,t,c['first'],c['heart']-.05,'1. THE LUNG','COLLAPSES',q(PT_['hC'][8][0]+18,262) if t>f+.5 else q(*h));LB(v,t,c['heart'],c['veins']-.05,'2. THE HEART','IS SHOVED ACROSS',q(168+int(33*s),288))
    elif t<c['neck']:                                     # the big veins, then an empty heart
        a=c['veins'];z=c['squeeze'];lv=3*ss(t,z,z+.45)+1*ss(t,c['noin'],c['noin']+.5)+1*ss(t,c['noout'],c['noout']+.7);jam=ss(t,z+.1,z+.4);im=bigheart(t,lv,2.1,jam,1.,1-.45*ss(t,z,c['noin'])-.55*ss(t,c['noout'],c['noout']+.7));dx,dy=shake(t-z-.1,5);S1=(93,157)
        if z+.1<t<z+.9:                                   # squeeze arrows
            for (x,y),w_ in((S1,16),):
                for j in(-1,1):
                    xx=x+j*(w_+14-7*ss(t,z+.1,z+.4));cv2.fillPoly(im,[np.array([(xx+j*12,y-9),(xx+j*12,y+9),(xx,y)],np.int32)],(120,216,240));cv2.polylines(im,[np.array([(xx+j*12,y-9),(xx+j*12,y+9),(xx,y)],np.int32)],True,(10,20,34),1)
        v,q=view(im,*[x+d for x,d in zip(keys(t,[(a,(150,262,1.10)),(z-.2,(116,220,1.45)),(z+.7,(108,226,1.60)),(c['noin'],(112,240,1.45)),(c['noout'],(152,262,1.16)),(c['neck'],(156,256,1.14))]),(dx,dy,0))]);bp=80-18*ss(t,c['press'],c['press']+.7);hud(v,t,.92,bp)
        LB(v,t,a+.05,z-.05,'3. THE BIG VEINS','THAT FILL IT',q(*S1),BLU);LB(v,t,z,c['noin']-.05,'SQUEEZED SHUT','',q(*S1),BLU);LB(v,t,c['noin'],c['noout']-.05,'NO BLOOD IN','',q(92,118),BLU);LB(v,t,c['noout'],c['press']-.05,'NO BLOOD OUT','',q(134,142));LB(v,t,c['press'],c['neck']-.05,'HIS PRESSURE','FALLS')
        if t>c['noout'] and int(t*5)%2==0:edge(v,(224,30,50))
    elif t<c['some']:                                     # neck veins
        a=c['neck'];g=ss(t,a+.25,a+.95);w=int(round(cl(g*(.86+.14*math.sin(t*9)))*6));im=PBG.copy();z=np.full((H,W),-9.);place(im,z,NK[w],0,int(round(2*br(t))));v,q=view(im,*keys(t,[(a,(150,236,1.12)),(a+.6,(140,276,1.30)),(c['some'],(132,286,1.44))]));LB(v,t,a+.1,c['some']-.05,'NECK VEINS','STAND UP',q(101,300),BLU);hud(v,t,.92,62)
    elif t<c['low']:                                      # x-ray? no
        a=c['some'];w=ss(t,c['no']+.45,c['no']+.7);im,h=body('C',t,1,1,br(t),.92,2.1+.5*w,.0);X=(im@np.array([.35,.5,.15]))[...,None]*np.array([.60,.80,1.0]);X=np.clip(X*.85,0,255).astype(np.uint8);x1=int(lp(-40,W+10,ss(t,a+.05,a+.65)));m=np.arange(W)<x1;I=im.copy();I[:,m]=X[:,m]
        if x1<W:I[:,max(0,x1-5):max(0,x1)]=(210,236,250);I[:,max(0,x1-7):max(0,x1-5)]=(20,30,46)
        yy=int((t-a)*230%520);I[max(0,yy-3):yy+3,m]=np.clip(I[max(0,yy-3):yy+3,m].astype(int)+70,0,255);q0=RIM<w;I[q0]=im[q0];v,q=view(I,*keys(t,[(a,(150,262,1.10)),(c['no'],(150,262,1.16)),(c['low'],(158,266,1.36))]));v[:]=(v*(.66+.34*w)).astype(np.uint8);hud(v,t,.94,60-3*w)
        if t<c['no']+.75:x=card(v,t-a-.35,'GET AN','X-RAY');cross(v,t-c['no'],*x)
        LB(v,t,c['no']+.5,c['low']-.05,'NO TIME','FOR THAT')
        if w>.5 and int(t*6)%2==0:edge(v,(224,30,50))
    elif t<c['vent']:                                     # two signs are enough
        a=c['low'];s1=c['silent'];w=ss(t,c['know'],c['know']+.4);im=person(t,1,1,br(t),.94,'bad',w);v,q=view(im,*keys(t,[(a,(150,226,1.10)),(s1,(150,282,1.24)),(c['know'],(150,282,1.24)),(c['vent'],(150,268,1.16))]))
        if t<s1:hud(v,t,None,60) if int(t*6)%2 or t>a+.5 else None
        elif t<c['know']:
            u=ss(t,s1+.25,s1+.60);x,y=q(lp(204,96,u),272);steth(v,x,y,t);sound(v,t,147,28,True,'HIS LEFT LUNG');
            if u>.9:sound(v,t,11,28,False,'HIS RIGHT LUNG')
        else:hud(v,t,.94,60)
        LB(v,t,a+.05,s1-.05,'LOW PRESSURE','',None,RED);LB(v,t,s1,c['know']-.05,'+ ONE SILENT SIDE','',None,RED);LB(v,t,c['know'],c['vent']-.05,'TENSION','PNEUMOTHORAX')
    elif t<c['let']:                                      # do not ventilate first
        a=c['vent'];T=.62;ph=((t-a-.25)/T)%1;q_=math.sin(math.pi*cl(ph/.55))**1.2 if t>a+.25 else 0;p=.80+.2*ss(t,a+.3,c['let']);im,h=body('C',t,1,1,q_,p,2.4);im=np.clip(im,0,255)
        for i in range(9):                                # air pushed down the windpipe and out of the hole
            u=(t*1.9+i/9)%1;P=[(150,112),(155,150),(166,196),(172,232),(150,252),(110,262)];x,y=np.interp(u*5,range(6),[r[0] for r in P]),np.interp(u*5,range(6),[r[1] for r in P]);bead(im,x+2*math.sin(i*2),y,3)
        bag(im,t,q_);sh=q_*2;v,q=view(im,*keys(t,[(a,(150,250,1.10)),(c['pumps'],(150,250,1.10)),(c['let'],(156,250,1.14))]));hud(v,t,p,None);x=card(v,t-a-.2,'VENTILATE','FIRST',190) if t<c['pumps']-.05 else None
        if x:cross(v,t-a-1.0,*x)
        LB(v,t,c['pumps'],c['let']-.05,'IT PUMPS THE TRAP','FASTER')
        if t>c['pumps'] and q_>.4:edge(v,(224,30,50))
    elif t<c['hear']:                                     # needle, side of the chest
        a=c['let'];n=c['needle'];f=c['fourth'];st=c['hear']-.42;w=ss(t,a+.12,a+.6);nq=ss(t,n+.05,n+.6);im=side(t,w,nq,ss(t,f-.35,f-.1),ss(t,st,st+.14));dx,dy=shake(t-st-.1,3);v,q=view(im,*[x+d for x,d in zip(keys(t,[(a,(150,226,1.10)),(n,(150,250,1.12)),(f-.3,(148,266,1.28)),(st,(148,270,1.45)),(c['hear'],(140,280,1.8))]),(dx,dy,0))])
        if t>f-.25:
            for i in(4,5,6):x,y=q(*PT_[f'lat{i}'][-2]);txt(v,(x,y),str(i),VT(32),(255,255,255),'mm',(20,14,24))
        hud(v,t,1.,56);LB(v,t,a+.05,n-.05,'LET THE AIR','OUT',None,GRN);LB(v,t,n,f-.38,'A NEEDLE IN THE','SIDE OF THE CHEST',None,GRN);LB(v,t,f-.33,c['hear']-.05,'4TH OR 5TH SPACE','MID-ARMPIT LINE',q(SITE[0]+2,SITE[1]) if t<st else None,GRN)
    elif t<c['fills']:                                    # the hiss
        a=c['hear'];u=ss(t,a+.15,c['fills']);gap=118-66*u;im,h=flapscene(t,[(a-8,a-2.2)],gap,.2,vent=a+.12);on=t>a+.12;ox=86
        for i in range(16 if on else 0):                  # air racing to the tip
            r=(t*2.1+i/16)%1;an=(i*2.4)%math.pi-math.pi/2;R0=lp(120,3,r**.8);x,y=NT[0]+4+abs(math.cos(an))*R0*.8,NT[1]+math.sin(an)*R0*1.25
            if x<104+gap-6:bead(im,x,y,3+i%2)
        o=OUTS.copy();o[:,ox:]=im[:,:W-ox];im=o;tip=NT[0]+ox-int(18*(1-ss(t,a-.05,a+.1)));needle(im,tip,NT[1],138,t=t,flow=on);hub=tip-138;I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(16,18,30);d.polygon([(hub-2,NT[1]-7),(hub+18,NT[1]-7),(hub+30,NT[1]-4),(hub+30,NT[1]+4),(hub+18,NT[1]+7),(hub-2,NT[1]+7)],fill=(240,140,40),outline=ol);d.line((hub,NT[1]-4,hub+18,NT[1]-4),fill=(255,214,140),width=2);im[:]=np.array(I)
        if on:
            for i in range(44):
                r=(t*3.1+i/44)%1;sp=math.sin(i*2.4+.5);x=hub-2-r*60;y=NT[1]+sp*r*52
                if i%3:cv2.line(im,(int(x),int(y)),(int(x)-7,int(y+sp*6)),(200,240,255),1)
                else:bead(im,x,y,2+i%2)
        dx,dy=shake(.10+.05*math.sin(t*40),2);v,q=view(im,*keys(t,[(a,(152,330,1.24)),(c['fills'],(150,322,1.12))]));hud(v,t,1-.72*u,56+10*u)
        LB(v,t,a+.05,c['fills']-.05,'HEAR THAT?','AIR RUSHING OUT',None,GRN,300 if False else 84)
    elif t<c['now']:                                      # everything swings back
        a=c['fills'];d_=c['drain'];s=1-ss(t,a+.12,a+.85);k=1-.45*ss(t,a+.1,a+.9)-.55*ss(t,d_+.45,c['now']-.05);p=.28*(1-ss(t,d_+.5,c['now']-.1));b=br(t,1.4);im,h=body('C',t,k,s,b,p,1.8,hole=False);bp=66+44*ss(t,a+.15,a+1.1)+6*ss(t,d_,c['now'])
        if t>d_:drain(im,t,ss(t,d_+.05,d_+.45),1 if t>d_+.45 else 0)
        v,q=view(im,*keys(t,[(a,(150,262,1.10)),(a+.5,(158,268,1.36)),(d_-.1,(158,268,1.40)),(d_+.3,(136,262,1.10)),(c['now'],(138,262,1.12))]))
        if t>d_:bottle(v,t,ss(t,d_,d_+.3))
        hud(v,t,p,bp);LB(v,t,a+.05,d_-.05,'THE HEART','FILLS AGAIN',q(176+int(33*s),290),GRN);LB(v,t,d_,c['now']-.05,'THEN A','CHEST DRAIN',None,GRN)
    else:                                                 # calm, and round again
        a=c['now'];b=br(t-a,1.7);im=person(t,0,0,b if t<DUR-.4 else b*(1-ss(t,DUR-.4,DUR-.05)),0,'calm',hr=1.3);v,q=view(im,*keys(t,[(a,(150,276,1.36)),(DUR-.5,(150,240,1.11)),(DUR,(150,238,1.10))]));hud(v,t,0,118);LB(v,t,a+.05,DUR-.15,'EVERY BREATH','IS SAVING HIM',None,GRN)
    return cuts(v,t,C,['look','flap','breath','veins','neck','some','low','vent','let','hear','fills','now'])
if __name__=='__main__':main('tension',frame,DUR,sys.argv)
