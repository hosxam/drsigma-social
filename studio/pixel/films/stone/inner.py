"""painted inside views: cut-open ureter, swelling kidney, brass pressure dial, x-ray body map"""
from kit import *
from kit import _b
HERE='/home/claude/px/vid/stone/'
def A(n):return pickle.load(open(HERE+'a/'+n+'.pkl','rb'))
def cache(f,fn):
    p=HERE+'a/'+f
    if not os.path.exists(p):pickle.dump(fn(),open(p,'wb'))
    return pickle.load(open(p,'rb'))
TILE=np.tile(B8+.5,(66,38))[:H,:W]
B2=np.tile(B8,(66,38))[:H,:W]
SM=A('small')
def spr(im,s,x,y,rot=0.,sc=1.,**k):return put(im,s[0],s[1],x,y,sc,rot,**k)
# ================= ureter, cut lengthways
SMAX=150
def _wall(side):
    """tissue as function of (y, distance from the lumen)"""
    h=H+260;y,s=np.mgrid[0:h,0:SMAX].astype(float);im=np.zeros((h,SMAX,3),np.uint8);r=np.random.default_rng(3+side);n1=noise(h,SMAX,1.2,5+side);n2=noise(h,SMAX,9,6+side);n3=noise(h,SMAX,3,8+side);bb=np.tile(B8,(h//8+1,SMAX//8+1))[:h,:SMAX]
    def P(k,p,v,d=.8):p=hx(p);im[k]=p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+bb*d),0,len(p)-1).astype(int)][k]
    w=s+2.2*np.sin(y/11.+side)+1.4*np.sin(y/4.7)     # wavy layer borders
    # fat outside
    gx=(y+(np.floor(s/19)%2)*11)/22;cx=(gx-np.floor(gx)-.5)*22;cy=(s/19-np.floor(s/19)-.5)*19;d=np.hypot(cx,cy*1.1)+1.5*n3;P(s>=0,'1c0c10 3a1c1a 6a3a24 9c6230 c48c44 dcb060',.78-.055*d+.05*n2-.0032*np.clip(s-70,0,99)*2);im[(d>10.2)&(s>60)]=(34,12,18)
    # adventitia collagen
    k=w<78;P(k,'2c0c1a 5a2030 8c4450 b87478 d8a49c f0d0c0',.52+.24*np.sin(w*1.5+3*np.sin(y/23.)+n1)+.08*n1);
    # circular muscle: cut bundles
    k=(w>=30)&(w<66);iy=np.floor((y+(np.floor((w-30)/12)%2)*9)/18);yy=((y+(np.floor((w-30)/12)%2)*9)/18-iy-.5)*18;ss_=((w-30)/12-np.floor((w-30)/12)-.5)*12;d=np.hypot(yy/8.6,ss_/5.9)
    P(k,'3a0612 6a1020 9a1e2c c23a3c de6050 f08c70 fcbc98',.70-.42*d**2-.10*(yy+ss_)/10+.10*n1);im[k&(d>.98)]=(48,8,22);q=k&(d<.85)&(r.random((h,SMAX))<.09);im[q]=(94,14,34)
    # longitudinal muscle: long fibres
    k=(w>=17)&(w<30);P(k,'4a0a18 7c1826 ae3036 d0504a e87c66 f8a88c',.50+.26*np.sin(w*2.1+1.2*np.sin(y/17.+w*.3))+.10*n1);nu=k&(np.sin(y/5.+np.floor(w/3)*2.3)>.93);im[nu]=(70,16,46)
    # lamina propria, vessels
    k=(w>=9)&(w<17);P(k,'7a3a48 a85e64 cc8a86 e4b0a2 f6d4c4',.58+.12*n1+.10*n2);v=k&(np.abs(w-13)<1.9)&(np.sin(y/19.+side*2)>.45);im[v]=(196,40,48);v=k&(np.abs(w-12.4)<.7)&(np.sin(y/19.+side*2)>.55);im[v]=(255,140,120)
    # urothelium: rows of cells
    for a,b,ce in((4.6,9,6.4),(1.6,4.8,8.2)):
        k=(s>=a)&(s<b);iy=np.floor(y/ce+a);u=(y/ce+a-iy-.5)*ce;P(k,'5a2050 8a3a70 b85c8c d888a8 f0b4c4 fcdce0',.66-.05*np.abs(u)*1.6+.06*n1);im[k&(np.abs(u)>ce/2-.55)]=(74,22,58);q=k&(np.hypot(u,(s-(a+b)/2)*1.2)<1.35);im[q]=(66,18,72)
    k=s<1.6;im[k]=(255,226,220)
    return im
