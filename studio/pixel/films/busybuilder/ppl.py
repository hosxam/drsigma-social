"""gold builder (oestrogen), blue foreman (progestogen), and the woman of 53 with a patch on her upper arm"""
import sys;sys.path[:0]=['/home/claude/px/vid/smokealarm']
from geo import *
import geo as G
ME='/home/claude/px/vid/busybuilder/'
for k in('h_vest','h_strip','h_helm'):RAW[k]=O._C[k][0][1]
_i=lambda a:hx(a)
GSK=hx('3a1a04 5c2c06 82440a a86210 c98218 e3a226 f4be3e fcd664 ffe994 fff6c8 ffffee');GCL=hx('30080a 54100e 7c1c10 a42c14 c8401a e05824 f07434 f89454 fcb680 fed8b4 fff0e0')
GVE=hx('4a2404 74400a a06212 c8861a e8aa28 f8c840 ffdc60 ffea88 fff4b4 fffcdc ffffff');GDK=hx('0e0e16 181824 242434 323246 42425a 545470 6a6a88 8484a2 a2a2bc c2c2d6 e6e6f0')
BSK=hx('0a1444 122066 1c3490 2a4cb4 3e68d0 5686e4 74a4f2 98c2fa bedcfe e0f0ff ffffff');BCL=hx('080e30 0e1a4a 162a68 203c86 2e52a4 406abe 5886d2 78a4e2 a0c2f0 c8def8 eef6ff')
BVE=hx('0e2c5c 16468a 2064b4 3084d6 48a2ee 66bcfa 88d2ff aee4ff d0f2ff ecfaff ffffff');BDK=hx('060820 0c1236 141e4e 1e2c66 2a3e80 3a529a 5069b0 6c86c4 90a6d8 b8c8ea e2eaf8')
WHT=hx('8a8490 a29caa bab6c2 d0ced8 e2e2e8 f0f0f4 f8f8fa ffffff ffffff ffffff ffffff')
def man_(P,c):
    s,cl,ve,dk=(GSK,GCL,GVE,GDK) if c=='g' else (BSK,BCL,BVE,BDK)
    return [pose('h_skinc',P,s,'skin','skin'),pose('h_hair',P,dk,'hair','hair'),pose('h_brow',P,dk,'x','brow'),pose('h_trou',P,dk,'cloth'),pose('h_boot',P,cl,'x'),pose('h_shirt',P,cl,'cloth'),pose('h_vest',P,ve,'cloth'),pose('h_strip',P,WHT,'x'),pose('h_helm',P,ve if c=='g' else WHT,'gloss')]
def shot(P,c,yaw,ppm=118,w=190,h=250,cen=(0,.05,0),aon=10):
    d=render(man_(P,c),camera(yaw,4,ppm,cen),w=w,h=h,aon=aon,edge=.02);faceit(d,1.,0.,0.);return dict(im=d['im'],m=d['m'])
