"""her: face, one eye close, head from behind with the brain in the same frame"""
import sys;sys.path.insert(0,'/home/claude/px/vid/zigzags')
import geope;from geope import *
import time
t0=time.time()
HJ=hx('0c2a36 144050 1e5a6c 2c788a 4298a8 62b4be 8accd0 b0dfde d0ecea e8f7f4 ffffff');geope.TUc=hx('2c0a14 48121e 681e2a 8a2e36 a84244 c25c54 d67c6c e69e88 f0bea8 f8dccc fff2ea')
TU=hx('2c0a10 4e1418 78221e a2382a c45238 dc7250 ee9672 f8b898 fdd6be fff0e4 ffffff')
w=sys.argv[1:];O_={}
K=lambda **k:dict(dict(w=300,h=520,yaw=8,pitch=0,aon=16),**k)
pk=lambda d:dict(im=d['im'],m=d['m'],face=d.get('face'),pid=d['pid'],P=d['P'].astype(np.float32),view=d['view'],names=d['names'])
if 'face' in w:
    o=[fix(sprite([('skinf','.','skin','skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',TU,'skin',drape)],deform=lambda v,n:hijab(v,n),**K(ext=.40,cen=(-.004,.690,0)))),fix(sprite([('skinf','.','skin','skin'),('hijab','.',HJ,'x')],deform=lambda v,n:hijab(v,n),**K(ext=.088,cen=(.030,.7665,0),yaw=0)))]
    pickle.dump([pk(d) for d in o],open(D+'face.pkl','wb'));show(o,'/home/claude/px/vid/zigzags/t/f.png',k=1)
if 'back' in w:
    y=float(w[1]);kk=K(ext=.46,cen=(0,.735,-.055),yaw=y,pitch=6,aon=14)
    bb=np.concatenate([np.asarray(m.vertices) for n,m in load('hra/brain.glb')]);lo,hi=bb.min(0),bb.max(0);bc=(lo+hi)/2;print(lo,hi)
    hj=[np.asarray(m.vertices) for n,m in load('hra/hijab.glb')][0];h2=hj[hj[:,1]>.80];print(h2.min(0),h2.max(0))
    BT=np.array([0,.800,-.068]);bt=lambda v:(v-bc)*1.12+BT
    a=sprite([(D+'skinp.glb','.','skin','skin',tuck),('hijab','.',HJ,'x'),(D+'tunic.glb','.',TU,'skin')],deform=lambda v,n:hijab(v,n),**kk);b=sprite([('brain','.','brain','brain',bt)],**kk);c=sprite([('brain','.','brain','brain',bt)],**dict(kk,ext=.335,cen=(0,.785,-.066),aon=20))
    pickle.dump([pk(d) for d in(a,b,c)],open(D+'back.pkl','wb'));m=dict(im=a['im'].copy(),m=a['m']);m['im'][b['m']]=b['im'][b['m']];show([a,m,c],'/home/claude/px/vid/zigzags/t/b.png',k=1)
print(time.time()-t0)
