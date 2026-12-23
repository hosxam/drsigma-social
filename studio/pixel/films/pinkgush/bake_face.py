"""her face: older, ivory scarf, wine dress; and the examining hand from the side"""
import sys;sys.path.insert(0,'/home/claude/px/vid/pinkgush')
from geope import *
import geope,time;t=time.time()
HJ=hx('140a26 22123c 341e58 482a76 5e3a92 7650ac 9069c2 ac88d6 c8abe6 e2cff4 f6eefc');geope.TUc=hx('0a1a30 142c4a 224466 345e84 4a7aa0 6696b8 86b0cc a6c8dc c4dcea e0eef6 f6fcff');GN=geope.TUc
def jaw(v,o,n):
    if n!='VH_F_skin' or o==0:return v
    v=v.copy();x,y,z=v.T;f=np.clip((z+.03)/.05,0,1);w=np.clip((.699-y)/.004,0,1)*np.clip((y-.636)/.03,0,1)*f*np.exp(-(np.abs(x+.006)/.050)**4);v[:,1]-=.0150*o*w;v[:,2]-=.003*o*w;return v
if 'face' in sys.argv:
    o=[]
    for i in range(6):
        q=i/5;d=fix(sprite([('skinf','.','skin','skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',GN,'skin',drape)],300,520,ext=.36,cen=(-.004,.690,0),yaw=8,pitch=0,aon=16,deform=lambda v,n:hijab(jaw(v,q,n),n)));o.append(dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32)));print(i,time.time()-t,flush=True)
    pickle.dump(o,open(D+'face.pkl','wb'))
