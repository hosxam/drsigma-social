from base import *
_b=lambda im,x,y,r,p,l:M.blob(im,x,y,r,r,p,l)
LEG,WID,CUF,CUP,ANK,ORG,FIL,PRP=LD('legs2'),LD('wide2'),LD('cuff'),LD('cup'),LD('ankle'),LD('org'),LD('filt'),LD('prop')
def _clean(f):
    im=f['im'].astype(int);r=(f['pt']==1)&(im[...,0]-im[...,2]>50)&(im[...,0]>im[...,1]*1.4);b=cv2.dilate(cv2.morphologyEx(r.astype(np.uint8),cv2.MORPH_OPEN,np.ones((6,6))),np.ones((5,5)))>0;f['im'][r&~b]=(196,202,226)
for _o in(WID['sw'],WID['bl'],CUF['sw']):
    for _f in _o:_clean(_f)
RBC,AB=PRP['rbc'],PRP['ab'];LUMA=np.array([.3,.59,.11])
hs=lambda i,k=1.:(math.sin(i*127.1*k+3.7)*43758.5453)%1
def cp(im,d,x,y,**k):h,w=d['m'].shape;paste(im,d,x-w/2,y-h/2,**k)
# ---------------------------------------------------------------- spots on skin
def spots(im,f,gr,al=1.,seed=0):
    """gr: growth per spot 0..1.4 (array or scalar) ; al: fade 1 fresh .. 0 gone"""
    d,i=f['d'],f['id'];k=i>=0;g=np.ones(int(i.max())+2)*gr if np.isscalar(gr) else np.r_[gr,0];r=np.where(k,d/np.maximum(g[i],1e-3),9);m=r<1
    if not m.any() or al<=0:return
    q=np.clip(1-r**2,0,1);h=np.sqrt(q);gy,gx=np.gradient(np.where(r<1.6,np.clip(1.25-r,0,1),0));sh=np.clip((gx+gy)*2.2,-.34,.34)
    lum=(im@LUMA)/255.;a=np.clip(al*1.25-.25*r,0,1)*.90;fresh=np.array([112,18,78.]);old=np.array([150,84,62.]);c=fresh*al+old*(1-al)
    col=c*(.55+.85*lum[...,None])*(1+1.0*sh[...,None]*al)+30*(sh[...,None]>.20)*al;e=m&(r>.80)&(DM<.6);col[e]*=.80
    w=(a*m)[...,None];im[:]=np.clip(im*(1-w)+col*w,0,255).astype(np.uint8);hl=m&(r<.55)&(sh>.10)&(al>.6);im[hl]=np.clip(im[hl].astype(int)+[34,26,40],0,255)
    halo=(~m)&(r<1.45)&k&(DM<.5*al);im[halo]=(im[halo]*[1.,.80,.82]).astype(np.uint8)
NS=len(LEG['ys'])
def swing(o,t,key='sw',sp=.62):L=o[key];return L[int(t*sp*len(L))%len(L)]
def legs(t,gr=1.,al=1.,sp=.62,dim=0.):
    im=LEG['bg'].copy();f=swing(LEG,t,sp=sp);s=np.roll(np.roll(f['m'],9,1),7,0)&~f['m'];im[s]=(im[s]*.58).astype(np.uint8);im[f['m']]=f['im'][f['m']];spots(im,f,gr,al);return im
def boy(t,gr=1.,al=1.,nose=0.,sp=.62):
    im=WID['bg'].copy();bl=(t%2.7)<.12;f0=swing(WID,t,sp=sp);f=swing(WID,t,'bl' if bl else 'sw',sp=sp);s=np.roll(np.roll(f0['m'],6,1),4,0)&~f0['m'];s[430:]=False;im[s]=(im[s]*.66).astype(np.uint8);im[f['m']]=f['im'][f['m']];spots(im,f0,gr,al)
    return im
