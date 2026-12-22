from r3 import *
import film3 as F3
from bake_baby import SKN
W,H=300,520
CORD=hx('3a1a2c 603048 8c5068 b47888 d4a0a4 ecc4bc f8e0d4 fff4ea');PLC=hx('24040e 460a1c 6c142a 942438 b83c48 d46060 ea8c80 f8baa6 ffe0d0')
MYO=hx('260812 441020 681c30 8c3040 ac4a52 c86c6a de9284 f0b8a2 fcdcc8')
PALE=hx('302028 54404a 7c6068 a0848a bca2a4 d2bcb8 e4d2ca f0e4da f8f0e8 fffaf4 ffffff')
Y,X=np.mgrid[0:H,0:W].astype(float)
CX,CY,SC=150,262,62.
RV=rotm(6,-24,0)
def fetus(k=0.,br=0.):
    """curled, head down, seen from the side. k = kick 0..1"""
    s=S();s.at(RV)
    # head (down, face to the right)
    s.ell((-.12,-1.44,0),(.86,.76,.70),1,0,0,rot=(0,0,24));s.ell((.36,-1.16,0),(.46,.48,.48),1,0,.28);s.ell((.48,-1.58,0),(.36,.34,.46),1,0,.25)
    s.ell((.84,-1.37,.24),(.10,.10,.13),1,0,.12,1)
    s.cone((.80,-1.40,0),(.90,-1.24,0),.07,.09,1,0,.10);s.ell((.93,-1.20,0),(.10,.085,.095),1,0,.06);s.ell((.84,-1.04,0),(.09,.048,.13),3,0,.05);s.ell((.81,-.955,0),(.085,.042,.11),3,0,.05);s.ell((.68,-.82,0),(.17,.13,.17),1,0,.12);s.ell((.50,-1.03,.32),(.23,.23,.19),1,0,.14)
    s.ell((.74,-1.36,.25),(.10,.085,.12),1,0,.04)
    s.ell((-.10,-1.20,.60),(.14,.21,.08),1,0,.05,rot=(0,20,-18));s.ell((-.08,-1.19,.69),(.07,.12,.06),1,0,.04,1,rot=(0,20,-18))
    # trunk: curved back to the left
    b=1+.03*br
    s.chain([(-.20,-.72,0),(-.50,-.20,0),(-.62,.45,0),(-.42,1.08,0),(.02,1.42,0)],[.36,.56*b,.62*b,.60,.50],1,0,.30);s.ell((-.12,.40,0),(.62*b,.72,.58),1,0,.3)
    # far leg / arm
    s.chain([(.05,1.30,-.28),(.78,.72,-.36),(.42,1.52,-.34)],[.34,.24,.16],1,1,.12);s.chain([(-.20,-.30,-.42),(.40,.02,-.52),(.60,-.40,-.34)],[.22,.17,.12],1,1,.1);s.ell((.64,-.50,-.32),(.12,.14,.09),1,1,.05)
    for i in range(3):s.cone((.60+.055*i,-.56,-.30),(.60+.06*i,-.68,-.30),.042,.036,1,1,.02)
    # near leg
    kx,ky=.98+.08*k,.56-.10*k;fx,fy=.50+.22*k,1.40+.06*k
    s.chain([(.02,1.18,.30),(kx*.55,.86,.42),(kx,ky,.46)],[.42,.36,.25],1,2,.15);s.chain([(kx,ky,.46),(lp(kx,fx,.5),(ky+fy)/2,.52),(fx,fy,.50)],[.26,.25,.17],1,2,.10);s.chain([(fx,fy,.50),(fx+.18,fy+.16,.52),(fx+.40,fy+.17,.52)],[.18,.16,.13],1,2,.08)
    for i in range(5):s.ell((fx+.47-.012*i,fy+.24-.055*i,.56),(.065-.004*i,.05,.055),1,2,.03)
    # near arm: elbow at the knee, hand by the chin
    s.chain([(-.28,-.36,.46),(.14,-.02,.66),(.42,.10,.68)],[.25,.21,.16],1,3,.12);s.chain([(.42,.10,.68),(.66,-.26,.62),(.78,-.56,.52)],[.17,.14,.09],1,3,.08);s.ell((.82,-.68,.50),(.12,.14,.09),1,3,.06)
    for i in range(4):s.cone((.80+.055*i-.05,-.74,.52),(.86+.045*i-.05,-.86+.03*i,.50),.042,.036,1,3,.02)
    s.cone((.76,-.62,.56),(.70,-.76,.60),.045,.036,1,3,.02)
    # cord : belly -> placenta at the upper left
    c=bez([(.42,.36,.15),(1.55,.35,.2),(1.62,1.7,.1),(1.30,2.2,-.1),(.6,2.55,-.2),(-.5,2.55,-.3)],40)
    s.chain(c,[.115]*40,2,4,.02);t=np.linspace(0,34,150);C=np.stack([np.interp(t/34*39,range(40),c[:,i]) for i in range(3)],1)
    d=np.gradient(C,axis=0);d/=np.linalg.norm(d,axis=1,keepdims=True);n=np.stack([-d[:,1],d[:,0],d[:,2]*0],1);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9;q=C+(n*np.sin(t*1.0)[:,None]+np.array([0,0,1])*np.cos(t*1.0)[:,None])*.085
    s.chain(q,[.06]*150,4,4,.02)
    o=s.render(W,H,(150-CX)/SC,(CY-260)/SC,SC,5,.45);P=o['P']@RV;x,y,z=P[...,0],P[...,1],P[...,2];m=o['m']
    out=[]
    for pal in(SKN,PALE):
        im,M=shade(o,{1:(pal,.12,1.02),3:(hx('7a2c34 a84c4c cc7468 e4988a f4bcac fcdccc') if pal is SKN else PALE,.15,1.0),2:(CORD,.3,1.0),4:(hx('1a1c50 303c84 4c60b0 7088cc 98b0e0 c8d8f4 f0f8ff'),.3,1.0)},dz=.8,edge=.10,ol=(34,10,18),tint=.018*noise(H,W,5,2)*(m==1))
        bb=np.tile(B8+.5,(66,38))[:H,:W];u=(x-.75)/.115;k=(m==1)&(z>.12)&(np.abs(u)<1)&(np.abs(y+1.325-.035*(1-u*u))<.017);im[k]=(66,22,28)
        k=(m==1)&(z>.05)&(np.abs(x-.76)<.13)&(np.abs(y+1.52+.03*u*u)<.022)&(bb<.5);im[k]=im[k]*.6+np.array([90,50,40])*.4
        h_=np.clip((-1.18-y)*1.0+(.36-x)*.9,0,1);k=(m==1)&(y<-.98)&(x<.62)&(bb<.62*np.clip(h_*1.3,0,1)*(.85+.15*np.sin(x*9+y*31+noise(H,W,3,7))));im[k]=im[k]*.45+np.array([52,26,26])*.55
        out.append(rgba(im,M))
    return out
