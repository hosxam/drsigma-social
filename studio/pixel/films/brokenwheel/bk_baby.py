"""our newborn: dark hair, white and blue striped sleepsuit with feet, red cuffs; one arm can hold on, let go and fall"""
import sys;sys.path.insert(0,'/home/claude/px/vid/brokenwheel')
from r3 import *
SKB=hx('42141c 6e2a2a 984438 ba6450 d48468 e8a284 f4bc9c fcd2b6 ffe4ce fff2e4 ffffff')*[.99,.95,.92]
LIPP=hx('6a2028 983c40 c05c58 dc7874 f0988c fab4a4 fed4c2 ffe8dc')
HAIR=hx('200e0e 321816 48241e 5e3228 7a4836 9a6248 b88060 cc9c7c')
SUIT=hx('3a4468 5a6890 8494b8 acbad6 ced8ea e6ecf6 f6f8fc ffffff')
STR=hx('0a2450 123c7c 1e5cae 3480d8 5ca4f0 94c8fc cce6ff f0faff')
CUF=hx('4a0a16 7c1420 b02430 da4448 f47468 fcac9c ffe0d4')
NAIL=hx('8c4038 c06c5c e09484 f4b8a8 fcd8cc ffeee6')
lerp=lambda a,b,k:np.asarray(a,float)*(1-k)+np.asarray(b,float)*k
def head(s,sw=0.):
    s.ell((0,.08,-.05),(.98,1.02,1.06),1,0,.0);s.ell((0,-.40,.22),(.80,.60,.74),1,0,.35)
    for g in(-1,1):s.ell((g*.44,-.50,.58),(.36,.34,.32),1,0,.22)
    s.ell((0,.30,.62),(.70,.40,.36),1,0,.3)
    for g in(-1,1):s.ell((g*.38,-.10,1.08),(.24,.13,.14),1,0,.18,1)
    for g in(-1,1):s.ell((g*.37,-.13,.84),(.235,.17,.155),1,0,.07)
    s.cone((0,-.02,.90),(0,-.30,1.03),.07,.10,1,0,.18);s.ell((0,-.33,1.06),(.125,.10,.11),1,0,.09)
    for g in(-1,1):s.ell((g*.115,-.355,.98),(.075,.065,.08),1,0,.05)
    for g in(-1,1):s.ell((g*.055,-.580+.02*sw,.970),(.085,.036,.062),2,0,.05,rot=(0,0,-g*12))
    s.ell((0,-.655-.05*sw,.935),(.098,.042,.070),2,0,.05)
    for g in(-1,1):s.ell((g*.27,-.57,.88),(.07,.07,.07),1,0,.14)
    s.ell((0,-.90,.72),(.27,.20,.22),1,0,.18)
    for g in(-1,1):s.ell((g*.985,-.18,-.02),(.10,.24,.17),1,40+g,.03);s.ell((g*1.02,-.18,.08),(.05,.14,.10),1,42+g,.02,1)
class SC:
    """scaled view of a scene: multiplies local coordinates"""
    def __init__(o,s,k):o.s,o.k=s,k
    def ell(o,c,r,*a,**q):o.s.ell(np.array(c)*o.k,np.array(r)*o.k,*a,**q)
    def cone(o,a,b,ra,rb,mat=1,g=0,k=0.,op=0):o.s.cone(np.array(a)*o.k,np.array(b)*o.k,ra*o.k,rb*o.k,mat,g,k*o.k,op)
