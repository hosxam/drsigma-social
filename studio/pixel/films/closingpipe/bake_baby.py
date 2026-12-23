from r3 import *
PINK=hx('42141c 6e2a2a 984438 ba6450 d48468 e8a284 f4bc9c fcd2b6 ffe4ce fff2e4 ffffff')
PINK=np.clip(PINK*[.97,.93,.90]+[0,0,0],0,255)          # a little olive
DUSK=hx('2a1830 44304e 60486c 7c6484 988098 b29cac c8b4be dcccd0 ece0e0 f8f0f0 ffffff')
DUSK=DUSK*.62+PINK*.38*np.array([.92,.92,1.04])
LIPP=hx('6a2028 983c40 c05c58 dc7874 f0988c fab4a4 fed4c2 ffe8dc');LIPB=hx('241844 382c68 50448a 6a5ea6 887ebe a8a0d2 c8c2e4 e4e0f4')
CR=hx('3e3838 645a56 8a7e76 aea296 cabfb0 e0d7c8 f0e9dc faf6ec fffdf6 ffffff')
HAT=hx('4a2408 7a4210 a8641c d0882c eaaa48 f8c870 fee09c fff0c8 fffae8 ffffff')
CORAL=hx('4a1420 7c2830 ac4446 d06a60 ea9080 f8b4a0 fed4c4 ffeae0 fff8f4 ffffff')
def baby(br=0.,w=300,h=520,cx=-.10,cy=-1.36,sc=86,roll=-13):
    s=S();R=rotm(8,15,roll);s.at(R)
    s.ell((0,.08,-.05),(.98,1.02,1.06),1,0,.0);s.ell((0,-.40,.22),(.80,.60,.74),1,0,.35)
    for g in(-1,1):s.ell((g*.44,-.50,.58),(.36,.34,.32),1,0,.22)
    s.ell((0,.30,.62),(.70,.40,.36),1,0,.3)
    for g in(-1,1):s.ell((g*.38,-.10,1.08),(.24,.13,.14),1,0,.18,1)
    for g in(-1,1):s.ell((g*.37,-.13,.84),(.235,.17,.155),1,0,.07)
    s.cone((0,-.02,.90),(0,-.30,1.03),.07,.10,1,0,.18);s.ell((0,-.33,1.06),(.125,.10,.11),1,0,.09)
    for g in(-1,1):s.ell((g*.115,-.355,.98),(.075,.065,.08),1,0,.05)
    for g in(-1,1):s.ell((g*.062,-.580,.985),(.095,.042,.065),2,0,.05,rot=(0,0,-g*12))
    s.ell((0,-.66,.95),(.115,.048,.075),2,0,.05)
    for g in(-1,1):s.ell((g*.25,-.61,.90),(.07,.07,.07),1,0,.10)
    s.ell((0,-.90,.72),(.27,.20,.22),1,0,.18)
    s.ell((0,.10,-.06),(1.05,1.10,1.13),4,1);s.box((0,-1.11,0),(2,1.5,2),.05,4,1,0.,1,rot=(7,0,0))
    for i in range(20):
        a,b=[j/20*2*math.pi for j in(i,i+1)];f=lambda a:(1.03*math.cos(a),.40-.13*math.sin(a),1.08*math.sin(a)-.05);s.cone(f(a),f(b),.10,.10,5,2,.0)
    s.ell((.05,1.22,-.15),(.24,.22,.24),5,2,.05)                       # pompom
    from scipy.interpolate import CubicSpline
    def c7(p,r,g=3):
        n=len(p);q=CubicSpline(np.arange(n),np.array(p,float))(np.linspace(0,n-1,n*4));s.chain(q,[r+.012*math.sin(i*1.1) for i in range(len(q))],7,g,.06)
    b=1+.030*br
    s.ell((0,-2.55,-.12),(1.22*b,1.75,.92*b),6,3,.0);s.ell((0,-1.45,-.05),(1.12*b,.62,.80*b),6,3,.4);s.ell((.0,-4.0,-.25),(.85,.9,.7),6,3,.4)
    c7([(1.02,-.72,.05),(.70,-1.06,.58),(.30,-1.52,.84*b),(-.45,-2.15,.86*b),(-1.10,-2.85,.42),(-1.35,-3.2,-.3)],.14)
    c7([(-1.04,-.66,.0),(-.80,-.98,.52),(-.52,-1.30,.70*b),(-.30,-1.62,.76*b)],.13)
    c7([(-1.05,-.60,-.15),(-1.12,.0,-.45),(-.8,.7,-.8),(0,1.0,-1.0),(.8,.7,-.8),(1.12,.0,-.45),(1.05,-.6,-.15)],.17)
    # one small hand out of the blanket, resting under the chin
    z0=.93*b;o0=np.array([.0,-1.56,z0]);u=np.array([-.30,.95,.05]);u/=np.linalg.norm(u);n_=np.array([u[1],-u[0],0.])
    HS=1.22;L=lambda a,c,d=0.:tuple(o0+HS*(u*a+n_*c+np.array([0,0,d])))
    s.cone(L(-.13,.01,-.05),L(-.02,0,.0),0.165,0.165,9,5,.06);s.ell(L(.10,.0,.02),(.226,.226,.128),9,5,.08)
    for i,(c,l,a) in enumerate(((-.135,.20,-.05),(-.045,.255,-.012),(.045,.25,.02),(.128,.19,.05))):
        k=L(.20,c,.06);m_=L(.20+l*.62,c+a*.5,.11);e=L(.20+l*1.0,c+a,.045);s.cone(k,m_,.056,.053,9,6+i,.02);s.cone(m_,e,.053,.046,9,6+i,.02)
    s.cone(L(-.0,.16,.03),L(.14,.27,.07),0.073,0.063,9,5,.03);s.cone(L(.14,.27,.07),L(.27,.29,.05),0.063,0.054,9,5,.02)
    TP=[R@np.array(L(.20+l*1.0,c+a,.09)) for c,l,a in((-.135,.20,-.05),(-.045,.255,-.012),(.045,.25,.02),(.128,.19,.05))]+[R@np.array(L(.27,.29,.09))]
    o=s.render(w,h,cx,cy,sc,6,.55);Q=(o['P'])@R;x,y,z=Q[...,0],Q[...,1],Q[...,2];m=o['m'].copy();N=lambda a,sd:noise(h,w,a,sd);PW=o['P']
    m[(m==1)&(y>.40-.12*z)]=4;bump=np.zeros((h,w))
    fold=.024*np.sin((-x*.9+y*1.25)*7+1.3*np.sin(x*3-y*1.1))+.012*np.sin((-x*.7+y*1.6)*15+N(9,4)*.8);bump+=np.where(m==6,fold,0)+np.where(m==7,.012*np.sin((x+y)*18),0)
    hat=m==4;at=np.arctan2(x,z);bump+=np.where(hat,.013*np.sin(at*26)+.009*np.sin(y*60+2.2*np.abs(np.sin(at*13))),0)+np.where(m==5,.012*np.sin(at*34)+.010*N(1.5,8),0)
    tint=.02*N(5,2)*((m==1)|(m==9));ck=np.exp(-(((np.abs(x)-.50)/.30)**2+((y+.46)/.24)**2));face=(m==1)
    # woven dots on the blanket: small coral stars in rows
    u1=(-x*.9+y*1.25)*3.4;u2=(x*1.25+y*.9)*3.4;du=np.hypot((u1%1)-.5,((u2+.5*np.floor(u1))%1)-.5);dots=(m==6)&(du<.17)
    mm=m.copy();mm[dots]=8;mm[hat&(np.abs(y-.80)<.07)]=10;o2=dict(o,m=mm);bm=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
    out=[]
    # how early each pixel turns: lips 0, finger tips .12, round the mouth .3, the rest .5 up
    dl=np.hypot(x/.20,(y+.615)/.12);tipd=np.min([np.hypot(PW[...,0]-p[0],PW[...,1]-p[1]) for p in TP],0)
    order=np.full((h,w),9.);order[m==1]=np.clip(.26+.16*(dl-1),.2,.95)[m==1]+.06*N(4,9)[m==1];order[m==2]=.02+.05*np.clip(dl,0,1)[m==2];order[m==9]=np.clip(.06+1.1*tipd,0,.9)[m==9]
    for blue in(0,1):
        sk=DUSK if blue else PINK;lp_=LIPB if blue else LIPP
        im,M=shade(o2,{1:(sk,.10,1.10),2:(lp_,.16,1.05),4:(HAT,.0,.80),5:(HAT,.0,.86),6:(CR,.04,1.02),7:(CR,.05,1.08),8:(CORAL,.04,1.0),9:(sk,.10,1.08),10:(CR,.04,1.0)},ol=(34,12,20),dz=.8,edge=.12,bump=bump,tint=tint)
        im=im.astype(float);warm=np.array([236,96,86]) if not blue else np.array([112,96,160])
        k=face&(ck*.62>bm);im[k]=im[k]*(.72)+warm*.28
        k=face&(np.exp(-(((x)/.13)**2+((y+.33)/.12)**2))*.5>bm);im[k]=im[k]*.8+warm*.2
        if blue:k=face&(np.exp(-dl**2*.35)*.75>bm);im[k]=im[k]*.70+np.array([88,84,158])*.30
        k=(m==9)&(np.exp(-(tipd/.09)**2)*.7>bm);im[k]=im[k]*.55+(np.array([84,78,164]) if blue else np.array([240,110,104]))*.45
        for p in TP:                                                  # nails
            px,py=(p[0]-cx)*sc+w/2,h/2-(p[1]-cy)*sc;uu=R@u;a=math.atan2(-uu[1],uu[0]);q=((X:=np.arange(w)[None]-px)*math.cos(a)+(Yy:=np.arange(h)[:,None]-py)*math.sin(a));r=-X*math.sin(a)+Yy*math.cos(a);e=np.hypot((q+1.2)/3.9,r/3.0);k=(m==9)&(e<1);im[k]=(150,140,214) if blue else (255,206,196);k=(m==9)&(e>=1)&(e<1.45);im[k]=im[k]*.72
        for g in(-1,1):
            u_=(x-g*.37)/.235;yl=-.175-.075*np.sqrt(np.clip(1-u_*u_,0,1))+.02*u_*g;k=face&(np.abs(u_)<1.0)&(np.abs(y-yl)<.017+.008*(1-np.abs(u_)))&(z>.5);im[k]=(60,24,30)
            for j in np.linspace(-.8,.85,7):
                k=face&(np.abs(u_-j-(yl-y)*1.2*j)<.035)&(y<yl)&(y>yl-.05)&(z>.5);im[k]=(74,32,34)
            yc=-.02-.03*u_*u_;k=face&(np.abs(u_)<.85)&(np.abs(y-yc)<.010)&(z>.5);im[k]=im[k]*.72+np.array([110,40,40])*.2
            yb=.18+.05*np.sqrt(np.clip(1-u_*u_*.8,0,1));k=face&(np.abs(u_)<1.05)&(np.abs(y-yb)<.032)&(bm<.55);im[k]=im[k]*.55+np.array([66,36,30])*.45
            k=face&(np.hypot((x-g*.058)/.032,(y+.405)/.022)<1)&(z>.8);im[k]=(96,34,38)
        ym=-.617+.018*np.cos(x*22)+.035*(np.abs(x)/.25)**2;k=(m<=2)&(m>0)&(np.abs(x)<.165)&(np.abs(y-ym)<.014)&(z>.6);im[k]=(40,24,66) if blue else (96,28,38)
        out.append(np.clip(im,0,255).astype(np.uint8))
    ch=R@np.array([.15,-2.0,.9]);pt=lambda p:((p[0]-cx)*sc+w/2,h/2-(p[1]-cy)*sc)
    return dict(p=out[0],b=out[1],m=M,o=order.astype(np.float32),chest=pt(ch),mouth=pt(R@np.array([0,-.6,1.])),hand=pt(TP[1]))
if __name__=='__main__':
    n=8 if 'full' in sys.argv else 1;L=[baby(.5-.5*math.cos(i/n*2*math.pi)) for i in range(n)]
    pickle.dump(L,open(AD+'baby.pkl','wb'));d=L[0];print(d['chest'],d['mouth'],d['hand'])
    bm=np.tile(B8+.5,(66,38))[:520,:300];mid=np.where((d['o']<.45+.2*(bm-.5))[...,None],d['b'],d['p']);show([rgba(d['p'],d['m']),rgba(mid,d['m']),rgba(d['b'],d['m'])],k=2)
