import sys;sys.path.insert(0,'/home/claude/px/vid/innocentcat')
from r3 import *
import cat as K
from film3 import ramp
Z=lambda q:rgba(*q);O={};A=sys.argv[1:]
def N3(P,f,sd):from skin import vn;return vn(P.reshape(-1,3),f,sd).reshape(P.shape[:-1])
def done(n,o):pickle.dump(o,open(AD+n+'.pkl','wb'))
RED=hx('2c0610 5a0e1c 8e1a28 c02e34 e2503e f27c58 fab088 fedcc0 fff6ea');STL=hx('10141e 262e3e 46526a 6e7c94 98a6ba c2ccd8 e2e8ee fafcfe');CRM=hx('3a2a34 6a5460 9a8688 c4b2aa e0d2c4 f2e8da fcf8ee ffffff')
TEA=hx('041a22 083440 0e5460 1a7a84 34a2a6 68c8c0 a8e6da e2faf2');NAV=hx('080a1e 121a3c 1e2c60 304690 4c68b8 7c98da b4c8f0 e6eefc');BLK=hx('08080e 14141e 24242e 383846 54546a 7c7c94 b0b0c4 e4e4ee')
SAND=hx('3a3640 66606a 948e92 bab4b2 d6d0ca eae6de f8f6f0 ffffff')
def r(s,w,h,sc,mats,cx=0,cy=0,edge=.09,tint=None,ol=(22,10,20)):
    o=s.render(w,h,cx,cy,sc,7,.5);tn=tint(o) if tint else None;return shade(o,mats,dz=.8,edge=edge,ol=ol,tint=tn,rim=.2),o
def suitcase():
    s=S();s.at(rotm(10,-26,0));s.box((0,0,0),(.92,1.12,.36),.16,1)
    for i in range(7):s.box((-.66+.22*i,0,.37),(.035,.98,.03),.02,1,0,.05)
    s.box((0,0,0),(.935,1.135,.028),.02,2,1);
    for x in(-.34,.34):s.cone((x,1.08,-.05),(x,1.62,-.05),.045,.045,3,2,0)
    s.cone((-.34,1.62,-.05),(.34,1.62,-.05),.075,.075,2,2,.03)
    for x in(-.62,.62):
        for z in(-.25,.25):s.ell((x,-1.18,z),(.13,.13,.08),2,3)
    s.box((.55,.52,.42),(.17,.11,.03),.03,4,4)
    return r(s,150,190,50,{1:(RED,.3,1.05),2:(BLK,.25,1.),3:(STL,.6,1.05),4:(CRM,.1,1.)},cy=.22)[0]
def carrier(open_=0,cush=False):
    s=S();R=rotm(14,28,0);s.at(R)
    s.box((0,-.28,0),(.95,.50,.72),.22,1);s.box((0,.30,0),(.90,.42,.68),.26,2);s.box((0,.05,0),(.985,.055,.755),.05,3,0,.03)
    s.box((0,.02,.78),(.56,.56,.50),.16,3,0,.02,1)                                   # mouth of the box
    s.box((0,.02,.30),(.52,.52,.46),.14,6,9)if 0 else None
    for x in(-.24,.24):s.cone((x,.70,0),(x,.90,0),.06,.06,3,1)
    s.cone((-.26,.92,0),(.26,.92,0),.075,.075,3,1,.05)
    for i in range(4):
        for q in(-1,1):s.box((q*.93,.36,-.42+.24*i),(.06,.10,.045),.03,3,0,0,1)
    if open_:
        s.at(R@rotm(0,0,0)@rotm(0,-105,0),R@np.array([-.56,.02,.74]));x0=.56
    else:s.at(R,R@np.array([0,.02,.74]));x0=0
    for i in range(7):x=x0-.48+.16*i;s.cone((x,-.52,0),(x,.52,0),.026,.026,4,5)
    for y in(-.50,-.17,.17,.50):s.cone((x0-.5,y,0),(x0+.5,y,0),.03,.03,4,5)
    s.at(R)
    if cush:s.ell((0,-.42,.62),(.46,.16,.34),5,7);s.ell((.05,-.32,.55),(.30,.12,.22),5,7,.1)
    def tn(o):
        P=o['P']@R;ins=(np.abs(P[...,0])<.60)&(np.abs(P[...,1]-.02)<.60)&(P[...,2]<.62)&(P[...,2]>-.6)&((o['m']==1)|(o['m']==2)|(o['m']==3));return -.55*(ins&(o['N'][...,2]>.0))
    return r(s,150,140,52,{1:(TEA,.2,1.),2:(CRM,.2,1.),3:(TEA,.3,1.15),4:(STL,.6,1.05),5:(RED,.05,1.)},cy=.08,tint=tn)[0]
