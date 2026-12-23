"""emergency entrance at night: canopy, sliding doors that open, bright corridor"""
import sys;sys.path.insert(0,'/home/claude/px/vid/yellowlunch')
from bedr import *
import geo as GG
WAL=hx('0a0e22 121a38 1c2850 28386a 384c86 4c64a2 6680bc 86a0d2 aac0e4 d0def2 f4f8fe');RED_=hx('2a040c 50081a 7c1024 a81c2e cc3038 e4504a f27a68 faa690 fdd0be ffece2 ffffff');STE=GG.Q['steel'];FLO=hx('0c0c1c 16182e 222644 30365a 424a72 58628a 727ea2 92a0ba b6c2d4 d8e0ea f6fafc');WHI=hx('343a56 50587a 70799a 919ab6 aeb6cc c8cede dce0ea ebeef4 f7f8fb ffffff ffffff');GLS=hx('0a2434 123a50 1c546e 2a708c 3e8ea8 5aacc0 80c6d4 a8dce4 cceef0 e8f8f8 ffffff');MINT=GG.Q['mint']
def scene(k):
    P=[(BX(-3,3,-.95,-.90,-3.2,3),None,FLO,'floor','floor')]
    P.append((cat(BX(-3,-.62,-.9,3,-.5,-.4),BX(.62,3,-.9,3,-.5,-.4),BX(-.62,.62,1.0,3,-.5,-.4)),None,WAL,'brick' if 0 else 'wall','wall'))
    P.append((cat(BX(-1.25,1.25,1.02,1.50,-.4,.75)),None,RED_,'gloss','canopy'));P.append((cat(BX(-1.27,1.27,.98,1.03,-.4,.78),BX(-1.27,1.27,1.49,1.54,-.4,.78)),None,WHI,'x','trim'));P.append((cat(*[cyl((x,-.9,.62),(x,1.0,.62),.045,18) for x in(-1.12,1.12)]),None,STE,'gloss','post'))
    P.append((cat(BX(-.68,-.60,-.9,1.02,-.42,-.34),BX(.60,.68,-.9,1.02,-.42,-.34),BX(-.68,.68,.92,1.02,-.42,-.32)),None,STE,'gloss','frame'))
    # leaves slide apart
    o=.56*k
    for s in(-1,1):
        a,b=(-.60-o,-.0-o) if s<0 else(o,.60+o);P.append((cat(BX(a,a+.05,-.88,.92,-.44,-.40),BX(b-.05,b,-.88,.92,-.44,-.40),BX(a,b,-.88,-.78,-.44,-.40),BX(a,b,.84,.92,-.44,-.40),BX(a,b,-.02,.02,-.44,-.40)),None,STE,'gloss','leaf%d'%s));P.append((BX(a+.05,b-.05,-.78,.84,-.43,-.42),None,GLS,'gloss','glass%d'%s))
    # corridor
    P.append((cat(BX(-.9,-.62,-.9,1.2,-3.,-.5),BX(.62,.9,-.9,1.2,-3.,-.5),BX(-.9,.9,-.9,1.2,-3.1,-3.)),None,WHI,'x','in'));P.append((cat(BX(-.62,-.60,-.35,-.25,-3.,-.5),BX(.60,.62,-.35,-.25,-3.,-.5)),None,MINT,'x','rail'));P.append((BX(-.9,.9,1.0,1.02,-3.,-.5),None,WHI,'flatc','ceil'));P.append((cat(*[BX(-.25,.25,.985,1.0,z,z+.3) for z in(-2.6,-1.9,-1.2)]),None,WHI,'flatc','lamp'))
    P.append((cat(BX(-.22,.22,-.9,.6,-3.,-2.97)),None,MINT,'x','door2'));P.append((cat(*[BX(-.07,.07,-.899,-.895,z,z+.45) for z in(-2.8,-2.0,-1.2,-.3,.5,1.3)]),None,RED_,'flatc','line'))
    for s in(-1,1):P.append((RM.lathe([(.001,0),(.16,0),(.20,.34),(.17,.34),(.001,.30)],28,None,(s*1.02,-.9,-.15)),None,STE,'x','pot%d'%s));r=np.random.default_rng(4+s);P.append((cat(*[ball((s*1.02+r.normal(0,.09),-.40+r.normal(0,.10),-.15+r.normal(0,.08)),(.08,.08,.08)) for _ in range(26)]),None,P2['leaf'],'x','bush%d'%s))
    return P
import room as RM
CAM=camera(-9,7,168,(.0,.30,0));PL=[((0,.75,-1.4),1.7,.45),((0,.95,.2),1.1,.3),((-1.6,2.4,2.4),2.2,.3)]
if __name__=='__main__':
    o=[]
    for k in(0,.33,.66,1.):
        d=render(scene(k),CAM,aon=10,aol=.35,edge=.03,pls=PL);e=d['e'];nm=np.array(d['names']+['']);p=nm[d['pid']];a=np.zeros(d['m'].shape+(3,))
        L0,L1,L2=[np.minimum(x*g,1.3) for x,g in zip(d['PL'],(1.8,1.6,1.3))];a=pal_(d,.12+.62*d['v']+.22*np.minimum(L0+L1,1))*(np.array((.30,.34,.58))+q8(L0)*np.array((.75,.86,.80))+q8(L1)*np.array((.8,.55,.45))+q8(L2)*np.array((.30,.34,.52)))
        ins=np.isin(p,['in','rail','ceil','lamp','door2'])|((p=='floor')&(d['X'][...,2]<-.5));b=pal_(d,.35+.62*d['v'])*np.array((1.0,1.06,1.02));a[ins]=b[ins];a[(p=='lamp')]=(255,255,240);a[e]=a[e]*.12+np.array([8,6,18]);g=np.char.startswith(p.astype(str),'glass')&~e;a[g]=a[g]*.55+np.array([150,214,214])*.45
        o.append(dict(im=np.clip(a,0,255).astype(np.uint8),sky=~d['m']))
    q=proj(CAM,np.array([(-1.25,1.50,.75),(1.25,1.50,.75),(1.25,1.02,.75),(-1.25,1.02,.75)]))[:,:2].tolist();pickle.dump(dict(fr=o,sign=q),open(A_+'hosp.pkl','wb'));cv2.imwrite('/home/claude/px/vid/yellowlunch/t/hosp.png',np.concatenate([x['im'] for x in o],1)[...,::-1]);print(q)
