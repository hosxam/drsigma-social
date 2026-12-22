from bake import *
import json
o={}
def px(cm,q):
    R=nview(cm['yaw'],cm['pitch']);s=cm['h']/cm['ext'];v=(np.array(q)-np.array(cm['cen']))@R.T;return [float(v[0]*s+cm['w']/2),float(cm['h']/2-v[1]*s)]
for n,cm in(('CH',CH),('CW',CW)):
    o['l'+n]=[px(cm,posed(mix(SC,SC2,.5-.5*np.cos(2*np.pi*i/8)),(0,.725,.10),(-SX,0,0),'h_hair')) for i in range(8)]
    R=nview(cm['yaw'],cm['pitch']);o['d'+n]=(R@np.array([0,0,1.])*cm['h']/cm['ext']).tolist();o['x'+n]=(R@np.array([1.,0,0])*cm['h']/cm['ext']).tolist();o['s'+n]=cm['h']/cm['ext']
for n,cm in(('CH',CH),('CW',CW),('CC',CC)):o['q'+n]=px(cm,posed(LQ,(0,.735,.10),(SX,0,0),'h_hair'))
o['wT']=px(CT,posed(SC,(-.13,-.31,.09),(-SX,0,0)));o['wW']=px(CW,posed(SC,(-.13,-.31,.09),(-SX,0,0)))
json.dump(o,open(HERE+'a/pts.json','w'));print(o)
