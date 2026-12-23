"""the wheel (whole / one tooth gone), its driver, bottle, tubes, bags, desk phone, crystals"""
import sys;sys.path.insert(0,'/home/claude/px/vid/brokenwheel')
from r3 import *
BRASS=hx('240e04 4c2208 7c420e aa6a18 d09430 eaba54 f8da86 fef0ba fffbe6')
TEAL=hx('02181c 063238 0c5056 147478 2a9a98 5cc2b8 9ce2d4 dcf8f0')
STEEL=hx('10141e 262e40 465268 6c7c94 98a8bc c0ccda e0e8f0 ffffff')
BRK=hx('2a0408 5c0a12 941a20 c83c30 ec6e48 fcae80 ffe4c4')
GLASS=hx('4a6478 7090a4 94b4c4 b4d0da d0e6ea e8f6f6 ffffff');MILK=hx('b0a090 d0c4b4 e8e0d2 f6f0e6 fdfaf4 ffffff')
AMB=hx('5a2406 8a3e0c ba6418 de9034 f4ba66 fcdca4 fff6e0');RING=hx('0c2a5a 164a94 2a74cc 5ca2ec 9cccfc dceeff')
REDC=hx('3a0610 6c0c1c a41c2c d03c40 f0706a fcb4a8 fff0ea');VIOC=hx('1c0838 38146a 5c28a0 8848d0 b478ee dab4fc f6e8ff');YELC=hx('5a3a04 946408 cc9418 f0c03c fce080 fff6cc')
BLO=hx('3a0410 700a1c a01628 c42c38 e05850 f89080');PH=hx('0a1a2e 142e4c 20466e 326294 5084b4 84acd0 bcd4e8 f0f8ff');KEYP=hx('6a7484 949eae bcc4d0 dce2ea f4f6fa ffffff')
FLU=hx('5c90b0 80b4cc a4d0de c4e4ec e0f4f6 ffffff')
def fin(s,w,h,cx,cy,sc,mats,aol=.5,edge=.10,ol=(20,3,10),bump=None,post=None):
    o=s.render(w,h,cx,cy,sc,7,aol);im,m=shade(o,mats,ol=ol,dz=.8,edge=edge,bump=bump(o) if bump else None)
    if post:im=post(im,m,o)
    return im,m,o
def wheel(a,broken=False,w=300,h=300,sc=100,teeth=12):
    s=S();R=rotm(-14,16,0)@rotm(0,0,-a);s.at(R)
    for i in range(36):
        p,q=[(j/36)*2*math.pi for j in(i,i+1)];f=lambda t,r,z=0:(r*math.cos(t),r*math.sin(t),z);s.cone(f(p,1.0),f(q,1.0),.145,.145,1,0,0);s.cone(f(p,.99,.15),f(q,.99,.15),.055,.055,2,1,0)
    for i in range(teeth):
        t=i*2*math.pi/teeth+math.pi/teeth
        if broken and i==0:
            s.cone((1.05*math.cos(t),1.05*math.sin(t),0),(1.17*math.cos(t),1.17*math.sin(t),.05),.16,.10,4,30,0);s.cone((1.05*math.cos(t+.05),1.05*math.sin(t+.05),0),(1.17*math.cos(t+.04),1.17*math.sin(t+.04),-.02),.09,.03,4,31,0);continue
        s.box((1.21*math.cos(t),1.21*math.sin(t),0),(.14,.150,.13),.03,1,2+i,.03,rot=(0,0,math.degrees(t)))
    for i in range(6):
        t=i*math.pi/3;s.cone((.18*math.cos(t),.18*math.sin(t),0),(.96*math.cos(t),.96*math.sin(t),0),.085,.062,1,20+i,.05);s.ell((.60*math.cos(t),.60*math.sin(t),.05),(.10,.10,.07),2,26,0)
    s.cone((0,0,-.12),(0,0,.12),.24,.24,1,40,.0);s.ell((0,0,.20),(.16,.16,.12),2,41,0)
    im,m,o=fin(s,w,h,0,0,sc,{1:(BRASS,.32,1.02),2:(TEAL,.35,1.05),4:(BRK,.2,1.1)},edge=.09,bump=lambda o:.006*noise(h,w,2,3));return im,m
