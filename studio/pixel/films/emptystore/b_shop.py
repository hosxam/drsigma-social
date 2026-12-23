from lib import *
# metres. floor y=0, back wall z=-.55 ; shelves left, door right
ZB=-.55;SY=(1.02,1.38,1.74,2.10);SX0,SX1=-.80,.22;DX0,DX1,DY=.33,.80,1.86
CS=cam_(-5,7,172,(.03,1.33,-.2))
def shop(ang):
    P=[];A=lambda m,p,s,n:P.append((m,None,p,s,n))
    A(cat(BX(-3,DX0,0,3.4,ZB-.10,ZB),BX(DX1,3,0,3.4,ZB-.10,ZB),BX(DX0,DX1,DY,3.4,ZB-.10,ZB)),B['plaster'],'wall','wall')
    A(cat(BX(-3,DX0-.06,0,.86,ZB,ZB+.012),BX(DX1+.06,3,0,.86,ZB,ZB+.012)),B['green'],'x','dado')
    A(cat(BX(-3,DX0-.06,.86,.90,ZB,ZB+.03),BX(DX1+.06,3,.86,.90,ZB,ZB+.03)),B['oak'],'wood3','rail')
    A(BX(-3,3,-.05,0,-2.4,2),B['brick'],'floor','floor')
    # shelves with brackets, back boards and price rail
    A(cat(*[rbox(SX0,SX1,y-.035,y,ZB,ZB+.24,.008,2) for y in SY]),B['oak'],'wood3','shelf')
    A(cat(*[BX(SX0-.03,SX0,.95,SY[-1]+.38,ZB,ZB+.22),BX(SX1,SX1+.03,.95,SY[-1]+.38,ZB,ZB+.22)],rbox(SX0-.05,SX1+.05,SY[-1]+.38,SY[-1]+.43,ZB,ZB+.26,.01,2)),B['oak'],'wood3','side')
    A(BX(SX0,SX1,.97,SY[-1]+.38,ZB,ZB+.015),B['honey'],'wood2','back')
    # door frame, the dark room behind
    A(cat(BX(DX0-.06,DX0,0,DY+.06,ZB-.10,ZB+.03),BX(DX1,DX1+.06,0,DY+.06,ZB-.10,ZB+.03),BX(DX0-.06,DX1+.06,DY,DY+.06,ZB-.10,ZB+.03)),B['oak'],'wood3','frame')
    A(cat(BX(-.4,1.9,0,2.4,-2.05,-2.0),BX(-.45,-.4,0,2.4,-2.0,ZB-.1),BX(1.9,1.95,0,2.4,-2.0,ZB-.1)),B['stone'],'brick','swall')
    A(cat(*[rbox(.1,1.6,y-.04,y,-2.0,-1.70,.008,2) for y in(.55,1.0,1.45)],*[BX(x,x+.04,0,1.75,-2.0,-1.72) for x in(.40,1.02)]),B['oak'],'wood3','sshelf')
    # the door itself, hinge on the right, opens into the shop
    R_=rot(0,ang,0);h=np.array([DX1,0,ZB+.015]);F_=lambda m:trimesh.Trimesh((np.asarray(m.vertices)-h)@R_.T+h,m.faces,process=False)
    w=(DX1-DX0)/5
    A(F_(cat(*[rbox(DX0+i*w+.003,DX0+(i+1)*w-.003,.02,DY-.01,ZB-.03,ZB+.012,.006,2) for i in range(5)])),B['teal'],'wood3','door')
    A(F_(cat(*[rbox(DX0+.02,DX1-.02,y,y+.09,ZB+.010,ZB+.030,.006,2) for y in(.25,.95,1.58)])),B['teal'],'wood3','dbar')
    A(F_(cat(ball((DX0+.05,1.02,ZB+.055),.026),cyl((DX0+.05,1.02,ZB),(DX0+.05,1.02,ZB+.05),.010))),B['brass'],'gloss','knob')
    # counter in front, till-scale, basket, paper bags, bell above the door
    A(rbox(-1.6,1.6,0,.70,.10,.50,.01,2),B['oak'],'wood2','counter');A(rbox(-1.7,1.7,.70,.745,.05,.56,.012,3),B['cream'],'gloss','ctop')
    A(cat(*[rbox(x,x+.34,.10,.60,.495,.515,.01,2) for x in np.arange(-1.55,1.4,.40)]),B['oak'],'wood3','cpan')
    A(cat(lathe([(.001,0),(.10,0),(.09,.03),(.03,.05),(.025,.16),(.001,.16)],28,None,(-.62,.745,.26)),lathe([(.001,.17),(.13,.17),(.15,.20),(.145,.205),(.12,.18),(.001,.18)],32,None,(-.62,.745,.26))),B['brass'],'gloss','scale')
    bk=[]
    for j in range(7):
        r=.17+.010*j;bk.append(lathe([(r-.012,.012+j*.022),(r+.010,.012+j*.022),(r+.010,.030+j*.022),(r-.012,.030+j*.022)],44,None,(.58,.745,.28)))
    A(cat(*bk,lathe([(.001,.01),(.17,.01),(.17,.02),(.001,.02)],30,None,(.58,.745,.28))),B['honey'],'wood3','basket')
    A(cat(cyl((.56,2.12,ZB),(.56,2.12,ZB+.16),.008),lathe([(.055,-.10),(.045,-.075),(.030,-.03),(.012,-.01),(.001,-.01)],24,None,(.56,2.11,ZB+.15)),ball((.56,2.00,ZB+.15),.013)),B['brass'],'gloss','bell')
    # pendant lamps
    for x in(-.55,.18):A(cat(cyl((x,3.4,-.05),(x,2.86,-.05),.006,8),lathe([(.13,-.02),(.06,.07),(.02,.10),(.001,.10)],32,None,(x,2.78,-.05))),B['green'],'gloss','lamp');A(ball((x,2.755,-.05),(.035,.03,.035)),B['white'],'x','bulb')
    # hanging sign board, wheat
    return P
