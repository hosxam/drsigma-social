"""her: sage scarf, blue dress, 48. lids slightly swollen. bust, eyes close-up, throat x-ray"""
import sys;sys.path.insert(0,'/home/claude/px/vid/kettleclock')
import bk_face as F,geope,cv2,pickle
from bk_face import *
O_='/home/claude/px/vid/heavykettle/'
SG=hx('1a2416 2c3c24 445a38 5e7850 7a956a 98b086 b4c8a2 ccdcbc e0ebd4 f1f6ea ffffff');BL=hx('060e2a 0c1a46 142a66 1e3e8a 2c56aa 4272c4 6090d8 86aee6 b0ccf2 daE8fa ffffff')
U3=hx('121c14 1e2e20 2c4230 3e5842 527056 6a886c 86a286 a4bca2 c2d4be deeada ffffff');SK=S1*.45+S2*.55
f0=F.shp(False)
def g(v,n):
    v=f0(hijab(v,n),n)
    if n!='tunic':
        for ex,s in((-.0425,-1),(.0305,1)):
            ex=(ex+.006)*.955-.006;q=np.exp(-((v[:,0]-ex)/.0135)**2-((v[:,1]-.7755)/.0052)**2)*(v[:,2]>.02);v[:,2]+=.0042*q;v[:,1]-=.0010*q
    return v
def face(ext,cen,yaw,pitch=0,aon=16):
    geope.TUc=U3;d=fix(sprite([('skinf','.',SK,'skin'),('hijab','.',SG,'x'),(D+'tunic.glb','.',BL,'skin',drape)],300,520,ext=ext,cen=cen,yaw=yaw,pitch=pitch,aon=aon,deform=g));P=d['P'].astype(float).copy();P[...,0]=(P[...,0]+.006)/.955-.006
    return dict(im=d['im'],m=d['m'],face=d['face'],P=P.astype(np.float32))
if __name__=='__main__':
    o=dict(B=face(.42,(-.004,.672,0),-9,1),E=face(.236,(-.006,.750,0),-3,0))
    K=dict(w=300,h=520,ext=.62,cen=(0,.60,0),yaw=0,pitch=0);B=fix(sprite([('skinf','.',SK,'skin'),('hijab','.',SG,'x'),(D+'tunic.glb','.',BL,'skin',drape)],aon=14,deform=g,**K));up=lambda v,n:v*.93+np.array([0,.012,0])
    L=sprite([('lung','.','lung','lung'),('trachea','.','cart','cartilage'),('bronchus','.','cart','cartilage'),('larynx','.','cart','cartilage')],aon=18,deform=up,**K);p=B['pix'];q=dict(mouth=(-.0075,.6985,.03),back=(-.004,.665,0),th=(0,.62,0),low=(0,.56,0),end=(0,.40,0))
    o['X']=dict(bust=(B['im'],B['m']),lung=(L['im'],L['m']),g={k:tuple(map(float,p(v))) for k,v in q.items()});pickle.dump(o,open(O_+'a/face.pkl','wb'));print(time.time()-t0,o['X']['g'])
