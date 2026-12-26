"""our newborn girl: dark soft hair, leaf-green sleepsuit with cream collar and mitten-less hands, wrapped or not; calm, awake, crying"""
import sys;sys.path.insert(0,'/home/claude/px/vid/sleepybreath')
from r3 import *
SKN=hx('3e161e 6a2a2c 96463c ba6652 d68a6c eaa88a f6c2a4 fed8be ffe8d6 fff4e8 ffffff')
LIPP=hx('6a2028 983c40 c05c58 dc7874 f0988c fab4a4 fed4c2 ffe8dc');MTH=hx('1c0408 340810 54121c 782030')
HAIR=hx('12080c 1e0e16 2e161e 402226 563230 6e443c 86584a 9c6c5a')
GRN_=hx('06201a 0c3a2c 165a40 24805a 3aa676 62c694 98e0b8 cef4da f2fff4')
CRM=hx('4a3a50 78667a a698a2 ccc0c0 e6ded6 f6f0e6 fffaf2 ffffff')
WRP=hx('06201a 0c3830 165848 247c60 3a9f7c 60be98 94dab8 c8f0d8 f2fff4')
def L_(a,b,k):return np.asarray(a,float)*(1-k)+np.asarray(b,float)*k
def head(s,o=0.,cry=0.,suck=0.):
    s.ell((0,.08,-.05),(.98,1.02,1.06),1,0,.0);s.ell((0,-.42,.22),(.78,.60,.72),1,0,.35)
    for g in(-1,1):s.ell((g*(.43+.03*suck),-.49+.05*cry,.58),(.35,.33,.31),1,0,.22)
    s.ell((0,.30,.62),(.70,.40,.36),1,0,.3)
    for g in(-1,1):s.ell((g*.38,-.10,1.08),(.24,.13,.14),1,0,.18,1)
    for g in(-1,1):s.ell((g*.37,-.13,.84),(.235,.17,.155),1,0,.07)
    s.cone((0,-.02,.90),(0,-.29,1.03),.07,.10,1,0,.18);s.ell((0,-.32,1.06),(.125,.10,.11),1,0,.09)
    for g in(-1,1):s.ell((g*.115,-.345,.98),(.075,.065,.08),1,0,.05)
    y0=o*.17;rx=.088+.025*cry-.015*suck
    for g in(-1,1):s.ell((g*(.058+.05*cry),-.575+.035*o,.985),(rx,.038,.062),2,0,.05,rot=(0,0,-g*(12-8*cry)))
    s.ell((0,-.65-y0*1.25,.945),(.105+.045*cry,.044,.072),2,0,.05)
    for g in(-1,1):s.ell((g*(.26+.05*cry),-.60,.89),(.07,.07,.07),1,0,.12)
    s.ell((0,-.85-y0*.6,.64),(.33,.22,.28),1,0,.28)
    if o>0:s.ell((0,-.61-y0*.6,1.06),(.075+.12*cry,.012+.15*o,.22),3,0,.03,1)
    for g in(-1,1):s.ell((g*.985,-.18,-.02),(.10,.24,.17),1,40+g,.03);s.ell((g*1.02,-.18,.08),(.05,.14,.10),1,42+g,.02,1)
class SC:
    def __init__(o,s,k):o.s,o.k=s,k
    def ell(o,c,r,*a,**q):o.s.ell(np.array(c)*o.k,np.array(r)*o.k,*a,**q)
    def cone(o,a,b,ra,rb,mat=1,g=0,k=0.,op=0):o.s.cone(np.array(a)*o.k,np.array(b)*o.k,ra*o.k,rb*o.k,mat,g,k*o.k,op)
def hand(s,R,T,e,mir=1,k=.46,g0=2):
    s.at(R,T);q=SC(s,k);q.ell((mir*.05,-.42,.12),(.50,.50,.36),1,g0,.12);q.cone((0,.05,0),(0,-.2,.08),.36,.40,1,g0,.1)
    for i in range(4):
        x=mir*(-.36+.25*i);l=[.66,.76,.73,.58][i];z=.44;a=1-.82*e;dx=mir*(.05+(.07*(i-1.5))*e)
        K=(x+mir*.05,-.82,z+.02);M_=(x+dx+mir*.02*i,-.82-.42*l,z+.12*a+.02);t=(x+dx*1.5+mir*.02*i,(-.82-.52*l)*(1-e)+(-.82-.98*l)*e,(z-.10)*(1-e)+(z-.12)*e)
        q.cone((x+mir*.04,-.48,.26),K,.17,.155,1,g0+1+i,.06);q.cone(K,M_,.155,.140,1,g0+1+i,.04);q.cone(M_,t,.140,.118,1,g0+1+i,.04)
    q.cone((mir*.50,-.38,.20),(mir*.70,-.78,.38),.17,.145,1,g0+6,.06);q.cone((mir*.70,-.78,.38),L_((mir*.52,-1.10,.62),(mir*.94,-1.18,.42),e),.145,.115,1,g0+6,.03)
