"""her face: pale, teal scarf, lilac gown"""
import sys;sys.path.insert(0,'/home/claude/px/vid/acidbucket')
from geope import *
import geope,time,pickle;t=time.time()
HJ=hx('04161a 08262c 0e3a42 16525a 226c72 34868a 50a0a0 78bab6 a4d4cc ccebe4 f0faf6');geope.TUc=hx('0a0a2a 16163e 262656 3a3a70 52528a 6e6ea4 8c8cbc aaaad2 c8c8e4 e2e2f2 f8f8fc');GN=hx('2a2a48 40406a 585a88 7276a2 8c92b8 a4accc bac2dc ced6ea e0e6f4 f0f4fb ffffff')
def jaw(v,o,n):
    if n!='VH_F_skin' or o==0:return v
    v=v.copy();x,y,z=v.T;f=np.clip((z+.03)/.05,0,1);w=np.clip((.699-y)/.004,0,1)*np.clip((y-.636)/.03,0,1)*f*np.exp(-(np.abs(x+.006)/.050)**4);v[:,1]-=.0150*o*w;v[:,2]-=.003*o*w;return v
o=[]
for q,yw in((0,-10),(.35,-10),(0,6)):
    d=fix(sprite([('skinf','.','skin','skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',GN,'skin',drape)],300,520,ext=.36,cen=(-.004,.690,0),yaw=yw,pitch=0,aon=16,deform=lambda v,n:hijab(jaw(v,q,n),n)));o.append(dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32)));print(q,time.time()-t,flush=True)
pickle.dump(o,open(D+'face.pkl','wb'))
