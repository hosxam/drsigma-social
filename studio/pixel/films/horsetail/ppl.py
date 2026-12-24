"""our man for this film: white tee, blue trousers, dark hair and short beard"""
import sys;sys.path[:0]=['/home/claude/px/vid/quietpressure']
from me import *
import me
OUT='/home/claude/px/vid/horsetail/'
BLKH=hx('060509 0c0a10 141118 1c1822 26222e 322e3c 423e4e 58546a 78748a a09cb0 d0ccdc')
TRS=hx('08102a 0e1c44 162c62 203e82 2c52a2 3e6abe 5a86d2 7ca4e2 a4c2ee ccdef8 f0f6ff')
TEE=hx('5a6478 748094 909cae abb5c4 c2cad6 d5dbe4 e4e8ee f0f2f6 fafbfd ffffff ffffff')
CTEE=hx('0a3a40 0e5058 146a72 1e868c 34a2a4 58bcba 86d2cc b4e4de d8f2ee f4fcfa ffffff')
reg('h_sho',shell(lambda c:(c[:,1]<-.800-.040*np.clip((c[:,2]-.0)/.05,0,1))&~isarm(c),.0125,5))
SK2=(P_['skin']*.55+P_['skindark']*.45).astype(np.uint8)
HIM=[('h_skinc','.',SK2,'skin'),('h_hair','.',BLKH,'skin'),('h_brow','.',BLKH,'x'),('h_under','.',TEE,'smooth'),('h_tee','.',TEE,'bone'),('h_coll','.',CTEE,'x'),('h_trim','.',CTEE,'x'),('h_trou','.',TRS,'bone'),('h_sho','.',CTEE,'bone')]
_p=me.poser
def poser(P):
    f=_p(P);return lambda v,n:(np.asarray(v,float) if n.startswith('b_') else f(v,n))
me.poser=poser;room.poser=poser
me.V_={n:np.asarray(O._C[n][0][1].vertices,float)[::5] for n in('h_skinc','h_sho')};me.FL_=-.93
CAM=dict(yaw=-14,pitch=9,w=300,h=520,ext=520/225.,cen=(.02,.06,0))
SITB=dict(rroot=(0,-34,0),waist=(9,0,0),neck=(8,0,0),shL=(44,10,-18),elL=(-72,-46,0),shR=(-26,0,8),elR=(-46,0,0),hipL=(-84,0,-7),hipR=(-84,0,9),knL=(82,0,0),knR=(80,0,0),anL=(0,0,0),anR=(2,0,0))
STNB=dict(rroot=(0,-34,0),waist=(26,0,0),neck=(-4,0,0),shL=(44,10,-18),elL=(-72,-46,0),shR=(-34,0,14),elR=(-30,0,0),hipL=(-44,0,-6),hipR=(-40,0,8),knL=(52,0,0),knR=(48,0,0),anL=(-10,0,0),anR=(-10,0,0))
RX,RZ=-.20,.30
def at(P,x=RX,z=RZ,back=.0):
    """feet stay put: root chosen so that the feet sit at the same floor spot"""
    P=dict(P);P['root']=(0,0,0);f=me.poser(P);q=np.mean([f(np.array([p],float),'h_x')[0] for p in((.17,-.88,.06),(-.17,-.88,.06))],0);P['root']=(x-q[0],0,z-q[2]);P=me.gr(P);return P
