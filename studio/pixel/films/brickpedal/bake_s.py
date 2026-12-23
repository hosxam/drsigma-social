"""sculpted: the pedal on its hinge, the brain's blue foot, the antibody, the brick"""
import sys;sys.path.insert(0,'/home/claude/px/vid/brickpedal')
from pr3 import *
import film3 as F3,time
ramp=F3.ramp;OUT='/home/claude/px/vid/brickpedal/';t0=time.time();V=rotm(27,-24,0)
STL=hx('0a0e18 161e2c 263244 3a4a5e 54687c 748a9c 98adba bccdd4 dcE8ea f6fcfc ffffff');RUB=hx('06060a 0e0f16 181a24 252834 363a48 4c5160 6a7080 9298a4 c4c8ce f0f2f4');CHR=hx('10141e 2a3444 4a5a6e 7488a0 a2b6c8 c8d8e2 e6f0f4 ffffff ffffff')
BLU=hx('061030 0c1e50 143474 1e4e9c 2c6cc0 4490dc 6cb4f0 9cd4fa ccecff f2fcff');SOK=hx('1c3a5c 2c5a84 4680ac 6ca8cc 9cccE4 c8e8f4 ecfaff ffffff');SOL=hx('3a2c24 665244 94806c c0ae98 e0d4c0 f6f0e2 ffffff')
BRK=hx('2a0606 4a0e0a 701a10 962c18 b84226 d45e38 ea8054 f8a67c ffcaa8 ffe8d4');MOR=hx('6a5848 94806c bca88e dcccb2 f2e8d4 fffaee');VIO=hx('140a34 261454 3e2280 5a38aa 7a56cc 9c7ce4 c0a6f4 e0d2ff f8f4ff')
W0,H0,SC_=330,330,50.;CX,CY=.15,1.25
HG=np.array([-1.75,.28,0.])
def tilt(a):return rotm(0,0,a)
def pt(a,u,h,z):return V@(tilt(a)@np.array([u,h,z])+HG)
def px_(p):return (float(W0/2+(p[0]-CX)*SC_),float(H0/2-(p[1]-CY)*SC_))
def rend(s,mats,**k):
    o=s.render(W0,H0,CX,CY,SC_,6.,.6);n=noise(H0,W0,1.3,4);im,m=shade(o,mats,dz=.75,edge=.12,tint=.02*n+k.get('t',0),bump=k.get('b'));return im,m,o
AN=[36-31*i/9 for i in range(10)]      # 0 up .. 9 floored
def pedal(a):
    s=S();s.at(V);s.box((0,-.05,0),(2.15,.10,1.35),.08,1,0);[s.ell((x,.06,z),(.10,.07,.10),2,0) for x in(-1.95,1.95) for z in(-1.12,1.12)]
    s.cone(V.T@V@np.array([-1.75,.28,-1.18]),(-1.75,.28,1.18),.17,.17,2,1);[s.box((-1.75,.12,z),(.20,.20,.09),.05,1,1) for z in(-1.22,1.22)]
    e=tilt(a)@np.array([2.55,-.05,0])+HG;f=np.array([1.15,.05,0]);n=80
    for z in(-.62,.62):s.chain([f+(e-f)*k/n+np.array([.17*math.cos(k*.62),0,z+.17*math.sin(k*.62)]) for k in range(0,n+1,2)],[.048]*41,2,2)
    s.at(V@tilt(a),V@HG);s.box((1.72,.02,0),(1.62,.055,1.12),.10,2,3);s.box((1.75,.09,0),(1.48,.05,.98),.10,3,4);[s.box((.50+i*.36,.155,0),(.085,.05,.90),.04,3,4,.02) for i in range(8)]
    im,m,o=rend(s,{1:(STL,.35,.95),2:(CHR,.8,1.05),3:(RUB,.55,1.15)});return im,m
HF=760;OFY=HF-H0            # the foot sprite is taller: OFY px above the pedal sprite
TOPL=(150.,-400.)          # where the leg starts, in pedal-sprite px (the pituitary)
def foot(a,lift=0.,back=0.):
    s=S();F0=tilt(a*(1-.6*min(1,lift)))@rotm(0,0,2+6*lift);T=V@(tilt(a)@np.array([0,.21,-.60])+HG+np.array([back,lift,0]));s.at(V@F0,T)
    s.chain([(.55,.07,0),(1.1,.07,.0),(1.9,.07,.02),(2.55,.10,.02)],[.30,.27,.34,.29],3,0,.12);s.box((1.5,-.16,0),(1.4,.22,.8),.03,3,0,0,1)
    s.chain([(.60,.42,0),(1.15,.42,0),(1.75,.36,.02),(2.42,.30,.02)],[.36,.34,.36,.28],1,1,.22);s.ell((2.45,.30,.02),(.34,.25,.31),1,1,.12);s.cone((.60,.45,0),(.55,.95,0),.36,.33,1,1,.2)
    for i in range(4):s.cone((1.02+i*.25,.80-i*.075,-.17),(1.12+i*.25,.80-i*.075,.21),.045,.045,2,2)
    s.at();k0=V@F0@np.array([.55,.90,0])+T;k1=V@F0@np.array([.50,1.15,0])+T+np.array([0,.12,0]);tp=np.array([(TOPL[0]-W0/2)/SC_+CX,(H0/2-TOPL[1])/SC_+CY,k1[2]])
    s.cone(k0,k1,.31,.31,2,3);q=lambda u:k1*(1-u)+tp*u+np.array([-.35*math.sin(math.pi*u)*(1+.5*lift),0,0])
    s.chain([q(u) for u in(0,.12,.25,.4,.55,.7,.85,1.)],[.42,.46,.50,.50,.44,.36,.27,.15],1,4,.1)
    cy=CY+OFY/2/SC_;o=s.render(W0,HF,CX,cy,SC_,6.,.6);n=noise(HF,W0,1.3,4);n2=noise(HF,W0,6,7);yy=np.arange(HF)[:,None];fo=.05*np.sin(yy/7.+2*n2)*(o['m']==1);return shade(o,{1:(BLU,.35,1.12),2:(SOK,.2,1.05),3:(SOL,.2,1.0)},dz=.75,edge=.12,tint=.02*n+fo,bump=.010*n2)
