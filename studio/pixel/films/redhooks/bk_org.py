"""her face (4 mouths), her clothed bust with the spleen in place, and the spleen wearing out in 9 steps"""
import sys,pickle,numpy as np;Q_='/home/claude/px/vid/redhooks/';sys.argv=['x'];sys.path.insert(0,'/home/claude/px/vid/dammedkidney')
h=lambda s:np.array([[int(c[i:i+2],16) for i in(0,2,4)] for c in s.split()],float)
import bake_face as B,geope;from geope import *
from organ import vn
HJ=h('4a3410 6e5018 94702a b8923c d6b254 eccc70 f8de90 fdebb0 fff4cc fffae4 ffffff');DR=h('0c0a34 16124e 221e6e 322e90 4644b0 5e60cc 7c80e0 9ca2ee bcc4f6 dce2fc ffffff')
geope.TUc=h('241a3c 3a2c58 524074 6c5690 866eaa a088c0 b8a2d2 cebce2 e2d4ee f2eaf8 ffffff')
o={'face':[]};KP=lambda d:dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32))
for i in range(4):
    q=i/3*.6;o['face'].append(KP(fix(sprite([('skinf','.','skin','skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',DR,'skin',drape)],300,520,ext=.33,cen=(-.004,.700,0),yaw=11,pitch=3,aon=16,deform=lambda v,n:B.hijab(B.jaw(v,q,n),n)))))
o['bust']=KP(fix(sprite([('skinf','.','skin','skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',DR,'skin',drape)],300,520,ext=.78,cen=(0,.50,0),yaw=0,pitch=-3,aon=12,deform=lambda v,n:hijab(v,n))))
hil=np.array([.085,.362,-.030]);HEAL=h('14040e 34081e 5e1030 881a40 ae2e52 cc4c66 e27080 f09aa0 f8c2c0 fee4de ffffff');SCAR=h('14101c 28222e 403844 5a505a 746870 8e8286 a89c9c c0b6b2 d8d0ca ece8e2 ffffff')
def shr(k):
    def f(v,n):
        n1=vn(v,60,3);n2=vn(v,150,8);u=v-hil;r=np.linalg.norm(u,axis=1,keepdims=True)+1e-9;return hil+u*(1-.54*k)+u/r*(.0032*k*n1+.0009*k*n2)[:,None]*(r>.01)
    return f
SPL=[]
for i in range(9):
    k=i/8;d=sprite([('spleen','.',HEAL*(1-k)+SCAR*k,'lobe')],300,520,ext=.30,cen=(.082,.370,-.03),yaw=-28,pitch=6,aon=16,deform=shr(k));SPL.append((d['im'],d['m']))
o['spl']=SPL
for n,k in(('sb0',0),('sb1',1)):d=sprite([('spleen','.',HEAL if k==0 else SCAR,'lobe')],300,520,ext=.78,cen=(0,.50,0),yaw=0,pitch=-3,aon=12,deform=shr(k));o[n]=(d['im'],d['m'])
d=sprite([('lung','.','lung','lung'),('trachea','.','cart','cartilage')],300,520,ext=.62,cen=(0,.50,0),yaw=0,pitch=-3,aon=12);o['lung']=(d['im'],d['m'])
pickle.dump(o,open(Q_+'a/org.pkl','wb'));import cv2
cv2.imwrite(Q_+'t/org.png',np.concatenate([o['face'][0]['im'],o['face'][3]['im'],o['bust']['im'],SPL[0][0],SPL[4][0],SPL[8][0],o['sb0'][0],o['lung'][0]],1)[...,::-1])
