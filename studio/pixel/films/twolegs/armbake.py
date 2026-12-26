from reuse import *
import pickle
P=use('ppl');P.PUR_=P.hx('140a24 20123a 2e1c52 44286a 623e90 7650a4 8460b2 9c78c4 b496d6 d2bce8 ece0f6')
_b=P.barber;P.barber=lambda slv='h_shl',vest=True:[(n,(P.TRB if n=='h_shs' else p),s) for n,p,s in _b(slv,False)]
P.SHB=P.SHB
o=P.bake(14,1,1);pickle.dump(o['arm'],open(ME+'a/arm.pkl','wb'))
import cv2,numpy as np
cv2.imwrite(ME+'a/p2.png',np.concatenate([np.where(d['m'][...,None],d['im'],90).astype(np.uint8) for d in o['arm']],1)[...,::-1]);print([d['cuff'] for d in o['arm']])
