"""side section of head and neck, painted by hand in millimetres. u = towards the face, v = towards the crown; origin: back wall of the throat at C3."""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
from scipy.ndimage import gaussian_filter as gf, distance_transform_edt as edt
def crv(P,n=10,closed=True):
    P=np.array(P,float);N=len(P);o=[]
    for i in range(N if closed else N-1):
        a,b,c,d=(P[(i-1)%N],P[i],P[(i+1)%N],P[(i+2)%N]) if closed else (P[max(i-1,0)],P[i],P[i+1],P[min(i+2,N-1)])
        for j in range(n):t=j/n;o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not closed:o.append(P[-1])
    return np.array(o)
PAL=dict(skin=hx('5e2220 86392c aa553c c87350 de9068 eeac82 f8c69e'),fat=hx('6a4410 94661c b88a30 d6ac4c ecc870 f8e098 fff2c4'),flesh=hx('2c060e 4a0e18 6c1a22 8c2a2c aa4038 c45a48 da7a60 eca084'),tong=hx('3a0810 5e121a 861f26 aa3230 c84c40 e06a56 f29078 fcb8a0 ffdcca'),mus=hx('30081a 541226 7c2236 a03a48 c0585e d87c7a eaa29a f8c8bc'),
 bone=hx('54422a 7c6844 a08c62 c0ae84 dccda6 efe4c6 fbf6e2'),canc=hx('6a3420 8e5434 ae7850 caa078 e0c4a0 f0dec2'),cart=hx('24405a 3c627e 5c86a0 84aabe acc8d6 d0e2ea f0f8fa'),lum=hx('05030c 0a0616 120a22 1c1030 28183e'),disc=hx('3c5a6c 5c8092 82a6b4 aac8d0 d0e4e8'),cord=hx('8a6a30 b49048 d6b468 ecd490 faf0c4'),brain=hx('4e2230 763c48 9c5a62 be7c7e d69c98 e8bab2 f4d4ca'),teeth=hx('8a8078 b4aca0 d8d2c6 f0ece2 ffffff'),nas=hx('4a101e 741e30 9c3444 be5058 d8746e ea9c8c f8c4b0'))
TL=np.tile(B8+.5,(66,38))[:H,:W]
class Sec:
    def __init__(s,up,S,X0,Y0,seed=1):
        s.up,s.S,s.X0,s.Y0=up,S,X0,Y0
        if up:s.U=(X_-X0)/S;s.V=(Y0-Y_)/S
        else:s.V=(X0-X_)/S;s.U=(Y0-Y_)/S
        s.n1=noise(H,W,1.1,seed);s.n2=noise(H,W,3.5,seed+1);s.n3=noise(H,W,10,seed+2)
    def p(s,u,v):return (s.X0+u*s.S,s.Y0-v*s.S) if s.up else (s.X0-v*s.S,s.Y0-u*s.S)
    def P(s,Q):Q=np.array(Q,float);x,y=s.p(Q[:,0],Q[:,1]);return np.stack([x,y],1)
    def mask(s,Q):m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.round(s.P(Q)*8).astype(np.int32)],1,shift=3);return m>0
    def lay(s,im,m,pal,bev=7,base=.5,amp=.30,tex=0.,line=(20,3,10),lw=1):
        if not m.any():return
        ys,xs=np.nonzero(m);y0,y1,x0,x1=max(0,ys.min()-3),min(H,ys.max()+4),max(0,xs.min()-3),min(W,xs.max()+4);sl=(slice(y0,y1),slice(x0,x1));k=m[sl]
        d=edt(np.pad(k,1,mode='edge'))[1:-1,1:-1];h=gf(np.minimum(d,bev)**.8,1.1);gy,gx=np.gradient(h);v=base-amp*(gx*-.55+gy*-.83)*-1*1.0;v=base+amp*(gx*.55+gy*.83)+(tex[sl] if isinstance(tex,np.ndarray) else tex);q=ramp(np.clip(v,0,.99),pal,.75);im[sl][k]=q[k]
        if line is not None:e=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k;im[sl][e]=line
def rotp(Q,a,c=(8,52)):
    a=math.radians(a);Q=np.array(Q,float)-c;return np.stack([Q[:,0]*math.cos(a)+Q[:,1]*math.sin(a),-Q[:,0]*math.sin(a)+Q[:,1]*math.cos(a)],1)+c
