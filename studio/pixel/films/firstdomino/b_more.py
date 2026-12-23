import os,sys;sys.dont_write_bytecode=True
os.chdir('/home/claude/px/mesh')
sys.path[:0]=['/home/claude/px/vid/quietpressure']
from me import *
import pickle,cv2
ME='/home/claude/px/vid/firstdomino/'
OLIV=hx('0e1410 1c2820 2c3e30 3e5642 527056 698a6c 84a486 a2bea2 c2d6c0 dfeadc ffffff');BRW=hx('120a08 22140f 342018 483024 5e4232 765643 906e58 ac8a72 c6a890 e0cab4 f8ecdc')
S2=dict(rroot=(0,16,0),waist=(24,0,0),neck=(20,0,0),shR=(-16,0,8),elR=(-50,48,0),shL=(-16,0,-8),elL=(-50,-52,0),hipL=(-85,0,-6),hipR=(-85,0,6),knL=(82,0,0),knR=(82,0,0))
reg('q_seat',cat(rbox(-.25,.25,-.16,-.09,-.24,.34,.02,3),rbox(-.25,.25,-.05,.50,-.30,-.23,.02,3)));reg('q_leg',cat(*[cyl((a,-.12,b),(a,-.56,b),.016) for a in(-.21,.21) for b in(-.2,.28)]))
DAD=[('h_skinc','.',SK,'skin'),*HEAD,('h_under','.',OLIV,'smooth'),('h_long','.',OLIV,'bone'),('h_trou','.',BRW,'bone'),('h_sock','.',BRW,'smooth'),('h_boot','.',KSH,'smooth'),('q_seat','.',TEA,'cartilage'),('q_leg','.',PEA,'cartilage')]
o={'man':[spr(DAD,dict(S2,neck=(20+a,0,0)),SM=-.2,open=.5,ext=1.6,cen=(0,.12,.1),yaw=14,pitch=7,w=230,h=330) for a in(0,1.6)]}
c=dict(w=260,h=320,ext=.46,cen=(-.0,.46,0),yaw=0,pitch=0,aon=20)
RL='(?i)right_(superior|posterior_basal|medial_basal|lateral_basal|anterior_basal)_bronchopulm';ALL='(?i)segment'
SICK=hx('2a0a08 4c180e 743014 9c4c1e c06c2c d88e40 e8ac58 f2c67a f8dca0 fdeec8 fffaf0')
o['lung']=sprite([('lung','(?i)(left.*segment|right_(anterior|posterior|apical|medial|lateral)_bronchopulm)','lung','lung'),('lung',RL,'lung','lung'),('trachea','.','cartilage' if 'cartilage' in P_ else 'bone','cartilage'),('bronchus','.','bone' if 'bone' in P_ else 'skin','cartilage')],**c)
o['sick']=sprite([('lung','(?i)(left.*segment|right_(anterior|posterior|apical|medial|lateral)_bronchopulm)','lung','lung'),('lung',RL,SICK,'lung'),('trachea','.','cartilage' if 'cartilage' in P_ else 'bone','cartilage'),('bronchus','.','bone' if 'bone' in P_ else 'skin','cartilage')],**c)
for k in('lung','sick'):o[k]=dict(im=o[k]['im'],m=o[k]['m'])
pickle.dump(o,open(ME+'a/more.pkl','wb'));z=[]
for x in(*o['man'],o['lung'],o['sick']):q=np.where(x['m'][...,None],x['im'],np.uint8([40,60,90]));z.append(np.pad(q,((0,330-q.shape[0]),(0,4),(0,0))))
cv2.imwrite(ME+'t/more.png',cv2.resize(np.concatenate(z,1)[...,::-1],None,fx=2,fy=2,interpolation=0));print(list(P_))
