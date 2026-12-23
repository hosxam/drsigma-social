"""coronal cut of the throat seen from the front, painted by hand in millimetres. x + = HIS left (viewer right), y up, 0 = top of the tongue base"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
from scipy.ndimage import gaussian_filter as gf, distance_transform_edt as edt
def crv(P,n=8,closed=True):
    P=np.array(P,float);N=len(P);o=[]
    for i in range(N if closed else N-1):
        a,b,c,d=(P[(i-1)%N],P[i],P[(i+1)%N],P[(i+2)%N]) if closed else (P[max(i-1,0)],P[i],P[i+1],P[min(i+2,N-1)])
        for j in range(n):t=j/n;o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not closed:o.append(P[-1])
    return np.array(o)
PAL=dict(bg=hx('04161c 082630 0e3a46 16505c 226a74 34868c'),skin=hx('4e2018 763828 9a5438 b87048 d08c60 e2a87e f0c29c'),fat=hx('6a4410 94661c b88a30 d6ac4c ecc870 f8e098 fff2c4'),flesh=hx('2a0a16 44101e 641a28 842a32 a23e40 be5a50 d67a68 eaa088'),
 mus=hx('30081a 541226 7c2236 a03a48 c0585e d87c7a eaa29a f8c8bc'),tong=hx('3a0810 5e121a 861f26 aa3230 c84c40 e06a56 f29078 fcb8a0 ffdcca'),muc=hx('4a101e 741e30 9c3444 be5058 d8746e ea9c8c f8c4b0 ffe4d6'),bone=hx('54422a 7c6844 a08c62 c0ae84 dccda6 efe4c6 fbf6e2'),canc=hx('6a3420 8e5434 ae7850 caa078 e0c4a0 f0dec2'),
 cart=hx('24405a 3c627e 5c86a0 84aabe acc8d6 d0e2ea f0f8fa'),lum=hx('05030c 0c0716 170c24 241432 341e40'),back=hx('200816 380e20 54182c 722838 903c46 ac5654 c4746a'),vein=hx('0a0c26 141a42 212c64 304488 4662a8 6484c2 88a6d6 c0d4ec'),art=hx('24060c 460c14 74161c a0242a c43a38 de5a4e ee806c fcb89e'),
 gland=hx('4a2410 744020 9c6236 be8450 d8a46c ecc48c fae0b0'),node=hx('2a1230 48204a 6c3464 90507c b07294 cc98ac e6c0c4 fae4de'),tons=hx('5a1626 86283a ae4450 ce6864 e48e80 f4b6a0 ffdcc8'),cordp=hx('a88a84 dcc8bc f4ece0 fffaf2 ffffff'),tum=hx('2c1038 4c1c50 70306a 944a80 b46a92 d092a6 ecc2c0 fff0e4'))
TL=np.tile(B8+.5,(66,38))[:H,:W];INK=(20,3,10)
class Sec:
    def __init__(s,S,cx,cy,seed=1):
        s.S,s.cx,s.cy=S,cx,cy;s.U=(X_-150)/S+cx;s.V=cy-(Y_-260)/S;k=S/2.4;s.n1=noise(H,W,1.1,seed);s.n2=noise(H,W,2.6*k,seed+1);s.n3=noise(H,W,7*k,seed+2)
    def p(s,u,v):return (150+(u-s.cx)*s.S,260-(v-s.cy)*s.S)
    def mask(s,Q):Q=np.array(Q,float);x,y=s.p(Q[:,0],Q[:,1]);m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.round(np.stack([x,y],1)*8).astype(np.int32)],1,shift=3);return m>0
    def lay(s,im,m,pal,bev=3.,base=.5,amp=.30,tex=0.,line=INK):
        if not m.any():return
        pal=PAL[pal] if isinstance(pal,str) else pal;ys,xs=np.nonzero(m);y0,y1,x0,x1=max(0,ys.min()-3),min(H,ys.max()+4),max(0,xs.min()-3),min(W,xs.max()+4);sl=(slice(y0,y1),slice(x0,x1));k=m[sl];b=bev*s.S
        d=edt(np.pad(k,1,mode='edge'))[1:-1,1:-1];h=gf(np.minimum(d,b)**.8,1.1+.2*s.S/2.4)*(7/max(b,1))**.55;gy,gx=np.gradient(h);v=base+amp*(gx*.55+gy*.83)+(tex[sl] if isinstance(tex,np.ndarray) else tex);q=ramp(np.clip(v,0,.99),pal,.75);im[sl][k]=q[k]
        if line is not None:e=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k;im[sl][e]=line
mir=lambda Q:[(-a,b) for a,b in Q]
NODE=(45.5,-21.);TUM=(10.5,-2.2)
ROUTE=crv([(45,-19),(43,-11),(39,-1),(34.5,8),(30.5,9),(27.5,2),(23,-6.5),(17,-8.5),(12.5,-5.5)],14,False)      # node -> beside the tonsil -> back of the tongue
SIDE=[crv([(30.5,9),(29,17),(25,20)],8,False),crv([(39,-1),(43,14),(40,30),(33,38)],8,False),crv([(17,-8.5),(4,-10),(-6,-7)],8,False)]
SKIN=[(-70,120),(-72,60),(-71,30),(-68,8),(-61,-9),(-56,-20),(-55,-45),(-57,-80),(-64,-105),(-84,-122),(-120,-130),(-120,-190),(120,-190),(120,-130),(84,-122),(64,-105),(57,-80),(56.5,-48),(61,-34),(63.5,-22),(61.5,-10),(67,6),(71,30),(72,60),(70,120)]
def paint(S,cx,cy,seed=1,tum=1.,big=1.):
    s=Sec(S,cx,cy,seed);U,V=s.U,s.V;im=ramp(np.clip(.34+.08*s.n3+.2*np.exp(-((X_-150)**2+(Y_-220)**2)/2/150**2),0,.99),PAL['bg'],.9)
    sk=SKIN if big>.5 else [((x if not(20<x<64 and -50<y<-8) else np.interp(y,[-50,-20,-8],[55.5,56,62])),y) for x,y in SKIN]
    m=s.mask(crv(sk,7));o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)),iterations=2)>0;im[o]=INK;d=edt(np.pad(m,1,mode='edge'))[1:-1,1:-1]/S;s.lay(im,m,'skin',2,.56,.3,.04*s.n1,None)
    f=m&(d>2.);s.lay(im,f,'fat',2,.50,.22,.10*np.sin(U*3.1+s.n2*2)*np.sin(V*3.3+s.n2*2.3)+.04*s.n1,(96,34,24));f=m&(d>5.2);s.lay(im,f,'flesh',4,.40,.14,.07*np.sin((V+U*.25)*2.2+s.n2*1.4)+.05*s.n2,(84,14,20))
    fib=lambda a,fr=2.6:.10*np.sin((U*math.cos(a)+V*math.sin(a))*fr+s.n2*1.1)
    def two(Q,*a,**k):s.lay(im,s.mask(crv(Q,7)),*a,**k);s.lay(im,s.mask(crv(mir(Q),7)),*a,**k)
    # skull floor / nose above
    s.lay(im,s.mask(crv([(-26,130),(-26,62),(-20,52),(0,49),(20,52),(26,62),(26,130)],6)),'lum',4,.4,-.2,.05*s.n2,(110,26,40));s.lay(im,s.mask(crv([(-2,130),(-1.6,56),(1.6,56),(2,130)],5)),'muc',1.5,.55,.3)
    for q in([(23,86),(12,82),(7,72),(12,64),(18,70),(23,72)],[(24,110),(13,106),(8,98),(13,92),(20,96),(24,98)]):two(q,'muc',3,.52,.32,.05*s.n2)
    # muscles that close the jaw, jaw bone, glands
    two([(66,72),(68,40),(64,10),(58,-6),(52,-5),(52,30),(54,72)],'mus',4,.48,.26,fib(.15));two([(42,66),(43,30),(41,2),(38,-6),(33,6),(31,34),(30,60)],'mus',4,.46,.26,fib(-.12))
    J=[(52.5,90),(53,40),(51,8),(47.5,-6),(42.5,-7.5),(41,2),(43,30),(43.5,90)];two(J,'bone',2,.62,.26,.04*s.n1)
    jm=s.mask(crv(J,7))|s.mask(crv(mir(J),7));sp=gf(np.random.default_rng(3).standard_normal((H,W)),.9);jd=jm&(edt(jm)/S>1.7);s.lay(im,jd,'canc',1.5,.62,.14,.10*(s.n1>1.)-.13*(sp>.30),None)
    # neck: long side muscle, great vessels
    M_=[(58,-2),(60,-14),(56,-44),(50,-80),(38,-118),(24,-140),(14,-140),(28,-112),(40,-78),(47,-44),(50,-14),(52,-2)]
    if big>.5:s.lay(im,s.mask(crv(mir(M_),7)),'mus',4,.48,.28,fib(1.35,2.3));s.lay(im,s.mask(crv([(59,2),(61,-6),(61,-36),(56,-52),(50,-80),(38,-118),(24,-140),(14,-140),(28,-112),(40,-78),(49,-50),(57,-34),(57.5,-10),(54,2)],7)),'mus',3,.48,.28,fib(1.35,2.3))
    else:two(M_,'mus',4,.48,.28,fib(1.35,2.3))
    ya=np.array([18,-6,-24,-44,-70,-110,-190.]);art=lambda y:np.interp(y,ya,[31.5,31,30,29.5,27.5,25,23]);ven=lambda y:np.interp(y,ya,[37.5,37.5,36.5,38,36,33,31])
    for f_,w,pa in((ven,4.1,'vein'),(art,3.1,'art')):
        ys=np.linspace(18,-190,60);Q=[(f_(y)+w,y) for y in ys]+[(f_(y)-w,y) for y in ys[::-1]];
        for q in(Q,mir(Q)):s.lay(im,s.mask(q),pa,w*.9,.50,.34,.04*s.n1)
    two([(40,-9),(43.5,-14),(41,-24),(33,-28),(25,-24),(24,-16),(31,-10)] if big<.5 else [(36,-9),(38,-14),(35,-22),(29,-26),(23,-23),(23,-16),(29,-10)],'gland',2.4,.52,.28,.10*np.sin(U*1.9+s.n2)*np.sin(V*2.1+s.n2*1.4))
    # the throat itself: lining, then the open space; the back wall is far away and in shade
    AIR=[(-26,40),(-31,26),(-31,8),(-27,-6),(-25,-16),(-22,-30),(-17,-42),(-12,-54),(-6,-62),(-4,-66),(-6,-71),(-8.5,-82),(-8.5,-190),(8.5,-190),(8.5,-82),(6,-71),(4,-66),(6,-62),(12,-54),(17,-42),(22,-30),(25,-16),(27,-6),(31,8),(31,26),(26,40)]
    a=s.mask(crv(AIR,7));L=cv2.dilate(a.astype(np.uint8),cv2.getStructuringElement(2,(int(3.4*S)|1,)*2))>0;s.lay(im,L,'muc',1.6,.50,.32,.06*s.n2,(60,6,20));s.lay(im,a,'back',7,.34,-.22,.06*s.n2+.05*np.sin(U*.9+s.n2*.6)-.010*np.clip(-V-30,0,40),(52,8,24))
    k=a&(V<-30);im[k&(TL<np.clip((-V-30)/45,0,.9))]=(12,6,20)
    # windpipe rings, voice box cartilage cut on both sides
    for i in range(16):two([(11.2,-85-i*6.5),(13.6,-85-i*6.5),(13.8,-89-i*6.5),(11.2,-89.2-i*6.5)],'cart',1.2,.62,.3)
    two([(24.5,-30),(27,-31),(24,-52),(19.5,-68),(17,-67),(20.5,-50)],'cart',1.3,.60,.32);two([(12.5,-73),(16.5,-73),(16,-81),(12,-80.5)],'cart',1.3,.60,.32);two([(28,-25.5),(20,-24),(18.5,-27.5),(28,-29.5)],'bone',1.3,.62,.3)
    two([(17.5,-80),(23,-76),(27,-88),(25,-106),(18,-112),(15,-98)],hx('24060e 460e18 6e1a22 94302c b64a3c d06a52 e48a6c'),3,.46,.28,.06*s.n2+.05*np.sin(U*2)*np.sin(V*2.2))
    # false and true cords
    two([(17,-46),(9,-54),(6.4,-59),(8,-61),(15,-60),(19,-54)],'muc',2,.52,.32,.04*s.n2);two([(14,-62.5),(6.2,-63.5),(2.6,-65.8),(4,-68),(9,-71),(13.5,-72)],'mus',2,.50,.3);two([(8.5,-63.6),(5.5,-64),(2.4,-65.8),(3.6,-67.4),(7,-67)],'cordp',1.2,.60,.3)
    # soft palate with uvula, side arches, tonsils
    s.lay(im,s.mask(crv([(-34,46),(-18,50),(0,50.5),(18,50),(34,46),(32,37),(20,35.5),(8,33),(4,27),(2.8,19),(0,16.4),(-2.8,19),(-4,27),(-8,33),(-20,35.5),(-32,37)],7)),'muc',4,.52,.32,.05*s.n2+.03*np.sin(U*1.4+s.n2))
    two([(33,40),(24,37),(20.5,27),(22,12),(26,-2),(33,-4),(35,12),(36,30)],'mus',3,.44,.30,fib(1.45,1.8))
    T=[(31,27),(25,28.5),(19,24),(16.2,15),(17.5,5.5),(22.5,.6),(29,3),(32,14)];pt=.16*(gf(np.random.default_rng(9).standard_normal((H,W)),1.0*S/2.4*1.2)*3.0*(S/2.4)<-1.)
    two(T,'tons',4.5,.54,.34,.07*s.n2+.03*s.n1);tm=s.mask(crv(T,7))|s.mask(crv(mir(T),7));r=np.random.default_rng(5)
    for sd in(1,-1):
        for i in range(9):   # the pits that make a tonsil look like a tonsil
            u,v=sd*r.uniform(18.4,29),r.uniform(4,25);k=tm&(((U-u)/r.uniform(.45,.75))**2+((V-v)/r.uniform(.9,1.7))**2<1);im[k]=(108,26,46);k2=np.roll(np.roll(k,1,0),1,1)&~k&tm;im[k2]=(255,220,204)
    # epiglottis, seen behind and below the tongue
    s.lay(im,s.mask(crv([(-11.5,-24),(-9,-19.5),(0,-17.5),(9,-19.5),(11.5,-24),(9,-33),(4.5,-43),(0,-47),(-4.5,-43),(-9,-33)],7)),'muc',2.5,.60,.32,.04*s.n2);s.lay(im,s.mask(crv([(-8,-24.5),(0,-21.5),(8,-24.5),(6,-33),(0,-42),(-6,-33)],7)),'cart',2.5,.60,.26,.03*s.n1,(150,60,66))
    # back of the tongue: a cut dome, muscle inside, lumpy lining on top
    TG=[(-25,-13),(-23.5,-6),(-18,-.5),(-9,2.6),(0,1.8),(9,2.6),(18,-.5),(23.5,-6),(25,-13),(21,-21),(11,-25.5),(0,-24.5),(-11,-25.5),(-21,-21)];tg=s.mask(crv(TG,8));an=np.arctan2(V+34,U);s.lay(im,tg,'tong',6,.46,.30,.12*np.sin(an*30+s.n2*.8)+.05*s.n1)
    dt=edt(tg)/S;up=tg&(V>-13);rim=tg&(dt<4.4*np.clip((V+17)/9,0,1));bl=np.zeros((H,W));r=np.random.default_rng(8)
    for i in range(46):   # lingual tonsil: small round lumps with a pit
        u=r.uniform(-23,23);v=np.interp(abs(u),[0,9,18,23.5],[1.8,2.6,-.5,-6])-r.uniform(.6,4.0);R=r.uniform(1.3,2.3);dd=np.hypot(U-u,V-v)/R;q=np.clip(1-dd**2,0,1)**.5;bl=np.maximum(bl,q*(1-.55*(dd<.22)))
    gy,gx=np.gradient(gf(bl,.6)*2.2*S/2.4);kk=ramp(np.clip(.58+.42*(gx*.55+gy*.83)+.05*s.n1-.16*(bl<.1),0,.99),PAL['muc'],.7);im[rim]=kk[rim];im[tg&(V>-13)&(np.abs(dt-4.6*np.clip((V+17)/9,0,1))<.40)]=(110,20,34)
    if tum>0:tumour(s,im,tum)
    return s,im
def tumour(s,im,k=1.,lit=0.):
    """small, quiet, on HIS left side of the tongue base: a firm pale-purple mound with a rough top"""
    th=np.linspace(0,2*np.pi,26,endpoint=False);r=np.random.default_rng(6);R=1+.10*np.sin(th*3+1)+.07*np.sin(th*5)+.05*r.standard_normal(26);Q=np.stack([TUM[0]+4.9*k*R*np.cos(th),TUM[1]+(3.7*np.where(np.sin(th)>0,1.15,1.))*k*R*np.sin(th)],1);m=s.mask(crv(Q,4));q=np.zeros((H,W));r=np.random.default_rng(2)
    for i in range(34):
        a,b=r.uniform(0,6.28),r.uniform(0,1)**.6;dd=np.hypot(s.U-TUM[0]-4.6*k*b*math.cos(a),s.V-TUM[1]-3.6*k*b*math.sin(a))/r.uniform(.7,1.25);q=np.maximum(q,np.clip(1-dd**2,0,1)**.5)
    gy,gx=np.gradient(gf(q,.5)*1.9*s.S/2.4);s.lay(im,m,'tum',2.4,.50+.12*lit,.34,.34*(gx*.55+gy*.83)+.04*s.n1);return m
CAMS=dict(wide=(1.98,0,-26),mid=(4.7,24,-4),close=(8.2,17,3))
if __name__=='__main__':
    o=[]
    for n,c in CAMS.items():s,im=paint(*c);o.append(im)
    for q in o[:2]:pass
    cv2.imwrite('/home/claude/px/vid/filter/t/cor.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.8,fy=1.8,interpolation=0))
