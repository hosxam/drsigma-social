"""cigarettes, tin ashtray, plain pack, tablets, patch, theatre seats, red cells, villi, baby in three sizes, womb"""
import sys;sys.path.insert(0,'/home/claude/px/vid/supplyline')
from r3 import *
import time;t0=time.time();A=sys.argv[1:]
PAP=hx('4a4660 7a768e a6a2b4 cccad2 e6e4e4 f6f4ee fffef8 ffffff');FIL=hx('4a1a08 803410 b05a1c d48434 eeac5a fcd08c ffeabc');TOB=hx('1c0c08 3a1c10 5e3218 865028 ac7440');BAND=hx('5a3c08 a87818 e6b83c ffe894')
CORAL=hx('300a12 5a1420 8c2432 bc3c44 e05c54 f4846c fcb094 fed8c0 fff2e6');YEL=hx('3e2004 6c3c08 a06410 d09020 f0b838 fcd666 ffec9e fff8d4');STEEL=hx('10141e 262e3c 445062 687688 8e9cac b2c0cc d6e0e8 f6fafc');GREY=hx('16181e 2c3038 484e58 6a727c 8e969e b2b8be d6dade f2f4f6')
VIO=hx('140a2c 261650 3e2878 5c42a0 8064c0 a68cda ccb8ee ece2fa');CREAM=hx('5a4838 8a7460 b89e84 dac2a6 f0dfc6 fbf2e2 ffffff');RC=hx('2c0208 540812 84101c b41c26 da3634 f05a48 fc8a6c ffbc9c ffe4d0')
def cig(L=100,r=7.,lit=False,yaw=0):
    """upright, filter down; L length px"""
    s=S();k=1/L;R=r*k;s.cone((0,.03,0),(0,.30,0),R*1.03,R*1.03,2);s.cone((0,.30,0),(0,.97,0),R,R,1);s.box((0,-.06,0),(1,.09,1),0,1,0,0,1);s.box((0,1.06,0),(1,.09,1),0,1,0,0,1);s.cone((0,.955,0),(0,.985-R*.6,0),R*.86,R*.8,3)
    w,h=int(2*r+10),L+14;o=s.render(w,h,0,.5,L,4,.4);n=noise(h,w,1,4);P=o['P'];o['m'][(o['m']==1)&(P[...,1]>.29)&(P[...,1]<.315)]=4;t=.10*(n>1.1)*(o['m']==2)*-1.4+.02*n
    return shade(o,{1:(PAP,.05,1.04),2:(FIL,.05,1.02),3:(TOB,.0,1.),4:(BAND,.3,1.1)},edge=.2,ol=(26,14,30),tint=t)
def ashtray(R=92):
    """yellow enamel tin, three notches"""
    s=S();s.at(rotm(30,0,0));n=56
    c=lambda r,y:[(r*math.cos(a),y,r*math.sin(a)) for a in np.linspace(0,2*math.pi,n+1)]
    s.ell((0,-.12,0),(.90,.13,.90),1);s.chain(c(.86,-.05),[.10]*(n+1),1,0,.05);s.chain(c(.95,.10),[.075]*(n+1),1,0,.06)
    s.ell((0,.30,0),(.88,.36,.88),2,0,.03,1)
    for a in():a=math.radians(a);s.cone((.7*math.cos(a),.22,.7*math.sin(a)),(1.2*math.cos(a),.22,1.2*math.sin(a)),.12,.12,1,0,.03,1)
    o=s.render(230,170,0,0,R,5,.5);P=o['P']@rotm(30,0,0);r=np.hypot(P[...,0],P[...,2]);n1=noise(170,230,1.4,3);ash=(o['m']>0)&(r<.66)&(n1+.7*noise(170,230,6,8)>.55);o['m'][ash]=3;o['m'][(o['m']==2)]=1
    im,m=shade(o,{1:(YEL,.4,1.04),3:(GREY,.0,1.),2:(YEL,.3,.9)},edge=.12,ol=(44,18,14),tint=.03*n1*(o['m']==3));return im,m
