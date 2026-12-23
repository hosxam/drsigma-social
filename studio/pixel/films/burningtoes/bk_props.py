"""tablets, beads, claws, germs, the lamp cable, icons"""
import sys;sys.path.insert(0,'/home/claude/px/vid/burningtoes')
from r3 import *
import film3 as F3
WHT=hx('3a3450 5c5672 807a94 a49eb2 c4bfcc dcd8de eeebec f8f6f4 ffffff ffffff');GLD=hx('5a2a04 8c4a08 bc7010 e29a1e f8c038 ffdc64 ffee9c fff8d0 ffffff');CYN=hx('04222e 083a48 0e5866 187a84 2a9c9e 4cbcb4 80d8c8 b8eee0 ecfffa ffffff')
CRM=hx('30041a 580c2c 861840 b22c54 d64c6c ee7488 faa0a4 ffcac4 fff0ea ffffff');STL=hx('141a2c 262f48 3e4a68 5c6a88 808ea8 a6b2c6 c8d0de e4e8f0 ffffff ffffff')
MYE=hx('3a1c14 643420 8e5630 b47e48 d4a468 eac68e f6e0b4 fef2d8 ffffff ffffff');AXN=hx('3a0a14 661824 96303a c25050 e0786a f2a48c fcd0b4 fff0e0 ffffff');PLP=hx('140822 26123c 3c1e58 563078 744a98 946cb4 b492cc d4bce2 f0e4f6 ffffff')
KID=hx('2a0810 541218 7c2024 a23232 c04a42 d86a56 e88c70 f4b094 fbd2ba ffece0 ffffff');WOD=hx('2a120a 4a2412 6c3a1e 90542e b07444 cc9862 e4bc8a f4dcb8 fff4e0 ffffff');GRY=hx('24242e 3c3c48 585864 767682 9696a0 b6b6be d2d2d8 ececf0 ffffff ffffff')
def sp(s,w,h,sc,mats,cx=0,cy=0,ol=(20,3,10),edge=.08,dz=.75,tn=.02,aol=.5):
    o=s.render(w,h,cx,cy,sc,8,aol);im,M=shade(o,mats,dz=dz,edge=edge,ol=ol,tint=tn*noise(h,w,1.3,3));return dict(im=im,m=M,mat=o['m'],P=o['P'].astype(np.float32))
def tablet(w,sc,tilt,pal,r=1.,score=True,rz=0,th=.26):
    s=S();s.at(rotm(tilt,0,rz));n=40
    s.cone((0,0,-th*.35),(0,0,th*.35),r*.80,r*.80,1)           # body
    s.p=[];s.at(rotm(tilt,0,rz));s.ell((0,0,0),(r,r,th*1.25),1);s.box((0,0,0),(r*.98,r*.98,th*.62),.05,9,0,0,2) if 0 else None
    if score:s.box((0,0,th*1.25),(.055*r,r*1.2,.10),.02,1,0,0,1)
    return s
def disc(w,h,sc,rx_,ry_,rz_,pal,r=1.,th=.24,score=True,gl=.25):
    """a real flat tablet: rounded cylinder traced analytically on a grid of many boxes is slow, so revolve by hand"""
    R0=rotm(rx_,ry_,rz_);ss_=3;W_,H_=w*ss_,h*ss_;Y,X=np.mgrid[0:H_,0:W_].astype(float);O=np.stack([(X+.5-W_/2)/(sc*ss_),-(Y+.5-H_/2)/(sc*ss_),np.full(X.shape,4.)],-1);z=O[...,2].copy();P=O.copy();hit=np.zeros(X.shape,bool)
    def sd(q):
        l=np.hypot(q[...,0],q[...,1]);dome=.10*r*np.clip(1-(l/r)**2,0,1);dx=l-(r-.07);dy=np.abs(q[...,2])-(th/2-.07+dome);d=np.minimum(np.maximum(dx,dy),0)+np.hypot(np.maximum(dx,0),np.maximum(dy,0))-.07
        if score:g=np.hypot(q[...,0],np.maximum(0,np.abs(np.abs(q[...,2])-(th/2+.10*r))))-.055*r;d=np.maximum(d,-g)
        return d
    for _ in range(46):q=P@R0;d=sd(q)*.8;P[...,2]-=d;hit=d<.004
    q=P@R0;e=.004;N=np.stack([sd(q+np.array(v)*e)-sd(q-np.array(v)*e) for v in((1,0,0),(0,1,0),(0,0,1))],-1)@R0.T;N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-9;o=dict(m=(hit&(P[...,2]>-3)).astype(int)[1::ss_,1::ss_],N=N[1::ss_,1::ss_],P=P[1::ss_,1::ss_],ao=np.ones((h,w)),sc=sc);n=noise(h,w,.8,4);im,M=shade(o,{1:(pal,gl,1.02 if pal is WHT else .74)},dz=.8,edge=.14,tint=.022*n);return dict(im=im,m=M)
