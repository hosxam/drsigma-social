from tod import *
import tod
s=1.8/np.ptp(V0[np.unique(FBODY),1]);print('scale',s,V0[np.unique(FBODY)].min(0),V0[np.unique(FBODY)].max(0))
for b in ['upperleg01.L','upperleg02.L','lowerleg01.L','lowerleg02.L','foot.L']+[f'toe{i}-{j}.L' for i in range(1,6) for j in (1,2,3) if f'toe{i}-{j}.L' in BN]:print(b,(BN[b][0]*s).round(4),(BN[b][1]*s).round(4))
v=V0[np.unique(FBODY)]*s;v=v[v[:,0]>0]
for y in np.arange(-.93,-.40,.02):
    k=np.abs(v[:,1]-y)<.012
    if k.sum()>3:print(round(y,3),v[k][:,[0,2]].min(0).round(3),v[k][:,[0,2]].max(0).round(3),k.sum())
