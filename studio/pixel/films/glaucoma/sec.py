"""Cross-section of the FRONT of the eye, painted from real proportions in millimetres.
z = depth (0 = front of cornea, grows to the right), y = height (up +). All shapes are functions of mm so any zoom can be painted."""
import os,sys;os.chdir('/home/claude/px');sys.path.insert(0,'/home/claude/px')
from art import *
import cv2
W,H=300,520
RR=5.86                                   # iris root radius
def cin(r):  return 7.25-np.sqrt(np.clip(6.70**2-r*r,.01,None))       # inner cornea depth at radius r
def cout(r): return 7.80-np.sqrt(np.clip(7.80**2-r*r,.01,None))
class Eye:
    """rp pupil radius, lz front pole of lens, bow = forward bowing, bunch 0..1 = piled up at the root (plugs), hole 0..1 iridotomy"""
    def __init__(s,rp=1.5,lz=2.9,bow=.42,bunch=0.,hole=0.):s.rp,s.lz,s.bow,s.bunch,s.hole=rp,lz,bow,bunch,hole
    def lf(s,r):return s.lz+1.65*(1-np.sqrt(np.clip(1-(r/4.6)**2,0,1)))
    def th(s,r):
        u=np.clip((RR-r)/(RR-s.rp),0,1);k=(4.4/(RR-s.rp))**.85
        return (.16+.30*np.sin(np.pi*np.clip(u*.92+.06,0,1))**.7+.10*np.exp(-((u-.72)/.09)**2))*k*(1-.0*u)
    def mid(s,r):
        u=np.clip((RR-r)/(RR-s.rp),0,1);zm=s.lf(s.rp)-.34-.5*s.th(np.float64(s.rp+.3));return 4.22+(zm-4.22)*u**.9-s.bow*np.sin(np.pi*u)
    def fr(s,r):
        u=np.clip((RR-r)/(RR-s.rp),0,1);f=s.mid(r)-.5*s.th(r)+.030*np.sin(r*9+1)*(.4+s.bunch)
        f=f-s.bunch*(.95*np.exp(-((r-5.25)/.55)**2)+.22*np.exp(-((r-4.3)/.35)**2));return np.maximum(f,cin(r)+.004)
    def bk(s,r):return s.mid(r)+.5*s.th(r)-s.bunch*.16*np.exp(-((r-5.2)/.6)**2)
    def path(s,n=90,hole=False):
        """aqueous route in (z,r): ciliary process -> behind iris -> pupil -> front chamber -> meshwork -> canal -> vein"""
        P=[(5.05,5.12),(4.62,5.0)]
        if hole:
            rh=4.75;P+=[(float(s.bk(rh))+.16,rh),(float(s.mid(rh)),rh),(float(s.fr(rh))-.16,rh+.03)]
        else:
            for r in np.linspace(4.6,s.rp+.25,7):P.append((float(max(.5*(s.bk(r)+s.lf(r)),s.bk(r)+.10)),r))
            P+=[(float(s.lf(s.rp))-.20,s.rp-.10),(float(s.mid(s.rp))-.05,s.rp-.34),(float(s.fr(s.rp+.2))-.38,s.rp-.10)]
        r0=4.95 if hole else s.rp+.5
        for r in np.linspace(r0,5.45,5):P.append((float(.5*(s.fr(r)+cin(r))),r))
        P+=[(3.72,5.68),(3.52,5.98),(3.38,6.28),(3.24,6.62),(3.90,7.30),(4.60,7.72)]
        P=np.array(P);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];q=np.linspace(0,d[-1],n);return np.stack([np.interp(q,d,P[:,0]),np.interp(q,d,P[:,1])],1)
