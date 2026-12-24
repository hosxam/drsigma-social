"""the carousel in the bone, the checkpoint, the vessel, the potting table and the props"""
import sys;sys.path.insert(0,'/home/claude/px/vid/emptyguards')
from geo import *
from room import pal_,q8
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
T='test' in sys.argv;AO=5 if T else 14;t0=time.time();HERE='/home/claude/px/vid/emptyguards/'
C_=dict(marrow=hx('14020e 280416 420822 600e2e 80183a a02846 c04254 d8605f e88674 f4b094 fcdcc4'),brick=hx('0e0418 1c0828 30103c 481a50 622862 7c3a74 985084 b46c94 cc90a8 e2b8c4 f6e2e4'),bone=hx('3a2024 5e3c38 86604c aa8466 c8a684 deC49e ecdab8 f6eace fcf6e4 ffffff ffffff'),
 brass=hx('1e0c06 3a1a08 5e300c 844a12 aa681c cc8a2c e4aa44 f4c868 fce29a fff4d0 ffffff'),teal=hx('02141a 05242c 0a3a42 12545a 1e7072 308e8a 4aaca0 70c6b6 9edccc ceeee4 f4fcf8'),iron=hx('08080f 10111c 1a1c2c 262a40 363c56 48506e 5e6888 7a84a4 9aa4c0 c0c8da eaeef6'),
 belt=hx('06060c 0c0d16 141624 1e2134 2a2e46 383d5a 4a5070 60678a 7e86a6 a4aac4 d0d4e4'),glass=hx('0a1c34 123050 1c486e 2a6490 3e82ae 5a9ec6 7cb8d8 a0d0e6 c4e4f2 e4f4fa ffffff'),road=hx('12020c 1e0412 2e081a 420c22 58122a 701c34 8a2a40 a63e4e c05c62 d8867e f0bca8'),
 rose=hx('240a20 401434 602248 823458 a24a68 be667c d48692 e4a6aa f0c4c2 f8e0da ffffff'),plum=hx('120822 201038 341c54 4a2a70 623c8c 7c52a6 986ebe b290d2 ccb4e4 e4d8f2 faf6fe'),blue=hx('060c22 0c1838 142852 1e3c70 2c5490 406eac 5a8ac4 7ca6d6 a2c2e4 cadef2 f4fafe'),
 pink=hx('2c0a1a 4c142a 70223a 96364a b84e5a d06c6c e28c84 f0aca0 f8cabc fee4d8 ffffff'),white=hx('6a7080 8a90a0 a8aebc c2c8d2 d8dce4 e8ecf0 f4f6f8 fcfdfe ffffff ffffff ffffff'),red=hx('2c0408 500a12 7a121c a41e26 c83032 e04a42 f06c58 fa9478 fcbca0 fee0cc ffffff'),
 amber=hx('3a1002 662004 963a06 c45a0a e67e14 f8a228 ffc24a ffda78 ffeca8 fff8d8 ffffff'),green=hx('04201a 083428 0e4c3a 16684c 208460 34a078 56ba92 84d2b0 b4e6d0 dcf6ea ffffff'),desk=hx('080a1e 0e1230 161c46 20285e 2c3676 3c488e 525fa6 6e7cba 929ed0 bcc4e4 eaeef8'),cream=hx('5a4a44 7a675c 9c8876 bca892 d4c2aa e6d8c2 f2e8d6 faf4e8 fffdf6 ffffff ffffff'),blood=hx('22020a 3e0612 5e0c1a 821422 a4202a c23434 da5044 ea7660 f6a086 fccab2 fff0e6'))
AMBB=hx('ffd878 ffe08a ffe89c fff0b0 fff6c8 fffadc fffcea fffef4 ffffff ffffff ffffff')
def ringp(rx,rz,y,cx=0,cz=0,n=48):a=np.linspace(0,2*np.pi,n,endpoint=False);return np.stack([cx+rx*np.sin(a),np.full(n,float(y)),cz+rz*np.cos(a)],1)
def turn(pr,cx=0,cz=0,cy=0,n=40):return loft([ringp(r,r,y+cy,cx,cz,n) for r,y in pr])
def mv(m,R=np.eye(3),t=(0,0,0),s=1.):return trimesh.Trimesh(np.asarray(m.vertices)*s@np.asarray(R).T+np.array(t),m.faces,process=False)
def spong(lo,hi,seed,n,g=.045,k=.10,r0=.075,hole=None):
    r=np.random.default_rng(seed);lo=np.array(lo,float);hi=np.array(hi,float);N=r.uniform(lo,hi,(n*3,3))
    if hole is not None:N=N[~hole(N)][:n]
    E=set()
    for i in range(len(N)):
        for j in np.argsort(np.linalg.norm(N-N[i],axis=1))[1:4]:
            if hole is None or not hole((N[i]+N[j])[None]/2)[0]:E.add(tuple(sorted((i,int(j)))))
    lo=lo-.2;hi=hi+.2;s=np.ceil((hi-lo)/g).astype(int);X=np.stack(np.meshgrid(*[lo[i]+g*np.arange(s[i]) for i in range(3)],indexing='ij'),-1).astype(np.float32);d=np.full(X.shape[:3],9.,np.float32)
    for i,j in E:
        a,b=N[i],N[j];ab=b-a;t=np.clip((X-a)@ab/(ab@ab+1e-9),0,1);q=np.linalg.norm(X-a-t[...,None]*ab,axis=-1)-(r0*(.75+1.1*(2*t-1)**2));h=np.clip(.5+.5*(q-d)/k,0,1);d=q*(1-h)+d*h-k*h*(1-h)
    d=np.pad(d,1,constant_values=.5);V,F,_,_=marching_cubes(d,0.,spacing=(g,)*3);return trimesh.Trimesh(V+lo-g,F[:,::-1],process=False)
