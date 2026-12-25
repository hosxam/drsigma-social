"""his right hand holding a round plain biscuit between thumb and fingers"""
import sys;sys.path[:0]=['/home/claude/px/vid/zigzags','/home/claude/px/mesh']
from bake_ph import *
from scipy.ndimage import gaussian_filter
A='/home/claude/px/vid/lastone/a/';T_='/home/claude/px/vid/lastone/t/'
SKN_=hx('2a100e 4c1e18 743826 985036 b66a48 cc845a dea074 eebc96 f8d6b6 feeacc fffaee')
MUS=hx('060a24 0c1440 14205e 1e3080 2c46a4 4060c4 5a80dc 80a4ec aac6f6 d2e2fc f4f8ff')
BIS=hx('3a1a08 5e2e0e 864818 a86426 c48038 d89a4e e6b46a f0ca88 f8dea8 fcecc8 fff8e4')
def pinch(yaw,pitch,roll,R=.42,k_=(.80,0),C=None,S=None,**k):
    m,J=norm(*hand(C or {2:(44,38,14),3:(48,40,16),4:(56,44,20),5:(62,48,24),1:(20,6,2)},S or {2:3,3:0,4:-3,5:-6,1:-34}));sl=sleeve(m,-.55);mir=-1;MM=np.array([mir,1,1.])
    O._C['hw']=[('hw',trimesh.Trimesh(m.vertices*MM,m.faces[:,::-1],process=False))];O._C['sl']=[('sl',trimesh.Trimesh(sl.vertices*MM,sl.faces[:,::-1],process=False))]
    a,b=J[1][3],(J[2][3]+J[3][3])/2;n=b-a;n/=np.linalg.norm(n);c0=(a+b)/2;o=c0-(J[2][0]+J[1][0])/2;o-=n*(o@n);o/=np.linalg.norm(o);w=np.cross(n,o);th=.085
    cc=c0+o*R*k_[0]+w*R*k_[1];prof=[(0,-th),(R*.93,-th),(R,-th*.5),(R*1.0,th*.4),(R*.94,th),(0,th)];q=lathe(prof,72);B=np.stack([o,w,n]);O._C['bs']=[('bs',trimesh.Trimesh((np.asarray(q.vertices)@B+cc)*MM,q.faces,process=False))];O._C['bs'][0][1].fix_normals()
    d=sprite([('hw','.',SKN_,'skin'),('sl','.',MUS,'bone')],w=k.get('w',520),h=k.get('h',480),ext=k.get('ext',3.4),cen=k.get('cen',(.2,.3,0)),yaw=yaw,pitch=pitch,roll=roll,aon=16,aol=.3,edge=.004)
    d['cc']=tuple(float(z) for z in d['pix'](cc*MM));d['oo']=tuple(float(z) for z in d['pix']((cc+o*R)*MM));return d
if __name__=='__main__':
    if 'test' in sys.argv:
        o=[pinch(*a) for a in((240,30,60),(200,30,60),(280,20,60),(320,20,60),(160,20,60),(120,20,60),(80,10,60),(40,10,60))];show(o[:4],T_+'h1.png',bg=(40,50,90),k=1);show(o[4:],T_+'h2.png',bg=(40,50,90),k=1)
    else:
        d=pinch(*eval(sys.argv[1]));pickle.dump({k:d[k] for k in('im','m','cc','oo')},open(A+'hand.pkl','wb'));show([d],T_+'hand.png',bg=(40,50,90),k=2)
