"""his right hand holding a round plain biscuit between thumb and fingers"""
import sys;sys.path[:0]=['/home/claude/px/vid/zigzags','/home/claude/px/mesh']
from bake_ph import *
from scipy.ndimage import gaussian_filter
A='/home/claude/px/vid/nightbiscuit/a/';T_='/home/claude/px/vid/nightbiscuit/t/'
SKN_=hx('2a100e 4c1e18 743826 985036 b66a48 cc845a dea074 eebc96 f8d6b6 feeacc fffaee')
MUS=hx('1c1208 38220c 583610 7a4e14 9c6a1c bc882a d4a444 e6c06a f2d896 fcecc4 fffaea')
BIS=hx('3a1a08 5e2e0e 864818 a86426 c48038 d89a4e e6b46a f0ca88 f8dea8 fcecc8 fff8e4')
def pinch(yaw,pitch,roll,R=.42,k_=(.80,0),C=None,S=None,**k):
    m,J=norm(*hand(C or {2:(44,38,14),3:(48,40,16),4:(56,44,20),5:(62,48,24),1:(20,6,2)},S or {2:3,3:0,4:-3,5:-6,1:-34}));sl=sleeve(m,-.55);mir=-1;MM=np.array([mir,1,1.])
    O._C['hw']=[('hw',trimesh.Trimesh(m.vertices*MM,m.faces[:,::-1],process=False))];O._C['sl']=[('sl',trimesh.Trimesh(sl.vertices*MM,sl.faces[:,::-1],process=False))]
    a,b=J[1][3],(J[2][3]+J[3][3])/2;n=b-a;n/=np.linalg.norm(n);c0=(a+b)/2;o=c0-(J[2][0]+J[1][0])/2;o-=n*(o@n);o/=np.linalg.norm(o);w=np.cross(n,o);th=.085
    cc=c0+o*R*k_[0]+w*R*k_[1];prof=[(0,-th),(R*.93,-th),(R,-th*.5),(R*1.0,th*.4),(R*.94,th),(0,th)];q=lathe(prof,72);B=np.stack([o,w,n]);O._C['bs']=[('bs',trimesh.Trimesh((np.asarray(q.vertices)@B+cc)*MM,q.faces,process=False))];O._C['bs'][0][1].fix_normals()
    d=sprite([('hw','.',SKN_,'skin'),('sl','.',MUS,'bone'),('bs','.',BIS,'cartilage')],w=k.get('w',520),h=k.get('h',480),ext=k.get('ext',3.4),cen=k.get('cen',(.2,.3,0)),yaw=yaw,pitch=pitch,roll=roll,aon=16,aol=.3,edge=.004)
    # biscuit face: crimped rim, docking holes, baked colour
    P=(d['P']*MM-cc)@B.T;u,v,z=P[...,0],P[...,1],P[...,2];r=np.hypot(u,v)/R;an=np.arctan2(v,u);h,w_=d['m'].shape;bb=np.tile(B8,(h//8+1,w_//8+1))[:h,:w_];bm=d['pid']==2
    from skin import vn
    n1=vn(d['P'],22,3);n2=vn(d['P'],9,4);lum=(d['im']@np.array([.3,.59,.11]))/255.;face=bm&(np.abs(np.abs(z)-th)<.02)
    val=np.clip(lum*.55+.30+.05*n1+.05*n2-.22*np.clip((r-.80)/.2,0,1)*face,0,.99);val=np.where(bm&~face,lum*.55+.12+.10*np.sign(np.sin(an*46)),val);im=d['im'];im[bm]=BIS[np.clip(np.floor(val*11+bb*.7),0,10).astype(int)][bm]
    for i in range(13):
        a_=[(0,0)]+[(.36*np.cos(j*np.pi/2+.78),.36*np.sin(j*np.pi/2+.78)) for j in range(4)]+[(.68*np.cos(j*np.pi/4),.68*np.sin(j*np.pi/4)) for j in range(8)];x,y=a_[i];q_=np.hypot(u/R-x,v/R-y);k1=face&(q_<.052);k2=face&(q_>=.052)&(q_<.085)&(u/R-x+v/R-y>0);im[k2]=BIS[9];im[k1]=BIS[1]
    k1=face&(np.abs(r-.86)<.014);im[k1]=BIS[3];d['uv']=(u/R,v/R);d['bm']=bm;d['cc']=tuple(float(z) for z in d['pix'](cc*MM));d['oo']=tuple(float(z) for z in d['pix']((cc+o*R)*MM));return d
if __name__=='__main__':
    if 'test' in sys.argv:
        o=[pinch(*a) for a in((240,30,60),(200,30,60),(280,20,60),(320,20,60),(160,20,60),(120,20,60),(80,10,60),(40,10,60))];show(o[:4],T_+'h1.png',bg=(40,50,90),k=1);show(o[4:],T_+'h2.png',bg=(40,50,90),k=1)
    else:
        d=pinch(*eval(sys.argv[1]));pickle.dump({k:d[k] for k in('im','m','uv','bm','cc','oo')},open(A+'hand.pkl','wb'));show([d],T_+'hand.png',bg=(40,50,90),k=2)