def tray(n=3,sc=62,w=200,h=130):
    """open tray with clean grit and n small covered heaps"""
    R=rotm(38,-22,0);s=S();s.at(R);s.box((0,0,0),(1.35,.30,.92),.16,1);s.box((0,.22,0),(1.22,.34,.79),.14,1,0,0,1);s.box((0,.27,0),(1.42,.05,.99),.05,1,0,.02);s.box((0,.3,0),(1.21,.30,.78),.12,1,0,0,1)
    s.box((0,-.05,0),(1.24,.12,.81),.03,2,1)
    for i,(x,z) in enumerate(((-.55,.05),(.45,-.28),(.40,.36))[:n]):s.ell((x,.07,z),(.30,.15,.22),3,1,.12)
    return r(s,w,h,sc,{1:(NAV,.35,1.05),2:(SAND,0,.98),3:(SAND,0,.90)},cy=0,tint=lambda o:(.10*N3(o['P'],26,3)+.05*N3(o['P'],9,5))*(o['m']>=2))[0]
def scoop(sc=62):
    s=S();s.at(rotm(20,0,0)@rotm(0,0,-38));s.cone((0,.45,0),(0,1.75,0),.075,.095,1,0,.05);s.box((0,0,0),(.42,.46,.11),.09,1,0,.08);s.box((0,.05,.10),(.34,.44,.11),.06,1,0,.02,1)
    for i in range(4):s.box((-.24+.16*i,-.02,-.02),(.028,.30,.2),.02,1,0,0,1)
    return r(s,150,150,sc,{1:(RED,.3,1.08)},cx=.35,cy=.45)[0]