AIR,COR,SCL,AC,PC,IRI,LEN,CIL,PRO,ZON,VIT,TM,CAN,VEI,HOL=range(15)
PAL={COR:hx('1c3a58 2c5a80 457fa6 66a3c4 8fc3dc b9e0ee dff4fa ffffff'),
 SCL:hx('5a4448 7e686a a48e8c c4b0aa dccbc0 eee2d6 f8f2e8 ffffff'),
 AC:hx('082a3c 0d3f56 145670 1e6e8a 2c88a4 42a4bc'),PC:hx('062030 0a3144 104358 18566e 226a84 30819a'),
 IRI:hx('260e08 4a200c 743814 9c5420 c07430 dc9846 f2bc68 ffdc9a fff4d0'),
 LEN:hx('5e5236 80724c a2946a beb286 d4caa2 e6dfc0 f5f1de ffffff'),
 CIL:hx('30080e 541420 7c2430 a43c42 c65c58 de8674 f0b29a ffdcc8'),
 PRO:hx('1e080c 401218 6a2028 963a3a be5e52 dc8a72 f2b89c ffe4d0'),
 VIT:hx('0c0a1e 14122e 1d1a40 282452 363066'),TM:hx('3a2410 644016 94662a c0924a e2be7a faeab8'),CAN:hx('0c1c4a 16347c 2856b0 4a82d8 84b4f2'),VEI:hx('0e1440 1c2a70 3048a0 5472cc 8ea8ea')}
