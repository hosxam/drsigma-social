"""night factory in the bone, the streets, the throat gate, the desk and the props"""
import sys;sys.path.insert(0,'/home/claude/px/vid/emptyfactory')
from geo import *
from room import pal_,q8
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
T='test' in sys.argv;AO=5 if T else 14;t0=time.time();HERE='/home/claude/px/vid/emptyfactory/'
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
# ---------------------------------------------------------------- factory
FY=(1.36,.26,-.84,-1.94);FC=camera(-12,5,100,(.02,.0,0));TX,TZ=1.26,.10
def factory():
    P=[(BX(-1.9,1.9,-2.9,3.0,-.80,-.70),None,C_['brick'],'brick','back')]
    lamps=[]
    for j,y in enumerate(FY):
        P.append((cat(BX(-1.9,1.02,y-.11,y,-.72,.62)),None,C_['marrow'],'wall','slab%d'%j));P.append((cat(BX(-1.9,1.02,y-.13,y+.015,.62,.66)),None,C_['brass'],'gloss','lip%d'%j))
        # vat : round boiler with a mouth, gauge and pipes
        vx=-1.12;P.append((mv(turn([(.001,0),(.30,0),(.33,.06),(.33,.52),(.29,.62),(.17,.70),(.001,.72)]),t=(vx,y,.02)),None,C_['teal'],'gloss','vat%d'%j));P.append((cat(*[mv(turn([(.335,a),(.352,a+.01),(.352,a+.035),(.335,a+.045)]),t=(vx,y,.02)) for a in(.08,.46)],cyl((vx,y+.66,.02),(vx,y+1.02,.02),.05,14),cyl((vx-.20,y+.6,-.2),(vx-.20,y+1.02,-.2),.035,12)),None,C_['brass'],'gloss','band%d'%j))
        P.append((cat(cyl((vx+.20,y+.32,.02),(vx+.40,y+.32,.10),.115,24),),None,C_['brass'],'gloss','mouth%d'%j));P.append((cyl((vx+.33,y+.32,.075),(vx+.405,y+.32,.102),.090,24),None,C_['iron'],'x','hole%d'%j));P.append((cat(cyl((vx-.02,y+.34,.33),(vx-.02,y+.34,.36),.075,24)),None,C_['cream'],'flatc','dial%d'%j))
        # belt
        P.append((cat(BX(-.74,.98,y+.13,y+.20,-.06,.40)),None,C_['belt'],'x','belt%d'%j));P.append((cat(cyl((-.74,y+.165,-.06),(-.74,y+.165,.40),.036,14),cyl((.98,y+.165,-.06),(.98,y+.165,.40),.036,14)),None,C_['iron'],'gloss','roll%d'%j));P.append((cat(BX(-.76,1.0,y+.10,y+.225,.40,.44),BX(-.76,1.0,y+.10,y+.225,-.10,-.06)),None,C_['red'],'gloss','rail%d'%j));P.append((cat(*[cyl((x,y,z),(x,y+.13,z),.026,10) for x in(-.6,-.1,.4,.88) for z in(.36,-.02)]),None,C_['iron'],'x','leg%d'%j))
        for i,x in enumerate((-.42,.44)):
            P.append((mv(turn([(.03,.0),(.05,-.03),(.15,-.13),(.17,-.16),(.14,-.155),(.001,-.05)]),t=(x,y+.93,.20)),None,C_['green'],'gloss','shade%d'%j));P.append((cyl((x,y+.92,.20),(x,y+1.02,.20),.010,8),None,C_['iron'],'x','cord'));P.append((ball((x,y+.785,.20),(.062,.055,.062)),None,AMBB,'flatc','bulb%d'%j))
        # window slits in the back wall
        P.append((cat(*[rbox(x-.10,x+.10,y+.42,y+.78,-.70,-.67,.02,2) for x in(-.55,0.,.55)]),None,C_['iron'],'x','winf'));P.append((cat(*[BX(x-.075,x+.075,y+.445,y+.755,-.668,-.664) for x in(-.55,0.,.55)]),None,C_['plum'],'flatc','win%d'%j));lamps.append(((.02,y+.72,.55),.62,.22))
    # the way out: an open vessel running down
    a=np.linspace(np.radians(88),np.radians(272),30);R_=lambda r,y:np.stack([TX+r*np.sin(a),np.full(30,y),TZ+r*np.cos(a)],1)
    def shell_(r0,r1):
        ys=np.linspace(-3,3.2,40);V=np.concatenate([R_(r0+.006*np.sin(y*9),y) for y in ys]+[R_(r1,y) for y in ys]);n=30;F=[]
        for b,s in((0,1),(40*n,-1)):
            for i in range(39):
                for j in range(n-1):q=b+i*n+j;F+=[[q,q+1,q+n],[q+1,q+n+1,q+n]][::1]
        for i in range(39):
            for j in(0,n-1):q=i*n+j;F+=[[q,q+n,40*n+q],[q+n,40*n+q+n,40*n+q]]
        return trimesh.Trimesh(V,np.array(F),process=False)
    P.append((shell_(.25,.33),None,C_['blue'],'gloss','tube'))
    hole=lambda X:(X[:,0]>-1.38)&(X[:,0]<1.40)&(X[:,1]<2.22)&(X[:,1]>-2.16)
    P.append((spong((-1.9,-2.8,.75),(1.9,2.8,1.15),4,210,.035,.055,.050,hole),None,C_['bone'],'x','bone'))
    return P,lamps