def hand(s,R,T,e,mir=1,k=.50):
    """little hand, wrist towards +y; e 0 = wrapped round a finger that runs along x, 1 = open"""
    s.at(R,T);q=SC(s,k);q.ell((mir*.05,-.42,.12),(.50,.50,.36),1,2,.12);q.cone((0,.05,0),(0,-.2,.08),.36,.40,1,2,.1)
    for i in range(4):
        x=mir*(-.36+.25*i);l=[.66,.76,.73,.58][i];z=.44;a=1-.82*e;dx=mir*(.05+(.07*(i-1.5))*e)
        K=(x+mir*.05,-.82,z+.02);M_=(x+dx+mir*.02*i,-.82-.42*l,z+.12*a+.02);t=(x+dx*1.5+mir*.02*i,(-.82-.52*l)*(1-e)+(-.82-.98*l)*e,(z-.10)*(1-e)+(z-.02-.10)*e)
        q.cone((x+mir*.04,-.48,.26),K,.17,.155,1,3+i,.06);q.cone(K,M_,.155,.140,1,3+i,.04);q.cone(M_,t,.140,.118,1,3+i,.04)
    q.cone((mir*.50,-.38,.20),(mir*.70,-.78,.38),.17,.145,1,8,.06);q.cone((mir*.70,-.78,.38),lerp((mir*.52,-1.10,.62),(mir*.94,-1.18,.42),e),.145,.115,1,8,.03)
def arm(s,R0,sh,el,wr,HR,e,mir=1,hk=.50):
    """sleeve to the wrist, red cuff, hand"""
    s.at(R0);sh,el,wr=[np.array(q,float) for q in(sh,el,wr)];s.chain([sh,el,wr],[.36,.31,.235],6,3+mir,.12);d=(wr-el)/np.linalg.norm(wr-el);s.cone(wr-d*.05,wr+d*.06,.255,.25,7,5+mir,.02);hand(s,R0@HR,R0@(wr+d*.10),e,mir,hk)
def trunk(s,b,legs=True):
    s.ell((0,-1.78,-.10),(.98*b,.90,.74*b),6,3,.0);s.ell((0,-2.60,-.08),(1.00*b,.86,.76*b),6,3,.4);s.ell((0,-1.15,-.10),(.80,.36,.52),6,3,.3)
    for i in range(18):
        a,c=[j/18*2*math.pi for j in(i,i+1)];f=lambda a:(.56*math.cos(a),-.98-.05*math.sin(a),.50*math.sin(a)+.02);s.cone(f(a),f(c),.085,.085,7,9,0)
    if legs:
        for g in(-1,1):
            s.ell((g*.68,-3.02,.04),(.54,.48,.48),6,3,.3,rot=(0,0,g*40));s.chain([(g*.74,-3.05,.12),(g*1.22,-3.42,.42),(g*1.32,-3.62,.46)],[.46,.42,.36],6,20+g,.14)
            s.chain([(g*1.30,-3.64,.44),(g*1.02,-4.08,.32),(g*.80,-4.36,.24)],[.35,.32,.26],6,22+g,.10);s.chain([(g*.80,-4.36,.24),(g*.74,-4.54,.40),(g*.80,-4.62,.66)],[.26,.25,.21],7,24+g,.08)
    for i in range(4):s.ell((0,-1.42-.42*i,.70*b+.010*i),(.070,.070,.05),8,30+i,0)