# ---------------------------------------------------------------- the counter in front, and the cup
_c=.62+.05*N3+.03*N1;_top=ramp(np.clip(.80+.035*N2+.02*N1-.10*np.clip((Y_-398)/30,0,1),0,.99),hx('5a6a86 8a9ab4 b6c4d6 d8e2ec eef4f8 ffffff'),.8);_fr=ramp(np.clip(.52+.05*N3+.05*NH-.18*np.clip((Y_-440)/90,0,1),0,.99),hx('0a1238 142058 22347e 3a52a8 6078c8 98aee4'),.8)
YC=402
def counter(im,x0=0):
    k=Y_>=YC-14;im[k]=_top[k];k=Y_>=YC+24;im[k]=_fr[k];im[YC-15]=(26,24,40);im[YC-14]=(255,255,255);im[YC+23]=(80,92,116);im[YC+24]=(8,8,30);im[YC+25:YC+27]=(130,150,220)
def cupat(im,x,y,hand=None,big=False,dx=0,dy=0):
    """x centre, y of the base"""
    d=CUP[{None:'cup',0:'hold',1:'rel'}[hand]+('' if big else 's')];b=248 if big else 230
    paste(im,d,x-150+dx,y-b+dy)
def cupshadow(im,x,y,rx,a=.5):shadow(im,x+rx*.35,y-3,rx*1.5,8,a)
CX=212
def hookcup(im,t,t0,leave=True,x=CX):
    """hand brings the cup down at t0 (contact), then goes"""
    q=t-t0;counter(im)
    if q<0:
        k=cl(-q/.30);h=k**1.5*120;cupshadow(im,x,YC+8,26+h*.1,.5-.3*k);cupat(im,x+h*.25,YC+8-h,0)
    else:
        dy=int(round(3*math.exp(-q*16)*abs(math.cos(q*44))));cupshadow(im,x,YC+8,30);k=ss(q,.16,.62) if leave else 0
        cupat(im,x,YC+8-dy)
        if k<1:
            d=CUP['holds' if q<.18 else 'rels'];m=d['hand']&d['m']|(cv2.dilate(d['hand'].astype(np.uint8),np.ones((3,3)))>0)&d['m']&~d['lid'];h=dict(im=d['im'],m=m);paste(im,h,x-150+150*k,YC+8-230-90*k)
# ---------------------------------------------------------------- stairs with a ball
ST=FIL['st']
def stairs(t):
    im=ST['im'].copy();s=ST['st'];u=t*4.2;i=int(u);k=u-i
    if i<len(s)-1:
        a,b=s[i],s[i+1];x=lp(a[0],b[0],k)-14;y=lp(a[1],b[1],k)-44*4*k*(1-k)*.55-8
        shadow(im,x+8,b[1]+4,15,5,.5);_b(im,x,y,12,hx('4a0610 8c1020 c8242c ee4c40 fc8468 ffc8b0'),(26,4,12));a_=t*13
        for q in(0,2.1,4.2):cx,cy=x+7*math.cos(a_+q),y+7*math.sin(a_+q);im[int(cy)-1:int(cy)+2,int(cx)-1:int(cx)+2]=(255,236,170)
    return im
