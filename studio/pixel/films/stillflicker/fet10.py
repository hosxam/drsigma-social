"""11-week fetus on its back, head to the left (the classic crown to rump view). 1 unit = 1 cm. Also the late-pregnancy babies, same view."""
import sys;sys.path.insert(0,'/home/claude/px/vid/stillflicker')
from r3 import *
RT=[8,10,-38]
lp=lambda a,b,k:a+(b-a)*k
SKN=hx('4a1824 7a2f38 a84c4c cc6e60 e48e78 f2ac92 fac6ac fedcc6 fff0e0 ffffff')
CORD=hx('3a1a2c 603048 8c5068 b47888 d4a0a4 ecc4bc f8e0d4 fff4ea');VES=hx('1a1c50 303c84 4c60b0 7088cc 98b0e0 c8d8f4 f0f8ff')
CROWN,RUMP=(-2.22,.06),(1.93,-.30)
def young(k=0.,j=0.,SC=44.,w=300,h=520,ox=150,oy=262,cord=True):
    """k kick 0..1, j arm wave 0..1"""
    s=S();s.at(rotm(*RT))
    # head: big, forehead round, small chin. mats: 1 head, 5 trunk, 6 arm, 7 leg
    s.ell((-1.28,.02,0),(.95,.86,.82),1,0,0,rot=(0,0,-6));s.ell((-1.12,.44,0),(.62,.50,.58),1,0,.25);s.ell((-.74,.28,0),(.42,.44,.46),1,0,.22)
    s.ell((-1.06,.90,.36),(.12,.10,.10),1,0,.10,1);s.ell((-1.04,.845,.34),(.105,.10,.11),1,0,.04)
    s.cone((-1.10,.88,0),(-.90,.97,0),.055,.075,1,0,.10);s.ell((-.87,.985,0),(.075,.075,.08),1,0,.05);s.ell((-.725,.915,0),(.05,.06,.10),1,0,.05);s.ell((-.635,.885,0),(.045,.055,.09),1,0,.04);s.ell((-.49,.78,0),(.12,.13,.13),1,0,.10)
    s.ell((-.98,.02,.76),(.14,.18,.07),1,0,.05,rot=(0,-10,20));s.ell((-.97,.02,.83),(.07,.11,.05),1,0,.03,1)
    # trunk
    s.chain([(-.72,-.02,0),(-.32,-.12,0),(.25,-.10,0),(.85,-.10,0),(1.34,-.18,0),(1.58,-.26,0)],[.30,.40,.54,.58,.46,.34],5,0,.22);s.ell((.72,.12,0),(.62,.46,.50),5,0,.25)
    # far limbs
    s.chain([(1.40,-.02,-.24),(1.96+.05*k,.52,-.30),(2.34,.12+.1*k,-.26)],[.22,.15,.10],7,1,.1);s.ell((2.44,.20+.1*k,-.24),(.10,.17,.07),7,1,.06)
    s.chain([(-.12,.16,-.34),(.22,.66,-.44),(-.20,.98-.1*j,-.36)],[.15,.11,.075],6,1,.08);s.ell((-.30,1.04-.1*j,-.34),(.12,.08,.06),6,1,.05)
    # near leg
    kx,ky=1.92+.08*k,.62+.16*k;fx,fy=2.42+.14*k,.02+.34*k
    s.chain([(1.36,-.06,.26),((1.36+kx)/2+.03,(ky-.06)/2+.06,.34),(kx,ky,.36)],[.27,.21,.15],7,2,.12);s.chain([(kx,ky,.36),(fx,fy,.34)],[.15,.10],7,2,.08);s.chain([(fx,fy,.34),(fx+.10,fy+.14,.36),(fx+.13,fy+.27,.36)],[.10,.085,.07],7,2,.06)
    for i in range(5):s.ell((fx+.16-.028*i,fy+.35-.012*i,.36),(.030,.040,.032),7,2,.02)
    # near arm: elbow out, hand toward the face
    ex,ey=.24,.62+.05*j;hx_,hy=-.24+.10*j,1.04+.16*j
    s.chain([(-.16,.10,.36),(.10,.40,.48),(ex,ey,.50)],[.18,.14,.115],6,3,.10);s.chain([(ex,ey,.50),(hx_,hy,.44)],[.115,.075],6,3,.07);s.ell((hx_-.09,hy+.05,.43),(.10,.075,.06),6,3,.05)
    for i in range(4):s.cone((hx_-.14+.02*i,hy+.04+.028*i,.44),(hx_-.27+.035*i,hy+.05+.05*i,.44),.030,.024,6,3,.015)
    if cord:
        c=bez([(.86,.52,.0),(.95,1.25,.25),(1.75,1.35,.1),(1.35,2.0,-.1),(.55,2.35,-.2)],34);s.chain(c,[.085]*34,2,4,.02);t=np.linspace(0,30,120);C=np.stack([np.interp(t/30*33,range(34),c[:,i]) for i in range(3)],1)
        d=np.gradient(C,axis=0);d/=np.linalg.norm(d,axis=1,keepdims=True);n=np.stack([-d[:,1],d[:,0],d[:,2]*0],1);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9;q=C+(n*np.sin(t)[:,None]+np.array([0,0,1])*np.cos(t)[:,None])*.062;s.chain(q,[.045]*120,4,4,.02)
    o=s.render(w,h,(w/2-ox)/SC,(oy-h/2)/SC,SC,5,.45);R=s.R;P=o['P']@R;x,y,z=P[...,0],P[...,1],P[...,2];m=o['m'].copy()
    sk=(m==1)|(m>=5);n1=noise(h,w,2.2,4);o2=dict(o,m=m)
    mats={i:(SKN,.22,1.0) for i in(1,5,6,7)};mats[2]=(CORD,.3,1.0);mats[4]=(VES,.3,1.0)
    im,M=shade(o2,mats,dz=.8,edge=.085,ol=(44,10,24),tint=.016*n1*sk);im=im.astype(float);bb=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
    # thin see-through skin: red glow of blood in the trunk, fine vessels on the head
    g=np.exp(-(((x-.10)/.34)**2+((y+.02)/.30)**2))+.7*np.exp(-(((x-.72)/.42)**2+((y-.02)/.32)**2));k=(m==5)&(bb<.62*g);im[k]=im[k]*.62+np.array([176,34,44])*.38
    v=np.abs(np.sin(x*5+2.2*np.sin(y*4.2+1)+1.4*np.sin(x*2.7)));k=(m==1)&(v<.05)&(x<-.8)&(z>.3)&(y<.4)&(bb<.35);im[k]=im[k]*.8+np.array([150,40,60])*.2
    # closed eye: soft dark spot under the lid
    d=np.hypot((x+1.04)/.115,(y-.83)/.10);k=(m==1)&(d<1)&(z>.14);im[k]=im[k]*.55+np.array([54,30,60])*.45;k=(m==1)&(np.abs(d-1.12)<.14)&(z>.1);im[k]=im[k]*.8+np.array([255,226,210])*.2
    k=(m==1)&(np.abs(x+.685)<.016+.02*(SC<30))&(y>.86)&(np.abs(z)<.12);im[k]=(120,34,46)
    f=lambda q:np.array([(R@np.array([*q,0.]))[0]*SC+ox,oy-(R@np.array([*q,0.]))[1]*SC])
    return rgba(np.clip(im,0,255),M),dict(m=m,P=P.astype(np.float32),crown=f(CROWN),rump=f(RUMP),heart=f((.10,-.02)))