def pinion(a,w=110,h=110,sc=100):
    s=S();s.at(rotm(-14,16,0)@rotm(0,0,a));n=6
    s.cone((0,0,-.09),(0,0,.09),.27,.27,1,0,0)
    for i in range(n):t=i*2*math.pi/n;s.box((.34*math.cos(t),.34*math.sin(t),0),(.12,.085,.12),.03,1,1+i,.03,rot=(0,0,math.degrees(t)))
    s.ell((0,0,.18),(.11,.11,.08),2,9,0);s.ell((.17,0,.18),(.035,.035,.03),2,10,0)
    return fin(s,w,h,0,0,sc,{1:(STEEL,.35,1.02),2:(REDC,.3,1.05)},edge=.09)[:2]
def bottle(lev=.72,w=150,h=330,sc=62,lay=0.):
    s=S();s.at(rotm(6,-14,0));s.cone((0,-1.55,0),(0,.55,0),.82,.82,1,0,0);s.ell((0,-1.62,0),(.83,.78,.83),1,0,.12);s.cone((0,.55,0),(0,1.05,0),.80,.60,1,0,.1)
    s.cone((0,1.10,0),(0,1.42,0),.68,.68,2,1,.0)
    for i in range(16):t=i*math.pi/8;s.cone((.68*math.cos(t),1.08,.68*math.sin(t)),(.68*math.cos(t),1.44,.68*math.sin(t)),.05,.05,2,1,.02)
    s.ell((0,1.52,0),(.52,.22,.52),3,2,0);s.cone((0,1.6,0),(0,2.16,0),.27,.17,3,2,.18);s.ell((0,2.34,0),(.21,.22,.21),3,2,.06)
    def post(im,m,o):
        P=(o['P'])@rotm(6,-14,0);y,x=P[...,1],P[...,0];g=o['m']==1;top=-2.35+3.1*lev+.03*np.sin(x*9);v=(im@np.array([.3,.5,.2]))/255.;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];k=g&(y<top)&(np.abs(x)<.74);im=im.copy();im[k]=MILK[np.clip(((v*.86+.12)*6+b*.7).astype(int),0,5)][k].astype(np.uint8)
        e=g&(np.abs(y-top)<.022)&(np.abs(x)<.74);im[e]=(150,136,124)
        for i in range(7):q=g&(np.abs(y-(-1.7+.33*i))<.016)&(x>.02)&(x<(.42 if i%2 else .26))&(o['P'][...,2]>.2);im[q]=(60,100,150)
        q=g&(np.abs(x+.52)<.045)&(y>-1.6)&(y<.5);im[q]=(255,255,255);return im
    return fin(s,w,h,0,.08,sc,{1:(GLASS,.4,1.05),2:(RING,.25,1.02),3:(AMB,.35,1.05)},post=post)[:2]
def tube(cap,w=84,h=300,sc=62):
    """returns glass sprite plus the inside mask, for a live level"""
    s=S();s.at(rotm(4,-10,0));s.cone((0,-1.75,0),(0,1.45,0),.44,.44,1,0,0);s.cone((0,1.50,0),(0,2.10,0),.53,.52,2,1,0)
    for i in range(14):t=i*math.pi/7;s.cone((.53*math.cos(t),1.52,.53*math.sin(t)),(.53*math.cos(t),2.06,.53*math.sin(t)),.045,.045,2,1,.02)
    im,m,o=fin(s,w,h,0,.30,sc,{1:(GLASS,.45,1.05),2:(cap,.3,1.02)});P=o['P']@rotm(4,-10,0);ins=(o['m']==1)&(np.abs(P[...,0])<.36)&(P[...,1]>-2.08);return dict(im=im,m=m,ins=ins,y=P[...,1].astype('f4'),x=P[...,0].astype('f4'))
def bag(w=170,h=270,sc=56,pal=FLU,port=RING):
    s=S();s.at(rotm(4,-8,0));s.box((0,.25,0),(1.22,1.62,.26),.22,1,0,0);s.ell((0,.05,.12),(1.05,1.40,.30),1,0,.2);s.box((0,1.92,0),(.55,.12,.08),.05,1,1,.05);s.ell((0,2.0,0),(.16,.08,.3),1,1,0,1)
    s.cone((0,-1.35,0),(0,-1.75,0),.15,.13,2,2,.03);s.cone((0,-1.75,0),(0,-1.98,0),.10,.10,2,2,0);s.cone((-.62,-1.3,0),(-.62,-1.62,0),.12,.10,3,3,.03)
    def post(im,m,o):
        P=o['P'];q=(o['m']==1)&(np.abs(P[...,0]+.92)<.05)&(P[...,1]>-.9)&(P[...,1]<1.5);im=im.copy();im[q]=(255,255,255);return im
    return fin(s,w,h,0,.0,sc,{1:(pal,.35,1.05),2:(port,.2,1.05),3:(REDC,.2,1.05)},post=post)[:2]
