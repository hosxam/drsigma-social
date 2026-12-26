"""nerve strip, spiral germ, antibodies, dinner plate, hammer, tube, drip"""
import sys;sys.path.insert(0,'/home/claude/px/vid/chickenwire')
from r3 import *
import time;t0=time.time();T_=D+'tmp/'
SLV=hx('1e1434 38264e 58406a 7c6082 a08598 c0a8ae d8c6c0 eaded0 f7f0e2 fffcf4 ffffff');COP=hx('2a0c04 4c1a08 743010 9c4c1a c46c28 e08e3c f4b05a fccf84 ffe8b8 fff8e4 ffffff')
CYS=hx('02282c 064448 0c666a 14898a 24aca6 46cabe 7ce2d2 b2f2e4 e0fcf4 ffffff ffffff');GRM=hx('140a30 24124c 38206c 50328e 6c4aae 8a68c8 aa8cde c8b0ee e2d4f8 f6f0fe ffffff')
ABP=hx('30041c 560a2c 80143c aa224a d03a58 ec5c6c fa8886 ffb4a8 ffdcd0 fff4ee ffffff')
def pk(im,m,**k):return dict(im=im,m=m,**k)
# ------------------------------------------------ nerve
NW,NH,NS=300,1500,32.;SEG,GAP=4.5,2.4;PIT=SEG+GAP
NC=lambda y:np.stack([np.asarray(.75*np.sin(np.asarray(y)*.17+.5)+.18*np.sin(np.asarray(y)*.41)),np.asarray(y)*1.,0*np.asarray(y)],-1)
YT=NH/NS/2
NODES=[YT-3.0-i*PIT for i in range(7)]      # centre of every gap, world y
def studs(s,c,R,A,n,rows,g,sz=.15,mat=3):
    """knobs round the axis A at centre c"""
    A=A/np.linalg.norm(A);u=np.cross(A,[0,0,1.]);u/=np.linalg.norm(u);w=np.cross(u,A)
    for j,h in enumerate(rows):
        for i in range(n):
            a=2*np.pi*(i+.5*(j%2))/n
            d=u*np.cos(a)+w*np.sin(a)
            if d[2]<-.35:continue
            p=c+A*h+d*R;s.cone(p,p+d*sz*1.1,sz*.45,sz*.45,mat,g,.03);s.ell(p+d*sz*1.7,(sz,sz,sz),mat,g,.03)
def nerve():
    s=S();r=np.random.default_rng(3);ys=np.linspace(YT+2,-YT-2,150);s.chain(NC(ys),[.40]*150,2,0,0.)
    g=1
    for i,y0 in enumerate([NODES[0]+PIT]+NODES):
        a,b=y0-GAP/2,y0-PIT+GAP/2;ts=np.linspace(0,1,15);yy=a+(b-a)*ts;rr=1.24*(1-.42*np.abs(2*ts-1)**7)+.05*np.sin(ts*7+i);s.chain(NC(yy),rr,1,g,.10)
        q=NC(a+(b-a)*(.35+.3*r.random()));s.ell(q+np.array([(-1)**i*.55,0,.95]),(.34,.62,.24),1,g,.35)
        if i in(2,5):c=NC((a+b)/2);s.box(c+np.array([.95,-.1,1.05]),(.95,1.30,1.05),.05,1,g,.0,1)
        g+=1
    for y in NODES:c=NC(y);A=NC(y+.1)-NC(y-.1);studs(s,c,.42,A,9,(-.62,-.2,.2,.62),g,.135);g+=1
    o=s.render(NW,NH,0,0,NS,3.2,.55);P=o['P'];c=NC(P[...,1]);rad=np.hypot(P[...,0]-c[...,0],P[...,2]);m=o['m'];n1=noise(NH,NW,1.0,4);n2=noise(NH,NW,3.,5)
    cut=(m==1)&(rad<1.10);tint=np.where(cut,.20*np.sign(np.sin(rad*34+np.arctan2(P[...,0]-c[...,0],P[...,2])))-.05,np.where(m==1,.018*n1+.012*n2+.04*np.sin(P[...,1]*9+1.5*np.sin(P[...,0]*2)),.05*np.sin(P[...,1]*22)*(m==2)))
    im,M_=shade(o,{1:(SLV,.35,1.),2:(COP,.55,1.05),3:(CYS,.5,1.1)},dz=.85,edge=.20,ol=(14,6,18),tint=tint,rim=.30)
    px=lambda y:(float(NW/2+NC(y)[0]*NS),float(NH/2-y*NS))
    return pk(im,M_,mat=m.astype(np.int8),nodes=[px(y) for y in NODES],path=np.array([px(y) for y in np.linspace(YT,-YT,600)]))
