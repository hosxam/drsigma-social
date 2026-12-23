"""newborn, asleep: snug swaddle (with hat), and in a romper with bare thighs"""
from r3 import *
SK_=hx('42141c 6e2a2a 984438 ba6450 d48468 e8a284 f4bc9c fcd2b6 ffe4ce fff2e4 ffffff')*[.99,.95,.92]
LIPP=hx('6a2028 983c40 c05c58 dc7874 f0988c fab4a4 fed4c2 ffe8dc')
BLK=hx('241a40 3e3066 5c4c8c 7e70ae a094c8 beb6de d8d2ee ece8f8 f8f6fe ffffff')      # lilac blanket
HEM=hx('5a3a20 8a6034 b88a4c dcb474 f2d49c fce8c0 fff6e0 ffffff')
HAT=hx('0c2a34 144450 1e626c 308488 52a6a2 82c6bc b2e0d4 daf2ea f6fefa ffffff')
BAND=hx('4a1c30 7c3450 b05a74 d88a9a f2b6bc fcdcdc fff2f0')
STAR=hx('6a4a10 a87c24 dcae44 f6d272 fee9a8 fff8dc')
ROMP=hx('4a2a0c 7a4a18 aa7230 d09a50 eabe7c f8d8a6 feeccc fff8ea ffffff')
def head(s):
    s.ell((0,.08,-.05),(.98,1.02,1.06),1,0,.0);s.ell((0,-.40,.22),(.80,.60,.74),1,0,.35)
    for g in(-1,1):s.ell((g*.44,-.50,.58),(.36,.34,.32),1,0,.22)
    s.ell((0,.30,.62),(.70,.40,.36),1,0,.3)
    for g in(-1,1):s.ell((g*.38,-.10,1.08),(.24,.13,.14),1,0,.18,1)
    for g in(-1,1):s.ell((g*.37,-.13,.84),(.235,.17,.155),1,0,.07)
    s.cone((0,-.02,.90),(0,-.30,1.03),.07,.10,1,0,.18);s.ell((0,-.33,1.06),(.125,.10,.11),1,0,.09)
    for g in(-1,1):s.ell((g*.115,-.355,.98),(.075,.065,.08),1,0,.05)
    for g in(-1,1):s.ell((g*.062,-.580,.985),(.095,.042,.065),2,0,.05,rot=(0,0,-g*12))
    s.ell((0,-.66,.95),(.115,.048,.075),2,0,.05)
    for g in(-1,1):s.ell((g*.27,-.57,.88),(.07,.07,.07),1,0,.14)
    s.ell((0,-.90,.72),(.27,.20,.22),1,0,.18)
    s.ell((0,.10,-.06),(1.01,1.08,1.10),4,1);s.box((0,-1.11,0),(2,1.5,2),.05,4,1,0.,1,rot=(7,0,0))
    for i in range(20):
        a,b=[j/20*2*math.pi for j in(i,i+1)];f=lambda a:(.97*math.cos(a),.42-.13*math.sin(a),1.05*math.sin(a)-.05);s.cone(f(a),f(b),.082,.082,5,2,.0)
def ears(s):
    for g in(-1,1):s.ell((g*.99,-.16,-.02),(.11,.23,.17),1,0,.05)
def c7(s,p,r,g=3,m=7):
    from scipy.interpolate import CubicSpline
    n=len(p);q=CubicSpline(np.arange(n),np.array(p,float))(np.linspace(0,n-1,n*4));s.chain(q,[r+.012*math.sin(i*1.1) for i in range(len(q))],m,g,.06)
def swad(s,b):
    s.ell((0,-.05,-.62),(1.16,1.16,.55),7,4,0)
    s.ell((0,-2.55,-.12),(1.22*b,1.75,.92*b),6,3,.0);s.ell((0,-1.45,-.05),(1.14*b,.66,.82*b),6,3,.4);s.ell((.0,-4.0,-.25),(.85,.9,.7),6,3,.4)
    c7(s,[(1.02,-.72,.05),(.70,-1.06,.62),(.10,-1.55,.88*b),(-.45,-2.15,.90*b),(-1.05,-2.85,.48),(-1.35,-3.2,-.3)],.13)
    c7(s,[(-1.04,-.66,.0),(-.80,-.98,.56),(-.42,-1.34,.80*b),(-.06,-1.66,.90*b)],.12)
    c7(s,[(-1.05,-.60,-.15),(-1.12,.0,-.45),(-.8,.7,-.8),(0,1.0,-1.0),(.8,.7,-.8),(1.12,.0,-.45),(1.05,-.6,-.15)],.16)
