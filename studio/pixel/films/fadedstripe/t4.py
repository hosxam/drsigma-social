import sys;sys.path.insert(0,'/home/claude/px/vid/fadedstripe')
from ppl import *
P=dict(shL=(2,0,-10),shR=(2,0,10),elL=(-30,0,0),elR=(-30,0,0),neck=(12,-10,0),waist=(6,0,0))
c=camera(-28,6,900,(0,.72,0));d=trim(faceit(render(kman(P),c,w=300,h=520,aon=10,edge=.012),who='skin'),False,0.);cv2.imwrite(HERE+'t/man.png',np.concatenate([d['im']],1)[...,::-1])
