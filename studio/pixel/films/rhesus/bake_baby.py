from r3 import *
SK=hx('3a1214 5e2220 86392c aa553c c87350 de9068 eeac82 f8c69e fddcbc ffeeda ffffff')
SKN=hx('42141c 6e2a2a 984438 ba6450 d48468 e8a284 f4bc9c fcd2b6 ffe4ce fff2e4 ffffff')
CR=hx('3a3440 5c5462 807888 a49cA8 c4bcc2 dcd6d6 ece8e4 f8f4ee fffcf6 ffffff'.lower())
TEAL=hx('06282c 0c4246 146264 1f8482 3ca49c 6cc4b6 a2dccc d4f0e2 f4fcf4 ffffff')
def baby(br=0.,yawn=0.,w=300,h=520,cx=.15,cy=-1.55,sc=88,roll=14,back=True):
    """newborn, face to the viewer, swaddled. br breathing 0..1"""
    s=S();R=rotm(8,-16,roll);s.at(R)
    s.ell((0,.08,-.05),(.98,1.02,1.06),1,0,.0);s.ell((0,-.40,.22),(.80,.60,.74),1,0,.35)
    for g in(-1,1):s.ell((g*.44,-.50,.58),(.36,.34,.32),1,0,.22)
    s.ell((0,.30,.62),(.70,.40,.36),1,0,.3)
    for g in(-1,1):s.ell((g*.38,-.10,1.08),(.24,.13,.14),1,0,.18,1)
    for g in(-1,1):s.ell((g*.37,-.13,.84),(.235,.17,.155),1,0,.07)
    s.cone((0,-.02,.90),(0,-.30,1.03),.07,.10,1,0,.18);s.ell((0,-.33,1.06),(.125,.10,.11),1,0,.09)
    for g in(-1,1):s.ell((g*.115,-.355,.98),(.075,.065,.08),1,0,.05)
    y0=yawn*.16
    for g in(-1,1):s.ell((g*.062,-.580,.985),(.095,.042,.065),2,0,.05,rot=(0,0,-g*12))
    s.ell((0,-.66-y0,.95),(.115,.048,.075),2,0,.05)
    for g in(-1,1):s.ell((g*.25,-.61,.90),(.07,.07,.07),1,0,.10)
    s.ell((0,-.90-y0*.6,.72),(.27,.20,.22),1,0,.18)
    if yawn>0:s.ell((0,-.62-y0*.5,1.06),(.10,.05+.10*yawn,.22),3,0,.05,1)
    # hat: slightly larger shell cut by a box
    s.ell((0,.10,-.06),(1.05,1.10,1.13),4,1);s.box((0,-1.11,0),(2,1.5,2),.05,4,1,0.,1,rot=(7,0,0))
    for i in range(20):
        a,b=[j/20*2*math.pi for j in(i,i+1)];f=lambda a:(1.03*math.cos(a),.40-.13*math.sin(a),1.08*math.sin(a)-.05);s.cone(f(a),f(b),.10,.10,5,2,.0)
    # swaddle
    from scipy.interpolate import CubicSpline
    def c7(p,r):
        n=len(p);q=CubicSpline(np.arange(n),np.array(p,float))(np.linspace(0,n-1,n*4));s.chain(q,[r+.012*math.sin(i*1.1) for i in range(len(q))],7,3,.06)
    b=1+.018*br
    s.ell((0,-2.55,-.12),(1.22*b,1.75,.92*b),6,3,.0);s.ell((0,-1.45,-.05),(1.12*b,.62,.80*b),6,3,.4);s.ell((.0,-4.0,-.25),(.85,.9,.7),6,3,.4)
    c7([(-1.02,-.72,.05),(-.62,-1.02,.62),(-.1,-1.42,.86*b),(.55,-2.0,.86*b),(1.12,-2.75,.42),(1.35,-3.1,-.3)],.15)
    c7([(1.04,-.66,.0),(.66,-.98,.56),(.22,-1.24,.74*b),(-.2,-1.48,.70*b)],.14)
    c7([(-1.05,-.60,-.15),(-1.12,.0,-.45),(-.8,.7,-.8),(0,1.0,-1.0),(.8,.7,-.8),(1.12,.0,-.45),(1.05,-.6,-.15)],.19)
    o=s.render(w,h,cx,cy,sc,6,.55);Q=(o['P'])@R;x,y,z=Q[...,0],Q[...,1],Q[...,2];m=o['m'].copy();N=lambda a,sd:noise(h,w,a,sd)
    m[(m==1)&(y>.40-.12*z)]=4;body=(m==6)|(m==7);bump=np.zeros((h,w))
    fold=.022*np.sin((x*.9+y*1.25)*7+1.3*np.sin(x*3+y*1.1))+.012*np.sin((x*.7+y*1.6)*15+N(9,4)*.8);bump+=np.where(m==6,fold,0)+np.where(m==7,.012*np.sin((x+y)*18),0)
    hat=m==4;bump+=np.where(hat,.020*np.sin(np.arctan2(x,z)*26),0)+np.where(m==5,.02*np.sin(np.arctan2(x,z)*30),0)
    tint=.02*N(5,2)*(m==1);ck=np.exp(-(((np.abs(x)-.50)/.30)**2+((y+.46)/.24)**2));face=(m==1)
    stripe=(m==6)&(np.sin((x*.9+y*1.25)*5.2)>.80)|(m==6)&(np.abs(np.sin((x*.9+y*1.25)*5.2+.75)-.93)<.05)
    mm=m.copy();mm[stripe]=8;mm[hat&(np.abs(y-.80)<.07)]=8;o2=dict(o,m=mm)
    im,M=shade(o2,{1:(SKN,.10,1.10),2:(hx('6a2028 983c40 c05c58 dc8074 f09e8c fab8a4 fed4c2 ffe8dc'),.16,1.05),3:(hx('200408 3a0a12 5c141e 802430'),.0,.9),4:(CR,.05,1.05),5:(CR,.05,1.1),6:(CR,.04,1.02),7:(CR,.05,1.08),8:(TEAL,.04,1.05)},ol=(34,12,20),dz=.8,edge=.12,bump=bump,tint=tint)
    im=im.astype(float);bm=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
    k=face&(ck*.62>bm);im[k]=im[k]*.72+np.array([236,96,86])*.28
    k=face&(np.exp(-(((x)/.13)**2+((y+.33)/.12)**2))*.5>bm);im[k]=im[k]*.8+np.array([230,90,80])*.2
    # lashes: lower edge of each closed lid
    for g in(-1,1):
        u=(x-g*.37)/.235;yl=-.175-.075*np.sqrt(np.clip(1-u*u,0,1))+.02*u*g;k=face&(np.abs(u)<1.0)&(np.abs(y-yl)<.017+.008*(1-np.abs(u)))&(z>.5);im[k]=(70,26,30)
        for j in np.linspace(-.8,.85,7):
            k=face&(np.abs(u-j-(yl-y)*1.2*j)<.035)&(y<yl)&(y>yl-.05)&(z>.5);im[k]=(84,34,34)
        yc=-.02-.03*u*u;k=face&(np.abs(u)<.85)&(np.abs(y-yc)<.010)&(z>.5);im[k]=im[k]*.72+np.array([110,40,40])*.2
        yb=.18+.05*np.sqrt(np.clip(1-u*u*.8,0,1));k=face&(np.abs(u)<1.05)&(np.abs(y-yb)<.035)&(bm<.42);im[k]=im[k]*.62+np.array([96,52,40])*.38
        k=face&(np.hypot((x-g*.058)/.032,(y+.405)/.022)<1)&(z>.8);im[k]=(110,36,36)
    if yawn<=0:
        ym=-.617+.018*np.cos(x*22)-.10*(np.abs(x)/.25)**2*-.35;k=(m<=2)&(m>0)&(np.abs(x)<.165)&(np.abs(y-ym)<.014)&(z>.6);im[k]=(96,28,38)
    return rgba(np.clip(im,0,255),M),dict(Q=Q,m=m)
if __name__=='__main__':
    L=[baby(.5-.5*math.cos(i/6*2*math.pi))[0] for i in range(6)];pickle.dump(L,open(AD+'baby.pkl','wb'));show([L[0]],k=2)
