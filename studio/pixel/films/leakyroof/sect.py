"""true midline section of head and spine: real brain (HRA right half seen from the cut), real cord line, skull + vertebrae by distance fields. metres: z front (right), y up"""
import sys;sys.path.insert(0,'/home/claude/px/mesh');sys.path.insert(0,'/home/claude/px/vid/leakyroof')
from organ import *
import organ as O,time
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf
D='/home/claude/px/vid/leakyroof/a/'
YF=.7525                                            # level of the opening in the skull floor
FM=(-.0335,.0065)                                   # its back lip and front lip (z)
def bay(h,w):return np.tile(B8,(h//8+1,w//8+1))[:h,:w]
def rmp(v,p,di=.8):h,w=v.shape;p=np.asarray(p);return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+bay(h,w)*di),0,len(p)-1).astype(int)].astype(np.uint8)
def smn(h,w,s,seed):r=np.random.default_rng(seed);a=gf(r.standard_normal((h,w)),s,mode='wrap');return a/a.std()
CTX=hx('2c0c1c 521a30 7c3048 a24a5c c26a74 d98a8c eaa9a4 f5c6bc fbded4 fff0ea ffffff')
CBL=hx('280a1c 4a162e 702844 944058 b25c6c cc7c84 de9c9c ecbab4 f6d6ce feeae4 ffffff')
WMT=hx('4a2c2c 74524a 9c7a6a bc9c86 d4b89e e6cfb4 f2e0c8 faeed8 fff8ea ffffff ffffff')
STM=hx('3c1c14 643420 8c5230 b07444 ca965c deb478 eccd98 f6e0b8 fcf0d6 fffaec ffffff')
BON=hx('2a2018 4e3e2c 76614a 9c8666 bca784 d4c2a0 e6d8ba f2e8d0 faf4e4 ffffff')
SPG=hx('341c14 5a3626 805440 a4785a c09a76 d8b894 e8d0b0 f4e4cc')
DSC=hx('16323e 2a5262 447686 6498a4 8cb8be b2d2d2 d4e8e4 f0f8f4')
LIG=hx('2c1420 4c2632 6e3c44 8e5656 aa7468 c49680 dab89e')
MUS=hx('1c0812 34101c 501a28 702a36 903e46 ac585a c47a74')
FAT=hx('4a2c10 74501e a0782e c49c46 dcbc68 eed694 f8e8bc')
SKN=hx('4a2016 7a3c28 a85e40 cc845e e4a880 f4caa6')
def spl(P,n):
    from scipy.interpolate import CubicSpline
    P=np.array(P,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];return CubicSpline(d/d[-1],P)(np.linspace(0,1,n))
_c=np.array([np.asarray(m.vertices).mean(0)[[2,1]] for n,m in O._load('cord')]);_c=_c[np.argsort(-_c[:,1])]
# canal: medulla -> real cord -> lumbar curve -> sacral canal
CAN=np.concatenate([[(-.0075,.765),(-.0070,.752)],_c[2:-4:2],[(-.0560,.318),(-.0530,.290),(-.0480,.262),(-.0450,.232),(-.0470,.202),(-.0560,.174),(-.0710,.150),(-.0860,.124),(-.0980,.100),(-.1050,.078)]])
CAN=np.stack([gf(np.interp(np.linspace(.765,.078,400),CAN[::-1,1],CAN[::-1,0]),7,mode='nearest'),np.linspace(.765,.078,400)],1)
canz=lambda y:np.interp(y,CAN[::-1,1],CAN[::-1,0])
TIP=.300                                            # end of the cord (L1/L2)
def tang(y):e=.006;t=np.array([canz(y-e)-canz(y+e),-2*e]);return t/np.linalg.norm(t)
def verts():
    """[(name, y at canal, depth, height, disc)] from C2 down"""
    L=[];y=.728;names=['C%d'%i for i in range(3,8)]+['T%d'%i for i in range(1,13)]+['L%d'%i for i in range(1,6)];tot=[.0162]*5+list(np.linspace(.0178,.0258,12))+[.0300,.0312,.0318,.0318,.0310];k=(.728-.1735)/sum(tot)
    for n,h in zip(names,tot):h*=k;L.append((n,y-h/2,np.interp(y,[.17,.33,.6,.73],[.036,.033,.022,.0165]),h));y-=h
    return L
