import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
D='/home/claude/px/vid/stackedcoins/'
kn=dict(load('hra/knee.glb'));T=kn['VH_M_tibia_L'];F=kn['VH_M_fibula_L'];s=load('hra/skinm.glb')[0][1];sv=np.asarray(s.vertices);sv=sv[sv[:,0]>0]
for nm,v in(('tib',np.asarray(T.vertices)),('fib',np.asarray(F.vertices)),('skin',sv)):
    print(nm)
    for y in np.arange(-.91,-.68,.01):
        k=np.abs(v[:,1]-y)<.006
        if k.sum()>3:print(round(y,3),v[k][:,[0,2]].min(0).round(3),v[k][:,[0,2]].max(0).round(3),k.sum())
f=sv[sv[:,1]<-.86]
for z in np.arange(-.12,.16,.02):
    k=np.abs(f[:,2]-z)<.01
    if k.any():print('z',round(z,2),f[k].min(0).round(3),f[k].max(0).round(3))
L=[('knee','tibia|fibula','bone','bone')];o=[]
for y in(0,90,180,30):o.append(sprite(L,220,420,ext=.20,cen=(.205,-.78,-.07),yaw=y))
for y,p in((0,0),(90,0),(35,14),(0,80)):o.append(sprite([('skinm','.','skin','skin',lambda v:np.where((v[:,0]>0)[:,None],v,v*0+[.2,-.8,-.05]))],220,420,ext=.34,cen=(.205,-.80,-.02),yaw=y,pitch=p))
show(o,D+'p.png',k=1)
