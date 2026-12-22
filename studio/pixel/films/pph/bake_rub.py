import sys;sys.path.insert(0,'/home/claude/px/vid/pph')
from bake_hand import *
P='/home/claude/px/vid/pph/assets_local/hands.pkl';o=pickle.load(open(P,'rb'))
o['rub']=mk({2:(3,10,6),3:(4,12,7),4:(5,13,8),5:(8,14,8),1:(-4,4,8)},{2:7,3:1,4:-5,5:-13,1:4},40,(-.2+.35,.1-.35),2.4*1.4,420,420) if False else mk({2:(3,10,6),3:(4,12,7),4:(5,13,8),5:(8,14,8),1:(-4,4,8)},{2:7,3:1,4:-5,5:-13,1:4},40,(-.2,.1),3.36,420,420)
pickle.dump(o,open(P,'wb'));d=o['rub'];print(d['m'][0].any(),d['m'][:,0].any(),d['m'][:,-1].any(),d['m'][-1].any(),np.argwhere(d['m']).min(0))
