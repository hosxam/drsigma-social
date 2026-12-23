"""coronal cut through the bad side, seen from the front. mm, x + = HIS LEFT (viewer right), y up. p pus 0..1, c clamp 0..1"""
import sys;sys.path[:0]=['/home/claude/px/vid/lockedjaw','/home/claude/px']
from kit import *
from scipy.ndimage import gaussian_filter as gf, distance_transform_edt as edt
D_='/home/claude/px/vid/lockedjaw/'
def crv(P,n=8,closed=True):
    P=np.array(P,float);N=len(P);o=[]
    for i in range(N if closed else N-1):
        a,b,c,d=(P[(i-1)%N],P[i],P[(i+1)%N],P[(i+2)%N]) if closed else (P[max(i-1,0)],P[i],P[i+1],P[min(i+2,N-1)])
        for j in range(n):t=j/n;o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not closed:o.append(P[-1])
    return np.array(o)
PAL=dict(skin=hx('522219 7e3e2a a45c3c c27a50 da9868 ecb688 f7cfa6'),fat=hx('5e3a10 8a5e1c b0862e d0ac48 e8cc6e f6e49a fff6ca'),flesh=hx('1c0a1c 30122a 48203a 602e48 7a4058 94566a b07480 cc9a9c'),
 mus=hx('2c0614 500e20 78182c a0283a c23e48 dc6058 ee8a74 fab89c'),hot=hx('4a0a06 841608 bc2e0c e65016 fa7c26 ffa848 ffd07a ffeeb8'),muc=hx('5a1426 86263a ae4250 ce6664 e68c80 f4b2a0 ffd6c4 ffeede'),bone=hx('54422a 7c6844 a08c62 c0ae84 dccda6 efe4c6 fbf6e2'),canc=hx('6a3420 8e5434 ae7850 caa078 e0c4a0 f0dec2'),
 lum=hx('040614 081024 0e1a36 162848 20385c'),tons=hx('54101e 84202e b03a42 d25a56 ea8272 f8ac96 ffd6c2'),pus=hx('6e6a1c 98942e bebc4c d8d870 eaec98 f6f6c0 fffee4'),wall=hx('5a1420 8c2830 b84c40 d87c56 eeac7c fcd6a8 fff2d4'),tong=hx('3a0a1c 641630 8e2a44 b2465a ce6874 e48e90 f4b6b0 ffdcd2'),gland=hx('4a2410 744020 9c6236 be8450 d8a46c ecc48c fae0b0'))
INK=(18,4,14);TL=np.tile(B8+.5,(66,38))[:H,:W]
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
def pocket(p,g=0.):
    """outline of the pus pocket: above and beside the tonsil"""
    k=p**.6;cx,cy=lp(24.5,21.,k),lp(17.5,14.5,k);rx,ry=lp(1.2,10.4,k),lp(2.4,15.0,k);a=np.linspace(0,2*np.pi,40,endpoint=False);r=1+.05*np.sin(3*a+1)+.035*np.sin(5*a+2);return np.stack([cx+rx*r*np.cos(a)-.10*k*(ry*np.sin(a)),cy+ry*r*np.sin(a)],1)
