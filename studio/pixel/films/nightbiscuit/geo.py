"""real duodenum (HRA mesh) + a modelled stomach fitted to its open end"""
import sys;sys.path[:0]=['/home/claude/px/mesh','/home/claude/px']
from organ import *
import organ as O, math
from scipy.interpolate import CubicSpline
A_='/home/claude/px/vid/nightbiscuit/a/';T_='/home/claude/px/vid/nightbiscuit/t/'
DU={n.split('_',2)[2]:np.asarray(m.vertices) for n,m in O._load('sbowel') if 'duoden' in n}
if __name__=='__main__':
    for k,v in DU.items():print(k,len(v),v.min(0).round(3),v.max(0).round(3))
    s=DU['duodenum_superior'];x=s[:,0]
    for a in np.linspace(x.min(),x.max(),9)[:-1]:
        q=s[(x>=a)&(x<a+(np.ptp(x))/8)];print(round(a,3),q.mean(0).round(3),q.std(0).round(3))
    print('panc',[ (n,np.asarray(m.vertices).mean(0).round(3)) for n,m in O._load('pancreas')])
    show([sprite([('sbowel','duoden','gut','wet')],ext=.16,cen=(-.02,.27,.02),yaw=y,pitch=0) for y in(0,-30,60)],T_+'duo.png',k=1)
    show([sprite([('sbowel','duoden','inflamed','wet'),('liver','lobe|segment','liver','lobe'),('pancreas','.','pancreas','lobe'),('spleen','.','spleen','lobe'),('colon','.','colon','haustra')],ext=.42,cen=(0,.25,.02),yaw=y,pitch=0) for y in(0,)],T_+'belly.png',k=2)
