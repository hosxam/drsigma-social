"""the real knee bones (HRA) bent and fitted: a see-through side view, and a true cut face for the painted section"""
import sys;sys.path.insert(0,'/home/claude/px/vid/missinglink')
from byk import *
import organ as O
os.chdir('/home/claude/px/vid/missinglink')
K={n.replace('VH_M_','').replace('_L',''):m for n,m in O.load('/home/claude/px/mesh/hra/knee.glb')}
AX0=np.array([.0932,-.3955,-.0290]);AX1=np.array([.1773,-.3865,-.0255]);AXD=nrm(AX1-AX0);AXC=(AX0+AX1)/2
def bend(deg):
    """femur fixed, shin turned back about the axis through the condyles; kneecap slides round the femur"""
    o={}
    for n in('femur','articular_cartilage_of_knee','tibia','fibula','meniscus','patella'):
        v=np.asarray(K[n].vertices,float);a={'tibia':deg,'fibula':deg,'meniscus':deg*.98,'patella':deg*.62}.get(n,0);R=axr(AXD,a);o[n]=((v-AXC)@R.T+AXC,np.asarray(K[n].faces))
    return o
