from hsec import *
HERE='/home/claude/px/vid/hcm/'
TLG=np.maximum(TL,.09)
def ID_(im):I=Image.fromarray(im);return I,ImageDraw.Draw(I)
def cache(f,fn):
    p=HERE+f
    if not os.path.exists(p):pickle.dump(fn(),open(p,'wb'))
    return pickle.load(open(p,'rb'))
HZ=322
def _stand():
    """two tiles 900 wide: crowd sitting / jumping"""
    L=900;out=[];r0=np.random.default_rng(2);xx,yy=np.meshgrid(np.arange(L),np.arange(HZ))
    n=np.tile(noise(HZ,300,3,4),(1,3));v=.34+.0011*yy+.05*n;base=ramp(np.clip(v,0,.99),hx('060a1c 0a1230 101c46 1a2c5e'),.9)
    seats=[]
    for j,y in enumerate(list(range(92,190,10))+list(range(214,284,10))):
        for x in range((j%2)*4,L,8):
            if (x//8)%19==0:continue
            seats.append((x+int(r0.integers(-1,2)),y,int(r0.integers(0,4)),int(r0.integers(0,9)),r0.random()))
    SK_=[(214,160,120),(168,112,78),(120,76,52),(232,186,150)];CL=[(120,60,190),(120,60,190),(236,236,244),(60,70,120),(190,60,70),(40,120,120),(230,180,70),(90,40,150),(50,54,80)]
    for f in range(3):
        im=base.copy();I,d=ID_(im)
        d.rectangle((0,196,L,210),fill=(24,34,66));d.line((0,196,L,196),fill=(90,110,160));d.line((0,210,L,210),fill=(4,6,14));d.rectangle((0,82,L,88),fill=(30,42,78))
        for x in range(0,L,60):
            d.rectangle((x+8,199,x+52,207),fill=[(120,60,190),(40,130,140),(220,170,50)][(x//60)%3]);d.line((x+8,199,x+52,199),fill=(255,255,255))
        for x,y,s,c,q in seats:
            dy=-int(3*(q>.45)) if f==1 else -int(3*(q<.45)) if f==2 else 0;k=.50+.42*(y/290);S_=tuple(int(a*k) for a in SK_[s]);C_=tuple(int(a*k*.9) for a in CL[c])
            d.rectangle((x-3,y+3+dy,x+3,y+9+dy),fill=C_);d.ellipse((x-2,y-2+dy,x+2,y+3+dy),fill=S_);d.line((x-2,y-2+dy,x+2,y-2+dy),fill=(16,10,16))
            if f and q>.86:d.line((x-3,y+4+dy,x-5,y-5+dy),fill=S_);d.line((x+3,y+4+dy,x+5,y-5+dy),fill=S_)
        # boards beside the pitch: plain colour, no brands
        for i,x in enumerate(range(0,L,90)):
            c=[(92,44,160),(24,110,120),(206,214,226)][i%3];d.rectangle((x,288,x+89,HZ-1),fill=c,outline=(10,12,24));d.line((x+1,289,x+88,289),fill=tuple(min(255,q+50) for q in c))
            for q in range(0,90,18):d.polygon([(x+q+4,316),(x+q+12,294),(x+q+16,294),(x+q+8,316)],fill=tuple(int(a*.82) for a in c))
        out.append(np.array(I))
    return out
STAND=cache('c_stand.pkl',_stand)
_r=np.random.default_rng(4);GT=noise(256,1024,1.1,5,)*.5+noise(256,1024,5,6)*.5
GR_=hx('0a2a1c 0e3a24 14502c 1c6834 28823e 3a9c48 56b656 7ccc6a');DP=(np.arange(HZ,H)-HZ)/(H-HZ)
def aed(im,x,y):
    """small cabinet with a defibrillator, background only"""
    I,d=ID_(im);x,y=int(x),int(y);d.rectangle((x-2,y+34,x+2,y+58),fill=(120,130,150),outline=(10,12,24));d.rectangle((x-17,y,x+17,y+36),fill=(240,244,246),outline=(10,12,24),width=2);d.rectangle((x-14,y+3,x+14,y+10),fill=(24,150,90));txt_=None
    d.ellipse((x-9,y+14,x,y+23),fill=(24,150,90));d.ellipse((x,y+14,x+9,y+23),fill=(24,150,90));d.polygon([(x-9,y+20),(x+9,y+20),(x,y+32)],fill=(24,150,90));d.polygon([(x+2,y+14),(x-4,y+23),(x,y+23),(x-2,y+31),(x+5,y+20),(x+1,y+20)],fill=(255,255,255));im[:]=np.array(I)
def stadium(t,s,exc=1.,aedx=None,line=None,dim=0.):
    """s = metres-ish scroll in px of the runner's plane"""
    im=np.empty((H,W,3),np.uint8);o=int(s*.35)%900;f=0 if exc<.3 else 1+int(t*5)%2;T=STAND[f];im[:HZ]=np.take(T,(np.arange(W)+o)%900,1)
    if aedx is not None:
        x=aedx-s*.35
        if -30<x<W+30:aed(im,x,262)
    # floodlights
    for i,x in enumerate((44,250)):
        q=np.abs(X_[:90]-x)<30-.0*i;d_=np.hypot(X_[:HZ]-x,(Y_[:HZ]-48)*1.3);g=(TLG[:HZ]<.62*np.exp(-d_/52.));im[:HZ][g]=np.clip(im[:HZ][g]*.5+np.array([190,206,236])*.55,0,255);
        for a in range(5):
            for b in range(3):cv2.circle(im,(x-24+a*12,38+b*10),4,(150,170,210),-1);cv2.circle(im,(x-24+a*12,38+b*10),3,(255,255,244),-1)
    z=.42+.80*DP;xw=(np.arange(W)[None]-150)/z[:,None]+s;row=np.arange(H-HZ);tx=GT[(row*2)%256][:,None][:,0] if False else GT[np.minimum(255,(DP*200/ (.3+DP)).astype(int))[:,None],(xw*.9).astype(int)%1024]
    st=(np.floor(xw/120)%2);v=.50+.13*st+.095*tx-.10*DP[:,None]+.12*np.exp(-((X_[HZ:]-150)/110)**2);g=ramp(np.clip(v,0,.99),GR_,.8)
    l=(np.abs(row-16)<1.6);g[l]=np.where((TL[HZ:][l]<.9)[...,None],np.uint8([226,240,232]),g[l])
    if line is not None:k=np.abs(xw-line)<5;g[k]=np.where((TL[HZ:]<.88)[k][:,None],np.uint8([232,244,236]),g[k])
    im[HZ:]=g;im[HZ:HZ+3]=(im[HZ:HZ+3]*.45).astype(np.uint8)
    return im
def shadow(im,x,y,rx,ry,k=.5):
    q=(((X_-x)/rx)**2+((Y_-y)/ry)**2<1)&(TL<.85);im[q]=(im[q]*k).astype(np.uint8)
def field_day():
    """training ground, seen only as old film"""
    v=.62+.10*N3-.0008*Y_;im=ramp(np.clip(v,0,.99),hx('8aa0b0 a8bcc6 c8d6da e6ecea f8f8f0'),.8);r=np.random.default_rng(8)
    for hb,sd,l in((78,41,.62),(52,42,.42)):
        e=HZ-hb-13*noise(1,W,11,sd)[0]*1.0-5*noise(1,W,2.2,sd+3)[0];k=Y_>e[None];d=Y_-e[None];im[k]=ramp(np.clip(l+.10*N2+.16*N4-.0035*d+.12*(d<6),0,.99),hx('182018 2a3a2c 40583c 5e7a50 82986c a8b88e'),.9)[k];im[k&(d<1.6)]=(20,26,20)
    I,d=ID_(im);d.rectangle((0,HZ-20,W,HZ),fill=(120,120,116))
    for x in range(0,W,12):d.line((x,HZ-26,x,HZ),fill=(210,210,204));
    d.line((0,HZ-26,W,HZ-26),fill=(220,220,214));im=np.array(I);k=Y_>=HZ;im[k]=ramp(np.clip(.62+.08*N1+.10*N3-.12*(Y_-HZ)/200,0,.99),hx('4e5e34 687c42 86985a a4b272 c0cc90'),.9)[k];im[HZ+18:HZ+21]=(236,236,226);return im
FIELD=cache('c_field.pkl',field_day)
# ---------- tangled, scarred muscle
def _tissue():
    r=np.random.default_rng(21);top=np.full((H,W),-9.);pid=np.full((H,W),-1);U_=np.zeros((H,W));Vv=np.zeros((H,W));cen=[];scar=noise(H,W,20,33)+.35*noise(H,W,7,3);P=[]
    for y in range(-10,H+20,17):
        for x in range(-10,W+20,25):P.append((x+r.uniform(-9,9),y+r.uniform(-7,7)))
    r.shuffle(P)
    for i,(x,y) in enumerate(P):
        cen.append((x,y));
        if scar[int(cl(y,0,H-1)),int(cl(x,0,W-1))]>.62:continue
        a=r.uniform(-1.45,1.45);L=r.uniform(24,36);w=r.uniform(8.5,12.);c,s=math.cos(a),math.sin(a);u=(X_-x)*c+(Y_-y)*s;v=-(X_-x)*s+(Y_-y)*c+3*np.sin(u/11+i);ww=w*(1-.22*(np.abs(u)/L)**2);e=np.maximum(0,np.abs(u)-L+w)/w;d=(v/ww)**2+e**2;h=1-d+r.uniform(0,.35);k=(d<1)&(h>top);top[k]=h[k];pid[k]=i;U_[k]=u[k];Vv[k]=(v/ww)[k]
    im=ramp(np.clip(.52+.13*np.sin((Y_+9*N3+X_*.35)*.75)+.09*np.sin((X_-Y_*.5+12*N2)*.5)+.05*N1,0,.99),hx('6a5a62 8e7c82 b0a0a0 d0c4be ece4da fcf8f0'),.85)
    k=(pid<0)&(scar<.48);im[k]=ramp(np.clip(.30+.14*np.sin((Y_+9*N3)*.9)+.08*N1,0,.99),hx('1c060e 380c16 581620 7a2428 9a3a36'),.8)[k];m=pid>=0;v=.62-.34*Vv+.12*np.sin(U_*1.75)-.30*Vv*Vv+.04*N1;im[m]=ramp(np.clip(v,0,.99),hx('34080e 5e1218 8c2024 b83834 dc5a48 f28664 fcb890'),.8)[m]
    e=np.zeros((H,W),bool)
    for dy,dx in((0,1),(1,0),(1,1)):e|=pid!=np.roll(pid,(dy,dx),(0,1))
    im[e&m]=(26,5,12)
    for i,(x,y) in enumerate(cen):
        k=(pid==i)
        if k.sum()>240:q=k&((U_/5.)**2+(Vv/.42)**2<1);im[q]=(70,30,86);q2=k&(((U_+1)/3.)**2+((Vv+.1)/.22)**2<1);im[q2]=(128,74,150)
    return im,pid,np.array(cen)
TIS,TPD,TCN=cache('c_tis.pkl',_tissue)
_rj=np.random.default_rng(5).uniform(0,1,len(TCN))
def tissue(t,mode,t0=0.):
    """mode wave: ragged beat every .8 s; bad: ring from the scar; storm"""
    x,y=TCN.T
    if mode=='wave':q=((t-t0)%.85)-(x+.25*y)/620.-.22*_rj*(_rj>.45);g=np.where((q>0),np.exp(-np.maximum(q,0)*13),0)
    elif mode=='bad':d=np.hypot(x-150,y-250);q=(t-t0)-d/460.-.03*_rj;g=np.where(q>0,np.exp(-np.maximum(q,0)*7),0)*1.0
    else:an=np.arctan2(y-250,x-150);d=np.hypot(x-150,y-250);g=np.clip(np.sin(an*2+d/21.-t*26+_rj*2.6),0,1)**3
    g=np.append(g,0.);G=g[TPD][...,None];im=TIS.astype(float);col=np.array([255,236,120]) if mode=='wave' else np.array([255,120,70]) if mode=='bad' else np.array([255,190,80]);im=im*(1-.10-.55*G)+col*.72*G+im*.25*G;im=np.clip(im,0,255).astype(np.uint8)
    k=(G[...,0]>.55)&(TL<.30);im[k]=(255,252,226);return im
# ---------- the gene
def dna(q,hot,t=0.):
    im=DBG.copy();r=np.random.default_rng(6);A=66;S_=[]
    for i in range(-2,44):
        y=i*13;a=(i-21)*.42+1.57+q;x1,z1=150+A*math.sin(a),math.cos(a);x2,z2=150-A*math.sin(a),-z1;S_.append((y,x1,z1,x2,z2,i))
    P1=hx('0a2c4c 12507c 2080ae 46b0d4 8adcf0 e2fbff');P2=hx('3a1450 5e2480 8a3eb0 b468d6 dca0f0 fbe6ff')
    for y,x1,z1,x2,z2,i in S_:
        xm=(x1+x2)/2;bad=i==21;c1,c2=[((40,140,120),(220,170,60)),((220,170,60),(40,140,120)),((190,80,100),(90,120,210)),((90,120,210),(190,80,100))][i*7%4]
        if bad and hot>.05:f=.6+.4*math.sin(t*16);c1=c2=tuple(int(q) for q in lp(np.array([190,80,100]),np.array([255,60+90*f,50+50*f]),hot))
        w=7 if not bad else 13
        for a_,b_,c in((x1,xm,c1),(xm,x2,c2)):cv2.line(im,(int(a_),y),(int(b_),y),(10,8,20),w);cv2.line(im,(int(a_),y),(int(b_),y),c,w-3);cv2.line(im,(int(a_),y-1),(int(b_),y-1),tuple(min(255,q+60) for q in c),1)
        cv2.line(im,(int(xm),y-2),(int(xm),y+2),(10,8,20),1)
    Q=[]
    for (y,x1,z1,x2,z2,i),(y_,x1_,z1_,x2_,z2_,_) in zip(S_,S_[1:]):
        for k in(0,.33,.66):Q.append((lp(z1,z1_,k),lp(x1,x1_,k),lp(y,y_,k),P1));Q.append((lp(z2,z2_,k),lp(x2,x2_,k),lp(y,y_,k),P2))
    for z,x,y,P in sorted(Q,key=lambda q:q[0]):
        R=8+2.2*z;b=.75+.25*z
        for dr,j in((1.6,None),(0,1),(-2,2),(-3.6,3),(-5.6,4)):
            if R+dr>0:cv2.circle(im,(int(x-(dr<0)*(-dr)*.35),int(y-(dr<0)*(-dr)*.45)),int(R+dr),(8,8,20) if j is None else tuple(int(q*b) for q in P[j]),-1)
    if hot>.05:
        y=21*13;d=np.hypot((X_-150)*.8,Y_-y);k=(TLG<hot*.75*np.exp(-d/40.))&(np.abs(Y_-y)>6);im[k]=np.clip(im[k]*.5+np.array([255,90,60])*.5,0,255)
    return im
DBG=bgd('06141c 0a2430 0e3642 164c56 226a70',9,(150,270,130))
# ---------- family wall
PO=pickle.load(open(HERE+'ports.pkl','rb'));PO['bro']=dict(im=PO['bro']['im'][:,::-1])
SL=dict(uncle=(70,168),dad=(150,168),mum=(230,168),him=(108,318),bro=(192,318))
def _wall():
    k=((np.floor(X_/18)%2)==0);v=.50+.10*k+.03*N1+.05*N3-.0006*(Y_-200)+.05*np.sin(X_*.7);im=ramp(np.clip(v,0,.99),hx('241420 3a1e2c 54283a 70364a 8c4a5a a86470'),.8)
    q=((X_%36-9)**2+((Y_%40)-20+20*(np.floor(X_/36)%2)-20*(Y_%40>40))**2*.6<16);im[q]=np.clip(im[q]*1.18+6,0,255);k=Y_>452;im[k]=ramp(np.clip(.5+.1*np.sin(X_*.12+N3*2)+.05*N1-.2*(Y_<456),0,.99),hx('241008 40200e 643618 8a5024 ac6e36'),.8)[k];im[(Y_>=450)&(Y_<452)]=(16,6,10)
    I,d=ID_(im)
    def th(*p):d.line(p,fill=(20,8,14),width=5);d.line(p,fill=(224,184,96),width=2)
    th(70,168,70,104,150,104,150,168);th(150,168,230,168);th(190,168,190,250);th(108,318,108,250,192,250,192,318);d.ellipse((186,246,194,254),fill=(224,184,96),outline=(20,8,14))
    return np.array(I)
WALL=_wall()
def frames(im,t,lit,scan=None,up=None):
    """lit {name:0..1}; scan {name:0..1 progress}"""
    for n,(x,y) in SL.items():
        a=PO[n]['im'];h,w=a.shape[:2];l=lit.get(n,1.);x0,y0=x-w//2,y-h//2+(int(up.get(n,0)) if up else 0);s=im[y0+4:y0+h+12,x0+2:x0+w+12];s[:]=(s*.45).astype(np.uint8)
        for g,c in((8,(20,8,14)),(7,(120,78,26)),(6,(226,180,84)),(5,(250,220,140)),(3,(160,110,40)),(1,(20,8,14))):cv2.rectangle(im,(x0-g,y0-g),(x0+w+g-1,y0+h+g-1),tuple(int(q*(.35+.65*l)) for q in c),-1)
        b=a.astype(float)
        if l<1:g=(b@np.array([.3,.59,.11]))[...,None]*np.array([.46,.48,.60]);b=b*l+g*(1-l)
        if scan and scan.get(n,0)>0:
            q=scan[n];Y0=int(q*h);g=(b@np.array([.3,.59,.11]))[...,None]/255.;b[:Y0]=(g*np.array([90,200,236])+np.array([4,24,48]))[:Y0];im[y0:y0+h,x0:x0+w]=np.clip(b,0,255).astype(np.uint8)
            if q>.8:i=int((t*1.7%1)*24);A_,m_=HB[i];put(im,A_,m_,x+3,y0+h-17,.105);cv2.circle(im,(x+3,y0+h-17),int(20+3*math.sin(t*10)),(120,230,255),1)
            if q<1:cv2.line(im,(x0,y0+min(h-1,Y0)),(x0+w-1,y0+min(h-1,Y0)),(230,255,255),2)
        else:im[y0:y0+h,x0:x0+w]=np.clip(b,0,255).astype(np.uint8)
        cv2.line(im,(x0+3,y0+18),(x0+16,y0+3),tuple(int(q*l) for q in(240,240,240)),1)
        if l>.5:
            k=(np.abs(X_-x)<44)&(Y_>y0-26)&(Y_<y0-8)&(TL<.35*(1-(np.abs(X_-x)/44)));im[k]=np.clip(im[k]*.6+np.array([255,220,140])*.4,0,255)
    return im
# ---------- ultrasound: the same heart, tip at the top (as the probe sees it from the apex)
RT=np.hypot(X_-150,Y_-52);AN=np.degrees(np.arctan2(X_-150,Y_-52));FAN=(RT>26)&(RT<398)&(np.abs(AN)<38)
_sp=np.random.default_rng(3).standard_normal((64,512))
def us(a):
    """rgb section -> scan"""
    m=(a!=BG).any(-1);g=(a.astype(float)@np.array([.35,.55,.10]))/255.;blue=(a[...,2]>a[...,0]*1.0)&m;v=np.where(m,np.clip((g-.16)*1.75,.05,1),.13);v[blue]=.04;v=v[::-1];v=np.roll(v,-36,0);return v
SPK=gaussian_filter(np.random.default_rng(7).standard_normal((3,H,W)),(0,.8,1.5));SPK/=SPK.std()
def echo(a,t):
    v=us(a);v=v*(.80+.42*SPK[int(t*12)%3])+.05*SPK[(int(t*12)+1)%3];v*=(1.08-.0011*RT);im=np.zeros((H,W,3),np.uint8);im[:]=(6,10,16);k=FAN;im[k]=ramp(np.clip(v,0,.99),hx('04060a 0c1420 1c2a3a 34485c 566e84 8aa2b2 c2d2da f4fafc'),.9)[k]
    e=(np.abs(np.abs(AN)-38)<.45)&(RT>26)&(RT<398)|((np.abs(RT-398)<1)|(np.abs(RT-26)<1))&(np.abs(AN)<38);im[e]=(70,110,130);sw=(np.abs(AN-(38-(t*150)%76))<1.4)&k&(TL<.5);im[sw]=np.clip(im[sw].astype(int)+60,0,255)
    for i in range(1,8):y=52+i*50;im[y,287:293]=(120,160,170)
    return im
# ---------- glass runner
GHP=hx('04122a 08244a 0e3e70 1a629a 3090c4 66c2e4 b0ecfa f2ffff')
def ghost(im,d,x,y,sc,t,k=1.,hr=2.,big=.17,hot=1.,sweep=None):
    a=d['im'];g=(a.astype(float)@np.array([.3,.59,.11]))/255.;b=np.tile(B8+.5,(60,60))[:g.shape[0],:g.shape[1]];z=GHP[np.clip(np.floor(np.clip(g*.72,0,.99)*8+b*.8-.4),0,7).astype(int)];m=d['m'];e=m&(cv2.erode(m.astype(np.uint8),np.ones((3,3)))==0);z[e]=(150,240,255)
    hh,ww=m.shape;hx_,hy=x+(d['hp'][0]-ww/2)*sc,y+(d['hp'][1]-hh/2)*sc
    if sweep is None:mm=put(im,z,m,x,y,sc,al=k)
    else:J=im.copy();put(J,z,m,x,y,sc);q=Y_<sweep;im[q]=J[q];im[(np.abs(Y_-sweep)<1.5)&(TL<.8)]=(220,255,255)
    if k>.5 and (sweep is None or sweep>hy):
        d_=np.hypot(X_-hx_,Y_-hy);q=(TLG<hot*.62*np.exp(-d_/(46*sc)));im[q]=np.clip(im[q]*.45+np.array([255,70,60])*.6,0,255);A_,m_=HB[int(((t*hr)%1)*24)];put(im,A_,m_,hx_,hy,big*sc*1.25)
        for i in range(2):q=(t*hr+i*.5)%1;cv2.circle(im,(int(hx_),int(hy)),int((16+40*q)*sc),(255,120,100) if q<.6 else (150,50,60),1)
    return hx_,hy
def night(im,k):return np.clip(im*(1-k)+np.array([6,20,44])*k*1.0,0,255).astype(np.uint8)
if __name__=='__main__':
    R=pickle.load(open(HERE+'a_run.pkl','rb'));a=stadium(.1,300,1,aedx=300);put(a,R[4]['im'],R[4]['m'],160,294,.8);b=night(stadium(.1,300,1),.6);ghost(b,R[4],160,294,.8,.2)
    w=WALL.copy();frames(w,.3,dict(uncle=.1),dict(him=.6,bro=1.));s=wall(.5,1,0).copy();valve(s,.5,1,0,0,.4,1);o=[a,b,FIELD,tissue(.3,'wave'),tissue(.4,'bad'),tissue(.4,'storm'),dna(-.3,1),w,echo(s,.2),s]
    cv2.imwrite('/tmp/hcm5.png',np.concatenate([np.concatenate(o[:5],1),np.concatenate(o[5:],1)],0)[...,::-1])
