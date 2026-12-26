"""the chart lying open on his blanket, one page at a time from above"""
from oset import *
def clothm():return [(grid(lambda u,v:(lp(-.7,.7,u),-.03+.010*math.sin(u*17+3*math.sin(v*6))+.007*math.sin(v*25+u*9),lp(-.7,.7,v)),150,150),None,K_['gown'],'cloth','blk')]
o={};PLQ=[((-.5,.8,-.4),1.1,.25),((.6,.7,.5),1.0,.3),((0,.9,.0),1.2,.3)];AN=176;H2=.155;a=rot(0,0,AN)
R=np.array([(.012,.016,-H2+.012),(.216,.016,-H2+.012),(.216,.016,H2-.014),(.012,.016,H2-.014)]);L=np.array([(.216,-.004,-H2+.012),(.012,-.004,-H2+.012),(.012,-.004,H2-.014),(.216,-.004,H2-.014)])@a.T+np.array([0,.018,0])
for k,cx,yw in(('L',-.105,-5),('R',.112,5)):
    C=camera(yw,62,1060,(cx,.01,.012));s=shoto(clothm()+chart(AN,slip=False),C,pls=PLQ,g=(.8,.66,.62),amb=(.54,.54,.58));o[k]=dict(im=s['im'],q=proj(C,L if k=='L' else R)[:,:2])
save('pad',o);pic('pad',[o['L']['im'],o['R']['im']],1.4)