VERT=verts()
LV={n:y for n,y,_,_ in VERT}
def half(y):return np.interp(y,[.08,.17,.25,.34,.6,.72,.76],[.0045,.0080,.0088,.0085,.0080,.0088,.0110])   # half width of the fluid canal
def cordr(y):return np.interp(y,[TIP-.002,TIP+.006,.325,.37,.45,.62,.68,.74,.765],[.0002,.0018,.0040,.0046,.0040,.0042,.0055,.0052,.0060])
def grid(S,z0,yt,w,h):Y,X=np.mgrid[0:h,0:w];return z0+(X+.5)/S,yt-(Y+.5)/S
def rbox(z,y,c,a,hw,hh,r):
    t=np.array([np.cos(a),np.sin(a)]);u=(z-c[0])*t[0]+(y-c[1])*t[1];v=-(z-c[0])*t[1]+(y-c[1])*t[0];hw=hw-.0010*np.cos(np.clip(v/hh,-1,1)*np.pi/2);q=np.abs(u)-hw+r;p=np.abs(v)-hh+r;return np.hypot(np.maximum(q,0),np.maximum(p,0))+np.minimum(np.maximum(q,p),0)-r
def cap(z,y,a,b,r1,r2):
    a=np.array(a);ab=np.array(b)-a;q=np.clip(((z-a[0])*ab[0]+(y-a[1])*ab[1])/(ab@ab),0,1);return np.hypot(z-a[0]-q*ab[0],y-a[1]-q*ab[1])-(r1+(r2-r1)*q)
def poly(P,z,y,S,z0,yt):
    m=np.zeros(z.shape,np.uint8);q=np.stack([(np.array(P)[:,0]-z0)*S,(yt-np.array(P)[:,1])*S],1);cv2.fillPoly(m,[np.round(q*16).astype(np.int32)],1,shift=4);return m>0
def bevel(d,S,wd):
    """d signed distance (neg inside, metres) -> light term from the upper left"""
    k=np.clip(1+d/wd,0,1)**1.5;gy,gx=np.gradient(gf(d,1.));n=np.hypot(gx,gy)+1e-9;return k*(-.64*gx/n-.76*gy/n)