# x- lifts an arm forward.  builder: carries a cell in both hands / puts it down / waits
CAR=dict(shL=(-34,0,-6),shR=(-34,0,6),elL=(-62,0,0),elR=(-62,0,0),neck=(6,0,0),waist=(3,0,0))
PUT=dict(shL=(-52,0,-4),shR=(-52,0,4),elL=(-22,0,0),elR=(-22,0,0),neck=(12,0,0),waist=(34,0,0),hipL=(-26,0,-5),hipR=(-26,0,5),knL=(34,0,0),knR=(34,0,0),root=(0,-.06,-.04))
IDL=dict(shL=(4,0,-10),shR=(4,0,10),elL=(-14,0,0),elR=(-14,0,0),neck=(2,0,0))
HIP=dict(shL=(14,0,-34),shR=(14,0,34),elL=(-50,0,74),elR=(-50,0,-74),neck=(-10,0,0))
STP=dict(shR=(-78,0,8),elR=(-14,0,0),shL=(4,0,-12),elL=(-14,0,0),neck=(2,0,0))
# the woman: arm sleeve pushed up on her left, a clear patch there, her other hand presses it
ROS=hx('2c0a1c 48122c 681c3e 8a2a50 a83c62 c25476 d8708c e892a4 f4b4be fcd6d8 fff0ee')
TEA=hx('041a24 08303c 0e4654 165e6c 227886 34929c 50acb2 78c4c4 a4dad6 ceece6 f0faf6')
SKW=hx('2e140e 52261a 7a4028 a05c3a c07a4e d69868 e6b486 f2cca2 fae0c0 fef0de ffffff')
PAT=hx('8ab0c0 9cc0ce accedA bcdae4 cae4ec d8eef4 e6f6fa f2fcfe ffffff ffffff ffffff')
YL=.462
RAW['w_slR']=shell(lambda c:isarm(c)&(c[:,0]<0)&(c[:,1]>.105)&(c[:,1]<.60),lambda v:.022*(1-ss_(v[:,1],.42,.56))-.012*ss_(v[:,1],.50,.58),10)
RAW['w_slL']=shell(lambda c:isarm(c)&(c[:,0]>0)&(c[:,1]>YL)&(c[:,1]<.61),lambda v:.015+.010*np.exp(-((v[:,1]-YL-.012)/.012)**2)+.004*np.sin(v[:,1]*260)*(v[:,1]<.53)-.010*ss_(v[:,1],.54,.60),2)
def _pt(a,off):
    m=trimesh.Trimesh(SKN.vertices,SKN.faces,process=True)
    for _ in range(2):m=m.subdivide()
    v=np.asarray(m.vertices);c=m.triangles_center;ax=np.array([.11,-.24,0]);ax/=np.linalg.norm(ax);o=np.array([.250,.392,-.02]);n=np.array([.62,.28,.73]);n-=ax*(n@ax);n/=np.linalg.norm(n);s=np.cross(ax,n);d=c-o
    k=(np.abs(d@ax)**4+np.abs(d@s)**4<a**4)&(d@n>0)&(c[:,0]>.15);q=trimesh.Trimesh(v+m.vertex_normals*off,m.faces[k],process=False);q.remove_unreferenced_vertices();return q
RAW['h_pat']=_pt(.036,.006);RAW['h_pat2']=_pt(.024,.0075)
def lady(P,pat=True):
    P=dict(dict(sc=.95,sx=.88),**P);r=list(robe(P));r[2]=TEA;L=[pose('f_skin',P,SKW,'skin','fskin'),pose('f_hijab',P,ROS,'cloth','hijab'),armcut('h_skinc',P,SKW,'skin',lambda c:isarm(c)&((c[:,1]<.13)|((c[:,0]>0)&(c[:,1]<YL+.05)))),pose('w_slR',P,TEA,'cloth','slR'),pose('w_slL',P,TEA,'cloth','slL'),tuple(r)]
    if pat:L+=[pose('h_pat',P,PAT,'gloss','pat'),pose('h_pat2',P,hx('f2c860 f4d070 f6d880 f8de90 fae6a4 fcecb8 fef2cc fff8e0 ffffff ffffff ffffff'),'gloss','pat2')]
    return L
PRS=dict(shR=(-52,34,8),elR=(-60,62,0),twR=-60.,shL=(0,0,-10),elL=(-16,0,0),neck=(8,22,0),waist=(3,0,0))
OFF=dict(shR=(-34,14,10),elR=(-88,20,0),twR=-60.,shL=(0,0,-10),elL=(-16,0,0),neck=(4,10,0),waist=(2,0,0))
CAMW=dict(yaw=-42,ppm=430,cen=(.05,.50,0))
def wshot(P,pat=True,aon=10,cam=None,w=300,h=520):
    k=cam or CAMW;d=render(lady(P,pat),camera(k['yaw'],3,k['ppm'],k['cen']),w=w,h=h,aon=aon,edge=.016);nm=np.array(d['names']+['']);d['face']=nm[d['pid']]=='fskin';return dict(im=d['im'],m=d['m'],P=d['A'].astype(np.float32),face=d['face'],id=nm[d['pid']])
if __name__=='__main__':
    a=sys.argv[1]
    if a=='t':
        import importlib.util;sp=importlib.util.spec_from_file_location('fp','/home/claude/px/vid/falsefire/facep.py');fp=importlib.util.module_from_spec(sp);sp.loader.exec_module(fp)
        o=[wshot(q,aon=4) for q in(PRS,OFF)];o=[(fp.paint(d['im'],d['P'],d['face'],smile=.5),d['m']) for d in o]
        o+=[(lambda d:(d['im'],d['m']))(shot(dict(STP,shR=(-72,0,12),elR=(e,0,0),twR=float(tw)),'b',-40,ppm=170,w=230,h=360,aon=4)) for e,tw in((-45,90),(-45,180),(-70,140))]
        show(o,ME+'a/t.png',1)