ST_=[hx('38040c 6c0c1a 98182a bc2c3a d64c50 ec8078 f8beb0'),hx('2c1008 54240f 7c3c1c a05a30 c07e4c dca67a f2d2b0')]
def steak(k=0.,sc=64,cut=False,w=190,h=130):
    """a thick piece; k 0 raw .. 1 cooked right through; cut = sliced, inside faces us"""
    R=rotm(30 if not cut else 22,-14,0);s=S();s.at(R)
    if not cut:s.ell((-.30,0,0),(1.0,.26,.72),1,0,0);s.ell((.55,0,.12),(.72,.24,.50),1,0,.35);s.ell((.05,.02,-.1),(1.0,.24,.60),1,0,.3)
    else:s.ell((-.30,0,-.2),(1.05,.36,.72),1,0,0);s.ell((.55,0,-.1),(.80,.33,.55),1,0,.35);s.box((0,0,1.1),(3,2,.96),.03,1,0,0,1)
    o=s.render(w,h,0,0,sc,7,.5);P=o['P']@R;x,y,z=P[...,0],P[...,1],P[...,2];n=N3(P,3.,3);n2=N3(P*np.array([1,3,1]),7,5);m=o['m'].copy();K_=m>0
    m2=m.copy();face=K_&(z>.12)&cut
    if not cut:
        e=((x+.05)/1.30)**2+(z/.76)**2;fat=K_&((e>.80+.10*n)|((np.abs(z-.18*np.sin(x*3)-.05)<.035+.02*n)&(np.abs(x)<.9))|(n2>1.75));m2[fat]=2;bone=K_&(((x+.80)/.17)**2+((z+.12)/.15)**2<1);m2[bone]=3;m2[K_&~(fat|bone)]=1;o['m']=m2
        lerp=lambda a,b:(a*(1-k)+b*k).astype(np.uint8);im,M=shade(o,{1:(lerp(*ST_),.35,1.08),2:(lerp(hx('6a3a44 a87078 d8a8a4 f0ccc0 fae6da fff6ee ffffff'),hx('4a2410 7c4a20 b07c3c d8a860 f0d090 fae8bc fffae8')),.3,1.05),3:(CRM,.3,1.)},dz=.8,edge=.2,ol=(34,8,16),tint=.05*n2)
        if k>.3:
            g=K_&(np.abs(((x*1.0+z*1.1)*2.6)%1-.5)<.13*k)&(o['N'][...,2]>.55);im[g]=(im[g]*.35+np.array([20,8,4])*.65).astype(np.uint8)
        return im,M
    crust=ST_[1];o['m']=np.where(face,2,np.where(K_,1,0));im,M=shade(o,{1:(crust,.3,1.0),2:(crust,.1,1.15)},dz=.8,edge=.2,ol=(26,8,10),tint=.05*n2)
    dc=cv2.distanceTransform(face.astype(np.uint8),cv2.DIST_L2,5)/sc;raw=np.clip((dc-.03-.36*k+.015*n)/.10,0,1)*(1-ss1(k,.85,1.))
    v=np.clip(.62+.07*n2+.10*np.sin(x*26+3*n),0,.99);bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];a=ramp(v,hx('8c1a30 b83048 d8566a ee8890 f8b8b4'),.7);b=ramp(v,hx('5c341c 805030 a4704a c4946c dcb892'),.7);q=face&(raw>bb+.52);im[face]=b[face];im[q]=a[q];q=face&(dc<.045);im[q]=(70,32,14);return im,M
def ss1(x,a,b):q=min(1,max(0,(x-a)/(b-a)));return q*q*(3-2*q)
def tap():
    s=S();s.at(rotm(8,-24,0));s.chain([(0,-1.2,0),(0,.35,0)],[.22,.18],1,0,0);s.chain(bez([(0,.3,0),(0,2.0,0),(1.20,2.0,0),(1.20,.86,0)],40),[.165]*40,1,0,.02);s.cone((1.20,.90,0),(1.20,.72,0),.20,.20,1,0,.02);s.ell((0,-1.22,0),(.42,.12,.42),1,0,.05);s.cone((-.05,-.35,0),(-.62,-.10,.1),.09,.12,1,0,.05);s.ell((0,-.35,0),(.27,.27,.27),1,0,.05)
    return r(s,190,220,66,{1:(STL,.9,1.05)},cx=.35,cy=.12)[0]
def pan():
    R=rotm(34,0,0);s=S();s.at(R);s.ell((0,.0,0),(1.5,.62,1.2),1,0);s.box((0,.42,0),(3,.42,3),.01,1,0,0,1);s.ell((0,.10,0),(1.40,.34,1.10),1,0,0,1);s.cone((1.35,-.05,.30),(2.55,.10,.72),.10,.13,2,1);s.chain([(1.47*math.cos(a),.0,1.17*math.sin(a)) for a in np.linspace(0,2*math.pi,41)],[.055]*41,3,2)
    return r(s,300,190,72,{1:(BLK,.3,1.0),2:(RED,.2,1.),3:(STL,.5,.8)},cx=.45)[0]
def rack():
    s=S();s.at(rotm(18,-16,0));s.box((0,-.9,0),(1.5,.10,.5),.06,1);s.box((0,.2,0),(1.5,.08,.5),.05,1)
    for q in(-1,1):s.box((q*1.42,-.35,0),(.08,.62,.46),.05,1)
    for q in(-.62,.62):s.cone((q,.0,0),(q,.5,0),.36,.36,1,0,0,1)
    return r(s,260,160,72,{1:(CRM,.2,1.02)},cy=-.3)[0]