def b_factory():
    P,l=factory();d=render(P,FC,aon=AO,aol=.45,edge=.05,pls=l);o=layers(d,(.30,.33,.62),[(1.35,1.02,.60)]*4,2.3);p=o['name']
    o['bulb']=[p=='bulb%d'%j for j in range(4)];o['win']=[p=='win%d'%j for j in range(4)];o['belt']=[p=='belt%d'%j for j in range(4)];o['dial']=[p=='dial%d'%j for j in range(4)];o['cam']=FC;im=full(o);im[np.any(o['bulb'],0)]=(255,250,210);sv('factory',o);out('factory',o['b'],im)
# ---------------------------------------------------------------- streets
SC_=camera(45,38,66,(0,.2,0))
def street():
    P=[(BX(-7,7,-.12,-.02,-7,7),None,C_['road'],'wall','road')];r=np.random.default_rng(6);w=.80
    # quarter blocks : pavement of flat lining cells, tissue cells as houses
    cols=['rose','plum','blue','pink'];win=[];kb=[];nuc=[];H_={}
    for qx in(-1,1):
        for qz in(-1,1):
            for i in range(9):
                for side in(0,1):
                    u=w+.24+i*.60;a=(qx*u,qz*(w+.20)) if side else (qx*(w+.20),qz*u)
                    if side and i==0:continue
                    kb.append(rbox(a[0]-(.28 if side else .19),a[0]+(.28 if side else .19),-.05,.10,a[1]-(.19 if side else .28),a[1]+(.19 if side else .28),.07,3));nuc.append(ball((a[0],.10,a[1]),(.10 if side else .065,.028,.065 if side else .10)))
            P.append((BX(*sorted((qx*(w+.35),qx*7)),-.06,.05,*sorted((qz*(w+.35),qz*7))),None,C_['plum'],'wall','yard'))
            for i in range(5):
                for j in range(5):
                    s=1.02;x,z=qx*(w+.98+i*s),qz*(w+.98+j*s);nr=(qx+qz>0);h=r.uniform(.45,.75) if (qx>0 and qz>0) else r.uniform(.7,1.55);c=cols[(i*2+j*3+(qx>0)+2*(qz>0))%4]
                    P.append((rbox(x-.43,x+.43,.0,h,z-.43,z+.43,.17,5),None,C_[c],'cloth','house'));P.append((ball((x,h-.01,z),(.22,.13,.22)),None,C_['plum'] if c!='plum' else C_['rose'],'gloss','nuc'))
                    for sx,sz in((0,1),(1,0)):
                        for y in np.arange(.24,h-.14,.27):
                            for k in(-.17,.17):
                                if r.random()<.72:cx,cz=x+sx*.425+(k if sz else 0),z+sz*.425+(k if sx else 0);win.append(BX(cx-(.06 if sz else .012),cx+(.06 if sz else .012),y,y+.13,cz-(.012 if sz else .06),cz+(.012 if sz else .06)))
    P.append((cat(*kb),None,C_['pink'],'x','kerb'));P.append((cat(*nuc),None,C_['plum'],'x','knuc'));P.append((cat(*win),None,C_['amber'],'flatc','win'));L=[(-w-.2,w+.2),(w+.2,-w-.2),(-w-.2,-w-.2),(w+.2,w+.2),(-w-.2,3.9),(3.9,-w-.2),(-3.9,w+.2),(w+.2,-3.9)];post=[];bul=[]
    for x,z in L:post+=[cyl((x,.05,z),(x,.95,z),.028,10),cyl((x,.93,z),(x,.96,z),.09,16),ball((x,1.12,z),(.10,.03,.10)),cyl((x,.05,z),(x,.14,z),.07,12)];bul.append(ball((x,1.03,z),(.075,.085,.075)))
    P.append((cat(*post),None,C_['brass'],'gloss','post'));P.append((cat(*bul),None,AMBB,'flatc','bulb'));return P,[((x*.72,1.15,z*.72),.95,.30) for x,z in L]
