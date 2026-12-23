"""11-week fetus on its back, head to the left (the classic crown to rump view). 1 unit = 1 cm. Also the late-pregnancy babies, same view."""
import sys;sys.path.insert(0,'/home/claude/px/vid/innocentcat')
from r3 import *
lp=lambda a,b,k:a+(b-a)*k
SKN=hx('4a1824 7a2f38 a84c4c cc6e60 e48e78 f2ac92 fac6ac fedcc6 fff0e0 ffffff')
CORD=hx('3a1a2c 603048 8c5068 b47888 d4a0a4 ecc4bc f8e0d4 fff4ea');VES=hx('1a1c50 303c84 4c60b0 7088cc 98b0e0 c8d8f4 f0f8ff')
CROWN,RUMP=(-2.22,.06),(1.93,-.30)
def young(k=0.,j=0.,SC=44.,w=300,h=520,ox=150,oy=262,cord=True,rz=0):
    """k kick 0..1, j arm wave 0..1"""
    s=S();s.at(rotm(8,10,rz))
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
    return rgba(np.clip(im,0,255),M),dict(m=m,P=P.astype(np.float32),crown=f(CROWN),rump=f(RUMP),f=None)
def late(SC=40.,w=250,h=116,ox=125,oy=58,br=0.,k=0.):
    """late baby lying, head to the left, face up"""
    RV=np.diag([-1.,1,1])@rotm(0,0,90)@rotm(6,-24,0);SK=hx('42141c 6e2a2a 984438 ba6450 d48468 e8a284 f4bc9c fcd2b6 ffe4ce fff2e4 ffffff')
    s=S();s.at(RV)
    s.ell((-.12,-1.44,0),(.86,.76,.70),1,0,0,rot=(0,0,24));s.ell((.36,-1.16,0),(.46,.48,.48),1,0,.28);s.ell((.48,-1.58,0),(.36,.34,.46),1,0,.25);s.ell((.84,-1.37,.24),(.10,.10,.13),1,0,.12,1)
    s.cone((.80,-1.40,0),(.90,-1.24,0),.07,.09,1,0,.10);s.ell((.93,-1.20,0),(.10,.085,.095),1,0,.06);s.ell((.84,-1.04,0),(.09,.048,.13),3,0,.05);s.ell((.81,-.955,0),(.085,.042,.11),3,0,.05);s.ell((.68,-.82,0),(.17,.13,.17),1,0,.12);s.ell((.50,-1.03,.32),(.23,.23,.19),1,0,.14);s.ell((.74,-1.36,.25),(.10,.085,.12),1,0,.04)
    s.ell((-.10,-1.20,.60),(.14,.21,.08),1,0,.05,rot=(0,20,-18));s.ell((-.08,-1.19,.69),(.07,.12,.06),1,0,.04,1,rot=(0,20,-18))
    b=1+.03*br;s.chain([(-.20,-.72,0),(-.50,-.20,0),(-.62,.45,0),(-.42,1.08,0),(.02,1.42,0)],[.36,.56*b,.62*b,.60,.50],1,0,.30);s.ell((-.12,.40,0),(.62*b,.72,.58),1,0,.3)
    s.chain([(.05,1.30,-.28),(.78,.72,-.36),(.42,1.52,-.34)],[.34,.24,.16],1,1,.12);s.chain([(-.20,-.30,-.42),(.40,.02,-.52),(.60,-.40,-.34)],[.22,.17,.12],1,1,.1);s.ell((.64,-.50,-.32),(.12,.14,.09),1,1,.05)
    kx,ky=.98+.08*k,.56-.10*k;fx,fy=.50+.22*k,1.40+.06*k
    s.chain([(.02,1.18,.30),(kx*.55,.86,.42),(kx,ky,.46)],[.42,.36,.25],1,2,.15);s.chain([(kx,ky,.46),(lp(kx,fx,.5),(ky+fy)/2,.52),(fx,fy,.50)],[.26,.25,.17],1,2,.10);s.chain([(fx,fy,.50),(fx+.18,fy+.16,.52),(fx+.40,fy+.17,.52)],[.18,.16,.13],1,2,.08)
    s.chain([(-.28,-.36,.46),(.14,-.02,.66),(.42,.10,.68)],[.25,.21,.16],1,3,.12);s.chain([(.42,.10,.68),(.66,-.26,.62),(.78,-.56,.52)],[.17,.14,.09],1,3,.08);s.ell((.82,-.68,.50),(.12,.14,.09),1,3,.06)
    for i in range(4):s.cone((.80+.055*i-.05,-.74,.52),(.86+.045*i-.05,-.86+.03*i,.50),.042,.036,1,3,.02)
    o=s.render(w,h,(w/2-ox)/SC,(oy-h/2)/SC,SC,5,.45);P=o['P']@RV;x,y,z=P[...,0],P[...,1],P[...,2];m=o['m']
    im,M=shade(o,{1:(SK,.12,1.02),3:(hx('7a2c34 a84c4c cc7468 e4988a f4bcac fcdccc'),.15,1.0)},dz=.8,edge=.10,ol=(34,10,18),tint=.018*noise(h,w,5,2)*(m==1));im=im.astype(float);bb=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
    u=(x-.75)/.115;q=(m==1)&(z>.12)&(np.abs(u)<1)&(np.abs(y+1.325-.035*(1-u*u))<.020);im[q]=(96,36,40);q=np.clip((-1.18-y)*1.0+(.36-x)*.9,0,1);kk=(m==1)&(y<-.98)&(x<.62)&(bb<.62*np.clip(q*1.3,0,1));im[kk]=im[kk]*.45+np.array([52,26,26])*.55
    return rgba(np.clip(im,0,255),M)
if __name__=='__main__':
    A=sys.argv[1:]
    if 'test' in A:
        a,d=young();print(d['crown'],d['rump']);b=late();r,_=young(SC=36,w=250,h=116,ox=128,oy=70,cord=False);show([a[100:400]],D+'tmp/f1.png',k=3);show([b,r],D+'tmp/f2.png',k=3)
    if 'late' in A:
        O=pickle.load(open(AD+'fet.pkl','rb'));O['late']=[[late(s,br=j/2,k=.5*j) for j in range(3)] for s in(28,31,35,39,43)];pickle.dump(O,open(AD+'fet.pkl','wb'))
    if 'bake' in A:
        Q=[young(.5-.5*math.cos(i/8*2*math.pi),.5-.5*math.cos(i/8*2*math.pi+1.6)) for i in range(8)]
        SZ=[20,24,28,32,36];row=[[young(.5-.5*math.cos(j*1.6+i),.5-.5*math.sin(j*1.6+i),SC=s,w=250,h=116,ox=125,oy=72,cord=False) for j in range(4)] for i,s in enumerate(SZ)]
        lt=[[late(s,br=j/2,k=.5*j) for j in range(3)] for s in(28,31,35,39,43)]
        pickle.dump(dict(big=Q,row=[[(a,d['crown'],d['rump']) for a,d in r] for r in row],SZ=SZ,late=lt),open(AD+'fet.pkl','wb'))