WL=cache('wall.pkl',lambda:(_wall(0),_wall(1)))
def _lum():
    v=.34+.20*np.sin(X_/4.2+1.5*np.sin(Y_/37.))+.10*noise(H,W,2,3)+.08*noise(H,W,14,4);return ramp(np.clip(v,0,.99),hx('24081c 40102a 64203c 88384e a85862'),.8)
LUM_=cache('lum.pkl',_lum);_LN=noise(H,W,10,9)
YEL_=hx('6a3806 a0620a cc8c14 ecb42a fad24e fee88a fff8cc');MUR=hx('2c2e10 4a4c18 6c6a24 8c8836 aaa450 c6be74 dcd6a0')
YS=np.arange(H,dtype=float);CXL=150+7*np.sin(YS/62.)+3*np.sin(YS/23.)
def ureter(t,L,fill,wave=None,cloud=0.,scroll=0.,red=0.,bub=True):
    """L(y): half width of the lumen; fill(y) bool: urine there; wave(y) 0..1 muscle squeeze"""
    L=np.clip(L,3.,70);d=X_-CXL[:,None];s=np.abs(d)-L[:,None];yi=(YS+scroll).astype(int)%(H+250);im=np.where((d<0)[...,None],WL[0][yi[:,None],np.clip(s,0,SMAX-1).astype(int)],WL[1][yi[:,None],np.clip(s,0,SMAX-1).astype(int)])
    if wave is not None:
        k=(s>14)&(s<68);g=1+.55*wave[:,None]*k;im=np.clip(im*g[...,None]+(wave[:,None]*k*np.array([[26]]))[...,None]*np.array([1,.2,.1]),0,255).astype(np.uint8)
    if red>0:q=(s>=0)&(TILE<red*.6);im[q]=np.clip(im[q]*np.array([1.15,.55,.6])+np.array([30,0,6]),0,255).astype(np.uint8)
    q=s<0;im[q]=LUM_[q];u=np.clip(1-np.abs(d)/L[:,None],0,1);f=q&fill[:,None]
    v=.30+.40*np.sqrt(u)+.10*np.sin(Y_/9.+np.sin(X_/11.+t*2)*1.6+t*5)*u+.10*_LN-.16*d/L[:,None]
    for pal,m in((YEL_,f&(TILE>=cloud)),(MUR,f&(TILE<cloud))):
        if m.any():im[m]=ramp(np.clip(v,0,.99),pal,.8)[m]
    e=f&(s>-3)&(d<0);im[e]=np.clip(im[e]*1.18+18,0,255).astype(np.uint8)
    top=f&~np.roll(f,1,0)&(Y_>2);im[top]=(255,250,214)
    im[(s>=0)&(s<1)]=(40,8,26)
    if bub:
        r=np.random.default_rng(7)
        for i in range(26):
            y=(r.uniform(0,H)+t*r.uniform(30,70))%H;y=int(y)
            if fill[y]:
                x=CXL[y]+r.uniform(-.75,.75)*L[y];a=1+i%2;cv2.circle(im,(int(x),y),a,(255,246,190) if cloud<.5 else (222,222,160),1 if a>1 else -1)
    return im
def shade_stone(im,x,y,i,sc=1.,rot=0.,big='mid'):
    s=SM[big][i%12];h=s[1].shape[0]*sc/2;q=((X_-x-4)**2+(Y_-y-5)**2<(h*.80)**2)&(TILE<.6);im[q]=(im[q]*.5).astype(np.uint8);return spr(im,s,x,y,rot,sc)
# ---- germs
def germ(im,x,y,a,t,s=1.,col=0):
    c,w=math.cos(a),math.sin(a);l=7*s;P=[(16,40,20),(70,170,60),(170,240,120)] if col==0 else [(60,8,30),(210,60,90),(255,170,170)]
    for j in range(3):
        p=[np.array([(x-c*(l+k*2.4*s)-w*(2.4*math.sin(k*1.1-t*16+j*2)+(j-1)*2),y-w*(l+k*2.4*s)+c*(2.4*math.sin(k*1.1-t*16+j*2)+(j-1)*2)) for k in range(8)],float).round().astype(np.int32)];cv2.polylines(im,p,False,P[0],1)
    a_,b_=(int(x-c*l*.7),int(y-w*l*.7)),(int(x+c*l*.7),int(y+w*l*.7));cv2.line(im,a_,b_,P[0],int(9*s));cv2.line(im,a_,b_,P[1],int(6*s));o=(int(-1.5*s),int(-1.6*s));cv2.line(im,(a_[0]+o[0],a_[1]+o[1]),(b_[0]+o[0],b_[1]+o[1]),P[2],max(1,int(1.6*s)))
