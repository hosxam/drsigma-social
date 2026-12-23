"""our own set: a small kitchen with a fridge, a kitchen table with three stacks of coins, a cut-open town house"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/smokealarm']
from room import *
OUT='/home/claude/px/vid/rentpaid/a/'
K=dict(P2);K.update(
 tile=hx('2a0c0a 46180f 662a18 863e22 a4552f be6e40 d48a56 e6a873 f2c598 fae0c2 fff4e4'),
 olive=hx('0c140c 172415 243820 344e2c 46663a 5c7e4a 76965e 94ae78 b4c698 d2dcba eef2de'),
 enam=hx('2c3c40 445a5c 5e7876 7a9690 98b0a6 b4c6ba ccd8ca e0e6da f0f2ea fafaf6 ffffff'),
 ice=hx('3a4c5c 566c7c 74909c 94b0b8 b2cad0 cadee2 dcecee ecf6f6 f8fcfc ffffff ffffff'),
 steel=hx('141a28 222a3c 343e52 4a566c 647086 808c9e 9ea8b6 bac2cc d4dae0 eaeef0 ffffff'),
 red=hx('24040a 40080e 640e14 8c181c b02824 cc4030 e06044 ee8864 f8b290 fcd6be fff2e8'),
 gold=hx('3a1c02 603406 8a500a b27212 d0941e e6b436 f4ce5a fce288 fff0b8 fffae0 ffffff'),
 soil=hx('0c0608 180c0c 261412 361e18 48291f 5c3728 714734 8a5a44 a47258 be9074 d8b498'))
def cam_(y,p,s,c):return camera(y,p,s,c)
# ---------------------------------------------- fridge
FX,FW,FY0,FH,FZ,FDp=0.,.36,0.,1.62,0.,.60       # x centre, half width, floor, height, front z, depth
def fridge(a):
    P=[];A=lambda m,p,s,n:P.append((m,None,p,s,n));T=.045;x0,x1=FX-FW,FX+FW;zb=FZ-FDp;y0=.10;y1=FY0+FH
    A(cat(BX(x0,x0+T,y0,y1,zb,FZ),BX(x1-T,x1,y0,y1,zb,FZ),BX(x0,x1,y1-T,y1,zb,FZ),BX(x0,x1,y0,y0+T,zb,FZ),BX(x0,x1,1.16,1.16+T,zb,FZ)),K['olive'],'gloss','fr_shell')
    A(cat(BX(x0+T,x0+T+.008,y0+T,y1-T,zb,FZ-.01),BX(x1-T-.008,x1-T,y0+T,y1-T,zb,FZ-.01),BX(x0+T,x1-T,y0+T,y1-T,zb,zb+.02),BX(x0+T,x1-T,y0+T,y0+T+.01,zb,FZ-.01),BX(x0+T,x1-T,y1-T-.01,y1-T,zb,FZ-.01),BX(x0+T,x1-T,1.15,1.16,zb,FZ-.01)),K['ice'],'x','fr_in')
    sh=[]
    for y in(.42,.68,.92):
        sh+=[cyl((x0+T,y,z),(x1-T,y,z),.005) for z in np.linspace(zb+.06,FZ-.05,9)];sh.append(cyl((x0+T,y,FZ-.04),(x1-T,y,FZ-.04),.010))
    A(cat(*sh),K['steel'],'gloss','fr_rack')
    A(cat(BX(x0+T+.02,x1-T-.02,.16,.34,FZ-.06,FZ-.05),BX(x0+T+.02,x1-T-.02,.33,.345,FZ-.40,FZ-.05)),K['ice'],'gloss','fr_drawer')
    A(cat(*[BX(FX+s*.28-.03,FX+s*.28+.03,.0,.10,z-.03,z+.03) for s in(-1,1) for z in(-.06,-.5)]),K['dark'],'x','fr_feet')
    A(ball((FX,1.135,zb+.10),(.05,.016,.03)),K['gold'],'x','fr_bulb')
    # doors: small freezer door stays shut, the big one swings on the right hinge
    def door(ya,yb,ang):
        D=[];th=.055
        D.append((rbox(x0,x1,ya,yb,.004,th,.022,4),K['olive'],'gloss','fr_door'))
        D.append((BX(x0+.05,x1-.05,ya+.05,yb-.05,-.004,.006),K['ice'],'x','fr_din'))
        D.append((cat(cyl((x0+.06,yb-.34 if yb-ya>.6 else ya+.07,th+.030),(x0+.06,yb-.08 if yb-ya>.6 else yb-.08,th+.030),.012),*[cyl((x0+.06,q,th-.005),(x0+.06,q,th+.030),.009) for q in((yb-.32,yb-.10) if yb-ya>.6 else (ya+.09,yb-.10))]),K['steel'],'gloss','fr_handle'))
        if yb-ya>.6:D.append((cat(BX(x0+.07,x1-.07,ya+.20,ya+.215,-.10,.0),BX(x0+.07,x1-.07,ya+.215,ya+.27,-.10,-.092),BX(x0+.07,x1-.07,ya+.55,ya+.565,-.10,.0),BX(x0+.07,x1-.07,ya+.565,ya+.62,-.10,-.092)),K['ice'],'x','fr_bins'))
        R_=rot(0,ang,0);h=np.array([x1,0,0.]);
        for m,p,s,n in D:v=(np.asarray(m.vertices)-h)@R_.T+h+[0,0,FZ+.002];P.append((trimesh.Trimesh(v,m.faces,process=False),None,p,s,n))
    door(.11,1.155,a);door(1.175,FH-.005,0);return P
def kitchen():
    P=[];A=lambda m,p,s,n:P.append((m,None,p,s,n));zb=-.64
    A(BX(-3,3,-.05,3.2,zb-.05,zb),K['tile'],'wall','wall')
    g=[];r=np.random.default_rng(4)
    for i in range(-14,15):
        for j in range(5,11):g.append(rbox(i*.15+.004,i*.15+.146,j*.15+.004,j*.15+.146,zb,zb+.012,.006,2))
    A(cat(*g),K['cream'],'gloss','tiles')
    A(grid(lambda u,v:(lp(-3,3,u),0.,lp(-.7,3.2,v)),60,60),K['rust'],'floor','floor')
    # counter on the left, drying rack, kettle; window high on the right
    A(cat(rbox(-1.5,-.48,.08,.84,zb,-.06,.01,2)),K['teal'],'x','unit');A(cat(*[rbox(a,a+.30,.14,.78,-.06,-.045,.008,2) for a in(-1.46,-1.14,-.82)]),K['teal'],'gloss','udoor');A(cat(*[ball((a,.72,-.035),.014) for a in(-1.2,-.88,-.56)]),K['brass'],'gloss','kn')
    A(rbox(-1.52,-.44,.84,.885,zb,-.02,.010,2),K['plank'],'wood2','top')
    A(cat(lathe([(.001,0),(.085,0),(.092,.05),(.070,.15),(.030,.175),(.001,.18)],30,None,(-.72,.885,-.32)),ball((-.72,1.075,-.32),.014),cyl((-.64,.96,-.32),(-.56,1.03,-.32),.012)),K['red'],'gloss','kettle')
    A(cat(BX(-1.5,-.5,1.62,1.66,zb,zb+.22)),K['beam'],'wood3','shelf');A(cat(*[lathe([(.001,0),(.045,0),(.05,.11),(.045,.115),(.001,.115)],20,None,(x,1.66,zb+.11)) for x in(-.95,-.80,-.62)]),K['cream'],'gloss','mugs')
    A(cat(BX(.55,1.4,1.05,1.10,zb,zb+.05),BX(.55,1.4,1.85,1.90,zb,zb+.05),BX(.55,.60,1.05,1.9,zb,zb+.05),BX(.96,.99,1.1,1.85,zb,zb+.04)),K['white'],'x','wf');A(BX(.60,1.4,1.10,1.85,zb,zb+.006),K['dark'],'x','sky')
    A(cat(BX(-3,3,0,.09,zb,zb+.015)),K['beam'],'wood3','skirt')
    A(grid(lambda u,v:(lp(-.62,.62,u),.008+.003*np.sin(u*70)*np.sin(v*40),lp(.35,1.10,v)),50,50),K['teal'],'rug','rug')
    return P
CFR=cam_(-9,5,222,(.05,.93,-.2))
FB=(FX,1.08,-.33)
# ---------------------------------------------- table with three stacks
def table(n,pay=0):
    """n=(rent,skin,kidneys) coins"""
    P=[];A=lambda m,p,s,q:P.append((m,None,p,s,q))
    A(BX(-1.2,1.2,-.05,0,-1.2,1.2),K['plank'],'wood2','tab')
    A(grid(lambda u,v:(lp(-.40,.40,u),.002+.0015*np.sin(u*90)*np.sin(v*90),lp(-.52,.46,v)),40,40),K['plaid'],'cloth','mat')
    A(cat(*[BX(-.40,.40,.003,.006,z,z+.022) for z in(-.49,.41)],*[BX(x,x+.022,.003,.006,-.52,.46) for x in(-.37,.348)]),K['gold'],'cloth','hem')
    r=np.random.default_rng(6);co=[]
    for s,(x,k) in enumerate(zip((-.0,-.19,.19),n)):
        z=-.14 if s==0 else .14
        for i in range(k):
            q=lathe([(.001,0),(.057,0),(.060,.002),(.060,.0165),(.058,.0185),(.050,.0185),(.0488,.0172),(.001,.0172)],44,None,(x+r.normal(0,.0028),.006+i*.0208,z+r.normal(0,.0028)));co.append(flat(q))
        for _ in range(12-k):r.normal(0,1),r.normal(0,1)
    A(cat(*co),K['gold'],'gloss','coin')
    # tent cards
    for (x,z) in((0,.0),(-.19,.27),(.19,.27)):
        w=.105 if x==0 else .115;V=[(x-w,.004,z+.045),(x+w,.004,z+.045),(x+w,.082,z),(x-w,.082,z),(x-w,.004,z-.045),(x+w,.004,z-.045)];A(flat(trimesh.Trimesh(V,[[0,1,2],[0,2,3],[3,2,5],[3,5,4]],process=False)),K['white'],'x','card')
    # a cold glass of tea and a pencil
    A(cat(lathe([(.001,0),(.030,0),(.040,.10),(.036,.10),(.028,.008),(.001,.008)],28,None,(-.33,.004,-.34))),K['ice'],'gloss','glass');A(lathe([(.001,.07),(.035,.07),(.0345,.072),(.001,.072)],28,None,(-.33,.004,-.34)),K['red'],'gloss','tea')
    A(cyl((.20,.012,-.36),(.34,.012,-.22),.006,8),K['red'],'x','pencil')
    # pay packet, open and flat
    A(cat(BX(-.12,.12,.004,.010,-.46,-.30)),K['brass'],'x','packet');return P
CTB=cam_(-6,52,430,(.0,.03,.0))
# ---------------------------------------------- the house
HW=.86;Z0,Z1=-.62,0.;L0,L1,L2,L3=-.98,0.,.80,1.62;TT=.06
def sofa(x,y,z,w=.5,p='teal'):return (cat(rbox(x-w/2,x+w/2,y+.06,y+.20,z-.13,z+.13,.03,3),rbox(x-w/2,x+w/2,y+.14,y+.42,z-.18,z-.09,.03,3),rbox(x-w/2-.05,x-w/2+.03,y+.05,y+.29,z-.15,z+.13,.03,3),rbox(x+w/2-.03,x+w/2+.05,y+.05,y+.29,z-.15,z+.13,.03,3)),None,K[p],'cloth','sofa')
def house():
    P=[];A=lambda m,p,s,n:P.append((m,None,p,s,n));w=HW;T=TT
    A(cat(BX(-w-T,-w,L0,L3,Z0-T,Z1),BX(w,w+T,L0,L3,Z0-T,Z1),BX(-w,w,L2-T/2,L2,Z0,Z1),BX(-w,w,L1-T/2,L1,Z0,Z1),BX(-w-T,w+T,L3,L3+T,Z0-T,Z1+.02),BX(-T/2,T/2,L1,L2,Z0,Z1-.001),BX(-w-T,w+T,L0-T,L0,Z0-T,Z1)),K['cream'],'wall','shell')
    A(cat(BX(-w-T,w+T,L3+T,L3+T+.13,Z0-T,Z0-T+.05),BX(-w-T,-w-T+.05,L3+T,L3+T+.13,Z0-T,Z1),BX(w+T-.05,w+T,L3+T,L3+T+.13,Z0-T,Z1)),K['cream'],'wall','para')
    for a,b,y0,y1,c,n in((-w,w,L2,L3,K['must'],'w_rent'),(-w,-T/2,L1,L2-T/2,K['rust'],'w_skin'),(T/2,w,L1,L2-T/2,K['teal'],'w_kid'),(-w,w,L0,L1-T/2,K['red'],'w_cel')):A(BX(a,b,y0,y1,Z0-T,Z0),c,'brick' if n=='w_cel' else 'wall',n)
    A(cat(*[BX(a,b,y,y+.012,Z0,Z1-.01) for a,b,y in((-w,w,L2),(-w,-T/2,L1),(-w,w,L0))]),K['plank'],'wood2','fl');A(BX(T/2,w,L1,L1+.012,Z0,Z1-.01),K['white'],'floor','fl2')
    # rent room: desk with a monitor, lamp, plant, sofa, rug, curtains
    A(cat(BX(-.30,.30,L2+.30,L2+.33,Z0+.10,Z0+.40),*[BX(a-.015,a+.015,L2,L2+.30,Z0+b-.015,Z0+b+.015) for a in(-.27,.27) for b in(.13,.37)]),K['beam'],'wood3','desk')
    A(cat(rbox(-.24,.24,L2+.36,L2+.68,Z0+.18,Z0+.26,.02,3),BX(-.05,.05,L2+.33,L2+.37,Z0+.17,Z0+.27)),K['white'],'gloss','mon');A(BX(-.215,.215,L2+.385,L2+.655,Z0+.26,Z0+.264),K['dark'],'x','scr')
    P.append(sofa(-.58,L2,-.30,.30,'red'));A(lathe([(.001,0),(.06,0),(.075,.12),(.06,.12),(.001,.11)],20,None,(.62,L2+.01,-.36)),K['rust'],'x','pot');r=np.random.default_rng(3);lv=[]
    for i in range(16):
        a=r.uniform(0,6.28);q=r.uniform(.2,.36)
        def f(u,v,a=a,q=q):s=(v-.5)*.07*np.sin(np.pi*min(1,u*.95+.05));e=u*q;return(.62+e*.55*np.cos(a)-s*np.sin(a),L2+.12+.42*np.sin(u*2.0)*q/.3-.08*u*u,-.36+e*.55*np.sin(a)+s*np.cos(a))
        lv.append(grid(f,9,4))
    A(cat(*lv),K['leaf'],'x','leaf');A(cat(cyl((0,L3-.001,-.28),(0,L3-.10,-.28),.006),lathe([(.13,0),(.05,.09),(.001,.09)],28,None,(0,L3-.18,-.28))),K['brass'],'gloss','lamp1')
    # skin room: a radiator and an armchair, a bulb. kidneys room: basin with a tap
    A(cat(*[rbox(-.80+i*.062,-.80+i*.062+.050,L1+.08,L1+.36,Z0+.03,Z0+.10,.018,3) for i in range(6)],cyl((-.80,L1+.12,Z0+.06),(-.42,L1+.12,Z0+.06),.012),cyl((-.80,L1+.32,Z0+.06),(-.42,L1+.32,Z0+.06),.012)),K['white'],'gloss','radi')
    P.append(sofa(-.22,L1,-.30,.18,'must'))
    A(cat(lathe([(.001,0),(.05,0),(.035,.05),(.03,.26),(.10,.33),(.16,.40),(.165,.42),(.15,.42),(.09,.34),(.001,.33)],32,None,(.55,L1+.01,Z0+.20))),K['white'],'gloss','basin')
    A(cat(cyl((.55,L1+.43,Z0+.04),(.55,L1+.56,Z0+.04),.014),cyl((.55,L1+.56,Z0+.035),(.55,L1+.56,Z0+.18),.014),cyl((.55,L1+.56,Z0+.175),(.55,L1+.515,Z0+.175),.014),cyl((.52,L1+.585,Z0+.06),(.58,L1+.585,Z0+.06),.010)),K['steel'],'gloss','tap')
    for x in(-.45,.45):A(cat(cyl((x,L2-.03,-.28),(x,L2-.13,-.28),.005),lathe([(.085,0),(.03,.06),(.001,.06)],24,None,(x,L2-.18,-.28))),K['brass'],'gloss','lamp2')
    # cellar: shelves, coal, pipes going up
    A(cat(BX(-.82,-.50,L0+.30,L0+.33,Z0,Z0+.2),BX(-.82,-.50,L0+.56,L0+.59,Z0,Z0+.2),BX(-.84,-.82,L0,L0+.75,Z0,Z0+.2)),K['beam'],'wood3','csh');A(cat(*[lathe([(.001,0),(.035,0),(.038,.09),(.024,.115),(.001,.115)],16,None,(x,y,Z0+.10)) for x,y in((-.74,L0+.33),(-.64,L0+.33),(-.72,L0+.59),(-.60,L0+.59))]),K['olive'],'gloss','jars')
    A(cat(rbox(.50,.80,L0+.01,L0+.24,Z0+.05,Z0+.35,.01,2),rbox(.56,.76,L0+.24,L0+.42,Z0+.08,Z0+.30,.01,2)),K['plank'],'wood2','crate')
    A(cat(cyl((0,L0+.55,-.10),(0,L2+.18,-.10),.034),cyl((0,L1+.62,-.10),(-.62,L1+.62,-.10),.024),cyl((0,L1+.62,-.10),(.80,L1+.62,-.10),.024)),K['red'],'gloss','pipe')
    A(cat(*[lathe([(.040,-.012),(.052,-.012),(.052,.012),(.040,.012)],20,rot(0,0,90),(x,L1+.62,-.10)) for x in(-.12,.12)]),K['brass'],'gloss','collar')
    return P
VAL=[(-.20,L1+.62,-.06),(.20,L1+.62,-.06)]
CHO=cam_(-7,4,119,(.0,.40,-.2))
PLH=[((0,L3-.24,-.22),.75,.25),((-.45,L2-.24,-.22),.60,.25),((.45,L2-.24,-.22),.60,.25),((.0,L0+.45,.10),.60,.25)]
def lay(d,amb,lamps,gain):
    e=d['e'];b=pal_(d,d['v'])*np.array(amb);b[e]=(10,6,14);o=dict(n=np.clip(b,0,255).astype(np.uint8),m=d['m'],pid=d['pid'].astype(np.int8),names=d['names'],L=[])
    for L,c,g in zip(d['PL'],lamps,gain):
        L=L*g;a=pal_(d,.25+.60*d['v']+.22*np.minimum(L,1))*q8(np.minimum(L,1.25))*np.array(c);a[e]*=.12;o['L'].append(np.clip(a,0,255).astype(np.uint8))
    return o
WARM=(1.25,.95,.58);COLD=(.86,1.10,1.16)
if __name__=='__main__':
    t0=time.time();only=sys.argv[1:] or['fridge','table','house']
    if 'fridge' in only:
        o=[];ks=kitchen()
        for a in(0,14,42,75,104,118):
            d=render(ks+fridge(a),CFR,aon=14,aol=.30,edge=.018,pls=[(FB,.85,.18),((-.9,2.2,1.6),2.6,.15)]);L=lay(d,(.50,.52,.74),(COLD,WARM),(1.9 if a else 0,.85));nm=np.array(d['names']+['']);p=nm[d['pid']];L['in']=np.isin(p,['fr_in','fr_rack','fr_drawer','fr_bulb'])
            k=p=='sky';s=hx('1a1038 3a1c50 74305e b8505c ec8a58');Y=np.mgrid[0:520,0:300][0];q=s[np.clip(((Y-40)/42+BBt(520,300)*.9).astype(int),0,4)];L['n'][k]=q[k]
            for x in L['L']:x[k]=0
            o.append(L);print('fridge',a,round(time.time()-t0,1),flush=True)
        pickle.dump(o,open(OUT+'fridge.pkl','wb'));I=np.concatenate([np.clip(x['n']*.6+x['L'][0]*1.+x['L'][1]*.9*(i%2==0),0,255).astype(np.uint8) for i,x in enumerate(o)],1);cv2.imwrite(OUT+'../t/fridge.png',I[...,::-1])
    if 'table' in only:
        o=[]
        for n in((10,9,9),(10,7,7),(10,5,5),(10,3,3),(10,1,1)):
            d=render(table(n),CTB,aon=14,aol=.12,edge=.006,pls=[((-.45,.70,.55),.85,.18)]);L=lay(d,(.40,.38,.56),(WARM,),(1.25,));o.append(L);print('table',n,round(time.time()-t0,1),flush=True)
        o[0]['pt']={k:[tuple(float(a) for a in proj(CTB,np.array(q))[:2]) for q in v] for k,v in dict(card=[(0,.043,.0225),(-.19,.043,.2925),(.19,.043,.2925)],stack=[(0,.10,-.14),(-.19,.10,.14),(.19,.10,.14)],pay=[(0,.01,-.38)]).items()};print(o[0]['pt'])
        pickle.dump(o,open(OUT+'table.pkl','wb'));cv2.imwrite(OUT+'../t/table.png',np.concatenate([np.clip(x['n']*1.+x['L'][0]*1.,0,255).astype(np.uint8) for x in o[::2]],1)[...,::-1])
    if 'house' in only:
        d=render(house(),CHO,aon=18,aol=.30,edge=.022,pls=PLH);L=lay(d,(.36,.38,.62),(WARM,WARM,WARM,(1.3,.52,.36)),(1.7,1.7,1.7,1.5))
        L['pt']={k:tuple(float(a) for a in proj(CHO,np.array(q,float))[:2]) for k,q in dict(scr=(0,L2+.52,Z0+.264),skin=(-.45,L1+.4,-.3),kid=(.45,L1+.4,-.3),heart=(0,L0+.40,-.1),v0=VAL[0],v1=VAL[1],pb=(0,L0+.55,-.1),pt=(0,L2+.18,-.1),pl=(-.62,L1+.62,-.1),pr=(.80,L1+.62,-.1),pj=(0,L1+.62,-.1),g=(0,L1-.03,0),tap=(.55,L1+.50,Z0+.175),sL=(-.45,L2-.1,0),sR=(.45,L2-.1,0),sT=(0,L3,.0)).items()};print(L['pt'],round(time.time()-t0,1))
        pickle.dump(L,open(OUT+'house.pkl','wb'));f=np.clip(L['n'].astype(int)+sum(x.astype(int) for x in L['L']),0,255).astype(np.uint8);cv2.imwrite(OUT+'../t/house.png',np.concatenate([L['n'],f],1)[...,::-1])
