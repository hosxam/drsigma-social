"""T cells, insulin key, metformin tablet, cell door, blister strip, blood tube, antibodies, scale, peak-hand"""
import sys;sys.path.insert(0,'/home/claude/px/vid/wronglabel')
from r3 import *
import time;t0=time.time();A_=AD
_s=open('/home/claude/px/vid/burningtoes/bk_props.py').read()
exec('def sp('+_s.split('def sp(')[1].split('def tablet')[0]);exec('def disc('+_s.split('def disc(')[1].split('def bead')[0].replace('1.02 if pal is WHT else .74','GAIN'));GAIN=.95
MNT=hx('02241c 064034 0c6450 169072 2cb890 58d6ae 90eccc c4f8e4 f0fff8');ROY=hx('0c0a30 1a1656 2c2684 423cb0 625ed2 8a88e8 b4b4f6 dadcfe f8f8ff');WHT=hx('4a4658 6e6a7e 9290a2 b4b2c2 d0ced8 e4e2e8 f2f0f2 fcfaf8 ffffff');BRS=hx('3a1c06 6a3a0c 9c6018 c88a2a e6b048 f6d078 fde8b0 fff8e0');STL=hx('10162a 1e2844 34425f 52627e 76869e 9eacbe c4ced8 e4eaee fafcfc');WOD=hx('200a14 401222 681e30 942e3c bc4848 da6c5c ee9880 fac8ac fff0dc');AMB=hx('3a1404 6e2c08 a65012 d87c22 f4a63c fccc6a fee8a4 fffbe0');GLS=hx('0e2438 1c4058 38688a 6494b2 98bed0 c6dfe6 eaf6f6 ffffff');REDB=hx('200208 480612 780e1e a81a2a cc3438 e85c50 f89080 ffd0c0')
def tcell(k,sc=17,w=64):
    """a lymphocyte: round, short fine villi, one big nucleus filling most of it, a few receptors"""
    s=S();R0=rotm(0,k*40,k*20);s.ell((0,0,0),(1,1,1),1);n=170;i=np.arange(n)+.5;ph=np.arccos(1-2*i/n);th=np.pi*(1+5**.5)*i
    for a,b in zip(ph,th):u=R0@np.array([np.cos(b)*np.sin(a),np.sin(b)*np.sin(a),np.cos(a)]);s.cone(u*.95,u*1.13,.07,.045,1,0,.05)
    o=s.render(w,w,0,0,sc,8,.5);n=noise(w,w,1.6*sc/17,5);im,M_=shade(o,{1:(hx('141838 28306a 445098 6a7cc4 96a8e2 bcccf6 dce6fe f4f8ff'),.35,1.)},ol=(6,6,26),edge=.5,dz=.8,tint=.03*n)
    yy,xx=np.mgrid[0:w,0:w];d=np.hypot((xx-w/2-.10*sc)/(.80*sc),(yy-w/2-.06*sc)/(.76*sc))+.03*n;k_=d<1;v=.62-.24*((xx-w/2)*.5+(yy-w/2)*.8)/sc+.13*noise(w,w,2.2*sc/17,8)-.10*d;NP=hx('1a0c40 2e1666 48248e 6638b4 8a58d2 b084ea d8b8fa');q=NP[np.clip((v*7+np.tile(B8,(w//8+1,w//8+1))[:w,:w]*.8).astype(int),0,6)];im[k_]=q[k_];e=(d>=1)&(d<1.08);im[e]=(20,12,52)
    return dict(im=im,m=M_)
def key(rot,sc=9,w=34):
    s=S();s.at(rotm(18,24,rot))
    for i in range(14):a,b=2*np.pi*i/14,2*np.pi*(i+1)/14;s.cone((-.75+.52*np.cos(a),.52*np.sin(a),0),(-.75+.52*np.cos(b),.52*np.sin(b),0),.19,.19,1)
    s.cone((-.2,0,0),(1.35,0,0),.17,.17,1);s.box((.95,-.32,0),(.10,.22,.10),.04,1);s.box((1.28,-.26,0),(.10,.17,.10),.04,1);return sp(s,w,w,sc,{1:(MNT,.6,1.15)},ol=(0,20,22),edge=.14,tn=.0)
def door(o,w=150,h=190,sc=40):
    """a gate in the cell wall, two leaves, o 0..1 open. frame brass"""
    s=S()
    for x in(-1.35,1.35):s.box((x,0,0),(.20,1.75,.34),.08,2)
    s.box((0,1.72,0),(1.55,.20,.36),.08,2);s.box((0,-1.72,0),(1.55,.16,.36),.08,2);s.ell((0,2.02,.05),(.34,.26,.25),2,0,.12)
    for sd in(-1,1):
        a=sd*o*76;s.at(rotm(0,a,0),(sd*1.13,0,-.05));L=-sd
        s.box((L*.55,0,0),(.545,1.52,.10),.03,1)
        for y,hh in((.78,.50),(-.62,.68)):s.box((L*.55,y,.09),(.36,hh,.05),.05,1,1);s.box((L*.55,y,.13),(.26,hh-.10,.04),.04,1,2)
        s.ell((L*.94,.05,.18),(.085,.085,.085),2)
    return sp(s,w,h,sc,{1:(WOD,.25,.95),2:(BRS,.5,1.)},ol=(24,6,16),edge=.10,tn=.02)
def lock(on,w=64,h=84,sc=20):
    s=S();s.box((0,0,0),(1.0,1.5,.16),.28,1);s.ell((0,.25,.18),(.46,.46,.10),2,1);s.ell((0,.25,.26),(.17,.17,.06),3,2);s.box((0,-.10,.27),(.075,.26,.04),.02,3,2);s.ell((0,-1.0,.17),(.19,.19,.10),4 if on else 3,1)
    return sp(s,w,h,sc,{1:(BRS,.5,1.),2:(STL,.5,1.),3:(hx('04020a 0a0612 120c1e 1c142c'),.1,1.),4:(MNT,.8,1.35)},ol=(24,8,14),edge=.10,tn=.02)
def blister(n,w=230,h=320,sc=42):
    """2 x 5 pockets, first n already empty"""
    s=S();s.at(rotm(-24,14,-7));s.box((0,0,0),(1.95,3.3,.07),.05,1);c=[(x,2.45-y*1.22) for y in range(5) for x in(-.86,.86)]
    for i,(x,y) in enumerate(c):
        if i<n:s.ell((x,y,.06),(.60,.42,.05),3,2);[s.cone((x+.60*np.cos(a),y+.42*np.sin(a),.07),(x+.60*np.cos(a+.40),y+.42*np.sin(a+.40),.07),.05,.05,1,3) for a in np.arange(0,6.28,.39)]
        else:s.ell((x,y,.10),(.66,.48,.26),2,1);s.box((x,y,.30),(.44,.24,.09),.22,4,4)
    d=sp(s,w,h,sc,{1:(STL,.35,1.15),2:(GLS,.8,1.),3:(hx('0a0a1c 14142a 20203c 303054'),.0,1.),4:(WHT,.4,1.1)},ol=(14,14,34),edge=.10,tn=.02);Q=rotm(-24,14,-7);d['c']=[(w/2+(Q@np.array([x,y,.3]))[0]*sc,h/2-(Q@np.array([x,y,.3]))[1]*sc) for x,y in c];return d
def tube_(w=120,h=330,sc=40):
    s=S();s.at(rotm(6,0,0));s.cone((0,2.0,0),(0,-2.9,0),.72,.72,1);s.cone((0,1.0,0),(0,-2.92,0),.60,.60,2,1);s.cone((0,2.25,0),(0,3.3,0),.86,.80,3,2);s.cone((0,2.0,0),(0,2.3,0),.92,.90,3,2);s.box((0,-.75,.55),(.60,1.05,.20),.10,4,3)
    o=s.render(w,h,0,.1,sc,8,.5);n=noise(h,w,1.3,3);im,M=shade(o,{1:(GLS,.9,1.),2:(REDB,.6,1.),3:(hx('30200a 5e4212 92691c c4932a e8bc48 f8dc80 fef2c0 fffdf0'),.45,1.),4:(WHT,.2,1.15)},dz=.75,edge=.10,ol=(12,10,30),tint=.015*n);P=o['P'];k=(o['m']==1)&(P[...,1]<1.05);im[k]=(REDB[np.clip((4.2+1.6*o['N'][...,0]*-1+(np.tile(B8,(h//8+1,w//8+1))[:h,:w])).astype(int),0,7)])[k];k2=(o['m']==1)&(np.abs(P[...,0]+.42)<.07);im[k2]=np.clip(im[k2]*.4+150,0,255);k3=(o['m']==1)&(np.abs(P[...,1]-1.05)<.05);im[k3]=(255,190,170)
    return dict(im=im,m=M)
def ab(rot,sc=11,w=52):
    s=S();s.at(rotm(0,20,rot));p=lambda a,b,m:(s.cone(a,b,.24,.22,m,0,.05))
    s.chain([(-.12,-1.5,0),(-.12,0,0)],[.2,.2],1,0,.05);s.chain([(.12,-1.5,0),(.12,0,0)],[.2,.2],1,0,.05)
    for sd in(-1,1):s.chain([(sd*.10,0,0),(sd*1.0,1.05,0)],[.22,.24],1,0,.06);s.chain([(sd*.55,.18,0),(sd*1.32,.85,0)],[.19,.20],2,0,.05)
    return sp(s,w,w,sc,{1:(AMB,.4,1.),2:(MNT,.4,1.)},ol=(26,10,10),edge=.12,tn=.02)
def scale(w=250,h=150,sc=46):
    s=S();s.at(rotm(34,0,0));s.box((0,0,0),(2.35,.24,1.75),.22,1);s.box((0,.24,.45),(2.05,.05,1.05),.10,2,1);s.cone((0,.18,-1.0),(0,.36,-1.02),.70,.66,3,1);s.cone((0,.36,-1.02),(0,.40,-1.03),.56,.56,4,2);d=sp(s,w,h,sc,{1:(ROY,.35,1.1),2:(STL,.2,.72),3:(BRS,.5,1.),4:(WHT,.1,1.2)},ol=(10,8,28),edge=.12,tn=.02);q=rotm(34,0,0)@np.array([0,.42,-1.03]);d['dial']=(w/2+q[0]*sc,h/2-q[1]*sc);d['r']=.52*sc;return d
def tab(w,sc,rx_,ry_,rz_):return disc(w,w,sc,rx_,ry_,rz_,WHT,gl=.3)
def flask():pass
if __name__=='__main__':
    A=sys.argv[1:];o=dict(t=[tcell(k) for k in range(4)],T=[tcell(k,38,124) for k in range(3)],key=[key(r) for r in range(0,360,30)],KEY=[key(r,20,72) for r in(0,-90,90)],door=[door(x) for x in np.linspace(0,1,9)],lock=[lock(i) for i in(0,1)],bl=[blister(n) for n in range(0,11)],tube=tube_(),ab=[ab(r) for r in range(0,360,45)],scale=scale());print(time.time()-t0)
    o['tab']=[tab(70,26,-40+20*np.sin(i*.8),14*np.cos(i*.8),i*45) for i in range(8)];o['TAB']=[tab(150,58,-34+16*np.sin(i*1.05),16*np.cos(i*1.05),i*60) for i in range(6)];o['stab']=[tab(26,9.5,-30,0,i*45) for i in range(4)];pickle.dump(o,open(A_+'props.pkl','wb'));print(time.time()-t0)
    f=lambda d:rgba(d['im'],d['m']);show([f(q) for q in(o['T'][0],o['t'][1],o['key'][0],o['KEY'][0],o['KEY'][1],o['door'][0],o['door'][3],o['door'][8],o['lock'][0],o['lock'][1],o['bl'][3],o['bl'][10],o['tube'],o['ab'][0],o['scale'],o['tab'][0],o['TAB'][1],o['stab'][0])],D+'t/props.png',2,(70,90,100),cols=6)