# ================= kidney that fills like a balloon
def kf(p):return np.array(KF(p),float)
PV=np.array([92.,284.]);USTONE=np.array([52.,352.])
URP=bez([(72,300),(56,304),(49,326),(52,352)],18);URD=bez([(52,352),(54,384),(48,430),(52,530)],14)
def _kid(k,cloud):
    im=KC.copy();c=np.array([84.,284.]);g=1+.17*k
    # stretch the whole organ away from its gate
    A_=np.float32([[g,0,c[0]-c[0]*g],[0,1+.13*k,c[1]-c[1]*(1+.13*k)]]);bg=KC.copy();mk=((KC[...,0].astype(int)-KC[...,2])>14)&(X_>8);mk=cv2.morphologyEx(mk.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)))>0;mk&=X_>40;mk0=mk;mk=mk&~((X_<70)&(Y_>306))
    dark=np.array([20,24,36]);bg[mk0]=ramp(np.clip(.16+.05*_LN,0,.99),hx('0b0f18 111622 18202c 222c3a'),.8)[mk0];m2=cv2.warpAffine(mk.astype(np.uint8),A_,(W,H),flags=0)>0;a2=cv2.warpAffine(KC,A_,(W,H),flags=0);o=cv2.dilate(m2.astype(np.uint8),np.ones((3,3)))>0;bg[o&~m2&(X_>44)]=(10,3,8);bg[m2]=a2[m2]
    ves=(KC[:,:60].astype(int).max(-1)-KC[:,:60].min(-1)>60)&(Y_[:,:60]>235)&(Y_[:,:60]<290);bg[:,:60][ves]=KC[:,:60][ves];im=bg
    G=lambda p:(np.array(p)-c)*np.array([g,1+.13*k])+c
    sd=np.full((H,W),99.);sm=lambda a,b,q=7.:-q*np.log(np.exp(-a/q)+np.exp(-b/q))
    tips=[G(kf(p)) for p in KD['tips']];maj=[G(kf(p)) for p in KD['maj']];pv=G(PV)
    for i in range(8):
        d_=tips[i]-maj[i];d_/=np.linalg.norm(d_)+1e-6;cup=tips[i]+d_*(1+5*k);d,_=polyd(X_,Y_,[tuple(cup),tuple(cup*.5+maj[i]*.5),tuple(maj[i])]);tt=np.hypot(X_-cup[0],Y_-cup[1]);sd=sm(sd,d-(3.6+6.5*k),3+3*k);sd=sm(sd,tt-(5.2+11.5*k),3.+2*k)
    for q in {tuple(m) for m in maj}:d,_=polyd(X_,Y_,[q,tuple((np.array(q)+pv)/2),tuple(pv)]);sd=sm(sd,d-(5.4+11*k),4+4*k)
    sd=sm(sd,np.hypot((X_-pv[0])/1.0,(Y_-pv[1])/1.25)-(12+25*k),5+3*k);d,_=polyd(X_,Y_,URP);sd=sm(sd,d-(5.+6.5*k),4.)
    d,_=polyd(X_,Y_,URD);dn=d-4.6
    gy,gx=np.gradient(cv2.GaussianBlur(np.clip(-sd,0,16+10*k),(0,0),2.2+k));lt=np.clip(-(gx*.6+gy*.7),-1,1)*-1
    lt=(gx*.62+gy*.72)       # light from the upper left: surface rising from that edge is lit
    for S_,pal in((dn,hx('4a121a 7a2e2a a8583e cc865c e8b486 f8dcb6')),):
        k_=S_<1.2;im[k_]=(26,6,14);k_=S_<0;g2=np.gradient(np.clip(-S_,0,6));v=.50+.30*(g2[1]*.7+g2[0]*.5)+.05*_LN;im[k_]=ramp(np.clip(v,0,.99),pal,.7)[k_]
    im[sd<2.6]=(26,6,14);k_=sd<1.4;v=.62+.34*lt+.04*_LN;im[k_]=ramp(np.clip(v,0,.99),hx('5a1c1c 8c4032 ba6c4c dc9a70 f4c89c fff0d4'),.7)[k_]
    k_=sd<-2.0;dep=np.clip(-sd/(12+14*k),0,1);v=.30+.34*dep+.34*lt+.05*_LN;im[k_]=ramp(np.clip(v,0,.99),MUR if cloud else YEL_,.8)[k_];gl=k_&(lt>.62)&(sd>-7-4*k)&(sd<-3.4);im[gl]=(255,252,226) if not cloud else (232,230,190)
    return im,k_,m2|(sd<2)
