"""a quiet house at night, cut open like a doll house. Four cameras on one model"""
from room import *
WX=1.30;D0,D1=-.95,0.;G0,G1,G2=-1.15,-.05,1.05;PK=2.05;CXL,CXR=-.40,.40
PH=dict(brick=hx('1a0810 30101a 4a1c22 66282a 823a34 9e5042 b86a54 d08a70 e2ae94 f0d0bc fcf0e4'),roof=hx('080c1c 10182e 1a2644 26365c 344a78 466094 5c7aac 7c98c4 a2b8d8 ccd8ea f2f6fc'),grass=hx('04120e 08201a 0e3228 164638 205c48 2e765c 449274 66ae90 92c8b0 c0e0d0 ecf8f2'),
 rose=hx('240c1c 3c162c 5a243e 7a3650 984c64 b4687c ca8894 deaab0 ecc8ca f6e2e2 fffafa'),lav=hx('100c24 1c1638 2c2450 3e346a 524684 685c9c 8274b2 9e92c8 beb6dc dcd6ee f8f6fe'),mint=hx('08201e 10322e 1a4842 266058 367a6e 4c9486 68ac9c 8cc4b4 b2dacc d6ece4 f6fcf8'),steel=hx('141a28 222a3c 343e52 4a566c 647086 808c9e 9ea8b6 bac2cc d4dae0 eaeef0 ffffff'))
ALH=np.array([.0,G2-.02,-.44])
def tri(z0,z1,y0,y1,x0,x1,over=0.):
    V=[(x0,y0,z0),(x1,y0,z0),((x0+x1)/2,y1,z0),(x0,y0,z1),(x1,y0,z1),((x0+x1)/2,y1,z1)];return flat(trimesh.Trimesh(V,[[0,2,1],[3,4,5],[0,3,5],[0,5,2],[1,2,5],[1,5,4],[0,1,4],[0,4,3]],process=False))
def slab(a,b,t,z0,z1):
    a=np.array(a);b=np.array(b);n=np.array([-(b-a)[1],(b-a)[0]]);n=n/np.linalg.norm(n)*t;q=[a,b,b+n,a+n];V=[(p[0],p[1],z) for z in(z0,z1) for p in q];return flat(trimesh.convex.convex_hull(np.array(V)))
def win(x,y,w,h,z=D0):
    return cat(BX(x-w-.03,x+w+.03,y-h-.03,y-h,z,z+.04),BX(x-w-.03,x+w+.03,y+h,y+h+.03,z,z+.04),BX(x-w-.03,x-w,y-h,y+h,z,z+.04),BX(x+w,x+w+.03,y-h,y+h,z,z+.04),BX(x-.01,x+.01,y-h,y+h,z,z+.03),BX(x-w,x+w,y-.01,y+.01,z,z+.03)),BX(x-w,x+w,y-h,y+h,z,z+.008)
