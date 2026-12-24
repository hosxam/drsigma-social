"""blood tube, urine pot, sunscreen, tablet, match"""
from lath import *
A_='/home/claude/px/vid/sunpieces/a/'
CLR=hx('4a6478 6c8a9e 8eacbe b0cad8 cce0ea e0eff5 f0f8fb fafdff ffffff');BLO=hx('1a0206 34060e 540a16 78121e 9c1e28 be3036 da5048 ee7e6c faae98');AMB=hx('5a2c06 8c5208 b87410 dc9c20 f0bc3c fad468 fee694 fff2c0 fffbe4')
WHT=hx('5a5a78 8486a2 a8acc4 c8cce0 e0e4f0 f0f3fa fafcff ffffff');NVY=hx('0a1430 122044 1c3060 28447e 385c9c 4e78b4 6c96c8 90b2d8');CAP=hx('2a0a30 4a1450 702478 9a3c9c c060ba dc8cd4 f0bcea fce6fa')
ORG=hx('5a1e04 8c3408 c0540e e87a1c fc9e3a ffc068 ffdc9c fff2d6');YL=hx('6a3c04 a86808 dc9818 fcc43c ffe27c fff4c0 fffce8');WOO=hx('3a1c0c 6a3a1a 98602c c08a48 dcb070 f0d09c fae6c4 fff6e4');HED=hx('2e0610 5a0c1c 8c1826 bc2a30 e04c40 f48068 fcb8a0');SEA=hx('04262e 0a4650 12707a 22989c 4cbcb8 88d8d0 c0eee6 f0fffa')
def bx(x0,x1,y0,y1,z0,z1):m=trimesh.creation.box((x1-x0,y1-y0,z1-z0));m.apply_translation(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2));return m
def tb(l):
    return [(lathe([(.001,-1.0),(.10,-.97),(.155,-.88),(.165,-.80),(.165,l)],48,1),BLO,.5),(lathe([(.166,l),(.001,l+.002)],48,0),BLO[3:],.2),(lathe([(.165,l),(.17,.70),(.15,.70)],48,0),CLR,.6),(bx(-.11,.11,-.60,.10,.10,.172),WHT,.1),(bx(-.08,.08,-.04,-.01,.17,.176),NVY,0),(bx(-.08,.05,-.14,-.11,.17,.176),NVY,0),(bx(-.08,.07,-.24,-.21,.17,.176),NVY,0),(lathe([(.001,1.02),(.19,1.02),(.205,.98),(.205,.70),(.17,.70)],48,0),HED,.5)]
def pot(l,lid=None):
    P=[(lathe([(.001,-.5),(.40,-.5),(.44,-.46),(.47,l)],56,0),AMB,.5),(lathe([(.47,l),(.02,l+.002)],56,0),AMB[3:],.2),(lathe([(.475,l),(.50,.46),(.485,.46),(.46,l)],56,0),CLR,.6),(bx(-.28,.28,-.32,.04,.36,.475),WHT,.1),(bx(-.22,.22,-.05,-.02,.47,.482),NVY,0),(bx(-.22,.10,-.14,-.11,.47,.482),NVY,0),(bx(-.22,.16,-.23,-.20,.47,.482),NVY,0)]
    if lid is not None:P.append((lathe([(.001,.62+lid),(.50,.62+lid),(.535,.58+lid),(.535,.42+lid),(.50,.42+lid)],56,0),SEA,.5))
    return P
def sunb():
    b=lathe([(.001,-1.),(.40,-1.),(.46,-.92),(.48,-.3),(.46,.45),(.34,.62),(.20,.66),(.001,.66)],64,2);b.vertices[:,2]*=.62;c=lathe([(.001,.66),(.20,.66),(.215,.70),(.215,1.00),(.18,1.05),(.001,1.05)],56,0);return [(b,ORG,.55),(c,WHT,.5)]
def go(P,ppu,w,h,pitch=8,yaw=0,roll=0,cen=(0,0,0)):
    a=np.radians(roll);R=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]])@nview_(yaw,pitch);im,m,X,mt=rend(P,R,cen,h/ppu,w,h,18);return im,m,X,mt
if __name__=='__main__':
    o={}
    o['tube']=[go(tb(lp),128,90,300)[:2] for lp in np.linspace(-.9,.40,9)]
    o['pot']=[go(pot(l),170,210,250,16)[:2] for l in np.linspace(-.44,.14,7)];o['potl']=[go(pot(.14,z),170,210,250,16)[:2] for z in(.30,.12,0.)]
    im,m,X,mt=go(sunb(),150,190,350,6);x,y=X[...,0],X[...,1];k=(mt==0)&(X[...,2]>0);r=np.hypot(x,y+.18);an=np.arctan2(y+.18,x)
    pan=k&(np.abs(x)<.36)&(y<.36)&(y>-.74);g=(im@np.array([.3,.59,.11]))[...,None]/255.
    im[pan]=np.clip(np.array([250,250,246])*(.55+.55*g),0,255).astype(np.uint8)[pan];q=pan&((r<.14)|((r>.18)&(r<.27)&(np.cos(an*8)>.35)));im[q]=np.clip(np.array([252,170,40])*(.6+.6*g),0,255).astype(np.uint8)[q]
    for yy,wd in((-.56,.26),(-.64,.20)):q=pan&(np.abs(y-yy)<.018)&(np.abs(x)<wd);im[q]=(60,120,170)
    o['sun']=(im,m)
    t=lathe([(.001,-.17),(.40,-.17),(.47,-.10),(.47,.10),(.40,.17),(.001,.17)],64,2);t=T3(t);o['tab']=[]
    for i in range(12):
        a,mm,X,_=go([(t,WHT,.5)],100,120,120,68-0,0,i*30) if 0 else go([(T3(t,rz(20)@rx(i*30)),WHT,.5)],104,120,120,20);o['tab'].append((a,mm))
    a,mm,X,_=go([(t,WHT,.5)],230,250,250,62);sc=mm&(np.abs(X[...,0])<.018)&(X[...,1]>.1);a[sc]=(150,154,184);o['tabB']=(a,mm)
    s=bx(-.045,.045,-1.2,.62,-.045,.045);h=lathe([(.001,.52),(.075,.56),(.095,.66),(.085,.78),(.04,.88),(.001,.90)],40,2);o['match']=go([(s,WOO,.15),(h,HED,.5)],190,80,440,0,28,0,(0,-.2,0))[:2]
    pickle.dump(o,open(A_+'props.pkl','wb'));L=[o['tube'][0],o['tube'][-1],o['pot'][-1],o['potl'][2],o['sun'],o['tab'][1],o['tab'][3],o['tabB'],o['match']];R=[]
    for a,mm in L:b=np.zeros((440,a.shape[1],3),np.uint8)+np.array([40,90,120],np.uint8);b[:a.shape[0]][mm]=a[mm];R.append(b)
    cv2.imwrite('/home/claude/px/vid/sunpieces/t/props.png',np.concatenate(R,1)[...,::-1])