NK=9
KS_=cache('kid.pkl',lambda:[[_kid(i/(NK-1),c) for c in(0,1)] for i in range(NK)])
KP_=[[tuple(kf(KD['tips'][i])),tuple(kf(KD['maj'][i])),tuple(PV)]+[tuple(p) for p in URP] for i in range(8)]
CTXP=[tuple(kf(p)) for p in KD['pyr']]
VEIN=[tuple(kf(p)) for p in((84,186),(62,200),(34,208),(-6,206))];ART=[tuple(kf(p)) for p in((-6,186),(40,188),(70,184),(100,176))]
def kidney(t,k,cloud=0.,urine=1.,red=0.,stone=True,plug=True,drug=0.,germs=0,leak=0.,jolt=0.):
    k=cl(k)*(NK-1)*.9999;i=int(k+B2[0,0]*0);f=k-i;a,ma,oa=KS_[i][0];im=a.copy()
    if f>.02 and i<NK-1:
        i=int(round(k));a,ma,oa=KS_[i][0];im=a.copy()
    if cloud>0:q=ma&(TILE<cloud);im[q]=KS_[i][1][0][q]
    if red>0:
        q=oa&~ma&(TILE<red*.75);im[q]=np.clip(im[q]*np.array([1.2,.62,.62])+np.array([34,2,6]),0,255).astype(np.uint8)
    n=int(20*urine)
    for j in range(n):
        ii=j%8;P=[CTXP[ii]]+KP_[ii];P=P if plug is False else P[:len(P)-3];
        if plug is False:P=P+[tuple(p) for p in URD]
        q=((t*.8+j*.137)%1.6)/1.6;Lp=230 if plug else 420
        if cloud<.5 or plug is False:flow(im,P,q*Lp)
    if drug>0:
        for j in range(int(14*drug)):
            q=((t*1.1+j/14)%1);P=ART+[CTXP[j%8]];Q=np.array(P);u=q*(len(P)-1);z=int(u);p=Q[z]*(1-u+z)+Q[min(len(P)-1,z+1)]*(u-z);_b(im,p[0],p[1]+3*math.sin(j*2),3.6,hx('04483a 0c8a6a 3cd0a0 b8ffe4'),(2,26,22))
    if germs:
        r=np.random.default_rng(11);ys,xs=np.nonzero(KS_[i][0][1][:345])
        for j in range(germs):
            z=r.integers(len(ys));germ(im,xs[z]+5*math.sin(t*1.7+j),ys[z]+4*math.cos(t*1.3+j*2),r.uniform(0,6.3)+.6*math.sin(t*2+j),t+j,.8)
    if leak>0:
        for j in range(9):
            q=(t*.75+j/9)%1
            if q<leak*1.2:
                P=np.array([(96,262)]+VEIN);u=q*(len(P)-1);z=int(u);p=P[z]*(1-u+z)+P[min(len(P)-1,z+1)]*(u-z);germ(im,p[0],p[1]+4*math.sin(j*2.3),math.pi+.2*math.sin(t*5+j),t+j,.75)
    if stone:shade_stone(im,USTONE[0]+jolt*math.sin(t*43),USTONE[1]+1,3,.52,20)
    return im
