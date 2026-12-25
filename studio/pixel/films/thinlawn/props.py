"""small things: the coil (no brand), matchstick, rake, straw hat, tablets, blood tube, red cells"""
import sys;sys.path.insert(0,'/home/claude/px/vid/thinlawn')
from r3 import *
A='/home/claude/px/vid/thinlawn/a/';TT='/home/claude/px/vid/thinlawn/t/'
WHT=hx('3a4468 5a6488 7e88a6 a2aac2 c2c8d8 dadee8 ecEff4 f8fafc ffffff');SLV=hx('54402a 7e643c a88a54 ccae74 e6cc98 f6e4bc fff6e0 ffffff');STR=hx('4a74a0 5a88b4 78a2c6 aacbe0 daecf6 ffffff')
WOO=hx('4a2814 744424 9c6638 c08a54 dcae78 f0cea0 fbe6c6 fff6e6');RDH=hx('3a0610 6a0c18 9a1820 c82c2a ea5040 fc8464 ffbc9c ffe6d4');IRN=hx('10202a 1e3844 305462 4a7480 6c98a0 98bcc0 c8dedc f2faf8');HND=hx('2c1408 4e260e 763e18 a05a26 c67e3c e2a45c f4ca8a fde8c0');HAT=hx('5a3608 86560e b27c1c d8a234 f0c45a fcde8a fff0ba fffbe4');BND=hx('06281a 0c4a2c 167044 289a5c 56c080 9ce0b0');TAB=hx('4a5474 707c9c 98a4be bcc6d8 d8dfe9 ecf0f5 fafcfe ffffff');GLS=hx('1a3448 2c5068 4a7690 74a0b6 a4c8d6 d0e6ee f2fbfd ffffff');CAP=hx('28103e 441c66 6a3094 9450bc bc80da dcb2f0 f6e2fd ffffff');BLD=hx('2a0410 520818 801022 aa1c2c cc3438 e85c50 f89880')
def coil(sc,rot=(8,-14,0),arm=0.,w=230,h=230,cy=0.,strings=1.5,th=1.):
    """T, 32 x 32 mm in units of 1 cm; arm 0 open .. 1 folded down"""
    s=S();s.at(rotm(*rot));a=math.radians(82*arm);t=.095*th
    s.cone((0,1.55,0),(0,-1.45,0),t,t*.9,1);s.ell((0,1.58,0),(t*1.7,t*1.3,t*1.5),1,0,.08)
    for g in(-1,1):
        P=[(0,1.58,0)]+[(g*(.18+1.35*u*math.cos(a*min(1,u*2.2))),1.58+.10*u*u*(1-arm)-1.45*u*math.sin(a),0) for u in(.12,.3,.55,.8,1.)];s.chain(P,[t]*4+[t*1.05,t*1.25],1,1 if arm<.5 else 0,.04)
    s.cone((0,.95,0),(0,-.95,0),.215*th,.215*th,2,2);s.ell((0,.95,0),(.215*th,.05,.215*th),2,2,.03);s.ell((0,-.95,0),(.215*th,.05,.215*th),2,2,.03)
    s.ell((0,-1.50,0),(t*1.4,t*1.6,t*1.4),1,0,.05)
    if strings:
        for g in(-1,1):s.chain([(g*.04,-1.55,0),(g*.10,-1.55-strings*.4,.02),(g*.05+.02,-1.55-strings*.75,.02),(g*.16,-1.55-strings,.02)],[.034*max(1,th)]*4,3)
    o=s.render(w,h,0,cy,sc,4,.4);return rgba(*shade(o,{1:(WHT,.5,1.1),2:(SLV,.35,1.05),3:(STR,.2,1.3)},dz=.6,edge=.10,ol=(24,16,40)))
def match(sc,w=260,h=60):
    s=S();s.at(rotm(18,6,0));s.box((-.2,0,0),(2.05,.105,.105),.02,1);s.ell((2.02,0,0),(.32,.185,.185),2,0,.06);s.ell((1.75,0,0),(.25,.14,.14),2,0,.08)
    o=s.render(w,h,0,0,sc,3,.4);n=noise(h,w,2,4);yy,xx=np.mgrid[0:h,0:w];return rgba(*shade(o,{1:(WOO,.1,1.1),2:(RDH,.35,1.05)},dz=.7,edge=.1,bump=.006*n,tint=.05*np.sin(yy*1.3+.03*xx+n)*(o['m']==1)))
def rake(sc=34,w=230,h=300):
    s=S();s.at(rotm(-16,-24,16),(.2,-1.9,0));s.cone((0,.2,0),(0,8,0),.13,.13,1);s.cone((0,-.1,0),(0,.6,0),.19,.16,2)
    s.box((0,0,0),(1.95,.12,.11),.05,2,0,.05)
    for i in range(9):x=-1.8+i*.45;s.chain([(x,0,0),(x,-.35,.16),(x,-.85,.10),(x,-1.1,-.08)],[.085,.08,.07,.05],2,0,.03)
    o=s.render(w,h,0,0,sc,6,.5);n=noise(h,w,2,4);return rgba(*shade(o,{1:(HND,.25,1.05),2:(IRN,.6,1.1)},dz=.7,edge=.2,tint=.04*n))