PAL[HOL]=hx('120604 1e0c08 2c140c 3a1c12');PAL[ZON]=PAL[VIT];PAL[AIR]=hx('07090f 0b0f18 111724 19212f')
def paint(e,s,ox,oy,seed=0,haze=0.,red=0.,w=W,h=H):
    """returns (rgb, label map). screen x = ox + z*s ; screen y = oy - y*s"""
    Yp,Xp=np.mgrid[0:h,0:w].astype(float);Z=(Xp-ox)/s;Y=(oy-Yp)/s;R=np.abs(Y);up=Y>0
    lab=np.full((h,w),VIT);co=cout(R);ci=cin(R);inR=R<6.55
    rc=np.sqrt(np.clip(7.8**2-(Z-7.8)**2,0,None));rs=np.sqrt(np.clip(12.**2-(Z-13.1)**2,0,None));kk=np.clip((Z-2.3)/1.5,0,1);kk=kk*kk*(3-2*kk);outer=(Z>0)&(R<rc*(1-kk)+rs*kk)
    fr,bk=e.fr(R),e.bk(R);lf=e.lf(R);lens=np.where(Z<e.lz+1.65,((Z-e.lz-1.65)/1.65)**2+(R/4.6)**2<1,((Z-e.lz-1.65)/2.5)**2+(R/4.6)**2<1)
    rin=np.minimum(np.sqrt(np.clip(11.3**2-(Z-13.1)**2,0,None)),5.95+(Z-4.0)*1.12);cib=5.72+(Z-4.12)*.60
    chamber=(Z-7.25)**2+R*R<6.70**2
    front=Z<4.05
    lab[(Z>e.lz)&(R<8)]=VIT
    lab[chamber&(Z<fr+.02)&(R<RR)]=AC
    zb=e.lz+1.55+np.clip(R-4.5,-.4,3)*.62;lab[(Z>=fr)&(Z<zb)&(R<6.1)&(Z>e.lz-.6)]=PC
    zon=(Z>=zb)&(Z>bk)&(R>4.3)&(R<6.6)&(Z>4.3)&(Z<6.6);lab[zon&(R<cib)]=ZON
    lab[lens]=LEN
    iri=(R<=RR+.18)&(R>=e.rp)&(Z>fr)&(Z<bk)
    # rounded pupil margin
    rm=e.rp+.5*e.th(np.float64(e.rp+.3));zm=float(e.mid(rm));iri&=~((R<rm)&((R-rm)**2+(Z-zm)**2>(.5*(e.bk(rm)-e.fr(rm)))**2))
    lab[iri]=IRI
    cil=(Z>4.02)&(R>=cib)&(R<rin)&outer;lab[cil]=CIL
    n1=noise(h,w,max(.8,s*.05),seed+3)
    for i,(pz,pr,qz,qr,tr_) in enumerate(((4.66,6.05,4.72,5.40,.13),(4.98,6.2,5.02,5.22,.155),(5.36,6.45,5.34,5.38,.16),(5.74,6.65,5.66,5.58,.155),(6.12,6.9,6.02,5.85,.15),(6.5,7.1,6.4,6.15,.14))):
        d,u=polyd(Z,R,[(pz,pr),((pz+qz)/2+.05*(-1)**i,(pr+qr)/2),(qz,qr)]);lab[(d<tr_*(1+.16*np.sin(u*14+i)+.05*n1)*(.75+.5*u))&(lab!=IRI)&(lab!=LEN)]=PRO
    wall=outer&~chamber&((Z<4.03)|(R>=rin));lab[wall]=SCL
    dl=Z-(2.55+.35*np.clip((R-5.3)/1.0,-1,1)*0);cornea=wall&(Z<3.6)&(R-5.45<(2.9-Z)*.9-.05);lab[cornea]=COR
    # meshwork, canal, collector, vein
    cz,cr=Z-7.25,R;rho=np.hypot(cz,cr);an=np.degrees(np.arctan2(cr,-cz));tm=(rho>6.70)&(rho<6.70+.20*np.clip((an-54.0)/3,0,1)*np.clip((62.2-an)/1.2,0,1)+.0)&(an>54)&(an<62.4)&wall;lab[tm]=TM
    a0=np.radians(58.6);can=((rho-6.99)/.078)**2+((an-58.6)/2.15)**2<1;lab[can&wall]=CAN
    d,_=polyd(Z,R,[(3.52,6.03),(3.38,6.28),(3.20,6.52)]);lab[(d<.05)&wall]=CAN
    d,_=polyd(Z,R,[(4.6,7.72),(3.9,7.30),(3.30,6.70),(2.95,6.36),(2.62,6.02)]);lab[(d<.075)&outer]=VEI
    lab[~outer]=AIR
    if e.hole>0:
        k=(lab==IRI)&up&(np.abs(R-4.75-.10*(Z-e.mid(4.75)))<.15*e.hole);lab[k]=HOL
    # ---- bevel light from upper left on every part
    im=np.zeros((h,w,3),np.uint8);L=np.array([-.62,-.78]);n2=noise(h,w,max(.7,s*.02),seed+5);n3=noise(h,w,max(2.,s*.16),seed+6)
    def bevel(m,wd):
        d=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,5);dd=cv2.GaussianBlur(np.minimum(d,wd*2.5),(0,0),max(.8,wd*.3));gy,gx=np.gradient(dd);return -(gx*L[0]+gy*L[1])*-1*np.exp(-d/wd),d
    def put_(m,v,k,dz=.75):
        if m.any():im[m]=ramp(np.clip(v,0,.999),PAL[k],dz)[m]
    depth=rho-6.70
    m=lab==AIR;put_(m,.35+.12*n3+.25*np.exp(-((Xp-10)**2+(Yp-oy)**2)/(2*(s*4.2)**2)),AIR,.9)
    # cornea: lamellae follow the curve
    m=lab==COR;b,d=bevel(m,s*.12);t=np.clip((co-Z)/(co-ci+1e-6),0,1);lam=np.sin(t*2*np.pi*(5 if s<50 else 9)+n3*1.1);v=.50+.34*b+.09*lam+.05*n2-.10*np.abs(Y/6)+.10*np.exp(-((Y-2.2)/1.7)**2)
    put_(m,v+haze*(.10+.10*n3),COR)
    ep=m&(np.hypot(Z-7.8,R)>7.8-.085);ang=np.degrees(np.arctan2(Y,7.8-Z));q=(ang*7.8*np.pi/180/(.16 if s<50 else .11))%1;ec=hx('7a3a4a b4606a dc8e8a f6c0ae ffe8d8');im[ep]=ec[np.clip((3.2-2.2*np.hypot(Z-7.8,R)[ep]*0+1.2*n2[ep]*.4),1,4).astype(int)];im[ep&(q<(.22 if s<50 else .12))]=ec[0]
    en=m&(rho<6.70+.055);im[en]=(150,206,214);im[en&(((ang*6.7*np.pi/180/(.15 if s<50 else .09))%1)<.3)]=(44,92,112)
    # sclera
    m=lab==SCL;b,d=bevel(m,s*.14);v=.60+.30*b+.09*np.sin((np.hypot(Z-13.1,R)*(9 if s<50 else 14)+n3*.8)*2)+.05*n2-.12*np.clip((R-6.2)/2,0,1);put_(m,v,SCL)
    cj=m&(np.hypot(Z-13.1,R)>12-.13);v=.62+.1*n2+.25*b;cp=hx('6a2230 963a44 c06462 de948a f4c2b2 ffe6da');im[cj]=ramp(np.clip(v-.25*red,0,.99),cp,.8)[cj]
    # chambers
    m=lab==AC;b,d=bevel(m,s*.3);g=np.exp(-((Z-1.4)**2+(Y-1.6)**2)/3.);put_(m,.34+.10*n3+.34*g-.25*np.exp(-d/(s*.10)),AC,1.)
    m=lab==PC;b,d=bevel(m,s*.2);put_(m,.42+.10*n3-.25*np.exp(-d/(s*.07)),PC,1.)
    m=(lab==VIT)|(lab==ZON);put_(m,.42+.13*n3+.10*np.sin(Z*3+Y*.7+n3),VIT,1.)
    r_=np.random.default_rng(7)
    for i in range(14):
        y0=r_.uniform(-7,7);p=bez([(6.4,y0*.6),(8,y0*.8+r_.uniform(-1,1)),(10,y0+r_.uniform(-1,1))],10);d,_=polyd(Z,Y,p);k=(d*s<.55)&(lab==VIT)&((Xp.astype(int)+i)%3>0);im[k]=(66,58,118)
    # zonules: fan from processes to lens equator
    for sg in(1,-1):
        for i,(a,b_) in enumerate((((4.75,5.6),(4.22,4.30)),((5.0,5.4),(4.34,4.44)),((5.2,5.5),(4.46,4.54)),((5.5,5.6),(4.60,4.58)),((5.8,5.8),(4.78,4.55)),((6.1,6.0),(4.95,4.50)),((6.4,6.2),(5.15,4.42)))):
            oz=e.lz-2.9;d,_=polyd(Z,Y,[(a[0],sg*a[1]),(b_[0]+oz,sg*b_[1])]);k=(d*s<(.62 if s<50 else 1.2))&np.isin(lab,(ZON,VIT,PC));im[k]=(168,176,206);k&=(d*s<.6)&(s>50);im[k]=(236,240,252)
    # lens: onion layers, capsule, core
    m=lab==LEN;b,d=bevel(m,s*.45);zz=np.where(Z<e.lz+1.65,(Z-e.lz-1.65)/1.65,(Z-e.lz-1.65)/2.5);q=np.sqrt(np.clip(zz**2+(R/4.6)**2,0,1));v=.46+.40*b+.030*np.sin(q*(40 if s<50 else 90)+n3*.5)+.03*n2+.10*(q<.45)-.20*np.clip((Y*-1+zz*2)/7,-.4,1)
    g=np.exp(-(((Z-e.lz-.75-.10*(Y-1.9)**2)/.16)**2+((Y-1.9)/1.0)**2));put_(m,v+.55*g,LEN);cap=m&(d<max(1.6,s*.05));im[cap]=(250,232,186);im[m&(d<max(2.6,s*.1))&(d>=max(1.6,s*.05))]=(166,126,66)
    # ciliary body + processes
    m=lab==CIL;b,d=bevel(m,s*.2);put_(m,.42+.32*b+.14*np.sin((R-.62*Z)*(16 if s<50 else 26)+n3*1.6)+.06*n2,CIL)
    m=lab==PRO;b,d=bevel(m,s*.09);put_(m,.46+.55*b+.07*n2,PRO);k=m&(d<max(1.2,s*.022));im[k]=(92,30,34)
    # iris
    m=lab==IRI;b,d=bevel(m,s*.13);u=np.clip((RR-R)/(RR-e.rp),0,1);t=np.clip((Z-fr)/(bk-fr+1e-6),0,1)
    v=.60+.42*b+.13*np.sin((R-Z*.35)*(26 if s>50 else 15)+n3*1.2)*(1-.6*t)+.05*n3+.05*n2-.26*t;cr=(np.sin(u*31+1.3)+.6*n3>1.05)&(t>.10)&(t<.45);v=v-.25*cr;put_(m,v,IRI)
    k=m&(t>(.80 if s<50 else .84));im[k]=(20,8,10);k=m&(t>.72)&(t<=.80);im[k]=(116,46,44)
    sp=m&(((Z-(e.bk(R)-.30*(e.bk(R)-e.fr(R))))/.075)**2+((R-e.rp-.42)/.30)**2<1);im[sp]=ramp(np.clip(.6+.12*np.sin(R*60)+.3*b,0,.99),hx('7a2a34 a84a4c d07a70 f0b09c'),.7)[sp]
    m=lab==HOL;put_(m,.5+.2*n2,HOL)
    # drain
    m=lab==TM;x_=an*6.8*np.pi/180;gx=(x_*(16 if s<50 else 11)+(rho-6.7)*9)%1;gy_=((rho-6.7)*(14 if s<50 else 17)+x_*3)%1;b,d=bevel(m,s*.08);put_(m,.62+.3*b+.06*n2,TM);hol=m&((gx-.5)**2+(gy_-.5)**2<.105);im[hol]=(52,30,14)
    for k_ in(CAN,VEI):
        m=lab==k_;b,d=bevel(m,s*.05);put_(m,.50+.5*b+.05*n2,k_)
    # outlines where parts meet
    grp=lab.copy();grp[grp==ZON]=VIT;grp[(grp==PC)]=AC;vb=(grp==VIT)|(grp==AC);o=np.zeros((h,w),bool)
    for dy,dx in((0,1),(1,0)):
        q=np.roll(grp,(dy,dx),(0,1));o|=(q!=grp)
    o[0]=o[:,0]=False
    o&=~(vb&np.roll(vb,1,1)&np.roll(vb,1,0));soft=np.isin(grp,(COR,SCL))&np.isin(np.roll(grp,1,1),(COR,SCL))&np.isin(np.roll(grp,1,0),(COR,SCL));o&=~soft
    im[o]=(20,3,10)
    if s>50:
        o2=cv2.dilate(o.astype(np.uint8),np.ones((2,2)))>0;im[o2]=(20,3,10)
    if haze>0:
        k=(lab==COR)&(np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]<haze*.45);im[k]=(im[k]*.45+np.array([206,216,220])*.55).astype(np.uint8)
    return im,lab
if __name__=='__main__':
    import time
    t=time.time();a,_=paint(Eye(1.5,2.9,.42),30,52,240);print(time.time()-t)
    b,_=paint(Eye(2.9,2.9,.62,1.),30,52,240);c,_=paint(Eye(1.5,2.9,.42),92,-175,745);d,_=paint(Eye(2.9,2.9,.62,1.),92,-175,745);f,_=paint(Eye(1.5,3.5,.05),92,-175,745)
    o=np.concatenate([a,b,c,d,f],1);cv2.imwrite('/tmp/gl/sec.png',cv2.resize(o[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