def arm(s,R0,sh,el,wr,HR,e,mir=1,hk=.44):
    s.at(R0);sh,el,wr=[np.array(q,float) for q in(sh,el,wr)];s.chain([sh,el,wr],[.35,.29,.225],6,50+mir,.12);d=(wr-el)/np.linalg.norm(wr-el);s.cone(wr-d*.05,wr+d*.06,.245,.24,7,53+mir,.02);hand(s,R0@HR,R0@(wr+d*.10),e,mir,hk,60 if mir>0 else 70)
def trunk(s,b,legs=True,kick=0.):
    s.ell((0,-1.78,-.10),(.96*b,.90,.72*b),6,30,.0);s.ell((0,-2.60,-.08),(.98*b,.86,.76*b),6,30,.4);s.ell((0,-1.15,-.10),(.80,.36,.52),6,30,.3)
    for g in(-1,1):s.cone((g*.05,-1.10,.60),(g*.46,-1.02,.44),.12,.13,7,31+g,.06);s.cone((g*.46,-1.02,.44),(g*.66,-.98,.02),.13,.10,7,31+g,.06)
    for i in range(4):s.ell((0,-1.46-.42*i,.70*b+.010*i),(.070,.070,.05),8,34+i,0)
    if legs:
        for g in(-1,1):
            q=kick*g*.35;s.ell((g*.62,-3.02,.04),(.54,.48,.48),6,30,.3,rot=(0,0,g*40));s.chain([(g*.68,-3.05,.12),(g*1.10,-3.44+q,.42),(g*1.18,-3.64+q,.46)],[.45,.40,.35],6,80+g,.14)
            s.chain([(g*1.16,-3.66+q,.44),(g*.92,-4.10+q,.32),(g*.72,-4.38+q,.24)],[.34,.31,.25],6,82+g,.10);s.chain([(g*.72,-4.38+q,.24),(g*.66,-4.56+q,.40),(g*.72,-4.64+q,.66)],[.25,.25,.21],7,84+g,.08)
def wrapd(s,b):
    """blanket wrapped to the chest: a soft cocoon with a crossed fold"""
    s.ell((0,-1.95,-.12),(1.12*b,1.00,.86*b),10,20,.0);s.ell((0,-2.95,-.12),(1.02*b,1.10,.86*b),10,20,.5);s.ell((0,-3.95,-.12),(.72,.80,.66),10,20,.5)
    s.ell((0,-1.06,-.22),(1.06,.42,.60),10,23,.1)
def hatf(s):
    s.ell((0,.14,-.02),(1.05,1.10,1.18),12,24);s.box((0,-1.09,0),(2,1.5,2),.05,12,24,0.,1,rot=(7,0,0))
    for i in range(20):
        a,b=[j/20*2*math.pi for j in(i,i+1)];f=lambda a:(1.01*math.cos(a),.44-.13*math.sin(a),1.11*math.sin(a)-.02);s.cone(f(a),f(b),.10,.10,7,25,.03)
DOWN=dict(sh=(.74,-1.42,-.02),el=(1.22,-2.02,.10),wr=(1.18,-2.62,.28),HR=rotm(0,20,6),e=.55)
FIST=dict(sh=(.74,-1.42,-.02),el=(1.34,-1.70,.16),wr=(1.30,-1.10,.42),HR=rotm(12,0,172),e=.0)
FIS2=dict(sh=(.74,-1.42,-.02),el=(1.30,-1.80,.30),wr=(1.00,-1.24,.66),HR=rotm(12,0,196),e=.0)
FOLD=dict(sh=(.74,-1.42,-.02),el=(1.20,-2.05,.36),wr=(.60,-2.20,.92),HR=rotm(0,0,-70),e=.35)
LOOSE=dict(sh=(.74,-1.42,-.02),el=(1.52,-1.78,-.06),wr=(1.98,-2.28,-.18),HR=rotm(0,24,40),e=.95)
def mixp(a,b,k):
    from scipy.spatial.transform import Rotation as Ro,Slerp
    return dict(sh=a['sh'],el=L_(a['el'],b['el'],k),wr=L_(a['wr'],b['wr'],k),HR=Slerp([0,1],Ro.from_matrix(np.stack([a['HR'],b['HR']])))([k]).as_matrix()[0],e=a['e']*(1-k)+b['e']*k)
