"""lungs, ribs and the dome of the diaphragm that works less and less"""
import sys,time,pickle;sys.path.insert(0,'/home/claude/px/vid/borrowedache')
from geochest import *
import organ
from scipy.interpolate import LinearNDInterpolator,NearestNDInterpolator
HERE='/home/claude/px/vid/chickenwire/';t0=time.time()
LNG=hx('10202e 1c3448 2a4c62 3c667e 54839a 72a0b2 94bcc8 b6d4da d6e8ea f0f8f8 ffffff');DIA=hx('5a0e18 74141e 8e1e28 a82a30 c03c3a d6524a ec7664 f8a088 fdcab2 ffe8d8 ffffff');BN=hx('2a2636 443e52 625a6e 82788a a298a4 beb4ba d6cecd e8e2dc f6f2ea ffffff ffffff')
def df(b):
    n,m=diaph(0.,b)[0];v=np.asarray(m.vertices).copy();v[:,1]=v[:,1]+.012-.050*b*np.clip((v[:,1]-.33)/.09,0,1)**.8;return trimesh.Trimesh(v,m.faces,process=False)
def fr(b,aon=14):
    D_=df(b);organ._C['dia']=[('dia',D_)];w_=np.asarray(D_.vertices);I1=LinearNDInterpolator(w_[:,[0,2]],w_[:,1]);I2=NearestNDInterpolator(w_[:,[0,2]],w_[:,1])
    def cl(q):
        y=I1(q[:,[0,2]]);y=np.where(np.isnan(y),I2(q[:,[0,2]]),y);q[:,1]=np.maximum(q[:,1],y+.003);return q
    def f(v,n):
        if ('vert' in n or 'disc' in n) and v[:,1].mean()<.415:return v*0+np.array([0,.50,-.05])
        if n=='dia' or 'vert' in n or 'disc' in n:return v
        return cagebr(v,b) if n not in LN else cl(np.stack([v[:,0],v[:,1]-.045*b*np.clip((.56-v[:,1])/.18,0,1),v[:,2]],1))
    d=organ.sprite([('lung','.',LNG,'lung'),('dia','.',DIA,'tube'),('cage','.',BN,'bone')],300,520,ext=.62,cen=(0,.42,.0),yaw=-10,pitch=5,aon=aon,aol=.04,deform=f);nm=np.array(d['names']+['']);return dict(im=d['im'],m=d['m'],dia=nm[d['pid']]=='dia',top=[float(np.ravel(q)[0]) for q in d['pix'](np.array([.0,.40,.09]))])
LN=[n for n,_ in organ._load('lung')]
if __name__=='__main__':
    N_=1 if 'q' in sys.argv else 9;L=[fr(b) for b in np.linspace(0,1,N_+1)];pickle.dump(L,open(HERE+'a/chest.pkl','wb'));print(time.time()-t0);cv2.imwrite(HERE+'tmp/chest.png',np.concatenate([d['im'] for d in L[::max(1,N_)]],1)[...,::-1])
