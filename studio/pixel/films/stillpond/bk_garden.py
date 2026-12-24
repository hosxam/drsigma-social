"""oasis courtyard: mud wall, date palm, stone water channel (falaj) with a still side basin, the plant in its pot; the cup"""
import sys;sys.path.insert(0,'/home/claude/px/vid/stillpond')
from pset import *
from room import lathe
HERE='/home/claude/px/vid/stillpond/'
SAND=hx('2a1420 47242a 683a34 8a5440 aa7050 c48c62 d8a87a e8c296 f3d9b4 fbecd2 fff8ea');STON=hx('1c1a2a 302c3e 484254 645c6a 80767e 9c9090 b4a8a2 cabfb4 ded5c8 eee8dc fbf8f0')
TERR=hx('24080a 421010 64201a 863222 a8482e c4623e d87e56 e89e78 f4bea0 fcdcc8 fff2e8');LEF=hx('04140e 08241a 0e3a24 16522c 266e36 3e8a40 5ea650 86c06a b0d88c d6ecb6 f4fce4')
MAG=hx('2c0424 4c0838 741050 9c1c66 c4307c e04c92 f070a8 f898c0 fcbed8 ffe0ec ffffff');WOD=hx('160a10 281218 3e1e20 562e28 704232 8a583e a4724e bc8e64 d2aa80 e6c8a2 f6e4ca');WAT=hx('04202c 083444 0c4c5e 126878 1c8690 30a4a4 54bfb6 84d6c8 b4e8da dcf6ee ffffff')
COP=hx('200806 3e120a 621f10 88321a ac4a26 cc6a38 e48c54 f4ae78 fccfa2 ffe8cc ffffff')
CZ0,CZ1,BX_,BZ,BR=.34,.66,.40,1.02,.30     # channel, basin
CAMG=camera(0,13,205,(.10,.06,0));CAMF=camera(-16,50,330,(.24,FL,.66))
def frond(c,az,L,dr,n=26,wd=.30,r=None):
    """one date palm leaf: rib + two rows of leaflets"""
    P=[]
    u=np.linspace(0,1,n);X=np.stack([c[0]+np.cos(az)*L*u,c[1]+dr[0]*u-dr[1]*u*u,c[2]+np.sin(az)*L*u],1)
    P+=[cyl(X[i],X[i+1],.012*(1-.7*u[i]),5) for i in range(0,n-1,2)] if 0 else [cyl(X[i],X[min(n-1,i+2)],.012*(1-.7*u[i])+.002,5) for i in range(0,n-2,2)]
    V=[];F=[]
    for i in range(2,n):
        t=X[i]-X[i-1];t/=np.linalg.norm(t);s=np.cross(t,[0,1,0]);s/=np.linalg.norm(s)+1e-9;l=wd*np.sin(np.pi*min(1,.12+u[i]*.86))**.7
        for sg in(-1,1):
            tip=X[i]+(s*sg*.8+t*.65+np.array([0,-.30,0]))*l;a=X[i]-t*.016;b=X[i]+t*.016;k=len(V);V+=[a,b,tip];F.append([k,k+1,k+2])
    P.append(trimesh.Trimesh(np.array(V),np.array(F),process=False));return cat(*P)
def slab(x0,x1,z0,z1,y0=FL-.05,y1=FL,r=.012):return rbox(x0,x1,y0,y1,z0,z1,r,2)
def leafm(c,ang,L,wd,lift,seed=0):
    def f(u,v):
        s=(v-.5)*2;w=wd*np.sin(np.pi*min(1,.10+u*.88))**.7;q=u*L;rr=q*np.cos(lift*(1-.8*u));yy=q*np.sin(lift*(1-.8*u))-.16*u*u*L;a=ang;return (c[0]+rr*np.cos(a)-s*w*np.sin(a),c[1]+yy+.2*wd*s*s,c[2]+rr*np.sin(a)+s*w*np.cos(a))
    return grid(f,7,3)
def plant(c=(.47,.12),wilt=0.):
    r=np.random.default_rng(5);x,z=c;P=[]
    P.append((lathe([(.11,FL),(.15,FL+.06),(.19,FL+.22),(.205,FL+.34),(.23,FL+.36),(.23,FL+.41),(.19,FL+.41),(.18,FL+.37),(.001,FL+.37)],36,None,(x,0,z)),None,TERR,'x','pot'))
    st=[];lv=[];fl=[]
    for i in range(15):
        a=r.uniform(0,6.283);h=r.uniform(.24,.50);b=r.uniform(.04,.20);t=np.array([x+b*np.cos(a),FL+.37+h,z+b*np.sin(a)]);s0=np.array([x+.3*b*np.cos(a),FL+.36,z+.3*b*np.sin(a)]);st.append(cyl(s0,t,.007,5))
        for j in range(8):q=s0+(t-s0)*(.25+.75*j/7);lv.append(leafm(q,r.uniform(0,6.283),r.uniform(.07,.12),.026,r.uniform(.1,.9),j))
        if i%2==0:fl+=[ball(t+r.normal(0,.022,3),(.019,.016,.019)) for _ in range(5)]
    return P+[(cat(*st),None,LEF,'x','stem'),(cat(*lv),None,LEF,'gloss','leaf'),(cat(*fl),None,MAG,'x','flower')]