def flip(p):f=lambda q:(-q[0],q[1],q[2]);F=np.diag([-1.,1,1]);return dict(sh=f(p['sh']),el=f(p['el']),wr=f(p['wr']),HR=F@p['HR']@F,e=p['e'],mir=-1)
def baby(br=0.,w=300,h=520,cx=0,cy=-1.9,sc=66,R0=None,roll=0,rx=8,turn=0,tilt=0,R_=DOWN,L_a=DOWN,lid=1.,o=0.,cry=0.,suck=0.,wrap=False,hat=False,legs=True,aol=.55,hk=.44,brow=0.,kick=0.,cool=0.,nobody=False):
    s=S();R=rotm(rx,0,roll) if R0 is None else R0;R2=R@rotm(tilt,turn,0);b=1+.028*br
    s.at(R2);head(s,o,cry,suck)
    if hat:hatf(s)
    s.at(R)
    if not nobody:
        if wrap:wrapd(s,b)
        else:
            trunk(s,b,legs,kick)
            if L_a:arm(s,R,**dict(flip(L_a),hk=hk))
            if R_:arm(s,R,**dict(R_,hk=hk))
    O=s.render(w,h,cx,cy,sc,7,aol);PW=O['P'];Q=PW@R2;x,y,z=Q[...,0],Q[...,1],Q[...,2];QB=PW@R;bx,by=QB[...,0],QB[...,1];m=O['m'].copy();N=lambda a,sd:noise(h,w,a,sd);bm=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
    hd=(m>0)&(m<=3)&(np.abs(x)<1.1)&(np.hypot(x,(y-.05))<1.14)&(z>-1.2);bump=np.zeros((h,w))
    rr=y-(.60-.10*z-.40*np.abs(x)**2.4)+.02*N(3,6);at0=np.arctan2(x-.12,y-.95);st=.5+.5*np.sin(at0*40+2.2*np.sin(np.hypot(x-.12,y-.95)*5)+1.2*N(4,8));dn=np.clip((rr+.16)/.26,0,1)*.95+.34*(st-.5)*np.clip((.5-rr)*4,0,1)+.3*np.clip((rr-.2)*3,0,1);hair=hd&(rr>-.16)&(bm<dn)&(m==1)
    bump+=np.where((m==6)|(m==7),.012*np.sin(by*9+2*np.sin(bx*3))+.012*N(5,4),0)
    kn=np.abs(((bx*7+np.where((np.floor(by*7)%2)>0,.5,0))%1)-.5);bump+=np.where(m==10,.020*np.sin((bx*.8+by)*6+1.5*np.sin(bx*3))+.010*N(5,4)+.010*np.sin(bx*44)*np.sin(by*44),0)+np.where(m==11,.012*np.sin((bx+by)*40),0)+np.where(m==12,.014*np.sin(at0*30)+.008*np.sin(y*56),0)
    lw=.150+.10*cry-.030*suck-.02*(o>0)*(1-cry);lu=np.clip(1-(x/lw)**2,0,1);yc=-.612-o*.10;up_=lu**.65*(.050+.020*np.clip(np.abs(x)/.05,0,1)*np.clip(1-np.abs(x)/lw,0,1)*1.6+.075*o);lo_=lu**.6*(.068+.085*o);lipz=(np.abs(x)<lw)&(y<yc+up_)&(y>yc-lo_)&hd;m[(m==2)&~lipz]=1;m[(m==1)&lipz&(z>.6)]=2
    face=hd&(rr<.05)&(m==1);tint=.02*N(5,2)*(m==1)+np.where(face,.10*np.exp(-((x/.62)**2+((y+.74)/.30)**2)),0)
    # little leaves on the suit
    u1,u2=bx*2.3,by*2.3;fx=(u1+.5*np.floor(u2))%1-.5;fy=u2%1-.5;leaf=(m==6)&(np.hypot((fx+fy)*1.0,(fx-fy)*2.2)<.20);mm=m.copy();mm[hair]=4;fd=[np.abs(by-(-1.95-.80*bx-.18*bx*bx)),np.where(bx>-.28,np.abs(by-(-1.70+.62*bx)),9)];fold=(m==10)&((fd[0]<.085)|(fd[1]<.075));mm[fold]=11;tint=tint-.22*((m==10)&(by<-1.95-.80*bx-.18*bx*bx-.085)&(by>-1.95-.80*bx-.18*bx*bx-.20));mm[leaf]=8;mm[(m==12)&(((y*2.4)%1)<.3)]=7
    sk=SKN*np.array([1-.22*cool,1-.08*cool,1+.04*cool]);
    im,M=shade(dict(O,m=mm),{1:(sk,.10,1.10),2:(LIPP*np.array([1-.18*cool,1-.05*cool,1+.03*cool]),.16,1.05),3:(MTH,0,.9),4:(HAIR,.03,1.02),6:(GRN_,.02,1.0),7:(CRM,.02,1.02),8:(CRM,.05,1.),10:(WRP,.02,1.04),11:(CRM,.04,1.05),12:(GRN_[1:],.02,1.05)},ol=(24,10,30),dz=.8,edge=.12,bump=bump,tint=tint)
    im=im.astype(float);warm=np.array([236,96,86]);ck=np.exp(-(((np.abs(x)-.50)/.30)**2+((y+.46)/.24)**2));k=face&(ck*(.62-.4*cool+.3*cry)>bm);im[k]=im[k]*.70+warm*.30;k=face&(np.exp(-(((x)/.13)**2+((y+.33)/.12)**2))*(.5-.3*cool)>bm);im[k]=im[k]*.8+warm*.2
    for g in(-1,1):
        u_=(x-g*.37)/.235;c=np.sqrt(np.clip(1-u_*u_,0,1));lo=-.175-.075*c*(1-1.3*cry)+.02*u_*g;op=1-lid;up=lo+op*.25*c;ey=face&(np.abs(u_)<1.0)&(z>.5)
        if op>.05:
            k=ey&(y>lo)&(y<up);im[k]=np.where((bm<.7)[...,None],(248,242,238),(224,214,216))[k];r=np.hypot((x-g*.36),(y+.135));i=k&(r<.140);im[i]=(58,30,22);im[k&(r<.080)]=(12,6,10);im[k&(np.hypot(x-g*.36+.045,y+.088)<.036)]=(255,255,255)
        k=ey&(np.abs(y-up)<max(.017,.72/sc)+.008*(1-np.abs(u_)));im[k]=(56,22,30)
        if op<.5 and cry<.5:
            for j in np.linspace(-.8,.85,5 if sc<80 else 7):k=ey&(np.abs(u_-j-(lo-y)*1.2*j)<max(.035,.5/sc/.235))&(y<lo)&(y>lo-.036);im[k]=(96,46,44)
        yb=.17+.03*op+.05*np.sqrt(np.clip(1-u_*u_*.8,0,1))-(brow+cry)*(1-g*u_)*.05;k=face&(np.abs(u_)<1.05)&(np.abs(y-yb)<.032)&(bm<.55);im[k]=im[k]*.5+np.array([70,38,34])*.5
        if cry>.3:k=face&(np.abs(x-g*.075-.02*g*(y-.1))<max(.014,.5/sc))&(np.abs(y-.09)<.07)&(z>.6);im[k]=im[k]*.70
        k=face&(np.hypot((x-g*.058)/.032,(y+.395)/.022)<1)&(z>.8);im[k]=(96,34,38)
    y0=o*.17
    if o>.05:
        X=x/(.08+.125*cry);Y=(y+.61+y0*.6)/(.014+.150*o);k=hd&(m<=3)&(np.hypot(X,Y)<1)&(z>.4);im[k]=(58,10,26);k2=k&(np.hypot(X/.75,(Y+.62)/.55)<1);im[k2]=(206,84,92);im[k2&(np.hypot(X/.5,(Y+.55)/.3)<1)]=(236,124,124);im[k&(Y>.62)]=(232,130,130)
    else:ym=-.614+.030*(np.abs(x)/.16)**2;k=(m<=2)&(m>0)&hd&(np.abs(x)<.155)&(np.abs(y-ym)<max(.013,.55/sc))&(z>.6);im[k]=(104,30,42)
    pt=lambda p:(float((p[0]-cx)*sc+w/2),float(h/2-(p[1]-cy)*sc));B=lambda *q:pt(R@np.array(q,float));Hh=lambda *q:pt(R2@np.array(q,float))
    return dict(im=np.clip(im,0,255).astype(np.uint8),m=M,face=Hh(0,-.3,1),mouth=Hh(0,-.62,1),belly=B(0,-2.3,.9),chest=B(0,-1.75,.7),head=Hh(0,.4,.9))