def pack(tilt=0,yaw=-24,n=20,R=74):
    """plain box, open lid, filters showing. no name, no picture"""
    s=S();s.at(rotm(16,yaw,tilt));s.box((0,-.18,0),(.60,.72,.24),.03,1,1);s.box((0,.20,.0),(.61,.02,.25),.01,3,1);s.box((0,.72,-.02),(.54,.34,.19),.02,4,2)
    for j in range(3):
        for i in range(7 if j!=1 else 6):s.cone((-.47+.157*i+(.08 if j==1 else 0),.58,.13-.13*j),(-.47+.157*i+(.08 if j==1 else 0),.98,.13-.13*j),.066,.066,2,3+i+j*7)
    s.at(rotm(16,yaw,tilt)@np.eye(3));q=rotm(16,yaw,tilt);s.at(q@rotm(-58,0,0),q@np.array([0,.62,-.26]));s.box((0,.24,.0),(.60,.24,.24),.03,1,30);s.box((0,-.02,.04),(.54,.24,.20),.02,5,30,.02,1)
    o=s.render(210,230,0,.15,R,6,.5);return shade(o,{1:(VIO,.2,1.05),2:(FIL,.1,1.05),3:(CREAM,.1,1.),4:(STEEL,.3,1.),5:(VIO,.1,.6)},edge=.10,ol=(18,8,30))
def seat(k,R=26,pal=YEL):
    """a small theatre seat"""
    s=S();s.at(rotm(24,k,0));s.box((0,.42,-.52),(.78,.78,.15),.14,1,1);s.box((0,-.22,.05),(.74,.18,.56),.15,1,1,.04);s.box((-.86,-.02,.02),(.13,.34,.58),.10,2,2);s.box((.86,-.02,.02),(.13,.34,.58),.10,2,3);s.box((0,-.62,-.05),(.60,.26,.40),.05,2,4)
    o=s.render(int(2.7*R),int(2.9*R),0,.05,R,5,.5);return shade(o,{1:(pal,.2,1.05),2:(TOB,.3,1.15)},edge=.14,ol=(36,6,14))
def bigcell(R=132):
    s=S();s.at(rotm(-12,10,0));n=60;P=[(.80*math.cos(a),.80*math.sin(a),0) for a in np.linspace(0,2*math.pi,n+1)];s.chain(P,[.20]*(n+1),1,0,.12);s.ell((0,0,-.06),(.84,.84,.10),1,0,.14)
    o=s.render(300,300,0,0,R,5,.5);nn=noise(300,300,5,3);return shade(o,{1:(RC,.26,1.0)},edge=.5,ol=(40,2,10),rim=.25,tint=.02*nn)
def villi():
    """branches of the placenta hanging into her blood: seen from the side"""
    VP=hx('3a0a1c 6a1830 9c3046 c44e5c e07478 f29c96 fcc4b8 fee6da');s=S();r=np.random.default_rng(5);L=[]
    def br(p,a,l,w,d,g):
        q=(p[0]+math.cos(a)*l,p[1]+math.sin(a)*l,p[2]+r.uniform(-.1,.1));m=((p[0]+q[0])/2+r.uniform(-.06,.06),(p[1]+q[1])/2,p[2]);s.chain([p,m,q],[w,w*.92,w*.86],1,g,.07);L.append((p,m,q,w))
        if d>0:
            for da in(-.62,.62) if r.random()<.75 else(-.75,.05,.75):br(q,a+da+r.uniform(-.15,.15),l*r.uniform(.62,.8),w*.74,d-1,g)
        else:s.ell(q,(w*1.15,w*1.15,w),1,g,.06)
    for i,x in enumerate((-1.18,-.10,1.02)):br((x,2.6,0),-math.pi/2+r.uniform(-.1,.1),.78,.20,3,i)
    s.box((0,2.95,0),(3,.42,.5),.1,1,0,.25)
    o=s.render(300,400,0,.95,82,5,.45);im,m=shade(o,{1:(VP,.25,1.0)},edge=.16,ol=(44,4,20),tint=.03*noise(400,300,1.3,6)*0+.05*noise(400,300,2.4,6))
    pr=lambda q:(int(round(150+q[0]*82)),int(round(200-(q[1]-.95)*82)))
    for p,m_,q,w in L:
        t=max(1,int(w*82*.42));
        for off,c,hh in((-.32,(214,44,58),(255,150,130)),(.32,(66,84,190),(150,170,240))):
            P=[];
            for u in(p,m_,q):
                d=np.array(q[:2])-np.array(p[:2]);d/=np.linalg.norm(d);P.append(pr((u[0]-d[1]*w*off,u[1]+d[0]*w*off)))
            cv2.polylines(im,[np.array(P,np.int32)],False,c,t)
            if t>2:cv2.polylines(im,[np.array(P,np.int32)-[1,0]],False,hh,1)
    return im,m