# ---------------------------------------------------------------- blood under the lens
_lb=ramp(np.clip(.30+.09*N3+.03*N1+.30*np.exp(-((X_-60)**2+(Y_-120)**2)/20000.),0,.99),hx('0c2a30 134048 1e5a60 2f787a 4a9a96 74bcb2'),.9)
LX,LY,LR=184,232,112;_d=np.hypot(X_-LX,Y_-LY)
_pl=ramp(np.clip(.60+.06*N3+.05*N2-.16*np.clip(_d/LR-.6,0,1),0,.99),hx('8a5a48 b47e60 d8a880 f0ccA4 fae4c6 fff4e4'),.9)
PLP=[(LX+LR*1.02*math.sqrt(hs(i))*math.cos(i*2.4),LY+LR*1.02*math.sqrt(hs(i))*math.sin(i*2.4)) for i in range(64)]
_rim=(_d>LR)&(_d<LR+9);_rv=ramp(np.clip(.5-.45*((X_-LX)+(Y_-LY))/(LR*1.6),0,.99),hx('1a2030 38445a 66768e 9cacbe d4dee6 ffffff'),.8)
def lens(t,clot=0.):
    im=_lb.copy();cp(im,PRP['tube'],52,250+int(2*math.sin(t*1.7)));k=_d<LR;S=im.copy();S[k]=_pl[k]
    for i in range(20):
        a=hs(i,3)*6.28;R=LR*(.25+.8*hs(i,5));x=LX+R*math.cos(a+t*.05)+5*math.sin(t*.8+i);y=LY+R*math.sin(a+t*.05)+5*math.cos(t*.7+i*2);cp(S,RBC[38 if i%3 else 26][(i*3)%10],x,y)
    for i,(x,y) in enumerate(PLP):
        kk=ss(clot,.010*i,.010*i+.40);r=30*math.sqrt(hs(i,7));a=i*2.4;tx,ty=LX+r*1.15*math.cos(a),LY+4+r*.85*math.sin(a);x=lp(x+3*math.sin(t*1.3+i),tx,kk);y=lp(y+3*math.cos(t*1.1+i*1.7),ty,kk);d=FIL['sp'][i%4] if kk>.6 else FIL['pl'][20 if i%2 else 30][i%3 if i%4 else 0];cp(S,d,x,y)
    im[k]=S[k];im[_rim]=_rv[_rim];im[np.abs(_d-LR)<.8]=(12,14,24);im[np.abs(_d-LR-9)<.8]=(12,14,24);g=k&(np.abs((X_-LX)+(Y_-LY)*.7+92)<7)&(DM<.45);im[g]=np.clim(im[g]) if 0 else np.clip(im[g].astype(int)+40,0,255);return im
# ---------------------------------------------------------------- the small vessel under the skin
SITES=[(58,-1),(118,-1),(176,-1),(238,-1),(88,1),(150,1),(212,1)];LK=[(88,0),(147,1),(207,2)]
YCEN=lambda x:300+13*np.sin(x/46.+.5)
_yc=YCEN(X_);_col=ramp(np.clip(.52+.15*np.sin((Y_+9*N2+6*np.sin(X_/26.))/3.4+N3*1.4)+.08*N1+.10*N3-.14*np.clip((Y_-300)/220,0,1),0,.99),hx('5a2030 8c3a44 b85e5c d88878 eeb09a f8d2b8 fee8d4'),.8)
_fatm=None
_lum=ramp(np.clip(.34+.09*N3+.05*N1,0,.99),hx('1e040e 360816 560e1c 7c1824 a42830'),.9)
_ty=Y_-_yc
def _tiss():
    im=_col.copy()
    # nuclei of fibroblasts between the fibres
    for i in range(46):
        x,y=300*hs(i),135+380*hs(i,3);
        if abs(y-YCEN(x))<72:continue
        a=.25*math.cos(x/26.);cv2.ellipse(im,(int(x),int(y)),(7,2),math.degrees(a),0,360,(64,30,80),-1);cv2.ellipse(im,(int(x)-1,int(y)-1),(4,1),math.degrees(a),0,360,(140,92,160),-1)
    return im
_TI=_tiss()
_ep=np.zeros((H,W));_rete=122+7*np.sin(X_/9.5+1.5*np.sin(X_/31.))
_epim,_,_=cells(H,W,11,9,hx('7a3a52 a85a68 d08484 ecaea0 fad2bc ffeadc'),(96,40,66),seed=5,nuc=(2.6,2.4,[(70,24,84),(112,56,132),(170,116,186)],.9))
_bg_sky=ramp(np.clip(.55+.05*N3,0,.99),hx('c07c18 e0a02a f2be44 fad468 fee694'),.8)
def prof(sw):
    b=sw*(1+.0*X_);hl=44-13*b*(.82+.18*np.sin(X_/19.));w=11+13*b*(.85+.15*np.sin(X_/23.+1));return hl,w