# lying on her back in the side view: head to the left, we look from the side and a little from above
SIDE=np.array(rotm(38,0,0)@rotm(0,0,78))
TOP=dict(cx=0,cy=-1.75,sc=62,rx=8);BIG=dict(cx=.0,cy=-.55,sc=104,roll=7,rx=6,turn=-10)
LOOSE=dict(sh=(.74,-1.42,-.02),el=(1.44,-1.80,-.06),wr=(1.72,-2.42,-.16),HR=rotm(0,24,24),e=.95)
SD=dict(wrap=True,R0=SIDE,cx=1.62,cy=-.05,sc=45,h=200,w=300)
if __name__=='__main__':
    import time;t0=time.time();from multiprocessing import Pool
    P=lambda i,n:.5-.5*math.cos(i/n*2*math.pi)
    if 't' in sys.argv:
        show([rgba(d['im'],d['m']) for d in(baby(**SD),baby(R_=LOOSE,L_a=DOWN,cool=.6,**TOP),baby(wrap=True,hat=True,**TOP),baby(lid=.05,hat=True,o=.2,L_a=None,R_=None,**BIG),baby(suck=1,o=.18,lid=.35,L_a=None,R_=None,**BIG),baby(cry=1,o=1,hat=True,R_=FIST,L_a=FIST,**BIG))],D+'t/baby.png',2,bg=(150,90,120),cols=6);sys.exit()
    J=[('side%d'%i,dict(SD,br=P(i,6),cool=.35)) for i in range(6)]+[('sidc%d'%i,dict(SD,br=P(i,4),cry=1.,o=[.8,1,1,.6][i],cool=0)) for i in range(4)]
    J+=[('yest%d'%i,dict(TOP,br=P(i,8),lid=.0 if i!=5 else 1.,o=.25+.3*P(i*2,8),R_=mixp(FIST,FIS2,P(i,8)),L_a=mixp(FIS2,FIST,P(i,8)),kick=math.sin(i/8*2*math.pi),turn=9*math.sin(i/8*2*math.pi))) for i in range(8)]
    J+=[('fall%d'%i,dict(TOP,R_=mixp(FOLD,LOOSE,i/7),L_a=DOWN,cool=.4,turn=-8,tilt=0)) for i in range(8)]
    J+=[('quiet%d'%i,dict(TOP,br=P(i,6),R_=LOOSE,L_a=DOWN,cool=.4,turn=-8)) for i in range(6)]
    J+=[('hat%d'%i,dict(TOP,br=P(i,6),wrap=True,hat=True,cool=.15,turn=-4)) for i in range(6)]
    J+=[('cry%d'%i,dict(TOP,br=P(i,6),cry=1.,o=.65+.35*P(i,6),hat=True,R_=mixp(FIST,FIS2,.5*P(i,6)),L_a=mixp(FIST,FIS2,.5*P(i+3,6)),kick=math.sin(i/6*2*math.pi),turn=6*math.sin(i/6*2*math.pi))) for i in range(6)]
    J+=[('suck%d'%i,dict(BIG,lid=.10,suck=P(i,4),o=.18,L_a=None,R_=None)) for i in range(4)]+[('weak%d'%i,dict(BIG,cool=.4,o=.10,br=P(i,4),L_a=None,R_=None,suck=[0,0,.3,0][i])) for i in range(4)]
    J+=[('bcry%d'%i,dict(BIG,cry=1.,o=.7+.3*P(i,4),hat=True,L_a=FIST,R_=FIST)) for i in range(4)]+[('mini0',dict(wrap=True,R0=SIDE,cx=1.62,cy=-.05,sc=18.5,w=120,h=64)),('wake0',dict(BIG,lid=.5,hat=True,L_a=None,R_=None)),('wake1',dict(BIG,lid=.05,hat=True,o=.2,L_a=None,R_=None)),('bhat0',dict(BIG,hat=True,cool=.2,L_a=None,R_=None))]
    O={}
    for n,k in J:O[n]=baby(**k)
    pickle.dump(O,open(AD+'baby.pkl','wb'));print('ok',time.time()-t0)