def b_street():
    P,l=street();d=render(P,SC_,aon=AO,aol=.45,edge=.05,pls=l);d['PL']=[np.minimum(sum(d['PL']),1.2)];o=layers(d,(.40,.42,.76),[(1.15,.78,.42)],.95);o['bulb']=o['name']=='bulb';o['win']=o['name']=='win';o['cam']=SC_;im=full(o);im[o['bulb']]=(255,250,210);sv('street',o);out('street',o['b'],im)
# ---------------------------------------------------------------- the gate in the lining of the throat
GC=camera(0,14,96,(0,.42,0))
def gate():
    r=np.random.default_rng(3);aw,ah=.66,.62;arch=lambda x,y,g=0:(abs(x)<aw+g)&(y<ah)|((x/(aw+g))**2+(max(0,y-ah)/(aw+g))**2<1);st=[];nu=[];P=[]
    for i,y in enumerate(np.arange(-.86,3.0,.165)):
        for x in np.arange(-2.1,2.2,.46):
            X=x+.23*(i%2)+r.uniform(-.03,.03)
            if arch(X-.13*np.sign(X),y,.16):continue
            z=r.uniform(-.03,.05);st.append(mv(ball((0,0,0),(.255,.098,.20)),rot(0,0,r.uniform(-4,4)),(X,y,z)));nu.append(ball((X+r.uniform(-.05,.05),y+.012,z+.175),(.062,.030,.035)))
    P.append((cat(*st),None,C_['pink'],'cloth','cell'));P.append((cat(*nu),None,C_['plum'],'gloss','nuc'))
    ar=[]
    for k,a in enumerate(np.linspace(0,np.pi,13)):ar.append(mv(rbox(-.13,.13,-.085,.085,-.16,.24,.05,3),rot(0,0,np.degrees(a)),((aw+.10)*np.cos(a),ah+(aw+.10)*np.sin(a),.03)))
    for s in(-1,1):
        for y in np.arange(-.86,ah,.19):ar.append(rbox(s*(aw+.10)-.13,s*(aw+.10)+.13,y-.085,y+.085,-.13,.27,.05,3))
    P.append((cat(*ar),None,C_['bone'],'x','arch'));P.append((BX(-4,4,-1.06,-.95,-4,4),None,C_['marrow'],'wall','floor'))
    P.append((cat(BX(-2.6,-aw-.3,-1,3.2,-.35,-.12),BX(aw+.3,2.6,-1,3.2,-.35,-.12),BX(-2.6,2.6,ah+aw+.12,3.2,-.35,-.12)),None,C_['plum'],'wall','fill'));P.append((BX(-3,3,-1,3.4,-2.4,-2.3),None,C_['plum'],'wall','far'));P.append((cat(*[ball((r.uniform(-1.4,1.4),r.uniform(-.8,1.3),-2.25),(.30,.24,.10)) for _ in range(34)]),None,C_['rose'],'cloth','tis'))
    P.append((rbox(-.66,.66,1.56,1.90,.22,.30,.03,3),None,C_['iron'],'gloss','sign'))
    ps=[];bl=[]
    for s in(-1,1):ps+=[cyl((s*1.10,.86,.15),(s*1.10,.86,.48),.028,10),cyl((s*1.10,.86,.48),(s*1.10,.74,.48),.018,8),cyl((s*1.10,.72,.48),(s*1.10,.75,.48),.10,16),cyl((s*1.10,.46,.48),(s*1.10,.48,.48),.09,16)];bl.append(ball((s*1.10,.60,.48),(.075,.115,.075)))
    P.append((cat(*ps),None,C_['brass'],'gloss','lan'));P.append((cat(*bl),None,AMBB,'flatc','bulb'));P.append((BX(-aw,aw,-.952,-.94,-2.3,4.0),None,C_['bone'],'floor','path'))
    return P,[((-1.10,.62,.95),.85,.25),((1.10,.62,.95),.85,.25),((0,.7,-1.4),.9,.3)]