def romp(s,b):
    s.ell((0,-1.75,-.10),(.98*b,.88,.74*b),6,3,.0);s.ell((0,-2.60,-.08),(1.00*b,.86,.76*b),6,3,.4);s.ell((0,-1.15,-.10),(.80,.36,.52),6,3,.3)
    for g in(-1,1):
        # sleeves, forearms, fists up beside the head
        s.chain([(g*.74,-1.42,-.02),(g*1.20,-1.62,.12)],[.36,.32],6,3,.2);s.chain([(g*1.24,-1.64,.14),(g*1.50,-1.34,.30),(g*1.52,-1.02,.40)],[.235,.21,.17],1,0,.10)
        s.ell((g*1.51,-.80,.44),(.22,.23,.20),1,0,.10)
        for i in range(4):s.ell((g*(1.36+.10*i),-.70+.02*math.sin(i*1.5),.60),(.062,.115,.07),1,10+i,.02)
        s.cone((g*1.31,-.86,.58),(g*1.42,-.78,.66),.06,.055,1,15,.02)
        # legs: thigh out, knee bent, shin in, foot
        s.ell((g*.66,-3.10,.02),(.50,.46,.46),6,3,.25,rot=(0,0,g*38))
        s.chain([(g*.72,-3.18,.10),(g*1.10,-3.62,.34),(g*1.22,-3.86,.40)],[.42,.41,.33],1,20,.12);s.chain([(g*1.22,-3.90,.38),(g*1.02,-4.40,.26),(g*.82,-4.78,.20)],[.32,.31,.21],1,20,.10)
        s.chain([(g*.82,-4.86,.20),(g*.80,-5.00,.42),(g*.86,-5.10,.60)],[.20,.20,.17],1,21,.08)
        for i in range(5):s.ell((g*(.72+.075*i),-5.17+.02*i,.76-.02*i),(.052-.004*i,.058,.07),1,22+i,.02)
    for x in(0,):
        for i in range(4):s.ell((x,-1.45-.42*i,.70*b+.015*i),(.065,.065,.05),8,30+i,0)
