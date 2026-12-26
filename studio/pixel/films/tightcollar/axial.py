"""the neck cut straight across, front at the top. Everything is a function of a few numbers, so every state is drawn, not faked:
f blood 0..1, sq windpipe squeezed 0..1, lin lining swollen 0..1, vp veins pinched, os skin open, om muscle open. z = zoom about (cx,cy)"""
import sys;sys.path[:0]=['/home/claude/px']
from kit import *
Y,X=Y_,X_;NN={s:noise(700,500,s,s+3) for s in(2,5,11,24)}
BB=np.tile(B8,(66,38))[:H,:W]
P=dict(air=hx('060a1c 0c1430 142046 1e305e'),skin=hx('46181a 74302a a4523e c87856 e6a27c f6c8a2 fee6cc'),fat=hx('6a3410 9a5a18 c88a2c e6b44e f6d47e feeebc'),mus=hx('30060e 560e1a 82202a aa3a3a cc5e52 e68a74 f8bca0'),
 bed=hx('2a0e2c 481a40 6a2a54 8c4468 ac667e cc909a'),bld=hx('10020a 22040e 3c0814 5a101c 7a1c26 9c3034 c25448 ec9a80'),cart=hx('2c4a60 4c7488 78a0ac a4c6ca cce4e2 eefaf6'),lin=hx('6a1a34 9a3048 c45260 e47e7c f8aa9c fed4c6'),
 lum=hx('04060e 080c1c 0e1630 182444'),oes=hx('3c0e20 642036 8e3a4c b45e66 d68c88 f0bcae'),oem=hx('8a3a50 b8606c dc9290 f6c6ba'),art=hx('4a0810 80141c b42a2c dc5042 f48a6c fcc4a4'),abl=hx('3c0408 7a0c12 b41e1e dc4632'),ven=hx('121a44 22306e 384c9a 5872c2 86a2e0 bcd2f6'),vbl=hx('140a30 24124a 381e66 503084'),bone=hx('5a4a32 8a7650 b8a276 dcca9e f2e8c8 fffaea'),mar=hx('5c1c24 8a3838 b86454 dc9a7c'),deep=hx('1e0820 361232 502046 6e345a 8c4e6e'),ner=hx('7a5a14 b4902c e2c45a faeca6'),cord=hx('8a7a6a bcae98 e2d8c2 fbf5e6'),csf=hx('14263e 24425e 3c6680'))
K=list(P);ID={k:i for i,k in enumerate(K)}
def nz(s,x,y):return NN[s][np.clip(y.astype(int)+90,0,699),np.clip(x.astype(int)+100,0,499)]
def ell(x,y,cx,cy,a,b,r=0.):
    c,s=math.cos(r),math.sin(r);u=((x-cx)*c+(y-cy)*s)/a;v=(-(x-cx)*s+(y-cy)*c)/b;return np.hypot(u,v),u,v
BLEED=(203,206)
def geo_(f,sq):
    return dict(tx=150-5*sq,ty=250+5*sq,ta=43*(1-.27*sq),tb=39*(1-.10*sq))
