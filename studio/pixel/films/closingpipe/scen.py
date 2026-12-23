from hero import *
import hero as _h
_n1,_n2,_n3=_h._n1,_h._n2,_h._n3
BBY=pk('baby');WHO=pk('whole');CHX,CHY=[int(v) for v in BBY[0]['chest']];MO=BBY[0]['mouth'];HN=BBY[0]['hand']
def ball(r,pal,line=(20,3,10)):
    n=int(r*2+5)|1;im=np.zeros((n,n,3),np.uint8);im[:]=(1,2,3);M.blob(im,n//2,n//2,r,r,hx(pal) if isinstance(pal,str) else pal,line);a=(im!=(1,2,3)).any(-1);return np.dstack([im,a*255]).astype(np.uint8)
GOLDP='5a3206 a86a10 e8a828 ffd85c fff2b0 ffffff';PG=[ball(r,GOLDP,(48,22,4)) for r in(2.4,3.2,4.2,5.4)]
O2=[ball(r,OX,(8,20,40)) for r in(3.2,4.0,4.8)]
# ------------------------------------------------ the cot from above, light from the window falling across it
def _cotbg():
    q=.60+.03*noise(H,W,14,3)+.035*np.sin(X/3.0)*np.sin(Y/3.0)+.03*np.sin(X/21-Y/30+noise(H,W,26,4)*.7)-.16*np.hypot((X-150)/190,(Y-190)/330)
    lx=X+.42*Y;ly=Y-.16*X;pane=(((lx-60)%92)>9)&(((ly+20)%104)>9)&(lx>60)&(lx<336)&(ly>-20)&(ly<396);pane2=gaussian_filter(pane.astype(float),1.6)
    pal=hx('1c2a24 2c4236 435e4a 5e7c60 7e9a7a a0b896 c0d2b0 dce6c8 f2f4e0');im=ramp(np.clip(q-.12+.20*pane2,0,.99),pal,.9).astype(float);im+=pane2[...,None]*np.array([26,14,-14]);
    r=np.random.default_rng(5)
    for j in range(11):
        for i in range(7):                     # small woven moons in the sheet
            x,y=int(i*48+24*(j%2)+8),int(j*50+18);im[max(0,y-3):y+4,x-1:x+1]+=26;im[max(0,y-3):y-2,x:x+2]+=26;im[y+3:y+4,x:x+2]+=26
    for x0 in(0,280):                          # rails
        k=(X>=x0)&(X<x0+20);u=(X-x0)/20;z=ramp(np.clip(.46+.34*np.sin(u*3.0+.5)-.28*u+.05*np.sin(X*1.4+2.2*np.sin(Y/41))+.12*pane2,0,.99),hx('2e160c 54301a 80502c ac7846 d2a26c eccc9c fce8c8'),.8);im[k]=z[k]
        im[:,x0+(19 if x0==0 else 0)]=(26,12,8)
    k=(X>=20)&(X<30)&(BMF<.5);im[k]*=.62;return np.clip(im,0,255).astype(np.uint8),pane2
CBG,PANE=_cotbg()
def _hand():
    A=cv2.getRotationMatrix2D((150,150),30,.80);aa=cv2.warpAffine(HA,A,(W,H),flags=0);mm=cv2.warpAffine(HMk.astype(np.uint8),A,(W,H),flags=0)>0
    P=np.array([[205,132],[250,162],[330,226],[420,300]],float)@A[:,:2].T+A[:,2];v=P[3]-P[0];L=np.hypot(*v);v/=L;s=(X-P[0][0])*v[0]+(Y-P[0][1])*v[1];c=-(X-P[0][0])*v[1]+(Y-P[0][1])*v[0]-6;hw=30+.16*s+2*np.sin(s/9.)
    k=(s>0)&(np.abs(c)<hw);u=c/hw;v_=.50-.34*u+.13*np.sin(s*.30+2.4*u+1.2*np.sin(s/17))*(.4+.6*np.abs(u))-.22*np.clip(np.abs(u)-.8,0,1)*4+.03*_n2;pal=hx('1e0c26 341640 52265e 74407e 985f9e ba86bc d8b2d6 f0dcec')
    q=ramp(np.clip(v_,0,.99),pal,.8);aa[k]=q[k];cu=k&(s<13);q=ramp(np.clip(v_+.14+.10*np.sin(c*1.1),0,.99),pal,.8);aa[cu]=q[cu];aa[k&(np.abs(s-13)<1)]=(30,10,40);mm|=k
    a=np.dstack([aa,mm*255]).astype(np.uint8);ys,xs=np.nonzero(mm);return a
HAND=_hand()
def shift(m,dy,dx):
    o=np.zeros_like(m);o[dy:,dx:]=m[:H-dy,:W-dx];return o
def blend(im,m,rgb,a):im[m]=np.clip(im[m]*(1-a)+np.array(rgb)*a,0,255).astype(np.uint8)
for _d in BBY:_k=_d['o']<.08;_d['o']=np.where(_k,.03+.17*BMF,_d['o'])
def babyim(t,blue,rate=.9,amp=1.):
    """blue 0 pink .. 1 dusky (spreads from lips and finger tips)"""
    i=int((t*rate)%1*8);d=BBY[i];k=d['o']+.34*(BMF-.5)*(d['o']>.14)<blue*1.02;return np.where(k[...,None],d['b'],d['p']),d['m']
def cot(t,blue=0.,hand=None,win=0.,glow=0.,iv=None):
    im=CBG.copy();a,m=babyim(t,blue);sh=shift(m,10,9)&~m;im[sh]=(im[sh]*.52).astype(np.uint8);im[m]=a[m]
    k=m&(PANE>.6)&(BMF<.20);im[k]=np.clip(im[k].astype(int)+(20,14,2),0,255).astype(np.uint8)
    if hand is not None and hand>0:
        dx,dy=int(lp(170,24,hand)),int(lp(236,222,hand)+1.6*math.sin(t*2.2));h=np.zeros_like(HAND);y0,x0=dy,dx;h[max(0,y0):,max(0,x0):]=HAND[:H-y0,:W-x0];q=h[...,3]>0;s_=shift(q,7,5)&~q;im[s_]=(im[s_]*.6).astype(np.uint8);o=cv2.dilate(q.astype(np.uint8),np.ones((3,3)))>0;im[o]=(38,16,24);im[q]=h[...,:3][q]
    if iv is not None:ivline(im,t,iv)
    if win>0:chest(im,t,win,glow)
    for i in range(26):                        # dust in the sun
        a_,b,c,d,e=RN[i];x=int((a_*W+t*7*(1+e))%W);y=int((b*H-t*5*(1+d)+6*math.sin(t+c*6))%H)
        if PANE[y,x]>.5:im[y,x]=(255,250,214)
    return im
DGR=hypot_=np.hypot(X-CHX,Y-(CHY+22));CYH=CHY+22
def chest(im,t,win,glow=0.):
    """round window into his chest: the real heart, the duct marked"""
    R=74*win;k=DGR<R;bg=ramp(np.clip(.26+.10*_n3+.35*np.exp(-(DGR/50)**2),0,.99),hx('050a18 0a1830 12305a 1e5288 3a86b8 7cc4e2'),.9).astype(np.uint8);im[k]=bg[k]
    for i in range(5):                         # faint ribs
        y=CYH-58+i*26;q=k&(np.abs(Y-y-.0045*(X-CHX)**2)<4.5)&(np.abs(X-CHX)>9)&(BMF<.45);im[q]=(94,150,190)
    a,m=WHO['mini'][int((t*2.2%1)*8)];h,w=m.shape;x0,y0=CHX-w//2,CYH-h//2;s=im[y0:y0+h,x0:x0+w];q=m&k[y0:y0+h,x0:x0+w];o=(cv2.dilate(q.astype(np.uint8),np.ones((3,3)))>0)&k[y0:y0+h,x0:x0+w];s[o]=(8,4,12);s[q]=a[q]
    e=np.abs(DGR-R)<2.4;im[e]=(14,20,34);e=np.abs(DGR-R)<1.3;im[e]=(190,240,250)
    px,py=int(WHO['mduct'][0]+x0),int(WHO['mduct'][1]+y0)
    if glow>0 and R>50:
        r=np.hypot(X-px,Y-py);q=(r<19+3*math.sin(t*6))&(BMF<.55*glow*np.clip(1.3-r/19,0,1));blend(im,q,(255,224,110),.6);rr=int(11+2*math.sin(t*6));cv2.circle(im,(px,py),rr,(60,30,4),3);cv2.circle(im,(px,py),rr,(255,226,110),1)
    return px,py
def ductpt():return WHO['mduct'][0]+CHX-48,WHO['mduct'][1]+CYH-65
# ------------------------------------------------ whole heart
def whole(t,q=0.):
    im=BGH.copy();a,m=WHO['side'][int((t*2.2%1)*8)];o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(10,4,12);im[m]=a[m]
    if q>0:
        x,y=WHO['sduct'];x+=0;r=np.hypot((X-x),(Y-y));k=(r<30)&(BMF<.5*q*np.clip(1.25-r/30,0,1));blend(im,k,(255,220,110),.55)
        for j in(0,.5):
            z=((t*1.3+j)%1);cv2.circle(im,(int(x),int(y)),int(16+22*z),(255,232,150),1 if z>.4 else 2)
    return im
# ------------------------------------------------ womb
_wo=pickle.load(open('/home/claude/px/vid/rhesus/assets_local/womb.pkl','rb'));WB_=_wo['bg'][:,::-1].astype(float);WB_=np.clip(WB_@np.array([[.82,.22,.10],[.16,.78,.10],[.18,.10,.92]])*1.04+[10,2,-4],0,255).astype(np.uint8);WF=[f[:,::-1] for f in _wo['f']];WFL=_wo['fluid'][:,::-1];WP_=(188,250)
LU=asset('lungs')
def _lungs():
    a=LU['im'];m=LU['m'];g=(a@np.array([.3,.59,.11]))/255.;tr=np.array(['trachea' in n or 'cartil' in n or 'bronchus' in n or 'carina' in n for n in LU['names']])[np.clip(LU['pid'],0,99)]&m
    q=ramp(np.clip(g*1.02-.02+.05*noise(300,270,2,4),0,.99),hx('16081a 301430 4c2444 6a3a56 885468 a4727e c09498 dab8b4'),.7);o=np.where(tr[...,None],a,q).astype(np.uint8);A=cv2.getRotationMatrix2D((135,150),0,1);return o,m
LUN,LUM_=_lungs()
def womb(t,lens=0.):
    im=WB_.copy();f=WF[int(1.5+1.4*math.sin(t*1.5))];m=np.roll(f[...,3]>0,int(round(1.6*math.sin(t*1.5))),0);im[m]=np.roll(f[...,:3],int(round(1.6*math.sin(t*1.5))),0)[m]
    for j in range(46):
        p,q,e,z,_=RN[j];x=int(60+p*180+5*math.sin(t*.7+z*6));y=int(130+q*300+6*math.sin(t*.5+e*6))
        if WFL[y,x] and not m[y,x]:im[y,x]=(255,214,160)
    if lens>0:
        cx,cy=lp(WP_[0],150,lens),lp(WP_[1],236,lens);R=lp(6,98,lens);r=np.hypot(X-cx,Y-cy);k=r<R;bg=ramp(np.clip(.28+.12*_n3+.3*np.exp(-(r/70)**2),0,.99),hx('0c0616 1c0e2a 341a44 542c60 7a4a80 a878a4'),.9).astype(np.uint8);im[k]=bg[k]
        z=lens*.60*(1+.0*math.sin(t));tmp=im.copy()
        put(tmp,LUN,LUM_,cx,cy+2,max(.1,z*.98));a,mm=WHO['mini'][int((t*2.2%1)*8)];put(tmp,a,mm,cx+8,cy+22,max(.1,lens*.92));im[k]=tmp[k]
        for w,c in((4,(20,10,24)),(2,(255,226,190))):cv2.circle(im,(int(cx),int(cy)),int(R),c,w)
    return im
# ------------------------------------------------ the duct cut across: muscle ring round the hole
CX,CY=150,228;_dx,_dy=X-CX,Y-CY;TH=np.arctan2(_dy,_dx);RR=np.hypot(_dx,_dy)
TIS=cells(H,W,26,22,hx('10081c 1e1030 321c48 4a2c62 664480 88649e'),(12,4,18),12,nuc=(3.4,2.6,[(30,20,70),(60,40,120),(110,84,176)],.6))[0].astype(np.uint8)
def lumR(n):f=(.03+.16*n)*np.cos(9*TH+.6)+(.02+.07*n)*np.cos(5*TH+2)+.015*np.cos(17*TH);return lp(88,20,n)*(1+f)
def _ring(n):
    im=TIS.copy();r=lumR(n);out=lp(140,118,n)+3*np.sin(6*TH+1);d=RR-r;w=np.maximum(out-r,8);u=np.clip(d/w,0,1);lit=-(np.cos(TH)*.48+np.sin(TH)*.62)
    k=RR<out+13;v=.42+.16*np.sin((RR-out)*.9+2*np.sin(TH*8))+.12*lit+.06*_n2;q=ramp(np.clip(v,0,.99),hx('2e1420 553034 85564c b08468 d4b08e f0d8b8'),.8);im[k]=q[k];im[np.abs(RR-out-13.5)<1.2]=(16,4,14)
    k=RR<out;wv=u*lp(5.5,8,n)*2*np.pi+1.1*np.sin(TH*3+u*4)+.5*_n1;v=.44+.21*np.sin(wv)+.05*np.sin(TH*64+wv*2)+.17*lit*(1-.3*u)-.10*(u>.92)+.04*_n2;q=ramp(np.clip(v,0,.99),hx('2c0612 541020 86202e b43c3e d8645a f09280 fcc4aa ffe8d6'),.75);im[k]=q[k]
    nu=k&(np.sin(TH*34+np.floor(wv/6.283)*2.1)>.93)&(np.sin(wv)>.35);im[nu]=(98,30,88)
    k=(d<13)&(d>=0);v=.72-.03*d+.12*np.cos(TH*40)+.10*lit;q=ramp(np.clip(v,0,.99),hx('6a2038 a03c50 cc6a72 eea09a fcd2c4 fff0e6'),.6);im[k]=q[k];im[np.abs(d-13)<.8]=(70,10,34)
    k=k&(np.cos(TH*40)>.86)&(d>3)&(d<9);im[k]=(120,50,116);im[(d>=-1.2)&(d<1)]=(255,230,216)
    k=d<-1.2;e=np.clip(RR/np.maximum(r,1),0,1);v=.10+.46*e**2.2-.16*lit*e**3+.05*np.sin(e*22+1.5*np.sin(TH*5))+.04*_n1;q=ramp(np.clip(v,0,.99),hx('0c0208 1e0610 380c1a 581624 7e2632 a83e42 cc625a'),.9);im[k]=q[k];return im.astype(np.uint8),k
_RG={}
def ringst(n):
    i=int(round(cl(n)*20))
    if i not in _RG:_RG[i]=_ring(i/20)
    return _RG[i]
_szs=(6,8,10,12,14,17,20,24,28);CZ={(k,z):[cv2.resize(tone(s,k/4),(z,z),interpolation=0) for s in RB[0]] for k in range(5) for z in _szs}
def ring(t,n,mix=.35,dock=0.,lost=0.):
    """dock: how many prostaglandin beads sit on the wall 0..1; lost: they drift off"""
    b,L=ringst(n);im=b.copy();op=1-n;N=int(10+34*op);r0=lp(88,20,n)
    Z=[]
    for i in range(N):
        a,b_,c,d,e=RN[i];z=(a+t*.62)%1;q=(1-z)**1.4;rr=r0*.86*(.18+.82*q)*(.25+.75*b_);an=c*6.283+z*.8;Z.append((q,i,CX+math.cos(an)*rr,CY+math.sin(an)*rr))
    for q,i,x,y in sorted(Z):                  # away from us, down the pipe to the lungs
        z=lp(7,25,q)*(.45+.55*op);z=min(_szs,key=lambda s:abs(s-z));k=int(round(cl(mix+.3*(RN[i][4]-.5))*4));spr_in(im,CZ[(k,z)][int(RN[i][2]*8+t*3)%8],x,y,L)
    m=34
    for i in range(m):
        a=i/m*6.283+.07*math.sin(i*5);s=cl((dock-.6*RN[i+50][0])/.4)
        if s<=0:continue
        ia=int(cl(CY+math.sin(a)*20,0,H-1)),int(cl(CX+math.cos(a)*20,0,W-1));rt=float(lumR(n)[ia])+4+7*(i%2);R=lp(rt-44,rt,s) if lost==0 else rt;x,y=CX+math.cos(a)*R,CY+math.sin(a)*R
        if lost>0:
            q=cl((lost-.5*RN[i+50][1])/.5);x+=math.cos(a+1)*60*q;y+=math.sin(a+1)*40*q-30*q
            if RN[i+50][2]<q*1.02:continue
        M.spr(im,PG[2+(i%2)],x+math.sin(t*4+i),y+math.cos(t*3.4+i))
    return im
def squeeze(im,t,n):
    for j in range(6):
        a=j*math.pi/3+.5;R=lp(112,58,n)+4*math.sin(t*13);x,y=CX+math.cos(a)*R,CY+math.sin(a)*R;v=np.array([-math.cos(a),-math.sin(a)]);w=np.array([-v[1],v[0]]);p=np.array([v*13,v*-1+w*9,v*-1+w*3.4,v*-11+w*3.4,v*-11-w*3.4,v*-1-w*3.4,v*-1-w*9])+[x,y];p=p.round().astype(np.int32);cv2.fillPoly(im,[p],(255,226,120));cv2.polylines(im,[p],True,(44,14,10),2 if False else 1)
# ------------------------------------------------ one air sac and the small vessel round it
AX,AY,AR=150,206,104;ar=np.hypot(X-AX,Y-AY);at_=np.arctan2(Y-AY,X-AX)
def _sac():
    wob=2.5*np.sin(at_*5)+1.6*np.sin(at_*9+1);d=ar-AR-wob;im=cells(H,W,30,26,hx('2a1024 46203a 683452 8c506c b07488 d2a0a6'),(26,8,24),7,nuc=(4,3,[(60,30,90),(100,60,140),(150,110,190)],.6))[0].astype(np.uint8)
    cap=(d>9)&(d<47);v=.34+.18*np.sin((d-28)/19*1.5)+.05*_n1+.04*_n2;q=ramp(np.clip(v,0,.99),hx('1c0814 341024 521a34 742a44 984256'),.9);im[(d>4)&(d<54)]=(24,6,18)
    k=(d>47)&(d<53);im[k]=ramp(np.clip(.66+.2*np.cos(at_*30)-.2*np.cos(at_+.9),0,.99),hx('6a2038 a03c50 cc6a72 eea09a fcd2c4'),.7)[k];im[cap]=q[cap]
    k=(d>0)&(d<8.5);im[k]=ramp(np.clip(.72+.14*np.cos(at_*26)-.05*d,0,.99),hx('8a4a5c b87078 dc9c98 f4c6ba ffe8dc'),.7)[k];im[np.abs(d-9)<.8]=(40,8,28);im[np.abs(d-4.4)<.6]=(150,70,84)
    k=d<=0;g=np.exp(-(((X-115)/70)**2+((Y-130)/70)**2));q=ramp(np.clip(.26+.34*g+.04*_n1+.12*np.clip(ar/AR-.8,0,1)*2,0,.99),hx('0a1c3a 103056 184c7c 2670a4 429aca 78c4e6 bce8f8'),.9);im[k]=q[k];im[(d<=0)&(d>-1.6)]=(214,244,252)
    # airway opening on top
    k=(np.abs(X-150)<26)&(Y<AY-AR+10);im[(np.abs(X-150)<34)&(Y<AY-AR+4)]=(220,150,150);im[(np.abs(X-150)<29)&(Y<AY-AR+6)]=(40,10,30);im[k]=q[k];return im,cap
SAC,CAPM=_sac()
def sac(t,flow,t0=0.):
    """flow 1 busy .. 0 almost none: cells reaching the air"""
    im=SAC.copy()
    for i in range(46):
        a,b,c,d,e=RN[i+100];r=AR*.86*math.sqrt(a);an=b*6.283+.35*math.sin(t*.5+c*6);x,y=AX+math.cos(an)*r+3*math.sin(t*1.4+d*6),AY+math.sin(an)*r+3*math.cos(t*1.2+e*6);mol(im,x,y,OX,3.6,t*.8+c*6)
    n=22
    for i in range(n):
        a,b,c,d,e=RN[i+20];u=(i/n+t*.13)%1
        if d>.10+.95*flow:continue
        an=math.radians(lp(200,-20,u));R=AR+28+(b-.5)*14;x,y=AX+math.cos(an)*R,AY+math.sin(an)*R;ox=ss(u,.22,.62);M.spr(im,CELL[int(round((1-ox)*3.4))][int(c*8+t*2)%8],x,y)
        if .15<u<.62:                          # oxygen steps across
            q=((t*1.5+c)%1);r2=lp(AR-12,R,q);M.spr(im,O2[0],AX+math.cos(an)*r2,AY+math.sin(an)*r2)
    return im
# ------------------------------------------------ the drip
IVP=bez([(300,96),(262,150),(262,236),(224,284),(186,296),(HN[0]+17,HN[1]+35)],60)
def ivline(im,t,q):
    """thin line taped to the back of his hand; gold beads run along it once q>0"""
    p=[np.round(IVP).astype(np.int32)];cv2.polylines(im,p,False,(28,24,40),4);cv2.polylines(im,p,False,(206,226,232),2)
    x,y=IVP[-1];b=cv2.boxPoints(((float(x)-2,float(y)-1),(24,12),18)).astype(np.int32);cv2.fillPoly(im,[b],(244,238,224));cv2.polylines(im,[b],True,(40,28,36),1);cv2.circle(im,(int(x)+1,int(y)-1),3,(240,150,60),-1);cv2.circle(im,(int(x)+1,int(y)-1),3,(60,26,10),1)
    if q>0:
        for j in range(8):u=(t*.55+j/8)%1;a=IVP[int(u*58)];M.spr(im,PG[0],a[0],a[1])
WLL=ramp(np.clip(.34+.07*noise(H,W,20,8)+.36*np.exp(-((X-210)**2+(Y-130)**2)/18000)+.03*np.sin(X/2.),0,.99),hx('0c1a1c 16302e 224842 34645a 508678 7aac98 b0d4bc'),.9).astype(np.uint8)
def _bag():
    im=WLL.copy();I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(10,18,24)
    d.line((150,-5,150,40),fill=ol,width=9);d.line((150,-5,150,40),fill=(176,190,196),width=5);d.arc((136,26,164,54),0,360,fill=ol,width=7);d.arc((138,28,162,52),0,360,fill=(206,216,222),width=3)
    d.rounded_rectangle((78,52,222,262),20,fill=(168,200,204),outline=ol,width=3);d.rounded_rectangle((85,59,215,255),15,fill=(196,222,222));d.rectangle((87,92,213,240),fill=(232,190,96));d.rounded_rectangle((87,220,213,253),13,fill=(232,190,96));d.rectangle((140,262,160,282),fill=(230,236,238),outline=ol,width=2);d.rounded_rectangle((126,282,174,382),10,fill=(158,196,204),outline=ol,width=3);d.rounded_rectangle((131,287,169,377),7,fill=(214,236,238));d.rectangle((132,346,168,374),fill=(236,192,90));d.rectangle((143,382,157,530),fill=(190,216,222),outline=ol,width=2);d.rectangle((147,384,153,530),fill=(244,206,110))
    im=np.array(I).astype(float);k=(X>86)&(X<214)&(Y>60)&(Y<254);u=(X-150)/64.;im[k]*=(1.06-.26*u[k]-.10*np.abs(u[k])**4+.03*_n2[k]+.05*np.sin(Y[k]/13+X[k]/19))[...,None];k=(X>93)&(X<101)&(Y>70)&(Y<246)&(BMF<.8);im[k]=im[k]*.4+np.array([255,255,246])*.6;k=(X>127)&(X<173)&(Y>284)&(Y<380);im[k]*=(1.05-.30*np.clip((X[k]-140)/33,-1,1))[...,None]
    lm=(X>=98)&(X<202)&(Y>=118)&(Y<206);im[lm]=np.where((BMF>.5)[...,None],np.array([246,241,226]),np.array([238,231,212]))[lm];q=((X>=96)&(X<204)&(Y>=116)&(Y<208))&~lm;im[q]=(24,22,30);im[(X>=98)&(X<202)&(Y>=118)&(Y<126)]=(222,150,30)
    im=np.clip(im,0,255).astype(np.uint8);txt(im,(150,146),'PROSTA-',VT(32),(22,18,30),'mm');txt(im,(150,174),'GLANDIN',VT(32),(22,18,30),'mm')
    for i in range(3):im[190+i*5:192+i*5,110:190-i*18]=(150,140,140)
    return im
BAG=_bag()
def drip(t):
    im=BAG.copy();im[90:93,87:213]=(255,236,180)
    for i in range(14):a,b,c,d,e=RN[i+9];y=212+30*b+3*math.sin(t*2+c*6);M.spr(im,PG[1],92+a*116,y)
    p=(t*2.6)%1;y=296+48*p*p;M.spr(im,PG[3],150,y)
    if p<.3:
        for s in(-1,1):cv2.line(im,(150+s*4,346),(int(150+s*(8+20*p*2)),int(340-12*math.sin(p*10.5))),(255,240,180),2)
    for i in range(9):u=(t*1.3+i/9)%1;M.spr(im,PG[1],150,384+u*150)
    return im
# ------------------------------------------------ the heart scan, still building up its picture
def _echo():
    r=np.hypot(X-150,Y-96);a=np.arctan2(X-150,Y-96);fan=(r<208)&(r>14)&(np.abs(a)<.66);n=np.random.default_rng(3).random((H,W));n=gaussian_filter(n,(.6,1.0));n=(n-n.min())/(n.max()-n.min());v=.30+.75*(n-.5)*1.5
    x0,y0=150,206;ch=[(120,186,24,44,.22),(180,184,24,48,-.20),(122,254,25,24,0),(178,254,25,24,0)];w=np.full((H,W),99.)
    for x,y,p,q,t in ch:c,s=math.cos(t),math.sin(t);U=(X-x)*c+(Y-y)*s;V=-(X-x)*s+(Y-y)*c;w=np.minimum(w,(np.hypot(U/p,V/q)-1)*24)
    v=np.where(w<0,v*.14,np.where(w<9,v*1.0+.46,v*.62+.18));v*=np.clip(1.15-r/420,0,1);return v,fan,r,a
EV,EF,ER,EA=_echo();EP=hx('070b10 101a22 1a262e 324450 566c78 8498a2 b8c6cc eef4f6')
def echo(t,q):
    """q 0..1 how much of the scan has come in"""
    im=ramp(np.clip(.22+.06*_n3+.18*np.exp(-((X-150)**2+(Y-210)**2)/20000),0,.99),hx('0c1420 162436 24384e 3a5670 5a7c96'),.9).astype(np.uint8);im[330:]=ramp(np.clip(.42+.10*np.sin(Y/9.+.6*_n3)+.05*_n2-.0016*(Y-330),0,.99),hx('10181e 1c2a34 2c424e 446270 6c8e9a 9cbcc4'),.9)[330:];cv2.rectangle(im,(18,336),(150,392),(16,20,30),-1);cv2.rectangle(im,(20,338),(148,390),(74,90,106),-1);[cv2.circle(im,(34+i*18,352+18*j),5,((196,208,216) if (i+j)%4 else (90,214,255)),-1) for i in range(7) for j in(0,1)];cv2.rectangle(im,(22,62),(278,330),(12,14,20),-1);cv2.rectangle(im,(22,62),(278,330),(98,110,124),3);cv2.rectangle(im,(27,67),(273,325),(4,7,11),-1)
    sw=lp(-.70,.70,q);k=EF&(EA>=sw)&(BMF<.5);im[k]=ramp(np.clip(EV*.55,0,.99),EP,.8)[k];k=EF&(EA<sw);j=int(t*12);v=np.roll(EV,(j*7%3-1),1);im[k]=ramp(np.clip(v,0,.99),EP,.8)[k];e=EF&(np.abs(EA-sw)*ER<1.6);im[e]=(120,240,255);e=EF&(EA>=sw)&(BMF<.10);im[e]=(30,52,62)
    for i in range(6):im[84+i*38,262:270]=(110,140,150)
    return im
def glass(im,x,y,t,s=1.):
    """hourglass"""
    q=(t*.9)%1;P=lambda *a:np.array([(x+u*s,y+v*s) for u,v in a]).round().astype(np.int32)
    cv2.fillPoly(im,[P((-22,-30),(22,-30),(4,0),(22,30),(-22,30),(-4,0))],(206,230,236));cv2.fillPoly(im,[P((-15+6*q,-22+16*q),(15-6*q,-22+16*q),(0,-1))],(240,176,60));cv2.fillPoly(im,[P((-18,27),(18,27),(0,24-16*q))],(240,176,60));cv2.line(im,(int(x),int(y)),(int(x),int(y+24*s)),(240,176,60),1);cv2.polylines(im,[P((-22,-30),(22,-30),(4,0),(22,30),(-22,30),(-4,0))],True,(20,18,30),2)
    for v in(-33,31):cv2.rectangle(im,(int(x-26*s),int(y+v*s-1)),(int(x+26*s),int(y+(v+4)*s)),(176,110,52),-1);cv2.rectangle(im,(int(x-26*s),int(y+v*s-1)),(int(x+26*s),int(y+(v+4)*s)),(40,20,12),1)
if __name__=='__main__':
    import time
    which=sys.argv[1];F=dict(cot=lambda:[cot(0,0,1),cot(.5,.5,1),cot(.5,1,1,1,1)],womb=lambda:[womb(0,0),womb(1,1),whole(.3,1)],ring=lambda:[ring(0,0,.35,1),ring(1,.5),ring(1,.95,.7)],iv=lambda:[drip(.2),echo(1,.6),cot(1,.3,1,0,0,1)],sac=lambda:[sac(0,1),sac(3,.4),sac(6,.05)])[which]();
    if which=='ring':squeeze(F[1],0,.5)
    cv2.imwrite(D_+'w/sc.png',cv2.resize(np.concatenate(F,1)[...,::-1],None,fx=2,fy=2,interpolation=0))
