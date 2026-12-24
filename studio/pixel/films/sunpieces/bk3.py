import sys;sys.argv=['x','t0']
from bk_body import *
o=pickle.load(open(A_+'body.pkl','rb'));c0=(KC[0]+KC[1])/2
d=sprite(KK+[('v_kid0','.','artery','smooth'),('v_kid1','.','artery','smooth'),('v_ao','.','artery','smooth'),(BV,'renal_vein|inferior_vena','vein','smooth')],cen=(c0[0],c0[1],c0[2]),ext=.49,w=300,h=520,yaw=0,pitch=0,aol=.03,aon=20);o['kidc']=keep(d,'pid');o['kidc']['names']=d['names'];o['kidc']['kc']=[np.stack(d['pix'](q[None]),1)[0] for q in KC]
d=sprite([('lung','bronchopulmonary','lung','lung'),('trachea','.','cart','cartilage')],cen=(.0,.47,.0),ext=.60,w=300,h=520,yaw=0,pitch=0,aol=.03,aon=20);o['lungc']=keep(d,'pid');o['lungc']['names']=d['names'];pickle.dump(o,open(A_+'body.pkl','wb'))