def bead(d):
    s=S();s.ell((0,0,0),(1,1,1),1);return sp(s,d,d,d/2.25,{1:(GLD,.7,1.05)},ol=(80,34,4),tn=0)
def claw(sc,k,rz,w,bead_=0,cuff=0.,ry=0):
    """isoniazid: two small lobes with a pincer; k 0 open .. 1 shut; bead_ = B6 held inside; cuff = steel lock"""
    s=S();R0=rotm(12,ry,rz);s.at(R0);s.ell((0,-1.25,0),(.52,.46,.46),1);s.ell((-.36,-1.62,.05),(.34,.32,.34),1,0,.12);s.ell((.40,-1.60,-.05),(.30,.30,.30),1,0,.12)
    a0=lp_(1.02,.42,k)
    for sd in(-1,1):
        P=[];
        for i in range(8):u=i/7;a=-math.pi/2+sd*(.32+u*(2.62-.72*(1-k)));rr=1.02+.42*(1-k)*u;P.append((rr*math.cos(a),rr*math.sin(a),0))
        s.chain(P,[.30,.29,.27,.25,.23,.21,.19,.13],1,1,.10)
    if bead_:s.ell((0,0,0),(.74,.74,.74),2,2)
    if cuff>0:
        s.box((0,.98,.42),(.40,.32,.18),.08,3,3);s.chain([(-.24,1.24,.42),(-.24,1.56,.42),(0,1.74,.42),(.24,1.56,.42),(.24,1.24,.42)],[.085]*5,3,3);s.ell((0,1.0,.62),(.09,.09,.05),4,4)
    return sp(s,w,w,sc,{1:(CYN,.55,1.0),2:(GLD,.7,.95),3:(STL,.6,1.05),4:(PLP,.1,.3)},ol=(2,18,28),tn=.015)
lp_=lambda a,b,k:a+(b-a)*k
def rod(rz,sc=13.,w=78,seed=0):
    """the TB rod: slim, slightly bent, waxy, a little beaded"""
    r=np.random.default_rng(seed);s=S();s.at(rotm(18,0,rz));P=[];b=r.uniform(-.35,.35)
    for i in range(9):u=i/8*2-1;P.append((2.25*u,b*(1-u*u)*1.6,0))
    s.chain(P,[.40,.46,.43,.47,.43,.47,.43,.46,.38],1,0,.06)
    return sp(s,w,w,sc,{1:(CRM,.60,1.0)},ol=(40,2,20),tn=.05)
def cable():
    """nerve fibre: fatty sleeve in pieces, a lamp in every gap. runs top left to bottom right"""
    W_,H_=300,520;SC=46.;s=S();c=lambda u:np.array([-2.6+5.0*u+.55*math.sin(u*4.2),6.4-12.8*u,.25*math.sin(u*7)]);L=[]
    def seg(a,b,r,mat,g,z=0,dx=0):
        P=[c(a+(b-a)*i/8)+np.array([dx,0,z]) for i in range(9)];s.chain(P,[r*q for q in(.55,.86,.98,1.,1.,1.,.98,.86,.55)],mat,g,.08)
    s.chain([c(i/30) for i in range(31)],[.30]*31,2,0)
    N=[.02,.225,.43,.635,.84,1.03]
    for a,b in zip([-.18]+N,N+[1.2]):seg(a+.026,b-.026,.80,1,1)
    for u in N[1:-1]:L.append(c(u))
    # neighbours in the bundle, thinner and further back
    for dx,z,r in((2.35,-1.6,.56),(-2.3,-1.5,.60),(4.0,-2.6,.5)):
        s.chain([c(i/30)+np.array([dx,0,z]) for i in range(31)],[.20]*31,2,3);off=.09 if dx>0 else .05
        for a in np.arange(-.2+off,1.2,.19):seg(a+.022,a+.168,r,3,4,z,dx)
    d=sp(s,W_,H_,SC,{1:(MYE,.32,1.02),2:(AXN,.30,1.0),3:(PLP,.10,.66)},tn=.03,edge=.10,aol=.6);d['lamps']=[(150+p[0]*SC,260-p[1]*SC) for p in L];d['path']=np.array([(150+c(u)[0]*SC,260-c(u)[1]*SC) for u in np.linspace(0,1,80)]);return d