def phone_base(w=230,h=190,sc=50):
    s=S();s.at(rotm(38,0,0));s.box((0,0,0),(1.95,1.35,.28),.16,1,0,0);s.box((-1.28,.08,.28),(.42,1.05,.10),.10,1,1,.05);s.box((.55,.86,.30),(.98,.28,.05),.04,2,2,0)
    for r in range(4):
        for c in range(3):s.box((-.05+.55*c,.28-.36*r,.34),(.19,.12,.07),.05,3,3+r*3+c,0)
    s.ell((1.62,-.80,.32),(.13,.13,.08),4,20,0)
    return fin(s,w,h,0,0,sc,{1:(PH,.25,1.02),2:(hx('04241c 0a4434 14785a 34b488 80ecc0 d0fff0'),.2,1.),3:(KEYP,.15,1.05),4:(hx('0a3a20 148a48 40d880 b0ffd0'),.2,1.1)},aol=.3)[:2]
def handset(w=90,h=170,sc=50):
    s=S();s.at(rotm(18,-26,0));P=bez([(.0,1.15),(.42,.6),(.42,-.6),(.0,-1.15)],12);s.chain([(-p[0]+.2,p[1],.25) for p in P],[.21]*12,1,0,0)
    for g in(-1,1):s.ell((.10,g*1.16,.02),(.40,.34,.34),1,0,.12);s.ell((.16,g*1.18,-.18),(.28,.26,.2),2,1+g,0)
    return fin(s,w,h,0,0,sc,{1:(PH,.32,1.04),2:(PH[:4],.1,1.)},aol=.3)[:2]
def crystal(sd,sc,pal,n=5):
    r=np.random.default_rng(sd);s=S();s.at(rotm(*r.uniform(0,90,3)));s.box((0,0,0),(.55,.42,.42),.05,1,0,0)
    if n>1:s.box((.35,.25,.15),(.28,.24,.26),.04,1,1,0,rot=(20,30,10))
    k=int(sc*2.2)|1;return fin(s,k,k,0,0,sc,{1:(pal,.4,1.12)},aol=.2,edge=9,ol=(60,36,20) if pal[0][0]>pal[0][2] else (30,50,90))[:2]
def crystals(O):
    O['urea']=[crystal(i,s,hx('a07820 cc9c30 eccc5c fae89c fff8d8'),1+i%2) for i in range(4) for s in(7,10)];O['sug']=[crystal(i+9,s,hx('7ca4cc a8cce8 d4ecfa f6fdff ffffff'),1+i%2) for i in range(4) for s in(6,9)]
if __name__=='__main__' and sys.argv[1]=='c':O=pickle.load(open(AD+'props.pkl','rb'));crystals(O);pickle.dump(O,open(AD+'props.pkl','wb'));sys.exit()
if __name__=='__main__':
    import time;t0=time.time()
    if sys.argv[1]=='t':
        T_=tube(VIOC);L=[wheel(0),wheel(0,True),pinion(0),bottle(),(T_['im'],T_['m']),bag(),phone_base(),handset(),crystal(1,14,hx('8a6a20 c09a3c e4c86c f8e8a4 fffbe0')),crystal(2,14,hx('6a90b8 9cc0dc cce4f4 f4fcff ffffff'))];show([rgba(a,m) for a,m in L],D+'w/props.png',1,bg=(60,34,60),cols=5);print(time.time()-t0)
    else:
        O={};O['wh']=[wheel(i*60/16) for i in range(16)];O['br']=[wheel(60+a,True) for a in(-15,-12,-9,-6,-3,0,2)];print('wheel',time.time()-t0,flush=True)
        O['pin']=[pinion(i*60/8) for i in range(8)];O['bot']=bottle();O['botlow']=bottle(.50);O['tubes']=[tube(c) for c in(REDC,YELC,VIOC)];O['bag']=bag();O['bag2']=bag(150,240,48,hx('8a7040 b89a5c dcc48a f2e2b8 fcf6e0 ffffff'),REDC);O['ph']=phone_base();O['hs']=handset()
        O['urea']=[crystal(i,s,hx('8a6a20 c09a3c e4c86c f8e8a4 fffbe0'),1+i%2) for i in range(4) for s in(6,9)];O['sug']=[crystal(i+9,s,hx('6a90b8 9cc0dc cce4f4 f4fcff ffffff'),1+i%2) for i in range(4) for s in(6,9)]
        pickle.dump(O,open(AD+'props.pkl','wb'));print(time.time()-t0)