PLS=[((-1.5,2.7,1.9),2.6,.2),((-.18,2.62,.55),1.3,.3),((1.0,1.95,-1.3),.9,.25)]
def slots():
    o=[]
    for y in SY[::-1]:
        for i in range(4):x=SX0+.135+i*(SX1-SX0-.27)/3;o.append(tuple(float(a) for a in proj(CS,np.array([x,y,ZB+.15]))[:2]))
    return o
if __name__=='__main__':
    o=[]
    angs=(0,) if 'q' in sys.argv else (0,-14,-32,-52,-72,-90,-104)
    for a in angs:
        d=render(shop(a),CS,aon=8 if 'q' in sys.argv else 14,aol=.22,edge=.02,pls=PLS);L=lay(d,(.50,.42,.50),(DAY,WRM,WRM),(.72,.62,1.5))
        nm=np.array(d['names']+['']);p=nm[d['pid']];k=p=='bulb';L['n'][k]=(255,244,200);L['p']=None
        L=dict(n=L['n'],l=np.clip(L['L'][0].astype(int)+L['L'][1],0,255).astype(np.uint8),s=L['L'][2]);
        if a!=0 and len(o):
            pass
        o.append(L);print(a,round(time.time()-T0,1),flush=True)
    P=pts(CS,dict(door=((DX0+DX1)/2,1.0,ZB),dtop=((DX0+DX1)/2,DY,ZB),bell=(.56,2.05,ZB+.15),basket=(.62,.93,.28),scale=(-.62,.98,.26)));print(P)
    if 'q' not in sys.argv:dump('shop',dict(f=o,slots=slots(),pt=P))
    svimg('shop',[np.clip(x['n'].astype(int)+x['l']+x['s'],0,255).astype(np.uint8) for x in o[::3]])
