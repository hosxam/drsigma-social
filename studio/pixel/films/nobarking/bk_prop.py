"""small ray-marched things: thermometer, hourglass, cells, bacteria, gut lining cells, bottles, drip, analyser, dog, kennel, planks, farmhouse"""
import sys;sys.path.insert(0,'/home/claude/px/vid/nobarking')
from r3 import *
import bk_micro as BM_
from film3 import VT,SK,txt
WHT=hx('4a4668 7a76a0 a8a6c8 cfcfe4 eceef8 ffffff ffffff');ROS=hx('4a1028 7c2444 b04864 d87888 f0a8ac fcd4ce ffece6');LCD=hx('4e7a5e 6c9c74 8cbc88 aad8a0 c4eab4');DK=hx('101024 20203a 34345a 505078 8080a4');STL=hx('2a3048 4c5674 76809e a4aec6 ced6e4 f0f4fa ffffff')
BRS=hx('3a1c04 6e3c08 a8660e d8921c f6bc3c fee078 fff6c4');GLS=hx('1c3450 34587a 5a88a8 8cb8d0 bcdcea e6f6fc ffffff');SND=hx('8a4a14 b86e20 dc9434 f4ba54 fedc88 fff4c4');WDD=hx('24101a 442028 6a3630 90503a b67248 d89a64 f2c690')
TAU=2*math.pi
def tile(h,w):return np.tile(B8,(h//8+1,w//8+1))[:h,:w]
def therm(on,sc=50,w=300,h=110):
    s=S();s.at(rotm(14,0,0));s.box((.35,0,0),(1.62,.46,.22),.20,1,0);s.cone((-1.15,0,0),(-1.95,0,0),.30,.14,1,0,.25);s.cone((-1.95,0,0),(-2.62,0,0),.12,.09,4,1,.02);s.ell((-2.62,0,0),(.13,.10,.10),4,1)
    s.box((.18,.0,.24),(1.02,.34,.05),.05,3,3);s.box((.18,.0,.285),(.92,.27,.04),.03,5,4);s.ell((1.58,0,.22),(.22,.22,.10),2,5);o=s.render(w,h,-.30,0,sc,4,.4)
    im,m=shade(o,{1:(WHT,.3,1.05),2:(ROS,.4,1.05),3:(ROS,.2,1.),4:(STL,.6,1.1),5:(LCD if on!=1 else np.minimum(255,LCD+34),.05,1.25)},dz=.6,edge=.10,ol=(20,14,38))
    if on>=0:cx=int(w/2+(.18+.30)*sc);txt(im,(cx,h//2-1),'38.4',VT(32),(16,40,34),'mm')
    return rgba(im,m)
def glass_(lv,sc=52,w=150,h=250):
    """hourglass; lv = share still in the top bulb"""
    s=S();s.at(rotm(9,18,0))
    for y in(-1,1):s.ell((0,y*2.05,0),(1.02,.17,1.02),1,0);s.ell((0,y*1.88,0),(.86,.12,.86),1,8)
    for a in(20,140,260):x,z=.82*math.cos(math.radians(a)),.82*math.sin(math.radians(a));s.cone((x,-1.9,z),(x,1.9,z),.075,.075,1,1);[s.ell((x,y,z),(.12,.12,.12),1,1) for y in(-1.2,0,1.2)]
    for y in(-1,1):s.ell((0,y*.98,0),(.70,.84,.70),2,2,.14)
    s.cone((0,-.3,0),(0,.3,0),.13,.13,2,2,.22);o=s.render(w,h,0,0,sc,4,.4);Q=o['P'];R_=s.R;q=Q@R_;x,y=q[...,0],q[...,1];m=o['m'].copy();b=m==2;r=np.abs(x)
    top=.18+1.25*lv;m[b&(y>.02)&(y<top-.10*np.exp(-(x/.22)**2)*(lv>.02))&(r<.62)]=3;pile=-1.78+1.35*(1-lv)-.42*r;m[b&(y<pile)&(r<.64)]=3
    if .01<lv<.99:m[b&(r<.035)&(y<.15)&(y>pile-.02)]=3
    im,M=shade(dict(o,m=m),{1:(BRS,.6,1.05),2:(GLS,.7,1.0),3:(SND,.15,1.1)},dz=.7,edge=.16,ol=(24,14,34),tint=.05*noise(h,w,1.,3)*(m==3))
    k=b&(np.abs(x+.42)<.045)&(np.abs(np.abs(y)-.98)<.45);im[k]=(255,255,255);return rgba(im,M)
def pill(sc=40,w=110,h=80):
    s=S();s.at(rotm(52,0,-14));s.ell((0,0,-.05),(1.,1.,.30),1,0);s.ell((0,0,.10),(.94,.94,.24),1,0,.05);s.box((0,0,.36),(.95,.06,.10),.01,2,0,0,1);o=s.render(w,h,0,0,sc,3,.4);return rgba(*shade(o,{1:(WHT,.2,1.25),2:(WHT[1:4],.1,.9)},dz=.6,edge=.3,ol=(26,20,44)))
def fib(n):i=np.arange(n)+.5;p=np.arccos(1-2*i/n);t=np.pi*(1+5**.5)*i;return np.stack([np.cos(t)*np.sin(p),np.sin(t)*np.sin(p),np.cos(p)],1)
# ---- cells: soft pearl neutrophils with a lobed violet nucleus, blue-violet parents that divide
PRL=hx('4a2440 7c4662 aa7088 d29cac f0c6cc fee6e4 ffffff');NUC=hx('1e0a3c 3c1864 5c2c90 7e48b8 a472d6 ccA6f0 f0dcff'.lower());PAR=hx('142450 24407c 3c62a8 5c88cc 88b0e6 b8d4f8 ecf6ff')
def neut(sc,ph):
    z=int(sc*2.6)|1;s=S();s.at(rotm(10,-10,5*math.sin(ph)));s.ell((0,0,0),(.96+.03*math.sin(ph),.94-.03*math.sin(ph),.86),1,0)
    for i,q in enumerate(fib(38)):s.ell(q*(.90+.03*math.sin(ph+i))*np.array([1,.97,.88]),(.16,.16,.16),1,0,.16)
    s.ell((.02,.0,.92),(.70,.66,.50),3,0,.05,1)
    L=[(-.36,.20,.30),(-.08,-.12,.32),(.24,.10,.32),(.36,-.26,.28)]
    for p in L:s.ell(p,(.21,.20,.20),2,6,.10)
    for a,b in zip(L,L[1:]):s.cone(a,b,.07,.07,2,6,.08)
    o=s.render(z,z,0,0,sc,3,.5);return rgba(*shade(o,{1:(PRL,.3,1.0),2:(NUC,.35,1.08),3:(PRL*np.array([.96,.84,.90]),.05,.95)},dz=.7,edge=.14,tint=.06*noise(z,z,1.2,5)*(o['m']==3),ol=(38,12,40)))
def par(sc,q,ph):
    """parent cell; q 0 one .. 1 two"""
    w=int(sc*(2.6+1.9*q))|1;z=int(sc*2.6)|1;s=S();s.at(rotm(8,-8,0));d=.86*q
    for g in(-1,1):s.ell((g*d,0,0),(.92-.10*q,.92-.10*q,.84-.08*q),1,0 if q<.93 else (0 if g<0 else 1),.16)
    for g in(-1,1):s.ell((g*d,0,.86),(.58,.56,.44),3,0 if q<.93 else (0 if g<0 else 1),.04,1)
    for g in(-1,1):s.ell((g*max(d,.0)*1.02,-.02,.24),(.44,.44,.36),2,6 if q<.4 else (6 if g<0 else 7),.10)
    o=s.render(w,z,0,0,sc,3,.5);return rgba(*shade(o,{1:(PAR,.3,1.0),2:(NUC,.35,1.05),3:(PAR*.92,.05,.95)},dz=.7,edge=.14,ol=(14,14,48)))
def husk(sc,ph):
    z=int(sc*2.4)|1;s=S();s.at(rotm(8,0,ph*40));
    for i,q in enumerate(fib(14)):s.ell(q*np.array([.5,.42,.4]),(.26,.22,.2),1,0,.1)
    o=s.render(z,z,0,0,sc,3,.6);return rgba(*shade(o,{1:(hx('2a2432 463c50 665a70 8a7e90 b0a6b2'),.1,.95)},dz=.7,edge=.2,ol=(20,14,28)))
# ---- bacteria: three kinds that live in the gut
BG=hx('0c2a1c 1a5434 2e8850 56b86c 94e08c d0f8b4 ffffff');BT=hx('0a2440 145080 2480b4 4cb4d8 90dcee d0f6fc ffffff');BO=hx('4a1c08 8a3c10 c8681c f09a38 fcc870 fff0bc ffffff')
def rod(sc,ph,pal,bend=0.,hair=True):
    w=int(sc*5.0)|1;h=int(sc*2.8)|1;s=S();s.at(rotm(12+8*math.sin(ph),0,0));n=5;P=[(x,bend*(x*x-.6)+.05*math.sin(ph+x*2),0) for x in np.linspace(-1.1,1.1,n)];s.chain(P,[.45,.47,.47,.47,.45],1,0,.1)
    r=np.random.default_rng(3)
    if hair:
        for i in range(20):x=r.uniform(-1.3,1.3);a=math.pi/2*(1 if i%2 else -1)+r.uniform(-1.2,1.2);y=bend*(x*x-.6);p=np.array([x,y+.40*math.sin(a),.40*math.cos(a)]);s.cone(p,(x+.08*math.sin(ph+i),y+.72*math.sin(a),.72*math.cos(a)),.03,.018,2,5)
    o=s.render(w,h,0,0,sc,3,.4);return rgba(*shade(o,{1:(pal,.45,1.08),2:(pal[1:5],.1,1.)},dz=.6,edge=.4,tint=.05*noise(h,w,1.5,2),ol=(10,16,34)))
def coc(sc,ph,pal):
    w=int(sc*4.6)|1;h=int(sc*2.6)|1;s=S();
    for i,x in enumerate((-1.1,0,1.1)):s.ell((x,.12*math.sin(ph+i*1.6),0),(.62,.62,.6),1,0,.10)
    o=s.render(w,h,0,0,sc,3,.4);return rgba(*shade(o,{1:(pal,.45,1.08)},dz=.6,edge=.4,ol=(34,14,20)))
# ---- lining cells: tall, brush border on top, nucleus low
LIN=hx('4a1430 7e2a44 b44a58 dc7468 f49c80 fec6a4 ffeada');LN2=hx('3a1a4a 5e2e6c 8a4a8c b46ea4 d898bc f2c4d6 ffeef2');BRU=hx('6a2c4c a4506c d88490 f8b8b0 ffe2d2 ffffff');TIR=hx('2e2038 4a3850 6a566c 8c788a b09cac d2c2ca')
def lin(seed,ph=0.,ill=0.,sc=30,w=60,h=210):
    r=np.random.default_rng(seed);s=S();s.at(rotm(6,-6+r.uniform(-4,4),r.uniform(-1.2,1.2)));H_=2.55*(1-.30*ill);W_=.60*(1-.34*ill);yb=-2.9
    s.box((0,yb+H_,0),(W_,H_,.52),.26,1,0);s.ell((0,yb+.5*H_,.0),(W_+.06,H_*.5,.55),1,0,.2);cy=yb+.62*H_
    s.ell((0,cy,.62),(.46*(1-.2*ill),.66*(1-.2*ill),.36),4,0,.05,1);s.ell((0,cy,.30),(.33*(1-.2*ill),.50*(1-.25*ill),.28),2,6)
    if ill<.6:
        for i in range(9):x=lp_(-W_*.86,W_*.86,i/8);s.cone((x,yb+2*H_-.05,.18),(x+.03*math.sin(ph+i),yb+2*H_+.42,.18),.075,.06,3,7);s.cone((x+.05,yb+2*H_-.05,-.12),(x+.05+.03*math.sin(ph+i+1),yb+2*H_+.38,-.12),.07,.055,3,7)
    o=s.render(w,h,0,0,sc,3,.5);p=(LIN if seed%2 else LN2) if ill<.6 else TIR;p=p*(1-ill*.35)+TIR.mean(0)*ill*.35 if ill<.6 else p
    return rgba(*shade(o,{1:(p,.3,1.02),2:(NUC,.35,1.05 if ill<.6 else .7),3:(BRU,.3,1.05),4:(p*.86,.05,.92)},dz=.7,edge=.16,tint=.05*noise(h,w,2.,seed+3),ol=(38,8,34)))
lp_=lambda a,b,k:a+(b-a)*k
# ---- tumour lump (grey violet, crowded) that breaks up
TUM=hx('1e1a34 38305a 5a4c80 8070a4 aa98c6 d2c4e2 f4ecfa')
def tum(k,sc=46,w=230,h=230):
    s=S();s.at(rotm(10,20,0));r=np.random.default_rng(4)
    for i,q in enumerate(fib(44)):
        d=1.45+r.uniform(-.12,.16)+k*r.uniform(.05,.8);R_=.44*(1-.55*k*r.uniform(.4,1.))
        if r.uniform()<k*.55:continue
        s.ell(q*d,(R_,R_,R_),1,0,.04);s.ell(q*(d+R_*.62),(R_*.5,R_*.5,R_*.5),2,3,.02)
    if k<.5:s.ell((0,0,0),(1.4*(1-k*.4),)*3,1,0,.1)
    o=s.render(w,h,0,0,sc,3.5,.6);return rgba(*shade(o,{1:(TUM,.25,1.0),2:(NUC,.35,1.0)},dz=.7,edge=.14,tint=.05*noise(h,w,1.5,6),ol=(18,10,36)))
# ---- analyser: a drum of tubes turning under a lid
def drum(ph,sc=62,w=270,h=190):
    s=S();s.at(rotm(48,0,0));s.box((0,-.05,-.62),(2.0,1.35,.42),.22,1,0);s.ell((0,0,-.18),(1.16,1.16,.34),1,0,.0,1);s.ell((0,0,-.24),(.99,.99,.16),3,2);s.ell((0,0,-.05),(.24,.24,.18),4,3)
    for i in range(8):
        a=ph+i*TAU/8;x,y=.68*math.cos(a),.68*math.sin(a);s.cone((x,y,-.10),(x*1.06,y*1.06,.14),.135,.135,5 if i else 6,4);s.ell((x*1.08,y*1.08,.17),(.165,.165,.08),7 if i%2 else 2,5)
    s.box((1.62,-.75,-.18),(.22,.36,.05),.04,3,6);o=s.render(w,h,0,-.10,sc,4,.45);return rgba(*shade(o,{1:(WHT,.3,1.03),2:(ROS,.4,1.),3:(DK,.3,1.05),4:(STL,.6,1.05),5:(GLS,.5,1.),6:(hx('3a0612 7a1024 b8243a e8505a fca09a'),.4,1.),7:(hx('201048 42247e 6a44b4 9a74dc cdb2f6'),.4,1.)},dz=.6,edge=.14,ol=(20,14,38)))
def gauze(sc=60,w=190,h=150):
    s=S();s.at(rotm(38,0,-8));s.box((0,0,0),(1.2,.95,.08),.06,1,0);s.box((.03,.03,.10),(1.12,.88,.05),.05,1,1);o=s.render(w,h,0,0,sc,3,.4);q=o['P']@s.R;x,y=q[...,0],q[...,1];t=(-.10*((np.abs((x*9)%1-.5)<.16)|(np.abs((y*9)%1-.5)<.16)))*(o['m']>0)
    im,m=shade(o,{1:(WHT,.05,1.08)},dz=.5,edge=.10,tint=t,ol=(40,34,60));k=np.hypot(x-.05,(y-.02)*1.1)<.13+.03*np.sin(np.arctan2(y,x)*5);im[k&m]=(246,232,164);k=np.hypot(x-.05,(y-.02)*1.1)<.06;im[k&m]=(232,208,120);return rgba(im,m)
# ---- farm
FUR=hx('2a140c 4e2814 7c4420 a86832 cc8e4a e8b872 fce0a8');SAD=hx('0e0a16 1c1624 302636 4a3a48 6c565e 947a78');TNG=hx('5a1020 98283c d05868 f0909a');NOS=hx('060610 101020 26263c 6a6a88')
def dog(op,lean=0.,ry=-24,sc=64,w=330,h=250,tag=True):
    """watch dog, looks left. op jaw 0..1"""
    s=S();B=rotm(6,ry,0);s.at(B,(0,0,0));L=lean
    s.ell((-.55-.05*L,.02,0),(.62,.52,.40),1,0);s.ell((.20,.04,0),(.80,.37,.32),1,0,.25);s.ell((.82,.02,0),(.46,.45,.36),1,0,.25)
    hx_,hy=-1.38-.10*L,1.0+.06*L-.05*op;s.cone((-.78,.22,0),(hx_+.16,hy-.20,0),.38,.26,1,0,.22)
    for i in range(16):                                     # ruff
        a=i/16*TAU;s.cone((-1.0+.10*math.sin(a),.46+.30*math.sin(a)*.3,.30*math.cos(a)),(-.98+.16*math.sin(a),.16+.2*math.sin(a),.40*math.cos(a)),.14,.05,1,0,.10)
    T_=np.array([hx_,hy,0]);s.at(B@rotm(0,0,-10*op-4),B@T_)
    s.ell((0,0,0),(.33,.29,.27),1,0,.15);s.cone((-.14,-.05,0),(-.58,-.10,0),.19,.115,1,0,.12);s.ell((-.68,-.045,0),(.075,.065,.075),3,7)
    s.at(B@rotm(0,0,-10*op-4)@rotm(0,0,34*op),B@(T_+np.array([-.02,-.13,0])));s.cone((0,-.02,0),(-.50,-.06,0),.115,.068,1,8,.05);s.cone((-.08,.045,0),(-.44,.03,0),.075,.055,4,9)
    s.at(B@rotm(0,0,-10*op-4),B@T_)
    for g in(-1,1):s.cone((.10,.20,g*.17),(.16+.05*op,.58,g*.23),.13,.025,1,0,.06);s.ell((-.21,.085,g*.215),(.048,.050,.04),3,10)
    for g in(-1,1):s.cone((-.30,-.17,g*.06),(-.31,-.225,g*.06),.022,.006,5,11);s.cone((-.52,-.18,g*.05),(-.53,-.235,g*.05),.020,.005,5,11)
    s.at(B)
    for g,o_ in((-1,.10),(1,-.06)):
        z=g*.22;s.chain([(-.66+o_,-.15,z),(-.70+o_,-.72,z),(-.72+o_,-1.28,z)],[.19,.105,.080],1,12 if g>0 else 13,.03);s.ell((-.79+o_,-1.33,z),(.15,.085,.11),1,12 if g>0 else 13,.06)
        s.chain([(.84+o_,-.05,z),(.70+o_,-.55,z),(1.03+o_,-.88,z),(.95+o_,-1.28,z)],[.31,.155,.085,.070],1,14 if g>0 else 15,.05);s.ell((.88+o_,-1.33,z),(.15,.085,.11),1,14 if g>0 else 15,.06)
    s.chain([(1.18,.18,0),(1.52,.26+.05*op,0),(1.84,.54+.08*op,.0),(1.94,.92+.10*op,0)],[.10,.15,.13,.04],1,0,.10)
    n=18;c0=np.array([-1.08-.06*L,.58,0])
    for i in range(n):
        a,b=i/n*TAU,(i+1)/n*TAU;f=lambda q:c0+np.array([-.13*math.sin(q)-.06,-.37*math.sin(q)-.14,.44*math.cos(q)]);s.cone(f(a),f(b),.062,.062,6,16)
    if tag:s.ell((-1.30-.06*L,.0,.16),(.14,.16,.05),7,17)
    o=s.render(w,h,-.05,-.05,sc,4,.5);q=o['P']@B;x,y=q[...,0],q[...,1];m=o['m'].copy();f=noise(h,w,1.6,4,1.6);k=(m==1)&(y+.03*f>.20-.10*np.abs(x))&(x>-.62)&(x<1.35)&(y<.75);m[k]=2;k=(m==1)&(x>1.45)&(y+.08*f>.36);m[k]=2;k=(m==1)&(x<hx_-.36)&(y+.03*f>hy-.17);m[k]=2
    im,M=shade(dict(o,m=m),{1:(FUR,.05,1.05),2:(SAD,.10,1.05),3:(NOS,.8,1.),4:(TNG,.3,1.),5:(WHT,.2,1.1),6:(ROS,.4,1.05),7:(BRS,.6,1.15)},dz=.8,edge=.12,tint=.035*f*((m==1)|(m==2)),ol=(14,8,20));P_=(np.array([-1.30-.06*L,.0,.2])@B.T);pt=(w/2+(P_[0]+.05)*sc,h/2-(P_[1]+.05)*sc);M_=(np.array([hx_-.7,hy-.15,0])@B.T);return rgba(im,M),pt,(w/2+(M_[0]+.05)*sc,h/2-(M_[1]+.05)*sc)
RUF=hx('1c0e24 34183a 54284e 7c3e60 a65c70 cc868a');BRD=hx('1a1626 302a3e 4c4458 6e6474 94888f bcb0ac');BLK=hx('04040c 0a0a16 121222 1c1c30')
def kennel(sc=54,w=200,h=190):
    s=S();s.at(rotm(12,32,0))
    s.box((0,-.35,0),(1.0,.80,1.05),.03,1,0);s.ell((0,-.35,1.02),(.50,.52,.30),3,0,.0,1);s.box((0,-.85,1.0),(.50,.42,.60),.02,3,0,0,1)
    for g in(-1,1):s.box((g*.60,.80,0),(.86,.07,1.28),.02,2,1,0,0,(0,0,-g*40))
    for y in np.linspace(-1.05,.35,7):
        for g in(-1,1):s.box((g*.985,y,0),(.03,.014,1.062),.0,4,2)
    s.box((0,-1.18,0),(1.1,.06,1.16),.02,4,3);o=s.render(w,h,0,-.05,sc,4,.5);m=o['m'].copy();q=o['P']@s.R;hole=(np.hypot(q[...,0]/.50,(q[...,1]+.35)/.52)<1)|((np.abs(q[...,0])<.5)&(q[...,1]<-.35)&(q[...,1]>-1.13));k=(q[...,2]>.6)&hole&(m>0);m[k&(m!=2)]=3
    im,M=shade(dict(o,m=m),{1:(WDD,.05,1.0),2:(RUF,.15,1.05),3:(BLK,.0,.9),4:(WDD[:4],.0,.9)},dz=.8,edge=.10,tint=.06*noise(h,w,2,3,5),ol=(10,6,20));k=k&(m!=2);im[k]=np.where((tile(h,w)[k]>.2)[:,None],np.array([16,12,30]),np.array([7,6,16]));return rgba(im,M)
def plank(seed,hgt=1.,sc=40,w=44,h=170,jag=0):
    r=np.random.default_rng(seed);s=S();s.at(rotm(4,-14,r.uniform(-2.5,2.5)));H_=1.75*hgt;s.box((0,-1.95+H_,0),(.36,H_,.09),.05,1,0)
    if not jag:s.box((-.42,-1.95+2*H_,0),(.34,.34,.3),.0,1,0,0,1,(0,0,45));s.box((.42,-1.95+2*H_,0),(.34,.34,.3),.0,1,0,0,1,(0,0,45))
    else:
        for i in range(5):s.box((-.36+i*.18,-1.95+2*H_+.02,0),(.09,.16+r.uniform(0,.22),.3),.0,1,0,0,1,(0,0,r.uniform(-20,20)))
    o=s.render(w,h,0,0,sc,2.5,.5);q=o['P'];t=.06*np.sin(q[...,0]*30+3*noise(h,w,9,seed,.3))+.04*noise(h,w,1.2,seed,.3);return rgba(*shade(o,{1:(BRD,.05,1.05)},dz=.8,edge=.12,tint=t,ol=(10,8,22)))
def rail(L=7.6,sc=40,w=310,h=26):
    s=S();s.at(rotm(4,0,0));s.box((0,0,0),(L/2,.15,.08),.04,1,0);o=s.render(w,h,0,0,sc,2.5,.4);return rgba(*shade(o,{1:(BRD[:5],.05,1.0)},dz=.8,edge=.2,tint=.06*noise(h,w,1.4,5,.1),ol=(10,8,22)))
def house(sc=34,w=210,h=150):
    s=S();s.at(rotm(8,-28,0));s.box((0,-.45,0),(1.7,.80,1.0),.02,1,0)
    for g in(-1,1):s.box((0,.72,g*.60),(1.95,.06,.86),.02,2,1,0,0,(-g*-38 if 0 else g*38,0,0))
    s.box((-1.68,.30,0),(.03,.42,.5),.0,1,0);s.box((.55,-.35,1.0),(.32,.34,.04),.01,3,3);s.box((-.75,-.62,1.0),(.32,.62,.04),.01,4,3);s.box((.55,-.35,1.04),(.34,.02,.03),0,4,4);s.box((.55,-.35,1.04),(.02,.36,.03),0,4,4);s.box((1.0,1.35,-.1),(.18,.4,.18),.02,1,5)
    o=s.render(w,h,0,.05,sc,4,.5);return rgba(*shade(o,{1:(hx('1c2444 2c3860 44547e 64769c 8c9cba b8c4d6'),.05,1.),2:(RUF,.1,1.),3:(hx('f4a83c ffcc5c ffe690 fff6c4'),.0,1.5),4:(DK,.1,.9)},dz=.8,edge=.14,tint=.05*noise(h,w,2,3),ol=(8,8,24)))
def collar(sc=40,w=110,h=60):
    s=S();s.at(rotm(68,0,0));n=20
    for i in range(n):a,b=i/n*TAU,(i+1)/n*TAU;s.cone((math.cos(a),.8*math.sin(a),0),(math.cos(b),.8*math.sin(b),0),.10,.10,1,0,.02)
    s.ell((.5,-.98,.0),(.20,.22,.07),2,1);o=s.render(w,h,0,-.06,sc,3,.4);return rgba(*shade(o,{1:(ROS,.4,1.),2:(BRS,.6,1.1)},dz=.6,edge=.3,ol=(14,8,20)))
if __name__=='__main__' and 'ken' in sys.argv:
    O=pickle.load(open(AD+'prop.pkl','rb'));O['ken']=kennel();O['pill']=pill();O['dog']=[dog(a,b) for a,b in((0,0),(.35,.3),(.8,.8),(1.,1.),(.5,.6),(.1,.2))];pickle.dump(O,open(AD+'prop.pkl','wb'));show([O['ken'],O['pill'],O['dog'][0][0],O['dog'][3][0]],D+'t/ken.png');sys.exit()
if __name__=='__main__':
    import time;t0=time.time();A=sys.argv[1:];T='t' in A
    if T:
        L=[therm(0),therm(1),glass_(.95),glass_(.5),glass_(.1),pill(),neut(24,0),neut(13,1),*[par(20,q,0) for q in(0,.4,.75,1.)],husk(12,0),rod(12,0,BG),rod(12,1,BT,.25,False),coc(9,0,BO),lin(1),lin(2),lin(3,0,.4),lin(1,0,1.),tum(0),tum(.5),tum(1.),drum(0),gauze(),dog(0)[0],dog(1,1)[0],kennel(),plank(1),plank(2),plank(3,.5,jag=1),rail(),house(),collar()]
        show(L,D+'t/prop.png',1.4,bg=(70,90,120),cols=9);print(time.time()-t0);sys.exit()
    O={};n=8
    O['th']=[therm(0),therm(1),therm(-1)];O['hg']=[glass_(q) for q in np.linspace(1,0,17)];O['hgs']=[glass_(q,19,56,92) for q in np.linspace(1,0,17)];O['pill']=pill()
    O['n']={k:[neut(k,i*TAU/n) for i in range(n)] for k in(11,14,24)};O['p']={k:[par(k,q,0) for q in np.linspace(0,1,9)] for k in(12,16)};O['hk']=[husk(9,i) for i in range(4)]
    O['b']={k:[[f(i*TAU/n) for i in range(n)] for f in(lambda p:rod(k,p,BG),lambda p:rod(k,p,BT,.22,False),lambda p:coc(k*.8,p,BO))] for k in(5,8,11,15)}
    O['lin']=[[lin(j,i*TAU/4) for i in range(4)] for j in range(1,7)];O['ill']=[[lin(j,0,q) for q in(0,.2,.4,.55,.8,1.)] for j in range(1,7)]
    O['tum']=[tum(k) for k in np.linspace(0,1,10)];O['drum']=[drum(i*TAU/8/4) for i in range(4)];O['gz']=gauze()
    O['dog']=[dog(a,b) for a,b in((0,0),(.35,.3),(.8,.8),(1.,1.),(.5,.6),(.1,.2))];O['ken']=kennel();O['pl']=[plank(i) for i in range(8)];O['pj']=[plank(20+i,.35+.1*i,jag=1) for i in range(4)];O['rail']=rail();O['house']=house();O['col']=collar()
    O['r']={k:[BM_.rbc(k,rotm(60*math.sin(i*TAU/8)+20,50*math.cos(i*TAU/8),i*45)) for i in range(8)] for k in(9,13)};O['bot']=[BM_.bottle(56,q) for q in np.linspace(0,1,8)];O['bag']=BM_.bag(50);O['ch']=BM_.chamber(40)
    pickle.dump(O,open(AD+'prop.pkl','wb'));print('ok',time.time()-t0)
