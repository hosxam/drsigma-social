"""same infant builder as the nappy film, own size, own colours"""
import re
src=open('/home/claude/px/vid/chalknappy/bake_baby.py').read().split("K=dict(wide")[0].replace("/home/claude/px/vid/chalknappy/a/","/home/claude/px/vid/pluggedpipes/a/")
exec(src)
PAL[BLK]=hx('4a2c18 80502a b47c3e dca658 f2ca80 fce4ac fff4d4 fffdf2');PAL[S1]=hx('122448 1e3e74 3464a4 5a90cc 90bce4 c4e0f4');PAL[S2]=hx('5a141c 942832 c84a4a e87c68 f8b098');PAL[CAP]=hx('4a1220 842038 b83a4c dc6262 f09684 fcc8b0 fff0e2');PAL[CAPB]=PAL[BLK]
if __name__=='__main__':
    o=dict(mid=[],tired=[],PAL=PAL);K=dict(scale=74,c=(0,5.7))
    for i in range(6):
        for l in(0,1):o['mid'].append(shade2(scene2(l,i/6,.8,6+3*np.sin(i/6*6.283),2*np.cos(i/6*6.283),2*np.sin(i/6*6.283+1)),**K,aon=12,lid=l))
        print(i,flush=True)
    SMI=.1;o['face']=[shade2(scene2(l),scale=104,c=(0,6.95),aon=14,lid=l) for l in(0,.45,.72,1)]
    SMI=1.4;o['happy']=[shade2(scene2(l),scale=104,c=(0,6.95),aon=14,lid=l) for l in(0,1)]
    pickle.dump(o,open(OUT+'baby.pkl','wb'));print('ok')
