"""sculpted props: the little fist round a finger, the heel, the worker and the empty stool, tray, tag"""
import sys;sys.path.insert(0,'/home/claude/px/vid/saltboy')
from r3 import *
SKB=hx('42141c 6e2a2a 984438 ba6450 d48468 e8a284 f4bc9c fcd2b6 ffe4ce fff2e4 ffffff')
SKM=hx('2e140e 52261a 7a4028 a05c3a c07a4e d69868 e6b486 f2cca2 fae0c0 fef0de ffffff')
GRN_=hx('06281c 0c4630 146a48 1f8e60 38b07c 66cc9c 9ee4c0 d8f8e4 ffffff')
CRM=hx('6a4a1c a07a34 d0a856 ecd08a fae8b8 fffae4')
STEEL=hx('182030 2e3a4e 4c5c72 6e8096 94a4b6 b6c4d0 d4dee6 ecf2f6 ffffff')
BRASS=hx('2a1402 502c06 7c4a0c a86c14 cc9024 e6b240 f6ce66 fce294 fef0c0 fffae4')
BLUW=hx('081430 10244e 1c3a72 2c5498 4474ba 6a98d4 98bce8 c8def6 ffffff')
YELH=hx('4a2a02 86500a c07e14 eaae28 fccc50 fee48c fff6cc ffffff')
VIO=hx('1c0c34 321a56 4c2c7a 6a44a0 8a64c0 ac8ad8 ccb2ea e8daf8 ffffff')
WOOD=hx('241008 402010 623818 865426 a87440 c89a64 e4c090 f8e0b8')
def fin(s,w,h,cx,cy,sc,mats,bumpf=None,aol=.55,edge=.10,ol=(20,3,10),post=None):
    o=s.render(w,h,cx,cy,sc,7,aol);b=bumpf(o) if bumpf else None;im,m=shade(o,mats,ol=ol,dz=.8,edge=edge,bump=b);return (post(im,m,o) if post else im),m,o
def fold(o,mid,f=9,a=.02):
    P=o['P'];h,w=o['m'].shape;return np.where(o['m']==mid,a*np.sin(P[...,0]*f+P[...,1]*f*.6+1.5*np.sin(P[...,1]*3))+.008*noise(h,w,3,4),0)
def grip(q,w=300,h=520,sc=74):
    """q 0 holding tight .. 1 open and slipping down"""
    s=S();e=q*q*(3-2*q)
    # his hand: forearm from the upper left, falling away as it lets go
    s.at(rotm(0,0,-14-26*e),(-.30-.85*e,.18-1.35*e,.02+.25*e));B=2
    s.chain([(-.9,6.4,-.6),(-.25,2.9,-.3),(-.12,1.75,-.12),(-.02,1.05,.02)],[.80,.60,.50,.36],4,10,.10);s.chain([(-.09,1.42,-.05),(-.05,1.22,-.02)],[.52,.50],5,11,.05)
    s.ell((.05,.55,.12),(.52,.52,.36),2,2,.12)
    for i in range(4):
        x=-.36+.25*i;l=[.80,.92,.88,.70][i];z=.44;a=lerp(1.,.18,e)
        k=(x+.05,.18,z+.02);m_=(x+.05+.02*i,.18-.42*l,z+.12*a+.02);t=(x+.05+.02*i,lerp(.18-.52*l,.18-.98*l,e),lerp(z-.10,z-.02,e)+(.0))
        s.cone((x+.04,.52,.26),k,.17,.155,2,3+i,.06);s.cone(k,m_,.155,.140,2,3+i,.04);s.cone(m_,t,.140,.118,2,3+i,.04)
    s.cone((.50,.62,.20),(.70,.22,.38),.17,.145,2,8,.06);s.cone((.70,.22,.38),lerp(np.array((.52,-.10,.62)),np.array((.88,-.18,.42)),e),.145,.115,2,8,.03)
    def post(im,m,o):
        P=o['P'];k=(o['m']==2)&(noise(h,w,3,2)>.7);im=im.astype(float);im[k]=im[k]*.85+np.array([236,110,96])*.15;return im.astype(np.uint8)
    im,m,o=fin(s,w,h,.0,.35,sc,{1:(SKM,.08,1.0),2:(SKB,.10,1.12),3:(hx('6a3428 a86858 d89a86 f0c0aa fcdcca fff2e8'),.25,1.05),4:(GRN_,.03,1.0),5:(CRM,.04,1.0)},lambda o:fold(o,4,10,.018),post=post);return im,m