def paint(p=0.,c=0.,S=4.3,cx=20.,cy=9.,seed=1):
    s=Sec(S,cx,cy,seed);U,V=s.U,s.V;im=np.zeros((H,W,3),np.uint8);fib=lambda a,fr=2.6,am=.12:am*np.sin((U*math.cos(a)+V*math.sin(a))*fr+s.n2*1.1)
    j=c*5.5                          # jaw rides up as the muscle clamps
    hot=lambda b:np.array([np.clip((1-b)*np.array(q0)+b*np.array(q1),0,255) for q0,q1 in zip(PAL['mus'],PAL['hot'])]).astype(np.uint8)
    im[:]=ramp(np.clip(.45+.05*s.n2+.10*np.sin((V+U*.25)*1.3+s.n2*1.4)*.6,0,.99),PAL['flesh'],.9)
    k=U>58;f=ramp(np.clip(.52+.13*np.sin(U*2.1+s.n2*2)*np.sin(V*2.2+s.n2*2.3)+.04*s.n1,0,.99),PAL['fat'],.8);im[k]=f[k]
    # roof: bone
    s.lay(im,s.mask(crv([(20,66),(30,60),(44,61),(60,64),(90,62),(90,110),(10,110),(14,80)],6)),'bone',3,.60,.28,.04*s.n1);m=s.mask(crv([(24,72),(34,65),(60,69),(90,68),(90,110),(18,110)],6));s.lay(im,m,'canc',1.5,.55,.14,.12*(s.n1>1.)-.15*(gf(np.random.default_rng(3).standard_normal((H,W)),1.3)>.17),None)
    # outer chewing muscle, jaw, inner chewing muscle
    b2=1.4*c;s.lay(im,s.mask(crv([(60+b2,58),(64+b2*2,40),(66+b2*2,20),(63+b2,0+j),(56,-16+j),(53,-14+j),(54,20),(54,58)],7)),'mus',4,.50,.28,fib(.12))
    J=[(45.5,96),(45,58),(45.5,30+j),(44,8+j),(40,-10+j),(40.5,-20+j),(46,-24+j),(52,-18+j),(54,0+j),(54.5,30+j),(54,58),(54.5,96)];jm=s.mask(crv(J,7));s.lay(im,jm,'bone',2,.62,.28,.04*s.n1);jd=jm&(edt(np.pad(jm,1,mode='edge'))[1:-1,1:-1]/S>1.7);s.lay(im,jd,'canc',1.5,.60,.14,.12*(s.n1>1.)-.16*(gf(np.random.default_rng(5).standard_normal((H,W)),1.3)>.17),None)
    s.lay(im,s.mask(crv([(44.8,8+j),(47.5,9+j),(47.5,5+j),(44.6,4+j)],6)),'fat',1,.6,.3)
    b=3.0*c;PT=[(37.5-b*.2,58-2*c),(42,57-2*c),(44,42),(44.3,24+j*.5),(43,6+j),(39.8,-12+j),(36.5,-8+j),(33.6-b*.7,10+j*.6),(32.6-b,28),(33.5-b*.6,44)]
    s.lay(im,s.mask(crv(PT,8)),hot(c),4,.50+.08*c,.30,fib(-.16,2.6+.7*c,.13+.05*c))
    # great vessels are behind this plane; gland below
    s.lay(im,s.mask(crv([(24,-22),(32,-18),(38,-22),(38,-34),(30,-40),(22,-34)],7)),'gland',2.4,.52,.28,.10*np.sin(U*1.9+s.n2)*np.sin(V*2.1+s.n2*1.4))
    # airway
    q=p**.6;AIR=[(-60,50),(-10,50),(6,47),(14,40),(17,30),(18,16),(18,2),(15,-9),(-60,-9)];a=s.mask(crv(AIR,6));NA=s.mask([(-60,100),(-60,58),(4,57),(13,64),(14,100)])
    for am in(a,NA):
        L=cv2.dilate(am.astype(np.uint8),cv2.getStructuringElement(2,(int(4.6*S)|1,)*2))>0;s.lay(im,L&~NA if am is a else L,'muc',2,.50,.30,.05*s.n2)
    for am in(a,NA):s.lay(im,am,'lum',9,.42,-.16,.05*s.n2+.04*np.sin(V*.5+s.n2*.5))
    # thin throat muscle, pushed outwards by the pocket
    pk_=pocket(p);w=lambda y:26.0+max(0,(np.interp(y,pk_[:,1][np.argsort(pk_[:,1])],pk_[:,0][np.argsort(pk_[:,1])]) if 0 else 0));ys=np.linspace(46,-14,26);cxp,cyp=pk_.mean(0);rx=(pk_[:,0].max()-pk_[:,0].min())/2;ry=(pk_[:,1].max()-pk_[:,1].min())/2
    xs=np.array([max(25.2,cxp+(rx+2.2)*math.sqrt(max(0,1-((y-cyp)/(ry+2.2))**2))-.10*q*(y-cyp) if abs(y-cyp)<ry+2.2 else 0) for y in ys]);xs=gf(xs,1.5,mode='nearest')
    Q=[(x,y) for x,y in zip(xs,ys)]+[(x+3.0,y) for x,y in zip(xs[::-1],ys[::-1])];s.lay(im,s.mask(Q),'mus',1.4,.46,.30,fib(1.5,2.6))
    # soft palate and the tag (uvula)
    ux,rt=-12.0*q,-4.*q;bulge=6.5*q
    PL=[(27,49),(12,53),(0,54),(-12,53),(-60,52),(-60,42),(-14,42.5),(rt-6.0,40),(rt-4.6+ux*.35,33),(ux-3.2,26),(ux-2.6,20),(ux+.3,17.4),(ux+3.2,20),(ux+3.2,26),(rt+4.8+ux*.35,33),(rt+7,39-bulge*.2),(15-3*q,38-bulge),(24,38-bulge*1.2)]
    s.lay(im,s.mask(crv(PL,7)),'muc',4,.54,.32,.05*s.n2+.03*np.sin(U*1.4+s.n2))
    # tonsil
    r=np.random.default_rng(9);tx,ty,an=lp(18.5,4.5,q),lp(11.5,7.0,q),-.30*q;rx_,ry_=7.4,11.6;a_=np.linspace(0,2*np.pi,60,endpoint=False);rr=1+.045*np.sin(a_*9+1)+.03*np.sin(a_*14);tq=np.stack([rx_*rr*np.cos(a_),ry_*rr*np.sin(a_)],1);R=np.array([[math.cos(an),math.sin(an)],[-math.sin(an),math.cos(an)]]);TQ=tq@R+[tx,ty];tm=s.mask(TQ)
    s.lay(im,cv2.dilate(tm.astype(np.uint8),cv2.getStructuringElement(2,(int(1.6*S)|1,)*2))>0,'muc',1.2,.56,.3);s.lay(im,tm,'tons',4,.50,.32,.06*s.n2+.03*s.n1)
    lu=((U-tx)*R[0,0]+(V-ty)*R[0,1]);lv=((U-tx)*R[1,0]+(V-ty)*R[1,1])
    for i in range(16):  # follicles
        g=r.uniform(0,6.28);u,v=rx_*.72*math.sqrt(r.uniform(.05,1))*math.cos(g),ry_*.80*math.sqrt(r.uniform(.05,1))*math.sin(g);d=np.hypot((lu-u)/1.35,(lv-v)/1.6);k=tm&(d<1);im[k]=ramp(np.clip(.72-.35*d+.16*(-(lu-u)+(lv-v))*.4,0,.99),hx('8a2438 b84452 dc7470 f4a894 ffdac8'),.7)[k];k=tm&(d>=1)&(d<1.22);im[k]=(108,22,40)
    for i in range(5):   # crypts open on the inner side
        v0=-7.5+3.6*i;k=tm&(lu<-1.5-.8*(i%2))&(np.abs(lv-v0-.7*np.sin(lu*.8+i))<.42);im[k]=(50,8,24)
    # tongue, floor
    TG=[(-60,-6),(-12,-5),(0,-6.5),(10,-6),(18,-9),(21,-15),(18,-26),(6,-32),(-60,-34)];tg=s.mask(crv(TG,8));s.lay(im,tg,'tong',5,.48,.30,.11*np.sin(np.arctan2(V+44,U-2)*34+s.n2*.8)+.04*s.n1)
    # the pocket itself
    if p>.01:
        pm=s.mask(crv(pk_,3));wl=cv2.dilate(pm.astype(np.uint8),cv2.getStructuringElement(2,(int((1.0+2.0*q)*S)|1,)*2))>0;s.lay(im,wl,'wall',1.5,.42,.36,.05*s.n2+.10*np.sin(np.arctan2(V-cyp,(U-cxp)*1.3)*26+s.n2));s.lay(im,pm,'pus',4,.60,.26,.06*s.n2+.05*np.sin(U*.8+s.n2)*np.sin(V*.7+s.n2),(110,44,24))
    k=U>70+0*V;s.lay(im,k,'skin',2,.55,.3,.04*s.n1)
    return s,im
def cur(p):return pocket(p).mean(0)
if __name__=='__main__':
    import time
    if len(sys.argv)<2:
        t=time.time();o=[paint(*a)[1] for a in((.0,0),(.4,0),(1,0),(1,1))];o.append(paint(1,0,7.6,24,16)[1]);print(time.time()-t);cv2.imwrite(D_+'t/sec.png',np.concatenate(o,1)[...,::-1])
