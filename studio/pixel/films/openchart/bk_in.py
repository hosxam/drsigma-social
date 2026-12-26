"""inside him: ghost of head and chest, real arteries, heart, liver, kidneys"""
import sys;sys.path.insert(0,'/home/claude/px/vid/openchart')
from geope import *
T='test' in sys.argv;an=4 if T else 18;BR='/home/claude/px/vid/openchart/'
M='/home/claude/px/mesh/';GH=hx('0a1c34 0e2a4a 143c62 1c507c 286898 3a82b0 549cc4 78b6d6 a0cee4 c8e4f0 f0faff')
kw=dict(w=300,h=520,ext=.80,cen=(0,.515,.02),yaw=-8,pitch=2,aon=an)
g=sprite([('skinm','.',GH,'smooth')],**kw)
print([n for n in names(M+'bv.glb') if 'artery' in n or 'aorta' in n or 'arch' in n][:80]);print(names(M+'h1.glb'))
AR='aort|carotid_artery_a|subclavian_artery_a|brachioceph|renal_artery|celiac|hepatic|axill|brachial|mesenteric_artery'
b=sprite([(M+'bv.glb',AR,'artery','smooth'),(M+'h1.glb','ventric|atri|septum','artery','smooth'),('liver','.','liver','lobe'),(M+'k1.glb','capsule','spleen','smooth'),(M+'kr.glb','capsule','spleen','smooth')],**kw)
P=[]
for n,m in O._load(M+'bv.glb'):
    if not re.search(AR,n) or 'vein' in n:continue
    v=np.asarray(m.vertices);c=v.mean(0);u=np.linalg.svd(v-c,full_matrices=False)[2][0];s=(v-c)@u;q=np.linspace(s.min(),s.max(),15);L=[v[(s>=q[i]-1e-6)&(s<=q[i+1]+1e-6)].mean(0) for i in range(14) if ((s>=q[i])&(s<=q[i+1])).sum()>2]
    if len(L)<3:continue
    L=np.array(L);x,y=b['pix'](L);h=np.array([.01,.49,.03]);p=np.stack([x,y],1);p=p if np.linalg.norm(L[0]-h)<np.linalg.norm(L[-1]-h) else p[::-1];l=np.hypot(*np.diff(p,axis=0).T).sum()
    if l>14:P.append(p.astype(np.float32))
hp=b['pix'](np.array([.012,.475,.05]));o=dict(g=dict(im=g['im'],m=g['m']),b=dict(im=b['im'],m=b['m'],heart=np.isin(np.array(b['names']+[''])[b['pid']],names(M+'h1.glb'))),P=P,heart=(float(hp[0]),float(hp[1])))
pickle.dump(o,open(BR+'a/in%s.pkl'%('_t' if T else ''),'wb'),4)
im=(g['im']*.5).astype(np.uint8);im[~g['m']]=(10,10,24);im[b['m']]=b['im'][b['m']]
for p in P:cv2.polylines(im,[p.astype(np.int32)],False,(255,255,0),1)
cv2.imwrite(BR+'t/in.png',cv2.resize(im[...,::-1],None,fx=1.6,fy=1.6,interpolation=0));print(len(P))