def tube(full=1.):
    s=S();s.cone((0,-1.05,0),(0,.95,0),.30,.30,1,0);s.cone((0,.90,0),(0,1.30,0),.345,.345,2,1);
    for i in range(9):a=i*.7-3;s.box((.34*math.sin(a),1.1,.34*math.cos(a)),(.03,.20,.03),.01,2,1,.02)
    s.box((0,.16,.30),(.21,.42,.03),.02,3,2);(im,M),o=r(s,70,190,62,{1:(hx('20303e 3e5a6c 6c90a0 a0c2cc cce4e8 eefafa ffffff'),.8,1.05),2:(RED,.35,1.05),3:(CRM,.1,1.1)},cy=.1)
    P=o['P'];lv=-1.05+1.55*full;k=(o['m']==1)&(P[...,1]<lv)&(np.abs(P[...,0])<.245);v=np.clip(.22+.6*(o['N']@LK),0,.99);im[k]=ramp(v,hx('2a0410 5a0a1a 8c1424 b82430 d84440 f08068'),.7)[k];k=(o['m']==1)&(np.abs(P[...,1]-lv)<.03)&(np.abs(P[...,0])<.245);im[k]=(240,120,110);k=(o['m']==1)&(np.abs(P[...,0]+.16)<.03)&(P[...,1]<.8)&(P[...,1]>-.9);im[k]=(255,235,235)
    for i in range(3):k=(o['m']==3)&(np.abs(P[...,1]-(.38-.18*i))<.022)&(np.abs(P[...,0])<.14);im[k]=(110,120,150)
    return im,M
def blister():
    R=rotm(38,-24,0);s=S();s.at(R);s.box((0,0,0),(1.25,.035,.72),.03,1)
    for i in range(4):
        for j in range(2):s.ell((-.84+.56*i,.05,-.32+.64*j),(.20,.15,.20),2,1);
    (im,M),o=r(s,190,130,64,{1:(STL,.8,1.05),2:(hx('5a4a6a 9488a4 c8c0d4 ece8f2 ffffff ffffff'),.6,1.1)},edge=.06);return im,M
TOX=hx('0c2410 1a4a1c 2f7a26 56a832 8ed04a c8ee7c f0fcbc ffffff')
def toxo(roll,sc,flip=0,w=None,big=False,tw=0):
    """crescent: one pointed end, one rounder end, nucleus towards the round end"""
    w=w or int(2.9*sc)|1;s=S();s.at(rotm(14+tw,18,roll));a=np.linspace(-1.12,1.12,37);R=1.0;p=[(R*math.sin(q),R*math.cos(q)-.72,0) for q in a];rr=np.interp(np.arange(37)/3,[0,1,3,6,9,11,12],[.055,.10,.21,.31,.34,.25,.15]);s.chain(p,list(rr),1,0,.05)
    o=s.render(w,w,0,0,sc,5,.45);R_=s.R;P=o['P']@R_;x,y,z=P[...,0],P[...,1],P[...,2];ang=np.arctan2(x,y+.72);n=N3(P,7.,3);n2=N3(P,16.,5);K_=o['m']>0;tn=.05*n+.03*n2;im,M=shade(o,{1:(TOX,.35,1.05)},dz=.8,edge=.3,ol=(6,26,14),tint=tn);px=1/sc
    q=K_&(((ang-.42)/.25)**2+((np.hypot(x,y+.72)-1.0)/.20)**2<1)&(z>0);v=np.clip(.35+.5*(o['N']@LK)+.10*n,0,.99);im[q]=ramp(v,hx('1c0a3c 3c1a70 6434a4 9860cc cc9cec f0d8ff'),.7)[q]
    if sc>30:
        q2=K_&(np.abs(np.hypot((ang-.42)/.25,(np.hypot(x,y+.72)-1.0)/.20)-1.05)<.07)&(z>0);im[q2]=(16,30,40)
        k=K_&(ang<-.62)&(np.abs(((ang+3.0)*13)%1-.5)<.16)&(z>0);im[k]=(im[k]*.55+np.array([10,60,40])*.45).astype(np.uint8)
        for c,rd in(((-.30,.05),.07),((-.12,-.08),.055),((.0,.09),.06),((.80,-.02),.06),((-.48,-.05),.05)):
            k=K_&(((ang-c[0]))**2+((np.hypot(x,y+.72)-1.0-c[1]))**2<rd**2)&(z>0);im[k]=(232,214,90);k2=K_&(((ang-c[0]+.02))**2+((np.hypot(x,y+.72)-1.0-c[1]-.02))**2<(rd*.45)**2)&(z>0);im[k2]=(255,252,206)
    return rgba(im,M)
