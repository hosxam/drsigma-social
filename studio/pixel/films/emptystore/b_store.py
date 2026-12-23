from lib import *
CT=cam_(4,8,172,(.0,1.22,-.2));ZB=-.60;SY=(.62,1.12,1.62);XS=(-.52,0.,.52)
def store():
    P=[];A=lambda m,p,s,n:P.append((m,None,p,s,n))
    A(BX(-3,3,0,3.4,ZB-.1,ZB),B['stone'],'brick','wall')
    A(BX(-3,3,-.05,0,-2,2),B['plank'],'wood2','floor')
    A(cat(*[rbox(-.84,.84,y-.045,y,ZB,ZB+.34,.010,2) for y in SY+(2.12,)]),B['oak'],'wood3','shelf')
    A(cat(*[rbox(x-.03,x+.03,0,2.16,ZB+z,ZB+z+.05,.008,2) for x in(-.83,.83) for z in(.02,.29)]),B['oak'],'wood3','post')
    A(cat(cyl((-.83,.62,ZB+.02),(.83,2.1,ZB+.02),.010),cyl((.83,.62,ZB+.02),(-.83,2.1,ZB+.02),.010)),B['steel'],'gloss','brace')
    A(cat(cyl((.10,3.4,.10),(.10,2.62,.10),.006,8),lathe([(.14,-.03),(.05,.06),(.02,.09),(.001,.09)],32,None,(.10,2.54,.10))),B['steel'],'gloss','lamp');A(ball((.10,2.505,.10),(.035,.035,.035)),B['white'],'x','bulb')
    # flour bin with a lid, on the floor right; scoop hung on the post; broom
    A(cat(lathe([(.001,0),(.20,0),(.22,.36),(.205,.36),(.19,.02),(.001,.02)],36,None,(.60,0,.05)),*[lathe([(r,y),(r+.012,y),(r+.012,y+.03),(r,y+.03)],36,None,(.60,0,.05)) for r,y in((.203,.05),(.216,.28))]),B['steel'],'gloss','bin')
    A(cat(cyl((-.74,.02,.02),(-.86,1.55,-.18),.013),),B['oak'],'wood3','broom');A(grid(lambda u,v:(-.74+(u-.5)*(.24+.02*np.sin(u*90))*(1.15-.4*v),.02+.22*v,.02+.03*np.sin(u*60)),50,8),B['honey'],'wood3','bristle')
    return P
PLS=[((.10,2.42,.12),1.25,.2),((-1.7,1.3,1.8),1.6,.2)]
if __name__=='__main__':
    d=render(store(),CT,aon=16,aol=.28,edge=.02,pls=PLS);L=lay(d,(.46,.40,.54),(WRM,(1.2,.86,.5)),(1.35,.9));p=np.array(d['names']+[''])[d['pid']];L['n'][p=='bulb']=(255,240,190)
    S=[tuple(float(a) for a in proj(CT,np.array([x,y,ZB+.18]))[:2]) for y in SY[::-1] for x in XS]
    o=dict(n=L['n'],l=L['L'][0],s=L['L'][1],slots=S,bulb=pts(CT,dict(b=(.10,2.505,.10)))['b'],heap=pts(CT,dict(b=(0,.02,.15)))['b']);dump('store',o);print(S,o['bulb'],o['heap']);svimg('store',[addl(L,(1,.3)),addl(L,(.1,.8))])
