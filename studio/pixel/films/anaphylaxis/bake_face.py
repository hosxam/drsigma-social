from t2 import *
import time
t=time.time();o=[]
def pk(d):P=d['P'].astype(np.float32);return dict(im=d['im'],m=d['m'],face=d['face'],P=P,pinch=d.get('pinch'),nz=(vn(P,62,7)+.45*vn(P,130,8)).astype(np.float32))
if 'hook' in sys.argv:
    for i in range(13):o.append(pk(scene(min(2,i/6),aon=16)));print(i,time.time()-t,flush=True)
    pickle.dump(o,open(D+'hook.pkl','wb'))
if 'close' in sys.argv or 'sm' in sys.argv:
    o={} if 'close' in sys.argv else pickle.load(open(D+'close.pkl','rb'))
    for nm,L in(('sw',[(i/7,0) for i in range(8)]),('sm',[(0,1.7*i/5) for i in range(6)])):
        if 'close' not in sys.argv and nm!='sm':continue
        o[nm]=[]
        for a,b in L:
            d=sprite([('skinf','.','skin','skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',TU,'skin',drape)],300,520,ext=.34,cen=(-.004,.700,0),yaw=8,pitch=0,aon=16,deform=lambda v,n:hijab(lips(v,a,b) if n=='VH_F_skin' else v,n));o[nm].append(pk(fix(d)));print(nm,a,b,time.time()-t,flush=True)
    pickle.dump(o,open(D+'close.pkl','wb'))