def egg(sc=20):
    """the round tough-walled form"""
    s=S();s.ell((0,0,0),(1,.94,.9),1);w=int(2.4*sc)|1;o=s.render(w,w,0,0,sc,4,.4);im,M=shade(o,{1:(hx('2a3410 566418 8a9c2a bccc50 e2ec94 fafcdc'),.5,1.05)},ol=(18,24,10));y,x=np.mgrid[0:w,0:w]-w//2;d=np.hypot(x,y)/sc
    k=(d<.72);v=np.clip(.55-.35*(x+y)/sc*.5,0,.99);im[k]=ramp(v,hx('1a3a14 367024 64a83a a4d868'),.7)[k];im[(np.abs(d-.74)<.05)]=(24,40,14)
    for q in(-1,1):k=np.hypot((x-q*.27*sc)/(.24*sc),y/(.36*sc))<1;im[k]=(214,240,130);k=(np.hypot((x-q*.27*sc)/(.20*sc),y/(.32*sc))<1)&(np.abs(((x-q*.27*sc)+.12*sc*np.cos(y/sc*3))/sc*9%1-.5)<.17);im[k]=(60,120,50)
    return rgba(im,M)
YG=hx('06222a 0c4450 14707a 24a09e 54ccba 9ceed6 e0fff2 ffffff');YL=hx('4a2406 8c4c0c cc8018 f4b43c fcdc80 fff6cc ffffff')
def guard(rock=0.,arm=0.,sc=22.,w=84,h=92,gray=False):
    """antibody: Y of paired chains; the two tips are what recognises the parasite"""
    s=S();s.at(rotm(6,-16,rock))
    for q in(-1,1):
        s.ell((q*.17,-1.05,0),(.24,.36,.24),1,0,0);s.ell((q*.17,-.45,0),(.23,.36,.23),1,0,.08);s.cone((q*.12,-.15,0),(q*.30,.18,0),.10,.10,3,0,.05)
        a=math.radians(40-16*arm);u=np.array([q*math.sin(a),math.cos(a),0]);n=np.array([q*math.cos(a),-math.sin(a),0]);b=np.array([q*.30,.18,0])
        for i,(d,m) in enumerate(((.30,1),(.84,1))):
            c=b+u*d;s.ell(tuple(c-n*.15),(.22,.32,.22),1,0,.05,rot=(0,0,-q*math.degrees(a)));s.ell(tuple(c+n*.21),(.18,.30,.20),2,0,.05,rot=(0,0,-q*math.degrees(a)))
        for z in(-.12,.14):s.ell(tuple(b+u*1.14+n*z),(.09,.13,.10),2,0,.03)
    (im,M),_=r(s,w,h,sc,{1:(YG if not gray else BLK,.35,1.08),2:(YL if not gray else BLK,.35,1.05),3:(YG,.2,.9)},cy=-.02,edge=.14,ol=(6,16,30));return rgba(im,M)
