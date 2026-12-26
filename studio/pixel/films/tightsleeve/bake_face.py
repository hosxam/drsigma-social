"""her face close up: emerald scarf"""
import os
import sys,time;sys.dont_write_bytecode=True;sys.path.insert(0,'/home/claude/px/vid/fullbox')
from geope import *
import geope
OUT='/home/claude/px/vid/tightsleeve/a/'
HJ=hx('03120f 08241f 0f3a33 18564a 247264 36907e 50ac98 7cc6b2 acdeca d6f2e4 f8fffb');GN=hx('3a2a40 584260 785e80 987e9c b49cb4 ccb8c8 e0d0da eee4ea f8f2f4 ffffff ffffff')
geope.TUc=hx('14100a 281e14 40301e 5c462c 785e3e 947850 b09468 c8ae86 dcc8a6 eee0c8 fcf4e6')
def jaw(v,o,n):
    if n!='VH_F_skin' or o==0:return v
    v=v.copy();x,y,z=v.T;f=np.clip((z+.03)/.05,0,1);w=np.clip((.699-y)/.004,0,1)*np.clip((y-.640)/.03,0,1)*f*np.exp(-(np.abs(x+.006)/.050)**4);v[:,1]-=.0125*o*w;v[:,2]-=.003*o*w;return v
o=[]
for q in(0,.25,.5,.75,1.):
    d=fix(sprite([('skinf','.','skin','skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',GN,'skin',drape)],300,520,ext=.38,cen=(-.004,.690,0),yaw=-7,pitch=0,aon=14,deform=lambda v,n:hijab(jaw(v,q,n),n)));o.append(dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32)))
pickle.dump(o,open(OUT+'face.pkl','wb'))