SCELL=[[] for _ in range(9)]
def vessel(t,stick=0.,sw=0.,lk=0.,pool=0.,flow=1.,ts=0.,scab=False):
    """stick: clumps landed 0..1 ; sw: wall swelling ; lk: gaps open ; pool: blood under the skin"""
    im=_TI.copy();hl,w=prof(sw);a=np.abs(_ty);g=np.zeros((H,W),bool)
    for x,_ in LK:
        o=lk*(5+1.2*math.sin(t*3+x));g|=(np.abs(X_-x-.10*(_ty+44))<o)&(_ty<0)
    lum=a<hl;im[lum]=_lum[lum];wl=(a>=hl)&(a<hl+w)
    # lining cells: long bricks with a bulging nucleus
    u=(X_+np.where(_ty<0,0,17))/36.;fu=u%1;v=.62-.30*np.clip((_ty+hl)/w*-1 if 0 else ((a-hl)/w),0,1)*np.where(_ty<0,-.4,1)-.16*np.abs(fu-.5)+.05*N1+.05*sw*np.sin(X_/7.)
    pal=hx('4a0a1c 86203a be3e4a e66a5c fc9878 ffc4a0 ffe4cc');wi=ramp(np.clip(v,0,.99),pal,.8)
    if sw>0:wi=np.clip(wi*(1-.35*sw)+np.array([246,70,50])*.35*sw,0,255).astype(np.uint8)
    im[wl]=wi[wl];sm=wl&(np.abs(fu-.0)<.03);im[sm]=(70,12,30);nu=np.hypot((fu-.5)*36/9.,((a-hl)/w-.42)*w/(3.6+2.*sw))
    k=wl&(nu<1);im[k]=(70,34,120);k=wl&(nu<.62);im[k]=(124,84,184);k=wl&(nu<.42)&(_ty+X_*0<0);im[k]=(178,146,226)
    im[np.abs(a-hl)<.8]=(54,6,22);im[np.abs(a-hl-w)<.8]=(54,6,22);k=(a>=hl+w)&(a<hl+w+5);im[k]=(im[k]*.62+np.array([120,40,60])*.2).astype(np.uint8)
    if lk>0:im[g&(a>=hl-1)&(a<hl+w+4)]=(110,14,30);e=ringout(g)&wl;im[e]=(60,6,20)
    # blood under the skin
    PX,PY=150,176
    if pool>0:
        q=np.hypot((X_-PX)/(92*pool**.5),(Y_-PY+4)/(46*pool**.5))+.10*N2+.05*N1;k=(q<1)&(Y_>_rete-2);im[k]=(im[k]*.42+np.array([122,14,52])*.62).astype(np.uint8);k=(q>=1)&(q<1.25)&(DM<.5)&(Y_>_rete);im[k]=(im[k]*.7+np.array([150,20,60])*.25).astype(np.uint8)
    # flowing cells
    for i in range(26):
        sp=46+30*hs(i,3);x=(hs(i)*340+t*sp*flow)%340-20;j=int(np.clip(x,0,W-1));h_=hl[0,j]-9;y=YCEN(x)+(hs(i,7)*2-1)*h_*.92+2*math.sin(t*2+i);cp(im,RBC[18 if h_<24 or i%3 else 26][(i*7+int(t*1.5+i))%10],x,y)
    # escaping cells
    if lk>0:
        for i in range(24):
            s=LK[i%3][0];u_=((t-ts)*.62-i*.075);
            if u_<=0:continue
            u_=min(1,u_);y0=YCEN(s)-20;tx=PX+(hs(i,9)*2-1)*70*(pool**.5+.05);ty=PY+(hs(i,11)*2-1)*26;kx=ss(u_,.35,1);x=lp(s-3,tx,kx)+2*math.sin(t*2+i);y=lp(y0,ty,u_**.9);cp(im,RBC[18][(i*3+int(u_*6))%10],x,y)
    # clumps of IgA
    for n,(sx,sd) in enumerate(SITES):
        st=cl(stick*1.9-n*.13);hh=hl[0,sx];ty=YCEN(sx)+sd*(hh+1);x0=-50-20*n;y0=YCEN(0)+sd*10
        k=ss(st,0,1);x=lp(x0,sx,k);y=lp(y0+6*math.sin(t*3+n),ty,k**2.2)
        for m_ in range(6):an=m_*1.05+n;r=(0 if m_==0 else 9);cp(im,AB[24][(m_*3+n+(0 if k>=1 else int(t*5)))%8],x+r*math.cos(an),y+r*.72*math.sin(an))
        if k>=1:glow(im,sx,ty,20,(170,255,90),.30+.12*math.sin(t*4+n))
    # skin on top, lifted by the pool
    bump=20*pool*np.exp(-((X_-PX)/62.)**2);sy=74-bump;yy=np.clip(Y_+bump*np.clip((_rete-Y_)/48,0,1),0,H-1).astype(int);ep=_epim[yy,X_.astype(int)];k=(Y_>=sy)&(Y_<_rete);im[k]=ep[k]
    if pool>0:c=k&(np.abs(X_-PX)<92*pool**.5+6*N2)&(DM<.80);im[c]=(im[c]*.52+np.array([128,28,92])*.46).astype(np.uint8)
    k=(Y_>=sy)&(Y_<sy+9);h_=.60+.25*np.sin((Y_-sy)*2.2+N2)+.1*N1;s_=ramp(np.clip(h_,0,.99),hx('a8685c d29884 f0c4a6 fde2c8 fff6e8'),.8);im[k]=s_[k]
    if pool>0:c=k&(np.abs(X_-PX)<80*pool**.5)&(DM<.55);im[c]=(im[c]*.6+np.array([140,40,100])*.4).astype(np.uint8)
    k=np.abs(Y_-_rete)<1;im[k]=(96,34,58);k=Y_<sy;im[k]=_bg_sky[k];im[np.abs(Y_-sy)<1]=(60,20,30);return im