if __name__=='__main__':
    if 'home' in A:
        o=dict(case=Z(suitcase()),car0=Z(carrier(0)),car1=Z(carrier(1,True)),tray={n:Z(tray(n)) for n in range(4)},scoop=Z(scoop()),tap=Z(tap()),tube=Z(tube()),tube2=Z(tube(.94)),blis=Z(blister()),pan=Z(pan()),rack=Z(rack()));done('home',o)
        show([o['case'],o['car0'],o['car1'],o['tray'][3],o['scoop'],o['tap'],o['tube'],o['blis'],o['pan'],o['rack']],D+'t/home.png',k=1.4,bg=(120,90,130))
    if 'meat' in A:
        o=dict(raw=Z(steak(0,78,w=230,h=160)),pan=[Z(steak(i/6,64)) for i in range(7)],cut=[Z(steak(i/9,74,True,w=220,h=130)) for i in range(10)]);done('meat',o);show([o['raw'],o['pan'][0],o['pan'][6],o['cut'][0],o['cut'][5],o['cut'][9]],D+'t/meat.png',k=1.3,bg=(120,140,150))
    if 'micro' in A:
        o=dict(big=[toxo(-25+6*math.sin(i*math.pi/4),74,w=230,tw=10*math.cos(i*math.pi/4)) for i in range(8)],mid=[toxo(q*30,26) for q in range(12)],sm=[toxo(q*30,13) for q in range(12)],xs=[toxo(q*30,8) for q in range(12)],egg=egg(20),egs=egg(9),egx=egg(34),g=[guard(6*math.sin(i*math.pi/4)) for i in range(8)],gh=[guard(6*math.sin(i*math.pi/4),1.) for i in range(8)],gb=guard(0,.35,56,200,230));done('micro',o)
        show([o['big'][0],o['mid'][0],o['mid'][4],o['sm'][2],o['xs'][3],o['egg'],o['egx'],o['g'][0],o['gh'][2],o['gb']],D+'t/micro.png',k=1.5,bg=(110,24,50))
    if 'cat' in A:
        o={}
        L=[(-18,4,0,.55,.15,(0,0)),(-19,4,0,.55,.15,(0,0)),(-20,5,1,.55,.15,(0,0))]
        kw=dict(sc=52,w=170,h=210,cy=-.15)
        o['shock']=Z(K.sit(-30,2,-6,-.0,.9,(0,.01),tail=.6,**kw));o['up']=[Z(K.sit(26,20,4,.0,.1,(.03,.02),tail=.5*math.sin(i*math.pi/3),br=i%2,**kw)) for i in range(6)]
        o['off']=[Z(K.sit(-22,2,0,.55,.35,(0,0),tail=math.sin(i*math.pi/3),br=.5+.5*math.sin(i*math.pi/3),**kw)) for i in range(6)];o['bl']=Z(K.sit(-22,2,0,.55,.35,closed=True,**kw))
        o['ok']=[Z(K.sit(-20,8,-3,.0,0,(0,0),tail=math.sin(i*math.pi/3),br=.5+.5*math.sin(i*math.pi/3),**kw)) for i in range(6)];o['okb']=Z(K.sit(-20,8,-3,.0,0,closed=True,**kw))
        big=dict(sc=132,w=300,h=330,cy=.36,cx=.02);o['big']=[Z(K.sit(-22,3,-2,.58,.5+.5*e,g,br=b,**big)) for b,e,g in((0,0,(0,0)),(.7,.3,(0,0)),(1,0,(-.03,-.02)),(.4,0,(-.03,-.02)))];o['bigb']=Z(K.sit(-22,3,-2,.58,.5,closed=True,**big))
        o['curl']=[Z(K.curl(i/5,58,220,130)) for i in range(6)];done('cat',o)
        show([o['shock'],o['up'][0],o['off'][0],o['ok'][0],o['curl'][0],o['big'][0]],D+'t/cat.png',k=1.2,bg=(214,120,130))