def world(far=True,pl=True):
    r=np.random.default_rng(2);P=[]
    # paving in rows, leaving the channel and the basin open
    tl=[]
    for k,(z0,z1) in enumerate(((-1.2,-.80),(-.78,-.42),(-.40,-.02),(0,CZ0-.09),(CZ1+.09,1.02),(1.04,1.42),(1.44,1.85),(1.87,2.3))):
        x=-2.6+.2*(k%2)
        while x<3.:
            w=r.uniform(.34,.56);
            cx,cz=x+w/2,(z0+z1)/2;dd=max(0,abs(cx-BX_)-w/2)**2+max(0,abs(cz-BZ)-(z1-z0)/2)**2
            if dd>(BR+.10)**2 or z1<CZ1:tl.append(slab(x,x+w-.02,z0,z1,FL-.06,FL+r.uniform(-.006,.006)))
            else:
                # cut tiles near the basin: small cobbles
                for a in np.arange(x,x+w-.01,.068):
                    for b in np.arange(z0,z1-.01,.068):
                        if math.hypot(a+.03-BX_,b+.03-BZ)>BR+.105:tl.append(rbox(a,a+.058,FL-.05,FL-.004+r.uniform(-.006,.004),b,b+.058,.014,1))
            x+=w
    P.append((cat(*tl),None,SAND,'wall','tile'));P.append((BX(-3,3.2,FL-.40,FL-.30,-1.3,2.5),None,WOD,'x','bed0'))
    cb=[]
    for z0,z1 in((CZ0-.09,CZ0),(CZ1,CZ1+.09)):
        x=-2.6
        while x<3.:
            w=r.uniform(.17,.27)
            if not(z0==CZ1 and abs(x+w/2-BX_)<.20):cb.append(rbox(x,x+w-.012,FL-.30,FL+.035+r.uniform(-.006,.006),z0,z1,.016,2))
            x+=w
    n=22
    for i in range(n):
        a0=2*math.pi*i/n;m=trimesh.creation.box(bounds=[[BR,FL-.30,-.043],[BR+.095,FL+.035+r.uniform(-.005,.006),.043]])
        for _ in range(2):m=m.subdivide()
        if math.sin(a0)<-.70:continue
        c,s=math.cos(a0),math.sin(a0);v=m.vertices.copy();v[:,2]*=v[:,0]/(BR+.04);P_=np.stack([BX_+v[:,0]*c-v[:,2]*s,v[:,1],BZ+v[:,0]*s+v[:,2]*c],1);cb.append(trimesh.Trimesh(P_,m.faces,process=False))
    P.append((cat(*cb),None,STON,'wall','curb'))
    P.append((BX(-3,3.2,FL-.075,FL-.07,CZ0,CZ1),None,WAT,'x','river'));P.append((flat(trimesh.util.concatenate([trimesh.creation.cylinder(radius=BR,segment=[(BX_,FL-.076,BZ),(BX_,FL-.0705,BZ)],sections=48),BX(BX_-.13,BX_+.13,FL-.076,FL-.0706,CZ1,BZ-BR*.6)])),None,WAT,'x','pond'))
    if far:
        ZW=-1.15;b=[]
        P.append((cat(BX(-3,-.98,FL,.62,ZW-.2,ZW),BX(-.30,3.2,FL,.62,ZW-.2,ZW),BX(-.98,-.30,.30,.62,ZW-.2,ZW)),None,SAND,'brick','wall'));P.append((cat(*[rbox(x,x+.26,.60,.70+.05*(i%2),ZW-.22,ZW+.03,.03,2) for i,x in enumerate(np.arange(-3,3.1,.28))]),None,SAND,'wall','cap'))
        P.append((cat(BX(-1.06,-.98,FL,.36,ZW-.02,ZW+.04),BX(-.30,-.22,FL,.36,ZW-.02,ZW+.04),BX(-1.06,-.22,.30,.38,ZW-.02,ZW+.04)),None,STON,'wall','dfr'))
        P.append((cat(*[BX(x,x+.105,FL,.30,ZW-.12,ZW-.06) for x in np.arange(-.98,-.31,.113)]),None,hx('04201e 083430 0e4c44 166858 24846e 3c9e84 60b69c 8accb6 b4e0d0 daf2e8 f8fffc'),'wood3','door'));P.append((cat(BX(-.98,-.30,-.60,-.54,ZW-.06,ZW-.03),BX(-.98,-.30,.02,.08,ZW-.06,ZW-.03)),None,WOD,'x','dband'))
        tr=[(.10+.012*math.sin(i*2.1),FL+i*.075) for i in range(0,29)];pr=[]
        for i in range(28):pr+=[(.088,FL+i*.075),(.108,FL+i*.075+.055)]
        P.append((lathe(pr,22,None,(1.02,0,-.72)),None,WOD,'wood','trunk'))
        fr=[frond((1.02,FL+2.06,-.72),2*math.pi*i/11+.25,r.uniform(.95,1.25),(r.uniform(.30,.75),r.uniform(.70,1.25))) for i in range(11)]
        for i in(0,1,2):P.append((cat(*fr[i::3]),None,[LEF,(LEF*.86).astype(np.uint8),np.clip(LEF*1.06,0,255).astype(np.uint8)][i],'x','frond%d'%i))
        P.append((cat(*[ball((1.02+.13*math.cos(a)+r.normal(0,.02),FL+1.86-.05*k+r.normal(0,.02),-.72+.13*math.sin(a)+.08),(.022,.030,.022)) for a in(1.2,2.4,.3) for k in range(9)]),None,hx('2c0c04 501808 7a2a0c a44212 c8601e e08234 f0a454 f8c47c fcdeaa fff0d4 ffffff'),'gloss','dates'))
        # second pot by the wall and a water jar
        P.append((lathe([(.07,FL),(.13,FL+.10),(.16,FL+.24),(.13,FL+.38),(.07,FL+.44),(.09,FL+.50),(.07,FL+.50),(.05,FL+.44),(.001,FL+.44)],30,None,(-1.28,0,-.80)),None,TERR,'gloss','jar'))
    if pl:P+=plant()
    return P