VB=[(16,1),(-2,-16),(-20,-34),(-38,-52),(-56,-70),(-74,-88),(-92,-106),(-110,-124),(-128,-142)]
def tongue(k,jaw):
    """k 0 normal, 1 fallen on the back wall, -1 lifted forward"""
    f=max(k,0);l=max(-k,0)
    T=[(77-14*f+0*l,25-1*f),(67-9*f,34-1*f),(50-8*f+2*l,40-3*f),(34-13*f+7*l,36-4*f),(21-15.5*f+12*l,24-1*f),(15.5-11.8*f+14*l,10-0*f),(15-10*f+13*l,-2),(20-7*f+7*l,-9)]
    U=[(32,-11),(52,-7),(73,0),(74,9),(75-8*f,14),(77-13*f,19)]
    R=rotp(T[:3]+U[1:],jaw*.92);T2=rotp(T[3:5],jaw*.45);A=[tuple(x) for x in R[:3]]+[tuple(x) for x in T2]+T[5:]+[U[0]]+[tuple(x) for x in R[3:]];return A
def paint(up,S,X0,Y0,jaw,k,seed=1):
    s=Sec(up,S,X0,Y0,seed);J=lambda Q:[tuple(x) for x in rotp(Q,jaw)];im=np.zeros((H,W,3),np.uint8);im[:]=ramp(np.clip(.34+.08*s.n3+.16*np.exp(-((X_-150)**2+(Y_-200)**2)/2/150**2),0,.99),hx('081020 0e1a30 162642 203456 2c456c'),.9)
    U,V=s.U,s.V
    # outline of head and neck: skin, fat, muscle
    chin=J([(91,27),(94,22),(90,15),(92,6),(88,-5),(76,-10)])
    skin=[(-92,-130),(-88,-60),(-84,-10),(-92,30),(-104,70),(-100,120),(-60,165),(0,178),(60,160),(88,120),(91,96),(89,84),(96,72),(107,58),(105,51),(94,49),(92,44),(95,38),(92,33)]
    neck=[(58,-16),(42,-22),(38,-36),(40,-44),(35,-54),(34,-80),(38,-130)]
    mouthin=[(80,33)]+J([(80,26)])
    sk=np.concatenate([crv(skin,8,False),crv(mouthin,2,False),crv(chin,8,False),crv(neck,8,False)]);m=s.mask(sk);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)),iterations=2)>0;BG0=im.copy();im[o]=(20,3,10)
    d=edt(np.pad(m,1,mode='edge'))[1:-1,1:-1]/S;s.lay(im,m,PAL['skin'],5,.55,.3,.04*s.n1,None)
    f=m&(d>1.9);gl=np.sin(X_*.9+s.n2*2)*np.sin(Y_*.9+s.n2*2.3);s.lay(im,f,PAL['fat'],4,.52,.2,.10*gl+.04*s.n1,(96,34,24))
    f=m&(d>5.0);fib=np.sin((V*1.0+U*.25)*3.1+s.n2*1.4);s.lay(im,f,PAL['flesh'],8,.44,.12,.09*fib+.05*s.n2,(84,14,20))
    # skull and brain
    cr=crv([(-70,58),(-94,80),(-90,120),(-54,154),(0,166),(52,150),(78,120),(80,96),(60,88),(30,84),(12,78),(-4,66),(-26,58)],8);mb=s.mask(cr);s.lay(im,mb,PAL['bone'],5,.62,.2,.06*s.n1);q=mb&(edt(mb)/S>5);g=np.sin(s.n3*5+s.n2*2.2);s.lay(im,q,PAL['brain'],6,.52+0,.2,.17*g-.12*(np.abs(g)<.16),(40,10,24))
    # neck muscles at the back, spinous processes, canal and cord
    can=s.mask([(-25,110),(-37,110),(-37,-130),(-24,-130)]);s.lay(im,can,PAL['disc'],4,.40,.2,.03*s.n1);s.lay(im,s.mask([(-27,110),(-34.5,110),(-34.5,-130),(-27,-130)]),PAL['cord'],5,.58,.25,.06*np.sin(V*2+s.n2))
    spb=lambda a,b:.10*(s.n1>1.0)-.13*(gf(np.random.default_rng(int(a*7+900)).standard_normal((H,W)),.9)>.30)
    for a,b in[(46,38),(30,18)]+VB:
        s.lay(im,s.mask(crv([(-39,a-1),(-52,a-4),(-64,a-9),(-65,b-4),(-54,b),(-39,b+3)],5)),PAL['bone'],5,.56,.24,.05*s.n1)
    # vertebral bodies and discs
    s.lay(im,s.mask([(-4,20),(-22,20),(-23,-130),(-5,-130)]),PAL['disc'],4,.60,.22,.05*np.sin(U*3))
    ds=[(-7,51),(-10,55),(-14,51),(-15,38),(-22,30),(-22,19),(-4.5,19),(-5,30),(-7,38)]
    for Q in [crv(ds,6)]+[crv([(-4,a),(-13,a-.8),(-22,a),(-21.4,(a+b)/2),(-22,b),(-13,b+.8),(-4,b),(-4.8,(a+b)/2)],5) for a,b in VB]:
        mm=s.mask(Q);s.lay(im,mm,PAL['bone'],5,.66,.24,.04*s.n1);s.lay(im,mm&(edt(np.pad(mm,1,mode='edge'))[1:-1,1:-1]>2.6),PAL['canc'],3,.62,.14,spb(Q[0][1],0),None)
    s.lay(im,s.mask(crv([(-1.5,49),(-5.2,47),(-5,42),(-1.5,41)],6)),PAL['bone'],4,.66,.25)
    # nasal cavity with its shelves
    nas=crv([(102,53),(96,60),(86,76),(66,84),(38,80),(20,72),(16,62),(20,54),(40,54),(70,52),(92,50)],8);mn=s.mask(nas);s.lay(im,mn,PAL['lum'],5,.35,-.2,.05*s.n2,(110,26,40))
    for Q in([(80,72),(62,79),(36,76),(30,71),(44,69),(66,68)],[(84,62),(66,68),(36,67),(26,61),(42,58),(70,57)]):s.lay(im,s.mask(crv(Q,7)),PAL['nas'],7,.54,.32,.05*s.n2)
    # throat, voice box, windpipe: one open space
    tb=2.0;air=np.concatenate([crv([(14,64),(5,60),(1.5,50),(.5,35),(0,15),(0,-5),(1,-22),(4,-31)],8,False),crv([(6.5,-36),(7.5,-42),(7,-50),(7,-60),(7,-132)],6,False),crv([(23,-132),(23,-60),(22.5,-50),(20.5,-43),(23,-38),(22,-26),(16,-12)],6,False),crv([(24,-2),(30,12)],3,False),J([(40,10),(74,10)]),J([(78,15),(80,25),(92,26.5),(135,14)]),[(135,40)],crv([(92,34),(82,36),(74,41),(52,46),(36,47),(24,50),(20,58)],5,False)])
    ma=s.mask(air);bg0=im.copy();s.lay(im,ma,PAL['nas'],5,.50,.3,.05*s.n2,(60,6,20));inn=ma&m&(edt(np.pad(ma,1,mode='edge'))[1:-1,1:-1]>2.0);s.lay(im,inn,PAL['lum'],6,.42,-.18,.07*s.n3,(52,8,24));q=~m;im[q]=BG0[q]
    q=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)),iterations=2)>0)&~m&~s.mask(np.array(air));im[q]=(20,3,10)
    # gullet behind
    s.lay(im,s.mask(crv([(3,-30),(5.2,-40),(5,-60),(4.6,-131),(-3.6,-131),(-3.6,-60),(-3,-40),(-1,-28)],8)),PAL['mus'],4,.52,.28,.10*np.sin(U*6+s.n2));g=s.mask([(1.9,-33),(1.9,-131),(-.3,-131),(-.3,-33)]);im[g]=(44,8,22)
    solid=np.zeros((H,W),bool)
    def add(Q,pal,**kw):
        m_=s.mask(Q);s.lay(im,m_,pal,**kw);solid.__ior__(m_)
    # cartilages of the voice box and windpipe rings
    add(crv([(27,-20),(31,-24),(32,-34),(29,-43),(26.5,-42),(28,-33)],7),PAL['cart'],bev=4,base=.62,amp=.3);add(crv([(24,-47),(28,-47),(28.5,-55),(24.5,-55)],6),PAL['cart'],bev=4,base=.62,amp=.3);add(crv([(6.6,-36),(8,-44),(7,-55),(4.6,-54),(4.4,-42),(5,-37)],6),PAL['cart'],bev=4,base=.60,amp=.3)
    for i in range(11):v=-61-i*7;add(crv([(24,v+2.2),(28,v+2),(28,v-2),(24,v-2.2)],5),PAL['cart'],bev=4,base=.64,amp=.3)
    # vocal cords: two folds seen in profile
    add(crv([(24,-37),(18.5,-39.5),(17.6,-41.5),(20,-43),(24,-43)],6),PAL['teeth'],bev=4,base=.62,amp=.3)
    # hyoid, jaw bone, teeth, palate
    add(crv([(24,-10),(29,-9),(30,-15),(25,-17)],6),PAL['bone'],bev=5,base=.66,amp=.26)
    jb=s.mask(crv(J([(76,18),(83,17),(86,6),(84,-3),(77,-4),(73,4)]),7));s.lay(im,jb,PAL['bone'],5,.66,.24,.04*s.n1);s.lay(im,jb&(edt(jb)>3),PAL['canc'],3,.62,.14,spb(5,0),None);solid|=jb
    add(crv([(82,40),(74,42),(52,47),(34,49),(34,53),(52,53),(74,51),(86,49)],7),PAL['bone'],bev=4,base=.62,amp=.28,tex=.05*s.n1)
    add(crv([(81,44),(85.5,44),(85,34),(82.5,29),(80.5,34)],6),PAL['teeth'],bev=4,base=.68,amp=.3);add(crv(J([(77.5,17),(82,17),(82.5,24),(80.5,30),(78,25)]),6),PAL['teeth'],bev=4,base=.68,amp=.3)
    sp=1.0*max(k,0)
    add(crv([(37,52),(26,51-1*sp),(15-3*sp,42-1*sp),(10-3*sp,30),(9.5-3*sp,24),(13-3*sp,23.5),(17-3*sp,31),(26-1*sp,43),(37,46.5)],8),PAL['mus'],bev=7,base=.54,amp=.30,tex=.06*s.n2)
    # epiglottis
    e=max(k,0);l=max(-k,0);add(crv([(19,-17),(15.5-5*e+5*l,-6),(10-6*e+9*l,6+1*e),(7.6-5*e+10*l,8),(9-6.4*e+7*l,0),(14-3*e+3*l,-14),(18,-22)],8),PAL['cart'],bev=4,base=.60,amp=.32)
    # tongue with its fan of muscle
    Tq=crv(tongue(k,jaw),10);mt=s.mask(Tq);g=np.array(J([(70,6)])[0]);a=np.arctan2(V-g[1],-(U-g[0]));r=np.hypot(U-g[0],V-g[1]);amp_=.13 if k<=0 else .13-.06*k
    s.lay(im,mt,PAL['tong'],10,.50,.34,amp_*np.sin(a*34+s.n2*.8)*np.clip(r/22,0,1)+.05*s.n1*(1+k*.5));dt=edt(np.pad(mt,1,mode='edge'))[1:-1,1:-1];rim=mt&(dt<3.2);kk=ramp(np.clip(.66+.08*s.n1+.12*np.sin(X_*1.7)*np.sin(Y_*1.9),0,.99),PAL['nas'],.7);im[rim]=kk[rim];im[mt&(np.abs(dt-3.7)<.6)]=(120,24,34);solid|=mt
    lum=inn&~solid
    # solids touching the space again hide any overlap
    return dict(im=im,air=lum,U=U.astype(np.float32),V=V.astype(np.float32))
QV=(False,1.92,146,296);LV=(True,2.12,54,262)
if __name__=='__main__':
    import time;t=time.time()
    a=[paint(*LV,20,0)]+[paint(*QV,11,k) for k in(0,1,-1)];print((time.time()-t)/4)
    for d in a[1:3]:d['im'][d['air']&(d['U']<8)&(TL<.5)]=(200,20,40)
    cv2.imwrite('/home/claude/px/vid/nightpatrol/t/s.png',cv2.resize(np.concatenate([d['im'] for d in a],1)[...,::-1],None,fx=2,fy=2,interpolation=0))
