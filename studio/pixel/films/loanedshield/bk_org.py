import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import pickle,cv2
D='/home/claude/px/vid/loanedshield/'
print(names('liver')[:40],names('skinm')[:5],names('gb') if 0 else '')
LV=hx('260a0e 4a1218 6c1e20 8a302a a44434 b85640 ca6e50 dc8c6c eab092 f8dac4 ffffff')
O={}
O['liver']=sprite([('liver','.',LV,'lobe')],300,300,ext=.262,cen=(-.030,.372,.03),yaw=0,pitch=-6,aon=22,gain=.80)
O['mini']=sprite([('liver','.',LV,'lobe')],92,84,ext=.240,cen=(-.030,.372,.03),yaw=0,pitch=-6,aon=16,gain=.85)
K=dict(w=300,h=520,ext=1.02,cen=(0,.50,0),yaw=0,pitch=0,aon=8)
O['skin']=sprite([('skinm','.','skin','skin')],**K);O['inner']=sprite([('liver','.',LV,'lobe')],**K)
for k in O:O[k]={a:b for a,b in O[k].items() if a in('im','m','view')}
pickle.dump(O,open(D+'a/org.pkl','wb'))
L=[np.where(O[k]['m'][...,None],O[k]['im'],60) for k in('liver','skin','inner')];L[0]=np.pad(L[0],((0,220),(0,0),(0,0)))
cv2.imwrite(D+'w/org.png',np.concatenate(L,1)[...,::-1].astype(np.uint8))