# ---------------------------------------------------------------- ghosts
_night=ramp(np.clip(.26+.08*N3+.03*N1+.26*np.exp(-((X_-150)**2+(Y_-250)**2)/26000.),0,.99),hx('10082e 1c1048 2c1c68 40308c 5c4cb0 8070d0'),.9)
def ghost(im,q,al=.62,c=(120,170,250)):
    m=q['m'];l=(q['im']@LUMA)[...,None]/255.;e=ringout(~m)&m;im[m]=np.clip(im[m]*(1-al*.7)+(np.array(c)*(.22+.55*l))[m]*al,0,255).astype(np.uint8);im[ringout(m)|(m&(q['im'].max(-1)<48)&(DM<.6))]=(150,200,255) if 1 else 0
_an=_night.copy();ghost(_an,ANK['s'],.7)
def ankle(t,p):
    im=_an.copy();d=ANK['b'];m=d['m'];im[m]=d['im'][m];x,y=ANK['J'];u=.5+.5*math.sin(p*2*math.pi*1.4-1.2);q=np.hypot((X_-x)/64,(Y_-y+6)/44)+.08*N2;k=(q<1)&ANK['s']['m']&(DM<(1-q)*(.75+.5*u)+.10);im[k]=np.clip(im[k]*.42+np.array([250,60,50])*.66,0,255).astype(np.uint8)
    for j in(0,1):
        r=((p*1.1+j*.5)%1);R=22+66*r;k=(np.abs(np.hypot(X_-x,(Y_-y)/.8)-R)<1.6)&(DM<1.1-r);im[k]=(255,170,130)
    return im,(x,y)