lerp=lambda a,b,k:np.asarray(a)*(1-k)+np.asarray(b)*k
def foot(w=300,h=520,sc=88):
    """sole towards us, heel down, toes up; cuff of the sleepsuit pushed back"""
    s=S();s.at(rotm(-8,10,-6),(0,.45,0))
    s.ell((0,-.98,.12),(.60,.56,.55),1,0,.0);s.ell((.05,-.15,.02),(.54,.95,.42),1,0,.25);s.ell((-.02,.72,.12),(.68,.50,.42),1,0,.3)
    for i,(x,y,r) in enumerate(((-.52,1.36,.25),(-.17,1.44,.175),(.11,1.38,.16),(.34,1.27,.145),(.54,1.12,.13))):s.ell((x,y,.22),(r,r*1.18,r),1,1+i,.05);s.cone((x*.9,y-.30,.10),(x,y,.18),r*.85,r*.85,1,0,.10)
    s.chain([(.0,-1.0,-.35),(.1,-1.25,-1.3),(.15,-1.4,-2.2)],[.56,.62,.70],1,0,.2)
    s.chain([(.06,-1.12,-.95),(.12,-1.32,-1.7),(.2,-1.5,-3.)],[.86,.96,1.10],4,10,.1);s.chain([(.05,-1.10,-.86),(.06,-1.13,-1.0)],[.88,.90],5,11,.02)
    def post(im,m,o):
        P=(o['P']-np.array([0,.45,0]))@rotm(-8,10,-6);x,y=P[...,0],P[...,1];im=im.astype(float);bm=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
        for c,r in(((0,-1.0),(.42,.36)),((-.1,.72),(.5,.3))):k=(o['m']==1)&(np.exp(-(((x-c[0])/r[0])**2+((y-c[1])/r[1])**2))*.55>bm);im[k]=im[k]*.74+np.array([238,104,92])*.26
        for f in(lambda x:.28+.22*np.sin(x*2.6+.4),lambda x:-.12+.18*np.sin(x*2.2+1.)):k=(o['m']==1)&(np.abs(y-f(x))<.014)&(np.abs(x)<.42);im[k]=im[k]*.70
        return im.astype(np.uint8)
    im,m,o=fin(s,w,h,0,0,sc,{1:(SKB,.10,1.10),4:(GRN_,.03,.95),5:(CRM,.04,1.0)},lambda o:fold(o,4,8,.02),post=post)
    p=rotm(-8,10,-6)@np.array([-.40,-1.22,.42])+np.array([0,.45,0]);return im,m,(p[0]*sc+w/2,h/2-p[1]*sc)
def stool(s,x=0,y=0):
    s.at(I3,(x,y,0));s.ell((0,-.02,0),(.54,.13,.46),6,20,0);s.ell((0,.10,0),(.60,.15,.52),7,21,0)
    for a in(.5,2.1,3.7,5.3):s.cone((.34*math.cos(a),0,.34*math.sin(a)),(.52*math.cos(a),-1.35,.52*math.sin(a)),.06,.055,6,22,0)
    s.cone((-.42,-.8,.25),(.42,-.8,.25),.04,.04,6,22,0)
def worker(ph,w=150,h=190,sc=40):
    """seen from behind, sitting at the belt, blue overall, yellow helmet, gloves; ph 0..1 work cycle"""
    s=S();a=math.sin(ph*2*math.pi);stool(s,0,-1.0);s.at(rotm(0,14,0),(0,-.85,0))
    s.ell((0,.22,.05),(.66,.42,.52),1,0,0);s.ell((0,.95,.08),(.58,.78,.42),1,0,.3);s.ell((0,1.55,.02),(.74,.34,.40),1,0,.3)
    for g in(-1,1):
        s.chain([(g*.32,.12,-.2),(g*.45,.05,-.95),(g*.42,-1.05,-1.0)],[.34,.28,.22],1,1,.1);s.ell((g*.42,-1.22,-1.15),(.20,.14,.34),3,2,0)
        r=(a if g>0 else -a);el=(g*1.02,1.12+.10*r,-.30);hn=(g*.62,1.55+.42*r,-1.0+.15*r);s.chain([(g*.66,1.62,0),el],[.27,.22],1,3+g,.08);s.chain([el,hn],[.22,.17],1,3+g,.05);s.ell((hn[0]+g*.02,hn[1]+.10,hn[2]-.06),(.20,.22,.20),4,6+g,.0)
        s.box((g*.27,1.22,.44),(.08,.44,.05),.03,5,9,0)
    s.cone((0,1.75,0),(0,2.05,0),.22,.22,2,10,.05);s.ell((0,2.28,-.02),(.40,.46,.42),2,10,.05);s.ell((0,2.48,-.02),(.50,.40,.52),4,11,0);s.ell((0,2.40,-.02),(.62,.09,.62),4,12,0);s.cone((0,2.80,.25),(0,2.86,-.3),.07,.07,4,13,.05)
    im,m,o=fin(s,w,h,0,-.10,sc,{1:(BLUW,.05,1.05),2:(SKM,.06,1.),3:(hx('0c0a14 1c1a2a 34324a 54526e 7c7a98'),.1,1.),4:(YELH,.25,1.05),5:(hx('8a3a10 c86018 f08a30 fcb868 fee0b0'),.05,1.05),6:(STEEL,.2,1.0),7:(hx('4a0c16 7c1a24 b03034 d85048 f08070 fcc0a8'),.1,1.05)},lambda o:fold(o,1,7,.03),edge=.14);return im,m
