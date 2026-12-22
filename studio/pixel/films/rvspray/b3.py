from body import *
import body
D='/home/claude/px/vid/rvspray/a/'
o=pickle.load(open(D+'long.pkl','rb'));L=dict(w=460,h=1300,ext=1.46,cen=(.0,-.10,0),yaw=0,pitch=0)
O._C['shs']=[('shs',trousers(-.26,.020,.022))]
d=sprite([('skinm','.','skin','skin'),('shs','.','skin','skin')],aon=1,**L);o['skin']=dict(im=d['im'],m=d['m'],z=np.where(d['m'],d['P'][...,2],-9).astype(np.float16),view=d['view']);pickle.dump(o,open(D+'long.pkl','wb'))