GB=(108,352)   # where the belly of the big seated boy sits
def torso(t,what,p=0.,gutal=1.,kal=0.):
    im=_night.copy();q=CUF['sw'][0];ghost(im,q,.60)
    if gutal>0:
        i=int(p*8*1.3)%8;d=ORG['gut'][i];put(im,d['im'],d['m'],GB[0],GB[1]+2,.43,0,gutal)
        if gutal>=1:
            u=.5+.5*math.sin(p*8);r=np.hypot((X_-GB[0])/44,(Y_-GB[1]-2)/46);k=(r<1)&(DM<(1-r)*.55*u);im[k]=np.clip(im[k]*.5+np.array([250,90,50])*.55,0,255).astype(np.uint8)
    if kal>0:
        d=ORG['kk'];put(im,d['im'],d['m'],GB[0]-2,GB[1]-18,.50,0,kal)

    return im
_kb=ramp(np.clip(.22+.08*N3+.03*N1+.22*np.exp(-((X_-190)**2+(Y_-250)**2)/24000.),0,.99),hx('10082e 1c1048 2c1c68 40308c 5c4cb0 8070d0'),.9)
def kidney(t,op=0.):
    im=_kb.copy();d=ORG['k1'];im[d['m']]=d['im'][d['m']]
    if op>0:
        c=ORG['cut'];m=c['m']&(DM<op);im[m]=c['im'][m]
        r=np.random.default_rng(3)
    ys,xs=np.nonzero(d['m']);r=np.random.default_rng(3)
    for i in range(26):
        j=r.integers(len(ys));x,y=xs[j],ys[j]
        if x<175:continue
        p=(t*.9+i*.13)%1;k=.5+.5*math.sin(p*6.28)
        if k>.35:cv2.circle(im,(int(x),int(y)),2,(255,220,140),-1);im[y,x]=(255,255,240)
    return im
# ---------------------------------------------------------------- the filter: glass loops full of blood
F=FIL['f'];_fk=F['m'];_fi=np.nonzero(_fk);_s,_lat,_li,_v,_sp,_z,_n=[F[k][_fk] for k in('s','lat','li','v','sp','z','n')];_fe=F['e'][_fk]
_big=_li<2;_PR=np.where(_big,20.,13.5);_spd=np.where(_li==1,-1,1)*np.where(_big,46,30+14*np.sin(_li*3.1))
_dep=np.clip(.72+(_z+50)/150,.55,1.08)
_mid=np.exp(-((X_-150)**2+(Y_-250)**2)/30000.)
_ti,_,_=cells(H,W,30,26,hx('140a34 221250 34206e 4a3390 664cb0'),(12,6,30),seed=9,nuc=(6,5.4,[(12,40,84),(24,78,130),(86,150,196)],.85))
_bw=np.where(Y_<330,150-np.abs((Y_-196)/170.)**2.6*26,0);_neck=np.interp(Y_[:,0],[0,240,300,350,385,420,520],[149,146,128,82,36,24,24]);_half=_neck[:,None]+3*np.sin(Y_/19.);_cx=150+7*np.sin(np.clip(Y_-380,0,200)/38.)
_din=_half-np.abs(X_-_cx)
_sp_=ramp(np.clip(.20+.07*N3+.03*N1+.34*_mid+.10*np.clip((Y_-300)/150,0,1),0,.99),hx('0a1238 10205a 183682 2454a8 3c7cc8 6cacdf'),.9)
def _caps():
    im=_ti.copy();k=_din>0;im[k]=_sp_[k];w=(_din<=0)&(_din>-9);fu=((Y_+X_*.2)/26.)%1;v=.62+.25*np.where(X_<_cx,1,-1)*((_din+4.5)/9)-.20*np.abs(fu-.5)+.05*N1;c=ramp(np.clip(v,0,.99),hx('2a3a70 4c64a4 7a96cc aac4e6 d8e8f8 ffffff'),.8);im[w]=c[w];s=w&(fu<.05);im[s]=(36,44,96);im[np.abs(_din)<.8]=(16,16,52);im[np.abs(_din+9)<.8]=(16,16,52);nu=w&(np.hypot((fu-.5)*26/6,(_din+4.5)/2.6)<1);im[nu]=(70,60,150);return im