def empty(w=150,h=190,sc=40):
    s=S();stool(s,0,-1.0);s.at(I3,(0,0,0));im,m,o=fin(s,w,h,0,-.10,sc,{6:(STEEL,.2,1.05),7:(hx('4a0c16 7c1a24 b03034 d85048 f08070 fcc0a8'),.1,1.05)},edge=.14);return im,m
def helmet(w=70,h=60,sc=40):
    s=S();s.ell((0,0,0),(.52,.42,.52),4,11,0);s.box((0,-.6,0),(1,.6,1),.01,4,11,0,1);s.ell((0,-.02,0),(.64,.09,.62),4,12,0);s.cone((0,.36,.25),(0,.40,-.3),.07,.07,4,13,.05);im,m,o=fin(s,w,h,0,.1,sc,{4:(YELH,.25,1.05)});return im,m
def tray(w=300,h=520):
    """newborn scale from above: brass rim, cream padding, dial at the foot end"""
    s=S();s.box((0,.0,-.55),(1.62,2.42,.16),.34,1,0,0);s.box((0,.0,-.28),(1.42,2.22,.40),.30,1,0,0,1);s.box((0,.0,-.58),(1.46,2.26,.10),.25,2,1,0)
    s.ell((0,-2.60,-.45),(.52,.52,.30),3,3,0);s.ell((0,-2.60,-.25),(.42,.42,.16),4,4,0)
    im,m,o=fin(s,w,h,0,-.12,84,{1:(BRASS,.3,1.02),2:(hx('5a4e74 84769e ac9ec4 cabfdc e2daee f4f0fa ffffff'),.02,1.0),3:(BRASS,.35,1.05),4:(hx('b8b0a0 d8d2c4 f0ece0 fcfaf2 ffffff'),.05,1.05)},lambda o:np.where(o['m']==2,.022*np.sin(o['P'][...,0]*30)*np.sin(o['P'][...,1]*30),0),edge=.10);return im,m
def flag(w=70,h=110,sc=30):
    s=S();s.cone((-.8,-1.7,0),(-.8,1.5,0),.06,.06,1,0,0);s.ell((-.8,1.58,0),(.11,.11,.11),1,0,0)
    for i in range(12):
        x=-.74+i*.125;z=.16*math.sin(i*.75);s.box((x,.98,z),(.085,.46-.0*i,.05),.04,2,1,.05,rot=(0,-24*math.cos(i*.75),0))
    im,m,o=fin(s,w,h,0,0,sc,{1:(BRASS,.3,1.),2:(hx('4a0616 860e26 c0203a e84450 f87c74 fec0b0'),.08,1.05)});return im,m
if __name__=='__main__':
    o=dict(grip=[grip(i/6) for i in range(7)],foot=foot(),worker=[worker(i/8) for i in range(8)],stool=empty(),helmet=helmet(),tray=tray(),flag=flag())
    pickle.dump(o,open(AD+'sdf.pkl','wb'));L=[o['grip'][0],o['grip'][3],o['grip'][6],o['tray']];show([rgba(q[0],q[1]) for q in L],D+'t/sdf.png',1,bg=(200,150,170));show([rgba(q[0],q[1]) for q in (o['worker'][0],o['worker'][2],o['stool'],o['helmet'],o['flag'])],D+'t/sdf2.png',2,bg=(200,150,170))
