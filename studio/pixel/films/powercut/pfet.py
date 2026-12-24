"""our baby, curled, head up, facing left; head and body sized apart. he = head size, bo = how full the body is"""
import sys;sys.path.insert(0,'/home/claude/px/vid/powercut')
from r3 import *
W,H=300,520;BB=np.tile(B8+.5,(66,38))[:H,:W];lp=lambda a,b,k:a+(b-a)*k
WARM=hx('3a1220 642630 90403c b8604a d8825e eca47e f8c4a0 fedcc0 fff0dc fffaf0 ffffff')
NIGHT=hx('0a0a26 12143a 1c2150 283068 36427e 465694 5a6eaa 748ac0 94a8d4 bccae6 e4ecf8')
LIPW=hx('6a2434 984048 c06460 e08c7c f4b4a0 fed8c8');LIPN=hx('16163e 242a5c 343e7a 4a5898 6a7ab4 94a4d0')
def fetus(k=0.,br=0.,SC=62.,ox=150,oy=250,rz=168.,he=1.,bo=1.,w=W,h=H,ln=1.):
    RV=rotm(0,0,rz)@rotm(6,-24,0);s=S();hc=np.array([-.05,-.92,0.])          # head grows from the neck
    s.at(RV@(np.eye(3)*1.),(0,0,0));HD=lambda q:(np.array(q,float)-hc)*he+hc;hr=lambda r:tuple(np.array(r)*he)
    E=lambda c,r,*a,**q:s.ell(HD(c),hr(r),*a,**q)
    E((-.12,-1.44,0),(.86,.76,.70),1,0,0,rot=(0,0,24));E((.36,-1.16,0),(.46,.48,.48),1,0,.28);E((.48,-1.58,0),(.36,.34,.46),1,0,.25)
    E((.84,-1.37,.24),(.10,.10,.13),1,0,.12,1);s.cone(HD((.80,-1.40,0)),HD((.90,-1.24,0)),.07*he,.09*he,1,0,.10);E((.93,-1.20,0),(.10,.085,.095),1,0,.06);E((.84,-1.04,0),(.09,.048,.13),3,0,.05);E((.81,-.955,0),(.085,.042,.11),3,0,.05);E((.68,-.82,0),(.17,.13,.17),1,0,.12);E((.50,-1.03,.32),(.23,.23,.19),1,0,.14)
    E((.74,-1.36,.25),(.10,.085,.12),1,0,.04);E((-.10,-1.20,.60),(.14,.21,.08),1,0,.05,rot=(0,20,-18));E((-.08,-1.19,.69),(.07,.12,.06),1,0,.04,1,rot=(0,20,-18))
    b=(1+.03*br)*bo;lm=lp(.62,1.,(bo-.6)/.4)                                                # limbs thin out too, they keep their length
    A=lambda q:[(x*ln,y*ln if y>-.7 else y,z*lp(.8,1,(bo-.6)/.4)) for x,y,z in q];R=lambda r:[x*lm for x in r]
    s.chain(A([(-.20,-.72,0),(-.50,-.20,0),(-.62,.45,0),(-.42,1.08,0),(.02,1.42,0)]),[.36*lp(.8,1,(bo-.6)/.4),.56*b,.62*b,.60*bo,.50*bo],1,0,.30);s.ell(A([(-.12-.22*(1-bo)*1.6,.40,0)])[0],(.62*b,.72*lp(.9,1,(bo-.6)/.4),.58*bo),1,0,.3)
    s.chain(A([(.05,1.30,-.28),(.78,.72,-.36),(.42,1.52,-.34)]),R([.34,.24,.16]),1,1,.12);s.chain(A([(-.20,-.30,-.42),(.40,.02,-.52),(.60,-.40,-.34)]),R([.22,.17,.12]),1,1,.1);s.ell(A([(.64,-.50,-.32)])[0],(.12*lm,.14,.09),1,1,.05)
    for i in range(3):p,q=A([(.60+.055*i,-.56,-.30),(.60+.06*i,-.68,-.30)]);s.cone(p,q,.040,.034,1,1,.02)
    kx,ky=.98+.08*k,.56-.10*k;fx,fy=.50+.22*k,1.40+.06*k
    s.chain(A([(.02,1.18,.30),(kx*.55,.86,.42),(kx,ky,.46)]),R([.42,.36,.25]),1,2,.15);s.chain(A([(kx,ky,.46),(lp(kx,fx,.5),(ky+fy)/2,.52),(fx,fy,.50)]),R([.26,.25,.17]),1,2,.10);s.chain(A([(fx,fy,.50),(fx+.18,fy+.16,.52),(fx+.40,fy+.17,.52)]),[.17*lp(.8,1,(bo-.6)/.4),.15,.12],1,2,.08)
    for i in range(5):s.ell(A([(fx+.47-.012*i,fy+.24-.055*i,.56)])[0],(.062-.004*i,.05,.055),1,2,.03)
    s.chain(A([(-.28,-.36,.46),(.14,-.02,.66),(.42,.10,.68)]),R([.25,.21,.16]),1,3,.12);s.chain(A([(.42,.10,.68),(.66,-.26,.62),(.78,-.56,.52)]),R([.17,.14,.10]),1,3,.08);s.ell(A([(.82,-.68,.50)])[0],(.11,.13,.085),1,3,.06)
    for i in range(4):s.cone((.80+.055*i-.05,-.74,.52),(.86+.045*i-.05,-.86+.03*i,.50),.040,.034,1,3,.02)
    s.cone((.76,-.62,.56),(.70,-.76,.60),.042,.034,1,3,.02)
    s.T=np.zeros(3);o=s.render(w,h,(w/2-ox)/SC,(oy-h/2)/SC,SC,5,.45);P=o['P']@RV;x,y,z=P[...,0],P[...,1],P[...,2];m=o['m'];Y0=y.copy();hx_,hy_,hz_=[(q-c)/he+c for q,c in zip((x,y,z),hc)];hd=(y<-.80)
    bb=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w];out=[]
    for pal,lp_,ol in((WARM,LIPW,(44,10,26)),(NIGHT,LIPN,(8,8,30))):
        im,M=shade(o,{1:(pal,.12,1.02),3:(lp_,.15,1.)},dz=.8,edge=.10,ol=ol,tint=.018*noise(h,w,5,2)*(m==1));dk=np.array(ol)*1.2
        u=(hx_-.75)/.115;q=(m==1)&(hz_>.12)&(np.abs(u)<1)&(np.abs(hy_+1.325-.035*(1-u*u))<max(.019,.55/SC));im[q]=dk
        q=(m==1)&(hz_>.05)&(np.abs(hx_-.76)<.13)&(np.abs(hy_+1.52+.03*u*u)<.022)&(bb<.5);im[q]=im[q]*.6+dk*.4
        h_=np.clip((-1.18-hy_)*1.0+(.36-hx_)*.9,0,1);q=(m==1)&(hy_<-.98)&(hx_<.62)&(bb<.62*np.clip(h_*1.3,0,1)*(.85+.15*np.sin(hx_*9+hy_*31+noise(h,w,3,7))));im[q]=im[q]*.5+dk*.5
        out.append(np.clip(im,0,255).astype(np.uint8))
    pr=lambda q:((np.array(q,float)@RV.T)[:2]*[SC,-SC]+[ox,oy])
    pj=lambda q,h_=False:pr(HD(q)) if h_ else pr(A([q])[0])
    return dict(warm=out[0],night=out[1],m=M,P=P.astype(np.float32),navel=pj((.42-.55*(1-bo),.36,.15)),brain=pj((-.10,-1.50,.2),1),belly=pj((-.15,.25,.5)),neck=pj((-.18,-.80,.2)),chest=pj((-.42,-.15,.3)),rump=pj((-.2,1.1,.3)),rim=pj((-.12,-1.44,0),1),he=he,bo=bo,SC=SC)
if __name__=='__main__':
    import time;t=time.time();F=[fetus(bo=1.),fetus(bo=.70),fetus(bo=.70,rz=150),fetus(he=.8,bo=1.,SC=50)];o=[]
    for f in F:
        for k in('warm','night')[:2 if f is F[1] else 1]:
            a=np.zeros((H,W,3),np.uint8)+np.array([30,34,80],np.uint8);a[f['m']]=f[k][f['m']]
            for q in('navel','brain','belly','neck'):cv2.circle(a,tuple(int(v) for v in f[q]),2,(0,255,0),-1)
            o.append(a)
    print(time.time()-t);show(o,D+'t/f.png',1)