def layers(d,amb,cols,gain,em=()):
    """moonlit base + one additive warm layer per light"""
    e=d['e'];b=pal_(d,.04+.80*d['v'])*np.array(amb);b[e]=(6,4,16);o=dict(b=np.clip(b,0,255).astype(np.uint8),L=[]);nm=np.array(d['names']+['']);p=nm[d['pid']]
    for L,c in zip(d['PL'],cols):
        L=np.minimum(L*gain,1.25);a=pal_(d,.16+.62*d['v']+.24*np.minimum(L,1))*q8(L)*np.array(c);a[e]*=.10;o['L'].append(np.clip(a,0,255).astype(np.uint8))
    o.update(z=d['z'].astype(np.float32),m=d['m'],X=d['X'].astype(np.float32),name=p);return o
def sv(n,o):pickle.dump(o,open(A_+n+('_t' if T else '')+'.pkl','wb'),4);print(n,round(time.time()-t0,1),flush=True)
def out(n,*L):cv2.imwrite(HERE+'t/'+n+'.png',cv2.resize(np.concatenate(L,1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
def full(o,w=None):return np.clip(o['b'].astype(int)+sum(l.astype(int)*(1 if w is None else w[i]) for i,l in enumerate(o['L'])),0,255).astype(np.uint8)

H,W=520,300;Y_,X_=np.mgrid[0:H,0:W].astype(float)
C_.update(ivory=hx('4c3424 74523a 9c7650 c09a6c d8b88a e8cfa4 f3e2be faf0d6 fef9ea ffffff ffffff'),mint=hx('062420 0c3c34 14564a 1f7463 32927c 4fae95 74c6ac 9cdac4 c4ebdc e6f8f0 ffffff'),coral=hx('3a0c10 5e161a 86242a ac3a38 cc5648 e2745c f09478 f8b498 fcd2bc ffeade ffffff'),sky=hx('0a3a52 125470 1e7090 328eac 52aac4 7ac4d6 a2dae4 c6ebee e2f6f6 f6fdfc ffffff'),
 leaf=hx('061c0c 0c3216 144a20 20662c 328440 4ca254 70bc6c 98d28c c0e4b0 e2f4d6 fafef4'),terra=hx('2e0e08 4e1a0e 742c18 984226 b85a38 d07650 e2946e f0b294 f8d0ba fdeadd ffffff'),yel=hx('4a2806 7a460c a86a14 d09024 eab03c f8ca5c fede84 ffecac fff6d0 fffbe8 ffffff'),wood=hx('241a14 3e3024 5c4a38 7a664e 988266 b49e80 ccb89a dfceb4 eee2ce f9f2e6 ffffff'),
 gravel=hx('2a3438 3e4c50 566668 708282 8a9c9a a4b4b0 bccac4 d2dcd6 e6ece6 f6f8f4 ffffff'),tissue=hx('2a0a1c 48142c 68203c 8a304c aa465a c4606a d87e7c e89e94 f4beb0 fcdccf fff4ec'),vio=hx('1a1030 2c1c4c 42306c 5c488e 7864ac 9482c4 b0a2d8 cac0e8 e2dcf4 f4f2fc ffffff'))
# ---------------------------------------------------------------- the marrow carousel
CC=camera(-14,30,92,(.04,.02,0));CAR=[(0,0,0,1.06),(-1.28,.10,-2.3,.56),(.34,.55,-2.9,.54)]
RUN=np.array([(.80,.10,.80),(1.05,-.02,1.02),(1.12,-.30,1.25),(.86,-.55,1.44),(.36,-.80,1.52),(-.12,-1.06,1.60),(-.42,-1.34,1.78),(-.40,-1.62,2.05)])
def smooth(P,n=70):
    from scipy.interpolate import CubicSpline
    u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];return CubicSpline(u/u[-1],P)(np.linspace(0,1,n))
def trough(C,r,y0=0.):
    """open half pipe along a curve"""
    T_=np.gradient(C,axis=0);T_/=np.linalg.norm(T_,axis=1,keepdims=True);sd=np.cross(T_,[0,1.,0]);sd/=np.linalg.norm(sd,axis=1,keepdims=True);up=np.cross(sd,T_);R_=[]
    a=np.linspace(-np.pi*.56,np.pi*.56,18)
    for c,s_,u in zip(C,sd,up):
        i=[c+s_*r*np.sin(q)-u*r*np.cos(q) for q in a];o=[c+s_*(r+.045)*np.sin(q)-u*(r+.045)*np.cos(q) for q in a[::-1]];R_.append(np.array(i+o))
    m=loft(R_);m.fix_normals();return m
def carousel(j):
    x,y,z,r=CAR[j];k=r/1.06;T_=lambda m:mv(m,t=(x,y,z),s=k);P=[]
    P.append((T_(turn([(.001,-.16),(1.18,-.16),(1.20,-.12),(1.20,-.02),(1.16,.0),(1.10,.0)],n=72)),None,C_['mint'],'gloss','rim%d'%j))
    P.append((T_(turn([(1.10,-.01),(.001,-.008)],n=72)),None,C_['coral'],'x','deck%d'%j))
    P.append((T_(turn([(.34,-.01),(.34,.10),(.28,.16),(.17,.20),(.15,.30),(.13,.95),(.17,1.02),(.17,1.08)],n=40)),None,C_['yel'],'gloss','col%d'%j))
    n=14;t=[]
    for i in range(n):
        a=2*np.pi*i/n;t.append(mv(rbox(-.05,.05,-.01,.09,-.05,.05,.015,2),rot(0,np.degrees(a),0),(.36*np.sin(a),0,.36*np.cos(a))))
    P.append((T_(cat(*t)),None,C_['yel'],'gloss','gear%d'%j))
    P.append((T_(turn([(.74,1.04),(.76,1.10),(.72,1.16),(.40,1.40),(.12,1.56),(.001,1.60)],n=64)),None,C_['ivory'],'cloth','can%d'%j))
    P.append((T_(turn([(.001,1.05),(.74,1.05)],n=64)),None,C_['yel'],'x','und%d'%j));P.append((T_(turn([(.745,1.02),(.775,1.03),(.775,1.10),(.745,1.11)],n=64)),None,C_['mint'],'gloss','val%d'%j));P.append((T_(ball((0,1.66,0),(.07,.07,.07))),None,C_['coral'],'gloss','fin%d'%j))
    P.append((T_(cat(*[ball((.79*np.sin(a),1.065,.79*np.cos(a)),(.040,.040,.040)) for a in np.linspace(0,2*np.pi,16,endpoint=False)])),None,AMBB,'flatc','bulb%d'%j))
    P.append((T_(cat(*[cyl((.70*np.sin(a),0,.70*np.cos(a)),(.70*np.sin(a),1.06,.70*np.cos(a)),.018,8) for a in np.radians((45,135,225,315))])),None,C_['ivory'],'gloss','rod%d'%j));return P
def car_scene():
    P=[];r=np.random.default_rng(8);[P.extend(carousel(j)) for j in range(3)]
    C=smooth(RUN);P.append((trough(C,.20),None,C_['mint'],'gloss','slide'))
    # stands under the rear ones, bone terraces
    for x,y,z,q in CAR[1:]:P.append((mv(turn([(1.02,-3.2),(.96,-1.),(1.12,-.42),(1.26,-.22),(1.22,-.16),(.001,-.16)],n=44),t=(x,y,z),s=q/1.06),None,C_['ivory'],'wall','ter'))
    P.append((mv(turn([(1.02,-2.4),(1.0,-1.2),(1.14,-.45),(1.30,-.24),(1.26,-.16),(.001,-.16)],n=60)),None,C_['ivory'],'wall','ter'))
    # the stream of blood at the foot
    P.append((BX(-3,3,-1.98,-1.90,1.35,3.4),None,C_['blood'],'x','stream'));b=[]
    for i in range(16):b.append(ball((-2.4+i*.33,-1.86+.03*(i%3),1.32+.07*math.sin(i*1.9)),(.23,.13,.15)))
    for i in range(16):b.append(ball((-2.4+i*.33,-1.86,3.05+.06*math.sin(i*2.3)),(.23,.15,.17)))
    P.append((cat(*b),None,C_['coral'],'cloth','bank'));P.append((BX(-3.4,3.4,-2.2,-1.92,-1.2,1.45),None,C_['tissue'],'wall','ground'));P.append((BX(-3.4,3.4,-2.2,-1.9,3.05,5.),None,C_['tissue'],'wall','ground'))
    for i in range(26):   # fat cells and tufts between the struts
        x,z=r.uniform(-2.1,2.1),r.uniform(-.6,1.2)
        if abs(x)<1.1:continue
        q=r.uniform(.14,.30);P.append((ball((x,-1.92+q*.6,z),(q,q*.9,q)),None,C_['yel'] if i%3 else C_['ivory'],'gloss','fat'))
    P.append((BX(-5,5,-4,6,-4.6,-4.5),None,C_['tissue'],'wall','far'))
    # spongy bone frames the view
    R=CC['R'];hole=lambda X:(lambda q:(np.abs(q[:,0])<1.42+.12*np.sin(q[:,1]*2))&(q[:,1]<2.42)&(q[:,1]>-2.5))((X-CC['c'])@R.T);s=spong((-1.8,-2.8,0),(1.8,2.8,.4),11,170,.035,.06,.062,lambda X:(np.abs(X[:,0])<1.38+.10*np.sin(X[:,1]*2.2))&(X[:,1]<2.40)&(X[:,1]>-2.6));v=np.asarray(s.vertices);P.append((trimesh.Trimesh((v+np.array([0,0,4.2]))@R+CC['c'],s.faces,process=False),None,C_['ivory'],'x','bone'))
    s=spong((-2.4,-2.,-.2),(2.4,2.8,.2),5,120,.05,.08,.085);P.append((trimesh.Trimesh((np.asarray(s.vertices)+np.array([0,.2,-4.6]))@R+CC['c'],s.faces,process=False),None,C_['coral'],'x','bone2'))
    return P,[((x,y+.72*q,z+.0),1.25*q,.30) for x,y,z,q in CAR]+[((-2.6,3.4,3.2),3.6,.3)]
def b_carousel():
    P,l=car_scene();d=render(P,CC,aon=AO,aol=.5,edge=.05,pls=l);o=layers(d,(.74,.68,.66),[(.62,.44,.18)]*3+[(.50,.40,.24)],1.5);p=o['name']
    o['bulb']=[p=='bulb%d'%j for j in range(3)];o['deck']=[p=='deck%d'%j for j in range(3)];o['can']=[p=='can%d'%j for j in range(3)];o['gear']=[(p=='gear%d'%j)|(p=='rim%d'%j) for j in range(3)];o['stream']=p=='stream';o['bone']=p=='bone';o['cam']=CC;o['car']=CAR;o['run']=smooth(RUN,80);im=full(o);sv('carousel',o);out('carousel',o['b'],im)
# ---------------------------------------------------------------- the checkpoint on the lining of the throat
GC=camera(34,30,92,(.10,.30,0))
def checkpoint():
    r=np.random.default_rng(3);P=[(BX(-6,6,-4,-.10,-6,1.95),None,C_['tissue'],'wall','slab')];fl=[];nu=[]
    for i in range(-9,10):
        for j in range(-11,5):
            x,z=i*.50+.25*(j%2)+r.uniform(-.03,.03),j*.42
            if abs(z)<.30:continue
            fl.append(mv(rbox(-.235,.235,-.09,.0+r.uniform(0,.03),-.195,.195,.05,3),rot(r.uniform(-4,4),0,0),(x,0,z)));nu.append(ball((x+r.uniform(-.06,.06),.015,z),(.062,.022,.045)))
    P.append((cat(*fl),None,C_['coral'],'cloth','cell'));P.append((cat(*nu),None,C_['vio'],'gloss','nuc'))
    # lining seen in section on the near face : three rows
    for q,(y,h,c) in enumerate(((-.24,.12,'coral'),(-.50,.13,'tissue'),(-.80,.16,'tissue'),(-1.14,.17,'tissue'),(-1.52,.20,'yel'),(-1.96,.24,'yel'),(-2.44,.24,'yel'))):
        b=[];n_=[]
        for i in range(-9,10):x=i*.46+.23*(q%2);b.append(mv(ball((0,0,0),(.225,h,.10)),np.eye(3),(x,y,1.95)));n_.append(ball((x,y,2.04),(.07,.05,.03)))
        P.append((cat(*b),None,C_[c],'cloth','sec'));P.append((cat(*n_),None,C_['vio'],'gloss','nuc'))
    # wall of tall lining cells with one gap, the road runs through it along x
    wl=[];wn=[];wt=[];X0=.62
    for j in range(-12,6):
        z=j*.36
        if abs(z)<.52:continue
        for k in(0,1):
            h=1.02+.10*math.sin(j*1.7+k);wl.append(rbox(X0+k*.36-.17,X0+k*.36+.17,-.05,h,z-.165,z+.165,.07,3));wt.append(ball((X0+k*.36,h-.01,z),(.17,.07,.165)));wn.append(ball((X0-.17+0*k,.42+.06*(j%2),z),(.03,.12,.07)))
            wn.append(ball((X0+k*.36,.42,z+.166),(.07,.12,.02)))
    P.append((cat(*wl),None,C_['tissue'],'cloth','wall'));P.append((cat(*wt),None,C_['coral'],'cloth','wtop'));P.append((cat(*wn),None,C_['vio'],'gloss','wnuc'))
    for s in(-1,1):P.append((rbox(X0-.26,X0+.62,-.05,1.32,s*.56-.10,s*.56+.10,.04,3),None,C_['ivory'],'x','jamb'));P.append((ball((X0+.18,1.40,s*.56),(.13,.13,.13)),None,C_['yel'],'gloss','knob'))
    P.append((BX(-6,6,-.05,-.005,-.42,.42),None,C_['ivory'],'floor','road'))
    # sign on two posts above the gap
    P.append((cat(rbox(X0-.30,X0-.24,1.42,1.82,-.70,.70,.02,3)),None,C_['mint'],'gloss','sign'));P.append((cat(cyl((X0-.22,1.2,-.56),(X0-.22,1.6,-.56),.03,8),cyl((X0-.22,1.2,.56),(X0-.22,1.6,.56),.03,8)),None,C_['ivory'],'x','sp'))
    # sentry box, front face to -x
    bx,bz=-.12,-.98;w=.30;P.append((cat(BX(bx+w-.03,bx+w,0,1.18,bz-w,bz+w),BX(bx-w,bx+w,0,1.18,bz-w,bz-w+.03),BX(bx-w,bx+w,0,1.18,bz+w-.03,bz+w),BX(bx-w,bx+w,0,.03,bz-w,bz+w),BX(bx-w-.0,bx-w+.03,.98,1.18,bz-w,bz+w)),None,C_['ivory'],'x','booth'))
    st=[]
    for k in range(3):
        a=bx-w+.10+k*.20;st+=[BX(a-.05,a+.05,0,1.18,bz+w,bz+w+.008)]
    P.append((cat(*st),None,C_['mint'],'x','stripe'));P.append((loft([np.array([(bx-q*w,y,bz-q*w),(bx+q*w,y,bz-q*w),(bx+q*w,y,bz+q*w),(bx-q*w,y,bz+q*w)]) for q,y in((1.22,1.18),(1.22,1.24),(.02,1.62))]),None,C_['coral'],'x','roof'));P.append((ball((bx,1.66,bz),(.05,.05,.05)),None,C_['yel'],'gloss','rk'))
    P.append((cat(rbox(-.30,-.10,0,.52,.62,.82,.03,3)),None,C_['mint'],'gloss','post'))
    for i in range(20):   # deeper tissue behind the gate
        x,z=r.uniform(1.9,5.),r.uniform(-4.5,2.0)
        if abs(z)<.55:continue
        q=r.uniform(.16,.34);P.append((ball((x,.05,z),(q,q*.8,q)),None,C_['tissue'] if i%2 else C_['coral'],'cloth','deep'))
    return P,[((-2.2,2.6,2.2),3.2,.30),((-.55,.75,-.98),.55,.20)]
def pole(a):
    """barrier arm, pivot at the post"""
    L=1.30;m=[];w=[];R=rot(0,0,0);c,s=np.cos(np.radians(a)),np.sin(np.radians(a));f=lambda q:mv(q,np.array([[1,0,0],[0,c,s],[0,-s,c]]),(-.20,.46,.70))
    for i in range(7):(m if i%2 else w).append(rbox(-.035,.035,-.045,.045,-i*.2-.2+.04,-i*.2+.04,.012,2))
    return [(f(cat(*m)),None,C_['white'],'gloss','pw'),(f(cat(*w)),None,C_['red'],'gloss','pr'),(ball((-.20,.46,.70),(.07,.07,.07)),None,C_['yel'],'gloss','pv')]
def b_checkpoint():
    P,l=checkpoint();o=[]
    for a in((0,) if T else (0,12,26,42,58,72,80)):
        d=render(P+pole(a),GC,aon=AO,aol=.45,edge=.05,pls=l);q=layers(d,(.66,.66,.76),[(.50,.42,.26),(.9,.62,.26)],1.4);n=q['name'];im=full(q);sky=~d['m'];im[sky]=0
        o.append(dict(im=im,dark=full(q,(1,0)),z=q['z'],sky=sky,cam=GC,sign=proj(GC,np.array([(X0_-.31,1.82,-.70),(X0_-.31,1.82,.70),(X0_-.31,1.42,.70),(X0_-.31,1.42,-.70)]))[:,:2]));print(a,time.time()-t0,flush=True)
    sv('check',o);out('check',o[0]['im'],o[-1]['im'])
X0_=.62
# ---------------------------------------------------------------- a small vessel, cut open lengthways
VC=camera(0,16,74,(0,0,0));VT_=22
def b_vessel():
    R0=rot(0,0,-VT_);R1=1.30;P=[];a=np.linspace(np.radians(62),np.radians(298),44)   # opening faces the viewer
    def sh(f0,f1,nm,pal):
        xs=np.linspace(-4.4,4.4,90);g=lambda r,x:np.stack([np.full(44,x),r*np.cos(a),r*np.sin(a+np.pi/2-np.pi/2)*0+r*np.cos(a-np.pi/2)*0+r*np.sin(a)*0,],1)
        V=[]
        for x in xs:
            r=f0+.05*np.sin(x*3.1)+.035*np.sin(x*7);V.append(np.stack([np.full(44,x),r*np.sin(a-np.pi),-r*np.abs(np.cos(a-np.pi))*np.sign(np.cos(a-np.pi))],1))
        return loft_open(V)
    def loft_open(V):
        n,m=len(V),44;v=np.concatenate(V);F=[]
        for i in range(n-1):
            for j in range(m-1):q=i*m+j;F+=[[q,q+1,q+m],[q+1,q+m+1,q+m]]
        return trimesh.Trimesh(v@R0.T,np.array(F),process=False)
    P.append((sh(R1,0,'in',0),None,C_['blood'],'gloss','lumen'));b=[];n_=[]
    r=np.random.default_rng(4)
    for i,x in enumerate(np.arange(-4.2,4.3,.62)):
        for j,q in enumerate(np.radians((104,132,160,188,216,244))):
            X=x+.31*(j%2);y,z=R1*np.sin(q-np.pi),-R1*abs(np.cos(q-np.pi));e=mv(ball((0,0,0),(.30,.05,.30)),rot(0,-(90-np.degrees(np.arctan2(-z,y))) if 0 else 0,0));e=ball((0,0,0),(.11,.055,.055));b.append(mv(e,R0,np.array([X,y*.95,z*.95])@R0.T))
    P.append((cat(*b),None,C_['coral'],'gloss','enuc'))
    for s in(-1,1):   # cut edges : muscle layers
        for k,(rr,c,h) in enumerate(((R1+.10,'coral',.13),(R1+.34,'tissue',.15),(R1+.62,'yel',.17))):
            q=[]
            for i,x in enumerate(np.arange(-4.6,4.7,.5)):q.append(mv(ball((0,0,0),(.29,h,.30)),R0,np.array([x+.25*(k%2),s*rr,.10+.02*math.sin(i*2.)])@R0.T))
            P.append((cat(*q),None,C_[c],'cloth','w%d'%k))
    P.append((BX(-5,5,-6,6,-2.2,-2.1),None,C_['tissue'],'wall','far'));P.append((cat(*[mv(ball((0,0,0),(.42,.38,.3)),R0,np.array([r.uniform(-4.5,4.5),s*r.uniform(2.25,4.2),-.1])@R0.T) for s in(-1,1) for _ in range(46)]),None,C_['ivory'],'gloss','fat'))
    d=render(P,VC,aon=AO,aol=.6,edge=.06,pls=[((-2.4,2.6,3.2),4.2,.3)]);o=layers(d,(.74,.68,.76),[(.44,.36,.24)],1.3);im=full(o);sv('vessel',dict(im=im,z=o['z'],cam=VC));out('vessel',im)
# ---------------------------------------------------------------- his place of work : a glasshouse
WHITE=hx('4a5c66 6a7e88 8a9ea6 a8bac0 c2d0d4 d6e0e2 e6eeee f2f7f6 fbfdfc ffffff ffffff')
def plant(x,y,z,k=0,s=1.,seed=0):
    r=np.random.default_rng(seed+7);P=[(mv(turn([(.001,0),(.075,0),(.10,.13),(.115,.135),(.115,.17),(.10,.17),(.095,.15),(.001,.15)],n=28),t=(x,y,z),s=s),None,C_['terra'],'x','pot')];L=[];F=[];S=[]
    def leaf(c,az,el,l,w):L.append(mv(ball((0,0,l*.5),(w,.007,l*.55)),rot(az,-el,r.uniform(-30,30)) if 0 else (rot(0,az,0)@rot(-el,0,0)),np.array(c)))
    if k==0:   # bushy with flowers
        for i in range(26):a=r.uniform(0,360);e=r.uniform(-5,75);h=.18+.10*r.random();leaf((0,h,0),a,e,r.uniform(.10,.17),.035)
        for i in range(9):a=r.uniform(0,6.28);q=r.uniform(.02,.12);h=.34+r.uniform(-.05,.08)-q*.5;F.append(ball((q*np.cos(a),h,q*np.sin(a)),(.030,.024,.030)))
    elif k==1:   # tall blades
        for i in range(15):a=r.uniform(0,360);leaf((0,.15,0),a,r.uniform(52,86),r.uniform(.30,.48),.024)
    else:      # tomato on a cane
        S.append(cyl((0,.15,0),(.0,.80,0),.008,6))
        for i in range(24):h=.22+.55*i/24;leaf((0,h,0),i*137%360,r.uniform(-10,30),r.uniform(.12,.20)*(1.2-h*.7),.045)
        for i in range(9):h=.28+.42*i/9;a=i*2.2;F.append(ball((.075*np.cos(a),h,.075*np.sin(a)),(.032,.030,.032)))
    T_=lambda m:mv(m,t=(x,y,z),s=s);P.append((T_(cat(*L,*S)),None,C_['leaf'],'x','leaf'));
    if F:P.append((T_(cat(*F)),None,C_[('coral','yel','vio')[seed%3] if k==0 else 'red'],'gloss','flower'))
    return P
def glasshouse(z=-1.5,x0=-2.6,x1=2.6,bench=True):
    P=[(BX(-4,4,FL_-.05,FL_,-6,3),None,C_['gravel'],'floor','floor'),(BX(x0,x1,FL_,-.42,z-.06,z),None,C_['mint'],'wall','base')];fr=[]
    for i,x in enumerate(np.arange(x0,x1+.01,.52)):fr.append(BX(x-.018,x+.018,-.42,1.72,z-.03,z+.03));fr.append(cyl((x,1.72,z),(x,2.7,z+1.5),.022,8))
    for y in(-.40,.62,1.72):fr.append(BX(x0,x1,y-.02,y+.02,z-.03,z+.04))
    for q in(.33,.66):fr.append(cyl((x0,1.72+.98*q,z+1.5*q),(x1,1.72+.98*q,z+1.5*q),.014,8))
    P.append((cat(*fr),None,WHITE,'x','frame'))
    if bench:
        b=-.13;P.append((cat(*[rbox(x0,x1,b-.03,b,z+.12+k*.11,z+.12+k*.11+.095,.008,2) for k in range(5)]),None,C_['wood'],'wood','bench'));P.append((cat(*[BX(x-.025,x+.025,FL_,b-.03,zz-.025,zz+.025) for x in np.arange(x0+.3,x1,.95) for zz in(z+.16,z+.60)]),None,C_['wood'],'x','bl'))
        for i,x in enumerate(np.arange(x0+.2,x1,.31)):P+=plant(x,b,z+.30+.10*(i%2),(2,0,1,0)[i%4],1.0,i)
        for i,x in enumerate(np.arange(x0+.35,x1,.44)):P+=plant(x,FL_,z+.42,(1,0)[i%2],1.1,i+20)
    for i,(x,y) in enumerate(((-1.12,1.44),(.98,1.34))):P+=plant(x,y,z+.62,0,1.1,i+3);P.append((cyl((x,y+.10,z+.62),(x,2.6,z+.62),.006,6),None,WHITE,'x','str'))
    return P
def outside(h=H,w=W,seed=3,gy=.62):
    """bright morning sky and trees behind the glass"""
    v=.46+.42*(Y_[:h,:w]/h)+.05*noise(h,w,22,seed);a=ramp_(v,C_['sky'][2:9]);n=noise(h,w,16,seed+2);n2=noise(h,w,5,seed+3);k=Y_[:h,:w]>h*gy+22*n+7*n2;a[k]=ramp_(np.clip(.36+.10*n2+.10*noise(h,w,2,9),0,.99),hx('2a6c5a 3e8a68 58a678 78c08c 9cd6a4 c0e8c0'))[k];return a
def noise(h,w,s,k):
    from scipy.ndimage import gaussian_filter as g;n=g(np.random.default_rng(k).standard_normal((h,w)),s);return n/n.std()
def ramp_(v,p):h,w=v.shape;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];p=np.asarray(p);return p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+b*.85),0,len(p)-1).astype(int)].astype(np.uint8)
GL_L=[((-2.4,3.4,2.6),4.4,.28)]
def b_bench():
    """the potting table seen from above"""
    P=[(cat(*[rbox(-3,3,-.12,0,-1.9+i*.42,-1.9+i*.42+.40,.02,2) for i in range(13)]),None,C_['wood'],'wood','desk'),(BX(-3,3,-.3,-.2,-3,4),None,C_['leaf'],'x','gap')]
    for a in(plant(-1.05,0,-1.32,0,2.2,0),plant(1.02,0,-1.42,0,2.3,1),plant(-.02,0,-1.62,1,1.5,2),plant(.52,0,-1.95,0,2.2,5),plant(-.55,0,-2.0,0,2.0,4),plant(1.5,0,-2.2,1,2.,9),plant(-1.6,0,-2.2,0,2.4,8)):P+=a
    P.append((mv(turn([(.001,0),(.17,0),(.23,.28),(.255,.29),(.255,.36),(.225,.36),(.215,.31),(.001,.29)],n=36),rot(0,0,86)@rot(0,20,0),(1.22,.24,1.65)),None,C_['terra'],'x','pot'))
    r=np.random.default_rng(5);P.append((cat(*[ball((r.uniform(.4,1.1),.0,r.uniform(1.3,2.0)),(.03+.05*r.random(),.02,.03+.04*r.random())) for _ in range(40)]),None,hx('140a08 24140e 382014 4e2e1c 644026 7c5434 966c48 b08a62 c8a886 e0c8ac f4e6d4'),'x','soil'))
    # trowel
    P.append((cat(rbox(-1.36,-1.24,.02,.10,1.12,1.62,.04,3)),None,C_['red'],'gloss','th'));P.append((cat(cyl((-1.30,.06,1.12),(-1.30,.08,.90),.02,8),mv(ball((0,0,0),(.12,.02,.24)),np.eye(3),(-1.30,.06,.70))),None,C_['iron'],'gloss','tb'))
    d=render(P,DC,aon=AO,aol=.35,edge=.03,pls=[((-1.6,2.6,.8),3.0,.12)]);o=layers(d,(.80,.80,.84),[(.42,.34,.20)],1.4);im=full(o);k=~d['m'];im[k]=(20,60,40);sv('bench',dict(im=im,cam=DC));out('bench',im)
