import hrt,numpy as np,pickle
from skin import hand_sprite
from kid2 import kidney2
D={}
D['heart']=[hrt.paint(hrt.deform(i/24),h=420,ext=.2367,cen=(.008,.4877,.03),aon=12) for i in range(24)]
D['fib']=[hrt.paint(hrt.deform(i/24,1.),h=420,ext=.2367,cen=(.008,.4877,.03),pal_shift=.22,aon=12) for i in range(24)]
im,M,pix,I=hand_sprite();D['hand']=(im,M);D['hp']={(a,b):pix(I['wr']+I['u']*a+I['lat']*b-I['n']*.09) for a in np.round(np.arange(-.6,.9,.05),2) for b in np.round(np.arange(-.3,.31,.05),2)}
D['k1']=kidney2(1.05);D['ks']=kidney2(.33);pickle.dump(D,open('bake.pkl','wb'));print({k:len(v) for k,v in D.items()})
