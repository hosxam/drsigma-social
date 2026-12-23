"""our own cat: a short-haired calico, one charcoal ear and eye, one rust ear, stubby curled tail, teal collar"""
import sys;sys.path.insert(0,'/home/claude/px/vid/innocentcat')
from r3 import *
FUR=hx('3a2c3c 6a5662 98848a bca9a8 d6c8c0 e8ded4 f4eee6 fcf9f4 ffffff')
CHA=hx('08080e 12121c 1e1e2c 2c2c3e 3e3f54 55586e 72768c 989cae c6c8d2')
RUS=hx('2c0c08 541a0c 822e10 ae481a d0682a e68a44 f4ae6c fccf9c fff0d4')
PNK=hx('5a2030 8c3c4a bc6670 dc8c8e f0b4ae fcd8d0');COL=hx('02201e 06403c 0c645e 169088 34b8aa 74dccc c8f8ee');GLD=hx('4a2c04 8a5a0c c88e1c f0c040 fce48c fffbe0')
def N3(P,f,sd):
    from skin import vn
    return vn(P.reshape(-1,3),f,sd).reshape(P.shape[:-1])
sys.path.insert(0,'/home/claude/px/mesh')
def head(s,ear=0.,m=2):
    """head in its own coordinates: z forward, y up, x to its left(screen right when facing us)"""
    s.ell((0,0,0),(.50,.42,.44),m,0,0);s.ell((0,.10,-.05),(.44,.36,.38),m,0,.10)
    for q in(-1,1):
        s.ell((q*.25,-.13,.16),(.23,.19,.22),m,0,.10);s.ell((q*.105,-.155,.40),(.125,.095,.10),m,0,.05)
        s.ell((q*.235,.055,.36),(.115,.105,.09),m,0,.05)                       # eye bulge
        # ears: broad cone with a scooped front
        f=ear if q<0 else ear*.7;a=(q*.29,.27,-.04);b=(q*(.44+.16*f),.74-.16*f,-.06-.16*f)
        s.cone(a,b,.19,.030,m,0,.09);s.cone((q*.31,.36,.085),(q*(.425+.16*f),.66-.15*f,.045-.16*f),.085,.012,4,0,.02,1)
    s.ell((0,-.02,.40),(.085,.13,.10),m,0,.07);s.ell((0,-.27,.32),(.12,.075,.10),m,0,.06);s.ell((0,-.075,.505),(.052,.036,.035),4,0,.01)