def carton():
    from kit import VT,Image,ImageDraw
    s=S();s.at(rotm(18,-24,0));s.box((0,0,0),(1.05,.52,.30),.02,1);o=s.render(260,170,0,0,102,5,.4);P=o['P']@rotm(18,-24,0)
    im,m=shade(o,{1:(hx('1a3440 2c5866 4c8492 78aeb8 a8d2d6 d4ecec f6fcfa'),.1,1.05)},edge=.2,ol=(12,16,30));fr=m&(P[...,2]>.29)
    t=np.zeros((108,218),np.uint8);I=Image.fromarray(np.zeros((108,218,3),np.uint8));d=ImageDraw.Draw(I);d.fontmode='1';d.text((109,38),'QUIT',font=VT(48),fill=(1,1,1),anchor='mm');d.text((109,74),'TABLETS',font=VT(48),fill=(1,1,1),anchor='mm');T=np.array(I)[...,0]
    u=np.clip(((P[...,0]+1.05)/2.1*217).astype(int),0,217);v=np.clip(((.52-P[...,1])/1.04*107).astype(int),0,107);k=fr&(T[v,u]>0);b=fr&((v<10)|(v>97));im[b]=(236,96,84);im[k]=(20,34,66);return im,m
def pil(R=16):
    s=S();s.at(rotm(52,20,0));s.ell((0,0,0),(1,.36,1),1);o=s.render(2*R+6,2*R+6,0,0,R,4,.3);return shade(o,{1:(hx('4a5a80 8494b4 b6c2d6 dce4ee f6fafc ffffff'),.4,1.05)},edge=.3,ol=(16,20,40))
def patch(R=58):
    s=S();s.at(rotm(34,-22,6));s.box((0,0,0),(1,.035,.80),.03,1);s.box((0,.045,0),(.66,.03,.50),.03,2);o=s.render(170,130,0,0,R,5,.4);return shade(o,{1:(CREAM,.1,1.05),2:(YEL,.3,1.05)},edge=.10,ol=(40,22,20))
z=lambda q:np.dstack([q[0],q[1]*255]).astype(np.uint8)
if 'props' in A:
    O=dict(cig=cig(),cigs=cig(56,4.4),ciga=cig(150,11.),tray=ashtray(),pack=[pack(0),pack(0,24)],seat=[seat(k) for k in(-14,0,14)],cell=bigcell(),box=carton(),pill=pil(),patch=patch());O['villi']=villi()
    F=pickle.load(open('/home/claude/px/vid/thinnerblood/a/props.pkl','rb'))['face'];O['rc']={r:F[r] for r in(8,10,12,14,17,24)};O['rc'][5]=(pickle.load(open('/home/claude/px/vid/thinnerblood/a/props.pkl','rb'))['rc'][5]*2)[:6]
    pickle.dump(O,open(AD+'props.pkl','wb'));print(time.time()-t0)
    show([z(O['cig']),z(O['cigs']),z(O['ciga']),z(O['tray']),z(O['pack'][0]),z(O['pack'][1]),z(O['seat'][0]),z(O['seat'][1]),z(O['cell']),z(O['box']),z(O['pill']),z(O['patch']),z(O['villi'])],D+'t/pr.png',k=1.3,bg=(90,160,160),cols=6)
if 'womb' in A:
    from womb import *
    w=womb(low=False);O=dict(bg=bgr(),ins=w['ins'],plm=w['plm'],back=w['back'],pl=w['pl'],wall=w['wall']);G=((0,0,0),(.2,.6,.8),(.35,1,1.5),(.15,.4,.6))
    def f(k,b,SC,ox,oy,rz):q=fetus(k,b,SC,ox,oy,rz=rz);return (q['im'],q['m'],tuple(q['navel']))
    O['F']=[f(k,b,45,156,232,8+r) for k,b,r in G];O['big']=[f(k,b,50,156,226,8+r) for k,b,r in G];O['early']=[f(k,b,24,158,214,-8+r*3) for k,b,r in G];O['near']=[f(k,b,104,182,226,8+r) for k,b,r in G]
    pickle.dump(O,open(AD+'womb.pkl','wb'));print(time.time()-t0)