def sd(m,S):return (edt(~m)-edt(m))/S
CLIV=[(.0065,.7505),(.0095,.770),(.0150,.787),(.0165,.800),(.0185,.8085),(.0215,.8080),(.0230,.8010),(.0285,.7990),(.0335,.8015),(.0355,.8085),(.045,.8090),(.058,.8095),(.066,.8105),(.0685,.8150),(.0715,.8140),(.078,.8180),(.0925,.8190),(.0935,.8120),(.0890,.8040),(.080,.7990),(.066,.8035),(.052,.8010),(.0500,.7860),(.046,.7780),(.033,.7760),(.0225,.7690),(.0160,.7540),(.0115,.7480)]
SINUS=[(.0275,.7935),(.038,.7955),(.047,.7965),(.0465,.7850),(.041,.7810),(.031,.7805),(.0255,.7850)]
def build(S,z0,yt,w,h,seed=1,body=True):
    Z,Y=grid(S,z0,yt,w,h);t0=time.time();k=S/1350.
    cen=(0,yt-h/S/2,z0+w/S/2);V=dict(w=w,h=h,ext=h/S,cen=cen,yaw=90,pitch=0)
    # ---- brain sprite, one palette per tissue
    g=lambda n:re.compile(n,re.I)
    WM_=r'white_matter_of_forebrain_R|corpus_callosum_R|fornix_R|commissure_R|optic_tract_R';HW=r'white_matter_of_hindbrain_R|cerebellar_deep'
    VE=r'(third|fourth)_ventricle_R|aqueduct_R|central_canal';ST=r'medulla|pons|pontine|midbrain|tegmentum|collicul|red_nucleus|nigra|peduncle|pretectal|olive|thalam|HTH|pineal|habenul|zona|subthal|chiasm';CB=r'cerebellum'
    vk=g(r'^(?!.*(white_matter_of_hind)).*');rx=lambda a,no='$^':f'(?i)^(?!.*({no})).*({a})'
    R_='_L$|VH_M'
    L=[('brain',rx(VE,'_L$'),'vein','x'),('brain',rx(HW,'_L$'),WMT,'x'),('brain',rx(WM_,'_L$'),WMT,'x'),('brain',rx(CB,'_L$|white|deep|peduncle'),CBL,'brain'),('brain',rx(ST,'_L$|ventric|aqueduct|canal|cerebellum'),STM,'x'),('brain',rx('_R$',VE+'|'+HW+'|'+WM_+'|'+CB+'|'+ST+'|atrium_of_lateral'),CTX,'brain')]
    d=sprite(L,aon=22,aol=.018,edge=.0018,**V);nm=d['names'];assert not any('atrium' in n for n in nm),nm;cl_=np.array([0 if re.search(VE,n,re.I) else 4 if re.search(CB,n,re.I) and not re.search('peduncle|deep',n,re.I) else 3 if re.search(HW+'|'+WM_,n,re.I) else 2 if re.search(ST,n,re.I) else 1 for n in nm]+[-1]);cls=cl_[d['pid']];bm=d['m']
    # gap left by the wrongly placed atlas piece in the frontal lobe: close it with a fold of cortex
    wm=np.array([bool(re.search('white_matter_of_forebrain',n)) for n in nm]+[False])[d['pid']]&(Z>.030)&(Z<.075)&(Y>.810)&(Y<.8500);n_,l_,st_,_=cv2.connectedComponentsWithStats(wm.astype(np.uint8))
    if n_>1:
        g_=l_==1+int(np.argmax(st_[1:,4]));d_=sd(g_,S);v_=np.clip(.55+.34*bevel(d_,S,.0050)+.035*smn(h,w,1.1*k,51)+.05*smn(h,w,7*k,52),0,.99);d['im'][g_]=rmp(v_,CTX,.85)[g_];cls[g_]=1;e_=(d_>0)&(d_<1.1/S)&bm;d['im'][e_]=(70,22,40);print('fold',g_.sum())
    print('brain',time.time()-t0,flush=True)
    # ---- skull: cavity = closed brain + 4 mm of fluid, on the real base
    base=poly(CLIV,Z,Y,S,z0,yt);n=int(.020*S)|1;K=cv2.getStructuringElement(2,(n,n));pd=n;b8=cv2.copyMakeBorder((bm&(Y>YF)).astype(np.uint8),pd,pd,pd,pd,cv2.BORDER_REPLICATE);cl8=cv2.morphologyEx(b8,cv2.MORPH_CLOSE,K)[pd:-pd,pd:-pd]>0
    cav=gf(np.clip(-sd(cl8,S)/.0045+1.55,0,2),2.2*k)>.62
    # cerebellum floor sits on the bone; front of the stem is a fluid space down to the opening
    stem=poly([(-.030,.7525),(FM[1],.7525),(.0150,.787),(.0165,.806),(.034,.812),(.03,.83),(-.03,.83)],Z,Y,S,z0,yt)
    cav=(cav|stem)&~base&(Y>YF)
    face=poly([(.0065,.7505),(.0095,.770),(.0150,.787),(.0165,.800),(.0215,.808),(.0355,.8085),(.066,.8105),(.0785,.8155),(.2,.8155),(.2,.60),(.0065,.60)],Z,Y,S,z0,yt);cav&=~face
    ds=sd(cav,S);bone=(ds<=.0085+.0018*np.clip(-(Z+.05)/.03,0,1))&~cav&(Y>YF-.0085)&~(face&~base);bone|=base;bone&=~((Z>FM[0])&(Z<FM[1])&(Y<YF+.004))
    # frontal sinus and sphenoid sinus
    fsn=cap(Z,Y,(.0885,.822),(.0905,.842),.0030,.0018)<0;ssn=poly(SINUS,Z,Y,S,z0,yt)
    # ---- canal, discs, vertebrae
    cz=canz(np.clip(Y,.078,.765));hw=half(Y);can=(np.abs(Z-cz)<hw)&(Y<YF+.004)&(Y>.080);bw=np.interp(Y,[.722,.734,.744,.7525],[0,.0035,.0115,.0165]);fw=np.interp(Y,[.738,.7525],[0,.0040]);dc=np.where(Z<cz,cz-hw-bw-Z,Z-cz-hw-fw);can=(dc<0)&(Y<YF+.004)&(Y>.080)
    vb=np.full(Z.shape,9.);dk=np.full(Z.shape,9.);sp=np.full(Z.shape,9.)
    for i,(nme,y,dp,hh) in enumerate(VERT):
        t=tang(y);nrm=np.array([-t[1],t[0]]);a=np.arctan2(nrm[1],nrm[0]);H_=half(y);c=np.array([canz(y),y])+nrm*(H_+.0012+dp/2);dh=.0030+.0050*np.clip((.6-y)/.3,0,1)
        vb=np.minimum(vb,rbox(Z,Y,c,a,dp/2,(hh-dh)/2,.0022));yd=y-hh/2;t2=tang(yd);n2=np.array([-t2[1],t2[0]]);a2=np.arctan2(n2[1],n2[0]);dk=np.minimum(dk,rbox(Z,Y,np.array([canz(yd),yd])+n2*(half(yd)+.0014+dp/2),a2,dp/2-.0008,dh/2-.0002,.0014))
        # spinous process: long and sloping in the chest, square in the low back
        q=np.array([canz(y),y])-nrm*(half(y)+.0045);lum=nme[0]=='L'
        if lum:sp=np.minimum(sp,rbox(Z,Y,q-nrm*.0125+t*.0050,a,.0150,.0070 if nme!='L5' else .0058,.0038))
        else:
            ln=np.interp(y,[.34,.5,.62,.665,.70,.73],[.024,.036,.036,.034,.019,.014]);dn=np.interp(y,[.34,.42,.6,.68,.73],[.35,1.15,.75,.35,.40]);e=-nrm+t*dn;e/=np.linalg.norm(e);sp=np.minimum(sp,cap(Z,Y,q,q+e*ln,.0036,.0030))
    # C2 with its peg, ring of C1 (two small ovals), sacrum
    y=.7335;t=tang(y);o=canz(y)+half(y)+.0065;c2=np.minimum(rbox(Z,Y,(o,.7310),.05,.0072,.0060,.0025),cap(Z,Y,(o+.0002,.733),(o-.0004,.7475),.0046,.0032));vb=np.minimum(vb,c2);sp=np.minimum(sp,cap(Z,Y,(canz(.733)-half(.733)-.0075,.7310),(canz(.733)-half(.733)-.019,.7265),.0048,.0052))
    c1a=np.hypot((Z-o-.0068)/.0026,(Y-.7440)/.0046)-1;vb=np.minimum(vb,c1a*.0026);sp=np.minimum(sp,(np.hypot((Z-canz(.744)+half(.744)+.0165)/.0036,(Y-.7425)/.0030)-1)*.003)
    ys=np.linspace(.1665,.070,26);fr=np.array([np.array([canz(y),y])+np.array([-tang(y)[1],tang(y)[0]])*(half(y)+np.interp(y,[.07,.10,.135,.166],[.006,.014,.028,.034])) for y in ys]);bk=np.array([(canz(y)+half(y),y) for y in ys]);sac=poly(np.concatenate([fr,bk[::-1]]),Z,Y,S,z0,yt);sac|=(cap(Z,Y,(-.099,.082),(-.108,.050),.0062,.0050)<0)|(cap(Z,Y,(-.108,.050),(-.100,.028),.0042,.0022)<0);sb=np.array([(canz(y)-half(y)-.0008,y) for y in ys]);se=np.array([(canz(y)-half(y)-np.interp(y,[.07,.10,.15,.166],[.004,.009,.013,.004])*(1+.25*np.sin(y*330)),y) for y in ys]);sac|=poly(np.concatenate([sb,se[::-1]]),Z,Y,S,z0,yt);vb=np.minimum(vb,sd(sac,S));ln_=np.zeros_like(sac)
    for y in(.146,.127,.110,.095):ln_|=(cap(Z,Y,(canz(y)+half(y)+.001,y),(canz(y)+half(y)+np.interp(y,[.09,.15],[.013,.030]),y+.006),.0006,.0004)<0)
    # ---- paint
    bg=np.clip(.30+.09*smn(h,w,26*k,3)+.03*smn(h,w,5*k,4),0,.99);im=rmp(bg,hx('050c12 08141c 0c1e28 122a36 1a3846'),.9)
    skz=None;bg0=im.copy()
    if body:
        fsx=lambda v:np.stack([v[:,0],v[:,1]*1.045+.009,v[:,2]+.060],1)
        from geope import hijab as HJD,drape,tuck
        P='/home/claude/px/vid/leakyroof/a/';W2=dict(V);
        q=sprite([(P+'skinp.glb','.','skin','skin',lambda v:fsx(tuck(v))),('hijab','.','vein','x',lambda v:fsx(HJD(v,'hijab'))),(P+'tunic.glb','.','nerve','skin',lambda v:fsx(drape(v)))],aon=10,aol=.06,edge=.012,**W2)
        gy=(q['im']@np.array([.3,.59,.11]))/255.;hj=q['pid']==1;tu=q['pid']>=2;sk=q['m']&~hj&~tu
        # skin under the scarf edge counts as scarf
        im2=rmp(gy*.62+.05,hx('0e1a2a 14283c 1c3850 284c66 38647e 4e7f98 6e9db4 98bfd0'),.8);im[q['m']]=im2[q['m']];a=rmp(gy*.75+.03,hx('16102e 261a48 382864 4e3a82 6850a0 866cba a68ed0 c8b4e4'),.8);im[hj]=a[hj];a=rmp(gy*.72+.03,hx('0c1a1a 142c2a 1e403c 2c5850 3e7266 588e80 7cac9c a4c8b8'),.8);im[tu]=a[tu];a=rmp(gy*.85+.04,hx('241420 40222c 60343a 824a4a a4665c c48674 dcaa92 f0ceb6'),.8);im[sk]=a[sk];im[~q['m']&(cv2.dilate(q['m'].astype(np.uint8),np.ones((3,3)))>0)]=(110,170,190);skz=q['m'];print('body',time.time()-t0,flush=True)
    # tissue strip behind the spine: muscle and ligament, fat, skin
    back=np.interp(Y,[.05,.12,.2,.3,.4,.5,.6,.66,.70,.75,.79],[-.146,-.139,-.130,-.135,-.138,-.144,-.132,-.112,-.092,-.090,-.0985]);fr_=cz+hw
    strip=(Z>back)&(Z<fr_+.003)&((Y<.742)|((Y<.792)&(Z<cz-hw)&(ds>.0085))|((Y<YF)&(Z<cz-hw)&~bone))&(Y>.02);dep=(Z-back)
    n1=smn(h,w,(7*k,1.1*k),6);n2=smn(h,w,1.6*k,7);mu=rmp(np.clip(.42+.13*n1+.10*np.sin((Y*1.0+Z*.35)*1500),0,.99),MUS,.8);fa=rmp(np.clip(.52+.16*n2,0,.99),FAT,.8);sn=rmp(np.clip(.62-.05*n2,0,.99),SKN,.7)
    im[strip]=mu[strip];lg=strip&(dep>.022)&((sp<.011)|((Y>.735)&(Z>-.05)))&(Z<cz-hw);l_=rmp(np.clip(.50+.14*smn(h,w,(1.2*k,4*k),9),0,.99),LIG,.8);im[lg]=l_[lg]
    j=strip&(dep<.0105);im[j]=fa[j];j=strip&(dep<.0032);im[j]=sn[j];j=strip&(np.abs(dep-.0035)<.55/S);im[j]=(70,26,24);j=strip&(dep<1.1/S);im[j]=(30,8,14);j=strip&(np.abs(dep-.0108)<.6/S);im[j]=(60,18,28)
    # the gown is lifted off the low back
    e=((Y-.197)/.058)**2+((Z+.175)/.075)**2;wz=(Z<back)&(e<1);im[wz]=bg0[wz];j=(Z<back)&(e>=1)&(e<1.16)&(im!=bg0).any(-1);cu=rmp(np.clip(.62+.25*np.sin(Y*900+Z*300)+.05*n2,0,.99),hx('143430 204c46 2e665c 408074 76b2a2 bcdccf'),.8);im[j]=cu[j];j=(Z<back)&(np.abs(e-1)<.025)|((Z<back)&(np.abs(e-1.16)<.02));im[j]=(8,20,22)
    # scalp and neck behind the skull
    sc=(ds>.0085)&(ds<.0145)&(Y>.79)&~face&~cav;im[sc]=fa[sc];j=(ds>.0118)&(ds<.0150)&(Y>.79)&~face;im[j]=sn[j];j=(np.abs(ds-.0152)<.9/S)&(Y>.79)&~face;im[j]=(30,8,14)
    def bonep(d_,m,spongy=.0016,seed_=2):
        nz=smn(h,w,1.15*k,seed_);v=.66+.30*bevel(d_,S,.0030)+.03*nz;a=rmp(v,BON,.8);q=d_<-spongy;s=rmp(np.clip(.66+.10*nz+.14*bevel(d_,S,.006)-.22*(nz<-1.5),0,.99),SPG,.8);a[q]=s[q];im[m]=a[m];o=(d_>0)&(d_<1.25/S);im[o&~cav]=(22,10,14)
    bonep(np.where(bone,-1,1)*0+sd(bone,S),bone,.0019,2)
    for m_ in(fsn,ssn):im[m_]=(26,14,22);e=m_&~(cv2.erode(m_.astype(np.uint8),np.ones((3,3)))>0);im[e]=(150,96,92)
    da=rmp(np.clip(.60+.10*smn(h,w,(.6*k,4*k),5)+.30*bevel(dk,S,.0025),0,.99),DSC,.8);j=dk<0;im[j]=da[j];o=(dk>=0)&(dk<1.1/S);im[o]=(16,14,24)
    bonep(vb,vb<0,.0014,3);bonep(sp,sp<0,.0013,4);im[ln_&(vb<0)]=(70,46,44)
    # dura lines
    o=(np.abs(dc)<.9/S)&(Y<YF)&(Y>.080);im[o]=(236,214,190);o=(dc>.9/S)&(dc<2.1/S)&(Y<YF)&(Y>.08);im[o]=(60,20,34)
    # pituitary
    j=poly([(.0190,.8088),(.0355,.8088),(.0338,.8010),(.0285,.7985),(.0228,.8005)],Z,Y,S,z0,yt)&~bone;im[j]=(104,44,58)
    j=np.hypot((Z-.0285)/.0052,(Y-.8035)/.0036)<1;pt=rmp(np.clip(.62+.3*((.0285-Z)/.006+(Y-.8035)/.005)*.5,0,.99),CTX,.7);im[j]=pt[j]
    # ---- fluid space and cord
    fl=(cav|can);cr=cordr(Y);cd=np.abs(Z-cz)<cr;cd&=(Y<YF+.0065)&(Y>TIP-.002);u=(Z-cz)/np.maximum(cr,1e-5);cv=np.clip(.74-.34*u**2-.16*u+.05*smn(h,w,(4*k,.8*k),8),0,.99);cim=rmp(cv,STM,.8);inn=cd&(np.abs(u+.05)<.26*np.clip((.748-Y)/.012,0,1))&(cr>.003);ci=rmp(cv-.14,hx('3c1c1c 6a3a30 946050 b88870 d4ac90 e8ceb0'),.8);cim[inn]=ci[inn]
    # nerve roots below the end of the cord
    tail=np.zeros((h,w),bool);th=np.zeros((h,w))
    for i,o_ in enumerate((-.62,-.38,-.12,.14,.40,.66)):
        zz=cz+hw*o_*np.clip((TIP+.03-Y)/.05,0.12,1)*(.86+.10*np.sin(Y*55+i*1.9));q=(np.abs(Z-zz)<.00085)&(Y<TIP+.02)&(Y>.10+.012*(i%3));tail|=q;th=np.where(q,.72-.5*(Z-zz)/.0009*.4+.04*i%.1,th)
    ta=rmp(th,STM,.7)
    # medulla end joins the cord: extend the brain stem sprite down
    bim=d['im'].copy();
    # light up: outlines of brain on fluid
    out=dict(S=S,z0=z0,yt=yt,w=w,h=h,im=im,cav=cav,can=can,fl=fl,bim=bim,bm=bm&~base,cls=cls,cord=cd,cim=cim,tail=tail&can&~cd,tim=ta,bone=bone,base=base,Z=Z.astype(np.float32),Y=Y.astype(np.float32),vb=(vb<0),sp=(sp<0),ds=ds.astype(np.float32));print('done',time.time()-t0,flush=True);return out
if __name__=='__main__':
    import shutil
    for f in('skinp.glb','tunic.glb'):
        if not os.path.exists(D+f):shutil.copy('/home/claude/px/vid/pe/a/'+f,D+f)
    if 'long' in sys.argv:pickle.dump(build(1350.,-.240,.935,568,1200),open(D+'long.pkl','wb'))
    if 'hole' in sys.argv:pickle.dump(build(3000.,-.066,.892,320,616),open(D+'hole.pkl','wb'))