def axial(f=0.,sq=0.,lin=0.,vp=0.,os=0.,om=0.,cx=150,cy=250,z=1.,glow=0.,cong=0.,seam=0.):
    x=cx+(X-150)/z;y=cy+(Y-260)/z;M_=np.full((H,W),ID['air']);v0=np.clip(.3+.10*nz(24,x,y)+.25*np.exp(-((x-60)/90)**2-((y-30)/90)**2),0,.99);v=v0.copy();g=geo_(f,sq)
    def put_(k,m,val):M_[m]=ID[k];v[m]=val[m]
    arc=300-207*np.sqrt(np.clip(1-((x-150)/180)**2,.02,1));B=(25*f)*np.exp(-(np.abs(x-150)/104)**2.6);ys=arc-B;d=y-ys;ax=np.abs(x-150)
    n2,n5,n11,n24=(nz(s,x,y) for s in(2,5,11,24))
    # deep background tissue
    put_('deep',d>0,.42+.10*n11+.06*n5+.04*n2-.0006*(y-250))
    # fascia web in the emptied bed
    web=np.abs(np.sin(x*.16+n11*1.5)*np.cos(y*.15+n11*1.4));k=(d>44)&(np.hypot((x-150)/(100+5*n11),(y-228)/(96+5*n11))<1);put_('bed',k,.40+.14*n11+.30*(web<.16)+.05*n2-.10*(ax/98)**2)
    # bone, canal, deep muscles
    for s in(-1,1):
        e,a,b=ell(x,y,150+s*62,366,34,40,s*.5);fb=np.sin((a*3.2+n11*.25)*6);put_('mus',e<1,.42+.13*fb*(.5+.5*n5.clip(-1,1))-.20*(a*.6+b*.7)-.25*(e>.88))
        e,a,b=ell(x,y,150+s*118,338,46,64,s*-.25);put_('mus',e<1,.36+.12*np.sin((b*3+n11*.3)*6)-.20*(a*.6+b*.7)-.25*(e>.9))
    e,a,b=ell(x,y,150,408,66,48);put_('bone',e<1,.62-.20*(a*.6+b*.7)+.05*n5);put_('mar',e<.80,.52+.22*n2+.14*n5);k=(e<.80)&(n5+n2*.6>.35);put_('bone',k,.55+.1*n2)
    e,a,b=ell(x,y,150,478,40,26);put_('csf',e<1,.5-.3*b);e,a,b=ell(x,y,150,478,29,17);put_('cord',e<1,.62-.25*(a*.5+b*.8)+.03*n5)
    # big strap at each side (sternomastoid)
    for s in(-1,1):
        e,a,b=ell(x,y,150+s*(108+3*f),194-8*f,30,52,s*-.62);fb=np.sin((a*2.6+n11*.22)*7);put_('mus',(e<1)&(d>24),.50+.13*fb+.05*n2-.18*(a*.6+b*.7)-.30*(e>.90))
    # gullet
    e,a,b=ell(x,y,146,309+3*sq,31,13);put_('oes',e<1,.52-.22*(a*.4+b*.8)+.08*np.sin(np.arctan2(b,a)*26));put_('oem',e<.55,.60+.2*np.sin(np.arctan2(b,a)*9)-.2*b);put_('lum',(np.abs(b+.10*np.sin(a*14))<.12)&(np.abs(a)<.42),.3+0*x)
    # vessels: artery stays round, the vein is squeezed flat
    for s in(-1,1):
        X0=150+s*88;e,a,b=ell(x,y,X0,286,16,16);put_('art',e<1.0,.58-.26*(a*.6+b*.7));put_('abl',e<.66,.45+.10*n5-.15*b)
        vx,vy=150+s*(110+8*vp),262+4*vp;e,a,b=ell(x,y,vx,vy,23*(1-.12*vp),18*(1-.74*vp),s*(.35+.35*vp));put_('ven',e<1.0,.60-.26*(a*.5+b*.7));q=1-3.2/max(6.,18*(1-.74*vp));put_('vbl',e<q,.45+.12*n5-.15*b)
        e,a,b=ell(x,y,150+s*101,300,5,5);put_('ner',e<1,.6-.3*(a*.6+b*.7))
    # blood: starts at the stump, then takes the whole sealed bed
    if f>0:
        bx=lp(BLEED[0],150,ss(f,.15,.75));by=lp(BLEED[1],196-8*f,ss(f,.1,.6));rx=lp(5,86,f**.8);ry=lp(5,78+5*f,f**.8);e,a,b=ell(x,y,bx,by,rx,ry);e=e+.045*n11*min(1,f*3)+.02*n5;roof=np.where((ax<=27*om)&(om>0),d>(30 if os>0 else 50)-7*om*np.sqrt(np.clip(1-(ax/(27*om+.1))**2,0,1)),d>50+1.5*n5);k=(e<1)&roof&(y<306);put_('bld',k,.40-.20*(a*.5+b*.75)+.09*n11+.07*n5+.03*n2+.13*((n5>1.5)&(a+b<.1)&(e<.85)))
    # windpipe
    e,a,b=ell(x,y,g['tx'],g['ty'],g['ta'],g['tb']);b_=g['ty']+g['tb']*.60;e2=np.where(y>b_,np.maximum(e,(y-b_)/g['tb']*1.0+.80),e);put_('oes',(e<1.10)&(y<b_+13),.42-.15*b+.05*n5)
    put_('cart',(e<1.02)&(y<b_+2),.66-.24*(a*.6+b*.7)+.03*n5);tm=(y>=b_+1)&(y<b_+9)&(np.abs(a)<.86);put_('mus',tm,.62+.12*np.sin(x*1.1)-.03*(y-b_))
    iw=.76;ie,ia,ib=ell(x,y,g['tx'],g['ty'],g['ta']*iw,g['tb']*iw);ins=(ie<1)&(y<b_+2);put_('lin',ins,.60-.22*(ia*.6+ib*.7)+.05*n5+.07*lin+.05*np.sin(np.arctan2(ib,ia)*22+n5)*(1-.5*lin))
    th=.13+.50*lin;w=.020*np.sin(np.arctan2(ib,ia)*5+1)*(.3+lin);lum=(ie<1-th+w)&(y<b_-2-9*lin);put_('lum',lum,.30+.35*(ib>.2)*(1-ie)+.05*n5)
    wet=ins&~lum&(np.abs(ie-(1-th+w)-.05)<.035)&(ia+ib<-.2);put_('lin',wet,.95+0*x)
    if cong>0:                                   # little veins of the lining, over-full
        an=np.arctan2(ib,ia)
        for j in range(11):
            aa=-2.9+j*.52;rr=1-.5*th;dx=(ie*np.cos(an)-rr*math.cos(aa))*g['ta']*iw;dy=(ie*np.sin(an)-rr*math.sin(aa))*g['tb']*iw;r=np.hypot(dx,dy);R_=1.0+1.5*cong;put_('ven',ins&~lum&(r<R_),.70-.12*(dx+dy))
    # front layers: skin, fat, thin muscle; closed in the middle, or parted
    gap=30*os;gm=27*om;c_=(x-150);cu=1+.0*x
    curl=lambda q:np.exp(-(np.clip(ax-q,0,99)/13)**2)
    lift=9*os*curl(gap);liftm=8*om*curl(gm);ds=d+lift;dm=y-ys+liftm
    m=(dm>31)&(dm<49-5*(ax/64)**2)&(ax<66)&(ax>gm);put_('mus',m,.56+.14*np.sin(dm*1.25+n11*.5)+.05*n2-.10*(x-150)/66-.018*(dm-38));m=(d>=49-5*(ax/64)**2)&(d<52)&(ax<66)&(ax>gm);put_('bed',m,.9+0*x)
    if om>0:m=(ax<=gm)&(d>31)&(d<51);put_('air',m&(M_!=ID['bld']),v0)
    k=(ds>0)&(ds<30)&(ax>gap);lob=np.hypot(((x+4*n5)%13)-6.5,((ds*1.0+3*n5)%11)-5.5);put_('fat',k,.66-.05*lob+.04*n2-.0006*(x-150));k=(ds>0)&(ds<12)&(ax>gap);put_('skin',k,.70-.030*ds+.05*n2-.0009*(x-150)+.10*(ds<2.5));k=(ds>=12)&(ds<13.6)&(ax>gap);put_('skin',k,.30+0*x)
    if os>0:
        m=(ax<=gap)&(ds>-9)&(d<31);put_('air',m&(M_!=ID['bld']),v0);
        if om<1:m=(ax<=gap)&(d>=27)&(d<32)&(ax>gm);put_('mus',m,.75+.1*np.sin(x))
    else:put_('skin',(ax<.9)&(d>0)&(d<13),.12+0*x)
    if om<=0:put_('mus',(ax<1.)&(d>31)&(d<49),.10+0*x)
    im=np.zeros((H,W,3))
    for i,kk in enumerate(K):
        q=M_==i
        if q.any():p=P[kk];im[q]=p[np.clip(np.floor(np.clip(v[q],0,.999)*len(p)+BB[q]*.75),0,len(p)-1).astype(int)]
    e=np.zeros((H,W),bool)
    for s,axx in((1,0),(1,1)):e|=(np.roll(M_,s,axx)!=M_)
    e&=~((M_==ID['bone'])|(M_==ID['mar']));e[0]=e[:,0]=False;im[e]=im[e]*.28+np.array([12,2,12]);im=im.clip(0,255).astype(np.uint8)
    pt=lambda x_,y_:((x_-cx)*z+150,(y_-cy)*z+260)
    # stitches: blue thread through both edges, knot on top
    top=lambda x_:300-207*math.sqrt(max(.02,1-((x_-150)/180)**2))-25*f*math.exp(-(abs(x_-150)/104)**2.6)
    def thr(pts,kn,on):
        q=[np.array([pt(*p) for p in pts],np.int32)];w=max(2,int(1.7*z));cv2.polylines(im,q,False,(8,14,40),w+3);cv2.polylines(im,q,False,(60,120,226) if on<.5 else (255,214,90),w);a_,b_2=pt(*kn);cv2.circle(im,(int(a_),int(b_2)),w+2,(8,14,40),-1);cv2.circle(im,(int(a_),int(b_2)),w+1,(120,176,250) if on<.5 else (255,240,170),-1)
        for s in(-1,1):cv2.line(im,(int(a_),int(b_2)),(int(a_+s*6*z),int(b_2-6*z)),(120,176,250) if on<.5 else (255,240,170),max(1,w-1))
    ty_=top(150)
    if om<=.02:thr([(139,ty_+33),(141,ty_+44),(150,ty_+48),(159,ty_+44),(161,ty_+33),(150,ty_+30),(139,ty_+33)],(150,ty_+30),seam)
    if os<=.02:thr([(134,ty_+1),(136,ty_+14),(150,ty_+21),(164,ty_+14),(166,ty_+1),(150,ty_-2),(134,ty_+1)],(150,ty_-2),seam)
    return im
if __name__=='__main__':
    import time;t=time.time();I=[axial(),axial(.5,.4,0,.4),axial(1,1,.6,1),axial(1,1,1,1,1,0),axial(.9,.9,1,.9,1,1),axial(1,1,.8,1,cy=252,cx=146,z=2.6,cong=1)];print((time.time()-t)/6);cv2.imwrite('/home/claude/px/vid/tightcollar/t/ax.png',np.concatenate(I,1)[...,::-1])