lp=lambda a,b,k:a+(b-a)*k
def womb():
    im=np.zeros((H,W,3),np.uint8)
    n=noise(H,W,16,5);th=np.arctan2(Y-CY,X-150)
    r=np.sqrt(((X-150)/(124-34*np.clip((Y-CY)/196,0,1.2)**1.5))**2+((Y-CY)/196)**2)+.012*np.sin(th*5+1)+.008*n
    # outside: dark tissue
    im[:]=F3.ramp(np.clip(.28+.10*noise(H,W,6,3,2)+.05*n,0,.99),hx('10060e 1e0a18 301224 442034 5c3044'),.9)
    # fluid
    g=np.exp(-(((X-100)/90)**2+((Y-120)/130)**2));fl=F3.ramp(np.clip(.20+.42*g+.05*np.sin(Y/9+X/23+n)-.18*np.clip((r-.6)/.4,0,1),0,.99),hx('1a0a1e 34122c 541e38 7a3044 a04c54 c47468 e4a488'),.9)
    k=r<1;im[k]=fl[k]
    # wall: amnion line, decidua, muscle bundles
    wl=(r>=1)&(r<1.20);u=(r-1)/.20;v=.52+.16*np.sin(u*26+2.0*np.sin(th*9)+n*1.2)+.10*noise(H,W,1.4,8,4)-.34*np.abs(u-.4)-.18*((X-150)/150*.6+(Y-CY)/260*.8);z=F3.ramp(np.clip(v,0,.99),MYO,.8);im[wl]=z[wl]
    for a,b,c in((.998,1.012,(250,206,190)),(1.012,1.026,(70,14,30)),(1.195,1.215,(18,4,12))):im[(r>=a)&(r<b)]=c
    k=(r>=1.215)&(r<1.235);im[k]=(120,70,84)
    # placenta: thick disc on the upper wall
    ang=np.degrees(th);c0=-108;hw=46;q=np.clip(np.abs(ang-c0)/hw,0,1.2);thick=.27*np.sqrt(np.clip(1-q**3,0,1));pl=(r<1.03)&(r>1.03-thick)&(q<1)
    co=F3.cells(H,W,15,12,PLC,(40,6,18),4)[0];d=(1.03-r)/np.maximum(thick,1e-3);im[pl]=co[pl]
    k=pl&(d>.86);im[k]=F3.ramp(np.clip(.62+.2*n-.1*(X-100)/100,0,.99),CORD,.8)[k]
    k=pl&(d<.10);im[k]=(82,12,28)
    dd=cv2.distanceTransform(pl.astype(np.uint8),cv2.DIST_L2,3);im[pl&(dd<1.6)]=(26,4,14)
    # vessels fanning from the cord insertion
    I=np.array([150+(-.5*np.cos(np.radians(14)))*SC+2,CY-2.50*SC])
    r_=np.random.default_rng(4)
    for i in range(9):
        a=np.radians(c0+(i-4)*9.5);e=np.array([150+math.cos(a)*124*.90,CY+math.sin(a)*196*.90]);p=bez([I,(I+e)/2+[0,14],e],14);col=((196,52,60),(70,96,190))[i%2]
        cv2.polylines(im,[p.astype(np.int32)],False,(26,4,16),4);cv2.polylines(im,[p.astype(np.int32)],False,col,2);cv2.polylines(im,[(p-[1,1]).astype(np.int32)],False,tuple(min(255,c+70) for c in col),1)
    return im,(r<1)&~pl,pl
if __name__=='__main__':
    bg,fl,pl=womb();L=[fetus(k,b) for k,b in((0,0),(.2,.6),(.6,1),(1,.7),(.6,.4),(.2,.1))]
    pickle.dump(dict(bg=bg,fluid=fl,pl=pl,f=[l[0] for l in L],p=[l[1] for l in L]),open(AD+'womb.pkl','wb'))
    o=[]
    for f in(L[0][0],L[3][1]):a=bg.copy();k=f[...,3]>0;a[k]=f[...,:3][k];o.append(a)
    show(o,'/tmp/rh2.png',k=2)