# ================= brass pressure dial (screen space)
def _dial():
    n=84;y,x=np.mgrid[0:n,0:n]-n/2+.5;r=np.hypot(x,y);a=np.degrees(np.arctan2(x,-y));im=np.zeros((n,n,3),np.uint8);bb=np.tile(B8,(11,11))[:n,:n];Q=lambda p,v:hx(p)[np.clip(np.floor(np.clip(v,0,.99)*len(hx(p))+bb*.8),0,len(hx(p))-1).astype(int)]
    m=r<40;k=m;im[k]=Q('3a1e06 6e4410 a87420 d8a63a f4d274 fff4c4',.52-.012*(x+y)+.18*np.cos((r-36)*1.1))[k];im[(r>=39)&m]=(16,10,12);k=r<33;im[k]=(16,10,12);k=r<32;im[k]=Q('c8bc9c e2d8bc f2ecd6 fffaea',.72-.008*(x+y))[k]
    for lo,hi,c in((-120,-30,(40,170,120)),(-30,45,(240,176,44)),(45,121,(222,48,58))):k=(r>23)&(r<30)&(a>=lo)&(a<hi);im[k]=c;k&=r>28;im[k]=np.clip(np.array(c)*.7,0,255)
    for q in range(-120,121,30):
        u,w=math.sin(math.radians(q)),-math.cos(math.radians(q))
        cv2.line(im,(int(42+u*22),int(42+w*22)),(int(42+u*28),int(42+w*28)),(26,20,24),1)
    return im,m
DIAL=_dial()
def gauge(v,t,p,x=226,y=66,t0=None):
    if t0 is not None:
        if t<t0:return
        y=int(lp(-60,y,ss(t,t0,t0+.22)))
    a,m=DIAL;n=84;x0,y0=x-42,y-42
    if y0<0 and y0+n<=0:return
    s=max(0,-y0);sub=v[y0+s:y0+n,x0:x0+n];w=sub.shape[1];mm=m[s:,:w];sh=v[y0+s+3:y0+n+3,x0+3:x0+n+3];ms=m[s:,:sh.shape[1]][:sh.shape[0]];sh[ms]=(sh[ms]*.35).astype(np.uint8);sub[mm]=a[s:,:w][mm]
    an=math.radians(-120+240*cl(p)+(3.5*math.sin(t*47) if p>.72 else 1.2*math.sin(t*9)));u,q=math.sin(an),-math.cos(an);c=(x,y);e=(int(x+u*25),int(y+q*25));b=(int(x-u*8),int(y-q*8));cv2.line(v,b,e,(20,12,16),4);cv2.line(v,b,e,(226,40,52),2);cv2.circle(v,c,5,(20,12,16),-1);cv2.circle(v,c,3,(236,190,90),-1)
    yy=y+45
    if yy>12:v[yy-7:yy+8,x-31:x+32]=(16,10,12);v[yy-6:yy+7,x-30:x+31]=(34,26,34);txt(v,(x+1,yy),'PRESSURE',SK,(255,120,110) if p>.72 and int(t*6)%2 else (250,226,170),'mm')
# ================= x-ray body map
XM=A('xmap')
def _map():
    im=ramp(np.clip(.30+.10*noise(H,W,24,2)+.40*np.exp(-(((X_-160)**2+(Y_-250)**2)/(2*150**2))),0,.99),hx('0c0818 140e28 1e163a 2a204e'),.9);r=np.random.default_rng(4)
    s=XM['skin'];l=(s['im']@np.array([.3,.59,.11]))/255.;m=s['m'];im[m]=ramp(np.clip(l*.9-.02,0,.99),hx('140e2e 1e1846 2a2462 3a347e 4c489a 6662b4'),.9)[m];o=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);im[o]=(150,150,236)
    b=XM['bone'];l=(b['im']@np.array([.3,.59,.11]))/255.;q=b['m'];im[cv2.dilate(q.astype(np.uint8),np.ones((3,3)))>0]=(16,10,34);im[q]=ramp(np.clip(l*.98,0,.99),hx('2a2456 463f7e 6a64a6 928ec8 bab8e2 e4e2f8'),.9)[q]
    g=XM['org'];zq=g['m']&((~q)|(g['z']>b['z']-.004)|True);e=cv2.dilate(zq.astype(np.uint8),np.ones((3,3)))>0;im[e]=(14,6,18);im[zq]=g['im'][zq];return im
MAP=cache('map.pkl',_map)
def along(P,u):
    P=np.asarray(P,float);u=cl(u)*(len(P)-1);i=int(u);j=min(len(P)-1,i+1);return P[i]*(1-u+i)+P[j]*(u-i)
def halo(im,x,y,r,col,k):
    d=np.hypot(X_-x,Y_-y)/r;q=(d<1)&(TILE<k*(1-d**1.5));im[q]=np.clip(im[q]*.45+np.array(col)*.62,0,255).astype(np.uint8)