def b_gate():
    P,l=gate();d=render(P,GC,aon=AO,aol=.4,edge=.04,pls=l);d['PL']=[np.minimum(d['PL'][0]+d['PL'][1],1.2),d['PL'][2]];o=layers(d,(.48,.46,.76),[(1.2,.84,.48),(1.0,.45,.42)],1.3);n=o['name'];o['bulb']=n=='bulb';o['wall']=np.isin(n,['cell','nuc','arch','fill','sign','lan','bulb']);o['sign']=proj(GC,np.array([(-.66,1.90,.30),(.66,1.56,.30)]))[:,:2];o['cam']=GC;im=full(o);im[o['bulb']]=(255,250,210);sv('gate',o);out('gate',o['b'],im)
# ---------------------------------------------------------------- desk
DC=camera(-10,40,128,(0,0,0))
def b_desk():
    P=[(rbox(-2.8,2.8,-.14,0,-1.55,3.4,.03,3),None,C_['desk'],'wood','desk'),(BX(-3,3,-2,3,-3.2,-3.1),None,C_['plum'],'x','far')]
    P.append((cat(rbox(-.35,1.35,0,.055,-1.42,-.80,.025,3)),None,C_['iron'],'gloss','kb'));k=[rbox(-.29+i*.118,-.29+i*.118+.095,.05,.085,-1.36+j*.128,-1.36+j*.128+.10,.012,2) for i in range(14) for j in range(4)];P.append((cat(*k),None,C_['cream'],'x','key'))
    P.append((mv(turn([(.001,0),(.17,0),(.185,.02),(.19,.34),(.175,.345),(.165,.06),(.001,.055)]),t=(-.92,0,-1.0)),None,C_['green'],'gloss','mug'));P.append((mv(turn([(.166,.29),(.001,.29)]),t=(-.92,0,-1.0)),None,C_['marrow'],'x','tea'));a=np.linspace(-1.5,1.5,14);h=[(-.92-.19-.10*math.cos(q),.18+.10*math.sin(q),-1.0) for q in a];P.append((cat(*[cyl(p,q,.026,10) for p,q in zip(h,h[1:])]),None,C_['green'],'gloss','hnd'))
    P.append((cat(*[BX(.62,1.30,.0+i*.003,.006+i*.003,.75+i*.02,1.75+i*.01) for i in range(3)]),None,C_['cream'],'x','paper'))
    d=render(P,DC,aon=AO,aol=.35,edge=.03,pls=[((-1.4,1.8,.5),1.9,.12)]);o=layers(d,(.62,.62,.84),[(1.05,.76,.42)],1.5);im=full(o);o=dict(im=im,m=d['m'],cam=DC);sv('desk',o);out('desk',im)
