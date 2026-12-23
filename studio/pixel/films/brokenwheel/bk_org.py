import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import pickle,cv2
D='/home/claude/px/vid/brokenwheel/';O={}
LV=hx('2a0a10 521620 7a242a a03632 bc4c3e d0684e e08a68 eeac88 f8ccaa fee8d0 ffffff')
O['liver']=sprite([('liver','.',LV,'lobe')],300,260,ext=.195,cen=(-.022,.372,.03),yaw=0,pitch=-6,aon=24,gain=.92)
NM=[n for n in names('brain') if not re.search('ventric|aqueduct|atrium',n)];rx='^('+'|'.join(re.escape(n) for n in NM)+')$'
b=pickle.load(open('/home/claude/px/assets/brain_side.pkl','rb'));V=b['view'];print(V,len(NM))
R=V['R'];yaw=np.degrees(np.arctan2(R[0,2],R[0,0]));print(yaw)
O['brain']=sprite([('brain',rx,'brain','brain')],290,230,ext=V['h']/V['s'],cen=V['c'],yaw=yaw,pitch=np.degrees(np.arcsin(np.clip(-R[1,2],-1,1))),aon=20)
for k in O:O[k]={a:b for a,b in O[k].items() if a in('im','m','view')}
k=pickle.load(open('/home/claude/px/vid/kidneytap/a/b_kidney.pkl','rb'))['kidA'];O['kid']={a:k[a] for a in('im','m')}
pickle.dump(O,open(D+'a/org.pkl','wb'))
L=[np.where(O[k]['m'][...,None],O[k]['im'],60)[:230,:290] for k in('liver','brain')];cv2.imwrite(D+'w/org.png',np.concatenate(L,1)[...,::-1].astype(np.uint8))