def hat(sc,w=90,h=60):
    s=S();s.at(rotm(18,0,-6));s.ell((0,0,0),(1.5,.13,1.4),1);s.ell((0,.38,0),(.78,.60,.74),1,0,.12)
    o=s.render(w,h,0,.2,sc,4,.4);Py=(o['P']@rotm(18,0,-6))[...,1];k=(o['m']==1)&(Py>.16)&(Py<.40)&(np.hypot((o['P']@rotm(18,0,-6))[...,0],(o['P']@rotm(18,0,-6))[...,2])<.86);o['m'][k]=2;yy,xx=np.mgrid[0:h,0:w];return rgba(*shade(o,{1:(HAT,.1,1.1),2:(BND,.2,1.1)},dz=.7,edge=.15,tint=.07*np.sin(xx*1.6)*np.sin(yy*1.6)*(o['m']==1)))
def tablet(sc,rx=62,rz=0,w=70,h=70,sq=1.):
    s=S();s.at(rotm(rx,0,rz));s.cone((0,-.02,0),(0,.02,0),.62,.62,1,0,0) if 0 else s.ell((0,0,0),(1.,.36,1.),1);s.box((0,.42,0),(.72,.09,.045),.02,1,0,.03,1)
    o=s.render(w,h,0,0,sc,3,.4);return rgba(*shade(o,{1:(TAB,.35,1.1)},dz=.6,edge=.2,ol=(30,30,60)))
FOI=hx('20304a 384e6c 587090 8096b0 a8bacc cedae4 eaf1f6 ffffff');BLU=hx('0c2a4a 164674 2468a2 408ec8 74b4e2 b2d8f4 e8f6fe')
def blister(sc=40,w=230,h=170,gone=()):
    s=S();s.at(rotm(-34,14,-10));s.box((0,0,-.12),(2.5,1.62,.05),.12,1)
    for i in range(4):
        for j in range(2):
            x,y=-1.74+i*1.16,-.74+j*1.48;s.ell((x,y,-.05),(.52,.52,.30),2 if (i,j) not in gone else 3)
    o=s.render(w,h,0,0,sc,4,.4);n=noise(h,w,2,6);yy,xx=np.mgrid[0:h,0:w];return rgba(*shade(o,{1:(FOI,.4,1.08),2:(TAB,.8,1.05),3:(BLU,.8,.8)},dz=.7,edge=.12,tint=.05*np.sin((xx+yy)*.9)*(o['m']==1)+.02*n,ol=(18,22,48)))
def tube(fill=.62,sc=46,w=130,h=330):
    s=S();s.at(rotm(6,-10,0));s.cone((0,2.4,0),(0,-2.75,0),.70,.70,1);s.cone((0,2.2,0),(0,3.2,0),.86,.84,2);s.ell((0,3.2,0),(.80,.12,.80),2,0,.05);s.box((0,.35,.55),(.50,.72,.20),.05,4,0,.02)
    o=s.render(w,h,0,.15,sc,4,.4);P=o['P'];y=P[...,1];m=o['m'];lv=lp(-2.9,2.2,fill);m2=m.copy();m2[(m==1)&(y<lv)]=3;o['m']=m2;yy,xx=np.mgrid[0:h,0:w];ln=(m==4)&(((yy//7)%3)==1)&(xx%31>4)
    im,M=shade(o,{1:(GLS,.7,1.1),2:(CAP,.5,1.05),3:(BLD,.7,1.0),4:(TAB,.1,1.05)},dz=.6,edge=.15,tint=-.35*ln);return rgba(im,M)
def rbc3(pal,r=1.,n=8,z=46,sc=19):
    o=[]
    for i in range(n):
        s=S();s.at(rotm(20+i*360/n*.5,i*360/n*.5,12));s.ell((0,0,0),(1.,.34,1.),1);s.ell((0,.42,0),(.52,.24,.52),1,0,.12,1);s.ell((0,-.42,0),(.52,.24,.52),1,0,.12,1);q=s.render(z,z,0,0,sc,3,.4);o.append(rgba(*shade(q,{1:(pal,.35,1.08)},dz=.6,edge=.2,ol=(40,4,20))))
    return o
lp=lambda a,b,k:a+(b-a)*k
if __name__=='__main__':
    O=dict(big=coil(50,(10,-16,-8),0,230,300,-1.0,2.2),mid=[coil(30,(6,-10,0),k,130,190,-.7,2.6,1.25) for k in(1.,.8,.6,.4,.2,0.)],gard=coil(46,(6,-12,3),0,170,190,-.1,0,1.25),match=match(54,270,64),rake=rake(),hat=hat(22),tab=tablet(26),tabs=[tablet(11,62,a,30,30) for a in(0,40,80,120)],bl=blister(),bl2=blister(gone=((2,1),)),tube=[tube(f) for f in np.linspace(.0,.62,6)],
      rc=rbc3(hx('3a0412 6c0a1c a01626 cc2c32 ea5448 fc8c74 ffc8b0')),pc=rbc3(hx('50283a 7c4454 a46670 c48a8c dcaeaa f0d0c8 fdece4')))
    pickle.dump(O,open(A+'props.pkl','wb'));show([O['big'],O['mid'][0],O['mid'][2],O['mid'][5],O['gard'],O['match']],TT+'p1.png',1.6);show([O['rake'],O['hat'],O['tab'],O['tabs'][1],O['bl'],O['tube'][5],O['rc'][0],O['rc'][3],O['pc'][2]],TT+'p2.png',1.6)