def bake(cam,name,w=300,h=520,aon=16,**k):
    d=render(world(**k),cam,w=w,h=h,aon=aon,aol=.35,edge=.02,shadow=(.62,-.95,-.55),pls=());nm=np.array(d['names']+['']);p=nm[d['pid']];v=d['v'].copy();bb=BBt(h,w);X=d['X'];out=np.zeros((h,w,3))
    n0=vn(X,7,3);v+=np.where((p=='tile')|(p=='wall'),.04*n0+.05,0)
    # tiles differ
    t=p=='tile';lit=d['sh']>.5;v=np.where(lit,v*.92+.05,v*.70+.02)
    for i,pl in enumerate(d['pal']):
        q=d['pid']==i;out[q]=pl[np.clip(np.floor(np.clip(v,0,.999)*len(pl)+bb*.8),0,len(pl)-1).astype(int)][q]
    out*=np.where(lit[...,None],np.array([1.06,1.0,.90]),np.array([.74,.72,.98]));out[d['e']]=np.array([30,12,30])
    o=dict(im=np.clip(out,0,255).astype(np.uint8),m=d['m'],river=p=='river',pond=p=='pond',sh=lit,X=X.astype(np.float32),leaf=np.isin(p,('leaf','flower','stem')),pid=d['pid'].astype(np.int16),names=d['names'],cam=cam,z=d['z'].astype(np.float32))
    pickle.dump(o,open(HERE+'a/%s.pkl'%name,'wb'));a=o['im'].copy();a[~o['m']]=(250,190,150);cv2.imwrite(HERE+'t/%s.png'%name,cv2.resize(a[...,::-1],None,fx=2,fy=2,interpolation=0));print(name,round(time.time()-t0,1),flush=True)
def cupm(c=(0,0,0),R=np.eye(3),s=1.):
    """a small copper watering cup with a handle"""
    b=lathe([(.001,-.052),(.034,-.052),(.040,-.045),(.047,.0),(.052,.050),(.055,.054),(.050,.054),(.045,.0),(.036,-.040),(.001,-.040)],32);a=np.linspace(-1.25,1.25,12);h=cat(*[cyl((.046+.032*math.cos(q),.034*math.sin(q),0),(.046+.032*math.cos(e),.034*math.sin(e),0),.006,8) for q,e in zip(a,a[1:])]);f=lambda m:trimesh.Trimesh(np.asarray(m.vertices)*s@np.asarray(R).T+np.array(c),m.faces,process=False)
    return [(f(cat(b,h)),None,COP,'gloss','cup')]
if __name__=='__main__':
    A=sys.argv[1:]
    if 'g' in A:bake(CAMG,'garden',aon=6 if 'q' in A else 18)
    if 'f' in A:bake(CAMF,'falaj',aon=6 if 'q' in A else 18,far=False,pl=False)
    if 'cup' in A:
        o=[]
        for i in range(24):
            cam=camera(0,13,205*1.25,(0,0,0));d=render(cupm(R=rot(20,0,-i*15)),cam,w=52,h=52,aon=14,aol=.1,edge=.02);o.append((d['im'],d['m']))
        pickle.dump(o,open(HERE+'a/cup.pkl','wb'));show(o[::2],HERE+'t/cup.png',k=3)
