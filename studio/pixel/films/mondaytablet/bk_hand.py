"""his hand round a cup of coffee ; the same hand with one finger out for the prick ; lancet pen"""
import sys;sys.path.insert(0,'/home/claude/px/vid/mondaytablet')
from bake_ph import *
SKN_=(P_['skin'].astype(float)*.60+P_['skindark']*.40).astype(np.uint8)
CUF=hx('1a1c0c 30341a 4a4e28 666a38 82854a 9ea060 b8b87a cecc98 e2deb8 f4f0d8 ffffff')      # olive knit
MUG=hx('3a0e08 5e1a0e 862c16 ae4420 cc602e e27e44 f09e64 f8bc8a fcd8b4 fff0de ffffff')    # terracotta cup
COF=hx('0c0304 160606 220a08 2e100a 3c180e 4c2212 603018 7a4424 9c6238 c89058 f0c894')
def lay(C,S,ang,mir=-1):
    m,J=norm(*hand(C,S));sl=sleeve(m,-.55);A=np.array([[0,-1,0],[-1,0,0],[0,0,-1.]])*np.array([[1],[1],[mir]]);Rz=rotz(ang);f=lambda p:(np.asarray(p)@A.T)@Rz.T
    h=trimesh.Trimesh(f(m.vertices),m.faces[:,::-1] if mir<0 else m.faces,process=False);s=trimesh.Trimesh(f(sl.vertices),sl.faces,process=False);s.fix_normals();O._C['hw']=[('hw',h)];O._C['sl']=[('sl',s)];return {a:[f(q) for q in v] for a,v in J.items()}
def cup(x,y,z,R=.50,H_=1.12):
    p=[(.02,0),(R*.72,0),(R*.76,.03),(R*.80,.10),(R*.99,H_*.92),(R*1.02,H_-.03),(R*1.0,H_),(R*.95,H_-.01),(R*.91,H_-.09),(R*.88,H_-.20)]
    b=lathe(p,90,'y');c=lathe([(.001,H_-.115),(R*.905,H_-.115)],90,'y');mv=lambda m:trimesh.Trimesh(m.vertices+np.array([x,y,z]),m.faces,process=False)
    g=lathe([(R*.865,H_*.34),(R*.885,H_*.36),(R*.905,H_*.46),(R*.90,H_*.48)],90,'y')
    O._C['cu']=[('cu',mv(b))];O._C['co']=[('co',mv(c))];O._C['cb']=[('cb',mv(g))]
CL_=[('hw','.',SKN_,'skin'),('sl','.',CUF,'bone'),('cu','.',MUG,'cartilage'),('co','.',COF,'x'),('cb','.',hx('5a3a14 86602a ae8844 ccaa62 e4c886 f4e0ac fcf0d0 ffffff ffffff ffffff ffffff'),'x')]
def cupshot(C,S,ang,pos,R=.5,aon=8,yaw=0,pitch=24,w=420,h=420,ext=3.4,cen=(-.25,-.1,0)):
    J=lay(C,S,ang);cup(*pos,R=R);d=sprite(CL_,w=w,h=h,ext=ext,cen=cen,yaw=yaw,pitch=pitch,aon=aon,aol=.3,edge=.004);nm=np.array(d['names']+['']);d['cof']=nm[d['pid']]=='co';d['J']={a:[tuple(float(v) for v in d['pix'](q)) for q in v] for a,v in J.items()};return d
def fin():
    d=cupshot({2:(16,62,46),3:(16,64,48),4:(18,64,48),5:(22,60,46),1:(6,14,14)},{2:4,3:1,4:-3,5:-8,1:38},-12,(-.68,-.40,.56),.42,aon=26,ext=2.6,cen=(-.28,.05,0),w=440,h=440)
    return dict(im=d['im'],m=d['m'],cof=d['cof'])
def prick(yaw,pitch,roll,aon=20,C=None,S=None,**k):
    C=C or {2:(4,10,6),3:(66,84,50),4:(72,86,52),5:(74,84,50),1:(26,40,40)};S=S or {2:2,3:0,4:-2,5:-4,1:-8}
    m,J=norm(*hand(C,S));sl=sleeve(m,-.55);O._C['hw']=[('hw',m)];O._C['sl']=[('sl',sl)]
    d=sprite([('hw','.',SKN_,'skin'),('sl','.',CUF,'bone')],**dict(dict(w=420,h=420,ext=2.7,cen=(0,.35,0),yaw=yaw,pitch=pitch,roll=roll,aon=aon,aol=.3,edge=.004),**k));d['J']={a:[tuple(float(v) for v in d['pix'](q)) for q in v] for a,v in J.items()};return d
if __name__=='__main__':
    if 'test' in sys.argv:
        o=[prick(y,p,r,6) for y,p,r in((0,0,40),(0,40,40),(30,20,40),(-40,20,40),(60,0,60),(-70,0,50))];show(o,HERE+'t/pr.png',bg=(60,90,90),k=1);print([q['J'][2][3] for q in o])
    if 'cup' in sys.argv:c=fin();pickle.dump(c,open(HERE+'a/cup.pkl','wb'));show([c],HERE+'t/cup.png',bg=(60,90,90),k=2)
    if 'prick' in sys.argv:
        o=prick(0,0,52,26,ext=2.35,cen=(-.05,.42,0),w=440,h=440);pickle.dump({k:o[k] for k in('im','m','J')},open(HERE+'a/prick.pkl','wb'));show([o],HERE+'t/pr.png',bg=(60,90,90),k=1);print(o['J'][2])