REST=dict(sh=(.74,-1.42,-.02),el=(1.22,-2.02,.10),wr=(1.18,-2.62,.28),HR=rotm(0,20,6),e=.55)
UP=dict(sh=(.74,-1.42,-.02),el=(1.34,-1.66,.12),wr=(1.42,-1.10,.34),HR=rotm(12,0,172),e=.05)
def flip(p):f=lambda q:(-q[0],q[1],q[2]);F=np.diag([-1.,1,1]);return dict(sh=f(p['sh']),el=f(p['el']),wr=f(p['wr']),HR=F@p['HR']@F,e=p['e'],mir=-1)
def baby(br=0.,w=300,h=520,cx=0,cy=-1.9,sc=66,roll=5,rx=8,turn=0,tilt=0,R_=REST,L_=REST,only=None,lid=1.,legs=True,aol=.55,sw=0.,hk=.46):
    s=S();R=rotm(rx,0,roll);R2=R@rotm(tilt,turn,0);b=1+.030*br
    if only!='arm':
        s.at(R2);head(s,sw);s.at(R);trunk(s,b,legs)
        if L_:arm(s,R,**dict(flip(L_),hk=hk))
    if R_ is not None and only!='body':arm(s,R,**dict(R_,hk=hk))
    o=s.render(w,h,cx,cy,sc,7,aol);PW=o['P'];Q=PW@R2;x,y,z=Q[...,0],Q[...,1],Q[...,2];QB=PW@R;bx,by=QB[...,0],QB[...,1];m=o['m'].copy();N=lambda a,sd:noise(h,w,a,sd);bm=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
    hd=(m>0)&(m<=2)&(by>-1.0)&(np.abs(x)<1.0)&(only!='arm')&(np.hypot(x,(y-.05))<1.12);bump=np.zeros((h,w))
    # hair: soft uneven line over the forehead, down to the ears
    rr=y-(.62-.10*z-.42*np.abs(x)**2.4)+.02*N(3,6);at0=np.arctan2(x-.12,y-.95);strand=.5+.5*np.sin(at0*40+2.2*np.sin(np.hypot(x-.12,y-.95)*5)+1.2*N(4,8));dn=np.clip((rr+.16)/.55,0,1)*.62+.42*(strand-.5);hair=hd&(rr>-.16)&(bm<dn);fz=hair&False
    
    fold=.012*np.sin(by*9+2*np.sin(bx*3))+.012*N(5,4)+.004*np.sin(bx*60);bump+=np.where((m==6)|(m==7),fold,0)
    face=hd&(rr<.05)&(m==1);tint=.02*N(5,2)*(m==1)+np.where(face,.15*np.exp(-((x/.62)**2+((y+.74)/.30)**2)),0);ck=np.exp(-(((np.abs(x)-.50)/.30)**2+((y+.46)/.24)**2))
    mm=m.copy();mm[hair|fz]=4;st=(by*2.6+.10*np.sin(bx*3))%1;mm[(m==6)&(st<.42)]=9
    im,M=shade(dict(o,m=mm),{1:(SKB,.10,1.10),2:(LIPP,.16,1.05),4:(HAIR,.10,.95),6:(SUIT,.02,1.04),9:(STR,.02,1.04),7:(CUF,.06,1.04),8:(CUF[2:],.30,1.1)},ol=(26,10,28),dz=.8,edge=.12,bump=bump,tint=tint)
    im=im.astype(float);warm=np.array([236,96,86]);k=face&(ck*.62>bm);im[k]=im[k]*.72+warm*.28;k=face&(np.exp(-(((x)/.13)**2+((y+.33)/.12)**2))*.5>bm);im[k]=im[k]*.8+warm*.2
    for g in(-1,1):
        u_=(x-g*.37)/.235;c=np.sqrt(np.clip(1-u_*u_,0,1));lo=-.175-.075*c+.02*u_*g;op=1-lid;up=lo+op*.23*c;ey=face&(np.abs(u_)<1.0)&(z>.5)
        if op>.05:
            k=ey&(y>lo)&(y<up);im[k]=np.where((bm<.7)[...,None],(248,242,238),(224,214,216))[k];r=np.hypot((x-g*.36),(y+.140));i=k&(r<.135);im[i]=(58,30,22);im[k&(r<.078)]=(12,6,10);im[k&(np.hypot(x-g*.36+.045,y+.095)<.034)]=(255,255,255)
        k=ey&(np.abs(y-up)<max(.017,.72/sc)+.008*(1-np.abs(u_)));im[k]=(60,24,30)
        if op<.5:
            for j in np.linspace(-.8,.85,5 if sc<80 else 7):k=ey&(np.abs(u_-j-(lo-y)*1.2*j)<max(.035,.5/sc/.235))&(y<lo)&(y>lo-.032);im[k]=(110,56,50)
        yb=.18+.03*op+.05*np.sqrt(np.clip(1-u_*u_*.8,0,1));k=face&(np.abs(u_)<1.05)&(np.abs(y-yb)<.032)&(bm<.42);im[k]=im[k]*.62+np.array([80,44,36])*.38
        k=face&(np.hypot((x-g*.058)/.032,(y+.405)/.022)<1)&(z>.8);im[k]=(96,34,38)
    ym=-.622-.02*sw+.045*(np.abs(x)/.16)**2;k=(m<=2)&(m>0)&hd&(np.abs(x)<.17)&(np.abs(y-ym)<max(.014,.6/sc)+.03*sw)&(z>.6);im[k]=(96,28,38)
    pt=lambda p:(float((p[0]-cx)*sc+w/2),float(h/2-(p[1]-cy)*sc));B=lambda *q:pt(R@np.array(q,float));HB_=lambda *q:pt(R2@np.array(q,float))
    return dict(im=np.clip(im,0,255).astype(np.uint8),m=M,sk=(m==1)|(m==2),face=HB_(0,-.3,1),mouth=HB_(0,-.62,1),corner=HB_(.15,-.62,1),belly=B(0,-2.3,.9),liver=B(-.32,-2.05,.9),wrist=B(1.1,-2.75,.5),wristL=B(-1.18,-2.75,.5),brain=HB_(0,.45,.9))