DC=camera(-10,40,128,(0,0,0));FL_=-.915
def spr(P,cam,w,h,ao=None,e=.03,pls=()):
    d=render(P,cam,w=w,h=h,aon=ao or AO,aol=.3,edge=e,pls=pls);return dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int8),names=d['names'],v=d['v'].astype(np.float32),e=d['e'])
def part(s,n):return np.array(s['names']+[''])[s['pid']]==n
def glassy(q,n,pal,k=.34):
    """light passes through : bright on the far side"""
    m=part(q,n);ys,xs=np.nonzero(m);cx,cy=xs.mean(),ys.mean();rx,ry=np.ptp(xs)/2+1,np.ptp(ys)/2+1;h,w=m.shape;Y,X=np.mgrid[0:h,0:w].astype(float);u=(X-cx)/rx;v=(Y-cy)/ry;g=np.clip(.5+.42*(u*.6+v*.55),0,1);val=np.clip(.20+.50*q['v']+k*g,0,.99);im=ramp_(val,pal);hl=m&(np.abs(u+.66)<.07)&(np.abs(v+.05)<.62);im[hl]=(255,250,224);k_=m&~q['e'];q['im'][k_]=im[k_];return q
CT=(.50,.20,.30)
def carton(open_,col):
    x,y,z=CT;b=rbox(-x,x,0,2*y,-z/2,z/2,.006,2);p=[(b,None,C_['white'],'x','box'),(cat(BX(-x-.002,x+.002,.03,.10,-z/2-.002,z/2+.002)),None,C_[col],'x','str')]
    if open_>0:
        a=np.radians(100*open_);f=rbox(0,.20,-.008,.008,-z/2,z/2,.004,2);p.append((mv(f,np.array([[np.sin(a),-np.cos(a),0],[np.cos(a),np.sin(a),0],[0,0,1.]]),(x,2*y,0)),None,C_['white'],'x','flap'));p.append((BX(x-.004,x+.001,.02,2*y-.02,-z/2+.02,z/2-.02),None,C_['iron'],'x','in'))
    return p