def lampim(sc):
    s=S();s.ell((0,0,0),(1.,1.,1.),1);s.box((0,1.05,0),(.40,.16,.40),.06,2,1);s.box((0,-1.02,0),(.34,.12,.34),.05,2,1);o={}
    for n,p in(('on',hx('a85a08 d88a18 f8b830 ffd860 ffee9a fffbd8 ffffff ffffff')),('off',hx('16141e 26232f 3a3646 524c60 6e687c 8c869a b0aabc dcd8e2'))):o[n]=sp(s,int(sc*2.9),int(sc*2.9),sc,{1:(p,.7,1.1),2:(STL,.4,.9)},tn=0)
    return o
def icons():
    o={};w,h=104,84
    # HIV
    s=S();s.at(rotm(15,20,0));s.ell((0,0,0),(1,1,1),1);n=34
    for i in range(n):y=1-2*(i+.5)/n;r=math.sqrt(1-y*y);a=i*2.399963;d=np.array([r*math.cos(a),y,r*math.sin(a)]);s.cone(d*.95,d*1.24,.055,.055,2,1);s.ell(d*1.30,(.125,.125,.125),2,1,.04)
    o['hiv']=sp(s,w,h,28,{1:(PLP,.35,1.05),2:(CRM,.4,1.05)})
    # drop of blood on a test strip
    s=S();s.at(rotm(28,-22,-16));s.box((0,-.55,0),(.40,1.25,.07),.04,1);s.box((0,.35,.08),(.26,.28,.02),.02,2,1);s.at();s.ell((-.02,.92,.45),(.44,.44,.40),3,2);s.cone((-.02,1.05,.45),(-.02,1.78,.42),.34,.03,3,2,.10)
    o['sugar']=sp(s,w,h,25,{1:(WHT,.2,1.),2:(CYN,.2,.9),3:(CRM,.7,.8)},cy=-.05)
    # plate, almost empty
    s=S();s.at(rotm(-48,0,0));s.ell((0,0,-.10),(1.75,1.75,.16),1);s.ell((0,0,.16),(1.22,1.22,.16),1,0,.05,1);s.ell((-.25,.15,.10),(.30,.20,.12),2,2);s.ell((.02,-.12,.10),(.12,.10,.08),2,2);s.ell((.35,.22,.08),(.08,.07,.06),2,2);s.at(rotm(-48,0,0),(0,0,.0));s.chain([(2.1,-1.2,0),(2.1,.2,0)],[.07,.06],3,3);s.box((2.1,.72,0),(.17,.42,.04),.04,3,3)
    o['food']=sp(s,w,h,22,{1:(hx('1c2a44 2e4466 486690 6c8cb4 98b2d0 c2d2e4 e2eaf2 f8fafc ffffff ffffff'),.35,1.05),2:(WOD,.2,1.),3:(STL,.6,1.)},cx=.18)
    # a glass of alcohol
    s=S();s.at(rotm(16,0,0));s.cone((0,-.95,0),(0,1.0,0),.62,.80,1);s.box((0,-1.95,0),(1.2,.75,1.2),.04,1,0,0,1);s.box((0,2.05,0),(1.3,.75,1.3),.04,1,0,0,1);s.cone((0,-.72,0),(0,.35,0),.56,.70,2,1) if 0 else None
    d=sp(s,w,h,30,{1:(STL,.5,1.1)});P=d['P'];m=d['mat']==1;y=P[...,1];x=P[...,0];liq=m&(y<.28)&(y>-1.06)&(np.abs(x)<.60+.09*(y+.9));im=d['im'];a=hx('5a1c06 8a3408 ba560e dc7e1c f0a63a fccc6c fff0b4');g=(im@np.array([.3,.59,.11]))/255;im[liq]=a[np.clip(((g*.9+.05)*len(a)+np.tile(B8,(11,13))[:h,:w]*.8).astype(int),0,6)][liq];top=m&(((x/.70)**2+((y-.28)/.16)**2)<1);im[top]=(255,214,120);d['im']=im;o['alc']=d
    # walking stick + older hand is drawn as a stick and glasses
    s=S();s.at(rotm(0,-20,-14));P=[(.0,-2.2,0),(.0,.75,0)]+[(-.42+.42*math.cos(a),.75+.42*math.sin(a),0) for a in np.linspace(.3,math.pi*1.02,8)];s.chain(P,[.10]+[.12]*9,1,0,.02);s.ell((0,-2.22,0),(.16,.12,.16),2,1);s.at(rotm(8,-18,0),(1.25,-.15,0))
    for dx in(-.52,.52):s.chain([(dx+.40*math.cos(a),.36*math.sin(a),0) for a in np.linspace(0,2*math.pi,15)],[.065]*15,3,2)
    s.chain([(-.13,.06,0),(0,.14,.03),(.13,.06,0)],[.06]*3,3,2);s.chain([(-.92,.05,0),(-1.05,.06,-.9)],[.05,.04],3,2);s.chain([(.92,.05,0),(1.05,.06,-.9)],[.05,.04],3,2)
    o['old']=sp(s,w,h,20,{1:(WOD,.4,1.05),2:(GRY,.1,.4),3:(GLD,.6,1.)},cx=.35,cy=-.45);return o
