import sys,pickle;sys.path[:0]=['/home/claude/px/vid/fourrooms','/home/claude/px/mesh']
from organ import *
import organ as O,trimesh
ME='/home/claude/px/vid/fourrooms/';A=ME+'a/'
V,AQ,ST=pickle.load(open(A+'vent.pkl','rb'))
P_['csf']=hx('02203e 05406e 0a669e 1490c8 2ab6e4 58d2f4 90eafc c0f6ff e8ffff ffffff ffffff');P_['calm']=hx('04302a 0a4c42 146c5c 22907a 3cb49a 66d2b8 98e8d2 c4f6e8 e8fff8 ffffff ffffff')
KS=['L','R','3','p','4']
def vent(i,w,h,ext,cen,yaw,pitch=0,aon=12,keys=KS,extra=(),pal=None):
    for k in KS:v,f=V[i][k];O._C['v_'+k]=[(k,trimesh.Trimesh(v,f,process=False))]
    return sprite([('v_'+k,'.',(pal or {}).get(k,'csf' if k!='4' else 'calm'),'wet') for k in keys]+list(extra),w,h,ext=ext,cen=cen,yaw=yaw,pitch=pitch,aon=aon,edge=.0022)