_CAP=_caps()
WALLP=hx('5a2a5e 8c4a80 b8769e d8a2bc eeccd8 fcecf0 ffffff');BLP=hx('3a0416 5e0820 861028 ac1c30 cc3038');CEP=hx('5a0814 9c1420 cc2c2c ee5440 ff8a66 ffc4a0')
LSIT=[(9,.45),(17,.50),(12,.40),(19,.42),(8,.55),(14,.50)]
def _site(l,u):l=min(l,len(F['C'])-1);C=F['C'][l];return C[int(u*(len(C)-1))]
_LS=[_site(*q) for q in LSIT]
_bd=np.tile(B8,(66,38))[:H,:W][_fk]
def filt(t,leak=0.,tl=0.,dep=0.,wob=True):
    """leak 0..1 : red cells slip out ; dep: antibody clumps on the loops ; tl: time the leak began"""
    im=_CAP.copy()
    # clean filtrate drops
    for i in range(30):
        p=(t*(.30+.22*hs(i,5))+hs(i))%1;x=150+(hs(i,3)*2-1)*lp(118,10,ss(p,.25,.85));y=lp(150+90*hs(i,7),505,p**1.25)
        if abs(x-150)<_neck[min(H-1,int(y))]-3:cv2.circle(im,(int(x),int(y)),2,(236,206,110),-1);im[int(y)-1,int(x)-1]=(255,250,214)
    u=(_s-t*_spd)/_PR+_li*.37;c=np.floor(u);f=u-c-.5;h=np.sin(c*91.7+_li*17.3)*.5;R=np.where(_big,.42,.50);dx=f*np.where(_big,1.7,1.35);dy=(_lat-h*np.where(_big,.75,.35))/np.where(_big,.62,.80);r2=dx*dx+dy*dy;ce=(r2<.42**1)&(np.sin(c*37.1+_li)>-.75)
    al=np.abs(_lat);wa=al>.76;val=np.clip(_v*_dep,0,.99);o=np.empty((len(_s),3),np.uint8)
    ix=lambda P_,q:P_[np.clip(np.floor(np.clip(q,0,.999)*len(P_)+_bd*.8),0,len(P_)-1).astype(int)]
    o[:]=ix(BLP,val*.95+.05*_n);cv=np.clip(val*.75+.30-.55*np.exp(-r2/.05)*.45-.35*(r2/.42)**3,0,.99);cc=ix(CEP,cv);o[ce]=cc[ce];ed=ce&(r2>.36);o[ed]=(80,8,24)
    rung=((_s/4.2)%1)<.42;w=ix(WALLP,np.where(rung,val*1.0+.16,val*.80));o[wa]=w[wa];iw=(al>.70)&~wa;o[iw]=(o[iw]*.55).astype(np.uint8)
    g=_sp>.35;o[g]=np.clip(o[g].astype(int)+80,0,255);o[_fe]=(26,8,40);im[_fi]=o
    for i,p in enumerate(_LS):
        if dep>0:
            k=cl(dep*2.2-i*.2)
            if k>0:
                for m_ in range(4):an=m_*1.6+i;cp(im,AB[16][(m_*3+i)%8],p[0]+6*k*math.cos(an),p[1]+5*k*math.sin(an),al=k)
                glow(im,p[0],p[1],15,(170,255,90),.28*k)
        if leak>0:
            for j in range(4):
                q=(t-tl)*.95-i*.10-j*.34
                if q<=0 or q*1.0>leak*9:continue
                q=q%1.9 if q>1.9 else q
                if q>1.35:continue
                x0,y0=p[0],p[1];sg=1 if i%2 else -1;x=lp(x0+sg*13*min(1,q*4),150+sg*6*hs(i+j),ss(q,.35,1.0));y=y0+6*min(1,q*4)+(505-y0)*max(0,q-.12)**1.5/1.35;cp(im,RBC[18][(i*3+j+int(q*8))%10],x,y)
    return im
