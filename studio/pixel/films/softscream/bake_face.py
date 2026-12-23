"""her face: older, ivory scarf, wine dress; and the examining hand from the side"""
import sys;sys.path.insert(0,'/home/claude/px/vid/softscream')
from geope import *
import geope,time;t=time.time()
HJ=hx('241c34 3c3050 584a6e 766890 9688ac b4a8c4 cec6d8 e2dce8 f2eef4 fcfafc ffffff');geope.TUc=hx('16040e 2c0a1c 45112c 60193c 7c254c 98365f b04e74 c66e8c d994a8 eabec8 f8e4e8');GN=geope.TUc
def jaw(v,o,n):
    if n!='VH_F_skin' or o==0:return v
    v=v.copy();x,y,z=v.T;f=np.clip((z+.03)/.05,0,1);w=np.clip((.699-y)/.004,0,1)*np.clip((y-.636)/.03,0,1)*f*np.exp(-(np.abs(x+.006)/.050)**4);v[:,1]-=.0150*o*w;v[:,2]-=.003*o*w;return v
if 'face' in sys.argv:
    o=[]
    for i in range(6):
        q=i/5;d=fix(sprite([('skinf','.','skin','skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',GN,'skin',drape)],300,520,ext=.36,cen=(-.004,.690,0),yaw=8,pitch=0,aon=16,deform=lambda v,n:hijab(jaw(v,q,n),n)));o.append(dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32)));print(i,time.time()-t,flush=True)
    pickle.dump(o,open(D+'face.pkl','wb'))