def baby(kind='swad',br=0.,w=300,h=520,cx=0,cy=-1.9,sc=66,roll=5,rx=8,ry=0,turn=0):
    s=S();R=rotm(rx,ry,roll);R2=R@rotm(0,turn,0);s.at(R2);head(s);ears(s) if 0 else None;s.at(R);b=1+.030*br
    (swad if kind=='swad' else romp)(s,b);o=s.render(w,h,cx,cy,sc,7,.55);PW=o['P'];Q=PW@R2;x,y,z=Q[...,0],Q[...,1],Q[...,2];QB=PW@R;bx,by=QB[...,0],QB[...,1];m=o['m'].copy();N=lambda a,sd:noise(h,w,a,sd)
    hd=(by>-1.02)&(np.abs(bx)<1.2);m[(m==1)&hd&(y>.40-.12*z)]=4;bump=np.zeros((h,w))
    if kind=='swad':fold=.024*np.sin((bx*.9+by*1.25)*7+1.3*np.sin(bx*3+by*1.1))+.012*np.sin((bx*.7+by*1.6)*15+N(9,4)*.8)
    else:fold=.012*np.sin(by*9+2*np.sin(bx*3))+.010*N(5,4)+.006*np.sin(bx*70)
    bump+=np.where(m==6,fold,0)+np.where(m==7,.012*np.sin((bx+by)*18),0);hat=m==4;at=np.arctan2(x,z)
    bump+=np.where(hat,.013*np.sin(at*26)+.009*np.sin(y*60+2.2*np.abs(np.sin(at*13))),0)+np.where(m==5,.012*np.sin(at*34)+.010*N(1.5,8),0)
    face=(m==1)&hd;tint=.02*N(5,2)*(m==1)+np.where(face,.17*np.exp(-((x/.62)**2+((y+.74)/.30)**2)),0);ck=np.exp(-(((np.abs(x)-.50)/.30)**2+((y+.46)/.24)**2))
    mm=m.copy()
    if kind=='swad':
        u1=(bx*.9+by*1.25)*2.3;u2=(-bx*1.25+by*.9)*2.3;a=(u1%1)-.5;c=((u2+.5*np.floor(u1))%1)-.5;an=np.arctan2(c,a);mm[(m==6)&(np.hypot(a,c)<.13+.075*np.cos(5*an))]=8
    else:mm[(m==6)&(np.abs(((by*2.6)%1)-.5)<.13)]=8
    mm[hat&(np.abs(y-.72)<.07)]=9;mm[hat&(np.abs(y-.95)<.03)]=9;bm=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
    im,M=shade(dict(o,m=mm),{1:(SK_,.10,1.10),2:(LIPP,.16,1.05),4:(HAT,.0,.92),5:(HAT,.0,.98),6:(BLK if kind=='swad' else ROMP,.04,1.02),7:(HEM,.05,1.02),8:(STAR if kind=='swad' else HEM[2:],.04,1.0),9:(BAND,.04,1.0)},ol=(26,10,28),dz=.8,edge=.12,bump=bump,tint=tint)
    im=im.astype(float);warm=np.array([236,96,86])
    k=face&(ck*.62>bm);im[k]=im[k]*.72+warm*.28
    k=face&(np.exp(-(((x)/.13)**2+((y+.33)/.12)**2))*.5>bm);im[k]=im[k]*.8+warm*.2
    for g in(-1,1):
        u_=(x-g*.37)/.235;yl=-.175-.075*np.sqrt(np.clip(1-u_*u_,0,1))+.02*u_*g;k=face&(np.abs(u_)<1.0)&(np.abs(y-yl)<max(.017,.72/sc)+.008*(1-np.abs(u_)))&(z>.5);im[k]=(60,24,30)
        for j in np.linspace(-.8,.85,5 if sc<80 else 7):
            k=face&(np.abs(u_-j-(yl-y)*1.2*j)<max(.035,.5/sc/.235))&(y<yl)&(y>yl-.05)&(z>.5);im[k]=(74,32,34)
        yb=.18+.05*np.sqrt(np.clip(1-u_*u_*.8,0,1));k=face&(np.abs(u_)<1.05)&(np.abs(y-yb)<.032)&(bm<.55);im[k]=im[k]*.55+np.array([66,36,30])*.45
        k=face&(np.hypot((x-g*.058)/.032,(y+.405)/.022)<1)&(z>.8);im[k]=(96,34,38)
    ym=-.622+.045*(np.abs(x)/.16)**2;k=(m<=2)&(m>0)&hd&(np.abs(x)<.17)&(np.abs(y-ym)<max(.014,.6/sc))&(z>.6);im[k]=(96,28,38)
    pt=lambda p:(float((p[0]-cx)*sc+w/2),float(h/2-(p[1]-cy)*sc));B=lambda *q:pt(R@np.array(q,float))
    return dict(im=np.clip(im,0,255).astype(np.uint8),m=M,face=B(0,-.3,1),belly=B(0,-2.3,.9),liver=B(-.32,-2.05,.9),tl=B(-1.30,-3.55,.5),tr=B(1.30,-3.55,.5),chest=B(0,-1.7,.8))
if __name__=='__main__':
    if sys.argv[1]=='t':
        L=[baby('swad'),baby('romp',cy=-2.0,sc=66,roll=0),baby('swad',sc=104,cy=-.75,cx=.02,roll=-9,turn=10)];print([{k:v for k,v in d.items() if k not in('im','m')} for d in L]);show([rgba(d['im'],d['m']) for d in L],D+'w/baby.png',2)
    else:
        n=8;P=lambda i:.5-.5*math.cos(i/n*2*math.pi)
        O=dict(swad=[baby('swad',P(i)) for i in range(n)],romp=[baby('romp',P(i),cy=-2.0,sc=66,roll=0) for i in range(n)],big=[baby('swad',P(i),sc=104,cy=-.75,cx=.02,roll=-9,turn=10) for i in range(n)],cot=[baby('swad',0,w=60,h=92,sc=14.5,cy=-1.75,roll=r) for r in(0,6,-5,3)])
        pickle.dump(O,open(AD+'baby.pkl','wb'))