# ------------------------------------------------ germ : a spiral rod in a knobbly coat, one long tail
def germ(ph,sc=34,w=300,h=300,tilt=28,tail=True,bald=0.):
    s=S();Q=rotm(0,0,tilt)@rotm(0,16,0);s.at(Q);n=44;u=np.linspace(-3.0,3.0,n);k=2*np.pi/3.3;am=.62*np.ones(n)
    C=np.stack([u,am*np.sin(k*u+ph),am*.75*np.cos(k*u+ph)],1);rr=.66*np.clip(1-(np.abs(u)/3.35)**8,.2,1);s.chain(C,rr,1,0,.05)
    r=np.random.default_rng(6)
    for i in range(2,n-2,2):
        A=C[i+1]-C[i-1];A/=np.linalg.norm(A);U=np.cross(A,[0,0,1.]);U/=np.linalg.norm(U);W_=np.cross(U,A)
        for j in range(7):
            a=2*np.pi*(j+.5*(i//2%2))/7;d=U*np.cos(a)+W_*np.sin(a)
            if (Q@d)[2]<-.35:continue
            p=C[i]+d*rr[i];s.cone(p,p+d*.13,.06,.06,3,1,.03);s.ell(p+d*.21,(.125,.125,.125),3,1,.03)
    if tail:
        for sd in(1,):
            v=np.linspace(0,2.9,30);c=np.stack([sd*(3.0+v),.30*np.sin(v*4.2-ph*3)*np.minimum(1,v*2)+am[0]*np.sin(k*3.0*sd+ph)*np.exp(-v*1.5),.2*np.cos(v*4.2-ph*3)],1);s.chain(c,np.linspace(.075,.04,30),2,0,.03)
    o=s.render(w,h,.7 if tail else 0,.3 if tail else 0,sc,5.5,.5);n1=noise(h,w,1.1,4);im,m=shade(o,{1:(GRM,.45,1.),2:(GRM,.3,1.25),3:(CYS,.5,1.1)},dz=.85,edge=.16,ol=(10,4,24),tint=.03*n1*(o['m']==1),rim=.34);return pk(im,m,mat=o['m'].astype(np.int8))
# ------------------------------------------------ antibody
def ybody(rz,ry,sc,w):
    s=S();s.at(rotm(0,ry,0)@rotm(0,0,rz) if 0 else rotm(0,0,rz)@rotm(0,ry,0))
    for a in(-1,1):s.chain([(a*.13,-1.25,0),(a*.13,-.62,.02),(a*.15,.02,0)],[.17,.15,.17],1,0,.04)
    for a in(-1,1):
        s.chain([(a*.18,.05,0),(a*.55,.55,0),(a*.92,1.05,0)],[.17,.17,.19],1,0,.05);s.chain([(a*.46,.05,.05),(a*.80,.48,.05),(a*1.16,.93,.05)],[.12,.14,.16],2,0,.04);s.ell((a*1.10,1.12,0),(.20,.17,.18),3,0,.05)
    o=s.render(w,w,0,0,sc,3,.4);im,m=shade(o,{1:(ABP,.45,1.),2:(ABP,.4,1.22),3:(ABP,.5,1.35)},dz=.8,edge=.12,ol=(28,2,16),rim=.3);return pk(im,m)
# ------------------------------------------------ dinner
CH1=hx('2a0c04 4c1a06 742e0a 9c480e c26816 de8a26 f0aa44 fac66e ffe0a0 fff2d0 ffffff');PNK=hx('3e0c18 6a1c2c 963446 bc5260 d8747c ec9698 f8b8b2 ffd6ca ffece2 fffaf4 ffffff');PLT=hx('0c1c30 183048 284a66 406886 6488a2 8caabe b2c8d6 d2e0e8 eaf2f6 fafdfe ffffff')
LEA=hx('04180c 0a2c14 14441e 20602a 32803a 4ca04e 70bc68 9cd48c c8e8b4 ecf8dc ffffff');RIC=hx('5a4c40 7c6a58 9e8a74 bca98e d4c4a8 e6dac0 f2ead6 faf6ea ffffff ffffff ffffff');BNE=hx('4a3a30 6e5a4a 947c66 b69e84 d2bca0 e6d6bc f4eada fcf8ee ffffff ffffff ffffff');TOM=hx('3a0408 640a10 921418 bc2420 dc3e2c f0603e fc8c60 ffb88c ffe0c0 fff6e8 ffffff')
def plate():
    s=S();r=np.random.default_rng(5);Q=rotm(52,0,0);s.at(Q)
    n=40;s.ell((0,0,-.55),(4.0,4.0,.42),1,0,0);s.ell((0,0,-.02),(3.25,3.25,.46),1,0,.12,1)
    for i in range(72):a=2*np.pi*i/72;b=2*np.pi*(i+1)/72;s.cone((3.86*np.cos(a),3.86*np.sin(a),-.36),(3.86*np.cos(b),3.86*np.sin(b),-.36),.10,.10,1,0,.10)
    def drum(c,rz,g,cut=False,L=1.):
        R0=Q@rotm(0,0,rz);T0=Q@np.array(c,float);s.at(R0,T0);s.ell((-.75,0,.0),(1.15,.86,.74),2,g,.4);s.ell((.05,.02,.0),(1.0,.62,.56),2,g,.5);s.cone((.6,0,0),(1.25,0,-.02),.36,.21,2,g,.3)
        s.cone((1.2,0,0),(2.0,0,.0),.135,.13,3,g,.05);s.ell((2.05,.10,.0),(.18,.17,.16),3,g,.08);s.ell((2.05,-.10,.0),(.18,.17,.16),3,g,.08)
        if cut:s.box((-1.05,-.55,.70),(.80,.95,.62),.12,4,g,.0,1,rot=(-28,14,18))
        return R0,T0
    s.at(Q);
    for i in range(420):
        a=r.uniform(0,6.28);q=1.35*np.sqrt(r.random());x,y=-1.15+q*np.cos(a),1.35+q*np.sin(a)*.8;h=-.10+.55*max(0,1-(q/1.4)**2)+r.uniform(-.04,.04);b=r.uniform(0,3.14);s.cone((x-.09*np.cos(b),y-.09*np.sin(b),h),(x+.09*np.cos(b),y+.09*np.sin(b),h+r.uniform(-.03,.05)),.052,.052,6,8,0)
    s.ell((-1.15,1.35,-.12),(1.30,1.05,.52),6,8,0)
    for i in range(9):
        a=.2+i*.33;x,y=1.75+.62*np.cos(a*2),1.35+.55*np.sin(a*2);s.ell((x,y,.05+.05*(i%3)),(.62,.34,.06),5,20+i,.0,0,(r.uniform(-28,28),r.uniform(-28,28),np.degrees(a*2)))
    for i,(x,y) in enumerate(((2.35,.55),(1.35,2.15),(2.45,1.45))):s.ell((x,y,.22),(.34,.34,.30),7,40+i)
    drum((.35,.10,.42),14,50);T=drum((-.35,-1.35,.50),-12,51,True)
    s.at(Q)
    o=s.render(300,340,0,-.05,36,8,.6);P=o['P'];m=o['m'].copy();q=(P-T[1])@T[0];cen=np.hypot((q[...,1]+.05)/.8,(q[...,2])/.7)
    B=np.array([-1.05,-.55,.70]);Rb=rotm(-28,14,18);b=np.abs((q-B)@Rb);inb=(b[...,0]<.83)&(b[...,1]<.98)&(b[...,2]<.65)&(m==2);n1=noise(340,300,1.2,4);n3=noise(340,300,.8,7)
    m[inb]=4;t=np.where(m==2,.10*(n1>.5)-.08*(n1<-.7)+.05*noise(340,300,5,2),0)+np.where(m==4,.07*np.sin(q[...,1]*16+q[...,0]*5+n1)+.05,0);o['m']=m
    im,M_=shade(o,{1:(PLT,.35,1.),2:(CH1,.55,1.),3:(BNE,.3,1.),4:(PNK,.35,1.02),5:(LEA,.3,1.),6:(RIC,.15,1.1),7:(TOM,.6,1.)},dz=.85,edge=.16,ol=(26,8,8),tint=t);P2=P@Q;rr=np.hypot(P2[...,0],P2[...,1]);k=(m==1)&(np.abs(rr-3.55)<.09);im[k]=(im[k]*np.array([.42,.62,.95])).astype(np.uint8)
    return pk(im,M_)
# ------------------------------------------------ hammer (Taylor type), held at the lower right
def hammer():
    s=S();s.cone((0,.0,0),(0,-6.2,0),.12,.12,1);s.box((0,.35,0),(1.0,.50,.36),.30,2,0,.08);s.cone((-1.0,.35,0),(1.0,.35,0),.36,.36,2,0,.1);s.cone((0,-3.6,0),(0,-6.4,0),.22,.26,2,0,.05);s.ell((0,-.15,0),(.24,.2,.24),1,0,.05)
    o=s.render(90,190,0,-2.9,24,4,.4);im,m=shade(o,{1:(PLT,.6,1.05),2:(hx('2a0408 4c0a10 74141a 9c2226 c23832 de5644 f07e62 fca888 ffd2ba fff0e4 ffffff'),.45,1.)},dz=.8,edge=.12);return pk(im,m)
def bag():
    s=S();s.box((0,1.2,0),(1.45,2.0,.42),.40,1,0,.1);s.ell((0,.9,0),(1.25,1.3,.62),1,0,.4);s.cone((0,3.1,0),(0,3.6,0),.18,.18,1,0,.1);s.cone((-.45,-.85,0),(-.45,-1.35,0),.16,.13,3,0,.05);s.cone((.45,-.85,0),(.45,-1.35,0),.16,.13,3,0,.05)
    o=s.render(150,240,0,.6,40,3,.5);P=o['P'];im,m=shade(o,{1:(PLT,.5,1.12),3:(CYS,.3,1.)},dz=.85,edge=.12,ol=(8,16,34),tint=.0);return pk(im,m,X=P[...,0],Y=P[...,1])
def dump(n,o):pickle.dump(o,open(AD+n+'.pkl','wb'));print(n,round(time.time()-t0),flush=True)
def sh(l,n,k=1.5,bg=(10,40,36)):show([rgba(q['im'],q['m']) for q in l],T_+n+'.png',k,bg)
if __name__=='__main__':
    A=sys.argv[1:]
    if 'plate' in A:p=plate();dump('plate',p);sh([p],'plate',3)
    if 'nerve' in A:
        p=nerve();dump('nerve',p);sh([dict(im=p['im'][:760],m=p['m'][:760]),dict(im=p['im'][740:],m=p['m'][740:])],'nerve',1.6)
    if 'germt' in A:p=germ(0);sh([p],'germ',3);print(time.time()-t0)
    if 'germ' in A:L=[germ(2*np.pi*i/10) for i in range(10)];dump('germ',L);sh(L[::3],'germ',1.6)
    if 'abs' in A:
        L={'s':[ybody(30*i,25*np.sin(i*1.7),9.5,34) for i in range(12)],'b':[ybody(30*i,25*np.sin(i*1.7),17,58) for i in range(12)],'h':[ybody(0,q,46,150) for q in(-20,-7,7,20)]};dump('abs',L);sh(L['s']+L['b'][:4]+L['h'][:2],'abs',2)
    if 'props' in A:L=dict(ham=hammer(),bag=bag());dump('props',L);sh(L.values(),'props',2)