def loz(k,hexa=False):
    """translucent amber lozenge : fat disc with a pressed ring"""
    m=turn([(.001,-.20),(.62,-.20),(.88,-.15),(.99,-.05),(1.0,.05),(.90,.15),(.70,.20),(.62,.165),(.001,.15)],n=60);return m
def spr(P,cam,w,h,ao=None,e=.03,pls=()):
    d=render(P,cam,w=w,h=h,aon=ao or AO,aol=.3,edge=e,pls=pls);return dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int8),names=d['names'],v=d['v'].astype(np.float32),e=d['e'])
def amberize(q,s=1.):
    """light passes through it : bright on the far side"""
    m=q['m'];h,w=m.shape;Y,X=np.mgrid[0:h,0:w].astype(float);ys,xs=np.nonzero(m);cx,cy=xs.mean(),ys.mean();rx,ry=np.ptp(xs)/2+1,np.ptp(ys)/2+1;u=(X-cx)/rx;v=(Y-cy)/ry;g=np.clip(.5+.42*(u*.5+v*.75),0,1);val=np.clip(.22+.55*q['v']+.34*g*(1-.3*np.hypot(u,v)),0,.99);b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];p=C_['amber'];im=p[np.clip(np.floor(val*10+b*.8),0,10).astype(int)].astype(np.uint8);im[q['e']]=(70,18,4);hl=m&(np.hypot((u+.42)/.22,(v+.46)/.10)<1);im[hl]=(255,252,226);im[~m]=0;return dict(im=im,m=m)
CT=(.50,.20,.30)
def carton(open_=0.):
    """plain tablet box : no brand, only the drug name is painted on later"""
    x,y,z=CT;b=rbox(-x,x,0,2*y,-z/2,z/2,.006,2);p=[(b,None,C_['white'],'x','box'),(cat(BX(-x-.002,x+.002,.045,.105,-z/2-.002,z/2+.002)),None,C_['red'],'x','str')]
    if open_>0:
        a=np.radians(100*open_);R=rot(0,0,0);f=rbox(0,.20,-.008,.008,-z/2,z/2,.004,2);ca,sa=np.cos(a),np.sin(a);R=np.array([[ca,-sa,0],[sa,ca,0],[0,0,1.]])@np.array([[0,-1,0],[1,0,0],[0,0,1.]]);p.append((mv(f,np.array([[np.sin(a),-np.cos(a),0],[np.cos(a),np.sin(a),0],[0,0,1.]]),(x,2*y,0)),None,C_['white'],'x','flap'));p.append((BX(x-.004,x+.001,.02,2*y-.02,-z/2+.02,z/2-.02),None,C_['iron'],'x','in'))
    return p