def brick(a,lift=0.,rz=0.,ry=0.):
    s=S();s.at(V@tilt(a)@rotm(0,ry,rz),V@(tilt(a)@np.array([1.95,.69+lift,.42])+HG));w,h,d=1.02,.46,.52;s.box((0,0,0),(w,h,d),.07,1,0)
    [s.cone((x,.2,0),(x,.9,0),.17,.17,1,0,.02,1) for x in(-.55,0,.55)]
    [s.chain(q,[.085]*2,2,1,.03) for q in([(0,-.33,d),(0,-.02,d)],[(0,-.02,d),(-.27,.28,d)],[(0,-.02,d),(.27,.28,d)])];[s.chain(q,[.052]*2,2,1,.03) for q in([(-.17,-.0,d),(-.40,.25,d)],[(.17,-.0,d),(.40,.25,d)])]
    n1,n2=noise(H0,W0,1.1,3),noise(H0,W0,3.5,5);im,m,o=rend(s,{1:(BRK,.05,1.10),2:(MOR,.15,1.05)},b=.006*n1+.006*n2,t=.06*n2+.05*n1-.18*(n1>1.7));return im,m
def ab(ry,pal,mats=None,rx=8,seed=1):
    """an antibody: two arms of four domains, a hinge, a stem of four"""
    s=S();s.at(rotm(rx,ry,0));g=.10
    for k in(-1,1):
        u=np.array([k*.62,.78,0.]);u/=np.linalg.norm(u);v=np.array([u[1],-u[0],0])*k
        for j,(l) in enumerate((.48,1.22)):
            for w,mt in((-.24,1),(.24,2)):c=u*l*1.25+v*w*-1+np.array([0,.10,.10*(1 if w<0 else -1)]);s.ell(c,(.37,.50,.36),mt,0,.12,0,(0,0,-k*38.5))
        tip=u*2.15+np.array([0,.10,0]);s.ell(tip,(.30,.16,.26),3,1,.05,0,(0,0,-k*38.5))
        for l,mt in((.62,1),(1.36,1)):s.ell((k*.25,-l,.08*k),(.33,.46,.36),mt,0,.12)
    s.chain([(-.3,.35,0),(0,-.15,0),(.3,.35,0)],[.13,.16,.13],2,0,.1)
    o=s.render(150,150,0,.12,34.,4,.5);n1,n2=noise(150,150,1.1,seed),noise(150,150,3,seed+2);im,m=shade(o,{1:(pal,.35,1.0),2:(pal,.35,1.28),3:(MOR if mats is None else mats,.5,1.05)},dz=.75,edge=.12,bump=.012*n1+.02*n2,tint=.03*n2);return im,m
if __name__=='__main__':
    O=dict(ped=[pedal(a) for a in AN]);print(time.time()-t0,flush=True);O['foot']=[foot(a) for a in AN];O['lift']=[foot(AN[9],q,-.25*q) for q in(.0,.12,.35,.7,1.1,1.5,1.8)];O['brick']=[brick(a) for a in AN];O['fall']=[brick(AN[0],0,rz,ry) for rz,ry in((-26,30),(-20,22),(-13,14),(-6,6))];print(time.time()-t0,flush=True)
    O['ab']=[ab(q,BRK) for q in np.linspace(-50,50,12)];O['abv']=[ab(q,VIO,SOK) for q in np.linspace(-50,50,8)]
    O['pt']=[dict(foot=px_(pt(a,2.0,.2,-.5)),brick=px_(pt(a,1.95,.7,.42)),tip=px_(pt(a,3.3,.1,0)),btop=px_(pt(a,1.95,1.15,.42))) for a in AN];O['base']=px_(V@np.array([0,0,0.]));print(O['base'],O['pt'][0],O['pt'][9])
    pickle.dump(O,open(AD+'sculpt.pkl','wb'));print(time.time()-t0)
    def comp(i,f=True,b=True):
        q=np.zeros((H0,W0,3),np.uint8)+np.array([60,24,40],np.uint8)
        for k,on in(('ped',1),('foot',f),('brick',b)):
            if on:
                im,m=O[k][i];im,m=(im[-H0:],m[-H0:]);q[m]=im[m]
        return q
    show([comp(0,1,0),comp(9,1,1),comp(9,0,1),comp(0,0,0),rgba(*O['foot'][5]),rgba(*O['lift'][6])],OUT+'tmp/s.png',1.1);show([rgba(*O['ab'][i]) for i in(0,5,9)]+[rgba(*O['abv'][3])]+[rgba(*O['fall'][0])],OUT+'tmp/s2.png',2)