def finish(s,w,h,cx,cy,sc,Rb,Rh,Th,lid=.0,gz=(0,0),closed=False,whisk=True,sleep=False):
    o=s.render(w,h,cx,cy,sc,7,.5);P=o['P'];m0=o['m'];m=m0.copy();B=P@Rb;Q=(P-Th)@Rh;x,y,z=Q[...,0],Q[...,1],Q[...,2];bx,by,bz=B[...,0],B[...,1],B[...,2]
    fur=(m0==1)|(m0==2);hd=m0==2;n=N3(P*1.,3.1,4);jag=N3(P*np.array([1,.5,1]),16,7);j=.05*jag
    # patches
    M=m.copy();M[fur]=1
    cha=hd&(((x+.29)/.34)**2+((y-.36)/.60)**2+j*2<1)&(x<-.055+j*.6)&(y>-.10+j)
    rus=hd&(((x-.36)/.24)**2+((y-.48)/.36)**2+j*2<1)&(y>.14+j)
    b1=(m0==1)&(((bx+.40)/.44)**2+((by+.10)/.50)**2+((bz+.35)/.75)**2+j*3<1);b2=(m0==1)&(((bx-.42)/.40)**2+((by+.95)/.42)**2+((bz+.1)/.7)**2+j*3<1);tl=m0==7
    M[cha|b1]=2;M[rus|b2]=3;M[tl]=2;M[tl&(np.sin(bx*9+bz*7+by*5)>.55)]=3;M[m0==4]=5;M[m0==5]=6;M[m0==6]=7
    o['m']=np.where(m0>0,M,0);tn=.035*jag+.035*n
    mats={1:(FUR,.05,1.12),2:(CHA,.16,1.05),3:(RUS,.10,1.06),5:(PNK,.12,1.0),6:(COL,.35,1.05),7:(GLD,.6,1.1)}
    im,K=shade(o,mats,dz=.8,edge=.11,ol=(26,12,26),tint=tn*(fur|tl),rim=.22);px=1/sc
    fr=hd&(z>.18)
    # eyes
    for q in(-1,1):
        ex=(x-q*.225);ey=y-.055;e=ex*q;tilt=.16*e;r=(ex/.122)**2+((ey-tilt)/.108)**2
        rim_=fr&(r<1.30+px*2)
        if closed:
            k=fr&(np.abs(e)<.12)&(np.abs(ey-tilt+.045-3.2*ex*ex*1.0)<max(.013,px*.75));im[k]=(26,12,26);continue
        im[rim_]=(22,12,22);op=fr&(r<1.0);v=np.clip(.62+.30*(-(ey)/.1)+.20*(np.hypot(ex-gz[0],ey-gz[1])<.06)*0,0,.99);ir=hx('365010 6a8a14 a8bc22 dcdc4c f8f29a');h_,w_=op.shape;bb=np.tile(B8,(h_//8+1,w_//8+1))[:h_,:w_]
        im[op]=ir[np.clip(np.floor(v*5+bb*.8),0,4).astype(int)][op]
        pu=op&(((ex-gz[0])/.040)**2+((ey-gz[1])/.088)**2<1);im[pu]=(8,6,14);hl=op&(np.hypot(ex-gz[0]+.045,ey-gz[1]-.045)<max(.024,px*.8));im[hl]=(255,255,250)
        # flat unimpressed lid
        lt=.108-.19*lid;ld=op&(ey-tilt*-.4>lt-.10*e*lid*1.2);
        if lid>0:
            c=CHA if q<0 else FUR;im[ld]=c[3 if q<0 else 5];im[op&(np.abs(ey-tilt*-.4-(lt-.10*e*lid*1.2))<max(.013,px*.8))]=(18,8,18)
    # mouth
    k=fr&(np.abs(x)<max(.008,px*.5))&(y<-.10)&(y>-.185);im[k]=(70,30,44)
    for q in(-1,1):k=fr&(np.abs(y+.185+.32*(x-q*.085)**2*9-.030)<max(.009,px*.55))&(np.abs(x-q*.075)<.085)&(z>.25);im[k]=(70,30,44)
    if whisk:
        for q in(-1,1):
            for i,a in enumerate((.12,.0,-.13)):
                p=np.array([[q*(.15+.62*u),-.14-.03*i+a*u*1.2-.10*u*u,.44-.35*u] for u in np.linspace(0,1,14)])@Rh.T+Th;X=((p[:,0]-cx)*sc+w/2);Y=(h/2-(p[:,1]-cy)*sc);pts=[np.stack([X,Y],1).round().astype(np.int32)];cv2.polylines(im,pts,False,(255,252,244),1);t=np.zeros((h,w),np.uint8);cv2.polylines(t,pts,False,1,1);K=K|(t>0)
    return im,K
def sit(hy=0,hp=0,hr=0,lid=.4,ear=.0,gz=(0,0),tail=0.,br=0.,yaw=24,sc=52.,w=170,h=210,cx=0.,cy=-.15,closed=False,crop=None):
    """sitting, hind quarters away. yaw turns the whole cat"""
    Rb=rotm(8,yaw,0);s=S();s.at(Rb);b=1+.025*br
    s.ell((0,-.98,-.42),(.62,.56,.62),1);s.chain([(0,-.85,-.35),(0,-.25,-.12),(0,.22,.06)],[.55,.46*b,.34],1,0,.25);s.ell((0,-.20,.12),(.36*b,.44,.30),1,0,.2)
    for q in(-1,1):
        s.chain([(q*.20,-.35,.18),(q*.195,-.85,.27),(q*.185,-1.36,.30)],[.19,.135,.115],1,0,.10);s.ell((q*.185,-1.42,.40),(.135,.10,.19),1,0,.05)
        s.ell((q*.50,-1.05,-.20),(.26,.44,.50),1,0,.10);s.ell((q*.52,-1.42,.22),(.16,.11,.30),1,0,.06)
    T=[(.10,-1.32,-.95),(.62,-1.38,-.98),(1.02,-1.40,-.55),(1.05,-1.38,-.05),(1.02+.10*tail,-1.18+.28*tail,.22)];s.chain(T,[.17,.165,.155,.15,.11],7,3,.05)
    Rh=Rb@rotm(-hp,hy,hr);Th=Rb@np.array([0,.60,.16]);s.at(I3);s.at(Rb);n=20;s.chain([(.33*math.cos(a),.24+.05*math.sin(a)*-1,.09+.31*math.sin(a)) for a in np.linspace(0,2*math.pi,n+1)],[.055]*(n+1),5,5,0);s.ell((0,.13,.41),(.075,.085,.035),6,6)
    s.at(Rh,Th);head(s,ear);return finish(s,w,h,cx,cy,sc,Rb,Rh,Th,lid,gz,closed)
def curl(br=0.,sc=52.,w=200,h=120,yaw=0,ear=0.,cx=0.05,cy=-.05):
    """asleep in a ring, chin on the tail"""
    Rb=rotm(34,yaw,0);s=S();s.at(Rb);b=1+.05*br;a=np.linspace(-.5,3.9,12)
    s.chain([(.62*math.cos(q),0,-.42*math.sin(q)) for q in a],list(np.interp(np.arange(12),[0,3,8,11],[.36*b,.50*b,.50*b,.36])),1,0,.2)
    s.ell((-.30,.02,.30),(.42,.30,.30),1,0,.15);s.chain([(.10,-.22,.52),(.48,-.24,.60),(.74,-.26,.56)],[.14,.12,.11],1,1,.05)
    s.chain([(.74,-.10,.10),(.62,-.15,.52),(.20,-.22,.80),(-.28,-.24,.84),(-.60,-.22,.70)],[.18,.17,.16,.15,.11],7,3,.04)
    Rh=Rb@rotm(8,-22,14);Th=Rb@np.array([-.42,.16,.56]);s.at(Rh,Th);head(s,ear);return finish(s,w,h,cx,cy,sc,Rb,Rh,Th,0,(0,0),True)
if __name__=='__main__':
    z=lambda q:rgba(*q)
    A=[z(sit(-18,4,0,.55,.2)),z(sit(-20,24,4,.0,0)),z(sit(-22,2,0,.8,.8,sc=110.,w=170,h=150,cy=.62,cx=0.)),z(curl())]
    show(A,D+'t/cat.png',k=2,bg=(200,150,60))
