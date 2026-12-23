import sys;sys.path.insert(0,'/home/claude/px/vid/emptyfactory')
import cells as K,pickle,math
pi=math.pi
o=dict(ne={r:[K.neut(r,i*pi/6,1,i*pi/3) for i in range(12)] for r in(7,10,14,22)},rb={r:[K.rbc(r,.9*abs(math.sin(i*pi/12)),i*pi/9) for i in range(12)] for r in(6,9,14)},ba={r:[K.rod(r,i*pi/8) for i in range(16)] for r in(9,15,24)})
o['ne'][62]=[K.neut(62,.25*math.sin(i*pi/6),1,i*pi/6) for i in range(12)]
pickle.dump(o,open('/home/claude/px/vid/emptyfactory/a/cells.pkl','wb'))