def b_props():
    o={};AM=C_['amber'];CP=camera(-24,24,230,(.05,.20,0))
    def box(col,op=0,cam=CP,w=300,h=190):
        s=spr(carton(op,col),cam,w,h);s['quad']=proj(cam,np.array([(-CT[0],2*CT[1],CT[2]/2),(CT[0],2*CT[1],CT[2]/2),(CT[0],0,CT[2]/2),(-CT[0],0,CT[2]/2)]),w,h)[:,:2];return s
    o['cloz']=[box('mint',op) for op in(0,.35,.7,1.)];o['med']=[box(c) for c in('vio','coral')]
    # honey jar with a dipper leaning in it : light through the honey
    J=[(turn([(.001,0),(.34,0),(.40,.05),(.41,.20),(.41,.50),(.36,.62),(.30,.66)],n=60),None,AM,'gloss','jar'),(turn([(.30,.66),(.33,.67),(.33,.75),(.29,.76),(.27,.70),(.001,.66)],n=60),None,AM,'gloss','neck'),(turn([(.413,.16),(.413,.44)],n=60),None,C_['cream'],'x','lab')]
    th=[cyl((.05,.60,0),(.34,1.18,-.05),.026,10)];J.append((cat(*th),None,C_['wood'],'gloss','stick'));o['honey']=[]
    for a in(0,-9,9):
        s=spr([(mv(m,rot(0,0,a)),v,p,st,n) for m,v,p,st,n in J],camera(-14,34,170,(.02,.50,0)),190,260);s=glassy(s,'jar',AM);s=glassy(s,'neck',AM,.2);s['lab']=part(s,'lab');o['honey'].append(s)
    # sample tube
    TB=[(turn([(.001,-1.0),(.10,-.98),(.165,-.92),(.19,-.80),(.19,.28),(.001,.281)]),None,C_['blood'],'gloss','blood'),(turn([(.192,.282),(.192,.72)]),None,C_['glass'],'gloss','glass'),(turn([(.20,.66),(.235,.68),(.235,.96),(.21,1.0),(.001,1.0)]),None,C_['vio'],'gloss','cap'),(turn([(.197,-.62),(.197,.10)]),None,C_['cream'],'x','lab')]
    o['tube']=spr(TB,camera(0,8,150,(0,0,0)),110,330);o['tubet']=spr([(mv(m,rot(0,0,-78)),v,p,st,n) for m,v,p,st,n in TB],camera(0,30,110,(0,0,0)),250,120);o['tubes']=spr([(mv(m,t=(0,0,0),s=.42),v,p,st,n) for m,v,p,st,n in TB],camera(0,12,150,(0,0,0)),50,140)
    # round pale yellow tablet with a score line, turning
    tb=turn([(.001,-.17),(.78,-.17),(.94,-.12),(1.0,0),(.94,.12),(.78,.17),(.001,.18)],n=64);TBP=hx('5a4420 806430 a68846 c6aa60 dcc680 ecdc9e f5eabc fbf4d6 fffcee ffffff ffffff');mk=lambda A,s,n:spr([(mv(tb,A),None,TBP,'gloss','t'),(mv(BX(-.80,.80,.170,.182,-.03,.03),A),None,C_['wood'],'x','ln')],camera(0,18,s,(0,0,0)),n,n)
    o['tab']=[mk(rot(62+22*math.sin(i*math.pi/6),0,16*math.cos(i*math.pi/6)),84,196) for i in range(12)];o['tabs']=[mk(rot(b,0,c),13,30) for b,c in((70,0),(50,40),(30,80),(60,130))]
    # glass thermometer
    TH=[(turn([(.001,-1.55),(.15,-1.50),(.20,-1.36),(.15,-1.22),(.11,-1.14)]),None,C_['red'],'gloss','bulb'),(turn([(.115,-1.16),(.16,-1.08),(.16,1.40),(.12,1.52),(.001,1.56)]),None,C_['glass'],'gloss','stem')];o['therm']=spr(TH,camera(0,6,112,(0,0,0)),70,380)
    # counting machine : a slot for the tube, a screen, two buttons
    M=[(rbox(-.95,.95,-.95,.95,-.45,.45,.10,5),None,WHITE,'gloss','body'),(rbox(-.78,.78,.02,.78,.42,.49,.05,3),None,C_['iron'],'gloss','bez'),(BX(-.70,.70,.09,.71,.485,.495),None,C_['iron'],'x','scr'),(rbox(-.80,.80,-.78,-.12,.40,.50,.05,3),None,C_['mint'],'gloss','pan'),(cyl((0,-.45,.46),(0,-.45,.53),.27,40),None,C_['iron'],'gloss','port'),(cyl((0,-.45,.52),(0,-.45,.54),.20,40),None,P_BLK,'x','hole'),(cat(*[cyl((x,-.45,.48),(x,-.45,.56),.085,24) for x in(-.54,.54)]),None,C_['yel'],'gloss','btn'),(rbox(-1.02,1.02,-1.08,-.94,-.5,.55,.04,3),None,C_['iron'],'gloss','foot')]
    CM=camera(-8,8,118,(0,-.06,0));s=spr(M,CM,290,290);s['quad']=proj(CM,np.array([(-.70,.71,.496),(.70,.71,.496),(.70,.09,.496),(-.70,.09,.496)]),290,290)[:,:2];s['port']=proj(CM,np.array([(0,-.45,.55)]),290,290)[0,:2];s['scr']=part(s,'scr');o['mach']=s
    sv('props',o);L=[o['cloz'][0],o['cloz'][2],*o['med'],o['honey'][0],o['tube'],o['tubet'],o['tubes'],o['tab'][0],o['tab'][5],o['tabs'][0],o['therm'],o['mach']];h=390;c=[]
    for q in L:a=np.full((h,q['m'].shape[1]+4,3),(60,120,110),np.uint8);a[:q['m'].shape[0],:q['m'].shape[1]][q['m']]=q['im'][q['m']];c.append(a)
    A=np.concatenate(c,1);n=A.shape[1]//2+1;A=np.concatenate([A[:,:n],np.pad(A[:,n:],((0,0),(0,2*n-A.shape[1]),(0,0)))],0);out('props',A)
P_BLK=hx('020204 040408 06060c 08080f 0c0c14 101018 14141e 181824 1c1c2a 222230 2a2a3a')
def b_view():
    d=render(glasshouse(),camera(-6,4,200,(0,.35,0)),aon=AO,aol=.4,edge=.02,pls=GL_L);o=layers(d,(.80,.80,.84),[(.46,.38,.22)],1.4);im=full(o);k=~d['m'];im[k]=outside()[k];sv('view',dict(im=im));out('view',im)
if __name__=='__main__':
    for k in [a for a in sys.argv[1:] if a!='test']:globals()['b_'+k]()
