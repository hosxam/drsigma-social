from body import *
A='/home/claude/px/vid/pinkwater/a/'
v=dict(w=300,h=520,ext=.86,cen=(-.02,.60,-.01),yaw=52)
o={}
o['skin']=sprite([('h_skinc','.',P_['skin'],'skin'),('h_shirt','.',P_['bone'],'bone')],aon=6,**v)
o['br']=sprite([('brain','.',P_['brain'],'skin')],aon=20,**v);o['co']=sprite([('cord','.',P_['nerve'],'bone')],aon=20,**v)
pickle.dump({k:dict(im=d['im'],m=d['m'],sh=(np.array(d['names']+[''])[d['pid']]=='h_shirt')) for k,d in o.items()},open(A+'brain.pkl','wb'));show(list(o.values()),'/home/claude/px/vid/pinkwater/t/brain.png')