def model():
    P=[];A=lambda m,p,s,n:P.append((m,None,p,s,n));T=.07;wx=WX
    # shell: cut faces are pale
    A(cat(BX(-wx-T,-wx,G0,G2,D0-T,D1),BX(wx,wx+T,G0,G2,D0-T,D1),BX(-wx,wx,G1-T/2,G1,D0,D1),BX(-wx-T,wx+T,G2,G2+T*.7,D0-T,D1),BX(CXL-T/2,CXL,G0,G2,D0,D1-.001),BX(CXR,CXR+T/2,G0,G2,D0,D1-.001),BX(-wx-T,wx+T,G0-T,G0,D0-T,D1)),P2['cream'],'wall','shell')
    for (a,b,y0,y1,c,n) in((-wx,CXL-T/2,G0,G1-T/2,PH['mint'],'w1'),(CXR+T/2,wx,G0,G1-T/2,P2['must'],'w2'),(-wx,CXL-T/2,G1,G2,PH['lav'],'w3'),(CXR+T/2,wx,G1,G2,PH['rose'],'w4'),(CXL,CXR,G0,G2,P2['wall'],'w5')):A(BX(a,b,y0,y1,D0-T,D0),c,'wall',n)
    A(cat(*[BX(a,b,y,y+.012,D0,D1-.01) for a,b,y in((-wx,CXL-T/2,G0),(CXR+T/2,wx,G0),(-wx,CXL-T/2,G1),(CXR+T/2,wx,G1),(CXL,CXR,G0))]),P2['plank'],'wood2','fl')
    # stairwell: stairs climb to a landing at the back
    A(cat(*[BX(CXL+.05+i*.068,CXL+.05+(i+1)*.068+.01,G0+.012,G0+.10*(i+1),D0+.05,D0+.42) for i in range(10)]),P2['beam'],'wood3','stairs')
    A(cat(BX(CXL,CXR,G1-T/2,G1+.012,D0+.45,D1-.01),),P2['plank'],'wood2','landing')
    A(cat(*[cyl((x,G1,D0+.47),(x,G1+.24,D0+.47),.010) for x in np.linspace(CXL+.04,CXR-.04,8)],cyl((CXL,G1+.25,D0+.47),(CXR,G1+.25,D0+.47),.016)),P2['white'],'x','rail')
    # roof
    rf=[slab((-wx-.22,G2-.02),(0,PK),.07,D0-.12,D1+.05),slab((0,PK),(wx+.22,G2-.02),.07,D0-.12,D1+.05)];A(cat(*rf),PH['roof'],'x','roof')
    A(tri(D0-.06,D0,G2+.05,PK-.02,-wx,wx),P2['beam'],'wood3','gable');rl=[]
    for s in(-1,1):
        for i in range(12):
            k=i/12.;x=s*(wx+.22)*(1-k);y=lp(G2-.02,PK,k);rl.append(BX(x-.03,x+.03,y+.055,y+.10,D0-.12,D1+.055))
    A(cat(*rl),PH['roof'],'x','tiles')
    A(cat(BX(.62,.86,G2+.45,PK+.18,-.72,-.50),BX(.59,.89,PK+.18,PK+.24,-.75,-.47)),PH['brick'],'x','chim')
    # attic: boxes, a trunk
    A(cat(rbox(-.62,-.30,G2+.05,G2+.27,-.60,-.30,.01,2),rbox(-.26,-.05,G2+.05,G2+.20,-.55,-.30,.01,2),rbox(-.50,-.32,G2+.27,G2+.40,-.55,-.35,.01,2)),P2['must'],'x','boxes');A(rbox(.16,.52,G2+.05,G2+.26,-.55,-.28,.03,3),P2['rust'],'x','trunk')
    # living room, ground left: cold fireplace, chair, picture
    fx=-.86;A(cat(BX(fx-.26,fx-.15,G0,G0+.52,D0,D0+.20),BX(fx+.15,fx+.26,G0,G0+.52,D0,D0+.20),BX(fx-.26,fx+.26,G0+.36,G0+.52,D0,D0+.20),BX(fx-.18,fx+.18,G0+.52,G1-T/2,D0,D0+.12)),PH['brick'],'brick','fire');A(BX(fx-.15,fx+.15,G0+.01,G0+.36,D0,D0+.02),P2['dark'],'x','hearth');A(BX(fx-.31,fx+.31,G0+.52,G0+.56,D0,D0+.24),P2['beam'],'wood3','mantel')
    A(cat(cyl((fx-.11,G0+.045,D0+.12),(fx+.11,G0+.045,D0+.12),.030),cyl((fx-.10,G0+.045,D0+.055),(fx+.10,G0+.045,D0+.055),.028),cyl((fx-.09,G0+.098,D0+.07),(fx+.08,G0+.095,D0+.11),.028)),P2['beam'],'wood3','logs')
    A(cat(*[cyl((fx+a,G0+.01,D0+.17),(fx+a,G0+.10,D0+.17),.006) for a in(-.12,.12)],cyl((fx-.13,G0+.06,D0+.17),(fx+.13,G0+.06,D0+.17),.006)),PH['steel'],'gloss','grate')
    A(cat(BX(fx-.12,fx+.12,G0+.66,G0+.88,D0+.12,D0+.135)),P2['brass'],'x','pic');A(BX(fx-.10,fx+.10,G0+.68,G0+.86,D0+.135,D0+.14),P2['teal'],'x','picin');A(cat(ball((fx+.20,G0+.62,D0+.12),(.035,.05,.03)),ball((fx-.21,G0+.60,D0+.12),(.028,.035,.028))),P2['rust'],'gloss','vase')
    ax,az=-.56,-.24;A(cat(rbox(ax-.13,ax+.13,G0+.10,G0+.22,az-.13,az+.13,.03,3),rbox(ax+.09,ax+.16,G0+.10,G0+.52,az-.14,az+.14,.03,3),rbox(ax-.14,ax+.12,G0+.20,G0+.31,az-.17,az-.11,.025,3),rbox(ax-.14,ax+.12,G0+.20,G0+.31,az+.11,az+.17,.025,3)),P2['teal'],'cloth','chair')
    A(grid(lambda u,v:(lp(-1.18,-.70,u),G0+.018+.002*np.sin(u*60),lp(-.60,-.10,v)),30,30),P2['rust'],'rug','rug')
    # kitchen, ground right: cold stove with a pot
    kx=.80;A(cat(BX(.46,kx-.19,G0,G0+.42,D0,D0+.32),BX(kx+.19,wx,G0,G0+.42,D0,D0+.32),BX(.46,kx-.19,G0+.70,G0+.98,D0,D0+.17),BX(kx+.19,wx,G0+.70,G0+.98,D0,D0+.17)),P2['teal'],'x','units');A(cat(BX(.45,kx-.185,G0+.42,G0+.45,D0,D0+.34),BX(kx+.185,wx,G0+.42,G0+.45,D0,D0+.34)),P2['cream'],'x','top')
    A(cat(rbox(kx-.18,kx+.18,G0,G0+.44,D0,D0+.33,.012,2),BX(kx-.18,kx+.18,G0+.44,G0+.55,D0,D0+.03)),P2['white'],'gloss','stove');A(BX(kx-.13,kx+.13,G0+.08,G0+.29,D0+.33,D0+.336),P2['dark'],'gloss','oven');A(cyl((kx-.13,G0+.325,D0+.35),(kx+.13,G0+.325,D0+.35),.008),PH['steel'],'gloss','ohand')
    A(cat(*[cyl((kx+a,G0+.38,D0+.325),(kx+a,G0+.38,D0+.345),.017) for a in(-.12,-.04,.04,.12)]),PH['steel'],'gloss','dials');A(cat(*[lathe([(.052,0),(.052,.012),(.040,.012),(.040,0)],20,None,(kx+a,G0+.44,D0+b)) for a in(-.085,.085) for b in(.10,.235)]),P2['dark'],'gloss','rings')
    A(cat(lathe([(.001,.0),(.062,0),(.066,.09),(.060,.09),(.001,.095)],28,None,(kx-.085,G0+.452,D0+.235)),cyl((kx-.15,G0+.53,D0+.235),(kx-.22,G0+.535,D0+.235),.010),ball((kx-.085,G0+.555,D0+.235),.012)),P2['rust'],'gloss','pot')
    A(BX(kx-.15,kx+.15,G0+.74,G0+.80,D0,D0+.24),PH['steel'],'gloss','hood');A(BX(kx-.07,kx+.07,G0+.80,G1-T/2,D0,D0+.14),PH['steel'],'gloss','flue');A(cat(*[cyl((wx-.24+a,G0+.62-.0,D0+.02),(wx-.24+a,G0+.50,D0+.03),.012) for a in(0,.05,.10)]),PH['steel'],'gloss','utens')
    # bedroom upstairs left, study right
    A(cat(rbox(-1.22,-.60,G1+.12,G1+.22,D0+.06,D0+.46,.03,3)),P2['white'],'x','bmat');A(cat(rbox(-1.26,-1.20,G1,G1+.48,D0+.04,D0+.48,.012,2),rbox(-.62,-.57,G1,G1+.28,D0+.04,D0+.48,.012,2),BX(-1.2,-.6,G1+.05,G1+.13,D0+.06,D0+.46)),P2['beam'],'wood3','bfr')
    A(rbox(-1.02,-.60,G1+.20,G1+.255,D0+.03,D0+.49,.022,3),P2['must'],'cloth','bq');A(rbox(-1.19,-1.05,G1+.21,G1+.28,D0+.12,D0+.40,.03,3),P2['cream'],'cloth','bp')
    A(cat(BX(.62,1.18,G1+.34,G1+.37,D0+.02,D0+.32),*[BX(a-.015,a+.015,G1,G1+.34,D0+b-.015,D0+b+.015) for a in(.64,1.16) for b in(.05,.29)]),P2['beam'],'wood3','desk');r=np.random.default_rng(8);x=.66
    for i in range(9):
        w=r.uniform(.022,.04);A(BX(x,x+w,G1+.37,G1+.37+r.uniform(.12,.2),D0+.06,D0+.18),[P2['rust'],P2['teal'],P2['must'],PH['lav']][i%4],'x','bk');x+=w+.003
    A(cat(rbox(.80,1.0,G1+.18,G1+.215,D0+.36,D0+.56,.01,2),*[BX(.81+a,.83+a,G1,G1+.18,D0+.37+b,D0+.39+b) for a in(0,.16) for b in(0,.16)],BX(.80,1.0,G1+.215,G1+.44,D0+.55,D0+.565)),P2['plank'],'wood2','stool')
    for i,(x,y,w,h) in enumerate(((-.62,G1+.70,.14,.17),(.86,G1+.76,.17,.15),(1.13,G0+.0,.0,.0))[:2]):a,b=win(x,y,w,h);A(a,P2['white'],'x','wf');A(b,P2['teal'],'x','wsky')
    a,b=win(0,G1+.62,.13,.20);A(a,P2['white'],'x','wf');A(b,P2['teal'],'x','wsky')
    A(cat(BX(-wx,CXL-T/2,G1,G1+.06,D0,D0+.012)),P2['white'],'x','sk')
    # ground, path, trees
    A(grid(lambda u,v:(lp(-3,3,u),G0-T-.02+.02*np.sin(u*23+v*9)-.06*abs(u-.5),lp(-3.2,9.,v)),70,80),PH['grass'],'cloth','grass')
    for (tx,tz,s) in((-2.0,-1.7,1.15),(1.95,-1.9,1.35),(2.15,-.7,.7)):
        A(cyl((tx,G0-.1,tz),(tx,G0+.5*s,tz),.05*s),P2['beam'],'x','trunk_');A(cat(*[lathe([(.42*s*(1-i*.24),0),(.02,.62*s)],14,None,(tx,G0+(.32+i*.38)*s,tz)) for i in range(4)]),PH['grass'],'cloth','tree')
    P.extend(alarm(ALH,(0,-1,.0),.085));return P
CH=camera(-13,11,84,(.0,.42,-.4));CK=camera(-14,15,300,(.80,-.66,-.7));CF=camera(12,13,290,(-.86,-.64,-.7));CA=camera(-16,-34,345,(.0,.86,-.45))
LAH=ALH+np.array([0,-.12,.03])
PLH=[((-1.4,2.6,2.6),4.2,.10),(tuple(LAH),.85,.12)]