def b_props():
    o={};o['loz']=[amberize(spr([(mv(loz(0),rot(0,a*1.,0)@rot(b,0,0)),None,C_['amber'],'gloss','l')],camera(0,24,60,(0,0,0)),136,136)) for a,b in [(0,60*math.cos(i*math.pi/4)+8) for i in range(8)]]+[amberize(spr([(loz(0),None,C_['amber'],'gloss','l')],camera(0,34,60,(0,0,0)),136,136))]
    o['lozd']=[amberize(spr([(mv(loz(0),rot(b,0,c)),None,C_['amber'],'gloss','l')],camera(-10,40,20,(0,0,0)),52,52)) for b,c in((0,0),(30,20),(60,40),(90,30),(120,10),(150,0),(180,0),(210,20))]
    CP=camera(-24,22,230,(.05,.20,0));q=[]
    for op in(0,.35,.7,1.):
        s=spr(carton(op),CP,300,190);f=proj(CP,np.array([(-CT[0],2*CT[1],CT[2]/2),(CT[0],2*CT[1],CT[2]/2),(CT[0],0,CT[2]/2),(-CT[0],0,CT[2]/2)]),300,190)[:,:2];s['quad']=f;q.append(s)
    o['box']=q;s=spr(carton(0),camera(-10,40,128,(0,.2,0)),160,110);s['quad']=proj(camera(-10,40,128,(0,.2,0)),np.array([(-CT[0],2*CT[1],CT[2]/2),(CT[0],2*CT[1],CT[2]/2),(CT[0],0,CT[2]/2),(-CT[0],0,CT[2]/2)]),160,110)[:,:2];o['boxd']=s
    tin=[(mv(turn([(.001,0),(.36,0),(.38,.02),(.38,.15),(.355,.155),(.345,.05),(.001,.045)],n=60)),None,C_['green'],'gloss','tin'),(mv(turn([(.001,0),(.39,0),(.40,.02),(.40,.07),(.38,.075),(.37,.025),(.001,.02)],n=60),rot(66,0,0),(.12,.40,-.50),.92),None,C_['green'],'gloss','lid')]
    r=np.random.default_rng(4)
    for i,(x,z) in enumerate(((-.16,-.12),(.10,-.17),(.2,.06),(-.05,.10),(-.23,.08),(.02,-.03))):tin.append((mv(loz(0),rot(r.uniform(-12,12),0,r.uniform(-14,14)),(x,.085+.02*(i%2)+(.05 if i>4 else 0),z),.115),None,C_['amber'],'gloss','lz'))
    o['tin']=spr(tin,DC,150,190)
    ph=[(rbox(-.23,.23,0,.035,-.46,.46,.02,4),None,C_['iron'],'gloss','ph'),(BX(-.205,.205,.034,.038,-.43,.43),None,C_['blue'],'x','scr')];s=spr(ph,DC,140,140);s['quad']=proj(DC,np.array([(-.205,.038,-.43),(.205,.038,-.43),(.205,.038,.43),(-.205,.038,.43)]),140,140)[:,:2];o['phone']=s
    CB=camera(-10,52,300,(0,0,0));s=spr(ph,CB,190,270);s['quad']=proj(CB,np.array([(-.205,.038,-.43),(.205,.038,-.43),(.205,.038,.43),(-.205,.038,.43)]),190,270)[:,:2];o['phoneb']=s
    tb=[(turn([(.001,-1.0),(.10,-.98),(.165,-.92),(.19,-.80),(.19,.30),(.001,.301)]),None,C_['blood'],'gloss','blood'),(turn([(.192,.302),(.192,.72)]),None,C_['glass'],'gloss','glass'),(turn([(.20,.66),(.235,.68),(.235,.96),(.21,1.0),(.001,1.0)]),None,C_['plum'],'gloss','cap'),(turn([(.197,-.62),(.197,.10)]),None,C_['cream'],'x','lab')];o['tube']=spr(tb,camera(0,8,185,(0,0,0)),120,400)
    # rack that stands in front of the tube
    rk=[(cat(rbox(-.80,.80,-1.12,-1.02,-.30,.34,.03,3),*[rbox(s*.74-.05,s*.74+.05,-1.05,-.38,-.26,.30,.03,3) for s in(-1,1)]),None,C_['teal'],'gloss','rk'),(cat(rbox(-.80,-.25,-.50,-.40,-.28,.32,.02,3),rbox(.25,.80,-.50,-.40,-.28,.32,.02,3),rbox(-.3,.3,-.50,-.40,.24,.32,.02,3)),None,C_['teal'],'gloss','rk2')];o['rack']=spr(rk,camera(0,8,185,(0,0,0)),310,460)
    # tap : spout with a wheel that is turned
    def tap(a):
        w=[mv(trimesh.creation.torus(.30,.045,40,14),rot(0,0,0),(0,0,0))]+[cyl((0,0,0),(.30*np.cos(q),.30*np.sin(q),0),.030,10) for q in np.arange(5)*2*np.pi/5+np.radians(a)]+[ball((0,0,.02),(.085,.085,.06))];wh=cat(*w)
        k=[cyl((.30*np.cos(np.radians(a+90)),.30*np.sin(np.radians(a+90)),0),(.30*np.cos(np.radians(a+90)),.30*np.sin(np.radians(a+90)),.13),.035,12)]
        sp=[(-.75,.0,0),(-.2,.0,0),(.25,0,0),(.46,-.05,0),(.56,-.18,0),(.58,-.36,0)];S=cat(*[cyl(a_,b_,.115,20) for a_,b_ in zip(sp,sp[1:])],*[ball(p,(.115,)*3) for p in sp[1:-1]],cyl((.58,-.34,0),(.58,-.42,0),.14,22),cyl((-.10,0,0),(-.10,.30,.12),.07,16),cyl((-.78,0,0),(-.70,0,0),.17,22))
        return [(S,None,C_['brass'],'gloss','sp'),(mv(cat(wh,*k),rot(-24,0,0),(-.10,.42,.16)),None,C_['red'],'gloss','wh')]
    o['tap']=[spr(tap(a),camera(-14,8,78,(-.05,.10,0)),130,110) for a in np.arange(0,72,9)]
    # beacon, paracetamol tablet, small blister
    bc=[(cat(turn([(.001,-.30),(.52,-.30),(.54,-.26),(.54,-.08),(.46,-.02),(.001,-.02)])),None,C_['iron'],'gloss','bs'),(turn([(.40,-.02),(.40,.34),(.36,.52),(.24,.66),(.10,.72),(.001,.73)]),None,C_['red'],'gloss','dome')];o['beacon']=spr(bc,camera(0,10,120,(0,.2,0)),160,160)
    tbm=turn([(.001,-.16),(.80,-.16),(.95,-.11),(1.0,0),(.95,.11),(.80,.16),(.001,.17)],n=64);o['para']=[spr([(mv(tbm,rot(a,0,0)),None,C_['white'],'gloss','t'),(mv(BX(-.80,.80,.165,.172,-.022,.022),rot(a,0,0)),None,C_['iron'],'x','ln')],camera(0,20,70,(0,0,0)),160,160) for a in(70,)]
    o['pill']=[spr([(mv(tbm,rot(b,0,c)),None,C_['pink'],'gloss','t'),(mv(BX(-.80,.80,.165,.172,-.03,.03),rot(b,0,c)),None,C_['red'],'x','ln')],camera(0,20,s,(0,0,0)),int(s*2.3),int(s*2.3)) for s in(14,30) for b,c in((70,0),(50,40),(30,80),(60,130))]
    sv('props',o);L=[o['loz'][0],o['loz'][2],o['loz'][8],*o['box'],o['boxd'],o['tin'],o['phone'],o['phoneb'],o['tube'],o['rack'],o['tap'][0],o['tap'][4],o['beacon'],o['para'][0],o['pill'][0],o['pill'][5],o['lozd'][0],o['lozd'][2]];h=460;c=[];
    for q in L:a=np.full((h,q['m'].shape[1]+4,3),(60,70,90),np.uint8);a[:q['m'].shape[0],:q['m'].shape[1]][q['m']]=q['im'][q['m']];c.append(a)
    A=np.concatenate(c,1);n=A.shape[1]//2+1;A=np.concatenate([A[:,:n],np.pad(A[:,n:],((0,0),(0,2*n-A.shape[1]),(0,0)))],0);out('props',A)
if __name__=='__main__':
    for k in [a for a in sys.argv[1:] if a!='test']:globals()['b_'+k]()
