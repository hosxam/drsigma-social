import os,sys;sys.dont_write_bytecode=True
os.chdir('/home/claude/px/mesh')
sys.path[:0]=['/home/claude/px/vid/firstdomino','/home/claude/px/mesh']
import re
from bake_ph import *
import bake_ph as Bp,pickle
Bp.WC=hx('2c3a4c 465a6e 64788c 8496a8 a4b2c0 bec8d2 d6dce2 e8ecee f6f6f2 fffdf6 ffffff')
Bp.REDP=hx('05060c 0a0c16 101422 182034 222c48 303e60 465680 6478a0 90a2c0 c0cce0 ffffff')
Bp.STEEL=hx('3a1c04 5e3206 8a4e0a b47214 d6962a ecb848 f8d470 fee698 fff4c4 ffffff ffffff')
Bp.TAN=(P_['skin'].astype(float)*.62+P_['skindark']*.38).astype(np.uint8)
o={}
for n,(y,p,r) in dict(a=(240,30,60),b=(225,40,55),c=(200,60,60)).items():
    d=pen(PC,PS,-1,y,p,r,(-.03,.03,0),(-.10,0,.12),w=420,h=440,ext=3.4,cen=(.55,.12,0));o[n]=dict(im=d['im'],m=d['m'],tip=d['tip']);print(n,d['tip'])
pickle.dump(o,open(HERE+'a/pen.pkl','wb'));show(list(o.values()),HERE+'t/pen.png',bg=(60,40,60),k=1)
