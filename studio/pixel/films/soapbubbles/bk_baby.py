"""tiny preterm girl on her back in a nest, seen from above: knitted hat, white sleepsuit with red dots. chest sinks / belly rises when she fights for air"""
import sys;sys.path.insert(0,'/home/claude/px/vid/soapbubbles')
from r3 import *
from scipy.interpolate import CubicSpline
SK=np.clip(hx('42141c 702a2c 9c443c c06052 da8068 ec9e80 f6b898 fdd0b2 ffe4ce fff2e4 ffffff')*[.98,.94,.92],0,255)
LIP=hx('6a2028 983c40 c05c58 dc7874 f0988c fab4a4 fed4c2 ffe8dc');MTH=hx('1c0408 340810 54121c 782030')
WH=hx('323a5e 4c5680 6c78a2 8e9abe aeb8d4 ccd4e6 e2e8f2 f2f5fa ffffff ffffff');RD=hx('3a0416 640a22 921630 bc2a3e da4a50 f07468 fba48e fed0bc ffeee4')
SH=hx('0c1034 141a4a 1e2864 2a3a80 3a509c 5270b6 7494cc 9cb8e0 c8dcf2');NS=hx('0a3a44 125a62 208084 3ea6a0 72c8ba a8e2d2 d6f4e8 ffffff')
SI=hx('0a4a58 14727e 2a9ca0 58c2bc 94e0d2 ccf4e8 ffffff');HO=hx('3c4a6c 6a7c9e 9cb0c8 c8d8e6 eaf2f8 ffffff')
def baby(br=0.,see=1.,o=0.,cpap=0.,blink=0.,w=300,h=520,cx=-.62,cy=-1.72,sc=67,rot=(10,8,-24),bed=True,brow=.0,strain=1.):
    """br 0..1 lungs filling. see 1: see-saw (chest sinks, belly rises); see 0: calm breath. o mouth open"""
    s=S();R=rotm(*rot);s.at(R)
    s.ell((0,.08,-.05),(.98,1.02,1.06),1,0,.0);s.ell((0,-.44,.22),(.74,.58,.70),1,0,.35)
    for g in(-1,1):s.ell((g*.42,-.48,.58),(.33,.31,.30),1,0,.22)
    s.ell((0,.30,.62),(.70,.40,.36),1,0,.3)
    for g in(-1,1):s.ell((g*.38,-.10,1.08),(.24,.13,.14),1,0,.18,1)
    for g in(-1,1):s.ell((g*.37,-.13,.84),(.235,.17,.155),1,0,.07)
    s.cone((0,-.02,.90),(0,-.30,1.03),.07,.10,1,0,.18);s.ell((0,-.33,1.06),(.125,.10,.11),1,0,.09)
    fl=.012*strain*(1-cpap)
    for g in(-1,1):s.ell((g*(.115+fl),-.355,.98),(.075+fl,.065,.08),1,0,.05)
    y0=o*.07;rx=.095-.012*o
    for g in(-1,1):s.ell((g*.062,-.580+.02*o,.985),(rx,.042,.065),2,0,.05,rot=(0,0,-g*12))
    s.ell((0,-.66-y0,.95),(.115,.048,.075),2,0,.05)
    for g in(-1,1):s.ell((g*.25,-.61,.90),(.07,.07,.07),1,0,.10)
    s.ell((0,-.80-y0*.35,.60),(.36,.22,.30),1,0,.34)
    if o>0:s.ell((0,-.622-y0*.45,1.06),(.070,.012+.042*o,.20),3,0,.03,1)
    s.ell((0,.10,-.06),(1.05,1.10,1.13),4,1);s.box((0,-1.11,0),(2,1.5,2),.05,4,1,0.,1,rot=(7,0,0))
    for i in range(20):
        a,b=[j/20*2*math.pi for j in(i,i+1)];f=lambda a:(1.03*math.cos(a),.40-.13*math.sin(a),1.08*math.sin(a)-.05);s.cone(f(a),f(b),.10,.10,5,2,.0)
    s.ell((.05,1.24,-.10),(.25,.24,.25),7,2,.05)
    # body in the suit
    b=br;c=1-.36*b*see+.05*b*(1-see);bl=1+.22*b*see+.05*b*(1-see)
    s.ell((0,-1.62,-.18),(.80,.62,.60*c),6,3,.0);s.ell((0,-2.02,-.17),(.78,.70,.64*c),6,3,.25);s.ell((0,-2.80,-.13),(.80,.74,.66*bl),6,3,.32);s.ell((0,-3.35,-.25),(.66,.50,.55),6,3,.3)
    s.cone((-.55,-1.16,.12),(.55,-1.16,.12),.13,.13,8,3,.08)
    ar=[[(.62,-1.45,-.15),(1.12,-1.92,.02),(1.24,-1.28,.30)],[(-.62,-1.45,-.15),(-1.18,-1.98,.0),(-1.22,-1.34,.32)]]
    H_=[]
    for A in ar:
        s.cone(A[0],A[1],.27,.23,6,4,.0);s.cone(A[1],A[2],.23,.19,6,4,.10);d=np.array(A[2])-A[1];d/=np.linalg.norm(d);e=np.array(A[2]);s.cone(e-d*.02,e+d*.05,.205,.205,8,4,.02)
        g=1 if A[0][0]>0 else -1;p=e+d*.22;s.cone(e,p,.12,.14,9,5,.05);s.ell(tuple(p+d*.10),(.185,.17,.13),9,5,.08)
        for i in range(4):
            k=p+d*(.20-.02*abs(i-1.3))+np.array([g*(-.135+.09*i),0,.06]);m_=k+d*.09+np.array([0,0,.05]);q=m_-d*.10+np.array([-g*.01,0,.07]);s.cone(k,m_,.052,.050,9,6+i,.02);s.cone(m_,q,.050,.044,9,6+i,.02)
        k=p+np.array([-g*.15,0,.08]);s.cone(k,k+d*.12+np.array([g*.07,0,.09]),.055,.05,9,10,.02);H_.append(R@(p+d*.1))
    for g in(-1,1):
        hp=(g*.36,-3.40,-.12);kn=(g*.98,-3.72,.34);ft=(g*.46,-4.42,.06)
        s.cone(hp,kn,.37,.29,6,11,.0);s.cone(kn,ft,.28,.21,6,11,.10);s.ell((g*.38,-4.60,.14),(.19,.29,.24),8,11,.08,rot=(0,0,g*14))
    if cpap>0:
        s.box((0,-.455,1.165),(.24,.075,.075),.06,14,12,.0)
        for g in(-1,1):
            s.cone((g*.06,-.44,1.15),(g*.062,-.37,1.08),.042,.036,14,12,.03)
            q=CubicSpline(np.arange(8),np.array([(g*.22,-.455,1.16),(g*.56,-.42,1.03),(g*.86,-.14,.74),(g*1.04,.28,.50),(g*.98,.75,.62),(g*.72,1.25,.60),(g*.5,1.75,.30),(g*.42,2.6,.1)]))(np.linspace(0,7,34));s.chain(q,[.060]*34,15,13,.02)
    if bed:
        q=CubicSpline(np.arange(9),np.array([(1.55,.9,-.8),(1.90,-.5,-.75),(1.98,-2.,-.75),(1.80,-3.7,-.75),(.95,-5.05,-.7),(-.95,-5.05,-.7),(-1.80,-3.7,-.75),(-1.98,-2.,-.75),(-1.86,-.3,-.75)]))(np.linspace(0,8,44));s.chain(q,[.27+.02*math.sin(i*1.4) for i in range(44)],13,20,.0)
        s.box((0,-2,-1.35),(9,9,.35),.02,12,21)
    O=s.render(w,h,cx,cy,sc,8,.55);Q=O['P']@R;x,y,z=Q[...,0],Q[...,1],Q[...,2];m=O['m'].copy();N=lambda a,sd:noise(h,w,a,sd)
    m[(m==1)&(y>.40-.12*z)]=4;hat=(m==4);at=np.arctan2(x,z);bump=np.zeros((h,w))
    bump+=np.where(m==6,.020*np.sin((x*.5+y*1.25)*7+1.3*np.sin(x*3-y*1.1))+.010*np.sin((y*1.6-x*.4)*15+N(9,4)*.8),0)
    bump+=np.where(hat,.013*np.sin(at*26)+.009*np.sin(y*60+2.2*np.abs(np.sin(at*13))),0)+np.where((m==5)|(m==7),.012*np.sin(at*34)+.010*N(1.5,8),0)+np.where(m==8,.010*np.sin((x+y)*40),0)
    bump+=np.where(m==13,.016*np.sin((x*1.1+y)*16)+.010*N(1.6,5),0)+np.where(m==12,.010*np.sin(x*9+N(18,3))+.03*N(22,6),0)+np.where(m==15,.012*np.sin(y*70),0)
    mm=m.copy();mm[hat&(np.sin((y-.02*np.sin(at*26))*13+.6)>.25)]=10
    u1,u2=x*3.1,y*3.1;du=np.hypot((u1+.5*np.floor(u2))%1-.5,u2%1-.5);bod=(m==6);mm[bod&(du<.17)]=8
    tint=.02*N(5,2)*((m==1)|(m==9));sq=(m==12);tint=tint+sq*(-.05*(((x*1.4)%1<.05)|((y*1.4)%1<.05)))
    # breast bone drawn in: the cloth dips and creases as she pulls
    dip=b*see*np.exp(-((x/.34)**2+((y+2.18)/.26)**2))*bod;tint=tint-.34*dip
    for g in(-1,1):
        rr=np.abs((y+2.30)-.55*np.abs(x)*-1-.0)+0*x;tint=tint-bod*b*see*.30*np.exp(-(rr/.06)**2)*(np.abs(x)<.62)*(np.abs(x)>.08)*.5
    o2=dict(O,m=mm)
    im,M=shade(o2,{1:(SK,.10,1.10),2:(LIP,.16,1.05),3:(MTH,0,.9),4:(RD,.0,1.0),5:(WH,.0,.96),6:(WH,.04,1.02),7:(WH,.0,1.02),8:(RD,.04,1.05),9:(SK,.10,1.08),10:(WH,.0,1.0),12:(SH,.0,.92),13:(NS,.0,.98),14:(SI,.4,1.05),15:(HO,.35,1.0)},ol=(24,10,26),dz=.8,edge=.12,bump=bump,tint=tint)
    im=im.astype(float);bm=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w];face=(m==1);ck=np.exp(-(((np.abs(x)-.50)/.28)**2+((y+.46)/.22)**2))
    k=face&(ck*.6>bm);im[k]=im[k]*.72+np.array([236,96,86])*.28;k=face&(np.exp(-(((x)/.13)**2+((y+.33)/.12)**2))*.5>bm);im[k]=im[k]*.8+np.array([230,90,80])*.2
    lw=1.25/sc
    for g in(-1,1):
        u=(x-g*.37)/.235;yl=-.175-.075*np.sqrt(np.clip(1-u*u,0,1))+.02*u*g;k=face&(np.abs(u)<1.0)&(np.abs(y-yl)<max(lw,.017)+.008*(1-np.abs(u)))&(z>.5);im[k]=(60,22,34)
        if sc>90:
            for j in np.linspace(-.8,.85,7):k=face&(np.abs(u-j-(yl-y)*1.2*j)<.035)&(y<yl)&(y>yl-.05)&(z>.5);im[k]=(74,30,38)
        yb=.17+.05*np.sqrt(np.clip(1-u*u*.8,0,1))-brow*(1-g*u)*.045;k=face&(np.abs(u)<1.05)&(np.abs(y-yb)<.032)&(bm<.5);im[k]=im[k]*.55+np.array([80,42,40])*.45
        if brow>.3:k=face&(np.abs(x-g*.075-.02*g*(y-.1))<lw*.8)&(np.abs(y-.10)<.07)&(z>.6);im[k]=im[k]*.72
        k=face&(np.hypot((x-g*.060)/(.034+fl),(y+.405)/.024)<1)&(z>.8);im[k]=(96,30,38)
    if o>0:im[(m<=3)&(m>0)&(np.hypot(x/.078,(y+.622+y0*.45)/(.012+.048*o))<1)&(z>.5)]=(64,14,30)
    if o<=0:ym=-.617+.018*np.cos(x*22)+.035*(np.abs(x)/.25)**2;k=(m<=2)&(m>0)&(np.abs(x)<.165)&(np.abs(y-ym)<max(lw*.8,.014))&(z>.6);im[k]=(110,30,42)
    pt=lambda p:(lambda q:((q[0]-cx)*sc+w/2,h/2-(q[1]-cy)*sc))(R@np.array(p,float))
    return dict(gear=(m==14)|(m==15),im=np.clip(im,0,255).astype(np.uint8),m=M,mouth=pt((0,-.62,1.)),nose=pt((0,-.36,1.1)),chest=pt((0,-2.05,.5)),cheek=pt((.5,-.45,.8)),head=pt((0,0,1)),hand=pt((1.2,-1.0,.4)),hose=[pt((g*1.02,.80,.25)) for g in(-1,1)])
FACE=dict(sc=150,cy=-.50,cx=-.02,rot=(8,12,-13))
BR=[0,.35,.75,1,1,.85,.65,.45,.25,.1];OP=[0,0,0,0,.6,1,1,.9,.6,.2]
if __name__=='__main__':
    if 'test' in sys.argv:show([l['im'] for l in (baby(0,o=.0),baby(1,o=0),baby(.3,o=1,brow=1,**FACE),baby(0,0,cpap=1,strain=0,**FACE))],k=1.6);sys.exit()
    from multiprocessing import Pool
    J=[('w%d'%i,dict(br=BR[i],o=OP[i],brow=1)) for i in range(10)]+[('f%d'%i,dict(br=BR[i],o=OP[i],brow=1,**FACE)) for i in range(10)]
    J+=[('cw%d'%i,dict(br=.5-.5*math.cos(i/6*2*math.pi),see=0,cpap=1,strain=0)) for i in range(6)]+[('cf%d'%i,dict(br=.5-.5*math.cos(i/6*2*math.pi),see=0,cpap=1,strain=0,**FACE)) for i in range(6)]
    global_=dict();O={}
    for n,k in J:O[n]=baby(**k)
    pickle.dump(O,open(AD+'baby.pkl','wb'));print('ok')