# hook: holding on -> let go
HOLD=dict(sh=(.74,-1.42,-.02),el=(1.02,-2.02,.62),wr=(.46,-1.86,1.10),HR=rotm(0,0,-34),e=0.)
FALL=dict(sh=(.74,-1.42,-.02),el=(1.24,-1.98,.20),wr=(1.22,-2.42,.72),HR=rotm(0,0,22),e=1.)
def pose(q):
    a=q*q*(3-2*q);o=1-(1-min(1,q*2.2))**2;ang=lerp(-34,22,a);w=lerp(HOLD['wr'],FALL['wr'],a);w[2]+=.0;return dict(sh=HOLD['sh'],el=lerp(HOLD['el'],FALL['el'],a),wr=w,HR=rotm(0,0,ang),e=float(o))
HK=dict(cx=.20,cy=-1.22,sc=94,roll=-9,rx=6,turn=12,tilt=0,legs=True)
BIG=dict(cx=-.02,cy=-.62,sc=106,roll=8,rx=6,turn=-14)
TOP=dict(cx=0,cy=-1.8,sc=66,roll=0,rx=8,R_=UP,L_=UP)
f=lambda d:d
if __name__=='__main__':
    import time;t0=time.time()
    if sys.argv[1]=='t':
        L=[baby(R_=pose(0),**HK),baby(R_=pose(.5),**HK),baby(R_=pose(1),**HK),baby(lid=.1,**BIG),baby(lid=1,**BIG),baby(**TOP)];print(time.time()-t0);show([rgba(d['im'],d['m']) for d in L],D+'w/baby.png',1,bg=(40,60,110),cols=3)
    else:
        P=lambda i,n:.5-.5*math.cos(i/n*2*math.pi);O={}
        O['hbody']=[baby(P(i,6),only='body',R_=None,**HK) for i in range(6)];O['harm']=[baby(R_=pose(i/8),only='arm',**HK) for i in range(9)];print('hook',time.time()-t0,flush=True)
        O['big']=[baby(P(i,4),lid=1,**BIG) for i in range(4)];O['bigl']=[baby(0,lid=l,**BIG) for l in(.05,.35,.6,.8)];O['bigo']=[baby(0,lid=1,sw=1.,**BIG)];print('big',flush=True)
        O['top']=[baby(P(i,6),**TOP) for i in range(6)];O['mini']=[baby(0,w=150,h=250,**dict(TOP,sc=27)) for _ in(0,)]
        pickle.dump(O,open(AD+'baby.pkl','wb'));print(time.time()-t0)