def kidney():
    sys.path.insert(0,'/home/claude/px/mesh');import organ as O
    v=np.concatenate([np.asarray(m.vertices) for n,m in O._load('/home/claude/px/mesh/k1.glb') if re_('capsule|hilum',n)]);c=(v.min(0)+v.max(0))/2;d=O.sprite([('/home/claude/px/mesh/k1.glb','capsule',KID,'lobe'),('/home/claude/px/mesh/k1.glb','hilum','pancreas','lobe')],104,84,ext=.128,cen=tuple(c),yaw=-20,pitch=0,aon=16);os.chdir('/home/claude/px');return dict(im=d['im'],m=d['m'])
import re;re_=re.search
if __name__=='__main__':
    o={};o['tab']=[disc(150,150,52,-38+4*i,10,i*3-20,WHT) for i in range(4)];o['tabS']=disc(64,64,24,-34,14,-20,WHT);o['b6']=disc(120,120,34,-36,-12,24,GLD,gl=.5);o['b6S']=disc(48,48,14,-36,-12,24,GLD,gl=.5)
    o['four']=[disc(70,70,25,-34,14,-20,WHT),disc(74,74,28,-30,-16,18,CRM,1.,.34,False,.6),disc(64,64,22,-36,10,40,hx('4a2010 7a3a18 a85c26 d08440 eaac66 f8ce94 fee8c4 fffaf0 ffffff')),disc(70,70,25,-30,-10,-50,hx('1c1a44 2e2e6a 484a92 6a6eb4 9298d0 bac0e6 dee2f6 ffffff ffffff'),1.,.30,False)]
    o['bead']={d:bead(d) for d in(17,25,75)}
    o['claw']=[[claw(9.5,k,a,48) for k in(0,.5,1.)] for a in range(0,360,45)];o['held']=[claw(9.5,1.,a,48,1) for a in range(0,360,45)];o['lock']=[claw(9.5,1.,a,48,1,1.) for a in range(-40,41,20)]
    o['clawB']=[claw(30,k,-24,148,b,q) for k,b,q in((0,0,0),(0,1,0),(.35,1,0),(.7,1,0),(1.,1,0),(1.,1,1))]
    o['rod']=[rod(a,13.,78,i) for i,a in enumerate(range(0,180,18))];o['rodS']=[rod(a,5.,30,i) for i,a in enumerate(range(0,180,18))];o['rodB']=rod(-28,30.,170,3)
    o['cable']=cable();o['lamp']={r:lampim(r) for r in(4,6,15)};o['ic']=icons();o['ic']['kid']=kidney()
    pickle.dump(o,open(AD+'props.pkl','wb'));A=lambda d:rgba(d['im'],d['m'])
    show([A(o['cable'])]+[A(x) for x in o['clawB'][:6]],D+'t/p1.png',1,cols=4);show([A(x) for x in(o['tab'][0],o['tab'][3],o['b6'],o['b6S'],*o['four'],o['rodB'],*o['rod'][:3],*o['rodS'][:2],o['held'][1],o['lock'][1],o['claw'][2][0],o['lamp'][15]['on'],o['lamp'][15]['off'],o['lamp'][6]['on'],o['bead'][17],o['bead'][9],*o['ic'].values())],D+'t/p2.png',2,cols=8)
